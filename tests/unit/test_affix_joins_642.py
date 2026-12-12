"""#642 (the owner's correction C, 2026-12-11): a quantization, a host or a maker prefix added to a model's name is the
same model, and joins it; a merge the rule is not sure of is listed as a possible duplicate, never made.

The owner (translated): "quantization and provider affixes enter the suffix stripping too (NVFP4, BF16, -together,
FW-, an NVIDIA- prefix). Nemotron 3 Ultra ~ NVIDIA-Nemotron-3-Ultra-550B-A55B (NVFP4); Dola Seed 2.0 Pro ~
doubao-seed-2.0-pro; kimi-k3.1-pro-together ~ Kimi K3.1 Pro. Don't make a merge you're not sure of; list it in the
report as a possible duplicate."
"""

from __future__ import annotations

import datetime as dt
import sqlite3

import pytest

from app.workflows.registry import derive_identity, reconcile
from app.workflows.schema import connect

TODAY = dt.date(2026, 12, 11)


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


@pytest.mark.parametrize(("child", "parent"), [
    ("NVIDIA-Nemotron-3-Ultra-550B-A55B (NVFP4)", "Nemotron 3 Ultra"),
    ("kimi-k3.1-pro-together_max", "Kimi K3.1 Pro"),
    ("flint-int4-gguf", "flint"),
    ("Zeta 9 Nova (BF16)", "Zeta 9 Nova"),
    ("fw-zeta-9-nova", "Zeta 9 Nova"),
    ("zeta-9-nova-fireworks", "Zeta 9 Nova"),
    ("Dola Seed 2.0 Pro", "doubao-seed-2.0-pro"),
])
def test_an_affixed_name_joins_its_model(child: str, parent: str) -> None:
    conn = _conn([child, parent])
    report = reconcile(conn, today=TODAY)
    assert _model_of(conn, child) == _id(parent), (child, report.drop_reasons)
    assert _id(child) not in {row[0] for row in conn.execute("SELECT id FROM models")}


def test_an_affixed_name_joins_a_priced_model() -> None:
    conn = _conn(["NVIDIA-Nemotron-3.5-Super-VL-120B-A12B (NVFP4)", "Nemotron 3.5 Super VL"],
                 prices=["nvidia/nemotron-3.5-super-vl"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "NVIDIA-Nemotron-3.5-Super-VL-120B-A12B (NVFP4)") == _id("nemotron-3.5-super-vl")


def test_a_size_two_models_share_is_a_possible_duplicate_never_a_join() -> None:
    """`Zeta 9 Nova` comes in two sizes here, so which one the bare name means is not known."""
    conn = _conn(["Zeta 9 Nova", "Zeta-9-Nova-30B-A3B", "Zeta-9-Nova-120B-A12B"])
    report = reconcile(conn, today=TODAY)
    assert _model_of(conn, "Zeta-9-Nova-30B-A3B") == _id("Zeta-9-Nova-30B-A3B")
    assert _model_of(conn, "Zeta-9-Nova-120B-A12B") == _id("Zeta-9-Nova-120B-A12B")
    assert {f"{_id('Zeta-9-Nova-30B-A3B')} ~ {_id('Zeta 9 Nova')}",
            f"{_id('Zeta-9-Nova-120B-A12B')} ~ {_id('Zeta 9 Nova')}"} <= set(report.duplicates)


def test_a_different_model_sharing_a_prefix_does_not_join() -> None:
    """`Zeta 9 Nova Mini` is another model, not an affix of `Zeta 9 Nova`."""
    conn = _conn(["Zeta 9 Nova Mini", "Zeta 9 Nova"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "Zeta 9 Nova Mini") == _id("Zeta 9 Nova Mini")


def test_an_affix_with_no_model_to_join_registers_as_itself() -> None:
    conn = _conn(["Zeta 9 Nova (NVFP4)"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "Zeta 9 Nova (NVFP4)") == _id("Zeta 9 Nova (NVFP4)")


@pytest.mark.parametrize(("child", "price", "display"), [
    ("NVIDIA-Nemotron-3-Ultra-550B-A55B (NVFP4)", "nvidia/nemotron-3-ultra-550b-a55b", "Nemotron-3-Ultra-550B-A55B"),
    ("Dola Seed 2.0 Pro", "volcengine/doubao-seed-2.0-pro", "Doubao Seed 2.0 Pro"),
])
def test_a_model_named_only_by_an_affixed_spelling_is_served_under_it_without_the_affix(
        child: str, price: str, display: str) -> None:
    """The display test's finding: a priced model whose only board name carries an affix was served as its raw id."""
    conn = _conn([child], prices=[price])
    reconcile(conn, today=TODAY)
    assert conn.execute("SELECT display FROM models WHERE id = ?", (_id(price),)).fetchone() == (display,)


def test_a_bare_score_only_name_joins_the_one_priced_size() -> None:
    """The owner's Nemotron 3 Ultra: the board's bare name and the one size a price source sells are one model."""
    conn = _conn(["Nemotron 3 Ultra"], prices=["nvidia/nemotron-3-ultra-550b-a55b"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "Nemotron 3 Ultra") == _id("nemotron-3-ultra-550b-a55b")


def test_a_bare_name_with_two_priced_sizes_joins_neither() -> None:
    conn = _conn(["Zeta 9 Nova"], prices=["acme/zeta-9-nova-30b-a3b", "acme/zeta-9-nova-120b-a12b"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "Zeta 9 Nova") == _id("Zeta 9 Nova")


def test_a_self_hosted_run_joins_its_model() -> None:
    conn = _conn(["gemma-4-31B-it-self-hosted", "gemma-4-31b-it"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "gemma-4-31B-it-self-hosted") == _id("gemma-4-31b-it")


def test_a_priced_model_whose_only_score_is_joined_is_judged_by_its_age() -> None:
    """The second dry run's finding: GPT-4 (2023) came in when a join gave its price its only score."""
    conn = _conn(["Zeta 9 Nova (BF16)"], prices=["acme/zeta-9-nova"])
    conn.execute("UPDATE name_history SET first_seen = NULL")
    conn.commit()
    report = reconcile(conn, today=TODAY)
    assert _model_of(conn, "Zeta 9 Nova (BF16)") is None
    assert "backlog" in dict(report.drop_reasons)["Zeta 9 Nova (BF16)"]


def test_one_size_spelled_several_ways_by_price_sources_is_still_one_size() -> None:
    """The second dry run's Nemotron 3 Ultra: hosts price `-550b`, `-550b-a55b` and `NVIDIA-...-550B-A55B`."""
    conn = _conn(["Nemotron 3 Ultra", "NVIDIA-Nemotron-3-Ultra-550B-A55B (NVFP4)"],
                 prices=["hyperbolic/nemotron-3-ultra-550b-a55b", "kyma/nemotron-3-ultra-550b",
                         "deepinfra/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "Nemotron 3 Ultra") == _model_of(conn, "NVIDIA-Nemotron-3-Ultra-550B-A55B (NVFP4)")
    assert _model_of(conn, "Nemotron 3 Ultra") is not None
