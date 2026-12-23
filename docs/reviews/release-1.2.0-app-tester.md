# Tester review — app 1.2.0 (build 10)

**Reviewed head:** 0226a47ec12d4cf3236ac53b18d63b320e3d808b (first pass at 3f5e61d; re-read after the budget-pass fix)
**Independent:** yes
**Verdict:** MINOR
**Range:** main..release/1.2.0 (app change set)

## Criteria
- Budget cap matches the engine: engine run from this worktree, `/v1/budgets` = low 2.0, medium 8.0, unlimited null; `/v1/recommendations?task=coding&budget=low` picks all blended <= 2.0 (0.54, 0.18). The app's `BudgetTests` use the same ids/caps shape — GREEN
- Cheap EN/TR questions give a capped list, no price talk gives none, drop restores, offline says so → ios/EngineTests/BudgetTests.swift (testCheapWordsIn*, testNoStatedBudgetIsUnlimitedAsBefore, testTheModelsCapNeedsAQuestionThatTalksAboutPrice, testDroppingTheBudget..., testNoBudgetsReadAsksAtUnlimitedAndSaysWhy) — GREEN; screenshot after-b-en-cheapest-coding-1.png shows the line "up to $2 per 1M tokens", the drop button and the left-out count
- Long tasks (#615 app half) → LongTasksRoutingTests — GREEN
- One list, one title (D-267) → OneListOneTitleRoutingTests — GREEN (the 45→46 measurement needs Apple Intelligence; not rerun)

## Suite
- `swift test --filter Budget`: 29 passed
- `swift test` (full, outside the sandbox): 759 run, 2 failures, both OfflineGuardTests self-tests that need `make swift-test` inside scripts/offline.sb (environmental, not a product defect)
- pytest router_hints / metr_removed / client_decl_gate / ios_client_contract: 405 passed

## Fault injection
- `withinBudget`: `price <= cap` replaced by `true` → testOverTheCapAndUnpricedModelsAreLeftOutAndCounted RED. Reverted; `git status` clean.

## BLOCKING
- none

## MINOR
- **M1** Budget.swift `read`: on the model tier the cheap WORDS are not a fallback ("cheapest good model for coding" is capped only if the model sets a budget). If Apple Intelligence leaves `budget` unset or "unlimited" for a clearly cheap question, no cap applies and the line is silent. Safe (unchanged list), but the owner's example could miss. Worth the device check.
- **M2** Removing `test_the_app_neither_routes_to_nor_names_long_tasks` weakens nothing beyond #615; the opposite guarantee (app never sends long-tasks to an engine that does not serve it) is now LongTasksRoutingTests. The `pending_engine` allowance in test_router_hints is a set difference, so it empties itself once the engine serves long-tasks; the hint stays checked against the engine afterwards.
- **M3** No contract test ties the Swift `BudgetOption` decoding to a live `/v1/budgets` response (only fixtures); I checked it by hand above and it matches.

## Tests added
- none

## For the owner's device check
- Ask "cheapest good model for coding" and "kodlama için ucuz bir model" on an Apple Intelligence phone: a budget line appears, and the list prices are all <= the cap. Tap the drop button to see the full list.
- "best model for coding": no budget line. Airplane mode with a cheap question: the screen says the budget could not be applied.
- A website question ("build me a landing page") lands on Coding.

## Re-review after the budget-pass fix (3f5e61d..0226a47, ios/ and test_router_hints.py)
- Fix read: `ModelRouter.schema(for:)` no longer carries a budget (the schema measured before 1.2); `budgetSchema(for:)` + `budgetSession()` read the budget in a second pass, only when `BudgetWords.talksAboutPrice`, and the answer still goes through `ModelOutputBoundary.outcome(... budgets:)`, so only ids the engine served get through. That matches `AppliedBudget.read`, which uses the model's cap only when the question talks about price. A question with no price talk costs no second call.
- BudgetTests updated: the routing schema has no `budget` field and ends at `request`; the budget schema is `budget` alone, `anyOf` the served ids; no budgets served gives no pass. The router-hints pin checks the pass reaches the boundary.
- `swift test --filter "Budget|RefinementBoundary"`: 48 passed, 0 failures.
- The golden 41 -> 40 shift and its restoration to 41/49 are the coordinator's on-device measurement (needs Apple Intelligence); not reproducible here. The Swift tests pin the schema shape, which is what the fix changed.
- M1 is answered as far as the measurement goes (cheap questions get `low`, "best model for coding" gets `unlimited`); still worth one device check.
- Verdict unchanged: MINOR, no BLOCKING.
