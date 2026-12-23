# Tester review — 1.2.0 METR engine change (#615)

**Reviewed head:** 948a1dbbfba7c1e38ab07801a6ccbc0843441ed5
**Independent:** yes
**Verdict:** BLOCKING
**Range:** release/1.2.0..enhancement/issue-615-metr

## Criteria
- METR ingested again (REQ-SRC-013) → tests/unit/test_metr.py (parse, registered ingest, live contract `RUN_CONTRACT_TESTS=1 ... -k metr`: 17 passed) — GREEN
- long-tasks in /v1/categories with family → test_the_routes_serve_long_tasks_from_metrs_board; I also served a built artifact on port 8123: listed, boards=[metr_time_horizons] — GREEN
- /v1/recommendations?task=long-tasks → 200, picks, METR attribution (© METR, CC-BY-4.0, link) in `sources` — GREEN
- Credit: board_tables.CREDITS "metr" with CC BY 4.0 + URI (credits are app-side data, not an engine route) — GREEN
- Public copy keeps METR rows → test_the_public_copy_keeps_metrs_rows — GREEN
- Age disclosed in stale_notice (REQ-REC-006) → RED, see B1

## Suite
- tests/unit/test_metr.py, test_router_hints, test_credits, test_categories: 138 passed. test_metr.py with my test: 22 passed, 1 xfailed. Full `make gate` not re-run (green at ffcae84 per author).

## BLOCKING
- **B1** The age of METR's board is not disclosed anywhere. METR's rows are undated (`run_date` NULL, D-139), and `_stale_notice` (recommend.py) returns None when `MAX(run_date)` is NULL, so the live answer for `task=long-tasks` has `stale_notice: null` (and `/v1/categories` has `stale_primary: null`), though the board's newest model is 2026-05-08, over 7 months old, and METR says it is no longer updated. The confidence line reads "one independent benchmark". D-268 records the owner's ruling to serve it, and says "the app shows them without a date", but it does not say the answer carries no warning. The ruling to serve it is not in question; the missing disclosure is. Smallest fix: a fixed notice for `long-tasks` (or for an undated board with a recorded freeze date), e.g. "METR no longer updates this board; its newest model was added 2026-05-08". Alternatively the owner amends D-268 to accept no notice, and the xfail below is deleted.

## MINOR
- **M1** `ordering_note` on the long-tasks answer reads "neither coding surface leads the other"; it is generic copy that is wrong for a one-surface answer (not METR-specific, check other single-surface tasks).
- **M2** The "age" the user sees depends on the app, which has no date for these rows; confirm the 1.2 app shows something for undated boards.

## Merge-order safety
- Nothing in the code makes it unsafe after app 1.2 is live. Before that (build 9), `long-tasks` would show in its task list under the English title with no hint, as D-268 clause 4 says; the deploy is ungated (D-266), so the merge order is the only guard.

## Tests added
- tests/unit/test_metr.py (end): `test_long_tasks_answer_discloses_that_metrs_board_is_old`, xfail(strict): proves B1 (fails on head); when a notice is added it turns XPASS-strict red, so remove the marker then.

## For the owner's device check
- Open Long tasks in the app: Turkish title ("Uzun görevler"), a list of METR models, METR credited with CC BY 4.0 on the Credits screen, and whatever the app says about the board's age (nothing, today).

## Re-review after the B1 fix (commits 2b408b3, 9c0b13d)
- B1 RESOLVED. Served on port 8123: `/v1/recommendations?task=long-tasks` stale_notice = "Note: the latest run of METR time horizon data is 2026-05-08 — 229 days old; the ranking may not be current."; `/v1/boards` METR evidence_date = 2026-05-08; `/v1/categories` long-tasks unchanged (boards, title, min_quality 223.7). tests/unit/test_metr.py: 24 passed (the xfail now passes, marker removed). Author's `make gate`: 4131 passed.
- Remaining BLOCKING: none.
- MINOR M3: `/v1/categories` long-tasks still has `stale_primary: null`; the age shows only in the answer and on /v1/boards.
- MINOR M1 (generic `ordering_note` "neither coding surface leads the other" on a one-surface answer) and M2 stand.
