"""#137: the skips CI will take, counted before a push.

`docs/skip-budget.txt` is checked by CI's test job (`scripts/coverage_floor.py --junit`). The owner's
Mac has the built `advisor.db` and Xcode, so it skips 25 tests where CI skips 81, and `make check-fast`
could not see a raise: three times in M18 and once in M19-W2 a PR opened red on it. The local check
derives CI's count from the tests' own `needs` markers, not from a second list, and compares it with
the budget.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


def _derive(*paths: str) -> subprocess.CompletedProcess[str]:
    env = {k: v for k, v in os.environ.items() if k != "MODEL_RANKING_REQUIRE_ARTIFACT"}
    return subprocess.run([sys.executable, "-B", "scripts/coverage_floor.py", "--derive", *paths],
                          cwd=ROOT, capture_output=True, text=True, timeout=600, env=env, check=False)


#: A skip outside the `needs` marker: the local check could not count it (the meta-rule that keeps
#: the derivation whole). Spelled so that this line is not one.
RAW_SKIP = re.compile(r"\bpytest\.(?:skip\(|xfail\(|mark\.(?:skip(?:if)?|xfail)\b|importorskip\()"
                      r"|\bunittest\.(?:skip\w*\b|SkipTest\b)|\.skipTest\(|\bfrom\s+pytest\s+import\b[^\n]*\b(?:skip|mark|xfail)\b"
                      # The W3 Tester's M4: an aliased import, the skip's exception, pytest's own module.
                      r"|\bimport\s+pytest\s+as\b|\bskip\.Exception\b|\b_pytest\.outcomes\b")


@pytest.mark.needs("git")
def test_every_skip_goes_through_a_needs_marker() -> None:
    """#137: a raw skip call, a `skipif` mark or an `importorskip` skips in CI where the local check
    cannot see it, so the count would be short. Only the plugin that applies the markers may skip."""
    tracked = subprocess.run(["git", "ls-files", "tests"], cwd=ROOT, capture_output=True, text=True,
                             check=True).stdout.split()
    files = [ROOT / name for name in tracked if name.endswith(".py") and name != "tests/skips.py"]
    assert files, "no test files listed; this check would pass vacuously"
    raw = [f"{path.relative_to(ROOT)}:{number}"
           for path in files
           for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1)
           if RAW_SKIP.search(line)]
    assert not raw, f"a skip the local count cannot see; use @pytest.mark.needs(...): {raw}"


def test_every_spelling_of_a_skip_is_refused() -> None:
    """The W3 review's M1: `xfail`, `unittest`'s skips and an imported `skip` or `mark` slipped past the
    pattern, and CI's report counts each as a skip."""
    py, ut = "pytest" + ".", "unittest" + "."  # so that this file's own lines are none of them
    spellings = [py + "xfail('x')", "@" + py + "mark.xfail(reason='x')", "@" + ut + "skip('x')",
                 "@" + ut + "skipIf(True, 'x')", "self." + "skipTest('x')", "from pytest " + "import skip",
                 "from pytest " + "import mark", "from pytest " + "import xfail", "raise " + ut + "SkipTest('x')"]
    assert [line for line in spellings if not RAW_SKIP.search(line)] == []


def test_more_skip_shapes_are_refused() -> None:
    """The W3 Tester's M4: an aliased import, the skip's own exception and pytest's private outcomes
    module each skipped where the scan and `--derive` could not see it. (Spelled in pieces, so that
    this file's own lines are none of them.)"""
    py, exc, out = "pytest", "skip" + ".Exception", "_pytest" + ".outcomes"
    spellings = ["import " + py + " as pt", "raise " + py + "." + exc + "('x')", "from " + out + " import skip",
                 out + ".skip('x')"]
    assert [line for line in spellings if not RAW_SKIP.search(line)] == []


def test_an_empty_parametrize_fails_collection(tmp_path: Path) -> None:
    """The W3 Tester's M4: `parametrize` with no cases skips, and CI counts it; the suite's settings now
    make it a collection error instead (`empty_parameter_set_mark`)."""
    probe = tmp_path / "test_empty_probe.py"
    probe.write_text("import pytest\n\n\n@pytest.mark.parametrize('x', [])\ndef test_x(x: int) -> None:\n    assert x\n",
                     encoding="utf-8")
    # `-c`: the suite's own settings, which a file outside the repository would not otherwise read.
    run = subprocess.run([sys.executable, "-m", "pytest", "-c", str(ROOT / "pyproject.toml"), "--collect-only", "-q",
                          "--no-cov", "-p", "no:cacheprovider", f"--junitxml={tmp_path / 'j.xml'}", str(probe)],
                         cwd=ROOT, capture_output=True, text=True, timeout=120, check=False)
    assert run.returncode != 0, run.stdout
