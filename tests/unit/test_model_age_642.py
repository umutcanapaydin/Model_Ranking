"""#642 (D-258 clause 2 as the owner amended it on 2026-12-11): a model registers from a score alone only when it is
young, and only when it is a model.

The owner (2026-12-11, translated): "the threshold must look at the model's age. If its release date is known from
a source (Epoch model_metadata, models.dev, LiteLLM) and it is within the last 12 months, it gets in. If its release
date is not known, it gets in only if our state first saw it AFTER this change (first_seen). Today's undated backlog
stays out." And: "non-models stay out: rows the source marks as an agent or a configuration, and entries whose name
says internal, experimental, pre-release or fallback, or that the source marks unreleased. A general rule, not a
list of names."

A board row's own date is no age: Arena stamps every row with its board's publish date, so Vicuna 13B (2023) read
as this week's on the 2026-11-30 dry run.
"""

from __future__ import annotations

import datetime as dt
import json
import sqlite3
from pathlib import Path

import pytest

from app.workflows import model_age, registry
from app.workflows.registry import derive_identity, reconcile
from app.workflows.schema import connect

TODAY = dt.date(2026, 12, 11)
WINDOW = registry.SCORE_ONLY_WINDOW_DAYS


def _id(name: str) -> str:
    derived = derive_identity(name)
    assert derived is not None
    return derived.model_id


def _conn(names: list[str], *, seen: dt.date | str | None = TODAY, released: dict[str, str | None] | None = None,
          flags: dict[str, str] | None = None, run_date: str = TODAY.isoformat(),
          prices: list[str] = ()) -> sqlite3.Connection:  # type: ignore[assignment]
    """A state with `names` on a board dated `run_date`; each first seen on `seen` (None: the backlog; "absent": no
    history row at all); `released` and `flags` as a source's facts under the given spellings."""
    conn = connect(":memory:")
    conn.executemany(
        "INSERT INTO pricing (alias, input_per_m, output_per_m, source, source_url, observed_at) "
        "VALUES (?, 1, 2, 'litellm', 'u', 'z')", [(a,) for a in prices])
    conn.executemany(
        "INSERT INTO scores (raw_name, benchmark, metric, score, harness, effort, run_date, source, source_url, "
        "observed_at) VALUES (?, 'B', 'm', 70, 'none', 'unspecified', ?, 'arena', 'u', 'z')",
        [(n, run_date) for n in names])
    if seen != "absent":
        conn.executemany("INSERT INTO name_history (raw_name, first_seen) VALUES (?, ?)",
                         [(n, seen.isoformat() if isinstance(seen, dt.date) else None) for n in names])
    for name, date in (released or {}).items():
        conn.execute("INSERT INTO model_facts (raw_name, released, flag, source, source_url, observed_at) "
                     "VALUES (?, ?, NULL, 'models_dev', 'u', 'z')", (name, date))
    for name, flag in (flags or {}).items():
        conn.execute("INSERT INTO model_facts (raw_name, released, flag, source, source_url, observed_at) "
                     "VALUES (?, NULL, ?, 'epoch_access', 'u', 'z')", (name, flag))
    conn.commit()
    return conn


def _registered(conn: sqlite3.Connection) -> set[str]:
    return {row[0] for row in conn.execute("SELECT id FROM models")}


def _reason(report: registry.ReconcileReport, name: str) -> str:
    return dict(report.drop_reasons)[name]


# --- A: the model's age, never the row's ----------------------------------------------------------------------


def test_a_2023_model_on_a_board_published_this_week_stays_out() -> None:
    """The owner's finding: Arena dates Vicuna 13B's row with its board's date, so the row-date window kept it."""
    conn = _conn(["Vicuna 13B"], seen=None)
    report = reconcile(conn, today=TODAY)
    assert _registered(conn) == set()
    assert "D-258" in _reason(report, "Vicuna 13B")


def test_a_release_dated_inside_the_window_registers() -> None:
    edge = (TODAY - dt.timedelta(days=WINDOW)).isoformat()
    conn = _conn(["Zeta 9 Nova"], seen=None, released={"zeta-9-nova": edge})
    reconcile(conn, today=TODAY)
    assert _registered(conn) == {_id("Zeta 9 Nova")}


def test_a_release_dated_before_the_window_stays_out_even_when_first_seen_tonight() -> None:
    """A known release date is the model's age; a board that lists an old model late does not make it young."""
    old = (TODAY - dt.timedelta(days=WINDOW + 1)).isoformat()
    conn = _conn(["Zeta 9 Nova"], seen=TODAY, released={"Zeta-9-Nova": old})
    report = reconcile(conn, today=TODAY)
    assert _registered(conn) == set()
    assert "released" in _reason(report, "Zeta 9 Nova")


