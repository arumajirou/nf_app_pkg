# /mnt/e/env/ts/tsf/nf_app_pkg/tools/api_extract_plus.py
from __future__ import annotations

import ast
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any

@dataclass
class ApiItem:
    kind: str                 # module/class/function/method
    qualname: str
    file: str
    line: int | None
    signature: str | None
    returns: str | None
    doc: str | None
    decorators: list[str]
    bases: list[str]
    raises: list[str]
    imports: list[str]
    calls: list[str]          # 超簡易（名前ベース）

def _unparse(node: ast.AST | None) -> str | None:
    if node is None:
        return None
    try:
        return ast.unparse(node)
    except Exception:
        return None

def _get_doc(node: ast.AST) -> str | None:
    d = ast.get_docstring(node)
    if not d:
        return None
    return d.strip().splitlines()[0].strip()

def _decorators(node: ast.AST) -> list[str]:
    decs = getattr(node, "decorator_list", []) or []
    out = []
    for d in decs:
        s = _unparse(d)
        if s:
            out.append(s)
    return out

def _bases(node: ast.ClassDef) -> list[str]:
    out = []
    for b in node.bases:
        s = _unparse(b)
        if s:
            out.append(s)
    return out

def _signature(fn: ast.FunctionDef | ast.AsyncFunctionDef) -> tuple[str | None, str | None]:
    a = fn.args
    parts = []

    # 位置専用引数 (/)
    posonly = [_unparse(x.annotation) for x in a.posonlyargs]
    for i, arg in enumerate(a.posonlyargs):
        ann = _unparse(arg.annotation)
        parts.append(f"{arg.arg}: {ann}" if ann else arg.arg)
    if a.posonlyargs:
        parts.append("/")

    # 通常引数
    defaults = [None] * (len(a.args) - len(a.defaults)) + list(a.defaults)
    for arg, dflt in zip(a.args, defaults):
        ann = _unparse(arg.annotation)
        seg = f"{arg.arg}: {ann}" if ann else arg.arg
        if dflt is not None:
            seg += f" = {_unparse(dflt) or '...'}"
        parts.append(seg)

    # *args or keyword-only marker (*)
    if a.vararg:
        ann = _unparse(a.vararg.annotation)
        parts.append(f"*{a.vararg.arg}: {ann}" if ann else f"*{a.vararg.arg}")
    elif a.kwonlyargs:
        parts.append("*")

    # kw-only
    for arg, dflt in zip(a.kwonlyargs, a.kw_defaults):
        ann = _unparse(arg.annotation)
        seg = f"{arg.arg}: {ann}" if ann else arg.arg
        if dflt is not None:
            seg += f" = {_unparse(dflt) or '...'}"
        parts.append(seg)

    # **kwargs
    if a.kwarg:
        ann = _unparse(a.kwarg.annotation)
        parts.append(f"**{a.kwarg.arg}: {ann}" if ann else f"**{a.kwarg.arg}")

    sig = "(" + ", ".join(parts) + ")"
    ret = _unparse(fn.returns)
    return sig, ret

class Visitor(ast.NodeVisitor):
    def __init__(self, module: str, file: Path):
        self.module = module
        self.file = file
        self.stack: list[str] = []
        self.items: list[ApiItem] = []
        self._imports: list[str] = []

    def qual(self, name: str) -> str:
        if not self.stack:
            return f"{self.module}.{name}" if self.module else name
        return f"{self.module}." + ".".join(self.stack + [name])

    def visit_Import(self, node: ast.Import) -> Any:
        for n in node.names:
            self._imports.append(n.name)
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> Any:
        mod = node.module or ""
        for n in node.names:
            self._imports.append(f"{mod}.{n.name}" if mod else n.name)
        self.generic_visit(node)

    def visit_ClassDef(self, node: ast.ClassDef) -> Any:
        q = self.qual(node.name)
        self.items.append(ApiItem(
            kind="class",
            qualname=q,
            file=str(self.file),
            line=getattr(node, "lineno", None),
            signature=None,
            returns=None,
            doc=_get_doc(node),
            decorators=_decorators(node),
            bases=_bases(node),
            raises=[],
            imports=list(self._imports),
            calls=[],
        ))
        self.stack.append(node.name)
        self.generic_visit(node)
        self.stack.pop()

    def visit_FunctionDef(self, node: ast.FunctionDef) -> Any:
        self._add_fn(node)
        self.stack.append(node.name)
        self.generic_visit(node)
        self.stack.pop()

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> Any:
        self._add_fn(node)
        self.stack.append(node.name)
        self.generic_visit(node)
        self.stack.pop()

    def _add_fn(self, node: ast.FunctionDef | ast.AsyncFunctionDef) -> None:
        q = self.qual(node.name)
        sig, ret = _signature(node)
        self.items.append(ApiItem(
            kind="function" if not self.stack else "method",
            qualname=q,
            file=str(self.file),
            line=getattr(node, "lineno", None),
            signature=sig,
            returns=ret,
            doc=_get_doc(node),
            decorators=_decorators(node),
            bases=[],
            raises=[],
            imports=list(self._imports),
            calls=[],
        ))

def extract(path: Path, module_name: str) -> list[dict[str, Any]]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    v = Visitor(module=module_name, file=path)

    # 追加：raise/call を拾う（あとで items と結合するなら辞書化してもOK）
    class FnBody(ast.NodeVisitor):
        def __init__(self):
            self.raises: list[str] = []
            self.calls: list[str] = []
        def visit_Raise(self, n: ast.Raise):
            if n.exc:
                s = _unparse(n.exc)
                if s:
                    self.raises.append(s)
            self.generic_visit(n)
        def visit_Call(self, n: ast.Call):
            s = _unparse(n.func)
            if s:
                self.calls.append(s)
            self.generic_visit(n)

    # まず import/class/function 収集
    v.visit(tree)

    # 関数ボディの raise/call を補完（「同一lineno」等で紐付ける簡易版）
    fn_nodes = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    fn_map = {getattr(n, "lineno", None): n for n in fn_nodes}
    for it in v.items:
        if it.kind not in ("function", "method") or it.line is None:
            continue
        fn = fn_map.get(it.line)
        if not fn:
            continue
        fb = FnBody()
        fb.visit(fn)
        it.raises = sorted(set(fb.raises))
        it.calls = sorted(set(fb.calls))

    return [asdict(x) for x in v.items]

if __name__ == "__main__":
    # 例：nf_app_pkgのsrc配下
    root = Path("/mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app")
    out = []
    for py in sorted(root.rglob("*.py")):
        mod = "nf_app" + ("." + str(py.relative_to(root)).replace("/", ".").replace("\\", ".")[:-3]
                          if py.name != "__init__.py" else "")
        mod = mod.replace("..", ".").rstrip(".")
        out.extend(extract(py, mod))
    # out をここから tree/cascade/table に整形して書き出す
    print(len(out))
