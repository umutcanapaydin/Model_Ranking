---
record_type: review
id: enhancement-speed-commit-gate-security
status: draft
seat: independent
process_version: v7.3.1
date: 2026-12-18
---
# Security Review — enhancement D-264 (#660), the speed ruling: `check-edit`, `check-commit` and their owner bundle

**Reviewer:** Security-Reviewer subagent (`.claude/agents/Security-Reviewer.md`)
**Independent:** yes. I wrote none of this change: not the ADR, `scripts/changed_tests.py`, its tests, the two
Makefile targets or the owner bundle patch.
**Seat and method:** a fresh seat (D-174), the worktree `seat-sec-660` on `review/speed-commit-gate-security` at
`8bfd710`, with its own venv (`make install` from the hash-checked locks). I read the range and the patch in full. I
applied the patch in the seat with `git apply`, ran the full offline suite (`sandbox-exec -f scripts/offline.sb`) and
`conformance/run-all.py` on it, then removed it with `git apply -R`. I probed `changed_tests.py` against crafted names and
crafted content in throwaway trees, and probed which index a commit-msg hook reads, in a throwaway repository. The probe
scripts live in the session scratchpad, outside the worktree. Nothing was pushed, and the main checkout was not touched.
**Date:** 2026-12-18
**Release range:** `d24e744..8bfd710` (the ADR D-264, its watch list row, `scripts/changed_tests.py`,
`tests/unit/test_changed_tests.py`, the `check-edit` and `check-commit` targets), and the owner bundle patch below
**Reviewed head:** cf53b287f56e46f6ccc31b661f1850a504a985b6
**Reviewed patch:** d8dc70c35836ef63821d6b67341ac482dd158b7b13e72193ff578cd0498c00c0 (round 3, `seat-sec-660-bundle-r3.patch`;
round 2 read `040cc7f4f0ff186c6ecb4571fc46a6e4f7966eb252396e61073734ffb9f6ead8`, round 1 `8f70a3e466242d2793681435e6e992b5665a053f1e62d9f7b4e01c6b87212654`;
each sha matched before I read it)
**Risk tier:** MEDIUM. The brief declares no HIGH paths (`docs/project-brief.md:110`). The change relaxes two controls
(the post-edit hook and the commit gate) and edits `.githooks/` and `.claude/settings.json` through an owner bundle. It
touches no auth, PII, payment or migration path, so §11's senior-review trigger does not fire.

## Verdict
PASS

Round 3 (at the end) closes M5, M6 and M7, the last open findings. Rounds 2 and 3 are appended below. Round 1's
text follows here unchanged, under its own verdict of BLOCKING, and round 2's under MINOR. R1 and R3 stay as accepted
risks.

One BLOCKING finding, B1. The patch is four files, but the gate's name list is in six places. If the patch is applied
as it is, `make gate` and CI go red: 5 pytest failures and 1 conformance failure. Every push then waits on a fix or on a
`--no-verify` bypass. The relaxation itself is sound. The pre-push `make gate` and CI still run everything, and every
place where `check-commit` is new falls back to running more checks, never fewer. M1 to M4 are cases where the commit
check runs fewer tests than it claims. Each is caught at the push, and none is exploitable.

## Findings

