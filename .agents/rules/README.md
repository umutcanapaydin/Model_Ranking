# `.agents/rules/`

Reference, read when a task points at it — none of it is session-start reading. The rules themselves are
`AGENTS.md` §4.

| File | Committed | Read it when |
|---|---|---|
| `practices.md` | yes | writing or reviewing product code: the engineering practices that prevented real defects |
| `issues.md` | yes | opening, triaging or labelling an issue |
| `issues-qa.md` | yes | only when the brief says `QA verification: on` |
| `ci-traps.md` | yes | only when the CI issue agent is on, or an agent's draft shows no CI run |
| `two-tools.md` | yes | only while a second agent tool (Codex, or another) works in this repository |
| `playbook-seeds.md` | yes | a practice cites a seed (`C.6`, `L.7`), or you want the library on a topic |
| `environment.md.template` | yes | first session on a new machine: copy it to `environment.md` |
| `environment.md` | **no** (gitignored) | your machine's specifics: shell, runtime, paths, ports |

## What goes where

- **A practice for this project's code** (any developer, any machine) → `practices.md`.
- **Your machine** (env, shell, ports, container names) → `environment.md`, never committed.
- **A lesson another project could reuse** → one row in `playbook-seeds.md` (ID · principle · risk if ignored),
  any time, with where it came from.
- **A catch** — a practice or seed that stopped a defect that would have shipped → one entry in `docs/EXPERIENCE.md`.
  Those entries are the only path from a seed to a rule in `AGENTS.md` §4 (threshold: `AGENTS.md` §7).
