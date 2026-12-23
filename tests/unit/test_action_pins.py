"""INV-14: every GitHub Action this repository runs is pinned to a commit SHA, not a tag.

A tag is mutable by whoever owns the action's repository. The nightly workflow builds and deploys the hosted
engine with this repository's Fly token, and CI runs the secret scanner: an action whose tag is moved runs the new
code there. v7 checked this in `conformance/test-action-pins.py`, which DevFlow v8.0 deleted; the invariant
protects what reaches users, so it stays, here (D-266 as amended). `bash scripts/pin-actions.sh` pins every
reference."""

from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
USES = re.compile(r"^\s*(?:-\s*)?uses:\s*['\"]?([^'\"\s#]+)")
SHA = re.compile(r"[0-9a-f]{40}")


def _references() -> list[tuple[str, str]]:
    found = []
    for workflow in sorted((ROOT / ".github" / "workflows").glob("*.y*ml")):
        for number, line in enumerate(workflow.read_text(encoding="utf-8").splitlines(), 1):
            if match := USES.match(line):
                found.append((f"{workflow.name}:{number}", match.group(1)))
    return found


def test_the_workflows_use_actions_at_all() -> None:
    """The check below passes on nothing; this keeps it from passing because it read nothing."""
    assert len(_references()) >= 5


def test_every_action_is_pinned_to_a_commit_sha() -> None:
    unpinned = [
        f"{where} {ref}" for where, ref in _references()
        if not ref.startswith("./") and not SHA.fullmatch(ref.rpartition("@")[2])
    ]
    assert not unpinned, f"pin with `bash scripts/pin-actions.sh`: {unpinned}"


def test_a_tag_reference_is_caught() -> None:
    line = "      - uses: actions/checkout@v4"
    match = USES.match(line)
    assert match is not None and not SHA.fullmatch(match.group(1).rpartition("@")[2])
