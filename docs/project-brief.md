# Project Brief — `model_ranking`

> Rewritten on DevFlow v8.0's template at the upgrade from v7.3.1 (2026-12-23, D-266): each answer the v7 brief gave
> is carried into the field of the same name, and the questions v8.0 no longer asks are dropped. The owner merging
> the upgrade PR signs the choices. A choice that changes later is updated the same way. Keep each line's wording:
> the skills read them.

## 1. What the repository already says

- **Project name:** `model_ranking`
- **Customer / owner:** `Umut Can Apaydın (ILGAR)`
- **One-line description:** `A dashboard over published measurements of AI tools (D-126): an engine that aggregates free-and-legal benchmark and pricing data and serves deterministic, budget-aware rankings on a read-only /v1, and an iOS app that routes a typed question to a surface on the device`
- **Repo host:** `GitHub, umutcanapaydin/Model_Ranking (private); Actions run on every pull request (D-155); main is protected (docs/branch-protection.md)`
- **Owner's commit identity:** `the owner's GitHub account, umutcanapaydin`
- **Starting point:** `upgrade` *(from DevFlow v7.3.1, 2026-12-23, D-266; `UPGRADING.md`)*
- **Other repositories this product ships from:** `none` *(the engine, its nightly refresh and the iOS app live in this tree, D-154)*

## 2. Stack

- Stack: `python` *(the app is Swift/SwiftUI under `ios/`; its Swift suite and the client gate are the Makefile's own targets, `make swift-test` and `make client-decls`, both in `make check`)*
- Language of the user-facing copy: `English`

## 3. Risk and review

- Paths that make a change HIGH: `Dockerfile, fly.toml, scripts/deploy_hosted_engine.sh, scripts/nightly_hosted.sh, .github/workflows/**` *(the deploy paths; the project has no auth, payment or migration path)*
- Release reviewers: the Security-Reviewer and the Tester, once per release (`/going-live`) — model:
  `Tester: sonnet, Security-Reviewer: the session's (default)` *(the owner, 2026-11-01, D-241)*
- Wraps or forks an OSS engine: `no`

## 4. Release

- Deploy command: `the owner's nightly-hosted.yml workflow, each night` *(`scripts/nightly_hosted.sh`, D-217; since D-266 it deploys main as it stands, so a code change gets /going-live's review before the owner merges it; by hand, the owner follows docs/release-testflight.md)*
- Rollback command: `none: the owner rolls a failed deploy back by hand, the hosted engine to its previous Fly release (D-185)`
- Runtime config files: `none` *(the engine's secrets live in Fly, set by the owner)*
- Device check: `the owner walks the release on the iPhone: the App Store or TestFlight build against the hosted engine, each changed screen as a user would reach it`
- QA verification: `off` *(a bug closes when its fix merges)*

## 5. Notes

The owner works in Turkish; every committed file is English (AGENTS.md §1). While the owner is away, drafts stack on
one `integration/<name>` branch and the owner merges one PR (D-241). The Mac runs no engine (D-222).