### BLOCKING
- **B1** owner bundle (`8f70a3e4…`): incomplete. `check-commit` is a fourth gate name. Three files the patch does not
  carry still know only three names, and one rule document still names the old hook target. Evidence, from the seat
  with the patch applied:
  - Full offline suite: `5 failed, 5963 passed, 36 skipped`. Without the patch, all of these pass. The failures:
    - `tests/unit/test_post_rewrite_hook.py:76`, `:86`, `:119`, `:128`;
    - `tests/unit/test_wave_check_m21_rules.py:1035`, which asserts `check-fast` in `scripts/wave_check.py`'s bypass
      message.
  - `conformance/run-all.py`: `conformance FAIL: 51 test(s) derived from conformance/, 1 failing`. The failure is
    `test-hook-claims FAIL: … 4 unbacked`. Its lines `:67-68` and `:897-899` require the PostToolUse hook to call
    `make check-fast` and print `make check-fast GREEN`/`FAILED`.

  **Why BLOCKING.**
  - The suite these break holds the hooks themselves. `test-hook-claims` is the one test that proves the post-edit hook
    blocks with exit 2 when `make` fails or is missing. While it is red, the new hook line has no running proof that it
    still fails closed.
  - A red `make gate` at pre-push makes `--no-verify` the easy way out, and that bypass is the very control D-264 keeps.
  - `.githooks/post-rewrite:44` (`case "$answer" in check-fast|check-red|check-docs)`) maps `check-commit` to `unknown`.
    So every amend of a code commit now runs the whole `check-fast` (`test_an_amend_commit_msg_already_covered_runs_nothing_more`
    logs one more run). That is fail-closed, but it is undocumented and slow, and the speed ruling meant the opposite.
  - `AGENTS.md:120` still says "After every Write or Edit the post-edit hook runs `make check-fast`". That is an
    enforcement claim the bundle makes false.

  **Remedy.** Rebuild the bundle. Add `.githooks/post-rewrite`, which needs `check-commit` in its case list and a
  stated rule for `needed == ran == check-commit`. Then, on the branch:
  - update `tests/unit/test_post_rewrite_hook.py`, `tests/unit/test_wave_check_m21_rules.py:1045` and
    `conformance/test-hook-claims.py` (clause 4, `POST_GREEN`/`POST_FAILED`, `:897-899`) to the new target, keeping
    their exit-2 cases;
  - update the hook sentence in `AGENTS.md:120`.

  Re-run the full suite and `make conformance` with the patch applied before asking for the verdict again. M1's fix
  belongs in the same rebuilt bundle.

### MINOR
- **M1** `scripts/changed_tests.py:156-159` (`staged_paths`) with `.githooks/commit-msg:44` (`:46` patched),
  `unset $(git rev-parse --local-env-vars)`: `check-commit` reads the wrong index.
  - The hook clears `GIT_INDEX_FILE` before `make check-commit` runs. Its own comment says this matters: "Read the index
    git is committing (GIT_INDEX_FILE may name a temporary one) before the environment is cleared". `changed_tests.py`
    then runs `git diff --cached` on the default `.git/index`, not on the index being committed.
  - Probe, in a throwaway repository with a commit-msg hook: with `a.py` staged and `b.py` modified, `git commit -a`
    commits both. Before the unset the hook saw `[a.py b.py]`; after it, `[a.py]`.
  - So a `git commit -a`, or `git commit <path>` with something else staged, selects the tests of the wrong path set.
    It can leave out a script, `ios/` or a conftest that would have forced `ALL`. The `swift-test` and `client-decls`
    legs then do not run either.
  - Fail-open at the commit. The pre-push `make gate` catches it.
  - Remedy, in the rebuilt bundle: have the hook pass the paths it already reads (`git diff --cached -z --name-only
    --no-renames` before the unset) to `changed_tests.py` as arguments or through a file. Also add a test that commits
    with `-a`.
