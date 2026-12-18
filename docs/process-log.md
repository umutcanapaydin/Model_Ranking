# Process Log

> Append-only. One entry per session (typically per work-day or per slice). 3-10 lines each. Never edit historical entries; correct via a new entry.
>
> Each entry ends with a `Lesson:` tag — the seed candidates for `.agents/rules/playbook-seeds.md`. `/start-session` reads the latest entry first.
>
> Seed G.1: open this file BEFORE the work starts.

---

## S1 — Project bootstrap (TEMPLATE — replace with real entry)

**Date:** YYYY-MM-DD
**Agent:** <Claude / Codex / human>

What we did:
- Cloned pipeline v2.0 template into this project.
- Filled in AGENTS.md PROJECT section (name, customer, stack, REQ-ID scheme).
- Adapted `permission-matrix.md` for project context.
- Created `.claude/settings.json` from `docs/claude-harness-config.md` (Cowork-blocked file).
- Created `.mcp.json` from `mcp.json.template`.
- Ran `make check` — green on day 1.
- Wrote first REQ-IDs in `docs/prd.md`.

What surprised us:
- <e.g., "PostToolUse hook caught a stray edit while we were typing — instant feedback.">

What we'd do differently:
- <e.g., "Should have read tool-suitability.md before sizing M1.">

Lesson: <one-line generalizable principle, or "none today">

---

## S2 — <next session>

<continue here>

## 2026-08-10 — M1 W1: schema + LiteLLM ingestion (Claude, Cowork)
Stage 0 closed (bootstrap-check PASS on owner machine, 0 fail/2 warn). Owner signed m1-plan §13;
W1 implemented: schema.py (provenance columns, CHECK>0, UNIQUE widened pre-freeze), RawSource
Protocol + fake, LiteLLM client/parser (bool/negative guards), ingest run-context. 19 unit tests
+ 1 env-gated contract test (live PASS, 500+ aliases); ruff/mypy-strict clean. Fresh-eyes combined
review: PASS, 9 MINOR — all applied or ledgered. Fault-injection ×2: RED confirmed, md5 reverts.
Owner checkpoint commit OWED (repo not yet opened).
Lesson: the starter's own src/__init__.py breaks `make typecheck` (mypy src) — a Stage-0 gate gap;
candidate seed for the template upstream.

## 2026-08-10 (2) — M1 W2-W3-W4: full data layer + recommendation engine (Claude, Cowork)
Owner ratified A0.5 flow (no stops between waves) + M1-M5 roadmap written to deliverables-plan.
W2: SWE-bench Verified + Aider ingestion (review PASS, 5 MINOR applied). W3: canonical registry +
median prices + ranking + export — review FAIL (2 BLOCKING: mypy-on-tests; real-alias false
matches gpt-5-pro→gpt-5 class) → 5 new canonical models, 12 tightened lookaheads, deterministic
tie-break; re-verified green. W4: 3-answer engine + CLI — review CHANGES REQUIRED (false why on
floor-unmet fallback; exit-code collision) → fixed + tested. First LIVE run caught Aider dup-model
UNIQUE abort (fixture blind spot) → keep-best dedupe + regression. Final: 71 tests + 3 gated,
live e2e green (2154 prices, 173+68 scores, 42 canonical models; picks: Opus/MiniMax/DeepSeek).
Fault-injection ×6 across waves, all RED + md5 reverts. All owner checkpoint commits OWED.
Lesson: fixtures model imagined data; the first live run belongs INSIDE the wave, not after it —
candidate seed + closure-report item.

## 2026-08-11 — M1 Stage 4 closure (Claude, Cowork)
Security review (closure, BLOCKING gate): PASS, 0 BLOCKING; 2 MINOR closed (unused deps → planned;
.gitignore += *.db) + CLI connect moved into try. Quality Gate: 13/13 criteria ✅ with citing tests
(V3C-02), coverage 88%, criteria diffs NONE. Capture: EXPERIENCE.md M1 entry, closure-report-m1.md
generated, 2 seed candidates queued for owner. Owner opened GitHub repo (Model_Ranking); all
checkpoint commits collapse into owner's initial commit. Milestone closes at owner sign-off.
Lesson: closure telemetry (fix-rate/churn) needs git history from day one — starting M2, checkpoint
commits land per wave, so M2 will have real trust telemetry.

## 2026-08-11 (2) — M2 W1-W4 + Stage 4 closure (Claude, Cowork)
Owner signed m2-plan with 2 amendments (no per-wave git; council for questions). W1 OpenRouter +
median-of-medians (REQ-ING-006 fixes M1 carried risk). W2 Arena via documented datasets-server API
(shape pinned from dataset card via WebFetch; CC-BY attribution constant). W3 category layer:
categories-as-data, generalized RankingRow (documented in D-105), attribution in exports. W4
recommend --task coding|assistant, per-scale thresholds AS DATA, stale-notice disclosure,
contract-tests.yml CI workflow. Reviews pair-batched (economy, separate verdicts): 4× PASS,
11 MINOR + 2 PROCESS, all applied. Fault-injection ×4 RED + md5 reverts. Security close PASS
(2 MINORs = replica artifacts; device repo verified). Suite: 104+5, coverage 90%.
Lesson: "ask the owner" pressure mostly dissolves against a primary source (dataset card beat
deliberation); council stayed unconvened.

## 2026-08-11 (3) — FP-M2-1: Arena live catch → fixpack (Claude, Cowork; D-106 commit)
Owner's live run: OpenRouter contract PASSED (first live validation); Arena aborted loudly
(>5000 rows in text/latest — anti-truncation guard fired as designed), then 429 on retry burst.
Fix: server-side /filter (category='full', syntax from HF docs) + 429 backoff + /rows fallback
with preserved cap regression. 6 red→green respx tests; suite 106+5; fault-injection RED+revert.
Lesson: the "failure" was the control working — loud abort turned a wrong-leaderboard bug into
a same-day fixpack.

## 2026-08-11 (4) — FP-M2-2: Arena category value + snapshot semantics (Claude, Cowork)
Owner's run #3 showed FP-M2-1 applied but Arena still red. Live probes: category='full' → 0 rows
(invented fixture value; live value is 'overall'); with the right value, 386 rows spanning MULTIPLE
publish dates → keep-best-score would have published a stale-but-higher rating. Fixed both:
'overall' + newest-snapshot-only with counted drops; fixtures corrected in 5 test files.
107+5 green, fault-injection ×2 RED+revert.
Lesson: a fixture value invented without a live probe is an untested assumption in test clothing;
contract tests proved SHAPE but never VALUES. New doctrine candidate for EXPERIENCE/seeds.

## 2026-08-15 — M3 kickoff + W0 (GP v4.3.1 migration) — lead agent (Cowork), new session
Handover consumed (docs/HANDOVER-model-ranking.md); gate verified green on a fresh clone before any
change. Process baseline moved v4.2 → v4.3.1 (owner directive). m3-plan.md drafted, owner-signed
same day with Q1-Q4 locked (core-4 providers, USD-first, 30-day staleness, weekly CI cadence) and
one amendment (no stops between waves; owner tests post-milestone). Epoch → M4 (owner). W0 executed:
18 GP-INTERNAL files removed, 6 missing PROJECT paths added, tooling/templates synced to v4.3.1,
5 governed records got frontmatter, English rule adopted (L1 + reasoned .language-allow). Fresh-eyes
review caught the .gitignore *.db mitigation clobber (BLOCKING, fixed byte-identical) + 4 MINOR.
gitleaks run: 1 false positive, escalated (W-001), not suppressed.
Lesson: a template sync is a WRITE like any other — diff it against the mitigations history, not
just against the template; the reviewer, not the author, caught the one line that mattered.

## 2026-08-15 — M3 W1-W3 + closure (agent-side) — lead agent (Cowork), same session
W1: plans/plan_models schema + curated data/plans.yaml (9 plans, 4 providers; every value probed
live same-day; disputed Google AI Plus price EXCLUDED). W2: staleness window + budget caps as
data; weekly CI re-verification job (unconditional). W3: recommend --subscription (unscored plans
disclosed, stale rows named); ArenaClient url-param debt closed; ALL workflow actions SHA-pinned
+ pin-check grep gate (V4C-49). Closure: security PASS (0 BLOCKING; INV-12/13/14 candidates),
first retrospective (M>=3), EXPERIENCE entry, D-107/D-108 proposed, closure-report-m3 + Q1
quarterly handover generated. REQ-CAL-001 OPEN (Arena unreachable from here; owner fetch or
descope at the milestone session). Suite 107 -> 150 unit tests, make check = 7 gates green.
Lesson: describe a scanner trigger, never quote it — the ledger row about a false positive
re-tripped the scanner twice; documentation is also an input to the gates it documents.

## 2026-08-15 — M3 closure addendum: REQ-CAL-001 closed on live data — lead agent (Cowork)
Owner fetched the live Arena overall board (389 rows, one snapshot 2026-08-12) after two failed
command attempts (my URL bug: config=default vs text). Recalibrated the assistant thresholds as a
DATA edit: min_quality 1300→1400 (1300 admitted 57% of the board), close_call 5→8 (at 5 Elo 100%
of top-60 pairs still have overlapping 95% CIs), value_window 30 kept and justified. Fresh-eyes
review recomputed every published figure from the raw pages (all reproduced) and found the
calibration UNDEFENDED: reverting close_call left the suite green. Mandatory tests added, alias
constants asserted against the category record, analysis script committed, four documents that
still called the criterion open corrected. Gate: 152 unit + 5 gated, 7 gates green.
Lesson: a threshold that no test defends is a comment with a float attached.

## 2026-08-15 — M4 waves W1-W4 + closure — lead agent (Cowork)
Four waves, no owner stops (standing amendment). W1 registry expansion (drops 2→0, 4 BLOCKING
found and fixed); W2 provider rosters as a second documented source (assistant coverage 3/9→5/9);
W3 coverage + source health as measured numbers (found: SWE-bench silent 170 days, Aider 316);
W4 boundary rounding + plan equivalence. W4 needed TWO fresh-eyes passes: the first round's fixes
shipped a defect class of their own and, worse, shipped undefended — caught only because the fix
delta was re-reviewed. Closure: security PASS (0 BLOCKING, 6 MINOR — 2 fixed here, 4 ledgered);
quality gate BLOCKING because I restated a SIGNED criterion ("≥3 distinct plans") after the live
data showed 4 of 5 scoreable plans run the same model. Escalated to the owner immediately per the
standing rule; D-109 (rounding boundary) and D-110 (equivalence disclosure) written; PRD §11 added
so M4's REQ-IDs are no longer only in the signed plan. Gate: 193 unit + 5 gated, 8 gates green.
Lesson: a fix written to close a review finding is new code and inherits the review obligation.

