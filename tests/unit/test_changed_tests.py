"""D-264 (#660): `scripts/changed_tests.py` names the tests a code commit's staged files reach, or `ALL`.

`make check-commit` runs those tests in place of the whole suite, so the derivation is a control: it must reach every
test that imports a staged module, directly or through another module or a test helper, and it must fail CLOSED --
`ALL` -- on anything it cannot map: a path outside `src/app` and `tests`, a conftest, a deleted module, a module no
test reaches. A Markdown document reaches no test.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "changed_tests.py"
TREE = {
    "src/app/__init__.py": "",
    "src/app/a.py": "from app import b\n",
    "src/app/b.py": "VALUE = 1\n",
    "src/app/lonely.py": "X = 2\n",
    "src/app/pkg/__init__.py": "",
    "src/app/pkg/c.py": "import app.b\n",
    "tests/__init__.py": "",
    "tests/conftest.py": "from tests import skips\n",
    "tests/unit/__init__.py": "",
    "tests/unit/helper.py": "from app.pkg.c import *\n",
    "tests/unit/test_a.py": "from app import a\n",
    "tests/unit/test_via_helper.py": "from .helper import *\n",
    "tests/unit/test_named.py": "MODULE = 'app.pkg.c'\n",
    "tests/unit/test_other.py": "import json\n",
    # The review's M3: a module a conftest imports reaches every test, as `tests/conftest.py` imports `tests.skips`.
    "tests/skips.py": "from app import b\n",
    "tests/unit/test_skips_user.py": "from tests import skips\n",
    # The review's M2: the register's cited tests run on every code commit; one cited file exists, one does not.
    "docs/security-invariants.md": "| INV-1 | `tests/unit/test_cited.py::test_x` `tests/unit/test_gone.py::test_y` |\n",
    "tests/unit/test_cited.py": "import json\n",
    # A conftest a test names: without its own rule it would reach that one test, not every test under it.
    "tests/unit/test_uses_conftest.py": "from tests.conftest import *\n",
}


def _run(root: Path, *paths: str) -> tuple[str, int]:
    done = subprocess.run([sys.executable, "-B", str(SCRIPT), "--root", str(root), *paths],
                          capture_output=True, text=True, check=False)
    return done.stdout.strip(), done.returncode


@pytest.fixture
def tree(tmp_path: Path) -> Path:
    for name, text in TREE.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text, encoding="utf-8")
    return tmp_path


def test_a_module_reaches_the_tests_that_import_it_directly_through_modules_and_through_helpers(tree: Path) -> None:
    out, code = _run(tree, "src/app/pkg/c.py")
    assert code == 0
    assert set(out.split()) == {"tests/unit/test_via_helper.py", "tests/unit/test_named.py", "tests/unit/test_cited.py"}


def test_a_staged_test_runs_itself(tree: Path) -> None:
    assert set(_run(tree, "tests/unit/test_other.py")[0].split()) == {"tests/unit/test_other.py",
                                                                      "tests/unit/test_cited.py"}


@pytest.mark.parametrize("path", ["src/app/lonely.py", "Makefile", "tests/conftest.py", "data/x.yaml",
                                  "scripts/x.py", ".claude/settings.json", "ios/x.swift", "src/app/gone.py",
                                  "tests/fixtures/x.json", "pyproject.toml"])
def test_what_it_cannot_map_runs_everything(tree: Path, path: str) -> None:
    """A module no test reaches, a path outside src/app and tests, a conftest, a deleted module: ALL."""
    assert _run(tree, "src/app/pkg/c.py", path) == ("ALL", 0)


def test_a_document_reaches_no_test(tree: Path) -> None:
    assert _run(tree, "docs/notes.md") == ("", 0)
    assert set(_run(tree, "docs/notes.md", "src/app/a.py")[0].split()) == {"tests/unit/test_a.py",
                                                                           "tests/unit/test_cited.py"}


def test_on_this_repository_a_module_reaches_its_own_tests_and_not_an_unrelated_one() -> None:
    root = SCRIPT.parents[1]
    out, code = _run(root, "src/app/workflows/families.py")
    assert code == 0 and out != "ALL"
    selected = set(out.split())
    assert {"tests/unit/test_families.py", "tests/unit/test_coding_family_649.py"} <= selected
    assert "tests/unit/test_c2b_counter.py" not in selected


def test_a_test_helper_a_conftest_reaches_runs_everything(tree: Path) -> None:
    """The review's M3: `tests/skips.py`, which the conftest imports, applies to every test. A module under src/app
    the conftest imports is judged by the tests that import it (the conftest patches `build` and `refresh`, which
    every module reaches)."""
    assert _run(tree, "tests/skips.py") == ("ALL", 0)
    assert set(_run(tree, "src/app/b.py")[0].split()) == {
        "tests/unit/test_a.py", "tests/unit/test_via_helper.py", "tests/unit/test_named.py",
        "tests/unit/test_skips_user.py", "tests/unit/test_uses_conftest.py", "tests/unit/test_cited.py"}


def test_the_paths_file_is_read_in_place_of_the_index(tree: Path) -> None:
    """The review's M1: the hook writes the staged paths, NUL-separated, before it clears `GIT_INDEX_FILE`."""
    listed = tree / "paths"
    listed.write_bytes(b"src/app/pkg/c.py\0docs/notes.md\0")
    done = subprocess.run([sys.executable, "-B", str(SCRIPT), "--root", str(tree), "--paths-file", str(listed)],
                          capture_output=True, text=True, check=False)
    assert set(done.stdout.split()) == {"tests/unit/test_via_helper.py", "tests/unit/test_named.py",
                                        "tests/unit/test_cited.py"}


def test_without_a_register_of_cited_tests_everything_runs(tree: Path) -> None:
    """The D-264 review's M5: no register, one citing no test that exists, or a staged one: ALL."""
    assert _run(tree, "docs/security-invariants.md", "src/app/pkg/c.py") == ("ALL", 0)
    (tree / "docs" / "security-invariants.md").write_text("| INV-1 | `tests/unit/test_gone.py::test_y` |\n",
                                                           encoding="utf-8")
    assert _run(tree, "src/app/pkg/c.py") == ("ALL", 0)
    (tree / "docs" / "security-invariants.md").unlink()
    assert _run(tree, "src/app/pkg/c.py") == ("ALL", 0)



def test_an_empty_index_and_an_unparseable_file_run_everything(tree: Path) -> None:
    """D-264 clause 2, fail closed: nothing staged, or a staged or referenced file the script cannot parse, is `ALL`
    (a silent empty selection would run no test at the commit)."""
    listed = tree / "paths"
    listed.write_bytes(b"")
    done = subprocess.run([sys.executable, "-B", str(SCRIPT), "--root", str(tree), "--paths-file", str(listed)],
                          capture_output=True, text=True, check=False)
    assert (done.stdout.strip(), done.returncode) == ("ALL", 0)
    (tree / "src" / "app" / "b.py").write_text("def broken(:\n", encoding="utf-8")
    assert _run(tree, "src/app/a.py") == ("ALL", 0)
