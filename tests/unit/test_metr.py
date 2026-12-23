"""METR's time horizons, and the `long-tasks` surface they open (#379, D-218 clause 2, D-219; back by D-268, #615) --
cite REQ-SRC-013.

METR publishes each model's time horizon as one YAML file its page offers for download (Time Horizon 1.1,
`assets/benchmark_results_1_1.yaml`): the length of task, in a skilled person's minutes, the model finishes half the
time. D-249 removed it while METR's page reserved all rights; METR granted CC BY 4.0 on 2026-11-10 and its page now
states that licence, so D-268 brings the board and its surface back with the attribution CC BY 4.0 asks for. D-218
clause 2 opens a surface for it, `long-tasks`, not a second board in `agentic-coding`. The fixture is the file as
published on 2026-10-22, byte for byte the file METR serves on 2026-12-23 (`tests/fixtures/metr/`).

covers D-268
"""

from __future__ import annotations

import importlib
import sqlite3
from pathlib import Path

import httpx
import pytest
import respx

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "metr" / "benchmark_results_1_1.yaml"
SITE = "https://metr.org/time-horizons/"
DATA = "https://metr.org/assets/benchmark_results_1_1.yaml"
CC_BY_URL = "https://creativecommons.org/licenses/by/4.0/"


def _metr():  # imported lazily, so this file collects before the module exists
    return importlib.import_module("app.clients.metr")


def _raw() -> str:
    return FIXTURE.read_text(encoding="utf-8")


def _parse(raw: str):
    return _metr().parse_metr(raw, source="metr_time_horizons")


def _by_name(rows: list) -> dict[str, object]:
    return {row.raw_name: row for row in rows}


def test_each_model_is_a_row_at_its_fifty_percent_horizon_in_minutes_and_undated() -> None:
    """covers REQ-SRC-013 (D-219 clause 2): 26 models, none skipped; the score is the 50% time horizon in minutes; the
    harness is the scaffold METR names last; a row is undated, because `release_date` is the model's release (D-139).
    A name is METR's key with its `_inspect` mark (the harness) removed and its underscores read as hyphens."""
    rows, skipped = _parse(_raw())
    assert (len(rows), skipped) == (26, 0)
    top = _by_name(rows)["claude-mythos-preview-early"]
    assert (round(top.score, 2), top.harness, top.run_date, top.source_url) == (
        1044.78, "metr_agents/react", None, SITE)
    assert (top.benchmark, top.metric, top.source) == ("METR time horizon", "minutes", "metr_time_horizons")
    assert _by_name(rows)["gpt-5-2"].harness == "triframe_inspect/triframe_agent"
    assert round(_by_name(rows)["claude-opus-4-6"].score, 2) == 718.81
    assert _by_name(rows)["gpt2"].harness == "METR"  # names no scaffold


@pytest.mark.parametrize("change", [
    {"metrics": {"p50_horizon_length": {"estimate": -1.0}}},
    {"metrics": {"p50_horizon_length": {"estimate": "long"}}},
    {"metrics": {"p50_horizon_length": {}}},
    {"metrics": {}},
    {"metrics": {"p50_horizon_length": {"estimate": True}}},
    # release-1.2.0-metr-security M1: an integer past a float's range raised OverflowError and stopped the night.
    {"metrics": {"p50_horizon_length": {"estimate": int("9" * 400)}}},
], ids=["negative", "text", "no-estimate", "no-horizon", "a-bool", "past-a-float"])
def test_a_model_without_a_usable_horizon_is_skipped_and_counted(change: dict[str, object]) -> None:
    import yaml

    board = yaml.safe_load(_raw())
    board["results"]["o3_inspect"] |= change
    rows, skipped = _parse(yaml.safe_dump(board))
    assert (len(rows), skipped) == (25, 1)
    assert "o3" not in _by_name(rows)


@pytest.mark.parametrize("raw", ["[unclosed", "just text", "results: []", "results: {}", "a: &x [*x]"],
                         ids=["not-yaml", "a-string", "results-a-list", "no-results", "an-alias-loop"])
def test_a_file_that_is_not_the_board_fails_the_source(raw: str) -> None:
    """covers REQ-SRC-013: a broken payload is a failed night, carried, never an empty board; YAML is read through
    the project's bounded loader (W-005)."""
    from app.clients.protocols import SourceError

    with pytest.raises(SourceError):
        _parse(raw)


