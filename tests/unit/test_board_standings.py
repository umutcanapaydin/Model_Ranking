"""M17-W4 P1 (#50) -- every board's standings on one route, as positions (D-160, D-167).

The phone is to combine boards on the device (D-160; the combination returns with #61). It
downloads every board every day, whatever the question, so the request says nothing about the
question (D-167 clause 1). It receives POSITIONS, never scores, so no later change on the phone can
average two scales (D-105, D-167 clause 2).
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.workflows import access
from app.workflows.schema import connect

from .agentic_board import pin_agentic_to_deepswe
from .test_api_v1 import _seeded_db

# #260: credits. #378 (D-218 clause 1): `unpriced_models`, the models only a quality-only board names.
ENVELOPE_KEYS = {"api_version", "attributions", "credits", "boards", "models", "unpriced_models"}
PAYLOAD_KEYS = ENVELOPE_KEYS - {"api_version"}  # the route adds the version (review M5)
BOARD_KEYS = {"id", "benchmark", "metric", "ranking_effort", "evidence_date", "observed_at",
              "attribution", "standings"}
STANDING_KEYS = {"model", "position", "effort"}
MODEL_KEYS = {"id", "display", "vendor", "blended_per_m", "accessibility"}
UNPRICED_MODEL_KEYS = MODEL_KEYS - {"blended_per_m"}  # #378: no price field, never a null or a zero


def _conn() -> sqlite3.Connection:
    conn = connect(":memory:")
    for mid, name, in_m, out_m in (("a", "A", 1.0, 2.0), ("b", "B", 3.0, 4.0), ("c", "C", 5.0, 6.0),
                                   ("d", "D", 7.0, 8.0), ("unpriced", "U", None, None)):
        conn.execute("INSERT INTO models (id, display, vendor) VALUES (?, ?, 'V')", (mid, name))
        if in_m is not None:
            conn.execute("INSERT INTO px_median (model_id, in_m, out_m) VALUES (?, ?, ?)", (mid, in_m, out_m))
    return conn


def _score(conn: sqlite3.Connection, source: str, benchmark: str, metric: str, raw: str,
           model: str | None, score: float, *, effort: str = "unspecified", run_date: str | None = None) -> None:
    conn.execute(
        "INSERT INTO scores (raw_name, model_id, benchmark, metric, score, harness, effort, run_date, source, "
        "source_url, observed_at) VALUES (?, ?, ?, ?, ?, 'h', ?, ?, ?, 'u', '2026-09-25T00:00:00+00:00')",
        (raw, model, benchmark, metric, score, effort, run_date, source))


def _chess(conn: sqlite3.Connection) -> None:
    """a 70 (at max; 40 unspecified), b 55, c 55, d 10, an unpriced model 90, an unlinked name 99."""
    for raw, model, score, effort in (("a_max", "a", 70.0, "max"), ("a", "a", 40.0, "unspecified"),
                                      ("b", "b", 55.0, "unspecified"), ("c", "c", 55.0, "unspecified"),
                                      ("d", "d", 10.0, "unspecified"), ("u", "unpriced", 90.0, "unspecified"),
                                      ("nobody", None, 99.0, "unspecified")):
        _score(conn, "epoch_chess", "Chess puzzles", "% correct", raw, model, score, effort=effort,
               run_date="2026-09-18")


def _payload(conn: sqlite3.Connection) -> dict:  # type: ignore[type-arg]
    from app.workflows.standings import board_standings

    return board_standings(conn)


def _board(payload: dict, board_id: str) -> dict:  # type: ignore[type-arg]
    return next(b for b in payload["boards"] if b["id"] == board_id)


def test_positions_follow_each_models_best_row_and_ties_share_one() -> None:
    conn = _conn()
    _chess(conn)
    board = _board(_payload(conn), "epoch_chess")
    # D-258 clause 4 (#642): the unpriced model stands too; the unlinked name never does.
    assert [(s["model"], s["position"]) for s in board["standings"]] == [
        ("unpriced", 1), ("a", 2), ("b", 3), ("c", 3), ("d", 5)]


def test_each_standing_carries_the_effort_of_its_own_evidence() -> None:
    """D-112: a board with no effort policy ranks on the best evidence each model has, and says which
    effort that evidence was run at, so the phone can disclose an unequal comparison."""
    conn = _conn()
    _chess(conn)
    board = _board(_payload(conn), "epoch_chess")
    assert board["ranking_effort"] is None
    assert {s["model"]: s["effort"] for s in board["standings"]} == {
        "a": "max", "b": "unspecified", "c": "unspecified", "d": "unspecified", "unpriced": "unspecified"}


def test_a_board_a_surface_ranks_at_one_effort_stands_at_that_effort(monkeypatch: pytest.MonkeyPatch) -> None:
    """Code review B1, D-112: `agentic-coding` ranked DeepSWE at `high`, so the board the phone gets
    is the board that surface ranks -- not each model's best row at any effort."""
    pin_agentic_to_deepswe(monkeypatch)  # D-265: the effort contract is read on DeepSWE, the board it was written for
    conn = _conn()
    for raw, model, score, effort in (("a_max", "a", 70.0, "max"), ("a_high", "a", 50.0, "high"),
                                      ("b_high", "b", 60.0, "high"), ("c_low", "c", 90.0, "low")):
        _score(conn, "epoch_deepswe_external", "DeepSWE", "% resolved", raw, model, score, effort=effort)
    board = _board(_payload(conn), "epoch_deepswe_external")
    assert board["ranking_effort"] == "high"
    assert [(s["model"], s["position"], s["effort"]) for s in board["standings"]] == [
        ("b", 1, "high"), ("a", 2, "high")]


