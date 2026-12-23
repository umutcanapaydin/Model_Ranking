# Issues and labels

The issue skills (`/file-issue`, `/triage-issue`, `/fix-issue`, `/work-enhancement`, `/post-merge`) follow this
file; change it here and they follow.

## When an issue is opened at all

An issue is work someone will do. Open one only when:

- **the owner asks for it**, or
- **it is a defect a user would hit** — wrong output, a crash, data loss, a leak — and it is not fixed in the
  change at hand.

Everything else is **one line in `docs/later.md`** (`- YYYY-MM-DD · <where> · <what> · <found by>`): a finding
outside the task, a review's MINOR, a flaky test, drifted docs, a refactor idea, a tooling gap. A small fix in a
file you already touch is made in the same PR and needs neither. A bug found and fixed before its PR merges gets
no issue. `docs/later.md` is never a queue that blocks done; the owner promotes a line to an issue when they want it.

## The flow

`AGENTS.md` §3. An issue that is clear and small goes straight to `/fix-issue` (a bug) or `/work-enhancement`
(a feature, a refactor, a migration). One that is unclear or large goes to `/triage-issue` first, which ends with
one line — in its body or its last comment — that the work skills read:

```
Triage verdict: fix-issue | work-enhancement | won't do — <one-line reason>
```

`won't do` gets the `wontfix` label and is closed with the reason. A bug closes when its fix merges (the PR says
`Closes #<n>`); the test that went red before the fix and green after is its verification. When the brief says
`QA verification: on`, a person verifies on a deployed build instead: `.agents/rules/issues-qa.md`.

## Labels — a closed set

`make labels` creates the missing ones once per repository (it reads the table below). Use only labels that
exist; a skill keying on a label nobody created fails silently. Ask the owner before adding one.

| Group | Labels |
|---|---|
| **Type** | `bug` · `enhancement` · `documentation` · `question` · `duplicate` · `wontfix` |
| **Severity** | `severity:critical` · `severity:high` · `severity:medium` · `severity:low` |
| **CI agent** | `agent:triage` · `agent:fix` |
| **QA** | `dev:done` · `qa:ready` · `qa:passed` · `qa:failed` · `qa:blocked` |

- **Severity:** exactly one on a `bug`, by measured impact on a user, never by the reporter's urgency. Other types carry none.
- **CI agent:** used only when the brief turns the CI issue agent on (`.github/workflows/issue-agent.yml`);
  `agent:triage` comments a verdict, `agent:fix` leaves a draft PR. Its two quiet failures: `.agents/rules/ci-traps.md`.
- **QA:** used only when `QA verification: on` (`.agents/rules/issues-qa.md`).
- No area labels: which component it is belongs in the issue body.