def test_the_earliest_release_date_any_source_gives_is_the_age() -> None:
    old = (TODAY - dt.timedelta(days=WINDOW + 30)).isoformat()
    conn = _conn(["Zeta 9 Nova"], seen=TODAY, released={"zeta-9-nova": TODAY.isoformat()})
    conn.execute("INSERT INTO model_facts (raw_name, released, flag, source, source_url, observed_at) "
                 "VALUES ('Zeta 9 Nova', ?, NULL, 'epoch_access', 'u', 'z')", (old,))
    reconcile(conn, today=TODAY)
    assert _registered(conn) == set()


def test_an_undated_model_first_seen_after_the_backlog_registers() -> None:
    """The permanent goal: tomorrow's model, dated by no source, still gets in."""
    conn = _conn(["Zeta 9 Nova"], seen=TODAY)
    reconcile(conn, today=TODAY)
    assert _registered(conn) == {_id("Zeta 9 Nova")}


def test_an_undated_model_in_the_backlog_stays_out() -> None:
    conn = _conn(["Zeta 9 Nova"], seen=None)
    report = reconcile(conn, today=TODAY)
    assert _registered(conn) == set()
    assert "backlog" in _reason(report, "Zeta 9 Nova")


def test_an_undated_model_first_seen_more_than_a_window_ago_stays_out() -> None:
    conn = _conn(["Zeta 9 Nova"], seen=TODAY - dt.timedelta(days=WINDOW + 1))
    reconcile(conn, today=TODAY)
    assert _registered(conn) == set()


def test_a_name_no_history_holds_is_the_backlog() -> None:
    """Fail closed: a reconcile the build did not date reads every name as of unknown age."""
    conn = _conn(["Zeta 9 Nova"], seen="absent")
    reconcile(conn, today=TODAY)
    assert _registered(conn) == set()


def test_one_backlog_spelling_makes_the_model_backlog() -> None:
    """A model already on a board under one spelling is not new because a second board spells it anew."""
    conn = _conn(["Zeta 9 Nova"], seen=None)
    conn.execute("INSERT INTO scores (raw_name, benchmark, metric, score, harness, effort, run_date, source, "
                 "source_url, observed_at) VALUES ('zeta-9-nova', 'C', 'm', 1, 'none', 'unspecified', ?, 'epoch_x',"
                 " 'u', 'z')", (TODAY.isoformat(),))
    conn.execute("INSERT INTO name_history VALUES ('zeta-9-nova', ?)", (TODAY.isoformat(),))
    conn.commit()
    reconcile(conn, today=TODAY)
    assert _registered(conn) == set()


def test_a_priced_model_is_not_judged_by_age() -> None:
    """D-157's price AND score still registers whatever the model's age: only the score-only path is new."""
    conn = _conn(["Zeta 9 Nova"], seen=None, released={"zeta-9-nova": "2020-01-01"}, prices=["acme/zeta-9-nova"])
    reconcile(conn, today=TODAY)
    assert _registered(conn) == {_id("Zeta 9 Nova")}


def test_the_row_must_still_be_recent() -> None:
    conn = _conn(["Zeta 9 Nova"], seen=TODAY, run_date="2020-01-01")
    reconcile(conn, today=TODAY)
    assert _registered(conn) == set()


# --- B: what is not a model stays out ------------------------------------------------------------------------


@pytest.mark.parametrize("name", [
    "nvila-internal-15b-v1", "amazon-nova-experimental-chat (12-10)", "gpt-5.5-pro-pre-release_xhigh",
    "Zeta 9 Nova Prerelease", "claude-fable-5-2-fallback_max",
])
def test_a_name_that_says_it_is_no_release_stays_out(name: str) -> None:
    conn = _conn([name], seen=TODAY)
    report = reconcile(conn, today=TODAY)
    assert _registered(conn) == set(), name
    assert "not a model" in _reason(report, name)


@pytest.mark.parametrize(("flag", "word"), [("unreleased", "unreleased"), ("router", "router")])
def test_a_model_its_source_flags_stays_out(flag: str, word: str) -> None:
    conn = _conn(["Zeta 9 Nova"], seen=TODAY, flags={"zeta-9-nova": flag})
    report = reconcile(conn, today=TODAY)
    assert _registered(conn) == set()
    assert word in _reason(report, "Zeta 9 Nova")


def test_a_word_inside_another_word_is_no_flag() -> None:
    """`Internalis` or `fallbacks` are not the word; the rule matches whole words only."""
    conn = _conn(["Internalis 2", "Experimentalist Pro"], seen=TODAY)
    reconcile(conn, today=TODAY)
    assert _registered(conn) == {_id("Internalis 2"), _id("Experimentalist Pro")}


# --- the facts' sources --------------------------------------------------------------------------------------


