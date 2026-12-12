"""#642 (D-258): a board row that gains its link is the row it was, not a row lost and a row new.

The board guards name a linked row by its model and an unlinked one by its spelling key (D-179, D-220). D-258
links rows the served artifact holds unlinked -- a model registered from its score alone, a dated release joined to
its parent -- and on the 2026-11-30 state the guards read 26 Arena boards as losing about 37% of their rows: every
such row was counted lost under its key and new under its model. `relinked` reads a candidate's linked row as the
unlinked row it was, where the served board held that row unlinked under the same spelling key and the model has no
more rows there than before. A row arriving new, a row of another spelling, and a row losing its link are judged
as before.
"""

from __future__ import annotations

from app.workflows import refresh
from app.workflows.refresh import (
    LinkedRow,
    ServingSummary,
    UnlinkedRow,
    board_identities,
    degradations,
    upward_anomalies,
)


def relinked(candidate: ServingSummary, live: ServingSummary | None) -> ServingSummary:
    """Read lazily, so each test fails on its own behaviour before the function exists."""
    return refresh.relinked(candidate, live)  # type: ignore[attr-defined,no-any-return]

#: Ten rows: six linked, four that the served artifact holds unlinked (40% of the board).
SERVED = [(f"Model {i}", f"m{i}") for i in range(6)] + [(f"Zeta {i}", None) for i in range(4)]


def _summary(rows: list[tuple[str, str | None]], *, declared: bool = True) -> ServingSummary:
    identities, spellings = board_identities(rows)
    if declared:
        return ServingSummary(digest="d", surfaces={}, models={}, median_price={}, eligible={},
                              boards={"x": identities}, spellings={"board x": spellings})
    return ServingSummary(digest="d", surfaces={"s": 1}, models={"s": frozenset()}, median_price={}, eligible={},
                          board={"s": identities}, spellings={"s's board": spellings})


def _judged(live: ServingSummary, candidate: ServingSummary) -> list[str]:
    seen = relinked(candidate, live)
    return degradations(live, seen) + upward_anomalies(live, seen)


def test_rows_that_gain_their_links_pass_both_guards() -> None:
    relinked_rows = [(f"Zeta {i}", f"zeta{i}") for i in range(4)]
    for declared in (True, False):
        live, candidate = _summary(SERVED, declared=declared), _summary(SERVED[:6] + relinked_rows, declared=declared)
        assert _judged(live, candidate) == [], declared


def test_without_relinked_the_same_rows_read_as_lost_and_new() -> None:
    """The defect, watched: the guards alone refuse the night."""
    live, candidate = _summary(SERVED), _summary(SERVED[:6] + [(f"Zeta {i}", f"zeta{i}") for i in range(4)])
    assert degradations(live, candidate) and upward_anomalies(live, candidate)


def test_a_dated_release_joined_to_a_model_on_the_board_is_the_row_it_was() -> None:
    live = _summary([*SERVED[:6], ("Model 0 (20261017)", None), *SERVED[7:]])
    candidate = _summary([*SERVED[:6], ("Model 0 (20261017)", "m0"), *SERVED[7:]])
    assert relinked(candidate, live).boards["x"] == live.boards["x"]


def test_rows_never_served_still_read_as_new() -> None:
    candidate = _summary(SERVED + [(f"Fresh {i}", f"fresh{i}") for i in range(4)])
    assert upward_anomalies(_summary(SERVED), relinked(candidate, _summary(SERVED)))


def test_a_linked_row_of_another_spelling_never_excuses_a_lost_one() -> None:
    candidate = _summary(SERVED[:6] + [(f"Other {i}", f"zeta{i}") for i in range(4)])
    assert _judged(_summary(SERVED), candidate)


def test_a_row_that_loses_its_link_still_reads_as_lost() -> None:
    candidate = _summary([(name, None) for name, _ in SERVED[:4]] + SERVED[4:])
    assert degradations(_summary(SERVED), relinked(candidate, _summary(SERVED)))


def test_one_served_row_excuses_one_linked_row() -> None:
    """Two linked rows of one spelling, where the served board held one unlinked: one is the row it was, one is new."""
    live = _summary([*SERVED[:6], ("Zeta 0", None)])
    candidate = _summary([*SERVED[:6], ("Zeta 0", "zeta0"), ("zeta-0", "zeta0")])
    rows = relinked(candidate, live).boards["x"]
    assert UnlinkedRow("zeta0", 0) in rows and LinkedRow("zeta0", 0) in rows


def test_a_first_artifact_is_unchanged() -> None:
    candidate = _summary(SERVED)
    assert relinked(candidate, None) is candidate
