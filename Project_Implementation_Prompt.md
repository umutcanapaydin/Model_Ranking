# Project Implementation Prompt (the owner's kickoff message)

> The paste-ready FIRST message from the owner to a fresh agent. It teaches nothing — the rules live in `AGENTS.md`,
> which the harness loads anyway. Its job: name the task and get a short echo-back before any code, so a wrong
> reading is caught in one message instead of one pull request.

## Prompt A — NEW PROJECT

```text
This project runs on DevFlow (INSTALL.md). You are the lead agent; I am the owner.

Task: <one sentence — what we are building>
PRD: <path or "attached" — docs/prd.md>

1. Run /setup-project and ask me its questions. If we wrap an OSS engine, docs/license-review.md first.
2. Before any code, echo back in at most 10 lines: what you understood, the first issues you would file (one per
   requirement), and every ambiguity in my inputs with its resolution — "from doc X" or "needs your decision".
3. Stop after the echo-back. Then work the issues with /fix-issue and /work-enhancement.

The floor (AGENTS.md section 4): branch and DRAFT pull request only — I mark ready and I merge.
```

## Prompt B — A RUNNING PROJECT (new session or new agent)

```text
This is a running DevFlow project and you have no memory of it; the files do.

1. Run /start-session.
2. Echo back in at most 5 lines: what is in flight, what waits for me, anything uncommitted (list it, do not clean
   it up), and your next step.
3. Stop; I confirm, then you continue.

Task for this session: <one sentence>
```

**Owner's note:** if the echo-back is wrong or thin, the agent did not read the files — correct it before approving
anything. For a throwaway experiment, skip all of this on a `spike-*` branch.