def test_a_source_holding_two_boards_is_refused() -> None:
    """Code review M1: the refusal existed and nothing pinned it."""
    conn = _conn()
    _chess(conn)
    _score(conn, "epoch_chess", "Chess endgames", "% correct", "a", "a", 1.0)
    with pytest.raises(ValueError, match="more than one board"):
        _payload(conn)


def test_a_reconciled_model_stands_priced_or_not_and_an_unlinked_name_never_does() -> None:
    """D-258 clause 4 (#642), superseding this test's REQ-EVI-002 reading for boards: a model with no price stands
    on a priced board, listed apart in `unpriced_models`, never in `models`; an unlinked name never stands, and a
    board with no reconciled model is not published. A budget pick still ranks REQ-EVI-002's population."""
    conn = _conn()
    _chess(conn)
    _score(conn, "epoch_mystery", "Mystery game puzzles", "% correct", "u", "unpriced", 50.0)
    _score(conn, "epoch_aime", "AIME", "% correct", "nobody", None, 50.0)
    payload = _payload(conn)
    assert {b["id"] for b in payload["boards"]} == {"epoch_chess", "epoch_mystery"}
    assert "unpriced" in {s["model"] for s in _board(payload, "epoch_chess")["standings"]}
    assert "nobody" not in {s["model"] for s in _board(payload, "epoch_chess")["standings"]}
    assert "unpriced" not in {m["id"] for m in payload["models"]}
    assert "unpriced" in {m["id"] for m in payload["unpriced_models"]}


def test_the_payload_carries_no_score_at_all() -> None:
    """D-167 clause 2: the phone gets positions, so it cannot mix scales whatever it later does."""
    conn = _conn()
    _chess(conn)
    payload = _payload(conn)

    def walk(node: object) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                assert "score" not in key.lower(), key
                walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(payload)
    served = {s["position"] for b in payload["boards"] for s in b["standings"]}
    assert all(isinstance(p, int) for p in served)
    assert not {70.0, 55.0, 10.0} & {v for m in payload["models"] for v in m.values()}


def test_the_key_sets_are_frozen() -> None:
    """The same allowlist discipline as `test_api_v1.py`: a new key is decided, never allowed."""
    conn = _conn()
    _chess(conn)
    payload = _payload(conn)
    assert set(payload) == PAYLOAD_KEYS
    for board in payload["boards"]:
        assert set(board) == BOARD_KEYS
        for standing in board["standings"]:
            assert set(standing) == STANDING_KEYS
    for model in payload["models"]:
        assert set(model) == MODEL_KEYS
    for model in payload["unpriced_models"]:
        assert set(model) == UNPRICED_MODEL_KEYS


