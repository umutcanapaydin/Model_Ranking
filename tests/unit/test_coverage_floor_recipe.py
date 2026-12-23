"""W-041's per-module coverage floor fails `make test` when it fails.

Kept from `test_wave_check_versions.py` when the DevFlow v8.0 upgrade (D-266) deleted the wave checks that file
tested; this test reads only the Makefile.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_the_coverage_floor_failing_fails_make_test() -> None:
    """v6.6 upgrade review NIT-3: a `-` prefix on the floor's recipe line makes make ignore its
    exit status, and W-041 would pass while failing."""
    makefile = (ROOT / "Makefile").read_text(encoding="utf-8")
    recipe = makefile.split("\ntest: ", 1)[1].split("\n\n", 1)[0]
    floor = next(line for line in recipe.splitlines() if "module_coverage_floor.py" in line)
    assert not floor.lstrip("\t").startswith(("-", "@-")), floor
