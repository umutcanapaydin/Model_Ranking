#!/usr/bin/env python3
"""The tests a code commit's staged files reach, for `make check-commit` (D-264, #660); `ALL` when it cannot tell.

    python3 scripts/changed_tests.py [--root DIR] [PATH...]      # default: the paths staged in the index

Prints the test files, space-separated, that the staged paths reach; nothing when they reach none (Markdown
documents only); or `ALL`, and `make check-commit` then runs the whole of `check-fast`. Exit 0, or 2 when it
cannot run, which `check-commit` also reads as `ALL`.

WHAT REACHES WHAT. The nodes are the modules under `src/app` (`app.x.y`) and under `tests` (`tests.unit.x`). A node
refers to another when it imports it (absolute or relative, `import` or `from`), when its text names it (`app.x.y`,
as `importlib`, `-m` and `monkeypatch.setattr("app.x.y...")` do), or when it names its file (`src/app/x/y.py`). A
reference to `app.x.y` refers to its packages `app.x` and `app` too. A staged module reaches every test file
(`tests/**/test_*.py`) whose references lead to it, through any chain of modules and test helpers; a staged test
reaches itself.

FAILS CLOSED (`ALL`), because a narrower run that misses a test is the defect this control exists to prevent:
- a staged path outside `src/app/**.py` and `tests/**.py` -- a script, data, a fixture, `ios/`, a gate, a lock, the
  Makefile, a hook -- unless it is a Markdown document outside the code directories, which reaches no test;
- a conftest (it reaches every test under it);
- a staged module that is gone (deleted, renamed) or that no test reaches;
- nothing staged at all, a file it cannot parse, or an empty set of nodes.
What it cannot see -- a test that reads a data file a module writes, or reaches a module only through a running
server -- is found by `make gate` before the push and by CI, which run everything (D-264 clause 3).
"""

from __future__ import annotations

import argparse
import ast
import re
import subprocess
import sys
from pathlib import Path

ALL = "ALL"
#: Directories whose Markdown is code (`scripts/commit_gate.py`'s CODE_DIRS): a document there is not docs-only.
CODE_DIRS = ("src/", "tests/", "ios/", "scripts/", "conformance/", ".claude/", ".githooks/", ".github/")
_NAME = r"[A-Za-z_][A-Za-z0-9_]*"
MODULE_MENTION = re.compile(rf"\b(?:app|tests)(?:\.{_NAME})+")
PATH_MENTION = re.compile(rf"\bsrc/(app(?:/{_NAME})+)\.py\b")


class Unmapped(Exception):
    """A staged path, or the tree, this cannot map: the caller prints ALL."""


def module_of(rel: Path) -> str:
    parts = list(rel.with_suffix("").parts)
    if parts[0] == "src":
        parts = parts[1:]
    if parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts)


def nodes(root: Path) -> dict[str, Path]:
    """Every module under src/app and tests, by dotted name, to its path relative to `root`."""
    found: dict[str, Path] = {}
    for base in (root / "src" / "app", root / "tests"):
        for path in sorted(base.rglob("*.py")):
            rel = path.relative_to(root)
            if "__pycache__" not in rel.parts:
                found[module_of(rel)] = rel
    if not found:
        raise Unmapped("no module under src/app or tests")
    return found


def _with_packages(name: str) -> set[str]:
    parts = name.split(".")
    return {".".join(parts[:i]) for i in range(1, len(parts) + 1)}


def references(root: Path, rel: Path, module: str, known: set[str]) -> set[str]:
    """The known modules `rel` refers to, its own packages' imports included."""
    text = (root / rel).read_text(encoding="utf-8", errors="replace")
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError) as exc:
        raise Unmapped(f"{rel} does not parse: {exc}") from exc
    package = module if rel.name == "__init__.py" else module.rpartition(".")[0]
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                anchor = package.split(".")
                anchor = anchor[: len(anchor) - (node.level - 1)] if node.level > 1 else anchor
                base = ".".join([*anchor, node.module] if node.module else anchor)
            else:
                base = node.module or ""
            names.add(base)
            names.update(f"{base}.{alias.name}" for alias in node.names)
    names.update(MODULE_MENTION.findall(text))
    names.update(match.replace("/", ".") for match in PATH_MENTION.findall(text))
    reached: set[str] = set()
    for name in names:
        reached |= _with_packages(name)
    return (reached & known) - {module}


def staged_modules(root: Path, paths: list[str]) -> set[str]:
    """The modules `paths` stage; Markdown documents outside the code directories are left out."""
    if not paths:
        raise Unmapped("nothing is staged")
    staged: set[str] = set()
    for raw in paths:
        if raw.endswith(".md") and not raw.startswith(CODE_DIRS):
            continue
        rel = Path(raw)
        if rel.suffix != ".py" or not raw.startswith(("src/app/", "tests/")):
            raise Unmapped(f"{raw} is outside src/app and tests")
        if rel.name == "conftest.py":
            raise Unmapped(f"{raw} is a conftest")
        if not (root / rel).is_file():
            raise Unmapped(f"{raw} is gone from the tree")
        staged.add(module_of(rel))
    return staged


def reached_from(start: str, importers: dict[str, set[str]]) -> set[str]:
    """Every node whose references lead to `start`, `start` included."""
    seen, queue = {start}, [start]
    while queue:
        for importer in importers[queue.pop()]:
            if importer not in seen:
                seen.add(importer)
                queue.append(importer)
    return seen


def select(root: Path, paths: list[str]) -> list[str]:
    """The test files `paths` reach, sorted; [] for documents only. Raises Unmapped when anything cannot be mapped."""
    staged = staged_modules(root, paths)
    if not staged:
        return []
    known = nodes(root)
    importers: dict[str, set[str]] = {name: set() for name in known}
    for name, rel in known.items():
        for target in references(root, rel, name, set(known)):
            importers[target].add(name)
    chosen: set[str] = set()
    for start in sorted(staged):
        if start not in known:
            raise Unmapped(f"{start} is not a module under src/app or tests")
        tests = {name for name in reached_from(start, importers)
                 if known[name].name.startswith("test_") and known[name].parts[0] == "tests"}
        if not tests:
            raise Unmapped(f"no test reaches {start}")
        chosen |= tests
    return sorted(str(known[name]) for name in chosen)


def staged_paths() -> list[str]:
    listed = subprocess.run(["git", "diff", "--cached", "--name-only", "--no-renames", "-z"],  # noqa: S607
                            capture_output=True, text=True, check=True)
    return [p for p in listed.stdout.split("\0") if p]


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="changed_tests", description="the tests a commit's staged files reach")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="the tree to read (default: here)")
    parser.add_argument("paths", nargs="*", help="the staged paths (default: the index)")
    args = parser.parse_args(argv)
    try:
        chosen = select(args.root, args.paths if args.paths else staged_paths())
    except Unmapped as why:
        print(f"changed_tests: {why}: the whole suite runs", file=sys.stderr)
        print(ALL)
        return 0
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"changed_tests: cannot run: {exc}", file=sys.stderr)
        return 2
    print(" ".join(chosen))
    print(f"changed_tests: {len(chosen)} test file(s) reached", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
