"""#642 (D-258 clause 3): a price-less score name that differs from a priced model only by a date or a version
tail joins that model, so the reader sees one model, not two.

The owner (2026-12-01) took the 22 certain cases on the 2026-11-30 state: 21 dated releases of an undated priced
id (`DeepSeek-V4.1-Flash-20261017 (Max)` to `deepseek-v4.1-flash`) and one name whose only priced version adds a
version tail (`Muse Ember (Max)` to `muse-ember-1.0`). Several priced versions, and a base and instruct pair, never
join (D-157 clause 3).
"""

from __future__ import annotations

import datetime as dt
import sqlite3

import pytest

from app.workflows.registry import derive_identity, reconcile
from app.workflows.schema import connect

TODAY = dt.date(2026, 12, 1)


def _id(name: str) -> str:
    derived = derive_identity(name.rsplit("/", 1)[-1])
    assert derived is not None
    return derived.model_id


def _conn(prices: list[str], scores: list[str]) -> sqlite3.Connection:
    conn = connect(":memory:")
    conn.executemany(
        "INSERT INTO pricing (alias, input_per_m, output_per_m, source, source_url, observed_at) "
        "VALUES (?, 1, 2, 'litellm', 'u', 'z')", [(a,) for a in prices])
    conn.executemany(
        "INSERT INTO scores (raw_name, benchmark, metric, score, harness, effort, run_date, source, source_url, "
        "observed_at) VALUES (?, 'B', 'm', 70, 'none', 'unspecified', '2026-11-25', 'arena', 'u', 'z')",
        [(s,) for s in scores])
    # D-258 clause 2: every name first seen on this night, so its age is no bar to the joins tested here.
    conn.executemany("INSERT INTO name_history VALUES (?, ?)", [(s, TODAY.isoformat()) for s in scores])
    conn.commit()
    return conn


def _model_of(conn: sqlite3.Connection, raw_name: str) -> str | None:
    row = conn.execute("SELECT model_id FROM scores WHERE raw_name = ?", (raw_name,)).fetchone()
    return row[0] if row else None


@pytest.mark.parametrize(("score", "price"), [
    ("DeepSeek-V4.1-Flash-20261017 (Max)", "deepseek/deepseek-v4.1-flash"),
    ("DeepSeek-V4.1-Flash-20260910 (Max)", "deepseek/deepseek-v4.1-flash"),
    ("gpt-3.5-turbo-0613", "openai/gpt-3.5-turbo"),
    ("grok-2-2024-08-13", "xai/grok-2"),
    ("qwen-max-2025-01-25", "dashscope/qwen-max"),
    ("magistral-medium-2506", "mistral/magistral-medium"),
    ("inkling-small-1102-rc17", "deepinfra/thinkingmachines/inkling-small"),
    ("doubao-seed-2.0-pro-260215_high", "aihubmix/doubao-seed-2-0-pro"),
])
def test_a_dated_release_joins_its_undated_priced_model(score: str, price: str) -> None:
    conn = _conn([price], [score])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, score) == _id(price), score
    assert conn.execute("SELECT COUNT(*) FROM models").fetchone()[0] == 1


def test_a_name_joins_its_only_priced_version() -> None:
    conn = _conn(["meta/muse-ember-1.0"], ["Muse Ember (Max)"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "Muse Ember (Max)") == _id("muse-ember-1.0")
    assert conn.execute("SELECT COUNT(*) FROM models").fetchone()[0] == 1


def test_a_name_with_several_priced_versions_joins_none() -> None:
    conn = _conn(["meta/muse-spark-1.1", "meta/muse-spark-1.2", "meta/muse-spark-1.3"], ["Muse Spark"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "Muse Spark") == _id("Muse Spark")  # its own, score-only model


@pytest.mark.parametrize(("score", "price"), [
    ("gemma-3-27b", "google/gemma-3-27b-it"),         # base and instruct are two models
    ("qwen2.5-72b", "together/qwen2.5-72b-instruct"),
    ("mercury", "inception/mercury-coder-small"),      # a different product
    ("zeta-9", "acme/zeta-9-mini"),
])
def test_a_variant_never_joins(score: str, price: str) -> None:
    conn = _conn([price], [score])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, score) != _id(price)


def test_a_dated_release_with_its_own_price_stays_its_own_model() -> None:
    """Only a price-less name joins: one with a price is a release its seller sells apart."""
    conn = _conn(["acme/zeta-9", "acme/zeta-9-0613"], ["zeta-9-0613"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "zeta-9-0613") == _id("zeta-9-0613")


def _gpt4(own_score: bool) -> sqlite3.Connection:
    conn = connect(":memory:")
    conn.execute("INSERT INTO pricing (alias, input_per_m, output_per_m, source, source_url, observed_at) "
                 "VALUES ('openai/gpt-4', 30, 60, 'litellm', 'u', 'z')")
    for name in ["gpt-4-0314", *(["gpt-4"] if own_score else [])]:
        conn.execute("INSERT INTO scores (raw_name, benchmark, metric, score, harness, effort, run_date, source, "
                     "source_url, observed_at) VALUES (?, 'B', 'm', 70, 'none', 'unspecified', '2023-03-14', "
                     "'epoch_x', 'u', 'z')", (name,))
        conn.execute("INSERT INTO name_history VALUES (?, NULL)", (name,))
    conn.execute("INSERT INTO model_facts (raw_name, released, flag, source, source_url, observed_at) "
                 "VALUES ('gpt-4', '2023-03-14', NULL, 'epoch_access', 'u', 'z')")
    return conn


def test_an_old_priced_model_whose_only_score_is_a_joined_release_stays_out() -> None:
    """The owner's correction A (2026-12-11): GPT-4 (2023) entered the first dry run this way. A join that gives a
    price its only score registers the model by D-258, so the model's age decides."""
    conn = _gpt4(own_score=False)
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "gpt-4-0314") is None


def test_an_old_priced_model_with_a_score_of_its_own_still_takes_its_dated_release() -> None:
    """D-157's price AND score registers it, whatever its age; the dated release joins it as before."""
    conn = _gpt4(own_score=True)
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "gpt-4-0314") == _id("gpt-4")


def test_a_curated_priced_version_counts_against_a_join() -> None:
    """`claude-fable` has three priced versions, two of them curated: it names no one parent, so it joins none
    (a first cut counted only the derived `claude-fable5.2` and joined it there)."""
    conn = _conn(["anthropic/claude-fable-5", "anthropic/claude-fable-5.1", "anthropic/claude-fable-5-2"],
                 ["Claude Fable"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "Claude Fable") not in {_id("claude-fable-5-2"), "claude-fable-5", "claude-fable-5.1"}


@pytest.mark.parametrize(("score", "price", "name"), [
    ("Pixtral Large (2411)", "mistral/pixtral-large", "Pixtral Large"),
    ("Qwen-Max (0919)", "dashscope/qwen-max", "Qwen-Max"),
    ("Muse Ember (Max)", "meta/muse-ember-1.0", "Muse Ember 1.0"),  # the table's name wins (#624)
])
def test_a_joined_model_is_named_by_its_boards_spelling_without_the_date(score: str, price: str, name: str) -> None:
    conn = _conn([price], [score])
    reconcile(conn, today=TODAY)
    assert conn.execute("SELECT display FROM models").fetchone() == (name,)
