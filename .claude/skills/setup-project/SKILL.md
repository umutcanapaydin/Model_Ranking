---
name: setup-project
description: Use once, when DevFlow is installed into a new or existing project, before any code; also when the owner revisits the setup choices.
---

Ask the few choices that shape the work once, up front. An agent that guesses them has made the owner's
decisions for them.

## 1 · Read first, so you only ask what the repository cannot tell you

`pyproject.toml` or the stack's manifest (project name), `git remote -v`, `git config user.email`,
`.devflow-stack`, `command -v gh`, `.gp/installed` (an earlier DevFlow), and whether there is code beyond
the starter, in which language. State what you read and let the owner correct it.

## 2 · Ask, in ONE message, numbered, each with its default

1. **Where are we starting?** New · an existing codebase to adopt · an earlier DevFlow install (an
   upgrade: stop and follow `UPGRADING.md`). Default from §1 — say which fact decided it.
2. **The stack.** `python` (default) or its name. Any other stack binds its commands in `stack.mk`:
   `STACK_LINT`, `STACK_TYPECHECK`, `STACK_TEST`, `STACK_FAST` (the post-edit lint), `STACK_DEPS`
   (`INSTALL.md`, "Binding another stack"). An unbound `STACK_TEST` fails the gate.
3. **HIGH paths** — the short list of globs where a change gets a review before merge: auth, payment,
   migrations, deploy. Default: none until the first one appears. Keep it short; everything else is
   reviewed once, at release.
4. **Release review** — the Security-Reviewer and the Tester run once per release (`/going-live`). Which
   model? Default: the Tester on `sonnet`, the Security-Reviewer on the session's model.
5. **The release** — the deploy command, the rollback command (or `none` and why), the files the deploy
   reads that git does not track (`.env.production`, a plist, a signing profile), and how the owner
   device-checks a release (TestFlight on a phone, a staging URL in a browser). Default: decided at the
   first release.
6. **The product copy language** — English (default) or which.
7. **QA verification** — off (default: a bug closes when its fix merges, its red→green test the proof) or
   on (a person verifies on a deployed build; `.agents/rules/issues-qa.md`).

The owner may answer "defaults". An unanswered question takes its default, written down as one.

## 3 · Record and install

- Copy `docs/project-brief.template.md` to `docs/project-brief.md` and fill every field; mark defaults.
  The `QA verification:`, `Deploy command:`, `Rollback command:` and `Runtime config files:` lines keep the
  template's wording — the skills read them.
- The stack, one word, to `.devflow-stack`; `stack.mk` for a stack other than `python`. A model other than
  the session's goes in as `model: <name>` in that profile's frontmatter (`.claude/agents/*.md`).
- Fill `AGENTS.md` §1–§2, `docs/prd.md`, `docs/architecture.md`, and the README's title.
- `make install`, `make hooks` (the gate before every push), `make labels` (without `gh` it prints the
  labels to create by hand). Install in the main clone (`git worktree list`'s first path): `.venv` and
  `.gp/installed` are per tree.
- Commit on `setup/devflow`, open a draft PR, `/pre-merge`. The owner merging it signs the choices. Without
  `gh`: push and hand over `https://github.com/<owner>/<repo>/compare/<default-branch>...setup/devflow?expand=1`.
- After the owner merges, start a new session from the repository root: the hooks were installed after this
  one started.

## Adopting an existing codebase

Never overwrite the project's files: `INSTALL.md`, "Installing into an existing repository", says which
file is merged how. Copy `docs/adoption-audit.template.md` to `docs/adoption-audit.md` and fill it — what
exists, from `git ls-files` and one run of its tests — before changing anything. `make leak-scan` lists
tracked files that look like data (a dump, a key store); it reports only.

A choice that changes later: update the brief the same way, in a draft PR.
