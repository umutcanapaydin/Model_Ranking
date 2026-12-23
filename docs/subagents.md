# Subagent profiles

Four profiles ship in `.claude/agents/`. Each file's header says when it fires and what it must not do.

| profile | dispatched by | on what |
|---|---|---|
| `Tester.md` | `/going-live` | the release's whole diff (or a hotfix's delta), once, before the deploy |
| `Security-Reviewer.md` | `/going-live` | the same range, after the Tester (its added tests are part of the surface) |
| `Code-Reviewer.md` | `/fix-issue`, `/work-enhancement`, `/repo-review` | one branch — only when the owner asks or it touches the brief's HIGH paths |
| `Explorer.md` | any session | reading that would touch more than three files |

No reviewer runs per PR by default. Verdicts go to `docs/reviews/<release-or-branch>-<role>.md` with three header
lines: `**Reviewed head:**`, `**Independent:** yes`, `**Verdict:**`. BLOCKING means a defect a user would hit or an
exploitable leak, never a missing record (`permission-matrix.md` §10); MINOR findings go in the PR body, never into
new issues.

**The one rule that makes any of them work: a reviewer never reviews its own code.** Dispatch a fresh subagent.
`Independent: yes` is a declaration, not a proof — nothing can tell which session wrote the code — so it is
written only when true.

## Why the profiles are placed where they are

- **Security and Tester once per release.** Across three field projects the real defects came from the owner's
  device tests and the once-per-release fresh-eyes review; per-PR and per-wave reviews mostly produced findings
  about records and spawned issues (37–69% of all issues). The per-wave Tester was the costliest review per real
  defect (41M–57M tokens against 1.9M–5.2M for a code review). In the field, 5 of 10 BLOCKING security verdicts
  were "senior review not recorded" — no defect at all — which is why a missing record can no longer block.
- **Security reads the whole range at once:** a permission widened in one PR and a route added in another are each
  defensible alone; only the combined diff shows the pair.
- **AI-generation smells in the Code-Reviewer:** GitClear measured eight times more duplicated blocks in
  AI-assisted code; CodeRabbit 1.7 times more issues per change.

## Adding or retiring a profile

A profile earns its place by adding a lens — security asks different questions than code review — never as
ceremony. Add one when it has caught real defects in at least two pieces of work and the owner agrees. A profile
that has not fired by the end of the work is a candidate to remove (`/cycle-close` asks).

## Dispatch anti-patterns

- Dispatching a reviewer to the subagent that wrote the code.
- Running the Security-Reviewer before `make gate` is green: it is a second pass, not the first.
- Handing a reviewer the whole gate log: give it the result lines it needs (`make secrets`, `make deps`).