@pytest.mark.respx(assert_all_called=False)
def test_the_client_reads_the_file_from_metrs_own_host_with_no_token(
    respx_mock: respx.MockRouter, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """covers REQ-SRC-013 (D-219 clause 2): one public file, no `Authorization` header, from METR's own host."""
    monkeypatch.setenv("HF_TOKEN", "stand-in-token-for-tests")
    site = respx_mock.get(DATA).mock(return_value=httpx.Response(200, text=_raw()))
    client = _metr().MetrClient()
    assert (client.name, client.url, tuple(client.hosts)) == ("metr_time_horizons", DATA, ("metr.org",))
    rows, _ = _parse(client.fetch_raw())
    assert len(rows) == 26
    assert site.call_count == 1 and "authorization" not in site.calls.last.request.headers


@pytest.mark.respx(assert_all_called=False)
@pytest.mark.parametrize("answer", [
    httpx.Response(503, text="unavailable"),
    httpx.Response(302, headers={"location": "https://elsewhere.example.net/benchmark_results.yaml"}),
], ids=["down", "redirected-off-the-site"])
def test_a_site_that_fails_fails_the_source_and_no_other_host_is_asked(
    respx_mock: respx.MockRouter, answer: httpx.Response,
) -> None:
    """covers REQ-SRC-013: no fallback; the refresh carries the previous night's rows (D-156)."""
    from app.clients.protocols import SourceError

    respx_mock.get(DATA).mock(return_value=answer)
    elsewhere = respx_mock.get("https://elsewhere.example.net/benchmark_results.yaml").mock(
        return_value=httpx.Response(200, text=_raw()))
    with pytest.raises(SourceError):
        _metr().MetrClient().fetch_raw()
    assert not elsewhere.called


def test_the_source_is_declared_optional_and_its_floor_is_half_the_recorded_board() -> None:
    """covers REQ-SRC-013 (D-219 clause 2): optional (D-121), floor half the board as recorded."""
    from app.workflows import sources

    declared = next(s for s in sources.REMOTE_SOURCES if s.name == "metr_time_horizons")
    assert declared.client is _metr().MetrClient and declared.required is False
    rows, _ = declared.parse(_raw())
    assert declared.minimum_rows == len(rows) // 2


def test_long_tasks_is_its_own_surface_ranked_on_metrs_horizon_alone() -> None:
    """covers REQ-SRC-013 (D-218 clause 2, D-219 clause 3, D-268 clause 1): `long-tasks` ranks on METR's board, its
    only board, priced, titled for what it measures; it is not a board of `agentic-coding`."""
    from app.workflows import categories, families
    from app.workflows.standings import HIGHER_IS_BETTER

    spec = categories.CATEGORIES["long-tasks"]
    assert (spec.title, spec.primary_source, spec.primary_benchmark, spec.metric, spec.score_unit, spec.priced) == (
        "Long tasks", "metr_time_horizons", "METR time horizon", "minutes", "minutes", True)
    assert families.FAMILIES["long-tasks"] == ("metr_time_horizons",)
    assert "metr_time_horizons" not in families.FAMILIES["agentic-coding"]
    assert "minutes" in HIGHER_IS_BETTER


def test_metr_is_credited_under_its_cc_by_licence_with_its_link() -> None:
    """covers REQ-SRC-013 (D-268 clause 2): METR's grant is CC BY 4.0, so the citation names the creator, the copyright,
    the licence and its URI, and the material's link; the Credits screen names METR with the licence and its URI."""
    from app.workflows import rank

    citation = rank.SOURCE_ATTRIBUTION["metr_time_horizons"]
    assert citation in rank.ATTRIBUTIONS
    assert all(part in citation for part in (SITE, "\u00a9 METR", "CC-BY-4.0", CC_BY_URL)), citation
    [credit] = rank.credits_for([citation])
    assert credit == {**credit, "publisher": "METR", "url": SITE, "licence": "CC BY 4.0", "licence_url": CC_BY_URL}
    assert rank.attributions_for(["metr_time_horizons"], priced=False) == (citation,)


def test_metr_is_no_longer_a_removed_source() -> None:
    """covers D-268 clause 3 (superseding D-249 clauses 3 and 4 for METR): the public copy keeps its rows and the
    refresh record names it when it is silent; the removal mechanism stays for the other removed sources."""
    from app.workflows.board_tables import REMOVED_SOURCES

    assert "metr_time_horizons" not in REMOVED_SOURCES
    assert "terminalbench_4" in REMOVED_SOURCES, "D-263's removal stands"


def _seeded_with_metr(path: Path) -> None:
    """The API tests' artifact with METR's board ingested through its registered ingest, then reconciled and priced
    as the build does, so its rows stand on linked models."""
    from app.clients.fakes import FakeRawSource
    from app.workflows import sources
    from app.workflows.ingest import RunContext
    from app.workflows.rank import build_price_medians
    from app.workflows.registry import reconcile
    from app.workflows.schema import connect

    from .test_api_v1 import _seeded_db

    _seeded_db(path)
    declared = next(s for s in sources.REMOTE_SOURCES if s.name == "metr_time_horizons")
    conn = connect(str(path))
    declared.ingest(conn, FakeRawSource(name="metr_time_horizons", url=DATA, payload=_raw()),
                    RunContext(observed_at="2026-12-23T00:00:00Z"))
    reconcile(conn)
    build_price_medians(conn)
    conn.commit()
    conn.close()


def test_the_public_copy_keeps_metrs_rows(tmp_path: Path) -> None:
    """covers D-268 clause 3: the nightly public copy carries the board it ranks `long-tasks` on."""
    from app.workflows import public

    built, served = tmp_path / "built.db", tmp_path / "public.db"
    _seeded_with_metr(built)
    public.derive(built, served)
    with sqlite3.connect(served) as copy:
        assert copy.execute("SELECT count(*) FROM scores WHERE source = 'metr_time_horizons'").fetchone()[0] == 26


def test_the_routes_serve_long_tasks_from_metrs_board(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """covers D-268 clause 1: `/v1/categories` names `long-tasks` with METR's board as its family, `/v1/boards`
    publishes the board, and `/v1/recommendations` answers the task, citing METR."""
    from fastapi.testclient import TestClient

    from app.workflows import rank

    db = tmp_path / "pipeline.db"
    _seeded_with_metr(db)
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    from app.adapter import main as adapter

    client = TestClient(adapter.app)
    categories = {c["id"]: c for c in client.get("/v1/categories").json()["categories"]}
    assert categories["long-tasks"]["title"] == "Long tasks"
    assert categories["long-tasks"]["boards"] == ["metr_time_horizons"]
    assert "metr_time_horizons" in {b["id"] for b in client.get("/v1/boards").json()["boards"]}
    answer = client.get("/v1/recommendations", params={"task": "long-tasks"})
    assert answer.status_code == 200, answer.text
    assert rank.SOURCE_ATTRIBUTION["metr_time_horizons"] in answer.text


def test_the_registered_ingest_stores_each_row() -> None:
    """covers REQ-SRC-013: through the build's own path, the store keeps the parser's rows."""
    from app.clients.fakes import FakeRawSource
    from app.workflows import sources
    from app.workflows.ingest import RunContext
    from app.workflows.schema import connect

    declared = next(s for s in sources.REMOTE_SOURCES if s.name == "metr_time_horizons")
    conn = connect(":memory:")
    report = declared.ingest(conn, FakeRawSource(name="metr_time_horizons", url=DATA, payload=_raw()),
                             RunContext(observed_at="2026-10-22T00:00:00Z"))
    assert (report.stored, report.skipped) == (26, 0)
    assert conn.execute("SELECT COUNT(*) FROM scores WHERE source = 'metr_time_horizons'").fetchone()[0] == 26


def test_a_file_nested_past_the_recursion_limit_fails_the_source() -> None:
    """covers REQ-SRC-013, D-121 (the queue-1021 integration review's M2): `RecursionError` from the YAML composer is
    bad input, so it fails this optional source as `SourceError` and never aborts the night."""
    from app.clients.protocols import SourceError

    with pytest.raises(SourceError):
        _parse("[" * 5_000)


def test_long_tasks_answer_discloses_that_metrs_board_is_old(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """covers REQ-REC-006, D-268: METR's page says it is no longer updated (newest model 2026-05-08, over 90 days
    before the artifact's anchor); the answer must say the board is old, not present it as current."""
    from fastapi.testclient import TestClient

    db = tmp_path / "pipeline.db"
    _seeded_with_metr(db)
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    from app.adapter import main as adapter

    answer = TestClient(adapter.app).get("/v1/recommendations", params={"task": "long-tasks"}).json()
    assert answer["answers"][0]["stale_notice"], "an old board is served with no age notice"


def test_the_publisher_date_names_metrs_own_source_and_benchmark() -> None:
    """D-268 clause 5: the serving side keys METR's last update by the names its client writes."""
    from app.clients import metr
    from app.workflows.standings import PUBLISHER_LAST_UPDATED, PUBLISHER_LAST_UPDATED_BY_BENCHMARK

    assert PUBLISHER_LAST_UPDATED[metr.SOURCE_NAME] == PUBLISHER_LAST_UPDATED_BY_BENCHMARK[metr.BENCHMARK]
