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
| `dep-audit` | `pip-audit --strict .` against the declared dependencies (another stack: its own audit) |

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

## What this file does not do

It cannot enforce itself: branch protection lives in GitHub's settings, outside the tree. Keep this list short
enough to compare by eye against the settings page, and change both together when a CI job is renamed.
