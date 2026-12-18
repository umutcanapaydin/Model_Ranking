"""D-264 (#660), release Security-Reviewer delta 2026-12-18e, M38: the two scripts' code directories stay one list.

`scripts/commit_gate.py` routes a commit to `check-commit` whenever a staged Markdown file lies under one of its
CODE_DIRS; `scripts/changed_tests.py` keeps its own copy of that tuple and skips Markdown outside it. Were a directory
added to the gate's list alone, a Markdown file there would reach `check-commit` and then select no test at all: the
commit would pass with lint and types only. The selector must answer `ALL` for every directory the gate calls code,
derived from the gate's own list, and the list must not be empty (an empty one would make this test vacuous).
"""

from __future__ import annotations

import ast
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SELECTOR = ROOT / "scripts" / "changed_tests.py"
GATE = ROOT / "scripts" / "commit_gate.py"


def _code_dirs(script: Path) -> tuple[str, ...]:
    """The literal CODE_DIRS tuple a script assigns at module level, read without importing it."""
    for node in ast.parse(script.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "CODE_DIRS" for t in node.targets
        ):
            value = ast.literal_eval(node.value)
            assert isinstance(value, tuple)
            return value
    pytest.fail(f"{script} assigns no CODE_DIRS")


def test_the_selector_and_the_gate_name_the_same_code_directories() -> None:
    gate = _code_dirs(GATE)
    assert gate, "commit_gate.py's CODE_DIRS is empty: nothing would count as code"
    assert set(_code_dirs(SELECTOR)) == set(gate)


@pytest.mark.parametrize("directory", _code_dirs(GATE))
def test_markdown_under_every_code_directory_of_the_gate_runs_everything(directory: str) -> None:
    done = subprocess.run(
        [sys.executable, "-B", str(SELECTOR), "--root", str(ROOT), f"{directory}NOTES.md"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert (done.stdout.strip(), done.returncode) == ("ALL", 0), done.stderr
