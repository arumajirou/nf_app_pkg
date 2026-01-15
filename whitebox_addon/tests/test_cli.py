from __future__ import annotations

import re

from nf_app import __version__
from nf_app.cli import main


def test_cli_version_prints_version(capsys):
    rc = main(["--version"])
    out = capsys.readouterr().out.strip()
    assert rc == 0
    assert out == __version__


def test_cli_no_args_prints_help(capsys):
    rc = main([])
    out = capsys.readouterr().out
    assert rc == 0
    # argparse help should contain program name and option
    assert re.search(r"\bnf-app\b", out)
    assert "--version" in out