- **M2** `scripts/changed_tests.py:23-24` and `docs/decisions.md:7555` (D-264's Mitigation): the blind spot is wider than
  the ADR says. It names tests that read a data file or reach a module through a subprocess. It does not name the tests
  that scan the source tree by path, and several of those hold security invariants:
  - `tests/unit/test_readonly_uri.py` (INV-23);
  - `tests/unit/test_yaml_guard.py`'s entry-point scans (INV-1, INV-46);
  - `tests/unit/test_security_invariants.py`.

  Probe:
  - I appended `sqlite3.connect("probe.db").execute("DELETE FROM x")` to `src/app/workflows/board_measurement.py`.
    `changed_tests.py` selected 2 files (`test_epoch_staleness.py` and `test_m5_board_measurement.py`), so
    `check-commit` would pass.
  - `test_readonly_uri.py` on the same tree: `2 failed` (`test_nothing_opens_a_database_but_the_named_writers…`).
  - Across all 54 `src/app` modules, none selects every test file `docs/security-invariants.md` cites. The broadest
    leaves out 7.

  Remedy: `check-commit` always adds the test files the register cites, derived from the register as the deploy gate
  derives them, and failing closed to `ALL` when that set is empty. Or name this class in the ADR and the docstring.
- **M3** `scripts/changed_tests.py:115-116`, `:148-151`: a conftest is refused when it is staged, but not when it is
  reached.
  - `tests/conftest.py:27` imports `tests.skips`. `skips.apply` (`:300`) and `skips.offline()` (`:283`) decide, for
    every test, whether it is skipped and whether the run must be offline.
  - Staging `tests/skips.py` selects 9 test files. A change there that skips everything, or relaxes the offline
    requirement, passes those 9 as skipped or green.
  - Remedy: when `reached_from(start)` contains a conftest, return `ALL` (or every test under that conftest's
    directory).
- **M4** `Makefile:248`: `$$sel` is unquoted, so it is both word-split and glob-expanded.
  - A test file named `tests/unit/test_[a].py` is printed as itself. `sh` then expands it to `tests/unit/test_a.py`
    when that file exists, so the staged test never runs. Probe: a failing `test_[a].py` beside a passing `test_a.py`
    gave pytest the argv `tests/unit/test_a.py`.
  - A space or a newline in a name splits it into two arguments, and pytest refuses them. That is loud, so it fails
    closed.
  - No argument can start with `-`: every selected path begins `tests/` (`changed_tests.py:149`).
  - Remedy: `set -f` before the pytest line, or `ALL` for any selected path outside `[A-Za-z0-9_./-]`.

### PASS
- **Fails closed where the brief asked.** I checked every case in a throwaway tree, and each gives `ALL`:
  - a path outside `src/app/**.py` and `tests/**.py` (`:113-114`);
  - a conftest (`:115-116`);
  - a deleted or renamed module, both sides of a rename being read by `--no-renames` (`:117-118`, `:157`);
  - a module no test reaches (`:150-151`);
  - nothing staged (`:106-107`);
  - any file in the graph that does not parse (`:80-81`);
  - no node (`:65-66`);
  - `tests/../src/app/__init__.py` (not a known module);
  - a symlinked helper under `tests/` that nothing reaches;
  - a non-test `.py` under `tests/fixtures`;
  - `src/app/notes.md`, and an upper-case `.MD`.

  Only `.md` outside the code directories (`:110`, the same `CODE_DIRS` as `commit_gate.py`) reaches no test, and only
  a docs-only commit can be all such files, which `commit_gate.py` routes to `check-docs`. An uncaught exception exits
  non-zero, and `rc=$$?` right after the command substitution (`Makefile:245-246`) turns that into the whole
  `check-fast`.
- **Over-selection, not under-selection, is the graph's default.** A reference to `app.x.y` also reaches `app.x` and
  `app`. Text mentions (`importlib`, `monkeypatch.setattr("app…")`, `src/app/….py`) count as references. Most
  `src/app` modules select 198 test files.
- **The recipe matches `test`.** `MODEL_RANKING_REQUIRE_ARTIFACT=1 $(OFFLINE_RUN)` is the same as `Makefile:127`, and
  `OFFLINE_RUN` is `:=`-pinned against the environment (`:115-116`). `--without test swift-test client-decls` is checked
  by `check_fast.py`: an unknown name fails (`check_fast.py:164-167`).
- **No arbitrary make target.** The commit-msg case list gains one literal, `check-commit`. HEAD's copy of
  `commit_gate.py` still names the gate. `scripts/wave_check.py:792` treats `check-commit` as strictly as `check-fast`.
- **The hook line changes only its target.** With `check-fast` and `check-edit` both replaced by one token, the old
  and new `command` strings are byte-identical. `CHECK_FAST_ARGS` comes from `post_edit_scope.py`, which prints only
  `--only-records` or nothing, so it cannot inject. The allowlist gains two exact `Bash(make check-edit)` and
  `Bash(make check-commit)` entries, not a `:*` wildcard (test-hook-claims clause 5).
- **No edit escapes the push.** `check-edit` checks less than before, but everything it drops runs in `make gate`
  (`Makefile:338`) at pre-push and in CI, which this change does not touch.
- **Bundle shape.** Exactly four `diff --git` headers (`.claude/settings.json`, `.githooks/commit-msg`,
  `scripts/commit_gate.py`, `tests/unit/test_commit_gate.py`), no binary hunk, 71 changed lines. It applies cleanly to
  `8bfd710` and reverses cleanly.

## Gates passed
- [x] Secret scan green: `make secrets` in the seat at `8bfd710`, `INF no leaks found`
- [x] `make deps` (pip-audit) green: `No known vulnerabilities found`
- [x] `make slopsquat` green: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. The range imports only the
  standard library.
- [ ] Conformance with the bundle applied: `conformance FAIL: … 1 failing` (test-hook-claims, B1). Without the bundle
  it passes: `test-hook-claims PASS: … 0 unbacked`.
- [x] Default-deny preserved for new external surfaces: there is no new route or listener.
- [ ] Permission-matrix not violated: the bundle carries the `.claude/` and `.githooks/` edits for the owner, as it
  should. But it leaves out `.githooks/post-rewrite`, which must move with them (B1).
- [x] Prompt-injection hygiene: no LLM input is added, and file contents are only parsed by `ast` and regex.
- [ ] Auth/PII checks: not applicable (no such path)
- [x] SAST: `ruff check --select S` over `scripts/changed_tests.py` and `tests/unit/test_changed_tests.py`, `All checks
  passed!`

## Acceptance criteria evidence
D-264's clauses are the criteria (`docs/decisions.md:7526`).
- Clause 1 (after an edit, `check-edit`): `Makefile:240-242`, and the bundle's PostToolUse line. Its proof,
  `conformance/test-hook-claims.py`, is red against the bundle (B1).
- Clause 2 (a code commit, `check-commit`):
  - `Makefile:244-249`, `scripts/changed_tests.py:104-153`, and the bundle's `commit_gate.py:79`;
  - tests: `tests/unit/test_changed_tests.py:52`, `:58`, `:65`, `:70`, `:75`, and the bundle's
    `tests/unit/test_commit_gate.py` rows;
  - fails closed: holds except M1 to M4.
- Clause 3 (unchanged push and CI): `Makefile:338` (`gate`) and `.githooks/pre-push` are untouched by the range and the
  bundle.

## Risks queued
- **R1** `Makefile:245` runs the working tree's `scripts/changed_tests.py`. The hook judges a commit that changes
  `commit_gate.py` by HEAD's copy, but a commit that changes `changed_tests.py` is judged by its own new copy. The
  Makefile and `check_fast.py` already carry the same exposure, so this is not new in kind. A HEAD copy, as commit-msg
  does for `commit_gate.py`, would close it.
- **R2** When post-rewrite learns `check-commit` (B1), `needed == ran == check-commit` must not be read as "covered"
  without saying why. Under the import graph, the amend's own paths do reach every test the amend can break. But an
  `--amend -a` hits M1 again.

## Round 2 — 2026-12-18, the fixed branch at `7508e08` and the rebuilt bundle `040cc7f4…`

**Verdict:** MINOR (the `## Verdict` line above). B1 and M1 to M4 are closed. Narrowing M3 is accepted, and so is
leaving R1 as it is. M5 to M7 are new, and each is caught at the push.

**Seat and method.**
- I merged `7508e08` into the seat (`9baba10`, a merge over my record `444cc9b`).
- I checked the r2 patch's sha256 before I read it. It has nine `diff --git` headers and no binary hunk. Its
  `.claude/settings.json`, `scripts/commit_gate.py` and `tests/unit/test_commit_gate.py` hunks are byte-identical to
  round 1's.
- I applied it in the seat and ran the full offline suite under `scripts/offline.sb`: `5970 passed, 36 skipped`, 0
  failed. `conformance/run-all.py` gave `conformance PASS: 51 test(s) … 0 failing`. Then I reverted it with
  `git apply -R`.
- I probed the patched hooks in a throwaway repository, with a fake `make` that prints `CHECK_COMMIT_PATHS_FILE`. I
  also probed `scripts/changed_tests.py` against the 7508e08 tree.

### Round 1's findings, re-verified
- **B1 closed.**
  - The bundle now carries `.githooks/post-rewrite` (`check-commit` is in its case list) and the three tests.
    `conformance/test-hook-claims.py` keeps its exit-2 and no-`make` cases and changes only the target name.
  - `AGENTS.md:120` now says what the post-edit hook runs.
  - Both suites are green with the patch applied (above).
- **M1 closed.** The patched commit-msg reads `git diff --cached -z` into a file before it clears `GIT_INDEX_FILE`.
  Probe results, from the fake `make`:
  - `git commit -a`, with `a.py` staged and `b.py` modified: `paths=[src/app/a.py src/app/b.py]`;
  - `git commit -o b.py`, with `a.py` staged: `paths=[src/app/b.py]`.

  Round 1 had seen `[a.py]` and the default index. An empty paths file gives `ALL` (nothing staged). A missing one
  makes the script exit 2, and the recipe reads that as `ALL`.
- **M2 closed.** `invariant_tests` (`scripts/changed_tests.py:167`) adds the 59 test files the register cites to every
  selection. The round 1 probe module, `board_measurement.py`, now selects 61 files, `test_readonly_uri.py` among them.
  One fail-open gap is left; it is M5.
- **M3 closed, as narrowed.** `tests/skips.py` now gives `ALL` ("a conftest reaches tests.skips"; `:158-159`).
  - **Ruling on the narrowing: accepted.** A src module that `tests/conftest.py` imports (`build`, `refresh`,
    `arena_slices`) still selects the tests that import it. Every module reaches `build`, so the alternative is
    `ALL` on every commit, which is the old gate.
  - What the narrowing gives up is a change to the network-guard targets those modules expose. That is bounded:
    - the selected run is still offline at the OS level (`$(OFFLINE_RUN)`, `scripts/offline.sb`);
    - the conftest refuses to start without that (`tests/conftest.py:283`);
    - the 198 tests that import `build` run.

    The docstring (`:26-29`) says this.
- **M4 closed.** The recipe starts with `set -f` (`Makefile:245`). Under `set -f`, the round 1 probe's
  `tests/unit/test_[a].py` reaches pytest as itself. A name with a space still splits and pytest refuses it, which is
  loud.
- **R2 closed.**
  - The patched post-rewrite no longer reads `needed == ran == check-commit` as covered. It writes the amended
    commit's paths against its parent to `CHECK_COMMIT_PATHS_FILE`.
  - Probe: amending `a.py` onto a commit of `b.py`. commit-msg gave `paths=[src/app/a.py]`, then post-rewrite ran
    `make check-commit paths=[src/app/a.py src/app/b.py]`.
- **R1: accepted, kept as a risk.** The working tree's `changed_tests.py` still judges its own commit. That is the
  same trust as the Makefile and `scripts/check_fast.py` already have. `make gate` at pre-push and CI do not depend on
  it.

### New findings (MINOR)
- **M5** `scripts/changed_tests.py:167-173` (`invariant_tests`): an empty register set fails open. When
  `docs/security-invariants.md` is missing or cites nothing, the set is silently empty.
  - Probe: on a tree without the register, and on one whose register cites no test, `board_measurement.py` selects
    2 files, round 1's result.
  - A commit that changes a src module and also deletes or empties the register runs no invariant test. A staged
    `.md` outside the code directories is skipped (`:119`), and the register is read from the work tree.
  - AGENTS.md §3.5 says a derived set that is empty or errors is a failure.
  - Remedy: raise `Unmapped` (`ALL`) when the register is missing or cites no test file, and treat a staged
    `docs/security-invariants.md` as `ALL`.
- **M6** the r2 bundle's `.githooks/commit-msg` hunk (patch lines 54-71; the patched file's `:45-63`): the
  paths-file block is pasted twice.
  - The second `paths_file=""` drops the first file before the EXIT trap can remove it. So every code commit leaves
    one mode-0600 file of staged path names in the system temp directory.
  - Probe: one file left per `check-commit` commit (`src/app/a.py src/app/b.py`, `src/app/b.py`, `src/app/a.py`).
    The selection itself is correct, and the paths are not secrets.
  - Remedy: delete the second copy at the next bundle.