def test_models_dev_gives_release_dates_from_every_provider_and_flags_its_routers() -> None:
    from app.clients.models_dev import parse_facts

    raw = json.dumps({
        "openrouter": {"models": {
            "openrouter/fusion": {"id": "openrouter/fusion", "name": "Fusion", "release_date": "2026-06-13"},
            "acme/zeta-9-nova": {"id": "acme/zeta-9-nova", "name": "Zeta 9 Nova", "release_date": "2026-11-30"}}},
        "orcarouter": {"models": {
            "orcarouter/fusion": {"id": "orcarouter/fusion", "name": "OrcaRouter Fusion", "family": "model-router",
                                  "release_date": "2026-06-15"},
            "orcarouter/auto": {"id": "orcarouter/auto", "family": "auto", "release_date": "bad"}}},
    })
    rows = {r.raw_name: r for r in model_age.merged(parse_facts(raw))}
    assert rows["zeta-9-nova"].released == "2026-11-30"
    assert rows["Zeta 9 Nova"].flag is None
    assert rows["fusion"].flag == model_age.ROUTER
    assert rows["fusion"].released == "2026-06-13"
    assert rows["auto"].released is None


def test_epochs_metadata_gives_release_dates_and_marks_the_unreleased() -> None:
    from app.workflows.access import parse_facts

    text = ("model_version,model_group,date,display_name,organization,country,accessibility,training_compute_flop\n"
            "zeta-9-nova,g,2026-11-30,Zeta 9 Nova,o,c,API access,\n"
            "gdm-ai-co-mathematician,g,2026-05-08,AI co-mathematician,o,c,Unreleased,\n")
    rows = {r.raw_name: r for r in model_age.merged(parse_facts(text))}
    assert rows["zeta-9-nova"].released == "2026-11-30"
    assert rows["Zeta 9 Nova"].released == "2026-11-30"
    assert rows["gdm-ai-co-mathematician"].flag == model_age.UNRELEASED


def test_litellm_dates_no_release() -> None:
    """The owner named LiteLLM as a date source: its price file carries no release date (only `deprecation_date`),
    so it gives none, and this test fails the day it does."""
    from tests.unit.test_d194_build_path import PRICES

    keys = {key for entry in json.loads(PRICES).values() if isinstance(entry, dict) for key in entry}
    assert not {key for key in keys if "release" in key}


# --- the history -----------------------------------------------------------------------------------------------


def _artifact(path: Path, names: list[str], history: list[tuple[str, str | None]] | None) -> Path:
    conn = connect(str(path))
    conn.executemany("INSERT INTO scores (raw_name, benchmark, metric, score, harness, source, source_url, "
                     "observed_at) VALUES (?, 'B', 'm', 1, 'none', 'arena', 'u', 'z')", [(n,) for n in names])
    if history is None:
        conn.execute("DROP TABLE name_history")
    else:
        conn.executemany("INSERT INTO name_history VALUES (?, ?)", history)
    conn.commit()
    conn.close()
    return path


def _tonight(names: list[str]) -> sqlite3.Connection:
    conn = connect(":memory:")
    conn.executemany("INSERT INTO scores (raw_name, benchmark, metric, score, harness, source, source_url, "
                     "observed_at) VALUES (?, 'B', 'm', 1, 'none', 'arena', 'u', 'z')", [(n,) for n in names])
    return conn


def test_the_first_night_records_every_name_as_the_backlog(tmp_path: Path) -> None:
    live = _artifact(tmp_path / "live.db", ["Vicuna 13B"], history=None)
    conn = _tonight(["Vicuna 13B", "Zeta 9 Nova"])
    assert model_age.record_names(conn, live, TODAY) == 0
    assert model_age.first_seen(conn) == {"Vicuna 13B": None, "Zeta 9 Nova": None}


def test_a_later_night_dates_only_the_names_it_meets_first(tmp_path: Path) -> None:
    live = _artifact(tmp_path / "live.db", ["Vicuna 13B"], history=[("Vicuna 13B", None), ("Gone 1", "2026-12-01")])
    conn = _tonight(["Vicuna 13B", "Zeta 9 Nova"])
    assert model_age.record_names(conn, live, TODAY) == 1
    assert model_age.first_seen(conn) == {"Vicuna 13B": None, "Gone 1": "2026-12-01", "Zeta 9 Nova": "2026-12-11"}


@pytest.mark.parametrize("live", [None, "missing", "garbage"])
def test_no_readable_history_is_the_first_night_never_an_empty_one(tmp_path: Path, live: str | None) -> None:
    """Fail closed: a history that cannot be read must not date the whole backlog tonight."""
    path = None if live is None else tmp_path / "live.db"
    if live == "garbage":
        assert path is not None
        path.write_bytes(b"not a database")
    conn = _tonight(["Vicuna 13B"])
    model_age.record_names(conn, path, TODAY)
    assert model_age.first_seen(conn) == {"Vicuna 13B": None}


def test_facts_keep_a_names_oldest_release() -> None:
    rows = model_age.merged([model_age.FactRow("a", "2026-01-01", None), model_age.FactRow("a", "2024-01-01", None),
                             model_age.FactRow("a", None, model_age.ROUTER), model_age.FactRow(" ", "2026-01-01", None)])
    assert rows == [model_age.FactRow("a", "2024-01-01", model_age.ROUTER)]
