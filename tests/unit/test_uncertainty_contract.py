"""M13-W2: the facts a client needs in order to stop overstating, published under D-138.

REQ-UNC-001 needs the margin inside which the engine calls two models indistinguishable. REQ-UNC-002
needs the age of the second board that decides whether a pick counts as measured twice. REQ-UNC-003
needs an undated benchmark NAMED rather than described. The engine decided the first two and published
neither, so no client could render them without inventing them.

Each test here is written so that serving the WRONG number fails it, not merely serving none: a
margin that did not reproduce the engine's own `close_call` decision would be a second account of
one threshold, published somewhere new.
"""

from __future__ import annotations

import dataclasses
import sqlite3
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.adapter import main as adapter
from app.workflows.categories import CATEGORIES
from app.workflows.rank import category_ranking
from app.workflows.recommend import pareto_frontier, secondary_age_days

from .agentic_board import pin_agentic_to_deepswe
from .coding_board import pin_coding_to_swe_bench
from .test_api_v1 import _seeded_db


@pytest.fixture(autouse=True)
def _coding_on_swe_bench(monkeypatch: pytest.MonkeyPatch) -> None:
    """D-262 (#653): this file tests the uncertainty contract on SWE-bench Verified, `coding`'s board before D-262."""
    pin_coding_to_swe_bench(monkeypatch)