- **M7** neither the branch's tests nor the bundle's prove the M1 and R2 fixes through the real hooks.
  - `tests/unit/test_changed_tests.py:102` tests `--paths-file` on the script alone.
  - No test runs `git commit -a`, `-o` or an amend through `.githooks/commit-msg` or `post-rewrite` and checks the
    paths `make check-commit` receives. M6 would have shown up in such a test.
  - Remedy: extend the fake `make` in `tests/unit/test_commit_gate.py` and `tests/unit/test_post_rewrite_hook.py` to
    log `CHECK_COMMIT_PATHS_FILE`'s contents, and assert on `-a`, `-o` and an amend.

### Gates (round 2)
- [x] Full offline suite with the r2 patch applied: `5970 passed, 36 skipped` (0 failed)
- [x] `conformance/run-all.py` with the r2 patch applied: `51 test(s) … 0 failing`
- [x] Round 1's `make secrets`, `make deps` and `make slopsquat` lines stand. Round 2 adds no import and no
  dependency (`re` and `argparse` only).

### Risks queued (round 2)
- **R1** as above, accepted.
- **R3** `Makefile:245`: `CHECK_COMMIT_PATHS_FILE` is read from the environment. A stale value in a shell where
  someone runs `make check-commit` by hand selects that file's paths. The hooks always set it, and they remove it
  on exit.

