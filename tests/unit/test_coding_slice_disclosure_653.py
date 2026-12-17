"""D-262 (#653), the release security delta of 2026-12-18: `coding` ranks on an Arena slice, so its disclosure
travels the slice path.

Before D-262 `coding`'s primary was `swebench`, a remote source whose failure reached
`build.py:_surfaces_left_without_evidence` through `_ingest_sources`. Its primary is now `arena_text_coding`, one
slice of Arena's `text` download, which fails per board through `_ingest_slices`. The pieces were held apart (a
failed download names each slice, `test_build_slices.py`; a slice's name names its surface, `test_categories.py`);
this holds the chain through `build()`, the entry point the refresh runs.
"""

from __future__ import annotations

import pytest

from app.clients.arena_slices import ARENA_SLICES
from app.clients.fakes import fake_slice_client
from app.workflows import build as build_mod
from app.workflows.build import build
from app.workflows.categories import CATEGORIES
from app.workflows.schema import connect

from .test_build import PLANS_YAML, ROSTERS_YAML, _sources

CODING = next(s for s in ARENA_SLICES if s.source_name == CATEGORIES["coding"].primary_source)


@pytest.mark.slices
def test_a_failed_coding_slice_makes_the_build_name_coding_as_blind(monkeypatch: pytest.MonkeyPatch) -> None:
    """Arena's `text` download fails with no last good data to carry: the build must name `coding` as a surface
    that has no primary evidence and must disclose it, not leave it to an operator line about a slice."""
    monkeypatch.setattr(build_mod, "ARENA_SLICES", (CODING,))
    monkeypatch.setattr(build_mod, "ARENA_SLICE_CLIENT", fake_slice_client({"text": None}))
    conn = connect(":memory:")
    try:
        report = build(conn, plans_yaml=PLANS_YAML, rosters_yaml=ROSTERS_YAML, sources=_sources(), minimum_models=2)
    finally:
        conn.close()
    named = [action for action in report.required_operator_actions if action.startswith(f"{CODING.source_name} ")]
    assert named, f"a failed coding slice left no operator action: {report.required_operator_actions}"
    assert any("must disclose it rather than answer: coding (" in action for action in named), named
