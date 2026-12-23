# Engineering practices

Practices that change the product code: each one prevented a defect that reached, or nearly reached, a user in
more than one project. Read the section a task touches, not the whole file. The rules and the floor are in
`AGENTS.md` §4; the full security baseline is `docs/security-baseline.md`. A practice here is guidance for the
code, not a gate: nothing checks for it except a reviewer who is asked.

## Tests are the truth signal

- **Run the tests yourself.** A document or an agent saying "tests pass" is not evidence (seed E.1).
- **A test through the real entry point.** Every load-bearing path has at least one test that enters where a user
  enters — the HTTP route, the CLI command, the screen — not only unit tests on the function behind it. A unit
  test can pass while the route never calls the function.
- **One canonical mock per integration, plus a contract test.** Build one fake client per external integration
  before the integration code, and fold any parallel mocks into it. Tests drive that fake, never per-test stubs.
  A contract test against the real API (or its recorded responses) keeps the fake from drifting. Every rule the
  fake enforces cites the dependency's own docs or the contract test — a rule in a fake with no source is a guess.
  `/wiring-an-integration` has the steps.
- **A fixture supplies a non-default value.** When every fixture, machine and CI run feeds the one input that
  makes a branch a no-op, the real branch has never run, and coverage still reports it covered. At least one
  fixture configures the dependency in a non-default state and drives one real request end to end.
- **Coverage gaps are design tells, not targets** (seed J.3): test the behaviour a gap exposes; never game the number.
- **Flaky test:** retry it once. Still flaky → mark it (`@pytest.mark.flaky` or the stack's equivalent, with a
  one-line reason) and add one line to `docs/later.md`. Never an issue per flake, never a silent skip.

## Code that ships

- **An import and its dependency land in the same edit** (seed C.6): a new `import X` and its `X>=N` entry in the
  manifest (`pyproject.toml`, `package.json`, …) are one change. Otherwise it works for the author and breaks in
  CI and on every other machine.
- **Fail direction follows the control's class.** Auth and safety controls fail CLOSED on an error or timeout
  (deny), with a tested switch to disable them. Fairness controls — rate limits, quotas — fail OPEN (serve the
  legitimate request when the limiter is down). Either one in the wrong direction is a user-facing defect.
- **Destructive defaults are off.** No reseed, reset, drop or wipe that runs unless someone turns it on. The env
  form is the one that ships: `os.getenv("SEED_ON_STARTUP", "true")` looks configurable, and the default is what
  runs when nobody sets the variable.
- **Runtime config, never build-baked.** A value that differs per environment is read when the process starts,
  from one typed settings object validated at startup (seed K.2). A value baked into the image or bundle ignores
  the environment it runs in, silently.
- **Security-critical config is validated at startup**, and a production process refuses to start on an insecure
  value — auth off, an empty key, `0` — instead of defaulting to it.
- **Server-side authorization on every mutating route.** A client-side check is UI only; assume the client is hostile.
- **No plaintext credentials, no default admin password.** Hash from day one; secrets come from the environment
  or a secrets manager, never a literal in code.
- **CORS is an allowlist**, never allow-all together with credentials.
- **Generic errors to the client, detail in the server log.** No stack, SQL or internal path in a response, and no
  answer that tells an attacker which usernames exist.
- **Log at boundaries:** API entry, database write, external call, queue publish and consume. Structured, never a
  bare print.

## What is running is not what you built

- **Version-stamp the health probe** (seed L.7): `/health` returns `{status, version, build}`, with the build id
  set by the build. After a deploy, the `build` it returns must equal the one you meant to ship — a green probe
  proves *up*, never *which code*. A restart is not a rebuild: if the old build answers, fix the pipeline.
- **Configured is not working** (seed L.8): call every external dependency once for real and read the result
  before calling it ready. Valid credentials can sit in front of a backend that answers "not deployed".
- **Config reaches the process, not just the values file** (seed L.9): read each critical value back from inside
  the running process — set or empty, and its length, never the value.
- **A person who did not build it walks the primary journey** with only the shipped docs. That is the owner's
  device check at release (`/going-live`).

## Working with subagents

- **One fact in one place.** When three subagents write the same helper or the same table, factor it out and give
  the data module a test that every entry is reachable (seed K.5).
- **Shared contracts are frozen before dispatch** — symbol names, signatures, sync or async, env names — with
  `grep -n` output pasted into the plan (seed K.8). Otherwise: import errors at runtime.
- **A reviewer authored none of the code** (seed K.7): a fresh subagent with the reviewer profile, never the
  session that wrote it.

## Where the rest lives

- `docs/security-baseline.md` — the web and API security baseline in full
- `permission-matrix.md` — what the agent may and may not do, and the BLOCKING taxonomy
- `.agents/rules/issues.md` — when an issue is opened, and the labels
- `.agents/rules/playbook-seeds.md` — the seed library (`seed C.6`, `L.7`, …), read when useful