## Round 3 — 2026-12-18, the branch at `cf53b28` and the rebuilt bundle `d8dc70c3…`

**Verdict:** PASS (the `## Verdict` line above). M5, M6 and M7 are closed. R3 is accepted as a risk. Nothing is open
except the accepted risks R1 and R3, and the observation R4.

**Seat and method.**
- I merged `cf53b28` into the seat (`6077f18`).
- I checked the r3 patch's sha256 before I read it. It has nine `diff --git` headers and no binary hunk. Seven files'
  hunks are byte-identical to round 2's. Only `.githooks/commit-msg` and `tests/unit/test_commit_gate.py` differ.
- I applied it in the seat and ran:
  - the full offline suite under `scripts/offline.sb`: `5973 passed, 36 skipped`, 0 failed. That includes the new
    hook-level test, which the author could not run;
  - `conformance/run-all.py`: `conformance PASS: 51 test(s) … 0 failing`;
  - `ruff check src tests scripts`: `All checks passed!`.

  Then I reverted it. `git apply` warns of one blank line added at the end of `tests/unit/test_commit_gate.py`, which
  is cosmetic. Round 2's hook and selection probes ran again on a scratch tree of `cf53b28` with the patch applied.

### Round 2's findings, re-verified
- **M5 closed.** `scripts/changed_tests.py` now gives `ALL` in three cases:
  - a staged register (`:122-123`);
  - a missing register (`:176-177`);
  - a register that cites no existing test (`:180-181`).

  Probe: `board_measurement.py` on a tree without the register, and on one whose register cites nothing, gives `ALL`
  ("… is missing", "… cites no test that exists"). Before, both selected 2 files. The real register still adds its 59
  cited files (61 selected, `test_readonly_uri.py` among them).
  Test: `tests/unit/test_changed_tests.py::test_without_a_register_of_cited_tests_everything_runs`, which passes.
