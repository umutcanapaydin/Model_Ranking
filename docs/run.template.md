# Run — <name>

<!-- Copy to `docs/plans/run-<name>.md` (`<name>`: lowercase letters, digits, hyphens) when `/plan-run` opens a
     run. It carries the run's state across sessions; `make standup` names it while `Ended:` is `open`.
     Rewrite it in place as items move; it is not a log. -->

Started: <YYYY-MM-DD>
Ended: open
Integration branch: `integration/run-<name>` · PR: #<n>

<!-- When the run ends, `Ended: <YYYY-MM-DD> — <all items done | owner stopped | stopped, nothing independent left>`. -->

## Decisions — asked once, up front

| # | Question | Answer | Default taken? |
|---|---|---|---|
| 1 | <what it decides> | <the owner's answer> | <no | yes> |

## Queue, in order

| Issue | Branch | PR | Status |
|---|---|---|---|
| #<n> | <fix/issue-<n>-<slug> \| enhancement/<slug>> | #<n> | queued |

<!-- Status: `queued` · `running` · `stacked` (merged into the integration branch, its draft PR open) ·
     `stopped` (a row in Stops says why). -->

## Stops

| When | Issue | Why | What the owner decides | Continued on |
|---|---|---|---|---|

<!-- Why: the floor · a reserved decision · cannot run here · three failed attempts · owner. -->

## For the owner

<!-- The morning, in order: merge the integration PR (merge commit, never squash), then each stop's question. -->
