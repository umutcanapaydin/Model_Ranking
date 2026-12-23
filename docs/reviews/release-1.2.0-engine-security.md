# Security review — release 1.2.0, engine change set

**Reviewed head:** f4f67530b06184eb6e61f75f2e1740ed13e772ce
**Independent:** yes
**Verdict:** MINOR
**Range:** f66679f..f4f6753 (main, live, to integration/1.2-server): #646 and D-267

## Checks
- **Secrets:** `make secrets` on the head: gitleaks "no leaks found" (963 tracked files). No key, token or high-entropy
  fixture in the diff; the new test file holds board ids only.
- **Dependencies:** no new third-party import (only `app.*`, `pytest`, `fastapi.testclient`, already locked).
  `make deps` on the head: "No known vulnerabilities found" over the build/dev/ingest/serve locks.
- **External surface:** no new route and no new method. `/v1/categories` is still GET only (POST -> 405), read-only,
  same field set per entry (`test_one_list_one_title.py:57` pins it); the change only filters which `CATEGORIES`
  entries are emitted (`src/app/adapter/main.py:1540-1554`, `:1682`). `/v1/recommendations` still answers
  `web-dev` and `computer-use` (200 each on the served artifact) and an unknown task still gets the generic
  `unknown_task` error, no path or trace. Host checks (INV-25/26) untouched; `tests/unit/test_engine_host.py` green.
- **Fail direction:** `_listed` is pure (frozensets over at most 19 surfaces) and cannot raise beyond what the route
  already could: `_family` falls back to the declared family when `_artifact_facts` yields nothing, so discovery keeps
  answering with no artifact and with an unopenable one (`test_uncertainty_contract.py:188`, `:211`, green; they now
  list every surface but `web-dev`). Served artifact on :8131: 200, 17 surfaces, `web-dev`/`computer-use` absent.
- **Parser trust boundary (#646):** `parse_models_dev` reads only `MAKERS` keys (`src/app/clients/models_dev.py:78`);
  removing `ai21` narrows what is trusted from models.dev, never widens it. A future `ai21` entry there is ignored;
  AI21 prices still come from LiteLLM. No other code reads `MAKERS["ai21"]`.
- **Invariant tests:** `tests/unit/test_security_invariants.py` and the register are untouched. The only narrowed test
  file that the register cites is `test_floor_served.py` (INV-54); the two functions edited there
  (`:58`, `:410`) are not INV-54's cited tests, which are unchanged. Offline sandbox run
  (`MODEL_RANKING_REQUIRE_ARTIFACT=1 MODEL_RANKING_REQUIRE_OFFLINE=1`, `scripts/offline.sb`) of the invariants test,
  every changed test file and `test_engine_host.py`: 138 passed (the subset's coverage-floor message is expected).
- **HIGH paths:** none touched (Dockerfile, fly.toml, deploy/nightly scripts, `.github/workflows/**` not in the diff).
- **Policy text in the diff:** the ADR and comments describe behaviour only; nothing tries to change review policy.

## BLOCKING
- none

## MINOR
- **M1** `src/app/adapter/main.py:1546-1552` — which surfaces the app's navigation shows now depends on external data:
  board evidence dates in the artifact decide the served family (D-259/D-260), and two surfaces whose fresh subsets
  coincide collapse to the earlier one. An upstream that stops publishing (or publishes old dates) can therefore hide a
  title. Not exploitable now: only a surface whose list repeats an earlier, still-listed surface's is hidden, so no
  list becomes unreachable, the board guards (INV-54) still refuse mass cuts, and `/v1/recommendations` keeps every task.
- **M2** `tests/integration/test_scores_contract.py:47-55` — the live TB contract now excludes files whose body declares
  another `leaderboard` from the "unread" check. An upstream mislabelling 4.1.0 files would drop them silently from
  this test; the parser skips them too (D-263) and INV-54's row-loss guard still catches a quarter lost, and
  `len(ours) >= 10` holds a floor. Acceptable; noted because this test is the live-source canary.
- **M3** `tests/unit/test_ios_payload_contract.py:246-251` — the API-04 completeness test exempts `web-dev` and
  `computer-use` unconditionally and relaxes `==` to `<=` (same as the Tester's M1). Not a security invariant;
  `test_one_list_one_title.py:57` pins the exact list on the served artifact.

## For the owner
- HIGH paths touched: none.
- Discovery behaviour change to watch on the device check: build 9 no longer offers Web development or Operating a
  computer (see the Tester's M3 for where those questions route).
