# Tool Suitability Matrix

> What an AI coding agent does reliably on its own, and what needs a sharper spec or the owner's eyes. Read it
> when scoping an issue (`/triage-issue`) or deciding whether a change touches a HIGH path. It reflects published
> guidance from OpenAI, Anthropic and academic studies.

## Strong fit — delegate freely (LOW)

The red→green test, `make gate` and the release review are enough.

- Test generation (unit + integration)
- Documentation (README, changelog, comments, ADR drafts via `/log-decision`)
- Refactoring with clear patterns (rename, extract, move)
- Small features with explicit acceptance criteria (≤2 files)
- Bug reproduction from clear steps (`/fix-issue`)
- Internal tools, CLI utilities, data parsing
- API client wrappers behind the `clients/` Protocol (D-001)
- Data-shape migration helpers, boilerplate (config, schemas)
- A first-pass code review (`/repo-review`), codebase explanation, onboarding docs
- Turning requirements into a task list

## Medium fit — a sharper spec, and a closer look at the diff (MEDIUM)

- Multi-file features (>2 files, cross-module) — contracts drift between modules
- Performance work — needs a measurement before and after
- Database schema migrations — reversible only
- UI flows that touch backend logic
- Data pipelines
- External API integrations — through the Protocol boundary, with a contract test (`/wiring-an-integration`)
- Error handling and retry logic — test every failure mode
- Logging and observability — verify PII redaction
- CI/CD and deploy files — the agent proposes the diff, the owner applies it (AGENTS.md §4)

## Weak fit — the owner's go-ahead, and a reviewer (HIGH)

Agents fail here often, and tests do not catch reasoning bugs about authorization. These are the brief's HIGH
paths: the change needs the owner's go-ahead in the issue or the session (AGENTS.md §6), gets the Code-Reviewer
on its branch, and the release Security-Reviewer reads it in depth (with SAST).

- **Authentication and authorization logic** (Lovable CVE-2025-48757; Veracode: 45% of AI-generated code had an
  OWASP Top 10 flaw)
- **Cryptography** — hand-rolled crypto is almost always wrong
- **Payment and financial logic** — idempotency, double-spend, money handling
- **Security controls at trust boundaries** — input validation, row-level security, ACLs
- **Regulated data** — PII redaction, PDPL / GDPR, audit trail
- **Irreversible migrations** — dropping columns or tables, deleting data
- **Production deploy automation** (Replit's production database deleted through a "code freeze", Jul 2025)
- **Distributed-system changes** without strong tests (consistency, ordering, partial failure)
- **Large refactors** (>10 files) without architecture constraints

## How to use it

- When an issue is triaged, its tier is the highest of the tasks in it. Unsure → go up a tier.
- Keep the brief's HIGH path list short and true to this table: a long list turns every PR into a review.
- A category not listed here: decide its tier once, write it into the brief.

## Anti-patterns

- Treating a weak-fit task as medium "because we have tests".
- Treating a medium-fit task as strong "because the spec is clear" — multi-file changes still drift contracts.
- Letting the tier slide down over time ("we're good at this now"); nothing in the field data supports that.
