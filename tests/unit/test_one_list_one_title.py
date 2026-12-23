"""D-267 (the owner's request, 2026-12-23): the reader never sees the same list under two titles.

The phone draws a surface's list from its family of boards, every board counting the same (D-188 clause 4). On the
night of 2026-12-23, `coding` and `web-dev` were served the same two boards, and `agentic-coding` and `computer-use`
the same two (OSWorld-Verified, computer-use's own board, older than 90 days, D-260): build 9 showed the same top 10
under two titles twice. `/v1/categories` now lists a surface only when its family as served is not the same set of
boards as a surface listed before it in the engine's order. `/v1/recommendations` still answers every surface.
"""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app.workflows.categories import CATEGORIES
from app.workflows.families import LedFamily


def _led(**families: tuple[str, ...]) -> dict[str, LedFamily]:
    return {surface: LedFamily(boards, None) for surface, boards in families.items()}


def test_a_surface_with_the_same_boards_as_an_earlier_one_is_not_listed() -> None:
    from app.adapter.main import _listed

    led = _led(**{"coding": ("arena_text_coding", "arena_webdev"), "web-dev": ("arena_webdev", "arena_text_coding"),
                  "agentic-coding": ("arena_agent", "terminalbench_4_1"),
                  "computer-use": ("terminalbench_4_1", "arena_agent")})
    listed = [spec.id for spec in _listed(led)]
    assert "coding" in listed and "agentic-coding" in listed
    assert "web-dev" not in listed and "computer-use" not in listed
    assert len(listed) == len(CATEGORIES) - 2


def test_a_surface_comes_back_when_its_own_board_is_fresh_again() -> None:
    """OSWorld-Verified publishing again puts it back in computer-use's family: the list differs, so it is listed."""
    from app.adapter.main import _listed

    led = _led(**{"agentic-coding": ("arena_agent", "terminalbench_4_1"),
                  "computer-use": ("terminalbench_4_1", "osworld_verified", "arena_agent")})
    assert "computer-use" in [spec.id for spec in _listed(led)]


@pytest.mark.artifact
def test_the_served_categories_never_share_a_family(monkeypatch: pytest.MonkeyPatch) -> None:
    from app.adapter import main as adapter

    monkeypatch.setenv("MODEL_RANKING_DB", "advisor.db")
    client = TestClient(adapter.app)
    categories = client.get("/v1/categories").json()["categories"]
    families = [frozenset(category["boards"]) for category in categories]
    assert len(families) == len(set(families)), [c["id"] for c in categories]
    for task in ("web-dev", "computer-use"):
        assert client.get("/v1/recommendations", params={"task": task, "budget": "unlimited"}).status_code == 200


@pytest.mark.artifact
def test_on_the_served_artifact_only_the_two_repeats_are_unlisted(monkeypatch: pytest.MonkeyPatch) -> None:
    """D-267 acceptance on last night's artifact: web-dev and computer-use leave; coding and agentic-coding stay;
    every other surface is still listed with the same fields (a rule that dropped one more would stay green on
    the no-shared-family test above)."""
    from app.adapter import main as adapter

    monkeypatch.setenv("MODEL_RANKING_DB", "advisor.db")
    categories = TestClient(adapter.app).get("/v1/categories").json()["categories"]
    listed = [category["id"] for category in categories]
    assert listed == [surface for surface in CATEGORIES if surface not in {"web-dev", "computer-use"}]
    assert {"coding", "agentic-coding"} <= set(listed)
    assert all(set(category) == set(categories[0]) for category in categories)
