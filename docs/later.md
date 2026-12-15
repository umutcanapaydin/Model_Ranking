# Later — LOW findings, one row each (D-257)

A LOW finding is a row here, not an issue (D-257 clause 4, the owner's ruling of 2026-11-26). A finding a user can
see is at least MEDIUM and stays an issue. A review's LOW finding is keyed by its verdict file and its id, and the
findings table of the PR that carries the verdict answers it `later`: `make findings-check` and wave-check accept
that only for a key this table holds. A row leaves this file when its fix merges, or when the owner promotes it to
an issue. Only a row whose reason starts `LOW` answers `later`, and a BLOCKING finding never does.

| finding | what | why later |
|---|---|---|
| `release-security.md M28` | INV-52's "a name no addition lists still counts" has no surface-guard test, and the INV-52/54 rows are looser than the code (was #629, also R35) | LOW: the code is correct today; only the test citation is missing |
| issue #622 | Conformance `test-statusline` fails under load: a 3.1 s status-line read reads as hanging | LOW: a flaky check under load, no user sees it |
| issue #619 | `test_a_sigkilled_cycle_leaves_the_live_artifact_byte_identical` fails under load, passes alone | LOW: a flaky test under load, no user sees it |
| `release-tester.md L18` | `wave_check.py`'s `later` branch has no end-to-end test; its helpers are pinned | LOW: heavy mode only, no user sees it |
| `release-tester.md L19` | `REGISTER_CITE` accepts a `tests/../..` path | LOW: it can only widen the code list, never open the gate |
| `enhancement-issue-639-process-light-security.md R2` | (release-security.md R40) Nothing checks why a row leaves this file | LOW: a row leaving shows in the PR diff the owner merges |
| `release-tester.md L20` | `_imported_tests` does not follow `from . import x`, `import tests.x` or `from tests import x` | LOW: no cited test, or module one imports, uses those forms; adding one changes a cited test, which re-opens the verdicts |
| `release-tester.md L21` | `from .. import c` yields a junk path, a directory with an empty module name | LOW: harmless, it names no file |
| `enhancement-issue-639-process-light-security.md R3` | (release-security.md R41) An uncited test runs in the cited tests' pytest process (and an uncited `*Tests.swift` in their Swift module), so its import-time code can patch what they use | LOW: D-257's mitigation accepts it; CI still runs the change |
| `enhancement-issue-639-process-light-security.md R4` | (release-security.md R42) The `LOW` reason check is a plain prefix, so `low-ish but MEDIUM` passes; the fix is `LOW\b` | LOW: the row and its reason are in the PR diff the owner merges |
| `enhancement-issue-642-score-only-models-security.md R1` | `refresh.still_registered` judges an expiry night's derived model by row dates, not by D-258's age rule | LOW: it can only keep a model out of the baseline, which makes the guards refuse more, never less |
| `enhancement-issue-642-score-only-models-security.md R2` | `name_history` is carried forever and never pruned | LOW: one row per board name (1,904 on 2026-12-11), growing only as boards add names; the patterns that read a name are quadratic on a run of blanks (M34's row) |
| `enhancement-issue-642-score-only-models-security.md R3` | An affixed board name joined to a curated model skips D-258's age and non-model checks | LOW: the owner's correction C (2026-12-11) rules the join; a curated model is already served, so the join adds rows, never a model |
| `enhancement-issue-642-score-only-models-security.md R4` | One board alone can now mint a served model (before, a price source had to carry it too) | LOW: D-258's Mitigation accepts it; the age rule, the non-model rule and the display bound apply to every such model |
| `release-security.md M34` | The registry's date-tail and affix patterns are possessive but still quadratic on a run of blanks: one board name of about 0.5 MB passes the build's 25-minute kill | LOW: the night is lost, the served artifact stays and nothing wrong is published; fix: bound a board name before staging (INV-58's two tests read a 5,000-character name) or anchor each blank run |
| `release-security.md R43` | `model_age._carry` treats any non-empty `name_history` as complete, so a partial table would admit the backlog | LOW: every kept state comes from `build()`, which writes the whole table |
| `release-security.md R44` | The release Tester's 2026-12-12 section cites `git show e824dc4 -- .claude \| sha256sum` for the bundle; that hashes the commit header too, the right command is `git diff e824dc4^ e824dc4` | LOW: a citation only; the bundle is byte-identical by the right command |
| `release-tester.md L24` | Two of #642's red states are not plain assertion failures: `3a5c41e`'s is a collection error (the module it imports does not exist yet), `304be20`'s a hang | LOW: each still proves its defect existed; no user sees it |
| `release-security.md M35` | A `run_date` stored as a BLOB makes `standings.evidence_dates` raise `TypeError` (`max` of bytes and text), which `/v1/categories`' `_artifact_facts` does not catch, so the route answers 500 | LOW: the column is TEXT and every client writes a string or null; such an artifact already fails the boot check and `/v1/boards` answered 500 on it before D-259; fix: skip a non-string `run_date`, or catch `TypeError`/`ValueError` around `_led_families` |
| `release-security.md R45` | `/v1/categories` re-reads every linked score row per request for the board dates (D-259), with no cache: 35.6 ms against 26.4 ms | LOW: the route is rate-limited and read once per launch; fix: cache by artifact key as `/v1/boards` does |
| `#649 swebench scaffolds` | The `swebench` board ranks every `Verified` entry of SWE-bench's leaderboard file as one order, best row per model across agent scaffolds (`clients/swebench.py`, `standings.py`): Claude 4 Sonnet stands 4th on EPAM's agent, 22nd in swebench.com's bash-only view | LOW: since D-260/D-261 the board counts in no category's list; it is shown only as a published board |
| `#649 MirrorCode` | MirrorCode (Epoch-run, CC BY 4.0, fresh) waits: its top four rows are one developer's models, 98.9 to 93.3, decided at the 1/90 resolution of a 90-sample benchmark | LOW: not added, nothing served; re-assessed with #645 |
| `release-tester.md L26` | `/v1/categories` on an artifact with no `observed_at` anchor serves `coding` as declared with `stale_boards == []` (`adapter/main.py` `_led_families`), and no test pins it | LOW: a published artifact always has an anchor; no user sees it |
