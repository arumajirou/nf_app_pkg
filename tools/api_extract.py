#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
api_extract.py
- Recursively parse Python source files via AST and extract:
  module / class / function / method / args / return / type annotations
- Output in 3 formats:
  1) tree text
  2) cascade text (qualified signature list)
  3) table (CSV + Markdown)

Example (your environment):
  python /mnt/e/env/ts/tsf/nf_app_pkg/tools/api_extract.py \
    --root /mnt/e/env/ts/tsf/nf_app_pkg/src \
    --outdir /mnt/e/env/ts/tsf/nf_app_pkg/src/tests_report/api_extract \
    --formats tree,cascade,table
"""

from __future__ import annotations

import argparse
import ast
import csv
import fnmatch
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Optional


# ----------------------------
# Data models
# ----------------------------

@dataclass
class ArgInfo:
    name: str
    annotation: str | None = None
    default: str | None = None
    kind: str = "positional_or_keyword"  # positional_only, vararg, kwonly, kwarg


@dataclass
class FunctionInfo:
    name: str
    qualname: str
    lineno: int
    args: list[ArgInfo] = field(default_factory=list)
    returns: str | None = None
    decorators: list[str] = field(default_factory=list)
    is_async: bool = False
    kind: str = "function"  # function | method
    method_type: str | None = None  # instance | classmethod | staticmethod
    doc: str | None = None


@dataclass
class ClassInfo:
    name: str
    qualname: str
    lineno: int
    bases: list[str] = field(default_factory=list)
    methods: list[FunctionInfo] = field(default_factory=list)
    doc: str | None = None


@dataclass
class ModuleInfo:
    name: str  # dotted module name
    file: str  # absolute path
    doc: str | None = None
    classes: list[ClassInfo] = field(default_factory=list)
    functions: list[FunctionInfo] = field(default_factory=list)


# ----------------------------
# AST helpers
# ----------------------------

def _unparse(node: ast.AST | None) -> str | None:
    if node is None:
        return None
    try:
        return ast.unparse(node)
    except Exception:
        return repr(node)


def _decorator_name(dec: ast.AST) -> str:
    # Handles @name, @pkg.name, @name(...)
    if isinstance(dec, ast.Call):
        return _decorator_name(dec.func)
    if isinstance(dec, ast.Name):
        return dec.id
    if isinstance(dec, ast.Attribute):
        left = _decorator_name(dec.value)
        return f"{left}.{dec.attr}" if left else dec.attr
    return _unparse(dec) or "<decorator>"


def _method_type_from_decorators(decorators: list[str]) -> str:
    # simplistic but effective
    dec_set = set(d.split(".")[-1] for d in decorators)
    if "staticmethod" in dec_set:
        return "staticmethod"
    if "classmethod" in dec_set:
        return "classmethod"
    return "instance"


def _build_args(func: ast.FunctionDef | ast.AsyncFunctionDef) -> list[ArgInfo]:
    a = func.args

    # Collect args in canonical order:
    # posonlyargs, args, vararg, kwonlyargs, kwarg
    posonly = list(a.posonlyargs)
    normal = list(a.args)
    kwonly = list(a.kwonlyargs)

    # Defaults align to (posonly + normal) from the end
    all_pos = posonly + normal
    defaults = list(a.defaults)  # only for posonly+normal
    default_strs: list[str | None] = [None] * len(all_pos)
    if defaults:
        for i, d in enumerate(defaults):
            default_strs[len(all_pos) - len(defaults) + i] = _unparse(d)

    out: list[ArgInfo] = []

    for i, arg in enumerate(posonly):
        out.append(ArgInfo(
            name=arg.arg,
            annotation=_unparse(arg.annotation),
            default=default_strs[i],
            kind="positional_only"
        ))
    for j, arg in enumerate(normal):
        idx = len(posonly) + j
        out.append(ArgInfo(
            name=arg.arg,
            annotation=_unparse(arg.annotation),
            default=default_strs[idx],
            kind="positional_or_keyword"
        ))

    if a.vararg is not None:
        out.append(ArgInfo(
            name="*" + a.vararg.arg,
            annotation=_unparse(a.vararg.annotation),
            default=None,
            kind="vararg"
        ))

    # kw_defaults align to kwonlyargs
    kw_defaults = list(a.kw_defaults)
    for i, arg in enumerate(kwonly):
        out.append(ArgInfo(
            name=arg.arg,
            annotation=_unparse(arg.annotation),
            default=_unparse(kw_defaults[i]) if i < len(kw_defaults) else None,
            kind="kwonly"
        ))

    if a.kwarg is not None:
        out.append(ArgInfo(
            name="**" + a.kwarg.arg,
            annotation=_unparse(a.kwarg.annotation),
            default=None,
            kind="kwarg"
        ))

    return out


def _signature(fi: FunctionInfo) -> str:
    parts = []
    for arg in fi.args:
        ann = f": {arg.annotation}" if arg.annotation else ""
        default = f" = {arg.default}" if arg.default is not None else ""
        parts.append(f"{arg.name}{ann}{default}")
    ret = f" -> {fi.returns}" if fi.returns else ""
    return f"({', '.join(parts)}){ret}"


class ModuleVisitor(ast.NodeVisitor):
    def __init__(self, module_name: str):
        self.module = ModuleInfo(name=module_name, file="")
        self._class_stack: list[ClassInfo] = []

    def visit_Module(self, node: ast.Module) -> Any:
        self.module.doc = ast.get_docstring(node)
        self.generic_visit(node)

    def visit_ClassDef(self, node: ast.ClassDef) -> Any:
        qual = f"{self.module.name}.{node.name}"
        ci = ClassInfo(
            name=node.name,
            qualname=qual,
            lineno=getattr(node, "lineno", 0),
            bases=[_unparse(b) or "" for b in node.bases],
            doc=ast.get_docstring(node),
        )
        self.module.classes.append(ci)

        self._class_stack.append(ci)
        self.generic_visit(node)
        self._class_stack.pop()

    def _visit_func(self, node: ast.FunctionDef | ast.AsyncFunctionDef, is_async: bool) -> None:
        decorators = [_decorator_name(d) for d in node.decorator_list]
        if self._class_stack:
            cls = self._class_stack[-1]
            qual = f"{cls.qualname}.{node.name}"
            kind = "method"
            method_type = _method_type_from_decorators(decorators)
        else:
            qual = f"{self.module.name}.{node.name}"
            kind = "function"
            method_type = None

        fi = FunctionInfo(
            name=node.name,
            qualname=qual,
            lineno=getattr(node, "lineno", 0),
            args=_build_args(node),
            returns=_unparse(node.returns),
            decorators=decorators,
            is_async=is_async,
            kind=kind,
            method_type=method_type,
            doc=ast.get_docstring(node),
        )

        if self._class_stack:
            self._class_stack[-1].methods.append(fi)
        else:
            self.module.functions.append(fi)

    def visit_FunctionDef(self, node: ast.FunctionDef) -> Any:
        self._visit_func(node, is_async=False)
        # Do NOT dive into nested defs to keep API surface clean
        # self.generic_visit(node)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> Any:
        self._visit_func(node, is_async=True)
        # self.generic_visit(node)


# ----------------------------
# File scanning & module naming
# ----------------------------

def iter_py_files(root: Path, exclude_globs: list[str]) -> Iterable[Path]:
    for p in root.rglob("*.py"):
        rel = str(p.relative_to(root))
        if any(fnmatch.fnmatch(rel, g) for g in exclude_globs):
            continue
        if "__pycache__" in p.parts:
            continue
        yield p


def module_name_from_path(root: Path, file_path: Path) -> str:
    rel = file_path.relative_to(root)
    parts = list(rel.parts)
    if parts[-1] == "__init__.py":
        parts = parts[:-1]
    else:
        parts[-1] = parts[-1].removesuffix(".py")
    # empty => root package itself (rare)
    return ".".join(parts) if parts else rel.parent.name


def parse_module(root: Path, file_path: Path) -> ModuleInfo:
    text = file_path.read_text(encoding="utf-8", errors="replace")
    tree = ast.parse(text, filename=str(file_path))
    mod_name = module_name_from_path(root, file_path)
    v = ModuleVisitor(module_name=mod_name)
    v.module.file = str(file_path.resolve())
    v.visit(tree)
    return v.module


# ----------------------------
# Outputs
# ----------------------------

def render_tree(mods: list[ModuleInfo]) -> str:
    # Simple ASCII tree (stable sorted)
    lines: list[str] = []
    for m in sorted(mods, key=lambda x: x.name):
        lines.append(f"{m.name}  ({m.file})")
        # functions
        for f in sorted(m.functions, key=lambda x: x.name):
            lines.append(f"  ├─ fn  {f.name}{_signature(f)}  [L{f.lineno}]")
        # classes
        for c in sorted(m.classes, key=lambda x: x.name):
            base = f"({', '.join(c.bases)})" if c.bases else ""
            lines.append(f"  └─ class {c.name}{(' ' + base) if base else ''}  [L{c.lineno}]")
            for meth in sorted(c.methods, key=lambda x: x.name):
                mt = f"{meth.method_type} " if meth.method_type else ""
                async_s = "async " if meth.is_async else ""
                lines.append(f"      ├─ {mt}{async_s}def {meth.name}{_signature(meth)}  [L{meth.lineno}]")
    return "\n".join(lines)


def render_cascade(mods: list[ModuleInfo]) -> str:
    # One entry per callable/class in qualified form
    lines: list[str] = []
    for m in sorted(mods, key=lambda x: x.name):
        lines.append(f"[module] {m.name}  file={m.file}")
        for f in sorted(m.functions, key=lambda x: x.qualname):
            lines.append(f"  [function] {f.qualname}{_signature(f)}  L{f.lineno}")
        for c in sorted(m.classes, key=lambda x: x.qualname):
            base = f" bases={c.bases}" if c.bases else ""
            lines.append(f"  [class] {c.qualname}  L{c.lineno}{base}")
            for meth in sorted(c.methods, key=lambda x: x.qualname):
                mt = f"{meth.method_type}" if meth.method_type else "instance"
                async_s = "async " if meth.is_async else ""
                lines.append(f"    [method:{mt}] {async_s}{meth.qualname}{_signature(meth)}  L{meth.lineno}")
    return "\n".join(lines)


def to_rows(mods: list[ModuleInfo]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []

    for m in mods:
        rows.append({
            "kind": "module",
            "qualified_name": m.name,
            "name": m.name.split(".")[-1],
            "file": m.file,
            "line": "",
            "bases": "",
            "decorators": "",
            "method_type": "",
            "signature": "",
            "returns": "",
            "args": "",
            "doc": (m.doc or "").strip().replace("\n", " ")[:200],
        })

        for f in m.functions:
            rows.append({
                "kind": "function",
                "qualified_name": f.qualname,
                "name": f.name,
                "file": m.file,
                "line": f.lineno,
                "bases": "",
                "decorators": ",".join(f.decorators),
                "method_type": "",
                "signature": _signature(f),
                "returns": f.returns or "",
                "args": "; ".join(
                    f"{a.name}:{a.annotation or ''}{'='+a.default if a.default is not None else ''}"
                    for a in f.args
                ),
                "doc": (f.doc or "").strip().replace("\n", " ")[:200],
            })

        for c in m.classes:
            rows.append({
                "kind": "class",
                "qualified_name": c.qualname,
                "name": c.name,
                "file": m.file,
                "line": c.lineno,
                "bases": ",".join([b for b in c.bases if b]),
                "decorators": "",
                "method_type": "",
                "signature": "",
                "returns": "",
                "args": "",
                "doc": (c.doc or "").strip().replace("\n", " ")[:200],
            })

            for meth in c.methods:
                rows.append({
                    "kind": "method",
                    "qualified_name": meth.qualname,
                    "name": meth.name,
                    "file": m.file,
                    "line": meth.lineno,
                    "bases": "",
                    "decorators": ",".join(meth.decorators),
                    "method_type": meth.method_type or "",
                    "signature": _signature(meth),
                    "returns": meth.returns or "",
                    "args": "; ".join(
                        f"{a.name}:{a.annotation or ''}{'='+a.default if a.default is not None else ''}"
                        for a in meth.args
                    ),
                    "doc": (meth.doc or "").strip().replace("\n", " ")[:200],
                })

    return rows


def write_csv(rows: list[dict[str, Any]], out_csv: Path) -> None:
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else []
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow(r)


def write_md_table(rows: list[dict[str, Any]], out_md: Path, max_rows: int = 5000) -> None:
    out_md.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        out_md.write_text("# API Table\n\n(no rows)\n", encoding="utf-8")
        return

    cols = ["kind", "qualified_name", "signature", "returns", "file", "line", "method_type", "decorators", "bases"]
    header = "| " + " | ".join(cols) + " |"
    sep = "| " + " | ".join(["---"] * len(cols)) + " |"

    def esc(s: Any) -> str:
        t = str(s)
        t = t.replace("\n", " ").replace("|", "\\|")
        return t

    lines = ["# API Table", "", header, sep]
    for r in rows[:max_rows]:
        lines.append("| " + " | ".join(esc(r.get(c, "")) for c in cols) + " |")

    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ----------------------------
# CLI
# ----------------------------

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--root",
        required=True,
        help="Python source root (e.g. /mnt/e/env/ts/tsf/nf_app_pkg/src)",
    )
    ap.add_argument(
        "--outdir",
        required=True,
        help="Output directory (e.g. /mnt/e/env/ts/tsf/nf_app_pkg/src/tests_report/api_extract)",
    )
    ap.add_argument(
        "--formats",
        default="tree,cascade,table",
        help="Comma-separated: tree,cascade,table",
    )
    ap.add_argument(
        "--exclude",
        default="**/__pycache__/**,**/*.egg-info/**,**/tests/**,**/pt_tests/**,**/mutants/**",
        help="Comma-separated glob patterns relative to --root",
    )
    args = ap.parse_args()

    root = Path(args.root).resolve()
    outdir = Path(args.outdir).resolve()
    formats = {s.strip() for s in args.formats.split(",") if s.strip()}
    exclude_globs = [g.strip() for g in args.exclude.split(",") if g.strip()]

    if not root.exists():
        raise SystemExit(f"--root not found: {root}")

    mods: list[ModuleInfo] = []
    for py in iter_py_files(root, exclude_globs):
        try:
            mods.append(parse_module(root, py))
        except SyntaxError as e:
            # Keep going; record minimal info
            mi = ModuleInfo(name=module_name_from_path(root, py), file=str(py.resolve()))
            mi.doc = f"SyntaxError: {e}"
            mods.append(mi)

    outdir.mkdir(parents=True, exist_ok=True)

    if "tree" in formats:
        tree_txt = render_tree(mods)
        (outdir / "api_tree.txt").write_text(tree_txt + "\n", encoding="utf-8")

    if "cascade" in formats:
        cascade_txt = render_cascade(mods)
        (outdir / "api_cascade.txt").write_text(cascade_txt + "\n", encoding="utf-8")

    if "table" in formats:
        rows = to_rows(mods)
        write_csv(rows, outdir / "api_table.csv")
        write_md_table(rows, outdir / "api_table.md")

    print(f"Wrote outputs to: {outdir}")
    for p in ["api_tree.txt", "api_cascade.txt", "api_table.csv", "api_table.md"]:
        fp = outdir / p
        if fp.exists():
            print(f"  - {fp}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