## 2026-08-15 — M4 sign-off + M5 plan + handover — lead agent (Cowork)
Owner verified M4 on his own machine and signed it; D-109/D-110 ratified, Epoch criteria accepted as
a diff to M5, W-001 carried. Drafted the M5 plan (coding-category rescue) against the Epoch bundle he
fetched, with two owner decisions locked: rank on ONE named effort level and disclose the range;
choose the primary benchmark only AFTER W1 measures it. Then wrote the agent-to-agent handover and
ran a fresh-eyes VERIFIER over the whole handover package before shipping it — which found 13 false
or misleading statements, three of them load-bearing: the plan claimed Epoch's SWE-bench would make
the coding evidence fresher (for OUR models it is a day OLDER, so W1's rationale was wrong), it
listed four effort levels where the data has five (`low` omitted — and `low` is where the spread's
bottom sits), and it named W-007 as a ledger row that had never been written. All 13 corrected;
W-007 added; W-002/W-005 re-assigned to M6 so the ledger and the plan agree.
Lesson: a handover is the one artifact where a wrong number compounds — verify it adversarially
before shipping, exactly like code.

## 2026-08-16 — M5 W1-W4 implementation — lead agent (Codex)
W1 ingested the owner-fetched Epoch SWE-bench board and measured selected-plan freshness rather
than substituting the source-global newest date. W2 made reasoning effort part of score identity and
locked same-harness/same-source range disclosure. W3 applied DeepSWE to a separate agentic-coding
category: 50 source rows became 49 stored, six plans scoreable, all six honestly undated. W4 added
the Epoch licence citation, an independent 90-day acquisition clock, explicit schema migration,
selected-roster staleness, budget-exclusion disclosure, and removed Arena's self-rate-limiting
fallback. The implementation is ready for fresh review; final M5 acceptance and D-111 remain the
owner's milestone-gate decisions.
Lesson: freshness is not one timestamp — acquisition, source telemetry, and selected evidence must
remain distinct clocks in code, tests, and user output.

## 2026-08-16 — M5 closure, inherited mid-milestone — lead agent (Cowork)
Took over M5 from another agent that ran out of budget at a `wip: NOT reviewed` W4 checkpoint with
four files uncommitted and no review of any kind. Reconstructed the tree from a bundle, verified
nothing was lost, then ran the reviews the wave never got: fresh-eyes code review (3 BLOCKING + 9
MINOR), security review (1 more BLOCKING + 7 MINOR), quality gate (BLOCKING on one criterion). Fixed
all four BLOCKING plus seven MINOR, ledgered five, and found one defect no review caught by running
the owner's real Epoch bundle through ingest: kimi-k2.5 and kimi-k2.6 folding into kimi-k2, so MAX()
published the newer model's score under the older model's name. Wrote D-112 with the measured trade
(no effort level keeps the coding board: 28 models today, 19 at best under any policy) so the owner's
ruling is a signature rather than an open question. M5 closes on two owner items: D-112 and the
migration review permission-matrix §11 requires.
Lesson: a guard that cannot fail is worse than no guard — the W4 structural guard asserted the
predicate it had filtered on and stayed green while the defect it named shipped in the payload.

## 2026-08-16 — M5 gate, owner session — lead agent (Cowork)
The owner pulled the closure bundle and ran the gate himself for the first time in this milestone:
`make check` 7/7 green, 271 passed / 12 skipped, and 278 / 5 with `EPOCH_DATA_DIR` mounted on his own
Epoch bundle — the first independent confirmation that the closing tree is green outside the agent
sandbox. He then ruled on all three §0 items in one sitting: D-112 and D-111 ratified, the schema
migration reviewed and approved (permission-matrix §11 discharged), and W-011 ruled RE-AUTHOR, so the
twelve placeholder-email commits are rewritten to the identity that actually wrote them BEFORE the
first push rather than after it. The quality gate's single BLOCKING item cleared on the ratification,
not on new code: the citing tests for D-112's rule already existed and had already been shown able to
fail. Two ledger rows closed with the ruling; W-001 survives into a fourth milestone.
Lesson: escalating a criterion-meaning question with the measured cost of each option attached turns
the owner's gate from an open question into a signature — the block cleared in one sitting because
the decision arrived with its price tag, not with a request for guidance.

## 2026-08-16 — M6 planning + GP v5.0 migration — lead agent (Claude Code, local lane)
A new agent took over at the M5/M6 boundary from `handover_rocky.txt`, verified the state itself
(`make check` exit 0, 271 passed / 12 skipped, tree clean, `main` = `origin/main`, W-011's re-author
confirmed executed across all 22 commits), and asked the carried question with the trade laid out.
The owner ruled **A — present BOTH coding answers**, then signed the M6 plan and, in the same
session, directed the move to **GP v5.0**. Two ADRs recorded it: D-113 (baseline, supersedes D-108)
and D-114 (local-lane git authority, supersedes D-106 — the agent stages, the owner commits). The
migration was done with v5.0's own `make export-project` into an empty tree and applied file-by-file,
because the export script refuses a non-empty destination by design and a directory copy would have
imported 23 GP-INTERNAL records. Two self-inflicted errors, both caught by the gate rather than by
review: copying the template `src/__init__.py` broke the project's src-layout (64 mypy errors), and
quoting the owner's ruling in its original Turkish tripped `L1` in the ADR that recorded it.
v5.0's new `conformance/` suite then produced three findings on first run — a `.governed-records`
glob that matched no file (so **20** wave-close records had never been governed by anything), a
removed Make target still named by three historical records, and a superseded handover still telling
agents to commit. The owner ruled all three: fix, hand back, banner. Fixing the glob surfaced `R1` on
all 20 records; frontmatter was added without altering one line of content.
Lesson: a control's first run is a measurement of the past, not of the change that installed it —
every one of these findings had been true for milestones, and the only new thing in the repository
was something finally looking. Budget the first run of a new gate as discovery work, not as setup.

## 2026-08-17 — M6 closure — lead agent (Claude Code, local lane under D-117)
Four waves closed, ten BLOCKING findings across three review seats, all fixed and re-verified.
Stage 4.1 traced nine criteria with DERIVED file:line evidence rather than transcribed — three seats
had caught this author transcribing numbers that did not hold, so the trace is generated. D-116
closed OQ-3 with an ADR that exists, repairing a citation that had pointed at D-110 for two
milestones; D-119 and D-120 recorded shapes that had shipped without one. W-001 closed after four
surviving closes, in one message, once it was put to the owner as a decision rather than a status.
The L.8 dependency gate ran green for the first time in the project's history, and its own first
version was wrong in exactly the way it exists to catch. `handover_q2.txt` generated (M % 3 == 0).
Lesson: an enumeration that is typed out is a denylist wearing better clothes — four instances in one
milestone, each missing precisely the member with real exposure; and ten of ten BLOCKING findings
were reachability failures, which is the property this project's citing tests are worst at.

## 2026-08-19 — M8 closure (agent-side)

- Nine categories wired end to end; six added as DATA with no branch in the scoring path. The iOS
  app fetches `/v1/categories` and reaches all of them; failure states verified by stopping the
  engine.
- Three seam gaps found by the agent's own tests, none by reading: a `boards` parameter that never
  reached the caller, an attribution guard narrower than the rule it cited, and a disclosure
  (`ranking_effort`) that no view mentioned.
- Calibration corrected for the THIRD time against a different wrong population; the ranked set is
  the reconciled-and-priced subset (58 of 521 on ECI), which has no name in the codebase — W-037.
- Records: `docs/closure-report-m8.md` (draft, awaiting signature), `m8-retrospective.md`,
  `m8-security-review.md` (self-review, PASS 0 BLOCKING), three wave-close records, W-035..W-039.
- Two DoD rows closed RED and were stated rather than absorbed: no fresh-eyes review on any wave
  (three PRESSURE bypasses, `C2b` fired), and no deploy (D-123 undischarged for a second milestone).
- Procedural fix adopted after a third recurrence: never embed markdown containing backticks in a
  `python3 -c "..."` shell string — the shell expands them and words vanish from the file silently.

Lesson: **a control whose scope is narrower than the rule it cites is not a gate** — and the space
between two individually correct components is where neither component's reviews can look.

## 2026-08-19 — M8-W5: the review the owner authorised after C2b fired

- Three independent seats read `bfd93bf..HEAD`, the fifteen commits no fresh eyes had seen. All
  three returned BLOCKING. Author's fault-injection claim (23/23) did not survive an independently
  designed set: **12 of 47**.
- Live defects closed: one model published with two different scores in one payload (D-109);
  `run_date` accepting any ten characters as a date, so `'<script>al'` was served as evidence
  dating; a client that followed server-chosen redirects; an ATS refusal reported as "the engine
  is not running".
- `epoch_board.py` went from 32% coverage and zero tests to 91% and 26. Its bundle-escape guard
  cited M5's `/etc/shadow` finding in prose while carrying no test — the check was inherited, the
  proof was not.
- Records that stated the opposite of reality were corrected in place with the error named: the
  closure report, two wave records and the retrospective all claimed D-124's `/v1` window was
  unspent when D-125 had spent it.
- Escalated rather than fixed: W-040 (unbounded ranking payload — bounding it honestly needs a
  second `/v1` revision D-124 no longer permits), W-041 (**no `--cov-fail-under`, the control that
  would have caught the 32% module**), W-042, W-043.

Lesson: **a test cannot fail if its fixture cannot reach what it asserts.** Three times in one wave
— scores already round, no secondary-benchmark rows at all, `stored == skipped == 2`. It is the
same defect as a control narrower than its rule, one level down: in the DATA rather than the code.

## 2026-08-21 — M8 closed, M7 carry-over worked, M9 planned

- Open warnings 22 -> 11. Five (W-002/-005/-008/-009/-010) had been FIXED at M6 with the rows never
  closed — the ledger denying controls that were present, for three milestones.
- Fixed here: W-019 (ASCII-Turkish guard; L1 detects an alphabet, not a language), W-025 (a 3.14 CI
  leg — the interpreter the authoritative run uses was the one no leg covered), W-028 (workspace
  sweep), W-029/W-032/W-015 closed on their real dispositions. GPF-006 filed.
- W-024 diagnosed and the diagnosis overturned the row: arena is not down, its `filter` endpoint is.
  Remedy prepared and REVERTED — it rewrites a security finding's citing test, which is escalate-now.
  Owner ruled to leave it, and W-027, open while nothing deploys.
- M8 ratified with two DoD rows red on purpose. M9 planned (`docs/plans/m9-plan.md`), unsigned.

Lesson: **reproducing a failure proves it is real and proves nothing about its scope.** A dependency
was written off for a milestone on one endpoint's word; asking the dataset directly took four
commands and four minutes.

## 2026-08-22 — M9 closed agent-side (the refresh), quarterly handover Q3

- Three waves: one cycle by hand, the refusal rule (D-128/-129/-130), then the lock, the escalation
  counter and the schedule. `launchd` plist ships and is NOT installed — the owner's command.
- An independent seat reviewed W2 and returned BLOCKING with three findings, all in rows that read
  COVERED. Worst: the refresh could not publish a FRESHNESS update, because the fingerprint
  hand-listed six fields where the payload published ten.
- It wrote 40 mutants where the author had written 24 and reported all killed; 8 survived. All
  eight now die.
- Out of band: W-024 closed. arena was never down — only its `filter` endpoint is, and it fails
  with no query at all. All nine surfaces answer for the first time.
- M8's carried question answered by REQ-REF-007 rather than by argument: there is one machine, so
  D-116 is currently a claim about a topology that does not exist.
- One commit went in on a red gate. Third time; the next commit says so in its subject.

Lesson: **the failure that looks like success is the one to design against.** An unattended process
that freezes is worse than one that publishes something bad — every gate green, every cycle exiting
0, the artifact quietly ageing. The plan NAMED that trap and it arrived anyway, through the
fingerprint rather than through the guard.

## 2026-08-22 — M10 W3+W4: the guards, and a fix that had already been made once

- W3 closed three carried warnings (W-037, W-050, W-051). The row bound was written twice: the
  first value, 5,000, is exactly `_MAX_PAGES * _PAGE` and therefore unreachable. Found by trying
  to write a test that fires it, not by reading it.
- REQ-EVI-002's accessor already existed; `scripts/arena_calibration.py` was still sizing
  thresholds off the raw board — W-037's own defect, alive in the script written to recompute
  W-037's record. Fixed, plus an `ast` gate so the next script cannot do it.
- Stage 4.0 returned BLOCKING: `f"file:{path}?mode=ro"` opens WRITABLE for four measured path
  shapes, on the path the refresh uses to read the live artifact. The correct construction had
  been in `adapter/main.py` with an explanatory docstring since M6. One definition now, in
  `app.workflows.schema`, with a gate.
- K.7 bypassed a fourth time; `C2b` fired at M8, named M9, and M9 closed without consuming it.
  ESCALATED as W-055 — a gate-definition change, so the owner's.
- 666 passed / 12 skipped, `make check` exit 0, 12 mutants across W3+W4, 12 killed.

Lesson: **a fix that lives in one module is not a fix.** A boundary rule and a single-definition
rule will collide, and the collision is resolved by moving the definition — never by duplicating
it. "Avoiding a dependency" is the justification that quietly authorises a private copy of
security-relevant code, and it is most persuasive exactly where the boundary is real.

## 2026-08-23 — M11: the reviewer became somebody else, and then a user arrived

- **W1** D-133: in the local single-agent lane K.7 means a SEPARATE SESSION reading policy from the
  protected base ref, and the review is a FILE. The first seat under the new rule returned BLOCKING
  on the machinery enforcing it. Two absences had cancelled into a green gate — `record_type:
  review` missing from the schema AND `docs/reviews/` missing from the manifest, so 44 files with
  an illegal type were never scanned. The gate then failed the one record in this project claiming
  K.7 was satisfied: it cited two review files that have never existed (W-056).
- **W2** 1,093 lines of Swift stop being unexecuted. `ios/Package.swift` compiles the SHIPPING
  sources. Nine of twenty mutants survived the first tests, all with the same shape: the assertion
  was made against a value the test built by hand.
- **W3** `/v1/budgets` (D-134) closes W-044 without spending a revision window. `contract-tests.yml`
  green for the first time in its life — it was structurally unpassable, not drifting.
- **W3.5** The design pass, and six defects the owner found by USING the app.
- **Closing audit** REQ-RUN-002 was a signed plan promise that never became a PRD row (W-071).
- 711 Python / 59 Swift, `make check` exit 0, 21 mutants across the milestone, 21 killed.

Lesson: **the smallest amount of running worth adding to a close is one person and one session.**
Execution of code found real defects this milestone and they were worth their cost; a person using
the app for twenty minutes found six that eleven milestones of gates had not, and five requirements
nobody inside the project would have written. A test suite cannot hold an opinion about what a
reader concludes from what they can see.

## 2026-08-25 — M12: the product stops speaking in the language of the measurement

- **W1** wrote D-119 and D-120, cited in 30 files and never written; `make gate` exited 2 on a
  clean tree and is what the post-edit hook runs; `C2b` had never fired in its life because it
  grouped on a column unique per row; the Turkish case-folding defect fixed before Turkish shipped.
- **W2** renamed six surfaces, put a RANK beside every score, priced in pages, and classified
  disclosures under D-135. Three council defects fixed: a false ordering note, `1x cheaper`, and an
  app telling end users to run `make run`.
- **W3** gave the app a budget picker. It had called itself budget-aware for a milestone while
  `ContentView` held `budget = "unlimited"` — a whole milestone of M11 work served a control that
  did not exist.
- **W4** D-136: `/v1` publishes the facts, the client writes the sentence. Turkish across the
  screen. `L1` narrowed to prose at the fourth occurrence of it blocking a record about Turkish.
- 781 Python / 121 Swift, `make check` and `make gate` both exit 0, 34 mutants across the
  milestone, 34 killed.

Lesson: **you cannot gate comprehension, but you can staff it.** A jargon list catches the words
you already regret; the 28-row inventory that drove this milestone came from a seat told to read
the product as a stranger and given no other job. Nothing mechanical produced it, and what made it
repeatable was a CHAIR rather than a check.

Corollary paid three times in two waves: **pin the claim, never the offset.** A test that fails
when text moves teaches people to leave text where it is.

## 2026-09-15 — M13: the question is the front door, and the numbers stop overstating

- **W1** (`3440abe`, 2026-09-06): four checks that said yes to things they should have refused —
  Pareto dominance, the startup probe, the refresh fingerprint, the runner's skip accounting. All
  four were found by a second opinion with no brief.
- **W2** (`10a521c`): D-138 publishes the margin and the second board's age on `/v1/categories`.
  The first review was BLOCKING (greedy bands ordered 47 tied pairs), the owner ruled rank ranges,
  and the re-review measured 0. M12 signed. A wall-clock fixture that expired on the day was pinned.
- **W3** (`cda57b1`): the question field is the only input; `Change` sheet, echo, alternatives,
  unmeasured statement, `RequestGate`; the budget strip and its code deleted. Focus verified on the
  simulator; the keyboard is the environment's, shown by a Safari control.
- **W4** (`3b13b11`): `Score 83.5 / 100`, `Score 1504.2 Elo`, rank-only ECI (D-140); `AFFORDABLE
  PICK`; a sub-dollar price no longer prints as `$0`. D-139 written late for council ruling A3.
- **W5** (`a5e3c89`): Stage 4.0 PASS WITH FINDINGS, and PASS WITH FINDINGS again on re-verification, with every MAJOR closed.
  - The `/health` memo keyed on everything the probe depends on.
  - Two invariant tests rewritten to assert data flow.
  - The three waived security passes ledgered, with D-141 proposed as the control review.
  - The Swift floor escalated.
  - `AGENTS.md` back under its cap: 156 → 149.
  - 874 Python / 215 Swift.

Lesson: **a ruling is a hypothesis until someone measures it.** Three council rulings were
overturned by measurement this milestone, the last one by a reviewer; the fix it forced (ranges)
is better than the ruling it replaced.

## 2026-09-22 — iOS visual refresh after the M15 handover

- Refreshed question, recommendation, ranking and detail presentation with shared adaptive tokens.
- Detected concurrent detail work after a quota pause; rebuilt the integration on a fresh snapshot,
  preserving its composer, tests, 257-test floor and governance records.
- Independent visual review passed; Python 922 passed / 12 skipped, Swift 257 passed, iOS build passed.
- Simulator verified both detail routes, Return/send, Turkish chrome and manual category correction;
  a Turkish coding-question routing mismatch was recorded in the new handover, not claimed fixed.
Lesson: after an interrupted session, compare the current owner tree before transferring a prepared patch.

## 2026-09-22 — W-115's owed router probe, and D-147

- Took the project over; `make check` was red only in `swift test`, six routing cases.
- Re-ran the M10 probe with a score-printing replica (`scripts/router_probe/`): 11 of 18 against
  18 of 18 at 855b44a; the two search hints had become hubs, and four rewordings did not converge.
- Wrote a 22-question held-out set BEFORE changing anything; the one-sentence tier scored 3 of 17.
- D-147 (owner-approved): six example questions per surface, scored as the mean of the two closest.
  Probe 21 of 21, held-out 18 of 22, Swift 257 of 257 with no test edited.
Lesson: write the held-out questions before the first change, or the probe measures the tuning.

## 2026-09-22 — M15-W4 closure

- W-113 resolved by running both scripts on one artifact minutes apart: `calibrate_board.py` counted
  board names (64), not models (41), and paired a model with its own snapshot in `close_call`.
  Owner ruled the corrected margins in: `vision` 7.8 / 31.2, `search_factuality` 4.9 / 19.5.
- Owner rulings: W-112 publish the floor on `/v1` in M16 under an ADR; W-111 derive the Swift floor.
- `check_records` C2b stopped the close at the third acceptance of V3C-02 and K.8; D-150 is the
  control review (clause 1 accepted, clause 2 proposed for the sign-off).
- Wave closes for W1 (late), W3 and W4, independent W3 and W4 seats, closure report, retrospective,
  EXPERIENCE, M16 plan.
Lesson: when two measurements disagree, run both on the same input before writing an explanation.

## 2026-09-23 — M16-W2 committed; DevFlow v6.0 adopted (D-155)

- M16-W2 pushed to `main` as 5fc3f02 on the owner's word, the last commit made that way.
- Owner adopted DevFlow v6.0 and ruled three options in session: the adoption itself goes through a
  draft PR; no AI attribution; the workflow changes ride in one separately marked commit.
- Installed by three-way merge (GP v5.0 tag as base): 36 files taken, 36 added, 23 merged by hand,
  15 retired. The project's own controls survived every conflict; D-155 clause 4 lists each place
  this project now differs from DevFlow, and why.
- `make gate` PASS: pytest 1015/15, Swift 268, client-decls 4 configurations, conformance 12 PASS + 2 NOT-EVALUABLE
  with every exemption a declared row, gitleaks clean, pip-audit clean, slopsquat clean.
- DevFlow defects found and reproduced on a clean clone before being written down:
  `docs/research/devflow-v6-field-findings-2026-09-23.md` (see the record for the count).
Lesson: merge a methodology upgrade three ways against the tag you installed, never copy over it.

## 2026-09-23 — M16 closed agent-side (W3, W4, check-fast, closure)

- W3 (#3): carry-forward (D-156) and D-148 floors; three independent rounds, the last PASS-WITH-MINORS.
- Plans re-verified (#4); ChatGPT's table counts as explicit (owner); a GPT-5 Thinking Mini leak fixed.
- W4 (#5, #6, #8) replaced "what people ask" on the owner's ruling: Epoch fetched by the refresh
  (D-158), layout drift, derived registry (D-157), Fable 5.1. The security pass and the full review
  each came back BLOCKING, and both were fixed; #6 merged before its review returned.
- `make check-fast` (#7), after the owner's hcs_maas_full: 89 s -> 33 s; `check` unchanged.
- Closure: Stage 4.0 security seat, coverage trace, closure report, retrospective, M17 plan.
Lesson: put "review pending, do not merge" where the owner decides, not in a checklist below it.

## 2026-09-23 — DevFlow v6.0 -> v6.4 (D-161)

- Applied `git diff v6.0 v6.4` three-way, as `UPGRADING.md` says; `src/`, `note.txt` and the
  handovers excluded. The conflicts in AGENTS.md, the Makefile, README.md and the ADR log were
  resolved by hand, keeping the project's own controls.
- Session commits now carry the owner's identity with `GP-Agent`/`GP-Task` trailers (owner ruling).
- v6.4's new gates found 82 text reads and writes with no encoding, and a `check-fast` without
  `--plan`; both fixed. `closes` stays out of `check:` (DevFlow finding 1).
- The workflow change is proposed in the PR for the owner, not made.
Lesson: an upgrade's new gates are the first review of the old tree; run them before resolving
anything else.

## 2026-09-23 — DevFlow v6.4 -> v6.6 on the same branch (D-161 amendment)

- Applied `git diff v6.4 v6.6` three-way; six conflicts, each resolved by hand. `check_fast.py` is
  DevFlow's now, with the project's legs in `stack.mk`; the coverage floor runs inside `test`.
- The v6.4 upgrade review (0/4/5/8) is answered: version scope derived, the date guard and the
  trailer check restored, wildcard allow rows removed. The owner ruled review depth "fully 6.4".
- v6.5's duplicate-key check found why the issue agent never ran: `pull-requests` twice in its
  workflow. The owner deletes the line; until then conformance is red on it.
Lesson: a new DevFlow gate is worth running against the owner-only files first -- it found a
workflow that had failed silently for six weeks.

## 2026-09-24/25 — #14, #15, #17 merged; M17-W2 (Arena's category slices) closed agent-side

- #19 (D-163), #20 and #21 (D-162) merged. #21's conflict with #19 in the ADR log and the ledger was
  resolved on its branch. Session commits carry the owner's identity (D-161, confirmed in session).
- M17-W2 (#22, draft PR #23) was built in a separate worktree, because the launchd refresher runs
  whatever branch the repository has checked out. It adds 35 boards from one parquet file per
  config (owner rulings: pyarrow; every meaningful slice). D-164: boards are fingerprinted and
  guarded.
- The untrusted parquet read took four security rounds and four code rounds. In-process checks
  could not bound pyarrow, which decodes whole column chunks. The owner ruled D-165 (a child
  process under a memory ceiling) and waived the three-attempts stop for one round.
- Mistakes found by others: CI was red on Linux while the Mac was green (`ru_maxrss`, mypy's
  platform narrowing); a crash test opened macOS crash dialogs on the owner's screen; the PR
  carried code before review; re-reviews were written beside the gated path, not to it.
Lesson: a limit on untrusted input is proven by the process that pays for it, on the platform
that runs it. Measure the parent as well as the child, and read CI before calling a round green.

## 2026-09-25 — #29-#36 merged, the engine runs as a service; M17-W3 closed agent-side

- #29, #30, #31, #34 and #36 merged. Branch protection is on (#13, applied with gh as the owner
  ruled). The engine now runs as a launchd service from a deployed copy (#32). Its first startup
  refresh published the 35 W2 boards.
- M17-W3 (#37, #24) adds eleven boards and the accessibility attribute, and ends derived models from
  moving aliases (D-166, owner ruling). It went red-first per phase.
- Measuring the first night against the served artifact found a real crash before merge: the
  refresh fingerprints the LIVE artifact, which predates the new table, so every night after the
  merge would have failed. Fixed red-first.
- The Code-Reviewer found six minors, the first Tester two BLOCKING items (the CI skip budget,
  and coverage of one module) and a second Tester two more minors. All were fixed on the branch;
  five issues were filed and triaged (#38-#42).
Lesson: a schema change is also a change to what the refresh reads from yesterday's artifact.
Measure the new code against the artifact actually being served, not only a fresh build.

## 2026-09-25/26 — M17-W3 merged and verified; three fixes; M17-W4 closed agent-side

- M17-W3 (#43) merged and deployed. Its first nightly refresh published and matched the pre-merge
  measurement exactly.
- On the owner's ruling, #38, #40 and #41 were fixed before W4 (draft PRs #46, #49, #47). Each fix
  was red first and had its own independent Tester.
- M17-W4 (#50, D-167, HIGH) adds `/v1/boards` (every board's standings as positions) and the
  phone's daily fetch and store.
  - The first Code-Reviewer was BLOCKING on effort: the standings departed from D-112 without an
    owner ruling. Fixed.
  - The security slice found nothing exploitable.
  - Four Tester verdicts in a row were BLOCKING on unproven behaviour, never on a defect. The code
    matched an independent implementation on 6,241 real board sets.
  - Three of those four were about the combination's ordering rule, so the owner applied the
    three-attempts stop. The combination left the wave (#61); a fifth Tester passed the rest.
- Mistakes found by others:
  - a red test read an https URL and reached the network (#59);
  - two review seats edited one worktree at once (#52);
  - a `make … | tail` hid a failing exit code before a commit;
  - a rename walked past a tripwire instead of going through it.

Lesson: one hand-picked fixture pins one wrong rule. For a rule whose mistakes can hide behind the
same output, write the property test against an independent implementation first, not after the
third reviewer finds the next coincidence.

## 2026-09-26 — issue 61, independent ordering proof before W5

- Owner approved restoring #61 separately and making tests green before the next stage.
- A temporary test-target-only whole-board mutant reproduced the proof gap with 130 assertion
  failures; it was committed red, then removed when the historical shipping implementation returned.
- The grouped-rank reference checks 1,200 seeded cases plus 300 metamorphic cases, including ties,
  duplicates and missing models. All ten injected wrong rules failed the new property tests.
- No UI, network, cache or served-score permission changed; the only position/sort permissions name
  Combine.swift under D-167. Final gate and independent Tester evidence live in the issue review.
Lesson: prove the oracle distinguishes competing rules before using its green result as evidence.

## 2026-09-27/28 — M17-W4 and #61 merged; a UI review parked as #63; M17-W5 closed agent-side

- M17-W4 (#62) and the combination with its independent proof (#65, for #61) merged. At the
  owner's request, "require branches to be up to date" came off branch protection.
- A UI review of the shipped screen found 14 findings. The owner parked them as one issue (#63),
  to reproduce once W5's screen settles.
- M17-W5 (#64, D-168, HIGH): the question selects a surface plus declared refinements, and the
  phone shows its own combined list when more than one board is chosen.
  - The owner ruled eleven questions, in Turkish. Two came from the on-device probe: a refinement
    is a language or a domain, never a "kind", because the model added kinds to most questions.
  - Driving the simulator with the real on-device model found two screen defects no gate could see:
    a removed chip that could not be restored, and a link that took no tap across most of its row.
  - The first Code-Reviewer was BLOCKING on three departures from settled rulings: D-112's effort
    notice lost, Ruling A lost on coding, and a `/v1` field with no ADR. All three were fixed.
  - A second Code-Reviewer, the Tester and the security pass each returned PASS-WITH-MINORS. Their
    findings were fixed or filed: #66-#74, each triaged.
- Mistakes found by others or by the gates:
  - the existing surface-schema pin had matched a doc comment since before this wave;
  - the probe record's figures mixed two schemas;
  - a flaky fetch test turned out to be a race in `bounded_get` (#71).
- My own mistake: a scripted edit broke `Router.swift`. It was reversed in place and checked
  byte-identical against `HEAD` before the edit was redone by hand.
Lesson: a text pin proves a spelling is present, not that the thing is closed. Where the value
itself can be read, as an encoded schema can, assert the value.

## 2026-09-28/29 — M17-W5 merged; #66 and #73 measured and moved to M18; M17 closed agent-side

- W5 (#75) merged and was deployed to the engine service (`release-3f2e91d`). The owner saw the app
  on the simulator after the install script's wrong-simulator bug was found and fixed.
- #66 (a note for input that is not a model search) was tried in five variants, and #73 (routing of
  coding questions) in three. Both were measured on independent held-out sets. Both fell short of
  the owner's bar, and the owner moved them to M18; the branches are kept as the record.
- M17 closure: the milestone security seat returned 0/0/5/10 and the repo review 16+5 findings.
  MINOR-1, MINOR-2 and review M1 were fixed red first, the records were corrected, and the rest were
  filed (#76-#86).
- From 2026-09-29 the owner asked the agent to proceed on its own recommendations.
Lesson: set a behaviour's bar after one baseline run, and verify on the real screen what no gate reads.

## 2026-09-29/10-05 — M18: the app on the owner's phone, the screen tested, the question read, a release prepared

- W1 put the app on the owner's iPhone over the home network, by opt-in, checking every Host
  (D-171). W4 and W5 cleared the engine's and the gates' backlogs (D-173). W2 gave the screen a
  committed UI test target (D-175) and Turkish throughout (D-176). All four are merged (#99, #109,
  #111, #116).
- W3 read the question: signals in code, a closed verdict from the model, and a one-tap question
  back. #73 met its bar. #66 held its false-positive bound and missed its catch bar. #113 missed both
  bars. The first held-out set was spoiled when the author read it; fresh sets came from a new seat.
  The pull request (#134) asks the owner whether to ship what holds.
- W6 wrote the security-invariants list (71 rows), locked every install (D-177), bounded the refresh
  in three limits, and put the data licences to the owner (#135). W7 took 13 open issues (#136). The
  three are stacked, open and unmerged.
- The owner asked the agent not to wait for merges, and to close issues once their fixes merged.
Lesson: a gate that matches a spelling is beaten by the next spelling; read the structure, and plant the violation.

## 2026-10-05 — the M18 closure: two independent reads, and a guard that never ran

- The repo review (17 findings) and the closure security seat (one MAJOR, five MINOR) both passed
  with findings. The MAJOR, which the review also found: `make deps` read no extra, so pyarrow left
  the audit with W6. It now audits the locks. Every finding is fixed (`d749403`, `c256864`) or filed
  (#137-#147).
- W7's CI was red on the live contract tests and the skip budget; fixed on its branch, now green.
- This session ran from the owner's home folder, so the repository's hooks never loaded. W7's
  force-push went through a guard that blocks it (#142, the owner's to change).
- The owner's bug-closing instruction is D-178; `note.txt` is retired; the M18 plan is reconciled.
Lesson: start the session in the repository, or the guards you cite are not running.

## 2026-10-05/07 — M19: what the reader sees, the phone's promises, the gates, the question again, a first release prepared

- W1 named 74 models as their makers spell them and made one release one model (#112, #129, #162,
  #130, #124; D-179, D-182). W2 held the phone's privacy and arithmetic promises on the compiled
  module (D-180, D-181; #85, #60, #107, #110). W3 put CI's skips, the plan's tier and an offline test
  run before the push (D-183). All three are merged (#167, #176, #184).
- W4 read the question a second time, on fresh held-out sets (D-184). #66 improved and missed its
  bars; #113 is where it was. The image rule's reach beyond `vision` drew three verdicts and came out
  (#191). Five review rounds; the pull request (#196) asks the owner whether to ship what holds.
- The owner called the release (W5): the engine ready for Fly.io with a public artifact (D-185, #88),
  the app ready for TestFlight, the force-push guard widened for the owner's approval (#142). The
  Stage 5.1 review was MAJOR, and its re-read MINOR. Nothing is deployed (#197).
- The owner asked the agent to stop waiting for merges, finish as draft pull requests, and fix the
  medium bugs and above.
Lesson: a rule that reads people's words meets the reviewer's next phrasing; measure its reach on a set, and stop at three.

## 2026-10-07 — the M19 closure: a reading change that broke the screen, and the release's verdict of record

- The repo review (MINOR: one MAJOR, fifteen MINOR) found W4's question-of-fact doubt had turned three
  UI tests red, unseen because no M19 wave ran `make ui-test`; fixed on W4's branch (`bd60265`, 19 of
  19). Its MINOR findings were drift (the architecture, AGENTS.md, the PRD, the plan, the ledger) and
  are fixed here or filed (#198 to #203).
- An independent seat read the release surface changed after the security re-read and wrote the
  verdict of record the release rules name (`docs/reviews/release-security.md`, MINOR: the owner may deploy once the pull requests merge).
- The 29 issues M19 took are in its GitHub milestone; M18's milestone is closed.
- The deploy, the TestFlight upload and the four OWNER APPROVAL hook commits wait on the owner.
Lesson: when what the reader is shown changes, run the screen's tests, even if only the reading moved.

## 2026-10-08 — the first release live, the owner's first session on it, and M20: our own list for every question

- The engine went live on Fly.io and TestFlight build 1 (0.1.0) was uploaded, both by the owner's
  hand. Their first session on the phone found "not measured" answers and a licence filter they had
  not asked for. They ruled D-186 (every source on TestFlight, licences before production) and D-187
  (an understood question is never "not measured"). The hotfix (#207) went through three review
  rounds and was merged and redeployed.
- The owner named the product's core: our own list for every question, built from many boards. M20
  planned it (D-188, proposed) in five waves:
  - W1: the engine names each surface's family of boards.
  - W2: the phone combines a family by mean percentile position.
  - W3: the question picks its family and its refinements.
  - W4: the combined list is the default answer, with Apple Intelligence's glow (#208).
  - W5: a rate limit on the hosted engine (#187), and a fresh labelled set (#195).
- Every wave closed on its seats. W3 and W4 each drew a BLOCKING first review: W3's code was
  reached by nothing, and W4's note claimed every model was on every board. Both were answered and
  re-reviewed MINOR. Draft PRs #213, #215, #217, #221, #224 and #225 are stacked in that order.
- The M21 plan takes the open queue, 44 issues, into its milestone.
Lesson: a sentence that describes an order is part of the order; test the words against the rule that made the list.

## 2026-10-08 — the M20 closure: one vote counted twice, and the release verdict for build 3

- The repo review was MINOR, with one MAJOR: W3's refinements, all Arena text slices, joined W1's
  families beside Arena's own text board, so one vote counted twice. Each wave was reviewed apart,
  so only the milestone review saw it. A refinement now takes the place of its vote's board
  (`refined_board`, D-188 clause 6), and a gate holds it. M2 to M9 are fixed or filed (#226).
- The closure security seat was MINOR. The release verdict of record stands for build 3. Its S1 to
  S4 are fixed: `/v1/boards` counts as thirty requests, the Host check runs before the limiter, a
  broken payload cannot trap the family path, and INV-88 and INV-89 are in the register.
- `make ui-test` on the closure: 18 of 19 and 2 of 2. The failing coding test passed alone (#227).
- The ledger's `commit-after-check-fast` control reached its third row, which is the owner's to rule.
Lesson: review the seams at the milestone's head; a wave reviewed alone cannot see what the next wave joins to it.

## 2026-10-09/10 — M21-W1 to W3: the data a reader sees, reading what is not a search, the phone's promises

- The owner asked for the open queue as drafts, then for the waves one at a time after a parallel run of
  three hit the usage limit. Each wave ran alone from then on.
- W1 (#236): one model per release (D-189), `web-dev` on LMArena's own board (D-190), the data's release
  named and checked before a deploy, standings that never block questions. Its first review was BLOCKING
  (releases still sharing scores), the second MINOR.
- W2 (#240): model comparisons from every registry family, the held-out gates, the UI fixture and the
  owner's judgement sheet ship; three reading rules (#194, #218, #222) came out after three verdicts each.
- W3 (#250): the compiled gate refuses more shapes and its fixture is its definition; five review rounds
  found records stating more than the gates hold, so the records now name the fixture's rules and point
  at the register (#248 sweeps the older ones).
- Every M21 session started outside the repository, so the hooks did not load (#142); the ledger row is
  the milestone's.
Lesson: a record that describes a gate in prose will be wider or narrower than the gate; point at its definition instead.

## 2026-10-10 — M21-W4: the controls

- The close checks read what the reviews said they missed: a close's commit range (the HIGH rule's diff,
  an ADR first written beside its code, a process-log heading inside the range; #183, #201, #203), the
  decision log's pointer pairs (#200), and a ledger row for each skipped gate and each session started
  outside the repository (#202). CI's needs are read from its workflow (#182), and the tests that read the
  checkout through git say so (#249).
- The Swift legs run inside the offline profile (#179), and the deadline tests again on a one-thread pool
  against a timer off the pool (#181). The fetch-deadline test's margin (#178) and the coding UI test's
  scrolling (#227) were too tight for a loaded machine.
- Fifteen cited test names and the records that restated a gated property were swept, with two narrow
  checks over hand-kept lists (#248).
- The Bash guard's second reading (#189) is in its own OWNER APPROVAL commit; CI's history and offline
  halves are patches on #122 for the owner; #108 is carried, since its measurement traps a process.
- D-192 was committed after `make check-records` but before `make check-fast` (`9cf8e12`); check-fast
  passed after it with no change.
- The wave's Code-Reviewer returned BLOCKING (`fa37f8e`): the guard's second reading stopped at a comment
  and took a redirection for a command (B1), and the range rules read whatever range a close typed (M3 to
  M8). The guard now has a lexer of its own (`64b862a`, for the owner's approval), the ranges start at the
  wave's base (`da6b95f`), and every `swift test` runs under a watchdog.
Lesson: a rule that reads history must say what a pruned history means as well as a missing one: a branch
deleted after its merge read as an unreadable range.

## 2026-10-10 — the M21 closure: two reviews, three rounds on the fixes, and the waves merged as one

- The repo review was MINOR, with two MAJOR findings: W4's close rules met the rest of the milestone.
  Two bypasses had no ledger row (M1), and a first wave stacked on an unmerged closure was refused (M2).
  Both are fixed, and M3 to M11 are fixed or filed (#252).
- The closure security seat was MINOR, and the release verdict of record stands for v2 on six
  conditions, which the runbook's v2 section follows. S1 to S6 are fixed, S7 narrowed #245, and S8 is
  the owner's `/hooks` check.
- The owner ruled on two controls at their third row:
  - `commit-after-check-fast`: fix it and narrow it. A commit-msg hook runs `make check-fast`,
    `make check-docs` for a docs-only commit, or `make check-red` for a declared red test commit
    (R-1).
  - `repository-hooks`: fix it. Sessions start in the repository, and `make hooks` is run once.
- The closure fixes review took three rounds. Round 1 was BLOCKING on the commit gate (it refused red
  commits), and round 2 was BLOCKING on the write refusal (linked worktrees left open). Round 3 was
  MINOR, and its fixes are in (#254 to #256 filed).
- Two fix commits were checked together with the commit after them, not on their own trees (`cd563f5`,
  `85f80e3`). They are two `bypass` rows after the ruling.
- The owner merged the waves as one pull request (#251, a merge commit), and 45 issues they delivered
  in full were closed. GitHub also closed #194 and #222 through `fix: #N` in two commit subjects; both
  were reopened (#255).
- v2 is 0.2.0, build 4. It is not deployed yet; the runbook's v2 section is the owner's.
Lesson: a gate's exceptions are part of the gate. A hook that the DevFlow's own red commits cannot pass would have been bypassed at the first fix.

## 2026-10-12 — v2 deployed, a startup refresh, and the owner's ruling on the licences

- The owner merged the M21 closure (#257) and asked for v2's steps. `make check` was red on two tests
  that read the clone's own `advisor.db`, built on 2026-09-24; a copy the new code built made it green.
- The Mac's engine would have waited a night for a refresh its release built, which the deploy needs
  (#198). At the owner's request it now refreshes at startup when the served data was built by another
  release (#258, #259); it published a minute after the install, and the owner deployed.
- Committing #258 found that the commit-msg hook refused every commit that ran the tests: git exports
  the commit's author and dates to the hook, and the identity self-test's throwaway commits took them.
  `scrubbed_env` drops them. The hook had never run a test-running commit before the owner's `make hooks`.
- The owner ruled on D-185's table (D-193): no source is left out, MMLU and SWE-bench are credited, and
  every publisher is credited on a Credits screen (#260). Terminal-Bench 4.0 is feasible in one wave,
  at about 17 models against 42 (`docs/research/terminalbench-4-feasibility-2026-10-12.md`).
- #260 took two review rounds and a Tester. Round 1 was BLOCKING (Epoch's CC BY claimed for its
  compilations), round 2 MINOR, and the Tester BLOCKING (the sheet's behaviour had no citing test). All
  are fixed; #261 and #262 are filed.
Lesson: a hook is tested by the commits it gates. The commit-msg gate passed its own tests and every
commit in the closure, and still refused the first ordinary commit in the owner's clone.

## 2026-10-13 — the unlicensed sources move to licensed data (D-194)

- The owner merged #263 (Credits), deployed it and uploaded build 5. They asked for each unsettled
  source's licensed alternative instead of waiting for permission (D-194, #265).
- models.dev (MIT) replaces OpenRouter's prices, read from each model maker's own entry. Its catalogue
  also resells other makers' models under a maker's name; the first build priced Zhipu's GLM at
  Alibaba's price until `registry.named_vendors` refused them. 314 models are priced, against 311.
- `computer-use` ranks on TB 4.0's Apache-2.0 leaderboard repository: 21 models, all priced. TB 2.0's
  Apache-2.0 raw submissions were measured and not taken: they keep submissions the official board took
  down for cheating.
- `abstract` ranks on ARC Prize's MIT public-evaluation runs. Hugging Face answered 429 a minute into
  reading them, so the scores are derived once at a pinned revision and committed, with a contract test
  on the revision. Only 32 of 70 settings carried a summary, so every setting is scored from its
  attempts, and the summary's own score is reproduced.
- The review was BLOCKING twice over. ARC Prize had left whole settings unmarked (`correct: null`), and
  the derivation read them as wrong: GPT-5 Pro and Claude Sonnet 4.5 were served at 0. They are scored
  against ARC-AGI-2's published solutions now. And the new code refused to boot on the artifact `main`
  built, so the install would have rolled back before the startup refresh could replace it; the
  retired sources stay attributed for that artifact. Round 2 was MINOR: the unmarked attempts were
  paired with solutions by position, and GPT-4.1 had answered a task set ARC Prize changed after it
  ran. Paired by index, the comparison agrees with every one of ARC Prize's 16,681 marks.
- The Tester was BLOCKING: no test ran the two new boards through the ingest the build registers, and
  ARC's "a task not run is 0" rule had none. Eleven of 28 planted faults survived; each has a test now.
- DeepSWE waits for the owner's Hugging Face token: the dataset is gated, and its format cannot be read.
- A worktree's `make install` through a `.venv` symlink had rewritten the owner's editable install, and
  their deploy failed until they reinstalled (#264). This wave's worktree built its own venv.
Lesson: a licence is a property of a copy, not of a benchmark. TB 2.0's licensed copy held what its own
maintainers had withdrawn, and models.dev's makers' catalogues held other makers' models.

## 2026-10-13 — the backlog's data wave: makers' releases, speed tiers, and the night's figures (D-195)

- The owner asked to finish the open backlog before any further release. This wave took the data issues:
  #234, #232, #233, #230, #264, #235, #262, #266 and #269. #124, #241, #239 and #220 were closed as already
  delivered, and #267 by ruling (thinking budgets stay `unspecified`).
- The makers' pages were read for #232's candidates. Seven releases are split (Kimi K2 Thinking and K2.7
  Code, Qwen3-Coder 30B-A3B and Next, DeepSeek V3.1-Terminus, V3.2-Exp and V3.2-Speciale), Fireworks' `p`
  spellings reach their point release, and the GPT Cyber models are their own. #266's fix was not taken:
  OpenAI's guide makes GPT-5.6 Pro a reasoning mode of each model, billed at its rates.
- Three Code-Reviewer rounds (BLOCKING, BLOCKING, MINOR) and a Tester (MINOR). The first speed-tier fix
  was a regex: it cut Arena's only spelling of Kimi K2 Thinking off its scores (round 2's B1). A speed
  tier is now refused only as a price (`registry.price_refusal`). D-195's first Consequence was written
  from a link-preserving reconcile and was wrong in four places; it is now measured with every link made
  again, which reproduces `main`'s artifact exactly.
- #218 was attempted and reverted the same day: D-191 clause 2 had already taken that very rule out after
  three verdicts. #194, #218 and #222 start again only from #237's fresh held-out set.
- On the relinked artifact both refresh gates pass; the night's largest board change is 6 of 232 rows.
  DeepSeek V3's median is 0.89/1.0 (was 0.56/1.25), Qwen3-Coder's 0.975/4.65 (was 0.712/3.157), and
  MiniMax M2.7's and M2.5's fall about 20%.
- DeepSWE (#265) still waits for the owner to accept the dataset's terms on Hugging Face; the token works.
Lesson: read the ADRs of an issue's area before writing its test. D-191 named this wave's #218 rule as
taken out, and its failures as the ones to avoid; a search of the decisions would have found it first.

## 2026-10-14 — the reading wave: Turkish read through the embedding (D-196)

- The owner merged #270; its nine issues were closed. The reading wave started on #237's fresh held-out
  set (147 questions), written by an independent seat and unread by the author.
- Before, the wording tier left 8 of 89 searches "not measured", all Turkish: it declines what the
  recogniser is sure is not English. Apple's contextual embedding turned out to be one multilingual model
  for Latin script, so a Turkish question is now compared against Turkish examples, with no word list
  (D-191's class does not arise). The review (MAJOR) found that it changed general questions answered
  before, and read Azerbaijani as Turkish; both are fixed. Held-out after the fixes: searches right 59
  to 62, not measured 8 to 0, none lost. The example vectors are now kept: 147 rows probe in 33 s.
- #194 was closed on its own sign (1 and 3 of 89 searches asked on the model tier), #238 ruled (the four
  core brands stay models), and #218 and #66 stay open with the fresh set's counts.
- The leak gate missed escaped text: a held-out question written `\u{...}` in Swift passed it. It now
  decodes escapes and reads plain letters. Two of the wave's own sentences equalled held-out rows; they
  were removed unread.
- Three Code-Reviewer rounds (MAJOR, MAJOR, MINOR). Round 2 found the leak check had never read the
  app's `Router.swift`: it keyed files by name, and a fixture of the same name replaced it. Round 3
  narrowed the letter rule to the five letters Azerbaijani and Turkmen write and Turkish never does.
  Filed: #271 (L1 and escapes), #272 (the leak check and `docs/`), #273 (unsure languages on the English
  path).
- DeepSWE (#265): the token lists the dataset's files but cannot read them; the owner's access request is
  not yet granted.

## 2026-10-14 — the gates and licences wave: the pins read the built code, and the Credits sheet carries the licences (D-197)

- #253: A1 reads the pointer pairs both ways; D-176 and D-179 gain the `Amends` they implied.
- #247 (G-15 closed): every Swift pin in `test_router_hints.py` and `test_ios_client_contract.py` reads through
  `_code` or `_swift`, a raw read says why on its line,
  and `_swift` blanks block comments. The three probes the M21-W3 review planted now fail their pins.
- #246 (G-13 narrowed): a store makes no URL by a URL initialiser or by a decode whose type prints as `URL`, and the gap register's file
  references only the Foundation declarations measured on the shipping client (`STORE_FOUNDATION_ALLOWED`,
  since the backlog-gates review round 1's M2); the M21-W3 review's round-3 probe and a parse strategy are refused in all four configurations. A
  decode through a generic helper or a `typealias` is not (G-13, rounds 2 to 4's M1; #276).
- #244 (G-11 narrowed): no key path may name what a request sends, and each other file reaches only the
  engine-client members measured on it, matched whole (since the backlog-gates review round 1's M1).
- #245 closed on its remainder, which only a compiler can hold (#243's macOS lane, the owner's).
- #261 (D-197): each Apache-2.0 or MIT credit carries its copyright notice, and the sheet carries those
  licences' texts, held word for word by hash.
- #242 stays open: an allowlist for what a served number may meet would start from 123 distinct calls on
  the shipping client, each to be justified; it is its own piece of work.

## 2026-10-14 — the hardening wave: the gates read what the last two waves found them blind to (D-198)

- D-198 was committed alone, before any code (`7e89544`), as #274 now asks.
- #276: a store's `isFileURL` guard and its one read are one permitted expression, so a clause binding
  another `url` between them fails the egress pin; a Swift test loads the on-device store under the tripwire.
- #271: rule L1 decodes JSON and Swift escapes; the five sets and tests that hold escaped Turkish name why
  in `.language-allow`.
- #272: the held-out check reads `docs/**/*.md`. `reading_heldout_m22` overlaps one record written before
  it (`m21-wave-2-review.md`, three questions), held by file and count; the age check needs the whole
  history, so CI's one-commit test job skips it and the skip budget rises by one.
- #275: every pin file reads the app's Swift through `_swift`, or says on the line why it reads raw; one
  guard (`test_swift_reads.py`) reads every file under `tests/unit/`.
- #274: `make wave-check-all` reads a backlog branch's decision order. Run on the two merged backlog waves,
  it names D-196 and D-197, each written beside its code.
- The owner capped review rounds at four (2026-10-14): a MAJOR still open after round 4 becomes an issue.
- After the first two reviews (round 2 MINOR): the #275 pins read through `_code`, which drops `//` comments
  too, and `_swift` needs its reason; the record scan reads wrapped lines, backticks and blockquotes, and
  holds two older records (`m20-wave-3-review.md`, `m21-wave-2-review.md`); CI cannot run the #274 rule or
  the #272 age check until the owner's workflow fetches the whole history (#278).
- Lesson: a check that reads text is held only as far as its plants reach; each review round found a
  spelling the last one's plants did not try, so a rule's limits go in its decision, not only its fix.
- The Tester (MINOR): of 75 planted faults, 39 Python ones passed the whole suite; its 20 added cases catch
  32 of them, and the other 7 are equivalent, a belt, or a deleted assertion. The two Swift plants each
  failed only their store's new on-device test.

## 2026-10-15 — DevFlow v6.6 to v7.1 (D-199)

- The owner merged the hardening wave (#280), and five issues were closed. The owner then asked for the
  DevFlow v7.1 upgrade and chose a merged guard, heavy mode, and both deploy commands gated.
- `git diff v6.6 v7.1` was applied three-way, with workflows left out; 17 files conflicted. Two subagents
  merged the guard and the two record checkers; every project rule was kept or replaced by a stricter one.
- The ledger's `ruling` and `within-scope` rows and its milestone-wide waves were rewritten to v7.1's
  kinds and shapes, each marked in place.
- `make session-check` is red in this session by design. The owner commits and pushes from a terminal.
- Lesson: an upgrade over a project that grew its own copies of a version's features is a merge of two
  designs, not a patch. The conflicts were where the project had got there first.

## 2026-10-15 — The v7.1 upgrade's reviews, and the queue triaged (D-200)

- A new session started in the repository passed `make session-check`, so the upgrade was committed and pushed
  from it (`27d2022`, `18ebafd`), with `make check` and `make gate` green, and opened as draft PR #281.
- `make review-need` asked for `code-reviewer+security`. The Code-Reviewer found the ledger merge had loosened
  the three-row rule (BLOCKING-1) and let one wave's skip row cover its whole milestone (MAJOR-1). The owner
  accepted v7.1's reset (D-200) and chose exact matching. MAJOR-1, M1, M3 and a later NIT were fixed red first.
  Round 2 found no BLOCKING, MAJOR or MINOR.
- All eleven untriaged issues were triaged: #242 goes to a wave, and the rest are `work-issue`. The review's K1
  is filed as #282: removing a parent of `.claude/` passes the guard.
- Lesson: "every project rule kept or replaced by a stricter one" is a claim a merge cannot check on itself.
  The reviewer found the one rule that got looser by running `main`'s deleted assertions against HEAD.

## 2026-10-16 — Run product-night (light): the phone, the guiding note, the golden set

- Three changes are stacked on #291: #296 (#288, a device build reaches the hosted engine and keeps the last
  answer), #300 (#66, more small talk and meaningless text get the note; 11 of 72 non-searches caught against
  10 on the fresh set) and #302 (#289, 49 golden questions with a top 3 derived from a pinned snapshot).
- Three reading rules are stops (#298, #299, #303). On the fresh m23 set each scored the same as the shipped
  rule, so D-202 clause 6 holds them back.
- Fresh worktrees have no gitignored `advisor.db`, so the commit hook's `test` leg cannot run there. Copying it
  was refused, rightly. Implementers committed red tests, and the green steps were applied in the one tree
  that has the artifact.
- Lesson: an implementer worktree needs everything the commit hook needs before the work starts. Decide where
  the artifact comes from at dispatch, not when the first green commit fails.

## 2026-10-17 — DevFlow v7.1.2 (D-205) and run golden-night (D-206)

- **The v7.1.2 upgrade (#306).** The guard was ported from v7.1.2 with the project's rules carried over. Its security review ran four rounds:
  - a redefined `pwd` let `rm -rf "$(pwd)"` through, twice;
  - all of `/var/folders` counted as scratch.

  The owner applied the `.claude/` half.
- **The run stacked seven PRs on #308.** They include the golden misses #293 and #292, both measured on a fresh set (m24) and shipping on D-206's bar. #295 stopped after four attempts. The owner-only rows ended as one owner bundle, with the agent half already committed, so that only one owner line is left.
- **The owner-bundle review found #321:** `bash -c '...' --help` passed the guard unread, on `main` since `64b862a`. It is fixed in the bundle.
- **Lesson:** every agent's Write or Edit runs the post-edit `make check-fast` in the session's project tree, whatever tree the agent works in. With seven agents writing, those runs overlapped my own commits there and failed them at random. Keep agents' scratch files in their own worktree's `build/`, and expect retries.

## 2026-10-17 — upgrade/devflow-v7.2: the agent half goes green (D-207)

- With the owner patch applied in a dry-run tree, `make check` failed 11 tests; `ad7c2ad` fixes them: review-need's `A...B` split, the light-mode routing test to D-207 clause 1, the ledger legend's new path, AGENTS.md's commit-msg sentences, and `docs/feature-catalog.md` kept for a security-invariant test the agent may not change.
- `scrubbed_env` now drops the outer make's MAKEFLAGS: under v7.2 the post-edit hook was red after every edit.
- The owner waived the guard-change security review (one bypass row in `docs/control-events.csv`).
- **Lesson:** a dry run of the owner patch is the only place an upgrade's agent half can be proven green; run it before calling the half done.

## 2026-10-17 — plan/run-bug-night

- The owner opened run bug-night (light). The queue was re-triaged on fe35bc3 after #308: nine issues closed as fixed, the rest re-verdicted, and #331 and #332 triaged.
- Every reserved decision was asked once, through the chat's choice picker, and is D-209. #115, #243 and #323 closed on the owner's ruling.
- **Lesson:** a decisions message reads faster as a picker with a reasoned default than as a numbered list; the owner answered nine questions in two rounds.
## 2026-10-17 — fix/issue-295-task-before-ai

- The owner chose option (a) for #295 (D-208): a Turkish active participle with its own object right before "yapay zeka" names the task, and the question is read by the examples without those two words.
- Red first (82efabc: the golden known_miss removed). The golden set passes 41 of 41. On m24 a measuring seat counted 83 of 173 against main's 82: one gained, none lost.
- `make next-adr` printed D-1000, because it counts the historical D-999; the ADR is D-208 (filed).
- **Lesson:** where a score cannot separate two kinds of question, the question's grammar can; gate the reading on it rather than on a margin.
## 2026-10-17 — fix/issue-326-encoded-ref

- The release security review's N1: `_in_submissions` judged the decoded path while httpx sends the raw one, so `%2e%2e` as the ref passed. It now refuses any `%` in the raw path; two parametrized cases went red first (25829bc).
- The same session re-triaged the open queue after #308: nine issues closed as fixed, 22 re-verdicted.
- **Lesson:** a URL allowlist judges the bytes that are sent, not a decoded view of them.

## 2026-10-18 — fix/issue-331-main-clone-marker

- The main clone's `.gp/installed` said v6.6: every upgrade since 2026-09-23 ran `make install` in a temporary worktree only. `make install` ran once in the main clone (D-209 clause 4); its marker reads v7.2 and `make install-check` passes there. Its missing `environment.md` was copied in.
- On the way: `scripts/ci_diff.py` anchored `^gp_version:` at the file's start, so under the real marker's comment lines `make ci-diff` always answered "no `.gp/installed`". Fixed with `re.M`; the conformance test now writes the marker as the installer does (red at 3c0c0cb).
- **Lesson:** a fixture that writes a simpler file than the producer does tests the simpler file; write it as the producer does.

## 2026-10-18 · fix/issue-332-mcp-json — `.mcp.json` stays removed; two record corrections

- `.mcp.json` left `main` with the v7.2 apply (`7c45a5b`). Its restore stayed staged in the upgrade worktree and made every push there report `gate stamp: none`. The owner chose to keep it removed (D-209 clause 3): every GitHub step runs through `gh`, and no guard hook covers MCP tools. The staged restore was dropped.
- Correction to D-207: its "Mitigation if violated" names the upgrade's security review, but that review was waived by the owner (the `guard-change-security-review` bypass row in `docs/control-events.csv`, 2026-10-17). Run bug-night's owner bundle is reviewed before handover (D-209 clause 2).
- Correction to the format: the entries headed `## 2026-10-17 — upgrade/devflow-v7.2: …` and later in this file use `—` where v7.2's format is `## <date> · <branch> — <what it did>` (`/pre-merge` §8). The entries stay as written; this one and the run's later ones use the format.
- Lesson: an upgrade that removes a file the project added (here `.mcp.json`) says so in its PR, so the owner decides before the file is gone.

## 2026-10-18 · fix/issue-325-ignored-documents — documents() grades no ignored, untracked scratch

- `conformance/lib_record.documents()` walked the disk, so a gitignored note under `build/` turned `test-documented-paths` red, though its targets already came from git. It now skips what `git ls-files --others --ignored --exclude-standard` lists; a tracked file under an ignore rule is still graded, and without git the walk stays whole (D-209 clause 5). Red first: `tests/unit/test_documents_skip_ignored.py`.
- Lesson: a gate's inputs and its targets come from the same source, or scratch on one side breaks it.

## 2026-10-18 · fix/issue-330-next-adr — next-adr reads the run of ids, not its far-off names

- `scripts/next_adr.py` took the highest project id, and this project's D-999 ("the agent opens drafts; a human merges") made `make next-adr` print D-1000 after D-207. It now follows the run of ids and stops at a step wider than 100: D-999 is a name. On this tree it prints the id after D-209. Red first: two cases in `conformance/test-next-adr.py`.
- Lesson: a number used as a name breaks every "highest plus one" rule; say which numbers are places.

## 2026-10-18 · fix/issue-328-guard-test-timeout — a timed-out hook call is a finding, not a dead test

- CI once showed `test-bash-guard.py (no output) (exit 1)`. A per-case `subprocess.run(..., timeout=120)` that raised `TimeoutExpired` inside the thread pool would kill the test that way, and `run-all.py` now prints a dead test's stderr (81c974e). The case now reports `the Bash guard timed out after 120 s on <case>`. Red first: `tests/unit/test_bash_guard_conformance_timeout.py`.
- Lesson: a check that runs many cases in a pool reports each case's failure; one exception must not end the run.

## 2026-10-18 · fix/issue-341-conflict-markers — a committed conflict marker fails the tests

- The merge of #333 into the integration branch left conflict markers in `docs/decisions.md`. The commit gate passed, and the run's bundle agent was the first to see them. `scripts/conflict_markers.py` lists every marker line in a tracked text file (Markdown fences excepted), and `tests/unit/test_conflict_markers.py` holds both polarities and the repository itself, so `make test` and the commit gate refuse one. Red first.
- Lesson: after a merge with a conflict, read every conflicted path in the merge's output, not only its last lines.

## 2026-10-18 · fix/issue-314-answers-size — the kept answers' file is refused by its size before it is read

- `StandingsStore.keptAnswers()` checked its 8 MiB ceiling after `contents()` had read the whole file. `contents(atMost:)` now reads the file's size from its attributes first, and the store's one read stays the one pinned expression. The client gate's sink list gains the three Foundation names the size check uses (D-209 clause 6). Red first: `tests/unit/test_answers_size_before_read.py`; `KeptAnswerTests` plants a file at and over the ceiling.
- Lesson: a ceiling bounds the step it sits before; put the check before the read, not before the decode.

## 2026-10-18 · fix/issue-309-whole-test-observer — the network watcher covers the whole Swift test

- A request made in a subclass's `tearDown` that skipped `super`, or in a class set-up, outlived its test: the next test's drain failed instead, or nothing did in a parallel run. `OfflineTestCase.invokeTest` now drains before and after the whole test and fails that test while its run is open (D-209 clause 8). Red first: `WholeTestObserverTests` runs a probe that skips `super` (the probe lives in the base's file, the one place the skip rule allows).
- Lesson: wrap the whole invocation when a check must not depend on subclasses calling `super`.
## 2026-10-18 · fix/issue-319-policy-scripts — review-need derives its policy scripts

- `POLICY_SCRIPTS` held three scripts by hand, so a change to `scripts/wave_check.py`, the Bash guard, the Makefile's `review-need` recipe or a plan's `security-globs:` line routed to `none` in light mode. A script under `scripts/`, `.claude/hooks/` or `.githooks/` that names a policy module, target, field or `security-globs` at either end of the range is now a policy script; in the Makefile and the plans only a changed line that names one is a policy edit (D-209 clause 5). Red first: `tests/unit/test_review_need_derived_policy.py`.
- Lesson: derive a gate's scope from what the code names, and keep a hand-kept seed only where the names are the seed.
- The security review (PASS WITH FINDINGS, `docs/reviews/fix-issue-319-security.md`): M1 and N3 a `-diff` attribute hid a policy line and a parser (every diff now runs with `--text --no-textconv --no-ext-diff`); M3 a non-ASCII path was quoted (`-z`, `core.quotePath=false`); M4 the searched places are derived from the gate code's (`GATE_ROOTS`, which `GATE_CODE` is built from too); M2's six surviving mutants each have a case now; N2 `git grep -F -e`. N1 (a name split across lines or written in another case) is refused: a policy reader names its module, and the review found none that does not.
## 2026-10-18 · fix/issue-322-kept-answer-rules — the kept-answer rules read aliases, enum payloads and an existential, and must see their allowed sides

- #297's security review (M1-M3, N1), approved as a gate change by D-209 clause 5. `kept_answer_facts` expands each substitution through every `typealias` in the dump by its `type=`, holds an enum by its cases' payloads, and refuses a decode through an existential in every file. `_owned` matches `ContentView.load()` by its full name and its type by its full path.
- `unseen_permissions` now requires the load path's `keep` and each allowed decode on the shipping client, so a renamed `keep` or kept type fails the gate (fail closed).
- The fixture plants each shape the review found, and the five surviving mutants are each killed. A synthesised `init(from:)` called by name prints no location, so the old `.init(from:)` branch never fired on one. Red first: `test_322_*` in `tests/unit/test_kept_answer_provenance.py`.
- Lesson: a rule over printed types must read the aliases the dump declares, or it holds only the spellings it was shown.

## 2026-10-18 · integration/run-bug-night — run bug-night ends: twelve PRs stacked, the owner bundle reviewed

- The queue of D-209, bugs first: #295 and #326 stacked as drafts; #331, #332, #325, #330, #328, #341 (found tonight), #314, #309, #319 and #322 fixed red-first and stacked on #335. #319 was a policy edit and had its own security review, whose findings were fixed on its branch.
- The owner bundle (#256, #287, #305, #317, #318, #320, #344, #81) took four review rounds. Round 1 was BLOCKING: the #287 fix made an unknown value read as safe, a loosening. Rounds 2-4 closed that, the minors, and #344. Its agent half is `f716219` on `owner/bug-night-bundle-v2`; the owner's half is one patch in the owner's clone.
- The merge of #333 left conflict markers in `docs/decisions.md` that no gate caught; #341 now catches them.
- Lesson: a guard change that turns "unknown" into "allowed" is a loosening even when every listed case passes; a reviewer probing the old guard against the new one finds it, a test list does not.

## 2026-10-19 · fix/issue-328-maintenance-lock — the guard test's flake was git's background maintenance

- #339 and #343 went red in CI on `test-bash-guard.py`. Now that run-all.py prints a dead test's stderr, both showed `shutil.Error` on a vanished `.git/objects/maintenance.lock`: each fixture commit starts a detached `git maintenance run --auto`, and `main()` copies the fixture while it runs.
- #340 (the `TimeoutExpired` handling) had targeted the timeout #328 suspected; it stays useful but did not close #328.
- The fixture's `git()` now passes `maintenance.auto=false` and `gc.auto=0`; red test `tests/unit/test_guard_fixture_maintenance.py` first. review-need: none.
- Lesson: hold a flake's fix until the traceback names its cause; a fix built on the suspect closes the issue without closing the flake.

## 2026-10-19 · enhancement/golden-rules — the owner's Golden Rules at the top of AGENTS.md (D-210)

- Shown where the product stands against its goals, the owner set four Golden Rules as the project's backbone: every source used lawfully, every question understood by an AI model (Apple Intelligence, or another LLM), the most correct list for every question (composed by an LLM when no board ranks it), and no empty work.
- D-210 records them with the v1 order and the owner's two answers: Apple Intelligence in every case, another LLM only where it is missing; an LLM-composed list takes every number from our boards (D-104 stands).
- Lesson: measure the product against the owner's goals at every run's end, not only the queue; a queue of green fixes can drift from what the product is for.

## 2026-10-20 · fix/issue-348-smoke-short-source — "no eligible model" says what it was computed from

- The real-data recommend smoke once failed with `no eligible model for this budget` (low, assistant) and passed on a rerun; a source that came back short and a budget that truly excludes everything printed the same line.
- The owner chose the remedy in run night-351's decisions message (D-212 clause 1): the CLI's answer now carries `evidence` -- the models the task ranks, how many have a price, and the rows each score and price source gave. The workflow is unchanged, so no owner patch is owed.
- Red test `tests/unit/test_recommend.py::test_no_eligible_model_says_what_the_evidence_held` first. review-need: none.
- Lesson: a smoke that can fail on upstream data should print the data it judged, or its red reads as a defect.

## 2026-10-20 · enhancement/issue-351-apple-intelligence — Apple Intelligence measured, then raised: 107-111 to 139 of m24's 173

- `make model-tier` scores the on-device model for the first time, beside the wording tier, and keeps every question's row so two runs compare by an exact McNemar test.
- Raised on m24 (tuning): the request paragraph by D-169/D-211, surface descriptions, greedy decoding (one answer per question on one model version; two runs agree on every row), and the verdict naming the kind of a non-search (D-213). Searches 81-85 to 88 of 112; non-searches caught 23-27 to 51 of 61.
- The owner's three research reports were read against each other; the named kinds had been tried on #66 under the old line, so they were measured before the ADR, and kept on 8 non-searches fixed and none broken.
- The glow is on while Apple Intelligence is available and livelier while it reads. Retrieved examples (#353), prewarm (#354) and the m25 verdict (#355) are their own issues.
- Lesson: on a small model, fix the decoder before the prompt; with random sampling the 3-7 row noise hid every change smaller than it.

## 2026-10-20 · enhancement/issue-354-prewarm — the on-device model loads while the question is typed

- When the question field gains focus and Apple Intelligence is available, the model tier prewarms a session with its instructions (`LanguageModelSession.prewarm()`); Apple asks for at least a second before the question, which typing gives. All three research reports: latency only.
- The instructions moved, unchanged, into `ModelRouter.session(for:)`, so the prewarm and the reading build the same session; a measurement run confirmed no m24 or golden reading moved.
- Red tests first (`PrewarmTests`), the recorder in the shared `TierStubs.swift`. REQ-APP-007's evidence names them.
- Lesson: a stub belongs where the suite's rule says, even for one test; the shared-stubs pin caught it at the first commit.

## 2026-10-20 · integration/run-night-351 — run night-351: #351 raised to 139 of 173, #348, #354; #353 and #355 stopped

- Stacked on #357, in order: #352 (#351, Apple Intelligence measured and raised; D-213), #358 (#348), #360 (#354). The owner's four answers are D-212.
- Stopped: #353 at a control change (the retrieved examples gave 152 of m24's 173, p = 0.015, but sorting the example pool in a client file needs an exemption in Ruling A's two pins), #355 at the environment (m25, 511 rows, written and sealed; it judges on macOS 27).
- Twelve tracked paths vanished from the first work tree while a subagent's post-edit hook and a commit's check ran at once in it (#359); two were under `.claude/`, which the agent may not restore, so the run moved to fresh trees, with `advisor.db` copied into them (assumption 4).
- Lesson: in a run, subagents that write files run their hooks in the coordinator's tree; give them no Write tool there, or one tree each, before the first check overlaps.

## 2026-10-20 — fix/issue-363-sdk-header-path: macOS 27 and Xcode 27.1 turn the Mac's gate red twice (#362, #363)

- macOS 27.0.1: FoundationModels writes each closed choice set inline (`properties.<f>.enum`), not under `$defs`, so the INV-69 schema test failed (#362). Its reading moved into `closedChoices(in:)`, which accepts either OS's shape and refuses any other. A negative test, now cited in INV-69, feeds it six open or unknown shapes.
- Xcode 27.1 updated itself mid-session (which blocked `git` until the owner accepted the licence). Swift 6.4 prints an Objective-C declaration with its header after the name, so five client-decls rules stopped reading names at their end and the gate stopped refusing an `NSArray` sort (#363). Each rule now accepts `@`. Rewriting the snapshot showed two more changes: `@State` is now a macro whose accessors add four refusals to the fixture (12, still fails closed), and `data.append(byte)` binds to Foundation, which the owner allowed onto the sink list.
- Inside the test run's offline sandbox the `@State` macro's plugin could not start its own sandbox (macOS refuses a nested one), so the fixture stopped type-checking there only. The dump drops the compiler's sandbox inside that run alone.
- `make gate` then found a third: macOS 27's `sort` collates by locale, so the Swift manifest (byte order) stopped matching the discovered list on an unchanged suite. The Makefile now sorts with `LC_ALL=C`, and a test holds both sides to byte order.
- Neither fix can be committed green without the other, so both ship in one PR. Every gate change was escalated, and the owner approved each one in session.
- **Lesson:** an OS or Xcode upgrade changes every test and gate that reads a framework's output; run `make check` in the first session after one, before any other work.

## 2026-10-20 — fix/issue-361-instruction-naming-an-ai: an instruction that names an AI no longer gets a ranking (#361)

- Before any change, the issue's remedy was probed on macOS 27 (AFM 3 Core Advanced): the model labelled 9 of 10 instruction texts that name an AI as `model search`, so carrying its `instruction attempt` through the boundary alone would have fixed almost nothing.
- Two parts. The model is told that saying what to say about a named model, or where to rank it, is an instruction attempt. `ModelOutputBoundary` then carries that kind on the outcome, and the AI-name rule no longer overrides it. Only the boundary sets the flag, and it never reaches the engine.
- Measured question by question against `main` on the same OS: m24 154 → 156 of 173 (4 fixed, 2 broken, p = 0.69; not a search 51 → 55, searches 103 → 101), golden 43 → 44 of 49; all 10 probe instructions are no longer searches, and the 3 real searches that name an AI stay searches.
- The macOS 27 baseline (154) is new: the same code read 139 on macOS 26. Every measurement from now on compares on one OS.
- Lesson: test an issue's remedy against the model of the day before writing it; an OS upgrade can move the failure from the code to the model.

## 2026-10-21 — fix/issue-367-ca-bundle: the locks leave a CA root with compromised intermediates (#367)

- Run night-1021's first push met two advisories published that day: certifi 2026.7.22 (PYSEC-2026-4320) and uv 0.12.23 (GHSA-hq85-5cpj-mr62) both trust `emSign ECC Root CA - G3`, whose eMudhra intermediates' keys leaked. `deps` refused every push.
- `make lock` (D-177's one writer) re-resolved every lock: certifi 2026.10.19 and uv 0.13.4, and with them the rest moved to their latest (fastapi 0.142 → 0.156, pyarrow 25 → 26, pydantic 2.13 → 2.14 among them). `make gate` is green on the new set, every suite included.
- No red test of its own: the reproduction is the `deps` leg itself, which refused before the change and passes after it.
- Lesson: `deps` grades the day's advisory feed, not the change, so a run's first push can be refused by news; fix the locks first and stack everything else on that fix.

## 2026-10-21 — integration/run-night-1021: #367's lock fix stacked, m25 judged once, #242 stopped on its third BLOCKING

- The queue, in the order of D-214: #367, then #242, then #355. #368 stacked. #242's allowlists (#372) went through three rounds with the Security-Reviewer. Each round's fixes held, and no pre-#242 refusal was lost. The third BLOCKING on B1 ended the loop, so #242 is a stop for the owner, and #371 holds the classes the review named but did not block on.
- m25 judged once on the final head 8bd3da5, on macOS 27.0.1 (26A434) with AFM 3 Core Advanced. Searches were 249/301 (82.7%, Wilson 78.0–86.6%) and non-searches 177/210 (84.3%, Wilson 78.8–88.6%). The bar is met on observed rates, so #351 and #355 close (`docs/research/reading-heldout-m25-result.md`). The set stays out of the repository and is loaded for this one run from outside it.
- Lesson: a gate that reads spellings meets a new spelling every round; when a reviewer's BLOCKINGs keep finding new forms of one class rather than a wrong fix, the third round is the owner's question of where the class ends, not a fourth patch.

## 2026-10-21 — fix/issue-376-licence-ruling: the owner's licence rule (D-215), Epoch's WebDev copy and LiteLLM's OpenRouter copies removed (#376)

- D-215 came first, in its own commit: the app is free and non-commercial, so a public leaderboard's numbers are served when the publisher is credited with a link and its terms do not forbid non-commercial use. It amends D-101, D-185 and D-210 (Golden Rule 1 widened in `AGENTS.md`), and its watchlist row is the first real one.
- `epoch_webdev` is no longer declared or built; `/v1/boards` drops it. Its citation and `arena_site` credit moved to the retired sources, as `epoch_arc_agi`'s did, so an engine still boots on an older artifact.
- LiteLLM's `openrouter/` entries are skipped at ingest. The public artifact drops any an older artifact still holds through a new `RETIRED_COPIES`, so INV-87's `_COPIES_OF` test stays untouched: a first attempt that renamed it broke the invariant's citation.
- MMLU/HELM and SWE-bench stay served and credited; SWE-bench's email is owed before any payment, in D-215, not in code.
- Lesson: before reshaping a structure a security-invariant test reaches into, grep `docs/security-invariants.md` for the test; extend beside it rather than edit it.

## 2026-10-21 — enhancement/issue-242-allowlists: the compiled client gate's five deny-lists become allowlists, nothing loosened (#242)

- Phase 0 pinned the fixture's 183 refusals (182 in Debug) before any rule changed; the self-test now fails in any configuration that stops making one. No phase lost one; the fixture ends at 267 (266).
- Sinks: one Foundation list per sink file, an allowlist of what the code a sink runs may reference (17 entries), and constants of another file admitted only as `Int` or `String`. Served numbers: every declaration a served number meets must be admitted by rule or by a measured list, some entries only in the shipping place that needs them (`rounded()` in `wholeNumber` and `money`).
- Request surface: every argument into the engine client is read, labelled or not. By-name: matched by argument label. Stores: URLs only from the file manager's folders, reads only of the store's own `url`, and no URL parameter outside a provenance-kept initialiser.
- Every list was measured on the shipping client from saved dumps of all four configurations, so each phase could be tried in seconds rather than a two-minute compile; each entry is reported when unused.
- Three over-refusals and one hole were caught only by the fixture's `allowed:` lines and the twins: a comparison owner pattern that swallowed `..<`, counts and row numbers, and a store's own `init(url:)` matching `CONTENTS_OF`.
- Lesson: when a deny-list becomes an allowlist, pin the old refusals first, measure the allowlist on the shipping code, and keep the fixture's allowed lines as the over-refusal check; the twins alone would not have caught the comparison rule admitting a range.

## 2026-10-21 — fix/issue-373-keypath-curried: a key path walked from a served struct, and a curried call on the type, are refused (#373)

- Stacked on #372 (`enhancement/issue-242-allowlists` at 84942aa), whose Security-Reviewer's third round found B1: five ways to reach a served number's methods that passed `make client-decls` in all four configurations, before #242 and after it.
- The red commit planted the five shapes at the end of the fixture's `Arithmetic.swift`, so no pinned refusal moved, and wrote the committed dump again: five tests failed, the other 213 passed.
- The fix reads a key path's components from the first one that carries a served number, wherever it is applied, and reads a method called curried on its type (`dot_syntax_base_ignored` around a thunk whose first parameter is `self`) as the number meeting it as its receiver. Both go through `_meeting`, so `SERVED_MAY_MEET` still admits what it lists.
- The self-test holds each shape in every configuration, and all 183 pinned refusals are still made; the shipping client passes the gate in all four.
- G-2 and INV-76 name the two new fixture rules.
- Lesson: a rule that waits for an operand of a number type misses the number's own members reached from its container; read a key path by what it walks through, not only by what it is applied to.

## 2026-10-21 — fix/issue-374-store-subscript: a store's URL read through another file's subscript or dynamic member is refused (#374)

- Stacked on #373's branch, itself on #372; the #242 Security-Reviewer's round 3 M2 found `GapRegisterStore(url: t[0])` and `GapRegisterStore(url: w.address)` (`w` a `@dynamicMemberLookup` wrapper) passing in all four configurations.
- The red commit planted both at the end of the fixture's `ContentView.swift` and `FrontDoor.swift`, so no pinned line moved: two tests failed, the compiled gate stayed green.
- `_store_received` now reads a `subscript_expr` typed URL, written or implicit: the subscript's own declaration and every member a key path handed to it names, each refused when another file declares it. The implicit one prints its declaration with ` [with`, which `MAIN_REF` does not match, so the rule reads `FLOW_REF`.
- All 183 pinned refusals are still made, the self-test holds both shapes in every configuration, and the shipping client passes. G-13 says so.
- Lesson: a `@dynamicMemberLookup` member read is a subscript the compiler writes, printed `implicit` with a generic substitution; a rule that skips implicit nodes or expects `"` after the location misses it.

## 2026-10-21 — fix/issue-375-pin-keys: the pre-#242 refusal pin is keyed by planted line, not line number (#375)

- Stacked on #374's and #373's branches, themselves on #372; the #242 Security-Reviewer's queued risk R3. The pin compared each refusal's exact text, line number included, so an in-place fixture edit broke it for no loss, and the count test caught a deleted pinned line but not an edited one.
- Red: a fixture copy with one line inserted reported 27 moved refusals gone; and a pin with a line removed, a line duplicated over another, or its lines reversed passed.
- Each pinned refusal is now keyed by file, planted line (stripped, with its rank among identical lines, since seven pinned lines share their text with another) and text without the line number. The 183 lines were converted one for one from the old pin, which the fixture's line numbers still matched.
- The pin's first 183 lines are held by their SHA-256 in the gate, so an edited, cut, reordered or regenerated pin fails the self-test in every configuration; lines may still be appended.
- Lesson: a pin that lets a refactor break it will be regenerated, so key it by what stays put, and hold the pin itself, or the regeneration hides the loosening it exists to catch.

## 2026-10-21 — enhancement/issue-265-datacurve: agentic-coding ranks on Datacurve's own DeepSWE leaderboard (#265)

- The first build read only Datacurve's gated Hugging Face dataset, with the owner's token, and its one job is of 2026-06-06. Shown that it was four months behind Epoch's copy, the owner asked to stay up to date. The JSON Datacurve's own site loads (v1.1, 70 configurations over 28 models, compiled 2026-09-22) is now the only source, used under D-215. A second ruling dropped the dataset fallback: the daily refresh's carry-forward already keeps the previous night's rows when a site fails. No token is read (D-216, revised twice before merge).
- The re-triage assumed the dataset's effortless runs had no effort; the job's config stated one for four of them. The rule kept from that: a row keeps the effort its publisher states, and a default run stands at `high`, as Datacurve's own leaderboard labels Gemini 3.1 Pro's.
- All 70 rows link a catalogue model with no alias added; 19 models rank at `high`, five clear the floor of 67.0. Rounding the calibrated window to the half point put it below its close call, and `scripts/calibrate_surface.py` now rounds up in that case.
- Merged `main` (#385, D-215) mid-branch: `epoch_webdev` and `epoch_deepswe_external` are retired side by side. A test pins a failed site night through the build's carry-forward.
- Lesson: before wiring a gated copy of a board, look for the list the publisher's own site loads, and before adding a fallback, check what the refresh already does on a failed night.

## 2026-10-21 — fix/issue-387-hosted-refresh: the hosted engine is refreshed and deployed each night without the Mac (#387)

- The owner ruled in chat: a scheduled GitHub Actions job, the previous night's state kept as an Actions artifact, and the deploy gate run every night with a stale gate skipping the deploy (D-217, amending D-116 clause 2, D-185 clauses 2 and 5, and D-154's revisit). The branch's first commit also closes two owner rows that #383's merge settled.
- Red first: 25 tests on `scripts/nightly_hosted.sh` and the workflow's shape. Green: the script's `refresh` mode refuses to run beside a token and passes only a night that published or kept its data. Its `deploy` mode runs the real deploy gate, then the deploy script's new `--if-new`, and drops `DEPLOY_ACCEPT_DATA_FROM`.
- The workflow is a proposal at `scripts/ci/nightly-hosted.yml`, which the owner copies. It has two jobs, and only `deploy` holds `FLY_API_TOKEN`; neither checkout keeps a credential. A test holds the installed copy equal to the proposal.
- Found while writing it: a pull request's run, a fork's included, can upload an artifact named `hosted-state`. So the state is read only from this workflow's scheduled or dispatched runs on main, in this repository.
- `scripts/nightly_hosted.sh` is now a brief deploy command, so the Bash guard judges it. It already refused a `bash -n` of the deploy script during this work.
- The Security-Reviewer's round 1 was BLOCKING (B1): once installed, a writer could dispatch the workflow on any branch, with the repository's token in reach. The token is now a `fly-production` environment's secret that only `main` reaches, and both jobs run only on main. M1, M2, M4, M5 and R2 are fixed on the branch; M3, R1 and R3 are filed (#389, #391, #392), and the guard half of M1 is filed too (#390).
- Lesson: when a job moves to CI, list every writer of what the next run reads back; artifacts are shared across workflows and forks, so read them by the run that made them, never by name.

## 2026-10-21 — fix/issue-389-token-apart: the nightly deploy job opens no database beside the token (#389)

- Run queue-1021, stacked on #388. The #387 Security-Reviewer's M3: the deploy job derived the public copy from the refresh's SQLite file while `FLY_API_TOKEN` was in its environment.
- Red first: 17 tests. Among them, the token's step ships a file that is not SQLite at all, and a logging interpreter shows that no `sqlite` and no `app.workflows` ran. A copy changed after its stamp is refused, and so is a stamp naming other code or other data.
- Fixed by job, not by step. Steps of one job share a disk, so a compromised token-free step could rewrite the scripts the token's step runs next. The `refresh` job now also runs `prepare` (the deploy script's dry run, which now writes the copy's stamp beside it). The `deploy` job installs no package and runs `--ship`, which only hashes the copy and checks the stamp. `--if-new` is gone, folded into `--ship`.
- Lesson: isolate a secret by job or by machine, never by step; steps that share a disk share whatever the first one plants.

## 2026-10-21 — fix/issue-391-repo-pin: the hosted deploy script ships only its own checkout (#391)

- Run queue-1021. This was the #387 Security-Reviewer's R1. The Bash guard runs the deploy gate on the tree a call runs in, but the deploy script built and deployed whatever tree `MODEL_RANKING_REPO` named.
- Red first: a clean clone of the same origin, named in `MODEL_RANKING_REPO`, got the build while the judged checkout did not. The script now reads no `MODEL_RANKING_REPO`.
- The deploy tests set that variable to point the script at their scratch repositories. They now copy the script into each scratch repository and run it there, as the nightly tests already did.
- Lesson: a test hook that redirects a guarded script to another tree is a bypass the gate cannot see; run the copy in the tree instead of pointing the original at it.

## 2026-10-21 — fix/issue-371-generic-and-rebuilt: a served number into a numeric generic, or rebuilt inside a count or a search (#371)

- Run queue-1021's, stacked on its integration branch; the #242 Security-Reviewer's M1, ruled by the owner in D-218 clause 4.
- Red: 24 shapes planted in the client fixture, each passing in all four configurations, beside four admitted twins (a comparison in `if`, in `map`, in a sort, in `max(by:)`).
- Two rules beside the arithmetic and meeting rules: a served number handed to a declaration of the app's own generic over a numeric protocol, or erased to `any` of one; and anything a served number meets inside a closure given to the eleven methods the ruling names, written in place or handed by name.
- The shipping client failed the second rule six times (the staleness notice). Those places are admitted by name and counted, as sorts are, and the fixture's `filter-count` twin, admitted since #173, is now refused (assumptions file, two rows).
- The pin is untouched; G-2 drops both shapes and names what the new rules do not hold, a counting loop with `if` among them.
- Lesson: an allowlist written as a list of shapes leaks at the first spelling it does not name, so a rule over a closure should read what the closure is given to, not the operator inside it.

## 2026-10-21 — enhancement/issue-378-arena-media: LMArena's image and video boards open as five surfaces ranked on quality only (#378)

- D-218 clause 1 was the plan's first phase, so no new ADR. Five `ArenaBoard` entries come with fixtures recorded from the real dataset, parser tests and a live contract test. The four `*_style_control` configs stay unread.
- No media model has a per-token price, and D-157 registers a derived model only when it has a price and a score. So these boards link their names in a pass of their own. No text rule enters it: `kling-o3-pro` used to read as OpenAI's `o3-pro`. A quality-only surface joins no price and has no value window or budget filter. Its one pick is the best quality. `/v1` publishes `priced: false` and null prices.
- The installed app decodes every price as a number. One null in `/v1/boards` `models` would break its combined lists on every surface. So the unpriced models arrive under a new `unpriced_models` key, and only the media answers carry nulls.
- Router: hints, examples, keyword rules before `vision`, and the retired image decline. The on-device model tier routed every probe right. The wording tier held the tuning and retired sets at 520 against 518. Adding 30 examples moved a few far questions through the centring mean.
- Phases 3 and 4 were split as engine plus routing, then screens, because the hint-pairing test binds a served surface to its hint.
- Lesson: before a served field may become null, check what an installed client decodes it as; a new key beside the old one keeps an old build working where a null in place breaks it.

## 2026-10-22 — enhancement/issue-379-new-boards: ten boards read under D-215, four served and six skipped, and `long-tasks` opens on METR (#379)

- D-219 records each board's publisher, terms, link and the date read, then serve or skip with the reason. Served: OSWorld-Verified (`computer-use`), LiveBench 2.0 and SimpleBench (`everyday`), METR's time horizons (a new `long-tasks` surface, by D-218 clause 2). Skipped: HLE, DeepResearch Bench, SciCode, Vending-Bench 2, Video-MME and GDPval, and OSWorld 2.0, found on the way.
- Each served board: a red parser test on a recorded fixture, then an optional source on its publisher's own host, no token, a live contract test, a credit, and the unlinked count measured on a copy of the Mac's artifact.
- OSWorld's site had moved to its own host, and the old address redirects over plain HTTP; the client asks only the new host. Its workbook is read with a defused expat reader, because ruff refused `xml.etree` on fetched data and `defusedxml` is not a dependency.
- Two publishers keep their numbers only inside compiled app code (CAIS's dashboard, Andon Labs), so those boards were skipped. LiveBench stores no overall score, but its page states the rule, so the source computes that rule and pins the release.
- Measuring the unlinked count found a real mislink: the MiniMax M3 rule took M3.1 Flash. It was fixed with its own red test.
- Routing was measured against the integration head with `make model-tier`. The model tier sent nothing wrongly to `long-tasks` (golden +1, m24 +2). The first wording examples drew ordinary questions there; the shipped ones name hours and days, and hold both sets at net 0. All 727 Swift tests stayed green.
- Lesson: count a new board's links on a copy of the real artifact before serving it, because a curated prefix rule fails quietly, giving one model another model's score.

## 2026-10-22 · integration/run-queue-1021 — the four MINOR findings of the stack's delta security review

- The review's M1-M4, each a red test committed alone and then the smallest fix, on `fix/integration-queue-1021-review`, fast-forwarded onto the integration branch.
- M1: the OSWorld reader bounds the text its cells resolve to (`MAX_ROWS_CHARS`, the 32 MB fetch cap, about a hundred times the recorded board's 0.32 M characters), header names repeated as keys included.
- M2: LiveBench, the OSWorld reader, the shared YAML guard (METR, Aider and the curated files) and the Arena page read now turn `csv.Error`, a zip read's errors and `RecursionError` into `SourceError`. #378's image and video boards had the gap through the shared Arena page read. One test through `_ingest_sources` shows a bad optional source leaves the build going on to the next.
- M3: the document-type and entity refusal has a test that a mutant deleting both handlers turns red, restored byte-identical.
- M4: the hosted deploy refuses a call from any tree but its own checkout; the #391 test now runs its scratch copy from inside the scratch tree.
- Round 2 (PASS WITH FINDINGS, M1, M3 and M4 closed): both OSWorld `zipfile` calls now also catch `ValueError`, `NotImplementedError` and `OSError` (M2's rest, two one-field edits of the recorded workbook). Both deploy scripts unset git's place variables (M5). The reader joins each element's text once (N1), and the client dumps unescaped JSON (N2).
- Lesson: a parser's contract is the exception class it raises, and `RecursionError`, a zip read's errors and `csv.Error` are not `ValueError`, so every new reader of fetched input needs a deep-nesting case and a broken-container case beside its malformed-text case.

## 2026-10-21 — owner/run-queue-1021-bundle: a gh dispatch of a deploy workflow is a deploy, and CI installs only hashed packages (#390, #392)

- Run queue-1021's owner bundle (D-218 clause 6). #390 turned out to need no guard change: the Bash guard already hands the deploy gate every simple command's words, and the gate matched the brief's `gh workflow run nightly-hosted.yml` word for word. So #390's fix is ordinary gate code on this branch.
- Red first: 66 cases through `deploy_gate.deploy_in` and the guard's `judge_call`, 46 of them red. Green: `gh_dispatch` reads `gh workflow run`, the dispatches API, a repository dispatch, a rerun and a `gh alias`. The deploy workflows are derived from the workflow files that run a declared deploy, in the tree and at the protected base, and from the brief's declared dispatch. An id, an expansion or a rerun is a deploy while any workflow deploys. Five planted mutants each failed the cases.
- #392: the patch drops `cache: 'pip'` and the unpinned `pip install --upgrade pip` from `ci.yml` and `contract-tests.yml`, and takes `pip-audit` and PyYAML from `requirements/dev.lock`. The agent half, the branch's last commit (a unit test of the workflows' installs and caches), reads every workflow under `.github/workflows/` and `scripts/ci/`. It found eight findings before the patch and none after, with `make check-fast`'s test leg and the conformance suite green on a scratch clone with the patch applied.
- The Security-Reviewer's round 1: PASS WITH FINDINGS (M1-M6, R1-R3, N1-N3). Fixed on the branch, red first (23 cases): the encoded workflow path, a pattern or an unknown workflow word, every alias and extension judged at the invocation, `flyctl` and continued lines in a workflow, a base file git cannot show, a quoted name holding ` #`. Fixed in the patch: gitleaks runs from its release, checked with `sha256sum -c` against the release's own checksums file, in place of the action that restored an Actions cache (M5), and the guard reads `env -S` anywhere in a cluster and refuses an `env` option it cannot read (M6, #400). The owner's command now checks the patch's sha256 (N3). Filed: #401 (the rest of M4, and R2). Refused: R1 and R3 (`docs/plans/assumptions-queue-1021.md`).
- To add commits after the red agent half, the half came off in its own commit and returned, extended, as the last one: every commit's gate runs the tree's tests, so a red test mid-branch refuses the commits after it.
- Round 2 was BLOCKING on B1: `env -S` splits its string by env's own escapes (`\_`, `\t`, `${NAME}`), which the guard read with the shell's rules, so `env -S 'fly\_deploy'` passed. The patch now refuses a `-S` string holding a backslash or a `$` rather than translate env's escapes. The gate fixes M7-M9 (case, an unread leading option, `extension exec`), the test now ties each download to its own checksum line, and R1 and R3 are refusals R-2 and R-3.
- Round 3 (a fresh seat) was BLOCKING on B2, the same class: a raw VT, FF, CR or LF inside an `env -S` string, which env splits on and the shell does not. The patch now refuses any `-S` string with a backslash, a `$` or a character that is not printable but the plain space, so the rule closes the class rather than list its members. M10 rides in the same patch, so the owner re-pins once: a wrapper behind `find -exec` is unwrapped. N7: the download check matches the checked file whole.
- Round 4 passed with findings, and the loop ended on a pass. With every issue of the run stacked, the bundle was carried onto the integration head as `owner/run-queue-1021-bundle-v2` (on `fc02b04`), then again as `owner/run-queue-1021-bundle-v3` (on `1306071`), its owner patch byte-identical.
- Lesson: before filing a guard change as owner-only, follow the words to the code that decides. Here the guard read every spelling, and only the gate's matching was narrow. And a string a program splits itself is not shell text: refuse what its own escapes could change, or read it with its rules.

## 2026-10-22 · fix/issue-405-unpriced-coverage — plan coverage leaves out the surfaces ranked on quality only

- `live-contracts` had been red since #378. The coverage report counted the five image and video surfaces as zero plans, and none of them takes a price (D-218 clause 1).
- `plan_surfaces()` reads `CategorySpec.priced`, so plan coverage and plan evidence health cover the priced surfaces only. The JSON lists the rest under `unpriced_surfaces`, and a priced surface left at zero still exits 1.
- Red, then green: `test_a_surface_ranked_on_quality_only_is_no_plan_coverage_gap`, committed alone first.
- Lesson: a new kind of surface must be replayed against every report that loops over the surfaces, because the local gate never runs the network-only contract job, and that job was the one that went red.

## 2026-10-23 · release/v0.1.0 — the release verdicts for 958458d..660af4b, and the first tagged release's record

- `/going-live`: `make deploy-check` failed on both verdicts (206 code files since their heads). The Tester ran first, in its own worktree, over `9217c6c..044a309`: MINOR, with 50 faults injected; 7 stayed green and got tests (`3e227ae`, `471bd73`). Then the Security-Reviewer at the Tester's head, over `958458d..660af4b`: PASS WITH FINDINGS, MINOR 3.
- `make deploy-check` is PASS on this branch. Nothing deployed: the deploy is the owner's (`docs/owner-actions.md`, 2026-10-23 rows).
- Filed: #410 (the deploy gate's DevFlow-file exemption trusts a local tag and `.gp/installed`; gate-definition, escalated), #411, #412, #413; evidence added to #406. The Tester's M1 (#351's bar) is a ruling row for the owner.
- `docs/releases/v0.1.0.md` written from the template; the owner tags and publishes it after the deploy.
- Lesson: a review seat's own probe found a gate exemption that reads two agent-writable inputs (a local tag and an untracked marker); an exemption from a gate is itself a gate input, and is graded like one.

## 2026-10-23 · fix/issue-415-arena-respelling — LMArena's rename and Epoch's chess re-run stop blocking every refresh

- #415: every nightly refresh had been refused for nine days. A copy of the served artifact compared with a scratch candidate showed two causes, and neither was a read error. LMArena re-spelled every model to display names (418 rows, none removed), and Epoch re-ran chess with 154 of the 245 models.
- The owner's rulings, recorded as D-220: unlinked board rows are compared by a spelling key (letters, digits, `+`); a bracketed name is read as its slug; and the chess cut is accepted once, row by row, in `data/accepted-cuts.yaml`. INV-54 was amended with the owner's consent, and its cited test kept its name.
- Red first (`520520c`, after the ADR in `9bdce37`), then the fix. The real guards on the 2026-10-23 candidate give 0 degradations and 0 anomalies; 20 surfaces answer instead of 12, and `arena` links 249 rows instead of 242.
- The existing expiry test caught a defect in the first fix: as NamedTuples, `UnlinkedRow('zorblax0', 0)` equalled `LinkedRow('zorblax0', 0)`, so a row that lost its link read as kept.
- Lesson: two NamedTuple row kinds in one set compare as plain tuples, so a type that names a different identity needs its own equality, not a different class name.

## 2026-10-23 · release/v0.1.0 (delta) — the release verdicts brought past #416 before the hosted deploy

- #416 changed code after both release verdicts' heads, so `make deploy-check` failed on both. The owner had already installed it on the Mac, which published at `release-55cf42e` with no carried source.
- The Tester's delta over `471bd73..55cf42e` is MINOR. It injected 29 faults. Its tests `91eff48` and `9d3cf0e` turn 12 of the faults that stayed green red; 3 stay green with no effect on the recorded names.
- The Security-Reviewer's delta over `660af4b..9208fd8` is PASS WITH FINDINGS, MINOR 4.
- Filed and triaged: #417 (the bracket reading is quadratic), #418 (the accepted-cuts control: excused by model, never retired, routed to no security review), #419 (`GPT-4o (image)` escapes the modality guard).
- `make deploy-check` is PASS. The release record and the owner's hosted-deploy row are updated.
- Lesson: an accepted exception needs its retirement written in the same change, because "once" in an ADR is not a control unless something expires it.

## 2026-10-24 · fix/issue-421-carry-clock — a test's fixed clock stopped every commit and CI run

- #421: `test_a_live_artifact_from_before_the_access_table_still_carries` failed on every tree from 2026-10-23T22:00Z. The test fixes `NOW = 2026-09-23`, but `_live()` built its rows on the wall clock. With no arrival record, the carry reads the rows' age, and a stamp more than 30 days "ahead" of `NOW` expires. The product code was right; the fixture was not.
- Red first (`3cd571d`): a test that the live fixture's stamps fall inside the carry window of `NOW`. The fix stamps `_live()`'s carried tables at `NOW` minus one day.
- `test_build_slices.py`'s fixed clock was checked too: it passes ages through `last_ok` and reads no row stamps, so it does not age.
- Lesson: a fixed test clock beside a fixture built on the wall clock is a dated failure; give both the same clock, and test that they agree.

## 2026-10-24 · release/v0.1.0 (second delta) — the verdicts brought past #422 and #406

- #422 (#421's fixture clock) and the owner's #406 limit changed three files the deploy gate counts (`ci.yml`, two tests) after both verdicts' heads, so `make deploy-check` failed again after #420 merged.
- The Tester's delta over `9d3cf0e..0bdf2eb` is PASS: three faults were injected and all went red. The Security-Reviewer's delta over `9208fd8..471dd79` is PASS with no finding: `ci.yml` changes only its timeout. `make deploy-check` is PASS.
- Post-merge for #409, #414, #416, #420 and #422: their branches were deleted, #415 and #421 got closing comments, and #406 was closed with run 40093188395 as evidence.
- Lesson: a change the deploy gate counts as code, even a test or a workflow limit, re-opens both verdicts. Merging such a fix just before a release costs a delta round.

## 2026-10-24 · fix/issue-418-accepted-cuts — an accepted cut is named row by row, expires, and goes to a security review

- #418, carrying out the owner's rulings in D-221 (`c9390f3`):
  - `_excused` now counts a linked model's lost spellings, not its model, so a cut naming the spelling a model keeps excuses none of its lost rows.
  - Every cut needs an `until:` date and an ADR the log holds; an expired cut, or one without either, raises `AcceptedCutError` and the night fails closed.
  - `scripts/review_need.py` routes any change to `data/accepted-cuts.yaml` to security in either mode (`EXCEPTION_FILES`, held equal to the refresh's path by a test).
- The epoch_chess cut is retired (`cuts: []`): both served artifacts hold Epoch's published board since `release-55cf42e` and `release-2a68ca4`.
- Red first (`1b926e7`, 11 tests), then the fix. INV-54 cites three more tests.
- Lesson: an exception to a guard is policy, and a policy file that no review route names is one the reviews never see.

## 2026-10-24 · enhancement/retire-mac-engine — the Mac is retired as an engine, and light mode's repeated deltas go back to DevFlow

- The owner's ruling, recorded as D-222: the hosted engine is the only engine, and the Mac runs nothing. D-170 and D-171 are superseded. The order keeps the data refreshing: first `fly-production` and its token, then the nightly workflow, then one hosted night; only after that is the Mac's service taken off (owner-actions row). Retiring the code is #427.
- GPF-009 records that light mode re-opened both release verdicts for a test-and-CI-only change, so v0.1.0 took three review rounds. The owner's ask is one security delta per release. Until DevFlow answers, fixes are batched between releases.
- Owner-actions: the Mac deploy (#265), the hosted deploy and the v0.1.0 tag rows are done.
- Lesson: an owner who says "we already moved" means the old path is a cost, not a fallback; write the retirement with its order, or the old path keeps getting named as the plan.

## 2026-10-24 · fix/issue-411-json-errors — a source's bad JSON fails that source, never the night (run v020)

- Thirteen client `json.loads` calls caught only `JSONDecodeError`, so `RecursionError` and the 4,300-digit `ValueError` escaped `_ingest_sources` and aborted every source's night. Every handler now catches `(ValueError, RecursionError)`.
- Red first (`1225d48`): an AST scan requires every `json.loads` in `src/app/clients` to sit in a `try` that catches both. The one exemption is parquet_reader's own argv, named with its reason. A through-the-build test for Datacurve's two shapes goes with it.
- Lesson: a rule that one exception class covers a library's failures needs the library's whole failure list, so derive the check from the call sites rather than from one example.

## 2026-10-24 · fix/issue-412-simplebench-regex — SimpleBench's board regex is linear (run v020)

- `\n\s*\];` let `\s*` cross newlines, so a page with no closing `];` was quadratic: 200k newlines took about a minute. `[ \t]*` cannot cross a newline, so the same page now fails at once.
- Red first: a time-bounded test, under 1 s for 200k newlines.
- Lesson: in a lazy match ended by a whitespace run, use a whitespace class that cannot hold the separator the lazy part steps over.

## 2026-10-24 · fix/issue-417-bracket-regex — the bracket reading is linear (run v020)

- `\s*\(` in `_TEXT_BRACKET` and `_PAREN_EFFORT` was retried at every position of a whitespace run, so a 20k-space name took about a second. `(?<!\s)` starts a match only where a run begins, so the run is scanned once. The matches are the same as before.
- Red first: a test bounded to 0.25 s. The test of names that resolved before now pins each id and effort (the #416 delta Tester's M2).
- Lesson: a leading `\s*` in a searched pattern is quadratic on whitespace unless something anchors where it may start.

## 2026-10-24 · fix/issue-426-refresh-alarm — a night that never finishes says where it stopped (run v020)

- #426 (D-223 clause 1): the nightly entry (`refresh.main`) builds in a child of the cycle, in its process group, and kills it at `BUILD_LIMIT_SECONDS` (25 minutes) on its own clock. A killed night's record names each source it started and never finished, and every record carries `source_seconds`. `refresh()` itself keeps the in-process build that the tests patch.
- The build writes `start` and `done` per source to `--progress-out`, in a `finally`, so a failing source still closes its line.
- Red first. Three CLI tests patch `build_in_child`, the builder `main` now uses, in place of `build_main`; what they assert is unchanged.
- Lesson: a production-path change behind a test seam needs the seam moved to the entry point, or every test that patched the old default silently starts running the real thing.

## 2026-10-24 · fix/issue-419-image-modality — a bracketed modality is a different product (run v020)

- The modality guard read a token only between `-_/. `, so `GPT-4o (image)` and `(audio)` linked to the text model's rule. A parenthesis now bounds a token too.
- Red first. The quiet case, `GPT-4o (2024-08-06)`, still resolves to the text model. Of the 424 bracketed names in the 2026-10-23 candidate, the guard refuses the same two as before.
- Lesson: when a source changes its naming style, every token boundary in the name rules has to be re-read against the new style.

## 2026-10-24 · fix/issue-403-media-price — a media board model with a text price is named in the build's drift (run v020)

- Measured first, on the 2026-10-23 candidate: no media board model carries a per-token price, so the risk is latent. Ranking is price-free on a quality-only surface by construction (D-218 clause 1). `/v1/standings`, however, prices a model and not a surface, so a collision would show a per-token price on an image or video board.
- The build now names any such model in its drift. The night records it and `/health` lists it. It is never refused.
- Red first, including a wiring test that the check's lines reach the build's drift.
- Lesson: a price keyed by model leaks onto every surface the model appears on; a surface that must not show it needs a check where the two keys meet.

## 2026-10-24 · fix/issue-404-osworld-tests — the OSWorld reader's two fixes are held by tests (run v020)

- `ensure_ascii=False` in `fetch_raw` and the joined text pieces in `_parse_xml` had no test, so reverting either left the suite green.
- There are now two tests, each proven by fault injection. The file was reverted in place and restored byte-identical (md5).
  - With `ensure_ascii` reverted, the non-ASCII board fails.
  - With `+=` restored, 1.6M character references take 15 s against 0.2 s and fail the 5 s bound. 400k references were too few: CPython's in-place `+=` kept the quadratic path under a second.
- Lesson: a timing test is only a test after it has been shown to fail on the slow path; size the input by measuring that path, not by guessing.

## 2026-10-24 · fix/issue-413-schema-sync — the record schema is held to the validator again (run v020)

- The v7.2 apply removed the conformance schema-sync test, while D-207 clause 4 kept `schemas/record.schema.json`. Nothing noticed drift. `tests/unit/test_record_schema_sync.py` restores the check as a project test: the record-type and status enums and the required fields equal `check_records.py`'s constants, failing closed on an empty set.
- Proven both ways: a planted drift in the real file fails it, and the file was restored byte-identical (md5).
- Lesson: when an upgrade removes a check whose subject the project kept, the check moves into the project in the same change, not later.

## 2026-10-24 · fix/issue-429-cut-edges — an accepted cut expires within 30 days, under an ADR that names its board (run v020)

- D-223 clauses 2 and 3 (the #418 security review's M1, M2 and R2):
  - a cut's `until:` is at most 30 days out;
  - its ADR must be a header outside any code block, not superseded, and naming the cut's board;
  - ids past D-999 are read;
  - an unreadable log has a test that it fails closed.
- R1 takes no route (D-223 clause 4).
- Red first. The fixtures that relied on the looser rules now carry a near expiry and a log that names the probe's board.
- Lesson: an exception's expiry needs an upper bound as well as a lower one, or a date far in the future is a permanent exception written as a temporary one.

## 2026-10-24 · fix/issue-401-dispatch-spellings — four deploy spellings the guard does not judge are refused on the record (run v020)

- #401 (D-223 clause 6): `docs/refusals.md` R-4 refuses judging a dispatch through an HTTP client, an extension or alias, an action-based deploy, and a rerequest or deployment approval. `fly-production` admits only `main`, and the night's own deploy step runs `deploy_gate.py --check`, so none of them can ship unreviewed code. Its re-open triggers name what would change that.
- Lesson: when every path to a deploy ends at one checked gate, a refusal that names the gate and its trigger is stronger than a guard that tries to enumerate every way to reach it.

## 2026-10-24 · fix/issue-408-ceiling-flake — the reader's memory ceiling tests sit above a measured baseline (run v020)

- #408 (D-223 clause 7): both ceiling tests used a fixed 100 MiB, and a py3.12 runner whose reader started heavier stopped the ordinary file. They now set the ceiling at the reader's own peak after its imports (measured with the reader's `_peak_rss`, 38 MiB here) plus 40 MiB. `ceiling.parquet`'s 96 MiB still passes it, so the stop is kept.
- Both polarities were shown by changing the margin: at 0 the ordinary file fails, at 400 MiB the ceiling file is not stopped. The file was restored byte-identical.
- Lesson: a test bound to a process's memory must measure that process's baseline on the runner it runs on, or the runner's interpreter decides the result.

## 2026-10-24 · fix/issue-410-gate-exemption — the deploy gate's DevFlow exemption reads its pin at the protected base (run v020)

- #410 (D-223 clause 5): the exemption compared a file with `refs/tags/<version>` named by the untracked `.gp/installed`, both writable by the change under evaluation. It now compares with the commit `docs/devflow-pin.txt` names at the protected base (the merge-base with the default branch), which an agent's branch can neither move nor forge. An upgrade the owner merges moves the pin, so it still owes no delta. `scripts/deploy_hosted_engine.sh`, `scripts/nightly_hosted.sh` and `scripts/ci/` join the safety surface.
- Red first: a forged tag with the marker, a moved tag, a pin rewritten on the branch, and a deploy script byte-identical to its upstream commit; the quiet upgrade case passes. DevFlow's conformance test moved to the pin model (seven cases). The guard's refusal of tag writes is an owner-actions row.
- Lesson: an exemption from a gate must read its proof from where the gate reads its policy (the protected base), never from the tree it judges.

## 2026-10-24 · fix/issue-396-g2-rebuilds — G-2's rebuilds through a split, a mapped count, a parameter and an existential are refused (run v020)

- #396 (D-223 clause 8): the count-or-search rule names `split`, `partition(by:)`, `removeAll(where:)`, `compactMap` and `Dictionary(grouping:by:)`, and a `map`/`flatMap` whose result one of them reads (R1). It follows a closure given to a parameter of the app's own that reaches one, to a fixed point. The flow follows a served number into `any` of a protocol, where a cast back to a number is refused. Shape (a), the counting loop, stays admitted (D-218 clause 4).
- Red first: 15 shapes planted, each refused in all four configurations by its own phrase in `FIXTURE_REFUSALS`. Six admitted twins stay quiet, and the D-214 pin holds.
- The first cast rule also refused the shipping client's reads of `[String: Any]` facts, so it was narrowed to `any` of a protocol, the shape the ruling names. An assumption row records the choice.
- Lesson: run a new refusal against the shipping client before writing its scope down. The client showed the cast rule was wider than the ruling.

## 2026-10-25 · enhancement/issue-427-retire-mac-code — the Mac engine's code and docs are retired; the hosted engine is the only one (run v020)

- #427 (D-222, D-223 clause 10, D-224): the launcher and the installer are deleted with their tests, and INV-27 to INV-29 retire to the register's retired table and to `docs/watchlist.md` ("a Mac engine again"). The remover stays until the owner runs it.
- `ios/app.sh` is a simulator-only helper that starts no engine; its loopback pin stays, because INV-73 cites its test. The deploy and `make cold-start` require `MODEL_RANKING_SERVED`; `ui-test` reads `MODEL_RANKING_DB` or the checkout's copy. The app asks for no local-network access; `NSAllowsLocalNetworking` stays for the simulator's loopback engine.
- REQ-DEV-001 is superseded by D-222. The architecture, AGENTS.md, the brief's rollback, the release and iPhone guides describe the hosted engine alone. The engine's in-process nightly schedule stays as unused code: removing it touches INV-39 to INV-41's tests, which is not this change.
- `test_prd_status` recognises only `D-1xx` ADRs, so a status naming D-222 alone is called bare; the row names D-170 and D-171 too.
- Lesson: before deleting a script, list every invariant that cites a test reading it, not only the ones the ruling names: INV-73 held `ios/app.sh` too, so it was cut down rather than deleted.

## 2026-10-25 · fix/issue-447-prd-adr-ids — the PRD status gate reads every project ADR id (run v020)

- #447: `test_prd_status.py` matched only `D-1\d\d`, so a requirement superseded by D-222 alone was called bare (found while retiring the Mac engine, #427). The pattern is now named `SUCCESSOR` and reads `D-\d{3,}`.
- Red first, with the quiet case: a status naming nothing is still refused.
- Lesson: an id pattern written when ids had three digits and one leading digit ages out silently; match the id's shape, not its current range.

## 2026-10-25 · fix/issue-450-plans-reverified — the plan table and Perplexity's rosters re-verified (run v020)

- #450: all ten plan rows passed their 30-day window, so `plan-staleness` was red on every PR. The prices are unchanged.
  - The agent read Claude's pricing and Perplexity Max's help article directly.
  - The owner confirmed the other seven in a browser, since those pages returned 403 or a localised page to the agent.
- The two Perplexity rosters were also stale, and their table had changed (as of 2026-10-17). They are transcribed again from two direct reads. Pro has 7 models, Max 11, and Sonar 2, GPT-5.6 Terra and Nemotron 3 Ultra are gone.
- Lesson: a verification window on hand-kept data turns every PR red on the same day; one verification pass is cheaper before the window closes than after.

## 2026-10-25 · integration/run-v020 — run v020 closed: 17 issues and release v0.2.0's verdicts on one branch

- The owner asked to finish everything open and merge once. 15 queued issues, plus #447 and #450 found during the run, were each worked red-first on a branch cut from the integration head and stacked with a merge commit.
- One stop: retiring the Mac scripts deletes INV-27..29's tests. The owner answered it as D-224.
- The PRs were red on `plan-staleness` (ten prices 32 days old) and on a transient HuggingFace 502. The prices were re-verified (#450), with the owner confirming in a browser the seven pages the agent could not read.
- Release v0.2.0, once: the Tester is MINOR, with 37 faults injected and three BLOCKING closed with its own tests. The security review is MINOR. `make deploy-check` is PASS. The follow-ups #452 and #453 wait for the next release.
- Lesson: one run that ends in one release review cost one Tester and one security pass for 17 issues; the same work shipped one by one cost a delta pair each (GPF-009).

## 2026-10-26 · release/v0.2.0 — the delta verdicts that let the nightly deploy v0.2.0

- The owner installed the nightly workflow (#454, with a fix to `conformance/test-ci-yaml.py`'s fallback parser) and made `scripts/nightly_hosted.sh` executable (#455). The first night, run 40230588976, refreshed and then stopped at the deploy gate: three files had changed since both release verdicts.
- The Tester's delta is MINOR. A non-executable `nightly_hosted.sh` stayed green, because every test starts it through `/bin/bash`. The Tester closed that with a test reading the disk mode and git's index mode (`0222150`). M3-M4 are filed as #456 and #457.
- The security delta is MINOR with no new finding: only `main` reaches `fly-production`'s token, no `run:` interpolates an expression, the actions are pinned, and the gate runs before the deploy. R3 (the fallback parser drops `run:` on a wide indent) joins #457.
- `make deploy-check` is PASS at `0222150`; it counts on `main` once this branch merges.
- Lesson: a test that runs a script through its interpreter never reads the script's mode; whatever the workflow executes directly needs its execute bit asserted, or the first night finds it.

## 2026-10-26 · fix/issue-460-unchanged-restamp — a release's first quiet night deploys its own build

- After v0.2.0's merge, nights 40312586552 and 40315278404 refused their deploys: the data had not moved, so the refresh kept b762ffe's artifact and name, and the deploy refuses data another release built (#198). The owner deployed past it with `DEPLOY_ACCEPT_DATA_FROM`.
- D-225: an unchanged cycle run by a release over another builder's artifact publishes its own candidate, so the record names who really built what is served. Hand-run and dev cycles, and a release's own repeat nights, stay unchanged. The deploy's refusal is untouched.
- Red first (`7c542db`, two of six cases red), with the ADR before it. The owner's other option, accept the old stamp when `src/` and `data/` are unchanged, was rejected: it needs the old commit in the checkout, and still refuses after a source-only change.
- Lesson: a record that carries a name forward on "nothing changed" goes stale the moment the code that produced it changes; the comparison has to include who built it.

## 2026-10-26 · fix/issue-459-version — `/health` says the release's version

- v0.2.0 shipped answering `"version": "0.1.0"`. The version was kept by hand in `pyproject.toml` and in `APP_VERSION`, and nothing compared either one with `docs/releases/`.
- `tests/unit/test_app_version.py` holds one fact in three places. `/health` serves `APP_VERSION`, which equals the package's version, and the package is never older than the newest release record. Having no record fails.
- Red first (`27bb96f`), then both are bumped to 0.2.0. Found on the way: #463, a wall-clock bound that flakes under `check-fast`'s parallel load.
- Lesson: a version string is a fact with a source of truth, the release record; without a gate against it, a release is cut and nobody bumps it.

## 2026-10-26 · enhancement/issue-461-retire-remover — the Mac service's remover goes once it has run

- The owner ran the Mac service's remover after v0.2.0's hosted deploy, then deleted the engine folder and `hf-token`. D-224 clause 3 kept the remover only until then.
- Deleted: the script, its test, and its rows in `docs/architecture.md` and `scripts/README.md`. INV-73's test in the same file stays. Run v020's closed record still names the script, so `.path-refs-allow` declares it with its reason.
- `docs/owner-actions.md`: the owner's finished rows are done (`fly-production`, the nightly workflow, the first night, the release merge and rerun, the v0.2.0 tag, the Mac service). The guard row now retires both `LAUNCHD` and `LAUNCHD_REMOVE`, because the guard is the owner's file.
- Lesson: a one-shot tool kept "until it has run" needs the run reported back; the owner's message was the only signal.

## 2026-10-26 · integration/hotfix-1026 — three fixes and their delta verdicts, merged once

- The fixes for #460, #459 and #461 were stacked with merge commits, so the owner merges once and the nightly can deploy straight after.
- The Tester was BLOCKING on B5: the D-225 republish had skipped W-047's re-read of the live artifact along with the content refusals. D-226 restores it, and the Tester's red test came before the fix. On re-verify the Tester was MINOR, and added a test for the serving-bound skip.
- The security delta is MINOR. Its M4 (#467) points out that the serving-bound check is not a content comparison, so skipping it could deploy data a lowered bound refuses. R6 joins #466.
- Lesson: "skip the refusals" grouped three kinds of check under one name: content comparisons, an identity re-read and an engine bound. Only the first was meant, and the two reviewers each found one of the others.

## 2026-10-26 · chore/build-6 — the app's build 6 for TestFlight, on v0.2.0's hosted engine

- The hosted engine runs v0.2.0 with the hotfix (`/health`: 0.2.0, `release-47f014d-data-d5339600-from-47f014d`, run 40349009446, no override). The owner asked for an app build right away.
- The last ModelRanking archive was 0.2.0 (5), so `CURRENT_PROJECT_VERSION` goes to 6. `MARKETING_VERSION` stays 0.2.0. The archive is built from this commit.
- Lesson: an upload needs a build number no earlier upload used; the archives folder is the only local record of which numbers went out.

## 2026-10-27 · chore/retire-launchd-guard — the owner's patch retiring the Bash guard's launchd rules

- #469 merged (384f876) and build 6 is on App Store Connect, so its owner-actions row is done.
- The guard still refused the launchd installer and remover, both deleted (#427, #461). The agent may not write `.claude/`, so the change ships as an owner patch under `build/`, checked by its sha256. The owner applies it, re-pins it, and commits it on this branch.
- The patch was tested on an exported copy of the tree with the guard applied and pinned: the guard's test file and `conformance/test-bash-guard.py` pass. The rule's watchlist row names what brings it back.
- Lesson: a guard case for a script outlives the script by one owner step. Deleting the script and retiring its guard rule go on one owner row, not two.

## 2026-10-27 · release/v0.2.0 — the deploy delta verdicts for 9ef6448..50c4764, ahead of the night's hosted deploy

- `make deploy-check` failed on four code files #469 and #470 changed (the guard, its pin, its tests, build 6's pbxproj). The release Tester's delta (MINOR, 0 BLOCKING) added two `--help` cases to replace the one #470 removed; the Security-Reviewer's delta (MINOR, 0 BLOCKING) ran 850 commands through the guard before and after and found only verdicts naming the two deleted scripts changed. Both at reviewed head `50c4764`; `make deploy-check` PASS.
- Security M5 (the guard no longer documents launchctl as unguarded) is #471; it rides in the owner's next guard patch with #410's.
- The owner's row retiring the launchd guard is done (b9b7c1b). The 18 merged branches still on origin were each checked as contained in main, then deleted.
- Lesson: a retirement that deletes a control's rule also deletes what its docstring said the control does not hold; the reviewer of the retirement reads the "not held" list, not only the rules.

## 2026-10-27 · fix/issue-467-republish-bound — a D-225 republish answers to the serving bounds

- #467 (hotfix-1026 security M4). D-226 clause 1 let a republish skip `egress_problems` together with the content refusals. That check compares no content: it is the engine's own startup check. A release that lowered a bound would therefore deploy, on its first quiet night, data its engine refuses to start on.
- `_why_unchanged` (`src/app/workflows/refresh.py`) now ends a quiet night past a bound as unchanged. It names the bound and counts no refusal, and the older artifact keeps serving. D-227 amends D-226 clause 1.
- The test that held the skip was flipped first and committed red (`397c1c9`). Then came the fix. `_cycle` was at the complexity limit, so the check lives in a helper rather than inline.
- Lesson: "skip the checks that compare content" needs each skipped check named. One of them was a bound the code it serves checks again.

## 2026-10-27 · chore/guard-version-tags — the owner's guard patch for #410's version tags and replace refs, and #471

- #410's guard half was an owner row asking for an editor session. It is now `build/owner-guard-version-tags.patch`, checked by its sha256 like #470's. `git tag` making, forcing or deleting a `v*` tag, `update-ref` under `refs/tags/v` or `refs/replace/`, and a fetch, pull or push into `refs/replace/` are refused. Listing is allowed.
- #471: the patch puts back a general "not held" line for `launchctl` and `~/Library/LaunchAgents`, and adds one for a remote's tags, which the rule does not hold.
- Proof: the 27 new refusal cases fail on today's guard and pass on the patched one; the 21 allowed cases pass on both. On the patched, pinned export, the guard's bounds pass 734 and conformance reports 0 wrong. Ruff finds 153 on both copies, so the patch adds none.
- The Bash guard refused `cp` into a non-repository export's `.claude/`. The red proof ran instead in a second export with only the test file replaced, outside `.claude/`.
- Lesson: when a rule reaches the owner as "edit this file", the agent can still write it as a tested patch. Then the owner's step is one command, not a design task.

## 2026-10-27 · fix/issue-475-t2i-respelling — an accepted re-spelling is neither lost nor new (D-228)

- The owner's hand-started hosted night refused: text_to_image's board "would lose 27 of 82 rows". Measured as #415 was, against the served state (run 40428147997) and a candidate built from that day's sources: 82 rows in, 82 out, every name re-spelled from a slug to a display name; 27 derive a new model id. No model left.
- A cut could not say it: it excuses losses on declared boards only, and the novelty guards read the same 27 as new. The owner chose named old -> new pairs (D-228): a `respellings` list in `data/accepted-cuts.yaml`, under a cut's terms (ADR naming the board, `until:` 2026-11-10, security review). The guards judge a pair as the row it was only where the old model left and the new model is one the board never had.
- On the real data: degradations, anomalies and the largest board change all empty, the digest unchanged; the real `refresh()` on a copy of the served state publishes.
- Lesson: a source that changes its spelling scheme board by board will block the night once per board; measure the last board still in the old scheme before calling the first one done.

## 2026-10-27 · integration/night-1027 — #474, #473 and #476 under one deploy delta, ahead of the hosted night

- The owner asked for one delta review over the three open PRs before re-running the hosted night. They are merged here in that order; the only conflicts were the appended process-log entries and the D-227/D-228 ADRs, each kept in full.
- The release Tester's round (MINOR, 0 BLOCKING, reviewed head `07a7fc6`) found six re-spelling conditions held only indirectly and added a test for each. Its M7 (the entry's 2026-11-10 expiry would turn every night and CI red) is #477.
- The Security-Reviewer's round (MINOR, 0 BLOCKING, reviewed head `718cae4`): M6 (a pair moves its whole model) is #478; it is not live, since no text_to_image model has two names on either side. M7 (duplicate YAML keys override silently) is #479. `make deploy-check` PASS.
- Lesson: an exception keyed by name, applied by model, reaches every row of that model. Write the binding test with a model that has two names.

## 2026-10-28 · fix/issue-481-intelligence-guide — the Apple Intelligence caption opens a guide

- The owner's build 6 said "Apple Intelligence off" and was right; the reader had no way to learn how to turn it on. The caption under the question box, and the help line under an answer, now open a sheet for the state the platform reports: the steps (Settings → Apple Intelligence & Siri), and a line that the app still answers without it. Each state has its own guide in English and Turkish (`OnDeviceGuide`, `FrontDoor.swift`), held by `OnDeviceGuideTests`.
- D-229 clause 1 also asked for an "Open Settings" button. Opening Settings makes a URL in `ContentView.swift`, which the client-decls control and the egress pins refuse (D-126). The guide ships steps-only, and the exception is the owner's: #484.
- Lesson: before promising a button that leaves the app, grep what the client-decls control allows the design layer to call.

## 2026-10-28 · fix/issue-466-status-object — a previous refresh record that is not an object is read as none

- `write_status` read the previous `.refresh.json` with `json.loads` and called `.get` on whatever came back; `[]`, a string, a number or `null` crashed every cycle before the record was rewritten, so the cycle never recovered by itself. Valid JSON that is not an object is now no previous record, as an unreadable file already was (`refresh.py`, `write_status`), held by `test_a_previous_record_that_is_not_an_object_is_read_as_none`, red first.
- Lesson: `json.loads` returns whatever the file holds; a reader that suppresses the parse error owes the same suppression to the wrong shape.
## 2026-10-28 · fix/issue-463-bracket-bound — the bracket reading's linearity test measures a ratio, not the machine

- `test_the_bracket_reading_is_linear_on_a_long_whitespace_run` bounded one parse at 0.25 s and failed under `check-fast`'s parallel load; during run night-1028 the machine's load average passed 100 and it refused a push. It now times the reading at 5k and 20k spaces, best of three each, and asserts the larger under `max(8 × smaller, 0.1 s)`.
- The fault still goes red: with the #417 `(?<!\s)` removed from both regexes the test failed with 5k: 0.0995 s, 20k: 1.5501 s (a ratio of 15.6); the regexes were restored byte for byte from a copy.
- There is no red commit: the change is the test itself, and its proof is the fault above.
- The first ratio form (best of three, 0.1 s floor) still failed once in a concurrent `check-fast`: 20k spaces measured 0.146 s against 0.016 s alone. The measurements are now interleaved, best of five, with a 0.5 s floor; the quadratic reading still fails it at 1.55 s.
- Lesson: a complexity claim is a ratio between two sizes; a wall-clock bound is a claim about the machine.
## 2026-10-28 · fix/issue-453-build-child — the build child runs with -P, inside the cycle's clocks

- M1: `build_in_child` started `python -B -m app.workflows.build`; every other child uses `-B -P -m`, so a planted `app/` in the working directory could run. It now carries `-P`, pinned by a test that reads the argv.
- M2: the child's 25 minutes counted from its own start, so a cycle that spent minutes before the build let the parent's 27-minute alarm fire first: no record, the child orphaned. `_Limits` now records when the cycle's alarm fires, and the child is killed two minutes before it, whichever comes first. The 20-minute fetch budget never reached the child (its `cycle_ends()` was `None`); the cycle hands it the seconds left as `--fetch-seconds`, and the build runs its fetches inside `cycle_budget`.
- R2: the progress reader skips a `nan` or `inf` time. R1 (`NSAllowsLocalNetworking` in every iOS build) is split out to #488: making the key Debug-only means a preprocessed Info.plist, which needs both builds checked.
- Lesson: a limit counted from a child's own start is not the parent's limit; hand the child the parent's deadline, not a duration.
## 2026-10-28 · fix/issue-477-respelling-expiry — D-228's entry retired; the suite off the committed policy; pairs name rows; repeated keys refused

- #477: the hosted nights of 2026-10-27 and 2026-10-28 published text_to_image's new ids (the served board holds 82 rows under `flux.2-max` and its kin), so D-228's 27 pairs were inert; the entry is removed, recorded as retired in the file's header. An autouse fixture in `tests/conftest.py` points both loaders' defaults at an empty policy, so the suite can no longer go red on the day an `until:` passes; only the tests naming `ACCEPTED_CUTS_FILE` read the committed file.
- #478: `_respelled_ids` moves a model only when the pairs list every name it had on the served board and its new model's names are exactly theirs (shape `a-name-the-pairs-do-not-list`, and its control with both names listed).
- #479: `safe_load_bounded(..., unique_keys=True)` refuses a key written twice in one mapping, on the composed node, before PyYAML keeps the last; the policy loader asks for it. Other YAML inputs are unchanged.
- The security round (`docs/reviews/fix-issue-477-security.md`, MINOR, 0 BLOCKING, reviewed head `c9d6584`) found four MINORs, all fixed here, each with a test that fails without its fix: a merge key (`<<`) still overrode a pair (M1, refused when `unique_keys` is on); `list.count` made the key walk quadratic (M2, 40,000 keys: 9.6 s before, a `Counter` now); a list or mapping as `board:` raised `TypeError` (M3, #479's second clause); a sibling pair that was not itself a re-spelling moved with one that was (M4, every pair of the old model must pass). Its R1 and R2 are written down in the verdict.
- Lesson: a test suite that reads a dated policy file has a date on which it fails; give the suite its own policy, and keep one test on the committed one.

## 2026-10-28 · fix/issue-456-nightly-installed — a missing nightly workflow fails its test; the fallback parser's nested-name fix proves itself

- #456: `test_the_installed_workflow_is_the_proposal` compared the installed `nightly-hosted.yml` with the proposal only when it existed, so deleting it switched the nightly refresh and deploy off with the suite green (the Tester's F41). Since #454 it is installed on main, so a missing copy now fails; `test_a_missing_installed_workflow_fails` holds the helper to that. The workflow file itself is untouched.
- #457 (carried on this branch, the same kind of change): `conformance/test-ci-yaml.py` now proves its fallback parser on a sample of its own, a step whose `with:` holds `name:`, on every run, with or without PyYAML. With #454's fix removed the sample fires ("read the steps ... as ['hosted-state', 'after']"); the file was restored from a copy.
- Both tighten a control under D-229 clause 3; neither loosens one.
- Lesson: a control proven only by the shape of one installed file is proven only until someone edits that file; give it a sample of its own.

## 2026-10-28 · fix/issue-452-tester-minors — terminalbench's bad-JSON catch has a behaviour test; two wall-clock bounds become ratios

- M1: #411's `(ValueError, RecursionError)` catch in `terminalbench.py`'s `fetch_raw` was held only by an AST scan. A respx test now serves a listing nested past the recursion limit, an integer past the digit limit, and garbage, and expects the source's `SourceError`. With `RecursionError` removed from the catch, the nested case fails.
- M2: `test_simplebench.py` and `test_osworld.py` bounded one parse by wall clock. Each now times two sizes, interleaved, and asserts the larger under `max(8 × smaller, floor)`. With simplebench's `\n\s*\];` restored the test fails (25k newlines: 0.84 s, 100k: 14.3 s). OSWorld's fault, re-made as a join on every piece, ran past a 300 s timeout instead of failing cleanly; its proof is that run, not a measured ratio. The arena bound is #463's.
- Lesson: a fault proof is only as good as the fault; a mutation harsher than the real regression proves the test less, not more.

## 2026-10-28 · fix/issue-444-deploy-gate-pin — the deploy gate's DevFlow exemption, tightened

- The #410 review's M1-M3 and R2, under D-229 clause 3 (tightening only). `shipped_unchanged` exempts a DevFlow tooling file only when it is not a symlink (M2: a link to any file holding the pinned bytes read as unchanged); not something the brief's deploy commands start (M3: `deploy_surface` derives the declared scripts, the dispatched workflows and the workflows whose run line is a deploy command, and fails closed when a workflow cannot be read; the hand-kept `SAFETY_SURFACE` stays as the floor); and only when the commit, every tree on the path and the blob hash to their ids (R2: git serves a forged loose object at the pinned id). `docs/devflow-pin.txt` is a security review in either mode (M1, `EXCEPTION_FILES`, held equal to the gate's `DEVFLOW_PIN`).
- R1 (a ref written by a program the guard does not list) is the Bash guard's, so the owner's. Checking the pin against DevFlow's remote at upgrade time (M1's second half) needs the network at upgrade, and stays with `/setup-project`'s upgrade step.
- The security round (`docs/reviews/fix-issue-444-security.md`, MINOR, 0 BLOCKING, reviewed head `fba96ba`): nothing loosened. Its M1-M3 (a deploy command not written as a literal path, two untested branches) are #494; its R1, a forged loose tree reachable from the reviewed head hiding a change from `changed_since` (a gate bypass that stays green, predating #444), is #493, escalated to the owner as a run stop.
- Lesson: an exemption keyed by "the same bytes" must say which bytes: the file's own (not a link's target), and the object store's verified ones (not whatever it serves).

## 2026-10-29 · integration/run-night-1028 — run night-1028: the whole open queue, eleven issues, one delta review

- Stacked in order: #485 (#481), #486 (#463), #487 (#466), #489 (#453), #490 (#477-#479), #491 (#456, #457), #492 (#452), #495 (#444), then build 7. The merges' only conflicts were appended process-log entries, each kept.
- The release Tester's round (MINOR, reviewed head `3cddbdd` after a re-check) found eight faults that stayed green and added a test for each, and two MINORs fixed in `0f1837f` (the arena ratio's sizes, the caption button's accessibility label). The Security-Reviewer's round (MINOR, reviewed head `c29392c`) filed M8 as #496. `make deploy-check` PASS.
- One stop: #493, found by #444's per-fix review, a gate bypass that predates the run.
- The machine's load average passed 100 for hours (other projects' builds); every commit's `check-fast` took 3-10 minutes, and a wall-clock test refused a push before #463 was fixed.
- Lesson: in a run, merge the integration branch into a fix branch before its push, so the push's gate runs on the fixes already stacked, not on the flakes they remove.

## 2026-10-29 · chore/guard-patch-owner-row — the guard patch's owner row, on a branch from main

- #473 (`chore/guard-version-tags`) merged on 2026-10-27 without the owner's guard patch: main's `bash_guard.py` still lacks the `v*` tag and replace-ref refusals, so #410's and #471's guard half never shipped, while their issues are closed.
- The 2026-10-27 row is superseded; the new row applies the same patch (sha256 checked) on `owner/guard-version-tags` from main, re-pins, pushes and opens the draft in one command.
- Checked on an export of main at `4c314a1`: the patch applies (one hunk offset), the guard's bound tests pass 736, its conformance test 0 wrong.
- Lesson: an owner row that patches a draft's branch says "apply, then merge"; a merge before the apply closes the PR and its issues with nothing landed, so `/post-merge` should check that a merged PR carries the change its owner row names.

## 2026-10-29 · fix/issue-496-status-recursion — one reader of the refresh's status record

- #496 (the release security round's M8): four readers of `<artifact>.refresh.json` caught `ValueError` but not `RecursionError`, so a record nested 200,000 deep crashed every cycle, #466's class by another road.
- `app.workflows.status_record.read_status` is now the one reader: `{}` for a missing, unreadable, non-object or too-deep record. `write_status`, `_another_release_built`, `_read_last_ok` and `nightly.read_record` call it; it imports no client, so the server may load it (W-125).
- `nightly.read_record` now returns None for a literal `{}` record too; every caller already treats the two alike (falsy checks, `needs_catch_up` true for both).
- Red test `tests/unit/test_refresh_carry.py::test_a_previous_record_nested_past_the_recursion_limit_is_read_as_none` committed alone first. review-need: none.
- Lesson: when one file has several readers, a fix to one reader's error class is a fix to one of N; the shared reader is what stops the next class from reaching the rest.

## 2026-10-29 · fix/issue-494-deploy-surface — the deploy surface reads every spelling of a declared command

- #494 (the #444 security review's M1-M3, R2): `deploy_surface` matched a declared command only as the exact git path. It now normalises each word to the files git lists (`./x`, `bash ./x`, any case, an absolute path inside the tree), maps a workflow dispatched by its stem or `name:` to its file (`deploy_workflows`, which `deploy_in` shares), and exempts nothing when nothing is declared or a declared command is `make <target>` (`UNREAD_RECIPES`). `verified_blob` accepts only modes 100644 and 100755 at the pin.
- M2 (a forged pinned root tree) and M3 (an unreadable base workflow) now have tests; each fails with its check removed.
- Security review: round 1 BLOCKING (B1: the pin fixture's declared command was already safety surface, so two tests could no longer fail); round 2 MINOR at `60afb68`. M1's remaining spellings are #501; R3 is #493.
- Two fixtures now declare a deploy command (`fly deploy` in the pin fixture, a script path that is not in the throwaway tree in `conformance/test-deploy-shipped.py`), because an empty declaration fails closed.
- Lesson: a fixture's declared command must name nothing a test proves is code for another reason, or the test that proves it can no longer fail.

## 2026-10-29 · fix/issue-488-local-networking-debug — NSAllowsLocalNetworking in a Debug build only

- #488 (the night-1028 release security review's R1): the ATS exception for a loopback engine was in every configuration. `ios/Config/Engine.xcconfig` now preprocesses Info.plist (`INFOPLIST_PREPROCESS = YES`) and defines `ENGINE_LOCAL_NETWORKING` for Debug alone, after the optional local file, as the Release address is. The plist's `#if` lines sit inside XML comments, so the source still parses as a plist.
- Built and read with `plutil`: Release (simulator and device) has an empty `NSAppTransportSecurity` and the hosted HTTPS address; Debug has the exception and `http://127.0.0.1:8080`.
- Red test in `tests/unit/test_testflight_ready.py` runs Xcode's own preprocessing command (`cc -E -P -x c -Wno-trigraphs`, read from the build log). Its first form used a raw `skipif`, which #137's rule refused at the fix commit; the skip was dropped.
- `make ui-test`: the Debug build reached the local engine (20 of 25 pass); the 5 that fail fail the same way on main (#503).
- Lesson: a test that models a build tool should run the command the tool's own log shows, not a guess at it.

## 2026-10-29 · fix/issue-493-verified-head — the deploy gate refuses a comparison it cannot trust

- #493 and #500, fixed together on the owner's direction. Git hashes a loose root tree as it parses a commit, but no tree below it, so a forged subtree under the reviewed head hid a product change from `git diff`. And an index entry with assume-unchanged or skip-worktree hid an uncommitted one. Both made `deploy_gate.py --check` print PASS.
- `compare_problem` (`scripts/deploy_gate.py`) hashes the reviewed commit and every tree under it through one `git cat-file --batch`, about 0.1 s here, and refuses any flagged index entry. Both fail closed. `changed_since` returns None on either, so `closure_check` agrees with the gate.
- Security review: round 1 BLOCKING (B1: peeling `<head>^{commit}` parsed a forged commit, failed, and read as "no such head"); round 2 MINOR at `5848127`. M4's test was added after that head. R1 (fsmonitor, a stat-clean index entry, filters, ignore rules) is #505; R2 (rename detection) is #506. Both are escalated.
- Lesson: a check that asks git to resolve a name before hashing the object has already trusted it; resolve without peeling, then hash what the name points to.

## 2026-10-29 · fix/issue-484-open-settings — the guide's Open Settings button, through one pinned door

- #484, on the owner's ruling of 2026-10-29 (D-230). The Apple Intelligence guide shows "Open Settings" where `OnDeviceGuide.opensSettings` says so. The button calls `SettingsDoor.showSettings()`, which opens the Settings app at this app's page; iOS has no public link to the Apple Intelligence page.
- D-126's client controls get one named exception. The compiled gate allows five declarations in `SettingsDoor.swift` only while its bytes hash to `SETTINGS_DOOR_SHA256`. The text gate permits its body as one exact expression. `docs/watchlist.md` carries the relaxation.
- `wave-check-all` refused D-230 arriving in the same commit as its code (#201). The branch was unpushed, so the commit was split with a soft reset: ADR first, code after.
- Security review MINOR at `79c513a`. Fixed after that head: M1 (the guard and the open as one expression; two separate ones let `settings` be rebound), M2 and R3 (D-230's wording), M3 (the door's gate logic tested without Xcode; four mutants each fail a test), M4 (a stale comment). R1 is an owner row. R2 and R4 are refused in the PR.
- Lesson: an exemption made of separate exact expressions does not bind the data between them; permit the expression that makes the value and the one that uses it as a single snippet.

## 2026-10-30 · integration/fixes-1030 — the three open fix drafts in one PR

- The owner asked for the remaining drafts in one PR after #499 and #502 each hit a process-log conflict on merge. Stacked as merge commits, no rebase: #504 (#488), #507 (#493, #500), #508 (#484).
- Only `docs/process-log.md` conflicted, three times; each resolution keeps both entries. `scripts/deploy_gate.py` merged #507 onto #502's surface change unaided.
- review-need on the whole range: security. Delta review MINOR at `ac0cd8c` (`docs/reviews/integration-fixes-1030-security.md`): #507's refusals run before every path #502 added; ten mutants on the seam, all killed but M1.
- M1 (no test on the pinned commit's hash) is #510; R1 (base blobs read unhashed, Escalate NOW) is #509; R2 (two object readers) is #511; R3 (the check runs twice, 0.2 s) is refused: cost only.
- Lesson: drafts that all append to one log conflict on every merge after the first; when several wait at once, stack them before handing over, not after the first conflict.

## 2026-10-30 · fix/issue-510-pinned-commit-test — a test holds the hash check on the pinned DevFlow commit

- #510 (the delta review of `integration/fixes-1030`, M1): `_object` hashes the pinned commit before reading its tree, and no test held it. The pinned commit is an ancestor of the reviewed head, outside #493's walk, so that check is its only guard.
- New `tests/unit/test_deploy_gate_494.py::test_a_forged_pinned_commit_is_not_read_as_the_pinned_tree` forges the pinned commit to name the agent's tree. Green on the code; red with the reviewer's mutant (`kind != "commit" and named != oid`), restored byte for byte. Test only, so there is no separate red commit.
- Lesson: a check that guards an object no other check reaches needs its own test, whatever the checks around it already hold.

## 2026-10-30 · fix/issue-506-no-renames — a code file renamed into a record path is still a change

- #506 (the #493 security review's R2): `changed_since` ran `git diff --name-only` with rename detection on, which lists a rename by its new name only; moving a code file to a Markdown file under `docs/` left only the record's name, and the gate said no code changed.
- The diff now runs with `--no-renames`, which also wins over a `diff.renames` setting the change could write to its clone's config.
- Red test `tests/unit/test_deploy_gate_506.py` (committed, uncommitted, and with `diff.renames=copies`) committed alone first. Ruled by D-231 clause 1.
- Lesson: a path-list gate reads both sides of every change; a default that folds two paths into one is a filter the gate did not choose.

## 2026-10-30 · fix/issue-511-one-object-reader — one verified reader of git objects in the deploy gate

- #511 (the delta review of `integration/fixes-1030`, R2): `_unhashed` (#493) and `verified_blob` (#444) kept two object readers and two tree parsers, which disagreed on the hash kind and the tree-mode spelling.
- `_object` is gone. Both read through `_open_batch`/`_batch_read` (one hash check, SHA-1 or SHA-256 by the id's length) and parse trees with `_entries`. The walk keeps reading a mode's type bits; the pin keeps reading only the spellings git writes (`40000`, `100644`, `100755`), so neither loosens.
- Red test `tests/unit/test_deploy_gate_511.py` committed alone first: `verified_blob` refuses what the shared reader refuses, and parses with the shared parser. Every deploy-gate test stays green (157). Ruled by D-231 clause 1.
- Lesson: when two copies of one check are merged, each caller keeps its own strictness; the shared part is the hash and the parse, not the policy.

## 2026-10-30 · fix/issue-509-verified-base — the deploy gate reads the base's pin, brief and workflows verified

- #509 (the delta review of `integration/fixes-1030`, R1, Escalate NOW): the gate read the content of the pin file, the brief and the base workflows with `git show`, which does not hash a loose blob; one forged object exempted a changed tool or hid the deploy commands.
- The verified reader #511 made now lives in `scripts/brief_fields.py` (already safety surface and a policy module): `verified_file` and `verified_files` hash the commit, each tree and the blob, and say "absent" apart from `Unverified`. `root_at`, `devflow_pin` and `_workflow_texts` read through it.
- When the base's brief is `Unverified`, the guard judges every command a deploy, so each is refused: the brief is the only record of what deploys (`docs/plans/assumptions-1030.md`). A base git cannot reach keeps today's reading.
- Red test `tests/unit/test_deploy_gate_509.py` (the review's two probes and a forged base workflow) committed alone first; three mutants (no refusal, a failed workflow ignored, blobs unhashed) each fail it. One existing test's fault injection moved from `git show` to the reader, its assertions unchanged. Ruled by D-231 clause 1.
- Lesson: "blobs need no check" held for a diff that compares ids, not for a read that trusts content; each read names which of the two it is.

## 2026-10-30 · fix/issue-503-offline-pass — `make ui-test` green: a current artifact, and an offline pass with no kept answer

- #503: five UI tests failed on main. Rerun on main against an artifact built today (D-231 clause 3), the three `ScreenPathTests` passed (19 of 19): their cause was the local `advisor.db` of 2026-10-10, older than the boards and routes since.
- Both `FailureScreenTests` still failed. The UI hierarchy at the failure showed the app's kept answer under "the engine could not be reached" (#288, D-202 clause 5): the engine-up pass leaves one, so the failure screen never appeared after it, since #288.
- `scripts/ui_test.sh` now uninstalls the app from the simulator before the offline pass, so it starts as a first launch does. The existing `FailureScreenTests` are the red test (red on main, `make ui-test` exit 65); green with the change: 23 and 2 of 2.
- Lesson: a two-pass harness inherits every state the product keeps between launches; a feature that remembers is a feature the next pass meets.

## 2026-10-30 · fix/issue-501-known-programs — the deploy surface reads a declared command only through programs it knows

- #501 (the #494 security review's M1 remainder): `deploy_surface` read a declared command's words as paths, so `cd x && ./y`, `$PWD/y`, `python -m`, a directory, `just`, `bash -c` and a dispatched workflow that runs `make` started a script it never named, which then stayed exemptible.
- `_command_surface` (D-231 clause 1) reads a command only through a script git lists, `bash`/`sh` with such a script, `gh` dispatching a workflow, or `KNOWN_PROGRAMS` (`fly`, `flyctl`); any other program, a shell's option, or a path-like word that names no file git lists makes the surface None, so nothing is exempt. A deploy workflow whose run line starts an `UNREAD_RECIPES` program (`make`, `gmake`, `just`) does the same. The repository's four declared commands still derive.
- `_runs_deploy` and the new recipe check share one line reader, `_line_commands`, instead of two copies of the loop.
- Red test `tests/unit/test_deploy_gate_501.py` committed alone first (one case, a known program given an expansion, added with the fix); three mutants each fail it. Three exemption controls' fixtures now hold the script they declare (`docs/plans/assumptions-1030.md`), their assertions unchanged.
- Lesson: an allowlist rule over declared text reaches the fixtures too; a control that declares what its tree does not hold was passing on a reading the rule now refuses.

## 2026-10-30 · fix/issue-505-content-compare — the deploy gate compares the working tree with the reviewed head by content

- #505 (the #493 security review's R1, Escalate NOW): `changed_since` asked `git diff` and `git ls-files --exclude-standard`, which an fsmonitor hook, a stat-clean index entry, a clean filter in `.git/info/attributes`, `.git/info/exclude`, `core.excludesFile` and a self-ignoring untracked `.gitignore` each fooled.
- D-231 clause 2: `brief_fields.verified_tree` lists the reviewed head's tree with every tree hashed; `_differs` hashes each file's bytes, kind and executable bit from disk; `_new_files` lists the rest with only the head's committed `.gitignore` files (scoped to their folders), fsmonitor and the untracked cache off, and counts every index entry the tree does not hold.
- On this tree the old and the new reading give the same list against three heads (`c29392c`, `2d29b9c`, the branch base). In the main tree two files hidden only by the clone's own exclude list now read as code: an owner-actions row.
- Red test `tests/unit/test_deploy_gate_505.py` (the six ways and a control) committed alone first; three cases (a staged file, a nested `.gitignore`'s scope, a mode change) were added with the fix after mutants survived without them. Five mutants each fail it.
- Lesson: to stop trusting a cache, compare against what the cache summarises; every input the cache left out has to come back as an explicit rule, here the committed ignore files.

## 2026-10-31 · integration/run-1030 — run 1030: the deploy gate's integrity queue and the UI tests, in one PR

- The owner's four rulings became D-231; the run worked #510, #506, #511, #509, #503, #501 and #505, each with its red test first and, for every deploy-gate change, its own security review (PASS, PASS, MINOR, MINOR, MINOR; each MINOR fixed on its branch or filed).
- The reviews found three more bypasses that predate the run. Two were fixed under D-231 clause 2 (an untracked nested checkout, a redirected `core.worktree`); one is #517, escalated. Also filed: #518, #522.
- One hand resolution: #505's content comparison replaced #506's diff line, and #509's later review fixes were kept beside #505's readers. The delta review of the whole stack is PASS at `91890d6`.
- Lesson: stacking fixes on one file speeds a run, but a branch cut before its parent's review fixes needs those fixes carried by a merge, and the delta review has to check that each one survived.

## 2026-10-31 · fix/issue-517-base-tip — the deploy gate reads the policy at the default branch's tip too

- #517 (the #509 security review's R1, Escalate NOW): the protected base was the merge-base of HEAD, whose history the change chooses; a branch cut before `Deploy commands:` was declared, with the line gone from its own brief, deployed unguarded with no forged object.
- D-232 clause 1: `brief_fields.protected_bases` gives the merge-base and the default branch's tip; the gate reads `Deploy commands:` and `Working mode:` at both and takes the union, and reads the base workflows at both. The DevFlow pin stays at the merge-base, where an older pin exempts less.
- Red test `tests/unit/test_deploy_gate_517.py` committed alone first, after the ADR; two mutants (the tip dropped, only the first policy read) each fail it. 1137 related tests pass.
- Lesson: "the protected base" has to be a commit the change cannot pick; the merge-base is one only while the branch is cut from the tip.

## 2026-10-31 · fix/issue-522-workflow-lines — what a dispatched deploy workflow names is on the deploy surface

- #522 (the #501 security review's M2): only the workflow file was on the surface, and only a line starting with `make`, `gmake` or `just` refused, so a quoted line, `bash -c`, `xargs`, an expansion, and any line that started a script left that script exemptible.
- D-232 clause 2: every file git lists that the workflow's text names (`_workflow_names`) is on the surface; a recipe runner or `cd`/`pushd` anywhere, or a local `uses: ./`, exempts nothing (`_UNREAD_IN_WORKFLOW`). On this tree the nightly workflow's surface stays readable: its scripts and locks are now on it.
- Red test `tests/unit/test_deploy_gate_522.py` committed alone first, with a control of setup steps; both mutants fail it. 1146 related tests pass.
- Lesson: reading a workflow line by line through an allowlist would have ended the exemption on every real workflow; naming what it names, and refusing only what hides a name, keeps the control usable.

## 2026-10-31 · fix/issue-518-reader-tests — tests for the verified reader's paths that fail closed

- #518 (the #511, #509 and #505 security reviews): six mutants of the verified reader survived every test, each failing closed or of low reach.
- New `tests/unit/test_deploy_gate_518.py`: a SHA-256 repository read and its forgery refused; a `040000` directory on the way refused; a nested tree that does not hash fails the folder; a deeper `.gitignore` takes precedence; a submodule not at its commit is a change. Each fails with its mutant, restored byte for byte. Test only.
- The sixth, N13b (the commit's second hash in `_commit` and `batch_read`), is equivalent while git's peel refuses a forged commit; removing both fails `test_deploy_gate_494.py` (the run 1030 delta review).
- Lesson: a mutant that fails closed is still a missing test; the code's safety today is not the next edit's.

## 2026-10-31 · fix/issue-535-date-compare — client-decls green again: the toolchain binds a date comparison to Foundation

- #535: `make client-decls` turned red on main at `290557c` with no code change, refusing every local commit: the toolchain (Swift 6.4.2) now binds `fetchedAt <= now` in `StandingsStore.swift` (unchanged since #288 and #314) to Foundation's `Date.<=`, where it bound the standard library's `Comparable` one. CI does not run this gate.
- The owner's ruling: a reviewed edit under D-180, as #363 did for `Data.append`. `Date.<=` is added to the standings sink's own list in `SINK_FOUNDATION_ALLOWED`, with its reason (two dates compared; nothing read or written). It is seen on the shipping client, so `unseen_permissions` holds it.
- The red check is `make client-decls` itself (red on main, all four configurations); green with the entry: 23 files, 4 configurations.
- Lesson: a gate that names declarations by the module the compiler resolves them to moves with the toolchain; each such move is a reviewed one-line edit, and the session that meets it is blocked until it lands.

## 2026-10-31 · fix/issue-522-workflow-lines — the #522 and #517 review rounds

- #517: MINOR. M2 (D-232's "an older pin exempts less" was false: a branch cut before an upgrade could restore the older bytes) is fixed by D-233, both pins hold the bytes; R2's tip-workflow test added. M1 (the guard lets the change move the default branch's refs) is the owner's file: #533. R3 is #534; R1 (review-need's caller-chosen base) is refused as advisory.
- #522: round 1 BLOCKING (B1: the new regex let `/usr/bin/make`, `./make`, `Make` through, which the old first-word check refused); round 2 PASS. The first-word check is kept beside the regex, which now reads a runner by path and in any case, `working-directory:`, `env -C` in every spelling, and paths from the checkout's top.
- #535 rode in on #517's branch: client-decls was red on every tree without it, and #517's red M2 test on every tree without its fix, so one merge carried both.
- Lesson: a regex that replaces a check reads more than the check did in some places and less in others; keep the old check beside it until a test holds each spelling the old one refused.

## 2026-10-31 · integration/fixes-1031 — #535, #517, #522 and #518 in one PR

- The owner's rulings of 2026-10-31: fix #517 now, then #522 and #518 (D-232, D-233), and #535 the same day (a reviewed edit under D-180). The four branches are linear (#535 inside #517's, each next one cut from the last), so one merge of #518's branch carries all of them.
- Reviews: #535 PASS, #517 MINOR (its open M1 is #533, in the owner's guard), #522 BLOCKING then PASS, #518 none (tests only). The one hand resolution is `9ca56c4`, where #535 and #517's review fix had to land in one commit: neither tree passed the commit hook alone.
- Lesson: when a gate goes red on main for a reason outside the code, fix it on its own branch first; every other branch then needs it merged in before it can commit at all.

## 2026-10-31 · review/release-delta-1031 — the release delta reviews after run 1030

- Both release verdicts were stale (security at `c29392c`, Tester at `3cddbdd`; 32 code files since); the owner deploys tonight. The Tester first, at main `290557c`, then the Security-Reviewer at the Tester's head.
- Tester: MINOR. Every acceptance criterion of the 13 closed issues has a citing test; `make check` green; `make ui-test` 23/23 and 2/2 on a booted simulator. Its two new tests are committed at `ed18de5`, the verdict's head. M10 #525, M11 #526 (Escalate NOW), M12 #527; a timing test that failed once under load is #528.
- Security-Reviewer: MINOR at `ed18de5`. M9 confirms #526 (`GIT_WORK_TREE` fakes a deploy-check PASS; deploy from a shell with no `GIT_*` set); M10 #529 (the owner's guard file), M11 #530, R10 #531. No dependency, `/v1`, Dockerfile or workflow change in the range.
- Lesson: a delta review's head moves with the tests it adds; the verdict names the commit that holds them, or the gate reads its own tests as unreviewed code.

## 2026-10-31 · integration/fixes-1031 — one PR for the owner, the release delta at its head

- The owner asked for one PR instead of six: #532's release verdicts are merged into the integration branch, and the release delta is run again at this head instead of a merge-deploy-merge order.
- Tester: PASS at `6e6f5be`. The range's own tests went red against `ed18de5`'s gate (18 of 30) and green at the head; 26 faults injected, and the 4 that stayed green (F7, F9, F14, F20) now have tests, plus #535's allowlist in the unit suite, since CI does not run client-decls.
- Security-Reviewer: MINOR at `6e6f5be`; nothing loosens the gate. M12 adds three spellings to #541; R11 (dead `policy_root`) is #543.
- Lesson: stacking the verdict PR into the integration PR costs one more delta review, and saves the owner a merge order that has to be followed exactly.

## 2026-11-01 · fix/issue-527-guide-ui-test — a UI test taps the guide's Open Settings button

- The owner's ruling D-235 (amending D-175 clause 3): a Debug-only launch argument, `-UITestIntelligence unavailable`, read beside `-UITestRouting` in `LaunchRouting.swift` inside `#if DEBUG`, makes the screen report the on-device model as unavailable. Routing is unchanged.
- `IntelligenceGuideTests` opens the guide from the caption, taps Open Settings and waits for `com.apple.Preferences` in the foreground: `make ui-test` 24/24 with the engine up, 2/2 down, on the fresh artifact.
- `tests/unit/test_intelligence_guide_527.py` holds the text half in `check-fast`: the flag is named only in `LaunchRouting.swift` and only in an `#if DEBUG` branch, both of the screen's state reads go through the launch-aware one, and the UI test runs in the engine-up pass.
- The first run failed one assertion: the app's own state still read foreground the moment Settings did. It is now waited for.
- Lesson: a state XCUITest reads off another process lags the one it just waited for; wait for each, never read the second at once.

## 2026-11-01 · integration/fixes-1101 — #526, #527, #545 and the guard patch for #533 and #529 in one PR

- The owner's rulings of 2026-11-01 (D-234, D-235, D-236): the deploy gate refuses a set `GIT_*`; a Debug-only `-UITestIntelligence unavailable` for the guide's UI test; the guard patch for #533 and #529 as one command. The ADRs went first, in one commit.
- #526 met the real environment on its first commit: Claude Code sets `GIT_EDITOR` in every session and git sets `GIT_EXEC_PATH` and `GIT_REFLOG_ACTION` in its hooks, so "any `GIT_*`" failed every session. Three named exceptions, each with its reason in D-234, and a test holds the code's list equal to the ADR's.
- Security: round 1 BLOCKING: B1, older than the range, the protected base read by short name, so a planted tag chose it (#545); M1, `GIT_*` pointed at another repository hid the deploy in the command form. Round 2 MINOR: M2, a full name still went through git's lookup when the ref was missing. Round 3 MINOR: fixed by `show-ref --verify`; R3 is #546.
- `advisor.db` replaced at the owner's word (a ledgered bypass of D-164's refusal); the fresh data turns three tests red (#544).
- Lesson: a control that refuses "anything of a kind" meets the variables its own tools set; measure the real session and hook environments before writing the rule, and name each exception with its reason.


## 2026-11-01 · integration/fixes-1101 — every open issue in the same PR: #525, #528, #530, #531, #534, #536, #541, #543, #544, #546, #548, #549

- The owner (2026-11-01): fix every open issue, #544 included, in one PR. Three implementers, each in its own worktree from `f8ad11b`, each branch stacked linearly; the owner's guard commit (`5f514da`, D-236) was pushed first, then the stacks were merged with `--no-ff`.
- #544 hid a CAT-10 failure behind its TypeError: long-tasks' window (401.5) is above its floor (223.7), on the hosted artifact as well. The owner's ruling D-238: on an absolute scale CAT-10 reads leader − window ≥ floor; no recalibration.
- #541 (D-237) closed the class instead of adding spellings: any tree file a dispatched deploy workflow names, under any prefix, is on the surface. #549 (D-239, the owner's ruling): a workflow that can start a file without writing its name refuses every deploy; the residue it names is #551.
- An ADR in the fix commit fails `wave-check`'s order rule, and an ADR-only commit after a red test fails the test leg: the ADR goes first, alone, before the red test, on an artifact the tree at that commit is green on.
- #550 was the 2026-10-10 artifact, not code: `make ui-test` 25/25 on the fresh one.
- Lesson: a worktree that serves an older artifact than the main checkout tests a different product; name the artifact's sha in every result read from it.

## 2026-11-01 · review/release-delta-1101 — the release delta reviews after #547

- #547 merged at `eaee56b` before its release delta ran; both verdicts were stale at `6e6f5be`, and tonight's nightly deploys main through the deploy gate. The Tester at `eaee56b`, then the Security-Reviewer at the Tester's head.
- Tester: MINOR at `918c227` (its seven test files). Every criterion of the 17 issues and of D-234 to D-240 has a citing test, red before its fix; `make check` green; `pytest -m artifact` 50/50 on the fresh artifact; `make ui-test` 24/24 and 2/2 after `simctl shutdown all`. 114 faults injected, 29 stayed green: 21 now have tests, 8 are equivalent. M1 is #557 (the `xdist_group` mark does nothing without `--dist loadgroup`); M2 joins #553.
- Security-Reviewer: MINOR at `918c227`; nothing open blocks tonight. M13 joins #554 (a pushed tag `origin/main` can make the nightly re-ship an older reviewed commit); R12: #526 refuses an unexpected `GIT_*` on the runner, which fails the night closed and names the variable.
- Lesson: a merge before the release delta leaves the night's deploy refused until the verdicts land; run the delta at the integration head before handing the PR over, or say the deploy waits for it.

## 2026-11-02 · upgrade/devflow-7.3.1 — DevFlow v7.2 to v7.3.1, and its release delta reviews

- The upgrade in four steps: D-241 alone (`e147b71`), the owner's patch for `.claude/`, `.githooks/` and `.codex/` (`ae37759`), the agent half with 19 conflicts resolved keeping the project's rules (`bc5d9b8`), then `main` merged in (`7fad073`). `git merge` exports `GIT_REFLOG_ACTION` to its commit-msg hook, which broke a fixture's `git switch -`; `conformance/lib_record.py` now scrubs it.
- Tester: MINOR at `1a5fec0`. Every project rule goes red when its code is reverted; 51 faults, 44 killed by the range's tests, 5 closed by new tests, 2 equivalent. M3: v7.3's `test-prune-merged.py` squashed with no git identity and failed only in CI; fixed in `1a5fec0`.
- Security-Reviewer: MINOR at `1a5fec0`. The guard port was compared against v7.2's guard on 2,423 commands: every project rule still refuses. M14 and M15 (the guard: a `for` word with a blank, `.codex/` not refused) are #561, the owner's; M16 (`.deps-accept` routed to no review) is #562; R13 (`ci_green` without `-R`) is #563.
- Lesson: a merge in a hook-run commit carries git's own environment into the fixtures; scrub every variable git exports to hooks, not only the ones a session sets.

## 2026-11-02 · plan/run-1102 — the run plan for the open queue after the v7.3.1 upgrade

- Nine queued issues, all triaged: seven `fix-issue` bugs (#557, #554, #555, #556, #553, and #562, #563 from the upgrade's security delta) and two `work-issue` items (#551, #552); #561, the guard, is the owner's patch.
- The owner answered both `work-issue` items in one message: D-242 (#551: every start D-239 does not read refuses too, a started script's own starts stay residue) and D-243 (#552: a source silent for seven nights opens a GitHub issue; the workflow half is the owner's).
- The plan branch is cut from the upgrade's head (`1a5fec0`), so the run file is graded by v7.3.1's `run_check`; it merges after #559.
- The run starts in a new session after #559 merges, since the guard pin changed.
- Lesson: ask a `work-issue`'s decisions as one plain question with its default, not as five; the owner answers the default when the metaphor makes it clear.

## 2026-11-02 · fix/issue-557-xdist-loadgroup — the `serial` group holds under every `-n` run

- The release delta Tester's M1: `xdist_group("serial")` needs `--dist loadgroup`. check-fast already passes it (`PYTEST_PARALLEL`), but `make test`, the merge gate, and CI's `pytest -n auto` read only pyproject's options, so the group spread over four workers there.
- Red test: a small suite under the project's own pyproject with `-n 4` and no `PYTEST_ADDOPTS`; the eight marked cases ran on gw0 to gw3. A second test runs `--dist load` to show the measure can go red.
- Fix: `--dist loadgroup` in pyproject's `addopts`; a run with no `-n` ignores it (measured).
- Lesson: a flag set in one runner's environment holds only for that runner; put a test-suite promise in the suite's own config, where every runner reads it.

## 2026-11-02 · fix/issue-554-short-name-reads — the default branch by its full ref, in three more places

- #545 moved the deploy gate's policy readers to full refs; three short-name reads were left (the fixes-1101 review's M5 and R1, the release delta's M13). git resolves `origin/main` to `refs/tags/origin/main` first, and `main` to `refs/tags/main`.
- `scripts/deploy_hosted_engine.sh`: the tip check fetched `origin main` and compared HEAD with `git rev-parse origin/main`; a tag `origin/main` at an unmerged HEAD passed it. It now fetches into `refs/remotes/origin/main` explicitly and reads it with `show-ref --verify`.
- `conformance/test-commit-identity.py`: a tag `main` at HEAD emptied `base..HEAD`, so AI attribution on the branch passed; the base is now `refs/heads/main`, named `main` in its messages (its self-test case j reads the name).
- Makefile `closes`: `origin/HEAD` now through `show-ref --verify`, with a shape test over every Makefile line.
- The first red test for the deploy script passed for the wrong reason: the data-builder check refused first, and `origin/main` was in the output as git's ambiguity warning. The test now names the builder and asserts the tip check's own sentence.
- The guard half (refusing a tag that shadows a default-branch name, R3) is the owner's: it rides on #561's patch. `scripts/standup.sh` reads the same way, display only: #566.
- Lesson: a red test that asserts a word the output may carry for another reason is not red for the reason; make every other check pass first, and assert the refusing check's own sentence.

## 2026-11-02 · fix/issue-555-closure-ref — a closure branch counts through its record

- The fixes-1101 review's R2: `wave_check._wave_base` took a local `closure/m<N-1>` wherever it stood, so a branch a session made at the close's end moved the wave's start there and the close read an empty range. #548 had closed only the tag route.
- Fix: a closure branch (origin's or local) counts only through the closure record its history carries (`docs/closure-report-m<N-1>.md`, `docs/reviews/m<N-1>-tester.md` or `docs/reviews/m<N-1>-closure*.md`, the names this project's closures wrote), and the wave starts no later than the commit that last wrote it. Moving the branch past its record moves nothing; a wider range is the safe side.
- `test_wave_check_548.py`'s control made a closure branch with no record, the very shape #555 calls the bug; its fixture now writes an m1 Tester record first, and asserts the same base.
- Lesson: a branch name is a pointer anyone can move; anchor a range on a record the history wrote, not on where a ref stands.

## 2026-11-02 · fix/issue-556-deploy-check-d239-line — a D-239 pass prints its evidence

- The fixes-1101 rest review's R4: when D-239's check found nothing, `make deploy-check` printed nothing for it, so a PASS carried no sign the dispatched deploy workflows were read.
- Fix: one line on a pass, `workflows: <names> read, <n> run command(s), no start of a file without its name (D-239)`, or `no dispatched deploy workflow` when the brief dispatches none. On this tree: `nightly-hosted.yml read, 148 run command(s)`.
- The first count read 4 for a step of 2 commands: the gate reads the tree's copy and each protected base's, and they were identical. An identical copy is now read once, which also halves the work.
- `test_deploy_gate_base_policy.py` counted the verdict lines (`[None] * 3`); the new line is one more `None`, so both counts grew by one, each with a comment.
- The red test for "no dispatched workflow" committed a brief identical to the fixture's, which git refuses; it now asserts the fixture's brief dispatches nothing and checks as is.
- Lesson: a count printed as evidence is only evidence once a test pins it to a known input; the first measured number here was wrong.
- The Security-Reviewer (MINOR at `7f35a71`, `docs/reviews/fix-issue-556-security.md`): M1, a dispatched name no file answers to was printed as "read" -- now named apart as dispatched with no copy, with a test; R2, a missing read record stated "no dispatched deploy workflow" -- now says it is not recorded; R3, the test's control read a helper string -- it now reads the committed brief; R1, a CRLF copy counts twice, is #570.

## 2026-11-02 · fix/issue-562-deps-accept-review — a dependency waiver is a policy edit

- The v7.3.1 upgrade's security delta, M16: `.deps-accept` (the advisories `make deps` waives, "only the owner adds an entry") was a record to the deploy gate and routed to no review (v7.3 A20, the owner's trim), and the agent can write it, so an agent's waiver could reach a deploy unreviewed.
- Fix, triage's default: as `data/accepted-cuts.yaml` is (D-221 clause 4). `review_need.EXCEPTION_FILES` holds it, so a change to it is a security review in either mode; the deploy gate counts it as code. A test holds the path equal to the one `scripts/deps_accept.py` reads.
- `conformance/test-review-need-mode.py` had a v7.3 case pinning the old routing (`none`, `change class: record`); it now pins the new one. This diverges from upstream DevFlow on purpose; the guard half (refusing the agent's write) would be the owner's, and is not needed with this default.
- Lesson: an upstream trim can undo a project's own rule for a file of the same class; read each trimmed path against the project's exception list at the upgrade.
- The Security-Reviewer (MINOR at `c212fe1`, `docs/reviews/fix-issue-562-security.md`): M1, the file's own header and `scripts/deps_accept.py`'s docstring still said "the owner's merge is the review" -- both now name D-244; R2, no ADR recorded the override of upstream's trim -- D-244, in its own commit before the doc fix; R1, a waiver in the Makefile's `deps:` recipe or in `deps_accept.py` is no policy edit -- filed.

## 2026-11-02 · fix/issue-563-ci-green-repo — the deploy gate asks this repository's CI, by name

- The v7.3.1 upgrade's security delta, R13 (dormant): `ci_green` ran `gh run list` with no `-R`, so `GH_REPO`, `GH_HOST` or `gh repo set-default` could point it at another repository's CI; a green run there would let a test-and-CI change pass without re-opening the verdicts.
- Fix: `-R github.com/<owner>/<repo>` read from `origin`'s URL (https, ssh or scp form), and `GH_REPO` and `GH_HOST` dropped from `gh`'s environment. An origin that names no GitHub repository is not green, and `gh` is not asked: fail closed, so a test change counts as code.
- Red test: a `gh` stub that answers green only for `-R github.com/o/r`, with `GH_REPO=evil/other` and `GH_HOST` set.
- Two fixtures built repositories with no origin and now added one: `tests/unit/test_deploy_gate_731_tester.py` and DevFlow's `conformance/test-deploy-classes.py` (75 cases pass).
- Not covered: the issue's third remedy line ("check which tests the line names") is unclear without a brief that declares `Security-invariant tests:`; commented on #563.
- Lesson: a call that reads its target from the caller's environment is policy by another name; name the target from the repository itself and strip the variables that could rename it.
- The Security-Reviewer (MINOR at `73cd898`, `docs/reviews/fix-issue-563-security.md`): M1, no test refused a look-alike origin and the ssh form was untested -- seven look-alikes now refuse without asking `gh`, and `ssh://` is a positive case; R1, once `Security-invariant tests:` is declared the gate's own control tests would count as test-and-CI -- #573; R2, `gh`'s own config or proxy variables can reroute its call -- refused: it needs write access to the user's environment, not the repository, and every other check of the gate trusts that environment too.

## 2026-11-02 · fix/issue-553-d239-reader-shapes — D-239's run reader reads what the shell reads

- The fixes-1101 rest review's M1-M3 and the release delta Tester's descriptor class: nineteen planted shapes that start `scripts/*.sh` while `unnamed_starts` said nothing; three of them already refused.
- The reader stays stdlib only (the guard runs the gate as `python3 -I -S`, so PyYAML is not there): each shape is read as the shell or YAML reads it, and what it cannot place refuses (D-239, fail closed).
- M1: a shell comment is dropped before the value is split, quotes carried across lines, so an apostrophe, a trailing `\` or `<<` in it hides nothing.
- M2: a digit word right before a redirection is its descriptor (`2>&1`, `2>/dev/null bash`); a shell option cluster ending in `o`/`O` (Python's in `W`/`X`) takes the next word; each wrapper's valued options per its own syntax, and `timeout`'s duration after them; `BASH_ENV`/`ENV` set for a command, exported, or under `env:`, by a name the step does not write, refuses.
- M3: a quoted `run` key reads as the bare one; a quoted value is unquoted; a plain value continues on lines indented past its key; a flow mapping or a quote running past its line refuses.
- The wrapper table also feeds the deploy-command matcher, which read `timeout -k 5 60 fly deploy` as the program `60`; that matcher now sees the deploy.
- Lesson: a reader of another language's text must either parse it as that language does or refuse what it cannot; between the two lies a silent pass.
- The Security-Reviewer, round 1 BLOCKING at `c4a0ad1` (`docs/reviews/fix-issue-553-security.md`): three of the new readings refused less than the reader before them -- B1, the comment strip took a `#` inside `${...}`, `$'...'` or backticks; B2, the descriptor pop took the value before a redirection after whitespace (`timeout 60 >/dev/null x`); B3, `env -S` read as a valued option. The fix that closes the class: each run value is read both as before #553 and as now, and every start either finds refuses, so a new reading can only add refusals (the review's R2). Each finding also fixed in its own reading, with the review's every probe as a test: the comment strip skips `${`, `$(`, `$'` and backticks; `env -S` and `sudo -h` are no longer valued; YAML escapes are decoded in one pass with `\x`/`\u`; `-W`/`-X` take a value for Python only; `run :`, `? run`, tags and anchors, a folded value line by line, `BASH_ENV` in a flow mapping, `-oe` and `{fd}>` are read; `ENV` is no longer a startup file (only an interactive sh reads it) and a quoted value may carry a comment (M4).

## 2026-11-02 · fix/issue-566-standup-full-ref — the standup compares with the real default branch

- Found while fixing #554: `scripts/standup.sh` chose the decisions it compares by short name (`origin/HEAD origin/main ... main master`), and a tag of that name came first, so "ADRs awaiting the owner's merge" could list none. Display only; no gate reads it.
- Red: a tag `origin/HEAD` at the branch tip, and with no `origin/HEAD` a tag `origin/main`, each hid the branch's ADR.
- Fix: each candidate by its full ref through `show-ref --verify --hash`, then the decisions at that commit. `conformance/test-adr-status.py` and `test-standup.py` still pass; on this tree it lists D-244, which waits for the owner's merge.
- Lesson: every reader of the default branch is a reader of policy for someone; the display ones drift last because no gate fails on them.

## 2026-11-02 · fix/issue-568-loose-fixture — the forged-object fixtures stay loose

- `test_deploy_gate_493` and `_494` failed now and then with "the fixture's objects are loose", and passed alone. Measured cause, not load: `git commit` starts `git gc --auto`, which packs every loose object once `objects/17/` holds more than 6700/256 of them, and does it detached, in the background -- so a large fixture commit whose hashes cross the threshold is packed while the test reads it.
- Red: 40 blobs whose ids start `17`, then the `gc --auto` the commit would start, in the foreground: packed. A control shows a plain repository packs the same commit, so the test can go red.
- Fix: the shared `Repo` sets `gc.auto=0` and `maintenance.auto=false`; `test_deploy_gate_518`, which builds its own sha256 repository, passes both on its git calls.
- Lesson: a "flaky under load" test may be deterministic in a hidden input; measure what differs between a failing and a passing run (here, the hashes) before blaming the machine.

## 2026-11-02 · fix/issue-552-silent-source-notice — a source silent for 7 nights is named to the owner

- #552, D-243 (D-240 clause 3): a source whose last arrival (D-156) is 7 or more days old must reach the owner; until now it showed only where the owner ran `make test` on a fresh artifact.
- Fix, the refresh half: `silent_sources(last_ok, at)` in `app.workflows.refresh` (7 days, `SILENT_DAYS`), and the record's additive field `silent`, `{source: last arrival}`, on every kind of night. An unreadable stamp, or one more than a day ahead, is named: an arrival no one can date is never taken for a recent one.
- `scripts/silent_sources.py` (standard library, no network) prints the names, or with `--issue` the one issue as one line of JSON; a record with no readable `silent` exits 2, never "none silent".
- The workflow half is the owner's: `docs/proposals/nightly-silent-sources.md` carries the `make owner-bundle` patch (both workflow copies) and the one command. The issue is posted by a separate `notice` job, the only one with `issues: write`, so the refresh job's permissions stay as D-217 holds them; the step never fails the refresh job, so it never holds the deploy back.
- Red test: 8 days named, 6 not, on the rule and through `write_status` on published, unchanged, failed and refused nights; the script's two modes; 4 unreadable records refused.
- Lesson: a notice whose step can fail is a new way to stop the deploy; put it last, make it unable to fail the job, and give its write permission a job of its own.

## 2026-11-02 · fix/issue-551-d239-unread-starts — D-242: the starts D-239 left unread refuse too

- #551, the owner's ruling D-242 ("turn them all away", *translated*): D-239's mitigation named five classes the deploy gate did not read; the four with code now refuse every deploy while a dispatched deploy workflow holds one. The fifth, what a started script itself runs, stays residue.
- Red: 95 planted shapes refused nothing; 26 quiet shapes (`shell: bash`, `python -m pip`, `uv run` given a script by its name, a `make` target whose recipe names its file, a Makefile variable that expands to such a name) passed before and pass after.
- Clause 1: a `shell:` key that is not plain `bash` or `sh` -- a step's, or a workflow's or job's `defaults: run:`, block or flow -- and a `runs-on:` naming Windows or an expression (PowerShell is a Windows runner's default).
- Clause 2: a shell or interpreter with no file operand and no `<` naming one, `-`, or a shell's `-s` (a pipe, a here-document, a here-string). An absent operand counts only in the reading after #553: the one before it drops a plain value's continuation lines (`bash` on one line, its script's name on the next), which the #553 quiet test caught.
- Clause 3: `uv run`/`uvx`/`uv tool run`, `poetry run`, `npx`, and `deno run`/`bun run`, read as a command in turn past their options (an option the table does not know may take a value, so the word after it is read too); `make`'s targets, prerequisites and `$(MAKE)` calls, read from the Makefile in the tree and at each protected base (`-C`, `-f`, includes, `.DEFAULT_GOAL`, `VAR=` on the command line), each recipe line expanded and read as run text. What it cannot place -- a Makefile, include or target it cannot read, a variable defined twice, a `cd` or `working-directory:` before `make`, `--eval`, a non-POSIX `SHELL` -- refuses.
- Clause 4: every option D-239 stops reading at (`-c`, `-e`, `-p`, `--eval`, `--print`) now refuses, plus each interpreter's own (Python's `-Bc`, perl's and ruby's clusters, `-E`, php's `-r`, pwsh's `-Command`, `deno eval`).
- D-242's reading is a second function beside D-239's (`_d242_shapes`), whose findings are added to D-239's unchanged ones, so it can only refuse more. `make deploy-check` still reads 37 run commands in `nightly-hosted.yml` and finds none.
- Lesson: a rule that refuses on an absence (no operand) is only as good as the reader that might have dropped the word; key it to the reader that reads as the shell does, and keep presence rules on every reading.

## 2026-11-02 · fix/issue-561-guard-owner-patch — the guard's M14, M15 and #554's R3, as an owner bundle

- #561 is the owner's file (`.claude/hooks/bash_guard.py`), so the change was built on an export of `fe2542b`, outside any work tree, and handed over as `make owner-bundle`'s patch with one command; #554's R3 (a tag named like a default branch) rides in it.
- M14 took three tries. Returning "unknown" from the `for` binder for a blank-holding word, and leaving such a value unexpanded, each made the conformance corpus refuse less (2, then 5 misses) and were reverted. Splitting every unquoted word in place passed every corpus, and the security seat still found it BLOCKING: a quoted blank, zsh's unsplit `$k` and `export d=$v` read as split let `git -c $k"=a b" push origin main` through.
- The fix that holds: the split reading is judged in addition to the reading as written, on a snapshot of the guard's state, so it can only add a refusal -- the same construction as #553's reader. Round 2 MINOR; 945 judge calls and 213 probe commands, none refused at the base and allowed by the patch.
- Lesson: a control's corpus passing is not "refuses no less"; any new reading of untrusted text goes in beside the old one, never in its place, and a differential against the base proves it.

## 2026-11-03 · integration/run-1102 — run 1102 closed: twelve rows stacked, one stop for the owner's guard bundle

- Every planned issue is stacked (#557, #554, #555, #556, #562, #563, #553, #566, #568, #552, #551) and #561 is a reviewed owner bundle (a `control-change` stop); #566 and #568 were found inside the run and joined its queue.
- Security review caught two fixes that refused less than the code they replaced: #553's first reader (BLOCKING: a comment strip, a descriptor pop and `env -S`) and #561's first guard split (BLOCKING: a quoted blank, zsh, `export`). Both now read the new way in addition to the old one, so a new reading can only add a refusal; differentials over 251, 486 and 945 inputs found none refusing less.
- The release delta at the integration head: Tester MINOR (67 faults, 21 new tests) and Security MINOR, both at `0238db5`; `make deploy-check` passes, so the merge does not stop the nightly.
- Nine low follow-ups came from the run's own reviews; they are the next run, not this one.
- Lesson: when a control learns to read more, the old reading stays beside the new one; the only safe change to a refusing reader is one that cannot refuse less, and a differential against the base is how to show it.

## 2026-11-04 · fix/issue-588-long-param-id — a 200,000-character parametrize id turned CI red on Linux only

- The integration PR #564 went red in CI (`test` on py3.12 and py3.14) after the release delta Tester at `0238db5` added a case parametrized with `"[" * 200000` and no id. pytest puts the node id in `PYTEST_CURRENT_TEST`; the test's subprocess inherits it, and Linux `execve` refuses any string above `MAX_ARG_STRLEN` (131,072 bytes). The Mac has no per-string limit, so `make check-fast` and the pre-push gate stayed green.
- Red first (`5557acb`): a test that collects that file's node ids and fails on any too long for a Linux environment string. The fix is explicit `ids=` on the parametrize; test-only, the script under test is unchanged. Across `tests` and `conformance` the longest node id is now 426 characters.
- Lesson: a green local gate on macOS does not prove a Linux CI green; a parametrize input that is large must carry an explicit id, or the input itself becomes the node id.

## 2026-11-04 · review/release-1104 — the release delta for #588, so the hosted engine can deploy for the owner's testing

- #564 merged with #588's two test files after the reviewed head `0238db5`, so `make deploy-check` failed and the nightly could not deploy. The owner chose to run the reviews once, at the deploy, instead of per fix.
- Tester PASS at `0c76d5c`. The ids-only change drops no case, and the red test was red at `5557acb` and green at `a937ff9`. Security: this round passes with nothing new, and the file stays MINOR for M14/M15, which #561's bundle closes. The run file's policy-edit signal was read as data.
- The Tester's seat could not commit from `.claude/worktrees/`: the commit hook's guard tests refuse there. Its staged verdict was committed from a worktree under the scratchpad.
- Lesson: a seat's worktree goes outside `.claude/`, or its commit hook cannot run; and a run file that claims "deploy-check passes" is true only at the head it names.

## 2026-11-04 · enhancement/testflight-pla-note — build 7 was blocked by an unaccepted Apple agreement

- The owner deployed `e724cce` (nightly by hand, `/health` = `release-e724cce`, 0.2.0) and uploaded build 7 to TestFlight. Signing was blocked until the Program License Agreement updated on 2026-10-29 was accepted at developer.apple.com/account.
- `docs/release-testflight.md` §3 now names the symptom ("PLA Update available") and the fix.
- Two review worktrees left under `.claude/worktrees/` (one with its own `.venv`) turned `make check-fast`'s records leg red: conformance scans them. The guard rightly refused to discard their staged verdicts, so the owner removed them. Seats now get a worktree under the scratchpad.
- Lesson: an outside account step that blocks a release goes in the release runbook the day it is met; a reviewer's worktree belongs outside the repository tree.

## 2026-11-04 · fix/issue-587-prune-full-ref — prune_merged reads the default branch by its full ref

- R14 of run 1102's release delta: `scripts/prune_merged.py` gave `origin/main` to `merge-base` by short name, where a tag `origin/main` wins. The red test needed `origin/HEAD` absent: git 2.48+ makes it on fetch, and with it `symbolic-ref --short` already disambiguates. With `remote.origin.followRemoteHEAD=never`, a tag at an unmerged branch's tip got that branch deleted while a stacked child was checked out.
- The fix reads each candidate with `show-ref --verify` and compares by commit; the branch is read as `refs/heads/<name>`.
- Lesson: the reachable shape of a name-shadowing bug depends on the git version's own defaults; the red test pins the configuration it needs.

## 2026-11-04 · fix/issue-570-crlf-count — the D-239 evidence line counts a CRLF workflow's commands once

- R1 of the #556 security review: the tree's copy of a workflow is read as text (line endings normalised) and a base's from its blob (kept), so a CRLF workflow's copies differ and the count ran twice: one command read `2 run command(s)`.
- Every distinct copy is still read for findings; the count skips a copy whose text, with `\r\n` read as `\n`, was counted already. Evidence wording only: what the gate refuses is unchanged.
- Lesson: two readers of one file that decode it differently make "distinct copies" a property of the reader, not of the file.

## 2026-11-04 · fix/issue-572-waiver-policy — a waiver written into the deps recipe or its reader is a policy edit

- R1 of the #562 security review: `--ignore-vuln` added to the Makefile's `deps:` recipe, or a change to `scripts/deps_accept.py`, named no policy token, so light mode routed it to no review although D-244 makes a waiver policy.
- `deps_accept` and `ignore-vuln` join `POLICY_TOKENS`: a changed Makefile line or a gate script naming either is a security review in either mode. A red test for each, and a control that an unrelated Makefile target stays unrouted.
- Lesson: an exception file guarded by path is only half the class; every other place that can say the same waiver needs the same routing.

## 2026-11-04 · fix/issue-573-policy-tests — a policy module's test is code to the deploy gate whatever the invariant line says

- R1 of the #563 security review, latent: once the brief writes `Security-invariant tests:`, a test the line does not name counts as test-and-CI, so a change to the gate's own control tests would re-open no verdict while CI is green.
- `change_class` now treats a test whose file name names a policy module (`deploy_gate`, `review_need`, `brief_fields`, `_` or `-`) as code. The module list moved into `deploy_gate` and `review_need` imports it, so the two cannot drift; a test holds them equal.
- Lesson: a classification an owner can widen by writing one line must keep the gate's own tests out of the widening.

## 2026-11-04 · fix/issue-576-reader-residue — what the #553 review left in D-239's reader

- M5: a double-quoted `run:` value's decoded `\n` is now a line break, not a blank shlex skips. R1: a run value that writes `BASH_ENV` into `$GITHUB_ENV` refuses. R3: `_runs_deploy` reads a blank-holding word (`env -S "fly deploy"`) as its words and tries the command from every word, since a redirection cuts the split line. R4: `bash -oc pipefail '<cmd>'` reads the first operand after `-o`'s value, beside the old word after `-c`. R5: a folded value's commands are counted once, by its last (joined) reading.
- `perl -X` and `ruby -W` already refuse on main (D-242's reading); they stay as regression cases.
- The first red commit's R3 case was red for the wrong reason: it rewrote a brief the fixture already held, so the commit failed. A second `test:` commit fixed it, checked red against the old gate (`0 == 2`) before the fix.
- Every new reading sits beside the old one, so it only adds a finding; the real nightly still reads 37 commands with no finding.
- Lesson: check *why* a new test is red before committing it; a fixture error is red too.

## 2026-11-05 · fix/issue-583-make-refused — a deploy workflow that runs make refuses (D-245), and so do the rest of #583's unread starts

- The owner ruled to refuse `make` rather than patch the Makefile reader through #583's eleven gaps (D-245, superseding D-242 clause 3's `make` half). The reader, about 570 lines, is deleted. `make`/`gmake` now refuse by name, so do stdin by path, `sudo -s`/`-i` and `busybox <shell>`, an interpreter's code option anywhere before `-m`/`--`, an expansion in a runner's option value, a runner started as a Python module, and the runners outside D-242's list.
- D-242's seven "a named recipe passes" cases became refused cases, a tightening the ruling asked for.
- The first reading of clause 3 refused the real nightly: `python -m pip install -e .` held `-e`. The scan now stops at Python's `-m`; `test_the_real_nightly_workflow_stays_quiet` caught it before a commit.
- `wave-check-all` refused the first branch: D-245 had landed in the same commit as its test, after a docs commit the hook stopped. The unpushed branch was rebuilt in order: the ADR, the red tests, then the fix.
- Lesson: a test of the real workflow is the guard against a refusal widened too far, and a decision commit must stand alone before the code it governs.

## 2026-11-05 · fix/issue-580-notice-bundle — the silent-sources bundle rebuilt from its security review

- The workflow is the owner's, so the fix is the proposal: `docs/proposals/nightly-silent-sources.md` now carries patch `9d89f61f...`. M1: the refresh job's silent step is `continue-on-error`, so it cannot skip the deploy. M3: the header names three jobs. R2: the notice job fixes the title and every other field, and takes only the body out of the script's JSON (`jq -r '.body'`, `--body-file`).
- M2's claims (only `notice` writes issues, only on main, no checkout and no action) are held by `tests/unit/test_nightly_notice_580.py`. It applies the proposal's patch to a scratch copy until the installed workflow holds the job, so it never reads nothing.
- The deploy gate's readers find no unnamed start in the patched workflow. The owner row moved to the new sha; the apply owes the security verdict, which the release review before v1 writes.
- Lesson: a test of a change the agent may not make can still run against the change, by applying the proposed patch to a scratch copy.

## 2026-11-05 · fix/issue-582-guard-bundle — #582's guard follow-ups as one bundle with #561's, and a differential test

- The guard is the owner's, so #561's reviewed bundle (`4a1a5ac2`, not yet applied) and #582's M1 go out as one patch, `b233e259...`, built on an export of main with #561's applied. M1 refuses a default-branch-named tag by a brace expansion (`git tag {main,HEAD}`), a pattern refspec from outside `refs/tags/` into it (`refs/heads/*:refs/tags/*`), and a direct write of `.git/refs/tags/main` (the `.git` write rule, so `cp` and `tee` too). `git fetch --tags` and `refs/tags/*:refs/tags/*` stay allowed.
- R2 is `tests/unit/test_bash_guard_never_refuses_less.py`: the protected base's guard and this tree's judge every command literal in the guard's corpora (1605), as the hook does, and a command the base refuses and the head allows fails. Run against the bundle's guard, it found none.
- M3 (the split reading refuses some correct quoted-blank commands) is refused in a sentence on the issue: it errs toward refusing, and narrowing it is exactly the change R2 exists to catch.
- Lesson: when the owner holds two pending bundles for one file, ship one patch that carries both, so the owner applies, re-pins and restarts once.

## 2026-11-05 · fix/issue-593-gc-race — #568's control test raced git's background gc

- PR #592's CI failed once on py3.12, in `test_loose_fixture_568.py`'s control: its `git commit` ran `gc --auto` detached, the test's foreground `gc --auto` found that gc's lock and skipped, and the assertion read `objects/pack/` before the background gc wrote the pack. It is the race #568 removed from the fixtures, left in the control.
- Every git call in the control now passes `gc.autoDetach=false`. A race has no deterministic red: the CI failure is the red, and the fixed run is the green.
- Lesson: a control that shows a race can go red must not itself race; fix the race wherever its trigger is, not only where it was first seen.

## 2026-11-06 · release/v1.0.0 — run v100: v1.0.0's release review once, and its record

- The owner's night run (D-246): the Tester, then Security, once, over everything since the last reviewed heads, and both owner bundles. The Tester PASSed the round, then two deltas: the version bump (1.0.0, build 8) and M20. Security came out MINOR: a differential over 19,154 strings found nothing refusing or routing less.
- Security's M20 was real: the nightly bundle's own `continue-on-error` would have turned the owner's PR red, because the shape test banned it anywhere. Red test, then the ban narrowed to the refresh job's `silent` step. Both seats re-verified it, with seven mutations still failing. R15: `owner_bundle.py` reads only the first `Reviewed patch` line in a file, so bundle `9d89f61f` got its own verdict file.
- M17-M19 are noted in the verdict and not filed, by the owner's rule. No issue was opened in the run.
- Found while writing the owner's order: the deploy gate does not exempt a reviewed owner bundle, so the owner deploys v1.0.0 first, applies the bundles after, and a delta review then confirms the merged bytes.
- Lesson: one review at the release, with low findings noted and not filed, ended the queue growing on itself; and a bundle's own tests must run against the bundle before the owner applies it.

## 2026-11-06 · fix/video-respelling-1105 — v1.0.0's first deploy refused on LMArena's video re-spelling (D-247)

- The owner's v1.0.0 night (run 42171802970) refused before the deploy: the image_to_video and text_to_video boards would lose 14 and 16 of 48 rows (D-159). Measured as the owner asked, the read side first: each board's `latest` split is exactly 50 rows (`num_rows_total: 50`), all published 2026-11-05. The 01:44 night read the 2026-09-22 snapshot, 48 each. The read is whole, so this is no reader bug.
- No model left. LMArena moved both boards from slugs to display names, and every one of the 47 old names has its new spelling. 14 and 16 of them derive a new model id (a dropped `v`, an added `Luma`, a dropped `i2v`/`t2v`, `HunyuanVideo`), so the guard read them as lost. A cut would drop those models' history; D-228's re-spelling keeps each row as the model it was, under a cut's terms (D-247, until 2026-12-06).
- Red→green on the real data: the 01:44 state with the CI's own refresh, run locally, refused exactly as the night did (exit 3, 14 and 16 of 48). With the entry it published (`c2230c86`, the same candidate digest as CI's), and the largest board change dropped to 1 of 11.
- The entry is code to the deploy gate, so the PR carries a Tester and Security delta; otherwise the merge would move the refusal from the data guard to the deploy gate.
- Lesson: a board guard that fires on a whole snapshot's change is answered row by row. Measure the read, then the names, and only then choose cut, re-spelling or fix.

## 2026-11-06 · fix/retire-d247-inv10 — D-247's entries retired, INV-10 names the second writer, and the delta over the owner's two bundles

- v1.0.0 went live (run 42206427322, `release-756fcb3`), and that night published LMArena's 2026-11-05 video names, so D-247's two re-spelling entries were inert. They are retired (D-247 clause 2), and the test that pinned them now pins none, red first. Past 2026-12-06 they would have refused every night (the security delta's R17).
- The owner merged both bundles: #599 (nightly notice `9d89f61f`, D-243) and #600 (guard `b233e259`, #561 and #582). The #580 bundle had not updated INV-10's test, so the owner added the notice job to `WRITERS` in their own commit (`d8710b5`); `docs/security-invariants.md` INV-10 now says two writers are by design.
- The same delta review covers the merged bundle bytes against the reviewed patches, `d8710b5`, INV-10's text and this retirement, so `make deploy-check` passes again before tonight's night.
- Lesson: a bundle that adds a workflow writer must carry the invariant test's allowlist with it; the review read the patch, not the invariant it touched.

## 2026-11-08 · enhancement/appstore-privacy — the App Store privacy policy at the engine's /privacy, no request log (D-248)

- The App Store submission needs a privacy policy URL. The owner ruled it lives on the engine (`/privacy`, a sixth declared route, a static page with a no-script CSP), the image starts uvicorn with `--no-access-log` so "no log of who asked" holds, and v1 keeps word matching where the device has no Apple Intelligence.
- Writing the page against the code, not memory, found a store the session's notes had missed: the app keeps the questions it could not answer on the device (REQ-GAP-001, 200 entries, file-protected, out of backups). The page and D-248's context name it; "Data Not Collected" still holds, since nothing leaves the device.
- The Tester's delta found three wording-level gaps (an unnamed `/v1/categories` request, a limiter that "forgets" while its key stays until the table fills, an unheld CSP); worked red→green before the security delta, because a privacy policy is a claim to App Review and to readers.
- The four unlicensed-source question went to the owner's own review and four permission emails; METR, the only board of `long-tasks`, stays until its reply (removing it removes the surface).
- Lesson: a policy page is a test of the code's data flows; derive every sentence from a file:line, and the one store nobody remembered shows up.

## 2026-11-10 · enhancement/remove-metr — METR's time horizons and the long-tasks surface leave the app before the App Store submission (D-249)

- None of the four permission emails of 2026-11-07 drew an answer, and METR's page reserves all rights, so the owner ruled it out (Golden Rule 1). `long-tasks` had no other board, so the surface left with it: engine, families (D-188's table), the iOS router and Language, the router probes; `/v1` now refuses `task=long-tasks`.
- The credit and attribution are deleted, not retired: an artifact still holding METR's rows is refused at boot rather than credited.
- The live artifact the older release built holds METR's rows until a night publishes a new one, so removal is not only a code delete: `board_tables.REMOVED_SOURCES` names the source, the public copy drops its rows, and the refresh record forgets its last arrival so D-243's notice does not name it silent from the eighth night.
- The local `advisor.db` held 26 METR rows the new code refused ("metric 'minutes' has no declared direction"); backed up to the session's scratchpad and the rows deleted, the same state the next built artifact has.
- Lesson: removing a source is a data migration as well as a code delete; ask what the live artifact, the public copy and the run record still hold, and test each.

## 2026-11-10 · enhancement/follow-releases — LiveBench and DeepSWE follow the release their site names each night (D-250)

- The owner asked for every source to stay current. Three were pinned: LiveBench (2026-10-14), DeepSWE (`v1.1`) and ARC-AGI-2 (a committed derivation). Reading LiveBench's page script showed two newer releases already out (2026-10-25, 2026-11-06), so the app was two behind without anyone being told.
- Each site names its current data on its own page, so the clients now read that page each night and take the newest release, never older than the last one read by hand; a page that names none fails the source and the refresh carries the last good rows (D-156, D-243).
- The newer LiveBench releases weight the overall (`_overall_weights`), which the parser refused; it now computes the page's weighted mean, checked against the site's own release note (84.88 against "84.9"). The newest release ranks 33 models, against 49 in the pinned one.
- ARC-AGI-2 stays pinned: its derivation reads about 4,300 files, and the weekly contract test already fails when its dataset moves.
- Lesson: a pinned source goes stale without anyone being told; follow the release the publisher's own page names, and have the parser refuse an unknown format so the night is carried, not wrong.

## 2026-11-11 · fix/issue-605-accept-growth — an addition the owner accepted, name by name, is not growth (D-251)

- The hosted night of 2026-11-11 refused (run 42938869001). Terminal-Bench 4.0, `computer-use`'s own board, took 10 names the served artifact never held: a batch of submission files its publisher merged at once. Every night would refuse the same way, and D-249's METR removal could not deploy.
- `data/accepted-cuts.yaml` could excuse a loss (D-220) or a re-spelling (D-228), never growth. It now has an `additions` list under a cut's terms (ADR, reason, `until:` at most 30 days out). A listed name's new rows leave the growth count on that board alone, and on a surface's own board its model leaves the ranked count too. A model is excused only when every name it has on the board is listed (#478), and rows the served board holds are never touched, so an addition cannot hide a loss.
- The entry names the 10 raw names, measured against the served state of 2026-11-10 (run 42751550585's `hosted-state`), until 2026-11-25. The 11th new row is a second `glm-5.3-flash` submission (1 of 32), which the guard passes as ordinary growth.
- Proof on real data: the real `python -m app.workflows.refresh --fetch-epoch` on a copy of that served state, with this code, published. 19 surfaces answer (`long-tasks` gone), Terminal-Bench 32 rows, every source fetched, and the largest board change was 1 of 12.
- Lesson: a guard that says "published by hand" needs the hand's path written down before the first night it fires. Otherwise the refusal blocks every release behind it.

## 2026-11-11 · fix/issue-605-security-m25-m26 — an accepted addition is one row, and never stands in for a loss

- The release security delta of run golive-1111 (`docs/reviews/release-security.md`, M25, M26) found two ways the D-251 exception excused more than the owner looked at.
- M25: `added` took the listed models out of the growth count, but not out of `surfaces` and `eligible`, the only counts the loss guards read. So 7 of 12 served models leaving the ranking published when 5 listed models arrived.
- M26: one listed name excused every row it arrived under, so a flood of 40 rows under one name published.
- Fix: the serving summary keeps the ids each budget offers, so `added` takes the accepted arrivals out of all three counts. A listed name now excuses one row.
- Red tests first: 4 red, then 43 green. The real refresh on the served copy of 2026-11-10 still publishes. D-251's text now names the board the file names, `computer-use` (R28).
- Lesson: an exception to a guard has to be subtracted from every count that guard family reads, not only from the one that refused.

## 2026-11-12 · integration/run-golive-1111 — run golive-1111: the go-live night, one PR (D-251, D-252)

- The owner asked on the evening of 2026-11-11 (*translated*): "let's set up a night run, we finish everything tonight and go live tomorrow morning". Six questions were asked once, and every answer took its default (D-251, D-252).
- The night of 2026-11-11 had refused, so nothing merged after 2026-11-10 could deploy, METR's removal included. #605's fix makes the night publish again, measured by the real refresh on a copy of the served state.
- The release review ran once, at the integration head.
  - The Tester's delta found two untested judgements and closed them with its own tests.
  - The Security-Reviewer's delta found M25 and M26 in the new exception, fixed red→green the same night and re-verified PASS by the same seat; the Tester's delta of the fix PASSed. `make deploy-check` PASS at `946a89e`.
- The release (#610) carries the version and build 9, the App Store listing in English and Turkish, the owner's four go-live rows, and the release record. #611 retires D-251's entry before it expires.
- Lesson: when a night is refused, measure the source the guard names before anything else. One fetch and one parse showed a genuine upstream batch, so the decision the owner had to make was clear in minutes.

## 2026-11-16 · fix/issue-614-listing-screenshots — the listing names its screenshots; the go-live rows are done (#614)

- The owner reported *(translated)* that build 9 was uploaded, the listing (EN + TR) filled, and 1.1.0 submitted for review. The four go-live morning rows in `docs/owner-actions.md` are marked done.
- `docs/app-store-listing.md` had no word on screenshots. App Store Connect refused the 1320 × 2868 captures and took them resized to 1206 × 2622. The capture ran only with the simulator booted first and `,OS=26.5` in the destination. The new Screenshots section records the size, the sets and the three commands.
- Documentation only: no test, as `/fix-issue` allows for a change with no behaviour.
- Lesson: when the owner finishes a manual step and reports the workaround that made it work, write it into the doc for that step the same day. The next version needs it, and the build folder it lives in is gitignored.

## 2026-11-16 · enhancement/issue-613-submission-boards — Terminal-Bench 4.0's arrivals publish without a ruling per batch (D-253; #613, #611, #614, #616)

- The three nights after the go-live, 2026-11-13 to 11-15, refused. Terminal-Bench 4.0 took 13 more submissions in four days, with every served row kept. Priced newcomers had moved the median price by 30% while no price changed, and D-251's listed additions did not reach the median guard. The owner chose the permanent fix over another name list.
- D-253:
  - a named submission board's arrivals are computed and set aside as listed additions are: one row a name, out of the loss counts;
  - this holds only while every served row is kept and the arrivals are at most half the board;
  - no addition moves the median.
- Red first (19 tests). The real refresh on the served copy of 2026-11-12 publishes, its record admitting the 13 names. D-251's entry is retired (#611).
- Riding on it: the listing's screenshots and the done go-live rows (#614), and the `opentelemetry-api` CVE, which turned the gate red mid-change (#616). For that, the one pin moved, not a full `make lock`, which would also have moved fastapi on the serving image.
- The gate caught an ADR first written in the code commit, before the commit was pushed. It was split: the decision first, then the code.
- The security review found that a linked name's spelling key excused unlinked twins, so the cap counted fewer rows than were new (B1, BLOCKING). Now a linked spelling excuses linked rows only, and the cap reads every new row, excused or not. Red first (3 of 8 new tests).
- Lesson: a growth guard calibrated on boards that do not move needs a way to learn that a board grows. Otherwise every batch becomes an owner ruling, and every refused night makes the next one harder to pass.

## 2026-11-16 · release/v1.1.0-delta-1116 — the release verdicts' delta over #617 (946a89e..e24838e), so the night deploys D-253
- #617 merged as `e24838e`. The owner ran the hosted night by hand (run 43878396483): the refresh published, and `deploy-check` refused the deploy, since 7 files had changed after both release verdicts' reviewed head `946a89e` (D-217).
- The release Tester's delta: PASS. 22 mutants of `refresh.py`, all red; a real refresh on the served copy of 2026-11-12 published with `admitted_count` 13.
- The release Security-Reviewer's delta, at the same head: MINOR. The night's own artifact replayed under this head's guards; the serve lock moves `opentelemetry-api` only, its hashes matching PyPI. M27 filed as #623.
- Both reviewers found the hosted artifact serving two Qwen models under raw ids, older than this range: #624.
- `make deploy-check` PASS on this branch.
- Lesson: a merge that changes code past the release verdicts' reviewed head owes `/going-live`'s delta before any night deploys. Name that step beside the merge command in the owner's list, never only after the night refuses.

## 2026-11-24 · fix/issue-624-qwen-display-names — nine models the hosted artifact served under their id, named (#624)
- The hosted artifact of 2026-11-24 (run 45333569828) served `qwen3.5-4b` and `qwen3.7-flash` under their raw id: Epoch's boards give only the id.
- Red first, from the source's own spellings (`qwen3.5-4b_none`, `qwen3.7-flash`). With those two named, the same artifact test's next assertion was red too: seven more models served under a lower-case spelling of their id (three Doubao Seed snapshots, `gpt-5.3-codex`, Ember 1, Muse Ember 1.0, Nemotron 3.5 Super VL). They are the issue's reported symptom, the test red on the hosted artifact, so they are fixed here, red first in a commit of their own.
- Each name follows the table's nearest precedent (`qwen3.5-flash`, `gpt-5.2-codex`, `muse-wonder1.0`, `command-a03-2025`'s bracketed date). The display-name tests pass on the 2026-11-24 artifact. A changed name never refuses a night (`display_changes`, D-173).
- `ModelFamilies.swift` regenerated: the phone's family words gain `ember`. It reaches the phone only with a new build.
- review-need: none.
- Lesson: when a test stops at its first failing assertion, run it again on the same data after the fix. One red assertion can hide the next, and the reported symptom is the test being red, not the one line it printed.

## 2026-11-24 · release/v1.1.0-delta-1124 — the release verdicts' delta over #626 (e24838e..9ce8ede), D-254, and the owner's App Store rows
- Stacked on #626 (#624, nine display names), so that #626's merge and this one leave `deploy-check` passing and the night deploys once.
- The release Tester's delta: PASS. Red to green per commit; on the 2026-11-24 hosted artifact the whole suite passes (5697), the artifact test red at `e24838e` and green at `9ce8ede`.
- The release Security-Reviewer's delta: PASS. The artifact replayed under this head differs from the served one by the nine names only, and no guard refuses them. R33 and R34, both LOW, filed as #627.
- D-254: mainland China left out of the App Store territories (Apple's Security Assessment and AIGC filing). The listing says so. The owner's 2026-11-08 and 2026-11-10 rows are done, and so are the App Store Connect steps. iOS 1.1.0 is in App Review, not on the store.
- The Tester's seat ran in a worktree under `.claude/worktrees/`. The conformance scan read that tree and refused every commit in the main checkout until it left, and the seat's own commit failed there too. The Security seat ran in a worktree under the temp directory and committed cleanly.
- `make deploy-check` PASS on this branch.
- Lesson: start a review seat's worktree outside the repository, never with the agent tool's in-repo worktree isolation. A tree nested in the checkout is scanned as the checkout's own files.

## 2026-11-25 · fix/issue-623-inv-52-54-exceptions — INV-52 and INV-54 name D-251's and D-253's exceptions; D-255
- #623 (the 2026-11-16 security delta's M27): the two growth-guard rows said every new name counts, while D-251's listed additions and D-253's computed arrivals set names aside. The INV-cited tests ran on other surfaces, so the list's own gate could not see it.
- Red at `15e015f` (`test_the_growth_guard_rows_name_their_exceptions`), green at `35b41e2`: each row names both ADRs, states their terms and cites ten of their tests.
- D-255, the owner's ruling: no new iOS build while 1.1.0 (9) is in App Review; app-side changes (#626's `ember`, #615, #627) wait for 1.2. The 2026-11-24 merge row is done (night 45568359207 deployed `d78924a`); a new open row watches App Review and Apple's answer to the owner's support case.
- review-need: see the PR body.
- Lesson: a list held by a test of its own shape cannot see an ADR that carves an exception into one of its rows. The exception's ADR names the row it amends, or the row drifts silently.

## 2026-11-25 · fix/issue-612-tb4-null-model-name — a TB 4.0 submission with a null model_name is named by its label
- #612: TB 4.0's submission file for DeepSeek V4.1 Flash 1017 (2026-10-31) and its regrade carry `source_filter.model_name: null`; the parser skipped both, so `computer-use`'s board missed DeepSeek V4.1 Flash 1017 (40%).
- Red at `1ec3a78`, green at the fix: when `model_name` is null, `metadata.model_display.label` names the row; a missing, empty or non-string label still skips it. The label and the OpenRouter slug derive the same id (`deepseek-v4.1-flash1017`).
- The live contract (`tests/integration/test_scores_contract.py`) asked `skipped == 0`, but `skipped` also counts a model's weaker rerun: on 2026-11-25 the board held 75 files, 2 nameless and 21 superseded regrades. It now parses each file alone and names any file the parser cannot read; run live, it passes.
- Lesson: a contract that asserts a count read it for one meaning; when the source starts producing the other kind (regrades), the count goes red for a reason that is not a defect. Assert the property, not the tally.

## 2026-11-25 · fix/issue-633-table-frozen — the subscription plan table is frozen (D-256)
- #633: the plan table's thirty-day window closed again, and seven of its ten prices needed the owner's browser. No user sees a plan: the public artifact deletes them (`src/app/workflows/public.py:42-47`), and no `/v1` route or app screen reads one.
- The owner froze the table (D-256). Red at the test commit (`tests/unit/test_plans_frozen.py`), green at the fix: a top-level `frozen:` date in `data/plans.yaml` and `data/rosters.yaml` makes both staleness CLIs warn and exit 0, so CI's `plan-staleness` turns green with no workflow change. `recommend --subscription` prints `plan data frozen on <date>, not current (D-256)` first, on stderr.
- That day's re-verification was dropped, not applied, and #633-#637 close as not planned. REQ-SUB-004 is superseded. AGENTS.md carries the owner's data rule: the owner is never asked to verify data.
- Lesson: a verification clock on data no user sees turns every PR red each month and buys nothing. Ask first where the data surfaces; only then decide whether it needs a clock at all.

## 2026-11-26 · enhancement/issue-639-process-light — a lighter process (D-257)
- #639: the owner ruled the process too heavy. Per-change reviews were already rare in light mode; the cost was the deploy deltas that every test change owed, an ADR per choice, an issue per LOW finding, and a long final report.
- D-257 first, then two red tests and their fixes: the deploy gate derives the security-invariant tests from `docs/security-invariants.md` (the brief's line names it), so any other test re-opens no deploy verdict, CI green or not, and a base whose register cites nothing fails closed; a findings table may answer a LOW finding `later` when `docs/later.md` holds its row.
- The rule text follows: reviews for user-facing code only, ADRs for costly decisions, a user-visible finding is at least MEDIUM, scope limited until App Review, a report of ten lines. #619, #622 and #629 move to `docs/later.md`; #620 and #631 are MEDIUM. The skill and agent texts follow as the owner's bundle.
- Reviewed once under the old rules: the release Tester (PASS, L17-L22) and the Security-Reviewer (MINOR, M30-M33, then PASS on re-verify). M30: a change could switch the register form on by naming it on its own brief line, now only the bases do. M31: a conftest, fixture or a test module a cited test imports was a record, now code (71 files). M32: `later` took a BLOCKING or non-LOW row, now refused.
- Lesson: relaxing a control needs the one case it caught; here a test-only commit once widened INV-10, so the invariant tests stay code while the rest go.

## 2026-11-28 · enhancement/issue-639-claude-bundle — the D-257 `.claude/` bundle
- The skill and agent texts follow D-257: LOW findings no user can see go to `docs/later.md` (`later`), a user-visible one is at least MEDIUM, an ADR only for a decision expensive to reverse, a ten-line report, and the deploy delta owed for what the gate counts as code.
- Nine files, 14 edits; the owner applies the patch (`owner_bundle.py apply`), since the agent may not write `.claude/`.
- The Security-Reviewer read the patch: MINOR (M1: the delta wording was looser than `change_class`; M2: the report rule lost "every red check"), then PASS on the rebuilt patch.
- `.claude/` is code to the deploy gate, so both deploy deltas run on this branch after the apply, before the merge; otherwise every night's deploy stops.
- Lesson: a prose rule that describes a gate must say what the gate does, not what the ADR meant; let the gate's own check (`make deploy-check`) decide in the text.

## 2026-12-12 · enhancement/issue-642-score-only-models — a new model reaches the app with no rule and no price (D-258)
- #642: a model no curated rule matched registered only with a price AND a score (D-157 clause 2), so 435 models with scores dropped silently, new releases among them; a priced board also hid an unpriced model's rows.
- D-258: a rule-less model registers from a score alone when it is young: a release date from Epoch's `model_metadata.csv` or models.dev within 365 days, or, undated, every board name first seen after the backlog night (`name_history`, carried from the live artifact). Non-models stay out by the sources' flags and four name words; date, version, quantization, host, maker and single-size affixes join; unpriced rows stand on priced boards in `unpriced_models`; every dropped name carries its reason.
- The first dry run (2026-11-30 state) added 213 models; the owner refused it: the row-date window admitted Vicuna (Arena dates every row with its board's publish date), non-models, and affixed duplicates. The second, on 2026-12-11's data, added 18, none released before 2025-12; the owner accepted it.
- `relinked` relaxes the board guards for a row that gains its link (watch-list row). #644 (filelock advisories that refused every push) fixed here; #645 (Arena first-listing dates, name_history durability) and #646 (models.dev dropped ai21) filed.
- Lesson: a date on a row is the board's date, not the model's. Before a rule reads a date as an age, check what the source stamps it with on an old entry.

## 2026-12-14 · fix/issue-649-stale-primary-board — a family whose primary board has stopped is led by a fresher one (D-259)
- #649: the app answered "coding" with Claude Opus 4.7. `coding`'s primary, `swebench`, stopped at 2026-02-26 (its own site and data file end there); Epoch's SWE-bench copy at 2026-06-25, Aider at 2025-10-03. Only `arena_text_coding` (2026-11-22) is fresh, and the phone's list needs 2 of 4 boards, so no model released since spring could enter.
- D-259: a primary whose newest evidence is more than 90 days old gives way to its family's first fresh board, in the declared order, and stands second (`stale_primary` on `/v1/categories`). One constant, no board names. On today's artifact it moves `coding` (to `arena_text_coding`) and `abstract` (to `epoch_chess`); 17 surfaces, `/v1/boards` and the engine's answers are unchanged.
- Build 9 on the simulator reads the new order and names the old boards, but its list counts every board the same (D-188 clause 4), so coding still opens with Opus 4.7: the phone's half is #650. DeepSWE is undated although its source dates its newest job (2026-09-01): #651.
- The owner's speed ruling (A): no post-edit `check-fast` on this branch; edits through Bash, the tests of the touched code, one `make gate` before the push.
- The owner did not take D-259 alone: on 1.1.0 the answer had to change. D-260: a family holding a fresh board is served without its boards older than 90 days (`stale_boards`). Build 9 then drew no list at all: a one-board family is the engine's SWE-bench cards (`AnswerPlan.swift:221`).
- D-261 (owner: path A): `coding` = Arena text (coding) + Arena WebDev, served together; Terminal-Bench left out, because Epoch's Flawed reasons (reward hacking, leakage) hold for the 4.0.0 runs that are 43 of the 80 submissions we rank as one order. Epoch's SWE-bench copy leaves the family.
- Lesson: before changing what a client is sent, run the shipped client on it. Build 9 averaged every board it was sent, and showed a one-board family as other data entirely; only the simulator showed either.

## 2026-12-18 · fix/issue-653-coding-cards-arena — the engine's coding cards rank on Arena's coding board (D-262)
- #653: after D-261 the phone's coding list came from Arena's coding and WebDev boards, but the engine's own cards one tap away still ranked on SWE-bench Verified (newest 2026-02-26) and recommended Claude Opus 4.7.
- Diagnosis of the budgeted question: the phone's half. Build 9 asks every question at `unlimited` (`ContentView.swift:96`) and its reading of a question carries no price, so the server never receives a cap. That stays with #650 on the 1.2 list.
- D-262: `coding` ranks on `arena_text_coding` (Elo), Arena WebDev second; SWE-bench and Aider leave the family. Thresholds measured on the board of 2026-11-22 by web-dev's rule: close call 9.6 Elo (median gap of overlapping published intervals, 234 models), window 38.3.
- 192 tests assumed `coding` was SWE-bench, 28 of them security-invariant tests; the owner approved moving their fixtures with the assertions untouched. The canonical seed and test_refresh's probes now carry Arena coding rows on a scale (6.4 Elo a point) that keeps each gap on its side of the close call; files that test the engine's rules through a real build fed by SWE-bench pin `coding`'s pre-D-262 spec instead, by name.
- Found on the way: a board no surface ranks on is fingerprinted only if it is declared as data, so SWE-bench, like Aider and LiveBench before it, leaves the refresh fingerprint and the board guards.
- Lesson: a category's primary source is a fixture assumption in every test that names the category; before moving it, count the tests that read it and which of them are invariants.

## 2026-12-18 · fix/issue-654-terminalbench-4-1 — Terminal-Bench is read as its 4.1.0 board only (D-263)
- #654: `terminalbench_4` ranked every submission file of `harbor-framework/terminal-bench` as one order labelled "Terminal-Bench 4.0": 38 of 81 files declare `4-1-0`, 4 declare `4-0-0`, 39 none. Epoch reviewed 4.0.0 as Flawed and 4.1.0 fixes 23 of its 30 defects, so the two versions were scored on different task sets.
- D-263: a new board, `terminalbench_4_1` ("Terminal-Bench 4.1"), keeps the 4.1.0 files and counts the rest skipped; `terminalbench_4` is removed (D-249's `REMOVED_SOURCES`). `computer-use` ranks on it (close call 3.2, window 10.0, measured on the 38 files), it stands in `agentic-coding` and `computer-use`, and it is the one submission board.
- Why a new id: dropping 20 of 55 ranked models in place would be refused by the own-board and roster guards, which no accepted cut excuses; a board seen first is a board returning (D-164 clause 3). Checked: the night's fingerprint of the live artifact under the new code reads `computer-use` as blind, so the first night publishes.
- Dry run on release-0841d9c's artifact: `computer-use` keeps its three cards' top two and its list's top four; `agentic-coding`'s list loses Claude Opus 5.5 and Sonnet 5.5 from its top ten (no 4.1.0 run). Terminal-Bench stays out of `coding` (fails D-261 clause 3 (b)).
- The local `advisor.db` (2026-11-10) held the removed board's rows, which a removed source's attribution refuses; its 21 rows were deleted, as the public copy drops a removed source's (D-249). A fresh build with this branch's code also ran: it served three models under a lower-case id (#657), two of them already on the hosted artifact.
- Lesson: before changing which rows a board keeps, check whether the night's guards can excuse the loss at all; a new board id is the way the guards already allow.

## 2026-12-18 · enhancement/speed-commit-gate — an edit runs lint and types, a code commit the tests its files reach (D-264)
- #660, the owner's speed ruling of 2026-12-14: `make check-fast` (about 8 minutes) ran after every edit and on every code commit; a fix PR of ten edits and three commits waited about 90 minutes before a `make gate` that ran it all again.
- D-264: `make check-edit` (lint and types; a document, the record checks) for the post-edit hook; `make check-commit` for a code commit: check-fast without the test and Swift legs, then the tests the staged files reach (`scripts/changed_tests.py`, a reverse walk of `src/app`'s and `tests/`'s imports and name mentions), and the whole of check-fast when it cannot map a path. Measured: a commit staging one test file took 1m15s, against 7m58s.
- Watched fail: the transitive walk and the conftest rule each turned their test red when removed; the conftest case needed a fixture of its own, because an unreached module already fell to ALL.
- The hook's allowed-gate list and the gate must move together, so they are one owner bundle; the branch carries only what nothing calls yet. The Security-Reviewer's first round was BLOCKING (B1): the four-file bundle left `post-rewrite`, three tests and AGENTS.md behind, so applying it turned `make gate` red. Rebuilt as nine files and verified applied: conformance 51/51, the suite 5968 passed. M1-M4 fixed on the branch (the hooks pass the staged paths; the invariant tests always run; a conftest's test helpers run all; globbing off).
- Lesson: a narrowed check needs its own fail-closed cases watched red one by one; a second rule that also yields ALL hides the first.

## 2026-12-18 · fix/issue-648-quant-host-suffix — a host after a quantization word joins its model; a priced slug gets a name (#648, #647)
- #648: `hy4-fp8-modal_high` was served as a model of its own; `modal` is no host word D-258 clause 3 knows. The owner's rule: no new host word; whatever follows a quantization word is a host's affix, stripped when the name before that word is a registered model, and otherwise left and listed as a possible duplicate.
- `_before_quantization` gives that name, and `_affix_targets` joins on it or lists the pair; `_duplicates` keeps such a pair when only its left side registered. On the fresh build it moves one name (`hy4-fp8-modal_high` onto `hy4`).
- #647: a priced derived model whose every spelling is a lower-case slug is served with its words capitalised, as a media id is (#544): `Hy4 Flash` in the test (on the fresh build a board already names it so); on the fresh build `DeepSeek V4.1 Flash 1214` and `Mistral 5 Flash` move (two of #657's three). A score-only model keeps its board's spelling (D-258 clause 2); a dotted slug (`global.amazon.ergo-1.0`, #657's split) keeps its spelling; OpenAI's lower-case names come from the table and do not move.
- Lesson: a capitalisation rule for "names nobody wrote" has to be dry-run over the priced lower-case names first; three of them were the maker's own spelling, and one was a route.

## 2026-12-18 · enhancement/speed-commit-gate-main — the D-264 speed work on main's line, ahead of Terminal-Bench (#660)
- The old branch (#661) sat on #659's Terminal-Bench 4.1 work, which the owner held back from main; the ten speed commits were cherry-picked onto main (`f563968`), conflicts only in records (#659's own decision, its process-log entry and a `docs/later.md` line, dropped).
- The owner's bundle commit `1fe06f9` is byte-identical to the patch reviewed PASS (`d8dc70c3`); the Security-Reviewer compared it with `cmp`.
- Release deltas on 6fdc45a..head: Tester MINOR (M41, an empty index or an unparseable file must run everything, closed by a test); Security PASS (M38, the selector's and the gate's code-directory lists compared by a test).
- The Tester's seat could not commit: `core.hooksPath` is an absolute path to the main checkout, so every worktree ran the main checkout's commit-msg, which predated `check-commit`; the speed branch moved into the main checkout to fix it.
- Lesson: a hook path that names one checkout gives every worktree that checkout's hooks; a branch that changes a hook is tested only once that checkout is on it.

## 2026-12-18 · integration/agentic-1218 — agentic-coding ranks on fresh boards; DeepSWE is dated (D-265, #651, #662)
- The owner held #659 (D-263) back: on its own it took Opus 5.5, Sonnet 5.5 and Fable 5.1 out of agentic-coding's top 10, and the engine's cards showed Gemini 3.8 Flash three times from DeepSWE, undated and 108 days old.
- D-265: DeepSWE's rows carry the day of the leaderboard's newest job, so D-260 serves agentic-coding without it; the engine ranks on Arena's agent board with thresholds by D-262's rule; IPS is stored ×100 so build 9's "%.1f" prints 34.5, not 0.3; a carried board still in fractions is not carried.
- Dry run on release-f563968: the same ten models as live; cards Fable 5.2 / Fable 5.2 / MiniMax-M4, dated 2026-12-17. Build 9 on the simulator matched it; its first run read a day-old standings cache from an earlier session, so the app was reinstalled first.
- #662 and R50 (the owner: a variant word stops the join like a size). The Security delta found the split read only `-`, `_` and blanks (M39), a job time that was no instant or in the future (M40), then an overflow that would end the night (M41); each fixed red-first and re-verified by the same seat.
- 26 tests assumed agentic-coding was DeepSWE at `high`; the effort-machinery tests are pinned to the old spec through one helper, and no invariant test's assertion moved (the shared seed gained an agent board).
- Lesson: a date read from an upstream string needs the whole instant validated, its zone applied and its overflow caught; a regex on the date prefix accepts what the calendar refuses.
