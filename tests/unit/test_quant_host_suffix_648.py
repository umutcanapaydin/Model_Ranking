"""#648 and #647, found on the live artifact after #643's first deploy (2026-12-14).

#648: `hy4-fp8-modal_high` (Epoch: `Tencent Hy4 (FP8, high)`) was served as a model of its own, because `modal` is not
a host word D-258 clause 3 knows. The owner's rule (translated): "not adding `modal` to the provider list. A suffix
after a recognised quantization affix (FP8, NVFP4, BF16, INT4, ...) counts as a provider affix and is stripped when the
remaining name matches a registered model. Otherwise leave it, and keep it in the report as a possible duplicate. Red
test first with a fabricated provider suffix we do not know today (e.g. hy4-fp8-acme)."

#647: `hy4-flash`, priced, whose only board name is the slug `openrouter/tencent/hy4-flash`, was served under its raw
id. Expected a product name, as `Hy4` and `Hy4 preview` are named.
"""

from __future__ import annotations

import datetime as dt
import sqlite3

import pytest

from app.workflows.registry import derive_identity, reconcile
from app.workflows.schema import connect

TODAY = dt.date(2026, 12, 14)


def _id(name: str) -> str:
    derived = derive_identity(name.rsplit("/", 1)[-1])
    assert derived is not None
    return derived.model_id


def _conn(scores: list[str], prices: list[str] = ()) -> sqlite3.Connection:  # type: ignore[assignment]
    """Every name first seen tonight, so each may register from its score alone."""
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


def _served(conn: sqlite3.Connection) -> set[str]:
    return {row[0] for row in conn.execute("SELECT id FROM models")}


@pytest.mark.parametrize("child", ["hy4-fp8-acme_high", "hy4-fp8-modal_high", "hy4-nvfp4-acme-cloud", "hy4-int4-acme"])
def test_a_host_suffix_after_a_quantization_word_joins_the_registered_model(child: str) -> None:
    """The live case and a host no list knows: the suffix after `fp8` is a host when `hy4` is a registered model."""
    conn = _conn([child, "Hy4"], prices=["tencent/hy4"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, child) == "hy4"
    assert _id(child.rsplit("_", 1)[0]) not in _served(conn)


def test_a_host_suffix_joins_a_score_only_model_too() -> None:
    conn = _conn(["zeta-9-nova-fp8-acme", "Zeta 9 Nova"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "zeta-9-nova-fp8-acme") == _id("Zeta 9 Nova")


def test_a_suffix_after_a_quantization_word_with_no_registered_model_stays_and_is_a_possible_duplicate() -> None:
    """Nothing to join: the name registers as itself, untouched, and the report lists it beside the name it reduces to."""
    conn = _conn(["zeta-9-nova-fp8-acme"])
    report = reconcile(conn, today=TODAY)
    assert _model_of(conn, "zeta-9-nova-fp8-acme") == _id("zeta-9-nova-fp8-acme")
    assert f"{_id('zeta-9-nova-fp8-acme')} ~ {_id('zeta-9-nova')}" in report.duplicates


def test_a_suffix_with_no_quantization_word_before_it_is_never_stripped() -> None:
    """`zeta-9-nova-acme` may be another model (as `Zeta 9 Nova Mini` is): only a quantization word marks a host."""
    conn = _conn(["zeta-9-nova-acme", "Zeta 9 Nova"])
    report = reconcile(conn, today=TODAY)
    assert _model_of(conn, "zeta-9-nova-acme") == _id("zeta-9-nova-acme")
    assert not [pair for pair in report.duplicates if pair.startswith(_id("zeta-9-nova-acme"))]


def test_a_priced_model_named_only_by_a_lower_case_slug_is_served_under_a_product_name() -> None:
    """#647: `hy4-flash` was served as `hy4-flash`; its own words, capitalised, as #544 names a media id."""
    conn = _conn(["openrouter/tencent/hy4-flash", "Hy4"], prices=["tencent/hy4-flash", "tencent/hy4"])
    reconcile(conn, today=TODAY)
    assert conn.execute("SELECT display FROM models WHERE id = 'hy4-flash'").fetchone() == ("Hy4 Flash",)


def test_a_score_only_model_keeps_its_boards_own_spelling() -> None:
    """D-258 clause 2 stands: a model with no price is shown under the name its source gives, lower case or not."""
    conn = _conn(["zeta-9-flash"])
    reconcile(conn, today=TODAY)
    assert conn.execute("SELECT display FROM models").fetchone() == ("zeta-9-flash",)


def test_a_priced_slug_whose_words_are_dotted_is_not_capitalised() -> None:
    """#647's bound: `global.amazon.ergo-1.0` would read `Global.amazon.ergo 1.0`; it keeps its spelling (#657)."""
    conn = _conn(["bedrock/global.amazon.ergo-1.0"], prices=["bedrock/global.amazon.ergo-1.0"])
    reconcile(conn, today=TODAY)
    assert conn.execute("SELECT display FROM models").fetchone() == ("global.amazon.ergo-1.0",)



def test_a_hosted_pair_is_not_listed_when_the_hosted_name_did_not_register() -> None:
    """#648: the report lists a pair only when its left side is a registered model. A score-only name too old to
    register (D-258 clause 2) stays out of the duplicates, though its host suffix reduces to a model name.
    covers #648 (Tester, release delta 2026-12-18c)"""
    old = (TODAY - dt.timedelta(days=400)).isoformat()
    conn = _conn(["zeta-9-nova-fp8-acme"])
    conn.execute("UPDATE scores SET run_date = ?", (old,))
    conn.commit()
    report = reconcile(conn, today=TODAY)
    assert _id("zeta-9-nova-fp8-acme") not in _served(conn)
    assert not [pair for pair in report.duplicates if pair.startswith(_id("zeta-9-nova-fp8-acme"))]


def test_a_size_after_a_quantization_word_is_no_host() -> None:
    """The release Security delta's M36: `-fp8-70b` and `-fp8-7b` are two sizes, never joined onto the bare model
    (D-258 clause 3), and no pair of a model with itself is listed."""
    conn = _conn(["zeta-9-fp8-70b", "zeta-9-fp8-7b", "Zeta 9"])
    report = reconcile(conn, today=TODAY)
    assert _model_of(conn, "zeta-9-fp8-70b") != _model_of(conn, "zeta-9-fp8-7b")
    assert _id("Zeta 9") not in {_model_of(conn, "zeta-9-fp8-70b"), _model_of(conn, "zeta-9-fp8-7b")}
    assert not [pair for pair in report.duplicates if pair.split(" ~ ")[0] == pair.split(" ~ ")[1]]

