"""#642 (D-258): a model with no curated rule and no price reaches the served artifact from a recent score.

The owner (2026-12-01, translated): "when a new model comes out, nothing should have to be done by hand." A name no
rule matches registers from its score alone when it is young (`test_model_age_642.py`: a release date inside
`SCORE_ONLY_WINDOW_DAYS`, or, undated, first seen inside it after the backlog) and one of its rows is dated inside
the window. An older or undated row does not register it. A derived id that is not itself a valid display is never
served as a model's name (#631).
"""

from __future__ import annotations

import dataclasses
import datetime as dt
import json
import sqlite3
from pathlib import Path

from app.clients.fakes import FakeRawSource
from app.workflows import public, registry, sources
from app.workflows.build import build
from app.workflows.registry import derive_identity, reconcile
from app.workflows.schema import connect

from .test_build import PLANS_YAML, ROSTERS_YAML, _sources
from .test_d194_build_path import PRICES
from .test_terminalbench_4 import FILES, LISTING, _raw, _submission

TODAY = dt.datetime.now(tz=dt.UTC).date()
#: Read lazily, so each test fails on its own behaviour before the constant exists.
WINDOW = getattr(registry, "SCORE_ONLY_WINDOW_DAYS", 365)
#: A model no rule, alias or price source knows: what a new release looks like on its first night.
NEW = "acme/zeta-9-nova"


def _id(name: str) -> str:
    derived = derive_identity(name.rsplit("/", 1)[-1])
    assert derived is not None
    return derived.model_id


def _conn(scores: list[tuple[str, str | None]], prices: list[str] = (),  # type: ignore[assignment]
          seen: dt.date = TODAY) -> sqlite3.Connection:
    """`scores` on a board, each name first seen on `seen`: a new model, so its age is no bar."""
    conn = connect(":memory:")
    conn.executemany("INSERT OR IGNORE INTO name_history VALUES (?, ?)", [(n, seen.isoformat()) for n, _ in scores])
    conn.executemany(
        "INSERT INTO pricing (alias, input_per_m, output_per_m, source, source_url, observed_at) "
        "VALUES (?, 1, 2, 'litellm', 'u', 'z')", [(a,) for a in prices])
    conn.executemany(
        "INSERT INTO scores (raw_name, benchmark, metric, score, harness, effort, run_date, source, source_url, "
        "observed_at) VALUES (?, 'B', 'm', 70, 'none', 'unspecified', ?, 'epoch_x', 'u', 'z')", scores)
    conn.commit()
    return conn


def _registered(conn: sqlite3.Connection) -> set[str]:
    return {row[0] for row in conn.execute("SELECT id FROM models")}


def test_the_window_is_one_constant_of_twelve_months() -> None:
    assert registry.SCORE_ONLY_WINDOW_DAYS == 365


def _night(tmp_path: Path, name: str, live: Path | None, *, with_new: bool) -> Path:
    """One night's build through `build()`, the refresh's own entry point, carrying `live`'s history; Terminal-Bench
    4.0 lists `NEW` when `with_new`."""
    files = dict(FILES)
    if with_new:
        files[f"{TODAY.isoformat()}-acme-zeta-9-nova-claude-code.json"] = _submission(
            NEW, "claude-code", None, "none", 41.2, TODAY.isoformat(), 100.0)
    board = next(s for s in sources.REMOTE_SOURCES if s.name == "terminalbench_4_1")
    board = dataclasses.replace(board, client=lambda: FakeRawSource("terminalbench_4_1", _raw(files), url=LISTING),
                                minimum_rows=1)
    path = tmp_path / name
    conn = connect(str(path))
    build(conn, plans_yaml=PLANS_YAML, rosters_yaml=ROSTERS_YAML, sources=(*_sources(pricing=PRICES), board), minimum_models=2,
          carry_from=live, now=dt.datetime.combine(TODAY, dt.time(3), tzinfo=dt.UTC))
    conn.close()
    return path


def _served(tmp_path: Path, *, first_night_has_new: bool = False) -> Path:
    """The public artifact of the second night with this rule: the first night recorded the backlog, the second
    met `NEW` on Terminal-Bench 4.0 (or met it again, when the first night already had it)."""
    first = _night(tmp_path, "first.db", None, with_new=first_night_has_new)
    second = _night(tmp_path, "second.db", first, with_new=True)
    served = tmp_path / "public.db"
    public.derive(second, served)
    return served


