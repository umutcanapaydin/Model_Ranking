"""#648 and #647, the release Security-Reviewer's delta 2026-12-18c: the bounds of the new join and the new display.

#648 joins a board name to the model its words before a quantization word name. The join must not open a door the
grammar keeps shut: a name the grammar refuses (a fine-tune, a moving alias, a `-latest` name) is not joined to a
model through the cut, and a name whose cut names no model already staged or registered moves no row.
#647 serves a priced lower-case slug under its words capitalised. That name must still be a bounded spelling of the
same model (INV-58's terms): a slug too long or one that would read as another id keeps its own bounded spelling.
covers #648, #647 (Security-Reviewer, release delta 2026-12-18c)
"""

from __future__ import annotations

import datetime as dt
import sqlite3

import pytest

from app.workflows.registry import _DISPLAY, derive_identity, reconcile
from app.workflows.schema import connect

TODAY = dt.date(2026, 12, 14)


def _conn(scores: list[str], prices: list[str] = ()) -> sqlite3.Connection:  # type: ignore[assignment]
    conn = connect(":memory:")
    conn.executemany(
        "INSERT INTO pricing (alias, input_per_m, output_per_m, source, source_url, observed_at) "
        "VALUES (?, 1, 2, 'litellm', 'u', 'z')", [(a,) for a in prices])
    conn.executemany(
        "INSERT INTO scores (raw_name, benchmark, metric, score, harness, effort, run_date, source, source_url, "
        "observed_at) VALUES (?, 'B', 'm', 70, 'none', 'unspecified', ?, 'arena', 'u', 'z')",
        [(s, TODAY.isoformat()) for s in scores])
    conn.executemany("INSERT INTO name_history VALUES (?, ?)", [(s, TODAY.isoformat()) for s in scores])
    conn.commit()
    return conn


def _model_of(conn: sqlite3.Connection, raw_name: str) -> str | None:
    row = conn.execute("SELECT model_id FROM scores WHERE raw_name = ?", (raw_name,)).fetchone()
    return row[0] if row else None


@pytest.mark.parametrize("child", [
    "ft:zeta-9-fp8-acme",            # a fine-tune is its owner's model (D-157)
    "zeta-9-latest-fp8-acme",        # a moving `-latest` name names no one release (D-166)
])
def test_a_name_the_grammar_refuses_is_not_joined_through_the_cut(child: str) -> None:
    """The cut `zeta-9` names a registered model, but the whole name is one the grammar refuses: no row moves."""
    conn = _conn([child, "Zeta 9"], prices=["acme/zeta-9"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, child) is None
    assert _model_of(conn, "Zeta 9") == "zeta9"


def test_a_cut_that_is_a_moving_alias_joins_nothing() -> None:
    """`deepseek-chat` is a moving alias: the name before the quantization word derives no model, so the name stays
    as itself, and no row is linked to the alias."""
    conn = _conn(["deepseek-chat-fp8-acme", "deepseek-chat"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "deepseek-chat") is None
    assert _model_of(conn, "deepseek-chat-fp8-acme") == "deepseek-chat-fp8-acme"


def test_a_cut_naming_no_staged_or_registered_model_moves_no_row() -> None:
    """The right side of a hosted pair is a name, never a model: nothing is registered under it."""
    conn = _conn(["zeta-9-nova-fp8-acme", "Zeta 8"], prices=["acme/zeta-8"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "zeta-9-nova-fp8-acme") == "zeta9-nova-fp8-acme"
    assert "zeta9-nova" not in {row[0] for row in conn.execute("SELECT id FROM models")}


@pytest.mark.parametrize("slug", [
    "hy4-flash",
    "zeta-9-" + "x" * 70,                     # past the 64-character bound
    "zeta-9-mini-preview-0613",
    "zeta-9-gpt-deepseek-minimax",            # words the registry spells in mixed case
    "zeta-9-v2.1-mini",                       # a dotted version, not a dotted route
    "global.acme.zeta-9",                     # a dotted route keeps its spelling
])
def test_a_capitalised_display_is_still_a_bounded_spelling_of_the_same_model(slug: str) -> None:
    """INV-58's terms hold for #647's display: a bounded spelling of the closed alphabet that reads as the model, or
    the model is not served at all (#631)."""
    conn = _conn([f"openrouter/acme/{slug}"], prices=[f"acme/{slug}"])
    reconcile(conn, today=TODAY)
    for model_id, display in conn.execute("SELECT id, display FROM models"):
        assert _DISPLAY.fullmatch(display), display
        assert len(display) <= 64
        derived = derive_identity(display, media=True) or derive_identity(display)
        assert derived is not None and derived.model_id == model_id, (display, model_id)


def test_a_capitalised_display_never_takes_another_models_name() -> None:
    """Two priced slugs that differ by one word are two models with two names, never one name for both."""
    conn = _conn(["openrouter/acme/zeta-9-flash", "openrouter/acme/zeta-9-flash-lite"],
                 prices=["acme/zeta-9-flash", "acme/zeta-9-flash-lite"])
    reconcile(conn, today=TODAY)
    displays = dict(conn.execute("SELECT id, display FROM models").fetchall())
    assert displays == {"zeta9-flash": "Zeta 9 Flash", "zeta9-flash-lite": "Zeta 9 Flash Lite"}
