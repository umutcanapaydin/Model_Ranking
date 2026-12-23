# AGENTS.md

> **★ A human new to DevFlow:** [`README.md`](README.md) is the 5-minute orientation. An agent needs this file; the
> rest is read when a task points at it.

<!-- ═══════════════════ PROJECT-SPECIFIC (fill in) ═══════════════════════ -->

## 1. Project context

- **Project name:** model_ranking
- **Customer / owner:** Umut Can Apaydın (ILGAR)
- **One-line description:** A dashboard over published measurements of AI tools (D-126): an engine that aggregates free-and-legal benchmark and pricing data into a canonical registry and serves deterministic, budget-aware rankings on a read-only `/v1`, and an iOS app that routes a typed question to a surface on the device and shows its own list built from each task's family of boards, with the engine's answer one tap away (D-160, D-167, D-168, D-188).
- **Tech stack:** `python` in `.devflow-stack`: Python 3.11+, FastAPI + uvicorn, SQLite, httpx, pyarrow (the refresh's `ingest` extra, never on the serving image), pytest, ruff/black/mypy (must match `pyproject.toml` — seed C.4; every install reads a hash-checked lock under `requirements/`, rewritten by `make lock`, D-177); the app is Swift/SwiftUI (iOS 18; the on-device model needs iOS 26), its Engine layer tested by `swift test` through `ios/Package.swift`
- **Target environment:** the hosted engine on Fly.io is the only engine (D-222, superseding D-170 and D-171): the owner's nightly workflow refreshes and deploys it (D-217), and the owner deploys by hand by `docs/release-testflight.md`; the Mac runs no engine (`make run` serves the simulator during development); the app on the simulator, the owner's iPhone and TestFlight
- **REQ-ID prefix scheme:** one prefix per area, for example REQ-ING, REQ-API, REQ-REF, REQ-RTR, REQ-APP; the full set is in docs/prd.md

For full requirements see `docs/prd.md`. For deployment topology see `docs/architecture.md`. For open decisions see `docs/decisions.md`.

**Golden rules — the product's backbone (D-210, the owner's). They outrank every other priority.**
1. **Every source's data, used lawfully:** open licence or the publisher's written permission (widened by D-215:
   attributed public numbers whose terms do not forbid non-commercial use).
2. **Understand the question with an AI model, always:** Apple Intelligence wherever the device has it, another LLM
   only where it does not. Word matching is a fallback, never the plan.
3. **The most correct list for every question:** composed only from our boards; every number comes from a board,
   never from the model (D-104).
4. **No empty work:** every task serves 1-3.