def test_each_board_is_dated_and_attributed() -> None:
    from app.clients.epoch import EPOCH_ATTRIBUTION
    from app.workflows.rank import PRICING_ATTRIBUTION_LITELLM

    conn = _conn()
    _chess(conn)
    payload = _payload(conn)
    board = _board(payload, "epoch_chess")
    assert (board["benchmark"], board["metric"]) == ("Chess puzzles", "% correct")
    assert board["evidence_date"] == "2026-09-18"
    assert board["observed_at"] == "2026-09-25"
    assert board["attribution"] == EPOCH_ATTRIBUTION
    # The fixture's prices are LiteLLM's alone: OpenRouter is not credited (M19-W5 review, MJ1).
    assert set(payload["attributions"]) == {EPOCH_ATTRIBUTION, PRICING_ATTRIBUTION_LITELLM}


def test_an_unattributed_source_fails_rather_than_publishing() -> None:
    conn = _conn()
    _score(conn, "nobody_reviewed_this", "Mystery", "% correct", "a", "a", 1.0)
    with pytest.raises(ValueError, match="unattributed"):
        _payload(conn)


def test_a_metric_whose_direction_is_not_declared_fails() -> None:
    """Positions need to know which way is better. Every metric served today is higher-is-better;
    a new one is refused until somebody says which way it runs."""
    conn = _conn()
    _score(conn, "epoch_chess", "Chess puzzles", "seconds to solve", "a", "a", 1.0)
    with pytest.raises(ValueError, match="direction"):
        _payload(conn)


def test_models_carry_the_served_blend_and_their_accessibility() -> None:
    conn = _conn()
    _chess(conn)
    conn.execute("INSERT INTO access (raw_name, model_id, accessibility, source, source_url, observed_at) "
                 "VALUES ('a', 'a', 'API access', ?, 'u', 'z')", (access.SOURCE,))
    models = {m["id"]: m for m in _payload(conn)["models"]}
    assert models["a"] == {"id": "a", "display": "A", "vendor": "V", "blended_per_m": 1.25,
                           "accessibility": "API access"}
    assert models["b"]["accessibility"] is None
    assert set(models) == {"a", "b", "c", "d"}


def test_an_artifact_from_before_the_access_table_still_publishes() -> None:
    conn = _conn()
    _chess(conn)
    conn.execute("DROP TABLE access")
    assert {m["accessibility"] for m in _payload(conn)["models"]} == {None}


# --- the route -----------------------------------------------------------------------------------


@pytest.fixture()
def client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> TestClient:
    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    from app.adapter import main as adapter

    return TestClient(adapter.app)


def test_the_route_publishes_the_standings(client: TestClient) -> None:
    response = client.get("/v1/boards")
    assert response.status_code == 200
    body = response.json()
    from app.adapter.main import API_VERSION

    assert set(body) == ENVELOPE_KEYS and body["api_version"] == API_VERSION
    assert {b["id"] for b in body["boards"]} >= {"swebench"}


def test_a_query_string_changes_nothing(client: TestClient) -> None:
    """D-167 clause 1: nothing the phone could send shapes the answer, so nothing it sends means
    anything. The same bytes come back whatever is appended."""
    plain = client.get("/v1/boards")
    assert plain.status_code == 200
    asked = client.get("/v1/boards?task=coding&boards=epoch_chess&q=help+me+write")
    assert (asked.status_code, asked.content) == (200, plain.content)


def test_a_second_request_does_not_rebuild_the_standings(client: TestClient, monkeypatch: pytest.MonkeyPatch) -> None:
    """#55 (D-173 clause 5, REQ-API-001): the payload was rebuilt from the artifact on every request (about 30-60 ms,
    ~200 ms near its bound). It is built once per artifact, keyed on the artifact's identity."""
    from app.adapter import main as adapter

    calls: list[int] = []
    real = adapter.board_standings
    monkeypatch.setattr(adapter, "board_standings", lambda conn: calls.append(1) or real(conn))
    first, second = client.get("/v1/boards"), client.get("/v1/boards")
    assert (first.status_code, second.status_code) == (200, 200)
    assert second.content == first.content
    assert len(calls) == 1


