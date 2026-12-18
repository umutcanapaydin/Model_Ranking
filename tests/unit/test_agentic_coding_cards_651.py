"""#651 and `agentic-coding`'s cards (D-265, the owner's ruling of 2026-12-18).

The owner (translated): "Record DeepSWE's date from its source (#651), and let D-260 apply to it too: a board older than
90 days does not enter the family while a fresh one is there. The agentic-coding family is made of fresh boards (TB 4.1
+ Arena agent). The engine's cards come from a fresh board by D-262's method; the primary board is Arena agent. [...]
No card on the screen rests on data older than 90 days, and 'freshness unknown' does not appear."

Found on app 1.1.0 (build 9), #653's dry run: `agentic-coding`'s engine cards ranked on DeepSWE, whose newest job
finished on 2026-09-01 but which our data served undated (`evidence_date: null`): three times Gemini 3.8 Flash, under
"how fresh they are is unknown".
"""

from __future__ import annotations

import datetime as dt
import json
import pathlib

import pytest
from fastapi.testclient import TestClient

from app.clients.arena import score_rows
from app.clients.datacurve import parse_datacurve
from app.workflows import families
from app.workflows.board_tables import AGENT_HARNESS, ARENA_SLICES, IPS_METRIC
from app.workflows.categories import CATEGORIES

FIXTURE = pathlib.Path(__file__).parents[1] / "fixtures" / "datacurve" / "leaderboard-live.json"
TODAY = dt.date(2026, 12, 18)


def _board(**header: object) -> str:
    """The recorded leaderboard with its header replaced (its rows kept)."""
    board = json.loads(FIXTURE.read_text(encoding="utf-8"))
    for key in ("latest_job", "generated_at"):
        board.pop(key, None)
    board.update(header)
    return json.dumps(board)


def test_deepswe_rows_carry_the_date_of_the_leaderboards_newest_job() -> None:
    """#651: the board's newest job (`latest_job.finished_at`) dates every row, so D-259/D-260 can judge the board."""
    rows, _ = parse_datacurve(FIXTURE.read_text(encoding="utf-8"))
    assert rows
    assert {row.run_date for row in rows} == {"2026-09-01"}


@pytest.mark.parametrize("latest_job", [
    None,
    {},
    {"name": "x"},
    {"finished_at": None},
    {"finished_at": 20260901},
    {"finished_at": "<script>alert(1)</script>"},
    {"finished_at": "2026-13-40T00:00:00Z"},
    {"finished_at": "yesterday"},
    "2026-09-01",
])
def test_a_leaderboard_without_a_readable_job_date_stays_undated(latest_job: object) -> None:
    """Fails closed to undated, never to a made-up date: D-259/D-260 do not judge an undated board (D-260 clause 2)."""
    header = {} if latest_job is None else {"latest_job": latest_job}
    rows, _ = parse_datacurve(_board(**header))
    assert rows
    assert {row.run_date for row in rows} == {None}


def test_agent_arena_scores_are_served_as_ips_points() -> None:
    """D-265: Agent Arena's IPS (a fraction, -1 to 1) is stored times 100, so a card prints `34.5`, not `0.3`."""
    rows, refused = score_rows(
        [{"model_name": "A", "score": 0.34517903959385476, "leaderboard_publish_date": "2026-12-17"},
         {"model_name": "B", "score": -0.25, "leaderboard_publish_date": "2026-12-17"},
         {"model_name": "C", "score": 1.5, "leaderboard_publish_date": "2026-12-17"}],
        source="arena_agent", source_url="https://example.test", benchmark="Agent Arena", value_key="score",
        metric=IPS_METRIC, harness=AGENT_HARNESS, band=(-1.0, 1.0), scale=100.0)
    assert {row.raw_name: round(row.score, 4) for row in rows} == {"A": 34.5179, "B": -25.0}
    assert refused == 1  # the band is the source's own: 1.5 is no IPS score, whatever the scale
    agent_boards = [board for board in ARENA_SLICES if board.metric == IPS_METRIC]
    assert agent_boards
    assert {board.scale for board in agent_boards} == {100.0}
    assert {board.scale for board in ARENA_SLICES if board.metric != IPS_METRIC} == {1.0}


def test_agentic_coding_ranks_on_the_agent_arena_with_thresholds_measured_there() -> None:
    """D-265: the board, its scale, and the pair measured by D-262's rule on the board of 2026-12-17."""
    spec = CATEGORIES["agentic-coding"]
    assert (spec.primary_source, spec.primary_benchmark, spec.metric) == ("arena_agent", "Agent Arena", "ips")
    assert spec.secondary_benchmark == "Terminal-Bench 4.1"
    assert spec.ranking_effort is None  # each model at its best run, as the agent board itself stands
    assert (spec.value_window, spec.close_call) == (5.8, 1.5)  # docs/research/issue-651-agentic-coding-calibration.json
    record = json.loads((pathlib.Path(__file__).parents[2] / "docs" / "research"
                         / "issue-651-agentic-coding-calibration.json").read_text(encoding="utf-8"))
    assert (record["value_window"], record["close_call"]) == (spec.value_window, spec.close_call)


def test_agentic_codings_family_leads_with_the_fresh_boards() -> None:
    """D-265: Arena agent first, Terminal-Bench 4.1 second; DeepSWE stays declared, and D-260 leaves it out while it is
    older than 90 days."""
    assert families.FAMILIES["agentic-coding"] == ("arena_agent", "terminalbench_4_1", "datacurve_deepswe")
    evidence = {"arena_agent": "2026-12-17", "terminalbench_4_1": "2026-12-14", "datacurve_deepswe": "2026-09-01"}
    led = families.led_family(families.FAMILIES["agentic-coding"], evidence, TODAY)
    assert led.boards == ("arena_agent", "terminalbench_4_1")
    assert led.stale_boards == ("datacurve_deepswe",)


