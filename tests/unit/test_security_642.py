"""#642's Security-Reviewer verdict (`docs/reviews/enhancement-issue-642-score-only-models-security.md`, MINOR):

- M1: a board name of a few kilobytes of blanks made two of the registry's patterns run for minutes (cubic, then
  quadratic), so one hostile name could cost a night's build. The patterns read a run of blanks once (possessive);
  the name is still read and bounded as INV-58 holds, never dropped for its length.
- M2: a live artifact whose `name_history` exists but is empty dated every board name tonight, admitting the whole
  backlog: an empty history is the first night, as an unreadable one is.
- M3: the public artifact's derivation cleaned a left-out source's rows from a hand-kept list of tables, and
  `model_facts` was not on it; every table with a `source` column is now cleaned and counted.
"""

from __future__ import annotations

import datetime as dt
import sqlite3
import time
from pathlib import Path

from app.workflows import model_age, registry
from app.workflows.registry import reconcile
from app.workflows.schema import connect

TODAY = dt.date(2026, 12, 12)


def test_a_name_of_kilobytes_of_blanks_is_read_in_well_under_a_second() -> None:
    hostile = "Zeta" + " " * 6000 + "Orb"
    conn = connect(":memory:")
    conn.execute("INSERT INTO pricing (alias, input_per_m, output_per_m, source, source_url, observed_at) "
                 "VALUES ('x/zeta-orb', 1, 2, 'litellm', 'u', 'z')")
    for name in ("zeta-orb-2506", hostile):
        conn.execute("INSERT INTO scores (raw_name, benchmark, metric, score, harness, effort, run_date, source, "
                     "source_url, observed_at) VALUES (?, 'B', 'm', 1, 'none', 'unspecified', ?, 'arena', 'u', 'z')",
                     (name, TODAY.isoformat()))
        conn.execute("INSERT INTO name_history VALUES (?, ?)", (name, TODAY.isoformat()))
    conn.commit()
    start = time.monotonic()
    reconcile(conn, today=TODAY)
    assert time.monotonic() - start < 2.0
    assert all(len(display) <= 64 for (display,) in conn.execute("SELECT display FROM models"))


def test_a_facts_name_longer_than_any_boards_is_not_kept() -> None:
    """76 characters is the longest board name on 2026-12-11 (`EPAM AI/Run Developer Agent v20241212 + ...`)."""
    assert model_age.MAX_NAME_CHARS >= 2 * 76
    assert model_age.merged([model_age.FactRow("z" * (model_age.MAX_NAME_CHARS + 1), "2026-01-01", None)]) == []


def test_the_patterns_stay_fast_on_a_long_run_of_blanks() -> None:
    """The possessive patterns end the cubic case; they are still quadratic on a run of blanks (release-security M34,
    a `docs/later.md` row), which this length stays far inside."""
    text = "Zeta" + " " * 3000 + "Orb"
    start = time.monotonic()
    registry._undated(text, "zeta-orb")
    registry._affix_forms(text + " together")
    assert time.monotonic() - start < 1.0


def test_an_empty_history_is_the_first_night(tmp_path: Path) -> None:
    live = tmp_path / "live.db"
    connect(str(live)).close()  # every table, `name_history` empty
    conn = connect(":memory:")
    conn.execute("INSERT INTO scores (raw_name, benchmark, metric, score, harness, source, source_url, observed_at)"
                 " VALUES ('Vicuna 13B', 'B', 'm', 1, 'none', 'arena', 'u', 'z')")
    model_age.record_names(conn, live, TODAY)
    assert model_age.first_seen(conn) == {"Vicuna 13B": None}


def test_a_left_out_sources_facts_leave_the_public_artifact(tmp_path: Path, monkeypatch) -> None:  # type: ignore[no-untyped-def]
    from app.workflows import public

    from .test_public_artifact import _seeded_db

    monkeypatch.setitem(public.LEFT_OUT, "epoch_access", "planted for M3")
    built, served = tmp_path / "built.db", tmp_path / "public.db"
    _seeded_db(built)
    with sqlite3.connect(built) as conn:
        conn.execute("INSERT INTO model_facts (raw_name, released, flag, source, source_url, observed_at)"
                     " VALUES ('x', '2026-01-01', NULL, 'epoch_access', 'u', 'z')")
    public.derive(built, served)
    with sqlite3.connect(served) as conn:
        assert conn.execute("SELECT count(*) FROM model_facts WHERE source = 'epoch_access'").fetchone()[0] == 0


def test_the_survivor_check_counts_every_table_with_a_source(tmp_path: Path, monkeypatch) -> None:  # type: ignore[no-untyped-def]
    """A table the removal misses stops the derivation, whichever table it is."""
    import pytest

    from app.workflows import public

    from .test_public_artifact import _seeded_db

    monkeypatch.setitem(public.LEFT_OUT, "epoch_access", "planted for M3")
    monkeypatch.delitem(public._REMOVE, "model_facts", raising=False)
    built, served = tmp_path / "built.db", tmp_path / "public.db"
    _seeded_db(built)
    with sqlite3.connect(built) as conn:
        conn.execute("INSERT INTO model_facts (raw_name, released, flag, source, source_url, observed_at)"
                     " VALUES ('x', '2026-01-01', NULL, 'epoch_access', 'u', 'z')")
    with pytest.raises(ValueError, match="survived"):
        public.derive(built, served)
