"""A model's age and kind, for the score-only rule (D-258 clause 2, #642).

A model no curated rule matches and no price source carries registers from a score alone only when it is young:
released within `registry.SCORE_ONLY_WINDOW_DAYS` by a source that dates releases (Epoch's `model_metadata.csv`,
models.dev; LiteLLM dates none), or, when no source dates it, first seen on a board within that window by this
artifact's own history. A board row's date does not say a model's age: Arena stamps every row with its board's
publish date, so a 2023 model reads as this week's.

This module keeps the two records the rule reads, and imports nothing from the registry, which reads them:

- `model_facts`: what a source says of a model, under the source's own name -- its release date, and a flag it
  sets: `unreleased` (Epoch's accessibility) or `router` (a models.dev family that names a router, not a model).
- `name_history`: the night each board name was first seen, carried from the live artifact. On the first night the
  table exists every name already on a board is recorded with no date: that backlog's age is unknown, so it never
  registers from a score alone, while a name first seen on any later night is dated that night.
"""

from __future__ import annotations

import contextlib
import datetime as dt
import re
import sqlite3
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from app.workflows.schema import open_readonly, reset_source

#: The flag values `model_facts` accepts (its CHECK constraint says the same).
UNRELEASED = "unreleased"
ROUTER = "router"

#: models.dev's `family` for an entry that routes requests to other models (`model-router`, `auto`): the
#: catalogue's own word that the entry is a configuration, not a model.
ROUTER_FAMILY = re.compile(r"(?:\A|-)(?:router|auto)(?:-|\Z)")


#: The longest name a source's fact is kept under: about twice the longest a board carried on 2026-12-11 (76
#: characters). A longer one names no product a board ranks.
MAX_NAME_CHARS = 160


@dataclass(frozen=True)
class FactRow:
    raw_name: str
    released: str | None
    flag: str | None


def calendar_date(value: object) -> str | None:
    """`value` as a calendar date (`YYYY-MM-DD`), or None when it is not one."""
    if not isinstance(value, str):
        return None
    try:
        return dt.date.fromisoformat(value.strip()[:10]).isoformat()
    except ValueError:
        return None


def merged(rows: Iterable[FactRow]) -> list[FactRow]:
    """One row per name: its earliest release date, and a flag if any row sets one (`unreleased` first). A name
    a source lists twice keeps the release that makes it oldest, so a second listing never makes a model young."""
    by_name: dict[str, FactRow] = {}
    for row in rows:
        name = row.raw_name.strip()
        if not name or len(name) > MAX_NAME_CHARS:
            continue
        old = by_name.get(name)
        if old is None:
            by_name[name] = FactRow(name, row.released, row.flag)
            continue
        dates = [d for d in (old.released, row.released) if d]
        flags = {f for f in (old.flag, row.flag) if f}
        by_name[name] = FactRow(name, min(dates) if dates else None,
                                UNRELEASED if UNRELEASED in flags else (ROUTER if flags else None))
    return list(by_name.values())


def store_facts(conn: sqlite3.Connection, rows: Iterable[FactRow], *, source: str, source_url: str,
                observed_at: str) -> int:
    """Replace `source`'s facts (the build's working-set rule, REQ-ING-004). Returns the rows stored."""
    kept = merged(rows)
    with conn:
        reset_source(conn, "model_facts", source)
        conn.executemany(
            "INSERT INTO model_facts (raw_name, released, flag, source, source_url, observed_at)"
            " VALUES (?,?,?,?,?,?)",
            [(r.raw_name, r.released, r.flag, source, source_url, observed_at) for r in kept])
    return len(kept)


def _has(conn: sqlite3.Connection, table: str) -> bool:
    return conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone() is not None


def facts(conn: sqlite3.Connection) -> list[tuple[str, str | None, str | None]]:
    """Every (name, release date, flag) the sources gave; none from an artifact older than the table."""
    if not _has(conn, "model_facts"):
        return []
    return [(name, released, flag) for name, released, flag in
            conn.execute("SELECT raw_name, released, flag FROM model_facts")]


def record_names(conn: sqlite3.Connection, live: Path | None, today: dt.date) -> int:
    """Carry the live artifact's `name_history`, then date every board name it does not hold with `today`.

    When the live artifact has no history (the first night this table exists, or no live artifact at all), every
    name on a board tonight is recorded undated: the backlog. Returns the names dated tonight."""
    carried = _carry(conn, live)
    names = [(name,) for (name,) in conn.execute("SELECT DISTINCT raw_name FROM scores")]
    with conn:
        if not carried:
            conn.executemany("INSERT OR IGNORE INTO name_history (raw_name, first_seen) VALUES (?, NULL)", names)
            return 0
        before = conn.execute("SELECT COUNT(*) FROM name_history").fetchone()[0]
        conn.executemany("INSERT OR IGNORE INTO name_history (raw_name, first_seen) VALUES (?, ?)",
                         [(name, today.isoformat()) for (name,) in names])
        return int(conn.execute("SELECT COUNT(*) FROM name_history").fetchone()[0] - before)


def _carry(conn: sqlite3.Connection, live: Path | None) -> bool:
    """Copy the live artifact's `name_history`. False when there is none to copy: no live artifact, one older than
    the table, one that cannot be read, or an empty table -- each read as the first night, never as a history in
    which every name is new."""
    if live is None or not Path(live).is_file():
        return False
    try:
        source = open_readonly(live)
    except sqlite3.Error:
        return False
    try:
        if not _has(source, "name_history"):
            return False
        rows = source.execute("SELECT raw_name, first_seen FROM name_history").fetchall()
    except sqlite3.Error:
        return False
    finally:
        with contextlib.suppress(sqlite3.Error):
            source.close()
    if not rows:
        # #642's security review, M2: an empty history dated every board name tonight and admitted the backlog.
        return False
    with conn:
        conn.executemany("INSERT OR IGNORE INTO name_history (raw_name, first_seen) VALUES (?, ?)",
                         [(name, calendar_date(first)) for name, first in rows])
    return True


def first_seen(conn: sqlite3.Connection) -> dict[str, str | None]:
    """Each recorded board name's first night, None for the backlog. An artifact older than the table records
    none, and a name with no record is the backlog: the rule fails closed."""
    if not _has(conn, "name_history"):
        return {}
    return {name: first for name, first in conn.execute("SELECT raw_name, first_seen FROM name_history")}
