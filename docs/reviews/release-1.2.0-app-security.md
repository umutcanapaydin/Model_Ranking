# Security review — release 1.2.0 (build 10), the app change set

**Reviewed head:** 09440b29c89f8a9277d89381f76e89eac0d0f95f
**Independent:** yes
**Verdict:** MINOR
**Range:** integration/1.2-server..release/1.2.0 (the app part; the engine part, PR #668, is reviewed in
`release-1.2.0-engine-security.md`)

## What was checked

- **Egress (INV-62, INV-64).** The engine is still asked only `task` and `budget`
  (`ios/ModelRanking/Engine/EngineClient.swift:268`), and the one new call, `budgets()`
  (`EngineClient.swift:291`), sends no query (`EngineClientTests::testTheBudgetsAreAskedWithNothingAndReadAsServed`).
  It is fetched on every `load()` while the list is empty (`ios/ModelRanking/ContentView.swift:1233`), never
  because of what the question says, so the request's existence tells the engine nothing. `budget` is assigned
  only `"unlimited"`, `outcome.budget.id` and `AppliedBudget.dropped.id` (`ContentView.swift:98,1122,1144`).
  `AppliedBudget.init` is `fileprivate` (`ios/ModelRanking/Engine/Budget.swift:73`) and the gate's provenance
  rule keeps it in `Budget.swift`; every id there comes from a served `BudgetOption` or `unlimitedID`.
  Probes: a 90 000-read fuzz of `AppliedBudget.read` over price words, amounts, non-ASCII digits, combining
  marks and the question text offered as the model's answer, on all three tiers, always gave a served id or
  `unlimited`, with the served cap. Mutating `ContentView` to `budget = typed` is refused by `make client-decls`
  in all four configurations. A hostile id is percent-encoded (`a&task=evil` -> `budget=a%26task%3Devil`).
- **Model output boundary.** The budget pass is `anyOf` the served ids only (`Router.swift` `budgetSchema`), runs
  only when the question talks about price, and its answer passes `AppliedBudget.chosen(byModel:among:)`
  (`Budget.swift:97`): a free string is no reading (probe: question text -> nil). The cap is always re-read from
  `/v1/budgets`, never from the model. The scripted UI-test router goes through the same boundary.
- **Decoding `/v1/budgets`.** Size ceiling 256 KiB (`EngineClient.byteCeiling`, default). Probes: `1e400`,
  a missing `id`, `"budgets": null`, `"NaN"` as a string -> the whole list is refused, `budgets()` returns nil,
  and a question that asks for a budget is asked at `unlimited` with the line "the engine's budgets could not be
  read". An empty list behaves the same. No crash on any case; `money`/`wholeNumber` guard non-finite and
  out-of-range values before `Int(...)`.
- **Dollar parser (`BudgetWords.amounts`, `Budget.swift:219`).** Linear: 200 000 digits, 20 000 `$1`, 100 000 `$`
  and 50 000 `1,` together ran in under 0.8 s; a 400-digit amount is non-finite and dropped; no index can stall
  (each scan advances past at least one digit).
- **Gate widenings.** INV-64: `REQUEST_SOURCES["ContentView.budget"]` from the literal-`let` rule to
  `{"AppliedBudget.id"}`, with two exact `REQUEST_SOURCE_SHAPES` (a routed outcome's budget through `apply`'s own
  `outcome` parameter, or `AppliedBudget.dropped.id`); `@State` aliases added; `EngineBudgets.swift` may reach
  only `EngineClient.budgets(`. `COUNTS_OR_SEARCHES_PERMITTED`: two entries, each one occurrence, pinned to file,
  function, method, kind and operator (`withinBudget`'s `filter` with `<=`; `uncapped`'s `first(where:)` with
  `Optional ==`). `blendedCapPerM` is now a `price` field, which tightens the arithmetic rules. Each widening is
  the least the feature needs: the budget can no longer be a literal, and nothing wider than its two sources is
  admitted.
- **Dependencies and secrets.** No new package or import (Foundation only); `ios/Package.swift`, the locks and
  `pyproject.toml` are untouched. `make secrets`: gitleaks "no leaks found". `make deps`: pip-audit "No known
  vulnerabilities found".
- **Tests run at the head.** `swift test --filter "Budget|EngineClient|RefinementBoundary"`: 56 passed.
  Python subset (`test_client_decl_gate`, `test_router_hints`, `test_ios_client_contract`, `test_metr_removed`)
  under `scripts/offline.sb` with `MODEL_RANKING_REQUIRE_ARTIFACT=1 MODEL_RANKING_REQUIRE_OFFLINE=1`: 405 passed.
  `make client-decls`: PASS, 25 files in 4 configurations.

## BLOCKING
- none

## MINOR
- **M1** `docs/security-invariants.md` (INV-64) and `scripts/client_decl_gate.py:386` — the row says the budget is
  "built only in `Budget.swift` from an id `/v1/budgets` served"; the compiled gate holds the first half (the
  file) and not the second. Probe: changing `AppliedBudget.read`'s last line to
  `return AppliedBudget(id: question, cap: nil, source: .none)` passes `make client-decls` in all four
  configurations; only the Swift tests (`BudgetTests::testNoStatedBudgetIsUnlimitedAsBefore`,
  `EngineClientTests::testTheBudgetTheQuestionNamedIsWhatTheEngineIsAsked`) would catch it, and the INV-64 row
  lists neither. Not exploitable now: every `AppliedBudget(id:` in the file takes `option.id`, a served option's
  id or `unlimitedID` (read, and fuzzed above). Fix when next in the file: list `BudgetTests` in the INV-64 row
  and say the in-file half is held by tests (a G-11-style gap), or add a gate rule that `AppliedBudget.init`'s
  `id:` argument is a `BudgetOption.id` or `AppliedBudget.unlimitedID`.
- **M2** `ios/ModelRanking/Engine/Budget.swift:29` — a served cap is not range-checked. Probe: a cap of `-3`
  decodes, the cheap question is capped at it, the line reads "up to $-3.0", and every row is left out; a cap of
  `1e300` writes a 300-digit dollar figure into the line and into the model's budget guidance. Only the engine
  serves these, over HTTPS to the one pinned host (`SameHostOnly`), so this is not reachable by an attacker;
  treating a negative or non-finite cap as an unreadable list would fail closed the same way `1e400` already does.

## For the owner
- HIGH paths touched: none (`Dockerfile`, `fly.toml`, `scripts/deploy_hosted_engine.sh`,
  `scripts/nightly_hosted.sh`, `.github/workflows/**` unchanged in the range).
- By design (INV-64, D-126), the `budget=` id now tells the engine a coarse price intent of the question (for
  example "low"), as the surface id tells it the task. It is always one of the engine's own ids, never what was
  typed.
- Not security, for the Tester's eye: the amount reader drops a sign and reads past an exponent
  ("$-5" is read as $5, "$1e400 per million" as $400 per million); the screen line names the amount it read.