@pytest.fixture
def client(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> tuple[TestClient, str, str]:
    """The canonical seed with DeepSWE dated by its newest job (2026-09-01), and an Agent Arena board of 2026-12-17
    that ranks the model DeepSWE puts last above the one it puts first."""
    from app.adapter import main as adapter
    from app.workflows.schema import connect

    from .test_api_v1 import _seeded_db

    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    conn = connect(str(db))
    ranked = [row[0] for row in conn.execute(
        "SELECT s.model_id FROM scores s JOIN px_median p ON p.model_id = s.model_id"
        " WHERE s.source = 'datacurve_deepswe' AND s.model_id IS NOT NULL GROUP BY s.model_id"
        " ORDER BY MAX(s.score) DESC")]
    deepswe_leader, agent_leader = ranked[0], ranked[-1]
    conn.execute("UPDATE scores SET run_date = '2026-09-01' WHERE source = 'datacurve_deepswe'")
    conn.execute("UPDATE scores SET observed_at = ?", (f"{TODAY.isoformat()}T05:52:50+00:00",))
    conn.execute("DELETE FROM scores WHERE source = 'arena_agent'")  # the seed's own agent rows; dated here
    for model, points in ((agent_leader, 34.5), (deepswe_leader, 20.0)):
        conn.execute(
            "INSERT INTO scores (raw_name, model_id, benchmark, metric, score, harness, effort, run_date, source, "
            "source_url, observed_at) VALUES (?, ?, 'Agent Arena', 'ips', ?, 'arena-agent', 'unspecified', "
            "'2026-12-17', 'arena_agent', 'https://example.test', ?)",
            (model, model, points, f"{TODAY.isoformat()}T05:52:50+00:00"))
    conn.commit()
    conn.close()
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    return TestClient(adapter.app), deepswe_leader, agent_leader


def test_the_agentic_coding_cards_follow_the_agent_arena(client: tuple[TestClient, str, str]) -> None:
    """Through the route build 9 calls: Best quality is the agent board's leader, every card is dated, and none rests on
    evidence older than 90 days."""
    http, deepswe_leader, agent_leader = client
    body = http.get("/v1/recommendations", params={"task": "agentic-coding", "budget": "unlimited"}).json()
    answer = {a["surface"]: a for a in body["answers"]}["agentic-coding"]
    assert answer["picks"]
    quality = next(p for p in answer["picks"] if "quality" in p["label"].lower())
    assert quality["model_id"] == agent_leader != deepswe_leader
    for pick in answer["picks"]:
        assert pick["evidence_date"] is not None, pick  # build 9 says "freshness unknown" for an undated card
        assert (TODAY - dt.date.fromisoformat(pick["evidence_date"])).days <= 90, pick
    assert "2026-09-01" not in json.dumps(answer)


def test_the_served_family_leaves_out_the_stale_deepswe(client: tuple[TestClient, str, str]) -> None:
    """D-260 on DeepSWE once it is dated: `/v1/categories` serves agentic-coding without it, and names it."""
    http, _, _ = client
    categories = {c["id"]: c for c in http.get("/v1/categories").json()["categories"]}
    agentic = categories["agentic-coding"]
    assert "datacurve_deepswe" not in agentic["boards"]
    assert "datacurve_deepswe" in agentic["stale_boards"]
    assert agentic["primary_board"] == "arena_agent"


def test_an_agent_board_stored_before_the_scale_is_not_carried(tmp_path: pathlib.Path) -> None:
    """D-265 clause 4: an artifact built before D-265 holds Agent Arena's IPS as fractions. A night whose agent fetch
    fails does not carry them (ranked under thresholds measured in points, every model would read as a close call):
    the source fails as an unreachable one does. A board stored in points is carried as before."""
    import sqlite3

    from app.workflows.build import Carry
    from app.workflows.schema import connect

    from .test_carry_forward import NOW, _iso, _rows

    def live_with(scores: list[float], name: str) -> pathlib.Path:
        live = tmp_path / f"{name}.db"
        connect(str(live)).close()
        raw = sqlite3.connect(live)
        raw.executemany(
            "INSERT INTO scores (raw_name, benchmark, metric, score, harness, effort, run_date, source, source_url, "
            "observed_at) VALUES (?, 'Agent Arena', 'ips', ?, 'arena-agent', 'max', '2026-12-17', 'arena_agent', "
            "'u', ?)", [(f"m{i}", score, _iso(1)) for i, score in enumerate(scores)])
        raw.commit()
        raw.close()
        return live

    before = live_with([0.345, 0.291, -0.16], "before")
    conn = connect(str(tmp_path / "candidate-before.db"))
    carry = Carry(live=before, last_ok={"arena_agent": _iso(1)}, now=NOW)
    assert carry.restore(conn, "arena_agent") == "absent"
    assert _rows(conn, "arena_agent") == []

    after = live_with([34.5, 29.1, -16.0], "after")
    conn = connect(str(tmp_path / "candidate-after.db"))
    carry = Carry(live=after, last_ok={"arena_agent": _iso(1)}, now=NOW)
    assert carry.restore(conn, "arena_agent") == "carried"
    assert len(_rows(conn, "arena_agent")) == 3