@pytest.fixture()
def seeded(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    db = tmp_path / "seeded.db"
    _seeded_db(db)
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    return db


def _served_categories() -> dict[str, dict]:
    response = TestClient(adapter.app).get("/v1/categories")
    assert response.status_code == 200
    return {entry["id"]: entry for entry in response.json()["categories"]}


def _raw_frontier_gap(db: Path, surface: str) -> float:
    """The gap the engine's `close_call` is decided on: RAW scores, frontier leader to runner-up."""
    conn = adapter.open_readonly(db)
    try:
        frontier = pareto_frontier(category_ranking(conn, CATEGORIES[surface]))
    finally:
        conn.close()
    assert len(frontier) > 1, "fixture assumption: a close call needs a runner-up on the frontier"
    return frontier[0].score - frontier[1].score


@pytest.mark.parametrize("side", ["inside", "outside"])
def test_the_served_margin_reproduces_the_engines_own_close_call_decision(
    seeded: Path, monkeypatch: pytest.MonkeyPatch, side: str
) -> None:
    """REQ-UNC-001, D-138: the margin a client bands with is the one the engine decides with.

    Both directions, because each catches a different wrong number. With the margin just above the
    real gap the engine declares a close call; with it just below, it does not. A route serving any
    other constant (`value_window` is the nearest wrong one) reproduces at most one of the two.
    """
    gap = _raw_frontier_gap(seeded, "coding")
    assert gap > 0.1, f"fixture assumption: the gap ({gap}) must leave room either side of it"
    margin = gap + 0.05 if side == "inside" else gap - 0.05
    monkeypatch.setitem(
        CATEGORIES, "coding", dataclasses.replace(CATEGORIES["coding"], close_call=margin)
    )

    served = _served_categories()["coding"]["close_call_margin"]
    body = TestClient(adapter.app).get("/v1/recommendations", params={"task": "coding"}).json()
    answer = next(a for a in body["answers"] if a["surface"] == "coding")

    assert (answer["close_call"] is not None) == (side == "inside"), "the fixture did not steer"
    assert (gap <= served) == (
        answer["close_call"] is not None
    ), f"served margin {served} and the engine disagree about a {gap:.2f}-point gap"


def test_every_advertised_surface_publishes_its_margin_on_its_own_scale(seeded: Path) -> None:
    """All nine, because the client bands every ranking it shows and cannot band one it lacks."""
    served = _served_categories()
    for surface, spec in CATEGORIES.items():
        if surface not in served:  # D-267: not listed while its family repeats an earlier surface's
            continue
        assert served[surface]["close_call_margin"] == spec.close_call, surface


def test_the_published_age_is_the_one_that_decided_the_count(seeded: Path) -> None:
    """REQ-UNC-002, D-138: the age a reader is shown is the engine's own, on the artifact's anchor.

    Aider polyglot's newest run is 2025-10-03 and the fixture's anchor is 2026-08-16: 317 days,
    well past the 90 at which the engine stops counting a second board.
    """
    conn = sqlite3.connect(seeded)
    conn.execute(
        "INSERT INTO scores (model_id, raw_name, benchmark, metric, score, harness, run_date,"
        " source, source_url, observed_at) VALUES (?,?,?,?,?,?,?,?,?,?)",
        (
            None,
            "an aider row",
            "Aider polyglot",
            "% correct",
            70.0,
            "aider",
            "2025-10-03",
            "aider",
            "https://aider.chat/docs/leaderboards/",
            "2026-08-16T00:00:00+00:00",
        ),
    )
    conn.commit()
    conn.close()

    served = _served_categories()
    reader = adapter.open_readonly(seeded)
    try:
        engine_age = secondary_age_days(reader, CATEGORIES["coding"])
    finally:
        reader.close()

    assert served["coding"]["secondary_benchmark"] == "Aider polyglot"
    assert served["coding"]["secondary_age_days"] == 317 == engine_age
    # A surface with no second board says so in both fields, rather than inheriting a neighbour's.
    assert served["expert"]["secondary_benchmark"] is None
    assert served["expert"]["secondary_age_days"] is None


def test_an_undated_second_board_publishes_no_age(seeded: Path) -> None:
    """`everyday`'s second board is MMLU, whose rows carry no run date: unknown, never zero.

    The rows are really there. The first version of this test ran against a fixture with no MMLU
    rows at all, so it proved only that an empty board has no age (M13-W2 review MINOR-7).
    """
    conn = sqlite3.connect(seeded)
    conn.executemany(
        "INSERT INTO scores (model_id, raw_name, benchmark, metric, score, harness, run_date,"
        " source, source_url, observed_at) VALUES (?,?,?,?,?,?,?,?,?,?)",
        [
            (
                None,
                f"mmlu row {n}",
                "MMLU",
                "% correct",
                80.0 + n,
                "epoch",
                None,
                "epoch_mmlu",
                "https://epoch.ai/",
                "2026-08-16T00:00:00+00:00",
            )
            for n in range(3)
        ],
    )
    conn.commit()
    assert conn.execute("SELECT count(*) FROM scores WHERE benchmark = 'MMLU'").fetchone()[0] == 3
    conn.close()

    served = _served_categories()
    assert served["everyday"]["secondary_benchmark"] == "MMLU"
    assert served["everyday"]["secondary_age_days"] is None


def test_discovery_answers_when_the_artifact_exists_but_cannot_be_opened(
    seeded: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The Tester seat's surviving mutant: `_secondary_ages` raising here stayed green.

    A file that exists and will not open is the case the `is_file()` guard does not cover, and a
    raise would turn the app's navigation route into a 500.
    """

    def refuse(_path: Path) -> sqlite3.Connection:
        raise sqlite3.OperationalError("unable to open database file")

    monkeypatch.setattr(adapter, "open_readonly", refuse)
    served = _served_categories()
    assert set(served) == set(CATEGORIES) - {"web-dev"}  # D-267: its declared family is coding's
    assert all(entry["secondary_age_days"] is None for entry in served.values())


@pytest.mark.parametrize("artifact", ["unset", "missing", "not-sqlite"])
def test_discovery_answers_without_an_artifact_and_says_the_age_is_unknown(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, artifact: str
) -> None:
    """The app builds its navigation from this route; an absent artifact must not blank it.

    The margins are policy constants and still arrive. The ages are facts about an artifact that is
    not there, so they arrive as null rather than as an error or a zero.
    """
    if artifact == "unset":
        monkeypatch.delenv("MODEL_RANKING_DB", raising=False)
    elif artifact == "missing":
        monkeypatch.setenv("MODEL_RANKING_DB", str(tmp_path / "absent.db"))
    else:
        junk = tmp_path / "junk.db"
        junk.write_text("this is not a database", encoding="utf-8")
        monkeypatch.setenv("MODEL_RANKING_DB", str(junk))

    served = _served_categories()
    assert set(served) == set(CATEGORIES) - {"web-dev"}  # D-267: its declared family is coding's
    assert all(entry["close_call_margin"] is not None for entry in served.values())
    assert all(entry["secondary_age_days"] is None for entry in served.values())


def test_an_undated_surface_names_its_benchmark_on_the_live_route(seeded: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """REQ-UNC-003: the undated source is NAMED on screen, through the real entry point.

    The fixture's DeepSWE board carries no run date (its job file names no finish), so it is undated.
    """
    pin_agentic_to_deepswe(monkeypatch)  # D-265: written for DeepSWE, the board agentic-coding ranked on until D-265
    body = TestClient(adapter.app).get("/v1/recommendations", params={"task": "agentic-coding"})
    answer = body.json()["answers"][0]

    assert answer["evidence_dating"] == "undated"
    assert answer["evidence_dating_note"].startswith(
        "The DeepSWE evidence in this answer carries no evaluation dates"
    ), answer["evidence_dating_note"]


def test_a_mixed_answer_names_its_benchmark_too() -> None:
    """The other branch that describes undated evidence, reached directly: no fixture yields it."""
    from app.workflows.recommend import Pick

    def pick(date: str | None) -> Pick:
        return Pick(
            label="best_quality",
            model="m",
            vendor="v",
            score=1.0,
            metric="% correct",
            secondary_score=None,
            blended_per_m=1.0,
            input_per_m=1.0,
            output_per_m=1.0,
            evidence_date=date,
            harness="h",
            effort=None,
            higher_effort=None,
            higher_effort_score=None,
            effort_note=None,
            confidence="Medium",
            confidence_basis="b",
            why="w",
            trade_off=None,
            why_fact={},
            trade_off_fact=None,
            model_id="m",
        )

    dating, note = adapter._evidence_dating((pick("2026-08-01"), pick(None)), "GPQA Diamond")
    assert dating == "mixed"
    assert note is not None and "GPQA Diamond" in note


def test_the_recommendations_route_did_not_gain_a_field(seeded: Path) -> None:
    """D-138's claim is that the frozen answer's FIELD SET did not move. Asserted, not stated.

    Not "byte-identical", which the first version of D-138 said and which was false: this wave
    changes the VALUE of `evidence_dating_note` so that it names its benchmark (REQ-UNC-003). The
    comparison is against the frozen key set itself, so ANY added field fails here — the first
    version checked for three names and let a fourth through (M13-W2 review MAJOR-1).
    """
    from .test_api_v1 import ANSWER_KEYS

    served = TestClient(adapter.app).get("/v1/recommendations", params={"task": "coding"}).json()
    assert served["answers"]
    for answer in served["answers"]:
        assert set(answer) == ANSWER_KEYS, set(answer) ^ ANSWER_KEYS


def test_every_surface_publishes_the_floor_it_recommends_from(
    seeded: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """D-152 (W-112): `/v1/categories` carries `min_quality`, and it is not the anchor.

    The detail screen shows the floor as "we would not recommend below this". The two numbers are
    equal on every Elo surface today, so a served anchor would pass a naive check -- the same
    coincidence the M14 closure seat exploited in the other direction (D-146 clause 2). Here one
    surface's FLOOR is moved and its anchor is not: the floor field must follow, the anchor must not.
    """
    # Since D-159 the floor is derived from the served board (`app.workflows.floors`); the moved-board
    # half of this test is `test_floor_served.py`, and the anchor half is the test above.
    from app.workflows.floors import derived_floor

    served = _served_categories()
    conn = sqlite3.connect(seeded)
    for surface, spec in CATEGORIES.items():
        if surface not in served:  # D-267: not listed while its family repeats an earlier surface's
            continue
        assert served[surface]["min_quality"] == derived_floor(conn, spec), surface


def test_only_the_search_surfaces_say_the_search_call_is_not_in_the_price(seeded: Path) -> None:
    """D-153 (W-119): the engine publishes the GAP as a code; the client words it (D-129).

    `search` and `search_factuality` rank on the blended per-token price, and the per-search fee is
    not in this catalogue at all. Every other surface's price is the whole story, and saying so
    there would be noise.
    """
    served = _served_categories()

    excluded = {s: e["price_excludes"] for s, e in served.items() if e["price_excludes"]}

    assert excluded == {"search": "search_call", "search_factuality": "search_call"}
    # a code, not a sentence: nothing the app would have to translate
    assert all(value.isidentifier() for value in excluded.values())
    # M16-W1 review, P8: an empty string is not "no exclusion". `null` is, and a client that tests
    # for presence rather than truth would show an empty note on every other surface.
    assert all(e["price_excludes"] is None for s, e in served.items() if s not in excluded)


#: Every key `/v1/categories` publishes per surface. K.8: `/v1` may GAIN fields under an ADR and
#: may not change shape, and until M16-W1 nothing checked the shape at all (review M-2) -- which is
#: the W-112 class, a client written against a field set nobody had written down.
SERVED_CATEGORY_KEYS = {
    "id", "title", "primary_benchmark", "metric", "ranking_effort", "close_call_margin",
    "score_anchor", "min_quality", "price_excludes", "secondary_benchmark", "secondary_age_days",
    # M17-W5, D-168: the surface's primary board by id, the first board a question combines.
    "primary_board",
    # M20-W1, D-188 clause 1: the surface's family, every board that measures its task, primary first.
    "boards",
    # The M20 repo review's M1, D-188 clause 6: the board a refinement takes the place of.
    "refined_board",
    # #378, D-218 clause 1: False on a surface ranked on quality only, which carries no price.
    "priced",
    # #649, D-259: the primary board a fresher one leads in place of (left out of `boards`, D-260).
    "stale_primary",
    # #649, D-260: the family's boards older than 90 days, left out because it holds a fresher one.
    "stale_boards",
}


def test_every_surface_publishes_exactly_the_agreed_field_set(seeded: Path) -> None:
    served = _served_categories()

    assert served, "no surfaces served"
    for surface, entry in served.items():
        assert set(entry) == SERVED_CATEGORY_KEYS, surface
