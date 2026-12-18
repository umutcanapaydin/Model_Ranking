"""#642 (D-258 clause 4): a priced board keeps the row of a model with no price.

`standings.py` kept a priced board's row only when its model had a price median, so a model registered from its
score alone (D-258 clause 1) was registered and never shown. Its row now stands on the board; its model is listed
in `unpriced_models` (D-218 clause 1's field), never in `models` with a null price; and a budget pick never names it.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from .test_score_only_models_642 import NEW, _id, _served


@pytest.fixture
def client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> TestClient:
    from app.adapter import main

    monkeypatch.setenv("MODEL_RANKING_DB", str(_served(tmp_path)))
    return TestClient(main.app)


def test_the_new_models_row_stands_on_its_priced_board(client: TestClient) -> None:
    """covers #642 (e): the fabricated model reaches `/v1/boards`, the payload the app reads."""
    body = client.get("/v1/boards").json()
    board = next(b for b in body["boards"] if b["id"] == "terminalbench_4_1")
    assert _id(NEW) in [s["model"] for s in board["standings"]], board["standings"]


def test_the_new_model_is_listed_apart_with_no_price(client: TestClient) -> None:
    body = client.get("/v1/boards").json()
    unpriced = {m["id"]: m for m in body["unpriced_models"]}
    assert unpriced[_id(NEW)]["display"] == "zeta-9-nova"
    assert "blended_per_m" not in unpriced[_id(NEW)]
    assert _id(NEW) not in {m["id"] for m in body["models"]}
    assert all(m["blended_per_m"] is not None for m in body["models"])


def test_a_budget_pick_never_names_a_model_with_no_price(client: TestClient) -> None:
    answer = client.get("/v1/recommendations?task=computer-use").json()["answers"][0]
    picked = {pick["model"] for pick in answer["picks"]}
    assert picked and _id(NEW) not in picked, answer["picks"]