- **M6 closed.** The patched `.githooks/commit-msg` has one paths-file block and one EXIT trap.
  Probe: across a `commit -a`, a `commit -o` and an amend, the probe left 0 temp files of path names in the system
  temp directory. In round 2 it left 3. The probe saw the same paths as round 2: `[a.py b.py]`, `[b.py]`, and on the
  amend `[a.py]`, then post-rewrite's `[a.py b.py]`.
- **M7 closed.** `tests/unit/test_commit_gate.py::test_check_commit_is_handed_the_paths_git_commits[-a|-o]` runs the
  real hook. Its stub `make` records `CHECK_COMMIT_PATHS_FILE` and the file's contents.
  - It asserts what git commits: `-a` gives `src/a.py src/b.py`, and `-o` gives `src/b.py`.
  - A regression to the default index would hand it `[]`, so the test fails on round 1's M1.
  - It passed in the full run with the patch applied.

### Rulings
- **R3: accepted as a risk.**
  - Both hooks set `CHECK_COMMIT_PATHS_FILE` themselves before every `check-commit` they run, so a value inherited
    from the shell never reaches a hook's check.
  - Only a `make check-commit` run by hand in a shell that exports a stale value selects from that file. That is an
    operator's own run, and the pre-push `make gate` does not read the variable.
- **R1:** unchanged, accepted (round 2).

### Risks queued (round 3)
- **R4** `tests/unit/test_commit_gate.py::test_check_commit_is_handed_the_paths_git_commits` checks only that the
  file it was handed is gone. A future duplicated block like round 2's M6 leaks the *first* file, whose path is never
  exported, so this test would not see that leak. The single block is the real fix, held by inspection and the round 3
  probe.

### Acceptance criteria evidence (round 3)
D-264's clauses (`docs/decisions.md:7526`):
- Clause 1 (`check-edit` after an edit): `Makefile:240-242`, and the bundle's PostToolUse line. Proof:
  `conformance/test-hook-claims.py` (`POST_GREEN`/`POST_FAILED`, exit-2 and no-`make` cases), green with the patch
  applied.
- Clause 2 (`check-commit` on a code commit):
  - `Makefile:244-249`, `scripts/changed_tests.py:116-182`, and the bundle's `scripts/commit_gate.py:79`,
    `.githooks/commit-msg` (the paths-file block) and `.githooks/post-rewrite` (the `check-commit` case and its rerun
    over the commit's paths);
  - tests: `tests/unit/test_changed_tests.py:52`, `:58`, `:65`, `:70`, `:75`, `:102`, and
    `test_without_a_register_of_cited_tests_everything_runs`;
  - bundle tests: `tests/unit/test_commit_gate.py` (the rows and
    `test_check_commit_is_handed_the_paths_git_commits`) and `tests/unit/test_post_rewrite_hook.py`.
- Clause 3 (unchanged push and CI): `Makefile:338` and `.githooks/pre-push` are untouched by the range and the bundle.
