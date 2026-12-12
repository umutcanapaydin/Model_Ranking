---
record_type: review
id: enhancement-issue-642-score-only-models-security
status: draft
seat: independent
process_version: v7.3.1
date: 2026-12-12
---
# Security Review — enhancement #642, score-only models (branch `enhancement/issue-642-score-only-models`, PR #643)

**Reviewer:** Security-Reviewer subagent (`.claude/agents/Security-Reviewer.md`)
**Independent:** yes. I wrote none of this change's code, tests, ADR or lock edit.
**Seat and method:** a fresh seat (D-174), dispatched at the owner's request (`make review-need-branch` computed
`none` in light mode). I worked in my own `git worktree` on `review/642-security` at `e46b6a3`, with my own venv, and
did not touch the main checkout, the hosted engine or any launchd service. I read the whole range. I timed every new
regular expression on hostile input, reproduced the slow one through `reconcile()`, probed `model_age.record_names`
on an empty, an unreadable and a planted live artifact, called `/health` in-process on the seat's copy of today's
served artifact (its sha1 unchanged afterwards), and checked the lock's hashes against PyPI's JSON API. Probe scripts
live in the session scratchpad, outside the worktree.
**Date:** 2026-12-12
**Release range:** `ccdc91c..e46b6a3` (merge base with `origin/main`; 24 files, D-258 as amended 2026-12-11, and the
#644 filelock lock bump)
**Reviewed head:** e46b6a37e716c03f8ec2ca7f77cd56c88ca2d25d
**Risk tier:** MEDIUM. The brief declares no HIGH paths (`docs/project-brief.md:110`). The change adds two parsers of
untrusted upstream input and relaxes a data-integrity guard (D-164, D-220). It touches no auth, PII, payment or
migration path (the two new tables are additive `CREATE TABLE IF NOT EXISTS`), so §11's senior-review trigger does not
fire.

## Verdict
MINOR

No BLOCKING. Three MINOR findings, none of which can publish a wrong or hostile name: M1 lets a hostile upstream name
stall the night's build (the served artifact stays); M2 and M3 are fail-open gaps in states unreachable today.

## Findings

### BLOCKING
- none

### MINOR
- **M1** `src/app/workflows/registry.py:934` (`_SPELLED_DATE_TAIL`), applied at `:940` from `:963`; and
  `:1218`/`:1232` (`_AFFIX_WORD` in `_affix_forms`, applied at `:1261` and `:973`) — ReDoS (OWASP A05 / CWE-1333):
  a hostile board name stalls the whole night's build.
  - **Why it is slow.** `[\s\-_]*\(?\s*` gives a run of blanks two overlapping quantifiers, and `.sub` retries from
    every start position, so a blank run that is not followed by a date is cubic. `_AFFIX_WORD`'s `[-_\s]+` inside a
    `while ... .sub` loop is quadratic.
  - **Measured.** Through the real entry point, `reconcile()` on a planted pair (price alias `x/zeta-orb`; scores
    `zeta-orb-2506` and `"Zeta" + n blanks + "Orb"`, which the grammar reads as `zeta-orb`): n=500 took 0.64 s,
    n=1000 5.09 s; directly, n=2000 took 40.9 s. Each doubling costs about 8x, so a name of about 7 KB passes the
    build child's 25-minute kill (`refresh.py:115`, `BUILD_LIMIT_SECONDS`). `_affix_forms` on 8,000 blanks took 3.2
    s (about 13 minutes at 128 KB), and it runs on every staged score name and every price alias.
  - **Who can reach it.** Any publisher of a board row or a price alias: no client bounds a raw name's length (the
    only bound is the report's 80 characters, `build.py:413`, applied after reconcile). The cubic path needs a joined
    model, and the same hostile board makes one by also listing `<priced id>-2506`.
  - **Impact.** The child is killed, the night is lost for every source, and it repeats while the row stays upstream.
    The served artifact stays and nothing wrong is published, so it is MINOR by the same calibration as the release
    review's M23 (`docs/reviews/release-security.md:1687`), though cubic where M23 was quadratic.
  - **Remedy.** Bound a name before it is staged (for example, drop names over 200 characters with a reason in
    `drop_reasons`; `_DISPLAY` serves at most 64 anyway), and make the tail pattern linear (anchor it, or match it on
    `written.rstrip()[-24:]`). Add a timing test with a 10,000-blank name.
- **M2** `src/app/workflows/model_age.py:117-138` (`_carry`) — the score-only age rule fails OPEN on a live artifact
  whose `name_history` table exists but is empty.
  - `_carry` returns True whenever the table is present, whatever it holds. `record_names` then dates every board name
    with tonight, and every undated backlog model with a recent row registers from a score alone. Probe: a live
    artifact made by `schema.connect()` (table present, no rows) plus scores `Vicuna 13B` and `Old Model X` → both
    dated `2026-12-12`; the same names against an unreadable file → `None` (backlog), as D-258 clause 1 promises.
  - **Reachability.** None today. Every served artifact comes from `build()`, which records every board name before
    reconcile, and a build with no scores fails `minimum_models`. The kept state the nightly carries from is that
    artifact (`.github/workflows/nightly-hosted.yml:81`).
  - **Why it matters.** D-258 clause 1 says "a table the build cannot read is that first night, never an empty
    history". An empty table is the one degenerate state that reads as an empty history, and its failure admits the
    whole backlog in one night. The test `test_no_readable_history_is_the_first_night_never_an_empty_one`
    (`tests/unit/test_model_age_642.py:271`) covers no file and an unreadable file, not an empty table.
  - **Remedy.** `return bool(rows)` at `model_age.py:138`, plus that case in the test's parameters.
- **M3** `src/app/workflows/public.py:35-41`, `:58-62` — the public derivation does not clean `model_facts`, the new
  table with a `source` column. A left-out source's facts (its raw names, release dates and flags) would survive into
  the public artifact, and the survivor check would not see them.
  - `_REMOVE` and `_SURVIVORS` are hand-kept lists of tables beside the schema they guard (AGENTS.md 3.5).
    `test_no_table_keeps_a_row_of_a_left_out_source` (`tests/unit/test_public_artifact.py:353`) states that every
    table with a `source` column is cleaned, but it plants a left-out row only in `access`, so it passes vacuously for
    `model_facts`.
  - **Reachability.** None today: `LEFT_OUT` is empty (D-186), and `REMOVED_SOURCES` holds only
    `metr_time_horizons`, which writes no facts. `/v1` serves no column of `model_facts`.
  - **Remedy.** Derive the table list from `sqlite_master` (every table with a `source` column), fail closed on an
    empty list, and plant a `model_facts` row in the test.

### PASS
- **Display bound holds for every new path.** A score-only model registers only when its display passes `_DISPLAY`
  (64 characters, closed alphabet `[A-Za-z0-9 .+()\-]`), checked again on the chosen name at `registry.py:1330`
  before any row is linked. The tail and affix forms reach `candidates` only through the same `_DISPLAY.fullmatch`
  (`:973-978`). A hostile score-only name needs a recent row, a young age and the grammar, and it is still bounded
  by the growth guards (D-132, D-253). Raw names never reach `/v1`.
- **`/health`.** It adds one integer as a string (`adapter/main.py:1440`). The value comes from a read-only open
  (`:508`) memoised per artifact identity in at most five entries (`:516-518`), and any `sqlite3.Error` omits the
  field without changing `status`. On the seat's copy of today's artifact, `/health` returned 200 with
  `score_only: "0"`, `status: ok`, in 11 ms. No new route, no new input and no auth change.
- **SQL built from data.** Every new statement binds its values. The f-strings that remain interpolate only
  constants: `reset_source` against its allowlist, which now includes `model_facts` (`schema.py:470`), and
  `refresh.py:1819-1830` over `CARRY_TABLES`, filtered to tables present in `sqlite_master`. `ruff --select S` over
  the changed modules is clean.
- **INV-23.** `_carry` opens the live artifact through `schema.open_readonly` (`model_age.py:123`; derived URI,
  `mode=ro`). After `record_names`, the planted live file's sha256 was unchanged and no sidecar file appeared. An
  unreadable or table-less live artifact reads as the first night (the backlog), which fails closed.
- **Fail direction of the age rule.** `_Ages.refusal` (`registry.py:1134-1154`) refuses on:
  - a non-release word, an `unreleased` flag or a `router` flag;
  - a known release outside the window;
  - any spelling with no history.

  `recent()` (`:1089-1099`) rejects undated, unparseable and future dates (more than one day ahead).
  `merged()` keeps a name's oldest release, so a second listing can only make a model older. A hostile flag can only
  keep a model out.
- **Parsers of untrusted input.** `models_dev.parse_facts` reads the same body `fetch_bounded` already capped (32 MiB),
  type-checks every level, and catches `RecursionError`. `access.parse_facts` reads the bundle file through the
  existing path guard (`epoch_board.py:65-86`). Both store bound parameters only, under the table's `CHECK` on
  `flag`. `calendar_date` accepts only a valid ISO date.
- **Guard relaxation (`refresh.relinked`, `:469-506`).** A linked row replaces a served unlinked row only when it
  carries that same spelling key and the candidate no longer holds the key unlinked. The exchange is one for one, and
  only for a model's rows beyond its served linked count. A new row, another spelling and a lost link are judged as
  before (tests at `tests/unit/test_relinked_rows_642.py:66`, `:71`, `:76`, `:81`). The relaxation has its
  `docs/watchlist.md` row.
- **Build report.** `dropped` names are cut to 80 characters (`build.py:851`) and printed through `json.dumps` with
  ASCII escaping, so no name can start a workflow-command line.
- **Lock.** filelock 4.3.0's hashes in `requirements/dev.lock:451-453` match PyPI: the wheel `f933f39f…b979` and the
  sdist `143407310…b6f1`, both uploaded 2026-11-22, neither yanked, with no vulnerability listed. It is a dev-only
  lock (not in `serve.lock` or the image). `scripts/lock_dependencies.py --check`: `lock: 4 lock(s) current with
  pyproject.toml`.

## Gates passed
- [x] Secret scan green: `make secrets` in the seat at `e46b6a3` ended `INF scanned ~25258577 bytes (25.26 MB) in 3.1s`
  / `INF no leaks found`
- [x] `make deps` (pip-audit) green: the dispatcher's line at `e46b6a3`, `No known vulnerabilities found`
- [x] `make slopsquat` green: the dispatcher's line, `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. The
  range adds no import of a third-party package.
- [x] Conformance: `make conformance` in the seat ended `conformance PASS: 51 test(s) derived from conformance/, 0
  failing, 0 caller-liveness finding(s)`
- [x] Default-deny preserved for new external surfaces: no new route; `/health` gains one read-only count
- [x] Permission-matrix not violated: no `.github/`, `.claude/` or `.githooks/` touch, and no destructive operation
- [x] Prompt-injection hygiene: no LLM input is added; upstream text reaches only parsers, bound SQL, the bounded
  display and the JSON report
- [ ] Auth/PII checks: not applicable (no such path)
- [x] SAST: `bandit` is not installed in the venv; `ruff --select S` over every changed module: `All checks passed!`

## Acceptance criteria evidence
D-258's clauses are the criteria (`docs/decisions.md:7233`). The #642 tests and the public, standings tests: 163
passed in the seat.
- Clause 1 (age rule): `registry.py:1134-1154`, `model_age.py:100-146`. Tests: `tests/unit/test_model_age_642.py:75`,
  `:90`, `:108`, `:115`, `:128`, `:256`, `:271`, and `tests/unit/test_score_only_models_642.py:92`, `:102`. The
  empty-table gap is M2.
- Clause 1a (non-models): `registry.py:1109`, `:1137-1144`. Tests: `test_model_age_642.py:167`, `:175`, `:182`.
- Clause 2 (display bound): `registry.py:1330`. Test: `test_score_only_models_642.py:144`.
- Clause 3 (tail and affix joins): `registry.py:1182-1321`. Tests: `tests/unit/test_tail_joins_642.py:59`, `:73`,
  `:85`, and `tests/unit/test_affix_joins_642.py:72`, `:82`, `:114`. The ReDoS on this path is M1.
- Clause 4 (unpriced rows): `standings.py:42-49`, `:165`. Tests: `tests/unit/test_unpriced_rows_642.py:26`, `:33`,
  `:42`.
- Clause 5 (disclosure and `/health`): `build.py:851-853`, `adapter/main.py:501-519`, `:1440`. Tests:
  `tests/unit/test_disclosure_642.py:39`, `:67`, `:85`.
- Clause 6 (relinked rows): `refresh.py:469-506`, `:2108`. Tests: `tests/unit/test_relinked_rows_642.py:47`, `:66`,
  `:71`, `:76`, `:81`.

## Risks queued
- **R1** `src/app/workflows/refresh.py:1774-1781` (`still_registered`): the expiry baseline keeps a derived model
  registered on a recent ROW date alone. The build also requires the model's age (D-258 clause 1), so the baseline can
  hold linked a model the candidate leaves unlinked. That reads as a lost row, which is the strict direction, so
  nothing is admitted. But the two definitions can drift.
- **R2** `src/app/workflows/model_age.py:100-114`: `name_history` is carried forever and never pruned. Neither it
  nor `model_facts.raw_name` bounds a name's length, beyond the source's fetch cap. Every name a board ever showed
  stays in every artifact, the public one included. That is slow growth today; it is worth a cap with M1's bound.
- **R3** `src/app/workflows/registry.py:1312-1318` (`_join_affixes` onto a curated model): an affixed board row
  (`-fp8`, `-together`, `self-hosted`) joins a curated model with no age check and no clause 1a check. A host's or a
  quantization's score then stands as the model's own. The owner ruled on this (D-258 correction C), and the growth
  guards still judge the row as new. This is noted for the "Revisit when" clause.
- **R4** D-258 as a whole: one board alone can now mint a served model. Before, a price source had to carry the
  same id. Today that is bounded by the grammar, `_DISPLAY`, the age rule and the growth guards; the ADR's Mitigation
  accepts it. The build report's `score_only` list is the place to watch.
