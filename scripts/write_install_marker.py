#!/usr/bin/env python3
"""Write `.gp/installed`: which DevFlow version this tree installed, and when.

The version is read from `.devflow-version`, the one file that states it; a harvest reads the marker instead of
guessing from the documents. Exit: 0 written · 1 no `.devflow-version`.
"""
import pathlib
import sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main() -> int:
    source = ROOT / ".devflow-version"
    if not source.is_file():
        print("install marker: no .devflow-version -- nothing to record", file=sys.stderr)
        return 1
    version = source.read_text(encoding="utf-8").strip()
    marker = ROOT / ".gp" / "installed"
    marker.parent.mkdir(exist_ok=True)
    old = marker.read_text(encoding="utf-8") if marker.is_file() else ""
    if f"gp_version: {version}\n" in old:
        return 0
    marker.write_text(
        "# Written by `make install`. Do not edit by hand -- it records what was installed.\n"
        f"gp_version: {version}\ninstalled_on: {date.today().isoformat()}\n",
        encoding="utf-8",
    )
    print(f"install marker: .gp/installed -> {version}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
