#!/usr/bin/env python3
"""The tests a code commit's staged files reach, for `make check-commit` (D-264, #660); `ALL` when it cannot tell.

    python3 scripts/changed_tests.py [--root DIR] [--paths-file FILE] [PATH...]   # default: the index's staged paths

Prints the test files, space-separated, that the staged paths reach; nothing when they reach none (Markdown
documents only); or `ALL`, and `make check-commit` then runs the whole of `check-fast`. Exit 0, or 2 when it
cannot run, which `check-commit` also reads as `ALL`.

WHAT REACHES WHAT. The nodes are the modules under `src/app` (`app.x.y`) and under `tests` (`tests.unit.x`). A node
refers to another when it imports it (absolute or relative, `import` or `from`), when its text names it (`app.x.y`,
as `importlib`, `-m` and `monkeypatch.setattr("app.x.y...")` do), or when it names its file (`src/app/x/y.py`). A
reference to `app.x.y` refers to its packages `app.x` and `app` too. A staged module reaches every test file
(`tests/**/test_*.py`) whose references lead to it, through any chain of modules and test helpers; a staged test
reaches itself. The tests `docs/security-invariants.md` cites run on every code commit, whatever it stages: several
read the source tree as text (a sink, an opener, a route), which no import shows (the D-264 review's M2).

WHICH PATHS. `--paths-file` names a file of NUL-separated paths: `.githooks/commit-msg` writes the index's staged
paths there before it clears `GIT_INDEX_FILE`, so `git commit -a` and `-o` are read as git commits them (the
review's M1), and `.githooks/post-rewrite` writes an amended commit's paths against its parent. Without it, the
index git reports here.

FAILS CLOSED (`ALL`), because a narrower run that misses a test is the defect this control exists to prevent:
- a staged path outside `src/app/**.py` and `tests/**.py` -- a script, data, a fixture, `ios/`, a gate, a lock, the
  Makefile, a hook -- unless it is a Markdown document outside the code directories, which reaches no test;
- a conftest, or a test helper a conftest reaches (`tests/conftest.py` imports `tests.skips`, which every test runs
  under; the review's M3). A module under `src/app` the conftest imports (it patches the network guards in
  `app.workflows.build` and `refresh`) is not: every module reaches the conftest through `build`, so that rule would
  run everything on every commit; the tests that import the module run, and the push runs the rest;
- a staged module that is gone (deleted, renamed) or that no test reaches;
- nothing staged at all, a file it cannot parse, or an empty set of nodes;
- no `docs/security-invariants.md`, one that cites no test that exists, or one that is staged (the review's M5).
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
#: The security-invariant register: its cited tests run on every code commit, and staging it runs everything.
REGISTER = "docs/security-invariants.md"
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
        if raw == REGISTER:
            raise Unmapped(f"{REGISTER} is staged: which tests are invariants changes")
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
        reached = reached_from(start, importers)
        if start.startswith("tests") and any(known[name].name == "conftest.py" for name in reached):
            raise Unmapped(f"a conftest reaches {start}")
        tests = {name for name in reached if known[name].name.startswith("test_") and known[name].parts[0] == "tests"}
        if not tests:
            raise Unmapped(f"no test reaches {start}")
        chosen |= tests
    return sorted({str(known[name]) for name in chosen} | invariant_tests(root))


def invariant_tests(root: Path) -> set[str]:
    """The test files `docs/security-invariants.md` cites; Unmapped when there is no register or it cites none that
    exists (the D-264 review's M5: a commit must not pass with no invariant test run)."""
    register = root / REGISTER
    if not register.is_file():
        raise Unmapped(f"{REGISTER} is missing")
    cited = re.findall(r"\btests/[A-Za-z0-9_/]+\.py\b", register.read_text(encoding="utf-8", errors="replace"))
    found = {path for path in cited if (root / path).is_file()}
    if not found:
        raise Unmapped(f"{REGISTER} cites no test that exists")
    return found


def staged_paths() -> list[str]:
    listed = subprocess.run(["git", "diff", "--cached", "--name-only", "--no-renames", "-z"],  # noqa: S607
                            capture_output=True, text=True, check=True)
    return [p for p in listed.stdout.split("\0") if p]


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="changed_tests", description="the tests a commit's staged files reach")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="the tree to read (default: here)")
    parser.add_argument("--paths-file", type=Path, help="a file of NUL-separated paths, in place of the index")
    parser.add_argument("paths", nargs="*", help="the staged paths (default: the index)")
    args = parser.parse_args(argv)
    try:
        if args.paths_file is not None:
            listed = args.paths_file.read_text(encoding="utf-8", errors="surrogateescape")
            paths = [p for p in listed.split("\0") if p]
        else:
            paths = args.paths if args.paths else staged_paths()
        chosen = select(args.root, paths)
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
