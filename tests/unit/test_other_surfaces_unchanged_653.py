"""#653, D-262: the release Tester's delta 2026-12-18. Criteria 2 and 3: no other surface's spec or family changes, and the
two boards `coding` leaves (SWE-bench Verified, Aider polyglot) are still published on `/v1/boards`.

The snapshot below is every non-coding surface's spec and family as the tree stood at `c24b93a`, before D-262.
"""

from __future__ import annotations

import pathlib

import pytest
from fastapi.testclient import TestClient

from app.workflows.categories import CATEGORIES
from app.workflows.families import FAMILIES

# (surface, primary_source, primary_benchmark, metric, score_unit, secondary_benchmark, value_window, close_call, family)
BEFORE = (
    ("assistant", "arena", "Arena text", "elo", "Elo", None, 30.0, 8.0, ("arena",)),
    ("agentic-coding", "arena_agent", "Agent Arena", "ips", "IPS points", "Terminal-Bench 4.1", 5.8, 1.5,  # D-265 (#651)
     ("arena_agent", "terminalbench_4_1", "datacurve_deepswe")),
    ("everyday", "epoch_eci", "Epoch Capabilities Index", "ECI", "ECI", "MMLU", 3.0, 0.5,
     ("epoch_eci", "arena", "epoch_mmlu", "livebench", "simplebench")),
    ("expert", "epoch_gpqa", "GPQA Diamond", "% correct", "points", None, 5.0, 5.0,
     ("epoch_gpqa", "arena_text_expert", "epoch_mmlu")),
    ("mathematics", "epoch_aime", "AIME (mock)", "% correct", "points", None, 10.0, 9.5,
     ("epoch_aime", "epoch_frontiermath", "epoch_frontiermath_t4", "arena_text_math")),
    ("computer-use", "terminalbench_4_1", "Terminal-Bench 4.1", "% resolved", "points", None, 10.0, 3.2,  # D-263 (#654)
     ("terminalbench_4_1", "osworld_verified", "arena_agent")),
    ("abstract", "arc_agi_2", "ARC-AGI-2 (public eval)", "% correct", "points", None, 9.5, 8.8,
     ("arc_agi_2", "epoch_chess", "epoch_mystery")),
    ("web-dev", "arena_webdev", "Arena WebDev", "elo", "Elo", None, 37.3, 9.3, ("arena_webdev", "arena_text_coding")),
    ("document", "arena_document", "Arena document", "elo", "Elo", None, 35.0, 8.7,
     ("arena_document", "arena_text_longer_query")),
    ("factuality", "arena_factuality", "Arena factuality", "elo", "Elo", None, 20.0, 4.0,
     ("arena_factuality", "epoch_simpleqa")),
    ("vision", "arena_vision", "Arena vision", "elo", "Elo", None, 31.2, 7.8, ("arena_vision",)),
    ("search", "arena_search", "Arena search", "elo", "Elo", None, 25.9, 6.5, ("arena_search",)),
    ("search_factuality", "arena_search_factuality", "Arena search factuality", "elo", "Elo", None, 19.5, 4.9,
     ("arena_search_factuality",)),
    ("text_to_image", "arena_text_to_image", "Arena text-to-image", "elo", "Elo", None, None, 3.8,
     ("arena_text_to_image",)),
    ("image_edit", "arena_image_edit", "Arena image edit", "elo", "Elo", None, None, 3.4, ("arena_image_edit",)),
    ("text_to_video", "arena_text_to_video", "Arena text-to-video", "elo", "Elo", None, None, 12.3,
     ("arena_text_to_video",)),
    ("image_to_video", "arena_image_to_video", "Arena image-to-video", "elo", "Elo", None, None, 9.9,
     ("arena_image_to_video",)),
    ("video_edit", "arena_video_edit", "Arena video edit", "elo", "Elo", None, None, 16.3, ("arena_video_edit",)),
)


def test_every_other_surface_keeps_its_spec_and_family() -> None:
    """covers #653 criterion 3: D-262 moved `coding` and nothing else. D-268 (#615) later adds `long-tasks` back,
    a surface of its own that moves none of these."""
    assert set(CATEGORIES) == {row[0] for row in BEFORE} | {"coding", "long-tasks"}
    for surface, source, benchmark, metric, unit, second, window, close, family in BEFORE:
        spec = CATEGORIES[surface]
        assert (spec.primary_source, spec.primary_benchmark, spec.metric, spec.score_unit, spec.secondary_benchmark,
                spec.value_window, spec.close_call) == (source, benchmark, metric, unit, second, window, close), surface
        assert FAMILIES.get(surface) == family, surface


def test_swe_bench_is_still_published_on_boards(tmp_path: pathlib.Path,
                                                           monkeypatch: pytest.MonkeyPatch) -> None:
    """covers #653 criterion 2: out of every family, still a published board (D-262 clause 2). The seed holds no Aider rows, so Aider is held only by its OUTSIDE_FAMILIES entry (test_coding_cards_653)."""
    from app.adapter import main as adapter

    from .test_api_v1 import _seeded_db

    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    ids = {b["id"] for b in TestClient(adapter.app).get("/v1/boards").json()["boards"]}
    assert {"swebench", "arena_text_coding"} <= ids
