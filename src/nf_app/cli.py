from __future__ import annotations

import argparse

from nf_app import __version__


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="nf-app")
    parser.add_argument("--version", action="store_true", help="バージョンを表示")

    args = parser.parse_args(argv)

    if args.version:
        print(__version__)
        return 0

    parser.print_help()
    return 0
