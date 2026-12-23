# model_ranking — LLM Benchmark & Recommendation Engine

> model_ranking: aggregates free-and-legal LLM benchmark + pricing data and produces budget-aware, per-use-case model
> recommendations, served to its own iOS app. Process: [DevFlow v8.0](https://github.com/SADCAIVibe/DevFlow) since
> 2026-12-23 (D-266); v7 from 2026-10-17 and v6.0 from 2026-09-23 before that.
>
> **★ Fresh agent or new team member?** Run `/start-session`: where things stand, in one screen. Then `AGENTS.md` (the
> rules).
>
> **★ Git, in one line (D-999, D-155):** the agent works on a branch and opens a DRAFT pull request; the owner marks it
> ready and merges. Nothing is pushed to `main` by an agent.

---

## Quick start

```bash
make install     # venv + deps, from the hash-checked locks (D-177)
make hooks       # once per clone: make gate before every push
make check-fast  # after an edit: lint on the changed files
make gate        # once before a push: lint, types, tests, the Swift suite, the client gate, secrets
make run         # the engine on :8080, serving the repo's own artifact
make standup     # where things stand, with no model call
make help        # every target, with what it does
```

## How to read this repo as a new agent (or new human)

`AGENTS.md` is the canonical rulebook. `CLAUDE.md` is one line, `@AGENTS.md`, which Claude Code reads as an import, so
both names load the same rules. **This README does not restate its rules**: a second copy of a rule goes stale.

The rest is read on demand, when a rule or a skill points at it:

- the skills in `.claude/skills/` — each lane's steps, from `/start-session` to `/going-live`
- [`permission-matrix.md`](permission-matrix.md) — what you may and may not do
- `docs/decisions.md` — what is settled
- `docs/security-baseline.md` and `docs/security-invariants.md` — the release security review and what it holds
- `docs/release-testflight.md` — the owner's release steps: the engine on Fly.io, the app on TestFlight
- `.agents/rules/practices.md` — the engineering rules
- `UPGRADING.md` — moving this project to a newer DevFlow

## Repo layout

```
.
├── AGENTS.md                   # house rules
├── CLAUDE.md                   # one line: @AGENTS.md
├── Makefile                    # canonical commands, the project's own targets at the end
├── .devflow-stack              # the product's stack: python
├── pyproject.toml              # dependencies and tool settings; requirements/*.lock pin them
├── permission-matrix.md        # default-deny
├── .claude/                    # harness config, hooks, skills, subagents (.claude/agents/)
├── .agents/rules/              # the rulebook (practices, issues, seeds)
├── .githooks/pre-push          # make gate before every push (make hooks)
├── .github/workflows/          # CI, the night's refresh and deploy, contract tests
├── docs/                       # PRD, architecture, decisions, security invariants, research
├── src/app/                    # adapter + clients (Protocol pattern, K.1) + workflows
├── ios/                        # the iOS app and its Engine layer
├── tests/                      # unit + integration
└── scripts/                    # the night, the hosted deploy, the client gate, calibration
```

## License

Proprietary — ILGAR / Umut Can Apaydın. All rights reserved.

## Data attribution

Epoch AI benchmark data is used under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Required citation: Epoch AI, ‘Capabilities & benchmarking’. Published online at epoch.ai. Retrieved from ‘https://epoch.ai/benchmarks’ [online resource].
Two boards Epoch compiles from other publishers (WebDev Arena and MMLU) keep their publishers' own
licences, as Epoch says; each is credited to its source in the payloads that carry it (#124). Since
D-194 (#265) ARC-AGI-2 is read from ARC Prize's own public-evaluation runs (MIT), Terminal-Bench 4.0
from its leaderboard repository (Apache-2.0), and the second price source is models.dev (MIT), in place
of OpenRouter. Since D-216 (#265) DeepSWE is read from Datacurve's own leaderboard,
https://deepswe.datacurve.ai/ (© Datacurve; public numbers, attributed), in place of Epoch's copy.
Since D-219 (#379) three more boards are read from their publishers: OSWorld-Verified,
https://osworld-v1.xlang.ai/ (CC BY-SA 4.0), LiveBench, https://livebench.ai/, and SimpleBench,
https://simple-bench.com/ (public numbers, attributed). METR's time horizons, https://metr.org/time-horizons/,
read from D-219 and removed by D-249, are back under METR's CC BY 4.0 grant (D-268, #615): © METR, CC BY 4.0,
https://creativecommons.org/licenses/by/4.0/.
This citation also travels in every ranking export and recommendation payload source list
(REQ-LIC-001).
The app's Credits screen names every publisher the served boards credit, with its licence or terms and
its links, from `/v1/boards`' `credits` (D-193, #260).
