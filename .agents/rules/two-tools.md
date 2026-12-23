# Two agent tools on one repository

Read this only while a second agent tool (Codex, or another) works in this repository beside Claude Code. Every
rule in `AGENTS.md` binds both tools; only the tooling differs.

- **One issue, one agent, one branch.** Claim the issue with a comment (`claimed by codex on fix/issue-12-login`),
  never commit on a branch the other tool opened, and work in separate worktrees — never two tools in one checkout.
  The branch, draft-PR and no-AI-attribution rules of `AGENTS.md` §5 apply to both.
- **A skill is a file.** `/fix-issue` means `.claude/skills/fix-issue/SKILL.md`: the second tool opens it and
  follows it. A reviewer profile (`.claude/agents/`) runs as a separate session of either tool, and the other tool
  is a valid fresh reviewer (seed K.7).
- **Hooks.** The hooks in `.claude/settings.json` run only under Claude Code, so the second tool runs
  `make check-fast` after its edits itself. Codex runs the Bash guard from `.codex/hooks.json` once the project
  is trusted; it trusts a hook by its hash, so after the guard changes, trust it again in `/hooks`.
