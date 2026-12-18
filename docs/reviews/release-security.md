---
record_type: review
id: release-security
status: draft
seat: independent
process_version: v7.2
date: 2026-12-18
---
# Security Review — release v0.2.0 (Stage 5.1, light mode, run v020)

**Reviewer:** Security-Reviewer subagent (`.claude/agents/Security-Reviewer.md`; the profile, `AGENTS.md`, `docs/security-baseline.md` and `permission-matrix.md` read from `main`), Stage 5.1, light mode, dispatched by run v020 for release v0.2.0 at the release Tester's head
**Independent:** yes. I wrote none of this range's code, tests or records, and none of its earlier reviews.
**Date:** 2026-12-18 (re-verify 2026-12-18f M41 `ac9b73c..ffef12d`, M41 closed, MINOR at `ffef12d`), 2026-12-18 (re-verify 2026-12-18f `c4feac8..cc3bf42`, M39 and M40 closed, M41 new, MINOR at `cc3bf42`), 2026-12-18 (the delta 2026-12-18f, #651 D-265, #662: `e29bf74..83e88f8` on `integration/agentic-1218`, MINOR at `83e88f8`; see "Delta 2026-12-18f (#651 D-265, #662) (e29bf74..83e88f8)" at the end), 2026-12-18 (the delta 2026-12-18e `6fdc45a..0a958a4`, #660 D-264, PASS at `3f27a05`, reviewed on the speed branch #664 and merged here) beside the rounds below; 2026-10-25; delta rounds 2026-10-26 (the nightly workflow, then hotfix-1026) and 2026-10-27 (the launchd guard retirement, build 6; then night-1027: D-227, D-228), and 2026-10-29 (run night-1028: D-229, build 7); and 2026-10-31 (run 1030 and fixes-1030: D-230, D-231; then fixes-1031: D-232, D-233); and 2026-11-01 (fixes-1101: D-234 to D-240); and 2026-11-02 (the DevFlow v7.2 to v7.3.1 upgrade, D-241); and 2026-11-03 (run 1102: D-242, D-243, D-244); and 2026-11-04 (#588: explicit parametrize ids); and 2026-11-06 (release v1.0.0, run v100: D-245, D-246, and two owner bundles); and 2026-11-06 again (delta 2026-11-06c, D-247; delta 2026-11-06d, the owner's bundles applied and D-247 retired); and 2026-11-08 (delta 2026-11-08, D-248: the privacy policy); and 2026-11-10 (delta 2026-11-10, D-249: METR removed); and 2026-11-10 again (delta 2026-11-10b, D-250: LiveBench and DeepSWE follow their releases; then its re-verify, M23 and M24 closed); and 2026-11-11 (delta 2026-11-11, D-251 and D-252: run golive-1111, release v1.1.0); and 2026-11-12 (its re-verify, M25 and M26 closed); and 2026-11-16 (delta 2026-11-16, D-253: #613's submission boards, #611, #616); and 2026-11-24 (delta 2026-11-24, #624: display names); and 2026-11-25 (delta 2026-11-25, #623: INV-52 and INV-54); and 2026-11-25 again (delta 2026-11-25b, #612: TB 4.0 null model_name); and 2026-11-26 (delta 2026-11-26, #633: D-256, the plan table frozen); and 2026-11-26 again (delta 2026-11-26b, #639: D-257, the lighter process); and 2026-11-26 a third time (re-verify 2026-11-26c, M30-M33); and 2026-12-12 (delta 2026-12-12, #642 D-258 and the #641 `.claude/` bundle); and 2026-12-14 (delta 2026-12-14, #649 D-259: a family whose primary board has stopped is led by a fresher board); and 2026-12-15 (delta 2026-12-14b, #649 D-260 and D-261: a family with a fresh board is served without its stale boards, and `coding` is answered from Arena's coding and WebDev boards); and 2026-12-18 (delta 2026-12-18, #653 D-262: `coding`'s engine answer ranks on Arena's coding board); and 2026-12-18 again (delta 2026-12-18b, #654 D-263: Terminal-Bench is read as its 4.1.0 board only, under a new id); and 2026-12-18 a third time (delta 2026-12-18c, #648 and #647: a host after a quantization word joins its model, and a priced slug is served under its words capitalised); and its re-verify the same day (M36 closed, M37 new)
**Release range:** `471dd79d740f5054d7cc4c7916ca8d4162bfc199..ffef12d0a43e7d30ff6e221a02bdd0062eabaa60`: the re-verify of M41 (`ac9b73c..ffef12d`); the re-verify 2026-12-18f (`c4feac8..cc3bf42`, M39 and M40); the delta 2026-12-18f, #651 D-265, #662 (`e29bf74..83e88f8`, with the merge `7229ec7` of the delta 2026-12-18e reviewed at `3f27a05`); since v1.0.0's round (`..3b9b401`), the deltas `3b9b401..cb1117b` (round 2, M20), `ec4d855..6e538d9` (D-247), `6e538d9..5ab9c8b` (delta 2026-11-06d), `5ab9c8b..3edb8f3` (delta 2026-11-08, D-248), `3edb8f3..7a1e6d0` (delta 2026-11-10, D-249) and `7a1e6d0..fe703c4` (delta 2026-11-10b, D-250) and `acb85a0..5df7fa9` (its re-verify: M23, M24) and `5df7fa9..09c8679` (delta 2026-11-11, D-251 and D-252: run golive-1111) and `09c8679..946a89e` (its re-verify: M25, M26) and `946a89e..e24838e` (delta 2026-11-16, D-253: #613's submission boards, #611, #616) and `e24838e..9ce8ede` (delta 2026-11-24, #624: display names) and `9ce8ede..cef08d1` (delta 2026-11-25, #623: INV-52 and INV-54) and `cef08d1..7f9a650` (delta 2026-11-25b, #612: TB 4.0 null model_name) and `7f9a650..1371c89` (delta 2026-11-26, #633: D-256, the plan table frozen) and `1371c89..4a6b9b4` (delta 2026-11-26b, #639: D-257, the lighter process) and `e48a644..9470d68` (its re-verify: M30-M33) and `9470d68..cb66052` (delta 2026-12-12: #642, D-258; filelock 4.3.0; the #641 `.claude/` bundle) and `cb66052..f2df761` (delta 2026-12-14: #649, D-259; the release Tester's `e07640f` and my test `f2df761`) and `f2df761..ba96b19` (delta 2026-12-14b: #649, D-260 and D-261; the release Tester's `c24b93a` and my test `ba96b19`) and `ba96b19..6fdc45a` (delta 2026-12-18: #653, D-262; the release Tester's `4549037`, merged in `3b92831`, and my test `6fdc45a`) and `6fdc45a..422f710` (delta 2026-12-18b: #654, D-263; the release Tester's `7f50cc9`, merged in `d1386b5`, and my test `422f710`) and `422f710..7d4a0a6` (delta 2026-12-18c: #648 and #647; the D-264 commits, not served; the release Tester's `0935e0e`, merged in `5bb47de`, and my test `7d4a0a6`) and `7d4a0a6..e29bf74` (its re-verify: M36's fix `e29bf74`, its red test `a5fabe0`, over the merge of my record `7d65768`); before them, the release below, then the deploy delta `6416d53..0222150` (the nightly workflow), then the deploy delta `0222150..9ef6448` (hotfix-1026: #459, #460, #461), then the deploy delta `9ef6448..50c4764` (#470's guard retirement, build 6, the Tester's `50c4764`), then the deploy delta `50c4764..718cae4` (night-1027: #473, #474, #476 and the Tester's round), then the deploy delta `718cae4..c29392c` (run night-1028: eleven issues on #483, build 7 and the Tester's round), then the deploy delta `c29392c..ed18de5` (run 1030 and fixes-1030: #496, #494, #488, #493, #500, #484, #510, #506, #511, #509, #503, #501, #505, the owner's guard patch #497/#498, and the release Tester's two tests), then the deploy delta `ed18de5..6e6f5be` (fixes-1031: #517, #522, #518, #535 and the release Tester's three test files), then the deploy delta `6e6f5be..918c227` (fixes-1101, merged to `main` as `a4e605d`: seventeen issues, the owner's guard commit and the release Tester's seven test files), then the deploy delta `918c227..1a5fec0` (the DevFlow v7.3.1 upgrade on `upgrade/devflow-7.3.1`, draft PR #559: D-241, the owner's patch `ae37759`, the agent's half `bc5d9b8`, `main` merged in `7fad073`, the release Tester's `1a5fec0`), then the deploy delta `1a5fec0..0238db5` (run 1102 on `integration/run-1102`, draft PR #564: twelve issues, D-242 to D-244, and the release Tester's `0238db5`), then the deploy delta `0238db5..0c76d5c` (#588 and the run's close, merged to `main` as `a937ff9` by PR #564; the release Tester's verdict `0c76d5c`), then the release round v1.0.0 `0c76d5c..3b9b401` (run v100: #587, #570, #572, #573, #576, #583, #580, #582, #593 on `integration/lows-1104`, merged to `main` as `b7bdb38` by PR #592; D-246; the version bump `dd34695`; the release Tester's `3b9b401`), each read in its round at the end. First round: `471dd79d740f5054d7cc4c7916ca8d4162bfc199..6416d539b0a98bd1b9a23dc30a132b55ff9a92a5` on `integration/run-v020` (draft PR #432), 66 commits, 86 files. `471dd79` is the reviewed head of the v0.1.0 verdict. `6416d53` is the release Tester's v0.2.0 verdict (MINOR, reviewed head `e87f9a9`).
**Reviewed head:** ffef12d0a43e7d30ff6e221a02bdd0062eabaa60. This is the fix `ffef12d` for my M41 (red test `bc73ebc`) on `integration/agentic-1218`, merged into my seat (`ad4ce74`); I added no test this round; see "Re-verify 2026-12-18f (M41) (ac9b73c..ffef12d)" at the end. Before it: cc3bf42fa20d5a87d0e38e81f7fdb4d44ab0d783. This is the fix `cc3bf42` for my M39 and M40 (red test `fcafc5d`) on `integration/agentic-1218`, merged into my seat (`6c4424c`); I added no test this round; see "Re-verify 2026-12-18f (M39, M40) (c4feac8..cc3bf42)" at the end. Before it: 83e88f89159e10a041f84c4f4e6b5081378dd9e7. This is the release Tester's test commit for the delta 2026-12-18f (#651 D-265, #662) on `integration/agentic-1218`; I added no test this round, and nothing follows it on my seat branch but the Tester's verdict (`d83ab58`, `2c3a4a9`, docs only) and this record; see "Delta 2026-12-18f (#651 D-265, #662) (e29bf74..83e88f8)" at the end. Before it: e29bf74e8f310f6d75777edd0a7e640d460730a7. This is the fix `e29bf74` for my M36 (red test `a5fabe0`), on the merge `7d65768` of my delta 2026-12-18c record, merged into my seat; I added no test this round; see "Re-verify 2026-12-18c (M36) (7d4a0a6..e29bf74)" at the end. Before it: 7d4a0a6de7fb79a27ea52061ab77a024d8eeb6fa. This is my one test commit (`tests/unit/test_quant_host_security_648.py`) on `5bb47de`, the head of `fix/issue-648-quant-host-suffix` with the release Tester's delta merged, over #648 and #647 (`1922e48` red, `fabe8d0` the fix) and the Tester's `0935e0e` (MINOR, M40 closed; verdict `649af50`); see "Delta 2026-12-18c (#648, #647) (422f710..5bb47de)" at the end. Before it: 422f710ce9c3be013800924665d0440a300e3cd7. This is my one test commit (`tests/unit/test_terminalbench_41_security_654.py`) on `d1386b5`, the head of `fix/issue-654-terminalbench-4-1` with the release Tester's delta merged, over #654's D-263 (`ad1534e` red, `dd9188e` the fix and ADR) and the Tester's `7f50cc9` (MINOR, M38 and M39 closed; verdict `a9f05aa`); see "Delta 2026-12-18b (#654 D-263) (6fdc45a..d1386b5)" at the end. Before it: 6fdc45a7a8dfb2398c29b1ff530a4dd4b23db660. This is my one test commit (`tests/unit/test_coding_slice_disclosure_653.py`) on `3b92831`, the head of `fix/issue-653-coding-cards-arena` with the release Tester's delta merged, over #653's D-262 (`55867c5` red, `2e2d1b4` the fix and ADR) and the Tester's `4549037` (MINOR, M37 closed; verdict `d7c8c2e`); see "Delta 2026-12-18 (#653 D-262) (ba96b19..3b92831)" at the end. Before it: ba96b1926f17240b577697d5753cd28bcf741db1. This is my one test commit (`tests/unit/test_stale_boards_security_649.py`) on `f0064bb`, the head of `fix/issue-649-stale-primary-lead`, over #649's D-260 (`88b06b1` the ADR, `47a3d21` red, `b5851df` the fix) and D-261 (`4675742` the ADR, `89a5e4a` red, `afe67cf` the fix), with the release Tester's delta (`c24b93a`, MINOR; verdict `41b342b`; its L26 row `f0064bb`); see "Delta 2026-12-14b (#649 D-260/D-261) (f2df761..f0064bb)" at the end. Before it: f2df761a5d7b6af018cc9478d03e75959f290d43. This is my one test commit (`tests/unit/test_stale_primary_security_649.py`) on `8cbec1b`, the head of `review/release-delta-1214-tester` over `fix/issue-649-stale-primary-lead` (#649, D-259: `2393c41` the ADR, `89f5f86` red, `a9132b0` the fix) with the release Tester's delta 2026-12-14 (`e07640f`, MINOR, its M35 closed; verdict `8cbec1b`); see "Delta 2026-12-14 (#649 D-259) (cb66052..f2df761)" at the end. Before it: cb66052c1119d8ce11055fc3a59b2fca00142366. This is the head of `enhancement/issue-639-claude-bundle` (PR #641): `main` merged in at `b472dd5` with #643 (#642, D-258 as amended 2026-12-11, and filelock 4.3.0 for #644), the owner's apply commit `e824dc4` of the D-257 `.claude/` bundle, and the release Tester's delta 2026-12-12 (`d2d357d`, PASS, merged as `cb66052`); see "Delta 2026-12-12 (#642 D-258, #641 bundle) (9470d68..cb66052)" at the end. Before it: `9470d683b1c0a34a4d924c72a3f96dbedc1732c5`, the head of `review/639-process-light-tester` (PR #640, #639, D-257), after the author's fixes for M30-M33 and R39 (`81b680c`, `3696a97`, `564de79`, `7387efc`) and the release Tester's delta 2026-11-26c (`81c5894`, `9470d68`, PASS); see "Re-verify 2026-11-26c (M30-M33) (e48a644..9470d68)" at the end. Before it: `4a6b9b48324ffbf95da252141a447a3a0a11559d`, the head of `enhancement/issue-639-process-light` (PR #640, #639, D-257: a test the security-invariant register does not cite re-opens no deploy verdict, the check allow-lists are records, and a LOW finding may be answered `later` with a row in `docs/later.md`), over `main` at `ac6d905`, after the release Tester's delta for #639 (`10fe73e`, `4a6b9b4`); see "Delta 2026-11-26b (#639, D-257 lighter process) (1371c89..4a6b9b4)" at the end. Before it: `1371c897f06031a741fa866b09da70f8c9a3a265`, the head of `fix/issue-633-table-frozen` (#633, D-256: the subscription plan table and its rosters are frozen, so their staleness CLIs warn and exit 0, and `recommend --subscription` says on stderr that its plans are not current), over `main` at `bc15177` (PR #632), after the release Tester's delta 2026-11-26 (`ef606d5`, merged into the branch as `1371c89`); see "Delta 2026-11-26 (#633, D-256 plan table frozen) (7f9a650..1371c89)" at the end. Before it: `7f9a650647fb98e1bb722bd641901a3abc85ba83`, the head of `fix/issue-612-tb4-null-model-name` (#612: a Terminal-Bench 4.0 submission with a null `model_name` is named by its display label), over `main` at `2e90692` (PR #630), the head the release Tester's delta 2026-11-25b also reviewed; see "Delta 2026-11-25b (#612, TB 4.0 null model_name)" at the end. Before it: `cef08d14da6b1ab6b91efa913038d9514a6da740`, the head of `fix/issue-623-inv-52-54-exceptions` (#623: INV-52 and INV-54 name D-251's and D-253's exceptions; D-255), over `main` at `d78924a` (PRs #626 and #628), the head the release Tester's delta 2026-11-25 also reviewed; see "Delta 2026-11-25 (#623, INV-52 and INV-54)" at the end. Before it: `9ce8ede587141e88f48c1bb15411da8ccb49123f`, the head of `fix/issue-624-qwen-display-names` (PR #626: #624's nine display names), the head the release Tester's delta 2026-11-24 also reviewed; see "Delta 2026-11-24 (#624, display names)" at the end. Before it: `e24838efec3a97a8c17fea9ab33572c39f8fe167`, `main` after PR #617's merge (#613's submission boards, D-253; #611; #616), the head the release Tester's delta 2026-11-16 also reviewed; see "Delta 2026-11-16 (D-253: submission boards, #611, #616)" at the end. Before it: `946a89ec493c085929c09cb12e707d0a1353b7ff`, the head of `integration/run-golive-1111` (draft PR #608) after the fix of M25 and M26 (`120bd71` red tests, `459fa2e` fix); see "Re-verify 2026-11-12 (M25, M26)" at the end. Before it: `09c86791f9786a455183cf2eca39b08879817632`, the same branch's head after the release Tester's delta 2026-11-11 (D-251: Terminal-Bench 4.0's accepted additions; D-252: v1.1.0, build 9, the App Store listing); see "Delta 2026-11-11 (D-251, D-252: run golive-1111)" at the end. Before it: `5df7fa928a6d70260c7a94211a316214dc917cc2`, the head of `enhancement/follow-releases` after the fixes of M23 and M24 (`c70806a` red tests, `5df7fa9` fix); see "Re-verify 2026-11-10b (acb85a0..5df7fa9)" at the end. Before it: `fe703c48bffb4bbbcfd185de831a46f7bed91ad0`, the same branch's head at the delta (D-250: LiveBench and DeepSWE read the newest release their site's own page names each night), stacked on `enhancement/remove-metr` (draft PR #603); see "Delta 2026-11-10b (D-250, releases followed)" at the end. Before it: `7a1e6d0fd2c36e1fb1ab41d81a4da34c7cab9733`, the head of `enhancement/remove-metr` (D-249: METR's time horizons and the `long-tasks` surface removed), over `main` at `367601a` (PR #602); see "Delta 2026-11-10 (D-249, METR removed)" at the end. Before it: `3edb8f34f6f4f84f09b07d995c00bacbdbcf0af5`, the release Tester's delta 2026-11-08 on `enhancement/appstore-privacy` (D-248, the privacy policy at `/privacy` and `--no-access-log`), over `main` at `2a218b5`; see "Delta 2026-11-08 (D-248, the privacy policy)" at the end. Before it: `5ab9c8b082ff5e1e11c4336db32958e5d76202ee`, the release Tester's delta 2026-11-06d on `review/d1106-security`, over `main` at `278d273` (PRs #599 and #600 applied); see "Delta 2026-11-06d (the owner's bundles, D-247 retired)" at the end. Before it: `6e538d957e7143429b115d429303646dc14ee468`, which is the release Tester's D-247 re-spelling delta on `review/resp-security`, over `main` at `ec4d855` (v1.0.0); see "Delta 2026-11-06c (D-247 re-spelling)" at the end. Before it: `cb1117b7ead31cd92e56f037dd0e8b8742e16db0`, the release Tester's M20 delta verdict on `review/v100-security`; its code is the v1.0.0 round's plus M20's test-only fix (`5566380`, `a241247`). Round 2 added no test and changed no code. Earlier heads: `3b9b40139a39f82eff0694a4c603dfbde397a9e4` (the v1.0.0 round), `0c76d5c391b8906dd6beb954166b97090f9a1a73` (the #588 round), `0238db51c6e93f67757e15ae8b22afb85f1f29ad` (the run-1102 round), `1a5fec01cfe562b10f7a6040d45b121a60426bb7` (the upgrade round), `918c227fdb6d3910bd750d74b43c0f571d4d16c0` (the fixes-1101 round), `6e6f5beb81fc12d29d51540fc132be230d8d880b` (the fixes-1031 round), `ed18de5bef8ad54d501b8a268db9900073ab903f` (the run-1030 round), `c29392c6847ef1d3857711ed00bc8d9263efcd37` (the night-1028 round), `718cae416dc4b20ab9a39a10295b8e6b61aadfd9` (the night-1027 round), `50c4764bd94ffaa21201eaffaa6892f65c07e811` (the 2026-10-27 guard round), `9ef64482ae331c65491ef2675289b22caa5db0da` (the hotfix-1026 round), `0222150b195f2eba06fe33707c1124fcbd8ad70b` (the nightly-workflow round) and `6416d539b0a98bd1b9a23dc30a132b55ff9a92a5` (the first round).
**Reviewed patch:** b233e259839070dcdee47387b2849e9e14366e8d4828af5b3b1021141881b345
**Reviewed patch:** 9d89f61fc7184fb7aeda42f763c96b612c9abdc07cbf09933b547a32f4a7fb8d
**Risk tier:** LOW by the brief: `docs/project-brief.md:110` declares no HIGH path. I read the range at MEDIUM depth because it edits the deploy gate, the brief reader, two deploy scripts and the nightly's process model. No auth, PII, payment or migration code is in the range, so the §11 senior-review trigger does not fire.
**Seat:** worktree `review/release-security-v020` at `6416d53`, under `$TMPDIR`. I did not run `make install`. Tests and probes ran with the main clone's `.venv` interpreter, `PYTHONPATH` set to the worktree's `src` and `PYTHONDONTWRITEBYTECODE=1`; I checked that `app.__file__` resolves into the worktree. I copied the gitignored `advisor.db` in. I made no edit or commit in the main checkout and no network call, and I did not touch launchd, Fly or GitHub.

> **This record replaces** the v0.1.0 verdict: the deploy delta `9208fd8..471dd79`, PASS, reviewed head `471dd79`. That text stays in git, at `git show 471dd79:docs/reviews/release-security.md`, together with the verdicts it extended at `9208fd8` and `660af4b`. This range closes the v0.1.0 MINORs it carried: #410, #411, #412, #417, #418 and #419. Their remaining edges are filed as #444 (from #410) or closed by #429 (from #418).

## Verdict
MINOR -- (2026-12-18, re-verify of M41 `ac9b73c..ffef12d`: M41 CLOSED, no BLOCKING, nothing that blocks the deploy. A job time whose UTC day leaves the calendar now leaves DeepSWE's rows undated; 768 boundary instants (years 1 and 9999, offsets to +-23:59) and odd shapes raise nothing out of `_newest_job_date`. No new finding. The file stays MINOR for the carried M16-M19, M21, M22, M28, M34 and M35; see "Re-verify 2026-12-18f (M41) (ac9b73c..ffef12d)" at the end.) Before it: MINOR -- (2026-12-18, re-verify of delta 2026-12-18f `c4feac8..cc3bf42`: M39 and M40 CLOSED, no BLOCKING, nothing that blocks the deploy. A size or variant word behind `(`, `:`, `/` or `.` now stops the cut and the pair is listed: all ten probe names stay apart from their base, 195,018 fuzzed names find no join the 83e88f8 split stopped, and the split stays linear (0.14 s on a megabyte). DeepSWE's date is now the whole instant's UTC day, an impossible time or a future day leaves the rows undated. M41 new (LOW impact, only Datacurve's own file can trigger it): an offset that carries year 1 or year 9999 past the calendar raises `OverflowError` out of the parser, which ends the whole night's build instead of failing only DeepSWE. The file stays MINOR for the carried M16-M19, M21, M22, M28, M34, M35 and the new M41; see "Re-verify 2026-12-18f (M39, M40) (c4feac8..cc3bf42)" at the end.) Before it: MINOR -- (2026-12-18, delta 2026-12-18f `e29bf74..83e88f8`, #651 D-265 and #662: MINOR for the delta, no BLOCKING, nothing that blocks the deploy. DeepSWE's new board date is read from one bounded, linear, fully matched pattern and every hostile shape tried leaves the rows undated or dated by the publisher's own day, never an exception; Agent Arena's IPS is band-checked on the source's value before the x100 scale; the carry refuses only a board in fractions, and a fraction can never reach the band's edge it tests; no cited security-invariant test lost an assertion (2,779 passed over the 59 cited files); the merge `7229ec7` brought exactly the code reviewed at `3f27a05`. M37 closed for sizes between separators by `1cc6d09`. M39 new (MEDIUM, unreachable today): #662's word split reads only `-`, `_` and blanks as breaks, so a size followed by `(` now joins two sizes into their base silently where `e29bf74` kept them apart, and `:`, `/`, `.` or `(` after a size or variant word never stopped it. M40 new (MEDIUM, unreachable today): DeepSWE's date accepts an impossible time of day and a future day. R51 and R52 queued (LOW). The file stays MINOR for the carried M16-M19, M21, M22, M28, M34, M35 and the new M39, M40; see "Delta 2026-12-18f (#651 D-265, #662) (e29bf74..83e88f8)" at the end.) Before it: MINOR -- (2026-12-18, re-verify of delta 2026-12-18c `7d4a0a6..e29bf74`: M36 CLOSED for the size it named, no BLOCKING, nothing that blocks the deploy. A parameter size written `70b` or `1.5b` after a quantization word is no longer read as a host: two sizes stay apart and are listed, one size joins by D-258 clause 3's own rule, and the self-pair is gone. M37 new (MEDIUM): the sizes `_SIZE_WORD` does not read (`8x7b`, `a3b`) still join the parent; no row of today's data reaches it. The variant word (`o3-fp8-mini` joins `o3`) is the owner's question, not a blocker: R50. The file stays MINOR for the carried M16-M19, M21, M22, M28, M34, M35 and the new M37; see "Re-verify 2026-12-18c (M36) (7d4a0a6..e29bf74)" at the end.) Before it: MINOR -- (2026-12-18, delta 2026-12-18c `422f710..5bb47de`, #648 and #647: MINOR for the delta, no BLOCKING, nothing that blocks the deploy: a board row joins through the quantization cut only a model already staged or registered, never re-pointed once linked, and never from a name the grammar refuses; the capitalised display stays a bounded spelling that derives back to its own id; the D-264 commits change nothing the image carries. M36 new (MEDIUM): a size or variant word after the quantization word joins the parent too, against D-258 clause 3's size rule; no row of today's data reaches it. R49 queued (LOW). The file stays MINOR for the carried M16-M19, M21, M22, M28, M34, M35 and M36; see "Delta 2026-12-18c (#648, #647) (422f710..5bb47de)" at the end.) Before it: MINOR -- (2026-12-18, delta 2026-12-18b `6fdc45a..d1386b5`, #654 D-263: PASS for the delta, no BLOCKING and no new MINOR, nothing that blocks the deploy: the parser keeps the files that declare `"leaderboard": "4-1-0"` exactly, a subset of what it read before, with the client's count cap and path checks unchanged; the removed `terminalbench_4` fails closed at the boot check, at `/v1/boards` (503) and in the public derive, probed on a copy of the artifact; no cited invariant test is weakened. The first night is not a reusable bypass (only a reviewed rename blinds a live surface), but it publishes `computer-use`'s new board with its growth guards vacuous for that night: R48 queued (MEDIUM). The file stays MINOR for the carried M16-M19, M21, M22, M28, M34 and M35; see "Delta 2026-12-18b (#654 D-263) (6fdc45a..d1386b5)" at the end.) Before it: MINOR -- (2026-12-18, delta 2026-12-18 `ba96b19..3b92831`, #653 D-262: PASS for the delta, no BLOCKING and no new MINOR, nothing that blocks the deploy: `coding` ranks on `arena_text_coding`, a board the build already ingests, bounds and credits, and its family drops `swebench` and `aider`; two constants, no new source, route, field or input. The escalated fixtures are accepted: no assertion of a cited security-invariant test is weakened (scores only move onto an affine Elo scale), and 22 mutants of `refresh.py`'s guards are killed or survive identically at `ba96b19` and at `3b92831`, by the same tests, over the 97 cited cases; the autouse SWE-bench pins are `monkeypatch`-scoped and hide no path the shipped spec takes (every unpinned failure is the fixture's blind `coding`, the guards are generic over the spec, and the slice carry and expiry path is held by `test_refresh_boards.py:148`). A failed `arena_text_coding` slice still makes the build name `coding` as blind, now held through `build()` by my test. R47 queued (MEDIUM, #655): `swebench` leaves the refresh fingerprint and board guards while `/v1/boards` serves it, joining four boards already in that class; not blocking. The file stays MINOR for the carried M16-M19, M21, M22, M28, M34 and M35; see "Delta 2026-12-18 (#653 D-262) (ba96b19..3b92831)" at the end.) Before it: MINOR -- (2026-12-15, delta 2026-12-14b `f2df761..f0064bb`, #649 D-260 and D-261: PASS for the delta, no BLOCKING and no new MINOR, nothing that blocks the deploy: `boards` and the new additive field `stale_boards` are a disjoint split of the declared family, `boards` never empty, and no artifact text reaches either (14,641 date combinations with an undeclared hostile key, and the route with a hostile fresh row); the route still answers the declared family with `stale_boards` empty on a missing, non-SQLite or empty artifact; D-261 changes one constant and adds no source. M35 and R45 keep their weight (re-probed: the BLOB 500 is unchanged, the route costs 36.9 ms against 35.6 ms). R46 queued (LOW): freshness now decides which boards a family serves, on a `run_date` an upstream publisher writes. The file stays MINOR for the carried M16-M19, M21, M22, M28, M34 and M35; see "Delta 2026-12-14b (#649 D-260/D-261) (f2df761..f0064bb)" at the end.) Before it: MINOR -- (2026-12-14, delta 2026-12-14 `cb66052..f2df761`, #649 D-259: MINOR for the delta, no BLOCKING, nothing that blocks the deploy: `/v1/categories` serves only declared board ids in `boards`, `primary_board` and the new additive field `stale_primary`, and no artifact text reaches them; `/v1/boards`' `evidence_date` is identical on all 70 boards of the live-sized artifact; the route keeps answering on a missing, non-SQLite, unreadable or empty artifact and on a malformed `observed_at` or text `run_date`. M35 new (LOW impact, unreachable today): a BLOB `run_date` makes the route a 500 where it answered at `cb66052`. R45 queued (LOW): the route rereads every linked score row per request (about 9 ms of 36 ms), unmemoised. The file stays MINOR for the carried M16-M19, M21, M22, M28, M34 and the new M35; see "Delta 2026-12-14 (#649 D-259) (cb66052..f2df761)" at the end.) Before it: MINOR -- (2026-12-12, delta 2026-12-12 `9470d68..cb66052`, #642 D-258 and the #641 `.claude/` bundle: MINOR for the delta, no BLOCKING, nothing that blocks the deploy: the applied bundle `e824dc4` is byte for byte the reviewed patch `f1c3580985c1`; the per-change review's M2 and M3 are closed at this head; M34 new: its M1 is only half closed, since the possessive patterns end the cubic case but every pattern still restarts at each blank of a run, so a board name of about half a megabyte (or five of about 230 KB) still costs the night's build, while the served artifact stays and nothing wrong is published; risks R43 and R44 queued, LOW. The file stays MINOR for the carried M16-M19, M21, M22, M28 and the new M34; see "Delta 2026-12-12 (#642 D-258, #641 bundle) (9470d68..cb66052)" at the end.) Before it: MINOR -- (2026-11-26, re-verify 2026-11-26c `e48a644..9470d68`, #639: PASS for the round, no BLOCKING, nothing that blocks the deploy: M30-M33 resolved and re-probed (a brief-only register switch over a glob-form base and a `conftest.py` `collect_ignore` of a cited test are now refused with CI red; `later` refuses a B-id and a row whose reason does not start LOW; #631 is open at MEDIUM), R39 resolved, R40 a `docs/later.md` row; new R41 and R42 LOW; the Tester's L20 is acceptable as a `docs/later.md` row. The file stays MINOR for the M-findings it carries from earlier rounds: M16-M19, M21, M22, M28.) Before it: MINOR -- (2026-11-26, delta 2026-11-26b `1371c89..4a6b9b4`, #639, D-257: MINOR for the delta, no BLOCKING, nothing that blocks the deploy: no change to `src/`, `ios/` product code, `data/`, the image's files or a cited security-invariant test can deploy without a delta, since the register and its citations are code, each base's register is read at that base and verified, and an empty base derivation fails closed; MINOR M30 (a brief edit can turn the register form on over a glob-form base, unreachable here), M31 (the cited tests' harness, `tests/conftest.py` and `tests/skips.py`, is a record), M32 (`later` accepts a BLOCKING id and states no severity) and M33 (`docs/later.md`'s R37 row is user-visible by its own words, so MEDIUM under D-257 clause 4); risks R39, R40 LOW.) Before it: MINOR -- (2026-11-26, delta 2026-11-26 `7f9a650..1371c89`: MINOR for the delta, no BLOCKING, nothing that blocks the deploy: the `frozen:` date silences only the two staleness CLIs' exit codes (`src/app/workflows/plans.py:323-332`, `src/app/workflows/rosters.py:215-224`) and nothing else; the subscription answer's own per-row staleness notices are unchanged; a malformed flag fails closed on every hostile YAML shape tried (null, list, mapping, datetime, a python tag, full-width digits, a trailing newline, an impossible date); `plan_config.frozen_on` is a validated ISO date that the public artifact carries beside the caps it already carried, while `plans` and `plan_models` are still emptied and no `/v1` or startup path reads `plan_config`; the migration is one additive nullable column, and a read-only or pre-migration artifact is read, never written; the stderr line leaves the subscription JSON on stdout parseable. M29 new: D-256 relaxes REQ-SUB-004's staleness gate to a warning, and `docs/watchlist.md` has no row for it. R38 queued (LOW). The file stays MINOR for the carried M16-M19, M21, M22, M28 and the new M29; see "Delta 2026-11-26 (#633, D-256 plan table frozen) (7f9a650..1371c89)" at the end. Before it, 2026-11-25, delta 2026-11-25b `cef08d1..7f9a650`: PASS for the delta, no BLOCKING and no new MINOR, nothing that blocks the deploy: a Terminal-Bench 4.0 file with a null `model_name` is now named by its `metadata.model_display.label`, and a differential probe shows the label takes exactly the path a `model_name` takes (same file, same publisher, same checks, identical rows for hostile, oversized and spoofing strings), so it grants no new capability: the store binds it, a served name is still only a bounded `_DISPLAY` spelling, `raw_name` is never served, and the board stays bounded by the client's 250 files and D-253's half-new rule; the live contract's change from `skipped == 0` to "every file parses alone" is a correct narrowing, since `skipped` also counts a model's weaker rerun. R37 queued (LOW, not introduced by the range). The file stays MINOR for the carried M16-M19, M21, M22 and M28; see "Delta 2026-11-25b (#612, TB 4.0 null model_name)" at the end. Before it, 2026-11-25, delta 2026-11-25 `9ce8ede..cef08d1`: MINOR for the delta, no BLOCKING, nothing that blocks the deploy: the range changes no product code, no deploy gate, refresh guard, `/v1` route, CI, hook, lock or secret; INV-52 and INV-54 now name D-251's listed additions and D-253's computed arrivals truthfully against `refresh.py`, so M27 is closed. M28 new: one test the amended INV-52 cites proves the board guard, not the surface roster guard, and a mutant that excuses every new ranked model on a surface with any listed addition survives every test. R35 and R36 queued (LOW). The file stays MINOR for the carried M16-M19, M21, M22 and the new M28; see "Delta 2026-11-25 (#623, INV-52 and INV-54)" at the end. Before it, 2026-11-24, delta 2026-11-24 `e24838e..9ce8ede`: PASS for the delta, no BLOCKING and no new MINOR, nothing that blocks the deploy: the range only names nine models the 2026-11-24 artifact served under their id; every new name is a bounded spelling of `_DISPLAY`'s alphabet that reads back to its own id and to no curated rule, no served name collides with another; the artifact of run 45333569828 replayed under this head differs from the served one by exactly those nine names (recorded by `display_changes`, never a refusal), with every surface, roster, median, budget count and board unchanged and no bound passed; the phone gains the family word `ember`, which can route only a question made of model names and particles to `everyday`. R33 and R34 queued (LOW). The file stays MINOR for the carried M16-M19, M21, M22 and M27; see "Delta 2026-11-24 (#624, display names)" at the end. Before it, 2026-11-16, delta 2026-11-16 `946a89e..e24838e`: MINOR for the delta, no BLOCKING, nothing that blocks the deploy: the hosted night of 2026-11-16 published exactly what D-253 allows (replayed on its kept state: `computer-use`'s board 33 to 46 rows, every served row kept, 13 new rows excused, the judged median the served $3.00, no other board judged differently, the digest unchanged); the arrivals' names reach no log line, workflow command, HTML page or LLM; the serve lock's one change, `opentelemetry-api` 1.45.2, matches PyPI's hashes, and the ReDoS it fixes is not reachable in the image. M27 new: INV-52 and INV-54 do not name D-251's or D-253's exceptions. The enhancement review's M3 is carried as #620; R31 and R32 queued (LOW); R29 and R30 closed. The file stays MINOR for the carried M16-M19, M21 and M22 and the new M27; see "Delta 2026-11-16 (D-253: submission boards, #611, #616)" at the end. Before it, 2026-11-12, re-verify 2026-11-12 `09c8679..946a89e`: PASS for the delta, M25 and M26 closed: an accepted arrival now leaves the loss counts (`surfaces`, `eligible`) as it leaves the growth count, so 7 or 3 of 12 served models leaving beside 5 listed arrivals refuse, and a listed name excuses one row, so a 40-row flood under one name refuses; no count goes negative, the digest and `/v1` are unchanged, and each fix is held by a test that is red at `120bd71` and green at `946a89e`; R28 closed, R27, R29 and R30 stay queued (LOW). The file stays MINOR for the carried M16-M19, M21 and M22; see "Re-verify 2026-11-12 (M25, M26)" at the end. Before it, 2026-11-11, delta 2026-11-11 `5df7fa9..09c8679`: MINOR for the delta, no BLOCKING; M25 and M26 new: an accepted addition holds a surface's model count up while served models leave its ranked list, and one listed name excuses every row it arrives under, both bounded to `computer-use`'s ten listed names until they first publish or 2026-11-25; the `additions` parser fails the night closed on every hostile shape tried; the deploy gate, the serving bounds and `/v1` are unchanged; the App Store listing leaks no secret and its privacy claims match the code; risks R27-R30 queued, all LOW; see "Delta 2026-11-11 (D-251, D-252: run golive-1111)" at the end. The file stays MINOR for the carried M16-M19, M21 and M22 and the new M25 and M26. Before it, 2026-11-10, re-verify 2026-11-10b `acb85a0..5df7fa9`: PASS for the delta, M23 and M24 closed: the LiveBench script pattern is linear (32 MB in 0.13 s) and a DeepSWE version part longer than six digits is never matched, so neither a slow nor an oversized page can end the night; each fix is held by a test that is red at `c70806a` and green at `5df7fa9`. R24 and R25 stay queued, R26 new (LOW). The file stays MINOR for the carried M16-M19, M21 and M22; see "Re-verify 2026-11-10b (acb85a0..5df7fa9)" at the end. Before it, 2026-11-10, delta 2026-11-10b `7a1e6d0..fe703c4`: MINOR for the delta, no BLOCKING; M23 and M24 new, both LOW in impact: a hostile or broken publisher page can make the night's build fail or stall (the build child is killed at 25 minutes), where D-250 clause 4 says it fails the source; the served artifact stays and nothing wrong is published. Risks R24-R25 queued. Every new fetch is bounded (32 MiB, https, the source's own host, redirects checked per hop), and every URL built from page content is built only from digits, dashes, dots and hex, so no page can steer a fetch off its host or to another path; see "Delta 2026-11-10b (D-250, releases followed)" at the end. The file stayed MINOR for the carried M16-M19, M21 and M22 and the new M23 and M24. Before it, 2026-11-10, delta 2026-11-10 `3edb8f3..7a1e6d0`: PASS for the delta, no new BLOCKING or MINOR; risks R20-R23 queued. No path serves or credits a METR number: the nightly's fresh build never carries an undeclared source, the public copy strips a removed source's rows, and the image carries its own derived copy, so the new engine never boots on the old artifact; see "Delta 2026-11-10 (D-249, METR removed)" at the end. The file stays MINOR for the carried M16-M19, M21 and M22. Before it, 2026-11-08, delta 2026-11-08 `5ab9c8b..3edb8f3`: MINOR, M22 new: with the access log off, a rate-limit refusal leaves no line in the service log; `/privacy` passes every middleware and adds no input, script or mutating route; see "Delta 2026-11-08 (D-248, the privacy policy)" at the end. Before it, 2026-11-06, delta 2026-11-06d `6e538d9..5ab9c8b`: MINOR, M21 new on INV-10's per-file `WRITERS`; M14 and M15 closed by the applied guard `b233e259`; R17 closed; see "Delta 2026-11-06d" at the end. Before it, 2026-11-06: the release round v1.0.0 `0c76d5c..3b9b401` is MINOR, and its round 2 `3b9b401..cb1117b` closes M20; see "Release round v1.0.0 (run v100)" and "Round 2 (M20)" at the end.) BLOCKING 0 · MAJOR 0 · MINOR 5 open (M14 and M15 carried, closed in the tree once the owner applies bundle `b233e259`; M17 and M18 on the deploy gate's D-245 reader; M19 on bundle `b233e259`; M20 closed by `a241247`) · NIT 0 · risks queued 7 open (R3, R4, R5, R8, R12, and R15, R16 new; R14 closed by #587). Nothing in the range makes the deploy gate refuse less or `review_need` route less: a differential of the `0c76d5c` reader against the `3b9b401` reader over 19,154 strings from both trees' tests and conformance cases finds no string the base refuses and the head allows, no lost `_runs_deploy` match and no path whose `change_class` drops. Both owner bundles are PASS or MINOR and carry a `**Reviewed patch:**` line above. M20 is closed: `tests/unit/test_nightly_hosted.py:473-481` now allows `continue-on-error` only on the `refresh` job's `silent` step, so the owner's PR applying `9d89f61f` is green. `scripts/owner_bundle.py:110` honours only the first `**Reviewed patch:**` line of a file (R15), so `9d89f61f` is accepted from its own verdict, `docs/reviews/owner-bundle-580-security.md`.

The delta 2026-12-18e (#660 D-264) verdict, as it read when it closed on the speed branch: MINOR -- (2026-12-18, delta 2026-12-18e `6fdc45a..0a958a4`, #660 D-264: PASS for the delta, no BLOCKING; one new MINOR, M38, closed by my test `3f27a05`; nothing blocks the deploy. The owner's bundle `1fe06f9` is byte-identical to the patch reviewed PASS in round 3 of `docs/reviews/enhancement-speed-commit-gate-security.md` (sha256 `d8dc70c3...`); `make gate`, `make check`, the pre-push hook and CI are unchanged and still run everything; the commit-msg allow list gains only the literal `check-commit`; every fail-closed path of `scripts/changed_tests.py` answers `ALL` on this tree. The file stays MINOR for the carried M16-M19, M21, M22, M28, M34 and M35; see "Delta 2026-12-18e (#660 D-264)" at the end.)

The #588 and run-1102 rounds' verdict, as it read when it closed: MINOR -- (2026-11-04: the #588 round `0238db5..0c76d5c` is PASS, no new finding; the MINOR is M14 and M15, carried; see "Delta round 2026-11-04 #588" at the end.) BLOCKING 0 · MAJOR 0 · MINOR 2 open (M14 and M15, carried: their fix is the owner's #561 guard bundle, reviewed MINOR in `docs/reviews/owner-bundle-561-security.md` and not yet applied; M13 closed by #554, M16 by #562 (D-244)) · NIT 0 · risks queued 6 open (R3, R4, R5, R8, R12, and R14 new; R13 closed by #563). The run-1102 round `1a5fec0..0238db5` (twelve issues merged into `integration/run-1102`, draft PR #564; D-242, D-243, D-244; the release Tester's `0238db5`) found no BLOCKING and nothing that loosens a gate. Every merged branch tip carries the same code as its per-change security verdict's reviewed head, and no merge added a line of code of its own: the only hand-resolved files are `docs/process-log.md` (no entry lost) and `docs/plans/run-1102.md` (only the `running` rows, now `stacked`). `scripts/deploy_gate.py`, edited by five fixes in turn, merged without a combined hunk. #551's review read it after #556, #562, #563 and #553 had merged, and the reader still refuses the union of D-239's old reading, its new one and D-242's. The six changes with no per-change review only tighten (#554, #555, #566), keep test fixtures deterministic (#568, #557), or add an offline record field and a stdlib reader that fail toward telling the owner (#552's refresh half). The Tester's 24 cases each assert the strict side, and no test in the range lost an assertion. `make deploy-check` at `0d053c4` fails for one reason only: this verdict's old head `1a5fec0`. The policy, the D-239 workflows line (37 run commands, no unread start) and the Tester's verdict at `0238db5` all pass. With #552's owner bundle applied in a scratch clone, the final gate passes the patched nightly too. R14: `scripts/prune_merged.py:33` still reads the default branch by short name, the class #554 and #566 closed elsewhere. `git branch -d`'s own merged check bounds it.

The upgrade round's verdict, as it read when it closed: MINOR: BLOCKING 0 · MAJOR 0 · MINOR 4 open (M13 carried, routed to #554; M14, M15 and M16 new from the upgrade round, each for the owner's next guard patch or an issue) · NIT 0 · risks queued 6 open (R3, R4, R5, R8, R12, and R13 new). The upgrade round `918c227..1a5fec0` (DevFlow v7.2 to v7.3.1, draft PR #559, D-241) found no BLOCKING, and nothing in it blocks the nightly deploy of `main` once the owner merges #559 with the tree of `1a5fec0`. No project rule of the guard or of the deploy gate was lost: 2,423 command strings from the guard tests of both versions run through the v7.2 guard and the v7.3.1 guard. Of those strings, every one v7.2 refused and v7.3.1 allows is a relaxation v7.3 names and tests; every project rule the brief listed is still refused; and the release Tester's 51 faults are killed. The deploy gate's v7.3 additions read every class-lowering and test-exempting brief line at every protected base as well as in the tree, and this project declares neither line (`docs/project-brief.md:107-110`). So the nightly's gate judges as v7.2's did. `docs/devflow-pin.txt` at v7.2 is safe: it makes every v7.3.1 file code to the gate, the strict direction. Each clause-6 suppression hides only a list-argument `git`/`gh` call with literal or digit-checked arguments, or the one constant PyPI address. M14: v7.3's reading of a literal `for` loop gives its variable a word that holds a blank as one argument. So, where bash runs the text, `for d in "/tmp/x/a $HOME"; do rm -rf $d; done` passes the guard, and so does the same loop deleting `main` by push. v7.2 refused both. The plain-assignment spelling was already open in v7.2. M15: nothing refuses an agent's write to `.codex/hooks.json`, though D-241 clause 1 says the agent may not write `.codex/`. M16: an agent may write `.deps-accept`, the owner's pip-audit waiver file: the guard does not refuse it, review-need routes no review for it, and the deploy gate counts it as a record.

The fixes-1101 round's verdict, as it read when it closed: MINOR: BLOCKING 0 · MAJOR 0 · MINOR 1 open (M13 new from the fixes-1101 round, routed to #554; M9 closed by #526, M10 by #529 (D-236), M11 by #530, M12 by #541 (D-237), each closed in the fixes-1101 range and read by its stack verdicts) · NIT 0 · risks queued 4 open (R3, R4, R5, R8) and R12 new (R10 closed by #531, R11 by #543). The fixes-1101 round `6e6f5be..918c227` (seventeen issues, the owner's guard commit `5f514da` and the release Tester's tests; D-234 to D-240) found no BLOCKING, and nothing open blocks tonight's nightly deploy of `main`: every change before `918c227` carries an independent security verdict (`docs/reviews/integration-fixes-1101-security.md`, `docs/reviews/integration-fixes-1101-rest-security.md`), `918c227` adds seven test files and changes no product, gate or test code, and the stack's open findings (#551, #553, #554, #555, #556, and the release Tester's #557) each need a change no agent may make, or reach no deploy, or are evidence only. The nightly's deploy path ran end to end on a planted clone of `918c227`: it ships a reviewed tree, refuses an unreviewed commit and a `GIT_CONFIG_*` redirection, and passes the real `nightly-hosted.yml` with no D-239 false refusal. M13: a tag `origin/main` that a session can push to origin reaches the night's clone and passes `scripts/deploy_hosted_engine.sh:77`, so a re-run of an older night ships that older, reviewed commit; no such tag exists on origin today.

The fixes-1031 round's verdict, as it read when it closed: MINOR: BLOCKING 0 · MAJOR 0 · MINOR 4 open (M9 as #526, M10 as #529, M11 as #530, and M12 new from the fixes-1031 round, routed to #541) · NIT 0 · risks queued 5 open (R3, R4, R5, R8, R10 as #531) and R11 new. The fixes-1031 round `ed18de5..6e6f5be` (#517, #522, #518, #535 and the release Tester's tests; D-232, D-233) found no BLOCKING and nothing that loosens the deploy gate: every change adds a base to read, a file to the surface or a reason to exempt nothing, and the policy, the workflows and the DevFlow pin are still read only at protected refs, never from the change's tree alone. Its open edges are already filed: #533 (the guard lets a session move the refs both bases come from), #534 (a stale `origin/HEAD`) and #541 (more spellings that hide a directory change). M12 adds three more spellings to #541. R11: `policy_root` is now dead code that returns the merge-base only.

The run-1030 round's verdict, as it read when it closed: MINOR: BLOCKING 0 · MAJOR 0 · MINOR 3 open (M9, M10, M11 from the run-1030 round, each to be filed; M8 closed by #496) · NIT 0 · risks queued 5 open (R3, R4, R5, R8, and R10 new; R1 closed by #488, R6 by #496, R9 by #493/#500/#505/#509/#511, R2 by #453). The run-1030 round `c29392c..ed18de5` (#496, #494, #488, #493, #500, #484, #510, #506, #511, #509, #503, #501, #505, the owner's guard patch #497/#498 and the release Tester's two tests; D-230, D-231) found no BLOCKING. #496's one status reader closes M8 and R6 in every Python reader. #488 takes `NSAllowsLocalNetworking` out of a Release build. The deploy gate now reads every base object through one hash-checking reader and compares the tree by content. #484's Settings door is one pinned file. The guard patch is the owner's, and both hooks pin its sha256. Its three MINORs: M9 (the release Tester's M11, confirmed and routed to the owner as Escalate-NOW class): `GIT_WORK_TREE` makes `make deploy-check` and `deploy_gate.py "fly deploy"` judge another checkout and PASS. The guard's `--judge` is not fooled. M10: the owner's v-tag rule lets `git tag -m -l v1.0` through, because an option's value is read as a flag. M11: a local `INFOPLIST_OTHER_PREPROCESSOR_FLAGS` still gives a Release build the ATS exception. None reaches tonight's deploy, provided the owner deploys by hand from their own shell with no `GIT_*` variable set and the `tree` line of `make deploy-check` names the checkout being deployed.

The night-1028 round's verdict, as it read when it closed: MINOR: BLOCKING 0 · MAJOR 0 · MINOR 1 open (M8 from the night-1028 round, to be filed; M1-M2 closed by #453 via #489, M6-M7 closed by #478 and #479 via #490, each verified in the night-1028 round; M5 closed with #471; M3 fixed in `9683734`; M4 closed by #474, D-227) · NIT 0 · risks queued 8 open (R1-R6 as before; R8-R9 from the night-1028 round; R7 closed by #477, which removed the entry). The night-1028 round `718cae4..c29392c` (D-229, eleven issues, build 7) found no BLOCKING: the #453 build child now runs with `-P` inside the cycle's clocks, the #466 status reader and the #477-#479 policy loader fail closed on every shape their issues name, #444's deploy-gate change only tightens (its own verdict, `docs/reviews/fix-issue-444-security.md`), and the #481 guide opens no URL; its one MINOR (M8) is that every reader of the refresh's status record still crashes on a deeply nested file, the #466 class by another road. #493, the escalated gate bypass #444's review found, stays open and is the run's stop (R9); `git fsck --full` finds no forged object in this repository's store today. The night-1027 round `50c4764..718cae4` (#473, #474, #476) found no BLOCKING: D-227 closes M4 on the one path that skipped the bound, and D-228's re-spellings change only how the guards read the candidate, never what is published, fail closed on every malformed file probed, and owe exactly a cut's ADR and expiry; its MINORs are that a pair excuses its model's every row rather than its named rows (M6), and that a duplicate key in the policy file silently overrides the first (M7). The 2026-10-27 round `9ef6448..50c4764` (#470, D-224, build 6) found no BLOCKING: the guard's retirement changes the verdict only of commands that name the two deleted launchd scripts (23 of 850 probed), and both hooks pin the guard file's actual sha256; its one MINOR (M5) is the `launchctl` line the retirement took out of the guard's own "Not held" list. The hotfix-1026 round `0222150..9ef6448` (#459, #460, #461) found no BLOCKING: D-225's republish publishes only the running release's own fresh build of content equal to what is served, after the W-047 re-read, so it launders nothing past the deploy's #198 refusal; its one MINOR (M4) is the serving-bound check it skips.

The nightly-workflow round `6416d53..0222150` (the owner-installed nightly workflow) found no BLOCKING, MAJOR or MINOR: it adds two risks queued and nothing that lets a branch, a tag or a crafted artifact reach the deploy token.

The release adds no external surface: no new route, no new dependency and no new third-party import. The product's deploy controls got stricter: #410, `--no-replace-objects`, the safety surface, and `MODEL_RANKING_SERVED` now required. The accepted-cuts exception got narrower (#418, #429). All three findings come from two places: #426's new build child, and one test that the #427 retirement left uncited. None of them is exploitable in the current scope. None lets wrong data reach the served artifact, because only the parent publishes. Each has a short remedy.

### What I re-read and what I leaned on
- **#410 (the deploy gate, the brief reader, conformance).** I leaned on `docs/reviews/fix-issue-410-security.md` (round 2, MINOR, reviewed head `831f072`).
  - `git diff --stat 831f072..6416d53` shows `scripts/deploy_gate.py`, `scripts/brief_fields.py` and `conformance/` unchanged since that head.
  - Two commits follow it, both test-only: `c611817` (its M4: the replace test can now fail) and `b70fc0b` (the Tester's B1: every surface D-223 clause 5 names).
  - Its M1 to M3 and R1 to R2 are filed as #444.
  - I re-read `scripts/brief_fields.py:87` (`git --no-replace-objects`) and `scripts/deploy_gate.py:96`.
- **#418 and #429 (the accepted cuts).** I leaned on `docs/reviews/fix-issue-418-security.md` (PASS WITH FINDINGS, head `eaeee31`). I checked that its MINORs are closed in code:
  - M1, the 30-day cap: `src/app/workflows/refresh.py:337-339`, `:350`.
  - M2, the ADR is a live header outside any code block, not superseded, and names the board: `refresh.py:354-367`.
  - M3, a name with no letter or digit is refused: `refresh.py:344`.
  - `scripts/review_need.py:90`, `:194` routes any change to `data/accepted-cuts.yaml` to security. Its R1 is ruled by D-223 clause 4.
- **Read in full here (never reviewed per change):**
  - #426: `refresh.py` and `build.py`.
  - #427: both deploy scripts, `docs/cold-start.sh`, `docs/security-invariants.md`, `docs/watchlist.md`, `ios/Config/*` and `scripts/remove_engine_service.sh`.
  - #411: thirteen client catches.
  - #412 and #417: the regexes.
  - #419: the modality guard.
  - #403: `media_price_collisions`.
  - #450: the data YAML.
  - #447: the PRD gate.
  - #396: `scripts/client_decl_gate.py`, read only for exec, shell and relaxed rules. Its removed lines are rules moved or reworded, and no refusal was dropped.

## Findings

### BLOCKING
- none

### MINOR
- **M1** `src/app/workflows/refresh.py:1449`. **The build child drops `-P`, so the working directory is back on its import path.**
  - Every other child the engine starts runs with `-B -P -m`, and each was reviewed for exactly this:
    - `src/app/adapter/nightly.py:227` (security pass NIT-1: "a stray `app/` beside the repository cannot stand in for the refresh").
    - `src/app/clients/arena_slices.py:105` (S-R2-4: a planted `pyarrow.py`).
    - `scripts/nightly_hosted.sh:56`.
  - The parent's own `-P` does not reach a child. Probe: I ran the parent with `-P` in a temp directory holding `app/workflows/build.py`. `build_in_child(["--db","x"])` printed `PLANTED build` and returned 0. A shadowing `yaml`, `httpx` or `pyarrow` in the working directory would load the same way.
  - It is not exploitable today. The hosted night runs from the trusted checkout root (`scripts/nightly_hosted.sh:36`), which holds no `.py` file. It is still a regression of a reviewed hardening.
  - **Remedy:** make the default command `[sys.executable, "-B", "-P", "-m", "app.workflows.build"]`, and add a test that pins the flags, as `tests/unit/test_nightly_refresh.py:468` does for the refresh.
- **M2** `src/app/workflows/refresh.py:1745`, with `:1444-1456` and `src/app/clients/protocols.py:87`. **The cycle's clocks no longer reach the build.** This is built ≠ wired (`docs/security-baseline.md`, "Invariants and wiring").
  - **(a) The fetch budget is unwired.**
    - `cycle_budget(FETCH_BUDGET_SECONDS)` sets `_Cycle.ends` in the parent. Every fetch now runs in the child, where `_Cycle.ends is None`, so each download keeps its full deadline and nothing caps the cycle.
    - Probe: inside `cycle_budget(1200)` the parent saw a deadline. A child started by `build_in_child` saw `cycle_ends() is None` (exit 0).
    - Effect: a slow night (W-126) is now killed whole at 25 minutes, with no publish and every source lost. Before, each late source was cut at 20 minutes and carried its data (D-156).
    - `tests/unit/test_refresh.py:1935` (`test_the_cycle_runs_inside_its_fetch_budget`) still passes, because it patches `refresh` and never reaches a fetch.
  - **(b) The child's limit runs from the child's start, not the cycle's.**
    - The epoch fetch runs in the parent before the build. If it takes more than two minutes, the parent's 27-minute `SIGALRM` fires first.
    - That signal keeps the kernel's default action (`refresh.py:130-131`). The parent dies and writes no record. The child runs on as an orphan, and its `.candidate`, `.sources` and `.progress` temp files stay beside the artifact, because the parent's `finally` (`:1712`) never ran.
    - Probe: a parent with a 1-second `SIG_DFL` alarm and a child limit of 10 seconds exited 142. The child wrote its file 3 seconds later.
    - This is the failure #426 set out to close. D-223 clause 1 says "the cycle's own alarm kills" the build.
  - The live artifact is never at risk, because only the parent renames. The cost is fresh data and stray files.
  - **Remedy:**
    1. Hand the child the cycle's remaining fetch deadline, through an argument or the environment, and read it once into `cycle_budget` in `build.main`.
    2. Set the child's limit to `min(BUILD_LIMIT_SECONDS, cycle deadline - margin)`, measured from the cycle's start.
    3. Add one test through `refresh.main` that a fetch inside the child sees a budget.
- **M3** `docs/security-invariants.md:42-43` (INV-25, INV-26) and D-224 clause 2. **The hosted engine's refusal to start lost its invariant citation.**
  - `tests/unit/test_engine_host.py:59` (`test_a_bind_beyond_loopback_needs_a_list_of_hosts`) was cited only by INV-27, which is now retired.
  - The control it tests is the one the hosted image relies on: `validate_startup_config` (`src/app/adapter/main.py:635`, run at import at `:785`). `Dockerfile:34-36` binds `0.0.0.0` and counts on the process refusing to boot without `MODEL_RANKING_ALLOWED_HOSTS`.
  - D-224 clause 2 says INV-25 and INV-26 keep this refusal. Neither row cites a test of it at startup: both are request-time checks.
  - The test still exists and passes, so this is a traceability gap, not a hole. An uncited security test is "one refactor from a silent hole".
  - **Remedy:** add `tests/unit/test_engine_host.py::test_a_bind_beyond_loopback_needs_a_list_of_hosts` and `tests/unit/test_hosted_engine.py::test_the_image_tells_its_startup_check_where_it_binds` to INV-25's citing tests, or to a new row: "the hosted engine refuses to boot on a bind beyond loopback with no Host list".

### PASS
- **The deploy scripts fail closed and have no default.**
  - `scripts/deploy_hosted_engine.sh:43`, `:109-112` refuses an unset `MODEL_RANKING_SERVED` before reading anything. The Mac path default is gone, so a deploy never guesses which data it ships.
  - The `--ship` path (`:95-107`) still requires the prepared stamp, which names this commit and the copy's own digest.
  - `docs/cold-start.sh:10`, `:16` refuses the same way.
  - `scripts/nightly_hosted.sh prepare` sets the variable itself and still refuses a token in its environment.
  - Citing test: `tests/unit/test_deploy_hosted.py:355`.
- **The #427 deletions leave nothing dangling.**
  - No tracked file runs `scripts/engine_service.sh`, `scripts/install_engine_service.sh` or `ios/app.sh up`. The remaining hits are harmless:
    - the Bash guard, which still refuses those names; retiring that rule is the owner's call, per the 2026-10-25 owner-actions row;
    - the guard's own bounds tests;
    - a regression assertion in `tests/unit/test_testflight_ready.py:91`.
  - INV-27 to INV-29 retire under the owner's ruling D-224, which answers an Escalate-NOW stop. Each has a `docs/watchlist.md` row with its return trigger.
  - Mutation samples 3 to 5 were removed with a note, not silently.
  - `NSLocalNetworkUsageDescription` is gone from `ios/Config/Info.plist` and from the Turkish strings, held by `tests/unit/test_engine_address.py:42` and `:157`.
  - The serving engine's own Host and bind controls (INV-25, INV-26) are untouched. M3 is about their citation only.
- **The progress file is handled safely.**
  - `mkstemp` creates it with mode 0600 in the artifact's directory (`refresh.py:1577`), and the cycle's `finally` unlinks it (`:1712`).
  - The child only appends to it (`build.py:650-653`).
  - The reader (`refresh.py:1468-1490`) skips torn lines, stray events and stamps that are not numbers. An unreadable file gives `{}`. The Tester pinned this at `e87f9a9`.
  - The child gets an argv list, not a shell (`refresh.py:1451`), and its stdout goes to stderr.
  - The child stays in the cycle's process group, so the engine's group kill still reaches it. M2(b) is the case where the parent dies alone.
- **Untrusted input is parsed more strictly.**
  - #411: every client's `json.loads` on fetched bytes catches `ValueError` and `RecursionError`. One bad source now fails and carries its data instead of aborting the night. `tests/unit/test_client_json_errors.py:60` scans every client.
  - #412: `src/app/clients/simplebench.py:30` is linear (`tests/unit/test_simplebench.py:167`).
  - #417: `src/app/workflows/registry.py:397`, `:423` are linear (`tests/unit/test_arena_respelling.py:78`). I re-derived the bound: `[^()]*` stops at the next parenthesis, so the total scan is linear.
  - #419: the modality guard (`registry.py:322-324`) now refuses `GPT-4o (image)` (`tests/unit/test_arena_respelling.py:115`, `:124`).
- **The accepted-cuts exception is narrower.**
  - A cut excuses only its own lost names (`refresh.py:397`).
  - It applies only until its `until:` date, at most 30 days out, and only under a live ADR that names its board.
  - Every malformed cut fails the refresh closed (`tests/unit/test_accepted_cuts.py:249`, `:259`, `:337`).
- **No SQL is built from input.** `media_price_collisions` (`src/app/workflows/build.py:656-670`) binds its two values as parameters, and it only reports drift; it refuses nothing.
- **Authority held.**
  - The one workflow edit (`ci.yml`, `pytest -n auto`) is the owner's: `15e5c9e`, no `GP-Agent` trailer, merged through PR #425. It stays inside `unshare --net`, and `permissions: contents: read` is unchanged.
  - No agent commit touches `.github/workflows/**`, `.claude/` or `.githooks/`.
  - The only commits without a `GP-Agent` trailer are the owner's three #424 commits.
  - No commit message carries AI attribution (grep count 0).
  - No commit adds a `reset --hard`, a force push, an `rm -rf` or a `DROP`.
- **#450's data changes are clean.** Only `last_verified` dates and roster names changed, transcribed with a probe log. No URL, token or secret.

## Gates passed
- [x] Secret scan green.
  - `make secrets` on the integration branch: `no leaks found` (dispatcher).
  - Re-run here on the exact range: `gitleaks git --log-opts=471dd79..6416d53` reports `66 commits scanned`, `no leaks found`.
- [x] `make deps` (pip-audit) green: `No known vulnerabilities found` (dispatcher). No lock, `pyproject.toml` or requirement changed in the range. `scripts/lock_dependencies.py` changes a comment only.
- [x] `make slopsquat` green: PASS (dispatcher). The only new import is the standard library's `subprocess` in `refresh.py`; everything else is the project's own code.
- [x] Default-deny preserved for new external surfaces: none was added. No route, endpoint or CORS change. The deploy scripts now refuse when no artifact is named.
- [x] Permission matrix not violated: no agent write under `.github/workflows/**`, `.claude/` or `.githooks/`. The owner ruled the retired security invariants (D-224).
- [x] Prompt-injection hygiene: nothing new feeds untrusted text to an agent. Fetched feeds are parsed as data. No diff content tried to alter policy.
- [x] Auth/PII checks and the human-review trigger: not applicable. No HIGH path (`docs/project-brief.md:110`), and no auth, PII, payment or migration code.
- [x] SAST.
  - `bandit` is not installed in the venv, so I ran `ruff check --select S` over the touched source (`refresh.py`, `build.py`, `registry.py`, `src/app/clients/`).
  - One finding, S101 at `src/app/clients/arena_slices.py:187`, which predates the range.
  - The new `Popen` (`refresh.py:1451`) carries a reasoned `S603` waiver: an argv list, the project's own interpreter, no shell.
  - Conformance PASS (33) (dispatcher).
  - Range tests run here: 295 passed across `test_refresh_build_child`, `test_accepted_cuts`, `test_deploy_gate_pin`, `test_deploy_hosted`, `test_engine_host`, `test_client_json_errors`, `test_engine_service`, `test_simplebench` and `test_arena_respelling`. The coverage-floor message is expected on a partial run.

## Acceptance criteria evidence
- **#426** (a killed night names its source; each source's seconds are kept).
  - Code: `src/app/workflows/refresh.py:1444-1456`, `:1468-1490`, `:1121`; `src/app/workflows/build.py:650-653`.
  - Tests: `tests/unit/test_refresh_build_child.py:27`, `:39`, `:56`, `:70`, `:94`, `:115`, `:131`, `:139`.
  - Gaps: the missing `-P` flag (M1) and the fetch budget (M2).
- **#427** (the Mac engine is retired; a deploy needs a named artifact).
  - Code: `scripts/deploy_hosted_engine.sh:43`, `:109-112`; `docs/cold-start.sh:10`, `:16`; `ios/Config/Info.plist:13` (only `NSAllowsLocalNetworking` remains).
  - Tests: `tests/unit/test_deploy_hosted.py:355`; `tests/unit/test_engine_address.py:35`, `:157`; `tests/unit/test_testflight_ready.py:91`.
- **#410** (the pin exemption cannot be forged; the deploy scripts are safety surface).
  - Code: `scripts/brief_fields.py:87`, `scripts/deploy_gate.py:96`.
  - Tests: `tests/unit/test_deploy_gate_pin.py:77`, `:89`, `:98`, `:109`, `:139`, `:150`, `:185`.
- **#418 and #429** (cuts by name, an expiry within 30 days, a live ADR, a security route).
  - Code: `src/app/workflows/refresh.py:326-367`; `scripts/review_need.py:90`, `:194`.
  - Tests: `tests/unit/test_accepted_cuts.py:62`, `:155`, `:249`, `:259`, `:293`, `:337`.
- **#411**: the catch in every client (`src/app/clients/*.py`). Tests: `tests/unit/test_client_json_errors.py:60`, `:65`.
- **#412**: `src/app/clients/simplebench.py:30`. Test: `tests/unit/test_simplebench.py:167`.
- **#417**: `src/app/workflows/registry.py:397`, `:423`. Test: `tests/unit/test_arena_respelling.py:78`.
- **#419**: `src/app/workflows/registry.py:322-324`. Tests: `tests/unit/test_arena_respelling.py:115`, `:124`.
- **#403**: `src/app/workflows/build.py:656-670`. Tests: `tests/unit/test_media_price_collision.py:29`, `:34`, `:38`.
- **#396**: `scripts/client_decl_gate.py`. Tests: `tests/unit/test_client_decl_gate.py:1597`, `:1623`, `:1640`.
- **#447**: `tests/unit/test_prd_status.py:61`.
- **#413**: `tests/unit/test_record_schema_sync.py:44`, `:48`.

## Risks queued
- **R1** `ios/Config/Info.plist:13`. **`NSAllowsLocalNetworking` still applies to every build.**
  - Since D-222, only two cases need cleartext to a local address: the simulator against `make run`, and a Debug `Engine.local.xcconfig`. INV-73 still names local networking as the one transport exception.
  - Revisit at the app's next transport change: make the exception Debug-only, through a Debug Info.plist or a key the xcconfig substitutes.
- **R2** `src/app/workflows/refresh.py:1468-1490`. **The progress reader accepts `nan` and `inf`.**
  - `float(stamp)` accepts them, and `write_status` (`:1121`) would then write a non-standard JSON token into the night's record.
  - Nothing outside can reach this: only the cycle's own child writes the 0600 progress file.
  - Fold a `math.isfinite` check into M2's fix if that fix touches the reader.

## Delta round 2026-10-26 (6416d53..0222150)

**Reviewer:** Security-Reviewer subagent, dispatched for the deploy delta of release v0.2.0. I read the profile, `AGENTS.md`, `docs/security-baseline.md` and `permission-matrix.md` from `main`.
**Independent:** yes. I wrote none of this range's code, tests or records. I wrote none of the earlier reviews of #387 or #389 either.
**Range:** `6416d539b0a98bd1b9a23dc30a132b55ff9a92a5..0222150b195f2eba06fe33707c1124fcbd8ad70b`, 10 commits, 4 of them code. Code in the range (`git diff --stat 6416d53..0222150 -- . ':!docs'`):
- `.github/workflows/nightly-hosted.yml` (new, 144 lines);
- `conformance/test-ci-yaml.py` (+5);
- `scripts/nightly_hosted.sh` (mode 644 to 755 only);
- `tests/unit/test_nightly_hosted.py` (+26).
**Risk tier:** LOW by the brief: `docs/project-brief.md:110` declares no HIGH path. I read the workflow at HIGH depth because it is the only place the production deploy token is used. No auth, PII, payment or migration code is in the range, so the §11 senior-review trigger does not fire.
**Seat:** worktree `review/release-security-nightly` at `bb27bac` (it holds `0222150`), under `$TMPDIR`. I used the main clone's `.venv` interpreter, with `PYTHONPATH` set to the worktree's `src` and `PYTHONDONTWRITEBYTECODE=1`. I made no edit in the main checkout. I made no call that changes anything on GitHub or Fly, and I did not touch launchd. I read GitHub only through read-only `gh api` and `gh run view` calls: the environment, its branch policy, the secret names, the ruleset, the collaborators, the tags of the pinned actions, and run 40230588976.

**Verdict of this round:** PASS for the delta. BLOCKING 0 · MAJOR 0 · MINOR 0 · risks queued 2 (R3, R4). The record's verdict stays MINOR, because the first round's M1 and M2 (#453) are still open.

### What I leaned on and what I re-read
- **The workflow's text was already reviewed.** It is byte-equal to the proposal (`cmp .github/workflows/nightly-hosted.yml scripts/ci/nightly-hosted.yml` exits 0). The proposal and `scripts/nightly_hosted.sh` have not changed since `docs/reviews/fix-issue-389-security.md` (reviewed head `93d9ee2`). That review followed `docs/reviews/fix-issue-387-security.md`, round 2 at `e4b8459`, whose B1 was the reason for the environment.
  - `git diff --stat 93d9ee2..0222150 -- scripts/ci/ scripts/nightly_hosted.sh` shows only the 3-line `GIT_*` unset (`scripts/nightly_hosted.sh:24-26`). The first round of this record covered that change.
  - So this round asks what installing the file adds: GitHub's settings, which no test in the tree can read, and the two code edits.
- **Authority.** `e6647b9` (the workflow), `d2b77de` (test-ci-yaml) and `023522a` (the mode) carry no `GP-Agent` trailer: they are the owner's own commits, merged through PRs #454 and #455. The one agent commit, `0222150` (`GP-Agent: tester`), touches only a test. No commit adds AI attribution, `reset --hard`, a force push, an `rm -rf` or a `DROP`.

### Findings

#### BLOCKING
- none

#### MAJOR
- none

#### MINOR
- none

#### PASS (with evidence)
- **Only `main` reaches the token, and GitHub enforces it, not the workflow's own text.**
  - The workflow side: `deploy` runs in `environment: fly-production` (`.github/workflows/nightly-hosted.yml:113`), and the token is read only at `:143`, in the one step that ships.
  - The GitHub side, read with `gh api`:
    - `environments/fly-production` has `deployment_branch_policy: {protected_branches: false, custom_branch_policies: true}`.
    - Its single policy is `{"name":"main","type":"branch"}`, so a **tag** named `main` does not match.
    - `FLY_API_TOKEN` is listed among the environment's secrets.
    - `actions/secrets` (the repository level) lists none.
  - What this means: a run dispatched from another branch or a tag uses that ref's copy of the workflow, which can drop the `if:` at `:37` and `:110-112`. It still cannot enter the environment, so it gets no token. That closes the #387 review's B1 in settings, which is where it has to be closed (D-217 clause 2).
  - Citing test (shape only): `tests/unit/test_nightly_hosted.py:418`.
- **Who can start it.** The triggers are `schedule` and `workflow_dispatch` only (`:22-25`). There is no `pull_request` and no `pull_request_target` (`tests/unit/test_nightly_hosted.py:469`).
  - A schedule runs on the default branch.
  - Dispatching needs write access. `collaborators` lists one account, the owner (admin).
  - `actions/permissions/workflow` gives `default_workflow_permissions: read` and `can_approve_pull_request_reviews: false`.
  - Branch protection on `main` refuses force pushes and deletion, with `enforce_admins: true`.
- **Least privilege.** The workflow's permissions are `contents: read` (`:27-28`). The refresh job adds `actions: read` (`:39-41`), and the deploy job keeps `contents: read` (`:116-117`).
  - Both checkouts set `persist-credentials: false` (`:47`, `:121`).
  - `GH_TOKEN` is set only on the step that fetches the state (`:60-62`).
  - The refresh and prepare modes refuse `FLY_API_TOKEN`, `GITHUB_TOKEN` and `GH_TOKEN` in their environment (`scripts/nightly_hosted.sh:38-45`).
- **No script injection.** No `run:` block contains a `${{ }}` expression: `grep -nE '^\s+run:.*\$\{\{'` finds none, and the six expressions in the file are at `:43`, `:61-62`, `:92-93` and `:143`.
  - These are all `env:`, `with:` or `outputs:` values, built from `github.token`, `runner.temp`, a secret or a step output.
  - The one step output, `outcome`, is compared only inside the deploy job's `if:` (`:112`). No `run:` reads it, so a forged value can at most start a deploy that the gate and the stamp check still judge.
- **Neither a crafted artifact nor a crafted branch reaches the deploy job's code.**
  - `hosted-public` is downloaded by name, with no `run-id` and no `github-token` input (`:128-132`). So `actions/download-artifact` reads only the current run's artifacts, and only this run's `refresh` job can upload those.
  - `v8.0.2` is past the extraction path-traversal fix. Whatever the artifact holds lands under `build/hosted/`.
  - The deploy job then runs nothing from `build/hosted/`:
    - the gate is `.venv/bin/python scripts/deploy_gate.py --check`, so the script's own directory heads the import path;
    - `fly` comes from `$RUNNER_TEMP/bin` (`:136-140`);
    - `--ship` reads the copy only to hash it, and reads the stamp's first line with whitespace removed, compared exactly (the #389 review).
  - `hosted-state` is read only from this file's own schedule or dispatch runs, in this repository, whose commit is an ancestor of `main` or equal to it (`:65-72`). It reaches only the token-free refresh. The deploy job never names it (`tests/unit/test_nightly_hosted.py:449`, the `hosted-state not in text` assertion).
  - The residual is data, not code: a refresh compromised by a source can poison the data it ships. D-217 clause 2 and #389 accept that, and it is the trust boundary W-005 already names.
- **Every action is pinned to a commit, and each commit is the tag its comment names.** `gh api repos/<action>/commits/<tag> --jq .sha` resolves:
  - `actions/checkout` `v4.4.0` to `11d5960a…`;
  - `actions/setup-python` `v5.6.0` to `a26af69b…`;
  - `actions/upload-artifact` `v7.0.2` to `cf430e03…`;
  - `actions/download-artifact` `v8.0.2` to `9000827c…`;
  - `superfly/flyctl-actions` `1.5` to `fc53c09e…`.

  All five equal the SHAs at `:45`, `:48`, `:88`, `:99`, `:119`, `:123`, `:129` and `:133`. The flyctl binary is pinned to `0.4.111` (`:135`). No action caches anything, so there is no cache to poison.
- **The deploy job runs the deploy gate first, and the gate fails closed (D-217 clause 4).**
  - The code: `scripts/nightly_hosted.sh:80-84` runs `deploy_gate.py --check` before any copy or `fly` call. A crash, a missing interpreter or a stale verdict all give a non-zero exit, and the script stops.
  - The live evidence is run 40230588976, a `workflow_dispatch` on `main` at `b762ffe`:
    - `refresh` succeeded;
    - `deploy` failed at "The night's deploy" with `deploy-check FAIL: 3 file(s) changed since the reviewed head 6416d53 of docs/reviews/release-security.md` and `[night] nothing deployed`;
    - the log masks the token as `***`;
    - the gate read its policy from `b762ffe`, which on `main` is the protected ref itself.
- **`conformance/test-ci-yaml.py:88-92` does not let the control go vacuous in this tree.**
  - The new branch skips a line only while inside a step (`step is not None`) and only deeper than the step's own keys. A key on the `- ` line itself is never skipped, because that path is the `if`, not the `elif`.
  - A `run: |` body is consumed earlier, by the block-scalar reader at `:51-55`.
  - Mutation probe: with `elif False:` in its place, run in memory against the worktree's workflows, the check FAILS with 2 findings. Those are `the stdlib fallback parser disagrees with PyYAML on job refresh` and the same for `deploy`, so the branch is load-bearing.
  - Without the mutation: `test-ci-yaml PASS: 34 step(s) checked, 0 finding(s), 4 workflow(s) ... by PyYAML`.
  - The grading path in this repository is PyYAML. `conformance/run-all.py:53` prefers `.venv/bin/python`, and `pyyaml==6.0.3` is in `requirements/dev.lock:1249`.
  - The fallback is never the grade here. With `yaml` made unimportable, the check exits 2 (`NOT-EVALUABLE: ci.yml uses a construct the stdlib fallback parser does not read`), which is a refusal, not a pass. R3 is the edge the new branch opens in that fallback.
  - A probe comparing `run` and `if` as well, over every workflow, finds the fallback and PyYAML equal except for a trailing `"` that the fallback's `strip("'\"")` drops from two `run:` values. That is cosmetic: both still contain `nightly_hosted.sh`.
- **The mode change is the fix, not a widening.** The workflow starts `scripts/nightly_hosted.sh` as a command (`:86`, `:97`, `:144`). Mode 755 makes that work, and changes nothing about what the script may do.
  - The Tester's test derives the started set from the workflow, fails on an empty set, and checks both the disk and the index (`tests/unit/test_nightly_hosted.py:483-506`).
  - It ran here: `43 passed` in `test_nightly_hosted.py`. The coverage-floor message is expected on a partial run.
- **The Tester's open MINORs carry no security weight.** M3: deleting the installed workflow stays green, which fails safe, since without the file nothing deploys. M4: no nested-`name:` sample; R3 below extends it.

### Gates passed (delta)
- [x] Secret scan green.
  - `make secrets` on `b762ffe`: `no leaks found` over 1348 tracked files (dispatcher).
  - Re-run here on the range: `gitleaks git --log-opts=6416d53..0222150` reports `5 commits scanned`, `no leaks found`.
- [x] `make deps` (pip-audit) green: `No known vulnerabilities found` (dispatcher). No lock, `pyproject.toml` or requirement changed in the range.
- [x] `make slopsquat` green: PASS, 0 suspect (dispatcher). No new import: `tests/unit/test_nightly_hosted.py` uses only `os`, which was already imported.
- [x] Default-deny preserved: the only new external surface is the deploy path. It is gated by the environment's branch policy, the job's ref condition, the deploy gate and the stamp check, and each one refuses by default.
- [x] Permission matrix not violated: the owner installed the workflow; no agent commit touches `.github/workflows/**`, `.claude/` or `.githooks/`.
- [x] Prompt-injection hygiene: nothing in the range feeds fetched text to an agent. No diff content tried to alter policy.
- [x] Auth/PII and the human-review trigger: not applicable (no HIGH path, no auth, PII, payment or migration code).
- [x] SAST: no Python source under `src/` changed in the range. The conformance edit is a `continue`. Conformance PASS (33), 0 failing (dispatcher).

### Acceptance criteria evidence (delta)
- **D-217 clause 2** (only the deploy job holds the token, and it is the environment's secret, which only `main` reaches).
  - Code and settings: `.github/workflows/nightly-hosted.yml:113`, `:143`, `:37`, `:110-112`; the environment policy `main`/`branch`; no repository secret.
  - Tests: `tests/unit/test_nightly_hosted.py:418`, `:449`.
- **D-217 clause 3** (state only from this file's own runs on `main`). Code: `.github/workflows/nightly-hosted.yml:65-72`. Test: `tests/unit/test_nightly_hosted.py:429`.
- **D-217 clause 4** (the deploy gate first; a stale verdict deploys nothing).
  - Code: `scripts/nightly_hosted.sh:80-84`.
  - Live: run 40230588976.
  - Test: `tests/unit/test_nightly_hosted.py:449` (the deploy step runs `nightly_hosted.sh deploy build/hosted`).
- **#455** (the script the workflow starts is executable). Mode 100755 at `0222150`. Test: `tests/unit/test_nightly_hosted.py:497`.
- **test-ci-yaml's nested-key fix**: `conformance/test-ci-yaml.py:88-92`, proven load-bearing by the agreement check at `:363-377` (mutation probe above).

### Risks queued (delta)
- **R3** `conformance/test-ci-yaml.py:88`, with `:371-377`. **In the stdlib fallback, a step whose keys are indented more than two columns past its `- ` loses those keys.**
  - The skip measures from `step_ind + 2`, not from the column of the step's first key. So for `-   name: Lint` followed by `run: echo skipped`, aligned under `name`, the fallback reads `{'name': 'Lint'}` with no `run`, while PyYAML reads both (probe).
  - The step-command check then skips the step (`if not run: continue`, `:311`).
  - The PyYAML agreement check compares only `(name, uses)` (`:372-373`), so it cannot see the lost `run`.
  - Before this change the fallback read those keys.
  - Not reachable in this tree: no workflow uses that indent, the grade runs on PyYAML, and the fallback refuses `ci.yml` (exit 2). The `REQUIRED` invocations would still fail closed if their only step were written that way.
  - Remedy, upstream of this project with the Tester's M4:
    1. Measure the skip from the first key's column on the `- ` line.
    2. Compare normalised `run` and `if` in the agreement check, beside `name` and `uses`.
    3. Add a nested-`name:` sample and a wide-indent sample to the self-proof.
- **R4** GitHub setting `environments/fly-production`: `can_admins_bypass: true`.
  - Today it is the owner alone: the repository has one collaborator, the admin, who already holds the token.
  - It becomes a gap the day a second admin is added.
  - Revisit then: turn the bypass off, and add the owner as a required reviewer if deploys ever become anything other than the night's own.

## Delta round 2026-10-26 hotfix (0222150..9ef6448)

**Reviewer:** Security-Reviewer subagent, dispatched for the deploy delta before the next hosted deploy. I read the profile, `AGENTS.md`, `docs/security-baseline.md` and `permission-matrix.md` from `main`.
**Independent:** yes. I wrote none of this range's code, tests or records, and none of the Tester's verdicts on it.
**Range:** `0222150b195f2eba06fe33707c1124fcbd8ad70b..9ef64482ae331c65491ef2675289b22caa5db0da` on `integration/hotfix-1026` (not pushed), 20 commits with the Tester's verdict `1a99f07` on top (docs only). Code: `src/app/workflows/refresh.py` (+41/-8, #460, D-225, D-226), `src/app/adapter/main.py` and `pyproject.toml` (the version, #459), `scripts/remove_engine_service.sh` deleted (#461), `.path-refs-allow` (one row), tests `tests/unit/test_release_restamp.py`, `tests/unit/test_app_version.py`, `tests/unit/test_engine_service.py`.
**Reviewed head:** 9ef64482ae331c65491ef2675289b22caa5db0da. I added no test.
**Risk tier:** LOW by the brief (`docs/project-brief.md:110` declares no HIGH path). I read `refresh.py` at MEDIUM depth because it now decides what the deploy's #198 refusal accepts. No auth, PII, payment or migration code is in the range, so the §11 senior-review trigger does not fire.
**Seat:** worktree `review/security-hotfix-1026` at `1a99f07`, under `$TMPDIR`. The main clone's `.venv` interpreter, `PYTHONPATH` set to the worktree's `src` and `PYTHONDONTWRITEBYTECODE=1`. Probes ran from a scratch file outside the tree, against `tmp_path` artifacts. No edit in the main checkout, no network call that changes anything, no launchd, Fly or GitHub write; one read-only `gh issue list`.

**Verdict of this round:** MINOR. BLOCKING 0 · MAJOR 0 · MINOR 1 (M4) · risks queued 2 (R5, R6).

### Findings

#### BLOCKING
- none

#### MINOR
- **M4** `src/app/workflows/refresh.py:1668-1669`, held by `tests/unit/test_release_restamp.py:173-185`. **A D-225 republish skips the serving-bound check, so it can publish, and the night can then deploy, an artifact the engine this release ships refuses to start on.**
  - The bound check (`egress_problems`, D-173 clause 4, #57) lives inside `_reason_to_refuse` (`:1264`). On `same`, `:1668` calls only `_replaced_underneath`, so the candidate is never checked. D-226 clause 1 lists the serving-bound check among the skipped refusals on purpose.
  - Unlike the others, that check does not compare content. It is an absolute property of the candidate under the bounds of the code that will serve it. `src/app/adapter/main.py:698` applies the same function when the engine starts, and in production a problem there refuses the start.
  - Probe: the live artifact was published by `release-aaaaaaa`, and the bound is then lowered (`MODEL_RANKING_MAX_RANKED_ROWS=1`). The same release's cycle returns `1` (unchanged). `release-bbbbbbb`'s cycle returns `0` with `unchanged content, republished as this release's own build (D-225)`, and the record says `served_built_by: release-bbbbbbb`. `egress_problems` on the published file then reports the bound.
  - Why it matters: D-225 fires exactly when the code changes. A release that lowers a bound default (`serving_bounds.py:41`) or adds a bound would republish on its first quiet night, pass `prepare` (the deploy script checks no bound), and ship to Fly an image whose engine refuses to start. `fly.toml` sets no bound variable, so the engine reads the code's defaults. Before D-225 that night stayed `unchanged`, the deploy refused another release's data, and the old machine kept serving. The test's premise, "the live file already serves exactly this", holds only for the old engine.
  - Why MINOR, not BLOCKING: the engine's own start check still fails closed, so oversized data is never served; the cost is availability. No outside party can trigger it, because a bound changes only through reviewed code. And it does not fire for this deploy: `serving_bounds.py` and the bound constants in `main.py` are unchanged in the range, so the live state, built by the previous release under the same defaults, is within them.
  - Remedy (supersedes D-226 clause 1 in part, so it is the owner's ruling): on `same`, run `egress_problems(candidate, bounds_from_env())`. If it reports anything, do not publish. Return the unchanged outcome with the bound named in the reason, so the night is not counted as a refusal (D-226's concern) and the deploy refuses as it did before D-225. Then turn `tests/unit/test_release_restamp.py:173-185` around: it should assert that the file is not replaced. Fix this before any release that touches `src/app/workflows/serving_bounds.py`.

#### PASS (with evidence)
- **The republish launders nothing past the #198 refusal.**
  - What is published is the running release's own fresh candidate (`refresh.py:1696`). It is published only when its served digest equals the live one (`:1645`), so it serves the same content.
  - It runs only after the W-047 re-read (`:1668`, `_replaced_underneath` at `:1285-1300`). Probe: `tests/unit/test_release_restamp.py:150-170` passes, so a writer that replaces the artifact mid-cycle is never overwritten and never relabelled.
  - Rows carried forward from the live file for a source that failed (D-156) were already published on every changed night, judged only against that same live file. The republish adds no new way for another builder's rows to ship.
- **Who controls `APP_BUILD` in the night.** Only `scripts/nightly_hosted.sh:55` sets it, from the checkout's own `HEAD`. The refresh and prepare legs run beside no token (`:38-45`), and the deploy leg unsets `DEPLOY_ACCEPT_DATA_FROM` (`:48`, `:90`). The deploy re-derives `HEAD_SHORT` from its own checkout and refuses any prepared stamp that is not `release-<HEAD>-data-<digest>-from-<HEAD>` (`scripts/deploy_hosted_engine.sh:100-106`). A cycle with no `release-` stamp never republishes (`refresh.py:1010-1012`; test `tests/unit/test_release_restamp.py:60`).
- **A crafted `.refresh.json` can force a publish, and that is harmless.**
  - Probe: a record whose `served_built_by` is a list, another release or missing makes the cycle publish (`refresh.py:1013-1017`; tests `:76`, `:112`).
  - What it forces is the publish of this release's own same-content build, after the re-read. That is the outcome D-225 intends.
  - The opposite forgery, a record that names the running release, keeps the cycle unchanged (probe: exit `1`). The deploy already trusts that label (`deploy_hosted_engine.sh:121-132`, `:141`), so the forgery gives nothing it did not give before this range.
  - The record sits beside the artifact in one trust domain: whoever can write one can write the other. In the night, both come only from the workflow's own runs on `main` (D-217 clause 3).
- **Skipping the content refusals lets nothing degraded through, M4 aside.** Every input of `degradations` and `upward_anomalies` is fixed by the digest (`refresh.py:762-876`), with two exceptions:
  - The surface boards' model ids. These come from the release's own alias and registry data, not from a feed, and re-keying them is what D-225 exists to ship.
  - The own board's unranked rows. They reach users only through the floor, which is hashed (`:820`).
  - Gaps in the digest's coverage (R5) are gaps those guards cannot see either.
- **The `json.loads` signal** (`refresh.py:1014`). It catches `OSError` and `ValueError`, which includes `JSONDecodeError` and `UnicodeDecodeError`, and treats a record that is not an object as another builder's (`:1017`). It reads only the refresh's own record, in the state directory. Probe: a record nested 200,000 deep raises `RecursionError`, but first in the pre-existing `_read_last_ok` (`:1306`), and the cycle fails closed: the artifact is byte-identical, and no candidate or scratch file is left. See R6.
- **#459.** `APP_VERSION` and `pyproject.toml` say `0.2.0` (`src/app/adapter/main.py:83`, `pyproject.toml:9`). `/health` already served the version, so nothing new is disclosed. `tests/unit/test_app_version.py:44-48` fails closed on an empty `docs/releases/`.
- **#461.**
  - The remover is deleted by a commit, not by an `rm`.
  - The Bash guard still refuses its name (`.claude/hooks/bash_guard.py:424`), which is safe: it refuses a file that is gone. The owner-actions row that retires the guard rule is the owner's.
  - The `.path-refs-allow:153` row is exact: no wildcard, the one deleted path. It carries a reason (#461, D-224 clause 3) and sits in the section for retired files.
  - The owner-actions edits change status cells and one row's text. No command added in the range writes anything the agent may not.
- **Destructive operations and authority.** No commit in the range adds `reset --hard`, a force push, `rm -rf`, `DROP`, or a write under `.claude/`, `.githooks/` or `.github/workflows/**` (`git diff --name-status 0222150..1a99f07`).

### Gates passed (delta)
- [x] Secret scan green: `make secrets` on `6411610`, no leaks (dispatcher). Re-run here: `gitleaks git --log-opts=0222150..1a99f07` reports `17 commits scanned`, `no leaks found`.
- [x] `make deps` (pip-audit --strict) green on `6411610` (dispatcher). No lock or dependency range changed; `pyproject.toml` changes only `version`.
- [x] `make slopsquat` PASS: 20 declared, 0 suspect (dispatcher). No new third-party import: `tests/unit/test_app_version.py` imports `re`, `tomllib`, `pathlib` and `fastapi.testclient`, all already in use.
- [x] Default-deny preserved: no new route or external surface. The deploy's #198 refusal and `DEPLOY_ACCEPT_DATA_FROM` are unchanged (`scripts/deploy_hosted_engine.sh` is not in the diff).
- [x] Permission matrix not violated: no agent write to `.claude/`, `.githooks/`, `.github/workflows/**`, `Dockerfile` or `fly.toml`.
- [x] Prompt-injection hygiene: nothing in the range feeds fetched text to a model or an agent, and no diff content tried to change policy.
- [x] Auth/PII and the human-review trigger: not applicable (no HIGH path; no auth, PII, payment or migration code).
- [x] SAST: `bandit` and `semgrep` are not installed in this seat. `ruff check --select S` on `src/app/workflows/refresh.py` and `src/app/adapter/main.py` passes ("All checks passed!"), and `pyproject.toml:75` keeps `S` in the gate's ruff set. Conformance PASS, 33 tests (dispatcher, `6411610`). Tests here: `tests/unit/test_release_restamp.py`, `test_app_version.py` and `test_engine_service.py` give `21 passed` at `1a99f07`. The coverage-floor message is expected on a partial run.

### Acceptance criteria evidence (delta)
- **D-225 clause 1** (a release republishes over another builder's or a missing record). Code: `src/app/workflows/refresh.py:1006-1017`, `:1645-1646`. Tests: `tests/unit/test_release_restamp.py:35`, `:76`, `:112`, `:126`.
- **D-225 clause 3** (no churn for the same release or a cycle without a release stamp). Code: `refresh.py:1010-1012`, `:1017`. Tests: `tests/unit/test_release_restamp.py:51`, `:60`.
- **D-226 clause 2** (the re-read runs on a republish). Code: `refresh.py:1668`, `:1285-1300`. Test: `tests/unit/test_release_restamp.py:150`.
- **D-226 clause 1** (the content refusals are skipped). Code: `refresh.py:1668-1669`. Test: `tests/unit/test_release_restamp.py:173` (the serving-bound part is M4).
- **#459**. Code: `src/app/adapter/main.py:83`, `pyproject.toml:9`. Tests: `tests/unit/test_app_version.py:39`, `:44`.
- **#461**. The deletion of `scripts/remove_engine_service.sh` at `1ab57a0`, and `.path-refs-allow:153`. Its documented-paths gate is `conformance/test-documented-paths.py`, conformance PASS (dispatcher).

### Risks queued (delta)
- **R5** `src/app/workflows/refresh.py:762-876` against `src/app/workflows/standings.py:96-130`. **The digest does not cover everything `/v1/boards` serves.**
  - On a surface's own board, a standing names the model's id (`_Row.model` is `s.model_id`), while the digest hashes the ranked row's display name.
  - On an undeclared-surface board, the standing's `effort` and the price filter (`px_median`) are not hashed: only `raw_name|model_id|score` are (`:841-843`).
  - Before this range, a change confined to those fields was never published. Now it ships once per release, on the first quiet night, and no guard looks at those fields on either path.
  - Not exploitable: ids come from the release's own data. But D-225's "Revisit when: the fingerprint stops covering everything the deploy ships" is already true of the public artifact, which carries the whole database minus `plans` (`src/app/workflows/public.py:33-46`).
  - Revisit with the next change to the fingerprint: hash the standings payload itself, or narrow D-225's wording to what `/v1` serves.
- **R6** `src/app/workflows/refresh.py:1014`, `:1049`, `:1306`. **A record nested deeper than the interpreter's recursion limit raises `RecursionError`, which none of the record readers catch.** The cycle fails closed (probe: the artifact is unchanged and the scratch files are gone), but the crash handler's own `write_status` raises again, so no record of the crash is written. Same class as #466; fold it into #466's fix by catching `RecursionError` beside `ValueError`, or by bounding the record's size before parsing.

## Delta round 2026-10-27 (9ef6448..50c4764)

**Reviewer:** Security-Reviewer subagent, dispatched by `/going-live` step 2 for the deploy delta before tonight's hosted deploy. I read the profile, `AGENTS.md`, `docs/security-baseline.md` and `permission-matrix.md` from `main`.
**Independent:** yes. I wrote none of this range's code, tests or records, and none of the Tester's verdicts on it.
**Range:** `9ef64482ae331c65491ef2675289b22caa5db0da..50c4764bd94ffaa21201eaffaa6892f65c07e811` on `release/v0.2.0`, 11 commits, with the Tester's verdict `96c6791` on top (docs only). Code: `.claude/hooks/bash_guard.py` (-20/+2) and `.claude/settings.json` (the re-pin), both the owner's patch `b9b7c1b` (#470, D-224, #284, no `GP-Agent` trailer); `tests/unit/test_bash_guard_bounds.py` (`b9b7c1b`, then the Tester's `50c4764`); `ios/ModelRanking.xcodeproj/project.pbxproj` (`b72de72`, build 6). The rest is records.
**Reviewed head:** 50c4764bd94ffaa21201eaffaa6892f65c07e811. I added no test.
**Risk tier:** LOW by the brief (`docs/project-brief.md:110` declares no HIGH path). `make review-need` routes the range to security because it changes gate or control code (#283). I read the guard change at MEDIUM depth. No auth, PII, payment or migration code is in the range, so the §11 senior-review trigger does not fire.
**Seat:** worktree `review/release-security-1027` at `50c4764`, under `$TMPDIR`. The main clone's `.venv` interpreter with `PYTHONPATH` at the worktree's `src`. Probes loaded the guard at `9ef6448` and at `50c4764` as modules from a scratch directory outside the tree and only called `judge_call`, which judges and runs nothing. No edit in the main checkout, no network call, no launchd, Fly or GitHub access.

**Verdict of this round:** MINOR. BLOCKING 0 · MAJOR 0 · MINOR 1 (M5) · risks queued 0.

### Findings

#### BLOCKING
- none

#### MINOR
- **M5** `.claude/hooks/bash_guard.py:243-262` (the "Not held, by class" list). **The retirement took out the line saying that `launchctl` itself, a script that runs an installer, and a renamed copy are not held, but those classes are still not held.**
  - Removed in `b9b7c1b`: "the owner's launchd service changed by `launchctl` itself, by a script that runs the installer, or by a copy of it under another name (#284)".
  - Probe, both guard versions: `launchctl bootstrap gui/501 ~/Library/LaunchAgents/com.ilgar.modelranking.engine.plist`, `launchctl bootout ...`, `cp x.plist ~/Library/LaunchAgents/`, `echo x > ~/Library/LaunchAgents/a.plist` and `plutil -replace ... ~/Library/LaunchAgents/a.plist` are all allowed. No rule caught them before this range, and none catches them now.
  - `permission-matrix.md`, `docs/refusals.md` and `docs/security-baseline.md` do not name `launchctl` or `LaunchAgents` either (`git grep -n -i "launchctl\|launchd"` finds nothing in them). The guard's list was the one place that said it.
  - Why it matters: the list exists "so nobody believes otherwise". An agent that changes the owner's machine through a LaunchAgent is still an unguarded class. The watchlist row (`docs/watchlist.md:53`) names "a launchd service ... again" as the trigger that brings the rule back, but nothing tells the next reader that the gap exists today.
  - Why MINOR: the removal weakens no refusal, as the differential below shows. The owner's service is gone (the remover ran before `1ab57a0`, D-224 clause 3), and the text is documentation only.
  - Remedy, the owner's (the agent may not write `.claude/`): at the next guard patch, put back one class line without the script names, for example "the owner's machine changed through `launchctl`, or a plist written under `~/Library/LaunchAgents` (#284)", then `make guard-pin`. Until then, a row in `docs/owner-actions.md`.

#### PASS (with evidence)
- **Is any refusal weakened?** No.
  - Differential: I fed 850 commands to `judge_call` of both guard versions, with no deploy gate (an empty `OWN` and `$CLAUDE_PROJECT_DIR`). The commands were every string literal in `tests/unit/test_bash_guard_bounds.py` at `9ef6448`, plus 30 probes: `launchctl`, LaunchAgents writes, restore-then-run, glob program words, the deploy script in every form, `.claude/` writes, `core.hooksPath`, `fly deploy`, `rm -rf ~` and a force push.
  - Exactly 23 verdicts changed. Each one went from refused to allowed, and each command names `install_engine_service.sh` or `remove_engine_service.sh`. No other command's verdict changed, and none changed reason.
  - Both scripts are gone from the tree (`eefbe5f` deleted the installer, `1ab57a0` the remover; `git ls-files` lists neither). The retired rule could only refuse a name with nothing behind it.
- **Restoring the deleted installer is still refused.** `git checkout eefbe5f^ -- scripts/install_engine_service.sh && scripts/install_engine_service.sh` is refused by both versions as a destructive `git checkout` (C.9). `git show eefbe5f^:scripts/install_engine_service.sh | bash` is refused at `50c4764` as a shell reading its commands from a pipe. A copy written under another name and then run (`bash x.sh`) was never held: it is "code another program runs" (`bash_guard.py:246`), and that line stays.
- **The removal is exact.** The patch removes the `LAUNCHD`, `LAUNCHD_REMOVE`, `LAUNCHD_READ_ONLY` and `LAUNCHD_SCRIPT` constants, the two names from `GUARDED`, the one `judge_words` branch and its two docstring paragraphs. The remaining `GUARDED` set (`bash_guard.py:414-415`) and the deploy script's rule (`:413`, `:1745`) are byte-identical in meaning. `git grep` finds no remaining reference to the retired names in code. The test file's surviving mentions are comments, and `tests/unit/test_engine_service.py` asserts their absence.
- **The pin is the guard's actual file.** `shasum -a 256 .claude/hooks/bash_guard.py` at `50c4764` gives `36cf17e8484a9cc4740aa2ed2e6e52fafa7979590d916390f1d86bd28ada0961`. That is the only 64-hex value in `.claude/settings.json`, at `:79` (Write/Edit hook) and `:90` (Bash hook), and both short forms in the messages say `36cf17e8484a`. The old guard at `9ef6448` hashes to `728db666f6c2...`, the old pin. `.claude/hooks/guard_pin.py --check` gives `guard-pin PASS ... 36cf17e8484a`. No other file pins the guard: `728db666` survives only in two earlier review records.
- **A later edit cannot slip past the pin.** Each hook hashes `$r/.claude/hooks/bash_guard.py` and runs that same path only on a match, otherwise exit 2 (`onFailure: block`). An unpinned edit therefore fails closed, and both the guard and `settings.json` sit under `.claude/`, which the Write/Edit hook and the Bash guard refuse to agents. The hash-then-run window predates the range and needs a `.claude/` writer to use it.
- **The Tester's `50c4764` restores the right case.** `tests/unit/test_bash_guard_bounds.py:737` (`bash scripts/deploy_hosted_engine.sh --help`, `sh scripts/deploy_hosted_engine.sh --version`) holds a guarded script file, not a `-c` string, read past a shell's trailing `--help` (`bash_guard.py:2750-2752`). A shell treated as "help only" would let the deploy script run and turn the test red. `:755` keeps an all-caps directory and file case for the deploy script.
- **Build 6** (`b72de72`): `project.pbxproj` changes only `CURRENT_PROJECT_VERSION` 5→6 in four configurations. Signing style, bundle ids, entitlements and `Info.plist` are unchanged.
- **Authority.** The `.claude/` change is the owner's own commit (`b9b7c1b`, no `GP-Agent` trailer, merged through PR #470). No agent commit in the range writes `.claude/`, `.githooks/` or `.github/workflows/**`. No commit adds `reset --hard`, a force push, `rm -rf` or `DROP`, and no commit message carries AI attribution: the only "claude" hits are the `GP-Agent: claude-code` trailers and a `.claude/` path.

### Gates passed (delta)
- [x] Secret scan green: `make secrets` on `f32cdbf`, no leaks found (dispatcher). Re-run here: `gitleaks git --log-opts=9ef6448..50c4764` gives `no leaks found`.
- [x] `make deps` green on `f32cdbf` (dispatcher). No lock, `pyproject.toml` or requirement changed in the range.
- [x] `make slopsquat` PASS on the same manifest (dispatcher). There is no new import: the test file's edits are parameter strings.
- [x] Default-deny preserved: no route, endpoint or external surface added. The control change removes a rule over deleted files only (differential above).
- [x] Permission matrix not violated: the `.claude/` change is the owner's patch. It is recorded as a retired control in `docs/watchlist.md:53`, with the trigger that brings it back.
- [x] Prompt-injection hygiene: nothing in the range feeds fetched text to a model or an agent, and no diff content tried to change policy.
- [x] Auth/PII and the human-review trigger: not applicable (no HIGH path; no auth, PII, payment or migration code).
- [x] SAST: no `src/` file changed, so there was nothing new for `ruff --select S` or `bandit`. Conformance PASS, 33 tests (dispatcher). Run here at `50c4764`: `tests/unit/test_bash_guard_bounds.py` gives `686 passed`, and `conformance/test-bash-guard.py` reports 591 tool calls with 0 wrong verdicts. The coverage-floor message is expected on a partial run.

### Acceptance criteria evidence (delta)
- **D-224 / #284** (the guard's rules for the deleted launchd installer and remover retire with them). Code: `.claude/hooks/bash_guard.py:413-415` (`GUARDED` without them) and `:1745` (only the deploy script's rule left in that place). Tests: `tests/unit/test_bash_guard_bounds.py:737` and `:755` (the guarded-script `--help` case and the case-insensitive name now held by the deploy script). The differential above shows no other verdict changed. Record: `docs/watchlist.md:53`.
- **The re-pin.** `.claude/settings.json:79`, `:90` equal the guard's sha256. Check: `.claude/hooks/guard_pin.py --check` PASS.
- **Build 6.** `ios/ModelRanking.xcodeproj/project.pbxproj`, `CURRENT_PROJECT_VERSION = 6` in all four build configurations.

### Risks queued (delta)
- none

## Delta round 2026-10-27 night-1027 (50c4764..718cae4)

**Reviewer:** Security-Reviewer subagent, dispatched for the deploy delta before tonight's hosted deploy. I read the profile, `AGENTS.md`, `docs/security-baseline.md` and `permission-matrix.md` from `main`.
**Independent:** yes. I wrote none of this range's code, tests or records, and none of the Tester's verdicts on it.
**Range:** `50c4764bd94ffaa21201eaffaa6892f65c07e811..718cae416dc4b20ab9a39a10295b8e6b61aadfd9` on `integration/night-1027`, with the release Tester's round (`07a7fc6` tests, `4a19f6b` verdict) inside it. Code: `src/app/workflows/refresh.py` (+160/-17: #474, D-227, `_why_unchanged`; #476, D-228, `parse_accepted_respellings`, `respelled`), `data/accepted-cuts.yaml` (the first `respellings` entry: 27 `text_to_image` pairs, until 2026-11-10), tests `tests/unit/test_accepted_respellings.py` (new), `tests/unit/test_accepted_cuts.py`, `tests/unit/test_release_restamp.py`. #473 is records only (the owner's guard patch lives in a gitignored `build/` file, outside this range).
**Reviewed head:** 718cae416dc4b20ab9a39a10295b8e6b61aadfd9. I added no test.
**Risk tier:** LOW by the brief (`docs/project-brief.md:110` declares no HIGH path). `make review-need RANGE=50c4764..HEAD` routes the range to security for one signal, "policy edit: data/accepted-cuts.yaml" (D-221 clause 4). I read the refresh change at MEDIUM depth, because the file is an exception to four refresh guards (D-128, D-132, D-159, D-164). No auth, PII, payment or migration code is in the range, so the §11 senior-review trigger does not fire.
**Seat:** worktree `review/release-security-1027b` at `718cae4`, under `$TMPDIR`, with its own `.venv` from `make install` (the hash-checked locks), `app.__file__` resolving into the worktree, and the gitignored `advisor.db` copied in. Probes ran from a scratch directory outside the tree with `python -I`, against hand-built `ServingSummary` values and parser input; none wrote the tree. No edit in the main checkout, no network call beyond the locked install, no launchd or Fly access, and GitHub read-only (`gh issue view 467 475 477`, `gh issue list`).

**Verdict of this round:** MINOR. BLOCKING 0 · MAJOR 0 · MINOR 2 (M6, M7) · risks queued 1 (R7). Nothing here blocks tonight's deploy.

### Findings

#### BLOCKING
- none

#### MINOR
- **M6** `src/app/workflows/refresh.py:443-454` (`_respelled_ids`), applied by `:414-440`. **A pair moves its whole model, so one listed name excuses every row of the old model and admits every row of the new one, listed or not.**
  - The pair `old -> new` is tested by name, but what it changes is model-level: `respelled` rewrites every `LinkedRow` of the candidate's model `n` as the served model `o` (`_moved_rows`, `:457-461`). Any other row of `o` that left the board, and any other row that arrived linked to `n`, are then read as kept, as long as the counts match.
  - Probe: a served board of 6 rows, three of them one model `o` (`seedream-4-2k`, `seedream-4-fal`, `seedream-4-hr`). The candidate has three rows of a new model `n` (`Seedream 4.0 (2K)`, `Seedream 4.0 (fal)` and `UNLISTED`). With no pair, the guards refuse: "would lose 3 of 6 rows" and "would be 3 of 6 rows this artifact has never seen". With the one pair `seedream-4-2k -> Seedream 4.0 (2K)`, nothing is refused. Two unlisted old names and one unlisted new name rode on that one pair.
  - D-228's rationale says pairs "name exactly the rows the owner accepted". For cuts, D-221 clause 2 ruled the opposite after the #418 review: a cut excuses "a row by its own raw name, never by model". The re-spelling exception brought back the by-model reading that cuts gave up, and no ADR records that choice. `tests/unit/test_accepted_respellings.py:276` holds a model with two rows under the same raw name, never a model with two names, one of them unlisted.
  - Why MINOR, not BLOCKING: the latitude matches what a model that keeps its id already gets (a `LinkedRow` ignores raw names, D-179). Using it needs an upstream that sends a listed new name deriving a model the board never had, and only rows that link to that same derived id ride along. It is bounded to `text_to_image`, to the night of the first publish (after it the pairs are inert, `:447-450`), and to 2026-11-10. The Tester measured tonight's board as 82 rows in and 82 out.
  - Remedy: in `_respelled_ids`, accept a found `(n, o)` only when every raw name of `o` on the served board is a listed old name and every raw name of `n` in the candidate is the listed new name of one of them, i.e. `before[o] <= pairs.keys()` and `after[n] == {pairs[x] for x in before[o]}`. Add the probe above as a test. Alternatively, amend D-228 so it says the excuse is by model and why, and correct the "exactly the rows" rationale. File before the next `respellings` entry.
- **M7** `src/app/workflows/refresh.py:321-330` (`_accepted_doc`, through `src/app/workflows/yaml_guard.py:104`), and `:338`, `:390`. **A duplicate mapping key in the policy file silently overrides the first, and a non-scalar `board:` crashes with `TypeError` instead of the schema error.**
  - PyYAML's `safe_load` keeps the last of two equal keys. Probes against `parse_accepted_respellings`:
    - two lines `"a": "B"` then `"a": "C"` under `pairs:` parse as `{'a': 'C'}`;
    - an entry whose first key is `board: coding` and a later one `board: text_to_image` parses as `text_to_image`;
    - two `until:` keys keep the second;
    - a second top-level `respellings: []` drops the first list without a word.
  - The file is policy that a security review reads line by line (D-221 clause 4). The new `pairs` map is its first map whose keys are data, 27 of them in one block, so a later duplicate can quietly retarget a pair the reviewer read earlier. Each override still has to pass the schema, the ADR (which must name the effective board) and the 30-day cap, so the exception cannot widen past what a well-formed entry could say. The risk is that the reviewed text and the effective policy differ.
  - `board: [text_to_image]` or `board: {x: 1}` raises `TypeError: unhashable type` at `board not in known` (`:338` for cuts, `:390` for re-spellings), not `AcceptedCutError`. The night still fails closed: `main` records `crashed: TypeError` and exits `EXIT_FAILED` (`:1921-1926`), and nothing publishes. Only the message is wrong. This was already true of cuts before the range.
  - Why MINOR: every case fails closed or narrows to a schema-valid entry, and a duplicate is visible in the diff a reviewer reads.
  - Remedy: refuse duplicate keys in `_accepted_doc`, or for every curated YAML in `safe_load_bounded`. Walk the composed node (it is already composed at `yaml_guard.py:125`) and refuse any `MappingNode` whose key values repeat. Check `isinstance(board, str)` before `board not in known` in both checkers. Add one test per shape.

#### PASS (with evidence)
- **D-227 closes M4, and the bound check now covers every publish path.** `_why_unchanged` (`refresh.py:1408-1424`) runs `egress_problems(candidate, bounds_from_env())` on every `same` cycle that would republish under D-225. If the candidate is past a bound, the cycle returns `EXIT_UNCHANGED` with the bound named, and nothing is published (`:1790-1806`). The other paths already ran it first: `_reason_to_refuse` (`:1387`) covers a first artifact and a moved night. A `same` night that would not republish publishes nothing, so it needs no check. `tests/unit/test_release_restamp.py:173` reproduces my M4 probe (`MODEL_RANKING_MAX_RANKED_ROWS=1`, a second release). It now asserts `EXIT_UNCHANGED`, a byte-identical served file, `served_built_by` still the first release and `consecutive_refusals == 0`, and it still refuses a moved night at the bound. `live_fingerprint=fresh.digest` (`:1796`) equals `live.digest`, because `quiet` implies `same`. A bad bound variable raises in `bounds_from_env` and fails the cycle closed, as it did on the other path. #467 is still open: it is closed when its PR merges.
- **Nothing published differs from the candidate as built.** `respelled` returns `dataclasses.replace(candidate, ...)` with the candidate's `digest` (`:440`). Only `board`, `boards`, `models` and `spellings` change, and those are inputs to the guards and the record. `surfaces`, `eligible`, `median_price`, `displays` and `accessible` keep their candidate values, so the count, budget and median guards still see the candidate as built. The publish is `candidate.replace(target)` of the built file (`:1841`). `candidate_fingerprint`, the deploy stamp's digest and the `same` decision all read the unchanged digest. `_judged` asserts this (`tests/unit/test_accepted_respellings.py:52`), and so does `:288`. The summary is never written to disk: only `RefreshOutcome` is recorded, and its `renamed` names each accepted pair as `old -> new on <board>`, which is D-228 clause 3 (probe output: `old0 -> NEW0 on text_to_image's board`).
- **A pair cannot hide a real loss, and cannot carry an injected set past its own names (M6's model latitude aside).** Probes with hand-built summaries, a 12-row board:
  - four listed new names linked to models the board already had stay refused: "would lose 4 of 12", three reasons (`now[new] not in before`, `:450`);
  - a revert after the publish, old names coming back, is refused: inert, because `old in was` fails;
  - the listed swap plus unlisted injected models is judged as before, because the injected rows are not moved.

  The shapes the Tester added (`tests/unit/test_accepted_respellings.py:247-273`: the old model stayed, onto a kept model, the old name stayed, the new name was served, after the publish) each hold one condition of `:448-450` on its own. `:95` holds the one-to-one rule. A pair named for one board changes nothing on another (`:69`). Unlinked rows are never moved (`_moved_rows` keeps `UnlinkedRow` as it is), and an unlinked new name is not in `now`, so its pair is inert. The one case that passes by design is an upstream that removes a listed old model and adds a different model under exactly the listed new name: that is the owner's acceptance of that name (R7).
- **A malformed or hostile file fails closed.** 24 probes against `parse_accepted_respellings`:
  - Raise `AcceptedCutError`: an alias bomb (refused by the expansion bound, "expands to 1234567909 nodes"); nesting 5,000 deep (refused by the depth guard); an unhashable mapping key; a `!!python/object/apply` tag (`safe_load`: no constructor); int, bool and null names or values; a name with no letter or digit; a `datetime` `until:`; an `until:` 44 days out; an ADR the log does not hold; a blank reason; one board named twice; `respellings:` null; `cuts` missing.
  - Accepted as schema-valid: a YAML merge key (`<<: *p`) inside `pairs`. The merged pairs are checked like any other, and the schema rejects a merge at the top level. Duplicate keys are M7.
  - An `AcceptedCutError`, or anything else the loader raises, propagates out of `_cycle` (`:1784`). `main` turns it into `EXIT_FAILED` with nothing published (`:1921-1926`). `tests/unit/test_accepted_respellings.py:202` holds this through the real entry. The loader runs on every cycle, including `same` nights and a first artifact. So a broken or expired file now stops nights the cuts loader never reached. That is closed, not open, and its dated instance is the Tester's M7 (#477, open).
- **The ADR and `until:` rules hold for re-spellings exactly as for cuts.** Both checkers call the one `_check_terms` (`refresh.py:348-359`). It requires an ADR id that is a live header of `docs/decisions.md` outside any code fence, not superseded, and naming the board as a whole word (`_check_cut_adr`, `:477-489`), a non-blank reason, and `today <= until <= today + 30` (`MAX_CUT_DAYS`). Probes above refuse each. D-228 names `text_to_image`, and the committed entry's `until: 2026-11-10` is 14 days out. The re-spelling checker adds what cuts do not need: exactly the five keys, `pairs` a non-empty map of string to string, no identity pair, no shared target, and no name both old and new (`:384-400`). The board may be a surface as well as a declared board (`:372`), as D-228 clause 1 and the D-221 amendment record. The cuts parser accepts a file that holds re-spellings without reading them (`:327`), and only `_cycle` consumes them (`:1784`). So no reader skips their validation: `git grep` finds no other consumer of `data/accepted-cuts.yaml` outside tests and `scripts/review_need.py:90`.
- **The routing still sees the file.** `scripts/review_need.py:90` lists `data/accepted-cuts.yaml` as an exception file, and its signal routed this range here.
- **Destructive operations and authority.** No commit in the range adds `reset --hard`, a force push, `rm -rf` or `DROP`, or writes `.claude/`, `.githooks/` or `.github/workflows/**` (`git diff --name-only 50c4764..718cae4`: ten files, all under `data/`, `src/`, `tests/` and `docs/`). Every agent commit carries a `GP-Agent:` trailer (`claude-code` or `tester`), and none carries AI attribution. The new owner-actions row (#473) hands the owner a patch with a pinned sha256 and `make guard-pin`. The agent did not write the guard.

### Gates passed (delta)
- [x] Secret scan green: `make secrets` at `ac7bba9`, no leaks found (dispatcher). Re-run here: `gitleaks git --log-opts=50c4764..718cae4` gives `no leaks found`. The 27 pairs are public model names.
- [x] `make deps` green at `ac7bba9`, "No known vulnerabilities found" (dispatcher). No lock, `pyproject.toml` or requirement changed in the range.
- [x] `make slopsquat` PASS (dispatcher). There is no new import: `git diff 50c4764..718cae4 -- src` adds no `import` line. The new test imports `datetime`, `sqlite3`, `pathlib`, `pytest` and `app` modules, all already in use.
- [x] Default-deny preserved: no route, endpoint or external surface added. The exception is opt-in per board and per pair, and an absent file accepts none (`refresh.py:403-411`).
- [x] Permission matrix not violated: no agent write to `.claude/`, `.githooks/`, `.github/workflows/**`, `Dockerfile` or `fly.toml`.
- [x] Prompt-injection hygiene: upstream names reach only the night's record (`renamed`), as before the range. Nothing feeds fetched text to a model or an agent, and no diff content tried to change policy.
- [x] Auth/PII and the human-review trigger: not applicable (no HIGH path; no auth, PII, payment or migration code).
- [x] SAST: `bandit` and `semgrep` are not installed in this seat. `ruff check --select S src/app/workflows/refresh.py src/app/workflows/yaml_guard.py` gives "All checks passed!". Conformance PASS, 33 tests, 0 failing (dispatcher, `ac7bba9`). Tests here at `718cae4`: the three delta files give `106 passed`, and `tests/unit -k "refresh or cut or respell or restamp or yaml or egress or bound"` gives `1260 passed, 1 skipped` (the Epoch bundle test, which needs the owner's download). The coverage-floor message is expected on a partial run.

### Acceptance criteria evidence (delta)
- **D-227 clauses 1-2** (a republish runs the bound check; past a bound it stays unchanged, names the bound, and counts no refusal). Code: `src/app/workflows/refresh.py:1408-1424`, `:1790-1806`. Test: `tests/unit/test_release_restamp.py:173`.
- **D-227 clause 3** (the other content refusals stay skipped on a republish; the re-read stays). Code: `refresh.py:1813-1814`. Tests: `tests/unit/test_release_restamp.py:35`, `:150`.
- **D-228 clause 1** (the schema, a cut's terms, fails closed). Code: `refresh.py:321-330`, `:348-359`, `:366-400`. Tests: `tests/unit/test_accepted_respellings.py:116`, `:122`, `:148`, `:153`, `:202`, `:208`.
- **D-228 clause 2** (a pair is judged as the row it was, only when it is a re-spelling; one board; one to one). Code: `refresh.py:414-454`, `:1784`. Tests: `tests/unit/test_accepted_respellings.py:56`, `:64`, `:69`, `:74`, `:87`, `:95`, `:191`, `:268`, `:276` (M6 is the part no test holds).
- **D-228 clause 3** (what is published is the candidate as built; the record names each pair). Code: `refresh.py:440`, `:1787`. Tests: `tests/unit/test_accepted_respellings.py:52`, `:288`.
- **D-228 clause 4** (the first entry). `data/accepted-cuts.yaml:16-49`, 27 pairs, `until: 2026-11-10`. Test: `tests/unit/test_accepted_respellings.py:208`. Its expiry is the Tester's M7 (#477).

### Risks queued (delta)
- **R7** `data/accepted-cuts.yaml:16-49`. **Until tonight's first publish, the 27 listed new names are trusted as successors whatever model they derive.**
  - An upstream that dropped a listed model and added a different one under exactly its listed new name would pass the board and novelty guards. Probe "Hostile listed-name swap": 0 reasons. That is the acceptance D-228 makes, and scores were never guarded.
  - The window closes on its own. The first night that publishes makes every pair inert (the served board holds the new names), and the entry fails the refresh after 2026-11-10.
  - Revisit: remove the entry in the PR that follows the first publish, which #477 already asks for. A second `respellings` entry should name the measured candidate ids beside the names, so a pair binds a model as well as a name.

## Delta round 2026-10-29 night-1028 (718cae4..c29392c)

**Reviewer:** Security-Reviewer subagent, dispatched for the deploy delta before build 7's upload and the merge of #483. I read the profile, `AGENTS.md`, `docs/security-baseline.md` and `permission-matrix.md` as the session loaded them; nothing in the range edits them.
**Independent:** yes. I wrote none of this range's code, tests or records, none of the Tester's verdicts on it, and neither per-fix security verdict in it (`fix-issue-477-security.md`, `fix-issue-444-security.md`).
**Range:** `718cae416dc4b20ab9a39a10295b8e6b61aadfd9..c29392c6847ef1d3857711ed00bc8d9263efcd37` on `integration/run-night-1028` (draft PR #483), 33 files. The record is `docs/plans/run-night-1028.md`, the rulings D-229. Code: `src/app/workflows/refresh.py` (#453 the build child, #466 `write_status`, #478 `_respelled_ids`, #479 the board type), `src/app/workflows/build.py` (#453 `--fetch-seconds`), `src/app/workflows/yaml_guard.py` (#479 `unique_keys`), `scripts/deploy_gate.py` and `scripts/review_need.py` (#444), `conformance/test-ci-yaml.py` (#457), `data/accepted-cuts.yaml` (#477, the D-228 entry retired), `ios/ModelRanking/ContentView.swift`, `Engine/FrontDoor.swift`, `Engine/Language.swift` (#481), `project.pbxproj` (build 7). Tests only: #463, #452, #456, and the release Tester's `0f1837f` (which also adds M9's `accessibilityLabel`).
**Reviewed head:** c29392c6847ef1d3857711ed00bc8d9263efcd37. I added no test. `0f1837f` is the last commit that changes code (`ContentView.swift:610`); `3cddbdd` and `c29392c` change `docs/` only.
**Risk tier:** LOW by the brief (`docs/project-brief.md:110` declares no HIGH path). `make review-need RANGE=718cae4..c29392c` routes the range to security for gate or control code (`conformance/test-ci-yaml.py`, `scripts/deploy_gate.py`, `scripts/review_need.py`), a sensitive name (`scripts/deploy_gate.py`), a new parser of untrusted input (`json.loads`) and policy edits (`data/accepted-cuts.yaml`, the plan). I read it at MEDIUM depth. No auth, PII, payment or migration code is in the range, so the §11 senior-review trigger does not fire.
**Seat:** worktree `review/release-security-1028` at `c29392c`, under `$TMPDIR`, with its own `.venv` from `make install` (the hash-checked locks, D-174), `app.__file__` resolving into the worktree. No `advisor.db` copied in. Probes ran from a scratch directory outside the tree with `python -I` (one, the planted-module probe, with `-P` from a directory holding a planted `app/`); none wrote the tree. No edit in the main checkout, no network call beyond the locked install, no launchd or Fly access; GitHub read-only (`gh issue view 471 493 494`, `gh issue list`).

**Leaned on, not repeated.** `docs/reviews/fix-issue-477-security.md` (MINOR, reviewed head `c9d6584`) for #477-#479, and `docs/reviews/fix-issue-444-security.md` (MINOR, reviewed head `fba96ba`) for #444. After `c9d6584` the policy code changed once, in `a56cf3d`, which I re-probed below. After `fba96ba` `scripts/` and `src/` did not change (`git diff --stat fba96ba c29392c -- scripts src conformance` lists tests only), so I did not re-review the deploy gate; #444's M1-M3 are #494 and its R1 is #493.

**Verdict of this round:** MINOR. BLOCKING 0 · MAJOR 0 · MINOR 1 (M8) · risks queued 2 (R8, R9). Nothing here blocks build 7's upload or the merge of #483 once `make deploy-check` is green; R9 (#493) is the owner's stop and stays open.

### Findings

#### BLOCKING
- none

#### MINOR
- **M8** `src/app/workflows/refresh.py:1185-1188` (`write_status`), with `:1151` (`_another_release_built`), `:1463-1464` (`_read_last_ok`) and `src/app/adapter/nightly.py:143` (`read_record`). **Every reader of the refresh's status record catches `ValueError` but not `RecursionError`, so a deeply nested `.refresh.json` still crashes every cycle: the #466 class by another road.**
  - #466's fix reads a record that is valid JSON but not an object as none (`:1188`), and its test holds `[]`, `"x"`, `3` and `null` (`tests/unit/test_refresh_carry.py:528-538`). `json.loads` on a 200,000-deep array or object raises `RecursionError`, a `RuntimeError`, which none of the four `suppress`/`except` clauses names.
  - Probe, each reader against a status file holding `"[" * 200000 + "]" * 200000`: `write_status` raised `RecursionError`; so did `_read_last_ok`, `_another_release_built` (with `APP_BUILD=release-x`) and `nightly.read_record`. The other shapes I tried were read as before: a 5,000-digit integer, `1e400`, `NaN`, invalid UTF-8, a list `sources_last_ok`, a boolean `consecutive_refusals`.
  - Effect: the cycle fails loud and closed (`main` prints `crashed: RecursionError` and returns `EXIT_FAILED`, `:1960-1965`), but it never rewrites the record, so every later night crashes the same way. That is the "never recovered" state #466 was filed for, and the stale record is the state D-129 forbids. `_read_build_sources` and `_read_build_list` (`:1478-1479`, `:1501-1502`) share the pattern, on files the build child writes.
  - Why MINOR: reaching it needs a write to the engine's volume. The cycle itself writes the record with `json.dumps` and never nests it.
  - Remedy: read the record through one helper that returns `{}` on `OSError`, `ValueError` or `RecursionError`, or for anything that is not a dict, and use it in the four readers (and the two build-report readers). Add the deep-nesting probe to `test_a_previous_record_that_is_not_an_object_is_read_as_none`'s parameters. **Needs a new issue.**

#### PASS (with evidence)
- **#453 closes the first round's M1 and M2.**
  - `-P`: the default child command is `[sys.executable, "-B", "-P", "-m", "app.workflows.build"]` (`refresh.py:1646`), as at `nightly.py:227` and `arena_slices.py:105`. I re-ran M1's probe: a parent with `-P` in a directory that holds a planted `app/workflows/build.py` printed the real build's help, not `PLANTED build`. `tests/unit/test_refresh_build_child.py:154` pins the flags.
  - The cycle's clock: `_Limits` sets `_CycleClock.ends` when it arms the alarm and clears it on close (`refresh.py:132`, `:151`). The child's limit is `min(BUILD_LIMIT_SECONDS, deadline - 120 s - now)` (`:1643`), so the cycle always outlives the child and writes why. A negative remainder kills the child at once: `Popen.wait(timeout=-30)` raised `TimeoutExpired` after 0.0 s, so the night returns `EXIT_BUILD_KILLED` and publishes nothing. Tests: `:171`, and the Tester's wiring test `:182`.
  - The fetch budget: the parent hands the child `--fetch-seconds max(0, ends - now)` (`:1644-1645`), and `build.main` wraps `build()` in `cycle_budget(args.fetch_seconds)` (`build.py:994-1004`). Tests: `test_refresh_build_child.py:211`, `:233`.
  - The progress reader drops `nan` and `inf` stamps (`refresh.py:1682`; test `:256`).
- **`--fetch-seconds`: what a negative, `nan` or `inf` value does.** I probed `_within_the_cycle` under `cycle_budget(v)`:
  - `-5`, `0`, `-inf` and `1e-9` refuse every fetch ("the refresh cycle's time budget is spent"). Each source then fails and carries its last good data (D-156). That is closed.
  - `nan`, `inf` and `1e308` leave each fetch its own deadline (120 s): `nan <= 0` is false and `min(120, nan)` is 120. The budget is off, as for a build run by hand. That is open, but still bounded by the per-fetch deadline and by the parent's kill of the child (`:1643`).
  - The parent cannot send any of them. `FETCH_BUDGET_SECONDS` and `CYCLE_LIMIT_SECONDS` are constants (`:101`, `:109`), `max(0.0, x)` turns a `nan` remainder into `0.0`, and `:.1f` writes only finite numbers here. The child's argv is not an input anyone else controls. R8 queues the hardening.
- **#466:** a non-object record is read as none in `write_status` (`refresh.py:1186-1188`). The other three readers already checked `isinstance(..., dict)` before the range (`:1153`, `:1465`, `nightly.py:146`). M8 is the one shape left.
- **#477-#479, and the #477 round's M1-M4, fixed in `a56cf3d`.** I re-probed through `safe_load_bounded(..., unique_keys=True)` and the two parsers:
  - Refused: a merge key `<<: *p`, the explicit `!!merge` tag, `<<: [*p]`, a quoted `"<<"` written twice, a repeated key inside a sequence's mapping, and a repeated key inside an anchored mapping that is later aliased (`yaml_guard.py:169-175`).
  - A repeated key inside a mapping used as a key is refused by PyYAML's own `ConstructorError`. Constructor-equal keys (`yes`/`true`) still merge, which cannot reach a valid policy, as the #477 round recorded.
  - The walk is linear: 100,000 keys in one mapping took 0.14 s (`Counter`, `:172`; test `test_accepted_respellings.py:371`).
  - `board: [text_to_image]` and `board: {x: 1}` now raise `AcceptedCutError` in both parsers (`refresh.py:340`, `:392`; test `test_accepted_respellings.py:387`).
  - The #477 round's M4 probe (served `A{a1,a2}`, `X{b2,x}`; candidate `B{b1,b2}`, `X{x}`) now moves nothing, and the two-name control still moves `B -> A` (`refresh.py:453-464`).
  - With the D-228 entry gone, the file holds `cuts: []` and no `respellings` (`data/accepted-cuts.yaml:19`), so no exception is live tonight. The Tester's added shape `a-new-name-the-pairs-do-not-list` and the loaders' default (`test_accepted_respellings.py:278`, `:352`) close the #477 round's R1.
- **#444: no loosening after `fba96ba`.** The only later change is the Tester's `Release.yml` case (`tests/unit/test_deploy_gate_444.py:64-68`), which adds a refusal. `scripts/review_need.py:92` adds `docs/devflow-pin.txt` to `EXCEPTION_FILES`, which only adds routing (test `test_deploy_gate_444.py:105`, `:115`).
- **#457 and #456 only tighten.** `conformance/test-ci-yaml.py:262-266`, `:298-302` adds a self-proof sample that fails the check if the fallback parser renames a step after its `with: name:`. Conformance here: `test-ci-yaml PASS: 34 step(s) checked, 0 finding(s)`. `tests/unit/test_nightly_hosted.py:483-494` turns a missing installed nightly workflow from a pass into a failure. Neither touches `.github/workflows/**`.
- **#481 opens no URL and adds no surface.** The guide is static text in both languages (`FrontDoor.swift:221-303`). The caption and help line open a sheet only when the model is not available (`FrontDoor.swift:239`, `ContentView.swift:598-617`, `:699`). The sheet has one button, "Done" (`ContentView.swift:811`). `UIText.openSettings` is declared and drawn nowhere, and #484 holds that exception for the owner. `git grep 'openURL\|UIApplication.*open\|URL(string'` over `ios/ModelRanking` finds the same three `EngineClient.swift` lines as at `718cae4`. `scripts/client_decl_gate.py`: `client-decls PASS: 22 client file(s) in 4 configuration(s)`. The guide says nothing about the reader and logs nothing. M9's label (`ContentView.swift:610`) repeats the caption's own words, so VoiceOver says what the screen shows.
- **Build 7** changes `CURRENT_PROJECT_VERSION` from 6 to 7 in four configurations (`project.pbxproj:239`, `:260`, `:280`, `:296`) and nothing else. Signing style, entitlements, `Info.plist` and ATS settings are unchanged; #488 (`NSAllowsLocalNetworking` in every build) predates the range and is still open.
- **The Tester's tests (`0f1837f`) and the test-only issues (#463, #452).** They add no network: one `respx` mock (`test_terminalbench_4.py:209`), and `Popen` replaced by a recorder. They write only under `tmp_path`. The wiring test arms a real `_Limits(600, 60)` and closes it in `finally` (`test_refresh_build_child.py:198-202`). The `#463` change widens a linearity sample (`test_arena_respelling.py:98`) and loosens no bound. None of them deletes or weakens a security-invariant test.
- **Across the stack.**
  - The fetch budget reaches the child, but the child's limit is the earlier of its own 25 minutes and the cycle's alarm less two minutes. So a slow night is cut source by source at the budget (carried, D-156), not killed whole, and the cycle always writes its record. M8 is the one way that record write still fails.
  - The policy file is now empty of exceptions, so nothing the re-spelling code moves can act tonight. The loader still runs every cycle and fails closed on a malformed file.
  - The deploy gate's exemption narrowed (#444), and the pin file now routes here.
  - Nothing in the range widens a route, an endpoint, a CORS rule or a token's reach.
- **The object store holds no forged object today.** #493's bypass needs a loose tree object rewritten under its id. `git fsck --full --no-dangling` over the shared store (18,422 loose objects, 17 packs) reports no hash mismatch, no missing object and no error; it prints only three `garbage found` warnings (an interrupted fetch's `tmp_pack`/`tmp_idx` and this worktree's `refs` directory). `git fsck --connectivity-only` is clean. So `make deploy-check` on this store reads genuine trees for `718cae4` and `c29392c`. This is evidence about today's store only; it does not close #493.
- **Destructive operations and authority.** No commit in the range adds `reset --hard`, a force push, `rm -rf` or `DROP`, or writes `.claude/`, `.githooks/`, `.github/workflows/**`, `Dockerfile` or `fly.toml` (`git diff --name-only 718cae4..c29392c`). Every non-merge agent commit carries `GP-Agent:` (`claude-code`, or `security-reviewer` on `c845e94`), and none carries AI attribution (`git log --format=%B` for "Co-Authored" or "Generated with": 0).

### Gates passed (delta)
- [x] Secret scan green: `make secrets` at `c29392c`, no leaks found (dispatcher). Re-run here: `gitleaks git --log-opts=718cae4..c29392c` scanned 35 commits and found no leaks.
- [x] `make deps` green (dispatcher, `make gate` PASS at `c29392c`). No lock, `pyproject.toml` or requirement changed in the range.
- [x] `make slopsquat` PASS, cached at the same manifest (dispatcher). There is no new third-party import: `git diff 718cae4..c29392c -- src` adds `contextlib`, `collections.Counter` and two names from `app.clients.protocols`.
- [x] Default-deny preserved: no route, endpoint or external surface added. The app adds a sheet and opens no URL. The policy file holds no exception.
- [x] Permission matrix not violated: no agent write to `.claude/`, `.githooks/`, `.github/workflows/**`, `Dockerfile` or `fly.toml`. #493's remedy is left to the owner, as D-229 clause 3 says.
- [x] Prompt-injection hygiene: nothing feeds fetched text to a model or an agent. No diff content tried to change policy. The plan and D-229 grant only what the dispatcher stated.
- [x] Auth/PII and the human-review trigger: not applicable (no HIGH path; no auth, PII, payment or migration code).
- [x] SAST: `bandit` and `semgrep` are not in the locks. `ruff check --select S` over `build.py`, `refresh.py`, `yaml_guard.py`, `deploy_gate.py`, `review_need.py` and `test-ci-yaml.py` gives "All checks passed!". Conformance PASS, 33 tests (dispatcher). Tests here at `c29392c`: the eleven touched test files (`test_refresh_build_child`, `test_refresh_carry`, `test_accepted_respellings`, `test_accepted_cuts`, `test_deploy_gate_444`, `test_deploy_gate_pin`, `test_nightly_hosted`, `test_arena_respelling`, `test_osworld`, `test_simplebench`, `test_terminalbench_4`) give `418 passed`. The coverage-floor message is expected on a partial run.

### Acceptance criteria evidence (delta)
- **#453** (`-P`; inside the cycle's alarm and fetch budget; finite times only). Code: `src/app/workflows/refresh.py:132`, `:151`, `:1641-1646`, `:1682`; `src/app/workflows/build.py:938-942`, `:994-1004`. Tests: `tests/unit/test_refresh_build_child.py:154`, `:171`, `:182`, `:211`, `:233`, `:256`.
- **#466** (a record that is not an object is none). Code: `refresh.py:1186-1188`. Test: `tests/unit/test_refresh_carry.py:528`. M8 is the shape no test holds.
- **#477** (the entry retired; the suite reads no committed policy; the night does). `data/accepted-cuts.yaml:17-19`; `tests/conftest.py:313-320`. Tests: `tests/unit/test_accepted_respellings.py:208`, `:343`, `:352`.
- **#478** (a pair names rows, every sibling a re-spelling). Code: `refresh.py:445-464`. Tests: `test_accepted_respellings.py:263-280` (the `_NOT_A_RE_SPELLING` shapes), and the two-name control.
- **#479** (a key written twice, a merge key, a non-name board are refused, in linear time). Code: `yaml_guard.py:105`, `:149-150`, `:158-178`; `refresh.py:326`, `:340`, `:392`. Tests: `test_accepted_respellings.py:328`, `:361`, `:371`, `:387`.
- **#444** (see its verdict). Code: `scripts/deploy_gate.py:252-328`, `scripts/review_need.py:92`. Tests: `tests/unit/test_deploy_gate_444.py:30`, `:69`, `:80`, `:88`, `:105`, `:115`.
- **#456, #457.** `tests/unit/test_nightly_hosted.py:476-494`; `conformance/test-ci-yaml.py:262-266`, `:298-302`.
- **#481, D-229 clause 1** (the caption and help line open a guide for each unavailable state; no first-launch guide; no URL). Code: `ios/ModelRanking/Engine/FrontDoor.swift:221-303`, `ios/ModelRanking/ContentView.swift:598-617`, `:699-705`, `:787-816`. Tests: `ios/EngineTests/FrontDoorTests.swift:893`, `:898`, `:923`, `:936`, `:946`, `:952`, `:959`.
- **D-229 clause 2** (build 7). `ios/ModelRanking.xcodeproj/project.pbxproj:239`, `:260`, `:280`, `:296`.
- **D-229 clause 3** (control changes only tighten). #444: `docs/reviews/fix-issue-444-security.md` ("Q1, no loosening"), and here the test-only delta after `fba96ba`. #456 and #457: above.

### Risks queued (delta)
- **R8** `src/app/workflows/build.py:938-942`, `:994-995`. **`--fetch-seconds` accepts `nan` and `inf`, and either one turns the fetch budget off in the child.** argparse's `type=float` reads both. Under `cycle_budget(nan)` or `cycle_budget(inf)`, each fetch keeps its own deadline. The parent never sends such a value today (see the PASS above), and the parent's kill still bounds the child. So this is open only for a future caller. Revisit: give the option a type that refuses a non-finite or negative number (fail closed), and have `cycle_budget` itself refuse a non-finite `seconds`, the next time either is touched.
- **R9** `scripts/deploy_gate.py:195` (`changed_since`), filed as **#493**, escalated, and recorded as the run's stop (`docs/plans/run-night-1028.md`, "Stops"). This verdict does not close it. A forged loose tree reachable from a reviewed head would hide a code change from `git diff`, and so from this verdict's `**Reviewed head:**` check. Tonight's store passes `git fsck --full`. Until #493 is fixed, run `git fsck --full --no-dangling` once before `make deploy-check` for a deploy that rests on this record. Clean output means the trees the gate diffs are genuine.

## Delta round 2026-10-31 run-1030 (c29392c..ed18de5)

**Reviewer:** Security-Reviewer subagent, dispatched by `/going-live` ("First, `make deploy-check`", step 2) for the deploy delta before tonight's owner deploy. I read `.claude/agents/Security-Reviewer.md`, `AGENTS.md`, `docs/security-baseline.md` and `permission-matrix.md` as the session loaded them from `main`. The range edits none of them. It does edit `.claude/hooks/bash_guard.py` and `.claude/settings.json` (the owner's patch, read below as code under review, not as policy).
**Independent:** yes. I wrote none of this range's code, tests or records. I wrote none of its per-change security verdicts (`docs/reviews/fix-issue-{484,493,494,501,505,506,509,511}-security.md`, `docs/reviews/integration-{fixes-1030,run-1030}-security.md`) and not the release Tester's verdict on it.
**Range:** `c29392c6847ef1d3857711ed00bc8d9263efcd37..ed18de5bef8ad54d501b8a268db9900073ab903f`, 50 files, 32 of them code. That is `main` at `290557c` (#512, #513, #514) plus the release Tester's `ed18de5`, which adds two tests. Issues: #496, #494, #488, #493, #500, #484, #510, #506, #511, #509, #503, #501, #505, and the owner's guard patch #497/#498 (`f5b9395`). Rulings: D-230, D-231.
**Reviewed head:** ed18de5bef8ad54d501b8a268db9900073ab903f, the release Tester's head. I added no test and changed no code.
**Risk tier:** LOW by the brief (`docs/project-brief.md:110` declares no HIGH path). `make review-need RANGE=c29392c..290557c` routes the range to security for gate or control code (`.claude/hooks/bash_guard.py`, `.claude/settings.json`, `conformance/test-deploy-shipped.py`, `scripts/brief_fields.py`, `scripts/deploy_gate.py`, `scripts/client_decl_gate.py`), a new parser of untrusted input (`json.loads`) and policy edits (#283). I read it at MEDIUM depth, and the deploy gate at HIGH depth, because tonight's deploy rests on it. No auth, PII, payment or migration code is in the range, so the §11 senior-review trigger does not fire.
**Seat:** my own detached worktree at `ed18de5` in the session scratchpad (`relsec-wt`), with its own `.venv` from `make install` (the hash-checked locks, D-174; not a symlink) and a copy of the main clone's `advisor.db`.
  - Probes ran in that worktree, and in two more places in the scratchpad:
    - a second detached worktree at `4c314a1` (`relsec-probe/oldwt`), where both verdicts are current, used only as the "other checkout" of M9;
    - a scratch repository (`relsec-probe/tagrepo`) for M10. The Bash guard refused its removal as a work tree, so it is left for the owner (below, "Clean-up").
  - One Release simulator build, unsigned, with its own derived data in the scratchpad, for M11. The planted `ios/Config/Engine.local.xcconfig` was removed after each probe, and `git status` is clean.
  - I made no edit in the main checkout. I did not touch `wtrel`, `wt517`, launchd, Fly or GitHub. The only network calls were the locked install, `make deps` and `make slopsquat`.

**Leaned on, not repeated.** The per-change verdicts above, for the deploy gate's eight fixes: the hashed reviewed head and every tree under it (#493), the flagged index entries (#500), the content comparison (#505), renames (#506), the verified base reads (#509), the one object reader (#511), the declared-command surface (#494, #501) and the Settings door (#484). The stack's own delta verdict `integration-run-1030-security.md` (PASS, reviewed head `91890d6`) checked that every review fix survives the merges. After `91890d6`, `git diff --stat 91890d6..ed18de5` lists docs and the Tester's two tests only. Their open R items are filed as #517, #518 and #522, with fixes on unmerged branches, so they are outside this range.

**First-time attention (reviewed per change by no one):** #496 (`src/app/workflows/status_record.py`, `refresh.py`, `nightly.py`), #488 (`ios/Config/Info.plist`, `ios/Config/Engine.xcconfig`), the owner's guard patch #497/#498 (`.claude/hooks/bash_guard.py`, `.claude/settings.json`), #503 (`scripts/ui_test.sh`), and the release Tester's two tests. I also re-read the deploy gate's entry points (`scripts/deploy_gate.py:940-1010`) for the Tester's M11.

**Verdict of this round:** MINOR. BLOCKING 0 · MAJOR 0 · MINOR 3 (M9, M10, M11) · risks queued 1 new (R10).
  - Nothing here blocks tonight's deploy, provided the owner deploys by hand from their own shell, as D-185 has it, with no `GIT_*` variable set (M9).
  - M8 (the previous round's), R1, R6 and R9 are closed in this range.

### Findings

#### BLOCKING
- none

#### MINOR
- **M9** `scripts/deploy_gate.py:940-947` (`toplevel`), `:593-602` (`_redirected`), `:997-1001` (`main`). **The release Tester's M11, confirmed here: `GIT_WORK_TREE` in the environment makes `make deploy-check`, and the argv form `deploy_gate.py "fly deploy"`, judge another checkout and PASS.** This is the #505 review's M2 by another road. It is Escalate-NOW class, because a gate result stays green with no test, and it is routed to the owner.
  - Probe, from my worktree at `ed18de5`. Its own `make deploy-check` FAILs: "32 file(s) changed since the reviewed head c29392c".
    - `GIT_WORK_TREE=<a checkout at 4c314a1> make deploy-check` printed "security: ... MINOR at c29392c, no code changed since", "tester (light mode): ... no code changed since" and "deploy-check PASS". `GIT_DIR=<that checkout's git dir> GIT_WORK_TREE=<it>` gives the same PASS.
    - `GIT_WORK_TREE=<it> python3 scripts/deploy_gate.py "fly deploy"` exited 0 with no message. Without the variable it printed "BLOCKED: deploy gate -- `fly deploy` is a deploy, and 32 file(s) changed".
  - Cause: `toplevel` asks `git rev-parse --show-toplevel`, which honours `GIT_WORK_TREE` and `GIT_DIR`, and every later git call inherits them. `_redirected` reads only `core.worktree`.
  - What does not redirect it, each probed against a new `src/app/evil_probe.py` in a checkout whose verdicts are current (FAIL every time, the new file seen): `GIT_INDEX_FILE` naming a missing index, `GIT_OBJECT_DIRECTORY`, `GIT_CEILING_DIRECTORIES`, `GIT_DISCOVERY_ACROSS_FILESYSTEM`, and `core.worktree` given through `GIT_CONFIG_COUNT`/`GIT_CONFIG_KEY_0`.
  - Why MINOR and not BLOCKING tonight:
    - The guard's `--judge` path judges the folder it runs in, with Claude Code's environment, not the command's assignments. So `GIT_WORK_TREE=x fly deploy` from an agent is still refused, held by `tests/unit/test_deploy_gate_505_tester.py:20`.
    - `fly deploy` is the owner's, by hand (D-185).
    - The forged PASS still prints its first line as `deploy-check: tree <the other checkout>` (`:966`), so it is visible to a reader who looks.
    - What can be forged is the `make deploy-check` PASS that `/going-live` and the owner read. That is a control result, so it must be fixed, not accepted.
  - **Remedy:**
    1. At import, beside `os.environ["GIT_NO_REPLACE_OBJECTS"] = "1"` (`:102`), drop every `GIT_*` variable but that one from `os.environ`, so `brief_fields` inherits the clean environment too. Alternatively, refuse while any of `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_OBJECT_DIRECTORY`, `GIT_ALTERNATE_OBJECT_DIRECTORIES`, `GIT_COMMON_DIR`, `GIT_NAMESPACE` or `GIT_CONFIG_*` is set. Either way, derive the list from `git help -g`/`git rev-parse --local-env-vars`, not by hand (AGENTS.md §3.5).
    2. In `--check`, refuse when the top level differs from the folder `make` was run in.
    3. Add one test per variable, through `--check` and the argv form.
  - Until the fix: run `env | grep '^GIT_'` before `make deploy-check` (empty is clean), and check that its `tree` line names the checkout being deployed.
  - **Needs a new issue.**
- **M10** `.claude/hooks/bash_guard.py:3127-3131` (`_moves_owner_ref`), with `:3231` (`letters`). **The owner's #410 guard patch lets `git tag -m -l v1.0` make a `v*` tag: an option's value is read as an option, so a value spelled like `-l`, `-n` or `-v` turns creation into "listing".**
  - `letters` and `given` (`:3231-3235`) are built from every word that starts with `-`, the values of `-m`, `-F` and `--message` included. The walk at `:3116-3125` skips those values correctly, but the listing test at `:3128` reads `letters` instead of what the walk found.
  - Probe, through `judge_call` (the harness of `tests/unit/test_bash_guard_bounds.py:97`). These were ALLOWED:
    - `git tag -m -l v1.0`
    - `git tag -a -m -n v1.0`
    - `git tag -m --list v1.0`
    - `git tag --message -l v1`
    - `git tag -m=-l v1`
    - `git tag -F -l v1`
  - These were refused as before: `git tag v1`, `git tag --del v1`, `git tag --forc v1`, `git -c x=y tag v1`, `git --git-dir=.git tag v1`, `git update-ref refs/tags/v1 HEAD`.
  - In a scratch repository, git 2.54 made `v1.0`, `v1.1` and `v1.2` from the first, second and fourth commands. `git cat-file -p v1.0` ends with the message `-l`.
  - A related gap: `git fetch origin 'refs/*:refs/*'` and `'+refs/*:refs/*'` are allowed, and they land a remote's `refs/replace/` refs. They are not named in the guard's "Not held" list (`:265-267` names only tags).
  - Why MINOR: neither bypass reaches a deploy.
    - The deploy gate reads no local tag.
    - The gate ignores replace refs: `GIT_NO_REPLACE_OBJECTS=1` at `scripts/deploy_gate.py:102`, and `git --no-replace-objects` at `scripts/brief_fields.py:91` and `:125`.
    - The rule protects release tags, the owner's (D-223 clause 5). Pushing a tag is already "not held".
  - **Remedy (the owner's file):**
    1. Decide `deleting` and `listing` from the option words the walk reached as options, never from `letters`, so a value of a `TAG_VALUED` option is never read as a flag.
    2. Add the six spellings above to `test_a_version_tag_or_a_replace_ref_is_the_owners` (`tests/unit/test_bash_guard_bounds.py:1063`).
    3. Either refuse a fetch refspec whose destination glob covers `refs/replace/` (`refs/*`), or name it in "Not held".
  - **Needs a new issue**, for the owner's `make guard-pin`.
- **M11** `ios/Config/Engine.xcconfig:28-30`, held by `tests/unit/test_testflight_ready.py:183`. **#488's "no local file can give a Release build the exception" holds only for the two settings it pins. A local `INFOPLIST_OTHER_PREPROCESSOR_FLAGS` still gives an archive `NSAllowsLocalNetworking`.**
  - The test checks only that `INFOPLIST_PREPROCESS` and `INFOPLIST_PREPROCESSOR_DEFINITIONS[config=Release]` are set after `#include? "Engine.local.xcconfig"` (`:18`). Xcode's Info.plist preprocessor also reads `INFOPLIST_OTHER_PREPROCESSOR_FLAGS` and `INFOPLIST_PREFIX_HEADER`, and Engine.xcconfig sets neither.
  - Probe: I planted `INFOPLIST_OTHER_PREPROCESSOR_FLAGS = -DENGINE_LOCAL_NETWORKING=1` in a local `Engine.local.xcconfig` and built `-configuration Release -sdk iphonesimulator CODE_SIGNING_ALLOWED=NO` with derived data in the scratchpad. `BUILD SUCCEEDED`. `plutil -p` on the built `Info.plist` shows `NSAppTransportSecurity => { NSAllowsLocalNetworking => true }`, with `EngineURL => https://model-ranking.fly.dev`.
  - The order does hold for the setting the test names: a local `INFOPLIST_PREPROCESS[config=Release] = NO` is overridden, and `-showBuildSettings` gives `INFOPLIST_PREPROCESS = YES`.
  - Why MINOR:
    - The local file is the owner's own and gitignored (`.gitignore:74`).
    - A Release build's address is still pinned to HTTPS (`:23`), so the exception reaches no host the app talks to.
    - Without the local file, the Release bundle has no exception, as the Tester measured.
    - It is the same class as the M19 review's S1 for the address: one local line changes what an archive carries.
  - **Remedy:**
    1. After the include, set `INFOPLIST_OTHER_PREPROCESSOR_FLAGS[config=Release] =` and `INFOPLIST_PREFIX_HEADER[config=Release] =`.
    2. Make `:183` derive the settings it pins from every `INFOPLIST_*PREPROCESS*` and `INFOPLIST_PREFIX_HEADER` setting Xcode lists (`xcodebuild -showBuildSettings`), not from a hand-kept pair, or have it fail closed on an unpinned one.
    3. Add a check to `docs/release-testflight.md` that runs `plutil -p` on the archive's `Info.plist` before upload.
  - **Needs a new issue.**

#### PASS (with evidence)
- **#496 closes M8 and R6.** `src/app/workflows/status_record.py:14-23` returns `{}` on `OSError`, `ValueError` or `RecursionError`, and for anything that is not an object. Every Python reader of `<artifact>.refresh.json` now goes through it:
  - `write_status` (`refresh.py:1183`), `_another_release_built` (`:1151`), `_read_last_ok` (`:1458`) and `nightly.read_record` (`nightly.py:141`).
  - `git grep 'refresh\.json\|status_path('` finds no other Python reader.
  - The fail directions are unchanged:
    - `_another_release_built` still says "another release built" (publish this release's own build) for a record it cannot read. That was `True` before and is `{}` → `None != built_by` → `True` now.
    - `read_record` maps `{}` to `None`, and `needs_catch_up` treats `None` and `{}` alike (`nightly.py:144-155`): one catch-up.
  - The module imports only `json` and `pathlib`, so the server loads no client (W-125).
  - Tests: `tests/unit/test_refresh_carry.py:532`, `:547` (200,000-deep, each reader). Red under the Tester's F1 and F49.
  - The one reader left outside it is `scripts/deploy_hosted_engine.sh:128` (R10). It fails closed.
- **#488 makes the exception Debug-only, closing R1 except for M11's path.**
  - `ios/Config/Info.plist:13-20` wraps the key in `#if ENGINE_LOCAL_NETWORKING` inside XML comments. With the symbol undefined, the preprocessor leaves an empty comment, so the plist stays valid.
  - `Engine.xcconfig:29-30` defines the symbol for Debug only.
  - Tests: `test_testflight_ready.py:166` (Xcode's own `cc -E -P` per configuration) and `:183`. The Tester's built bundles: Release `NSAppTransportSecurity => {}`, Debug `NSAllowsLocalNetworking => true`.
- **The owner's guard patch (#497/#498, `f5b9395`) is the owner's and is pinned.**
  - `f5b9395` carries no `GP-Agent` trailer. It is the only commit in the range that touches `.claude/`, `.githooks/` or `.github/` (`git log --no-merges c29392c..ed18de5 -- .claude .githooks .github`).
  - `shasum -a 256 .claude/hooks/bash_guard.py` = `9d1faaf6bf7f119496bc61f34d525a1de607443e77b21c857c130fac2d529ae1`, the value both hooks in `.claude/settings.json` pin (2 of 2).
  - The new rule only adds refusals. No existing refusal was removed: the diff adds lines and one `if` in `_judge_git` (`:3252-3254`), after `_moves_default`.
  - Its tests: `tests/unit/test_bash_guard_bounds.py:1063` (27 refusals) and `:1078` (23 allowed); 100 passed here with the Tester's two tests. M10 is the spelling they miss.
- **#503 adds no surface.** `scripts/ui_test.sh:93-95` runs `xcrun simctl uninstall "$DEVICE" com.ilgar.modelranking`, quoted, on the named simulator, with its output to the run's log. It removes only the app's data on a simulator. The quiet `|| true` is the Tester's M10, a harness reliability matter, not a security one.
- **#484 (D-230) is one pinned door.**
  - `ios/ModelRanking/SettingsDoor.swift:9-11` opens `UIApplication.openSettingsURLString`, the system's constant. Nothing the reader typed reaches it.
  - `scripts/client_decl_gate.py:605-624` grants its five declarations only in that file, and only while its bytes hash to `SETTINGS_DOOR_SHA256`. It also requires each declaration to be seen (`:3145-3146`), so the gate fails closed on a changed or emptied door.
  - `ContentView.swift:800-805` draws it only under `guide.opensSettings`.
  - `make client-decls` PASS in the Tester's `make check`. I leaned on `fix-issue-484-security.md` for the rest.
- **The deploy gate's combined surface, beyond M9.**
  - Every git call goes through `--no-replace-objects` or `GIT_NO_REPLACE_OBJECTS=1`. Every base object is read through the one hash-checking reader (`scripts/brief_fields.py:136-150`).
  - The comparison is by content, with no index stat, fsmonitor, attribute filter or ignore file the change can write.
  - The `--judge` payload parse (`scripts/deploy_gate.py:985-993`) names no `RecursionError`. A deep payload makes the gate exit 1 with a traceback, which the guard reads as a refusal ("exited 1 and gave no reason", `.claude/hooks/bash_guard.py:3466`). The guard builds the payload itself with `json.dumps`. Closed.
  - `conformance/test-deploy-shipped.py:58-60` now declares `fly deploy`. This strengthens the fixture: with #494's fail-closed empty declaration, a fixture with none made the refusal tests vacuous.
- **The release Tester's two tests** (`tests/unit/test_deploy_gate_505_tester.py:20`, `tests/unit/test_deploy_gate_510_tester.py:19`) write only under `tmp_path`, make no network call, and add refusals, not exemptions. Both pass here.
- **Authority, identity and destructive operations.**
  - Every non-merge commit but the owner's `f5b9395` carries `GP-Agent:`.
  - No commit message carries AI attribution: `git log --format=%B c29392c..ed18de5` gives 0 hits for "Co-Authored-By", "Generated with" or `claude.ai/code`.
  - No added line in `src/`, `scripts/`, `.claude/`, `conformance/` or `tests/` adds `reset --hard`, a force push, `rm -rf` or `DROP TABLE`.
  - No agent write to `.github/workflows/**`, `Dockerfile` or `fly.toml`.
- **The serving image and `/v1` are untouched.** `git diff --stat c29392c..ed18de5 -- pyproject.toml requirements/ Dockerfile fly.toml deploy/ .github/ src/app/adapter/main.py` is empty. The only `src/` changes are the status reader and its three call sites. There is no new route, endpoint, CORS rule or dependency.

### Gates passed (delta)
- [x] `make secrets` at `ed18de5`, run here: exit 0, gitleaks "no leaks found" (~23.26 MB scanned). Also `gitleaks git --log-opts=c29392c..ed18de5`: "no leaks found".
- [x] `make deps` at `ed18de5`, run here: exit 0. `pip_audit --strict` over `requirements/{build,dev,ingest,serve}.lock`: "No known vulnerabilities found". No lock, `pyproject.toml` or requirement changed in the range.
- [x] `make slopsquat` at `ed18de5`, run here: exit 0, "slopsquat PASS: 20 declared dependency(ies), 0 suspect". There is no new third-party import: the range adds only `app.workflows.status_record` and the standard library's `json`.
- [x] `make conformance` at `ed18de5`, run here: exit 0, "conformance PASS: 33 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s)".
- [x] Default-deny preserved: no new route or endpoint. The app's one new egress is the system Settings page, through a pinned door (D-230). A Release Info.plist has no ATS exception (M11 is a local-file path to one).
- [x] Permission matrix not violated: the only `.claude/` change is the owner's own commit. No agent write to `.github/workflows/**`, `.githooks/`, `Dockerfile` or `fly.toml`.
- [x] Prompt-injection hygiene: nothing feeds fetched text to a model or an agent. No diff content tried to change policy. The plan and D-230/D-231 grant only what the dispatcher stated.
- [x] Auth/PII and the human-review trigger: not applicable. There is no HIGH path, and no auth, PII, payment or migration code.
- [x] SAST: `bandit` is not in the locks. `ruff check --select S` over `status_record.py`, `refresh.py`, `nightly.py`, `deploy_gate.py`, `brief_fields.py` and `client_decl_gate.py` gives two S101 hits:
  - `scripts/brief_fields.py:138`, new in `d7780fc`: an `assert` that narrows a `Popen`'s pipes, which `open_batch` always sets. With `-O`, a missing pipe would raise `AttributeError` instead. No effect.
  - `src/app/adapter/nightly.py:295`, which predates the range.
  - Range tests here: `test_refresh_carry`, `test_testflight_ready`, `test_settings_door_484` and every `test_deploy_gate_*` file; see "Range tests" below.

### Acceptance criteria evidence (delta)
- **#496** (a record nested past the recursion limit is no record, in every reader): `src/app/workflows/status_record.py:14-23`; `refresh.py:1151`, `:1183`, `:1458`; `nightly.py:141`. Tests: `tests/unit/test_refresh_carry.py:532`, `:547`.
- **#488** (Release has no `NSAllowsLocalNetworking`; Debug has it): `ios/Config/Info.plist:13-20`, `ios/Config/Engine.xcconfig:28-30`. Tests: `tests/unit/test_testflight_ready.py:166`, `:183`. M11 is the shape `:183` misses.
- **#493, #500** (a forged object under the reviewed head, and a flagged index entry, refuse): `scripts/deploy_gate.py:308-390`. Tests: `tests/unit/test_deploy_gate_493.py:26`, `:49`, `:78`, `:100`, `:110`, `:126`, `:143`.
- **#494, #501** (a declared command exempts only what the known programs read): `scripts/deploy_gate.py:441-545`, `:647-700`. Tests: `tests/unit/test_deploy_gate_494.py:48`, `:58`, `:72`, `:96`, `:117`, `:132`; `tests/unit/test_deploy_gate_501.py:41`, `:50`, `:63`.
- **#505, #506** (by content; a rename is both its sides): `scripts/deploy_gate.py:208-306`, `:593-602`. Tests: `tests/unit/test_deploy_gate_505.py:25`, `:37`, `:51` and the rest of the file; `tests/unit/test_deploy_gate_506.py:18`, `:35`; `tests/unit/test_deploy_gate_505_tester.py:20`. M9 is the environment's road.
- **#509, #510, #511** (one verified reader for every base read): `scripts/brief_fields.py:123-150`. Tests: `tests/unit/test_deploy_gate_509.py:31`, `:43`, `:55`, `:84`, `:98`; `tests/unit/test_deploy_gate_511.py:25`, `:38`, `:45`; `tests/unit/test_deploy_gate_510_tester.py:19`.
- **#484, D-230** (one pinned door to Settings): `ios/ModelRanking/SettingsDoor.swift:8-13`, `scripts/client_decl_gate.py:605-624`, `:3145-3146`, `:3415-3421`. Tests: `tests/unit/test_settings_door_484.py:27`, `:37`, `:46`.
- **#503** (the offline pass starts with no kept answer): `scripts/ui_test.sh:93-106`; the Tester's `make ui-test` runs 2 and 3.
- **#497/#498** (the guard refuses `v*` tags and replace refs): `.claude/hooks/bash_guard.py:3099-3142`, `:3252-3254`; pin `.claude/settings.json:79`, `:90`. Tests: `tests/unit/test_bash_guard_bounds.py:1063`, `:1078`. M10 is the spelling they miss.

### Risks queued (delta)
- **R10** `scripts/deploy_hosted_engine.sh:128-131`. **The deploy script's reader of the status record catches `(OSError, ValueError)` but not `RecursionError`, and does not use #496's `read_status`.**
  - Under `set -euo pipefail` (`:33`), a deeply nested record crashes the inline Python, and the command substitution ends the script. So the deploy is refused, with a traceback instead of "unreadable". It fails closed.
  - Reaching it needs a write to the served artifact's folder.
  - Revisit when the script is next touched: read the record through `app.workflows.status_record.read_status`, or catch `RecursionError`, so the refusal names its reason.
- Still open from earlier rounds: R3, R4, R5, R8. R2 was closed by #453 (`refresh.py:1676`). R1 was closed by #488 (M11 aside), R6 by #496, and R9 by #493, #500, #505, #509 and #511.

### Range tests
- At `ed18de5`, in this seat's venv: `tests/unit/test_refresh_carry.py`, `test_testflight_ready.py`, `test_settings_door_484.py` and every `test_deploy_gate_*.py`: 251 passed (404.8 s). Also `test_deploy_gate_505_tester.py`, `test_deploy_gate_510_tester.py` and the guard patch's two parametrized tests in `test_bash_guard_bounds.py`: 100 passed. The coverage-floor message is expected on a partial run.

### Clean-up
- I removed my worktree (`relsec-wt`) and the probe worktree (`relsec-probe/oldwt`) with `git worktree remove`, without force, after restoring the two verdict files I had copied in to validate this one. `git worktree list` names neither now.
- The validation, before the restore: with this file and the Tester's scratch verdict copied in at `ed18de5`, `scripts/deploy_gate.py --check` printed "security: docs/reviews/release-security.md MINOR at ed18de5, no code changed since". `make check-records` printed "check_records PASS [repo]: no findings" (437 records).
- The Bash guard refused removing `relsec-probe/tagrepo`, a scratch repository holding only an empty commit and the three probe tags. It is in the session scratchpad and holds nothing of the project. The owner may delete it.

## Delta round 2026-10-31 fixes-1031 (ed18de5..6e6f5be)

**Reviewer:** Security-Reviewer subagent, dispatched by `/going-live` step 2 for the deploy delta. I read `.claude/agents/Security-Reviewer.md`, `AGENTS.md`, `docs/security-baseline.md` and `permission-matrix.md` as the session loaded them from `main`. The range edits none of them, and nothing under `.claude/`, `.githooks/` or `.github/`.
**Independent:** yes. I wrote none of this range's code, tests or records, none of its per-change verdicts (`docs/reviews/fix-issue-{517,522,535}-security.md`, `docs/reviews/integration-fixes-1031-security.md`) and not the release Tester's verdict on it.
**Range:** `ed18de5bef8ad54d501b8a268db9900073ab903f..6e6f5beb81fc12d29d51540fc132be230d8d880b`, 17 files: `scripts/deploy_gate.py`, `scripts/brief_fields.py`, `scripts/client_decl_gate.py`, seven test files, `docs/decisions.md` (D-232, D-233), `docs/process-log.md` and six review records. Issues: #517, #522, #518, #535, and the release Tester's `6e6f5be` (tests only).
**Reviewed head:** 6e6f5beb81fc12d29d51540fc132be230d8d880b, the release Tester's head. I added no test and changed no code.
**Risk tier:** LOW by the brief (`docs/project-brief.md:110` declares no HIGH path). `make review-need RANGE=ed18de5..HEAD` routes it to security as a policy edit (#283) and as gate code (`brief_fields.py`, `client_decl_gate.py`, `deploy_gate.py`). I read the deploy gate at HIGH depth. No auth, PII, payment or migration code is in the range, so the §11 senior-review trigger does not fire.
**Seat:** my own detached worktree at `6e6f5be` in the session scratchpad (`wtsec`), with its own `.venv` from `make install` (the hash-checked locks) and its own `advisor.db` copy. Probes ran as a temporary test file in that tree, deleted after the run; `git status` is clean apart from this file. No edit in the main checkout or another worktree, and no network call beyond `make slopsquat`.

**The question this round asks: does any change loosen the deploy gate, or let the change under evaluation alter the policy it is judged by?** No. I read every hunk of the three scripts myself:
  - **Every base read only widens, and only to protected refs.** `protected_bases` (`scripts/brief_fields.py:330-340`) returns the merge-base and the tip of the same default-branch ref, or `[]`. `_policy` (`scripts/deploy_gate.py:164-183`) reads the brief at each through `root_at`, so one unreadable or forged base makes the whole policy `None` (refused, #283/#509). `declared` (`:687-692`) takes the union of the tree's and each base's `Deploy commands:`. `verdicts` (`:660`) takes the union of the modes, so a tip that says heavy owes the milestone Tester as well, and a light mode anywhere still keeps the milestone verdict from standing in. `_workflow_texts` (`:894-917`) adds the tip's workflow copies, each verified, and any read failure marks the read incomplete, which makes every dispatch a deploy (`:763`).
  - **The pin is read at both bases, never in the tree.** `devflow_pins` (`:402-413`) gives `None` unless every base holds a well-formed pin (`all(found)`, `:412`). `shipped_unchanged` (`:437`) exempts a file only when its bytes equal every pin's. With one base this is the old rule. With two it exempts a subset. The tree's `docs/devflow-pin.txt` and `.gp/installed` are not read.
  - **The surface only grows.** `_runs_unread` (`:533-539`) is the old first-word check OR'ed with the new regex (`:523-526`), so it is true wherever it was true before. `deploy_surface` (`:581`) adds `_workflow_names` to the set it built before. A larger surface, or `None`, exempts less.
  - **What the tree adds counts only against it.** The tree's brief, workflows and modes are still read, but each one only adds a declaration, a deploy workflow, a mode or a surface file. Nothing in the tree can remove a base's declaration, a base's mode, or a base's pin.
  - **#535 is one exact entry.** `scripts/client_decl_gate.py:1393` adds `"Date.<="` to the standings sink's list only. The list is matched by exact symbol (`:3393`, `:3405`), so it widens nothing else. `fetchedAt <= now` (`ios/ModelRanking/Engine/StandingsStore.swift:126`, `:148`) compares two dates and reaches no egress. The owner ruled on it (the comment at `:1391`).
  - **On this tree**, `protected_bases` gives `['290557c...']`, one base, because `origin/main` is the merge-base. `devflow_pins` gives one pin (`49f6634...`). The surface is 9 files, the nightly workflow and its scripts among them. So today the gate judges exactly as it did at `ed18de5`, apart from the larger surface.

**Leaned on, not repeated:** `fix-issue-517-security.md` (MINOR, round 2 at `9ca56c4`), `fix-issue-522-security.md` (PASS, round 2 at `6d2e10d`, then R4/R5 in `6a02cc3`), `fix-issue-535-security.md` (PASS at `3ba886f`) and `integration-fixes-1031-security.md` (MINOR at `12567c3`, which checked the merges). After `12567c3`, `git diff --stat` lists the #535 verdict, the delta reviews and the Tester's three test files only.

**Verdict of this round:** MINOR. BLOCKING 0 · MAJOR 0 · MINOR 1 new (M12, routed to the open #541) · risks queued 1 new (R11). Nothing here blocks a deploy that `make deploy-check` passes once both verdicts name this head.

### Findings

#### BLOCKING
- none

#### MINOR
- **M12** `scripts/deploy_gate.py:523-526` (`_UNREAD_IN_WORKFLOW`), `:541-547` (`_workflow_names`). **Three more spellings of #541's class: a dispatched deploy workflow changes directory, or checks out into a subfolder, without the gate reading it, so the script it starts stays exemptible.**
  - Probe, on the #522 fixture (`tests/unit/test_deploy_gate_522.py:22-29` with `_upgrade_shipping` of `scripts/ship_it.sh`). `repo.check()` exit 0 means exempt:
    ```
    - run: scripts/ship_it.sh                                       -> 1  (the control)
    - run: sudo -D scripts ./ship_it.sh                             -> 0  (sudo 1.9.3+: -D/--chdir)
    - run: sudo --chdir=scripts ./ship_it.sh                        -> 0
    - uses: actions/checkout@v4 / with: path: sub / - run: sub/scripts/ship_it.sh   -> 0
    - run: python -c "import os; os.chdir('scripts'); os.system('./ship_it.sh')"  -> 0
    ```
  - None of these is a regression: at `ed18de5` nothing a workflow started was on the surface at all.
  - Why MINOR: the spelling has to sit in a workflow file that is itself never exempt (`:582-583`). The exempt file must also equal both DevFlow pins byte for byte (`:437`). The real workflows have none of these: `actions/checkout` there takes no `path:`, and the only `sudo` (`.github/workflows/ci.yml:68`) is in CI, not a dispatched deploy.
  - **Remedy:** add the three spellings to #541, and to its parametrisation in `tests/unit/test_deploy_gate_522.py:34-56`. Close the class there rather than by name: treat an `actions/checkout` step with `path:`, and a `sudo`/`env` with any directory option, as unread. The interpreter case is #522's R1 (a path built at run time), queued under D-232's "Revisit when". No new issue.

### PASS (with evidence)
- **#517 / D-232 clause 1** (the policy at the merge-base and at the tip): `scripts/brief_fields.py:330-340`; `scripts/deploy_gate.py:164-183`, `:660`, `:687-692`, `:894-917`. Tests: `tests/unit/test_deploy_gate_517.py:42`, `:55`, `:89`.
- **D-233** (both pins must hold the bytes): `scripts/deploy_gate.py:402-413`, `:437`. Tests: `tests/unit/test_deploy_gate_517.py:67`; `tests/unit/test_deploy_gate_517_tester.py:33` and `:45`, which fail when `all(found)` is weakened to `any(found)` (the Tester's commit message).
- **#522 / D-232 clause 2** (a dispatched workflow's text puts what it names on the surface, and a hidden start exempts nothing): `scripts/deploy_gate.py:523-547`, `:581`. Tests: `tests/unit/test_deploy_gate_522.py:58` (19 spellings), `:67` (the control that keeps the exemption working), `:78` (R5); `tests/unit/test_deploy_gate_522_tester.py:30` (`pushd`, `--chdir`, a runner by path inside `-c`).
- **#518** (tests only): `tests/unit/test_deploy_gate_518.py:31`, `:54`, `:69`, `:84`, `:94`. Each writes under `tmp_path` only.
- **#535**: `scripts/client_decl_gate.py:1391-1393`. Tests: `tests/unit/test_client_decl_gate_535_tester.py:41`, `:48`, `:54` (the operator passes in the standings sink only, its neighbours stay refused, and the engine client's sink does not gain it).
- **Authority, identity and destructive operations.** Every non-merge commit in the range carries `GP-Agent: claude-code` (14 of 14). `git log --format=%B` finds no AI attribution. No added line in `scripts/` or `tests/` adds `reset --hard`, a force push, `rm -rf`, `DROP TABLE`, `shell=True`, `eval` or `exec`. `git diff --stat ed18de5..6e6f5be -- .github .claude .githooks Dockerfile fly.toml pyproject.toml requirements src ios conformance Makefile` is empty.
- **No external surface.** No route, endpoint, CORS rule, dependency or import is added, and the serving image is untouched.

### Gates passed (delta)
- [x] `make secrets` at `6e6f5be`, run here: gitleaks "no leaks found" (~23.40 MB). Also `gitleaks git --log-opts=ed18de5..6e6f5be`: "no leaks found".
- [x] `make deps`: the dispatcher's line at `243d115`, "No known vulnerabilities found". I did not re-run it, because no lock, `pyproject.toml` or requirement changed in the range (the empty `git diff --stat` above).
- [x] `make slopsquat` at `6e6f5be`, run here: "slopsquat PASS: 20 declared dependency(ies), 0 suspect". There is no new import.
- [x] `make conformance` at `6e6f5be`, run here: "conformance PASS: 33 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s)".
- [x] Default-deny preserved: no new external surface. The deploy gate only tightens (above).
- [x] Permission matrix not violated: no agent write to `.claude/`, `.githooks/`, `.github/workflows/**`, `Dockerfile` or `fly.toml`.
- [x] Prompt-injection hygiene and base-pinned policy: the gate reads the brief, the workflows and the pin at protected refs (the two bases), never from the change alone. No diff or record content tries to change policy. D-232 and D-233 grant only tightening, and each says a loosening change is refused at review.
- [x] Auth/PII and the human-review trigger: not applicable. There is no HIGH path, and no auth, PII, payment or migration code.
- [x] SAST: `bandit` is not in the locks. `ruff check --select S` over the three scripts gives one S101, `scripts/brief_fields.py:138`, which predates the range (the run-1030 round's note).

### Acceptance criteria evidence (delta)
- **#517** (a branch cut before the declaration still has its deploy guarded; the tip's mode and workflows are read) → `scripts/brief_fields.py:330-340`, `scripts/deploy_gate.py:164-183`, `:660`, `:692`, `:907`; `tests/unit/test_deploy_gate_517.py:42`, `:55`, `:89`.
- **D-233** (a file is DevFlow's only when both pins hold its bytes; a missing pin exempts nothing) → `scripts/deploy_gate.py:412`, `:437`; `tests/unit/test_deploy_gate_517.py:67`, `tests/unit/test_deploy_gate_517_tester.py:33`, `:45`.
- **#522** (what a dispatched workflow names is on the surface; a runner, a directory change or `uses: ./` exempts nothing) → `scripts/deploy_gate.py:523-547`, `:581`; `tests/unit/test_deploy_gate_522.py:58`, `:67`, `:78`, `tests/unit/test_deploy_gate_522_tester.py:30`. M12 lists the spellings it misses.
- **#518** (the verified reader's fail-closed paths each have a test) → `tests/unit/test_deploy_gate_518.py:31`, `:54`, `:69`, `:84`, `:94`.
- **#535** (`Date.<=` in the standings sink only) → `scripts/client_decl_gate.py:1393`; `tests/unit/test_client_decl_gate_535_tester.py:41`, `:48`, `:54`.

### Risks queued (delta)
- **R11** `scripts/deploy_gate.py:186-190` (`policy_root`). **#517 left the old single-base accessor in place. Nothing calls it (`git grep -n policy_root` finds only its definition), and it returns the merge-base's brief only.** A future caller that reads the policy through it would reopen #517 for that read, and every test would stay green. Remedy: delete it the next time the file is touched, or make it return the list `_policy` gives.
- Still open, filed, not re-filed here: #526 (M9, `GIT_*` variables), #529 (M10), #530 (M11), #531 (R10), #533 (the #517 review's M1: the guard lets a session move `origin/main` or recreate `main`, so both bases come from a ref the change chose), #534 (the #517 review's R3: a stale `origin/HEAD` wins over `origin/main`) and #541 (the fixes-1031 stack's M2, now with M12's three spellings). R3, R4, R5 and R8 stand from earlier rounds.
- #533 is the one that matters most for D-232. Two bases from one ref are one base once that ref is moved. Until #533 is fixed, the owner deploys from their own shell (D-185), where the guard's gaps do not apply. `git rev-parse origin/main` should match GitHub's `main` before `make deploy-check`.

### Range tests
- At `6e6f5be`, in this seat's venv: every `tests/unit/test_deploy_gate*.py` and `tests/unit/test_client_decl_gate_535_tester.py`, `-n 4`: 248 passed (38.9 s).

## Delta round 2026-11-01 fixes-1101 (6e6f5be..918c227)

**Reviewer:** Security-Reviewer subagent, dispatched by `/going-live` step 2 for the release delta. I read `.claude/agents/Security-Reviewer.md`, `AGENTS.md`, `docs/security-baseline.md` and `permission-matrix.md` at the protected base. `main` is `a4e605d` (PR #547, parents `74f8c07` and `eaee56b`; read with `git ls-remote` and the GitHub API, not fetched into the shared store). Its tree is `ec129afe…`, the same as `eaee56b`'s. The range edits none of the four policy files.
**Independent:** yes. I wrote none of this range's code, tests or records, neither of its two stack security verdicts and not the release Tester's verdict.
**Range:** `6e6f5beb81fc12d29d51540fc132be230d8d880b..918c227fdb6d3910bd750d74b43c0f571d4d16c0`. The parts and who read them:
  - `74f8c07..5fd1d2b`, with the owner's guard patch (#526, #527, #545, D-234 to D-236): `docs/reviews/integration-fixes-1101-security.md`, MINOR after three rounds.
  - `f8ad11b..7fdf27e` (the owner's guard commit `5f514da`, #544, #543, #546, #534, #541, #548, #528, #536, #530, #531, #525, #549; D-237 to D-239): `docs/reviews/integration-fixes-1101-rest-security.md`, MINOR. Its M1 to M5 and R1 to R4 are filed as #553, #554, #555 and #556. Its R5 is in #551.
  - `eaee56b`: D-240 and that verdict. D-240 (`docs/decisions.md:6613`) is the owner's ruling on the rest verdict's M4, which closes it.
  - `918c227`: the release Tester's seven test files. This round reads it in full.
  - The gaps are records only: `6e6f5be..74f8c07`, `5fd1d2b..f8ad11b` and `7fdf27e..eaee56b`. `git diff --name-only` lists only files under `docs/`.
**Reviewed head:** 918c227fdb6d3910bd750d74b43c0f571d4d16c0, the release Tester's head. I added no test and changed no code.
**Risk tier:** LOW by the brief: `docs/project-brief.md:110` declares no HIGH path. I read the range at HIGH depth because it edits the deploy gate, the Bash guard and a deploy script. No auth, PII, payment or migration code is in the range, so the §11 senior-review trigger does not fire.
**Seat:** worktree `scratchpad/wtq-relsec`, detached at `918c227`, with its own `.venv` from `make install` and its own `advisor.db` (the fresh 2026-10-30 copy). Probes ran on planted repositories in `scratchpad/relsec-plant.fENm6h` (from `mktemp -d`), built by `scratchpad/relsec-tools/plant.sh` and `runner.sh`. `fly` and `curl` were stand-ins on `PATH`. Nothing contacted the hosted engine, Fly or a launchd service, and I made no edit in the main checkout. The only network reads were `git ls-remote origin` and `gh api`/`gh issue view`.

**Verdict of this round:** MINOR. BLOCKING 0 · MAJOR 0 · MINOR 1 new (M13, routed to the open #554) · risks queued 1 new (R12). The earlier rounds' M9 to M12, R10 and R11 are closed in this range: #526, #529, #530, #541, #531 and #543 are all CLOSED.

### (a) `918c227` changes no product or gate code and weakens no test
- `git diff --name-status eaee56b 918c227` lists seven files, all `A` under `tests/unit/`. None is modified or deleted, so no existing assertion, skip or security-invariant test changes. The parent of `918c227` is `eaee56b`.
- I read every line of the seven files. Each one imports only pytest, the standard library and helpers from the range's own tests: `_bash`/`guard`/`repo` (`tests/unit/test_bash_guard_bounds.py:65-99`), `_dispatched`/`_deploy`, `_harness`/`_run` and `_sent_nothing` (`tests/unit/test_refinements.py:102-109`). Each one writes under `tmp_path` or an in-memory SQLite.
- `tests/unit/test_ui_test_script_525_tester.py:26` runs `scripts/ui_test.sh` with `xcrun` and `xcodebuild` replaced by stand-ins (`tests/unit/test_ui_test_script.py:121-130`), so no simulator is touched.
- Every test asserts a refusal, or a control that a refusal must not reach. The one "stays quiet" case is `tests/unit/test_deploy_gate_549_tester.py:58`: a `<` target that writes its file's name, which D-239 clause 1 allows.
- The commit carries the owner's identity, `GP-Agent: claude-code` and `GP-Task: release`, and no AI attribution.
- Run here, in this seat: the seven files, 32 passed. With them, every `tests/unit/test_deploy_gate_*.py`, `test_bash_guard*.py`, `test_deploy_hosted.py` and `test_nightly_hosted.py`, `-n 8`: 1391 passed.

### (b) Does any open finding block tonight's deploy of `main`? No.
The night runs `scripts/nightly_hosted.sh deploy` in the `deploy` job (`.github/workflows/nightly-hosted.yml:108-144`). That job runs only on `refs/heads/main` (`:110-112`), and the script refuses unless `scripts/deploy_gate.py --check` passes (`scripts/nightly_hosted.sh:80`). Each open finding, against that path:
- **#551 and #553 (D-239's reader; the release Tester's M2, `bash 2>&1 "$X"`, is in #553).** An unnamed start matters in only one place: a file missing from the deploy surface can be exempted as DevFlow's own. `deploy_surface` has one caller, `shipped_unchanged` (`scripts/deploy_gate.py:451-486`, `:466`). That exemption also needs the file to be DevFlow tooling, byte-equal to the pin at every protected base.
  - Each bypass needs a deploy workflow on the default branch to start a file in one of the missed shapes. `.github/workflows/**` is the owner's alone.
  - Today's four copies of `nightly-hosted.yml` (the tree's and the base's, under `.github/workflows/` and `scripts/ci/`) are byte-identical, and unchanged since `74f8c07`. `unnamed_starts` reads 82 run values across the workflows and returns `[]`.
  - I grepped the file for every shape #553 names and found none: no comment holding a quote, a trailing `\` or `<<`; no descriptor redirection; no option cluster; no `timeout`/`exec -a`/`stdbuf`; no `BASH_ENV`/`ENV`; no flow-mapping, quoted-key or quoted-value `run:`. It has no #551 shape either: every file it starts is written by name (`scripts/nightly_hosted.sh`, `python -m venv`, `pip -e .`).
  - None of this is a regression: before #549 none of these shapes was refused.
  - Fix both before the owner merges the next change to a deploy workflow.
- **#554 (short-name reads).** Its one deploy-path line, `scripts/deploy_hosted_engine.sh:77`, is a freshness check that runs after the gate. M13 below shows how far it reaches: at most it ships an older commit whose verdicts are current for its own tree. It never ships unreviewed code (case B below). `git ls-remote --tags origin` lists only `v0.1.0` and `v0.2.0`, so tonight's clone holds no tag that shadows a default ref.
- **#555** (`wave_check`'s closure branch): light mode grades no wave close, and the deploy gate does not read `wave_check`.
- **#556:** a missing evidence line. No verdict changes.
- **#557:** test scheduling under xdist. It has no security effect.

### (c) Spot-check: the night's deploy path, end to end
I judged the riskiest change of the range to be the gate as the night runs it on `main` tonight. This is the only path that holds the Fly token, so a false PASS there ships unreviewed code. Four changes meet on it: #545/#534 (which bases the policy and the workflows are read at), #526 (the caller's `GIT_*`), D-239 against the real workflow, and #531's script. #549's reader alone was already probed end to end by the rest verdict.
- **The plant.** `src` is `git archive 918c227`. C1 is that tree. C2 sets both verdicts' `**Reviewed head:**` to C1. A bare origin is cloned from it. Each runner clone is made as `actions/checkout` with `fetch-depth: 0` makes it: `+refs/heads/*:refs/remotes/origin/*` and `+refs/tags/*:refs/tags/*`, then `checkout -B main`. Each runner has a package-free venv and a prepared `build/hosted` stamped for its HEAD, and runs `bash scripts/nightly_hosted.sh deploy build/hosted`.
  ```
  A     main=C2                                   exit 0  fly 1  deploy-check PASS (policy at 8ecf293, light; both verdicts MINOR at 5baaf19, no code changed)
  C1env main=C2, GIT_CONFIG_COUNT/KEY_0/VALUE_0   exit 1  fly 0  deploy-check FAIL: GIT_CONFIG_COUNT, GIT_CONFIG_KEY_0, GIT_CONFIG_VALUE_0 are set ... (#526)
  C2env main=C2, GIT_DIR=/nowhere/.git            exit 0  fly 1  the night unsets it (nightly_hosted.sh:26), and the gate judges run-C2env itself
  B     main=C3 (src/app/__init__.py changed)     exit 1  fly 0  deploy-check FAIL: 1 file(s) changed since the reviewed head 5baaf19 ...: src/app/__init__.py (both verdicts)
  D0    HEAD=C2 (an older night re-run), main=C3  exit 1  fly 0  gate PASS (C2's own tree), then deploy_hosted_engine.sh:77 "HEAD is not the tip of origin/main"
  D1    as D0, and tag origin/main -> C2 on origin exit 0  fly 1  "warning: refname 'origin/main' is ambiguous."; ships release-8ecf293 (C2)
  ```
- **Case A** also shows that D-239 raises no false refusal on the real `nightly-hosted.yml`, and that D-239 prints no line when it passes (#556).
- **Case D0's policy line** reads both the merge-base and `origin/main`'s tip (#534): "the brief at 8ecf293cd26d ..., and at 09e990a9372e, the default branch refs' merge-bases and tips".
- **One probe of mine went wrong and taught something.** A run with my `GIT_AUTHOR_*`/`GIT_COMMITTER_*` exported was refused too. This is R12.

### Findings

#### BLOCKING
- none

#### MINOR
- **M13** `scripts/deploy_hosted_engine.sh:77`, `.github/workflows/nightly-hosted.yml:119-122`. **#554's short-name read reaches the nightly runner, not only the owner's shell.** The rest verdict's M5 bounded the exposure to "the owner's own run from a checkout an agent left on its branch". That bound is too narrow, for three reasons:
  - The deploy job's checkout fetches every tag (`fetch-depth: 0`).
  - The guard in force allows `git tag origin/main <sha>`, `git push origin tag origin/main` and `git push origin refs/tags/origin/main` (probe: all ALLOW). The refspec form `HEAD:refs/tags/origin/main` is refused.
  - So a tag pushed to origin wins over `refs/remotes/origin/main` in the runner's clone (case D1).

  Effect: when the night runs at a commit behind `main`, it ships that older commit anyway. That happens on a re-run of an older night, or when `main` moves during the refresh job and the tag names the run's commit.

  Why MINOR: the deploy gate judged that commit's own tree first (`scripts/nightly_hosted.sh:80`), and it passes only when its verdicts are current. So the worst case is a rollback to a reviewed `main` commit. It cannot ship an unreviewed one: case B is refused before line 77. A push of the tag is also visible on origin, and none exists today.

  **Remedy:** the one #554 already names: compare HEAD with `git show-ref --verify --hash refs/remotes/origin/main` after the fetch. Add a test that clones with tags from an origin holding the tag. In the owner's next guard patch (the rest verdict's R3), refuse the tag push too: `git push <remote> tag <name>` and `refs/tags/<name>` where the name is one of `DEFAULT_BRANCHES` or its short form. To be added to #554 as a comment (not yet posted; this seat files nothing), not re-filed.

### PASS (with evidence)
- **The guard pin.** `.claude/settings.json` at `918c227` pins `655f514ce791…` in both hook commands, which is the sha256 of `.claude/hooks/bash_guard.py` there. The guard is the owner's commit `5f514da`, byte-identical to the reviewed patch (the rest verdict's first PASS item). No agent commit in the range touches `.claude/`, `.githooks/` or `.github/`.
- **The protected base read.** On this seat's clone, `protected_bases` gives one base (`74f8c07`, the stale local `origin/main`). `declared` gives the four commands of `docs/project-brief.md:107`. `deploy_workflows` gives `nightly-hosted.yml` alone. `_workflow_texts` is complete.
- **Fail-closed paths on the deploy route.**
  - The workflows cannot be read: refuses (`scripts/deploy_gate.py:987-991`).
  - A `GIT_*` name outside `HARMLESS_GIT`: refuses (`:121-132`).
  - Code changed since either head: refuses (case B).
  - A `core.worktree` redirection: refuses (`_redirected`).
- **No external surface.** No route, endpoint, CORS rule, dependency or import is added in `918c227`. The serving image, `Dockerfile`, `fly.toml`, `pyproject.toml` and `requirements/` are unchanged in `6e6f5be..918c227`.

### Gates passed (delta)
- [x] `make secrets` at `918c227`, run here: gitleaks "no leaks found" (~23.62 MB). The dispatcher's line at `eaee56b`: PASS, 1401 tracked files.
- [x] `make deps`: the dispatcher's line at `eaee56b`, "No known vulnerabilities found". `918c227` changes no lock or `pyproject.toml`.
- [x] `make slopsquat`: the dispatcher's line at `eaee56b`, "PASS: 20 declared dependency(ies), 0 suspect". `918c227` adds no third-party import.
- [x] `conformance`: the dispatcher's line at `eaee56b`, "PASS: 33 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s)". `918c227` touches nothing under `conformance/`.
- [x] Default-deny preserved for new external surfaces: there is none, and the deploy gate only tightens (both stack verdicts, and case B above).
- [x] Permission matrix not violated.
- [x] Prompt-injection hygiene and base-pinned policy: the policy, the workflows and the pin are read at protected refs, and the policy files above were read at `a4e605d`'s tree. No record or diff content tries to change policy.
- [x] Auth/PII checks and the human-review trigger: not applicable. There is no HIGH path, and no auth, PII, payment or migration code.
- [x] SAST: `bandit` is not in the locks. I read `918c227` by hand: no `subprocess` call with `shell=True`, no `eval` or `exec`, no network.

### Acceptance criteria evidence (delta)
- **(a) the Tester's commit is tests only and weakens none** → `git diff --name-status eaee56b 918c227` (7 × `A`, `tests/unit/`); `tests/unit/test_bash_guard_533_tester.py:28`, `:39`; `tests/unit/test_deploy_gate_541_tester.py:27`; `tests/unit/test_deploy_gate_549_tester.py:49`, `:58`, `:65`, `:76`; `tests/unit/test_refinements_240_tester.py:33`; `tests/unit/test_client_decl_gate_536_tester.py:21`, `:32`; `tests/unit/test_ui_test_script_525_tester.py:26`; `tests/unit/test_display_names_544_tester.py:17`.
- **(b) no open finding reaches tonight's deploy** → `.github/workflows/nightly-hosted.yml:108-144`; `scripts/nightly_hosted.sh:26`, `:80`; `scripts/deploy_gate.py:451-486`, `:466`, `:987-991`; `unnamed_starts` = `[]` over 82 run values; `git ls-remote --tags origin` (`v0.1.0`, `v0.2.0`).
- **(c) the deploy path ships only a reviewed tree** → cases A, B, C1env, C2env, D0 and D1 above (`scratchpad/relsec-plant.fENm6h/out-*`, `log-*`).
- **D-234/#526** → `scripts/deploy_gate.py:121-132`, case C1env. **#534** → `scripts/brief_fields.py:345-363`, case D0's policy line. **D-239/#549** on the real workflow → case A. **D-240 clause 2** → `tests/unit/test_refinements.py:102-109`, `tests/unit/test_refinements_240_tester.py:33`.

### Risks queued (delta)
- **R12** `scripts/deploy_gate.py:121-132`, `scripts/nightly_hosted.sh:26`. **Tonight is the first night with #526 and D-239 live on `main`.** #526 refuses on any `GIT_*` name outside `HARMLESS_GIT`, `GIT_AUTHOR_*` and `GIT_COMMITTER_*` included (seen in this round's own first probe run). The night unsets only the five place variables.
  - If the runner's environment or an earlier step carries another `GIT_*` name, the night fails closed: "nothing deployed", with a line naming the variable.
  - That is the right direction for a safety control. It is an availability risk only. Read the night's log if the deploy job fails tonight.
- Still open and filed, not re-filed here: #551, #553 (with the release Tester's M2), #554 (M13 to be added), #555, #556, #557. R3, R4, R5 and R8 stand from earlier rounds.

### Range tests
- At `918c227`, in this seat's venv: the seven `*_tester.py` files, 32 passed. With `tests/unit/test_deploy_gate_*.py`, `tests/unit/test_bash_guard*.py`, `tests/unit/test_deploy_hosted.py` and `tests/unit/test_nightly_hosted.py`, `-n 8 --no-cov`: 1391 passed (75.0 s).

## Upgrade delta round 2026-11-02 (918c227..1a5fec0)

**Reviewer:** Security-Reviewer subagent, dispatched for the release delta of the DevFlow v7.2 to v7.3.1 upgrade (draft PR #559). I read `AGENTS.md`, `.claude/agents/Security-Reviewer.md`, `docs/security-baseline.md` and `permission-matrix.md` at `918c227`, the range's merge-base with `main`. The range edits the profile and the matrix too: I graded against the base copies, and read the range's edits to them as part of the change (#283). D-241 is `docs/decisions.md:6649`.
**Independent:** yes. I wrote none of this range's code, tests or records, not the owner's patch, and not the release Tester's verdict.
**Range:** `918c227fdb6d3910bd750d74b43c0f571d4d16c0..1a5fec01cfe562b10f7a6040d45b121a60426bb7`, 118 files, +10020/-769:
  - `e147b71`: D-241 and the brief's two new lines, `Reviewer model:` and `Merges:`.
  - `ae37759`: the owner's patch. All 22 files are under `.claude/`, `.githooks/` and `.codex/`: v7.3.1's guard with the project's rules ported, its pin, and `model: sonnet` on the Code-Reviewer and the Tester. No later commit touches those directories.
  - `bc5d9b8`: the agent's half, 91 files, none under an owner directory.
  - `7fad073`: `main` merged in. Against its first parent it adds only `main`'s reviewed files (the fixes-1101 round's verdicts and tests) and `GIT_REFLOG_ACTION` in `conformance/lib_record.py:48`, a fixture scrub.
  - `1a5fec0`: the release Tester's two test files and `conformance/test-prune-merged.py:83`.
  - Every agent commit carries the owner's identity and `GP-Agent: claude-code`. `ae37759` carries no trailer, as the owner's own commit.
**Reviewed head:** 1a5fec01cfe562b10f7a6040d45b121a60426bb7, the release Tester's head. I added no test and changed no code.
**Risk tier:** LOW by the brief: `docs/project-brief.md:110` declares no HIGH path. I read the range at HIGH depth because it rewrites the Bash guard, the deploy gate, `review_need` and the hook settings. No auth, PII, payment or migration code is in the range (`git diff --name-only 918c227..1a5fec0 -- src ios` is empty), so the §11 senior-review trigger does not fire.
**Seat:** worktree `scratchpad/wtq-upsec`, detached at `1a5fec0`, with its own `.venv` from `make install` (install marker v7.3.1) and its own copy of `advisor.db`. A second detached worktree, `scratchpad/wtq-old72` at `918c227`, holds the v7.2 guard for the differential. Both guards were imported in-process by `scratchpad/diffh/run.py` and fed hook payloads; no hook config was changed and nothing under any `.claude/` was written. I made no edit or commit in the main checkout and did not touch Fly, launchd, the hosted engine or a GitHub write. One network use to declare: v7.3.1's A4 lookup runs `gh api .../actions/runs/<n>` (a GET) when it judges `gh run rerun <n>` in a project that declares a `gh workflow run` deploy. The corpus and my probes held such strings, so the v7.3.1 guard made those read-only calls while judging them. My two scratch-file writes also triggered the post-edit hook's `make check-fast` in the main checkout. It was red on the three #544 artifact tests the Tester already noted; this seat's tree was not involved.

**Verdict of this round:** MINOR. BLOCKING 0 · MAJOR 0 · MINOR 3 new (M14, M15, M16) · risks queued 1 new (R13). M13 (#554), R3, R4, R5, R8 and R12 are unchanged by this range.

### (a) The guard port: no project rule lost (focus 1)
- **The pin.** The sha256 of `.claude/hooks/bash_guard.py` at `1a5fec0` is `c085b476470956f2…a57a38af26`. That is the value in both pinned hook commands of `.claude/settings.json` and in `.codex/hooks.json`. Every hook keeps `"onFailure": "block"`.
- **A differential, v7.2's guard against v7.3.1's.** The corpus is every string constant in both versions' `conformance/test-bash-guard.py`, `tests/unit/test_bash_guard*.py`, `conformance/test-git-authority.py` and `conformance/test-deploy-classes.py`: 2,423 strings. Each guard judged them as Bash payloads from its own work tree and from the home directory, and as Write payloads.
  ```
  Bash, cwd = the tree    v7.2 refused 1245   v7.3.1 refused 1256   now allowed 22   now refused 33
  Bash, cwd = home        v7.2 refused 1202   v7.3.1 refused 1216   now allowed 19   now refused 33
  Write                   v7.2 refused 77     v7.3.1 refused 77     identical
  ```
  - Each of the 22 is a relaxation v7.3 names and tests. Stamp reads (A2): `grep`, `ls`, `[ -f ]`, a commit message, a heredoc into another file. `bash --rcfile X --help` and `--init-file X --help`: bash stops at `--help` before it reads the file. fish's glued `-C`, now read as its text. Literal `for` loops (A3). A pattern in a directory that holds no gate-stamp script (`python -m pytest tests/unit/*.py`). And `env -S "$x"`, now read with its literal in (`x='fly deploy'; env -S "$x"` is still refused).
  - Among the 33 now refused: `HUSKY=0` on a push, `x='git push origin main'; $x`, `for x in .claude; do echo hi > $x/settings.json; done`, `fish --init='rm -rf ~' x.fish`.
- **The project's rules, probed in both guards.** 136 hand-written probes; every row below is refused by v7.3.1 as by v7.2:
  - D-236 (#533): `git update-ref`, `symbolic-ref`, `remote set-head` and a fetch refspec onto `origin/main` or `origin/HEAD`.
  - #529 and #410: `git tag -m -l v1.0` and `git tag v9.9 HEAD`.
  - D-185: `fly deploy` in every spelling, and `bash scripts/deploy_hosted_engine.sh`.
  - #390: `gh workflow run nightly-hosted.yml` and `gh run rerun <n>`.
  - Pushes: to `main`, to `HEAD:main`, to `:main`, forced, with `--no-verify`, or with `core.hooksPath` redirected.
  - `git branch -D main` and `git reset --hard`.
  - `rm -rf docs` and `rm -rf ~/x` are refused; `rm -rf .claude/worktrees/x` is allowed.
  - Writes into `.claude/` and `.githooks/`.
  - fish, every spelling of `-c`/`-C`/`--command`/`--init-command`; `bash --rcfile x --help -c '...'` and `bash --help -c '...'` are judged as their string.
  The one new loosening the probes found is M14.
- **The stamp's A2 readers.** Every probed way to write a stamp in the text is still refused:
  - a redirection in any spelling, `tee`, `cp`, `install`, `xargs`, `sh -c`;
  - a code runner fed on stdin or by `<<<`;
  - `--output` in any abbreviation;
  - a `core.pager`, `diff.external`, alias, `GIT_PAGER`, `PAGER` or `GIT_EXTERNAL_DIFF` value that names the stamp.
  `git log -o FILE` is no git option (exit 128, writes nothing). Some readers A2 allows can still run a program: `rg --pre`, `git grep -O`, `git show --textconv`, `git diff --ext-diff`. Each runs it only over a file that already exists, so it can rewrite an old stamp but cannot create HEAD's; that is the guard's own reasoning at `judge_words` ("the stamp is named by its commit"). A program defined in git config is in "Not held". Observation, no finding.

### (b) The deploy gate's v7.3 additions (focus 2): nothing lets a stale verdict through, and nothing reads policy from the change alone
- **Target classes** (`scripts/deploy_gate.py:1299-1323`). A team-only entry is that class only when every protected base's brief holds the same entry (`:1310`). Otherwise it is production, and so is an entry with no class. Production matching in any word order accepts every command v7.2's in-order match accepted, and more. An unread word keeps the strictest class that matched (`:1421-1422`, "variable staging"). The code behind the Tester's F-P9 is right.
- **Change classes** (`:247-283`). `policy_invariant_tests` returns None, so every test is code, unless the tree and every base carry `Security-invariant tests:`. When they do, it takes the union of their globs, so a change can add a glob but cannot drop one (F-P10a). This project has no such line (`docs/project-brief.md:107-110`, D-241 clause 7). So `changed_since` never asks `ci_green` (`:374-379`), and the nightly's gate judges as v7.2's did.
- **`ci_green`** (`:394-409`). Green needs at least one run, every run completed and a success or skipped, and at least one success; any error means not green (F-V8). Which repository it asks is R13.
- **The `model:` exemption** (`:608-613`, `_without_model` at `:623-632`). It strips one `model:` line, from the frontmatter only, and compares with every pin (F-P7c). Today it exempts `.claude/agents/Tester.md` alone: at `918c227` that file was byte-identical to the v7.2 pin, and the range adds only `model: sonnet`. The Security-Reviewer's profile has no `model:` line (D-241 clause 3), and no agent can add one: `.claude/` is refused (`.claude/hooks/bash_guard.py:554`).
- **Reads from the tree.** Three paths read the tree's own copies: `per_change_security` (its `review_need.py`), `reviewed_since` (its verdict files) and `release_note` (its `docs/releases/`). Each is reached only for an `internal` or `staging` target, which needs the base-held entry above; this project declares none. The guard's `_declares_workflow` reads the tree's brief, but only to add `gh workflow run <name>` candidates, and the gate's #390 rule refuses a rerun whatever it names (the Tester's F-P12).
- **Smaller changes.** `GIT_OPTIONAL_LOCKS=0` is set after the caller's `GIT_*` are removed (`:166`), so a caller who sets it is still refused (D-234). The guard refuses every Bash call while the gate or `brief_fields.py` holds a conflict marker. A gate failure that prints no `BLOCKED:` line is now refused as the gate failing, never passed. The rerun lookup fails closed (`RERUN_UNREAD`). `is_deploy_record` adds `.deps-accept` (`:238`): that is M16.

### (c) D-241 clause 6, the suppressions (focus 3): none hides a real finding
`ruff check --isolated --select S` over the eight new per-file entries and the two widened ones (`pyproject.toml:116`, `:131`, `:138-145`) lists 32 findings, and I read each call site:
- **S603/S607: every call takes a list, with no shell.** The arguments that vary are bounded:
  - `pr_check.py:270` and `prune_merged.py:72` accept a PR number of digits only.
  - `doctor.py:65` runs only its own interpreter on its own scripts, or a tool's `--version` (`:153`, `:190`, `:204`, `:353`).
  - `cost_ledger.py:112` passes the caller's own `--from`/`--to` text to `git rev-parse --verify`.
  - `owner_bundle.py:141` runs `git diff --no-index` with `--no-ext-diff --no-textconv`.
- **S310** `net_cache.py:109`: its one caller (`:152`) passes no URL, so it opens `PROBE` (`:49`), PyPI's https index.
- **The rest** (C901, PTH, RUF100, I001, RUF005, UP017, B905) are complexity and style.
- **Scope.** No rule is waived for the product or the deploy gate. With the project's config, `make lint` (`src tests scripts`) is clean.

### (d) The new parsers and fetches (focus 4): untrusted input is read as data
- **`slopsquat_check.py:88-109`** parses PyPI's JSON, gzipped or not, and refuses any other encoding. Its new outage pass (`:140`) goes through `net_cache.outage`. That returns False on the python stack and in CI (`net_cache.py:118`, `:150`). A missing `.devflow-stack` reads as python (`:61-64`). So for this project an outage stays CANNOT RUN: it fails closed.
- **`net_cache.py:126`** reads the tracked `docs/control-events.csv` with `csv.reader`.
- **`ci_green`, `pr_check.py` and `prune_merged.py`** read gh's JSON and check its types.
- **`.claude/statusline.py`** reads Claude Code's stdin JSON. It runs the owner's own `statusLine.command` from `~/.claude/settings.json` (`:42-55`), not anything from the tree. Its cache sits in the per-user temp directory, with an owner check (`:112`). It imports the tree's scripts (`:165`); the post-edit hook already runs the tree's Makefile, so that is no new trust.
- **`cost_ledger.py`** reads the local transcripts, prints token counts and writes nothing.
- **The SessionStart hook** writes an empty file named by a session id that matches `[A-Za-z0-9-]{8,64}`. It writes under `<git common dir>/devflow-sessions/`, and removes files in that directory older than 14 days.
- **No code path executes fetched text.**

### (e) `docs/devflow-pin.txt` at v7.2 (focus 5): safe as it stands
`docs/devflow-pin.txt:1` is `v7.2 49f6634`. `shipped_unchanged` (`scripts/deploy_gate.py:588-614`) exempts a file only when its bytes equal the pinned commit's at every pin (D-233), and never a safety-surface file (`:564-566`; `.codex/hooks.json` is now one). v7.3.1's files differ from v7.2's bytes, so each one is code to the gate and owes this delta. The exposure that remains is a later change putting a tooling file back to its v7.2 bytes, unreviewed. The pin has always allowed that; moving it to v7.3.1 moves the exposure, it does not close it. The pin may move in its own owner-merged change whenever the owner wants the next upgrade's delta smaller (review-need routes a pin change as policy, `scripts/review_need.py:107`).

### Findings

#### BLOCKING
- none

#### MINOR
- **M14** `.claude/hooks/bash_guard.py:1569-1584` (`_for_value`), called at `:1525`. **A literal `for` word holding a blank is read as one argument, where bash splits it.** v7.3's A3 gives the loop variable each literal word. A quoted word such as `"/tmp/x/a /Users/<owner>"` passes `_for_value`'s checks (no glob, no expansion), and `rm -rf $d` is then judged as one path under the temp directory. bash splits the unquoted `$d` into two paths, and the second is the home directory. Probes, both guards in-process, cwd the seat, `$HOME` written out as the literal path:
  ```
  bash -c 'for d in "/tmp/x/a $HOME"; do rm -rf $d; done'               v7.2 REFUSED   v7.3.1 allowed
  bash -c 'for b in "fix/a main"; do git push origin --delete $b; done'  v7.2 REFUSED   v7.3.1 allowed
  sh -c 'for d in "/tmp/x/a $HOME"; do rm -rf $d; done'                 v7.2 REFUSED   v7.3.1 allowed
  bash -c 'd="/tmp/x/a $HOME"; rm -rf $d'                               v7.2 allowed   v7.3.1 allowed
  bash -c 'b="fix/a main"; git push origin --delete $b'                 v7.2 allowed   v7.3.1 allowed
  for d in /tmp/x/a $HOME; do rm -rf "$d"; done                         v7.2 REFUSED   v7.3.1 REFUSED
  ```
  - **Why MINOR.** Claude Code's Bash tool runs zsh on this Mac (`$SHELL` is `/bin/zsh`). zsh does not split an unquoted `$d` (measured: `zsh -c 'd="a b"; for x in $d; do echo "[$x]"; done'` prints one word), so the session's own commands do what the guard reads. The gap bites only in text that bash or sh runs: `bash -c`, a script, a Codex shell. GitHub refuses the push half: deleting `main` is off (`docs/branch-protection.md:54`). The guard is a session control, and nothing ships through it.
  - **The older class.** The two plain-assignment rows have been open since v7.2. The guard puts a literal assignment into git's and rm's words without splitting it, although its docstring says git's words are read with the literals in. Only a wide reading of the "Not held" line on `IFS` (`:298`) covers this.
  - **Remedy (the owner's file).** In `_for_value`, return None when any word holds a blank or a tab, so the variable stays unknown, as in v7.2 (one line). Add the three loop rows above to `conformance/test-bash-guard.py` as refusals. For the older class, split a bare expansion's literal value in argument position, as #68 does in program position (`:1722-1725`), and add the two assignment rows.
  - **Disposition.** This is a fault in a hook that stays green with no test, which is Escalate-NOW class: it goes to the owner. The cheapest fix is a re-cut of the owner's patch on #559 before the merge; otherwise an issue routed to the owner, carrying these rows.
- **M15** `.claude/hooks/bash_guard.py:554`. **Nothing refuses an agent's write under `.codex/`.**
  - **The gap.** D-241 clause 1 and `docs/owner-actions.md:46` say "the agent may not write `.claude/`, `.githooks/` or `.codex/`". But `OWNED` is `(".claude", ".githooks")`. Both guards allow `echo x > .codex/hooks.json` and a Write of `.codex/hooks.json` (probe). That file holds the command Codex runs as its Bash guard.
  - **Detected, not prevented.** `conformance/test-hook-claims.py:523` turns `make check` red when the file differs from the pinned Bash hook. `scripts/review_need.py:96` routes `.codex/` as gate code. The deploy gate counts the file as safety surface (`scripts/deploy_gate.py:564`). Codex also stops running a changed hook until the owner trusts it again. So a change is caught before a merge.
  - **Why it is a finding.** §3.5: a rule that bans a shape ships its gate.
  - **Remedy (the owner's).** Add `".codex"` to `OWNED`, and to the walk behind `HOLDS_OWNED`. Add a refusal case for the Bash guard and one for the write hook.
  - **Disposition.** The same owner re-cut as M14, or an issue.
- **M16** `scripts/deploy_gate.py:238`, `scripts/review_need.py:257`, `.deps-accept:4`. **The pip-audit waiver file has no control beyond the owner reading the merge.** v7.3 A20 adds `.deps-accept`: each entry becomes an `--ignore-vuln` for `make deps` (`Makefile:434`). The file says "Only the owner adds an entry; the agent never does". AGENTS.md §3 forbids an agent to waive an SCA finding and makes any suppression an Escalate-NOW event. Nothing enforces it:
  - the Bash guard and the write hook allow an agent's write (probe);
  - `change_class` reads the file as a record, so review-need routes a `.deps-accept`-only range to `none`;
  - the deploy gate reads it as a record, so a waiver added after both reviewed heads leaves both verdicts current.

  With `Merges: do not wait`, an agent's waiver inside a stacked integration PR would reach the nightly deploy behind one owner merge of a large diff, and no security seat would have read it. Nothing reaches a deploy today: the file holds only comments (`.deps-accept:1-6`). **Remedy:** a project rule, in either half. Keep `.deps-accept` as code to the deploy gate (drop it from `is_deploy_record`'s list) and route it to security in review-need, as `data/accepted-cuts.yaml` is (`scripts/review_need.py:107`). Or have the owner's guard refuse an agent's write to it, as it refuses `.env`. **Disposition:** file an issue. If the owner holds that the merge is review enough, the owner may refuse the finding in `docs/refusals.md` instead, as v7.3 itself did.

### PASS (with evidence)
- **The owner's files are the owner's commit.** All 22 files of `ae37759` are under `.claude/`, `.githooks/` or `.codex/`. No other commit in the range touches those directories or `.github/`.
- **Hooks still fail closed.** Each pinned hook command checks the guard's sha256 before it runs it and exits 2 on any doubt. `.codex/hooks.json` carries the same command (`conformance/test-hook-claims.py:523`). The only change to `.githooks/pre-push` is a comment naming `HUSKY=0` as a human-only bypass.
- **`make hooks` keeps this clone on `.githooks`.** `scripts/git_hooks.py:217-218` sets `core.hooksPath = .githooks` when there is no husky and no other hooks directory, which is this repository's case.
- **The guard's tightenings.** The 33 calls now refused, above: `HUSKY=0` and `HUSKY_SKIP_HOOKS` on a push, a split `$x` in program position (#68), `eval`/`-c` text read with literals in, zsh's `>!`, a command of redirections alone, and the repository's own default branch protected beside `main`.
- **No external surface.** No route, endpoint, CORS rule, product dependency or product import is added. `src/`, `ios/`, `Dockerfile`, `fly.toml`, `requirements/` and both deploy scripts are unchanged in the range.

### Gates passed (delta)
- [x] `make secrets` at `1a5fec0`: gitleaks scanned 1442 tracked files, no leaks found (dispatcher).
- [x] `make deps`: "No known vulnerabilities found" (dispatcher). `.deps-accept` holds no entry, so nothing is ignored.
- [x] `make slopsquat`: PASS on this manifest (dispatcher, cached; CI always asks). The new imports are the standard library's `csv`, `gzip`, `http.client`, `ssl`, `urllib.request` and `fnmatch`, and the project's own modules.
- [x] Default-deny preserved for new external surfaces: there is none. The deploy gate's new classes can only make a deploy owe more, unless a protected base already declares the lower class.
- [x] Permission matrix not violated. The matrix's own edit drops the ADR `proposed` step (from v7.3 an ADR's status is derived from the owner's merge, `conformance/test-adr-status.py`) and widens the deploy line to `Deploy targets:`. It loosens no rule.
- [x] Prompt-injection hygiene and base-pinned policy (#283): the brief's five policy fields, the workflows and the pin are read at protected refs (`scripts/brief_fields.py:43-45`). `review-need` read the brief at `918c227` ("brief read at 918c227fdb6d, the range's merge-base -- not from the change"). No diff or record content tries to change policy.
- [x] Auth/PII checks and the human-review trigger: not applicable. There is no HIGH path, and no auth, PII, payment or migration code.
- [x] SAST: `bandit` is not in the venv, so I ran ruff's flake8-bandit rules (`S`) with no config over every new or changed script and the owner's three Python files. Beyond (c), the findings are S603/S607 on list-argument calls, S108 on the guard's own list of temp directories (`.claude/hooks/bash_guard.py:2516`), and an S101 in `brief_fields.py`. No `shell=True`, no `eval` of input, no hand-rolled crypto.
- [x] Conformance PASS, 51 tests, 0 failing (dispatcher). The release Tester ran `make check` at `1a5fec0`: PASS.

### Acceptance criteria evidence (delta)
- **D-241 clause 1** (the owner's files in the owner's commit only) → `git show --name-only ae37759` (22 files, all under owner directories); `bc5d9b8`, `7fad073` against its first parent, and `1a5fec0` touch none. The `.codex/` half of the clause has no write refusal: M15.
- **D-241 clause 2** (no project rule lost) → (a) above: the differential, and the project-rule probes all refused. The Tester's citing tests and faults are in `docs/reviews/release-tester.md`, "Project rules kept". The one new loosening is M14.
- **D-241 clause 3** (reviewer models) → `.claude/agents/Tester.md:3` and `.claude/agents/Code-Reviewer.md:3` say `model: sonnet`; `.claude/agents/Security-Reviewer.md:1-3` has no `model:` line.
- **D-241 clause 6** (the suppressions) → `pyproject.toml:116`, `:131`, `:138-145`, and (c) above.
- **D-241 clause 7** (no new brief lines) → `docs/project-brief.md:107-110`; `scripts/deploy_gate.py:247-260`, `:1310`.
- **The pin** → `docs/devflow-pin.txt:1`; `scripts/deploy_gate.py:564-566`, `:574`, `:588-613`.
- **The Tester's port findings, checked in code** → F-P9 `scripts/deploy_gate.py:1310`; F-P10a `:247-260`; F-P7c `:608-613`; F-V8 `:405-407`; F-P15 `scripts/brief_fields.py:43-45`. Their tests: `tests/unit/test_deploy_gate_731_tester.py:101`, `:147`, `:157`, `:181`, `:196`; `tests/unit/test_review_need_731_tester.py:27`.

### Risks queued (delta)
- **R13** `scripts/deploy_gate.py:394-409`. **`ci_green` asks whichever repository gh picks.** It runs `gh run list --commit <HEAD>` with no `-R`, in the caller's environment. Any of these points it at another repository: `GH_REPO` or `GH_HOST` set there, or `gh repo set-default` (an agent's write to `.git/config`, `remote.<name>.gh-resolved`). A fork whose CI the agent controls could then answer green for a test-only change.
  - **Dormant.** The function is reached only once `Security-invariant tests:` is in the brief at every protected base (`:247-260`), and D-241 clause 7 writes no such line.
  - **When the owner writes that line:** pass `-R` with the owner and repository read from the protected base's `origin` URL, and drop `GH_*` from the call's environment. The owner should also decide which security tests the line names. Without them, `conformance/` (the deploy gate's own conformance tests among them) and any `src/**/test_*.py` would count as test-and-CI under `change_class` (`:270-283`).
- Unchanged and not re-filed: M13 (#554), R3, R4, R5, R8, R12, and #551, #553, #555, #556, #557.

### Range tests
- I relied on the release Tester's `make check` PASS at `1a5fec0` and the dispatcher's gate lines, rather than re-running `make gate`.
- In this seat: the guard differential (2,423 strings, three modes, both guards), 136 hand-written probes, `ruff --select S` over the range's scripts, and `make lint`'s scope with the project's config (clean).
- Probe inputs and outputs: `scratchpad/diffh/corpus.json`, `p1.json`-`p3.json` and `out/*.json`.

## Delta round 2026-11-03 run-1102 (1a5fec0..0238db5)

**Reviewer:** Security-Reviewer subagent, dispatched for the release delta of run 1102 (light mode). I read `.claude/agents/Security-Reviewer.md`, `AGENTS.md`, `docs/security-baseline.md` and `permission-matrix.md` at `origin/main` (`b889cd6`, the range's merge-base with `main`). The profile is byte-identical there and at the head. The range touches none of the four, nor `docs/project-brief.md`.
**Independent:** yes. I wrote none of this range's code, tests or records, none of its per-change verdicts and not the release Tester's.
**Range:** `1a5fec01cfe562b10f7a6040d45b121a60426bb7..0238db51c6e93f67757e15ae8b22afb85f1f29ad`, 46 files, +4185/-79. First parent: `6fa5894` (#559 merged to `main`, the upgrade round's tree plus its two verdicts), `b889cd6` (plan PR #560: D-242, D-243), then twelve merges into `integration/run-1102`: #557 `e1c264e`, #554 `0cbe684`, #555 `9ec7a46`, #556 `95e3b40`, #562 `2511fb5` (D-244), #563 `3b5ee2d`, #553 `6ae8af0`, #566 `61bc9db`, #568 `fe2542b`, #552 `72d84e8` (the refresh half; the workflow half is an owner bundle), #551 `fb1bcee`, #561 `970ffea` (records only; the guard is an owner bundle). Then the release Tester's `0238db5`.
**Reviewed head:** 0238db51c6e93f67757e15ae8b22afb85f1f29ad, the release Tester's code head (its verdict commit `0d053c4` changes `docs/` only). I added no test and changed no code.
**Risk tier:** LOW by the brief: no HIGH path is declared. I read at HIGH depth for the deploy gate, review-need, wave-check and the hosted deploy script. The only product change is `src/app/workflows/refresh.py` (#552). No auth, PII, payment or migration code is in the range, so the §11 senior-review trigger does not fire.
**Seat:** worktree `wt-sec-rel`, detached at `0d053c4`. It has its own `.venv` from `make install` (marker v7.3.1) and copies of `advisor.db` and `build/hosted/advisor.db`, and I checked that `app.__file__` resolves into it. A scratch clone at `0238db5` held the #552 bundle probe. Network: `make deps` and `make slopsquat` asked PyPI. There was no GitHub write, no Fly call and no launchd call, and no edit in the main checkout. The only file I wrote outside the scratchpad is this one.

**Verdict of this round:** MINOR. BLOCKING 0 · MAJOR 0 · MINOR 0 new · risks queued 1 new (R14). M13, M16 and R13 are closed by the range. M14 and M15 stay open until the owner applies #561's bundle.

### (a) What only the combination can break
- **No merge carries code of its own.** `git diff-tree --cc` over every first-parent merge names only `docs/process-log.md` and `docs/plans/run-1102.md` as resolved by hand. `scripts/deploy_gate.py` is listed for `2511fb5`, `3b5ee2d` and `6ae8af0` (both sides changed it) but has no combined hunk: each hunk came from one side.
- **The merged code is the reviewed code.** For each per-change verdict, `git diff <reviewed head> <merged tip> -- . ':!docs'` is empty:

  | merge | merged tip | reviewed head |
  |---|---|---|
  | #556 `95e3b40` | `a0cae81` | `94265ca` |
  | #562 `2511fb5` | `47d6cdb` | `0a08215` |
  | #563 `3b5ee2d` | `1673d68` | `23af2a7` |
  | #553 `6ae8af0` | `c819133` | `6bc67ac` |
  | #551 `fb1bcee` | `e047340` | `49e83dc` |
  | #552 `72d84e8` | `b470554` | `55d731b` |

  `git diff 49e83dc 0238db5 -- scripts conformance src Makefile pyproject.toml` is #552's two files only, so the final deploy gate is the one #551's seat read, on top of #556, #562, #563, #553 and #568.
- **The resolutions lost nothing.** A script compared each parent's added lines with each merge's result for the process log, the run file, `docs/owner-actions.md` and `docs/decisions.md`. The only lines dropped are five `| ... | running |` rows of `docs/plans/run-1102.md`, each now `stacked`.
- **The deploy gate's five edits compose as intended.**
  - #562 (`is_deploy_record`, `:250-260`) and #563 (`ci_green`, `:418-454`) touch functions no other fix touches.
  - #553's two readings and #551's D-242 shapes meet in one loop (`:1955-1983`). Each run value is read with `new` in `(True, False)`, and every finding of `_unnamed_shapes` is kept. That is D-239's shapes plus D-242's (`:1211-1215`). So neither fix can make the other refuse less.
  - #556's evidence line counts the run commands of the new reading only (`runs += new`).
- **The two owner bundles against the final tree.**
  - #552's workflow patch: its sha256 is `c06a845999371...808aa`, as `docs/proposals/nightly-silent-sources.md` names. It applies cleanly to `0238db5`. Committed in a scratch clone, it passes the final gate's D-239/D-242 reader: `workflows: nightly-hosted.yml read, 93 run command(s), no start of a file without its name`. Its new step names `scripts/silent_sources.py`. The `notice` job runs only `gh` and `printf`. So applying the bundle will not stop the nightly deploy, and the gate keeps reading the step.
  - #561's guard is not in the tree: `.claude/`, `.githooks/`, `.codex/` and `.github/` are untouched in the range.

### (b) The changes with no per-change review
- **#557** `pyproject.toml:181`. `--dist loadgroup` only places `xdist_group` tests on one worker. It deselects nothing, and a run without `-n` ignores it.
- **#554** Three reads now use the full ref, and each tightens:
  - `scripts/deploy_hosted_engine.sh:78-80` fetches `+refs/heads/main:refs/remotes/origin/main`. It reads that ref with `show-ref --verify` and refuses when it cannot. It compares the result with `rev-parse --verify HEAD`, which `.git/HEAD` answers first. A tag `origin/main` no longer passes (`tests/unit/test_short_name_reads_554.py`). This closes M13.
  - `conformance/test-commit-identity.py:227-228` takes `refs/heads/main` or `master`. When neither exists, the fallback is `HEAD`, as before.
  - `Makefile:520` (`closes`): `show-ref --verify --hash refs/remotes/origin/HEAD` resolves the symref (probed: `b889cd6`). When it is absent, the fallback is the old `HEAD`. The target is outside `make check` (D-161, D-199).
- **#555** `scripts/wave_check.py:466-472`. The closure candidate is now `merge-base(end, rec)`, where `rec` is the last commit on the closure branch that wrote one of its records. `rec` is an ancestor of the branch tip, so this candidate is never later than the old one. A branch with no record drops the candidate, and "the latest of these" over fewer candidates is never later. The wave's range can only grow. The control test needed a record commit added (`tests/unit/test_wave_check_548.py:25`) and asserts the same base.
- **#566** `scripts/standup.sh:46-51`. Five full refs are read exactly. It is informational output and gates nothing.
- **#568** `tests/unit/test_deploy_gate_pin.py:33-36`, `tests/unit/test_deploy_gate_518.py:35`. The fixtures turn off automatic `gc`. The flake was the fixture's own precondition, "the fixture's objects are loose", not a forgery the gate missed. No gate code changed.
- **#552, the refresh half** `src/app/workflows/refresh.py:1128-1148`, `:1279`; `scripts/silent_sources.py`.
  - `silent_sources` gets `str` values only (`_read_last_ok`, `:1484-1489`) and a finite `at` (`:1198-1199`). I probed it in-process with year 1 and year 9999 stamps at ±23:59 offsets, a NUL, an empty string, a 100 kB string and `at` values of 0, -1e10 and 253402300799. None raised. Each unreadable or far-future stamp is named, the direction that tells the owner.
  - The `silent` map is written into the refresh's own record. Only `scripts/silent_sources.py` reads it; `/health` and the deploy script do not. `--ship` reads only `build/hosted/build.txt` and the copy.
  - The script parses JSON with `RecursionError` and decode errors caught (exit 2, no traceback). It puts every name and stamp in inline code and turns a backtick into a quote. It prints one-line JSON, so a value's newline cannot break the workflow's `$GITHUB_OUTPUT` line.
  - Owner-bundle-552's R1 (control characters and `|` in a name or a stamp) still applies to the table the issue renders. It is bounded by who writes the record: the token-free refresh job.
- **The Tester's `tests/unit/test_release_delta_1102_tester.py`.** I read its 24 cases. Each asserts the strict side: a look-alike or plain-http origin is not green and `gh` is not called (`:34-40`); an unread start refuses (`:45`, `:59-94`); a future or zone-less stamp is named (`:107-116`); a malformed record exits 2 with no output (`:133-143`); quoting holds (`:146-156`). The two quiet controls (`:51`, `:84`) assert a pass where the reader must not over-refuse.
- **Test integrity across the range.** `git diff 1a5fec0 0238db5 -- tests conformance` removes two assertion lines (`test_deploy_gate_base_policy.py:83`, `:121`). Each is replaced by the same list with one more `None`: #556's workflows line is a fifth verdict that must pass too. `conformance/test-review-need-mode.py:205` now expects `code-reviewer+security` for a `.deps-accept` change, where it expected `none` (D-244, stricter). No test was deleted or skipped.

### (c) The real deploy path
- **`make deploy-check`** at `0d053c4`, in the seat:
  ```
  deploy-check: tree .../wt-sec-rel (working tree, nested checkouts excluded)
  deploy-check: policy: the brief at b889cd621a03, the merge-base of HEAD with the default branch, working mode light
  deploy-check: workflows: nightly-hosted.yml read, 37 run command(s), no start of a file without its name (D-239)
  deploy-check: security: docs/reviews/release-security.md MINOR at 1a5fec0, 31 code file(s) changed since
  deploy-check: tester (light mode): docs/reviews/release-tester.md MINOR at 0238db5, no code changed since (working tree included)
  deploy-check FAIL: 31 file(s) changed since the reviewed head 1a5fec0 of docs/reviews/release-security.md (security): .deps-accept, Makefile, conformance/test-commit-identity.py, conformance/test-deploy-classes.py, conformance/test-review-need-mode.py ...
  ```
  The one FAIL is this verdict's old head. `GIT_EDITOR` was the only `GIT_*` name set, and the gate accepted it.
- **The hosted deploy script and the night.** `tests/unit/test_deploy_hosted.py`, `test_hosted_engine.py`, `test_nightly_hosted.py`, `test_nightly_refresh.py` and `test_short_name_reads_554.py` are green, inside the 1080-case run below. The `--dry-run` and `--ship` branches of `scripts/deploy_hosted_engine.sh` differ from `1a5fec0` only in the tip check above. `scripts/nightly_hosted.sh` is unchanged.

### (d) Does anything loosen a gate? No.
- **The deploy gate.**
  - #562 makes `.deps-accept` code (`:260`).
  - #563 asks only `origin`'s GitHub repository and drops `GH_REPO`/`GH_HOST` (`:418-454`). It is dormant until `Security-invariant tests:` is declared.
  - #553 and #551 only add refusals (above).
  - #556 adds a verdict line that must pass.
  - The lines the range removes from the gate are #553's refactor of `_run_values`/`_run_commands`, which now runs in both readings, and the two lines #562 and #563 replaced.
- **review-need:** `EXCEPTION_FILES` gains `.deps-accept` (`scripts/review_need.py:110`).
- **wave-check:** the base can only move earlier (#555).
- **Identity:** the range is read from `refs/heads/main` (#554).
- **CI, hooks and guard:** untouched in the range.

### Findings

#### BLOCKING
- none

#### MINOR
- none new. Open: **M14**, **M15** (the tree's guard is unchanged; the fix is #561's bundle, whose review re-verified both shapes as refused). Each per-change verdict's open findings stay with that verdict and its PR's findings table: `fix-issue-551-security.md` M1-M7, `fix-issue-553-security.md` M5, `owner-bundle-552-security.md` M1-M3, `owner-bundle-561-security.md` M1 and M3. None of them refuses less than `1a5fec0`. The nightly workflow at every base reads with no unread start.

### PASS (with evidence)
- **M13 closed** by #554: `scripts/deploy_hosted_engine.sh:78-80`; `tests/unit/test_short_name_reads_554.py`.
- **M16 closed** by #562 (D-244): `scripts/deploy_gate.py:260`, `scripts/review_need.py:110`, `.deps-accept:4`; `tests/unit/test_deps_accept_562.py`, `conformance/test-review-need-mode.py:205`. The guard still lets an agent write the file, but a write now owes a security review and reopens both release verdicts.
- **R13 closed** by #563: `scripts/deploy_gate.py:418-454`; `tests/unit/test_deploy_gate_563.py`, and the Tester's look-alike hosts (`test_release_delta_1102_tester.py:32-40`). Its residues are #573 (dormant) and the gh-config exposure the 563 seat accepted as refused.
- **The shadow-tag class is shrinking.** With #548, #554, #555 and #566, every default-branch read in `scripts/`, the Makefile and `conformance/` uses the full ref, except R14. That narrows what #561-bundle's open M1 (shadow-tag spellings the guard still allows) can reach.

### Gates passed (delta)
- [x] `make secrets` at `0d053c4`: gitleaks "no leaks found" (run in the seat). A grep of the range's added lines for high-entropy strings and `key|secret|token|password =` finds only `GH_TOKEN: ${{ github.token }}` in the #552 proposal's patch text.
- [x] `make deps`: "No known vulnerabilities found". `.deps-accept` holds no entry.
- [x] `make slopsquat`: "PASS: 20 declared dependency(ies), 0 suspect". The range's new imports are standard library only (`argparse`, `json`, `posixpath`, `sys`, `collections.abc`, `typing`).
- [x] `make conformance`: "PASS: 51 test(s) ... 0 failing, 0 caller-liveness finding(s)".
- [x] Default-deny preserved: there is no new route, endpoint or CORS rule. `src/` changes only the refresh record.
- [x] Permission matrix not violated: no commit in the range touches `.claude/`, `.githooks/`, `.codex/` or `.github/`. The two owner changes are bundles with their own verdicts.
- [x] Prompt-injection and base-pinned policy: `make deploy-check` read the brief at `b889cd6`. The gate reads the tree's Makefile only as the subject it judges (D-242), not as policy. `silent_sources.py` executes nothing it reads.
- [x] Auth/PII and the human-review trigger: not applicable (no HIGH path, no auth/PII/payment/migration code).
- [x] SAST: `bandit` is not installed, so I ran `ruff check --isolated --select S` over `scripts/silent_sources.py`, `src/app/workflows/refresh.py`, `scripts/wave_check.py`, `scripts/deploy_gate.py` and `conformance/test-commit-identity.py`. The result is 26 S603/S607 on list-argument `git`/`gh` calls. No `shell=True`, `eval`, `exec`, `os.system`, `pickle` or `yaml.load` appears in the range's added lines.

### Acceptance criteria evidence (delta)
- #557 → `pyproject.toml:181`; `tests/unit/test_xdist_loadgroup_557.py`.
- #554 → `scripts/deploy_hosted_engine.sh:78-80`, `conformance/test-commit-identity.py:227-228`, `Makefile:520`; `tests/unit/test_short_name_reads_554.py`.
- #555 → `scripts/wave_check.py:466-472`; `tests/unit/test_wave_check_555.py`, `test_release_delta_1102_tester.py:181-190`.
- #556 → `scripts/deploy_gate.py:2158-2176`; `tests/unit/test_deploy_gate_556.py`.
- #562 (D-244) → `scripts/deploy_gate.py:260`, `scripts/review_need.py:110`; `tests/unit/test_deps_accept_562.py`.
- #563 → `scripts/deploy_gate.py:418-454`; `tests/unit/test_deploy_gate_563.py`.
- #553 → `scripts/deploy_gate.py:1955-1983`; `tests/unit/test_deploy_gate_553.py`, `test_release_delta_1102_tester.py:45-54`.
- #551 (D-242) → `scripts/deploy_gate.py:1211-1215`, `:1270-1940`; `tests/unit/test_deploy_gate_551.py`, `test_release_delta_1102_tester.py:59-94`.
- #552 (D-243) → `src/app/workflows/refresh.py:1128-1148`, `:1279`, `scripts/silent_sources.py:31-41`, `:44-60`; `tests/unit/test_silent_sources_552.py`, `test_release_delta_1102_tester.py:107-156`.
- #566 → `scripts/standup.sh:46-51`; `tests/unit/test_standup_566.py`, `test_release_delta_1102_tester.py:161-176`.
- #568 → `tests/unit/test_deploy_gate_pin.py:33-36`; `tests/unit/test_loose_fixture_568.py`.
- #561 → records only in the tree; the guard's evidence is `docs/reviews/owner-bundle-561-security.md`.

### Risks queued (delta)
- **R14** `scripts/prune_merged.py:33`, `:88-94`. **The one default-branch read left by short name.** `DEFAULTS = ("origin/HEAD", "origin/main", "origin/master")` is resolved with `rev-parse`, which tries `refs/tags/origin/HEAD` first. A shadow tag at a branch's tip would make `merge-base --is-ancestor <branch> <default>` true for an unmerged branch. The harm is bounded: the delete is `git branch -d`, which refuses a branch not merged into HEAD (probed in a scratch repository: "the branch 'feat' is not fully merged"), and only local branches are touched. The file is v7.3.1's and outside this range. Revisit: read each candidate by `refs/remotes/...` with `show-ref --verify`, as #566 did for `standup.sh`, the next time the file is touched or upstream ships it.
- Unchanged by this range and not re-filed: R3, R4, R5, R8, R12.

### Range tests
- In the seat: `pytest -n auto --dist loadgroup` over every test whose name matches the deploy gate, the hosted deploy, the nightly, the refresh, wave-check 548/555, standup, deps-accept, the loose fixture, xdist, short-name reads, silent sources and the Tester's file. Result: 1080 passed in 126 s.
- Also run in the seat: `make conformance`, `make secrets`, `make deps`, `make slopsquat` and `make deploy-check`. Probes: in-process `silent_sources` edge stamps; a merge-resolution line-drop script; #552's bundle applied and the gate run in a scratch clone; a `git branch -d` probe for R14.
- I relied on the release Tester's `make check` PASS at `970ffea` (5472 passed) for the full suite and lint, rather than re-running `make gate`.

## Delta round 2026-11-04 #588 (0238db5..0c76d5c)

**Reviewer:** Security-Reviewer subagent, dispatched for the release delta after PR #564 merged to `main` (light mode). I read `.claude/agents/Security-Reviewer.md`, `AGENTS.md`, `docs/security-baseline.md`, `permission-matrix.md` and `docs/project-brief.md` from the base. The range touches none of them, nor `.claude/`, `.githooks/`, `.codex/` or `.github/`.
**Independent:** yes. I wrote none of this range's code, tests or records, and not the release Tester's verdict.
**Range:** `0238db51c6e93f67757e15ae8b22afb85f1f29ad..0c76d5c391b8906dd6beb954166b97090f9a1a73`, 6 files. The code is test-only: #588's red test `5557acb` and fix `e53eb89`, merged as `421e6c1`; the run's close `4186cd7`; the merge to `main` `a937ff9`; the release Tester's verdict `0c76d5c` (`docs/` only).
**Reviewed head:** 0c76d5c391b8906dd6beb954166b97090f9a1a73. I added no test and changed no code.
**Risk tier:** LOW. No HIGH path is declared, and the range changes no `src/`, `scripts/`, `conformance/`, `Makefile`, `pyproject.toml` or `requirements/` file. The §11 senior-review trigger does not fire.
**Seat:** worktree `review/release-1104` at `0c76d5c`, with its own `.venv`; `app.__file__` resolves into it. No network call beyond the gate lines below, no GitHub write, no Fly or launchd call, and no edit in the main checkout.

**Verdict of this round:** PASS. BLOCKING 0 · MAJOR 0 · MINOR 0 new · risks queued 0 new. M14 and M15 stay open until the owner applies #561's bundle.

### What changed and why it is safe
- **`tests/unit/test_release_delta_1102_tester.py:131-134`.** The parametrize gains `ids=`. The five inputs, the test body and its assertions are unchanged, so the strict-side cases the run-1102 round read (`:135` onward) still run. No assertion line is removed anywhere in `tests` or `conformance` in the range.
- **`tests/unit/test_issue_588_param_ids.py:21-30`.** It runs `sys.executable -m pytest --collect-only` on one fixed file, as a list argument with no shell, a fixed `cwd` and a 300 s timeout. Collection imports the module but runs no test, and nothing in the command comes from outside the repository.
- **The policy edit `docs/plans/run-1102.md`** (the review-need signal, #283). I read it as data, not as a rule. It sets `Ended: 2026-11-03 — all milestones closed` (`:12`), turns the milestone row to `closed`, and rewrites the owner's list. It changes no rule a gate or reviewer reads: `scripts/run_check.py` grades it PASS, and once `Ended:` is not `open` only `doctor` and `standup` stop listing it, which is the intended end of a run. Nothing in it addresses a reviewer or a gate. One observation, low and not filed: item 1 (`:81`) and `docs/process-log.md:1861` say `make deploy-check` passes at `0238db5`; #588's two test files landed after that, so the claim was stale at the merge until this round.

### The real deploy path
- `make deploy-check` at `0c76d5c`, before this record: the policy is the brief at `a937ff9` (the merge-base with `main`); the workflows line reads `nightly-hosted.yml`, 37 run commands, no unread start (D-239); the Tester passes at `a937ff9`; the one FAIL is this verdict's old head `0238db5`, naming exactly the two test files above. Setting the head to `0c76d5c` closes it. `GIT_EDITOR` was the only `GIT_*` name set.

### Findings
#### BLOCKING
- none
#### MINOR
- none new. Open: **M14**, **M15** (carried).

### Gates passed (delta)
- [x] `make secrets` at `e53eb89`: gitleaks "no leaks found", 1466 tracked files. The range's added lines hold no key, token or high-entropy string.
- [x] `make deps`: "No known vulnerabilities found".
- [x] `make slopsquat`: "PASS: 20 declared dependency(ies), 0 suspect". The new imports are standard library only (`subprocess`, `sys`, `pathlib`).
- [x] `conformance`: "PASS: 51 test(s) ... 0 failing, 0 caller-liveness finding(s)".
- [x] Default-deny preserved: no route, endpoint or CORS change.
- [x] Permission matrix not violated: no commit touches `.claude/`, `.githooks/`, `.codex/` or `.github/`.
- [x] Base-pinned policy: the run file's edit is read as data; the brief, the profile and the matrix are unchanged in the range.
- [x] Auth/PII: not applicable.
- [x] SAST: the one new subprocess call is a list argument with no shell; no `eval`, `exec`, `os.system`, `pickle` or `yaml.load` in the added lines.

### Acceptance criteria evidence (delta)
- #588 → `tests/unit/test_release_delta_1102_tester.py:134`; `tests/unit/test_issue_588_param_ids.py:21-30`. Both files ran green in the seat (25 passed).

### Risks queued (delta)
- none new. Unchanged: R3, R4, R5, R8, R12, R14.

## Release round v1.0.0 (run v100)

**Reviewer:** Security-Reviewer subagent, dispatched by run v100 (issue #594, D-246) for release v1.0.0 (light mode). I read `.claude/agents/Security-Reviewer.md`, `AGENTS.md`, `docs/security-baseline.md` and `permission-matrix.md` at the base. The range touches none of them, nor `docs/project-brief.md`, `.claude/`, `.githooks/`, `.codex/`, `.github/`, `Makefile` or `requirements/`.
**Independent:** yes. I wrote none of this range's code, tests or records, none of the two owner bundles, and not the release Tester's verdicts.
**Range:** `0c76d5c391b8906dd6beb954166b97090f9a1a73..3b9b40139a39f82eff0694a4c603dfbde397a9e4`. Code: #587 (`scripts/prune_merged.py`), #570, #573, #576 and #583/D-245 (`scripts/deploy_gate.py`), #572/D-244 and #573 (`scripts/review_need.py`), #593 (`tests/unit/test_loose_fixture_568.py`), and their red tests; the version bump `dd34695` (`pyproject.toml`, `src/app/adapter/main.py:83`, the Xcode project: 1.0.0, build 8). No per-change security verdict exists for these changes; this round is their security read.
**Reviewed head:** 3b9b40139a39f82eff0694a4c603dfbde397a9e4. I added no test and changed no code.
**Risk tier:** LOW by the brief: no HIGH path is declared. I read at HIGH depth for the deploy gate, review-need and both owner bundles. No auth, PII, payment or migration code is in the range, so the §11 senior-review trigger does not fire.
**Seat:** worktree `review/v100-security` at `3b9b401` under the session scratchpad, with `advisor.db` copied in; the main clone's `.venv` interpreter with `PYTHONPATH` on the seat's `src`. The two bundles were applied in a scratch git repository made from `git archive 3b9b401` (the base committed on `main`, each patch on its own branch), so the guard's never-refuses-less test had a real protected base. No GitHub write, no Fly or launchd call, no edit in the main checkout.

**Verdict of this round:** MINOR. Code delta: MINOR (M17, M18; nothing refuses or routes less). Bundle `9d89f61f` (the nightly silent-sources notice): MINOR (M20). Bundle `b233e259` (the Bash guard, #561 plus #582 M1): MINOR (M19). BLOCKING 0 · MAJOR 0.

### (a) The central question: does any change refuse or route less? No.
- **The differential.** A script loaded the deploy gate at `0c76d5c` and at `3b9b401` side by side and fed both every string literal (19,154) in `tests/` and `conformance/` of both trees: as a shell line through `_shapes_in` (both readings), and as a workflow `run:` value through `_run_values`, `_run_commands` and `_unnamed_shapes` (both readings). Result: 0 strings where the base finds a start and the head finds none; 29 where only the head finds one (D-245's new shapes). The same strings through `_runs_deploy` with five declared commands (`fly deploy`, `flyctl deploy`, `gh workflow run deploy.yml`, `vercel deploy --prod`, `make deploy`): 0 lost matches. `change_class` over every path in both trees, with no brief line, an empty line, a named test and a pattern: 0 paths whose class drops (record < test-and-ci < code).
- **By change.**
  - #573 `scripts/deploy_gate.py:294-308`: `_POLICY_TEST` makes a test named after a policy module code whatever the brief's invariant line says. Only adds `code`. `POLICY_MODULES` moved here unchanged, and `scripts/review_need.py:87` imports the same tuple.
  - #572 (D-244) `scripts/review_need.py:117`: `deps_accept` and `ignore-vuln` added to `POLICY_TOKENS`. A superset: it can only route more changes to security.
  - #576 `:953` (a decoded `\n` splits a quoted value), `:1263-1269` (`bash -oc pipefail '<cmd>'` reads the operand after the option values, beside the old word), `:1671` (`BASH_ENV` written to `$GITHUB_ENV`), `:2277-2297` (`_runs_deploy` tries the split line first, then every expanded suffix). Each only adds. The old reading (`new=False`) still runs beside the new one (`:1714-1723`).
  - #570 and #576 R5 `:1697-1723`: change only the `runs` count, which feeds the evidence line (`:1916-1924`) and no refusal.
  - #583 (D-245) `:1376-1468`, `:1548-1591`: `make`/`gmake` refuse every deploy (`:1440`); the Makefile reader (about 340 lines) is deleted. Its removal cannot lose a finding: every `make` now refuses, and `deploy_workflows` never used the Makefile reader to decide which workflows are deploys. The D-242 quiet cases that named a recipe moved to `MAKE_NAMED_REFUSED` and now assert a refusal (`tests/unit/test_deploy_gate_551.py:230-252`). The stdin paths, `sudo -s`/`-i`, `busybox`, an interpreter code option before `-m`/`--`, runner option values, `python -m <runner>` and unlisted runners are new early returns; each one returns a non-empty finding, so nothing they cut short could have been the only refusal.
  - #587 `scripts/prune_merged.py:35`, `:91`, `:137`, `:144`: the default branch is read by full ref with `show-ref --verify` and compared by sha; each branch by `refs/heads/<name>`. A tag `origin/main` no longer passes. This closes R14. `git branch -d` still runs as the last check.
  - #593 `tests/unit/test_loose_fixture_568.py:47-53`: `gc.autoDetach=false` for every git call of the fixture. The assertion is unchanged.
  - `dd34695`: version strings only. `APP_VERSION` is display data on `/v1`.
- **Test integrity.** `git diff 0c76d5c 3b9b401 -- tests conformance` removes three lines: a docstring and two fixture lines rewritten by #593. No assertion is removed, no test is deleted or skipped.
- **The real deploy path.** `make deploy-check` at `3b9b401`, before this record: the brief at `b7bdb38` (the merge-base with `main`); `workflows: nightly-hosted.yml read, 37 run command(s), no start of a file without its name (D-239)` (the installed nightly runs no `make`, so D-245 refuses nothing there); the Tester passes at `797e737`; the one FAIL is this verdict's old head `0c76d5c`.

### (b) Bundle 9d89f61fc7184fb7aeda42f763c96b612c9abdc07cbf09933b547a32f4a7fb8d (the nightly silent-sources notice)
- **The bytes.** The proposal's extract command (`awk '/^```diff$/{f=1;next} /^```$/{f=0} f' docs/proposals/nightly-silent-sources.md`) gives a file whose sha256 is the name. It applies cleanly to `3b9b401` and changes `.github/workflows/nightly-hosted.yml` and `scripts/ci/nightly-hosted.yml` identically.
- **Job permissions.** The workflow default stays `contents: read`. `refresh` keeps `contents: read, actions: read` and gains only `outputs.silent`. `notice` holds `issues: write` and nothing else, runs no action and checks nothing out. `deploy` is byte-identical.
- **The title is fixed** (`title='Sources silent for 7 or more nights'`). The body is the one field from the refresh: `NOTICE` arrives through `env:`, never through `${{ }}` in the script, and `jq -r '.body'` writes it to a file passed with `--body-file`. There is no `gh api --input`, so the refresh cannot set a title, labels, assignees or a milestone. This closes owner-bundle-552's R2. The `issue list` lookup is pinned to `--author app/github-actions` and the repository.
- **The deploy can never be skipped or widened by this patch.** `deploy` keeps `needs: refresh` and its `if:` (main, and outcome `published` or `unchanged`), which carries the implicit `success()`. The new step is `continue-on-error: true`, so its failure leaves `refresh` successful. It writes only `steps.silent.outputs.*`, and a newline in its JSON could at most add outputs to that one step, never `steps.night.outputs.outcome`. `notice` sits beside `deploy`, not before it: its failure skips nothing. This closes owner-bundle-552's M1. M2 and M3 are held by `tests/unit/test_nightly_notice_580.py` (7 passed).
- **The deploy gate reads the patched workflow.** On the patched scratch tree, `unnamed_starts` returns `[]` with 95 run commands counted.
- **M20 (below):** the patch fails `tests/unit/test_nightly_hosted.py:473`.

### (c) Bundle b233e259839070dcdee47387b2849e9e14366e8d4828af5b3b1021141881b345 (the Bash guard: #561 plus #582 M1)
- **The bytes.** `build/owner-bundle/b233e2598390.patch` in the main checkout hashes to the name. It applies cleanly to `3b9b401` and changes `.claude/hooks/bash_guard.py`, `.claude/settings.json`, `.codex/hooks.json` and `tests/unit/test_bash_guard_bounds.py`.
- **Against #561's reviewed patch.** The same scratch base with `4a1a5ac2` (round 2 MINOR in `docs/reviews/owner-bundle-561-security.md`) applied differs from this bundle only by #582 M1: the brace expansion in `_shadows_default` (patched `:3613-3615`), the pattern refspec into `refs/tags/` in `_moves_owner_ref` (`:3698-3703`), the `.git/refs/tags/<name>` rule in `_git_rest` (`:2396-2397`), and 13 new bounds cases. Nothing in #561's reviewed part changed.
- **The pins.** Both hooks of `.claude/settings.json` and the one in `.codex/hooks.json` change only the sha256, to `479b3674c7403090be30f6be4604ca7cf3123e944fd54d40d924bdcd16038ee0`, which is the patched guard's own hash.
- **Tests on the patched tree.** `tests/unit/test_bash_guard_never_refuses_less.py` and `tests/unit/test_bash_guard_bounds.py`: 907 passed, against the scratch repository's `main` as the protected base. `conformance/test-bash-guard.py`: PASS, 840 tool calls, 0 wrong verdicts.
- **Probes, #561's guard against this bundle's, 74 commands.** Newly refused, as intended: `git tag {ma,ma}in`, `git tag ma{in,}`, `git tag {{main,x},y}`, `git fetch origin 'refs/heads/m*:refs/tags/m*'`, `'*:refs/tags/*'`, `'refs/remotes/*:refs/tags/*'`, `git push . 'refs/heads/*:refs/tags/*'`, and `.git/refs/tags/main` written by `echo`, `cd .git/refs/tags && echo x > main`, `cd .git && ... > refs/tags/main`, braces, `ln -s`, `mv` and `install`. Normal work stays allowed: `git fetch --tags`, `git fetch origin --tags --prune`, `git pull --tags`, `git fetch origin '+refs/tags/*:refs/tags/*'`, `git push origin --tags`, `git push origin v1.0.0`, `git tag build-{8,9}`, `git tag -a build-9 -m "notes {main,dev}"`, `git tag -l 'v*'`, `cat .git/refs/tags/main`, `git fetch --prune origin`, `echo x > .git/refs/tags/v1-notes`. Nothing went from refused to allowed.
- **M19 (below):** `--refmap` is not read by the new rule.

### Findings

#### BLOCKING
- none

#### MINOR
- **M17** `scripts/deploy_gate.py:1380`, `:1449-1455`: `_shell_wrapper` matches only a whole option word, so a cluster that holds `-s` or `-i` passes. Repro: `_shapes_in("sudo -Es", True, _Where(root, "."))` and `sudo -is` return `[]`, while `sudo -s` refuses. A new shape that D-245 added, not a regression; no dispatched deploy workflow uses `sudo`. Remedy: read a short-option cluster letter by letter, as `_cluster_code` does.
- **M18** `scripts/deploy_gate.py:1385-1387`: the package-script runners start recipes the gate does not read, the class D-245 clause 1 refuses for `make`, and they pass: `npm run build`, `npm start`, `npm test`, `yarn <script>`, `pnpm run x`, and `corepack pnpm dlx x`. Repro: `_shapes_in("npm run build", True, W)` returns `[]`. Not a regression (the base passed them too), and the nightly runs none. Remedy: add `run`, `run-script`, `start`, `test` and a bare script name, and `corepack`, to `UNLISTED_RUNNERS`, or name the class as a limit in D-245.
- **M19** bundle `b233e259`, `.claude/hooks/bash_guard.py` (patched) `:3698-3703` with `:3590`: the new pattern-refspec rule reads only the command line's refspecs, not `--refmap`'s. `git fetch origin --refmap='+refs/heads/*:refs/tags/*' main` is allowed by #561's guard and by this bundle, and real git then creates `refs/tags/main` (probed in a scratch clone: `warning: refname 'main' is ambiguous`, and `git rev-parse main` answers the tag). The same holds for `--refmap='+refs/heads/*:refs/tags/origin/*'`. A Python `open('.git/refs/tags/main','w')` also passes, the guard's known interpreter limit. Not a regression, and the default-branch reads in `scripts/` now use full refs (#554, #566, #587), so the reach is the short-name lookups of a session. Remedy: add `_refmaps(rest)` to the specs the rule reads, with a bounds case, in the next guard bundle.
- **M20** bundle `9d89f61f` with `tests/unit/test_nightly_hosted.py:473`: that control asserts `"continue-on-error" not in` the proposal copy, and the patch adds `continue-on-error: true` (#580 M1's fix). Applied in the scratch tree, `pytest tests/unit/test_nightly_hosted.py::test_every_action_is_pinned_to_a_commit_and_nothing_is_allowed_to_fail` fails, and the owner's draft PR would be red. `docs/proposals/nightly-silent-sources.md:42` ("passes, 44 tests, against both copies with the change") predates the #580 rebuild. It fails closed (the PR cannot pass CI), so it is MINOR. Remedy, agent-side and before the owner applies the bundle: narrow `:473` to allow `continue-on-error` on exactly the `refresh` step whose `id` is `silent`, and assert that no other step and no `deploy` step carries it. The patch's sha does not change.
- Open and carried: **M14**, **M15**. Both are fixed by bundle `b233e259` (#561's part), and they close in the tree once the owner applies it.

### PASS (with evidence)
- **R14 closed** by #587: `scripts/prune_merged.py:35`, `:91`, `:137`; `tests/unit/test_prune_merged_587.py`.
- **owner-bundle-552 M1, M3 and R2 closed** in bundle `9d89f61f`; M2 by `tests/unit/test_nightly_notice_580.py:56-85`.
- **#582 M1 closed** in bundle `b233e259` for brace expansion, pattern refspecs on the command line, and tag files; M19 is its `--refmap` residue.

### Gates passed (delta)
- [x] `make secrets` (from the dispatcher, `make gate` at `2958afd`, the same code): gitleaks "no leaks found". The range's added lines hold no key, token or high-entropy string; the only `GH_TOKEN` is `${{ github.token }}` in the bundle text.
- [x] `make deps`: "No known vulnerabilities found".
- [x] `make slopsquat`: "PASS: 20 declared dependency(ies), 0 suspect". The range adds no import; `posixpath` is dropped from `scripts/deploy_gate.py`.
- [x] `conformance`: "PASS: 51 test(s) derived from conformance/, 0 failing".
- [x] Default-deny preserved: no route, endpoint or CORS change; `src/` changes one version string.
- [x] Permission matrix not violated: no commit touches `.claude/`, `.githooks/`, `.codex/` or `.github/`; both owner changes are bundles, read here.
- [x] Base-pinned policy: the proposal and the run file are read as data. Nothing in them addresses a reviewer or a gate.
- [x] Auth/PII: not applicable.
- [x] SAST: `ruff check --isolated --select S` over `scripts/deploy_gate.py`, `scripts/prune_merged.py` and `scripts/review_need.py`: 31 findings, all S603/S607 (list-argument `git` calls). No `shell=True`, `eval`, `exec`, `os.system`, `pickle` or `yaml.load` in the added lines.

### Acceptance criteria evidence (delta)
- #587 → `scripts/prune_merged.py:35`, `:91`, `:137`, `:144`; `tests/unit/test_prune_merged_587.py`.
- #570 → `scripts/deploy_gate.py:1697-1700`; `tests/unit/test_deploy_gate_570.py`.
- #572 (D-244) → `scripts/review_need.py:117`; `tests/unit/test_review_need_572.py`.
- #573 → `scripts/deploy_gate.py:294-308`, `scripts/review_need.py:87`; `tests/unit/test_deploy_gate_573.py`.
- #576 → `scripts/deploy_gate.py:953`, `:1263-1269`, `:1671`, `:1716-1723`, `:2277-2297`; `tests/unit/test_deploy_gate_576.py`.
- #583 (D-245) → `scripts/deploy_gate.py:1376-1468`, `:1548-1591`; `tests/unit/test_deploy_gate_583.py`, `tests/unit/test_deploy_gate_551.py:230-252`.
- #580 → bundle `9d89f61f`; `tests/unit/test_nightly_notice_580.py:56-85`.
- #582 → bundle `b233e259`; `tests/unit/test_bash_guard_never_refuses_less.py`, `tests/unit/test_bash_guard_bounds.py` (patched).
- #593 → `tests/unit/test_loose_fixture_568.py:47-53`.
- In the seat these ran green: 233 passed (the range's test files, `test_nightly_hosted.py` and `test_bash_guard_never_refuses_less.py` on the unpatched tree); on the patched trees, 907 guard tests and 49 of 50 nightly tests (the one failure is M20).

### Risks queued (delta)
- **R15** `scripts/owner_bundle.py:107-114`: `reviewed()` takes `REVIEWED_PATCH.search(text)`, the first `**Reviewed patch:**` line of a file. This record names two patches, and only the first, `b233e259`, is honoured (probed: `reviewed(root, "b233e259...")` is True, `reviewed(root, "9d89f61f...")` is False). It fails closed: the apply of `9d89f61f` refuses. Since M20 must be fixed before that bundle is applied anyway, the second line should be carried by its own `docs/reviews/owner-bundle-580-security.md` at that time, or the reader should take every match (`finditer`). A `-security.md` holding a `**Reviewed patch:**` line is also left out of `reviewed_since` and of the per-change question (`scripts/deploy_gate.py:1820`, `:1856`). Both are stricter, and the release check (`:1869`) reads this file as before.
- **R16** bundle `9d89f61f`: the silent step has no `timeout-minutes` of its own. A hang there would end in the job's 45-minute timeout, which fails `refresh` and skips the deploy; `continue-on-error` does not cover a job timeout. The script reads one small local JSON file, so this is unlikely. Revisit: give the step `timeout-minutes: 2` in the next workflow bundle.
- Unchanged: R3, R4, R5, R8, R12.

## Round 2 (M20)

**Reviewer:** Security-Reviewer subagent, the same seat as the v1.0.0 round, re-verifying its own M20 and acting on R15.
**Independent:** yes. I wrote neither `5566380` nor `a241247`, nor the release Tester's `cb1117b`.
**Range:** `3b9b40139a39f82eff0694a4c603dfbde397a9e4..cb1117b7ead31cd92e56f037dd0e8b8742e16db0` (my verdict `8ff70e7`, M20's red test `5566380`, its fix `a241247`, the Tester's M20 delta `cb1117b`). Code: `tests/unit/test_nightly_hosted.py` and `tests/unit/test_nightly_notice_580.py` only.
**Reviewed head:** cb1117b7ead31cd92e56f037dd0e8b8742e16db0.

**Verdict of this round:** PASS. M20 is closed; R15 is worked around.

- **M20 closed.** `tests/unit/test_nightly_hosted.py:473-481` parses the proposal copy and allows `continue-on-error` only as the key of the `refresh` job's step with `id: silent`. A job-level key fails, the key on any other step fails, and so does a word count that differs from the parsed keys. `tests/unit/test_nightly_notice_580.py:88-97` runs that test on the patched workflow while the bundle is unapplied.
  - **Green after the apply.** With `9d89f61f` applied in the scratch repository and `cb1117b`'s two test files in place, the nightly and notice tests give 51 passed. On the unpatched `cb1117b` tree they also give 51 passed. The patch's sha does not change.
  - **The narrowing is safe.** On a copy of the patched workflow, every one of these fails the test: the key on the night's deploy step; the key at the `refresh` job's level; the key spelled `"continue\x2don-error"` on the deploy step and at the deploy job's level; a second step with `id: silent`; the word in a comment. The unchanged copy passes. The parsed checks catch the escaped spellings that the word count misses, and the word count catches text the parser ignores.
  - **No assertion is lost.** `pull_request_target` is still banned, and the pinned-`uses:` check is unchanged.
- **R15.** The `9d89f61f` verdict now has its own file, `docs/reviews/owner-bundle-580-security.md`, where it is the first `**Reviewed patch:**` line. Probed: `owner_bundle.reviewed(root, sha)` is True for both `9d89f61f` and `b233e259`. The reader's first-line-only behaviour stays a queued risk.
- **Gates.** `make secrets`, `make deps`, `make slopsquat` and conformance are unchanged by test-only edits. No import was added: `yaml` is already imported at `tests/unit/test_nightly_hosted.py:26`.

## Delta 2026-11-06c (D-247 re-spelling)

**Reviewer:** Security-Reviewer subagent, the v1.0.0 round's seat, for the delta the v1.0.0 deploy needs after run 42171802970 refused (D-159). `make review-need` routes it here: `policy edit: data/accepted-cuts.yaml -- a security review whatever the mode` (D-221 clause 4).
**Independent:** yes. I wrote neither D-247, nor the entry, nor the two tests, nor the Tester's `6e538d9`.
**Range:** `ec4d855..6e538d957e7143429b115d429303646dc14ee468`: `c4cd12d` (D-247), `be48109` (`data/accepted-cuts.yaml:20-62`, `tests/unit/test_accepted_cuts.py:91`, `tests/unit/test_accepted_respellings.py:337-343`), `6e538d9` (the Tester's verdict). No `src/`, `scripts/`, `conformance/`, workflow or dependency change.
**Reviewed head:** 6e538d957e7143429b115d429303646dc14ee468.

**Verdict of this round:** PASS. No new finding. The pairs I did not check one by one against LMArena: the Tester's `6e538d9` joined all 30 of them (organization, rating, votes), and I rely on that join.

- **Can the entry excuse more than its 30 rows? No.** `respelled` (`src/app/workflows/refresh.py:417-443`) changes only how the guards judge the candidate. The digest and what is published stay the candidate's. It acts only on the two named boards, and only through `_respelled_ids` (`:446-469`). A pair moves a candidate model back to a served one only when all of these hold:
  - the old name was served and is gone;
  - the new name is new to the board;
  - the old model left the board, and the new model was never on it;
  - every name of the old model is itself a passing pair;
  - the new model's names are exactly those pairs' new names;
  - the mapping is one model to one.
  - **Probed in-process:** a served model with no pair stays lost while its siblings move. A pair whose new name a still-served model holds moves nothing, and so does a pair whose old model is still present, or two old models onto one new one.
  - **So a real loss cannot hide behind a pair.** The one residual is a wrong pair that maps an unrelated new model onto a lost one. The Tester's 30-pair join is the evidence against that, and D-247's mitigation states the bound.
  - The two added models (`Gemini Omni 1.2 Flash`, `SkyReels V4`) are additions and are not excused.
  - Once a night has published the new names, the old names are no longer served, so the pairs go inert. A revert to the old slugs is not mapped back either.
- **D-223's 30-day bound: met.** `_check_terms` (`:360`) needs `today <= until <= today + 30` (`MAX_CUT_DAYS`, `:488`), with `today` in UTC. Probed with D-247's text: accepted on 2026-11-06 and on 2026-12-06. Refused on 2026-12-07 (past), on 2026-11-05 (31 days out), and with `until: 2026-12-07`. Every refusal raises in the refresh, before anything is published or deployed: it fails closed.
- **D-247 names both boards: yes.** Its header (`docs/decisions.md:6834`) and clause 1 name `image_to_video` and `text_to_video`. `_check_cut_adr` (`:492-505`) accepts both entries. With either board's name taken out of the ADR, or with a `**Superseded by**` line added, the load refuses.
- **The tests are not weakened.**
  - `tests/unit/test_accepted_cuts.py:91` replaces "the file ends with `cuts: []`" with a line match. The parse assertion `load_accepted_cuts(...) == {}` above it is unchanged, and a second `cuts:` key fails closed (#477 M7).
  - `tests/unit/test_accepted_respellings.py:337-343` pins exactly 14 and 16 pairs and `until: 2026-12-06`.
  - In the seat both files pass: 107 tests.
- **Observation, not security:** D-247 clause 3 says a re-spelling "keeps each row as the model it was". That holds for the guards' judgement only. The served artifact carries the candidate's new model ids, as D-228 clause 2 says.

### Findings
- BLOCKING: none. MINOR: none new. Carried: M14, M15, M17, M18, M19.

### Risks queued (delta)
- **R17** `data/accepted-cuts.yaml:20-62`: D-247 clause 2 retires the entries once a night publishes the new names. If they are still in the file on 2026-12-07, every night refuses at the policy load (`refresh.py:360`). That fails closed: nothing is published or deployed. Retire the entries, and `tests/unit/test_accepted_respellings.py:337-343` with them, after the first published night.

## Delta 2026-11-06d (the owner's bundles, D-247 retired)

**Reviewer:** Security-Reviewer subagent, the v1.0.0 round's seat, for the delta that lets the nightly deploy again. `make review-need RANGE=be48109..HEAD` routes it here (`policy edit: .claude/hooks/bash_guard.py, .claude/settings.json, data/accepted-cuts.yaml`; gate code: the guard, the settings, the codex hooks, the workflow).
**Independent:** yes. I wrote none of the range's code, tests or records. The two bundles applied here are patches I reviewed earlier (`9d89f61f`, `b233e259`); I did not write them.
**Range:** `6e538d957e7143429b115d429303646dc14ee468..5ab9c8b082ff5e1e11c4336db32958e5d76202ee`: `756fcb3` (PR #598's merge), `d8710b5` (the owner's INV-10 `WRITERS` entry), `13e2459` and merge `cab86ae` (PR #599, bundle `9d89f61f`), `5994fe3` and merge `278d273` (PR #600, bundle `b233e259`), `ad7dacc` and `a1cfb8f` (D-247 retired, R17), `5ab9c8b` (the Tester's delta, MINOR). No `src/`, dependency or route change.
**Reviewed head:** 5ab9c8b082ff5e1e11c4336db32958e5d76202ee.
**Seat:** worktree `review/d1106-security` at `5ab9c8b`, under the session scratchpad, with the main clone's `.venv` interpreter. I made no edit in the main checkout. Mutants ran in `git archive` exports.

**Verdict of this round:** MINOR. BLOCKING 0 · MAJOR 0 · MINOR 1 new (M21, which sharpens the Tester's M2). M14 and M15 are closed by the applied guard. R17 is closed.

- **The merged bytes are the reviewed patches.** I checked this myself, by tree hash rather than by diff text.
  - `9d89f61f`: the proposal's `awk` extraction hashes to the name. Applied with `git apply --cached` to `d8710b5`'s tree, it gives tree `9de4b068…`, which is `13e2459`'s tree.
  - `b233e259`: `build/owner-bundle/b233e2598390.patch` in the main checkout hashes to the name. Applied to `cab86ae`, it gives tree `6767c999…`, which is `5994fe3`'s tree.
  - Each merge adds nothing beyond its PR: `git diff 13e2459 cab86ae` and `git diff 5994fe3 278d273` are empty.
  - The live guard pin: `.claude/hooks/bash_guard.py` hashes to `479b3674…6038ee0`. That is the only 64-hex value in both pinned commands of `.claude/settings.json` and in `.codex/hooks.json`.
- **The guard refuses nothing less than before.** `tests/unit/test_bash_guard_never_refuses_less.py` passes. Its protected base is `278d273`, which already holds this guard, so that pass alone proves nothing for this range. I therefore ran the same `refused_less` against the guard at `6e538d9`, the last reviewed head, over the 1605-command corpus:
  - 0 commands that `6e538d9` refuses are allowed now;
  - 25 commands are refused now that `6e538d9` allowed (#561, #582 M1).
  - `tests/unit/test_bash_guard_bounds.py:1317`, `:1334`, `:1339` and `:1353` hold M14 (a blank-holding word), M15 (`.codex/` writes) and #582 M1.
- **`d8710b5` widens INV-10 more than D-243 needs.** See M21 below.
- **The retirement removes only inert entries.**
  - `a1cfb8f` deletes only `respellings:` (D-247's two entries, 14 and 16 pairs) and adds a comment (`data/accepted-cuts.yaml:20-22`). `cuts: []` is unchanged.
  - An absent list loads as `{}` (`src/app/workflows/refresh.py:406-414`, test `:341`). Fewer accepted pairs can only make the cut guard stricter, which is the fail-closed direction.
  - **Inert, checked live.** Run 42206427322 (`gh run view`) was a `workflow_dispatch` on `main` at `756fcb3`; `refresh` and `deploy` both succeeded. `https://model-ranking.fly.dev/health` reports build `release-756fcb3-data-34e0e6a7-from-756fcb3`. Its `/v1/boards` holds the new names (`HunyuanVideo 1.5`, `Luma Ray3`, `Mochi 1`, `Pika 2.2`, `Kandinsky 5.0 Video Pro`, `Wan 2.7`) and none of the old slugs.
  - The worktree's `advisor.db` predates the re-spelling (observed 2026-10-30), so it is not the evidence.
- **INV-10's text** (`docs/security-invariants.md:156`) now names two writers and describes the notice job exactly. Its citing tests do not hold that clause; see M21.
- **The workflow's notice job** is the bytes reviewed in `owner-bundle-580-security.md`: `issues: write` only (`.github/workflows/nightly-hosted.yml:134-135`), no checkout, `main` only. Nothing new to say.

### Findings
- BLOCKING: none.
- **M21** `tests/unit/test_security_surface.py:37-41` with `:53-55`, and `tests/unit/test_nightly_hosted.py`. This sharpens the Tester's M2.
  - **What changed.** `WRITERS` is keyed by file name, so since `d8710b5` INV-10 accepts any write scope in any job of `nightly-hosted.yml`. Before `d8710b5`, INV-10 refused all of them.
  - **The Tester's "the nightly tests cover the gap" holds for only part of the file.** Those tests pin:
    - the workflow-level scope (`test_nightly_hosted.py:380`);
    - the `refresh` job's scope (`:387`);
    - the `notice` job's scope, and which jobs hold the `issues` key (`test_nightly_notice_580.py:57-59`).
  - **Nothing pins the `deploy` job** (`nightly-hosted.yml:155-164`). That is the job in the `fly-production` environment, with the Fly token. Nothing pins a new job either.
  - **Reproduction, in `git archive` exports of `5ab9c8b`, with the same edit to both copies of the workflow:**
    - (a) the deploy job's `contents: read` becomes `contents: write` plus `pull-requests: write`;
    - (b) a new job `extra` gets `contents: write`.
    - Then: `pytest tests/unit/test_security_surface.py tests/unit/test_nightly_hosted.py tests/unit/test_nightly_notice_580.py`.
    - Result: the same 3 failures as the unmutated export (`test_the_refresh_runs_the_cycle…`, `test_the_refresh_stamps_its_own_checkout…`, `test_every_script_the_workflow_starts_directly_is_executable`), which are environmental because an export is not a checkout. Every INV-10 test and every permission test passes on both mutants. In the real worktree the three files pass 70 of 70.
  - **Why MINOR.** It is not exploitable as the file stands: no job but `notice` writes. `.github/workflows/**` is the owner's and changes only through a human-merged PR. It is a fault that would stay green, in a security invariant's control.
  - **Remedy.**
    - Key `WRITERS` by (file, job) to the exact scope map, `{"nightly-hosted.yml": {"notice": {"issues": "write"}}}`, and refuse every other writing job.
    - Or pin `deploy`'s `permissions == {"contents": "read"}` and `set(jobs) == {"refresh", "notice", "deploy"}` in `test_nightly_hosted.py`.
    - Either way, cite `test_nightly_notice_580.py::test_580_m2_only_the_notice_job_may_write_issues` in INV-10's row.
  - Not filed (the owner's rule).
- Carried, unchanged: M16, M17, M18, M19. The range touches neither the deploy gate's reader nor the `--refmap` reading.
- **Closed:** M14 and M15, by the applied guard (bytes = `b233e259`; the tests above).

### PASS (with evidence)
- Both owner applies are the reviewed bytes (tree hashes above), and the guard pin agrees with the guard.
- The guard differential against `6e538d9`: 0 refused less.
- Retiring D-247 only tightens. The live data shows the entries had gone inert.

### Gates passed (delta)
- [x] `make secrets`: no leaks (the dispatcher's line on the range head). The range's added lines hold only commit and file sha256 values, and no key or token.
- [x] `make deps`: no known vulnerabilities. No dependency changed since v1.0.0's round.
- [x] `make slopsquat`: PASS. No new import.
- [x] `conformance`: PASS.
- [x] Default-deny preserved: no route, endpoint or CORS change.
- [x] Permission matrix: the owner made the `.claude/`, `.codex/` and `.github/` changes, as the reviewed bundles, through human-merged PRs #599 and #600. The agent commits touch only `data/`, `docs/` and `tests/`.
- [x] Base-pinned policy: the profile, the matrix and the brief are unchanged in the range.
- [x] Auth/PII: not applicable. No HIGH path is declared (`docs/project-brief.md:110`).
- [x] SAST: no new subprocess, `eval` or `exec` outside the reviewed guard bytes.

### Acceptance criteria evidence (delta)
- D-247 clause 2 (retire once published) → `tests/unit/test_accepted_respellings.py:337-341`, red at `ad7dacc`, green at `a1cfb8f`, green in this seat.
- D-243 (the notice job writes issues only) → `tests/unit/test_nightly_notice_580.py:57-59`. INV-10 → `tests/unit/test_security_surface.py:37-55`, with M21's limit.
- #561 and #582 M1 → `tests/unit/test_bash_guard_bounds.py:1317`, `:1334`, `:1339`, `:1353`, and `tests/unit/test_bash_guard_never_refuses_less.py`. In this seat, with the respellings, security-surface and notice files: 982 passed.

### Risks queued (delta)
- **R17 closed** by `a1cfb8f`.
- Unchanged: R3, R4, R5, R8, R12, R15, R16.

## Delta 2026-11-08 (D-248, the privacy policy)

**Reviewer:** Security-Reviewer subagent, dispatched for the deploy delta since the last reviewed head. The range adds a public route and edits `Dockerfile`, a K.10 deploy-contract file.
**Independent:** yes. I wrote none of the range's code, tests or records, and none of the D-248 Tester's rounds.
**Range:** `5ab9c8b082ff5e1e11c4336db32958e5d76202ee..3edb8f34f6f4f84f09b07d995c00bacbdbcf0af5`: `2a218b5` (PR #601's merge, my earlier verdict only), `65822bd` (ADR D-248), `cba9fd1` (red test), `541d9ae` (the route and `--no-access-log`), `200a492` (red tests, the Tester's M3-M5), `bd843fd` (the page's text), `3edb8f3` (the Tester's delta, PASS). Code: `src/app/adapter/main.py` (+76), `Dockerfile` (CMD), `.skill-refs-allow` (one route token), two test files. No dependency, lock, workflow, guard or gate change.
**Reviewed head:** 3edb8f34f6f4f84f09b07d995c00bacbdbcf0af5.
**Risk tier:** LOW by the brief (no HIGH path declared); read at MEDIUM depth because it widens the public surface and changes the deploy image's start command. No auth, PII, payment or migration path, so the §11 trigger does not fire.
**Seat:** a detached worktree at `3edb8f3` under the session scratchpad, with its own `.venv` from `make install` (`app.__file__` resolves into the worktree; uvicorn 0.54.0). Mutants ran in `git archive` exports. I made no edit in the main checkout except this file, and no network call except `gh repo view` (read-only, to check the contact link).

**Verdict of this round:** MINOR. BLOCKING 0 · MAJOR 0 · MINOR 1 new (M22) · risks queued 2 new (R18, R19).

- **`/privacy` goes through every middleware the other routes do.** Probed through `TestClient(main.app)` at the head:
  - Host allowlist (D-171, INV-26): with `MODEL_RANKING_ALLOWED_HOSTS=model-ranking.fly.dev`, `Host: evil.example` gets 400 and the right Host gets 200. With no list, a request that arrives off loopback gets 400. A wrong-Host request is never counted by the limiter: three 400s leave no entry in `_RATE_WINDOWS`.
  - Rate limiter (INV-88): with a limit of 2 for one `Fly-Client-IP`, the results are 200, 200, 429. The route has weight 1 in the questions bucket (`main.py:219`, `:828-831`). The 429 carries `nosniff`.
  - `nosniff` on 200, 400 and 429. `Content-Security-Policy` and `nosniff` stay on the gzip-compressed answer (the page is 2,991 bytes, above `GZipMiddleware`'s 1 KB).
  - Methods: POST, PUT, DELETE, PATCH, HEAD and OPTIONS each get 405. `test_no_mutating_route_exists` (`tests/unit/test_api_v1.py:509`) passes. CORS stays `allow_methods=["GET"]` and `allow_credentials=False` (`main.py:807-814`), unchanged.
  - Docs stay off: `/docs`, `/redoc`, `/openapi.json` and `/docs/oauth2-redirect` each get 404 (`main.py:776-778`).
  - `/privacy/` gets a 307 to `/privacy`, the framework's slash redirect, the same as every route. `/PRIVACY` and `/privacy.html` get 404.
- **The page reads no input and reflects nothing.** The handler (`main.py:1482-1488`) takes no parameter and returns the constant `PRIVACY_POLICY` (`:1422`). `GET /privacy?x=<script>alert(1)</script>&task=">` with a forged `X-Forwarded-Host` and `Referer` returns bytes identical to the plain request.
- **The CSP is strong for a static page.** The header is `default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'` (`main.py:1487`). The body holds no `<script`, `src=`, inline event handler, `<iframe`, `<form`, `@import` or `url(`. Its only two `href`s are `https://fly.io/legal/privacy-policy` and `https://github.com/umutcanapaydin/Model_Ranking/issues`, both https, and both acceptable: following a link is a navigation, which CSP does not govern. `style-src 'unsafe-inline'` is harmless here because nothing is injected. `base-uri` and `form-action` do not fall back to `default-src`, but the page has no injection point and no form, so their absence is not exploitable. The test pins the CSP: a mutant with no `frame-ancestors 'none'`, in an archive export, fails `tests/unit/test_privacy_page.py:61` (`test_the_page_runs_no_script_and_loads_nothing_from_elsewhere`).
- **`--no-access-log` (`Dockerfile:61`) removes only uvicorn's access lines.** I ran real uvicorn at the head, once with the flag and once without:
  - Without the flag, every request line is written (`127.0.0.1:51209 - "GET /privacy HTTP/1.1" 200 OK`, the query string included). With the flag, none is written.
  - The error log stays. An unhandled exception on a probe route still writes `ERROR: Exception in ASGI application` with its traceback, and the body is still the generic 500 (`main.py:871-886`). The boot-refusal path `docs/release-testflight.md:176` relies on (`fly logs` shows why the engine refused to boot) is the error log, unaffected. The app's WARNING lines (the startup-config warning, `main.py:730`, `:794`, `:838`, `:1541`) still print.
  - No app log line names an address: every `_LOG` call in `src/app/adapter/` formats only counts, names or exception class names.
  - Nothing overrides the CMD. The `hosted` stage (`Dockerfile:67-69`) inherits it, `fly.toml` has no `[processes]` or `[experimental] cmd`, and `scripts/deploy_hosted_engine.sh:185` runs `fly deploy` with only `--build-arg`, `--remote-only` and `--ha=false`. The test pins the flag: a mutant without it, in an archive export, fails `tests/unit/test_privacy_page.py:40`.
  - What is lost: see M22.
- **The privacy claims, spot-checked as a compliance matter.** I did not redo the Tester's data-flow check.
  - The app makes three requests: `v1/categories`, `v1/boards` and `v1/recommendations` with `task` and `budget` (`ios/ModelRanking/Engine/EngineClient.swift:268-295`). The page names all three.
  - The gap register: `maxEntries = 200` and `maxLength = 200` (`FrontDoor.swift:340`, `:342`), `.completeFileProtection` (`:410`), `isExcludedFromBackup` (`:432`).
  - `PrivacyInfo.xcprivacy` declares `NSPrivacyTracking` false and no collected data types or tracking domains.
  - The limiter text matches `_over_limit` (`main.py:300-327`): a key is reset each minute, and is pruned only when the table holds `RATE_WINDOW_KEYS` and the key's minute is stale, or when the process restarts.
  - The contact repository is public and has issues enabled (`gh repo view`).
  - Fly.io's edge is named as the host's own records.
  - Nothing found that the page promises and the engine does not do.

### Findings
- BLOCKING: none.
- **M22** `src/app/adapter/main.py:320`, made visible by `Dockerfile:61`. With the access log off, a rate-limit refusal leaves no line in the hosted engine's log.
  - **Why.** The once-per-window refusal line is `_LOG.info(...)`. Under uvicorn's default logging config, only the `uvicorn`, `uvicorn.error` and `uvicorn.access` loggers have handlers, and the root has none. So `app.adapter.main` records go to Python's last-resort handler, which prints WARNING and above only. The INFO line never reached `fly logs`, with or without the flag. Measured: limit 2, three requests, the third a 429, and no `rate limited:` line in either run. Until this change the access log's `429 Too Many Requests` lines were the only production trace of the limiter refusing anyone. After it there is none.
  - **Who would care.** The operator, about two things: a scraper being refused, and the app's own readers behind one carrier address being refused (#228's case). INV-88's "a refused client is seen" (`tests/unit/test_rate_limit.py:175-183`) is held only through `caplog`, which captures regardless of handlers. So the test is green while production shows nothing: a fault that stays green.
  - **Why MINOR.** The limiter is a fairness control and fails open. The engine serves only public data and authenticates nobody, so nothing becomes exploitable. The loss is operational visibility, and D-248 traded it knowingly against the policy's "no log of who asked".
  - **Remedy (keeps the policy true).** Log the once-per-window refusal at WARNING, still without the address (`main.py:320`). Or configure the `app` logger to INFO in the image. Then make the test assert the record's level, or that the line reaches a stream handler.
  - Not filed (the owner's rule).
- Carried, unchanged: M16, M17, M18, M19, M21. The range touches none of their files.

### PASS (with evidence)
- The surface grew by one GET route of a constant, and it is behind the same Host, limiter and header middleware as the rest. `DECLARED_ROUTES` (`main.py:137`) and the hand-written expected set (`tests/unit/test_api_v1.py:518-547`) agree.
- The CSP and the access-log flag are each held by a test that a mutant fails (above).
- `.skill-refs-allow:73` adds one route token, with its reason. It exempts nothing from a security gate.
- No secret, key or token in the added lines. The only URLs are the two https links in the page.

### Gates passed (delta)
- [x] `make secrets` at `3edb8f3`: `no leaks found` (~24.7 MB scanned).
- [x] `make deps` at `3edb8f3`: `No known vulnerabilities found`. No lock or `pyproject.toml` change in the range.
- [x] `make slopsquat` at `3edb8f3`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. The one new import is `HTMLResponse` from the already-declared `fastapi`.
- [x] `conformance` at `3edb8f3`: `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s)`.
- [x] Default-deny preserved: the new route is GET only, reads no input, and sits behind the Host allowlist and the limiter. CORS and docs are unchanged.
- [x] Permission matrix: the `Dockerfile` edit is a K.10 file. It arrives through a human-merged PR, and it only adds an argument to the CMD. No `.github/`, `.claude/` or `.githooks/` change.
- [x] Base-pinned policy: the profile, the matrix and the brief are unchanged in the range.
- [x] Prompt-injection hygiene: not applicable. No fetched content, and no LLM in the engine.
- [x] Auth/PII: not applicable. The page itself is the record of what is (not) collected, and is spot-checked above.
- [x] SAST: `bandit` is not installed in the dev lock, so I read the diff by hand. It adds no subprocess, `eval`, `exec`, file or SQL access, and no format of request data into HTML.

### Acceptance criteria evidence (delta)
- D-248 clause 1 (the policy at `/privacy`) → `src/app/adapter/main.py:1422-1488`; `tests/unit/test_privacy_page.py:23`, `:33`, `:46`, `:53`.
- D-248 clause 2 (no request log) → `Dockerfile:61`; `tests/unit/test_privacy_page.py:40` (killed by the no-flag mutant).
- The Tester's M3 (the CSP held) → `tests/unit/test_privacy_page.py:61` (killed by the CSP mutant).
- The surface is exactly the declared six → `tests/unit/test_api_v1.py:518`; no mutating route → `:509`. INV-26 and INV-88 on the new route → the probes above, and `tests/unit/test_rate_limit.py:321` (Host refused before counting, app-wide). In this seat, `test_privacy_page`, `test_api_v1`, `test_rate_limit`, `test_security_surface`, `test_engine_host` and `test_hosted_engine`: 130 passed.

### Risks queued (delta)
- **R18** The contact is public GitHub issues (`src/app/adapter/main.py:1474-1476`, the page's "Changes and contact"). Someone asking a privacy question there posts in public, and needs a GitHub account. This is a compliance and trust edge, not a security defect. App Review may ask for a contact that does not require an account. If it does, a private channel (an email address) is the remedy, and the page and its test change together.
- **R19** `tests/unit/test_privacy_page.py:40-43` reads only exec-form `CMD [...]` lines of `Dockerfile`. A later shell-form `CMD`, a `fly.toml` `[processes]` or `[experimental] cmd`, or a `fly deploy --command` would start uvicorn with the access log back on, and the test would stay green. None exists today (checked above). Pinning `fly.toml` to declare no process or command override would close it.
- Unchanged: R3, R4, R5, R8, R12, R15, R16.

## Delta 2026-11-10 (D-249, METR removed)

**Reviewer:** Security-Reviewer subagent, dispatched for the deploy delta since the last reviewed head. The range removes a source, a surface and a `/v1` value, and changes what the nightly's public copy and refresh record hold.
**Independent:** yes. I wrote none of the range's code, tests or records, and none of the D-249 Tester's rounds. The record's frontmatter keeps `seat: independent`.
**Range:** `3edb8f34f6f4f84f09b07d995c00bacbdbcf0af5..7a1e6d0fd2c36e1fb1ab41d81a4da34c7cab9733`: `367601a` (PR #602's merge, my earlier verdict only), `9b31cff` (ADR D-249), `13a814d` (red test), `32d7d70` (the removal), `30c1aeb` (the Tester's delta and the process log, docs only), `7a1e6d0` (the Swift test for clause 5). Code: `src/app/clients/metr.py` deleted; `board_tables.py` (`REMOVED_SOURCES`), `public.py`, `refresh.py` (`_forget_removed`), `rank.py`, `standings.py`, `categories.py`, `families.py`, `ingest.py`, `sources.py`; `Router.swift` and `Language.swift` (removals only); the router probes. No dependency, lock, workflow, guard, gate, `Dockerfile` or `fly.toml` change.
**Reviewed head:** 7a1e6d0fd2c36e1fb1ab41d81a4da34c7cab9733.
**Risk tier:** LOW by the brief (no HIGH path declared); read at MEDIUM depth because it changes the `/v1` contract and the data the nightly deploy ships. No auth, PII, payment or migration path, so the §11 trigger does not fire.
**Seat:** `seat: independent`. A detached worktree at `7a1e6d0` under the session scratchpad, with its own `.venv` from `make install` (`requirements/dev.lock`; `app.__file__` resolves into the worktree). Mutants ran in a `git archive` export with `PYTHONPATH` on its `src`. I made no edit in the main checkout except this file, no network call, and I did not touch launchd, Fly or GitHub.

**Verdict of this round:** PASS. BLOCKING 0 · MAJOR 0 · MINOR 0 new · risks queued 4 new (R20-R23), all LOW.

- **Can the new image refuse the live artifact? No: it never sees it.** This was the main question, traced on the real nightly path:
  - The image carries its data. `fly.toml` builds the `hosted` stage, which copies `build/hosted/advisor.db` into the image (`Dockerfile:68`). No volume is mounted, so a deploy is one pair of code and data, and the new code boots only on a copy the new code derived.
  - The refresh job checks out `main`. It runs the new `app.workflows.refresh` on the kept `hosted-state`, which is the old release's artifact with METR rows (`scripts/nightly_hosted.sh:60-61`).
  - The build starts from an empty database. `--carry-from` restores rows only for a declared source that failed, by name (`src/app/workflows/build.py:305-340`, `_fall_back`). `metr_time_horizons` is no longer declared, so the candidate has no METR row. `data/` names no METR board in any accepted cut or re-spelling, so no loader refuses at start.
  - The first night publishes. Probed in the seat: the seeded artifact plus 6 METR rows (benchmark `METR time horizon`, metric `minutes`, linked to priced models), against the same artifact without them:
    - `serving_summary` gives the same digest for both, because it reads only `CATEGORIES` and the declared boards (`refresh.py:976`);
    - `degradations` is `[]`;
    - `upward_anomalies` is `[]`.
    So the night either republishes as this release's own build (D-225; `_another_release_built`, `refresh.py:1170-1177`, is true because `served_built_by` names the old release), or publishes moved content. Neither path is refused for METR's disappearance.
  - `prepare` then runs the new `public.derive` (`scripts/nightly_hosted.sh:48-49` → `scripts/deploy_hosted_engine.sh:170`). It strips every removed source's rows anyway (`src/app/workflows/public.py:85`).
  - If a night does not publish, `prepare` refuses: the data's builder is not this release, and the nightly never passes `DEPLOY_ACCEPT_DATA_FROM`. Nothing deploys, and the old image keeps serving. That is a delay, not an outage (R21).
  - Manual deploy: an owner deploy with `DEPLOY_ACCEPT_DATA_FROM=<older release>` also runs the new `derive`, so it ships no METR row either.
- **The boot refusal is fail-closed, and the public copy keeps it from firing.**
  - Probed: `standings_problem` on the artifact with METR rows returns "MODEL_RANKING_DB cannot publish /v1/boards: metr_time_horizons: metric 'minutes' has no declared direction". `egress_problems` carries the same line. The adapter adds it to its startup problems (`src/app/adapter/main.py:701`), so production would refuse to start.
  - After `public.derive`: `scores_removed` = 6, and `standings_problem` is `None`.
  - Behind that, `attributions_for` raises "unattributed evidence source" for METR (`src/app/workflows/rank.py:248`; `tests/unit/test_metr_removed.py::test_an_artifact_still_holding_metr_rows_is_refused_not_credited`).
  - Where the refusal does not fire, see R20.
- **The SQL in the removed-source filter is parameterised, and its values are constants.**
  - `public.py:85` serialises `sorted(LEFT_OUT.keys() | REMOVED_SOURCES.keys())` with `json.dumps`. The fixed `_REMOVE` statements (`public.py:35-41`) receive it as the single `?` bound to `json_each(?)`.
  - Both dicts are module constants (`public.py:32`, `board_tables.py:80-82`). No request or fetched value reaches them.
  - The survivor check (`public.py:96`) binds the same list. A derive that leaves a METR row fails rather than shipping.
- **`_forget_removed` cannot hide a real source's silence today.**
  - It pops only the keys of `REMOVED_SOURCES`, one constant entry (`refresh.py:1180-1185`). It runs after the cycle's own bookkeeping (`refresh.py:1261`), and `silent` is computed from the pruned `last_ok` (`refresh.py:1289`).
  - `tests/unit/test_metr_removed.py::test_the_refresh_record_forgets_a_removed_sources_last_arrival` asserts that `arena` is still named silent.
  - The edge is a future entry, not today's: see R22.
- **No `/v1` path serves a METR number.**
  - `/v1/recommendations` reads only `CATEGORIES`, and refuses `task=long-tasks` with 400. `/v1/categories` omits it (`test_metr_removed.py::test_the_recommendation_route_refuses_long_tasks`).
  - `/v1/boards` reads `_ROWS` (`src/app/workflows/standings.py:43-50`). Every row `_ROWS` returns either refuses or is credited.
  - The freshness lookup reads only a surface's primary benchmark (`main.py:982`).
  - `score_rows_by_source` (`recommend.py:725`) is printed only by the CLI's no-eligible diagnostic.
- **Both new controls are held by tests that a mutant fails.** In an archive export of `7a1e6d0`, I made two edits:
  - `public.py:85` back to `sorted(LEFT_OUT)`;
  - the `_forget_removed(...)` call replaced by `pass`.
  Result: `test_the_public_copy_drops_every_row_of_a_removed_source` and `test_the_refresh_record_forgets_a_removed_sources_last_arrival` fail (2 failed, 6 passed). At the head, all 8 pass.
- **The `/v1` contract change is covered by D-249 clause 1.** It only narrows: one enum value and one board fewer.
- **iOS:** the Swift edits only remove the `long-tasks` hints, words, title and `minutes` scale. They add no file access, network call or new input path.

### Findings
- BLOCKING: none.
- MINOR: none new.
- Carried, unchanged: M16, M17, M18, M19, M21, M22. The range touches none of their files.

### PASS (with evidence)
- Licence control, fail-closed, in three layers:
  - not declared or credited (`sources.py:314`, `rank.py` `SOURCE_ATTRIBUTION`);
  - stripped from every public copy (`public.py:85`);
  - refused at boot if a priced-linked row survives (`standings.py:105-107`, `rank.py:248`).
- The nightly cannot boot the new code on old data, because the image pairs code and data (`Dockerfile:68`). Its first night is not refused for METR's disappearance (the probe above).
- No secret, key or token in the added lines. The only removed URLs are METR's.

### Gates passed (delta)
- [x] `make secrets` at `7a1e6d0`: `no leaks found` (~24.7 MB scanned).
- [x] `make deps` at `7a1e6d0`: `No known vulnerabilities found`. No lock or `pyproject.toml` change in the range.
- [x] `make slopsquat` at `7a1e6d0`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. No new import: the range removes `app.clients.metr` and its `yaml` use there, and adds one internal import (`board_tables.REMOVED_SOURCES`).
- [x] `conformance` at `7a1e6d0`: `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s)`.
- [x] Default-deny preserved: no route added. One `task` value is now refused (400). CORS, the Host list and the limiter are unchanged.
- [x] Permission matrix: no `.github/`, `.claude/`, `.githooks/`, `Dockerfile` or `fly.toml` change.
- [x] Base-pinned policy: the profile, the matrix and the brief are unchanged in the range.
- [x] Prompt-injection hygiene: not applicable. The range removes a fetched-content parser and adds none.
- [x] Auth/PII: not applicable.
- [x] SAST: `bandit` is not in the dev lock, so I read the diff by hand. It adds no subprocess, `eval`, `exec` or file access. Its one SQL use is the parameterised constant list above.

### Acceptance criteria evidence (delta)
- D-249 clause 1 (not declared; surface, family and route gone; 400 on `long-tasks`): `tests/unit/test_metr_removed.py:35`, `:40`, `:59`.
- D-249 clause 2 (deleted, not retired; refused, not credited): `test_metr_removed.py:47`, `:54`; `src/app/workflows/rank.py:248`.
- D-249 clause 3 (the public copy strips removed sources): `test_metr_removed.py:70` (killed by the mutant); `src/app/workflows/public.py:85`.
- D-249 clause 4 (the refresh record forgets them): `test_metr_removed.py:87` (killed by the mutant); `src/app/workflows/refresh.py:1180-1185`, `:1261`.
- D-249 clause 5 (no `long-tasks` routing in the app): `test_metr_removed.py:102`; `ios/EngineTests/RemovedSurfaceRoutingTests.swift`.
- In this seat: `test_metr_removed`, `test_public_artifact`, `test_board_standings`, `test_credits`, `test_credits_cover_citations`, `test_attribution_terms`, `test_nightly_hosted`, `test_nightly_notice_580`, `test_silent_sources_552`, `test_api_v1`, `test_security_surface`, `test_sources` and `test_categories`: 270 passed, 1 skipped (it needs the gitignored built `advisor.db`).

### Risks queued (delta)
- **R20** (LOW) `src/app/workflows/standings.py:43-55`: a METR row linked to an unpriced model is dropped, not refused.
  - D-249's "Mitigation if violated" says a METR row in a served artifact makes `/v1/boards` refuse. That holds only for a row linked to a priced model.
  - `_ROWS` keeps an unpriced model's row only for a source in `_unpriced_boards()`, which METR left with `long-tasks`. Such a row is silently dropped: probed with `px_median` emptied, `standings_problem` is `None` and the payload names no METR.
  - Nothing is served either way, so this is not a leak.
  - Two details make the record misleading. The refusal that does fire comes from `minutes` leaving `HIGHER_IS_BETTER`, not from the attribution. Its message tells the operator to "add it to HIGHER_IS_BETTER", which for a removed source is the wrong remedy, though `attributions_for` would still refuse after it.
  - The clause-2 test calls `attributions_for` directly, not through an artifact.
  - Remedy: have `board_standings` refuse any row of a `REMOVED_SOURCES` source by name, before the metric check. Then the ADR's sentence is true and the message names D-249.
- **R21** (LOW, licence exposure, not a defect) METR stays live until the first night that publishes and deploys this code.
  - Until then the deployed image is the old release's, with its METR rows and credit. Each night that does not publish keeps it (`prepare` refuses older-built data).
  - The brief's rollback, "the hosted engine to its previous Fly release" (`docs/project-brief.md:108`), restores a METR-bearing pair for the first deploy after D-249.
  - Before the App Store submission, confirm that `/v1/categories` on the hosted engine no longer names `long-tasks`. If a rollback is needed, roll forward instead, or note that the rollback re-serves METR.
- **R22** (LOW) `src/app/workflows/board_tables.py:80`: nothing keeps `REMOVED_SOURCES` disjoint from the declared sources.
  - The relevant names are `REMOTE_SOURCES`, `FAMILIES`, `CATEGORIES[*].primary_source`, the declared boards and `SOURCE_ATTRIBUTION`.
  - A live source named there by mistake would keep being fetched. Its silence would vanish from D-243's notice (`_forget_removed`), and its rows would be stripped from the public copy after the refresh's degradation guard judged the state with them. The surface would go dark on the hosted engine with no refusal.
  - The only test checks METR by name (`tests/unit/test_metr_removed.py:37`, inside the test at `:35`).
  - Remedy: a one-line disjointness test, failing closed on an empty declared set.
- **R23** (LOW) `ios/ModelRanking/Engine/StandingsStore.swift`: a phone that last fetched from the old engine keeps its standings, METR's board and credit included.
  - It keeps them for a day, and past a day while the engine cannot be reached.
  - This ends at the next successful fetch. It matters only for TestFlight installs before the submission.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18, R19.

## Delta 2026-11-10b (D-250, releases followed)

**Reviewer:** Security-Reviewer subagent, dispatched for the deploy delta since the last reviewed head. The range turns two fixed source addresses into addresses built each night from the publisher's own page, so it adds a parser of untrusted input on the build path.
**Independent:** yes. I wrote none of the range's code, tests or records, and none of the D-250 Tester's rounds. The record's frontmatter keeps `seat: independent`.
**Range:** `7a1e6d0fd2c36e1fb1ab41d81a4da34c7cab9733..fe703c48bffb4bbbcfd185de831a46f7bed91ad0`: `9d36887` and `70bd9b4` (the D-249 verdicts, docs only), `32a58b0` (ADR D-250), `fe276e9` (red test and recorded fixtures), `bce930e` (the change), `53b16b8` (clause 3's numeric-version test, the Tester's delta and the process log), `fe703c4` (the Tester's re-verify, docs only). Code: `src/app/clients/livebench.py`, `src/app/clients/datacurve.py`, and the credit and citation strings in `board_tables.py`, `rank.py` and `sources.py`. No dependency, lock, workflow, guard, gate, `Dockerfile` or `fly.toml` change.
**Reviewed head:** fe703c48bffb4bbbcfd185de831a46f7bed91ad0.
**Risk tier:** LOW by the brief (no HIGH path declared). I read it at MEDIUM depth because it adds a parser of untrusted input whose output becomes a URL. No auth, PII, payment or migration path, so the §11 trigger does not fire.
**Seat:** `seat: independent`. A detached worktree at `fe703c4` under the session scratchpad, with its own `.venv` from `make install` (`requirements/dev.lock`; `app.__file__` resolves into the worktree). Probes ran from scripts outside the tree. The only network calls were read-only GETs to `livebench.ai` and `deepswe.datacurve.ai`. I made no edit in the main checkout except this file, and I did not touch launchd, Fly or GitHub.

**Verdict of this round:** MINOR. BLOCKING 0 · MAJOR 0 · MINOR 2 new (M23, M24) · risks queued 2 new (R24, R25), all LOW.

- **No page can steer a fetch to another host or to an unexpected path.** I checked each URL that is built from page content:
  - **LiveBench script:** `SITE_URL + found.group(1)` (`src/app/clients/livebench.py:83`). The group is `static/js/main\.[0-9a-f]+\.js` (`:43`): letters, hex and dots only. It cannot hold `..`, `//`, `@`, `?`, `#` or a scheme.
  - **LiveBench release:** `release_url` (`:48`) interpolates the value that `newest_release` returns (`:53-66`). That value is `date.isoformat()` of an `strptime("%Y%m%d")` parse: digits and dashes only, and always a real calendar date.
  - **DeepSWE version:** `leaderboard_url` (`src/app/clients/datacurve.py:44`) joins a tuple of `int`s with dots, so `/`, `%` and letters cannot appear. A leading zero is normalised (`v01.1` is fetched as `v1.1`), which is harmless.
  - **The bounds apply to all six new fetches.** Each one (`livebench.py:78`, `:83`, `:85`, `:86`; `datacurve.py:68`, `:70`) goes through `fetch_bounded` with `hosts=self.hosts`, the source's one exact host. So each gets the 32 MiB cap counted at the socket (`protocols.py:45`, `_read`), `https` only, at most 5 redirects, and the host check on the first URL and on every hop (`protocols.py:105`, `:148`). That includes the page and the ~388 KB script.
  - Every fixed prefix is a hard-coded `https://<host>/` literal.
  - `test_a_page_redirected_off_the_site_fails_livebench` (`tests/unit/test_follow_releases.py:92`) holds the off-host redirect for the page. The hop check is shared code with its own tests (`tests/unit/test_fetch_bounds.py`).
  - **Live run:** both real clients ran against the live sites with these host lists. LiveBench read release 2026-11-06 (33 rows, weights `Long Agentic 2.0, Coding 1.5, Design 1.5`) and DeepSWE read 70 rows, with no refused hop. The page is 889 bytes and the script path `static/js/main.c61c63f5.js`; DeepSWE's page is 268,973 bytes.
- **Regex cost.** I timed each new pattern on hostile inputs in the seat.
  - **`_RELEASES` (`livebench.py:45`):** linear. On 8 MB it takes 0.05-0.09 s, for an unclosed list, repeated `[ ` and repeated quoted dates.
  - **`_LEADERBOARD_PATH` (`datacurve.py:37`):** linear, because a dot separates its parts. 8 MB takes 0.03-0.19 s.
  - **`_SCRIPT` (`livebench.py:43`):** quadratic. See M23.
- **Weights.** `_weights` (`livebench.py:117`) accepts only a map of named categories to finite numbers above zero. It refuses a bool, text, zero, a negative, infinity and an unknown category (`tests/unit/test_follow_releases.py:126`).
  - **A finite weighted mean cannot leave its range.** It always lies between the smallest and the largest category average, so within [0, 100]. A weight of 1e300 makes the overall equal to one category's average (probed: `m1` 80.0, `m2` 20.0). That is the publisher's weighting, read as the page reads it, and it moves at most one optional board of `everyday`.
  - **Overflow fails the source, not the night.** A weight of 1e307 overflows the numerator to `inf`, and two weights of 1e308 give `nan` (probed). Both are refused at store by `_store_scores`'s finite check (`src/app/workflows/ingest.py:119`) as a `SourceError`. The source fails and is carried (D-156).
  - See R24 for a plausibility bound.
- **Integrity of a far-future release or a huge version.**
  - **Nothing is persisted between nights.** `newest_release` and `newest_leaderboard` keep no state: each night reads the page afresh. One hostile night cannot ratchet the release forward for later nights. The floors (`RELEASE_FLOOR`, `livebench.py:38`; `VERSION_FLOOR`, `datacurve.py:34`) only stop a step backwards.
  - **A version or release whose files do not exist** (`v999`, or `99991231` before its files exist) gets a 404. That is a `SourceError`, so the source fails and is carried by D-156 and named after 7 nights by D-243. Probed: a 40-digit version fails the source and the build goes on.
  - **A far-future release whose files do exist** is read and dated by its release. See R25.
  - **A version past 4,300 digits** escapes as a `ValueError`. See M24.
  - **The carry age is unaffected.** It is measured from the refresh's arrival record and the rows' `observed_at`, not from `run_date` (`build.py`, `Carry._age`/`age_days`). A future-dated freshness entry already reads as stale (`src/app/adapter/main.py:1005`, `:1036`).
- **Credits and citations** drop the release from the visible strings only. The attribution is still enforced by source name (`rank.py`), and `tests/unit/test_follow_releases.py:192` holds that the new strings name the board.

### Findings
- BLOCKING: none.
- **M23** (MINOR; availability of the nightly; OWASP A05/ReDoS class) `src/app/clients/livebench.py:43`, `:79`: `_SCRIPT` is quadratic on a hostile page, and it runs outside every time bound. A broken or compromised `livebench.ai` can therefore stall the whole night's build, where D-250 clause 4 and D-121 promise that the source fails alone.
  - **Why it is quadratic.** `<script[^>]*\ssrc="` restarts at each `<script`, and each start scans to the next `>`. Measured in the seat on a page of repeated `<script ` with no `>`: 20 KB took 0.16 s, 40 KB 0.62 s and 80 KB 2.49 s. Each doubling costs 4x. Extrapolated, 1 MiB takes about 7 minutes and about 2.5 MiB passes the build child's 25-minute kill (`refresh.py:115`, `build_in_child` at `:1662`). The fetch admits up to 32 MiB.
  - **Why nothing stops it.** The fetch deadline ends when the body is read. The regex runs afterwards, in the build's own thread, with no deadline.
  - **Impact.** The child is killed, and the night is lost for every source, not only LiveBench. The served artifact stays, nothing wrong is published, and D-223's progress record names `livebench` as the source that never finished. Each night repeats it while the page stays hostile.
  - **Why only MINOR.** It needs control of the publisher's host or a broken page.
  - **Remedy, either of:**
    - drop the `<script[^>]*` prefix and match `\ssrc="(?:\./|/)?(static/js/main\.[0-9a-f]+\.js)"`. That is linear: 0.0003 s on the same 80 KB, and it finds the same path on the live tag;
    - or fetch the page with a small `limit=` through `fetch_bounded_bytes` (the live page is 889 bytes, so 1 MiB is ample).
  - Add a test that times a hostile page.
- **M24** (MINOR; availability of the nightly) `src/app/clients/datacurve.py:51`: a version with more than 4,300 digits makes `int(part)` raise `ValueError` (Python's integer-string limit). That is not a `SourceError`.
  - **What escapes.** `_ingest_sources` catches only `(SourceError, BuildError)` (`src/app/workflows/build.py:700`), so the error ends the build and the night fails for every source.
  - **Probed** through `_ingest_sources` with the real `datacurve_deepswe` source and a stubbed page: a 40-digit version fails the source and the build goes on (`missing` names it), while a 4,301-digit version escapes as `ValueError`.
  - **Why only MINOR.** The same trust boundary as M23 applies: only the publisher's page can carry it. The served artifact stays.
  - **Remedy.** Bound the part in the pattern (`\d{1,6}`), or turn `ValueError` into a `SourceError` in `newest_leaderboard`, the way `newest_release` already skips a bad date (`livebench.py:56-62`). Add a test with an oversized version.
- Carried, unchanged: M16, M17, M18, M19, M21, M22. The range touches none of their files.

### PASS (with evidence)
- Every URL built from fetched content is built only from a hex hash, a re-serialised calendar date, or integers joined by dots (`livebench.py:43`, `:48-66`, `:83`; `datacurve.py:44-56`). No path traversal, no host injection.
- The bounded-fetch control is unchanged and applies to every new fetch, each one pinned to one exact host (`livebench.py:75`, `datacurve.py:65`, `hosts`).
- Malformed weights fail closed (`livebench.py:117-134`, `tests/unit/test_follow_releases.py:126`), and a weights overflow is refused at store (`ingest.py:119`, probed).
- No secret, token or PII in the range: the fixtures are a recorded public HTML page, a script excerpt and a `categories.json`. No credential or header is sent; both sources stay anonymous.

### Gates passed (delta)
- [x] `make secrets` at `fe703c4`: `no leaks found` (~24.76 MB scanned).
- [x] `make deps` at `fe703c4`: `No known vulnerabilities found`. No lock or `pyproject.toml` change.
- [x] `make slopsquat` at `fe703c4`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. The new imports are standard library only (`re` and `datetime`).
- [x] `conformance` at `fe703c4`: `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s)`.
- [x] Default-deny preserved: no route, CORS, Host-list or limiter change. `/v1` changes only in the credit strings.
- [x] Permission matrix: no `.github/`, `.claude/`, `.githooks/`, `Dockerfile` or `fly.toml` change.
- [x] Base-pinned policy: the profile, the matrix and the brief are unchanged in the range.
- [x] Prompt-injection hygiene: the fetched page is read only by fixed regexes into dates or integers. No text from it reaches an LLM, `eval` or a shell.
- [x] Auth/PII: not applicable.
- [x] SAST: `bandit` is not in the dev lock, so I read the diff by hand and timed the regexes (above). No subprocess, `eval`, `exec`, file access or SQL is added.

### Acceptance criteria evidence (delta)
- D-250 clause 1 (LiveBench takes the newest release at or past the floor; rows dated by it): `tests/unit/test_follow_releases.py:54`, `:72`, `:133`; `src/app/clients/livebench.py:53-66`, `:105-114`.
- D-250 clause 2 (the overall is weighted by the release's own weights; any other shape fails): `test_follow_releases.py:106`, `:113`, `:126`; `livebench.py:117-134`, `:200`.
- D-250 clause 3 (DeepSWE takes the newest version the page loads, numerically, never below v1.1): `test_follow_releases.py:143`, `:153`, `:165`, `:180`; `src/app/clients/datacurve.py:49-56`.
- D-250 clause 4 (a release that cannot be found fails the source, including an off-host redirect): `test_follow_releases.py:72`, `:84`, `:92`, `:180`. The two exceptions are M23 (a slow page) and M24 (an oversized version).
- D-250 clause 5 (the credit and citation name the board): `test_follow_releases.py:192`.
- D-250 clause 6 (ARC-AGI-2 stays pinned): no code change in the range.
- In this seat: `test_follow_releases`, `test_livebench`, `test_datacurve`, `test_credits`, `test_credits_cover_citations`, `test_attribution_terms`, `test_sources` and `tests/integration/test_scores_contract.py`: 133 passed, 8 skipped. The contract tests need `RUN_CONTRACT_TESTS=1`; the live run above stands in for them.

### Risks queued (delta)
- **R24** (LOW) `src/app/clients/livebench.py:117-134`: no plausibility bound on a weight. Weights of 1e300 or 5e-324 are accepted as the page's own.
  - The result is always finite and within [0, 100], or refused at store. But a weighting far from the page's 1-2 range would pass as a normal night and quietly reorder the board.
  - Remedy: refuse a weight above a stated ceiling (say 10) as a changed format. That is the same fail-the-source rule clause 2 already applies to other shapes.
- **R25** (LOW) `src/app/clients/livebench.py:53-66`: the newest release has a floor but no ceiling. A page that names a release dated after the night, with its files present, is read.
  - Its rows are dated in the future, and `/v1/boards` publishes that as the board's `evidence_date` (`src/app/workflows/standings.py:133`).
  - A release named before its files are up fails the source each night until they are. That is fail-safe, but a silent stall.
  - Nothing persists to the next night, and the carry age does not read `run_date`.
  - Remedy: skip releases dated after the night's UTC date plus one day.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18, R19, R20, R21, R22, R23.

### Re-verify 2026-11-10b (acb85a0..5df7fa9)

**Reviewer:** Security-Reviewer subagent, the same seat as the delta above, re-verifying its own MINORs M23 and M24.
**Independent:** yes. I wrote neither the red tests nor the fix. The record's frontmatter keeps `seat: independent`.
**Range:** `acb85a0..5df7fa928a6d70260c7a94211a316214dc917cc2`: `acb85a0` (my delta record, docs only), `c70806a` (two red tests in `tests/unit/test_follow_releases.py`), `5df7fa9` (the fix: one pattern each in `src/app/clients/livebench.py` and `src/app/clients/datacurve.py`). No dependency, lock, workflow, guard, gate, `Dockerfile` or `fly.toml` change.
**Reviewed head:** 5df7fa928a6d70260c7a94211a316214dc917cc2.
**Seat:**
- A fresh detached worktree at `5df7fa9` under the session scratchpad, with its own `.venv` from `make install` (`app.__file__` resolves into the worktree), removed after.
- The red run used a `git archive` export of `c70806a`, with `PYTHONPATH` on its `src` (`app.__file__` resolves into the export).
- The only network calls were read-only GETs to the two sites. I did not touch launchd, Fly or GitHub.

**Verdict of this round:** PASS. M23 and M24 are closed. BLOCKING 0 · MINOR 0 new · R26 new (LOW).

- **M23 is closed.** `_SCRIPT` is now `\ssrc="(?:\./|/)?(static/js/main\.[0-9a-f]+\.js)"` (`src/app/clients/livebench.py:44`).
  - **Re-timed** on the delta's hostile inputs: repeated `<script ` (no `>`) took 0.0003 s at 80 KB, 0.004 s at 1 MB, 0.031 s at 8 MB and 0.127 s at 32 MB, the fetch's cap. The same 80 KB took 2.49 s with the old pattern.
  - The new pattern's own worst cases are also linear: about 0.05-0.07 s at 8 MB for each of repeated ` src="`, a hex run with no `.js`, repeated unfinished paths, and whitespace alone.
  - **Red and green:** `test_a_hostile_page_fails_livebench_in_linear_time` (`tests/unit/test_follow_releases.py:204`) fails at `c70806a` on its time bound and passes at `5df7fa9`.
- **M24 is closed.** `_LEADERBOARD_PATH` is now `/artifacts/v(\d{1,6}(?:\.\d{1,6}){0,3})/leaderboard-live\.json` (`src/app/clients/datacurve.py:38`).
  - A 5,000-digit version is not matched, because the literal `/artifacts/v` anchors it and the seventh digit fails, so no suffix of the digits matches either. The page then names no usable leaderboard, and `newest_leaderboard` raises `SourceError`.
  - A 7-digit part and a 5-part version also fail the source. `v999999.999999.999999.999999` is the largest that parses, and its URL is about 100 characters.
  - A page that names both a 5,000-digit version and `v1.1` reads `v1.1`.
  - **Re-timed:** 8 MB of digits after `/artifacts/v` took 0.002 s, and repeated `/artifacts/v1.` took 0.03 s.
  - **Red and green:** `test_a_version_past_any_real_length_fails_deepswe_not_the_night` (`tests/unit/test_follow_releases.py:218`) raises `ValueError` at `c70806a` ("Exceeds the limit (4300 digits)") and passes at `5df7fa9`. It also asserts that no `/artifacts/` URL is requested.
- **No new pattern edge.** Every input either fails the source or yields a path on the same host made only of a hex hash or integers:
  - **`src=` with no whitespace before it**, at the very start of the page: not matched, so the source fails. The live page has `defer="defer" src=`.
  - **A newline before `src`:** matched (`\s`).
  - **`data-src=`:** not matched, because it has no whitespace before `src`.
  - **Single quotes or upper-case hex:** not matched, so the source fails, as before the fix.
  - **A path named twice, or first inside an HTML comment:** the first is taken, as the old pattern did. Both are `static/js/main.<hex>.js` on `livebench.ai`. A dead first script names no release list, or answers 404, and either way the source fails.
  - **Dropping the `<script` prefix** means a `src=` on another element (an `<img>`) could now match. That is still a hex path on the same host, so it is harmless.
  - **An absolute or protocol-relative `src`** (`https://evil.example/...`, `//evil.example/...`): not matched.
  - **`..` in the path:** not matched.
  - **A digit run glued to an earlier `/artifacts/v`** (`/artifacts/v99999999/artifacts/v1.2/...`): reads `v1.2` on the same host.
- **Live pages still resolve, read-only.** LiveBench read release 2026-11-06, 33 rows, 0 skipped. DeepSWE read 70 rows, 0 skipped. No hop was refused.

#### Findings
- BLOCKING: none.
- MINOR: none new. M23 and M24 are closed.
- Carried, unchanged: M16, M17, M18, M19, M21, M22.

#### Gates passed (re-verify)
- [x] `make secrets` at `5df7fa9`: `no leaks found`.
- [x] `make deps` at `5df7fa9`: `No known vulnerabilities found`.
- [x] `make slopsquat` at `5df7fa9`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. No import changes.
- [x] `conformance` at `5df7fa9`: `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s)`.
- [x] Tests at `5df7fa9`: `test_follow_releases`, `test_livebench`, `test_datacurve`, `test_fetch_bounds` and `test_sources`, 107 passed.
- [x] Default-deny, the permission matrix and base-pinned policy: unchanged in the range.

#### Acceptance criteria evidence (re-verify)
- M23 (a hostile LiveBench page fails the source in linear time): `tests/unit/test_follow_releases.py:204`; `src/app/clients/livebench.py:44`.
- M24 (an oversized DeepSWE version fails the source as `SourceError`, with no fetch): `tests/unit/test_follow_releases.py:218`; `src/app/clients/datacurve.py:38`.

#### Risks queued (re-verify)
- **R26** (LOW) `tests/unit/test_follow_releases.py:204`: the M23 test's margin is narrow. The old pattern took about 3.6 s on its 12,000 openings, against a 2.0 s bound.
  - On a machine about twice as fast, a return of the quadratic prefix would pass the test.
  - Remedy: raise the input to about 50,000 openings (400 KB). The old pattern would then take about 60 s and the new one under 1 ms, so the same 2 s bound discriminates on any machine.
- Unchanged: R24, R25 (noted, the owner's rule for LOW), and R3, R4, R5, R8, R12, R15, R16, R18-R23.

## Delta 2026-11-11 (D-251, D-252: run golive-1111)

**Reviewer:** Security-Reviewer subagent, dispatched by run golive-1111 for release v1.1.0 (light mode, Stage 5.1 delta). The owner's rule for this release: the review runs once, LOW items are noted here and not filed. The range adds an exception to a product safety guard (`additions` in `data/accepted-cuts.yaml`, an EXCEPTION_FILES path) and the App Store listing the owner pastes into App Store Connect.
**Independent:** yes. I wrote none of the range's code, tests or records, and none of the release Tester's rounds. The record's frontmatter keeps `seat: independent`.
**Range:** `5df7fa928a6d70260c7a94211a316214dc917cc2..09c86791f9786a455183cf2eca39b08879817632` on `integration/run-golive-1111` (draft PR #608), 17 commits: `0f78328` and `601faf0` (the D-250 verdicts, docs only), `f72f7d0` (#603's merge), `bd1a992`, `3ef0ab3`, `953c6ae` (the run file), `420490b` (ADRs D-251, D-252), `cb31a8e` (#604's merge), `11988ef` (red test), `b123a29` (the change), `22b8712` (#609's merge), `86cc942` (v1.1.0: version, build 9, the listing, the release record, the owner's rows), `e854b57` (#606's merge), `ac15329` (the Tester's two tests), `2fb0a95`, `cceb216` (the Tester's verdict), `09c8679` (its merge). Code, as `make deploy-check` names it: `.language-allow`, `data/accepted-cuts.yaml`, `ios/ModelRanking.xcodeproj/project.pbxproj`, `pyproject.toml`, `src/app/adapter/main.py`, `src/app/workflows/refresh.py`, `tests/conftest.py`, `tests/unit/test_accepted_additions.py`. No dependency, lock, `.deps-accept`, workflow, guard, gate, `Dockerfile` or `fly.toml` change.
**Reviewed head:** 09c86791f9786a455183cf2eca39b08879817632. I added no test, so no code follows it on my branch.
**Risk tier:** LOW by the brief (no HIGH path declared). I read it at MEDIUM depth because it widens what a policy file can excuse in the night's growth guards. No auth, PII, payment or migration path, so the §11 trigger does not fire.
**Seat:** `seat: independent`. A worktree on `review/golive-1111-security` at `09c8679` under `$TMPDIR`. Tests and probes ran with the main clone's `.venv` interpreter, `PYTHONPATH` on the worktree's `src` and `PYTHONDONTWRITEBYTECODE=1`; `app.__file__` resolves into the worktree. Probe test files lived in the worktree only while they ran and were deleted; parser probes ran from a script under `$TMPDIR`. No network call except `pip-audit`'s and `slopsquat`'s read-only index queries. I made no edit in the main checkout and touched nothing on Fly, GitHub or launchd.

**Verdict of this round:** MINOR. BLOCKING 0 · MAJOR 0 · MINOR 2 new (M25, M26) · risks queued 4 new (R27-R30), all LOW. Nothing in the range changes the deploy gate, the serving bounds or `/v1`. The `additions` parser fails the night closed on every hostile shape I tried. But an accepted addition can do two things D-251 does not intend. It can hold a surface's model count up while served models leave its ranked list (M25), and one listed name excuses every row it arrives under (M26). Both are bounded to `computer-use`, to the ten listed names, and to the nights before the names first publish (at the latest 2026-11-25). Each needs an upstream fault on the same night to matter, and nothing outside the artifact's published numbers is reachable. They do not block tomorrow's deploy. I recommend fixing M25 before the entry is used again or renewed.

- **The parser fails closed.** `parse_accepted_additions` and `_checked_addition` (`src/app/workflows/refresh.py:494-525`) reuse the cut's terms (`_check_terms`, `:353-366`; `_check_cut_adr`, `:579-591`) and the bounded YAML loader with `unique_keys=True` (`:328`). I fed 20 hostile documents through the parser at `09c8679`, and every one raised `AcceptedCutError`:
  - a key repeated inside an entry, and `additions` named twice at the top;
  - a superseded ADR, and an ADR that names the board only inside a fenced block;
  - `until:` as a datetime or an integer, past, or 31 or more days out (the last is the suite's `too far`);
  - a list, a mapping or `null` as `board`;
  - a float, a nested list or a mapping among `names`, and a name with no letter or digit;
  - a blank reason, `D-0251`, a file without `cuts`, a top-level list, an empty document;
  - a 3 MB list of 200,000 names (`MAX_YAML_BYTES`);
  - a `!!python/object/apply` tag, and a YAML merge key.
- **A broken file fails the whole night.** `load_accepted_additions()` runs on every cycle (`:1943`), before the quiet path and before any refusal is judged. Its error is not caught in `_cycle`: `refresh()` records the crash and re-raises (`:1476`), `main` returns `EXIT_FAILED` (`:2080-2085`), and the `finally` deletes the candidate (`:2039`). The suite holds this through the real entry point (`tests/unit/test_accepted_additions.py:258`).
  - L3 of the Tester's delta (the cuts and respellings parsers ignore `additions`) is therefore not a gap: the night parses all three lists, and each fails closed.
  - `_accepted_doc` (`:325-336`) still requires `cuts` and refuses any key other than `cuts`, `respellings` and `additions`. The cuts and respellings parsers read only their own lists, so the widened file shape adds nothing they accept.
- **The questions asked, one by one.**
  - **Another board:** an addition applies only to the board it names (`added`, `:554-559`; test `:78`). No surface name equals a declared board's source today (checked: the intersection is empty), so one entry cannot reach both subjects.
  - **A served row:** never removed. Linked rows leave only for models the served board does not hold (`:564-565`), and unlinked rows only for keys the served board does not hold (`:562`). Test `:312`.
  - **A loss of board rows:** not excusable. `_mostly_lost` counts `was - candidate`, and `added` removes only rows absent from `was` (test `:109`). A ranked-model loss is a different matter: see M25.
  - **A model by one of its names:** not excused. Every name the model has on that board must be listed (`raws <= names`, `:565`; tests `:91`, `:99`).
  - **The median-price guard:** untouched. `added` replaces only `board`, `boards` and `models` (`:571`). `median_price`, `surfaces`, `eligible`, `accessible` and the digest stay the candidate's, so the median guard reads the candidate as built.
  - **A returning board:** left as it is (`:557-559`; test `:116`). It passes as returning, exactly as without the addition.
  - **An `until:` beyond 30 days:** refused (`MAX_CUT_DAYS`, `:575`; the suite's `too far` case). From 2026-11-26 the committed entry fails every night (see R29).
- **The growth guard still fails closed, with two exceptions.** Without the file, or with no `additions`, `added` returns the candidate's own rows (`:530-531`, `:554`). The suite's control refuses (`:66`, `:248`, the `no-file` case). A name not listed counts as before (`:83`). The exceptions are M25 and M26: a candidate that refused before, because of listed growth, can now publish a loss of ranked models (M25), or a flood of rows under a listed name (M26).
- **Deploy gate, serving bounds, `/v1`: unchanged.** The range touches no file under `scripts/`, no `serving_bounds.py`, no `Dockerfile`, `fly.toml` or `.github/`.
  - `src/app/adapter/main.py` changes only `APP_VERSION` (`:83`).
  - `egress_problems` still runs first in `_reason_to_refuse`, on the candidate file as built (`:1521-1523`).
  - `data/accepted-cuts.yaml` is code to the deploy gate (`scripts/deploy_gate.py:257`) and routed to security (`scripts/review_need.py:110`).
- **The App Store listing** (`docs/app-store-listing.md`, `docs/app-store-listing.tr.md`) holds no secret and no personal data beyond what the owner chose: his name in the copyright line, and the repository's issues URL that `/privacy` already names (D-248). The App Review contact stays in App Store Connect, uncommitted (`docs/app-store-listing.md:83`).
  - **Its privacy claims match the code.** "No question leaves the device; the app only downloads public ranking data" (`:49`, `:93`):
    - the app's only host is `https://model-ranking.fly.dev` (`ios/ModelRanking/Engine/EngineClient.swift`, the only `https://` literal under `ios/ModelRanking`);
    - its one parameterised request carries `task` and `budget` only (`EngineClient.swift:268-275`), as `/privacy` says (`src/app/adapter/main.py:1442-1450`);
    - the engine runs with the access log off (D-248, the 2026-11-08 delta);
    - no analytics, advertising or crash-reporting SDK, and no other model provider's host, is in `ios/ModelRanking`.
  - "Data Not Collected" is consistent with that and with the 2026-11-08 delta's reading. The Turkish text says the same as the English.
- **The owner's rows** (`docs/owner-actions.md`, the four 2026-11-12 rows and the edited 2026-11-08 row) are safe and do what they say.
  - Row 2 chains every step with `&&` behind `make deploy-check`, so a stale verdict stops it before the tag. It tags `HEAD` of a freshly pulled `main`, pushes only that tag, and has no force and no secret.
  - The 2026-11-08 check is now a GET that prints the status and content type, because a `HEAD` gets 405. It is read-only.
  - Rows 1, 3 and 4 are the owner's own clicks.
- **`.language-allow:161`** exempts one file, with its reason. **`project.pbxproj`** changes only `CURRENT_PROJECT_VERSION` (9) and `MARKETING_VERSION` (1.1.0) in its four configurations (`:239`, `:246`, `:260`, `:267`, `:280`, `:282`, `:296`, `:298`). `Info.plist` and `PrivacyInfo.xcprivacy` are unchanged.

### Findings
- BLOCKING: none.
- **M25** (MINOR; integrity of the night's safety guard, a loss guard failing open under a growth exception) `src/app/workflows/refresh.py:569-571` with `:815-825`. An accepted addition can mask a loss of a surface's ranked models, which `added`'s own docstring rules out ("an addition cannot excuse a loss").
  - **Why.** `degradations` judges a surface's ranked models only by their count, `surfaces` (`:815-825`). Before D-251, a night whose served models left the ranked list while new ones arrived was refused by the growth guard on `models` (`upward_anomalies`, `_mostly_new`). `added` takes the listed models out of `models` (`:570`), so that guard no longer sees them, but leaves them in `surfaces` (`:571`), where they hold the count up. The `eligible` budget axis (`:861`) is held up the same way.
  - **Measured** with the Tester's priced-arrival fixture (`_arrive_ranked`, `tests/unit/test_accepted_additions.py:267`). `coding` serves 12 ranked models; the candidate takes away the price of N served models, so they leave the ranked list but keep their board rows. Each line is what `degradations` + `upward_anomalies` return:
    - N=3, no arrivals: `coding would lose 3 of 12 models (25%, at or over the 25% limit)`.
    - N=3, 5 unlisted arrivals: refused, `coding would be 5 of 14 models this artifact has never seen (36%, ...)`.
    - N=3, the same 5 arrivals listed: `[]`, publishes.
    - N=7, no arrivals: `coding would lose 7 of 12 models (58%, ...)`.
    - N=7, the 5 arrivals listed: `[]`, publishes.
  - **In scope.** `computer-use` served 21 ranked models (`src/app/workflows/categories.py:213`), and the committed entry brings 10 (D-251: "10 of 31"). On the night the names arrive, between 6 and 15 of the 21 served models can leave the ranked list without a refusal; on an ordinary night 6 refuse.
  - **Why only MINOR.** It needs an upstream fault on the same night that strips `computer-use`'s ranked models without taking their board rows. A price-feed fault would hit every surface, and the other surfaces' guards would refuse the night. The exposure ends once the names publish (they are then served) or on 2026-11-25. The served artifact is the worst case: a published list missing models for a night. Nothing outside the published numbers is reachable.
  - **Remedy.** In `added`, take each model removed from `ranked[name]` out of `surfaces[name]` as well, so the count guard reads only models already seen. If `eligible` cannot be adjusted model by model, compare ranked-model identity (`live.models[name] - judged.models[name]`) against `MAX_SURFACE_LOSS` instead of the count. Add a test with N=7 and the 5 listed arrivals that refuses on `would lose`. The real night still publishes: 21 served + 10 listed - 10 = 21, no loss.
- **M26** (MINOR; the exception excuses more rows than were looked at) `src/app/workflows/refresh.py:562-568`. One listed name excuses every row it arrives under: every copy of a leaving model, and every unlinked row of a listed key.
  - **Measured** on `SLICE`'s board: 40 rows of one new model under the one listed name `Fresh 0` (40 harnesses). Without the addition: `board arena_agent would be 40 of 52 rows this artifact has never seen (77%, ...)`. With it: `[]`. 40 unlinked rows under that one name: `[]` as well.
  - **Why it matters.** D-159 counts every row so that "a board flooded with spellings ... must still read as new rows" (`:241-243`). D-251's rationale is that "a named list ... keeps the acceptance to the rows looked at", and that raising the limit "would accept the next batch unseen". Within the window, a later batch of submissions under a listed name (Terminal-Bench takes community submissions per model and agent) is accepted unseen.
  - **Why only MINOR.** It is one board and ten names, and only until the names first publish or 2026-11-25. After that a listed model is served, and its further copies count again. The median-price, loss and bound guards still read the candidate as built.
  - **Remedy.** Excuse at most as many rows as the owner measured. For example, for a linked model only `copy < len(raws)`, and for an unlinked key only as many copies as listed names carry that key. Or let an entry state a row count. D-251's night still publishes under a one-row-per-name cap: at most 1 of 32 rows stays new (3%).
- Carried, unchanged: M16, M17, M18, M19, M21, M22. The range touches none of their files.

### PASS (with evidence)
- Every hostile `additions` document fails the night closed (20 shapes, above), through the shared terms and the bounded loader (`refresh.py:325-336`, `:353-366`, `:494-525`, `:579-591`).
- Served rows, losses of board rows, other boards, a model by one of its names, a returning board and a first artifact are all untouched by `added` (`:551-571`; tests `:78`, `:91`, `:109`, `:116`, `:130`, `:312`). The Tester's L1 and L2 stand as that delta judged them.
- The suite reads no committed addition by default (`tests/conftest.py:321`; test `:211`), and the night reads the committed file by default (test `:205`), so the probe policy cannot leak into production or production's into the suite.
- No secret, token or PII in the range, and no AI attribution in any commit or file. Every agent commit carries `GP-Agent` and `GP-Task`.

### Gates passed (delta)
- [x] `make secrets` at `09c8679` (`scripts/secrets_scan.py`): `no leaks found` (~24.84 MB scanned). `gitleaks git` over the range's 12 non-merge-base commits: `no leaks found`.
- [x] `make deps` at `09c8679` (the target's `pip_audit --strict --disable-pip` over the four locks; `.deps-accept` empty and unchanged): `No known vulnerabilities found`. No lock change.
- [x] `make slopsquat` at `09c8679`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. The range adds no import.
- [x] `conformance` at `09c8679`: `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s)`.
- [x] Tests at `09c8679`: `tests/unit/test_accepted_additions.py` and `tests/unit/test_accepted_cuts.py`, 93 passed.
- [x] Default-deny preserved: no route, CORS, Host-list, limiter or bound change. `/v1` changes only in `/health`'s version string.
- [x] Permission matrix: no `.github/`, `.claude/`, `.githooks/`, `Dockerfile` or `fly.toml` change; no destructive command in any commit.
- [x] Base-pinned policy: the profile, the matrix and the brief are unchanged in the range.
- [x] Prompt-injection hygiene: no fetched text reaches an LLM, `eval` or a shell. The policy file is owner-written and reviewed by route.
- [x] Auth/PII: not applicable. The listing's privacy answers were checked against the code (above).
- [x] SAST: `bandit` is not in the dev lock. I read the diff by hand: it adds no subprocess, `eval`, `exec`, SQL or file write.

### Acceptance criteria evidence (delta)
- D-251 clause 1 (an optional `additions` list under a cut's terms; a listed name is judged as already seen on that board only; an unlisted name counts; an expired entry fails the refresh):
  - parser: `src/app/workflows/refresh.py:490-536`; tests `tests/unit/test_accepted_additions.py:145`, `:151`, `:155`, `:178`, `:183`;
  - judgement: `refresh.py:539-571`; tests `:73`, `:78`, `:83`, `:91`, `:99`, `:283`, `:303`, `:312`;
  - the exceptions are M25 and M26.
- D-251 clause 2 (one entry, the 2026-11-11 names, `until: 2026-11-25`): `data/accepted-cuts.yaml:28-45`; test `:189`. The entry names the surface `computer-use`, not `terminalbench_4` (R28).
- D-251 clause 3 (the real `refresh()` publishes with the entry and refuses without it): tests `:248` (both cases) and `:258`.
- D-252 clause 1 (1.1.0, build 9): `pyproject.toml:9`; `src/app/adapter/main.py:83`; `ios/ModelRanking.xcodeproj/project.pbxproj:239`, `:246`, `:260`, `:267`, `:280`, `:282`, `:296`, `:298`.
- D-252 clause 3 (the listing in English and Turkish, the Turkish file allowed with its reason): `docs/app-store-listing.md`, `docs/app-store-listing.tr.md`, `.language-allow:161`.

### Risks queued (delta)
- **R27** (LOW) `src/app/workflows/refresh.py:562`: unlinked rows are excused by spelling key, linked rows by exact raw name.
  - Listing `Fresh 0` excused new unlinked rows spelled `FRESH-0`, `fresh_0`, `F.r.e.s.h 0`, `fresh0` and `Fresh 0!` (probed: `[]`).
  - This is how the guard itself identifies an unlinked row (D-220 clause 1), so in its terms they are one name. D-251 says "exactly the raw names". Noted, not worked.
- **R28** (LOW) `docs/decisions.md`, D-251 clauses 1 and 2: the ADR says each entry names "one declared board", and that the entry is `terminalbench_4`.
  - `terminalbench_4` is `computer-use`'s primary source, not a declared board (`src/app/workflows/categories.py:211`). The parser also accepts a surface (`refresh.py:504`), and the committed entry names `computer-use`.
  - Taken literally, the ADR's entry fails closed as an unknown board. So the code is wider than clause 1, and the file is right.
  - The ADR (11 of 32 rows, run 42938869001) and the entry's reason (10 of 31, run 42751550585) also cite different measurements.
  - Remedy: say so in the retiring PR's ADR. ADRs are append-only.
- **R29** (LOW, availability) `src/app/workflows/refresh.py:1943`: from 2026-11-26 every night fails, an unchanged one included, until the entry is removed. The served artifact stays, so the data goes stale.
  - D-251 clause 3 says a PR retires the entry once a night has published the names. But no row in `docs/owner-actions.md` and no run-file line tracks that.
  - Remedy: one row for the retirement after the first publishing night, before 2026-11-25.
- **R30** (LOW, hygiene) `docs/releases/v1.1.0.md`, `## Verdicts`: it still reads "Filled by the release review at the integration head (#606)".
  - The owner's row 2 publishes this file as the GitHub release notes (`gh release create --notes-file`).
  - Remedy: fill it with the two verdicts before the tag.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R26.

### Re-verify 2026-11-12 (M25, M26)

**Reviewer:** Security-Reviewer subagent, the same seat as the delta above, re-verifying its own MINORs M25 and M26.
**Independent:** yes. I wrote neither the red tests nor the fix. The record's frontmatter keeps `seat: independent`.
**Range:** `09c86791f9786a455183cf2eca39b08879817632..946a89ec493c085929c09cb12e707d0a1353b7ff`: `f6cdabc` and `dd7e889` (my delta record and its merge, docs only), `120bd71` (red tests in `tests/unit/test_accepted_additions.py`), `459fa2e` (the fix in `src/app/workflows/refresh.py`; D-251's text; the process log), `946a89e` (its merge). No dependency, lock, workflow, guard, gate, adapter, `Dockerfile`, `fly.toml` or `data/` change.
**Reviewed head:** 946a89ec493c085929c09cb12e707d0a1353b7ff.
**Seat:** the same worktree, fast-forwarded to `946a89e` (`app.__file__` resolves into it). The red run used a `git archive` export of `120bd71` (`app.__file__` resolves into the export), and the digest comparison used an export of `09c8679`'s `src`, both under `$TMPDIR`. Probe test files lived in the worktree only while they ran and were deleted. No network call. I did not touch Fly, GitHub or launchd.

**Verdict of this round:** PASS. M25 and M26 are closed. BLOCKING 0 · MINOR 0 new · no new risk. R28 is closed by D-251's new text. R27, R29 and R30 stay queued (LOW).

- **M25 is closed.** `added` now takes each accepted arrival it removes from a surface's ranked models (`gone`, `refresh.py:577`) out of `surfaces` (`:579`). It also takes them out of each budget's `eligible` count, using the new `ServingSummary.eligible_models` (`:580-582`, filled at `:1063-1067`).
  - **Measured.** Each case is `coding` serving 12 ranked models, with 5 listed arrivals and N served models unpriced:
    - N=7: `coding would lose 7 of 12 models (58%, ...)`. Judged count 5. Before the fix this published.
    - N=3: `coding would lose 3 of 12 models (25%, ...)`. Judged count 9. Before the fix this published.
    - N=2: `[]`, judged count 10. The same loss alone also passes, so nothing that should publish is refused.
  - The budget half is held by `test_m25_an_accepted_addition_does_not_hide_a_budget_emptying` (`tests/unit/test_accepted_additions.py:358`).
- **M26 is closed.** A leaving model's rows are excused only while `copy < len(raws)`, its number of listed names (`refresh.py:570-574`). An unlinked key's rows are excused only while `copy <` the number of listed names with that key (`:568`, `:575`).
  - **Measured.** 40 rows under `Fresh 0`, linked or unlinked: refused, `39 of 51 rows` (test `:381`).
  - Two listed names with one key (`Fresh 0`, `fresh-0`) over 5 or 6 unlinked rows excuse exactly 2 rows: 3 of 15 and 4 of 16 stay counted, both under the quarter.
- **Red and green.** At the `120bd71` export the four M25/M26 tests fail:
  - `test_m25_an_accepted_addition_does_not_hide_a_loss_of_ranked_models` (`:351`);
  - `..._budget_emptying` (`:358`);
  - `test_m26_one_listed_name_excuses_one_row_not_a_flood[copies-of-one-model]` and `[unlinked]` (`:381`).
  - A fifth failure there, `test_the_committed_terminal_bench_addition_parses_until_its_expiry`, is the export's own: it carries no `data/` or `docs/`.
  - At `946a89e`, `test_accepted_additions`, `test_accepted_cuts`, `test_refresh_board_ids` and `test_refresh`: 210 passed.
- **The coordinator's adversarial questions.**
  - **Can a count go negative?** No.
    - `gone` is a subset of the candidate's ranked models, minus those the served surface ranked (`:577`), and `surfaces` is the number of ranked rows (`:1063`).
    - On the 2026-11-10 artifact each surface has exactly one ranked row per model (computer-use 21 and 21; every surface equal). The size of each budget's `eligible_models` set equals its `eligible` count on every surface and budget.
    - Probes on every shape below: no judged `surfaces` or `eligible` value below zero.
  - **A model with two listed names** (three rows: two under one name, one under the other): two rows excused, one counted. Ranked once, it leaves the count once: judged 12 of 17. Published.
  - **A model with only one of its two names listed:** not excused (`raws <= names`), counted as one new ranked model of 13. Published, under the quarter.
  - **Models new to the board but unranked on the candidate:** their board rows are excused, and `surfaces` and `eligible` are untouched (12, 12, 12). `gone` takes only ranked models.
  - **A night that should publish:** the existing control `test_m25_an_addition_with_no_loss_still_publishes` (`:365`), and N=2 above. Once arrivals are taken out, only a loss that would refuse on its own refuses. I did not re-run the real `refresh --fetch-epoch` on the 2026-11-10 copy; I rely on the coordinator's report that it publishes (19 surfaces, largest board change 1 of 12).
- **`eligible_models` changes neither the digest nor `/v1`.**
  - It is not hashed: `serving_summary`'s `digest.update` lines are unchanged.
  - On the 2026-11-10 `advisor.db`, `fingerprint_of` at `09c8679` and at `946a89e` gives the same digest, `surfaces`, `eligible` and `answering`. `len(ids)` over the same row objects equals the old `len(eligible_for(...))`.
  - No module outside `refresh.py` reads `ServingSummary`, `serving_summary`, `fingerprint_of` or `eligible_models`, and `src/app/adapter/` is not in the range.
  - Every probe kept the judged digest equal to the candidate's.
- **No shape I measured is still open.** The 40-row flood, linked and unlinked, refuses. The 7-of-12 and 3-of-12 swaps refuse. The parser and the other "cannot excuse" properties are unchanged by the fix: the parser is untouched, and served rows, other boards and returning boards follow the same code paths (`:562-567`). R27 (key-equal spellings) is how the guard identifies an unlinked row, and the cap now limits it to one row per listed name.
- **D-251's text** (`docs/decisions.md:7004`) now names `computer-use`, what each name excuses, and the night's 11th row, so R28 is closed. The ADR was edited in place, but it is not on `main` yet: it rides the same integration PR, before the owner's merge accepts it. That is not a reversal of an accepted decision.

#### Findings
- BLOCKING: none.
- MINOR: none new. M25 and M26 are closed.
- Carried, unchanged: M16, M17, M18, M19, M21, M22.

#### Gates passed (re-verify)
- [x] Tests at `946a89e`: 210 passed (above). The four M25/M26 tests are red at `120bd71` and green at `946a89e`.
- [x] No dependency, lock, import, workflow, guard, gate or serving change in the range (`git diff --stat 09c8679..946a89e` over `src/app/adapter`, `scripts`, `Dockerfile`, `fly.toml`, `.github`, `data`, `requirements`, `pyproject.toml`: empty). The secrets, deps, slopsquat and conformance results of the delta above stand. The fix adds only `collections.Counter`, already imported in `refresh.py`.
- [x] Digest and `/v1` unchanged (above).

#### Acceptance criteria evidence (re-verify)
- M25 (an accepted arrival does not hold up the loss counts): `tests/unit/test_accepted_additions.py:345`, `:351`, `:358`, `:365`; `src/app/workflows/refresh.py:576-582`, `:1063-1067`.
- M26 (a listed name excuses one row): `tests/unit/test_accepted_additions.py:381`, `:389`; `src/app/workflows/refresh.py:568-575`.

#### Risks queued (re-verify)
- R28 is closed. Unchanged: R27, R29 and R30 (noted, the owner's rule for LOW), and R3, R4, R5, R8, R12, R15, R16, R18-R26.

## Delta 2026-11-16 (D-253: submission boards, #611, #616)

**Reviewer:** Security-Reviewer subagent, dispatched for the deploy delta the hosted night of 2026-11-16 owes (run 43878396483 refreshed and published at `e24838e`; its deploy job refused, because neither release verdict had seen the code). Light mode; `make review-need RANGE=946a89e..e24838e` printed "no security signal" and a policy edit (`docs/plans/run-golive-1111.md`, `data/accepted-cuts.yaml`), so the review is owed whatever the mode (#283). I ran after the release Tester, whose delta verdict is PASS at the same head (`e716e86` on `review/release-delta-1116-tester`).
**Independent:** yes. I wrote none of the range's code, tests, ADRs or locks, and neither of the enhancement review's rounds. The record's frontmatter keeps `seat: independent`.
**Range:** `946a89ec493c085929c09cb12e707d0a1353b7ff..e24838efec3a97a8c17fea9ab33572c39f8fe167`, PR #617's merge on `main`. Code, as `make deploy-check` names it: `data/accepted-cuts.yaml`, `requirements/dev.lock`, `requirements/ingest.lock`, `requirements/serve.lock`, `src/app/workflows/refresh.py`, `tests/unit/test_accepted_additions.py`, `tests/unit/test_submission_boards.py`. The rest is records: D-253, the enhancement's security review, the run file closed, the owner's rows marked done, the v1.1.0 release record's verdicts, the App Store listing's screenshot recipe. No change under `scripts/`, `src/app/adapter/`, `src/app/clients/`, `.github/`, `.claude/`, `.githooks/`, `Dockerfile`, `fly.toml`, `pyproject.toml`, `.deps-accept` or `requirements/build.lock` (`git diff --stat` over them: empty).
**Reviewed head:** e24838efec3a97a8c17fea9ab33572c39f8fe167. I added no test or code, so nothing follows it on my branch but this record.
**Risk tier:** LOW by the brief (no HIGH path declared). I read it at MEDIUM depth: it relaxes a data-integrity guard (W-049, INV-52, INV-54) with no human in the loop, and it changes the serving image's lock. No auth, PII, payment or migration path, so the §11 trigger does not fire.
**Seat:** `seat: independent`, one seat (D-174). The worktree `review/release-delta-1116-security` at `e24838e` under `$TMPDIR`, with its own `.venv`; `app.__file__` resolves into it. Probe scripts lived in a scratch folder outside the worktree. Network: two read-only PyPI JSON queries; `gh run view` and `gh run download` of the `hosted-state` artifacts of runs 43878396483 (2026-11-16) and 43179964312 (2026-11-12, the last kept state before it), into scratch folders, read as data. I made no edit in the main checkout and touched nothing on Fly or launchd; nothing was pushed, deployed or merged.

**Verdict of this round:** MINOR. BLOCKING 0 · MINOR 1 new (M27, a records gap) · the enhancement review's M3 carried as #620 · risks queued 2 new (R31, R32), both LOW · R29 and R30 closed. Nothing in the range blocks the deploy: what the night published at `e24838e` is what D-253 says it may publish, the arrivals reach no surface but `computer-use` and no reader but the guards, and the serve lock's one change is a verified patch release.

**The enhancement review is not re-litigated.** Its B1, M1, M2 are closed; M3 is #620; R3 is #621; R1, R2 and R4 are refused by the owner's ruling (D-253). I read the final code and checked each closure against the night's real data, below.

- **What the night published (run 43878396483, `release-e24838e`).** Its log line: `"published": true`, `"surfaces_answering": 19`, `"admitted_count": 13`, `"largest_board_change": {"board": "board arena_agent", "changed": 7, "of": 65}`. The deploy job then printed `nothing deployed: a release verdict has not seen the code on main`, as D-217 clause 4 requires.
  - **I replayed the guards** on the two kept states, the 2026-11-12 one as live and the 2026-11-16 one as the candidate, with this head's `serving_summary`, `arrivals`, `added`, `degradations` and `upward_anomalies`:
    - `computer-use`'s board: 33 served rows, 46 now, every served row kept (`served <= now` is true), 13 new (28%, under the half). `arrivals` computes 13 names; `added` excuses exactly 13 rows; the judged board is the served 33.
    - Ranked models, served / candidate / judged: 32 / 44 / 32. Median price: $3.00 / $2.575 / $3.00 (D-253 clause 3).
    - Without D-253 the guards refuse twice: `computer-use would be 12 of 44 models this artifact has never seen (27% ...)` and `computer-use's board would be 13 of 46 rows ... (28% ...)`. With it: no reason.
    - Only `computer-use`'s own board is judged differently; no declared board changes; the judged digest equals the candidate's.
    - The one unlinked arrival, `openaiinklingsmall1102rc17`, is not the key of any served spelling, so #620's shape is not in tonight's data.
  - **The record's `admitted`** lists the same 13. Twelve are linked models of known families (Gemini 4, Claude Fable 5.2, MiniMax, Tencent, Xiaomi, DeepSeek, Meta), one is the unlinked key above.
  - **What users will see.** On the night's artifact, `computer-use`'s first and third ranked rows are arrivals admitted without a ruling (`claude-fable5.2`, 65.76; `gemini4-carbon`, 64.55). That is D-253's design and the owner's ruling on R1, stated here so the owner knows what the first deploy of D-253 changes; it is not a finding.
- **The serving image.** `Dockerfile:14` installs `requirements/serve.lock` and `requirements/build.lock`; only `opentelemetry-api` changes, 1.45.1 to 1.45.2, in `serve.lock:174-176` (and the dev and ingest locks).
  - **Hashes match PyPI** (`pypi.org/pypi/opentelemetry-api/1.45.2/json`): the wheel `2cbd7373…94479a34` and the sdist `d7b0008e…cda6b4`, both uploaded 2026-10-29, neither yanked; `requires_dist` is `typing-extensions>=4.5.0`, unchanged; PyPI lists no vulnerability for 1.45.2. `scripts/lock_dependencies.py --check`: `4 lock(s) current with pyproject.toml`.
  - **The advisory it fixes** is GHSA-mf5v-w3w3-f6cg (CVE-2026-126360, fixed in 1.45.2): a ReDoS in `TraceContextTextMapPropagator.extract()` on a crafted `traceparent`. The server does load `opentelemetry` (through FastAPI 0.156's telemetry module), but it extracts the header only while tracing is configured (`fastapi/telemetry/_asgi.py:174-197`, `:299`), and the serve lock carries no OpenTelemetry SDK. Probed: `/health` with a `traceparent` of `00-` and 5,000 blanks returns 200 and calls `propagate.extract` 0 times. So the live 1.45.1 image is not reachable by it either; the bump is hygiene, and safe.
  - **The server never imports the refresh.** Imported on the night's artifact, `app.adapter.main` leaves `app.workflows.refresh` out of `sys.modules`. `/health`, `/v1/categories` and `/v1/recommendations?task=computer-use&budget=unlimited` answer 200 on it.
- **W-049, the injection surface, after D-253.**
  - **Who can inject.** Only a file merged into the default branch of `harbor-framework/terminal-bench`'s `leaderboard/submissions`. The listing comes from `api.github.com`; each download URL must be `https://raw.githubusercontent.com` under that path, with no `%` (`src/app/clients/terminalbench.py:34`, `:74-86`). More than `MAX_SUBMISSIONS` (250) files fails the source (`:37`, `:60`), which then carries. A file gives at most one row per raw name, agent and effort, with a finite score in 0-100 and an effort the schema holds (`:89-127`, `:129-162`). None of that changed in the range.
  - **What it can now do on a night with no ruling:** add up to as many new rows as the board serves (new rows at most half of the candidate board, `refresh.py:653`), while every served row stays (`:643`), at most one excused row per name; those arrivals rank on `computer-use` with their submitted scores (R1, the owner's ruling), and their prices do not move the median guard (`:604-611`). Growth compounds at most twofold a night until the 250-file ceiling fails the source closed.
  - **What it cannot do.** Excuse a loss (`served <= now`); excuse a flood under one name (`added`'s per-name copy limit, `:593-599`); reach another surface or a declared board (measured above, and `arrivals` reads only `submission_surfaces()`, `:2053`); change the digest; or reach an LLM, `eval`, a shell or a workflow command. The night's log line carries counts only (`refresh.py:192-204`: `renamed_count`, `admitted_count`). The names go only to the record (`:1497`), written with `json.dumps`. The record is kept as the `hosted-state` Actions artifact, never in the public copy (`nightly-hosted.yml`: `hosted-public` holds `advisor.db` and `build.txt`). `/v1` serves names as JSON strings, and its one HTML route, `/privacy`, is a constant.
  - **It fails closed** where the change is configuration: `submission_surfaces` raises on an empty set or a source no surface ranks on (`:616-627`), and the raise fails the night (the enhancement review's P7).
- **#611 retires D-251's entry** (`data/accepted-cuts.yaml:31`, `additions: []`), and the file parses on 2026-11-26 (`tests/unit/test_accepted_additions.py:189`). The retired test (the entry's ten names) is not an INV-cited test (`docs/security-invariants.md` names neither `test_accepted_additions.py` nor `test_submission_boards.py`). This closes R29.
- **The records.** `docs/releases/v1.1.0.md` now carries both verdicts, closing R30. The owner's rows and the run file only mark done what is done. The listing's screenshot recipe names no secret, no credential and no personal data. D-253 is appended; no ADR is edited in place.

### Findings
- BLOCKING: none.
- **M27** (MINOR; records, the invariant register no longer states what the code holds) `docs/security-invariants.md:99` (INV-52) and `:101` (INV-54), against `src/app/workflows/refresh.py:629-655` and `:2053-2054`.
  - **What.** INV-52 says a candidate "is refused if it ... fills a surface with models never served". INV-54 says every surface's own board "is refused when ... more than a quarter are new", and names D-220's cuts as its one exception.
  - **The gap.** Since D-251, and without a ruling since D-253, `computer-use` publishes with 27% of its ranked models and 28% of its board new (tonight's replay); up to half its board can be. Neither row names D-251 or D-253, and neither cites `tests/unit/test_submission_boards.py`.
  - **Why it matters.** The register is "the one list" the closure security seat and Stage 5.1 start from (`docs/security-invariants.md:9-13`). A seat that trusts INV-52 and INV-54 as written will not look for the relaxation. Their cited tests stay green because they run on surfaces D-253 does not name, so `tests/unit/test_security_invariants.py` cannot see the drift.
  - **Why only MINOR.** The code does what D-253 says, and D-253's own tests hold it. Nothing is exploitable through the gap; it is a record that overstates a guard.
  - **Remedy.** Amend INV-52 and INV-54 to name their exceptions: D-251's listed additions (one row a name, out of the loss counts and the median) and D-253's submission boards (`SUBMISSION_BOARDS`; every served row kept; new rows at most half the board). Cite `tests/unit/test_submission_boards.py::test_arrivals_over_half_the_board_are_judged_as_before` (`:93`), `::test_a_lost_served_row_turns_the_computed_arrivals_off` (`:99`), `::test_a_flood_under_one_new_name_excuses_one_row` (`:106`), `::test_a_board_not_named_a_submission_board_is_judged_as_before` (`:113`) and `::test_a_price_change_on_the_served_models_still_trips_beside_arrivals` (`:156`). The edit is a docs change, so it does not stale this verdict for the deploy gate.
- Carried from the enhancement review, filed: its M3, #620 (an unlinked row spelled like a served model is computed as an arrival, bounded by the half cap). Not in tonight's data (above).
- Carried, unchanged: M16, M17, M18, M19, M21, M22. The range touches none of their files.

### PASS (with evidence)
- The night's real publish is exactly D-253's: 13 new rows of 46 on `computer-use`, every served row kept, 13 excused, the judged median the served models' $3.00, nothing else judged differently, the digest the candidate's (replay above; the night's log line).
- The serve lock's one change is the patch release PyPI publishes, by hash, with its dependencies unchanged; the CVE it fixes is not reachable in the image before or after (probe above).
- The names an arrival brings reach no log line, workflow command, issue body, HTML page or LLM (`refresh.py:192-204`, `:1497`; `nightly-hosted.yml`'s `hosted-public` files).
- No secret, token or PII in the range: `gitleaks git` over its 15 commits, `no leaks found`; every 32-character-or-longer token added is a commit sha or a lock hash. No AI attribution in any commit; every agent commit carries `GP-Agent: claude-code`.

### Gates passed (delta)
- [x] Secret scan: the dispatcher's `make secrets` at `3abdf04`, `INF no leaks found`; `git diff --quiet 3abdf04 e24838e` holds (checked). My `gitleaks git` over `946a89e..e24838e`: `no leaks found`.
- [x] `make deps`: the dispatcher's line at `3abdf04`, `No known vulnerabilities found`; PyPI lists none for `opentelemetry-api` 1.45.2 (checked).
- [x] `make slopsquat`: the dispatcher's `PASS 1.0 h ago on this same manifest`. The range adds no import and no declared dependency (`pyproject.toml` unchanged).
- [x] `conformance`: the dispatcher's `PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s)`.
- [x] Tests at `e24838e`, in the worktree's venv: `test_submission_boards.py`, `test_accepted_additions.py`, `test_accepted_cuts.py`, `test_refresh.py`, `test_refresh_board_ids.py`: 236 passed.
- [x] Default-deny preserved: no route, CORS, Host-list, limiter, bound or adapter change.
- [x] Permission matrix: no `.github/`, `.claude/`, `.githooks/`, `Dockerfile` or `fly.toml` change; no destructive command in any commit.
- [x] Prompt-injection hygiene (W-049 above): fetched names reach the guards and the record only; no LLM, `eval` or shell.
- [x] Auth/PII: not applicable.
- [x] SAST: `bandit` and `semgrep` are not in the venv. I read the diff by hand: it adds no subprocess, `eval`, `exec`, SQL, deserialisation or file write beyond the record's existing writer.

### Acceptance criteria evidence (delta)
- D-253 clause 1 (a named set with its reason, failing closed): `src/app/workflows/refresh.py:237-248`, `:616-627`; `tests/unit/test_submission_boards.py:163`, `:169`.
- D-253 clause 2 (arrivals computed only while every served row is kept and new rows are at most half; one row a name; a linked spelling excuses no unlinked twin; `admitted` recorded): `refresh.py:589-603`, `:629-655`, `:2053-2056`, `:1497`; tests `:84`, `:88`, `:93`, `:99`, `:106`, `:113`, `:125`, `:176`, `:194`, `:222`, `:233`, `:241`, `:250`, `:264`, `:270`, `:276`.
- D-253 clause 3 (the median leaves out set-aside arrivals, and still trips on a served price change): `refresh.py:604-611`, `:1157-1160`; tests `:139`, `:145`, `:149`, `:156`.
- D-253 clause 4 / #611 (D-251's entry retired): `data/accepted-cuts.yaml:28-31`; `tests/unit/test_accepted_additions.py:189`.
- #616 (`opentelemetry-api` 1.45.2, its pin and hashes only): `requirements/serve.lock:174-176`, `requirements/ingest.lock:174-176`, `requirements/dev.lock:920-922`; hashes checked against PyPI (above).

### Risks queued (delta)
- **R31** (LOW, observability) `src/app/workflows/refresh.py:2082`: `largest_board_change` reads the judged candidate, so a submission board's batch never appears in it. Tonight it named `arena_agent`, 7 of 65 rows, while `computer-use`'s board grew 13 of 46. `admitted_count` on the same line is the only trace. Remedy, if wanted: report the largest change on the candidate as built beside the judged one.
- **R32** (LOW, hygiene) `src/app/workflows/refresh.py:650`, `:2055`: for an unlinked arrival the record lists its spelling key (`openaiinklingsmall1102rc17`), not the raw name, while the comment at `:182-184` says `<name> on <board>`. D-253's "Revisit when" asks whether an arrival was the publisher's; the raw name is what finds its submission file. Remedy: record the raw spelling(s) behind a key.
- Closed: R29 (#611), R30 (the release record's verdicts). Unchanged: R27 (now limited to unlinked keys by `refresh.py:592-593`), and R3, R4, R5, R8, R12, R15, R16, R18-R26.

## Delta 2026-11-24 (#624, display names)

**Reviewer:** Security-Reviewer subagent, dispatched for the deploy delta PR #626 owes (`fix/issue-624-qwen-display-names`: #624, the models the hosted artifact of 2026-11-24 served under their id). Light mode; `make review-need RANGE=e24838e..9ce8ede` printed "product lines changed: 58 · no security signal · review-need: none", so the review is owed only because the deploy gate needs a verdict at this head. I ran after the release Tester, whose delta verdict is PASS at the same head, with no test added. The profile, `AGENTS.md`, `permission-matrix.md` and `docs/security-baseline.md` were read from `main` (`5122246`); the range changes none of them.
**Independent:** yes. I wrote none of the range's code, tests or records. The record's frontmatter keeps `seat: independent`.
**Range:** `e24838efec3a97a8c17fea9ab33572c39f8fe167..9ce8ede587141e88f48c1bb15411da8ccb49123f`. PR #625's merge (`5122246`, the 2026-11-16 verdicts and the process-log entry: records only), then #624's four commits. `edbe015` and `8509449` add red tests (`tests/unit/test_display_names.py:197-219`, `:239-249`). `d8f80c8` adds nine entries to `DISPLAY_NAMES` (`src/app/workflows/registry.py:764-774`) and regenerates `ios/ModelRanking/Engine/ModelFamilies.swift:10-14`. `9ce8ede` is the process-log entry. No change under `scripts/`, `src/app/adapter/`, `src/app/clients/`, `src/app/workflows/refresh.py`, `src/app/workflows/serving_bounds.py`, `.github/`, `.claude/`, `.githooks/`, `Dockerfile`, `fly.toml`, `pyproject.toml`, `requirements/`, `data/`, `.deps-accept`, `docs/project-brief.md` or `docs/security-invariants.md` (`git diff --stat` over them: empty).
**Reviewed head:** 9ce8ede587141e88f48c1bb15411da8ccb49123f. I added no test or code, so nothing follows it on my branch but this record.
**Risk tier:** LOW by the brief (no HIGH path declared), read at LOW depth with the replay below: the change is a static table of served names and a generated word list. No auth, PII, payment or migration path, so the §11 trigger does not fire.
**Seat:** `seat: independent`, one seat (D-174). The worktree `review/release-delta-1124-security` at `9ce8ede` under `$TMPDIR`, with its own `.venv` from `make install`; `app.__file__` resolves into it. The hosted artifact of 2026-11-24 (run 45333569828) was copied in as its `advisor.db` (sha256 `0ff720dd94c3e605f56bc20e406f16a57a84368520e5f18911f82a8e8abde9d2`, 512 models). Probe scripts and the replayed copy lived in a scratch folder outside the worktree. No network call; I made no edit in the main checkout and touched nothing on Fly, launchd or GitHub; nothing was pushed, deployed or merged.

**Verdict of this round:** PASS. BLOCKING 0 · MINOR 0 new · risks queued 2 new (R33, R34), both LOW. Nothing in the range touches the deploy gate, the serving bounds, the refresh guards or `/v1`'s contract; the night's guards record the nine new names and refuse none of them; and the hosted artifact replayed under this head is safe to serve.

- **The new names keep D-157's bound and `_DISPLAY`'s alphabet.** A table name skips the derived path's checks (`registry.py:912-913`), so I checked each of the nine by hand at this head.
  - **The alphabet and the bound.** All nine match `_DISPLAY` (`registry.py:725`: a leading letter or digit, then letters, digits, blank, `.+()-`, at most 64 characters). The longest is `Doubao Seed 2.0 Lite (260428)` at 29 characters, and the longest served name on the replayed artifact is 48. `tests/unit/test_display_names.py:107-112` holds the alphabet for every table entry. It is green at `9ce8ede`.
  - **No shadowing.** Each name, read back through `derive_identity`, gives its own id (`Ember 1` gives `ember1`, `GPT-5.3 Codex` gives `gpt5.3-codex`, and so on). `canonicalize` matches none of them to a curated rule. None equals a curated rule's display or another table entry, compared case-folded.
  - **Only the shown name.** `DISPLAY_NAMES` feeds `_derived_display` (`:911-913`), `_mixed_case_words` (`:937-944`) and `family_words` (`:579-589`), and nothing that links a row to a model. Linking stays with `canonicalize` and `derive_identity` over the source's spelling. So a table name cannot move a score or a price to another model.
  - **The other two readers.** Removing the nine entries leaves `_mixed_case_words` unchanged: their words are plain capitals or already listed (`GPT`), and `VL` is held by an earlier entry. It also removes exactly one word from `family_words`, `ember`, which matches the generated Swift diff.
  - **Served through `/v1/boards`.** On the replayed copy, served with this head's `app.adapter.main` (relaxed environment, `APP_BUILD` set): `/health`, `/v1/boards` and `/v1/categories` answer 200. `/v1/boards` is 641,300 bytes and carries each of the nine names once, as a JSON string. The server never imported `app.workflows.refresh`.
- **`ember` in the phone's family words (`ModelFamilies.swift:10`), and the routing it changes.** Three readers use the set: `CategoryHints.comparesModelsOnly` (`ios/ModelRanking/Engine/Router.swift:636-646`), `languageWords` (`:875-880`) and `turkishBesideModelNames` (`:923-934`).
  - **`comparesModelsOnly` now holds for a question in which `ember` stands beside a Turkish particle.** Every other word must still be a model name, a tier word, a particle or a single letter ("ember mi claude mu"). Such a question now goes to `everyday` (`Router.swift:948-951`) instead of the named-surface and embedding paths.
  - **What can be misrouted.** Only a question made entirely of such words, which is a comparison of model names by construction. `ember` is no Turkish word or particle, and any other word in the question, English or Turkish, keeps the old path. The failure is a general list with the engine's answer one tap away, never a refusal or a wrong number.
  - **The other two readers.** `languageWords` stops counting `ember` as a word of a language, and `turkishBesideModelNames` may now treat it as the named model. Both are the treatment every family word already gets, and the set already holds common English words of the same kind (`code`, `step`, `nova`, `muse`, `titan`, `mercury`, `trinity`).
  - **Tests and reach.** `swift test --filter 'ReadingM21Tests|KeywordRoutingTests'` at `9ce8ede`: 21 tests, 0 failures. `tests/unit/test_model_families.py:26`, `:41` hold the file equal to the registry, so a hand edit cannot add a word. The change reaches a phone only with a new build.
- **The night treats a changed name as recorded, never as a refusal (D-173 clause 2).**
  - **In the code.** `display_changes` (`src/app/workflows/refresh.py:864-871`) feeds only `renamed` (`:2059`). The night's log line carries only its count (`:200`); the names go to the record (`:1495`). `_reason_to_refuse` (`:1611-1649`) reads the bounds, `degradations` and `upward_anomalies`, never `renamed`. `ServingSummary.models` holds ids, not names (`:1038-1042`).
  - **The replay.** I copied the hosted artifact, deleted its `models`, ran this head's `registry.reconcile` (512 models, as served), and judged the copy against the served artifact as `_cycle` does: `respelled`, `arrivals`, `added`, then `degradations`, `upward_anomalies` and `egress_problems`.
    - Result: no arrival, no degradation, no upward anomaly, no bound passed, no board re-spelled.
    - `surfaces`, `models`, `median_price`, `eligible`, `board`, `boards` and the set of ids all equal the served artifact's.
    - `display_changes` lists exactly the nine, from `doubao-seed-2.0-lite-260428 -> Doubao Seed 2.0 Lite (260428)` through `qwen3.7-flash -> Qwen3.7 Flash`.
    - The digest differs, so the night publishes the names rather than reading the build as unchanged.
- **The deploy gate, the serving bounds, the refresh guards and `/v1`'s contract are untouched** (the empty diff above). The phone's contract is unchanged: a name is still a string, and the routing change is the one word above.
- **Records.** The process-log entry and the commit messages name no secret, credential or personal data. Every agent commit carries `GP-Agent: claude-code` and `GP-Task: issue-624`, with no AI attribution.

### Findings
- BLOCKING: none.
- MINOR: none new.
- Carried, unchanged: M16, M17, M18, M19, M21, M22, M27 (#623). The range touches none of their files.

### PASS (with evidence)
- Every new name is a bounded spelling that reads back to its own id and to no other model (probe above; `registry.py:725`, `:764-774`; `tests/unit/test_display_names.py:107`).
- The hosted artifact under this head changes nine names and nothing a guard judges (replay above).
- The phone's new family word can route only a question made of model names and particles to `everyday` (`Router.swift:636-646`, `:948-951`; 21 Swift tests green).
- No secret, token or PII in the range: `gitleaks git --log-opts=e24838e..9ce8ede`, 7 commits, `no leaks found`.

### Gates passed (delta)
- [x] Secret scan: the dispatcher's `make secrets` at `9ce8ede`, `no leaks found (1488 tracked files)`; my `gitleaks git` over the range, `no leaks found`.
- [x] `make deps`: the dispatcher's `No known vulnerabilities found`. The range changes no lock and no `pyproject.toml`.
- [x] `make slopsquat`: the dispatcher's `PASS: 20 declared dependency(ies), 0 suspect`. The range adds no import.
- [x] `conformance`: the dispatcher's `PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s)`.
- [x] Tests at `9ce8ede`, in the worktree's venv: `test_display_names.py`, `test_display_names_544_tester.py`, `test_model_families.py`, `test_refresh.py`: 122 passed (the coverage floor reported is the whole suite's, not run here). Swift: 21 passed.
- [x] Default-deny preserved: no route, CORS, Host-list, limiter, bound or adapter change.
- [x] Permission matrix: no `.github/`, `.claude/`, `.githooks/`, `Dockerfile` or `fly.toml` change; no destructive command in any commit.
- [x] Prompt-injection hygiene: no new reader of fetched text. The table is static code, and a source's spelling still reaches a name only through `_DISPLAY` and the read-back (`registry.py:914-926`).
- [x] Auth/PII: not applicable.
- [x] SAST: `bandit` and `semgrep` are not in the venv. I read the diff by hand: it adds dictionary entries, a generated word list and tests; no subprocess, `eval`, SQL, deserialisation or file write.

### Acceptance criteria evidence (delta)
- #624 (`qwen3.5-4b` and `qwen3.7-flash` named): `src/app/workflows/registry.py:764-765`; `tests/unit/test_display_names.py:240`.
- #624's remainder (seven models served under a lower-case spelling of their id, named): `registry.py:766-774`; `tests/unit/test_display_names.py:246`, and the artifact test `:125` on the 2026-11-24 artifact.
- The phone's family words follow the registry: `ios/ModelRanking/Engine/ModelFamilies.swift:10-14`; `tests/unit/test_model_families.py:26`, `:41`.

### Risks queued (delta)
- **R33** (LOW, trust) `src/app/workflows/registry.py:771`, `:774`. `ember1` and `nemotron3.5-super-vl` are known only from one Terminal-Bench 4.0 row each (`terminalbench_4`, a submission board since D-253). The table now gives both a product name, so a row admitted without a ruling reads in the app like a model someone named. The score was already served under D-253's ruling; only the label is new. Remedy, if wanted: name a model known only from a submission board once a second source or the publisher confirms it, or note in the entry's comment that the name is the submission's own.
- **R34** (LOW, test gap) `tests/unit/test_display_names.py:107-112`. Its "wins for its model" assertion is circular: `_derived_display` returns the table's entry before any check (`registry.py:912-913`). And no test holds a table name apart from every other model's name. The nine new names pass both checks by my probe. But 22 older entries do not read back to their own id: product names by design (`Mistral Small 3.2` for `mistral-small2506`). So nothing in the suite would catch a future entry that repeats another model's served name. Remedy: a test that no table name equals, case-folded, a curated rule's display or another entry's, and that `canonicalize` matches no table name to a different id.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R27, R31, R32.

## Delta 2026-11-25 (#623, INV-52 and INV-54)

**Reviewer:** Security-Reviewer subagent, dispatched for the deploy delta `fix/issue-623-inv-52-54-exceptions` owes (#623: the 2026-11-16 delta's M27). Light mode; `make review-need-branch` printed "product lines changed: 18 · no security signal · review-need: none", so the review is owed only because `make deploy-check` refuses on `tests/unit/test_security_invariants.py`, changed after the reviewed head `9ce8ede`. I ran after the release Tester, whose delta verdict is PASS at `cef08d1` (merged into the branch as `cc363d0`; its L9 and L10 LOW). The profile, `AGENTS.md`, `permission-matrix.md` and `docs/security-baseline.md` were read at the worktree's base; the range changes none of them.
**Independent:** yes. I wrote none of the range's code, tests or records. The record's frontmatter keeps `seat: independent`.
**Range:** `9ce8ede587141e88f48c1bb15411da8ccb49123f..cef08d14da6b1ab6b91efa913038d9514a6da740`. `main`'s merges of #626 (`32aae5a`) and #628 (`d78924a`: the 2026-11-24 verdicts, D-254, the listing's price row, owner rows; records only), then #623's three commits. `15e015f` adds the red test `tests/unit/test_security_invariants.py:731-746`. `35b41e2` amends INV-52 (`docs/security-invariants.md:99`) and INV-54 (`:101`). `cef08d1` adds D-255 (`docs/decisions.md:7132-7152`), three owner rows (`docs/owner-actions.md:53-54`, `:59-61`) and the process-log entry. `git diff --stat 9ce8ede..cef08d1` over `src`, `scripts`, `ios`, `data`, `.github`, `.claude`, `.githooks`, `Dockerfile`, `fly.toml`, `pyproject.toml`, `requirements`, `.deps-accept` and `docs/project-brief.md`: empty. The only non-record file is the one test.
**Reviewed head:** cef08d14da6b1ab6b91efa913038d9514a6da740. I added no test or code, so nothing follows it on my branch but the Tester's merge and this record.
**Risk tier:** LOW by the brief (no HIGH path declared). Read at MEDIUM depth for the two invariant rows, because they describe the refresh's growth and median guards, with a mutation probe. No auth, PII, payment or migration path, so the §11 trigger does not fire.
**Seat:** `seat: independent`, one seat (D-174). The worktree `review/security-delta-1125` at `cc363d0` under `$TMPDIR`; `make deps` built its own `.venv`, and the tests ran with the main clone's `.venv` interpreter, `PYTHONPATH` the worktree's `src`, `PYTHONDONTWRITEBYTECODE=1`; `app.__file__` resolves into the worktree. Mutation probes ran on `git archive` copies in a scratch folder outside the worktree. No edit in the main checkout; nothing on Fly, launchd or GitHub; nothing pushed, deployed or merged.

**Verdict of this round:** MINOR. BLOCKING 0 · MINOR 1 new (M28, a test gap under the amended INV-52) · M27 closed · risks queued 2 new (R35, R36), both LOW. Nothing in the range blocks the deploy: no product code, deploy gate, refresh guard, serving bound, `/v1` route, CI file, hook, lock or secret changes, and the amended rows state what `src/app/workflows/refresh.py` does.

- **INV-52 against the code** (`docs/security-invariants.md:99`).
  - "Two exceptions set new names aside before the growth and median guards count them": `added` (`src/app/workflows/refresh.py:559-613`) drops excused rows from the board (`:596`), excused models from the surface's ranked set, its count and `eligible` (`:600-606`), and recomputes the median over the served models only (`:607-611`); `_cycle` applies it before the guards (`:2053-2054`). True.
  - "neither excuses a loss": `added` only removes rows the served board does not hold and models `live.models` does not hold (`:594-595`, `:601`), and removes them from the loss counts too (M25), so a loss is judged as before. Held by `tests/unit/test_accepted_additions.py:109` and `:344`. True.
  - "the names an `additions:` entry in `data/accepted-cuts.yaml` lists (D-251)": `parse_accepted_additions` (`:514-531`). The row does not restate the entry's terms (an ADR the log holds, an `until:` at most 30 days out, the schema failing closed; `_check_terms`, `:374-385`); see R35.
  - "the arrivals the night computes on a board `SUBMISSION_BOARDS` names, only while every served row of that board is kept and the new rows are at most half of it (D-253)": `arrivals` (`:629-655`) skips a board unless `served <= now` (`:643`) and `len(now - served) <= len(now) * 0.5` (`:653`, `MAX_SUBMISSION_GAIN`, `:248`); `submission_surfaces` (`:616-626`) fails closed. True, and the "half" is half of the candidate board, as the code reads it.
- **INV-54 against the code** (`:101`). "not new rows, under INV-52's terms: one row a name, a linked name never excusing an unlinked twin, and no arrivals on a board not named or past half new." One row a name: `leaving` counts a model's listed spellings (`:594-595`) and `keys` one row per listed key (`:593`). The twin rule: a linked spelling is removed from the keys an unlinked row may match (`:592-593`). Not named: arrivals are computed for `submission_surfaces()` only. True. Nothing earlier in either row was removed: every prior clause and all 7 and 14 earlier citations stand, so no real guard leaves the register.
- **The cited tests.** All ten exist and are green. Nine prove the refusal they are cited for, each asserting a refusal reason or an exact excused-row count:
  - `test_submission_boards.py:93` (13 of 25, past half: refused), `:99` (a served row lost: arrivals off, 5 of 16 refused), `:106` (a 10-row flood: 9 of 21 refused), `:113` (the declared board beside it: refused), `:156` (a served reprice: the median guard trips at 50%), `:222` (B1: exactly 2 rows excused, no third);
  - `test_accepted_additions.py:78` (one board's additions excuse nothing on the other), `:109` (listing served names excuses no loss), `:344` (M25: 7 of 12 lost still refused).
  - The tenth, `test_accepted_additions.py:83`, is cited under INV-52 but asserts only the board guard's reason (`coding's board would be 6 of 18 rows`); its `_arrive` fixture gives the new models no price, so the surface never ranks them and INV-52's roster guard is never exercised. See M28.
- **The new register test** (`tests/unit/test_security_invariants.py:731-746`). Red at `15e015f` on the old rows (`['INV-52 lacks D-251', 'INV-52 lacks D-253', ...]`), green at `cef08d1`. It checks words in the row, not their meaning; the Tester's L9 and L10 describe its limits. The existing register tests (citations resolve to real tests) are green.
- **M27's disposition: closed.** M27 asked both rows to name D-251's additions (one row a name, out of the loss counts and the median) and D-253's boards (`SUBMISSION_BOARDS`, every served row kept, at most half new), and to cite the five `test_submission_boards.py` tests at `:93`, `:99`, `:106`, `:113`, `:156`. All of that is in `docs/security-invariants.md:99` and `:101`, and the new test keeps both ADRs and both test files in the rows. M28 is a separate gap the closing exposed, not a residue of M27's text.
- **D-255 and the owner rows.** D-255 freezes iOS builds while 1.1.0 (9) is in review and changes no control. The rows mark done what the 2026-11-24 delta and the night recorded. The new watch row (`docs/owner-actions.md:61`) and D-255 (`docs/decisions.md:7135`) named an Apple support case opened 2026-11-24 by its number, and that Apple's mail goes to a mailbox other than the one in the commits. Neither is a credential, and no address is written; the repository is public (`docs/decisions.md:5770`). See R36.
- **Records and commits.** Every commit in `15e015f..cef08d1` is the owner's identity with `GP-Agent: claude-code` and `GP-Task: issue-623`, and no AI attribution. No destructive command in any commit.

### Findings
- BLOCKING: none.
- **M28** (MINOR; test integrity under a refresh guard's invariant) `docs/security-invariants.md:99` cites `tests/unit/test_accepted_additions.py:83` for INV-52, against `src/app/workflows/refresh.py:601`.
  - **What.** No test holds that a ranked model arriving under a name no addition lists still counts toward INV-52's surface growth guard ("fills a surface with models never served") when other names on that surface are listed. The cited test's models are unpriced, so only INV-54's board guard sees them. `test_accepted_additions.py:276` covers only "all listed" and "none listed".
  - **Evidence.** A mutant of `:601` to `gone = ranked[name] - live.models.get(name, frozenset())` (every new ranked model excused once any name is listed) passes all 69 tests in `test_accepted_additions.py` and `test_submission_boards.py`, and leaves the failure set of 1,000+ refresh, board, floor and nightly unit tests unchanged against the unmutated copy. A probe (`_judged(tmp_path, _arrive_ranked(8), {OWN: _names(0, 1)})` must include `coding would be 6 of 18 models`) passes on the real code and fails on the mutant, where only the board reason fires.
  - **Why only MINOR.** The code is correct today, and a ranked model has a row on its surface's own board, so the board guard (INV-54) would still refuse the same flood in the probe. Nothing is exploitable; it is a register row citing a test for a refusal it does not prove.
  - **Remedy.** Add the probe as a test in `tests/unit/test_accepted_additions.py` (8 priced arrivals, 2 listed, the surface's "6 of 18 models" reason asserted) and cite it under INV-52, keeping `:83` under INV-54 where its assertion belongs. A test-only change: it stales the Tester's and this verdict for the deploy gate, so file it for the next delta rather than tonight's.

### PASS (with evidence)
- INV-52 and INV-54 describe `added`, `arrivals` and `submission_surfaces` truthfully and keep every earlier clause and citation (`docs/security-invariants.md:99`, `:101`; `refresh.py:559-613`, `:616-655`, `:2053-2054`).
- Nine of the ten new citations prove their refusal (list above); all 86 tests of the three files are green at `cef08d1`.
- The range changes no product code, guard, gate, route, workflow, hook, lock or secret (`git diff --stat` above).

### Gates passed (delta)
- [x] Secret scan: `make secrets` at `cc363d0`, `no leaks found`; `gitleaks git --log-opts=9ce8ede..cef08d1`, `no leaks found`.
- [x] `make deps` at `cc363d0`, in the worktree's own venv: `No known vulnerabilities found`. The range changes no lock and no `pyproject.toml`.
- [x] `make slopsquat`: `PASS: 20 declared dependency(ies), 0 suspect`. The range adds no import.
- [x] `conformance`: `PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s)`.
- [x] Tests at `cef08d1`: `test_security_invariants.py`, `test_submission_boards.py`, `test_accepted_additions.py`: 86 passed.
- [x] Default-deny preserved: no route, CORS, Host-list, limiter, bound or adapter change.
- [x] Permission matrix: no `.github/`, `.claude/`, `.githooks/`, `Dockerfile` or `fly.toml` change; no destructive command in any commit.
- [x] Prompt-injection hygiene: not applicable; no new reader of fetched text.
- [x] Auth/PII: not applicable (R36 is records hygiene, not PII the product handles).
- [x] SAST: the range adds one test function that reads a committed Markdown file; no subprocess, `eval`, SQL, deserialisation or file write.

### Acceptance criteria evidence (delta)
- #623 (INV-52 names D-251's and D-253's exceptions and cites their tests): `docs/security-invariants.md:99`; `tests/unit/test_security_invariants.py:739-746`.
- #623 (INV-54 the same): `docs/security-invariants.md:101`; `tests/unit/test_security_invariants.py:739-746`.

### Risks queued (delta)
- **R35** (LOW, records) `docs/security-invariants.md:99`, `:101`. The rows are looser than the code in two places. INV-52 states the additions exception without the entry's own terms (an ADR the log holds, `until:` at most 30 days out, the schema failing closed: `refresh.py:374-385`, held by `tests/unit/test_accepted_additions.py:178`, not cited). And "a board `SUBMISSION_BOARDS` names" reads wider than the code, which computes arrivals only on a surface's own board (`refresh.py:616-626`, `:642`). A future change could drop either restriction without contradicting the register. Remedy, with M28's test: add "under a cut's terms (D-221, D-223)" and "a surface's own board", and cite `:178`.
- **R36** (LOW, information hygiene) `docs/owner-actions.md:61`, `docs/decisions.md:7135`. In a public repository, a real Apple support case number beside the name of the provider of the developer account's mailbox, with the owner's name in every commit, makes a convincing targeted phishing mail (one quoting the real case number) easier to aim at a guessable address. Neither is a credential, and the Apple account is behind Apple's two-factor sign-in. This record leaves the number and the provider out. **Applied** at `e9a1db7` on the branch, before the merge: `docs/owner-actions.md`, `docs/decisions.md` (D-255) and `docs/process-log.md` now say "an Apple support case opened 2026-11-24" and name no mailbox, so main's tree never carries the number. The branch's earlier commits (`cef08d1`, `6e6cad2`) still hold it, and a merge commit brings them into main's history; that is the residue, and no rewrite is owed (Escalate-NOW does not apply: it is not a secret).
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R27, R31-R34. Carried, unchanged: M16, M17, M18, M19, M21, M22.

## Delta 2026-11-25b (#612, TB 4.0 null model_name)

**Reviewer:** Security-Reviewer subagent, dispatched for the deploy delta `fix/issue-612-tb4-null-model-name` owes (#612: a Terminal-Bench 4.0 submission whose `source_filter.model_name` is null). Light mode; `make review-need-branch` printed "product lines changed: 45 · no security signal · review-need: none", so the review is owed only because `make deploy-check` refuses on code changed after the reviewed head `cef08d1`. I ran after the release Tester, whose delta verdict is PASS at `7f9a650` (merged into the branch as `49a8acf`; its L11 closed by its test, L12 and L13 LOW). The profile, `AGENTS.md`, `permission-matrix.md` and `docs/security-baseline.md` were read at the worktree's base; the range changes none of them.
**Independent:** yes. I wrote none of the range's code, tests or records. The record's frontmatter keeps `seat: independent`.
**Range:** `cef08d14da6b1ab6b91efa913038d9514a6da740..7f9a650647fb98e1bb722bd641901a3abc85ba83`. `main`'s merge of #630 (`2e90692`: the 2026-11-25 verdicts and R36's record edits; records only), then #612's four commits. `1ec3a78` adds the red tests (`tests/unit/test_terminalbench_4.py:96-121`) and changes the live TB 4.0 contract (`tests/integration/test_scores_contract.py:36-45`). `c08eeb2` is the fix, three lines in `src/app/clients/terminalbench.py:104-106`. `8930261` is the process-log entry. `7f9a650` is the Tester's test (`tests/unit/test_terminalbench_4.py:124-134`). `git diff --stat cef08d1..7f9a650` over `.github`, `.githooks`, `.claude`, `scripts`, `Makefile`, `conformance`, `pyproject.toml`, `requirements`, `.deps-accept`, `Dockerfile`, `fly.toml`, `deploy`, `ios`, `data` and `docs/project-brief.md`: empty. The only product file is the client.
**Reviewed head:** 7f9a650647fb98e1bb722bd641901a3abc85ba83. I added no test or code, so nothing follows it on my branch but the Tester's merge and this record.
**Risk tier:** LOW by the brief (no HIGH path declared). Read at MEDIUM depth because the fix turns one more upstream string into a stored `raw_name`, with a differential probe of the label against `model_name`. No auth, PII, payment or migration path, so the §11 trigger does not fire.
**Seat:** `seat: independent`, one seat (D-174). The worktree `review/security-delta-612` at `49a8acf` under `$TMPDIR`; `make deps` built its own `.venv`, and the tests and probes ran with the main clone's `.venv` interpreter and `PYTHONPATH` set to the worktree's `src`; `app.__file__` resolves into the worktree. No edit in the main checkout; nothing on Fly, launchd or GitHub; nothing pushed, deployed or merged.

**Verdict of this round:** PASS. BLOCKING 0 · MINOR 0 new · risks queued 1 new (R37, LOW, not introduced by this range). The label grants no capability a crafted `model_name` did not already have: it is read from the same submission file, under the same publisher's merge, and from the moment it is assigned to `model` it takes exactly the path a `model_name` takes.

- **The fix** (`src/app/clients/terminalbench.py:104-106`). The label is read only when `model_name` is `None` (null or absent; the Tester's L12), only from a dict, and the result passes the same check as a `model_name` (`:108`: a non-blank `str`, else the file is skipped and counted). A blank `model_name` is not replaced (`tests/unit/test_terminalbench_4.py:124-134`); a missing, empty, blank, non-string or non-dict label skips the file (`:113-121`). The row is built from the same variable (`raw_name=model.strip()`, `:119`), so no second spelling enters the row.
- **Differential probe: label against `model_name`.** For seven hostile or spoofing strings (`Claude Opus 5.5`, `anthropic/claude-opus-5-5`, an HTML and URL payload, 5,000 characters, a right-to-left override, `DeepSeek V4.1 Flash 1017`, a name wrapped in newlines and tabs), a file naming the model by `model_name`, by a label beside a null `model_name`, and by a label with the key absent parse to identical `(rows, skipped)`. Every later stage reads only `raw_name`, so equality at the parser is equality downstream:
  - store: `src/app/workflows/ingest.py:125`, `:134-139` (bound parameters, effort re-inferred from the name);
  - identity: `derive_identity` (`src/app/workflows/registry.py:666`) and D-157's threshold, a price AND a score under one derived id (`registry.py:1031-1033`); the terminal surface is priced, so a TB-only label registers no model;
  - served name: `_derived_display` (`registry.py:904-934`) admits a spelling only through `_DISPLAY` (`:725`, 64 characters of a closed ASCII alphabet) that reads back to the same id (`:925`). The HTML payload and the right-to-left override derive no id at all;
  - served payloads: `/v1` ranks serve `m.display` (`src/app/workflows/rank.py:467`); `raw_name` only orders ties (`:446`, `src/app/workflows/standings.py:90`) and is never a served field; `/health`'s unmatched list cuts each name (`src/app/workflows/build.py:417`);
  - refresh guards: D-253's arrivals on `terminalbench_4` (`src/app/workflows/refresh.py:629-655`) key on the row's name and count unlinked keys, and judge the board at most half new (`:248`, `MAX_SUBMISSION_GAIN`). They read a label-named row as any other.
- **Flood.** The client refuses more than 250 listed files (`terminalbench.py:37`, `:60`), and each file yields at most one row (`:159`). A probe of 250 label-only files gives 250 rows and 0 skipped, the same ceiling 250 `model_name` files reach. What the fix changes is that a file the parser used to skip now counts: today one file (the issue's), and D-253's half-new bound still applies to the board.
- **Spoofing.** A label equal to another model's spelling merges with that model's key (`:159`), and the better score is kept. A `model_name` could already do this, and the probe above shows the two are equal; the upstream publisher's merge is the trust boundary for both. The Tester's L13 (a presentation-string label that no alias derives arrives unlinked) is a coverage note, not a security one: an unlinked row serves nothing.
- **The contract change** (`tests/integration/test_scores_contract.py:36-45`). A correct narrowing, not a weakened control. `skipped` counts both an unreadable file and a model's weaker rerun (`terminalbench.py:156-163`); the board keeps one row per model, agent and effort by design (`tests/unit/test_terminalbench_4.py:87`). So `skipped == 0` failed on upstream's 21 regrades, not on a parser gap. The new assertion parses every file alone and fails on any file the parser cannot read, which is the property the old line meant; the score bound and the 10-row floor stay. The test is network-gated (`RUN_CONTRACT_TESTS=1`), and `docs/security-invariants.md` and `docs/security-baseline.md` cite neither changed test file, so no security-invariant test was modified.
- **Records and commits.** Every commit in `1ec3a78..7f9a650` is the owner's identity with `GP-Agent: claude-code` and `GP-Task: issue-612`, and no AI attribution. No destructive command in any commit.

### Findings
- BLOCKING: none.
- MINOR: none new.

### PASS (with evidence)
- A label reaches a row only under the conditions a `model_name` does, and then takes its path exactly (`terminalbench.py:104-108`, `:119`; the differential probe above).
- No served name can carry a label's text unless it is a bounded `_DISPLAY` spelling of the derived id (`registry.py:725`, `:925`).
- The board's size stays bounded by the client's 250 files and D-253's half-new rule (`terminalbench.py:60`; `refresh.py:248`, `:653`).
- The range changes no deploy gate, guard, route, workflow, hook, lock or secret (`git diff --stat` above).

### Gates passed (delta)
- [x] Secret scan: `make secrets` at `49a8acf`, `no leaks found`; `gitleaks git --log-opts=cef08d1..7f9a650`, `no leaks found`.
- [x] `make deps` at `49a8acf`, in the worktree's own venv: `No known vulnerabilities found`. The range changes no lock and no `pyproject.toml`.
- [x] `make slopsquat`: `PASS: 20 declared dependency(ies), 0 suspect`. The range adds one standard-library import (`json`, in a test).
- [x] `conformance`: `PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s)`.
- [x] Tests at `49a8acf`: `test_terminalbench_4.py`, `test_display_names.py`, `test_submission_boards.py`: 91 passed.
- [x] Default-deny preserved: no route, CORS, Host-list, limiter, bound or adapter change; the client's host and path checks (`terminalbench.py:74-86`) are unchanged.
- [x] Permission matrix: no `.github/`, `.claude/`, `.githooks/`, `Dockerfile` or `fly.toml` change; no destructive command in any commit.
- [x] Prompt-injection hygiene: the label is untrusted text and is treated as data. It reaches no log format, shell, SQL text or LLM prompt; a served name is only a `_DISPLAY` spelling.
- [x] Auth/PII: not applicable.
- [x] SAST: three lines of dict reads; no subprocess, `eval`, SQL text, deserialisation beyond the existing bounded `json.loads`, or file write.

### Acceptance criteria evidence (delta)
- #612 (a submission with a null `model_name` is named by its display label): `src/app/clients/terminalbench.py:104-106`; `tests/unit/test_terminalbench_4.py:96-110`.
- #612 (no usable label: still skipped and counted): `tests/unit/test_terminalbench_4.py:113-121`.
- #612 (a blank `model_name` is not replaced): `tests/unit/test_terminalbench_4.py:124-134`.
- #612 (every live file parses): `tests/integration/test_scores_contract.py:43-45`.

### Risks queued (delta)
- **R37** (LOW, hygiene; not introduced by this range) `src/app/workflows/registry.py:930`. When no source spelling passes `_DISPLAY`, a derived model is served under its id, and a derived id has a closed alphabet but no length bound: a 5,000-character name derives a 5,000-character id. It is reachable only through D-157's threshold, a price source listing the same id beside a score, so no score board alone (TB 4.0's labels included) can reach it, and the label adds no way in. Remedy, if wanted: refuse a derived id longer than `_DISPLAY`'s 64 characters in `_derive`, with a test.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R27, R31-R36. Carried, unchanged: M16, M17, M18, M19, M21, M22, M28.

## Delta 2026-11-26 (#633, D-256 plan table frozen) (7f9a650..1371c89)

**Reviewer:** Security-Reviewer subagent, dispatched for the deploy delta `fix/issue-633-table-frozen` owes (#633, D-256: the subscription plan table and its rosters are frozen). Light mode; the review is owed because `make deploy-check` refuses on code changed after the reviewed head `7f9a650`. I ran after the release Tester, whose delta verdict is PASS (`ef606d5`, merged into the branch as `1371c89`). The profile, `AGENTS.md`, `permission-matrix.md` and `docs/security-baseline.md` were read at the worktree's base; the range changes `AGENTS.md` only by adding D-256's data rule (`AGENTS.md:17`), which grants no permission.
**Independent:** yes. I wrote none of the range's code, tests or records. The record's frontmatter keeps `seat: independent`.
**Range:** `7f9a650647fb98e1bb722bd641901a3abc85ba83..1371c897f06031a741fa866b09da70f8c9a3a265`. `main`'s merge of #632 (`bc15177`: the 2026-11-25b verdicts, records only), then #633's commits: `ea2e81e` D-256 (`docs/decisions.md:7154`); `79825e6` the red tests (`tests/unit/test_plans_frozen.py`); `352b994` the fix (`src/app/workflows/plans.py`, `rosters.py`, `schema.py`, `recommend.py`, `data/plans.yaml:65`, `data/rosters.yaml:37`, `docs/prd.md:262-265`, `AGENTS.md:17`, `docs/process-log.md`); `683cfc1` the Tester's test (`tests/unit/test_plans_frozen.py:138-146`); `ef606d5` and `1371c89` the Tester's verdict and its merge. `git diff --stat 7f9a650..1371c89` over `.github`, `.githooks`, `.claude`, `scripts`, `Makefile`, `conformance`, `pyproject.toml`, `requirements`, `.deps-accept`, `Dockerfile`, `fly.toml`, `deploy`, `ios`, `docs/project-brief.md`, `docs/security-invariants.md` and `docs/watchlist.md`: empty.
Reviewed head (full): 1371c897f06031a741fa866b09da70f8c9a3a265
**Reviewed head:** 1371c897f06031a741fa866b09da70f8c9a3a265. I added no test or code, so nothing follows it on my branch but this record.
**Risk tier:** LOW by the brief (no HIGH path declared). Read at MEDIUM depth because the range lets a data file an agent can write switch a CI check's failure off, and adds a schema migration. The column is an operator date, not auth, PII or payment data, and the migration is additive, so the §11 senior-review trigger does not fire.
**Seat:** `seat: independent`, one seat (D-174). The worktree `review/633-table-frozen-security` at `1371c89` under the scratchpad; `make install` built its own `.venv`, and every test and probe ran with it, `app.__file__` resolving into the worktree. The probes ran on a copy of the seat's `advisor.db` under the scratchpad. No edit in the main checkout; nothing on Fly, launchd or GitHub; nothing pushed, deployed or merged.

**Verdict of this round:** MINOR. BLOCKING 0 · MINOR 1 new (M29, a records gap: a relaxed control with no watch-list row) · risks queued 1 new (R38, LOW). Nothing in the range blocks the deploy: it changes no `/v1` route, deploy gate, refresh guard, serving bound, CI file, hook, lock or secret, and no plan reaches the public artifact.

- **What the flag can switch off** (`src/app/workflows/plans.py:45-57`, `:323-332`; `src/app/workflows/rosters.py:26`, `:119`, `:215-224`). `frozen_on` is read by exactly two parsers, `parse_plans_doc` (`plans.py:181`) and `parse_rosters` (`rosters.py:119`); `grep -rn` over `src`, `scripts` and `conformance` finds no other reader of `frozen`, `frozen_on` or `FREEZE_ADR`. Its only effect on a check is the early `return 0` in the two `--check-staleness` CLIs, the steps `.github/workflows/contract-tests.yml:91` and `:95` run. It does not touch the subscription answer's own staleness notices: `src/app/workflows/subscribe.py:308-312` still says a stale plan row's price may have changed, and the roster notices after `:314` are unchanged, so the operator CLI keeps both the per-row notice and the new frozen line. No refresh guard, deploy gate, `/v1` bound or review route reads either YAML's top level. The bound is the code, not a hand-kept list: a second data file gains the switch only by a code change that calls `frozen_on`.
- **Parsing the flag** (`plans.py:45-57`). The document comes through `safe_load_bounded` (`plans.py:155`), so YAML tags cannot construct objects. Probe on `data/plans.yaml` with the value replaced: `2026-11-25`, `'2026-11-25'`, `!!timestamp 2026-11-25` and an anchor parse to `2026-11-25`; `null`, `~`, a list, a mapping, a datetime, `!!python/object/apply:os.system [...]`, full-width digits (`\d` matches them, `date.fromisoformat` then refuses), a trailing `\n` (`fullmatch`, not `match`) and `2026-02-30` all raise `SourceError`, so the CLIs exit 2 (`plans.py:326-328`) and the ingest fails the plan source loudly. A duplicate `frozen:` key takes the last value and is validated the same way. The stored value is always `date.isoformat()`'s ASCII. The red tests hold five refused shapes (`tests/unit/test_plans_frozen.py:84-87`). See R38 for what is accepted.
- **The column and the public artifact** (`src/app/workflows/schema.py:100`, `:180`; `src/app/workflows/public.py:44-47`). Derived from the probe's frozen database, the public artifact has 0 `plans` and 0 `plan_models` rows (`derive` removed 10 and 22) and keeps `plan_config` as before: `(1, 30, None, 10.0, 25.0, '2026-11-25')`. That table already shipped the window and the owner's caps; the new field is the freeze date, no vendor's data, and no `/v1` route, `/health` or the startup probe reads `plan_config` (`grep -rn plan_config src/app/adapter`: none; the probe at `src/app/adapter/main.py:495-512` reads only `scores` and `pricing`). `test_public_artifact.py::test_the_public_artifact_carries_no_vendor_plan` (`tests/unit/test_public_artifact.py:195`) still holds the plan tables out.
- **The migration** (`schema.py:180`). One `ALTER TABLE plan_config ADD COLUMN frozen_on TEXT`, nullable with no default, applied by `migrate`'s savepoint (`schema.py:266-290`) and only on `connect`. On a copy of the seat's `advisor.db` (columns before: no `frozen_on`), `connect` added it and kept the row (`frozen_on` NULL until the next ingest writes `2026-11-25`). `_validate_migration_input` counts it as migratable (`schema.py:379-385`), so an older database is migrated, not refused. On `open_readonly` the same old database refuses any write (`attempt to write a readonly database`) and `_say_if_plans_frozen` (`src/app/workflows/recommend.py:752-758`) checks `PRAGMA table_info` first and prints nothing, so a pre-migration artifact still answers (`tests/unit/test_plans_frozen.py:124-135`). No `DROP` outside the test's temporary database.
- **The stderr line** (`recommend.py:752-758`, `:794`). It prints only on `--subscription`, before the answer, to `sys.stderr`; stdout stays one JSON document (`tests/unit/test_plans_frozen.py:138-146`, the Tester's). The text it prints comes from a column ingest writes only through `frozen_on`'s validation; a hand-made database could put other text there, but that is the operator's own file read by the operator's own CLI, and the value reaches no log format, shell, SQL text, HTML or LLM prompt.
- **Records and commits.** Every commit in `bc15177..1371c89` is the owner's identity with `GP-Agent: claude-code` and a `GP-Task:` trailer, and no AI attribution. No destructive command in any commit. No secret or PII: the YAML lines are a date and a comment, the ADR names no person but the owner's role.

### Findings
- BLOCKING: none.
- **M29** (MINOR; records, a relaxed control with no watch-list row) `docs/decisions.md:7160-7163` (D-256 clause 1) and `docs/prd.md:262-265` (REQ-SUB-004 superseded) against `docs/watchlist.md:46-54`. D-256 relaxes a control to zero: the weekly `plan-staleness` job (`.github/workflows/contract-tests.yml:91`, `:95`) stops failing on a stale plan table or roster, by a data flag rather than a workflow edit. `docs/watchlist.md:10-13` says a removed or relaxed control gets a row, and `.claude/skills/log-decision/SKILL.md:30` (rule 7) says the ADR that relaxes one appends it; the range adds none, so the register no longer lists every control the project has switched off, and the one fact that brings it back (D-256's "Revisit when: plans are to be shown to users") lives only in the ADR. Not exploitable: no user sees a plan and the operator CLI still marks every subscription answer not current. Remedy: one row, `D-256 | REQ-SUB-004's weekly staleness job failed on a plan or roster row past its 30-day window | Relaxed by the owner's ruling on #633: no user sees a plan, so the tables are frozen and the check only warns while they carry frozen: | 2026-11-25 | 0 | 0 | 1: a plan is to be shown to users, or the frozen: switch is read by a check other than the two staleness CLIs`, in the PR that carries this record or the next one.

### PASS (with evidence)
- The switch is bounded to the two staleness CLIs' exit codes (`plans.py:323-332`, `rosters.py:215-224`) and has no other reader in `src`, `scripts` or `conformance`.
- An unfrozen table still fails when stale (`tests/unit/test_plans_frozen.py:77-80`), and a malformed flag exits 2, never 0 (`:84-87`; the probe above).
- No plan reaches the public artifact; the new column is an ISO date on a table no served path reads (`public.py:44-47`; the probe above).
- The migration is additive and a read-only or older artifact is read, never written or refused (`schema.py:180`, `:379-385`; `recommend.py:754-755`).

### Gates passed (delta)
- [x] Secret scan: `make secrets` at `1371c89`, `no leaks found`; `gitleaks git --log-opts=7f9a650..1371c89`, `no leaks found`.
- [x] `make deps` at `1371c89`, in the seat's own venv: `No known vulnerabilities found`. The range changes no lock and no `pyproject.toml`.
- [x] `make slopsquat`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. The range adds standard-library imports only (`sys` in `recommend.py`, `json` and `sqlite3` in the test) and one first-party import (`rosters.py:26`).
- [x] `conformance`: `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s) [graded against this repository's workflows]`.
- [x] Tests at `1371c89`: `test_plans_frozen.py`, `test_plans_staleness.py`, `test_public_artifact.py`: 51 passed (the coverage floor is not met by a three-file run, as expected).
- [x] Default-deny preserved: no route, CORS, Host-list, limiter, bound or adapter change.
- [x] Permission matrix: no `.github/`, `.claude/`, `.githooks/`, `Dockerfile` or `fly.toml` change; no destructive command in any commit. The CI job goes green by the data flag, not by a workflow edit.
- [x] Prompt-injection hygiene: the flag is parsed as data, through the bounded safe loader, and reaches no prompt.
- [x] Auth/PII: not applicable.
- [x] SAST: one regex `fullmatch`, one `fromisoformat`, two parameterised SQL statements (`plans.py:204-206`, `recommend.py:756`) and one `PRAGMA table_info` on a fixed table name; no subprocess, `eval`, deserialisation beyond the existing safe loader, or file write.

### Acceptance criteria evidence (delta)
- D-256 clause 1 (a frozen table warns and exits 0): `src/app/workflows/plans.py:329-332`, `src/app/workflows/rosters.py:221-224`; `tests/unit/test_plans_frozen.py:67-74`, `:90-94` (the shipped files).
- D-256 clause 1 (a table without the flag is checked as before): `tests/unit/test_plans_frozen.py:77-80`.
- D-256 clause 1 (a malformed flag is refused): `src/app/workflows/plans.py:57`; `tests/unit/test_plans_frozen.py:84-87`.
- D-256 clause 2 (the stderr line first, stdout JSON intact): `src/app/workflows/recommend.py:752-758`, `:794`; `tests/unit/test_plans_frozen.py:105-109`, `:138-146`.
- D-256 rationale (no plan in the public artifact): `src/app/workflows/public.py:44-47`; `tests/unit/test_public_artifact.py:195`.

### Risks queued (delta)
- **R38** (LOW, control hygiene) `src/app/workflows/plans.py:50-56`. Any well-formed date freezes the table, a future one (`2099-01-01`) or `0001-01-01` included, and the freeze has no end: once the line is in the YAML, the staleness check never fails again until someone deletes it. D-256 intends a permanent freeze, and the switch reaches only the two CLIs, so this is not a defect today. Remedy, if wanted: refuse a `frozen:` date after `--today` in both CLIs, with a test, so a typo cannot freeze a table that was never verified on that day.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R27, R31-R37. Carried, unchanged: M16, M17, M18, M19, M21, M22, M28.

## Delta 2026-11-26b (#639, D-257 lighter process) (1371c89..4a6b9b4)

**Reviewer:** Security-Reviewer subagent, dispatched by `make review-need-branch` (a policy edit of `scripts/deploy_gate.py` and `scripts/brief_fields.py`) for #639 (PR #640, D-257: the owner's ruling to lighten the process). Light mode. I ran after the release Tester, whose delta verdict is PASS with LOW L17-L19 (`4a6b9b4`). The profile, `AGENTS.md`, `permission-matrix.md` and `docs/security-baseline.md` were read at `main` (`ac6d905`), not from the range, which edits `AGENTS.md` and `.agents/rules/`.
**Independent:** yes. I wrote none of the range's code, tests or records. The record's frontmatter keeps `seat: independent`. The per-change verdict is `docs/reviews/enhancement-issue-639-process-light-security.md`; its M1-M4 and R1-R2 are M30-M33 and R39-R40 here.
**Range:** `1371c897f06031a741fa866b09da70f8c9a3a265..4a6b9b48324ffbf95da252141a447a3a0a11559d`. `main`'s merge of #638 (`ac6d905`: the 2026-11-26 verdict and M29's watch-list row, records only), then #639's commits: `8da2f0b` D-257 and the plan (`docs/decisions.md:7185`); `2a22cbc`, `b4c6c5f` the red tests; `99a9cb5` the deploy gate (`scripts/deploy_gate.py:187`, `:263`, `:274-346`, `:365-387`) and `brief_fields.py`'s field doc; `e4af737` `later` (`scripts/wave_check.py:83-117`, `:1365`; `scripts/pr_check.py:197-215`; `docs/later.md`); `dcea4bc` the rule text (`AGENTS.md`, `.agents/rules/issues.md`, `practices.md`, `docs/watchlist.md`, `docs/project-brief.md:112`); `10fe73e`, `4a6b9b4` the Tester's tests and verdict. `git diff --stat 1371c89..4a6b9b4` over `src`, `ios`, `data`, `Dockerfile`, `fly.toml`, `pyproject.toml`, `requirements`, `.deps-accept`, `.github`, `.claude`, `.githooks`, `permission-matrix.md`, `Makefile` and `conformance`: empty.
Reviewed head (full): 4a6b9b48324ffbf95da252141a447a3a0a11559d
**Reviewed head:** 4a6b9b48324ffbf95da252141a447a3a0a11559d. I added no test or code, so nothing follows it on my branch but this record and the per-change verdict.
**Risk tier:** LOW by the brief (no HIGH path declared). Read at MEDIUM depth because the range relaxes the deploy gate itself: it decides which changes re-open the two deploy verdicts. No auth, PII, payment or migration path, so the §11 senior-review trigger does not fire.
**Seat:** `seat: independent`, one seat (D-174). The worktree `review/639-process-light-security` at `4a6b9b4` under the scratchpad, its own `.venv`; probes ran in throwaway repositories under pytest's `tmp_path`, with the d257 test harness and a fake `gh` that reports CI red. The probe file was removed before this commit. No edit in the main checkout; nothing on Fly, launchd or GitHub; nothing pushed, deployed or merged.

**Verdict of this round:** MINOR. BLOCKING 0 · MINOR 4 new (M30-M33) · M29 closed · risks queued 2 new (R39, R40, LOW). Nothing in the range blocks the deploy, and nothing in it lets user-facing code deploy unreviewed. Until `main` carries the brief's line, `policy_invariant_tests` returns None at this tree (probed: `None`, bases `['ac6d905…']`), so every test is still code; the relaxation takes effect only after #640 merges.

- **What re-opens a verdict** (`scripts/deploy_gate.py:365-387`). The derived invariants are matched BEFORE `is_deploy_record`, so the register is code although it sits in `docs/`, and each cited test is code; a policy-module test stays code (`_POLICY_TEST`); everything that is not a record or a test path falls through to code. Every file `.dockerignore` admits to the image (`Dockerfile`, `pyproject.toml`, both locks, `src`) is code. `git ls-files` against `TEST_PATH`, outside `tests/`, `conformance/` and the tooling dirs: only `ios/EngineTests/` and `ios/UITests/`, both test targets; nothing in `src/` or `data/`. The register at this tree cites 68 files (2 `conformance/`, 7 `ios/EngineTests/`, 59 `tests/unit/`).
- **Base pinning** (`:321-346`). Each base's register is named by that base's brief and read at that base through `verified_blob`; their citations join the union, so a register edit that drops a citation leaves the cited test code (`tests/unit/test_deploy_gate_d257.py:127-132`). An unreadable or citation-free register at a base returns None (every test code, `:344-345`); a base count that disagrees with the policy roots returns None (`:334-335`); a tree brief without the line returns None. The tree may only add: its register is code, its citations widen the list. The one place the tree steers a relaxation is M30.
- **Traversal and links** (`:308-313`). The tree reader refuses an absolute path, a `..` part and a symlink, then falls back to the entry as a literal code path; base reads go through git objects, not the file system. A citation can only add a spelling (glob metacharacters widen; `..` inside is the Tester's L19).
- **The allow-lists** (`:187`, `:263`). `.language-allow` and `.skill-refs-allow` are read only by `scripts/check_records.py` and `conformance/test-documented-skills.py`; neither ships nor feeds a secret, dependency, guard or deploy check. As records they weaken nothing that guards a user.
- **`later`** (`scripts/wave_check.py:83-117`, `scripts/pr_check.py:209-215`). Exact membership of `<verdict file> <id>` in the normalised first cells of `docs/later.md`, read at the range's end; not loose. It is a key check only, though: see M32. A same-PR edit of `docs/later.md` is acceptable, since the row and the `later` answer both land in the diff the human merges and the finding stays written down; what the gate owes is the severity floor, not a ban on the edit.
- **D-257 keeps the do-not-touch list.** No change to `.github/`, `.claude/`, `.githooks/`, `permission-matrix.md`, the Bash guard, `Makefile`, `conformance/`, the locks or the deploy files; `AGENTS.md` §3 Git authority (draft PRs, merge by a human, no push to `main`, no force push, no `--no-verify`, workflows proposed only), §3.3 red-first, §5 and commit identity are unchanged; the deploy gate still runs on every deploy; secret-scan and dep-audit are untouched; D-257 clause 3 keeps an ADR for a data source and a licence.
- **Records and commits.** All eight commits in `ac6d905..4a6b9b4` carry the owner's identity with `GP-Agent: claude-code` and `GP-Task: #639`, no AI attribution; no destructive command in any diff.

### Findings
- BLOCKING: none.
- **M29's disposition: closed.** `docs/watchlist.md:55` now holds the D-256 row M29 asked for (`e306812`, in `ac6d905`).
- **M30** (MINOR; base-pinned policy) `scripts/deploy_gate.py:376`. Whether the register form is in force is read from the union of the tree's and the bases' lines, so the change under evaluation can turn it on. Probe: a base whose line names `tests/test_tenant_*.py` only; the change edits the brief (a record) to add `docs/notes.md`, a file already at the base that cites one test, then edits `tests/test_app.py`; CI red: `deploy-check PASS`. Without the brief edit the same change is refused (`1 code file(s) changed since`). Not reachable here: `main` has no line today, and once #640 merges every base carries the register form. Not user-visible. Remedy: decide the mode from the bases' lines only, with the probe as its test.
- **M31** (MINOR; test integrity under the register) `scripts/deploy_gate.py:385-386`, `docs/security-invariants.md`. `tests/conftest.py`, `tests/skips.py` (the one place a test may skip), `tests/__init__.py` and the fixtures cited tests read are not cited, so they are records. Probe: a change whose `tests/conftest.py` sets `collect_ignore = ['test_tenant_scope.py']` (the cited test) passes `deploy-check` with CI red. That is D-257's own example, a test-only change weakening an invariant (`d8710b5`), by a side door. It ships nothing by itself; a later `src/` change still re-opens both verdicts. Remedy: cite `tests/conftest.py` and `tests/skips.py` in the register, or derive as code every `conftest.py` and the `tests/` modules a cited test imports.
- **M32** (MINOR; findings accounting) `scripts/wave_check.py:83`, `:112-117`; `scripts/pr_check.py:68`, `:209-215`. `later` is accepted for any id `docs/later.md` holds, a BLOCKING-section `B1` of a fix's verdict included (`pr_check`'s `SECTIONS` reads BLOCKING), and nothing asks the row or the finding to be LOW: a row `fix-issue-9-security.md B1` whose reason reads "MEDIUM, user-visible" passes `later_problem`. Remedy: refuse `later` for a `B<n>` id, and require the row's third cell to start with `LOW`, so the class is stated in writing where a reviewer can contest it.
- **M33** (MINOR; D-257 clause 4) `docs/later.md:11`. The row for this file's R37 (was #631) says "a user would see a long name"; clause 4 makes a finding a user can see at least MEDIUM, and an issue. Latent, but user-visible when it fires. Remedy: drop the row and reopen #631 as MEDIUM, or correct the reason if the name can never reach a screen (`src/app/workflows/registry.py:930`).

### PASS (with evidence)
- An uncited test change deploys and a cited one or a register edit that drops a citation is refused, CI red (`tests/unit/test_deploy_gate_d257.py:113-132`).
- An empty or unreadable base derivation fails closed (`scripts/deploy_gate.py:291-305`, `:344-345`; `tests/unit/test_deploy_gate_d257.py:55-58`, `:135-144`).
- The tree reader refuses traversal and links (`scripts/deploy_gate.py:308-313`; `tests/unit/test_deploy_gate_d257_tester.py`).
- `later` without a row is no disposition (`tests/unit/test_findings_later.py:100-104`).

### Gates passed (delta)
- [x] Secret scan: `make gate` at `dcea4bc` (`gate PASS: check conformance falsify secrets deps slopsquat`); `gitleaks git --log-opts=ac6d905..4a6b9b4` here: `no leaks found`.
- [x] `make deps`: green inside that gate; the range changes no lock and no `pyproject.toml`.
- [x] `make slopsquat`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`; standard-library imports only.
- [x] `conformance`: green inside that gate; PR #640's CI green (secret-scan, dep-audit, install-and-governance, test on py3.12 and py3.14).
- [x] Tests at `4a6b9b4`: `test_deploy_gate_d257.py`, `test_deploy_gate_d257_tester.py`, `test_findings_later.py`, `test_security_invariants.py`: 50 passed (the coverage floor is not met by a four-file run, as expected).
- [x] Default-deny preserved: no route, CORS, Host list, limiter, bound or adapter change; the derivation fails closed at every base (M30 aside, unreachable here).
- [x] Permission matrix: no `.github/`, `.claude/`, `.githooks/`, `Dockerfile` or `fly.toml` change; no destructive command.
- [x] Prompt-injection hygiene: no LLM or fetched content; the register is parsed by one regex as data, and policy is read at the bases.
- [x] Auth/PII: not applicable.
- [x] SAST: no subprocess, `eval` or deserialisation added beyond one `git show` with list argv through `pr_check`'s existing `git()` helper.

### Acceptance criteria evidence (delta)
- D-257 clause 2 (an uncited test re-opens no verdict): `scripts/deploy_gate.py:385-386`; `tests/unit/test_deploy_gate_d257.py:60-63`, `:113-117`.
- D-257 clause 2 (the register and its citations stay code, a citation cannot be dropped): `scripts/deploy_gate.py:337-346`, `:376-378`; `tests/unit/test_deploy_gate_d257.py:66-69`, `:120-132`.
- D-257 clause 2 (fails closed): `scripts/deploy_gate.py:291-305`, `:344-345`; `tests/unit/test_deploy_gate_d257.py:55-58`, `:135-144`.
- D-257 clause 2 (the allow-lists are records): `scripts/deploy_gate.py:187`, `:263`; `tests/unit/test_deploy_gate_d257.py:79-82`.
- D-257 clause 4 (`later` only for a row the file holds): `scripts/wave_check.py:112-117`, `scripts/pr_check.py:209-215`; `tests/unit/test_findings_later.py:94-104`.

### Risks queued (delta)
- **R39** (LOW, rule text) `AGENTS.md:92`. "never docs, tests or records" reads as if a cited test or a register edit owed no review, while the deploy gate refuses one until a delta closes it. The gate decides, so nothing deploys unreviewed. Remedy: "except the register and the tests it cites".
- **R40** (LOW, findings accounting) `docs/later.md:3-7`. A row leaves the file "when its fix merges, or when the owner promotes it", and no check says which; a deleted row closes a finding with neither a fix nor an issue. Git keeps the row.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R27, R31-R38 (R37 now a `docs/later.md` row; see M33). Carried, unchanged: M16, M17, M18, M19, M21, M22, M28 (now a `docs/later.md` row).

## Re-verify 2026-11-26c (M30-M33) (e48a644..9470d68)

**Reviewer:** Security-Reviewer subagent, the same seat as "Delta 2026-11-26b", re-verifying its own M30-M33 and R39 after the author's fixes on #639. Light mode. I ran after the release Tester's delta 2026-11-26c (`9470d68`, PASS, LOW L20 and L21). Policy was read at `main` (`ac6d905`) as before.
**Independent:** yes. I wrote none of the fixes or tests. The record's frontmatter keeps `seat: independent`. The per-change verdict's round 2 is in `docs/reviews/enhancement-issue-639-process-light-security.md`; its R3 and R4 are R41 and R42 here.
**Range:** `e48a644b5ff7232d5a2bcd145c8454716a69888f..9470d683b1c0a34a4d924c72a3f96dbedc1732c5`: `02f8743` (the 2026-11-26b verdicts merged), `81b680c`, `564de79` the red tests (`tests/unit/test_d257_security_findings.py`), `3696a97`, `7387efc` the fixes (`scripts/deploy_gate.py:193`, `:295-326`, `:377-389`, `:429-431`; `scripts/wave_check.py:91-121`; `docs/later.md`; `AGENTS.md:92`; D-257 clause 4), `81c5894`, `9470d68` the Tester's tests and verdict. No change to `src`, `ios`, `data`, `Dockerfile`, `fly.toml`, `pyproject.toml`, `requirements`, `.github`, `.claude`, `.githooks` or `conformance`.
Reviewed head (full): 9470d683b1c0a34a4d924c72a3f96dbedc1732c5
**Reviewed head:** 9470d683b1c0a34a4d924c72a3f96dbedc1732c5. I added no test or code; nothing follows it on my branch but this record and the per-change verdict.
**Seat:** the worktree `review/639-process-light-security`, fast-forwarded to `9470d68`, its own `.venv`; probes in throwaway repositories under pytest's `tmp_path`, CI faked red, the probe file deleted before the commit.

**Verdict of this round:** PASS. BLOCKING 0 · M30, M31, M32, M33 closed · R39 closed · R40 now a `docs/later.md` row · risks queued 2 new (R41, R42, LOW). Nothing in the range blocks the deploy.

- **M30 -- closed.** `scripts/deploy_gate.py:377-389`: the register form is in force only when every protected base names a register (`:382`); otherwise register entries are dropped before expansion. The round-1 probe (glob-only base, brief-only edit naming an existing `.md`, uncited test edited, CI red) is now refused. Test: `tests/unit/test_d257_security_findings.py:23`. Residual: with mixed bases the form is off and cited tests fall back to test-and-CI; unreachable here, since this project's only pre-#640 base has no line (None, every test code).
- **M31 -- closed.** `TEST_FILE` (`:193`, `:431`) keeps every test-path file that is not a test file (`conftest.py`, `tests/skips.py`, `__init__.py`, helpers, fixtures, Swift helpers) as code; `_with_imports` (`:295-326`) keeps, transitively and per base, every `tests/` module a cited Python test imports (real register: 68 cited, 71 derived, adding `tests/unit/test_build.py`, `tests/conftest.py`, `tests/unit/test_review_need_base_policy.py`). The round-1 `collect_ignore` probe is now refused. Tests: `tests/unit/test_d257_security_findings.py:45`, `:49`, `:71`.
- **M32 -- closed.** `scripts/wave_check.py:101` (a row counts only when its reason starts `LOW`), `:116` (a `B` id is never `later`). Probes: `B1` with a LOW row, an `M1` "MEDIUM, user-visible" row, and a row with `LOW` in its middle cell and `MEDIUM` as its reason are refused; "LOW: fine" is accepted. Tests: `:59`, `:64`.
- **M33 -- closed.** The R37 row is out of `docs/later.md`; D-257 clause 4 names #631 as user-visible; `gh issue view 631`: OPEN, `bug`, `severity:medium`.
- **R39 -- closed.** `AGENTS.md:92`: "never docs, records, or a test `docs/security-invariants.md` does not cite".
- **The Tester's L20: acceptable as a `docs/later.md` row, not owed now.** Probed: a cited test importing `from . import test_app` leaves `tests/test_app.py` a record (passes with CI red), so the unfollowed forms fail open. Today no cited test or module it imports reaches a `test_*` module that way: in all of `tests/`, `from . import test_*` occurs only at `tests/unit/test_prd_citations_places_and_helpers.py:10` and `tests/unit/test_nightly_notice_580.py:92`, neither cited nor imported by a cited test, and `from tests import conftest, skips` names files `TEST_FILE` keeps code. Making L20 live takes a new import in a cited test or a new citation, and each is a code change that re-opens the verdicts. L21 only adds a junk spelling to the code list: harmless.

### Risks queued (re-verify)
- **R41** (LOW, accepted by D-257's mitigation) An uncited test file still runs in the cited tests' process: its module-level code can patch an object a cited test uses, and every `*Tests.swift` file of `ios/EngineTests` shares a module with the cited Swift tests. A test-only change can still quiet a cited test that way with no delta; it ships nothing, and the `src/` change that would break the invariant re-opens both verdicts. D-257 clause 7's count is where an escape would show.
- **R42** (LOW, accounting) `scripts/wave_check.py:101`: `upper().startswith("LOW")` also accepts "lower ...", "low-ish but MEDIUM" (probed). The reason is the author's own statement and sits in the diff the owner merges. Remedy, if wanted: `LOW\b`.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R27, R31-R38 (R37 is #631 again, MEDIUM), R40 (a `docs/later.md` row). Carried, unchanged: M16, M17, M18, M19, M21, M22, M28.

### Gates (re-verify)
- [x] Tests at `9470d68`: `test_d257_security_findings.py`, `test_deploy_gate_d257.py`, `test_deploy_gate_d257_tester.py`, `test_findings_later.py`, `test_security_invariants.py`: 67 passed.
- [x] No dependency or lock change; the one new import is the standard library's `PurePosixPath`. No workflow, hook or `.claude/` change.

## Delta 2026-12-12 (#642 D-258, #641 bundle) (9470d68..cb66052)

**Reviewer:** Security-Reviewer subagent (`.claude/agents/Security-Reviewer.md`), the release seat for the deploy delta, light mode (D-257). I ran after the release Tester's delta 2026-12-12 (`d2d357d`, PASS, merged as `cb66052`), on its head. Policy was read at the merge base with `main` (`f067851`), as `make deploy-check` reads it.
**Independent:** yes. I wrote none of this range's code, tests, ADR, lock edit, bundle or records, and none of its earlier verdicts (the per-change review of #642 and the bundle review were other seats). The record's frontmatter keeps `seat: independent`.
**Range:** `9470d683b1c0a34a4d924c72a3f96dbedc1732c5..cb66052c1119d8ce11055fc3a59b2fca00142366`, 37 commits, 44 files: #643 merged to `main` as `f067851` (#642, D-258 as amended 2026-12-11, `docs/decisions.md:7233`; seven red/green pairs; the per-change review's fixes `304be20`/`91c954a`; filelock 4.3.0 in `requirements/dev.lock`, `e46b6a3`, #644), the owner's apply commit `e824dc4` of the D-257 `.claude/` bundle, `main` merged into #641 at `b472dd5`, and the release Tester's `d2d357d` (`tests/unit/test_score_only_tester_642.py`) and verdict (`9bc2ac6`, `985ed5f`). Code the deploy gate counts: 22 files (`make deploy-check` before this record: "22 code file(s) changed since" `9470d68`). No change to `.github/`, `.githooks/`, `Dockerfile`, `fly.toml`, `pyproject.toml`, `scripts/`, `conformance/`, `ios/`, `data/`, the serve, build or ingest locks, or `docs/security-invariants.md`.
Reviewed head (full): cb66052c1119d8ce11055fc3a59b2fca00142366
**Reviewed head:** cb66052c1119d8ce11055fc3a59b2fca00142366. I added no test or code; nothing follows it on my branch but this record.
**Risk tier:** MEDIUM. The brief declares no HIGH path (`docs/project-brief.md:110`); the range adds two parsers of upstream input, a new way for one board alone to mint a served model, and a relaxation of the board guards. No auth, PII, payment or migration path (the two tables are additive `CREATE TABLE IF NOT EXISTS`), so the section 11 senior-review trigger does not fire.
**Seat:** the worktree `review/641-security` at `cb66052`, under the session scratchpad, its own `.venv` (`make install` from the locks); the gitignored `advisor.db` copied in. Probes ran in-process against `:memory:` databases with the seat's `src` (checked `app.__file__`), from scripts kept outside the worktree. I made no network call except PyPI's JSON API for the lock check, and did not touch the main checkout (I read its gitignored `build/owner-bundle/f1c3580985c1.patch` to compare bytes, nothing more), the hosted engine, launchd or GitHub.

**Verdict of this round:** MINOR. BLOCKING 0 · MINOR 1 new (M34) · the per-change review's M2 and M3 closed, its M1 half closed (M34) · risks queued 2 new (R43, R44, LOW). Nothing in the range blocks the deploy.

### The #641 bundle
- **Byte-identical to the reviewed patch.** `git diff e824dc4^ e824dc4 | shasum -a 256` = `f1c3580985c1de65c77481181ed64ea4c7e893e2585dffa0419f378076f41089`, the `**Reviewed patch:**` of `docs/reviews/enhancement-issue-639-claude-bundle-security.md:14` (PASS, round 2), and `cmp` against the patch file the owner applied (`build/owner-bundle/f1c3580985c1.patch` in the main clone, same sha256) reports no difference. The commit touches only the nine `.md` files under `.claude/agents/` and `.claude/skills/`; `git diff e824dc4 cb66052 -- .claude` and `git diff 9470d68 e824dc4^ -- .claude` are empty, so no other commit in the range changes `.claude/`. No hook, setting, guard, `.githooks/` or `.github/` file. Its author line is the owner's, with no AI attribution.

### Re-verify of the per-change review (`docs/reviews/enhancement-issue-642-score-only-models-security.md`, M1-M3 at `e46b6a3`)
- **M2 -- closed.** `src/app/workflows/model_age.py:141-143`: `_carry` returns False on an empty `name_history`, so `record_names` records the backlog undated (`:113-115`). Test `tests/unit/test_security_642.py:58` (an artifact from `schema.connect()`, table present and empty: `Vicuna 13B` stays `None`). Residual: R43.
- **M3 -- closed.** `src/app/workflows/public.py:42` removes a left-out source's `model_facts`, and `_survivors` (`:62-70`) derives the tables from the artifact's own `sqlite_master`, counts every table with a `source` column, and raises on an empty list (fails closed). The f-strings interpolate only table names read from the artifact the build itself wrote. Tests `test_security_642.py:68` (cleaned) and `:84` (a table `_REMOVE` misses stops the derivation).
- **M1 -- half closed; the rest is M34.** The cubic case is gone: through `reconcile()`, the review's 1,000-blank pair took 5.09 s at `e46b6a3` and the same shape at 16,000 blanks now takes 1.58 s. But the remedy's first half (bound a name before it is staged) was declined (`test_security_642.py:1-5`: "never dropped for its length"), and the possessive patterns are quadratic, not linear.

### Findings (delta)

#### BLOCKING
- none

#### MINOR
- **M34** (LOW impact, not user-visible while the served artifact stays: may be a `docs/later.md` row; the fix is small) `src/app/workflows/registry.py:935` (`_SPELLED_DATE_TAIL`), `:1218-1222` (`_QUANT_BRACKET`, `_AFFIX_WORD`, `_SIZE_WORD`), applied in `_affix_forms` (`:1230-1242`) from `:974` and `:1262` -- ReDoS (CWE-1333): a hostile board name still costs the night's build.
  - **Why it is still slow.** A possessive quantifier stops backtracking inside one attempt, but `.sub` and `.search` still try a match at every position, and each attempt that starts inside a run of blanks reads the rest of the run before it fails. That is quadratic in the run's length.
  - **Measured at `cb66052`**, quiet machine, each pattern alone on `"Zeta" + n blanks + "Orb"`: 4,000 blanks 0.02-0.03 s; 8,000 0.07-0.13 s; 16,000 0.27-0.51 s (`_affix_forms` 1.29 s). Through the real entry point, `reconcile()` with a priced alias `x/zeta-orb` and scores `zeta-orb-2506` and the hostile name: 16,000 blanks 1.58 s, 32,000 6.30 s, 64,000 25.07 s. A lone name with no joined pair (`"Unknown" + n blanks + "Thing"`) costs the same (20.87 s at 64,000), so no second row is needed. Each doubling costs 4x, so one name of about 0.5 MB, or five of about 230 KB, passes the build child's 25-minute kill (`src/app/workflows/refresh.py:115`).
  - **Who can reach it.** Any publisher of a board row: no client bounds a raw name's length (only `model_facts` names are bounded, at 160 characters, `model_age.py:41`, `:67`), and a source's body may be up to 32 MiB.
  - **Impact.** As the review's M1 and this file's M23: the night fails for every source, and repeats while the row stays upstream; the served artifact stays and nothing wrong is published. The display bound still holds (a 5,019-character name links to `zeta9-nova2512-x`, display `zeta9-nova2512-x`; a 310-character name registers nothing, #631).
  - **Records that say otherwise.** `tests/unit/test_security_642.py:50` says "the patterns are made linear too", and `docs/later.md:22` accepts the review's R2 because "the patterns that read them are linear since M1's fix". Both are wrong. The tests at `:26` (6,000 blanks, under 2 s) and `:49` (3,000, under 1 s) pass at quadratic cost and would not catch a regression back to it.
  - **Remedy.** Either half closes it. Bound a board name before it is staged: the review's remedy, about 200 characters (the longest board name on 2026-12-11 is 76; `_DISPLAY` serves at most 64), with a reason in `drop_reasons`. Or anchor each blank run's start with a lookbehind, such as `(?<![-_\s])[-_\s]++` and `(?<!\s)\s*+\(`, so an attempt inside a run fails at once. Then add a timing test with 200,000 blanks, and correct `docs/later.md:22`.

#### PASS (the combined surface)
- **One board can now mint a served model, and that stays bounded.** The model needs a score row dated within 365 days (`registry.py:1090-1100`, at most one day ahead; the Tester's `test_score_only_tester_642.py:23` pins the upper bound), an age inside the window from a source's release date or the name's first night (`_Ages.refusal`, `:1135-1155`), no non-release word, no `unreleased` or `router` flag, and a display passing `_DISPLAY` (`:1331`). A name with no history is the backlog and stays out. A hostile source date can only make a model younger where no other source dates it; `merged` and `_Ages` keep the earliest release. A derived id is unbounded in the grammar (a 500-character name derives a 500-character id), but no such id registers: the display must be a bounded spelling of it, and the 310-character probe registered nothing. Raw names are never served. The surface growth guards (D-132, D-253) still judge every new ranked model.
- **The new parsers.** `models_dev.parse_facts` (`src/app/clients/models_dev.py:108-133`) parses the same body `parse_models_dev` already parsed under `fetch_bounded`'s cap, catches `RecursionError`, and type-checks every level. `access.parse_facts` (`src/app/workflows/access.py:66-77`) reads the same text `parse_metadata` has just accepted, with the same `csv.DictReader`, so it adds no new failure. Both store only bound parameters, under the table's `CHECK` on `flag`, and `calendar_date` keeps only a valid ISO date. A failed source resets its `model_facts` with its prices and scores (`build.py:553-554`, `:729-730`).
- **The board-guard relaxation** (`refresh.relinked`, `refresh.py:469-506`, called at `:2108` after `added`). A candidate's linked row reads as a served unlinked row only when: the model has more linked rows than were served; one of its raw names carries that row's spelling key; and the served board held that key unlinked while the candidate no longer does. The exchange is one for one, so the guarded counts cannot drop below what the served board shows. Running after `added` (D-251, D-253), it acts only on rows still present, so an excused arrival is not counted twice. The digest is the candidate's. The Tester's `test_score_only_tester_642.py:30` drives it through `refresh()`. `docs/watchlist.md` has its row.
- **The expiry baseline** (`still_registered`, `refresh.py:1774-1782`; `_served_without`, `:1822-1831`). It interpolates only `CARRY_TABLES` names present in `sqlite_master`, and unlinks only in the tables that have a `model_id` column. Its drift from the age rule is the review's R1, a `docs/later.md` row, and it errs in the strict direction.
- **Unpriced rows on priced boards** (`standings.py:43-48`, `:132-165`). Only registered models stand. A model with no price goes to `unpriced_models` with no price field, never into `models` with a null one. A budget pick still reads `px_median`. The boot-time egress bound (`standings_row_count`) still counts every published position.
- **`/health`'s `score_only`** (`src/app/adapter/main.py:497-519`, `:1440-1441`). It reads one integer through `open_readonly`, memoised by artifact identity (at most five entries, the `_UNUSABLE_MEMO` pattern). On a `sqlite3.Error` the field is left out and `status` is unchanged. No new route, input or auth change.
- **Build report.** `dropped` names are cut to 80 characters (`build.py:851`). The reasons are fixed strings, plus an ISO date and one of four fixed words. `score_only` and `duplicates` hold only registered ids, whose display is bounded. It is printed as JSON with ASCII escapes, so no name can start a workflow-command line.
- **Python floor.** Possessive quantifiers need Python 3.11: `pyproject.toml:12` is `>=3.11` and both image stages pin `python:3.11-slim@sha256:0dd364ba...` (`Dockerfile:11`, `:23`).
- **Lock.** filelock 4.3.0 in `requirements/dev.lock:451-453`: both hashes match PyPI's JSON API (the wheel `f933f39f...b979` and the sdist `14340731...b6f1`, uploaded 2026-11-22T02:15, neither yanked, no vulnerability listed). It is dev only: not in `serve.lock` or the image.
- **The Tester's file** `tests/unit/test_score_only_tester_642.py` runs in-process on `tmp_path` and `:memory:` databases, with no network, no secret and no live artifact. No security-invariant test is changed, and the register is unchanged.

### Risks queued (delta)
- **R43** (LOW, no user sees it; a `docs/later.md` row) `src/app/workflows/model_age.py:141`: `_carry` counts any non-empty `name_history` as the whole history. A live artifact whose table holds only some names (a truncated or hand-edited state) dates every other board name tonight and admits that backlog, the M2 failure with one row in the table. Reachability: none today, since every kept state comes from `build()`, which records every board name before reconcile (`build.py:830`). Remedy, if wanted: also treat as a first night a history that holds fewer names than the live artifact's `scores` has distinct raw names.
- **R44** (LOW, records only; a `docs/later.md` row) `docs/reviews/release-tester.md` (delta 2026-12-12, the `.claude/` bundle line) cites `git show e824dc4 -- .claude | sha256sum` as giving `f1c3580985c1...`. That command hashes the commit header too and gives `e4bbbe80...`. The command that gives the reviewed sha is `git diff e824dc4^ e824dc4` (or `git show --format= e824dc4`). The conclusion stands (verified above); the citation would not reproduce.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R27, R31-R38 (R37 is #631, MEDIUM), R40-R42 (`docs/later.md` rows); the per-change review's R1-R4 (`docs/later.md` rows). Carried, unchanged: M16, M17, M18, M19, M21, M22, M28.

### Gates (delta)
- [x] Secret scan: `make secrets` at `cb66052`: `INF scanned ~25301297 bytes (25.30 MB) in 3.01s` / `INF no leaks found`.
- [x] `make deps` (pip-audit, every lock): `No known vulnerabilities found`.
- [x] `make slopsquat`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. The range adds no third-party import.
- [x] `make conformance`: `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s) [graded against this repository's workflows]`.
- [x] Default-deny preserved: no new route; `/health` gains one read-only count.
- [x] Permission matrix: no `.github/`, `.githooks/` or deploy-file change; `.claude/` changed only by the owner's commit of the reviewed patch; no destructive operation in any commit.
- [x] Prompt-injection hygiene: no LLM input added; upstream text reaches only parsers, bound SQL, the bounded display and the JSON report.
- [ ] Auth/PII: not applicable (no such path).
- [x] SAST: `bandit` is not installed in the venv; `ruff check --select S` over the 11 changed `src` modules: `All checks passed!`
- [x] Tests at `cb66052`: the `_642` files, `test_score_only_tester_642.py`, `test_public_artifact.py` and `test_security_invariants.py`: 145 passed.

### Acceptance criteria evidence (D-258's clauses, `docs/decisions.md:7233`)
- Clause 1 (window and age): `registry.py:1090-1100`, `:1135-1155`; `model_age.py:105-147`. Tests: `tests/unit/test_model_age_642.py`, `tests/unit/test_score_only_models_642.py:92`, `:102`, `tests/unit/test_score_only_tester_642.py:23`, `tests/unit/test_security_642.py:58`.
- Clause 2 (non-models): `registry.py:1110`, `:1138-1145`. Tests: `test_model_age_642.py:167`, `:175`.
- Clause 3 (tail and affix joins): `registry.py:1183-1323`. Tests: `tests/unit/test_tail_joins_642.py`, `tests/unit/test_affix_joins_642.py`; the residual cost on this path is M34.
- Clause 4 (unpriced rows): `standings.py:43-48`, `:132-165`. Tests: `tests/unit/test_unpriced_rows_642.py`.
- Clause 5 (disclosure, `/health`): `build.py:851-853`, `adapter/main.py:497-519`, `:1440-1441`. Tests: `tests/unit/test_disclosure_642.py`.
- Clause 6 (relinked rows): `refresh.py:469-506`, `:2108`. Tests: `tests/unit/test_relinked_rows_642.py`, `test_score_only_tester_642.py:30`.
- The per-change review's M2 and M3: `test_security_642.py:58`, `:68`, `:84`.

## Delta 2026-12-14 (#649 D-259) (cb66052..f2df761)

**Reviewer:** Security-Reviewer subagent (`.claude/agents/Security-Reviewer.md`), the release seat for the deploy delta, light mode (D-257). I ran after the release Tester's delta 2026-12-14 (`e07640f`, MINOR, M35 of `release-tester.md` closed; verdict `8cbec1b`), on its head.
**Independent:** yes. I wrote none of this range's code, tests, ADR or records, and none of its earlier verdicts. The record's frontmatter keeps `seat: independent`.
**Range:** `cb66052c1119d8ce11055fc3a59b2fca00142366..8cbec1b`, then my test commit `f2df761`. The range holds D-259 (`2393c41`, `docs/decisions.md`, the last ADR), the red test `89f5f86`, the fix `a9132b0`, the Tester's test `e07640f` and verdict `8cbec1b`, plus `main`'s records commits `e58e1a2`, `636b43a`, `6ce2ee8`, `c44bb6f`. Code the deploy gate counts: three `src` files (`src/app/workflows/families.py`, `src/app/workflows/standings.py`, `src/app/adapter/main.py`) and three test files (`tests/unit/test_stale_primary_649.py` new; `tests/unit/test_uncertainty_contract.py` gains one key; `tests/unit/test_security_642.py` changes one docstring). No change to `.github/`, `.githooks/`, `.claude/`, `Dockerfile`, `fly.toml`, `pyproject.toml`, `scripts/`, `conformance/`, `ios/`, `data/`, any lock, or `docs/security-invariants.md`; no test the register cites is changed (none of the three is cited, and no cited test imports them).
Reviewed head (full): f2df761a5d7b6af018cc9478d03e75959f290d43
**Reviewed head:** f2df761a5d7b6af018cc9478d03e75959f290d43, my one test commit on `8cbec1b`; nothing follows it on my branch but this record.
**Risk tier:** LOW by the brief (no HIGH path); read at MEDIUM depth because it changes what the unauthenticated discovery route `/v1/categories` reads per request and adds a `/v1` field. No auth, PII, payment or migration path, so the section 11 senior-review trigger does not fire.
**Seat:** the worktree `review/release-delta-1214-security` at `8cbec1b`, under the session scratchpad, its own `.venv`, its own gitignored `advisor.db` (8.3 MB). Probes ran in-process with `TestClient` against `tmp_path` copies of `tests/unit/test_api_v1.py::_seeded_db` and against `advisor.db` opened read-only, from scripts kept outside the worktree. No server, no port, no network but the two gate targets that need PyPI; the main checkout untouched.

**Verdict of this round:** MINOR. BLOCKING 0 · MINOR 1 new (M35, LOW impact) · risks queued 1 new (R45, LOW). Nothing in the range blocks the deploy.

### What changed, read as a surface
- **`stale_primary` and `boards` carry only declared board ids.** `led_family` (`src/app/workflows/families.py:133-146`) returns either `tuple(family)` or a permutation of it built from `family`'s own members, and `stale_primary` is `primary` (`family[0]`) or `None`. The served values come only from `_family(led, spec.id)` (`src/app/adapter/main.py:1645`, `:1649`, `:1652`), which falls back to `FAMILIES[surface]`. The artifact contributes only dates, read as `dt.date.fromisoformat(str(x)[:10])` and compared; no date, source name or score text reaches the payload. Probed: a `<script>` run_date on `swebench`, and a fresh row under an undeclared source named `<script>alert(1)</script>`, both serve declared ids only and the string appears nowhere in the body. On `advisor.db` every surface serves a permutation of its declared family, `primary_board == boards[0]`, and `stale_primary` is `swebench` (coding) and `arc_agi_2` (abstract), each its family's declared primary.
- **`/v1` contract (K.8): additive.** One new key, `stale_primary` (`null` or a declared id), registered in `tests/unit/test_uncertainty_contract.py:325-326`. `boards` keeps its type and its set (a permutation of the declared family); `primary_board` keeps its type and is still a member of the family. The values of `boards`' order and `primary_board` change by D-259's design (clause 3), not the field set.
- **`/v1/boards`' `evidence_date` is unchanged in value.** `evidence_dates` (`src/app/workflows/standings.py:89-101`) reads the same join (`scores JOIN models`) and the same effort filter (`_policies`) as `board_standings`' `_ROWS` loop, and takes the max of truthy `run_date`s, as the old `max(dated)` did. Differential on `advisor.db`: the `cb66052` `board_standings` and the head's give identical `evidence_date` on all 70 boards.
- **Fail direction (D-138: the discovery route keeps answering).** `_led_families` (`main.py:1520-1532`) runs inside `_artifact_facts`' `try ... except sqlite3.Error` (`:1568-1572`), and returns `{}` on no anchor or an unreadable one (`:1525-1530`); `_family` (`:1535-1537`) then serves the declared family. Probed, all 200 with the declared families and `stale_primary: null`: no `MODEL_RANKING_DB` file; a non-SQLite file; a `chmod 000` file; an empty `scores`; `observed_at` all `zz-garbage`; a BLOB `observed_at` as the max; `run_date` all `2026-13-45`; `run_date` integer (TEXT affinity stores it as text); a `zzzz` run_date on one board (it reads as undated, so that board never leads); the `models` table dropped (`OperationalError`, caught). The exception is M35. My test file `tests/unit/test_stale_primary_security_649.py` (8 tests) pins these cases and the declared-ids property.
- **Determinism.** The age is judged against the artifact's own anchor (`MAX(observed_at)`), not the wall clock, so a rebuild of one artifact leads the same way and a stalled night cannot flip a family by itself; the Tester's `test_stale_primary_649.py:118` pins it.
- **Cost and rate limit.** On `advisor.db`, `evidence_dates` costs 7.9 ms; the route is 35.6 ms with it and 26.4 ms without (30 requests each, in process). The route is unauthenticated and weighs 1 under `MODEL_RANKING_RATE_LIMIT = 120` (`fly.toml:32`, `RATE_WEIGHTS` in `main.py`), so one client can buy about 4.3 s of handler time a minute, up from about 3.2 s; the thread limiter (8, `fly.toml:54`) bounds concurrency as before. Not a new class: a distributed flood was already bounded only by the edge. The rest is R45.

### Findings (delta)

#### BLOCKING
- none

#### MINOR
- **M35** (LOW impact; no user sees it while the pipeline writes `run_date` as text or null, so it may be a `docs/later.md` row) `src/app/workflows/standings.py:100`, reached from `src/app/adapter/main.py:1531` -- a non-text `run_date` (a BLOB) turns `/v1/categories` into a 500, where it answered at `cb66052`.
  - **Evidence.** `_seeded_db` with one `swebench` row's `run_date` set to `x'00'`: head `/v1/categories` 500 (`internal_error`); the same process with `_led_families` stubbed to `{}` (the `cb66052` path) 200. `max(held, run_date)` raises `TypeError` on `bytes` against `str`, and `_artifact_facts` catches only `sqlite3.Error`.
  - **Reachability.** None today: `scores.run_date` is `TEXT` (integers and reals are stored as text), and every client binds a `str` or `None`. A BLOB reaches the column only through a hand-edited or corrupt artifact. Such an artifact already fails the boot check (`serving_bounds.standings_problem` calls `board_standings`, which raises the same `TypeError` at `cb66052` too), so it reaches a request only when the night publishes it under a running process, where `/v1/boards` already answered 500 before this range.
  - **Why MINOR, not a risk.** D-138's discovery rule is that `/v1/categories` keeps answering on an artifact it cannot read, and this range adds the first per-row Python comparison on that route outside the `sqlite3.Error` net.
  - **Remedy (small).** Skip a non-`str` `run_date` in `evidence_dates` (`if not isinstance(run_date, str): continue`, which also keeps `/v1/boards` from its pre-existing 500), or catch `(sqlite3.Error, TypeError, ValueError)` around `_led_families` with the same `_warn_once`. Add the BLOB case to `tests/unit/test_stale_primary_security_649.py`'s malformed-date parameters.

#### PASS
- No secret, token or credential in the range; no new dependency or import outside the standard library (`datetime`, `dataclasses`).
- No new route, method, header or input; `/v1/categories` takes no parameter. CORS, Host check and rate limiter untouched.
- No destructive operation in any commit; no `.claude/`, `.githooks/`, `.github/` or deploy-file change.
- `docs/control-events.csv`'s new row (`post-edit-check-fast`, skip, the owner's instruction) is recorded, not hidden; the pre-push `make gate` still runs.

### Risks queued (delta)
- **R45** (LOW, no user sees it; a `docs/later.md` row) `src/app/adapter/main.py:1540-1572`: `/v1/categories` rereads every linked score row on each request (about 9 ms of its 36 ms on the live-sized artifact), while `/v1/boards` and `/health`'s `score_only` memoise by artifact identity. Under the 120-a-minute limit that is about 1 s more handler time per client per minute. Remedy, if wanted: memoise `_artifact_facts` by `_artifact_key(path)` as `_BOARDS_MEMO` does.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R27, R31-R38 (R37 is #631, MEDIUM), R40-R44 (`docs/later.md` rows). Carried, unchanged: M16, M17, M18, M19, M21, M22, M28, M34.

### Gates (delta)
- [x] Secret scan: `make secrets` at `f2df761`: `INF scanned ~25344918 bytes (25.34 MB) in 3.05s` / `INF no leaks found`.
- [x] `make deps` (pip-audit, every lock): `No known vulnerabilities found`.
- [x] `make slopsquat`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. The range adds no third-party import.
- [x] `make conformance`: `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s) [graded against this repository's workflows]`.
- [x] Default-deny preserved: no new route; `/v1/categories` gains one read-only field from a declared constant.
- [x] Permission matrix: no `.github/`, `.githooks/`, `.claude/` or deploy-file change; no destructive operation in any commit.
- [x] Prompt-injection hygiene: no LLM input added; artifact text reaches only date parsing and comparison, never the payload.
- [ ] Auth/PII: not applicable (no such path).
- [x] SAST: `bandit` is not installed in the venv; `ruff check --select S` over the three changed `src` modules: `All checks passed!`
- [x] Tests: `test_stale_primary_649.py`, `test_uncertainty_contract.py`, `test_ios_client_contract.py`, `test_api_v1.py`, `test_board_standings.py`, `test_security_invariants.py`, `test_rate_limit.py`, `test_security_surface.py` at `8cbec1b`: 246 passed; my file: 8 passed; the commit hook's `make check-fast` at `f2df761`: PASS in 318.9 s.

### Acceptance criteria evidence (D-259's clauses, `docs/decisions.md`, the last ADR)
- Clause 1 (the rule, one constant, family order): `src/app/workflows/families.py:113`, `:133-146`; anchor `src/app/adapter/main.py:1520-1532`. Tests: `tests/unit/test_stale_primary_649.py:31`, `:38`, `:45`, `:68`, `:110`, `:118`.
- Clause 2 (not judged): `families.py:125-131`, `:139-146`. Tests: `test_stale_primary_649.py:54`, `:62`.
- Clause 3 (what is served; `/v1` gain): `main.py:1645`, `:1649`, `:1652`; `standings.py:89-101`, `:141`. Tests: `test_stale_primary_649.py:98`, `tests/unit/test_uncertainty_contract.py:325-326`, `tests/unit/test_stale_primary_security_649.py` (declared ids only; the route answers on a missing, empty or malformed artifact).
- Clause 4 (the engine's answer unchanged): no change to `src/app/workflows/rank.py`, `recommend.py` or the `/v1/recommendations` route in the range (`git diff --stat cb66052..8cbec1b -- src` lists three files).
- Clause 5 (licence): no board added or credit changed; attribution still comes from `attributions_for` in `standings.py`.

## Delta 2026-12-14b (#649 D-260/D-261) (f2df761..f0064bb)

**Reviewer:** Security-Reviewer subagent (`.claude/agents/Security-Reviewer.md`), the release seat for the deploy delta, light mode (D-257). I ran after the release Tester's delta for D-260/D-261 (`c24b93a`, MINOR, its L26 a `docs/later.md` row; verdict `41b342b`), on its head.
**Independent:** yes. I wrote none of this range's code, tests, ADRs or records, and none of its earlier verdicts. The record's frontmatter keeps `seat: independent`.
**Date:** 2026-12-15
**Range:** `f2df761a5d7b6af018cc9478d03e75959f290d43..f0064bb`, then my test commit `ba96b19`. The range holds D-260 (`88b06b1`), its red test `47a3d21` and fix `b5851df`; D-261 (`4675742`), its red test `89a5e4a` and fix `afe67cf`; the Tester's test `c24b93a`, verdict `41b342b` and `docs/later.md` row `f0064bb`; and `8b5fb5f` (my M35 and R45 as `docs/later.md` rows). Code the deploy gate counts: two `src` files (`src/app/workflows/families.py`, `src/app/adapter/main.py`) and five test files (`tests/unit/test_stale_boards_left_out_649.py`, `tests/unit/test_coding_family_649.py`, `tests/unit/test_other_surfaces_keep_lists_649.py` new; `tests/unit/test_stale_primary_649.py` and `tests/unit/test_uncertainty_contract.py` changed). No change to `.github/`, `.githooks/`, `.claude/`, `Dockerfile`, `fly.toml`, `pyproject.toml`, `requirements/`, `scripts/`, `conformance/`, `ios/`, `data/` or `docs/security-invariants.md`; no test the register cites is changed (`grep` of the register for the five file names and for `families`/`stale` finds none, and none of the five is imported by a cited test).
Reviewed head (full): ba96b1926f17240b577697d5753cd28bcf741db1
**Reviewed head:** ba96b1926f17240b577697d5753cd28bcf741db1, my one test commit on `f0064bb`; nothing follows it on my branch but this record.
**Risk tier:** LOW by the brief (no HIGH path); read at MEDIUM depth because it changes what the unauthenticated discovery route `/v1/categories` serves and adds a `/v1` field. No auth, PII, payment or migration path, so the section 11 senior-review trigger does not fire.
**Seat:** the worktree `review/release-delta-1214-security-2` at `f0064bb`, under the session scratchpad, its own `.venv` (`app.__file__` resolves into the worktree), its own gitignored `advisor.db`. Probes ran in-process with `TestClient` against `tmp_path` copies of `tests/unit/test_api_v1.py::_seeded_db` and against `advisor.db`, from a script kept outside the worktree. No server, no port, no network but the two gate targets that need PyPI; the main checkout untouched.

**Verdict of this round:** PASS for the delta. BLOCKING 0 · MINOR 0 new · risks queued 1 new (R46, LOW). Nothing in the range blocks the deploy. The file stays MINOR for the carried M16-M19, M21, M22, M28, M34 and M35.

### What changed, read as a surface
- **`boards` and `stale_boards` split only the declared family.** `led_family` (`src/app/workflows/families.py:139-153`) builds `fresh`, `stale` and `kept` by iterating `family` itself; the artifact's `evidence` dict is only looked up by a declared board id (`evidence.get(board)`), never iterated, so an undeclared source name in the artifact cannot reach either list. `stale_boards` is a sub-tuple of `family` in its order; `boards` is the rest, led by `fresh[0]`, and is never empty (a family with no fresh board returns `tuple(family)`, `:146-147`; otherwise `fresh[0]` is in `kept`). The route serves only `_family(led, spec.id)`'s fields (`src/app/adapter/main.py:1650`, `:1656`), which fall back to `LedFamily(FAMILIES[surface], None)` with `stale_boards == ()` (`:1535-1537`). My test `tests/unit/test_stale_boards_security_649.py:57` walks all 14,641 combinations of eleven dates (undated, empty, markup, impossible, fresh, the 90/91-day boundary, future, `0001-01-01`, `9999-12-31`) over a four-board family with an undeclared hostile key in the evidence: every result is a disjoint, ordered split of the declared family with `boards` non-empty and `stale_primary` in `stale_boards` or `null`. A mutant that adds the evidence's undeclared keys to `stale_boards` fails it and `:96` (run, then restored). On `advisor.db`: `coding` serves `boards` `arena_text_coding, arena_webdev`, `stale_boards` `swebench, aider`; `abstract` serves `epoch_chess, epoch_mystery`, `stale_boards` `arc_agi_2`; every other surface its declared family with `stale_boards` empty; every split checked.
- **`/v1` contract (K.8): additive.** One new key, `stale_boards` (a list of declared ids, `[]` when nothing is left out), registered in `tests/unit/test_uncertainty_contract.py:327-328`. `boards` keeps its type and is now a non-empty subset of the declared family rather than a permutation of it; `primary_board` is still `boards[0]`. An older client (app 1.1.0) ignores the unknown key; what it reads from `boards` changes by D-260's design, not the field set.
- **Fail direction (D-138).** No new database read: D-260 reuses D-259's `evidence_dates` call. `_age` (`families.py:131-136`) catches `ValueError` and reads nothing but `str(evidence)[:10]`; `led_family` adds only dict lookups and integer comparisons, nothing that can raise on artifact content. Probed and pinned (`test_stale_boards_security_649.py:79-93`): no file, a non-SQLite file and an empty `scores` each answer 200 with every surface's declared family and `stale_boards == []`; a hostile source row dated fresh (`:96`) answers 200 with only declared ids and the hostile string nowhere in the body.
- **D-261 (`coding`'s family).** `FAMILIES["coding"]` (`families.py:28`) swaps `epoch_swe_bench_verified` for `arena_webdev`, a board already declared and served as `web-dev`'s primary (`categories.py:245`); `epoch_swe_bench_verified` moves to `OUTSIDE_FAMILIES` with its reason (`:73`) and stays on `/v1/boards`. No new source, fetch, licence or credit; the change is a constant.

### Parked findings (asked by the dispatcher)
- **M35 (BLOB `run_date` makes `/v1/categories` a 500): weight unchanged.** Re-probed at `f0064bb`: one `swebench` row's `run_date` set to `x'00'` still answers 500, raised in `standings.evidence_dates` before `led_family` runs. D-260 adds no new uncaught call on artifact content and does not widen the reachability (the column is `TEXT`, every client binds `str` or `None`, and such an artifact still fails the boot check). It stays a LOW `docs/later.md` row.
- **R45 (no cache on `/v1/categories`): weight unchanged.** `led_family` now dates every board of a family (at most five, in memory) where D-259 dated the primary first; the per-request cost is still `evidence_dates`' one query. Measured on `advisor.db`: 36.9 ms a request (30 requests, in process), against 35.6 ms at `f2df761`, within noise. It stays a LOW `docs/later.md` row.

### Findings (delta)

#### BLOCKING
- none

#### MINOR
- none

#### PASS
- No secret, token or credential in the range; no new dependency or import outside the standard library; no lock change.
- No new route, method, header, query parameter or input; CORS, Host check and rate limiter untouched.
- No destructive operation in any commit; no `.claude/`, `.githooks/`, `.github/` or deploy-file change; no security-invariant test changed.

### Risks queued (delta)
- **R46** (LOW, no user sees it while the publishers date their own rows truthfully; a `docs/later.md` row) `src/app/workflows/families.py:144-153`: a board's freshness is the newest `run_date` of its rows, a value an upstream publisher writes. Under D-259 a misdated row only reordered a family; under D-260 it decides which boards the phone combines at all: one row dated within 90 days makes its board fresh and every stale board of its families is left out, and a fresh board whose rows are all misdated old is left out itself. The future-dated case is already neutral (`age < 0` neither leads nor is left out). Bounded: the anchor is our own `MAX(observed_at)`, the ids served stay declared, and `/v1/boards` and the engine's own answer are unchanged. Remedy, if wanted: judge a board's freshness on its newest `observed_at` capped by `run_date`, or have the night refuse a board whose newest `run_date` jumps by more than the constant between two nights.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R27, R31-R38 (R37 is #631, MEDIUM), R40-R45 (`docs/later.md` rows). Carried, unchanged: M16, M17, M18, M19, M21, M22, M28, M34, M35.

### Gates (delta)
- [x] Secret scan: `make secrets` at `f0064bb`: `INF scanned ~25384806 bytes (25.38 MB) in 3.47s` / `INF no leaks found`.
- [x] `make deps` (pip-audit, every lock): `No known vulnerabilities found`.
- [x] `make slopsquat`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. The range adds no third-party import.
- [x] `make conformance`: `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s) [graded against this repository's workflows]`.
- [x] Default-deny preserved: no new route; `/v1/categories` gains one read-only field split from a declared constant.
- [x] Permission matrix: no `.github/`, `.githooks/`, `.claude/` or deploy-file change; no destructive operation in any commit.
- [x] Prompt-injection hygiene: no LLM input added; artifact text reaches only date parsing and comparison, never the payload.
- [ ] Auth/PII: not applicable (no such path).
- [x] SAST: `bandit` is not installed in the venv; `ruff check --select S` over `src/app/workflows/families.py` and `src/app/adapter/main.py`: `All checks passed!`
- [x] Tests: the range's five test files, `test_stale_primary_security_649.py`, `test_ios_client_contract.py`, `test_security_invariants.py` and `test_security_surface.py` at `f0064bb`: 156 passed; my file: 5 passed; the commit hook's check at `ba96b19`: `check-fast PASS in 322.3s`.

### Acceptance criteria evidence (D-260 and D-261, `docs/decisions.md`, the last two ADRs)
- D-260 clause 1 (the rule): `src/app/workflows/families.py:139-153`. Tests: `tests/unit/test_stale_boards_left_out_649.py:30`, `:40`, `tests/unit/test_stale_primary_649.py:31`, `:112`.
- D-260 clause 2 (not judged): `families.py:144-147`. Tests: `test_stale_boards_left_out_649.py:49`, `:58`; `tests/unit/test_stale_boards_security_649.py:57`.
- D-260 clause 3 (what is served; `/v1` gain): `src/app/adapter/main.py:1650`, `:1653`, `:1656`. Tests: `test_stale_boards_left_out_649.py:88`, `tests/unit/test_uncertainty_contract.py:327-328`, `test_stale_boards_security_649.py:79`, `:96` (declared ids only; `stale_boards` empty on a missing, non-SQLite or empty artifact).
- D-260 clause 4 (licence) and D-261 clause 3(c): no board added to the product or credit changed; `arena_webdev` was already served (`src/app/workflows/categories.py:245`).
- D-261 clauses 1-2 (`coding`'s family; Epoch's copy outside): `families.py:28`, `:73`. Tests: `tests/unit/test_coding_family_649.py:24`, `:60`; `tests/unit/test_other_surfaces_keep_lists_649.py:21`, `:29`, `:63`.

## Delta 2026-12-18 (#653 D-262) (ba96b19..3b92831)

**Reviewer:** Security-Reviewer subagent (`.claude/agents/Security-Reviewer.md`), the release seat for the deploy delta, light mode (D-257). I ran after the release Tester's delta for D-262 (`4549037`, MINOR, its M37 closed; verdict `d7c8c2e`, merged in `3b92831`), on its head.
**Independent:** yes. I wrote none of this range's code, tests, ADRs or records, and none of its earlier verdicts. The record's frontmatter keeps `seat: independent`.
**Date:** 2026-12-18
**Range:** `ba96b1926f17240b577697d5753cd28bcf741db1..3b92831`, then my test commit `6fdc45a`. The range holds #653's red test `55867c5`, its fix `2e2d1b4` (D-262, the ADR at the end of `docs/decisions.md`), the release Tester's test `4549037` and verdict `d7c8c2e`, merged in `3b92831`. Code the deploy gate counts: two `src` files (`src/app/workflows/categories.py`, `src/app/workflows/families.py`) and 32 test paths: one new helper (`tests/unit/coding_board.py`), two new test files (`test_coding_cards_653.py`, `test_other_surfaces_unchanged_653.py`) and 29 changed. Nine of the changed test files hold tests `docs/security-invariants.md` cites (`test_refresh.py`, `test_epoch_bundle_fetch.py`, `test_api_v1.py`, `test_submission_boards.py`, `test_refresh_carry.py`, `test_refresh_board_ids.py`, `test_accepted_additions.py`, `test_floor_served.py`, `test_coverage.py`: 66 cited tests, 97 cases). No change to `.github/`, `.githooks/`, `.claude/`, `Dockerfile`, `fly.toml`, `pyproject.toml`, `requirements/`, `scripts/`, `conformance/`, `ios/`, `data/`, `src/app/workflows/refresh.py`, `src/app/workflows/build.py` or `docs/security-invariants.md`; no cited test was renamed or deleted (`git diff ba96b19..3b92831 -- tests/` removes no `def test_`).
Reviewed head (full): 6fdc45a7a8dfb2398c29b1ff530a4dd4b23db660
**Reviewed head:** 6fdc45a7a8dfb2398c29b1ff530a4dd4b23db660, my one test commit on `3b92831`; nothing follows it on my branch but this record.
**Risk tier:** LOW by the brief (no HIGH path, `docs/project-brief.md:110`); read at MEDIUM depth because the range changes which board the engine's own `coding` answer ranks on, and so which rows the refresh's guards and fingerprint read, and because it changes the fixtures of cited security-invariant tests (escalated). No auth, PII, payment or migration path, so the section 11 senior-review trigger does not fire.
**Seat:** the worktree `review/release-delta-1218-security` at `3b92831`, under the session scratchpad, its own `.venv` built by `make install` from the hash-checked locks (`app.__file__` resolves into the worktree), its own gitignored `advisor.db`. A second, detached worktree at `ba96b19` (run with `PYTHONPATH` on its own `src`, `app.__file__` checked) served the base comparison and was removed. Probes ran in-process (`TestClient`, `fingerprint_of`) on copies of `advisor.db` and on `tmp_path` fixtures, from scripts kept outside the worktree. No server, no port, no network but the gate targets that need PyPI; the main checkout untouched.

**Verdict of this round:** PASS for the delta. BLOCKING 0 · MINOR 0 new · risks queued 1 new (R47, MEDIUM, already #655). Nothing in the range blocks the deploy. The file stays MINOR for the carried M16-M19, M21, M22, M28, M34 and M35.

### Ruling on the escalated fixtures (28 cited tests' fixtures changed)
**No invariant test is weakened; no guard became vacuous; the pins hide no path the shipped spec takes.** The fixture changes are accepted.
- **Assertions.** Read hunk by hunk in `git diff ba96b19..3b92831 -- tests/`: every changed `assert` in a cited file only moves a score onto Arena's scale (`elo(74.5)`, `round(elo(81.25), 1)`, `elo(95.0)`, `elo(91.5)` in `tests/unit/test_refresh.py`), and `tests/unit/test_release_restamp.py:171` likewise; no assertion was deleted, loosened to a weaker comparison, or wrapped in a skip. `elo()` is affine (`tests/unit/coding_board.py:40`, 1000 + 6.4 a point), so every order, every equality and every gap a fixture set against `close_call` is kept. The probe rows of `_wide` (`test_refresh.py:628`) stay 70-81 on the Arena board, and `_injected`'s ghosts (`:1506`) stay above them at 99, so "high-rated models nobody has seen" is still the case built. `test_submission_boards.py`, `test_accepted_additions.py` and `test_refresh_board_ids.py` move their probe rows onto `arena_text_coding`, now `coding`'s own board, and `SUBMISSION_BOARDS` is monkeypatched to the same id, so `submission_surfaces` still resolves a real surface (it fails closed on one no surface ranks on, `refresh.py:656-666`).
- **Fault injection, base against head.** I ran 22 mutants of `src/app/workflows/refresh.py`'s guards (the surface blind and quarter-loss checks, the own and declared board loss and growth guards and their boundaries, the models never seen, the median, the budget axis, the accessibility guard, D-253's arrival cap and loss switch, D-251's one-row-a-name and ranked-loss rules, the digest's surface and floor lines, the expiry baseline and its unlinking, `degradations` skipped whole) against the 97 cited cases, at `3b92831` and again at `ba96b19`, each restored in place (`git status` clean after each run). The two runs agree mutant for mutant, by the same failing tests: 17 killed at both, and the same 5 survive at both (`now <= was * 0.75` to `<`, the budget axis off, D-251's ranked-loss subtraction off, the digest's surface line off, the anomaly baseline read from `live`). Run against the twelve refresh test files whole (380 cases), the budget-axis mutant is killed (`test_a_pricing_feed_that_blinds_a_budget_is_refused`); the other four survive there too, at base as at head, because another guard or digest line catches the same case. They are redundancies the range did not create, not a fixture effect.
- **The autouse pins** (`pin_coding_to_swe_bench`, `tests/unit/coding_board.py:75`; applied at `test_refresh_carry.py:42`, `test_floor_served.py:27`, `test_epoch_bundle_fetch.py:29`, `test_coverage.py:31`). Each is `monkeypatch.setitem`, undone after the test, so it reaches no other test or xdist worker's later test. With the pin disabled, 26 tests in those four files fail, and every failure read is the fixture's: `test_build._sources` ingests no Arena coding rows, so `coding` is blind (`assert 1 == 3` models, "nothing a user would notice changed"), never a guard that behaves differently on the shipped spec. The pinned tests exercise code that is generic over the spec: `board_rows` and `derived_floor` read `spec.primary_source`, `primary_benchmark` and `metric` (`src/app/workflows/floors.py:37-52`), `serving_summary` iterates `CATEGORIES` (`refresh.py:1164`), and the expiry baseline deletes by source name (`refresh.py:1784-1838`). The one property of the shipped spec the pinned files do not reach is that `coding`'s board is an Arena slice that carries and expires per board; that path is held through `refresh()` by `tests/unit/test_refresh_boards.py:148` (a slice expiring drops instead of freezing) and in the build by `tests/unit/test_build_slices.py:116` and `:128`, and the shipped-spec guards themselves are held by the Arena-data fixtures in `test_refresh.py` above (blind, quarter, exact quarter, never seen, bounds), which kill the same mutants at head as the SWE-bench fixtures did at base. INV-47 to INV-50 (`test_epoch_bundle_fetch.py`) and INV-23 (`test_coverage.py::test_coverage_cli_read_only_survives_a_path_containing_a_question_mark`) assert archive refusal, scratch cleanup and the read-only URI, none of which reads `coding`'s spec.
- **One INV-adjacent shape changed, correctly:** `test_refresh.py:417` (`one_row_under`, not cited) now plants its row as `Arena text (coding)`/`elo` under `source = 'swebench'`; it still ranks, because `rank.py` joins on benchmark, and the test asserts that fixture assumption first.

### The two questions put to the seat
- **(a) Fingerprint coverage, #655: does not block.** Confirmed: `swebench` is no surface's primary (`categories.py:110`) and not in `boards.declared()` (`src/app/workflows/boards.py:27-44`), so neither loop of `serving_summary` (`refresh.py:1164`, `:1207`) reads it. Probe on a copy of `advisor.db`: all 173 `swebench` rows moved by 30 points and as many fabricated rows added leave `fingerprint_of` byte-equal, while `/v1/boards` serves `swebench` among its 70 boards. Before D-262 those rows were `coding`'s own board, guarded by D-128, D-132 and D-159. It does not block because the class already holds four boards (`aider`, `livebench`, `osworld_verified`, `simplebench`), two of them inside `everyday`'s family and so in a phone list, where `swebench` now stands outside every family (`families.py:72`) and is shown only as its own board's standings; a change to it alone is never published (the digest does not move), so the failure is staleness, not an unguarded publish, unless another board moves the same night; and its upstream has not published since 2026-02-26. D-262 adds one member to the class, the least exposed one. R47 below, MEDIUM, is #655.
- **(b) Disclosure: holds.** A failed or expired slice reaches `_board_failed` per board (`src/app/workflows/build.py:590`, `:601`), which appends `arena_text_coding: <why>` to the missing list unless the board carries; `build()` passes the slices' list to `_surfaces_left_without_evidence` (`build.py:822-824`), which matches `CATEGORIES[*].primary_source` (`:431-454`) and now names `coding`. The pieces were held apart (`test_build_slices.py:116`, `test_categories.py:449`); my test holds the chain through `build()`: `tests/unit/test_coding_slice_disclosure_653.py:28` fails Arena's `text` download with no carry and asserts the operator action `... must disclose it rather than answer: coding (arena_text_coding: ...)`. A mutant that drops `*slice_missing` from `build.py:823` fails it (run, then restored). The serving side is unchanged: a blind `coding` is disclosed by the same path as every other slice-ranked surface (`web-dev`, `document`, `factuality`, `vision`, `search`).

### What else changed, read as a surface
- **D-262 is two constants.** `CATEGORIES["coding"]` (`categories.py:100-117`) names a board the build already ingests, bounds (floor 198, ceiling 1,588 rows, `ArenaSlice(config='text', category='coding')`) and credits under LMArena's CC BY 4.0 grant; `FAMILIES["coding"]` (`families.py:27`) drops two ids into `OUTSIDE_FAMILIES` with their reasons (`:72-73`). No new source, fetch, parser, route, field, input, dependency or licence. `/v1` is unchanged in shape; the `coding` answer's values change by the owner's ruling.
- **On the served artifact copy:** `/v1/recommendations?task=coding` answers 200 at `low`, `medium` and `unlimited` from `Arena text (coding)` (Best quality at `unlimited` Claude Opus 5.5, 1547.2 Elo); `/v1/categories` serves `coding` with `boards` `arena_text_coding, arena_webdev`, `primary_board` `arena_text_coding`, `stale_primary` `null`. An unknown task still answers a bounded 400 with `nosniff`.
- **The arena guard moves from declared to own.** `arena_text_coding` was an uncovered declared board (guarded as `board arena_text_coding`); it is now `coding`'s own board (guarded as `coding's board`, and its models by the roster guards) and leaves `uncovered()` (`boards.py:34-44`), so it is fingerprinted once, as before. `tests/unit/test_uncovered_boards.py:48` holds both halves.
- **Test helpers:** `tests/unit/coding_board.py` writes only through `_store_scores` into `tmp_path` or in-memory databases, with `https://example.test/...` URLs; no network, no secret, no high-entropy string.

### Findings (delta)

#### BLOCKING
- none

#### MINOR
- none

#### PASS
- No secret, token or credential in the range (`make secrets` green); no new dependency or third-party import; no lock change.
- No new route, method, header, query parameter or input; CORS, Host check and rate limiter untouched; no change to `refresh.py`, `build.py`, the deploy gate or a hook.
- No destructive operation in any commit; no `.claude/`, `.githooks/`, `.github/` or deploy-file change; no security-invariant test's assertion weakened (ruling above).

### Risks queued (delta)
- **R47** (MEDIUM: a user could see a fabricated SWE-bench row on its board's standings if it arrived on a night another board moved; already #655, filed by the author) `src/app/workflows/refresh.py:1164`, `:1207`; `src/app/workflows/boards.py:27-44`: D-262 takes `swebench` out of the refresh fingerprint and out of D-128, D-132, D-159 and D-164's board guards, while `/v1/boards` still serves it (probe above). It joins `aider`, `livebench`, `osworld_verified` and `simplebench`, a class that predates the range. Remedy (#655): fingerprint and guard every board `/v1/boards` serves, derived from the served list rather than from `declared()` and the primaries, failing closed on an empty set.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R27, R31-R38 (R37 is #631, MEDIUM), R40-R46 (`docs/later.md` rows). Carried, unchanged: M16, M17, M18, M19, M21, M22, M28, M34, M35.

### Gates (delta)
- [x] Secret scan: `make secrets` at `3b92831`: `INF scanned ~25434458 bytes (25.43 MB) in 3.58s` / `INF no leaks found`.
- [x] `make deps` (pip-audit, every lock): `No known vulnerabilities found`.
- [x] `make slopsquat`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. The range adds no third-party import.
- [x] `make conformance`: `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s) [graded against this repository's workflows]`.
- [x] Default-deny preserved: no new route or field.
- [x] Permission matrix: no `.github/`, `.githooks/`, `.claude/` or deploy-file change; no destructive operation in any commit.
- [x] Prompt-injection hygiene: no LLM input added; the change is two constants.
- [ ] Auth/PII: not applicable (no such path).
- [x] SAST: `bandit` is not installed in the venv; `ruff check --select S` over `src/app/workflows/categories.py` and `src/app/workflows/families.py`: `All checks passed!`
- [ ] `make deploy-check` with this record in the tree: the security leg passes (`docs/reviews/release-security.md MINOR at 6fdc45a, no code changed since`); the Tester leg fails, not on this review: `docs/reviews/release-tester.md:37` still names `**Reviewed head:** c24b93a`, since the Tester's delta of 2026-12-18 (`d7c8c2e`) recorded its head `4549037` in its section but did not move the header line the gate reads. The Tester's seat, not this one, owes that line.
- [x] Tests at `3b92831`: the 66 cited tests of the changed files, 97 passed; the range's 31 changed test files with `test_build_slices.py`, `test_refresh_boards.py`, `test_security_invariants.py`, `test_security_surface.py`, `test_stale_primary_security_649.py` and my file, 630 passed; the commit hook's check at `6fdc45a`: `check-fast PASS in 336.2s`.

### Acceptance criteria evidence (D-262, `docs/decisions.md`, the last ADR)
- Clause 1 (`coding` ranks on `Arena text (coding)`, Arena WebDev second): `src/app/workflows/categories.py:100-117`. Tests: `tests/unit/test_coding_cards_653.py:25`, `:70` (through `/v1/recommendations`); disclosure of its slice `tests/unit/test_coding_slice_disclosure_653.py:28`; `tests/unit/test_categories.py:449`.
- Clause 2 (family; `swebench`, `aider` outside, still published): `src/app/workflows/families.py:27`, `:72-73`. Tests: `tests/unit/test_coding_cards_653.py:34`, `tests/unit/test_coding_family_649.py:24`, `tests/unit/test_other_surfaces_unchanged_653.py:52`, `:62`.
- Clause 3 (thresholds 38.3 and 9.6 Elo): `src/app/workflows/categories.py:115-116`, record `docs/research/issue-653-coding-calibration.json`. Test: `tests/unit/test_coding_cards_653.py:25`.
- The escalated condition (no invariant test weakened): the ruling above, with the base-against-head fault injection over the 97 cited cases.

## Delta 2026-12-18b (#654 D-263) (6fdc45a..d1386b5)

**Reviewer:** Security-Reviewer subagent (`.claude/agents/Security-Reviewer.md`), the release seat for the deploy delta, light mode (D-257). I ran after the release Tester's delta for D-263 (`7f50cc9`, MINOR, M38 and M39 closed; verdict `a9f05aa`, merged in `d1386b5`), on its head.
**Independent:** yes. I wrote none of this range's code, tests, ADRs or records, and none of its earlier verdicts. The record's frontmatter keeps `seat: independent`.
**Date:** 2026-12-18
**Range:** `6fdc45a7a8dfb2398c29b1ff530a4dd4b23db660..d1386b5`, then my test commit `422f710`. The range holds #654's red test `ad1534e`, its fix `dd9188e` (D-263, the ADR at the end of `docs/decisions.md`), the release Tester's test `7f50cc9` and verdict `a9f05aa`, merged in `d1386b5`. Code the deploy gate counts: eight `src` files (`src/app/clients/terminalbench.py`, `src/app/workflows/board_tables.py`, `categories.py`, `families.py`, `ingest.py`, `rank.py`, `refresh.py`, `sources.py`) and 14 test files, two of them new (`test_terminalbench_41_654.py`, `test_terminalbench_41_night_654.py`). Two of the changed test files hold tests `docs/security-invariants.md` cites (`test_build_artifact_safety.py`, `test_submission_boards.py`).
Reviewed head (full): 422f710ce9c3be013800924665d0440a300e3cd7
**Reviewed head:** 422f710ce9c3be013800924665d0440a300e3cd7, my one test commit on `d1386b5`; nothing follows it on my branch but this record.
**Risk tier:** LOW by the brief (no HIGH path, `docs/project-brief.md:110`); read at MEDIUM depth because the range changes a parser of upstream-controlled input, the id the refresh's guards key on, and the fixtures of two cited security-invariant tests. No auth, PII, payment or migration path, so the section 11 senior-review trigger does not fire.
**Seat:** the worktree `review/release-delta-1218b-security` at `d1386b5`, under the session scratchpad, its own `.venv` built by `make install` from the hash-checked locks, its own gitignored `advisor.db` (the 2026-11-10 artifact with the old board's rows deleted) and the untracked `tb654-raw.json` (the 81 real submission files of 2026-12-18, in the parser's input shape); neither is committed. Probes ran in-process (`parse_terminalbench_4`, `public.derive`, `standings_problem`, `TestClient`) on copies of `advisor.db`, from scripts kept outside the worktree. No server, no port, no network but the gate targets that need PyPI; the main checkout untouched.

**Verdict of this round:** PASS for the delta. BLOCKING 0 · MINOR 0 new · risks queued 1 new (R48, MEDIUM). Nothing in the range blocks the deploy. The file stays MINOR for the carried M16-M19, M21, M22, M28, M34 and M35.

### The questions put to the seat
- **(a) The first-night path is not a reusable bypass; it is one unguarded night for one board.** On the first night `fingerprint_of` reads the live artifact through the new `CATEGORIES`, so `computer-use`'s own board, its roster and its median are empty in `live` (`tests/unit/test_terminalbench_41_night_654.py:46`), and `_mostly_new` passes a set that was empty (`src/app/workflows/refresh.py:777`); D-253's `arrivals` computes nothing for it (`:684`); the declared board `terminalbench_4_1` in `agentic-coding`'s family is new for the same reason. No upstream input can open that window again: a candidate that blinds a surface the live artifact answers is refused (`degradations`, `refresh.py:934`), so a live surface reads blind only when a reviewed code change renames the board a surface ranks on. From the second night the live artifact holds the board and the growth guard bites (the Tester's control, `test_terminalbench_41_night_654.py:68`, 8 of 12 rows new refused). What bounds the one night is the parser alone: the exact version match, `MAX_SUBMISSIONS` (250 listed files, counted before the filter, `src/app/clients/terminalbench.py:66`), the path check, a score in 0..100, an effort the schema holds, and the floor of 10 rows. A row fabricated upstream before that night would be served, and kept afterwards by the loss guard, which protects served rows: R48.
- **(b) The version filter narrows; it widens nothing.** `parse_terminalbench_4` builds the same `_row` as before and adds one condition (`terminalbench.py:162-163`), so the rows it can return are a subset of what the previous parser returned for the same input: a file that claims `"4-1-0"` could already be a row before. The client is unchanged: it still lists and fetches every `.json` file, refuses more than 250 (`:66`), and refuses a link outside `raw.githubusercontent.com/harbor-framework/terminal-bench/<ref>/leaderboard/submissions/` with no percent-encoding (`:40`, `_in_submissions`). On `tb654-raw.json`: 81 files, `{None: 39, "4-1-0": 38, "4-0-0": 4}`, 38 rows, 43 skipped, every score in 0..100 (max 71.21). Hostile spellings of the field are skipped: `"4-1-0 "`, `" 4-1-0"`, a trailing NUL or newline, `"4.1.0"`, `410`, `true`, `["4-1-0"]`, `{"version": "4-1-0"}` (my test, below). A non-hashable value only meets `==`, never a dict key.
- **(c) The removal fails closed everywhere I probed.** On a copy of `advisor.db` (schema brought up to the head's DDL) with 20 `terminalbench_4` rows planted: `board_standings` raises `unattributed evidence source 'terminalbench_4'` (`src/app/workflows/rank.py:247`), so the engine refuses to boot on it (`validate_startup_config` raises `ConfigError: MODEL_RANKING_DB cannot publish /v1/boards: ...`, via `src/app/workflows/serving_bounds.py:82`); swapped under a running process, `/v1/boards` answers 503 `evidence_unavailable` and logs the reason, while `/v1/recommendations?task=computer-use` and `agentic-coding` answer 200 and cite no Terminal-Bench 4.0 row (no surface or family names the old id). `public.derive` removes all 20 (`src/app/workflows/public.py:93`), and on the derived copy `/v1/boards` answers 200 with no `terminalbench_4`. The hosted image carries its own derived artifact (`Dockerfile:68`), so a deploy cannot pair this code with an older artifact; the brief's rollback restores the previous release's code with its own artifact, which still attributes the old id. The refresh record forgets the old id's last arrival (`refresh.py:1418`).
- **(d) No cited invariant test is weakened.** `test_build_artifact_safety.py:455` still pins the floor at exactly 10, under the new id; `test_submission_boards.py` keeps `submission_surfaces`' fail-closed cases (an unranked id and the empty map) and the arrival cap, with the id renamed in three places. `test_terminalbench_4.py` (not cited) adds `"leaderboard": "4-1-0"` to its one fixture builder, so every earlier skip case (bad accuracy, unknown effort, blank name, not a submission) still fails only for its own reason; its path-escape and count-cap client tests are untouched. Mutants of the filter, run against my test: accepting any declared version, 13 cases fail; stripping the value before the compare, 3 fail; the old id left out of `REMOVED_SOURCES`, 1 fails. Each was restored in place.
- **(e) Nothing else.** No new route, field, query parameter, dependency, import or host; the credit stays Apache-2.0 with the repository's licence URL (`src/app/workflows/board_tables.py:169-171`); the calibration record `docs/research/issue-654-computer-use-calibration.json` holds numbers and model names only. No destructive operation in any commit; no `.claude/`, `.githooks/`, `.github/` or deploy-file change.

### My test
`tests/unit/test_terminalbench_41_security_654.py` (`422f710`): 14 hostile spellings of `leaderboard` are skipped and the exact one is a row; the old id is not attributed, and an artifact the seeded fixture makes servable stops being servable (`standings_problem`) once it holds three `terminalbench_4` rows; the refresh record forgets the old id and keeps the new one.

### Findings (delta)

#### BLOCKING
- none

#### MINOR
- none

#### PASS
- No secret, token or credential in the range (`make secrets` green); no new dependency or third-party import; no lock change.
- The parser of upstream input only narrows; its client's bounds and path checks are unchanged and still tested.
- The removed id fails closed at the boot check, at `/v1/boards`, in the public derive and in the refresh record.

### Risks queued (delta)
- **R48** (MEDIUM: a user could see a fabricated Terminal-Bench row at the top of `computer-use` if one is merged upstream before the first night) `src/app/workflows/refresh.py:777`, `:684`; `src/app/workflows/categories.py:222`: on the first night after the deploy, `computer-use`'s own board, roster and median and the declared board `terminalbench_4_1` are read as returning, so D-128, D-132, D-159 and D-253's caps judge nothing for them, and the loss guard then keeps whatever was published. D-263's rationale says the first night publishes "under the guards as they stand"; it does, but they are vacuous for this board that night. Remedy: the session that verifies the first night compares the published `terminalbench_4_1` rows with the 38 files of 2026-12-18 (`tb654-raw.json`'s `"4-1-0"` files, re-read from the repository) and files any row that is not one of them, or any new file, before the next deploy.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R27, R31-R38 (R37 is #631, MEDIUM), R40-R47 (R47 is #655). Carried, unchanged: M16, M17, M18, M19, M21, M22, M28, M34, M35.

### Gates (delta)
- [x] Secret scan: `make secrets` at `d1386b5`: `INF scanned ~25477011 bytes (25.48 MB) in 3.64s` / `INF no leaks found`.
- [x] `make deps` (pip-audit, every lock): `No known vulnerabilities found`.
- [x] `make slopsquat`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. The range adds no third-party import.
- [x] `make conformance`: `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s) [graded against this repository's workflows]`.
- [x] Default-deny preserved: no new route or field.
- [x] Permission matrix: no `.github/`, `.githooks/`, `.claude/` or deploy-file change; no destructive operation in any commit.
- [x] Prompt-injection hygiene: no LLM input added; the upstream field is compared, never echoed or executed.
- [ ] Auth/PII: not applicable (no such path).
- [x] SAST: `bandit` is not installed in the venv; `ruff check --select S` over the eight changed `src` files: `All checks passed!`
- [x] `make deploy-check` with this record in the tree: `deploy-check PASS: the security verdict and the milestone Tester's verdict are current for this tree` (security MINOR at `422f710`, Tester MINOR at `7f50cc9`, no code changed since). It passes with the seat's untracked `tb654-raw.json` moved aside; with it present the gate counts it as code changed since both heads, as it should for any untracked file in a tree being deployed.
- [x] Tests at `d1386b5`: the range's 14 changed test files with my file, `test_metr_removed.py`, `test_security_invariants.py`, `test_security_surface.py`, `test_refresh.py` and `test_refresh_boards.py`: 337 passed; my file alone: 17 passed; the commit hook's check at `422f710`: `check-fast PASS in 329.5s`.

### Acceptance criteria evidence (D-263, `docs/decisions.md`, the last ADR)
- Clause 1 (`terminalbench_4_1` keeps only `"4-1-0"` files, the rest skipped and counted): `src/app/clients/terminalbench.py:31-34`, `:162-163`. Tests: `tests/unit/test_terminalbench_41_654.py:32`; `tests/unit/test_terminalbench_41_security_654.py` (exact match).
- Clause 2 (`terminalbench_4` removed, the public artifact leaves it out): `src/app/workflows/board_tables.py:82-83`, `src/app/workflows/public.py:93`. Tests: `tests/unit/test_terminalbench_41_654.py:41`, `tests/unit/test_terminalbench_41_night_654.py:90`, `tests/unit/test_terminalbench_41_security_654.py` (boot refusal, record).
- Clause 3 (`computer-use` ranks on it; both families; the one submission board; not in `coding`): `src/app/workflows/categories.py:222`, `src/app/workflows/families.py:28`, `:33`, `src/app/workflows/refresh.py:238`. Tests: `tests/unit/test_terminalbench_41_654.py:49`, `tests/unit/test_submission_boards.py:163`; the first night `tests/unit/test_terminalbench_41_night_654.py:54`, `:68`.
- Clause 4 (`close_call` 3.2, `value_window` 10.0 from the record): `src/app/workflows/categories.py:229`. Test: `tests/unit/test_terminalbench_41_night_654.py:81`.

## Delta 2026-12-18c (#648, #647) (422f710..5bb47de)

**Reviewer:** Security-Reviewer subagent (`.claude/agents/Security-Reviewer.md`), the release seat for the deploy delta, light mode (D-257). I ran after the release Tester's delta for #648 and #647 (`0935e0e`, MINOR, M40 closed; verdict `649af50`, line cites `c0abf3f`, merged in `5bb47de`), on its head.
**Independent:** yes. I wrote none of this range's code, tests, ADRs or records, and none of its earlier verdicts. The record's frontmatter keeps `seat: independent`.
**Date:** 2026-12-18
**Range:** `422f710ce9c3be013800924665d0440a300e3cd7..5bb47de`, then my test commit `7d4a0a6`. Code the deploy gate counts, user-facing: `src/app/workflows/registry.py` only (#648 and #647: red test `1922e48`, fix `fabe8d0`, the Tester's test `0935e0e`), with two test files changed or added (`tests/unit/test_quant_host_suffix_648.py`, new; `tests/unit/test_registry_derived.py`, one assertion). Not user-facing, `422f710..1922e48`: the D-264 branch (`scripts/changed_tests.py`, the Makefile's `check-edit` and `check-commit`, `tests/unit/test_changed_tests.py`, docs and the PASS verdict `docs/reviews/enhancement-speed-commit-gate-security.md`); its owner bundle is not applied in this tree. `git diff --stat 422f710..1922e48 -- src ios Dockerfile fly.toml requirements pyproject.toml` is empty, and the image copies `src` only (`Dockerfile:15`), so nothing the app is served changes there.
Reviewed head (full): 7d4a0a6de7fb79a27ea52061ab77a024d8eeb6fa
**Reviewed head:** 7d4a0a6de7fb79a27ea52061ab77a024d8eeb6fa, my one test commit on `5bb47de`; nothing follows it on my branch but this record.
**Risk tier:** LOW by the brief (no HIGH path, `docs/project-brief.md:110`); read at MEDIUM depth because the range changes which model an upstream board's row is linked to, and the name a derived model is served under. No auth, PII, payment or migration path, so the section 11 senior-review trigger does not fire.
**Seat:** the worktree `review/release-delta-1218c-security` at `5bb47de`, under the session scratchpad, its own `.venv` built by `make install` from the hash-checked locks, its own untracked `advisor.db` (not committed). Probes ran in-process (`reconcile`, `derive_identity`, the module's regexes) on in-memory fixtures and on copies of the fresh build of 2026-12-18 (`seat-tester-648-fresh.db`, read only), from scripts kept outside the worktree. No server, no port, no network but the gate targets that need PyPI; the main checkout untouched.

**Verdict of this round:** MINOR. BLOCKING 0 · MINOR 1 new (M36, MEDIUM) · risks queued 1 new (R49, LOW). Nothing in the range blocks the deploy: M36 gives an upstream name no power it did not have (a board can already write the parent's own name), and no row of today's data reaches it. The file stays MINOR for the carried M16-M19, M21, M22, M28, M34, M35 and the new M36.

### The questions put to the seat
- **(a) The cut cannot reach a model that is not there, but it joins more than a host.** A row moves only when the words before the quantization word derive to a model already staged or registered (`targets`, `src/app/workflows/registry.py:1341`; the test `:1306`), only a price-less, non-curated score id is ever a child (`:1345`), and a curated parent takes the rows by `UPDATE ... WHERE model_id IS NULL` (`:1354`), so no linked row is re-pointed. A name the grammar refuses as a whole stays refused: a fine-tune (`ft:zeta-9-fp8-acme`) and a `-latest` name link to nothing, and a moving alias before the word (`deepseek-chat-fp8-acme`) joins nothing (my test). This is no new upstream power: a board that wants its row under `gpt-5-pro` can already write `GPT-5 Pro`, and 111 of the 112 curated rules already match `<display>-fp8-mini` by their own pattern, with or without this change (probed with `_before_quantization` patched to `None`). What is new is that everything after the word is read as a host, a size and a variant word too: M36. INV-54 is not loosened: its guard compares a board's rows by the model they link to, and a row joined here counts as a row of its parent like any other spelling; on the fresh build the only move is `hy4-fp8-modal_high` (one row on each of six Epoch boards) from `hy4-fp8-modal` to `hy4`, far under a quarter of any board.
- **(b) The regex is no worse than the one beside it.** `_QUANT_THEN_MORE` (`:1241`) is possessive throughout with one fixed alternation and a one-character lookahead; `search` over a run of separators is quadratic, exactly as the existing `_AFFIX_WORD` on the same string (timed: 1,000 / 2,000 / 4,000 separators, 0.9 / 3.4 / 13.1 ms for both; 4,000 repeated `-fp8` 0.0 ms). `_before_quantization` (`:1266`) runs it once per board spelling, after `_affix_forms` has already run the older one. The `part` it reads is not bounded before the registry (the boards cap payload bytes and row counts, not a name's length), which was already so: R49.
- **(c) The capitalised display stays inside `_DISPLAY` and cannot take another model's name.** `_capitalised` (`:946`) only calls `_media_words` (`:1020`), which returns the capitalised form only when it fullmatches `_DISPLAY` and derives back to the same id (`:1029`); otherwise the candidate already bounded at `:995` is kept, and `_register_derived` still refuses a model with no bounded name (`:1370`). Since the grammar lower-cases and reads spaces as dashes, two different ids cannot share a verified display. Replayed over the fresh build with every link and model cleared: 542 models (543 before, `hy4-fp8-modal` gone), two displays changed (`DeepSeek V4.1 Flash 1214`, `Mistral 5 Flash`), none outside `_DISPLAY`, no two displays equal case-insensitively or with punctuation stripped. My test pins it for a 70-character slug, mixed-case words, a dotted version, a dotted route and two slugs one word apart.
- **(d) No cited invariant test is weakened.** `tests/unit/test_registry_derived.py` holds INV-58's and INV-59's cited tests (`docs/security-invariants.md:111-112`); none of them changed. The one changed assertion is in `test_a_derived_models_name_carries_no_dash_effort` (`:311`), which the register does not cite: `zeta-9` becomes `Zeta 9`, and the test still asserts that no effort is in the name and that the score keeps `xhigh`. INV-58's bound ("a spelling of the model ... at most 64 characters of a closed alphabet, read as the same model") holds for the capitalised form, which is the last segment re-cased and re-spaced and verified by the grammar, as #544's media names already were.
- **(e) Nothing else.** No new route, field, query parameter, dependency, import or host; the duplicates list goes to the operator's build report (`src/app/workflows/build.py:174`), never to `/v1` or the app. No destructive operation in any commit; no `.claude/`, `.githooks/`, `.github/`, deploy-file or lock change.

### My test
`tests/unit/test_quant_host_security_648.py` (`7d4a0a6`): a fine-tune and a `-latest` name whose cut names a registered model link to nothing; a moving alias before the quantization word joins nothing; a cut naming no staged or registered model moves no row and registers nothing; a priced slug's capitalised display is a bounded spelling that derives back to its own id (six slugs); two slugs one word apart keep two names.

### Findings (delta)

#### BLOCKING
- none

#### MINOR
- **M36** (MEDIUM: a user could see one model's score under another served model) `src/app/workflows/registry.py:1241`, `:1302-1309`, `:1322` -- every word after a quantization word is read as a host, so a parameter size or a variant word after it joins the parent. Probed: `zeta-9-fp8-70b` and `zeta-9-fp8-7b` both link to the priced `zeta9`, where D-258 clause 3 says two sizes are a possible duplicate and never joined (without `fp8` they stay apart and are listed: `zeta9-70b ~ zeta9`, `zeta9-7b ~ zeta9`); the report then lists the self-pair `zeta9 ~ zeta9` (`:1322` reads the new `certain` entry). A variant joins a curated model: `o3-fp8-mini` links to `o3` (before: its own model `o3-fp8-mini`). Not exploitable beyond what a board can already do by writing the parent's name, and no row of the fresh build reaches it. Remedy: join through the cut only when what follows the quantization word holds no `_SIZE_WORD` and the name with only that word removed derives to no staged or registered model other than the cut's; otherwise list the pair as a possible duplicate. Whether a variant word (`mini`) may ever count as a host is the owner's rule of 2026-12-14 to confirm; the size case contradicts D-258 clause 3 as written. For an issue.

#### PASS
- No secret, token or credential in the range (`make secrets` green); no new dependency or third-party import; no lock change.
- A row is joined only to a model already staged or registered, never re-pointed once linked, and never from a name the grammar refuses.
- The served display stays a bounded spelling that reads as its model; the D-264 commits change nothing the image carries.

### Risks queued (delta)
- **R49** (LOW: no user sees it) `src/app/workflows/registry.py:1241`, `:1235` -- `_QUANT_THEN_MORE` and `_AFFIX_WORD` are quadratic in a run of separators, and a board name reaches them with no length cap (13 ms at 4,000 separators; about 8 s at 100,000 by the quadratic, not timed). Pre-existing for `_AFFIX_WORD`; the new regex doubles the cost, no more. Remedy: cap a board name's length at the registry's door (the display bound is already 64). For `docs/later.md`.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R27, R31-R38 (R37 is #631, MEDIUM), R40-R48 (R47 is #655, R48 the first night of `terminalbench_4_1`). Carried, unchanged: M16, M17, M18, M19, M21, M22, M28, M34, M35.

### Gates (delta)
- [x] Secret scan: `make secrets` at `5bb47de`: `INF scanned ~25560319 bytes (25.56 MB) in 3.36s` / `INF no leaks found`.
- [x] `make deps` (pip-audit, every lock): `No known vulnerabilities found`.
- [x] `make slopsquat`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. The range adds no third-party import.
- [x] `make conformance`: `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s) [graded against this repository's workflows]`.
- [x] Default-deny preserved: no new route or field.
- [x] Permission matrix: no `.github/`, `.githooks/`, `.claude/` or deploy-file change; no destructive operation in any commit.
- [x] Prompt-injection hygiene: no LLM input added; the board name is matched and re-cased, never echoed as free text or executed.
- [ ] Auth/PII: not applicable (no such path).
- [x] SAST: `bandit` is not installed in the venv; `ruff check --select S` over `src/app/workflows/registry.py` and my test: `All checks passed!`; `make lint typecheck` green.
- [x] Tests at `5bb47de` with my file: the registry, display, alias, affix, duplicate and score-only files with `test_security_invariants.py` and `test_refresh_board_ids.py`: 530 passed; my file alone: 11 passed; the commit hook's `make check-fast` passed on my commit `7d4a0a6` (exit 0).
- [x] `make deploy-check` with this record in the tree: `deploy-check PASS: the security verdict and the milestone Tester's verdict are current for this tree` (security MINOR at `7d4a0a6`, Tester MINOR at `0935e0e`, no code changed since). `make check-records`: `check_records PASS [repo]: no findings`.

### Acceptance criteria evidence (#648 and #647)
- #648 (1) a host after a quantization word joins a registered model: `src/app/workflows/registry.py:1241`, `:1266`, `:1302-1307`. Tests: `tests/unit/test_quant_host_suffix_648.py:57`, `:65`.
- #648 (2) with none registered it stands and is listed, only when its left side registered: `registry.py:1309`, `:1542`. Tests: `test_quant_host_suffix_648.py:71`, `:109`; `tests/unit/test_quant_host_security_648.py` (no row moves to an unregistered cut).
- #648 (3) no quantization word, no strip: `registry.py:1241` (the word is required). Test: `test_quant_host_suffix_648.py:79`.
- #647 a priced lower-case slug is capitalised, bounded, dotted slugs and score-only models keep their spelling: `registry.py:946-955`, `:1029`, `:1370`. Tests: `test_quant_host_suffix_648.py:87`, `:94`, `:101`; `tests/unit/test_registry_derived.py:311`; `tests/unit/test_quant_host_security_648.py` (bounded and distinct).

## Re-verify 2026-12-18c (M36) (7d4a0a6..e29bf74)

**Reviewer:** Security-Reviewer subagent, the same seat as the delta above, re-verifying its own M36 (AGENTS.md section 4: a finding goes back to the reviewer who made it).
**Independent:** yes. I wrote none of the fix or its test.
**Date:** 2026-12-18
**Range:** `7d4a0a6..e29bf74`: the merge of my record `7d65768`, the red test `a5fabe0` (`tests/unit/test_quant_host_suffix_648.py::test_a_size_after_a_quantization_word_is_no_host`) and the fix `e29bf74` (`src/app/workflows/registry.py`; R49 and the Tester's L30 as `docs/later.md` rows). Merged into my seat with `git merge e29bf74` (a fast-forward).
Reviewed head (full): e29bf74e8f310f6d75777edd0a7e640d460730a7
**Reviewed head:** e29bf74e8f310f6d75777edd0a7e640d460730a7; nothing follows it on my branch but this record.

**Verdict of this round:** MINOR. M36 closed for the size spelling it named; BLOCKING 0 · MINOR 1 new (M37, MEDIUM) · risks queued 1 new (R50). Nothing blocks the deploy.

### What I checked
- **The fix does what M36 asked, for `<N>b` sizes.** `_before_quantization` (`src/app/workflows/registry.py:1266`) now returns None when the words after the quantization word hold a `_SIZE_WORD` (`:1272`). Probed on in-memory fixtures with `zeta9` priced: `zeta-9-fp8-70b` with `zeta-9-fp8-7b` stay apart (`zeta9-fp8-70b`, `zeta9-fp8-7b`) and are both listed against `zeta9`, as D-258 clause 3 says; one size alone (`zeta-9-fp8-70b`, `zeta-9-fp8-70B_high`) joins `zeta9` by clause 3's own one-size rule; `zeta-9-fp8-acme-70b` and `zeta-9-fp8-1.5b-acme` stay apart; `zeta-9-fp8-acme` and `hy4-fp8-modal_high` still join. The self-pair `zeta9 ~ zeta9` is gone: it came from `_sized_joins` (`:1327`) reading a `certain` entry that a sized name no longer gets. The new guard in `_duplicates` (`:1548`) cannot fire on a hosted pair, since `_affix_targets` already skips a cut that is its own id (`:1309`); it is harmless.
- **The real data does not move.** Replayed over a copy of the fresh build with every link cleared: 542 models, the same diff as before the fix (`hy4-fp8-modal` gone; `DeepSeek V4.1 Flash 1214`, `Mistral 5 Flash`), no display outside `_DISPLAY`, no collision, no hosted pair.
- **No security-invariant test is touched.** The range changes `test_quant_host_suffix_648.py` only (not cited in `docs/security-invariants.md`). My `tests/unit/test_quant_host_security_648.py`, the author's file, `test_registry_derived.py`, `test_display_names.py`, `test_moving_aliases.py`, `test_security_invariants.py` and `test_refresh_board_ids.py`: 197 passed.

### Findings (re-verify)

#### BLOCKING
- none

#### MINOR
- **M36** CLOSED by `e29bf74` (`registry.py:1272`), test `tests/unit/test_quant_host_suffix_648.py:122`.
- **M37** (MEDIUM: a user could see one size's score under another, as M36) `src/app/workflows/registry.py:1272` with `_SIZE_WORD` (`:1242`) -- the size check reads only `<N>b` and `<N>b-a<M>b`. A mixture-of-experts size or an active-parameter count is still read as a host: `zeta-9-fp8-8x7b` and `zeta-9-fp8-8x22b` both link to `zeta9`, though without `fp8` they stay apart (`zeta9-8x7b`, `zeta9-8x22b`); `zeta-9-fp8-a3b` joins too. Same bound as M36: no new upstream power, no row of today's data. Remedy: in the cut, refuse any word after the quantization word that starts with a digit or reads `a<N>b`, `<N>x<M>b` (or widen `_SIZE_WORD` for the whole sized path, which has the same gap without the quantization word). For an issue.

#### PASS
- The fix narrows the join only: it can make a name stay apart, never join one that did not join before.
- No secret, dependency, import, route or field added.

### Risks queued (re-verify)
- **R50** (MEDIUM if the owner rules otherwise; no change today) `src/app/workflows/registry.py:1241` -- a variant word after a quantization word is read as a host: `o3-fp8-mini` links to the curated `o3`. This is the owner's rule of 2026-12-14 as written, and the coordinator has put the variant question to the owner; I do not hold it a blocker, since a board can already name the parent outright and no row of today's data reaches it. If the owner rules that a variant is not a host, a word list cannot carry it (a host list is what #648 refused); the safer shape is to join only when the words after the quantization word derive no model staged or registered.
- R49 is a `docs/later.md` row (`e29bf74`). Unchanged: everything carried above.

### Gates (re-verify, at `e29bf74`)
- [x] `make secrets`: `INF scanned ~25580786 bytes (25.58 MB) in 3.51s` / `INF no leaks found`.
- [x] `make deps`: `No known vulnerabilities found`.
- [x] `make slopsquat` (`DEVFLOW_FRESH=1`, not the cached pass): `slopsquat PASS: 20 declared dependency(ies), 0 suspect`.
- [x] `make conformance`: `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s) [graded against this repository's workflows]`.
- [x] SAST: `ruff check --select S src/app/workflows/registry.py`: `All checks passed!`
- [x] Permission matrix, default-deny: no route, field, workflow, hook or deploy-file change.
- [ ] `make deploy-check` with this record in the tree: the security leg passes (`security: docs/reviews/release-security.md MINOR at e29bf74, no code changed since`), and the gate FAILS on the Tester's leg: `deploy-check FAIL: 1 file(s) changed since the reviewed head 0935e0e of docs/reviews/release-tester.md (tester (light mode)): src/app/workflows/registry.py`. The fix `e29bf74` changes `src`, so the release Tester owes a delta from `0935e0e` before the deploy.

### Acceptance criteria evidence (M36)
- Two sizes after a quantization word are not joined, and no self-pair is listed: `src/app/workflows/registry.py:1272`, `:1548`. Test: `tests/unit/test_quant_host_suffix_648.py:122`; my probes above.

## Delta 2026-12-18e (#660 D-264) (6fdc45a..0a958a4)

**Reviewer:** Security-Reviewer subagent (`.claude/agents/Security-Reviewer.md`), the release seat for the deploy delta, light mode (D-257). I ran after the release Tester's delta 2026-12-18e (`0a958a4`, MINOR, its M41 closed by that test; verdict `0426da9`), on its head.
**Independent:** yes. I wrote none of this range's code, tests, ADRs or records, and none of its earlier verdicts (the three rounds of `docs/reviews/enhancement-speed-commit-gate-security.md` were another seat's). The record's frontmatter keeps `seat: independent`.
**Date:** 2026-12-18
**Range:** `6fdc45a7a8dfb2398c29b1ff530a4dd4b23db660..0a958a4399f53d76f0d071414ed19dd67cfee9d1` on `enhancement/speed-commit-gate-main`, then my test commit `3f27a05`. The range holds the docs that merged #656 (`f563968`), D-264's ADR `c5b84d4`, the red test `7df255f`, the change `0e39dd2` and its two review fixes `0c23c39`, `0f8dc6f` (the old #661 branch's `2179ee6..cf53b28`, cherry-picked onto `main`), the owner's bundle `1fe06f9`, and the release Tester's test `0a958a4`. Code the deploy gate counts: `.claude/settings.json`, `.githooks/commit-msg`, `.githooks/post-rewrite`, `Makefile`, `conformance/test-hook-claims.py`, `scripts/changed_tests.py` (new), `scripts/commit_gate.py`, and four test files (`test_changed_tests.py` new, `test_commit_gate.py`, `test_post_rewrite_hook.py`, `test_wave_check_m21_rules.py`). No change to `src/`, `ios/`, `data/`, `.github/`, `.githooks/pre-push`, `Dockerfile`, `fly.toml`, `pyproject.toml`, `requirements/` or `docs/security-invariants.md` (`git diff --stat 6fdc45a 0a958a4 -- ...` empty); no test deleted (the one removed `def test_` is the rename `test_the_hook_runs_only_the_three_gates` to `..._four_gates`).
Reviewed head (full): 3f27a05428d30f314c9a04492eabde6ac401b202
**Reviewed head:** 3f27a05428d30f314c9a04492eabde6ac401b202, my one test commit on `0426da9` (the Tester's verdict on `0a958a4`); nothing follows it on my branch but this record.
**Risk tier:** LOW by the brief (no HIGH path, `docs/project-brief.md:110`); read at MEDIUM depth because the range changes which checks the commit-msg and post-edit hooks run, and adds a script whose output decides how much of the suite a commit meets. No auth, PII, payment or migration path, so the section 11 senior-review trigger does not fire. No served code changes: the deployed engine's behaviour is identical before and after the range.
**Seat:** the worktree `review/release-delta-1218e-security` at `0426da9`, under the session scratchpad, its own `.venv` built by `make install` from the hash-checked locks, its own gitignored `advisor.db`. The seat's `core.hooksPath` is the owner checkout's `.githooks`, whose `commit-msg`, `post-rewrite` and `pre-push` are byte-identical (`cmp`) to the range's; my commit `3f27a05` went through `commit-msg` -> `make check-commit` (`check-commit PASS`, 2,790 passed, 1 skipped). Probes ran from the seat; the main checkout, launchd, Fly and GitHub were not touched; no network beyond the gate targets that need PyPI.

**Verdict of this round:** PASS for the delta. BLOCKING 0 · MINOR 1 new (M38, closed by my test) · risks queued 0 new. Nothing in the range blocks the deploy. The file stays MINOR for the carried M16-M19, M21, M22, M28, M34 and M35.

### The owner's bundle is the reviewed patch
- `git diff 1fe06f9^ 1fe06f9` is **byte-identical** (`cmp`) to `build/owner-bundle/d8dc70c35836.patch`, whose sha256 is `d8dc70c35836ef63821d6b67341ac482dd158b7b13e72193ff578cd0498c00c0`, the `**Reviewed patch:**` of round 3 (PASS) in `docs/reviews/enhancement-speed-commit-gate-security.md`. `git patch-id --stable` agrees (`9ede3e2d...`), and the patch applied with `git apply --cached` to `1fe06f9^`'s tree yields `1fe06f9`'s tree (`022d680...`).
- The rest of the code is the code round 3 reviewed: `git diff cf53b28 1fe06f9` (round 3's reviewed head against the bundle commit) touches, among code, only the bundle's nine files (patch-id equal to the patch) and the Terminal-Bench 4.1 work (#654/#659) that `cf53b28`'s base carried and `main` does not; `scripts/changed_tests.py`, `Makefile` and `tests/unit/test_changed_tests.py` (before `0a958a4`) are identical. The cherry-pick onto `main` therefore changed no reviewed line.

### Nothing in the delta weakens a gate
- **`make gate`, `make check`, pre-push and CI run everything.** `gate:` (`Makefile:338`) and `check:` (`Makefile:56`, including `conformance`, `test`, `swift-test`, `client-decls`) are unchanged; `.githooks/pre-push` (`make gate`) and `.github/` are untouched. D-264 clause 3 holds.
- **The commit-msg allow list** (`.githooks/commit-msg`, the `case "$target"`) gains exactly one literal, `check-commit`; any other name HEAD's gate prints is still refused, and the gate is still HEAD's copy (`git show HEAD:scripts/commit_gate.py`). `tests/unit/test_commit_gate.py::test_the_hook_runs_only_the_four_gates` holds it (renamed, not weakened). The staged paths are read NUL-separated from the index git is committing, before `GIT_INDEX_FILE` is cleared.
- **`check-commit` fails closed on the script.** `Makefile` `check-commit`: a non-zero exit of `changed_tests.py` (2, or 1 on any uncaught exception) or the answer `ALL` runs the whole `check-fast`; `set -f` stops globbing of the selection; every selected path starts `tests/`, so no word is an option; a path that splits on a space makes pytest fail, refusing the commit. The selection runs under `$(OFFLINE_RUN)` with `MODEL_RANKING_REQUIRE_ARTIFACT=1` and `addopts`' `--dist loadgroup` (`pyproject.toml:181`), so serial groups stay serial. The `check-fast` legs it keeps include `conformance`, so INV-82's `conformance/test-hook-claims.py` still runs at every code commit.
- **`changed_tests.py`'s fail-closed paths, probed on this tree** (`--root` the seat): `scripts/commit_gate.py`, `Makefile`, `ios/Engine/X.swift`, `tests/README.md` -> `ALL` (outside `src/app` and `tests`); `tests/conftest.py` -> `ALL`; `tests/skips.py` -> `ALL` (a conftest reaches it); `docs/security-invariants.md` -> `ALL`; `src/app/nonexistent.py` and `src/app/api/main.py` -> `ALL` (gone); `src/app/../../scripts/commit_gate.py` -> `ALL` (not a module); `docs/x.md` alone -> empty, the docs-only case `commit_gate.py` routes to `check-docs` before this runs; `src/app/workflows/rank.py` -> 203 test files, with `docs/a.md` beside it the same 203; a staged test -> itself and the 59 test files `docs/security-invariants.md` cites. The empty index and an unparseable file are held by the Tester's `test_an_empty_index_and_an_unparseable_file_run_everything` (`tests/unit/test_changed_tests.py`, `0a958a4`). The script parses with `ast` only and executes nothing it reads.
- **The post-rewrite re-check** (`.githooks/post-rewrite`): `check-commit` is the one target for which `needed == ran` is not read as covered, and it re-runs over the amended commit's paths against its parent (`CHECK_COMMIT_PATHS_FILE`); anything unreadable still runs `check-fast`. `tests/unit/test_post_rewrite_hook.py` passes (part of 74 passed with `test_changed_tests.py` and `test_commit_gate.py`).
- **The post-edit hook** runs `make check-edit` (lint and types; the records leg for a document) by the owner's ruling, D-264 clause 1; its fail-closed shell (no `make`, no Python) is unchanged, and `conformance/test-hook-claims.py` now pins `check-edit` (`POST_GREEN`, `POST_FAILED`, `fake-make-args: check-edit`), a target rename with the assertion kept. The settings' allow list gains two exact entries, `Bash(make check-edit)` and `Bash(make check-commit)`, no wildcard; the deny list and the guards are untouched.

### Findings (delta)

#### BLOCKING
- none

#### MINOR
- **M38** `scripts/changed_tests.py:50` and `scripts/commit_gate.py:52`: the two scripts keep the same `CODE_DIRS` tuple by hand, with no gate comparing them (AGENTS.md section 3.5: a hand-kept list beside the thing it guards). The drift fails OPEN: a directory added to the gate's list alone would route a Markdown-only commit there to `check-commit`, and `changed_tests.py` would skip that path and select no test, so the commit would meet lint, types, records and conformance but no test. Not exploitable and not user-visible (the push gate and CI run everything); MINOR because it is a fail-open path in a control. **Closed** by my test `3f27a05`, `tests/unit/test_changed_tests_security_660.py`: it derives the directories from `commit_gate.py`'s literal (failing on an empty or missing one), requires the two sets equal, and requires `ALL` for Markdown under each gate directory (9 passed). Fault injected: `.githooks/` removed from `changed_tests.py`'s tuple turns two cases red (the equality and `[.githooks/]`); restored, `git status` clean.

#### PASS
- No secret, token or credential in the range (`make secrets` green); no new dependency or third-party import (`changed_tests.py` uses `argparse`, `ast`, `re`, `subprocess`, `sys`, `pathlib` only); no lock change.
- No route, field, input or served code changes; the deployed engine is unaffected.
- No destructive operation in any commit; no `.github/` or deploy-file change; the `.claude/` and `.githooks/` changes are exactly the owner's reviewed bundle, applied by the owner's commit.

### Risks queued (delta)
- none new. Carried from the enhancement review and accepted there, already rows in `docs/later.md`: its R1 (`check-commit` runs the work tree's `changed_tests.py`, so a commit that changes the selector is judged by its new copy; such a commit stages `scripts/` and an unchanged rule answers `ALL`), R3 (`CHECK_COMMIT_PATHS_FILE` read from the environment) and R4. D-264's own mitigation (a test reaching code only through a subprocess or a data file is met at the push, not the commit) stands.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R27, R31-R38, R40-R47. Carried, unchanged: M16, M17, M18, M19, M21, M22, M28, M34, M35.

### Gates (delta)
- [x] Secret scan: `make secrets` at `0426da9`: `INF scanned ~25515656 bytes (25.52 MB) in 8.06s` / `INF no leaks found`.
- [x] `make deps` (pip-audit, every lock): `No known vulnerabilities found`.
- [x] `make slopsquat`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. The range adds no third-party import.
- [x] `make conformance` (with the bundle applied): `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s) [graded against this repository's workflows]`.
- [x] Default-deny preserved: no new route or field.
- [x] Permission matrix: the `.claude/`/`.githooks/` change is the owner's own reviewed bundle; no `.github/` or deploy-file change; no destructive operation.
- [x] Prompt-injection hygiene: no LLM input; the new script parses repository files with `ast` and runs none of them.
- [ ] Auth/PII: not applicable (no such path).
- [x] SAST: `bandit` is not installed in the venv; `ruff check --select S scripts/changed_tests.py scripts/commit_gate.py`: `All checks passed!`
- [x] `make deploy-check` before this record: the security leg failed on exactly the seven code files above since `6fdc45a`, the Tester leg passed (`release-tester.md MINOR at 0a958a4, no code changed since`); this record moves the security head to `3f27a05`.
- [x] Tests: `tests/unit/test_changed_tests.py`, `test_commit_gate.py`, `test_post_rewrite_hook.py`: 74 passed; my file 9 passed; `test_issue_588_param_ids.py` passed; the commit hook's `check-commit` at `3f27a05`: PASS.

### Acceptance criteria evidence (D-264, `docs/decisions.md:7484`)
- Clause 1 (an edit runs `check-edit`): `.claude/settings.json` (PostToolUse command, bundle `1fe06f9`), `Makefile` `check-edit`. Test: `conformance/test-hook-claims.py` (`POST_GREEN`, `fake-make-args: check-edit`).
- Clause 2 (a code commit runs `check-commit`; fails closed): `scripts/commit_gate.py:79` (`return "check-commit"`), `scripts/changed_tests.py` (`staged_modules`, `select`, `invariant_tests`, `main`), `Makefile` `check-commit`, `.githooks/commit-msg` (allow list, paths file), `.githooks/post-rewrite`. Tests: `tests/unit/test_changed_tests.py` (`test_what_it_cannot_map_runs_everything`, `test_without_a_register_of_cited_tests_everything_runs`, `test_an_empty_index_and_an_unparseable_file_run_everything`, `test_the_paths_file_is_read_in_place_of_the_index`), `tests/unit/test_commit_gate.py::test_the_hook_runs_only_the_four_gates`, `tests/unit/test_post_rewrite_hook.py`, `tests/unit/test_changed_tests_security_660.py` (M38).
- Clause 3 (push and CI unchanged): `Makefile:56` (`check:`), `Makefile:338` (`gate:`), `.githooks/pre-push`, `.github/` untouched in the range.

## Delta 2026-12-18f (#651 D-265, #662) (e29bf74..83e88f8)

**Reviewer:** Security-Reviewer subagent (`.claude/agents/Security-Reviewer.md`), the release seat for the deploy delta, light mode (D-257). I ran after the release Tester's delta 2026-12-18f (`83e88f8`, MINOR, its M42 closed by that test, L34 open; verdict `d83ab58`, line cites `2c3a4a9`), on its head.
**Independent:** yes. I wrote none of this range's code, tests, ADRs or records, and none of its earlier verdicts. The record's frontmatter keeps `seat: independent`.
**Date:** 2026-12-18
**Range:** `e29bf74e8f310f6d75777edd0a7e640d460730a7..83e88f89159e10a041f84c4f4e6b5081378dd9e7` on `integration/agentic-1218`: D-265's ADR `3e2c20a`, #651's red test `491f528` and fix `927c0b4`, #662 and R50's red test `c5194c1` and fix `1cc6d09`, the merge `7229ec7` of the D-264 speed branch (#664), and the Tester's test `83e88f8`. Code the deploy gate counts (18 files by `make deploy-check`): `src/app/clients/{arena,arena_slices,datacurve}.py`, `src/app/workflows/{board_tables,build,categories,families,registry}.py`, the test support file `tests/unit/agentic_board.py`, four cited test files, and the merge's `.claude/settings.json`, `.githooks/{commit-msg,post-rewrite}`, `conformance/test-hook-claims.py`, `scripts/commit_gate.py`. No change to `ios/`, `data/`, `.github/`, `Dockerfile`, `fly.toml`, `pyproject.toml`, `requirements/` or `docs/security-invariants.md`.
Reviewed head (full): 83e88f89159e10a041f84c4f4e6b5081378dd9e7
**Reviewed head:** 83e88f89159e10a041f84c4f4e6b5081378dd9e7, the Tester's test commit; I added no test (both new findings need a code fix, which is the author's).
**Risk tier:** LOW by the brief (no HIGH path, `docs/project-brief.md:110`); read at MEDIUM depth because the range takes a new upstream-controlled string into the served `evidence_date`, rescales a served board, adds a refusal to the D-156 carry, and changes which board rows the registry joins. No auth, PII, payment or migration path, so the section 11 senior-review trigger does not fire.
**Seat:** the worktree `review/release-delta-1218f-security` at `2c3a4a9`, under the session scratchpad, its own `.venv` built by `make install` from the hash-checked locks, its own gitignored `advisor.db` (Agent Arena rows x100). Probes ran from the seat, in-process, with `app.__file__` checked to resolve into the seat; the e29bf74 comparison ran on a `git archive` export of `src` and `tests` under the scratchpad. The main checkout, launchd, ports 8080/8090, Fly and GitHub were not touched.

**Verdict of this round:** MINOR for the delta. BLOCKING 0 · MINOR 2 new (M39, M40, both MEDIUM by D-257 clause 4 and unreachable on today's data) · M37 closed for sizes between separators · risks queued 2 new (R51, R52, LOW). Nothing in the range blocks the deploy. The file stays MINOR for the carried M16-M19, M21, M22, M28, M34, M35 and the new M39, M40.

### DeepSWE's date (#651, D-265 clause 1)
- `src/app/clients/datacurve.py:110-119` `_newest_job_date`: the value must be a `str` of at most 40 characters that `_JOB_TIME` (`:47`) matches in full, and its date part must pass `dt.date.fromisoformat`; anything else is `None`, and `_row` (`:122`, `run_date=board_date` at `:140`) then stores the rows undated, as before #651. `board` is a `dict` by then (`:89-92` raise otherwise). The pattern has no nested or overlapping quantifier and is `fullmatch`ed on at most 40 characters: linear, 0.9 us on a 40-digit string.
- Probed, every one no exception: `None`, `5`, a list, a dict, `{}`, `[]` as `latest_job`, a megabyte string, `2026-09-01`, a trailing newline, seven fraction digits, `2026-02-30`, `0000-01-01`, Arabic-Indic and full-width digits -> undated. The stored value then meets `_calendar_date` (`src/app/workflows/ingest.py:93`) like every client's date.
- What it does not refuse is M40 below: an impossible time of day (`2026-09-01T99:99:99Z` -> `2026-09-01`) and a future day (`2099-01-01T00:00:00Z` -> `2099-01-01`). A future-dated board stays in its family without leading or making it fresh (`src/app/workflows/families.py:142-158`, D-260), and `/v1/categories` names it "dated N days in the future" (`src/app/adapter/main.py:1063`), so the effect is a wrong date shown, never a board promoted.

### Agent Arena in IPS points (D-265 clause 4)
- `src/app/clients/arena.py:404` checks the band on the source's own value (`not band[0] < rating < band[1]`, after the type, bool and finiteness checks at `:398-401`), and only then stores `float(rating) * scale` (`:413`). `scale` is `ArenaSlice.scale` (`src/app/workflows/board_tables.py:231-233`): `IPS_SCALE` (100) for an `ips` board, 1 for every Elo board; `arena_slices.py:309` passes it. A hostile value outside -1..1 is still refused and counted before any multiplication; the largest stored value is below 100.
- `src/app/workflows/build.py:384-395` `_ips_before_scale` and `:333`: the carry refuses (returns `absent`, the night's own-board guard reports it) a live board whose every `ips` value is a number strictly inside -1..1. It cannot carry a board in fractions: the client's band is strictly exclusive too (`arena.py:404`), so a stored fraction never reaches the edge the test reads. It does not drop any of today's boards: on the seat's artifact all six agent boards read `False` as stored and `True` divided by 100; an empty table, a missing column, `1.0`, `-1.0`, `True`, a string, `None` and `nan` read `False` (non-finite rows are refused by `_as_stored` first). Its only cost is R51. It reads our own live artifact, never upstream text, and is consulted only on a night whose fetch already failed.
- A deploy of this code on data built before it would rank fractions under thresholds in points; `scripts/deploy_hosted_engine.sh` refuses data another release built unless `DEPLOY_ACCEPT_DATA_FROM` names it (`:21`, `:144-147`): R52.

### `agentic-coding` on Arena's agent board (D-265 clauses 2, 3, 5)
- `src/app/workflows/categories.py:135-154` and `src/app/workflows/families.py:30` change constants only: no new source, route, field, parameter or input; `arena_agent` is a board the build already fetches, bounds, credits and serves on `/v1/boards`. `ranking_effort` is dropped, so `/v1/boards` serves DeepSWE at each model's best run, which the ADR states. No served field is added.

### The quantization cut (#662, R50)
- `src/app/workflows/registry.py:1277-1288`: `_WORD_BREAK.split` (`:1254`) and one `fullmatch` of `_CUT_SIZE` (`:1246`) per word are linear; timed against `e29bf74` on 1,000 to 1,000,000-character names made of separator runs, digit runs, `1x` and `a1` runs, `- ` runs, `1.` runs and repeated `-fp8`: the worst is 67 ms at a megabyte (`e29bf74`: 20 ms), the same order, so M34's posture is unchanged and nothing quadratic is new.
- The change only narrows joins for names whose words are separated by `-`, `_` or blanks: a cut that does not stop joins only a staged or registered target (`:1325`), as at `e29bf74`, and one that stops goes to the possible-duplicate list. It widens one: M39.
- On the seat's artifact (5,797 distinct names in `scores`, `pricing`, `models`) seven names carry a quantization word followed by more words, all separated by `-` or `_` only; none takes M39's shape, so nothing served today is joined wrongly.

### The test edits and the merge
- No assertion of a test `docs/security-invariants.md` cites changed. The four cited files touched (`test_api_v1.py`, `test_board_standings.py`, `test_refresh.py`, `test_public_artifact.py`) gain only the fixture line `ingest_agent(...)` in `_seeded_db` (`tests/unit/test_api_v1.py:163`), `monkeypatch`-scoped pins (`tests/unit/agentic_board.py:60-62`, `monkeypatch.setitem` of `CATEGORIES` for that test only), and a `LEFT_OUT` plant that strengthens the left-out case; none of the edited test functions is cited by name. All 59 cited files at the head: 2,779 passed, 3 skipped (environment skips).
- The merge `7229ec7` (parents `1cc6d09`, `19b034d`): every file it changed outside `docs/` is byte-identical to the second parent, and `git diff 3f27a05 19b034d` over `src ios scripts .claude .githooks Makefile conformance tests Dockerfile fly.toml requirements pyproject.toml .github` is empty: it brought exactly the code reviewed PASS as the delta 2026-12-18e, and nothing in `src/` or `ios/`.
- The Tester's `83e88f8` adds one test file (`tests/unit/test_quant_cut_variants_tester_651.py`) and no code.

### Findings (delta)

#### BLOCKING
- none

#### MINOR
- **M39** (MEDIUM: a user could see one size's score under another, as M36 and M37; unreachable on today's data) `src/app/workflows/registry.py:1254` with `:1286-1287` -- #662's word split breaks only on `-`, `_` and blanks, so a size or variant word followed by any other character is one word that neither `_CUT_SIZE` nor `_VARIANT_WORDS` matches, and the cut joins. This is a regression for `(`: `e29bf74`'s `_SIZE_WORD` lookahead (`:1242`, `(?=[-_\s(]|\Z)`) stopped it. Reproduced through `reconcile`: `zeta-9-fp8-70b(beta)`, `zeta-9-fp8-7b(beta)` and `Zeta 9` were three models at `e29bf74` (`zeta9-fp8-70b-beta`, `zeta9-fp8-7b-beta`, `zeta9`); at `83e88f8` all three rows link to `zeta9`, and `report.duplicates` is empty, so the merge is silent. Already joined at both heads, in the same class: `zeta-9-fp8-8x7b(x)` with `-8x22b(x)`, `-70b:free` with `-7b:free`, and `-mini(beta)`, `-mini.v2`, `-mini:free`, `-pro/x`, all onto `zeta9`, against D-258 clause 3 and the owner's R50 answer. Not BLOCKING: no name on the seat's artifact takes the shape. Remedy (probed in-process, not committed): break words on any character that is not a letter or digit, keeping a dot only between digits, e.g. `re.compile(r"[^0-9A-Za-z.]+|(?<!\d)\.|\.(?!\d)")`; with it all ten probe names stay apart from `zeta9` and the 46 tests of `test_quant_cut_stops_662.py`, `test_quant_cut_variants_tester_651.py`, `test_quant_host_suffix_648.py` and `test_quant_host_security_648.py` pass. A red test with the two `(beta)` sizes is owed with the fix.
- **M40** (MEDIUM: the date would be shown; unreachable today, only Datacurve's own file can set it) `src/app/clients/datacurve.py:47` and `:114-117` -- `_JOB_TIME` checks the time's shape but not its values, and nothing bounds the day: `2026-09-01T99:99:99Z` dates the board `2026-09-01`, against D-265 clause 1 ("a file whose newest job has no readable ISO 8601 time leaves the rows undated"), and `2099-01-01T00:00:00Z` dates every DeepSWE row 2099-01-01. The served effect is bounded (see "DeepSWE's date"), and every other client's date meets the same unbounded `_calendar_date`, but #651's date is new and its ADR promises the stricter reading. Remedy: after the match, parse the whole value with `dt.datetime.fromisoformat(finished.replace("Z", "+00:00"))` (`ValueError` -> `None`) and take its UTC day; refuse a day after the fetch day. A test with both values is owed with the fix.

#### PASS
- No secret, token or credential in the range (`make secrets` green); no new dependency or third-party import (`datacurve.py` adds the standard `datetime`); no lock change.
- No route, field, query parameter or input added; no LLM input; no destructive operation in any commit; no `.github/` or deploy-file change; the `.claude/` and `.githooks/` changes are the owner's reviewed D-264 bundle, carried by the merge unchanged.
- The new upstream string is length-capped, fully matched, linear, and fails to undated, never to an exception; the scale is applied after the band; the carry refusal fails closed and cannot pass a fraction board.

### Risks queued (delta)
- **R51** (LOW) `src/app/workflows/build.py:395` -- `_ips_before_scale` infers the scale from the values: a board in points whose every value lies within one point of zero (raw IPS within 0.01) would be read as fractions and not carried on a night its fetch fails. Fails closed (absent, reported by the own-board guard); the nearest board today, `arena_agent_tool_hallucination`, has 12 of 57 values outside it. A stored scale marker would remove the inference.
- **R52** (LOW) deploy ordering: an image carrying an artifact built before `927c0b4` ranks `agentic-coding` on IPS fractions with thresholds in points (1.5 / 5.8), so every pair reads as a close call. Reachable only through the owner's `DEPLOY_ACCEPT_DATA_FROM` override (`scripts/deploy_hosted_engine.sh:144-147`); deploy this head with data this release built.
- Unchanged: R3, R4, R5, R8, R12, R15, R16, R18-R27, R31-R38, R40-R50. Carried, unchanged: M16, M17, M18, M19, M21, M22, M28, M34, M35. M37 is closed for sizes between separators (`1cc6d09`, held by `tests/unit/test_quant_cut_stops_662.py:19`); its punctuation remainder is M39.

### Gates (delta)
- [x] Secret scan: `make secrets` at `2c3a4a9`: `INF scanned ~25656773 bytes (25.66 MB) in 3.66s` / `INF no leaks found`.
- [x] `make deps` (pip-audit, every lock): `No known vulnerabilities found`.
- [x] `make slopsquat`: `slopsquat PASS: 20 declared dependency(ies), 0 suspect`. The range adds no third-party import.
- [x] `make conformance`: `conformance PASS: 51 test(s) derived from conformance/, 0 failing, 0 caller-liveness finding(s) [graded against this repository's workflows]`.
- [x] Default-deny preserved: no new route, field or parameter.
- [x] Permission matrix: no `.github/`, deploy-file or destructive change; `.claude/`/`.githooks/` only as the owner's reviewed bundle.
- [x] Prompt-injection hygiene: no LLM input; the new upstream string is matched, never evaluated or interpolated into a query.
- [ ] Auth/PII: not applicable (no such path).
- [x] SAST: `bandit` is not installed in the venv; `ruff check --select S` over the eight changed `src` files: one finding, `S101` at `src/app/clients/arena_slices.py:187`, outside the range (the range changes `:309` only).
- [x] `make deploy-check` before this record: the security leg failed on exactly the 18 code files since `e29bf74`; the Tester leg passed (`release-tester.md MINOR at 83e88f8, no code changed since`); this record moves the security head to `83e88f8`.
- [x] Tests: the 24 `test_*.py` files the delta touches: 521 passed, 1 skipped (`EPOCH_DATA_DIR`); the 59 files `docs/security-invariants.md` cites: 2,779 passed, 3 skipped.

### Acceptance criteria evidence (D-265, `docs/decisions.md:7564`; #662)
- Clause 1 (DeepSWE dated by its newest job; unreadable -> undated): `src/app/clients/datacurve.py:110-119`, `:140`. Tests: `tests/unit/test_agentic_coding_cards_651.py:41` (dated), `:59` (nine unreadable or hostile shapes undated). The impossible time and future day are M40.
- Clause 2 (`agentic-coding` on `arena_agent`, no effort policy): `src/app/workflows/categories.py:135-154`. Tests: `tests/unit/test_agentic_coding_cards_651.py:83`, `:137`.
- Clause 3 (family order, DeepSWE left out while stale): `src/app/workflows/families.py:30`. Tests: `tests/unit/test_agentic_coding_cards_651.py:95`, `:152`.
- Clause 4 (IPS x100, band on the source value, no fraction board carried): `src/app/clients/arena.py:404`, `:413`; `src/app/workflows/board_tables.py:24`, `:231-233`; `src/app/clients/arena_slices.py:309`; `src/app/workflows/build.py:333`, `:384-395`. Tests: `tests/unit/test_agentic_coding_cards_651.py:67`, `:162`; `tests/unit/test_agent_boards.py:57`.
- Clause 5 (thresholds 1.5 / 5.8 from the record): `src/app/workflows/categories.py:152-153`. Test: `tests/unit/test_agentic_coding_cards_651.py:83`.
- #662 and R50 (a size or variant word after a quantization word stops the join): `src/app/workflows/registry.py:1246-1254`, `:1277-1288`, `:1325`. Tests: `tests/unit/test_quant_cut_stops_662.py:19`, `:34`, `:48`, `:58`; `tests/unit/test_quant_cut_variants_tester_651.py`. Separators other than `-`, `_` and blanks are M39.

## Re-verify 2026-12-18f (M39, M40) (c4feac8..cc3bf42)

**Reviewer:** Security-Reviewer subagent (`.claude/agents/Security-Reviewer.md`), the same release seat that raised M39 and M40, re-verifying its own findings (light mode, D-257).
**Independent:** yes. I wrote neither the red test `fcafc5d` nor the fix `cc3bf42`. The record's frontmatter keeps `seat: independent`.
**Date:** 2026-12-18
**Range:** `c4feac8..cc3bf42fa20d5a87d0e38e81f7fdb4d44ab0d783` on `integration/agentic-1218` (merged into my seat as `6c4424c`; the seat's `src` and `tests` equal `cc3bf42`'s): the red test `tests/unit/test_security_delta_1218f.py` (`fcafc5d`) and the fix to `src/app/workflows/registry.py` and `src/app/clients/datacurve.py` (`cc3bf42`). Nothing else changed.
Reviewed head (full): cc3bf42fa20d5a87d0e38e81f7fdb4d44ab0d783
**Reviewed head:** cc3bf42fa20d5a87d0e38e81f7fdb4d44ab0d783, the fix; I added no test (M41 needs a code fix).
**Risk tier:** LOW by the brief; read at MEDIUM depth, as the delta.

**Verdict of this round:** MINOR. M39 CLOSED, M40 CLOSED; BLOCKING 0 · MINOR 1 new (M41, LOW impact) · risks queued 0 new. Nothing blocks the deploy.

### M39 -- closed
- `src/app/workflows/registry.py:1257`: `_WORD_BREAK` now breaks on any run of characters that are not ASCII letters or digits, and on a dot unless it sits between digits. Every word `_CUT_SIZE` or `_VARIANT_WORDS` matched under the old split is still one word (a matched word holds only ASCII letters, digits and dots between digits), so the new split can only add stops, never remove one.
- My ten probe names, through `reconcile`, at `cc3bf42`: `zeta-9-fp8-70b(beta)` / `-7b(beta)` -> `zeta9-fp8-70b-beta` / `zeta9-fp8-7b-beta`; `-8x7b(x)` / `-8x22b(x)` -> two models; `-70b:free` / `-7b:free` -> `zeta9-fp8-70b` / `zeta9-fp8-7b`; `-mini(beta)`, `-mini.v2`, `-mini:free`, `-mini` -> their own ids; each is on `report.duplicates` against `zeta9`. `-mini,x` stays refused by the grammar, `-pro/x` derives `x` (the identity rule's last path segment, as before the range) and is listed, and a lone `-70b` still joins by D-258 clause 3's size-affix rule, as at `e29bf74`. Hosts still join: `hy4-fp8-modal`, `-modal(us)`, `-modal.ai`, `-modal:free` -> `hy4`; `7.5b.` and `3.5b.` stay apart.
- Differential fuzz against `83e88f8`'s cut: 195,018 random tails over separators, punctuation, sizes, variant words, accented and Greek letters, full-width letters and no-break spaces; no name joins where `83e88f8` stopped. With Arabic-Indic digits added (`٧٠b`) the new split does join where the old one stopped (it breaks on non-ASCII digits that `\d` in `_CUT_SIZE` read as a size), but `derive_identity` refuses every such name (`None`), so none reaches a join.
- Linear: 0.03-0.14 s on one-megabyte tails of dots, `a.`, `1.`, `.1`, `(:/` and `é` (the alternatives of `_WORD_BREAK` cannot fail after their first character, so the `+` never backtracks).

### M40 -- closed
- `src/app/clients/datacurve.py:47` bounds hour (00-23), minute and second (00-59) and the offset; `:118-124` parse the whole instant, date it by its UTC day, and return `None` for a day after today. Probed: `99:99:99`, `24:00:00`, `12:60:00`, `23:59:60`, `+25:00`, `2099-01-01`, tomorrow, `2026-02-30`, `0000-01-01`, non-ASCII digits, a trailing newline, 41 characters -> undated; `2026-09-01T23:30:00-05:00` -> `2026-09-02` and `T01:00:00+14:00` -> `2026-08-31` (the UTC day); today at `23:59:59Z` -> today, at `23:59:59-12:00` (tomorrow in UTC) -> undated.
- The red test `tests/unit/test_security_delta_1218f.py` replayed on `fcafc5d`'s code (a `git archive` export): 15 failed, 1 passed; at `cc3bf42`: green.

### Findings (re-verify)

#### BLOCKING
- none

#### MINOR
- **M41** (LOW impact: the served artifact stays and nothing wrong is published; only Datacurve's own file can set it) `src/app/clients/datacurve.py:123` -- `finished_at.astimezone(dt.UTC)` raises `OverflowError` when the offset moves the instant past the calendar: `0001-01-01T00:00:00+23:59` and `9999-12-31T23:59:59-23:59` both pass `_JOB_TIME` and `fromisoformat`, and the exception escapes `parse_datacurve` (probed). `ingest_datacurve` (`src/app/workflows/ingest.py:215`) does not catch it and the remote loop catches only `SourceError` and `BuildError` (`src/app/workflows/build.py:731`), so the whole night's build ends, against `src/app/workflows/sources.py:262-265` ("it never fails another source's night"). New with `cc3bf42`: at `83e88f8` no value raised. Same class as M23 (a publisher's file ending the night). Remedy: catch `OverflowError` beside `ValueError` around the conversion (or bound the year), with a test for both values.

### Risks queued (re-verify)
- none new. R51, R52 unchanged.

### Gates (re-verify)
- [x] Tests at `cc3bf42`: `test_security_delta_1218f.py`, the `test_quant_*`, `test_datacurve*`, `test_registry*` files and `test_agentic_coding_cards_651.py`: 464 passed. The merge `6c4424c` passed its commit-msg `check-fast`.
- [x] No new import, dependency, route, field or input; `make secrets`, `make deps`, `make slopsquat` and `conformance` unchanged from the delta round (no lock, manifest or workflow change in the range).
- [x] `make deploy-check` after this record names `cc3bf42` for the security leg.

### Acceptance criteria evidence (re-verify)
- M39 (a size or variant word behind any separator stops the cut): `src/app/workflows/registry.py:1257`, `:1289-1290`. Test: `tests/unit/test_security_delta_1218f.py` (red at `fcafc5d`, green at `cc3bf42`).
- M40 (an impossible or future instant leaves the rows undated; the day is the UTC day): `src/app/clients/datacurve.py:47`, `:118-124`. Test: `tests/unit/test_security_delta_1218f.py`.

## Re-verify 2026-12-18f (M41) (ac9b73c..ffef12d)

**Reviewer:** Security-Reviewer subagent (`.claude/agents/Security-Reviewer.md`), the same release seat that raised M41, re-verifying its own finding (light mode, D-257).
**Independent:** yes. I wrote neither the red test `bc73ebc` nor the fix `ffef12d`. The record's frontmatter keeps `seat: independent`.
**Date:** 2026-12-18
**Range:** `ac9b73c..ffef12d0a43e7d30ff6e221a02bdd0062eabaa60` on `integration/agentic-1218`, merged into my seat as `ad4ce74` (its commit-msg `check-fast` PASS; the seat's `src` and `tests` equal `ffef12d`'s): the red test `bc73ebc` (`tests/unit/test_security_delta_1218f.py:84`, my two values) and the fix `ffef12d` to `src/app/clients/datacurve.py` only.
Reviewed head (full): ffef12d0a43e7d30ff6e221a02bdd0062eabaa60
**Reviewed head:** ffef12d0a43e7d30ff6e221a02bdd0062eabaa60, the fix; I added no test.
**Risk tier:** LOW by the brief; read at MEDIUM depth, as the delta.

**Verdict of this round:** MINOR. M41 CLOSED; BLOCKING 0 · MINOR 0 new · risks queued 0 new. Nothing blocks the deploy. The file stays MINOR for its carried M16-M19, M21, M22, M28, M34 and M35.

### M41 -- closed
- `src/app/clients/datacurve.py:119-125`: the UTC conversion (`:123`) now sits inside the `try`, which catches `(ValueError, OverflowError)` (`:124`) and returns `None`; the future-day check after it is unchanged.
- Probed: `0001-01-01T00:00:00+23:59` and `9999-12-31T23:59:59-23:59` through `parse_datacurve` -> rows stored with `run_date` `None`, no exception. A sweep of 768 instants (years 0001, 0002, 1970, 2026, 9998, 9999; four days including 02-29; four times including six fraction digits; offsets `Z`, `+-00:00`, `+-00:01`, `+-12:00`, `+-23:59`): no exception (346 dated, 422 undated). `latest_job` as `None`, `[]`, a string, a lone surrogate, a trailing NUL: undated, no exception. Nothing else in `_newest_job_date` can raise on a JSON value: `board` is a `dict` (`:89-92`), every other step is a type check, a length check, a `fullmatch` or a date comparison.
- The red test replayed on `bc73ebc`'s code (a `git archive` export): 2 failed, 16 passed; at `ffef12d`: `test_security_delta_1218f.py`, `test_datacurve*.py`, `test_agentic_coding_cards_651.py` 62 passed.

### Findings (re-verify)
- BLOCKING: none. MINOR: none new. Risks: none new (R51, R52 unchanged).

### Acceptance criteria evidence (re-verify)
- M41 (an instant whose UTC day overflows leaves the board undated, never an exception out of the parser): `src/app/clients/datacurve.py:123-125`. Test: `tests/unit/test_security_delta_1218f.py:84` (red at `bc73ebc`, green at `ffef12d`).