def test_a_replaced_artifact_is_built_again(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """#55: the key is the artifact's identity, not its path: the refresh publishes by replacing the
    file (D-129), and a memo keyed on the path would answer for the retired artifact."""
    import sqlite3

    from app.adapter import main as adapter

    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    client = TestClient(adapter.app)
    before = client.get("/v1/boards").json()
    replacement = tmp_path / "next.db"
    _seeded_db(replacement)
    conn = sqlite3.connect(replacement)
    conn.execute("DELETE FROM scores WHERE source = 'swebench'")
    conn.commit()
    conn.close()
    replacement.replace(db)
    after = client.get("/v1/boards").json()
    assert {b["id"] for b in before["boards"]} - {b["id"] for b in after["boards"]} == {"swebench"}


def test_a_publish_during_a_build_is_not_filed_under_the_new_artifact(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """W4 review M1 (#55): the route opened the artifact, then read its identity. A publish landing
    in between filed the OLD payload under the NEW artifact's key, and served it until the next one."""
    import sqlite3

    from app.adapter import main as adapter

    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    replacement = tmp_path / "next.db"
    _seeded_db(replacement)
    conn = sqlite3.connect(replacement)
    conn.execute("DELETE FROM scores WHERE source = 'swebench'")
    conn.commit()
    conn.close()
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    real_open = adapter.open_readonly

    def open_then_publish(path: Path) -> sqlite3.Connection:
        opened = real_open(path)
        if replacement.exists():
            replacement.replace(db)  # the refresh publishes while this request holds the old file
        return opened

    monkeypatch.setattr(adapter, "open_readonly", open_then_publish)
    client = TestClient(adapter.app)
    assert "swebench" in {b["id"] for b in client.get("/v1/boards").json()["boards"]}
    assert "swebench" not in {b["id"] for b in client.get("/v1/boards").json()["boards"]}


def test_a_client_that_accepts_gzip_gets_the_boards_compressed(client: TestClient) -> None:
    """#55 (D-173 clause 5, REQ-API-001): about 500 KB a day uncompressed. Compressed for a client that asks, with
    the security header kept; unchanged for one that does not."""
    import gzip

    plain = client.get("/v1/boards", headers={"Accept-Encoding": "identity"})
    assert "content-encoding" not in plain.headers
    raw = client.get("/v1/boards", headers={"Accept-Encoding": "gzip"})
    assert raw.headers.get("content-encoding") == "gzip"
    assert raw.headers["x-content-type-options"] == "nosniff"
    assert raw.headers["content-type"].startswith("application/json")
    assert raw.content == plain.content  # httpx decodes; the body is the same document
    assert len(gzip.compress(plain.content)) < len(plain.content)


def test_a_missing_artifact_is_unavailable_not_empty(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MODEL_RANKING_DB", str(tmp_path / "absent.db"))
    from app.adapter import main as adapter

    response = TestClient(adapter.app).get("/v1/boards")
    assert response.status_code == 503
    assert response.json()["error"]["code"] == "evidence_unavailable"


def test_an_artifact_that_would_publish_too_many_standings_refuses_to_boot(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """An EGRESS bound checked at boot, like `MAX_PUBLISHED_RANKING_ROWS`: nothing is truncated."""
    from app.adapter import main as adapter

    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    monkeypatch.setattr(adapter, "APP_BUILD", "deadbee")
    monkeypatch.delenv("MODEL_RANKING_CORS_ORIGINS", raising=False)
    monkeypatch.setattr(adapter, "MAX_PUBLISHED_STANDINGS_ROWS", 1)
    with pytest.raises(adapter.ConfigError, match="standings"):
        adapter.validate_startup_config(env="production")
    monkeypatch.setattr(adapter, "MAX_PUBLISHED_STANDINGS_ROWS", 25000)
    assert adapter.validate_startup_config(env="production") == ()


@pytest.mark.parametrize(("source", "metric", "match"), [
    ("nobody_reviewed_this", "% correct", "unattributed"),
    ("epoch_chess", "seconds to solve", "direction"),
])
def test_a_payload_the_route_would_refuse_refuses_the_boot_instead(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, source: str, metric: str, match: str
) -> None:
    """Code review M1: an artifact every `/v1/boards` request would answer with a 500 must not boot
    healthy. The refusal happens where the other artifact problems are found."""
    from app.adapter import main as adapter

    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    with sqlite3.connect(db) as conn:
        conn.execute(
            "INSERT INTO scores (raw_name, model_id, benchmark, metric, score, harness, effort, source, "
            "source_url, observed_at) SELECT 'x', id, 'B', ?, 1, 'h', 'unspecified', ?, 'u', 'z' "
            "FROM models LIMIT 1", (metric, source))
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    monkeypatch.setattr(adapter, "APP_BUILD", "deadbee")
    monkeypatch.delenv("MODEL_RANKING_CORS_ORIGINS", raising=False)
    with pytest.raises(adapter.ConfigError, match=match):
        adapter.validate_startup_config(env="production")


def test_equal_best_scores_disclose_the_newest_runs_effort() -> None:
    """Second review M8: the tie-break decides which effort a standing discloses. Among equal best
    scores the newest run wins, as `rank.category_ranking` breaks the same tie."""
    conn = _conn()
    _score(conn, "epoch_chess", "Chess puzzles", "% correct", "a_low", "a", 60.0, effort="low",
           run_date="2026-08-01")
    _score(conn, "epoch_chess", "Chess puzzles", "% correct", "a_max", "a", 60.0, effort="max",
           run_date="2026-09-01")
    board = _board(_payload(conn), "epoch_chess")
    assert [(s["model"], s["effort"]) for s in board["standings"]] == [("a", "max")]


def test_every_board_of_a_benchmark_a_surface_ranks_at_one_effort_stands_at_it(monkeypatch: pytest.MonkeyPatch) -> None:
    """Second review R5: a surface ranks its BENCHMARK across every source (D-112), so the policy
    follows the benchmark, not only the surface's primary source."""
    pin_agentic_to_deepswe(monkeypatch)  # D-265: the effort contract is read on DeepSWE, the board it was written for
    conn = _conn()
    for source in ("epoch_deepswe_external", "swebench"):
        _score(conn, source, "DeepSWE", "% resolved", f"{source}_a_max", "a", 70.0, effort="max")
        _score(conn, source, "DeepSWE", "% resolved", f"{source}_a_high", "a", 50.0, effort="high")
    payload = _payload(conn)
    for source in ("epoch_deepswe_external", "swebench"):
        board = _board(payload, source)
        assert board["ranking_effort"] == "high"
        assert [s["effort"] for s in board["standings"]] == ["high"]


def test_two_surfaces_ranking_one_benchmark_at_different_efforts_are_refused(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Second review R5: two policies for one benchmark cannot both hold; the later must not
    silently overwrite the earlier."""
    import dataclasses

    from app.workflows.categories import CATEGORIES

    pin_agentic_to_deepswe(monkeypatch)  # D-265: the effort contract is read on DeepSWE, the board it was written for
    spec = next(s for s in CATEGORIES.values() if s.ranking_effort)
    monkeypatch.setitem(CATEGORIES, "probe", dataclasses.replace(spec, id="probe", ranking_effort="max"))
    conn = _conn()
    _chess(conn)
    with pytest.raises(ValueError, match="two efforts"):
        _payload(conn)


def test_a_payload_refused_after_boot_is_unavailable_and_logged_with_its_reason(
    client: TestClient, monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    """Second review M7: a nightly refresh can publish, under a running process, an artifact the
    boot check would refuse. The reader gets the closed 503; the operator gets the reason."""
    from app.adapter import main as adapter

    def refuse(_conn: object) -> dict:  # type: ignore[type-arg]
        raise ValueError("epoch_chess: metric '% faster' has no declared direction")

    monkeypatch.setattr(adapter, "board_standings", refuse)
    with caplog.at_level("WARNING"):
        response = client.get("/v1/boards")
    assert response.status_code == 503
    assert response.json()["error"]["code"] == "evidence_unavailable"
    assert "% faster" not in response.text
    assert "'% faster' has no declared direction" in caplog.text


def test_a_board_is_dated_by_its_newest_rows() -> None:
    """Tester M2: the newest evaluation and observation, not the oldest."""
    conn = _conn()
    for raw, run, seen in (("old", "2026-01-02", "2026-01-03T00:00:00+00:00"),
                           ("new", "2026-09-18", "2026-09-25T00:00:00+00:00")):
        conn.execute(
            "INSERT INTO scores (raw_name, model_id, benchmark, metric, score, harness, effort, run_date, "
            "source, source_url, observed_at) VALUES (?, 'a', 'Chess puzzles', '% correct', 1, ?, "
            "'unspecified', ?, 'epoch_chess', 'u', ?)", (raw, raw, run, seen))
    board = _board(_payload(conn), "epoch_chess")
    assert (board["evidence_date"], board["observed_at"]) == ("2026-09-18", "2026-09-25")


def test_models_lists_only_the_models_that_stand_somewhere() -> None:
    """Tester M3: a priced model on no board is not sent."""
    conn = _conn()
    _chess(conn)
    conn.execute("INSERT INTO models (id, display, vendor) VALUES ('e', 'E', 'V')")
    conn.execute("INSERT INTO px_median (model_id, in_m, out_m) VALUES ('e', 1, 1)")
    assert "e" not in {m["id"] for m in _payload(conn)["models"]}


def _positions(db: Path) -> int:
    """Counted here, independently: the bound's own counter is what the test is about."""
    from app.workflows.schema import open_readonly
    from app.workflows.standings import board_standings

    positions = sum(len(board["standings"]) for board in board_standings(open_readonly(db))["boards"])
    assert positions > 1, "the fixture must publish more positions than boards, or the test cannot tell them apart"
    return positions


def test_the_bound_counts_positions_and_admits_exactly_its_ceiling(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Tester M1: a ceiling equal to the positions boots, one below refuses -- positions, not boards,
    and `>` rather than `>=`."""
    from app.adapter import main as adapter

    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    positions = _positions(db)
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    monkeypatch.setattr(adapter, "APP_BUILD", "deadbee")
    monkeypatch.delenv("MODEL_RANKING_CORS_ORIGINS", raising=False)
    monkeypatch.setattr(adapter, "MAX_PUBLISHED_STANDINGS_ROWS", positions)
    assert adapter.validate_startup_config(env="production") == ()
    monkeypatch.setattr(adapter, "MAX_PUBLISHED_STANDINGS_ROWS", positions - 1)
    with pytest.raises(adapter.ConfigError, match=f"{positions} standings positions"):
        adapter.validate_startup_config(env="production")


@pytest.mark.parametrize("damage", ["no_medians", "empty_medians", "not_a_database"])
def test_an_artifact_the_route_cannot_read_is_unavailable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, damage: str
) -> None:
    """Tester B3: the route's other closed paths -- an unbuilt artifact, and a file that is not a
    database -- each answer the one 503, never an empty payload."""
    from app.adapter import main as adapter

    db = tmp_path / "pipeline.db"
    if damage in ("no_medians", "empty_medians"):
        # Second Tester B1: an EMPTY `px_median` is the case REQ-API-008's guard exists for; with
        # the table dropped the query fails anyway and cannot tell the guard from its absence.
        _seeded_db(db)
        with sqlite3.connect(db) as conn:
            conn.execute("DROP TABLE px_median" if damage == "no_medians" else "DELETE FROM px_median")
    else:
        db.write_bytes(b"not a database at all" * 100)
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    response = TestClient(adapter.app).get("/v1/boards")
    assert response.status_code == 503
    assert response.json()["error"]["code"] == "evidence_unavailable"


def test_the_boot_check_leaves_an_unopenable_artifact_to_the_database_check(tmp_path: Path) -> None:
    """Tester B3: when the artifact cannot be opened at all, `_database_unusable` names the problem;
    this check adds nothing rather than a second, vaguer line."""
    from app.adapter import main as adapter

    assert adapter._standings_problem(tmp_path) is None  # a directory, not a database
    garbage = tmp_path / "garbage.db"
    garbage.write_bytes(b"not a database at all" * 100)
    assert adapter._standings_problem(garbage) is None


def test_an_artifact_the_process_may_not_open_is_unavailable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Tester B3: a file that exists and cannot be opened (its permissions) answers the one 503."""
    from app.adapter import main as adapter

    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    db.chmod(0o000)
    try:
        monkeypatch.setenv("MODEL_RANKING_DB", str(db))
        response = TestClient(adapter.app).get("/v1/boards")
    finally:
        db.chmod(0o600)
    assert response.status_code == 503
    assert response.json()["error"]["code"] == "evidence_unavailable"


def test_a_board_with_no_evaluation_date_says_so() -> None:
    """Second Tester M1: five of the 63 boards publish no run date; theirs is null, never invented."""
    conn = _conn()
    _score(conn, "epoch_chess", "Chess puzzles", "% correct", "a", "a", 1.0)
    assert _board(_payload(conn), "epoch_chess")["evidence_date"] is None


def test_equal_scores_on_one_date_disclose_the_first_harness_then_name() -> None:
    """Second Tester M2: the last tie-breaks for a model's evidence row, as `category_ranking`."""
    conn = _conn()
    for raw, harness, effort in (("z-name", "b-harness", "low"), ("y-name", "a-harness", "max"),
                                 ("x-name", "a-harness", "high")):
        conn.execute(
            "INSERT INTO scores (raw_name, model_id, benchmark, metric, score, harness, effort, run_date, "
            "source, source_url, observed_at) VALUES (?, 'a', 'Chess puzzles', '% correct', 5, ?, ?, "
            "'2026-09-18', 'epoch_chess', 'u', '2026-09-25T00:00:00+00:00')", (raw, harness, effort))
    board = _board(_payload(conn), "epoch_chess")
    assert [s["effort"] for s in board["standings"]] == ["high"]  # a-harness, then x-name


def test_the_engines_standings_bound_is_the_one_the_record_measures_against() -> None:
    """Second Tester M3: the engine-side half of the ceiling pin (the phone's is 4 MiB). Read from
    the source rather than the live value, which an environment variable may override (third
    Tester M4: the first version checked nothing when the variable was set)."""
    from app.adapter import main as adapter
    from app.workflows import serving_bounds

    # The default is defined once, where the refresh reads it too (D-173 clause 4, #57); the table's
    # value, not the live one, which an environment variable may override.
    assert serving_bounds._DEFAULTS["MODEL_RANKING_MAX_PUBLISHED_STANDINGS_ROWS"] == "25000"
    # ...and the bound in force is that default, or exactly what the environment set (fourth Tester
    # M2: a multiplier on the default passed the source check).
    import os

    assert int(
        os.environ.get("MODEL_RANKING_MAX_PUBLISHED_STANDINGS_ROWS", "25000")) == adapter.MAX_PUBLISHED_STANDINGS_ROWS


def test_the_evidence_tie_break_is_harness_before_name() -> None:
    """Third Tester M2: a-harness wins although its name sorts last."""
    conn = _conn()
    for raw, harness, effort in (("a-name", "b-harness", "low"), ("z-name", "a-harness", "max")):
        conn.execute(
            "INSERT INTO scores (raw_name, model_id, benchmark, metric, score, harness, effort, run_date, "
            "source, source_url, observed_at) VALUES (?, 'a', 'Chess puzzles', '% correct', 5, ?, ?, "
            "'2026-09-18', 'epoch_chess', 'u', '2026-09-25T00:00:00+00:00')", (raw, harness, effort))
    assert [s["effort"] for s in _board(_payload(conn), "epoch_chess")["standings"]] == ["max"]


def test_only_exactly_equal_scores_share_a_position() -> None:
    """Third Tester M3: 55.4 and 55.2 round alike at the output boundary but are not tied."""
    conn = _conn()
    _score(conn, "epoch_chess", "Chess puzzles", "% correct", "a", "a", 55.4)
    _score(conn, "epoch_chess", "Chess puzzles", "% correct", "b", "b", 55.2)
    assert [(s["model"], s["position"]) for s in _board(_payload(conn), "epoch_chess")["standings"]] == [
        ("a", 1), ("b", 2)]


def test_a_boards_date_ignores_rows_its_effort_policy_excludes(monkeypatch: pytest.MonkeyPatch) -> None:
    """Fourth Tester M1: DeepSWE stood at `high`, so a newer `max` run did not date the board."""
    pin_agentic_to_deepswe(monkeypatch)  # D-265: the effort contract is read on DeepSWE, the board it was written for
    conn = _conn()
    _score(conn, "epoch_deepswe_external", "DeepSWE", "% resolved", "a_high", "a", 50.0, effort="high",
           run_date="2026-08-01")
    _score(conn, "epoch_deepswe_external", "DeepSWE", "% resolved", "a_max", "a", 70.0, effort="max",
           run_date="2026-09-20")
    assert _board(_payload(conn), "epoch_deepswe_external")["evidence_date"] == "2026-08-01"


def test_a_boards_date_is_its_newest_kept_row_not_its_best_one() -> None:
    """Fifth Tester M1: a model's lower, newer run dates the board too -- the board was evaluated
    then, whichever row a standing uses."""
    conn = _conn()
    _score(conn, "epoch_chess", "Chess puzzles", "% correct", "a_best", "a", 70.0, run_date="2026-08-01")
    _score(conn, "epoch_chess", "Chess puzzles", "% correct", "a_later", "a", 50.0, run_date="2026-09-10")
    assert _board(_payload(conn), "epoch_chess")["evidence_date"] == "2026-09-10"


def _declared_metrics() -> set[str]:
    """Every metric a client or a board registry in `src/app` declares, read from the source: a
    `*METRIC` constant, or a `metric=` string argument."""
    import ast

    root = Path(__file__).resolve().parents[2] / "src" / "app"
    metrics: set[str] = set()
    for path in sorted(root.rglob("*.py")):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if (isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant)
                    and isinstance(node.value.value, str)
                    and any(isinstance(t, ast.Name) and t.id.endswith("METRIC") for t in node.targets)):
                metrics.add(node.value.value)
            if (isinstance(node, ast.keyword) and node.arg == "metric" and isinstance(node.value, ast.Constant)
                    and isinstance(node.value.value, str)):
                metrics.add(node.value.value)
    return metrics


def test_every_metric_a_source_declares_has_a_direction() -> None:
    """M17 milestone review M1: a metric missing from `HIGHER_IS_BETTER` makes `/v1/boards` answer 503
    for EVERY board, and nothing compared the metrics the clients declare with that set. Derived from
    the source, so a new board's metric fails here, in CI, before any artifact carries it."""
    from app.workflows.standings import HIGHER_IS_BETTER

    declared = _declared_metrics()
    assert len(declared) >= 4, f"too few metrics found; this reads the wrong tree: {declared}"
    missing = sorted(declared - HIGHER_IS_BETTER)
    assert not missing, f"metrics with no declared direction: {missing}"



def test_every_registered_board_metric_has_a_direction() -> None:
    """M17 closure Tester T3 (#92): the walker above reads `*METRIC` constants and `metric=` keywords,
    and missed a dataclass field's default (`ArenaSlice`'s shape). The registries every board comes
    from are walked here, whatever spelling put the metric there."""
    from app.clients.arena import METRIC as ARENA_METRIC
    from app.clients.arena_slices import ARENA_SLICES
    from app.workflows.sources import EPOCH_BOARDS
    from app.workflows.standings import HIGHER_IS_BETTER

    registered = {ARENA_METRIC} | {s.metric for s in ARENA_SLICES} | {b.metric for b in EPOCH_BOARDS}
    assert len(registered) >= 3, registered
    assert sorted(registered - HIGHER_IS_BETTER) == []


def test_the_boards_memo_keeps_no_more_than_a_few_artifacts(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """W4 Tester T8 (#55, D-173 clause 5): every nightly publish is a new artifact identity, and one
    payload holds about 2.3 MB on today's artifact. Without its clear the memo keeps one per night
    for the life of the engine; nothing held the clear."""
    from app.adapter import main as adapter

    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    client = TestClient(adapter.app)
    for night in range(6):
        published = tmp_path / f"night-{night}.db"
        _seeded_db(published)
        published.replace(db)
        assert client.get("/v1/boards").status_code == 200
    assert len(adapter._BOARDS_MEMO) <= 3
