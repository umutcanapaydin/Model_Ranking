"""M17-W5 P1 (#64, D-168) -- the refinement table the phone selects boards from.

D-168: a question selects a surface (its primary board) plus at most two declared refinements,
each an Arena slice. The table is hand-kept in the Engine layer
(`ios/ModelRanking/Engine/Refinements.swift`), so it is held here against what the engine serves: a
slice it stops serving, or a surface it renames, fails loudly instead of vanishing.
"""

from __future__ import annotations

import pathlib
import re
import sqlite3

import pytest
from fastapi.testclient import TestClient

from app.clients.arena_slices import ARENA_SLICES
from app.workflows.categories import CATEGORIES
from tests.unit.test_router_hints import _code

TABLE = pathlib.Path(__file__).resolve().parents[2] / "ios/ModelRanking/Engine/Refinements.swift"
ENTRY = re.compile(
    r'Refinement\(\s*value:\s*"(?P<value>[^"]+)",\s*kind:\s*\.(?P<kind>\w+),\s*board:\s*"(?P<board>[^"]+)",'
    r'\s*surfaces:\s*\[(?P<surfaces>[^\]]*)\],\s*reason:\s*"(?P<reason>[^"]*)"'
)


def _entries() -> list[dict[str, object]]:
    text = _code(TABLE.read_text(encoding="utf-8"))
    entries = [
        {**m.groupdict(), "surfaces": re.findall(r'"([^"]+)"', m.group("surfaces"))}
        for m in ENTRY.finditer(text)
    ]
    # Every `Refinement(` in the file must have parsed, or an entry would escape every check below.
    assert len(entries) == text.count("Refinement(value:"), "an entry this test could not parse"
    return entries


def test_the_table_holds_languages_and_domains_only() -> None:
    """Owner ruling 2026-09-28: a refinement is a language or a domain. Measured on the on-device
    model, "kinds" were added to most questions they do not describe (D-168, note of 2026-09-28)."""
    entries = _entries()
    assert len(entries) >= 16
    assert {str(e["kind"]) for e in entries} == {"language", "domain"}


def test_every_refinement_names_a_board_the_engine_serves() -> None:
    served = {board.source_name for board in ARENA_SLICES}
    unknown = sorted(str(e["board"]) for e in _entries() if e["board"] not in served)
    assert not unknown, f"refinements naming boards the engine does not serve: {unknown}"


def test_every_refinement_refines_surfaces_that_exist_and_says_why() -> None:
    for entry in _entries():
        surfaces = entry["surfaces"]
        assert surfaces, f"{entry['value']} refines no surface"
        assert set(surfaces) <= set(CATEGORIES), f"{entry['value']} names an unknown surface"
        assert str(entry["reason"]).strip(), f"{entry['value']} has no reason"


def test_no_refinement_refines_a_surface_a_coding_request_answers_on() -> None:
    """Ruling A (D-115, REQ-APP-002): a coding request answers on both coding surfaces, and neither
    is presented as the winner. A refinement on either would replace both answers with one combined
    list (review B2; owner ruling 2026-09-28: the software domain does not refine coding)."""
    from app.adapter.main import CODING_INTENT

    assert CODING_INTENT, "the coding surfaces must be read from the route, not assumed"
    for entry in _entries():
        refined = sorted(set(entry["surfaces"]) & set(CODING_INTENT))
        assert not refined, f"{entry['value']} refines {refined}, which Ruling A answers with two surfaces"


@pytest.mark.artifact
def test_every_board_a_question_can_select_is_served(monkeypatch: pytest.MonkeyPatch) -> None:
    """D-163: held against the served payload, not the declared slices (review M5). A refinement or
    a primary board the artifact does not publish would fall back to the cards without a word."""
    from app.workflows.standings import board_standings

    conn = sqlite3.connect("file:advisor.db?mode=ro", uri=True)  # INV-23: the served artifact is read-only
    served = {board["id"] for board in board_standings(conn)["boards"]}
    assert served, "the artifact publishes no board at all"
    entries = _entries()
    missing = sorted(str(e["board"]) for e in entries if e["board"] not in served)
    assert not missing, f"refinement boards the artifact does not publish: {missing}"
    refinable = {surface for e in entries for surface in e["surfaces"]}  # type: ignore[attr-defined]
    # #544: an optional source that sent nothing to this build (on 2026-10-30 Hugging Face's rows API
    # answered `document` with a crashed job) leaves its surface without its primary board, and D-121
    # has the engine say so rather than answer. Such a surface passes only where the served answer is
    # that disclosure; a primary missing for any other reason fails as before.
    outage = {s for s in refinable if CATEGORIES[s].primary_source not in served
              and _sent_nothing(conn, CATEGORIES[s].primary_source)}
    primaries = sorted(CATEGORIES[s].primary_source for s in refinable - outage
                       if CATEGORIES[s].primary_source not in served)
    assert not primaries, f"primary boards of refinable surfaces the artifact does not publish: {primaries}"
    monkeypatch.setenv("MODEL_RANKING_DB", "advisor.db")
    monkeypatch.setenv("APP_ENV", "test")
    undisclosed = sorted(s for s in outage if _served_reason(s) != "no_evidence")
    assert not undisclosed, f"surfaces whose primary source sent nothing, answered without saying so: {undisclosed}"


def _sent_nothing(conn: sqlite3.Connection, source: str) -> bool:
    """An optional source (D-121) with no row at all in the artifact: an outage, not a lost board."""
    from app.workflows.sources import REMOTE_SOURCES

    declared = [s for s in REMOTE_SOURCES if s.name == source]
    assert declared, f"{source} is no source the build reads"
    rows = conn.execute("SELECT COUNT(*) FROM scores WHERE source = ?", (source,)).fetchone()[0]
    return not declared[0].required and rows == 0


def _served_reason(surface: str) -> str | None:
    """The served answer's `unavailable_reason_code` for `surface`, through the real `/v1` route."""
    from app.adapter import main as adapter

    answers = TestClient(adapter.app).get("/v1/recommendations", params={"task": surface}).json()["answers"]
    (answer,) = [a for a in answers if a["surface"] == surface]
    code = answer["unavailable_reason_code"]
    return None if code is None else str(code)


def test_a_vision_slice_refines_only_the_vision_surface() -> None:
    """A guard for the future: the table holds no vision slice since the kinds were withdrawn
    (D-168, note of 2026-09-28), so today this checks nothing. A vision slice added back must refine
    the vision surface alone."""
    for entry in _entries():
        if str(entry["board"]).startswith("arena_vision_"):
            assert entry["surfaces"] == ["vision"], entry["value"]


def test_values_are_unique_within_a_kind_and_never_the_decline_sentinel() -> None:
    seen: set[tuple[str, str]] = set()
    for entry in _entries():
        key = (str(entry["kind"]), str(entry["value"]))
        assert key not in seen, key
        seen.add(key)
        assert entry["value"] not in {"none", "__none__"}


@pytest.fixture()
def client(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> TestClient:
    from app.adapter import main as adapter

    from .test_api_v1 import _seeded_db

    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    return TestClient(adapter.app)


def test_each_surface_names_its_primary_board(client: TestClient) -> None:
    """The phone needs the surface's first board by id: SWE-bench Verified is published by two
    boards (#53), so the benchmark's name cannot say which one the surface ranks on."""
    served = {c["id"]: c for c in client.get("/v1/categories").json()["categories"]}
    for surface, spec in CATEGORIES.items():
        if surface not in served:  # D-267: not listed while its family repeats an earlier surface's
            continue
        assert served[surface]["primary_board"] == spec.primary_source
