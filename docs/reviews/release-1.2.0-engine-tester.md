# Tester review — release 1.2.0, engine change set

**Reviewed head:** 17d570e138bd539610839bd930cb2bfe428b445e
**Independent:** yes
**Verdict:** PASS with MINOR
**Range:** f66679f..c05281b (+ the test added here)

## Criteria
- #646 -> `RUN_CONTRACT_TESTS=1 pytest tests/integration/` against live sources: 38 passed (71.9 s) — GREEN.
  `ai21` is gone from `MAKERS`; the TB contract reads only 4.1.0 files, and a file with an unreadable body still counts as unread.
- D-267, served artifact (`advisor.db`, engine run on :8093, route calls): `/v1/categories` lists 17 surfaces;
  `web-dev` and `computer-use` absent; `coding` [arena_text_coding, arena_webdev] and `agentic-coding`
  [arena_agent, terminalbench_4_1] present; all others listed in engine order. `/v1/recommendations?task=` for
  web-dev, computer-use, coding, agentic-coding: 200 each; unknown task: 404-style `unknown_task` error. GREEN.
  tests/unit/test_one_list_one_title.py:30 (comes back when family differs) — GREEN.

## Suite
- `make test`: 4105 passed, 36 skipped (EPOCH_DATA_DIR / live-only), coverage floor PASS. Re-run of the new test file: 4 passed.

## BLOCKING
- none

## MINOR
- **M1** tests/unit/test_ios_payload_contract.py:244-251: the API-04 completeness test now subtracts web-dev and
  computer-use unconditionally and relaxes `==` to `<=`. It cannot catch those two going missing for a wrong reason, or a surface
  being dropped from the list yet still in CATEGORIES beyond those two. Not weakened beyond D-267 for the other
  surfaces (still must advertise all the rest), and the new artifact test below pins the exact set. The unconditional exemption
  could be conditional on the family repeat.
- **M2** The other seven narrowed tests (families, floor_served, refinements, uncertainty_contract x3,
  other_surfaces_649) only `continue` past unlisted surfaces; guards for listed ones are intact. In
  test_uncertainty_contract.py:188,211 the no-artifact case asserts `CATEGORIES - {"web-dev"}`, i.e. the engine
  with a missing/unopenable artifact also hides web-dev (declared family equals coding's). Consistent with D-267, but
  that day the artifact is unreadable the phone loses Web development as well; accepted by the decision.
- **M3** Build 9 behaviour (read Router.swift, not runnable here): with web-dev no longer in `known`, a website
  question skips the `web-dev` word rule (Router.swift:438, requires `known.contains`) and falls to the embedding / on-device model, where
  the `coding` hint explicitly covers "a web page" (Router.swift:74-76), so it should land on Coding (D-267 mitigation).
  A computer-use question ("fill in this online form", "book a flight") has no computer-use rule or example left;
  it can fall to the unmeasured disclosure (below the similarity floor), but `agentic-coding`'s hint text still says
  "not using apps or websites (computer-use)" and the model could pick it. The list shown then would be the agent
  boards' (D-267 clause 3 says that was already the list computer-use showed). Not a crash, no empty list.
  Embedding/model outcome cannot be tested off-device.
- **M4** Port 8090 was already held by an unrelated process during review (started before me, left alone); its
  `/v1/categories` was an older build listing all 19 surfaces. I used :8093 and stopped only that.

## Tests added
- tests/unit/test_one_list_one_title.py:57 `test_on_the_served_artifact_only_the_two_repeats_are_unlisted` — on `advisor.db`,
  the listed ids are exactly CATEGORIES minus web-dev and computer-use, in order, coding and agentic-coding present, same field set.
  Fault injection: disabling the repeat check in `_listed` turned this test and two others RED; reverted, `git diff src/` empty.

## For the owner's device check
- Build 9 on a phone against the new engine: ask "build me a landing page" (expect Coding, not an error), "fill in this
  online form for me" and "book me a flight" (expect unmeasured disclosure or a sensible list, not a confident agentic-coding list), and open the surface picker: no Web development / Operating a computer, no duplicate lists.