**Data rule (D-256, the owner's):** never ask the owner to verify data. Data with no automatic source is read by the
agent from its published page, or it is not in the product; a row the agent cannot read is marked unverified and not
shown. **Every committed file is English**; a quote stays as evidence, translated and marked *(translated)*.

## 2. Customer glossary (if applicable)

| Customer term | Our term | Notes |
|---|---|---|
| leaderboard entry | score record (model+harness+effort) | a coding score always names its agent harness; effort is stored data since M5 |
| model (marketing name) | canonical model + alias | alias table maps source names to one ID |
| blended price | in×0.75 + out×0.25 $/1M | reference mix for comparisons |

<!-- ═══════════════════ UNIVERSAL (DevFlow v8.0) ═══════════════════════════ -->

## 3. How work flows — one mode

Work is an issue, or a request from the owner in the session. **There is one mode, and it is the fast one.**

- **A bug** → `/fix-issue`: a failing test, the smallest fix, one draft PR.
- **A feature, a refactor, a migration** → `/work-enhancement`: a short plan in the PR body, the change, one draft PR.
- **An unclear or large issue** → `/triage-issue` first; it ends with which of the two above, or "won't do".
- **Handing a branch over** → `/pre-merge`; **after the owner merges** → `/post-merge`.
- **A release** → `/going-live`. **The owner is away and wants a batch done** → `/plan-run`.
- A session starts with `/start-session`: where things stand, in one screen.

## 4. The rules

A rule is here because it changed product code — caught a defect that would have reached a user — many times
across projects (§7). There are three. Follow them every time.

1. **A bug starts with a failing test.** Reproduce the symptom with a test that fails, then fix until it passes.
   No test can reproduce it (a device-only, timing or visual bug) → say so in the PR body and describe the manual check.
2. **Every release gets one fresh-eyes review**, before the deploy and never per PR: the Security-Reviewer and the
   Tester on the release's whole diff (`/going-live`). They BLOCK only on a defect a user would hit or a leak an
   attacker could use. A missing signature, record or format is never BLOCKING.
3. **Every release ends with the owner's device check**: `/going-live` writes a short checklist of what changed, as
   a user would see it, and the release is out only when the owner has walked it on a real device or browser.

**The floor** — not rules to weigh, the things that are never done. The Bash guard enforces the git lines.
- The agent opens DRAFT pull requests; a human marks them ready and merges. It never pushes the default branch,
  never force-pushes, never `reset --hard`, never `rm -rf` outside scratch, never `--no-verify`, never merges a PR.
- No secrets, keys or customer personal data in a commit (`make secrets` before a push; CI scans too); `.env` writes are blocked.
- No write to a production database, no production migration, no change to CI, deploy or `Dockerfile` files
  without the owner: propose the diff and stop.

## 5. Keeping it fast — the defaults

- **Done is the issue's own acceptance criteria passing.** Other open issues never block done.
- **A finding outside the task** — fix it in the same PR when it is small and in a file you already touch;
  otherwise one line in `docs/later.md`. **Open an issue only when the owner asks, or for a defect a user would hit.**
  A review's MINOR findings go in the PR body, never into new issues.
- **Checks:** after an edit the hook runs `make check-fast` — lint on the changed files, seconds. Run `make gate`
  (lint, types, tests, secrets) once before a push, not after every edit. The full suite and the dependency audit
  also run in CI. A flaky test is retried once, then marked and listed in `docs/later.md` — not an issue each.
- **Records:** the PR body is the record — what, why, how it was tested. An ADR (`/log-decision`) only for a
  decision that is expensive to reverse. No process log, no ledgers.
- **Reviews:** none per PR by default. `/repo-review` or the Code-Reviewer when the owner asks, or when the change
  touches a path the brief lists as HIGH (auth, payment, migrations, deploy — keep that list short).
- **Merges:** when the owner is not waiting for each one, stack the drafts on one `integration/<name>` branch and
  hand over one merge (`/pre-merge`).
- **Subagents:** the Explorer profile for reading across more than three files; independent slices in parallel,
  one worktree each. Three failed attempts at the same failure: stop and tell the owner.

**Branches:** `fix/issue-<n>-<slug>`, `enhancement/<slug>`, `release/<version>`, `integration/<name>`.
Commits carry the developer's own git identity and no AI attribution of any kind (no `Co-Authored-By`, no
"Generated with"). Stage with `git add -u` and new files by path, never `git add -A`.

## 6. Sensitive areas

- **Language:** answer the owner in the language the owner writes in. Code, identifiers and commit messages are English.
- Public API contracts (`/v2` or equivalent), auth, payment and personal-data paths change only with the owner's
  explicit go-ahead in the issue or the session.
- A copyleft engine (AGPL/GPL/SSPL) is wrapped, not modified, without legal sign-off.
- Driving a production UI in a browser: never enter real credentials; every state-changing click is confirmed by the owner.
- Detail, when a task needs it: `permission-matrix.md`, `docs/security-baseline.md`, `.agents/rules/practices.md`.

## 7. Adding a rule

**A rule enters §4 only with evidence that it changed product code: at least 10 recorded catches across at least two
projects** (`docs/EXPERIENCE.md` entries). Anything with less is a line in `.agents/rules/playbook-seeds.md` — the
library, read when useful, never enforced. A rule that has caught nothing for three months is a candidate to retire.
**Prefer deleting a rule to adding one.** A gate, hook or record the rules do not need is not added at all.

## 8. Final reply

At most ten lines: what changed (files), the tests run and their result, the risks, and three hand-off lines —
**Blocked on** (the owner) · **Waits for a merge** · **Next**.
