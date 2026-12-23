# Required status checks — the one list

The single list of the checks a project's default branch requires; anything else naming required checks points
here. **A required check by a name that never reports blocks nothing while looking like protection** — one
project once required `lint`, which is a step inside `test`, not a job.

## Protect the default branch

Require these **job names** from `.github/workflows/ci.yml` — not step names, not the workflow name:

| required check | what it means if you drop it |
|---|---|
| `test` | lint, typecheck and the test suite. Lint and typecheck are STEPS inside this job; do not list them separately |
| `secret-scan` | gitleaks over the whole history. Without it a credential can reach the default branch through a green PR |
| `dep-audit` | `pip-audit --strict` against every hash-checked lock under `requirements/`, the versions that install (model_ranking: D-177, #81) |

**Merge method: merge commits** (turn squash and rebase merging off), so an `integration/<name>` branch merges
with its stacked PRs' commits intact and GitHub marks those PRs merged.

Also enable: **require a pull request with at least one human approval**, **require branches to be up to date
before merging** (otherwise a check can pass against a stale base), and **include administrators** — a rule the
owner can wave through will be waved through under deadline.

**Where GitHub Actions do not run** (a private repository on a free plan may have no minutes), the required
checks never report. Protection still blocks direct pushes and unreviewed merges; the checks then run on each
developer's machine through the pre-push hook (`make hooks` once per clone, then `make gate` on every push). When
Actions stop starting later (a billing or runner limit), every run reports `failure` without running a step —
read one run's log before treating red as a real failure.

## As applied to `main` (model_ranking)

The owner had the agent apply protection with `gh api` on 2026-09-25 (#13), and read it back the same day:

| setting | value |
|---|---|
| required status checks | `test (py3.12)`, `test (py3.14)`, `secret-scan`, `dep-audit`, `install-and-governance` |
| branches up to date before merging (`strict`) | **off** since 2026-09-27, at the owner's request (translated: "re-updating every PR is tiresome, turn it off"); CI on `main` after the merge catches a base that moved |
| include administrators (`enforce_admins`) | on |
| pull request required | on, with **0** required approvals |
| force-push, deletion | off |

**Two differences from the list above, each with its reason:** `test` runs as a matrix, so it reports as
`test (py3.12)` and `test (py3.14)`; a required check named `test` would never report. And the owner and the
agent's commits come from the same account; GitHub does not let an author approve their own pull request, so
"at least one approval" would block every merge. The rule that remains is "a pull request, and the owner merges
it". `install-and-governance` is a job of the owner's `ci.yml`: if the owner applies the v8.0 workflow the upgrade
proposes, that job changes, and this row with it.

## What this file does not do

It cannot enforce itself: branch protection lives in GitHub's settings, outside the tree. Keep this list short
enough to compare by eye against the settings page, and change both together when a CI job is renamed.
