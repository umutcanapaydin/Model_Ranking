# Project Brief — `<PROJECT_NAME>`

> `/setup-project` fills this: it states what the repository already says, asks the rest in one message, and
> writes every answer here — a default marked as one. The owner merging the setup PR signs the choices. A
> choice that changes later is updated the same way. Keep each line's wording: the skills read them.

## 1. What the repository already says

- **Project name:** `<from pyproject.toml or the stack's manifest>`
- **Customer / owner:** `<who is asking for this software>`
- **One-line description:** `<what this project does>`
- **Repo host:** `<from git remote -v>`
- **Owner's commit identity:** `<from git config user.email>`
- **Starting point:** `<new | adopted | upgrade>` *(adopted: `docs/adoption-audit.md` records what
  exists before anything changes it; upgrade: `UPGRADING.md`)*
- **Other repositories this product ships from:** `<none | org/repo — what a user reaches from it>`

## 2. Stack

- Stack: `<python (default) | the name in .devflow-stack>` *(any other stack binds `STACK_LINT`,
  `STACK_TYPECHECK`, `STACK_TEST`, `STACK_FAST`, `STACK_DEPS` in `stack.mk` — `INSTALL.md`)*
- Language of the user-facing copy: `<English (default) | the language>`

## 3. Risk and review

- Paths that make a change HIGH: `<none | comma-separated globs>` *(auth, payment, migrations, deploy —
  keep it short; a change touching one gets the Code-Reviewer or `/repo-review` before merge)*
- Release reviewers: the Security-Reviewer and the Tester, once per release (`/going-live`) — model:
  `<Tester: sonnet, Security-Reviewer: the session's (default) | the models>`
- Wraps or forks an OSS engine: `<no | yes: which>` *(yes: `docs/license-review.md` before it ships)*

## 4. Release

- Deploy command: `<none yet | the command>` *(`/going-live` runs it; where the owner deploys by hand, the
  release PR hands it over)*
- Rollback command: `<none: why | the command that puts the previous build back>`
- Runtime config files: `<none | comma-separated paths>` *(what the deploy reads that git does not track;
  `/going-live` reads each one before a deploy)*
- Device check: `<how the owner walks a release: TestFlight on a phone, a staging URL in a browser>`
- QA verification: `<off (default) | on>` *(off: a bug closes when its fix merges; on: a person verifies on
  a deployed build and the `qa:` labels track it — `.agents/rules/issues-qa.md`)*

## 5. Notes

`<anything that does not fit elsewhere — "the customer is away until Nov 15">`