def test_a_rule_less_price_less_model_dated_today_reaches_the_served_artifact(tmp_path: Path) -> None:
    """covers #642 (e): the served artifact registers the new model, under its board's spelling."""
    served = _served(tmp_path)
    with sqlite3.connect(served) as out:
        model = out.execute("SELECT id, display FROM models WHERE id = ?", (_id(NEW),)).fetchone()
        linked = out.execute("SELECT COUNT(*) FROM scores WHERE model_id = ?", (_id(NEW),)).fetchone()[0]
    assert model == (_id(NEW), "zeta-9-nova"), model
    assert linked == 1


def test_a_model_already_on_a_board_the_first_night_is_the_backlog(tmp_path: Path) -> None:
    """The other half of the owner's rule: what boards listed before this rule's first night stays out."""
    served = _served(tmp_path, first_night_has_new=True)
    with sqlite3.connect(served) as out:
        assert out.execute("SELECT 1 FROM models WHERE id = ?", (_id(NEW),)).fetchone() is None


def test_a_score_dated_inside_the_window_registers_a_model_with_no_price() -> None:
    edge = (TODAY - dt.timedelta(days=WINDOW)).isoformat()
    conn = _conn([("Zeta 9 Nova", edge)])
    reconcile(conn, today=TODAY)
    assert _registered(conn) == {_id("zeta-9-nova")}


def test_a_score_older_than_the_window_registers_nothing() -> None:
    old = (TODAY - dt.timedelta(days=WINDOW + 1)).isoformat()
    conn = _conn([("Zeta 9 Nova", old)])
    report = reconcile(conn, today=TODAY)
    assert _registered(conn) == set()
    assert "Zeta 9 Nova" in report.dropped_names


def test_an_undated_row_registers_nothing() -> None:
    conn = _conn([("Zeta 9 Nova", None)])
    reconcile(conn, today=TODAY)
    assert _registered(conn) == set()


def test_one_recent_row_is_enough_among_old_ones() -> None:
    conn = _conn([("Zeta 9 Nova", "2020-01-01"), ("zeta-9-nova_high", TODAY.isoformat())])
    reconcile(conn, today=TODAY)
    assert _registered(conn) == {_id("zeta-9-nova")}


def test_a_curated_id_is_still_never_taken_by_a_score_only_one() -> None:
    """D-157 clause 1: `o3_minimal` derives to `o3`, which a curated rule owns."""
    conn = _conn([("o3_minimal", TODAY.isoformat())])
    reconcile(conn, today=TODAY)
    assert "o3" not in _registered(conn) or conn.execute(
        "SELECT COUNT(*) FROM scores WHERE model_id = 'o3'").fetchone()[0] == 0


def test_a_derived_id_that_is_no_valid_display_is_never_served_as_a_name() -> None:
    """#631: when no spelling passes the display bound, the id was served as the name with no bound."""
    long = "a" * 70
    for prices in ([f"acme/{long}"], []):
        conn = _conn([(long, TODAY.isoformat())], prices)
        report = reconcile(conn, today=TODAY)
        assert conn.execute("SELECT COUNT(*) FROM models WHERE length(display) > 64").fetchone()[0] == 0
        assert long in report.dropped_names, prices


def test_the_build_passes_its_own_date_to_the_window() -> None:
    """A build of an older day reads the window from that day, so a dry run on a kept state is reproducible."""
    then = dt.date(2026, 11, 30)
    conn = _conn([("Zeta 9 Nova", "2025-12-01")], seen=then)
    reconcile(conn, today=then)
    assert _registered(conn) == {_id("zeta-9-nova")}
    conn = _conn([("Zeta 9 Nova", "2025-11-29")], seen=then)
    reconcile(conn, today=then)
    assert _registered(conn) == set()


def test_the_fixture_model_is_unknown_to_every_rule_and_price() -> None:
    from app.workflows.registry import canonicalize

    assert canonicalize("zeta-9-nova") is None
    assert all("zeta" not in name for name in json.loads(PRICES))


def test_an_id_with_no_letter_is_no_model() -> None:
    """`Command R+ (08-2024)` splits at its `+` as an agent and a model; the remainder `08-2024` names no
    product, so a recent score alone must not register it."""
    assert derive_identity("08-2024") is None
    conn = _conn([("Command R+ (08-2024)", TODAY.isoformat())])
    reconcile(conn, today=TODAY)
    assert _registered(conn) == set()
