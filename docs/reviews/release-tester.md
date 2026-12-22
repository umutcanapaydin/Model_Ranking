---
record_type: review
id: release-tester
status: draft
seat: independent
process_version: v7.2
date: 2026-11-10
---
# Release Tester Review

This verdict is the light-mode Tester for release v0.2.0, dispatched by run v020 (`docs/plans/run-v020.md`) before the
release. It replaces the v0.1.0 verdict (PASS, reviewed head `0bdf2eb`, written at `471dd79`), which stays in git
history. That verdict carried M1-M3 of the `9d3cf0e` verdict; all three are closed in this range: M1 by #418 (the cut
is retired, expires and excuses by name), M2 by #417 (`tests/unit/test_arena_respelling.py:68` pins id and effort),
M3 by `1b926e7` (the docstring cites D-220 clause 3).

**Reviewer:** Tester subagent (`.claude/agents/Tester.md`, `AGENTS.md` and `.agents/rules/practices.md` read from
`main`). I had fresh eyes and wrote none of the range's code or tests. The only tests I wrote are the commits
listed under "Tests added this review", each on a review branch of my own, after the range it reviewed.
**Independent:** yes
**Date:** 2026-12-18 (the delta 2026-12-18g `83e88f8..ffef12d`, the Security-Reviewer's M39-M41 fixes, MINOR) beside the rounds below; 2026-12-18 (the delta 2026-12-18f `8cae8ee..7229ec7`, #651 D-265 and #662/R50, MINOR; one test file added) beside the rounds below; 2026-12-18 (the delta 2026-12-18e `4549037..1fe06f9`, #660 D-264, MINOR at `0a958a4`, reviewed on the speed branch #664 and merged here) beside the rounds below; 2026-12-18 (the delta 2026-12-18d `0935e0e..e29bf74`, #648 M36; before it the delta 2026-12-18c `7f50cc9..fabe8d0`, #648 and #647; before it the delta 2026-12-18b `edc9dfb..dd9188e`, #654 D-263; before it the delta 2026-12-18 `c24b93a..2e2d1b4`, #653 D-262; before it 2026-12-14 (the delta 2026-12-14b `e07640f..afe67cf`, #649 D-260/D-261; before it the delta 2026-12-14 `d2d357d..a9132b0`, #649 D-259; before it 2026-11-25 (the delta 2026-11-25b `cef08d1..8930261`, #612; the delta 2026-11-25 `9ce8ede..cef08d1`, #623; before it the delta 2026-11-24 `e24838e..9ce8ede`, #624; before it the delta 2026-11-16 `946a89e..e24838e`, D-253; before it 2026-11-12 (the delta 2026-11-12 `ac15329..946a89e`; before it the delta 2026-11-11 `5df7fa9..ac15329`, D-251 and D-252, run golive-1111; before it the delta 2026-11-10c `53b16b8..5df7fa9`, M23 and M24; the re-verify 2026-11-10b `bce930e..53b16b8`; the delta 2026-11-10b `7a1e6d0..bce930e`, D-250 releases followed; the re-verify `30c1aeb..7a1e6d0` and the delta `bd843fd..32d7d70`, D-249; before them the delta round 2026-11-08, `2a218b5..bd843fd`, D-248; the release round v1.0.0, run v100, `a937ff9..b7bdb38`; the #588 delta round 2026-11-04, `0238db5..a937ff9`; the run-1102 delta round 2026-11-03, `1a5fec0..970ffea`; the upgrade delta round 2026-11-01b, `918c227..7fad073`, DevFlow v7.2 to v7.3.1; the delta round)
2026-11-01, `6e6f5be..eaee56b`; the delta round 2026-10-31b, `ed18de5..243d115`,
and before it the delta round of run 1030 and the fixes before it, 2026-10-31; the night-1028 delta round was 2026-10-29,
the night-1027 and the launchd-guard and build-6 delta rounds were
2026-10-27, the nightly, hotfix-1026 and B5 rounds 2026-10-26, the full round 2026-10-25)
**Commit range:** the delta `83e88f8..ffef12d` (M39, M40, M41 fixes, merged here at `136f585`); before it the delta `8cae8ee..7229ec7` (#651 D-265, #662 R50, the D-264 merge); before it the delta `0935e0e..e29bf74` (#648 M36); before it the delta `7f50cc9..fabe8d0` (#648, #647); before it the delta `edc9dfb..dd9188e` (#654 D-263); before it the delta `c24b93a..2e2d1b4` (#653 D-262); before it the delta `e07640f..afe67cf` (#649 D-260/D-261); before it the delta `d2d357d..a9132b0` (#649 D-259); before it the delta `ac15329..946a89e` (M25, M26); before it the delta `5df7fa9..ac15329` (run golive-1111: #605 and D-251, #606 and D-252, with my test commit `ac15329`); before it the delta `53b16b8..5df7fa9` (M23, M24 fixes); the re-verify `bce930e..53b16b8` (M8, M9); the delta `7a1e6d0..bce930e` (`enhancement/follow-releases`, D-250: LiveBench and DeepSWE follow their site's release); the re-verify `30c1aeb..7a1e6d0` (`enhancement/remove-metr`: M6, M7); the delta `bd843fd..32d7d70` (D-249, METR removed); the release round `a937ff9..b7bdb38` (`main`, PR #591 and PR #592: #587, #570, #572, #573, #576, #583, #580, #582, #593); the earlier round `0238db5..a937ff9` (`main`, the merge of PR #564: #589); the earlier run-1102 round `1a5fec01cfe562b10f7a6040d45b121a60426bb7..970ffea` (`integration/run-1102`, draft PR #564: #557, #554, #555, #556, #562, #563, #553, #566, #568, #552, #551, #561; D-242, D-243, D-244); the round 2026-11-01b `918c227fdb6d3910bd750d74b43c0f571d4d16c0..7fad073d4cfb343141d300cf16d4094eb97fe2a5`
(`upgrade/devflow-7.3.1`, draft PR #559: `e147b71` D-241, `ae37759` the owner's half, `bc5d9b8` the agent's half,
`7fad073` main merged in; 85 code files); the round 2026-11-01 `6e6f5beb81fc12d29d51540fc132be230d8d880b..eaee56b`
(`integration/fixes-1101`, draft PR #547: #526, #527, #545, #533, #529, #543, #546, #534, #541, #548, #549, #544, #528, #536, #530, #531, #525; D-234 to
D-240); the round 2026-10-31b `ed18de5bef8ad54d501b8a268db9900073ab903f..243d115` (`integration/fixes-1031`: #517,
#522, #518, #535; D-232, D-233); the round before it `3cddbddaa777f327b1a2bf0bb2ff7a35b9e196e9..290557c39d6e672877cf6399b9d21eab2403ffbf`
(#496, #494, #488, #493, #500, #484, #510, #506, #511, #509, #503, #501, #505, the guard patch #497/#498; D-230,
D-231); the full round `0bdf2eb2fa3f92439b29e6b58a71948b9722e15d..b4dd4f1a0da43b6371a44105b404e568021f7c7f`, the head of
`integration/run-v020` (draft PR #432): #418, #427, #411, #412, #417, #426, #419, #403, #404, #413, #429, #410, #401,
#408, #396, #447 and #450, plus the owner's #424 CI change (`15e5c9e`, `697f758`). 86 files, 83 commits. Rulings:
D-221, D-222, D-223, D-224.
**Reviewed head:** ffef12d0a43e7d30ff6e221a02bdd0062eabaa60 (the delta 2026-12-18g, `83e88f8..ffef12d`, no test added; before it 83e88f89159e10a041f84c4f4e6b5081378dd9e7 (the delta 2026-12-18f, `8cae8ee..7229ec7`, my one test commit on top of the merge `7229ec7`; before it 8cae8ee59e0b8e99ef728295d0f57c710b9bfcee (the delta 2026-12-18d, `0935e0e..e29bf74`, the branch merged at `8cae8ee`, no test added; before it 0935e0e8306b2858e4a09175589c3da5cdde43bf (the delta 2026-12-18c, `7f50cc9..fabe8d0`, #648 and #647, my one test commit `0935e0e` on top of the branch tip `fabe8d0`; before it 7f50cc969b36b409de36aba6436c84caea8abc2f (the delta 2026-12-18b, `edc9dfb..dd9188e`, #654 D-263, my one test commit `7f50cc9` on top of the branch tip `dd9188e`; before it 45490372ca98f1506df2b1567a30a77bfdadc389 (the delta 2026-12-18, `c24b93a..2e2d1b4`, #653 D-262, my one test commit `4549037` on top of the branch tip `2e2d1b4`; before it c24b93a37f9a60cf844c0ab8ffc7bdfe9fe93d11 (the delta 2026-12-14b, `e07640f..afe67cf`, #649 D-260/D-261, my one test commit `c24b93a` on top of the branch tip `afe67cf`; before it e07640f30c0befe342deba0911675a437399baaa (the delta 2026-12-14, `d2d357d..a9132b0`, #649 D-259, my one test commit on top of `a9132b0`; before it d2d357dd889e6baa3a46291495684ba907a954e9 (the delta 2026-12-12, `81c5894..b472dd5`, #642 D-258 and the #641 bundle, my one test commit `d2d357d` on top of the branch tip `b472dd5`; before it 81c5894936c1d76ed6818285a5b2160bbddbd28c (the delta 2026-11-26c, `4a6b9b4..7387efc`, #639 Security fixes M30-M33, my one test commit on top of the branch tip `7387efc`; before it 10fe73e41f10bc78c8296c1494d499198a21bc3a (the delta 2026-11-26b, `683cfc1..dcea4bc`, #639 D-257 lighter process, my one test commit on top of the branch tip `dcea4bc`; before it 683cfc132ff8b2030dde378649e4e4040290f0e3 (the delta 2026-11-26, `7f9a650..352b994`, #633 D-256 plan table frozen, my one test commit `683cfc1` on top of the branch tip `352b994`; before it 7f9a650647fb98e1bb722bd641901a3abc85ba83: the delta 2026-11-25b, `cef08d1..8930261`, #612 TB 4.0 null model_name, my one test commit `7f9a650` on top of the branch tip `8930261`; before it cef08d14da6b1ab6b91efa913038d9514a6da740: the delta 2026-11-25, `9ce8ede..cef08d1`, #623 INV-52 and INV-54, no test added; before it 9ce8ede587141e88f48c1bb15411da8ccb49123f: the delta 2026-11-24, `e24838e..9ce8ede`, #624 display names, no test added; before it e24838efec3a97a8c17fea9ab33572c39f8fe167: the delta 2026-11-16, `946a89e..e24838e`, D-253 and #613, no test added; before it 946a89ec493c085929c09cb12e707d0a1353b7ff: the delta 2026-11-12, `ac15329..946a89e`, M25 and M26 fixes, no test added; before it ac15329e3ea34977ce27846c116d5e29141eaa44: the delta 2026-11-11, `5df7fa9..ac15329`, D-251 and D-252, my test commit on `e854b57`; before it 5df7fa928a6d70260c7a94211a316214dc917cc2: the delta 2026-11-10c, `53b16b8..5df7fa9`; before it 53b16b811196ea444e07193f797a56ea090062cd: the re-verify 2026-11-10b, `bce930e..53b16b8`; before it bce930e6dd68027bb85d562b8f71f9409f3cad5e: the delta 2026-11-10b, `7a1e6d0..bce930e`, D-250 releases followed; before it 7a1e6d0fd2c36e1fb1ab41d81a4da34c7cab9733: the re-verify 2026-11-10, `30c1aeb..7a1e6d0`; before it 32d7d70f3ebc7cb53c2b603cf7dbbe8d9a3327e4: the delta 2026-11-10, `bd843fd..32d7d70`, D-249 METR removed; the earlier head was bd843fd1492568281290aa8650201be6fd8ff86d: the re-verify 2026-11-08, `541d9ae..bd843fd`; before it 541d9ae55eecddd74414e8d56435f6b8a2e2b54e: the delta 2026-11-08, `2a218b5..541d9ae`, D-248 the privacy policy; the earlier head was a1cfb8f84743665d6b06b49cf18b63a5e6ab4521: the delta 2026-11-06d, `be48109..a1cfb8f`, the owner's bundles and D-247 retired; the earlier head was be481092081db1d9c027166b935033a15f9f0114: the D-247 re-spelling delta 2026-11-06c, `ec4d855..be48109`; the M20 delta's head was a2412472a801bd910ea4c8a81392e5db9103542f: the M20 delta 2026-11-06b, `5566380..a241247`; the version-bump delta's head was 797e73770571593ba5101e50af9027cf00ae067d: the version-bump delta 2026-11-06, `dd34695`; the release round v1.0.0's head was b7bdb38d32314daea4b4a6de501b7542be454632: release round v1.0.0, run v100, `a937ff9..b7bdb38`, no test added; the #588 delta round's head was a937ff95e686d1c13cc9b673d8f47657a8af3fc1, `0238db5..a937ff9`; before it 2026-11-04, `0238db5..a937ff9`; the run-1102 delta round's head was 0238db51c6e93f67757e15ae8b22afb85f1f29ad; that round: the run-1102 delta round 2026-11-03, `1a5fec0..970ffea` plus this round's tests at `0238db5`; the upgrade delta round 2026-11-01b's head was 1a5fec01cfe562b10f7a6040d45b121a60426bb7, `918c227..7fad073`, `918c227..7fad073`,)))
the head of `upgrade/devflow-7.3.1`, plus this round's tests and the prune-merged fix committed at `1a5fec0` on
`review/upgrade-731-tester`; the delta round 2026-11-01's head was `918c227`; the delta round 2026-10-31b's head was `6e6f5be`; the 2026-10-31 delta round's head was `ed18de5`; the night-1028 re-check's head was `3cddbdd`, the night-1028 delta round's `e00c516`,
the night-1027 delta round's `07a7fc6`, the 2026-10-27 delta
round's `50c4764`, the B5 re-verify round's `9ef6448`, the hotfix-1026 delta round's `20008c6`,
the nightly delta round's `0222150`, the full round's `e87f9a9`)
**Risk tier:** HIGH. The range moves the deploy gate's exemption (#410), the refresh cycle's child build and its kill
(#426), the accepted-cuts guard (#418, #429), the client-decls gate (#396), and retires INV-27..29 with the Mac
scripts (#427, D-224).
**Seat:** my own worktree `$TMPDIR/wt-tester-v020` on `review/release-tester-v020`, cut from `b4dd4f1`, with its own
`.venv` (`make install`) and a copy of the main clone's `advisor.db`. A second detached worktree
(`$TMPDIR/wt-tester-v020-rg`) ran the red-to-green pairs and the base coverage at `0bdf2eb`, with this seat's venv.
No launchd service, owner data directory, Fly or network call was touched; nothing was pushed.
**Cross-model routing:** author family Claude / reviewer family Claude; no second family was available in this seat.
Fresh context: this seat read the diff, the issues with their comments, the ADRs and the tests, not the implementers'
sessions.
**Mutation kill-rate (advisory):** no mutation runner is wired for this stack (no mutmut or equivalent in the
Makefile). The hand fault injection below stands in: 37 faults, 30 killed on the range's own tests, 7 survived; all 37
killed after this review's tests.

## Verdict
MINOR -- (2026-12-18g: the delta `83e88f8..ffef12d` (M39, M40, M41 fixes) is PASS-level, 0 BLOCKING, L35 LOW only; see "Delta 2026-12-18g" at the end.) (2026-12-18f: the delta `8cae8ee..7229ec7` (#651 D-265, #662, R50) is MINOR, 0 BLOCKING; M42 closed by my test, L34 LOW open; see "Delta 2026-12-18f" at the end.) (2026-12-12: the delta `81c5894..b472dd5` (#642 D-258, the #641 `.claude/` bundle) is PASS with 0 BLOCKING and nothing above LOW; the faults that stayed green (window upper bound, the night's `relinked` call) are closed by my tests; the MINOR open is still the run-1102 round's; earlier: 2026-11-24: the delta `e24838e..9ce8ede` (#624, nine display names) is PASS with no new BLOCKING and no new finding above LOW; the artifact test that was red on the 2026-11-24 hosted artifact is green at `9ce8ede` and the whole suite is green on it; the MINOR open is still the run-1102 round's M1; see "Delta 2026-11-24" at the end.) (2026-11-16: the delta `946a89e..e24838e` (D-253, #613, #611, #616, #614) is PASS with no new BLOCKING and no new finding above LOW; the MINOR open is still the run-1102 round's M1, and the enhancement security review's M3 (#620) and R3 (#621) are filed; see "Delta 2026-11-16" at the end.) (2026-11-06: the release round v1.0.0 `a937ff9..b7bdb38` is PASS with no new BLOCKING and no new finding; the one MINOR open is still the run-1102 round's M1; see "Release round v1.0.0 (run v100)" at the end.) (2026-11-04: the #588 delta round `0238db5..a937ff9` is PASS, no new finding; the MINOR below is the run-1102 round's M1, still open; see "Delta round 2026-11-04 (#588)" at the end.) 0 BLOCKING open, 1 MINOR open (M1, new). The run-1102 delta round (below, `1a5fec0..970ffea`, eleven
fixes and the #561 records, D-242 to D-244) found every acceptance criterion proven by a citing test that goes red when
its code is reverted, all green at `970ffea`; `make check` green (pytest 5472 passed, 37 skipped; swift-test 734;
client-decls 4 configurations). 67 faults injected into the range's changed code: 35 killed by the range's own tests, 21
that stayed green closed by this round's tests at `0238db5`, 11 equivalent or argued harmless. The previous round's
M1 (#557), M2 (#553) and M3 (CI red on `conformance/test-prune-merged.py`, fixed at `1a5fec0`, the start of this range)
are closed. M1: #552's workflow half is an owner bundle outside this tree, so the nightly's issue step is untested.

The upgrade delta round 2026-11-01b, as it read when it closed: MINOR -- 0 BLOCKING open, 1 MINOR open (M3, new, fixed at `1a5fec0` but not yet on PR #559's branch). The upgrade
delta round 2026-11-01b (below, `918c227..7fad073`, DevFlow v7.2 to v7.3.1, D-241) found every project rule D-241
clause 2 keeps -- #526/D-234, #534, #541/D-237, #543, #545, #546, #548, #549/D-239, #283, the pin at every protected
base (#410/D-233), #390, D-236 (#533, #529) and D-207 clause 3 -- still held by its citing tests, all green at
`7fad073` and each red when its rule's code is reverted; and v7.3's new deploy-gate behaviour (target classes, word
order, `--opt=value`, the variable-staging rule, the reviewer-profile `model:` exemption) proven through the real
entry point by `conformance/test-deploy-classes.py` and `conformance/test-deploy-shipped.py`. 51 faults: 44 killed by
the range's own tests or gates; of the 7 that stayed green, 5 are closed by this round's tests at `1a5fec0` (the
#283 port onto the two new brief lines, D-233 on the `model:` exemption, the two new policy fields, CI green on
every run) and 2 are equivalent or harmless. M3: CI is red on `7fad073` -- `conformance/test-prune-merged.py`, new in
v7.3, squash-merges with no git identity, which the CI runner lacks (run 41340844390, install-and-governance);
reproduced and fixed at `1a5fec0`, which must go onto PR #559. `make check` green at `1a5fec0` (pytest 5245 passed,
37 skipped), `pytest -m artifact` 50 passed, `make doctor` 0 fail; `make ui-test` not run (the range touches neither
`ios/` nor `scripts/ui_test.sh`). The previous round's M1 is #557 and M2 is tracked at #553.

The delta round 2026-11-01, as it read when it closed: MINOR -- 0 BLOCKING open, 2 MINOR open (M1, M2, both new). The delta round 2026-11-01 (below,
`6e6f5be..eaee56b`: seventeen issues; D-234 to D-240) found every acceptance criterion proven by a citing test through
the real entry point, each red on the code before its fix; `make check` is green at `eaee56b` (pytest 5201 passed, 37
skipped; client-decls PASS with #536's toolchain line), `pytest -m artifact` on the fresh 2026-10-30 artifact 50
passed, and `make ui-test` from a shut-down simulator 24 of 24 and 2 of 2 (#525's path, #527's guide test). 114
faults: 85 killed by the range's own tests or gates; of the 29 that stayed green, 21 are closed by this round's tests
at `918c227` and 8 are equivalent or harmless. M1: #528's `xdist_group("serial")` does nothing, since no pytest call
passes `--dist loadgroup`. M2: a redirection with a descriptor number (`bash < "$SCRIPT" 2>&1`, `bash 2>err.log
scripts/*.sh`) still passes D-239's reader -- the Escalate-NOW class, handed to the Security-Reviewer; it needs a
deploy-workflow change no agent may make, and the real nightly workflow has none. Neither blocks the deploy as far as
the tests go.

The delta round 2026-10-31b, as it read when it closed: PASS -- 0 BLOCKING open, 0 MINOR open in this file. The delta round 2026-10-31b (below, `ed18de5..243d115`: #517,
#522, #518, #535; D-232, D-233) found every acceptance criterion proven by a citing test through the real entry point
(`scripts/deploy_gate.py` run as a program on a git fixture; `make client-decls` for #535), each red on the code
before its fix where the issue fixes code; `make check-fast` is green at `6e6f5be` (pytest 4919 passed, 37 skipped;
client-decls PASS in 4 configurations). 26 faults: 22 killed by the range's own tests or gate; the 4 that stayed
green (F7: `all(found)` weakened to `any` in `devflow_pins`; F9: `pushd` dropped; F14: `--chdir` dropped; F20: `/`
added to the runner's look-behind) are closed by this round's tests at `6e6f5be`. M10, M11 and M12 of the round before are filed
as #525, #526 and #527 and are tracked there, not here.

The 2026-10-31 delta round, as it read when it closed: MINOR -- 0 BLOCKING open, 3 MINOR open (M10, M11, M12, all new). The 2026-10-31 delta round (below,
`3cddbdd..290557c`) found every acceptance criterion of the thirteen issues closed in the range, and of the owner's
guard patch, proven by a citing test, each red on its reproduce commit where the issue fixes code; `make check` is
green at `290557c`, and `make ui-test` against an artifact built today is green (23 of 23 with the engine up, 2 of 2
with it down) once the simulator is booted. 49 faults: 43 killed by the range's own tests; two that stayed green
(F12b, #510's check in the one verified reader; F19, `--work-tree` on the untracked listing) are closed by this
round's two tests, which the run's session applies; the other four are equivalent or harmless. M10: #503's fix in
`scripts/ui_test.sh` fails quietly when the simulator was shut down before the run. M11: `GIT_WORK_TREE` in the
environment makes `make deploy-check` judge another tree and PASS (handed to the Security-Reviewer, Escalate-NOW
class; the guard's `--judge` is not fooled and `fly deploy` stays the owner's). M12: #484's button runs in no UI
test. None blocks tonight's deploy as far as the tests go.

The night-1028 re-check, as it read when it closed: MINOR -- 0 BLOCKING open, 0 MINOR open. M8 and M9, the night-1028 round's two, are fixed at `0f1837f` and re-checked
(below, "Night-1028 re-check"); M9's UI test is the owner's run on the simulator before the build 7 upload. As the
night-1028 round read when it closed: MINOR -- 0 BLOCKING open, 2 MINOR open (M8 and M9, both new); M1, M2, M3
(#456), M4 (#457), M6 (#466) and M7 (#477) are closed in this range. The night-1028 delta round (below, `07a7fc6..e00c516`) found every acceptance criterion of
the run's eleven issues proven by a citing test, each red on its pre-fix commit where the issue fixes code; eight
faults in the new code stayed green (F83, F84, F99, F109, F110, F114, F123, F124), and this round's tests close all
eight. M8: the #463 ratio's 0.5 s floor sits within about 2x of the #417 regression's own time. M9: #481's screen
wiring ran in no test here, and the existing UI test reads the caption's label, which the guide's button changes.
Neither blocks the deploy or the build 7 upload.

The night-1027 delta round, as it read when it closed: MINOR -- 0 BLOCKING open, 6 MINOR open (M1, M2, M3 #456, M4
#457, M6 #466, and M7, new). The night-1027 delta round
(below, `50c4764..ac7bba9`) found D-227 and D-228 each proven by a citing test that is red before its fix; six faults
in D-228's new code stayed green, and `07a7fc6` closes all six. M7: the committed re-spelling expires on 2026-11-10,
after which every hosted night fails, by design, and so do at least 92 unit tests that read the committed file
against today's date; nothing tracks retiring it. Not a deploy blocker.

The 2026-10-27 delta round, as it read when it closed: MINOR -- 0 BLOCKING open, 5 MINOR open (M1, M2, M3 #456,
M4 #457, M6 #466), none new. The 2026-10-27 delta round
(below, `9ef6448..f32cdbf`) found the guard's launchd retirement, its re-pin and build 6 to be what they say; it closed
one test gap of its own (a case #470 deleted with the launchd rules) in `50c4764`.

The B5 re-verify round, as it read when it closed: MINOR -- 0 BLOCKING open. B5 is closed by `133d638` (D-226) and re-verified below: its test is red at `6cf0e51` and
green at `133d638`. 5 MINOR open: M1, M2 (full round), M3 (#456), M4 (#457), M6 (#466). M5 is answered by D-226
clause 3.

The hotfix-1026 delta round, as it read when it closed: BLOCKING -- 1 BLOCKING open (B5: a D-225 republish skipped
the re-read that stops a publish over an artifact replaced mid-cycle), 6 MINOR (M1-M6).

The rounds before this one, as they read when they closed: MINOR -- 0 BLOCKING open, 4 MINOR (M1, M2 from the full
round; M3, M4 from the delta round of 2026-10-26, below). The delta `e87f9a9..b762ffe` found one fault that stayed green, a non-executable `scripts/nightly_hosted.sh`
(B4); it is closed by `0222150`. The full round found three BLOCKING findings, and each is closed by a test this review added
(B1-B3 below): two deploy surfaces D-223 clause 5 named had no test and their removal stayed green; five accepted-cut
schema checks had been silently bypassed by their own negative tests; `refresh.py` coverage fell on a touched module.
Every acceptance criterion now has a passing citing test, every reported symptom was reproduced red on its pre-fix
commit and is green after it (12 of 12 pairs re-run here), and no test was weakened, skipped or deleted to go green.

## Acceptance-criterion coverage
**#418 (D-221): a cut excuses by name, expires, names a logged ADR, is routed to security; epoch_chess retired**
- cl. 1 retired -> `tests/unit/test_accepted_cuts.py:85` asserts `load_accepted_cuts() == {}` and the file ends
  `cuts: []` -- GREEN.
- cl. 2 by name -> `:281` (a cut naming a model's KEPT spelling excuses none of 6 lost of 18: the board is refused)
  and `:288` (naming the lost spellings excuses them) -- GREEN; F1 (by model again) killed by `:281`.
- cl. 3 expiry -> `:259` (no `until`, expired, not a date, unknown ADR each raise), `:265` (expiring today applies),
  `:206` (a malformed file fails the night through `refresh()` and leaves the live artifact) -- GREEN.
- cl. 4 routing + ADR -> `:305` (`review-need` says `security` in light and `code-reviewer+security` in heavy for a
  change to the file), `:293` (`EXCEPTION_FILES` equals the path the refresh reads, derived), `:344` (unreadable log
  fails closed) -- GREEN.
- Security review M3 -> `:316` (a name with an empty spelling key fails closed) -- GREEN.
- Schema checks D-220 cl. 3 kept -> `:376` (added here, B2) -- GREEN.

**#429 (D-223 cl. 2-4): 30-day cap, strict ADR check, R2 edges**
- `tests/unit/test_accepted_cuts.py:332` -- 31 days out, year 9999, ADR only in a code block, a superseded ADR, an
  ADR naming another board: each raises -- GREEN; F2-F5 killed here.
- `:337` -- exactly 30 days out and a four-digit `D-1000` parse; `:344` the unreadable log -- GREEN.
- cl. 4 (no per-change route for the cut code) is a ruling, not a behaviour: INV-54's rows and this review cover it.

**#427 (D-222, D-223 cl. 10, D-224): the Mac engine's code retired**
- installer/launcher gone, nothing starts an engine -> `tests/unit/test_engine_service.py:34` (`ios/app.sh` runs no
  uvicorn, launchctl or `engine_service`), `:89`, `:103` (every command a script tells the operator exists) -- GREEN.
- the remover stays until run (D-224 cl. 3) -> `:23` -- GREEN.
- the deploy reads no Mac artifact -> `tests/unit/test_deploy_hosted.py:355` (unset `MODEL_RANKING_SERVED` refuses,
  a copy in the retired folder is not shipped, no `fly` call) -- GREEN.
- app's debug default and local-network prompt -> `tests/unit/test_engine_address.py:157`,
  `tests/unit/test_testflight_ready.py:84`, `tests/unit/test_ui_test_script.py:78` -- GREEN.
- hosted invariants kept (D-224 cl. 2) -> `tests/unit/test_engine_host.py:59` (a bind beyond loopback with no Host
  list is a startup problem) and INV-25/26's cited tests -- GREEN.
- "a hosted night publishes on its own" is the owner's step (D-222 cl. 2); the merge waits on it (D-223 cl. 10).
  Not provable in this seat, and not claimed.

**#411: a bad JSON from a source fails that source, never the night**
- `tests/unit/test_client_json_errors.py:60` (AST scan: every client `json.loads` on fetched bytes sits in a `try`
  catching `ValueError` and `RecursionError`; `:54` fails closed on an empty scan) and `:65` (100k-deep and
  4,400-digit Datacurve files fail Datacurve while SimpleBench after it stores 106 rows, through `_ingest_sources`)
  -- GREEN; F25 killed.

**#412** -> `tests/unit/test_simplebench.py:167` (200k newlines, no closing bracket: `SourceError` in under 1 s; 50.9 s
on the pre-fix commit) -- GREEN.
**#417** -> `tests/unit/test_arena_respelling.py:78` (20k-space names under 0.25 s; 0.03 s measured here) and `:68`
(id and effort pinned) -- GREEN.
**#419** -> `tests/unit/test_arena_respelling.py:115` (`GPT-4o (image)`, `(Image)`, `(audio)` refused) and `:124` (a
bracketed date stays the text model) -- GREEN; F26 killed.

**#426 (D-223 cl. 1): the build in a child the cycle kills; each source's time in the night's record**
- `tests/unit/test_refresh_build_child.py:27` (a child past its limit is killed, returns 124 within 10 s), `:35`
  (its own exit code otherwise), `:39` (a killed build fails the night; reason and record name `aider`;
  `source_seconds == {"litellm": 3.0, "aider": None}`), `:56` (every night records seconds), `:70` (through
  `_ingest_sources`: a failing source still writes its finish), `:94` (`main` hands `refresh` `build_in_child`)
  -- GREEN; F15-F18 killed. `:115`, `:131`, `:139` added here (B3).
- The three CLI tests that moved their patch to `build_in_child`
  (`tests/unit/test_refresh.py:561,588,612-618`): `main` passes `builder=build_in_child` by global lookup
  (`src/app/workflows/refresh.py:1748`), so the patch replaces exactly what production calls. With the production
  line reverted to the in-process build (F15), `test_refresh.py::test_the_cli_exit_codes_distinguish_published_
  unchanged_and_failed` and `:94` go red. Not weakened: same assertions, same exit codes.

**#403** -> `tests/unit/test_media_price_collision.py:29`, `:38` (a media board model with a text price is named in the
build's drift; an unpriced one is not) -- GREEN; F21 killed. Measured here on the main clone's artifact:
`media_price_collisions` returns `[]`, so the risk is latent.
**#404** -> `tests/unit/test_osworld.py:362` (non-ASCII board within twice its text), `:375` (1.6M references under
5 s) -- GREEN; F22 killed.
**#413** -> `tests/unit/test_record_schema_sync.py:44`, `:48` (planted drift found; empty constants fail) -- GREEN;
F24 (a status planted in the schema) killed.
**#410 (D-223 cl. 5)** -> `tests/unit/test_deploy_gate_pin.py:77` (forged tag + marker), `:89` (moved tag), `:98` (pin
edited on the branch), `:139`/`:150` (replace refs on the pin and on the base), `:166` (product file), `:124` (an
upgrade the owner merged owes no delta), `:185` (added here, B1: all three deploy surfaces) -- GREEN; F9-F14 killed.
`conformance/test-deploy-shipped.py` keeps its six cases, the missing-tag case now a missing-pin case -- PASS in
`make check`.
**#401 (D-223 cl. 6)** -> `docs/refusals.md` R-4 names the four spellings with the reason; held by
`tests/unit/test_nightly_hosted.py:273` (a stale gate deploys nothing and fails the night) and `:418` (both jobs run
only on main; the token is `fly-production`'s) -- GREEN. No code change.
**#408 (D-223 cl. 7)** -> `tests/unit/test_arena_slices.py:470` (a 96 MiB decode is still stopped at baseline +
40 MiB) and `:487` (an ordinary file reads under it) -- GREEN; F23 (ceiling not enforced) killed.
**#396 (D-223 cl. 8)** -> `tests/unit/test_client_decl_gate.py:1597` (12 rebuilt shapes refused), `:1623` (3 casts back
from an existential refused), `:1640` (the six admitted shapes, the counting loop's `if` among them, stay admitted)
-- GREEN; F19 (and each of `split`, `partition`, `removeAll` dropped alone) and F20 killed. `make client-decls` PASS.
**#447** -> `tests/unit/test_prd_status.py:61` (`D-222` and `D-1000` name a successor) -- GREEN.
**#450** -> `python -m app.workflows.plans --check-staleness data/plans.yaml` and the rosters' check, the CI
`plan-staleness` job's commands: both exit 0 here; 10 of 10 rows `last_verified: 2026-10-25`.

## Red to green on reported symptoms
Each red commit's own tests, run at the red commit and at its fix, in the second worktree:

| Issue | Red commit | Red | Fix | Green |
|---|---|---|---|---|
| #418 | `1b926e7` | 11 failed | `eaeee31` | 40 passed |
| #411 | `1225d48` | 3 failed | `dc75791` | 4 passed |
| #412 | `72fab74` | 1 failed (50.9 s) | `134e368` | 1 passed (0.1 s) |
| #417 | `39afe71` | 2 failed | `37f4742` | 119 passed |
| #426 | `2c32248` | 6 failed | `4d7fec8` | 91 passed |
| #419 | `24ce3a0` | 3 failed | `4076b6c` | 123 passed |
| #403 | `5884728` | 3 failed | `229e1aa` | 3 passed |
| #429 | `6a1a1d0` | 6 failed | `780f52b` | 49 passed |
| #410 | `ae02816` | 3 failed | `c912a80` | 6 passed |
| #410 B1 | `6233e49` | 1 failed | `831f072` | 9 passed |
| #396 | `d4ef69e` | 15 failed | `09572d9` | 21 passed |
| #447 | `9a14be1` | 1 failed | `2bd8dc1` | 4 passed |

#404, #413 and #408 are tests-only (no symptom in code); their tests were proven by fault injection (F22, F24, F23).

## Suite result
- `make test` at `b4dd4f1`: 4668 passed, 37 skipped, exit 0 (95.9 s, offline sandbox, artifact required);
  coverage-floor PASS; skip budget 96 of 96.
- At this review's head (`make check`): 4683 passed, 37 skipped; total coverage 93.00%.
- Coverage on touched code, `0bdf2eb` -> `b4dd4f1` -> this head: `workflows/refresh.py` 96.1% -> 94.9% -> 96.5%;
  `workflows/build.py` 95.3% -> 95.5%; `workflows/registry.py` 99.5% = 99.5%; `clients/datacurve.py` 98.7%,
  `livebench.py` 94.7%, `osworld.py` 95.0%, `simplebench.py` 100%, `terminalbench.py` 90.3%, `arena_slices.py` 98.5%,
  each unchanged. Total 92.89% -> 92.82% -> 93.0%.

## Fault-injection table
Each fault: one exact string replaced, the named tests run, the file's original bytes written back in place (never a
git checkout), md5 compared with the pre-injection hash and `git diff --quiet` on the file. Steps 2-5 ran as one
sequence per fault (`$TMPDIR/fi/fi.py`).

| # | Behaviour broken | Result | md5 after revert |
|---|---|---|---|
| F1 | #418 `_excused` by model again | killed `test_accepted_cuts.py:281` | adc1d57e identical |
| F2 | #429 no 30-day cap | killed `:332[year-9999]` | identical |
| F3 | #429 superseded ADR accepted | killed `:332[superseded]` | identical |
| F4 | #429 code-block header read | killed `:332[in-a-code-block]` | identical |
| F5 | #429 ADR need not name the board | killed `:332[names-another-board]` | identical |
| F6 | #418 an expired cut applies | killed `:337` | identical |
| F7 | #418 empty spelling key admitted | killed `:316` | identical |
| F8 | #418 cuts file not routed to security | killed `:305` | c8f0f875 identical |
| F9 | #410 pin read from the branch | killed `test_deploy_gate_pin.py:150` | cfaecf8b identical |
| F10 | #410 replace refs honoured | killed `:150` | identical |
| F11 | #410 `deploy_hosted_engine.sh` off the safety surface | killed `:109` | identical |
| F12 | #410 `nightly_hosted.sh` off the safety surface | **SURVIVED** -> killed by `:185` (B1) | identical |
| F13 | #410 `scripts/ci/` off the safety surface | **SURVIVED** -> killed by `:185` (B1) | identical |
| F14 | #410 compare with a tag, not the pin | killed `:124` | identical |
| F15 | #426 nightly entry builds in process | killed `test_refresh.py` CLI exit-codes, `test_refresh_build_child.py:94` | adc1d57e identical |
| F16 | #426 child never killed | killed `:27` | identical |
| F17 | #426 killed night names no source | killed `:39` | identical |
| F18 | #426 progress `done` only on success | killed `:70` | c8a9c0d2 identical |
| F19 | #396 `split`/`partition`/`removeAll` dropped (together, then each alone) | killed `test_client_decl_gate.py:1597` x4 | efd474c3 identical (see note) |
| F20 | #396 cast-back not recorded | killed `:1623` | efd474c3 identical |
| F21 | #403 collisions not reported | killed `test_media_price_collision.py:38` | identical |
| F22 | #404 `ensure_ascii` reverted | killed `test_osworld.py:362` | 413e2431 identical |
| F23 | #408 reader ceiling not enforced | killed `test_arena_slices.py:470` | 5af5bdfd identical |
| F24 | #413 a status planted in the schema | killed `test_record_schema_sync.py:44` | 3cef04c2 identical |
| F25 | #411 Datacurve catch narrowed | killed `test_client_json_errors.py:65` | 2c2a9196 identical |
| F26 | #419 a parenthesis no modality boundary | killed `test_arena_respelling.py:115` | fca8e67c identical |
| F27 | undeclared board accepted | **SURVIVED** -> killed by `test_accepted_cuts.py:376` (B2) | adc1d57e identical |
| F28 | blank reason accepted | **SURVIVED** -> killed by `:376` (B2) | identical |
| F29 | a board named twice accepted | **SURVIVED** -> killed by `:376` (B2) | identical |
| F30 | ADR id shape unchecked | **SURVIVED** -> killed by `:376` (B2) | identical |
| F31 | empty or non-string rows accepted | **SURVIVED** -> killed by `:376` (B2) | identical |
| F32 | #426 a `done` with no `start` counted | killed `test_refresh_build_child.py:115` (B3) | identical |
| F33 | #426 an unreadable progress file raises | killed `:131` (B3) | identical |
| F34 | #426 every stream handed to the child | killed `:139` (B3) | identical |

Tally: 37 faults (F1-F34, F19 run as four). 30 killed by the range's tests; 7 survived (F12, F13, F27-F31); all 7
killed by this review's tests. F32-F34 prove B3's tests red.

Note on F19: the harness's first revert replaced the wrong occurrence of `reduce|` in `scripts/client_decl_gate.py`.
The byte check caught it (md5 differed, `git diff` not clean); the file was repaired by two exact string edits to
HEAD's md5 `efd474c341aee456e41510ea960085d0` (`git diff --quiet` clean), the harness changed to write the
pre-injection bytes back, and F19 and F20 were re-run. The F20 result above is from that re-run.

## Test integrity
- **Deleted with the Mac scripts (#427, `eefbe5f`):** `tests/unit/test_engine_service.py` went from 37 tests to 8.
  Six are kept by name, and two were rewritten rather than dropped: the app-script test (now `:34`, starts no engine)
  and the remover test (now `:23`). A static map of the other 29 bodies shows each ran or read
  `scripts/engine_service.sh` (`_launch`, `LAUNCHER`) or `scripts/install_engine_service.sh` (`_install`, `_deploy`,
  `_installer`, `INSTALLER`), both deleted. The two preflight tests ran `validate_startup_config`
  through the launcher; the function itself stays held by `tests/unit/test_engine_host.py:59`,
  `tests/unit/test_board_standings.py:346-350` and `tests/unit/test_api_config.py`. Also dropped: the
  hand-kept-epoch-bundle pin on `ios/app.sh` (`test_nightly_refresh.py`; the script now starts no engine, `:34`) and
  `test_the_served_path_is_the_one_the_installer_serves` (read the deleted installer). INV-27..29 are retired by D-224
  with watchlist rows; the security-invariants trial rows 3-5 that killed them go with them. No deleted test held
  surviving code.
- **The three CLI tests in `tests/unit/test_refresh.py` (#426):** see #426 above; the patch target is the one
  production calls, F15 shows it.
- **The two `UnlinkedRow` identity assertions (v0.1.0 range):** still present, unchanged in this range
  (`tests/unit/test_refresh_boards.py:90`, `tests/unit/test_uncovered_boards.py:82`).
- **Changed, not weakened:** `test_arena_respelling.py:68` is stronger (id and effort pinned);
  `test_engine_address.py:157` and `test_testflight_ready.py:84` assert the retired prompt and `--lan` are absent;
  `test_dependency_locks.py` moved its three install sites from the deleted installer to `scripts/ci/nightly-hosted.yml`;
  `test_arena_slices.py:470,487` move the ceiling to baseline + 40 MiB and F23 shows the ceiling still stops a file;
  `conformance/test-deploy-shipped.py` keeps its six cases. No `skip` or `xfail` was added in the range.
- **Weakened by construction (B2):** D-221 added a required key, so the pre-existing negative cases at
  `test_accepted_cuts.py:92-125` stopped reaching the checks they were written for. Found by F27-F31, closed at `:376`.

## Mocks / contract tests
- No new external integration. #411 and #426 drive `app.clients.fakes.FakeRawSource`, the canonical fake, through
  `build._ingest_sources`. The contract tests (`tests/integration/`) are unchanged and skip without
  `RUN_CONTRACT_TESTS`, as the CI contract job runs them.

## BLOCKING
None open. Found and closed in this review, each by a test on this branch:
- **B5** (hotfix-1026 delta round) `src/app/workflows/refresh.py:1663` -- a D-225 republish skipped W-047's re-read.
  Reproduced by `tests/unit/test_release_restamp.py:150` (`6cf0e51`, red), fixed by `133d638` (D-226: the re-read
  `_replaced_underneath`, `:1285`, runs on `same`, `:1668`); re-verified in "B5 re-verify round" below.
- **B1** `scripts/deploy_gate.py:213-215` -- D-223 clause 5 put `scripts/nightly_hosted.sh` and `scripts/ci/` on the
  safety surface, but only `deploy_hosted_engine.sh` was planted in a test; removing either stayed green (F12, F13).
  Closed by `tests/unit/test_deploy_gate_pin.py:185`, which names the three surfaces itself (`b70fc0b`).
- **B2** `tests/unit/test_accepted_cuts.py:92-125` -- since `until:` became required (D-221), the undeclared-board,
  named-twice, ADR-shape, reason and rows checks of `src/app/workflows/refresh.py:320-347` ran in no test; removing
  each stayed green (F27-F31). Closed by `tests/unit/test_accepted_cuts.py:376`, valid cuts but for one field, the
  refusal's message pinned (`b1aa0da`).
- **B3** `src/app/workflows/refresh.py` -- coverage fell 96.1% -> 94.9% (permission-matrix section 11): the progress
  reader's torn-line and unreadable-file branches and `_has_fileno`'s refusal (`:1463-1484`) and the B2 branches.
  Closed by `tests/unit/test_refresh_build_child.py:115,131,139` (`e87f9a9`); 96.5% now.
- **B4** (delta round) `scripts/nightly_hosted.sh` -- its exec bit was held by no test (F43). Closed by
  `tests/unit/test_nightly_hosted.py:497` (`0222150`).

## MINOR (the author fixes each in this wave or files it as an issue)
- **M10**, **M11**, **M12**: from the 2026-10-31 delta round, set out under "Delta MINOR" of that round below; each
  open, to be fixed or filed as an issue (M11 through the Security-Reviewer first).
- **M8**, **M9**: from the night-1028 delta round, set out under "Night-1028 delta MINOR" below; both fixed at
  `0f1837f` and re-checked. M1-M4, M6 and M7 are closed there, by #452, #463, #456, #457, #466 and #477.
- **M7**: from the night-1027 delta round, set out under "Night-1027 delta MINOR" below.
- **M5**, **M6**: from the hotfix-1026 delta round, set out under "Delta MINOR (hotfix-1026)" below. M5 is answered
  by D-226 clause 3; M6 is filed as #466. M3 and M4 are filed as #456 and #457.
- **M3**, **M4**: from the delta round of 2026-10-26, set out under "Delta MINOR" below.
- **M1** `src/app/clients/terminalbench.py:52-54` -- the widened catch in `TerminalBench4Client.fetch_raw` is held
  only by the AST shape scan (`tests/unit/test_client_json_errors.py:60`); no test drives a deep or 4,300-digit
  listing through it. Coverage unchanged from the base (90.3%).
- **M2** `tests/unit/test_arena_respelling.py:78`, `tests/unit/test_simplebench.py:167`,
  `tests/unit/test_osworld.py:375` -- three new wall-clock bounds, the shape #408 retired for memory. Margins are wide
  here (0.03 s against 0.25 s; 0.1 s against 1 s), but the bracket test's red margin is only about 4x (1.0 s pre-fix on
  this Mac): a much faster runner could pass the quadratic form. A step counter would not depend on the machine.

## Tests added this review
- 2026-10-31 round, as files for the run's session to apply (not committed by this seat), under
  `tester-1031/` in this session's scratchpad, mirroring their repository paths:
  `tests/unit/test_deploy_gate_505_tester.py:20` (#505, the #505 review's M2 by the environment: a new code file is
  a change to the guard's `--judge` whatever `GIT_WORK_TREE` names; red under F19b) and
  `tests/unit/test_deploy_gate_510_tester.py:20` (#510, #511: the one verified reader refuses a commit that does not
  hash, on its own; red under F12d). Once they are committed, the commit that carries them is the head this verdict
  covers: the session sets `**Reviewed head:**` to it, since the gate counts tests as code.
- Night-1028 round, as working-tree changes on `e00c516` for the run's session to commit (the seat has no
  `advisor.db`, so its commit hook cannot pass): `tests/unit/test_refresh_build_child.py:182` (#453 M2: `_Limits`,
  the alarm `main` sets, is the clock `build_in_child` reads, and a closed cycle leaves none; red under F83, F84),
  `tests/unit/test_accepted_respellings.py:278` (#478: a new model with a name no pair lists does not move; red under
  F99), `:352` (#477: without the fixture both loaders default to the committed file; red under F109, F110),
  `tests/unit/test_deploy_gate_444.py:66` (#444 M3: a dispatched workflow whose file name is not lower-case is on the
  surface; red under F114), `ios/EngineTests/FrontDoorTests.swift:923` with its manifest line (#481: no sentence of a
  Turkish guide is an English one; red under F123, F124).
- `tests/unit/test_accepted_respellings.py:268,276` (`07a7fc6`, night-1027 round) -- D-228 clause 2: one shape per
  condition of `_respelled_ids` (old model kept, new name onto a kept model, old name kept, new name already
  served, the night after the publish) leaves `respelled`'s result equal to the candidate; a re-spelled model with
  two rows beside an unlinked row reads as the board it was. Red under F60-F63, F73 and F74.
- `tests/unit/test_release_restamp.py:173` (`9ef6448`, B5 re-verify round) -- D-226 clause 1: a republish past a
  serving bound publishes and counts no refusal, and a night whose content moved is still refused at the bound. Red
  under F57.
- `tests/unit/test_release_restamp.py:93,112,126` (`20008c6`, hotfix-1026 round) -- D-225: the republish's reason and
  record (red under F48), an unreadable record taken over by the release (red under F45), and #460 end to end: the
  hosted deploy refuses the older release's data, then accepts it after the release's quiet night, and the startup
  catch-up (#258) sees no other release's data (red under F49).
- `tests/unit/test_release_restamp.py:150` (hotfix-1026 round, the declared red commit after this verdict) -- B5: a D-225
  republish must not overwrite an artifact replaced mid-cycle. RED at `6411610`; green under F47.
- `tests/unit/test_deploy_gate_pin.py:185` (`b70fc0b`) -- D-223 cl. 5, #410: each of `scripts/deploy_hosted_engine.sh`,
  `scripts/nightly_hosted.sh`, `scripts/ci/nightly-hosted.yml` is code to the gate even byte-identical to the pinned
  commit. Red under F11, F12, F13.
- `tests/unit/test_accepted_cuts.py:376` (`b1aa0da`) -- D-220 cl. 3, D-221, INV-54: nine cuts valid but for one field,
  each refused by its own check. Red under F27-F31.
- `tests/unit/test_refresh_build_child.py:115,131,139` (`e87f9a9`) -- #426: the progress reader keeps only whole
  events, an unreadable progress file names no source, a stream with no descriptor is not handed to the child. Red
  under F32-F34.
- `tests/unit/test_nightly_hosted.py:497` (`0222150`) -- #455, D-217 clause 7: every tracked file the nightly workflow
  starts as a command is executable on disk and `100755` in git's index. Red under F43, and red at `761f9c6`.

## make check
`make check` in this seat's worktree at `e87f9a9`, run serially as the merge gate, before this verdict was written:
exit 0. session-check, lint (ruff clean), typecheck (mypy: no issues in 54 files), pytest (4683 passed, 37 skipped,
offline sandbox, artifact required; coverage 93.00%), coverage-floor (54 modules), check-records and its selftest,
install-check, wave-check-all (68 records), conformance (33, `test-deploy-shipped` among them), swift-test (727, and
SlowTierTests 7 of 7) and client-decls (22 files, 4 configurations) all PASS. Each of the three test commits also
passed the commit-msg hook's `make check-fast`.

## Delta round 2026-10-26 (e87f9a9..0222150)

**Range:** `e87f9a943548fee88dea9f8f759a55e2a02815a9..b762ffec9b33c2b1be96fe15b286af788ea4b3fd`, plus this round's
test commit `0222150`. The code it changes is three files, which the owner merged in #454 and #455. The rest of the
range is records already reviewed: this verdict, `release-security.md`, `docs/releases/v0.2.0.md`, `run-v020.md`,
`owner-actions.md`, `process-log.md`, `security-invariants.md`.
**Seat:** my own worktree `$TMPDIR/wt-tester-nightly` on `review/release-tester-nightly`, cut from `b762ffe`. Its own
`.venv` was built by `make install` from the hash-checked locks, because the commit-msg hook's `check-fast` needs a
venv this tree owns (`scripts/venv_owner.py`). It used a read-only copy of the main clone's `advisor.db`. A detached
worktree at `761f9c6` ran the red half of the red-to-green pair and was removed clean. Nothing was pushed. No
launchd, owner data directory, Fly or GitHub call was made.
**Fresh eyes:** I wrote none of `e6647b9`, `d2b77de` or `023522a`. My only code in the range is the test in
`0222150`.

### Per change
- **`.github/workflows/nightly-hosted.yml` (new, D-217 clause 7)**: `cmp` against `scripts/ci/nightly-hosted.yml` shows
  the two are byte-identical. They are held equal by `tests/unit/test_nightly_hosted.py:476`. **F40**: a one-byte
  drift (the first `n` of `nightly` changed to `N`) turned it RED (1 failed). It was reverted in place, and md5
  `d97dbc02dda501914795589da4d7447c` matched before and after. The proposal's shape, which is now the installed
  file's shape, stays held by the workflow tests at `:404-473`. **F41**: deleting the installed file stayed GREEN
  (43 passed, and conformance PASS); the file was moved back, md5 unchanged. See M3.
- **`conformance/test-ci-yaml.py:88-92` (the fallback parser skips keys nested deeper than a step's own keys)**:
  **F42**: removing the 5 lines turned `test-ci-yaml` RED (exit 1, "the stdlib fallback parser disagrees with PyYAML
  on job `refresh`" and "... `deploy`", `:375`), and `conformance/run-all.py` turned RED with it (1 failing). That is
  the conformance job CI runs (`.github/workflows/ci.yml:175`). The lines were put back by exact string replacement,
  md5 `d162f14f74e2d613bf0bc6f339994441` before and after. The commit before the fix, `e6647b9`, carries these
  same bytes, so this is also the fix's red-to-green pair. The test holding the fix is the PyYAML-agreement check
  run over the installed `nightly-hosted.yml`. Nothing in the file's own samples holds it. See M4.
- **`scripts/nightly_hosted.sh` mode 644 -> 755 (#455)**: **F43**: `chmod 644` stayed GREEN on
  `tests/unit/test_nightly_hosted.py` and `test_deploy_gate_pin.py` (54 passed), and conformance stayed PASS. Every
  test starts the script with `/bin/bash <script>` (`:44-45`), which never reads the mode. The workflow starts it as
  a command (`.github/workflows/nightly-hosted.yml:86,97,144`). That is the failure #455 fixed: "so the nightly run can
  start it" (`023522a`). This is **B4**, closed by `tests/unit/test_nightly_hosted.py:497` (`0222150`). The test
  derives from the workflow's `run:` lines every tracked file started as a command. It asserts each one is
  executable on disk and tracked `100755` in git's index, which is what a runner's checkout reads. It fails if
  `nightly_hosted.sh` is not in the derived set. With the new test, `chmod 644` turned RED ("not executable on
  disk"), and so did `git update-index --chmod=-x` ("tracked with mode 100644"). Both were reverted, and the index
  is again `100755 c9c964d`. **Red to green:** the test is RED at `761f9c6`, the merge before the fix, where the
  index holds `100644`, and GREEN at `b762ffe`. `scripts/deploy_hosted_engine.sh`, which `nightly_hosted.sh`
  `exec`s directly (`:49,90`), was already held: the scratch-repository tests copy it with its mode and run it.

### Delta BLOCKING
None open. **B4** (above) was found and closed in this round by `tests/unit/test_nightly_hosted.py:497`.

### Delta MINOR
- **M3** `tests/unit/test_nightly_hosted.py:478` -- `if INSTALLED.exists()` made the equality test vacuous while the
  workflow was a proposal. Now that the owner has installed it, deleting `.github/workflows/nightly-hosted.yml`
  stays green (F41). That turns the nightly refresh and deploy off without a red test. Since the night is now the
  only route to the hosted engine (D-217, D-222), the test could require the installed file.
- **M4** `conformance/test-ci-yaml.py:88-92`, `:251` -- the parser fix is held only because the current installed
  `nightly-hosted.yml` happens to nest `name:` under `with:`. The self-proof samples (`MUST_FIRE`/`MUST_PASS`) have no
  such step. If that workflow is removed or reworded, reverting the fix stays green. The check also runs only where
  PyYAML is present, so the machine without PyYAML that the fallback serves is never shown the fix. A step-parse
  sample with a nested `with: name:` would hold it. That is a change to a control (`/writing-a-control`), so it is
  the author's to make, not this seat's.

### Delta test integrity
`git diff e87f9a9..b762ffe -- tests/` is empty. No test was weakened, skipped or deleted in the range.

### Delta suite result
- `make test` in this seat at `0222150`: 4684 passed, 37 skipped, offline sandbox, artifact required. Coverage was
  93.00%, the same as the full round. coverage-floor PASS (54 modules), and the skip budget was 96 of 96.
- `0222150` passed the commit-msg hook's `make check-fast`. `ruff check` on the changed test is clean.
- **Mutation kill-rate (advisory):** no runner is wired. Hand faults F40-F43: 2 killed on the range's own tests
  (F40, F42) and 2 survived (F41, F43). F43 is killed after `0222150`. F41 still survives (M3).

## Delta round 2026-10-26 hotfix (0222150..20008c6)

**Range:** `0222150b195f2eba06fe33707c1124fcbd8ad70b..6411610`, the head of `integration/hotfix-1026` (local, not
pushed), plus this round's two test commits: `20008c6`, and B5's declared red test in the commit after this verdict. Three branches, merged into the lane by merge
commits: `fix/issue-460-unchanged-restamp` (#460, D-225; `src/app/workflows/refresh.py`, red test `7c542db`),
`fix/issue-459-version` (#459; `pyproject.toml` and `APP_VERSION` 0.1.0 -> 0.2.0, red test `27bb96f`) and
`enhancement/issue-461-retire-remover` (#461; `scripts/remove_engine_service.sh` and its one test deleted, docs, a
`.path-refs-allow` row, owner-actions rows). The rest of the range is records already reviewed (`cd00af7`, the v0.2.0
release merge).
**Risk tier:** HIGH. #460 adds a publish path to the refresh cycle and lifts its refusals on that path; the deploy
gate's data-builder check reads what that path writes.
**Seat:** my own worktree `$TMPDIR/wt-tester-1026` on `review/tester-hotfix-1026`, cut from `6411610`. The fault
runs used the main clone's `.venv` interpreter with `PYTHONPATH` on this worktree's `src` and
`PYTHONDONTWRITEBYTECODE=1`; the commit-msg hook's `check-fast` needs a venv this tree owns, so `make install` built
one here before the first commit. A read-only copy of the main clone's `advisor.db`. Two detached worktrees at
`7c542db` and `27bb96f` ran the red halves and were removed clean. Nothing was pushed; no launchd, owner data
directory, Fly or GitHub call was made.
**Fresh eyes:** I wrote none of `e6c5497`..`1ab57a0`. My only code in the range is the two test commits.

### Acceptance-criterion coverage (hotfix-1026)
- **#460 / D-225 clause 1** (a release's unchanged cycle over another builder's artifact publishes, and the record
  names this release) -> `tests/unit/test_release_restamp.py:35` (asserts `EXIT_PUBLISHED`, equal fingerprints,
  `served_built_by == release-bbbbbbb`, and the served file is the new build: `observed_at == LATER`) -- GREEN.
  "Or none": `:76` (`{}`) and `:112` (`not json`, empty; added here) -- GREEN.
- **D-225 clause 2** (the refusals are skipped on `same`) -> no test needs it: F47 (computing the refusal on `same`)
  stays green on every test of the range and of this round. What the skip lifts on `same` is B5.
- **D-225 clause 3** (no release stamp, or the same release, stays unchanged) -> `:51` (same release) and `:60`
  (`None`, `dev-abc1234`, `unknown`) -- GREEN; red under F44 and F46.
- **D-225 clause 4 / the goal** (the deploy accepts the data a release's quiet night republished) ->
  `tests/unit/test_release_restamp.py:126` (added here): a scratch repository whose served record names
  `release-1234567` is refused by `scripts/deploy_hosted_engine.sh --dry-run`; a refresh with
  `APP_BUILD=release-<HEAD short>` (as `scripts/nightly_hosted.sh:55` stamps it) and identical content publishes;
  the deploy then passes, its stamp ends `-from-<HEAD short>`, and `nightly.built_by_another` is False -- GREEN.
- **#459** (`/health` == `APP_VERSION` == the package version; the package is never older than the newest
  `docs/releases/v*.md`) -> `tests/unit/test_app_version.py:39`, `:44` -- GREEN.
- **#461** (nothing runs or tests the remover; INV-73's test stays) -> `git grep remove_engine_service` leaves only
  the Bash guard that refuses running it (`.claude/hooks/bash_guard.py:424`, its tests at
  `tests/unit/test_bash_guard_bounds.py:546`), the ADR and record history, and the `.path-refs-allow` row. INV-73
  still cites `tests/unit/test_engine_service.py:57`, which exists and passes; renaming it turned
  `tests/unit/test_security_invariants.py::test_the_list_holds_together` RED (F54).

### Red to green (hotfix-1026)
- **#460**: at `7c542db` (the red commit, before the fix) `test_release_restamp.py` is 2 failed, 4 passed
  (`:35`, `:76`); at `6411610` all pass.
- **#459**: at `27bb96f` `test_app_version.py:44` fails ("pyproject.toml says 0.1.0, but docs/releases/ records
  v0.2.0"); at `6411610` both pass. `:39` passes on both sides, as it should: the two copies agreed at 0.1.0.
- **B5** (this round): `test_release_restamp.py:150` is RED at `6411610` ("a concurrent publish was overwritten:
  unchanged content, republished as this release's own build (D-225)"); it turns green under F47.

### Fault-injection table (hotfix-1026)
Each fault was one exact string replacement made by a script that wrote it, ran the tests, put the original bytes
back at the same offset and compared md5 before and after; every row's md5 matched
(`refresh.py` `f130ab1b8f18619a837b1398abccd83d`, `main.py` `0d15ef484eae8762365760feab2280c1`, `pyproject.toml`
`2e91ddedb97363e2e5d53c9ee02118f9`, `test_engine_service.py` `76797a9d4441523706128452d7ac4c9a`). The set: the
eleven refresh, nightly, stamp and deploy test files (334 tests) for F44-F49, `test_app_version.py` for F50-F53.

| ID | Fault | Range's tests | After this round |
|---|---|---|---|
| F44 | `_another_release_built` without the `startswith("release-")` check | RED (7 failed: `:60` x3, `test_refresh.py` x3, `test_refresh_carry.py` x1) | RED |
| F45 | an unreadable record returns False | GREEN (334 passed) | RED (`:112` x2, `:150`) |
| F46 | an equal `served_built_by` republishes anyway (churn) | RED (`:51`) | RED |
| F47 | the refusal is computed on `same` (clause 2 removed) | GREEN (334 passed) | GREEN, and it turns B5's `:150` green: the remedy, not a hole |
| F48 | the republish's reason reads "the served content changed" | GREEN (334 passed) | RED (`:93`) |
| F49 | `_another_release_built` never consulted (#460 reverted) | RED (`:35`, `:76`) | RED (6 failed, `:126` among them) |
| F50 | `APP_VERSION` alone 0.2.1 | RED (`test_app_version.py:39`) | RED |
| F51 | `pyproject.toml` alone 0.2.1 | RED (`:39`) | RED |
| F51b | `APP_VERSION` alone 0.1.9 | RED (`:39`) | RED |
| F52 | a `docs/releases/v9.9.9.md` record added (removed after) | RED (`:44`) | RED |
| F53 | `docs/releases/` emptied (both records moved out and back, md5 `62dca946...`, `cbb4c0d3...` unchanged) | RED (`:44`, "no release record ... names a version") | RED |
| F54 | INV-73's cited test renamed | RED (`test_security_invariants.py`) | RED |

**Mutation kill-rate (advisory):** no runner is wired for this stack. Hand faults F44-F54 (12): 9 killed on the
range's own tests, 3 survived (F45, F47, F48). After this round F45 and F48 are killed; F47 survives by design and is
the remedy for B5.

### Interactions checked (hotfix-1026)
- **`consecutive_refusals`**: a republish is `EXIT_PUBLISHED`, so the count goes to 0 as on any served cycle
  (`refresh.py:1053-1056`); `:93` seeds 2 and asserts 0.
- **`sources_last_ok`**: `served` covers both published and unchanged (`refresh.py:1074-1077`), so the republish
  moves the same arrivals an unchanged night did. No change in behaviour.
- **Carried and expired sources on `same`**: `same` compares the candidate with the live digest
  (`refresh.py:1641`). The build drops an expired source's rows, so `same` with a non-empty `expired` happens only
  when those rows changed nothing served. Then `_served_without` (`:1345`) equals the live artifact in what it
  serves, and `degradations`/`upward_anomalies` (`:1268-1278`) have nothing to report: skipping them on `same` lets
  through no removal a user sees. What it drops are unserved rows, which an unchanged night kept. The record's
  `carried`/`expired` (`:1083-1092`) are written the same on both outcomes. Not a finding.
- **The two refusals that are not about change**: `_reason_to_refuse` also holds the serving-bound check on the
  candidate (`:1264-1266`, D-173 clause 4) and the re-read of the live artifact before a publish (`:1286-1294`).
  D-225 clause 2's reason ("they guard what a user would see change") holds for neither. The bound check on an
  identical-serving candidate repeats what the live file already is, so skipping it is not worse than the unchanged
  night it replaces. Skipping the re-read is B5.
- **#258 startup catch-up** (`src/app/adapter/nightly.py:163`): before D-225 a release engine with the in-process
  nightly caught up at every startup and never converged on quiet data, because an unchanged cycle kept the old
  builder's name. After a republish `built_by_another` is False (`:126`). The switch is refused in production, so
  this is not reached on Fly.

### Delta BLOCKING (hotfix-1026)
- **B5** `src/app/workflows/refresh.py:1663` (`refusal = None if same else _reason_to_refuse(...)`) -- a D-225
  republish skips the re-read before `candidate.replace(target)` (`:1690`). That re-read is W-047's guard: the lock
  stops two refreshes, never a hand-run `build.py`. An independent review once demonstrated a 95.0 build published
  mid-cycle and overwritten (`tests/unit/test_refresh.py:1300`). Before D-225 an unchanged cycle never published, so
  it never needed the re-read. Now a release's quiet night publishes over any artifact that replaced the live one
  while it built, and the record names this release as its builder. The new publish path has no test for it; F47
  shows that nothing in the range needs clause 2's skip. **Reproduced:**
  `tests/unit/test_release_restamp.py:150` (the declared red commit after this verdict) is RED at `6411610`: the 95.0
  artifact is lost and the outcome is `published`. **Exposure:** low in today's topology. The hosted night runs
  alone on a CI runner (`scripts/nightly_hosted.sh`), the Mac runs no engine, and a cycle without a `release-*`
  stamp never republishes. But it is a load-bearing guard removed on a HIGH path (REQ-REF-001: never leaves the
  live artifact worse than it found it), so it blocks. **Remedy (the author's, through `/fix-issue`; D-225 clause 2
  is amended by a new ADR or a superseding one):** on `same`, keep the re-read. The smallest form computes the
  re-read on both paths and skips only the change guards. F47, which computes the whole refusal on `same`, also
  turns `:150` green with all 334 tests green, but it would also refuse a quiet night past a bound and count it as
  a refusal.

### Delta MINOR (hotfix-1026)
- **M5** `docs/prd.md:446` -- REQ-REF-002 still reads "An unchanged upstream produces no publish and says so". D-225
  now publishes a release's first unchanged night (its record says `published`, with the D-225 reason). D-225
  amends #198's record rule but not this criterion. Changing what a criterion means is the owner's call, so the
  author should raise it with the owner or amend the statement under an ADR.
- **M6** `src/app/workflows/refresh.py:1049-1051` (outside the range, from before it) -- `write_status` reads the
  previous record and calls `.get` on it without checking it is an object. A record that is valid JSON but not an
  object (`[]`) crashes every cycle with `AttributeError`, and the crash leaves the record unrewritten, so the
  cycle never recovers. Found when `[]` was tried as an unreadable record for D-225: `_another_release_built`'s
  `not isinstance(previous, dict)` branch (`:1017`) leads only into this crash. The author files it.

### Delta test integrity (hotfix-1026)
`git diff 0222150..6411610 -- tests/ conformance/`: two files added (`test_app_version.py`, `test_release_restamp.py`)
and one test deleted, `test_engine_service.py::test_the_remover_takes_off_the_service_the_retired_installer_put_on`,
with the script it read (#461, D-224 clause 3). No invariant cites it (`git grep` is empty). No `skip` or `xfail` was
added, and no assertion was weakened.

### Delta suite result (hotfix-1026)
- At `6411610`: 4691 passed, 37 skipped, offline sandbox, artifact required, coverage 93.00%; `refresh.py` 96.47%
  (`:1015-1016`, the unreadable-record branch, uncovered), `main.py` 98%.
- With B5's red test in the tree: 4695 passed, 1 failed (B5's red test `:150`, as declared), 37 skipped; coverage 93.02%;
  `refresh.py` 96.68% (`:1015-1016` now covered), against 96.47% at `6411610` and 96.5% at the previous rounds'
  head, so the touched module's coverage is above its prior level.
- `20008c6` passed the commit-msg hook's `make check-fast` (lint, typecheck, test, swift-test, client-decls,
  records). B5's red test goes in a declared red commit (`test: ..., red`), whose gate is `check-red`: lint,
  typecheck, `pytest-collect` and records, no test run. A docs commit after it cannot pass `check-docs`, which runs
  the tests, so this verdict is committed first and names `20008c6`.

## B5 re-verify round 2026-10-26 (20008c6..9ef6448)

**Range:** `db17f9b..133d638` on `integration/hotfix-1026` (local): `72eef28` (D-226, amending D-225 clause 2),
`6cf0e51` (this review's red test for B5, recommitted unchanged by the coordinator after the ADR, because a docs
commit cannot pass with a red test in the tree), `133d638` (the fix). Plus this round's test commit `9ef6448`.
**Seat:** the same worktree `$TMPDIR/wt-tester-1026`; `review/tester-hotfix-1026` was moved to `133d638` (its own
`e64b901` is the same test as `6cf0e51`, so nothing was lost) and `9ef6448` is on top, so the branch fast-forwards
onto the integration branch. A detached worktree at `6cf0e51` ran the red half and was removed clean. Nothing was
pushed; no launchd, owner data directory, Fly or GitHub call was made.
**Fresh eyes:** I wrote none of `72eef28` or `133d638`. `6cf0e51`'s test and `9ef6448` are mine.

### The fix
`133d638` moves the re-read out of `_reason_to_refuse` into `_replaced_underneath(target, live)`
(`src/app/workflows/refresh.py:1285`); `_reason_to_refuse` ends by calling it (`:1282`), and `_cycle` calls it alone
on `same` (`:1668`). So a republish skips only the refusals that compare content, as D-226 clauses 1 and 2 say.

### Red to green
`tests/unit/test_release_restamp.py::test_a_republish_never_overwrites_an_artifact_replaced_mid_cycle` (`:150`):
at `6cf0e51` 1 failed, 10 passed; at `133d638` 11 passed.

### Fault injection
Same method as above (exact replacement, original bytes put back at the same offset, md5
`9bcbcce246010ec90dcacc1644f378d8` before and after each). Set: the eleven refresh, nightly, stamp and deploy test files
(339 tests at `133d638`).

| ID | Fault | At `133d638` | After `9ef6448` |
|---|---|---|---|
| F55 | the re-read dropped on `same` (`None if same ...`) | RED (`:150`) | RED |
| F56 | `_replaced_underneath` never refuses | RED (`:150`, `test_refresh.py:1300`) | RED |
| F57 | the full `_reason_to_refuse` on `same` (D-226 clause 1 reverted) | GREEN (339 passed) | RED (`:173`) |

F57 stayed green: nothing held D-226 clause 1, the decision that a quiet night past a serving bound is not counted
as a refusal. `tests/unit/test_release_restamp.py:173` (`9ef6448`) now holds it. It sets
`MODEL_RANKING_MAX_RANKED_ROWS=1`, asserts the republish publishes with `consecutive_refusals == 0`, and asserts a
night whose content moved is refused "past a bound", so the bound is shown to bite. It is a test gap with the code
correct, so it is closed here rather than raised as a finding.

### MINOR status
- **M5** answered by D-226 clause 3 (`docs/decisions.md`, the D-226 entry): REQ-REF-002 still governs what a user
  sees, and the owner asked on 2026-10-26 for a restamp on unchanged nights. D-226 is `proposed`. The criterion's
  wording at `docs/prd.md:446` is unchanged, which the ADR accepts.
- **M6** filed as #466; **M3**, **M4** as #456, #457. **M1**, **M2** unchanged.

### Suite result
- At `9ef6448`: 4697 passed, 37 skipped, offline sandbox, artifact required; coverage 93.02%; `refresh.py` 96.69%
  (96.68% at the previous round's head), so the touched module's coverage did not fall.
- `9ef6448` passed the commit-msg hook's `make check-fast`. `ruff check` on the changed test is clean.
- **Mutation kill-rate (advisory):** F55-F57: 2 killed on the fix's tests, 1 survived (F57), killed after `9ef6448`.

## Delta round 2026-10-27 (9ef6448..f32cdbf)

**Range:** `9ef64482ae331c65491ef2675289b22caa5db0da..f32cdbffdfc8ef2de4081a4e75350378d149ab09`, main's tip and the tip
of `release/v0.2.0`, plus this round's test commit `50c4764`. Code: `.claude/hooks/bash_guard.py`,
`tests/unit/test_bash_guard_bounds.py` (#470, `b9b7c1b`, the owner's patch, D-224, #284), `.claude/settings.json`
(the re-pin), `ios/ModelRanking.xcodeproj/project.pbxproj` (#469, `b72de72`, build 6). The rest is records and
`build/`.
**Risk tier:** HIGH for the guard (a safety control loses rules); LOW for the build number.
**Seat:** my own worktree `$TMPDIR/release-tester-1027` on `review/release-tester-1027`, cut from `f32cdbf`, with its
own `.venv` (`make install`; `app` resolves to this tree's `src`) and a read-only copy of the main clone's
`advisor.db`. The fault ran in memory (a pytest plugin in the scratchpad recompiled `_judge_shell`), so the guard file
was never written: md5 `8adfc7f1ce14533472a70f69855030de` before and after. Nothing was pushed; no launchd, Fly or
GitHub call was made.
**Fresh eyes:** I wrote none of `b72de72`, `b9b7c1b` or the re-pin. My only code in the range is `50c4764`.

### Per change
- **The retirement removes only launchd rules.** `git diff 9ef6448..f32cdbf -- .claude/hooks/bash_guard.py` takes out
  the two docstring bullets (#284), `LAUNCHD`, `LAUNCHD_REMOVE`, `LAUNCHD_READ_ONLY`, `LAUNCHD_SCRIPT`, the two names
  from `GUARDED` (`bash_guard.py:414`) and the one branch in `judge_words` (was `:1763-1766`); the `DEPLOY` branch
  above it (`:1745`) is untouched. No removed name is left in the guard, `conformance/`, `permission-matrix.md` or
  `INSTALL.md` (`grep -n -i -e 284 -e launchd -e engine_service`: nothing). Neither script is in `scripts/`; the only
  code-tree mentions left are `.path-refs-allow:153` (a written reason), `scripts/README.md:47` (prose) and
  `tests/unit/test_testflight_ready.py:91`, an absence assertion. The rule's retirement is recorded in
  `docs/watchlist.md:53` with its trigger (a launchd service again), as D-224 clause 1 asks.
- **The guard still refuses what it must.** `tests/unit/test_bash_guard_bounds.py`: 684 passed at `f32cdbf`, 686 at
  `50c4764`. `conformance/test-bash-guard.py`: PASS, 591 tool calls fed as Claude Code feeds them, 0 wrong verdicts,
  exit 0. The deploy script's rule keeps its refusals (`:125-139`) and its case rule (`:754-760`).
- **The pin matches the guard.** `python3 .claude/hooks/guard_pin.py --check` (read-only): `guard-pin PASS ... sha256
  36cf17e8484a`, exit 0; `shasum -a 256 .claude/hooks/bash_guard.py` is `36cf17e8...0961`, and it is the only hash
  in `.claude/settings.json`, twice (the Write/Edit hook `:79`, the Bash hook `:90`). The diff changes only those two
  hashes and their 12-character echoes.
- **Build 6 is only the build number.** The pbxproj diff is four lines, `CURRENT_PROJECT_VERSION = 5;` to `6;`, one per
  build configuration; all four now read `6`, `MARKETING_VERSION` stays `0.2.0`. No test reads the build number; the
  owner's TestFlight upload is what refuses a reused one.

### Test integrity
`git diff 9ef6448..f32cdbf -- tests/ conformance/` is one file, `test_bash_guard_bounds.py`, +3/-36. The deleted
cases are the two launchd tests (20 refused, 7 allowed), the mixed-case launchd names in the case test (whose
deploy-script cases stay, one added), and `bash scripts/remove_engine_service.sh --help` in the P1 test
(`:739`). Each goes with the rule it tested, by D-224 and the owner's patch, so none is deleted to force green. One
was collateral: the P1 case was the only one where a shell runs a guarded SCRIPT FILE, not a `-c` string, with
`--help` after it. **F58**: `_judge_shell`'s P1 check turned from `all` to `any` (`bash_guard.py:2752`), in memory:
RED on the six `-c` cases left, so P1 is still held, but the script-file shape had no case. `50c4764` adds
`bash scripts/deploy_hosted_engine.sh --help` and `sh scripts/deploy_hosted_engine.sh --version`
(`tests/unit/test_bash_guard_bounds.py:735-737`): GREEN on the guard, RED under F58 (8 failed, the two new among
them). A test gap with the code correct, so it is closed here rather than raised as a finding.

### Delta BLOCKING
None.

### Delta MINOR
None new. M1, M2, M3 (#456), M4 (#457) and M6 (#466) are unchanged by this range.

### Delta suite result
- `make test` in this seat at `50c4764`: 4670 passed, 37 skipped, offline sandbox, artifact required; coverage
  93.02%, as at `9ef6448`; coverage-floor PASS (54 modules), skip budget 96 of 96. 4697 at `9ef6448`, less the 29
  launchd cases #470 removed, plus the two `50c4764` adds.
- `50c4764` passed the commit-msg hook's `make check-fast` (lint, typecheck, records with conformance, swift-test,
  client-decls, test). `ruff check` on the changed test is clean.
- **Mutation kill-rate (advisory):** no runner is wired. F58: killed on the range's own tests (the `-c` cases); the
  script-file shape it exposed is held after `50c4764`.

## Night-1027 delta round 2026-10-27 (50c4764..ac7bba9)

**Range:** `50c4764bd94ffaa21201eaffaa6892f65c07e811..ac7bba9`, the head of `integration/night-1027`, plus this
round's test commit `07a7fc6`. Three PRs merged into the lane: #474 (`fix/issue-467-republish-bound`, D-227: red
`397c1c9`, ADR `975b186`, fix `6c40bcc`), #473 (`chore/guard-version-tags`: `docs/owner-actions.md` and the process
log only; the guard patch under `build/` is not in git and is out of scope) and #476 (`fix/issue-475-t2i-respelling`,
D-228: red `2401eaa`, ADR `838d8b0`, fix `534bc09`). Code: `src/app/workflows/refresh.py`,
`data/accepted-cuts.yaml`; tests: `tests/unit/test_accepted_respellings.py` (new), `test_release_restamp.py`,
`test_accepted_cuts.py`.
**Risk tier:** HIGH. Both fixes move the refresh's publish guards (the serving bounds on a republish; the board and
novelty guards under an accepted re-spelling) on the night the hosted engine deploys.
**Seat:** my own worktree `$TMPDIR/tmp.ZohPZL5Yky/rt` on `review/release-tester-1027b`, cut from `ac7bba9`, with its
own `.venv` (`make install`; `app` resolves to this tree's `src`) and a copy of the main clone's `advisor.db`. A
second detached worktree (`.../rg`) ran the red-to-green pairs with this seat's venv and `PYTHONPATH` on its own
`src`. No launchd service, owner data directory, Fly or GitHub write was touched; nothing was pushed.
**Fresh eyes:** I wrote none of the range. My only code is `07a7fc6`.
**Cross-model routing:** author family Claude / reviewer family Claude; no second family was available in this seat.

### Acceptance-criterion coverage
D-227 (#467):
- Clause 1 (a republish runs `egress_problems` with the running code's bounds, `refresh.py:1408`, called at `:1790`)
  and clause 2 (past a bound: nothing published, `EXIT_UNCHANGED`, the bound named, no refusal counted) ->
  `tests/unit/test_release_restamp.py:173`. It sets `MODEL_RANKING_MAX_RANKED_ROWS=1` under a new release and asserts
  `EXIT_UNCHANGED`, "past a bound" in the reason, the served bytes unchanged, `served_built_by` still the old release
  and `consecutive_refusals == 0`; a night whose content moved is still refused at the bound. GREEN. Red under F67.
- Clause 3 (the other content refusals stay skipped; the re-read stays) -> `test_release_restamp.py:150` (the re-read,
  B5) and `:93,112,126` (the republish publishes on unchanged content). GREEN. F77 (below) is equivalent since D-227.

D-228 (#475):
- Clause 1, the schema -> `tests/unit/test_accepted_respellings.py:148` (17 shapes: no or past or too-far `until:`,
  an unknown ADR, an unknown board, blank names, a self-map, two onto one, a chain, pairs not a map or empty, an extra
  key, a board twice, `respellings` a map, an unknown top key, no `cuts`), `:153` (the ADR must name the board),
  `:116` (a surface and a declared board both parse), `:122` (the cuts parser reads the shared file), `:202` (a
  malformed list fails the night through `refresh()`). GREEN. Red under F65, F71, F72, F75, F76.
- Clause 2, a pair judged as the row it was only when it is a re-spelling, on its board alone, a surface's ranked
  models too -> `:56` (the control: 4 of 12 re-derived, all three guards fire), `:64` (accepted: no reason), `:69`
  (one board's pairs excuse nothing on the other), `:74` (an unlisted re-derivation still counts), `:87`, `:95` (two
  old models arriving as one excuse neither), and, after `07a7fc6`, `:268` (each shape that is not a re-spelling
  leaves the candidate unchanged) and `:276` (every row reads as the row it was). GREEN. Red under F59-F64, F69, F73,
  F74.
- Clause 3, the published candidate and its digest unchanged; the record names each pair -> `:52` (every judged
  summary keeps the candidate's digest), `:276`, and `:191-198` through `refresh()`: published, `renamed` holds
  "Probe 00 -> PROBE.00 on board ... and 1 more", `largest_board_change` is None. GREEN. Red under F66, F68, F70.
- Clause 4, the first entry -> `:208` parses the committed file. That it names exactly #475's 27 pairs is data, not
  behaviour; I checked it by hand instead: all 27 old names are on the served side's recorded board
  (`tests/fixtures/arena_media/text_to_image.json`, LMArena's 2026-10-07 snapshot, 82 rows), none of the 27 new
  names is, and `registry.derive_identity(..., media=True)` derives a different id for each of the 27 pairs. The new
  side (LMArena's 2026-10-26 names) needs the network and was not checked here.

### Red to green
- #467: `test_release_restamp.py:173` RED at `397c1c9` ("unchanged content, republished as this release's own build
  (D-225)", `:185`), 12 of 12 GREEN at `6c40bcc`.
- #475: `test_accepted_respellings.py` 30 of 30 RED at `2401eaa`, 30 of 30 GREEN at `534bc09`. At the red commit the
  tests fail on the missing `respelled` and loader, not on the guard; the symptom itself (three guards refusing a
  re-derived board) is held by the control `:56`, GREEN at the fix.

### Fault injection
Each fault an exact replacement in `refresh.py`, the original bytes put back at the same offset, md5
`2fe61a43115002ff6f55342c37f18b62` before and after each. Set: the eighteen refresh, cut, re-spelling, restamp and
board test files (561 tests at `ac7bba9`, 567 at `07a7fc6`).

One revert went wrong and was repaired before any other step: F75's replacement text also matched the cuts parser's
`known =` line, so the first harness's `replace(new, old, 1)` put the original back on the wrong line. md5 read
`168d1aa2...`; `git diff` showed the two `known =` lines swapped; I swapped them back in place, by offset, and md5
read `2fe61a43...` again with a clean `git status`. The harness then reverted by offset, and F75-F78 were re-run.

| ID | Fault | At `ac7bba9` | After `07a7fc6` |
|---|---|---|---|
| F59 | `_respelled_ids`' one-to-one rule dropped | RED (`:95`) | RED |
| F60 | `now[new] not in before` dropped | GREEN | RED (`:268[onto-a-kept-model]`) |
| F61 | `was[old] not in after` dropped | GREEN | RED (`:268[the-old-model-stayed]`) |
| F62 | `old not in now` dropped | GREEN | RED (`:268[the-old-name-stayed]`) |
| F63 | `new not in was` dropped | GREEN | RED (`:268[the-new-name-was-served]`) |
| F64 | every pair applied to every board, not the board named | RED (`:69`) | RED |
| F65 | `_check_terms` skipped for a re-spelling (`until:`, ADR, reason) | RED (`:148` x4, `:153`, `:202`) | RED |
| F66 | `respelled` changes the digest | RED (`:64,69,74`) | RED |
| F67 | `_why_unchanged`'s `egress_problems` removed | RED (`test_release_restamp.py:173`) | RED |
| F68 | `respelled` not applied in `_cycle` (the loader still read) | RED (`:191`) | RED |
| F69 | a surface's ranked models not moved | RED (`:64,69,191`) | RED |
| F70 | the spellings not moved | RED (`:191`) | RED |
| F71 | a board named twice accepted | RED (`:148[a-board-twice]`) | RED |
| F72 | the two-onto-one and chain checks dropped | RED (`:148` x2) | RED |
| F73 | `_moved_rows` drops the unlinked rows | GREEN | RED (`:276`) |
| F74 | `_moved_rows` collapses a model's copies | GREEN | RED (`:276`) |
| F75 | surfaces dropped from a re-spelling's known boards | RED (92 tests) | RED |
| F76 | the `respellings` list never read | RED (18 tests) | RED |
| F77 | the full `_reason_to_refuse` on `same` (D-226 clause 1 reverted) | GREEN | GREEN (equivalent) |
| F78 | the cuts parser stops calling `_check_terms` (the refactor) | RED (14 tests) | RED |

F60-F63, F73 and F74 stayed green: each condition D-228 clause 2 names was held only through a guard's verdict, and
"onto a kept model" only through the one-to-one rule beside it. The code is correct; the tests had gaps, so `07a7fc6`
closes them rather than raising findings. F77 is equivalent since D-227: the bound check that killed it as F57 now
runs in `_why_unchanged` before the refusal, and on `same` the digest covers every count, row and price the
remaining content refusals compare.

### Test integrity
`git diff 50c4764..ac7bba9 -- tests/` deletes no test. `test_release_restamp.py:173` is flipped from D-226 clause 1's
"publishes, no refusal" to D-227's "unchanged, no refusal", as D-227 clause 2 rules, and keeps its moved-night bound
assertion. `test_accepted_cuts.py:177` adds one line: the cut fixture also points the re-spelling loader at its file.

### Night-1027 delta BLOCKING
None.

### Night-1027 delta MINOR
- **M7** `data/accepted-cuts.yaml:21` (`until: 2026-11-10`), read by `src/app/workflows/refresh.py:1784` through
  `load_accepted_respellings()`'s default path -- from 2026-11-11 the committed entry fails `_check_terms`
  (`refresh.py:356-359`; `parse_accepted_respellings(raw, today=2026-11-11)` raises "text_to_image's cut has no
  `until:` date, or it is past"). For the hosted night that is D-228's design: the refresh fails until the entry goes.
  But nothing tracks retiring it after the first published night (no owner-actions row, watchlist entry or issue),
  and the suite reads the same committed file against today's date: F75, which raises the same `AcceptedCutError`,
  turned 92 tests red in the refresh set alone (`test_floor_served.py`, `test_refresh*.py` and the rest, every test
  that reaches `refresh()` with the default loader path). So on 2026-11-11 `make test` and CI go red on every branch,
  whatever it changes. Remedy: an issue or owner-actions row to remove the entry once a hosted night has published
  the new names (D-228 clause 4 says it is inert from then), and point the suite's default loader paths at a fixture
  (a conftest fixture, as `_cuts_on_disk` does) so no test depends on the committed file's dates except
  `test_the_committed_file_parses`. Fix before 2026-11-10; not a deploy blocker.
- M1, M2, M3 (#456), M4 (#457) and M6 (#466) are unchanged by this range.

### Night-1027 delta suite result
- `make test` in this seat at `ac7bba9`: 4700 passed, 37 skipped, offline sandbox, artifact required; coverage
  93.10%; `refresh.py` 97% (96.69% at `9ef6448`), so the touched module's coverage did not fall. coverage-floor PASS
  (54 modules), skip budget 96 of 96.
- `07a7fc6` passed the commit-msg hook's `make check-fast` (lint, typecheck, records with conformance, swift-test,
  client-decls, test: 4706 passed, 37 skipped, coverage 93.10%). `ruff check` on the changed test is clean.
- **Mutation kill-rate (advisory):** no runner is wired. F59-F78: 13 of 20 killed on the range's own tests, 6
  survived and 1 equivalent; 19 of 20 killed after `07a7fc6`, the equivalent F77 left.

## Night-1028 delta round 2026-10-29 (07a7fc6..e00c516)

**Range:** `07a7fc6e51df76f9eb8fd238a26f9d3fd0bc2a39..e00c516df11f75791cfab5ba27035650604c3e12`, the tip of
`integration/run-night-1028` (draft PR #483; record `docs/plans/run-night-1028.md`, rulings D-229). 25 code files,
+827/-100. Nine draft PRs stacked: #485 (#481: red `68f75b5`, fix `7a7508f`), #490 (#477, #478, #479: red `2911dda`,
fix `a78eb15`, its security round's MINORs `a56cf3d`), #487 (#466: red `7db7758`, fix `3486f82`), #489 (#453: red
`0eb5e12`, fix `59d12b7`), #486 (#463: `dcc3b24`, `38d9eab`, test only), #491 (#456, #457: `6df974d`, test only),
#492 (#452: `6e1512e`, test only), #495 (#444: red `6e7bdb9`, fix `fba96ba`), and build 7 (`4280613`).
**Risk tier:** HIGH. The range moves the deploy gate's exemption (#444), the refresh's build child and its clocks
(#453), and the policy file's parser and the re-spelling guard (#477-#479).
**Seat:** my own worktree `$TMPDIR/wt-tester-1028` on `review/release-tester-1028`, at `e00c516`, with its own
`.venv` (`make install`; `app` resolves to this tree's `src`) and no `advisor.db`, so nothing here is committed: this
verdict and the tests below are working-tree changes for the run's session to commit. A second detached worktree
(`$TMPDIR/wt-tester-1028-rg`, removed after) ran the red-to-green pairs with this seat's venv and `PYTHONPATH` on its
own `src`. Targeted test files only (the machine's load average was 27-90). No launchd service, owner data
directory, simulator, Fly or GitHub write was touched; nothing was pushed.
**Fresh eyes:** I wrote none of the range. My only code is the tests listed under "Tests added this review".
**Cross-model routing:** author family Claude / reviewer family Claude; no second family was available in this seat.
Fresh context: the diff, the issues with their comments, D-229 and the tests, not the implementers' sessions.

### Acceptance-criterion coverage
- **#481** (D-229 clause 1), the issue's done-when as triaged: each degraded state has its own guide in both
  languages, no empty and no shared sentence, `.available` none -> `ios/EngineTests/FrontDoorTests.swift:893`
  (no guide when available), `:898` (every degraded state: a title, steps, none blank, the "still answers" line;
  titles differ across states and languages; step lists differ as wholes), `:923` (added here: no Turkish sentence is
  an English one), `:936` (`.turnedOff` names "Apple Intelligence & Siri" / "Apple Intelligence ve Siri" and is a
  Settings remedy), `:946` (`.notEligible` is not), `:952` (the caption has a guide exactly when not available),
  `:959` (both button labels). GREEN (7 of 7). The Settings button is not drawn: D-126's client-decls control refuses
  the URL, the run's assumption, filed as #484; "on the device" is the owner's check. The screen wiring is M9.
- **#477** (1) the D-228 entry retired -> `tests/unit/test_accepted_respellings.py:337` (the committed file holds no
  re-spelling) and `test_accepted_cuts.py:85`; (2) the suite reads no committed policy -> `:343` (the loaders' defaults
  are the fixture's and read nothing) and, added here, `:352` (without the fixture both default to the committed file).
  GREEN. F108 is the probe of the symptom itself: an expired `until: 2026-10-01` entry put back in the committed file
  turns only the two tests that name it red (`:208`, `:337`); 271 refresh, restamp, carry, floor and cut tests stay
  green, where the night-1027 round saw 92 go red. That the hosted nights of 2026-10-27 and 2026-10-28 published the
  new names is a claim about served data, not checked offline here.
- **#478** a pair names rows, not models -> `:263` (an old model's second name the pairs do not list), `:270` (a
  listed sibling pair that is not itself a re-spelling), `:278` (added here: the new model's name no pair lists),
  `:310` (the control: both names listed, the model reads as it was). GREEN. Red under F97-F100.
- **#479** repeated keys and merge keys refused, `board:` that is not a name -> `:328` (a second `cuts`, a second
  `pairs` key; both parsers), `:361` (a merge key), `:371` (40,000 keys walked under 2 s), `:387` (a list or mapping
  as `board:`, cut and re-spelling). GREEN. Red under F89-F95.
- **#466** a non-object record reads as none -> `tests/unit/test_refresh_carry.py:529` (`[]`, `"x"`, `3`, `null`: the
  cycle's record is written). GREEN. Red under F79.
- **#453** M1 `-P` -> `tests/unit/test_refresh_build_child.py:154`; M2 bounded by the cycle -> `:171` (a stood-in
  deadline) and, added here, `:182` (the alarm `_Limits` sets is the deadline the child reads, and a closed cycle
  leaves none); M2 the fetch budget -> `:211` (handed down as `--fetch-seconds`) and `:233` (the build's
  `cycle_ends()` is set from it); R2 -> `:256` (`nan`, `inf` read as no time). GREEN. R1 (`NSAllowsLocalNetworking`)
  is not in this range's diff and has no test; the issue names it as a recommendation.
- **#463** linear whatever the load -> `tests/unit/test_arena_respelling.py:79`, a ratio between 5k and 20k spaces
  with a 0.5 s floor. GREEN here at load averages 27-90; the #417 regression still goes red (F101, F102). See M8.
- **#452** M1 -> `tests/unit/test_terminalbench_4.py:209` (deep nesting, a 5,000-digit integer, garbage: each a
  `SourceError`, never a `RecursionError`); M2 -> `tests/unit/test_simplebench.py:167` and
  `tests/unit/test_osworld.py:375`, ratios with floors of 1.0 s and 3.0 s. GREEN. Red under F103-F105; OSWorld's fault
  proof is the known timeout, not re-run.
- **#456** a missing installed workflow fails -> `tests/unit/test_nightly_hosted.py:483,489`. GREEN. F119, the
  installed path pointed at a missing file without touching `.github/` (agents never write there): RED, "is missing:
  the hosted engine's nightly refresh and deploy are off"; the pre-#456 body under the same fault: GREEN, the
  reported F41.
- **#457** a self-proof sample with a nested `name:` -> `conformance/test-ci-yaml.py:262,298`, run by the fallback
  parser itself whether PyYAML is installed or not. PASS. F118 (the fix at `:88` reverted): FAIL, "read the steps of a
  sample with `name:` nested under `with:` as ['hosted-state', 'after']".
- **#444** M2 symlink -> `tests/unit/test_deploy_gate_444.py:30`; M3 derived surface -> `:69` (a declared script, a
  dispatched workflow, a workflow running a deploy, and, added here, a dispatched workflow not in lower case) with its
  control `:80`; R2 forged blob -> `:88`; M1 the pin routed to security -> `:105` (light mode) and `:115` (derived from
  the gate's own constant). GREEN. Red under F111-F114, F116, F117. Known and filed, not re-raised: the commit and tree
  checks of `verified_blob` and `deploy_surface`'s fail-closed branch are untested (#494 M2-M3); a forged loose tree
  at the reviewed head (#493). A probe here confirmed #494 M1's mixed-case case: a declared `scripts/Ship_It.sh`
  shipped by an upgrade passes the gate (`declared()` lower-cases it); not live, the brief's four commands are lower
  case.
- **Build 7** (D-229 clause 2) -> `ios/ModelRanking.xcodeproj/project.pbxproj:239,260,280,296`, all four
  configurations `CURRENT_PROJECT_VERSION = 7`, `MARKETING_VERSION` unchanged. A record, no test.

### Red to green
- #481: `OnDeviceGuideTests` 6 tests with 14 failures at `68f75b5`; 6 of 6 GREEN at `7a7508f`.
- #477-#479: `test_accepted_respellings.py` + `test_accepted_cuts.py` 5 RED at `2911dda` (the unlisted name, both
  repeated-key shapes, the committed entry, the committed-policy default); 100 of 100 GREEN at `a78eb15`.
  `a56cf3d`'s tests on `a78eb15`'s code: 5 RED (the sibling pair, the merge key, the quadratic walk, both
  non-name boards); 47 of 47 GREEN at `a56cf3d`.
- #466: 4 of 4 RED at `7db7758`, GREEN at `3486f82`.
- #453: 5 RED at `0eb5e12` (`-P`, the deadline, the budget handed down, the build's side, finite times); 14 of 14
  GREEN at `59d12b7`.
- #444: 7 RED at `6e7bdb9`, 1 GREEN (the control); 8 of 8 GREEN at `fba96ba`.
- #463, #452, #456, #457 change tests only; each symptom is a fault that stayed green or a flaky bound, so their proof
  is the fault table (F101-F105, F118, F119).

### Fault injection
Each fault an exact single-occurrence replacement, run, the original bytes written back, md5 compared and
`git status` clean after each: `refresh.py` `5d6e5531360a014ae12f9ca7b41f568b`, `yaml_guard.py` `0b4b9eba...`,
`build.py` `3a1b05aa...`, `registry.py` `fca8e67c...`, `simplebench.py` `d0289da8...`, `terminalbench.py`
`12cf0448...`, `tests/conftest.py` `4db614f0...`, `data/accepted-cuts.yaml` `9df42ef5...`, `scripts/deploy_gate.py`
`fadc4291...`, `scripts/review_need.py` `9a54dbb5...`, `conformance/test-ci-yaml.py` `d7161657...`,
`FrontDoor.swift` `aec0978b...`. Every restore matched. F119 changes no file.

| ID | Fault | On the range's tests | After this round |
|---|---|---|---|
| F79 | `write_status` keeps a non-object record | RED (`test_refresh_carry.py:529` x4) | RED |
| F80 | the build child without `-P` | RED (`:154`) | RED |
| F81 | the cycle's deadline not applied to the child | RED (`:171`) | RED |
| F82 | the two-minute margin dropped | RED (`:171`) | RED |
| F83 | `_Limits` never sets the deadline | GREEN (all of `tests/unit`, 4677) | RED (`:182`) |
| F84 | `_Limits.close` leaves the deadline set | GREEN | RED (`:182`) |
| F85 | `--fetch-seconds` not passed | RED (`:211`) | RED |
| F86 | `max(0.0, ...)` dropped | GREEN | GREEN (equivalent: a spent budget refuses every fetch either way) |
| F87 | the build ignores `--fetch-seconds` | RED (`:233`) | RED |
| F88 | non-finite progress times read | RED (`:256`) | RED |
| F89 | `unique_keys=True` dropped from the policy reader | RED (`:328` x2, `:361`) | RED |
| F90 | the merge-key refusal dropped | RED (`:361`) | RED |
| F91 | a key counted twice allowed | RED (`:328` x2) | RED |
| F92 | the walk skips sequences | RED (`:328`, `:361`) | RED |
| F93 | the walk skips a mapping's values | RED (`:328`, `:361`) | RED |
| F94 | a cut's `board:` type check dropped | RED (`:387` x2) | RED |
| F95 | a re-spelling's `board:` type check dropped | RED (`:387` x2) | RED |
| F96 | the walk's seen-node check dropped | GREEN | GREEN (equivalent: revisits are bounded by the expansion limit) |
| F97 | old model's names need not all be listed | RED (`:263`) | RED |
| F98 | sibling pairs need not be re-spellings | RED (`:270`) | RED |
| F99 | the new model's names need not be exactly the listed ones | GREEN | RED (`:278`) |
| F100 | all three #478 conditions dropped | RED (`:263`, `:270`) | RED |
| F101 | #417 `_TEXT_BRACKET` lookbehind dropped | RED (`test_arena_respelling.py:79`, 1.03 s at 20k) | RED |
| F102 | #417 `_PAREN_EFFORT` lookbehind dropped | RED (`:79` x2, 1.54 s) | RED |
| F103 | #412 simplebench `\n\s*\];` restored | RED (`test_simplebench.py:167`, 86 s) | RED |
| F104 | terminalbench catches `ValueError` only | RED (`test_terminalbench_4.py:209`, nested) | RED |
| F105 | terminalbench catches `RecursionError` only | RED (`:209`, digits, garbage) | RED |
| F106 | the conftest fixture not autouse | RED (`:343`) | RED |
| F107 | the D-228 entry put back | RED (`:337`) | RED |
| F108 | the entry put back, expired (`until: 2026-10-01`) | RED (`:208`, `:337` only; 271 others green) | RED |
| F109 | `load_accepted_cuts`' default points elsewhere | GREEN | RED (`:352`) |
| F110 | `load_accepted_respellings`' default points elsewhere | GREEN | RED (`:352`) |
| F111 | the symlink refusal dropped | RED (`test_deploy_gate_444.py:30`) | RED |
| F112 | `rel in surface` dropped | RED (`:69` x3) | RED |
| F113 | declared scripts left off the surface | RED (`:69`, script) | RED |
| F114 | the on-disk workflow names left off the surface | GREEN | RED (`:69`, not in lower case) |
| F115 | the lower-cased workflow names left off the surface | GREEN | GREEN (equivalent: the on-disk names cover every file that exists) |
| F116 | `_object` does not hash the bytes | RED (`:88`) | RED |
| F117 | the pin left out of `EXCEPTION_FILES` | RED (`:105`, `:115`) | RED |
| F118 | #457's fallback-parser fix reverted | FAIL (`conformance/test-ci-yaml.py:298`) | FAIL |
| F119 | the installed nightly workflow missing (simulated) | RED (`test_nightly_hosted.py:483`) | RED |
| F120 | `hasGuide` always true | RED (`FrontDoorTests.swift:952`) | RED |
| F121 | `.turnedOff` not a Settings remedy | RED (`:936`) | RED |
| F122 | `.notEligible` sent to Settings | RED (`:946`) | RED |
| F123 | the Turkish "still answers" line in English | GREEN | RED (`:923`) |
| F124 | one Turkish `.turnedOff` step in English | GREEN | RED (`:923`) |

F83, F84, F99, F109, F110, F114, F123 and F124 stayed green; the code is correct in each, the tests had the gap, and
this round's tests close all eight rather than raising findings. F109/F110 is a gap #477's fixture opened: before it,
`test_accepted_cuts.py:88` called the loader with its default; now no test saw the default the hosted night reads.

### Test integrity
`git diff 07a7fc6..e00c516 -- tests ios/EngineTests conformance` deletes no test and adds no skip.
`test_accepted_cuts.py:88` now names the committed file (the fixture would otherwise answer); `:302` turns `==` into
`in` because `EXCEPTION_FILES` gained the pin, which `test_deploy_gate_444.py:115` holds; adding an entry there only
routes more to security. The three timing tests trade a wall-clock bound for a ratio with a floor (M8 on the arena
one). `test_nightly_hosted.py:483` drops its `if INSTALLED.exists()` guard, as #456 asks.

### Night-1028 delta BLOCKING
None.

### Night-1028 delta MINOR
- **M8** `tests/unit/test_arena_respelling.py:101` -- the #463 ratio `large < max(8 * small, 0.5)` floors at 0.5 s,
  and the regression it guards takes 1.03 s at 20k spaces here (F101, at a load average of 90; F102 1.54 s). A runner
  about twice as fast as this Mac passes the quadratic form through the floor, the narrow red margin M2 named. The
  simplebench and osworld floors leave 12x and 5x. Remedy: time 10k and 40k spaces, so the quadratic form takes about
  four times as long while the linear one stays far under the floor.
- **M9** `ios/ModelRanking/ContentView.swift:598-614,695-703,784-813` -- #481's screen wiring (the caption is a
  button exactly when `hasGuide`, the help line opens the guide, the sheet lists the steps) ran in no test here: the
  Engine tests hold `OnDeviceState`, and the UI tests are outside `check`. The existing
  `ios/UITests/ScreenPathTests.swift:199` `testTheQuestionSaysWhoReadsIt` matches `caption.label` exactly against the
  five caption sentences, and in every state but `.available` the caption is now a button whose label also holds an
  `info.circle` image. Not run here (the simulator is shared with another session). Remedy: run that UI test before
  the build 7 upload and, if the label changed, give the image `.accessibilityHidden(true)` or match the label's
  prefix; a UI test that taps the caption and finds the first step would hold the sheet.
- Closed in this range: M1 by `test_terminalbench_4.py:209` (#452), M2 by the three ratio tests (#452, #463; M8
  is what remains), M3 by `test_nightly_hosted.py:483,489` (#456), M4 by `conformance/test-ci-yaml.py:262` (#457), M6
  by `test_refresh_carry.py:529` (#466), M7 by `a78eb15` and the conftest fixture (#477).

### Night-1028 delta suite result
- Targeted, in this seat at `e00c516`: the twelve test files the range touches, 418 passed; with this round's tests,
  the changed files and their neighbours 316 passed, the Swift manifest and client-contract tests 84 passed, the three
  timing tests 4 passed serially; `conformance/test-ci-yaml.py` PASS; `swift test --filter OnDeviceGuideTests` 7 of 7,
  and `swift test --list-tests` matches `ios/EngineTests/test-manifest.txt`. `ruff check` on the three changed test
  files is clean. One full `tests/unit` run went with F83 in place: 4677 passed, 59 skipped. `make test` and
  `make check` were not run in this seat (the machine's load; no `advisor.db`): the commit hook's `make check-fast` is
  the run's session's.
- Coverage on touched code: every changed statement of `refresh.py` (23) and `build.py` (6) runs in the targeted
  set; of `yaml_guard.py`'s 21, all but `:164` (the seen-node `continue`, F96, equivalent). `scripts/deploy_gate.py`
  runs in a subprocess, which coverage does not see; its faults above stand in.
- **Mutation kill-rate (advisory):** no runner is wired. F79-F124: 35 of 46 killed on the range's own tests, 8
  survived and 3 equivalent; 43 of 46 killed after this round's tests, the equivalent F86, F96 and F115 left.

### Night-1028 re-check 2026-10-29 (e00c516..3cddbdd)
`git diff e00c516 3cddbdd -- ios tests src` is this round's tests, byte-identical to what this seat wrote, and the two
fixes below; the rest is this verdict and `docs/plans/run-night-1028.md`. Seat: a fresh worktree
`$TMPDIR/wt-tester-1028b`, detached at `3cddbdd`, with its own `.venv`; nothing committed, nothing pushed.
- **M8, fixed:** `tests/unit/test_arena_respelling.py:98` now times 10k and 40k spaces against the same
  `max(8 * small, 0.5)`. GREEN at `3cddbdd` (load average about 2). F101 (`_TEXT_BRACKET`'s lookbehind dropped): RED,
  "10k spaces: 0.2544 s, 40k: 3.9675 s"; F102 (`_PAREN_EFFORT`'s): RED on both shapes, 6.12 s and 6.21 s at 40k.
  The regression now runs about 8x past the floor, where it ran 2x; `registry.py` restored, md5
  `fca8e67c83941ae93928d07429017011` before and after, `git status` clean.
- **M9, fixed as far as this seat can run it:** `ios/ModelRanking/ContentView.swift:610` gives the caption's button
  `.accessibilityLabel(Text(UIText.onDeviceCaption(onDevice, language)))`, so its label is the caption's sentence
  again, the one `ios/UITests/ScreenPathTests.swift:199` matches, and not the sentence plus the `info.circle` image.
  `make client-decls`, which type-checks every file under `ios/ModelRanking` against the iOS SDK: PASS, 4
  configurations. The UI test was not run here (the simulators are booted by another session); running it before the
  build 7 upload stays the owner's.
- This round's tests at `3cddbdd`: the three Python files and the arena test, 196 passed; `swift test --filter
  OnDeviceGuideTests` 7 of 7.

## Delta round 2026-10-31 (3cddbdd..290557c)

**Range:** `3cddbddaa777f327b1a2bf0bb2ff7a35b9e196e9..290557c39d6e672877cf6399b9d21eab2403ffbf`, `main` after #514
(`integration/run-1030`), #513, #512 (`integration/fixes-1030`), #502, #499, #498 and #497. 30 code files, 49 files in
all, 67 commits. Issues closed in the range: #496, #494, #488, #493, #500, #484, #510, #506, #511, #509, #503, #501,
#505, and the owner's guard patch (#497 docs, #498 `f5b9395`). Rulings: D-230, D-231.
**Risk tier:** HIGH. Twelve of the range's issues change or test the deploy gate (`scripts/deploy_gate.py`,
`scripts/brief_fields.py`), two the client's egress controls (#484, D-230) and its transport exception (#488), one
the Bash guard (#498), one the refresh's status-record readers (#496).
**Seat:** my own worktree `tester-wt`, detached at `290557c`, with its own `.venv` (`make install`, editable to this
tree's `src`) and a copy of the main clone's `advisor.db`; `make check` and `make ui-test` ran there. A second
detached worktree `tester-rg` ran the red commits; a third, `tester-fi`, the fault injection, each with this seat's
venv and the tree's own `src` (`pythonpath`). All three under this session's scratchpad, removed after. A fresh
artifact for `make ui-test` was built into the scratchpad (`app.workflows.refresh --fetch-epoch`: 19 surfaces
answering, scores 14,666 rows). No launchd service, owner data directory, Fly or GitHub write was touched; the only
simulator used was `iPhone 17`, shut down when this round started; nothing was committed or pushed.
**Fresh eyes:** I wrote none of the range. My only code is the two test files under "Tests added this review", left
uncommitted for the run's session to apply.
**Cross-model routing:** author family Claude / reviewer family Claude; no second family was available in this seat.
Fresh context: the diff, the issues with their comments, D-230, D-231 and the tests, not the implementers' sessions.

### Acceptance-criterion coverage

- **#496** (one reader of the status record; a record nested past the recursion limit reads as none, for all four
  readers) -> `tests/unit/test_refresh_carry.py:547` drives `_read_last_ok`, `_another_release_built`,
  `nightly.read_record` and `write_status` over a 200,000-deep `.refresh.json`. RED at `2bba8cf`, GREEN at `290557c`;
  red under F1 (RecursionError dropped from `status_record.read_status`) and F49 (`nightly.read_record` reading the
  file itself). `src/app/workflows/status_record.py` 100% covered. Behaviour note: `read_record` now returns None for
  a record of `{}` where it returned `{}`; `built_by_another` then answers False instead of True, but the only caller
  that reads it (`src/app/adapter/nightly.py:374`) ORs it with `needs_catch_up`, which is True for both, so the
  catch-up is unchanged.
- **#494** M1 (every spelling of a declared command: `./x`, `bash ./x`, mixed case, absolute, a workflow by its stem
  and by its `name:`) -> `tests/unit/test_deploy_gate_494.py:37` (six cases); M1's fail-closed declarations (none,
  `make <target>`) -> `:48`; the control -> `:58`; M2 (a forged pinned tree) -> `:72`; M3 (an unreadable base
  workflow) -> `:117`; R2 (a link at the pin) -> `:132`; R1 (git cannot list) -> `:156`. RED at `ec5d662`: 9 of 12
  (the three green there are the control and the two test gaps M2 and M3, which tested code already in place). Red
  under F2-F5, F25, F30, F31, F36.
- **#493** (the reviewed head's commit and every tree under it hashed) -> `tests/unit/test_deploy_gate_493.py:26`
  (a forged subtree), `:78` (a forged reviewed commit, the review's B1), `:100` (two levels down), `:110` (a
  zero-padded `040000` tree), `:126` (fail closed with no index listing or no git). RED at `6846467`. Red under F6,
  F7, F10, F12, F14, F37.
- **#500** (the gate refuses an index entry flagged assume-unchanged or skip-worktree) ->
  `tests/unit/test_deploy_gate_493.py:49` end to end (RED at `6846467`) and `:143`, which is what holds the refusal
  itself: since #505 the comparison reads content, so the end-to-end case stays green without `_flagged` (F8), and
  only `:143` (`changed_since` returns None with the flag set) goes red. `closure_check` reads the same
  `changed_since` (`scripts/closure_check.py:86`).
- **#506** (a code file renamed into a record path is both its sides) -> `tests/unit/test_deploy_gate_506.py:18`
  (committed, uncommitted, intent-to-add) and `:35` (a rename-detection setting). RED at `aab6906`, 3 of 3. Since
  #505 the old side is a tree entry missing on disk (`_differs`), red under F15.
- **#509** (every base blob the gate trusts read through a verified path; one test per probe) ->
  `tests/unit/test_deploy_gate_509.py:31` (probe 1, the pin), `:43` (probe 2, the brief), `:55` (a forged base
  workflow), `:84` (a forged workflows tree), `:98` (a link beside the workflows). RED at `025e407`, 3 of 3. Red under
  F11, F13, F32, F36.
- **#510** (a forged pinned commit does not exempt a changed tool) -> `tests/unit/test_deploy_gate_494.py:96`. GREEN
  at `290557c`, but see "Fault injection" F12b: #510's mutant was in `_object`, which #511 removed; the analogue in
  the one verified reader (`scripts/brief_fields.py`, `batch_read`'s hash comparison for a commit) stays green there,
  because `_commit` peels the pinned commit and git refuses the forged object first. The test is red only with both
  gone (F12c). This review's `tests/unit/test_deploy_gate_510_tester.py:20` holds the reader's check alone (red under
  F12d).
- **#511** (one verified reader for `_unhashed`, `verified_blob` and #509's reads) ->
  `tests/unit/test_deploy_gate_511.py:25`, `:38` (both route through the shared reader and parser), `:45` (the
  control). RED at `d59244d`, 2 of 3 (the control green). `grep -n 'def _object\|20-byte' scripts/deploy_gate.py`:
  no second reader left.
- **#501** (a declared command is read only through the programs the gate knows; every listed spelling refuses, a
  control still exempts) -> `tests/unit/test_deploy_gate_501.py:41` (cd-then-relative, `$PWD`, `python -m`, a
  directory, `just`, `bash -c`, and the review's semicolon, assignment-first, workflow-id and known-program-expansion
  cases), `:50` (a dispatched workflow that runs `make` or `just`), `:63` (the controls: `fly deploy`, a script,
  `bash` with a script, `gh workflow run`). RED at `bde8f45`, 7 of 11 (the four controls green). Red under F23-F25,
  F27-F29. D-231 clause 1's named enumeration: `KNOWN_PROGRAMS = {"fly", "flyctl"}` (`scripts/deploy_gate.py:437`).
- **#505** (content, not git's state: fsmonitor, a stat-clean entry, an attributes filter, `info/exclude`,
  `core.excludesFile`, a self-ignoring `.gitignore`) -> `tests/unit/test_deploy_gate_505.py:25`, `:37`, `:51`, `:60`,
  `:68`, `:77`, one per bypass; the committed `.gitignore` still counts `:84`; the review's M1 to M3 and R1 to R3 at
  `:101`, `:110`, `:127`, `:150`, `:160`, `:173`, `:185`, `:195`, `:204`. RED at `5ce756f`, 6 of 7 (the control
  green). Red under F16, F18, F21, F22, F33, F34, F38. F19 (`--work-tree` dropped from the untracked listing)
  stayed green; this review's `tests/unit/test_deploy_gate_505_tester.py:20` closes it (below).
- **#484** (D-230: the guide shows "Open Settings" where the remedy is in Settings, through one door pinned by both
  client gates) -> `tests/unit/test_settings_door_484.py:27` (the sheet's button sits under `guide.opensSettings`, a
  source-text test), `:37`, `:46`, `:66` (the compiled gate grants the door only while its bytes hash to the pin),
  `:54` (the text gate's one exact expression), `:83` (each declaration seen on the shipping client);
  `ios/EngineTests/FrontDoorTests.swift:936` (which states open Settings, both languages). RED at `78c0ef0`, 4 of 4.
  Red under F40-F45. `make client-decls` PASS in `make check` (23 client files, 4 configurations). No run taps the
  button: M12.
- **#488** (Done when: the Release `.app`'s Info.plist has no `NSAllowsLocalNetworking`, the Debug one has it, and a
  Debug simulator build still reaches a local engine) -> `tests/unit/test_testflight_ready.py:166` (Info.plist
  preprocessed per configuration as Xcode does), `:183` (no local file can give Release the key). RED at `66a49f5`,
  2 of 3 (Debug-True green there, as it should be). Red under F46-F48. Beyond the test, the built bundles, read with
  `plutil -p`: a Release build for the simulator (`xcodebuild -configuration Release`, this seat's derived data) has
  `NSAppTransportSecurity => {}` and `EngineURL => https://model-ranking.fly.dev`; the Debug build `make ui-test`
  made has `NSAllowsLocalNetworking => true` and reached the engine on `127.0.0.1:8090` (19 of 19 ScreenPathTests).
- **#503** (`make ui-test` green on main) -> `make ui-test` against a fresh artifact, run 3 below: engine up 23 of 23,
  engine down 2 of 2, `ios/UITests/FailureScreenTests.swift:21,40` green. Run 1 on the same tree was red in the
  engine-down pass, both FailureScreenTests, #503's exact symptom: M10.
- **The guard patch** (#498, `f5b9395`: `v*` tags and replace refs are the owner's; reading tags and making other
  tags stay allowed) -> `tests/unit/test_bash_guard_bounds.py:1063` (27 refusals), `:1078` (23 allowed). The patch's
  test file run against the guard of `f5b9395~1`: 27 failed (every refusal), 23 passed (every allowed case). The
  pin: `.claude/settings.json` names sha256 `9d1faaf6bf7f`, the hash this session's own guard checks on every Bash
  call. #497 is a docs row (`docs/owner-actions.md`) with nothing to test.

### Red to green
Each "reproduce" commit, its new test file run against its own tree (the code before the fix), with this seat's
venv: `2bba8cf` 1 failed; `ec5d662` 9 failed, 3 passed; `66a49f5` 2 failed, 1 passed; `6846467` 3 failed, 1
passed; `78c0ef0` 4 failed; `aab6906` 3 failed; `d59244d` 2 failed, 1 passed; `025e407` 3 failed; `bde8f45` 7
failed, 4 passed; `5ce756f` 6 failed, 1 passed. Every green case at a red commit is a control or a test of code
already in place (named per issue above). All green at `290557c` (`make check`). #510 is test-only (its red is F12c);
#503 is red in run 1 and green in runs 2 and 3 below.

### Fault injection
Each fault injected in `tester-fi` at `290557c`, the deploy gate's eleven test files run (`-n 6 -x`), then the exact
string replaced back and the file's md5 compared with its pre-injection hash (`f34f0281ae13` for `deploy_gate.py`,
`f816b0a7e85f` for `brief_fields.py`; every revert matched, `git status` clean after). One revert by my harness's
first version replaced the wrong occurrence (F2: the injected text occurred earlier in the file); I repaired it by
exact replacement, the md5 matched the committed blob, and the harness then reverted by position.

| # | Fault | Result |
|---|---|---|
| F1 | `read_status` without RecursionError | RED `test_refresh_carry.py:547` |
| F2 | `_named_files` without `normpath` | RED `test_deploy_gate_494.py:58` |
| F3 | an empty declaration not failing closed | RED `:48[no-deploy-command]` |
| F4 | `_files` not lower-casing | RED `test_deploy_gate_444.py` (workflow not in lower case) |
| F5 | `_blob` accepting any mode | RED `test_deploy_gate_494.py:132` |
| F6 | `compare_problem` ignoring `_unhashed` | RED `test_deploy_gate_493.py:26` |
| F7 | `_unhashed` not walking below the root | RED `:26` |
| F8 | `_flagged` returning none | RED `:143` only (see #500) |
| F10 | `_subtrees` by spelling `40000` | RED `:110` |
| F11 | `devflow_pin` by `git show` | RED `test_deploy_gate_509.py:31` |
| F12 | `batch_read` skipping a commit's hash | RED `test_deploy_gate_493.py:78` |
| F12b | the same, #510's test alone | GREEN `test_deploy_gate_494.py:96` -- closed by this review's test |
| F12c | F12 and `_commit` without the peel | RED `:96` |
| F12d | F12 against this review's test | RED `test_deploy_gate_510_tester.py:20` |
| F13 | `batch_read` skipping a blob's hash | RED `test_deploy_gate_444.py` (forged pinned blob) |
| F14 | `batch_read` skipping a tree's hash | RED `test_deploy_gate_493.py:26` |
| F15 | `_differs`: a missing file is no change | RED `test_deploy_gate_444.py` (symlink) |
| F16 | `_differs` ignoring the executable bit | RED `test_deploy_gate_505.py:127` |
| F17 | `_differs`: a 120000 entry not required to be a link | GREEN, equivalent: `os.readlink` on a regular file raises, which `_differs` reads as a change |
| F18 | `_new_files` without the index's extra entries | RED (three cases) |
| F19 | `--work-tree` dropped from the untracked listing | GREEN -- closed by this review's test (F19b RED) |
| F19c | `--work-tree` dropped from the cached listing | GREEN, equivalent: staged paths are kept only when they exist under `root` |
| F20 | `_PLAIN_GIT` without `core.fsmonitor=false` and `core.untrackedCache=false` | GREEN, equivalent on git 2.54 (measured: with a quiet fsmonitor and the untracked cache on, `git status` hides a new file, `git ls-files --others` lists it) |
| F21 | a folder's glob characters not escaped | RED `test_deploy_gate_505.py:204` |
| F22 | a nested `.gitignore` not scoped to its folder | RED `:110` |
| F23 | a compound command read as one | RED `test_deploy_gate_501.py:41[semicolon]` |
| F24 | an assignment before the program | RED `:41[assignment-first]` |
| F25 | an unknown program read as known | RED `test_deploy_gate_494.py:48[make-target]` |
| F26 | `bash -<option>` not refused by its dash | GREEN, equivalent unless a tracked file is named like an option: the option names no file, which refuses |
| F27 | a path-like word naming no file | RED `test_deploy_gate_501.py:41[known-program-expansion]` |
| F28 | a dispatch by id | RED `:41[workflow-id]` |
| F29 | a dispatched workflow running `make` | RED `:50[make]` |
| F30 | an incomplete workflow read not failing closed | RED `test_deploy_gate_494.py:117` |
| F31 | a failed base workflow file ignored | RED `:117` |
| F32 | an unreadable base workflows folder ignored | RED `test_deploy_gate_509.py:84` |
| F33 | `changed_since` ignoring `compare_problem` | RED `test_deploy_gate_493.py:143` |
| F34 | `_redirected` never set | RED `test_deploy_gate_505.py:160` |
| F35 | a non-directory entry on the way not refused | GREEN; `batch_read`'s kind check refuses every such entry but a zero-padded `040000` directory, which then reads its own hashed content: stricter than needed, no safety effect |
| F36 | the brief at the base by `git show` | RED `test_deploy_gate_494.py:72` and the #509 brief probe |
| F37 | a commit naming no tree passed | RED `test_deploy_gate_493.py:78` |
| F38 | a link entry compared as a file | RED `test_deploy_gate_505.py:173` |
| F40 | the door's pin not checked | RED `test_settings_door_484.py:46` |
| F41 | the door's grant not tied to the pin | RED `:66` |
| F42 | the door's declarations not required to be seen | RED `:83` |
| F43 | a changed door not reported | RED `:66` |
| F44 | the button outside `opensSettings` | RED `:27` |
| F45 | a second address in the door | RED `:37` |
| F46 | Info.plist's exception unconditional | RED `test_testflight_ready.py:166[Release-False]` |
| F47 | Release defining `ENGINE_LOCAL_NETWORKING` | RED `:166[Release-False]` |
| F48 | Debug not defining it | RED `:166[Debug-True]` |
| F49 | `nightly.read_record` reading the file itself | RED `test_refresh_carry.py:547` |

**Mutation kill-rate (advisory):** no mutation runner is wired for this stack. Hand faults: 49 run (F9 was a
mistyped target and is not counted), 43 killed by the range's own tests, 6 green: F12b and F19 are closed by this
review's two tests; F17, F19c, F20 and F26 are equivalent as measured above; F35 is a strictness with no safety
effect. 45 of 49 killed after this review's tests.

### Interactions checked
- **The content comparison on a real tree.** With both verdicts' `**Reviewed head:**` set to `290557c` in
  `tester-wt` (after `make check` and three `make ui-test` builds, so `.venv`, `build/`, `advisor.db`, `.gp/`,
  `coverage.json` and the caches are all there), `scripts/deploy_gate.py --check` printed "no code changed since"
  for both and PASS, in about 4 s; the two files were restored byte for byte (md5) after. No ignored file reads as a
  change.
- **The pin fixture's change** (`tests/unit/test_deploy_gate_pin.py:59`, `conformance/test-deploy-shipped.py`): the
  fixture now declares `fly deploy`. With #494's fail-closed empty declaration, a fixture with none would make every
  refusal test pass vacuously (the #494 review's B1); declaring one makes them able to fail again. A strengthening.
- **`test_deploy_gate_dispatch.py`'s injected failure** moved from `subprocess.run` (`git show`) to
  `brief_fields.batch_read`, the reader #509 put in its place; the same case (a base workflow unreadable, so every
  dispatch is a deploy) is asserted.

### Test integrity
`git diff --diff-filter=D --name-only 3cddbdd..290557c`: nothing deleted. The four modified test files only add a
declaration to a fixture (above), add a table name to a list the client-decls test empties, and re-point one
injected failure; no assertion is removed or weakened. No security-invariant test was modified or deleted.

### Delta BLOCKING
None.

### Delta MINOR
- **M10** `scripts/ui_test.sh:93-95,99,105` -- #503's fix holds only while the simulator is already booted. Run 1 used
  `UI_TEST_DEVICE="iPhone 17"`, shut down at the start: xcodebuild boots it for the online pass and shuts it after,
  so `forget_answers`'s `xcrun simctl uninstall` fails ("Unable to lookup in current state: Shutdown", in
  `xcodebuild.log`), `|| true` hides it, the app keeps its answer, and both FailureScreenTests fail ("the failure
  screen never appeared", `FailureScreenTests.swift:23`; `:42`), engine down exit 65: #503's symptom. With the
  device booted first, run 2 (`UI_TEST_ONLY=FailureScreenTests`) and run 3 (all) are green. On the owner's Mac the
  default `iPhone 17 Pro` is usually booted, which is why #519's run passed. Remedy: boot the device before the
  uninstall (`xcrun simctl boot "$DEVICE" 2>/dev/null || true`, or `simctl bootstatus "$DEVICE" -b`), and fail the
  run when the uninstall fails for any reason but "not installed". Not a deploy blocker: the harness only.
- **M11** `scripts/deploy_gate.py:940-947` (`toplevel`), `:593-602` (`_redirected`) -- the #505 review's M2 by the
  environment. With `GIT_WORK_TREE` naming a clean checkout of the reviewed head, `deploy_gate.py --check` (what `make
  deploy-check` runs) and the argv form (`deploy_gate.py "fly deploy"`) both judge that checkout: a product change to
  `src/app.py` in the tree being deployed printed "no code changed since" and PASS, exit 0 (probed on the `_installed`
  fixture). `toplevel` honours the variable, and `_redirected` reads only `core.worktree`. The Bash guard's `--judge`
  path is not fooled (it judges the folder it runs in; this review's test), and the guard allows
  `GIT_WORK_TREE=... make deploy-check` (probed through `judge_call`). `fly deploy` stays the owner's (D-185), so no
  agent deploy passes through this; what can be forged is the PASS of `make deploy-check` that `/going-live` and the
  owner read. A gate result that stays green with no test, so the Escalate-NOW class: handed to the
  Security-Reviewer. Remedy: run the gate's git calls with the `GIT_*` environment removed, or refuse while any of
  `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_OBJECT_DIRECTORY`, `GIT_ALTERNATE_OBJECT_DIRECTORIES` or
  `GIT_CONFIG_*` is set; with one test per variable. Tonight's deploy is the owner's, by hand, from the owner's own
  shell, where none is set.
- **M12** `ios/ModelRanking/ContentView.swift:800-805` -- #484's button is proven by a source-text test
  (`tests/unit/test_settings_door_484.py:27`, red under F44) and the door by the two pins; no run taps it. A UI test
  cannot reach the guide on this Mac: the simulator's caption is "Apple Intelligence enhanced" (no guide). The draft
  UI test I wrote (`IntelligenceGuideTests`, kept outside the proposed tests because it skips here) compiled and
  skipped in run 3. Remedy: a launch argument that scripts `OnDeviceState` for UI tests, as `-UITestRouting` scripts
  the model tier, then that test; until then the button on a device is the owner's check before the TestFlight build.

### Delta suite result
- **`make check`** in `tester-wt` at `290557c`, serial, the merge gate: exit 0. session-check; lint (ruff: all checks
  passed); typecheck (mypy: no issues in 55 source files); pytest 4872 passed, 37 skipped (the contract and Epoch
  skips the budget names), offline sandbox, artifact required, 450 s; coverage 93% (refresh.py 97%, nightly.py 99%,
  status_record.py 100%); coverage-floor PASS (55 modules); `coverage_floor --derive`: CI will skip 96 of 4909, the
  budget 96; check-records and its self-test PASS; install-check; shell-dialect (12 scripts); wave-check-all (68
  records); conformance PASS (33); swift-test PASS (734, each in the manifest; SlowTierTests 7 of 7); client-decls
  PASS (23 client files, 4 configurations).
- **`make ui-test`** (D-175; not in check) against the fresh artifact, `UI_TEST_DEVICE="iPhone 17"`, engine on
  `127.0.0.1:8090`:
  - run 1 (the device shut down at start): engine up exit 0 (19 ScreenPathTests and 4 ScrollStepTests, 23 of 23,
    including #503's three: `testCodingGetsTwoFamilyLists...`, `testCodingShowsBothAnswers...`,
    `testFindAModelAnswersTheQuestionAsRouted`); engine down exit 65, both FailureScreenTests red (M10).
  - run 2 (the device booted, `UI_TEST_ONLY=FailureScreenTests`): exit 0, 2 of 2.
  - run 3 (the device booted, every class, with the draft guide test added for that run only and removed after):
    engine up 24 executed, 0 failures, the draft skipped; engine down 2 of 2; exit 0.
- **This review's tests**, each in `tester-fi` at `290557c`: `test_deploy_gate_505_tester.py` 1 passed,
  `test_deploy_gate_510_tester.py` 1 passed, ruff clean; each red under its fault (F19b, F12d).

## Delta round 2026-10-31b (ed18de5..243d115)

**Range:** `ed18de5bef8ad54d501b8a268db9900073ab903f..243d115`, the head of `integration/fixes-1031` (#532, #537,
#540, #538, #539): #517 (the policy, the workflows and the DevFlow pin at the merge-base AND the default branch's tip;
D-232 clause 1, D-233), #522 (a dispatched deploy workflow's text puts what it names on the deploy surface; D-232
clause 2), #518 (tests only, the verified reader's fail-closed paths), #535 (`Date.<=` on the standings sink's
Foundation list). Code: `scripts/deploy_gate.py`, `scripts/brief_fields.py`, `scripts/client_decl_gate.py`; tests:
three new files. Acceptance criteria read from `gh issue view 517/522/518/535` and `docs/decisions.md:6365`
(D-232), `:6392` (D-233).
**Risk tier:** HIGH. Every code change is to the deploy gate or a privacy gate (D-180).
**Seat:** my own worktree on `review/release-delta-1031b` at `243d115`, its own `.venv` (`make install`) and its own
copy of `advisor.db`, under this session's scratchpad. Red runs were done in the same tree by writing the pre-range
files with `git show ed18de5:<path> >` and writing HEAD's back; every fault was reverted by exact string replacement
and md5-checked against its pre-injection hash (`9c6737f89b08` `deploy_gate.py`, `bb009a5cd391` `brief_fields.py`,
`88e92f954bf2` `client_decl_gate.py`; every revert matched, `git status` clean after each). No launchd service, owner
data directory, Fly or GitHub write was touched; nothing was pushed.
**Fresh eyes:** I wrote none of the range. My only code is the three test files at `6e6f5be`.
**Cross-model routing:** author family Claude / reviewer family Claude; no second family was available in this seat.
Fresh context: the diff, the four issues, D-232, D-233 and the tests, not the implementers' sessions.

### Acceptance-criterion coverage

- **#517 / D-232 clause 1: `Deploy commands:` read at the merge-base and the tip, the union guarded** ->
  `tests/unit/test_deploy_gate_517.py:42` runs `deploy_gate.py "fly deploy"` on a branch cut before the declaration,
  its own brief without it: exit 2. RED at `ed18de5`'s code, GREEN at `243d115`; red under F1 (`protected_bases`
  returns the merge-base only, `scripts/brief_fields.py:339`) and F2 (`declared` reads the first base only,
  `scripts/deploy_gate.py:692`).
- **#517 / D-232 clause 1: `Working mode:` read at both, each mode's Tester owed** -> `test_deploy_gate_517.py:55`
  (the tip says heavy, the merge-base and the tree light: `--check` refuses and names heavy). RED pre-fix; red under
  F1, F3 (`scripts/deploy_gate.py:660` reads the first base's mode only).
- **#517 / D-232 clause 1: the base workflows read at both** -> `test_deploy_gate_517.py:89` (a deploy workflow only
  the tip holds: `gh workflow run release` exit 2). RED pre-fix; red under F4 (`scripts/deploy_gate.py:907`, the first
  base only).
- **D-233: a tooling file is DevFlow's only when both pins hold its bytes** -> `test_deploy_gate_517.py:67` (a branch
  cut before an upgrade restoring the older pin's bytes, carrying the newer verdicts: refused, names
  `scripts/tool.py`). RED pre-fix; red under F5 (`devflow_pins` reads the first base, `scripts/deploy_gate.py:412`)
  and F6 (`all` to `any`, `:437`).
- **D-233: "a base with no pin, or a pin that does not read, exempts nothing"** -> no test held it: F7 (`all(found)`
  to `any(found)`, `scripts/deploy_gate.py:412`) stayed green on all 284 deploy-gate tests. Closed by
  `tests/unit/test_deploy_gate_517_tester.py:33` (the tip's pin removed, garbled, emptied after the branch was cut;
  the control first passes with both pins) and `:45` (the merge-base's pin garbled, the tip pinning the upgrade): each
  red under F7, GREEN at `6e6f5be`.
- **#522 / D-232 clause 2: every file the workflow's text names is on the surface; a recipe runner anywhere, a change
  of directory, or a local `uses: ./` exempts nothing** -> `tests/unit/test_deploy_gate_522.py:58`, 19 spellings
  through `deploy_gate.py --check` (the issue's eight, the #522 review's B1 five and M1/R4 six). 14 RED at
  `ed18de5`'s code; the 5 path/case runner spellings were refused before #522 and are held as regressions, as the
  test says. Red under F8 (`named |=` dropped, `scripts/deploy_gate.py:581`), F10 (`cd` dropped), F11 (`uses: ./`),
  F12 (`working-directory:`), F13 (`env -C`), F15 (`re.IGNORECASE`), F17 (`$X` expansions kept), F18 (no leading-`/`
  strip), F19 (the whole `_UNREAD_IN_WORKFLOW` search dropped, `:536`). Three parts no test held: F9 (`pushd`
  dropped), F14 (`--chdir` dropped), F20 (`/` added to the runner's look-behind at `:524`, which hides `bash -c
  '/usr/bin/make ship'`). Closed by `tests/unit/test_deploy_gate_522_tester.py:30` (`pushd`, `env --chdir`, `env
  --chdir=`, `bash -c '/usr/bin/make ship'`, `sh -c "./make ship"`): each red under its fault, GREEN at `6e6f5be`.
- **#522: the issue's setup-line decision (checkout, `pip install` must not empty the surface)** ->
  `test_deploy_gate_522.py:67` (a workflow of setup steps and the declared deploy script leaves a plain tooling file
  DevFlow's: exit 0) and `:78` (`env FOO=1 bash -c` is no `env -C`); red under F16 (the `(?-i:` guard dropped).
- **#518: one test per surviving mutant, or a sentence why it is equivalent** -> SHA-256 ids (#511 R1, #509 N14):
  `tests/unit/test_deploy_gate_518.py:31`, red under F21 (sha1 always, `scripts/brief_fields.py:145`), F22 (the
  commit's `tree` regex narrowed to 40, `:180`) and F25 (the walk's id size fixed at 20 bytes); `40000` on the way
  (#511 R2, #509 N7): `:54`, red under F23 (the type bits instead of the spelling at `:207`); a nested tree error
  (#509 N12): `:69`, red under F24 (`continue` for `raise` at `:305`); N13b: the equivalence sentence is
  `docs/process-log.md:1668`. Tests only, so no red commit: each test passes on `ed18de5`'s code, as it should.
- **#535: a reviewed edit adds `Foundation.Date.<=` to `SINK_FOUNDATION_ALLOWED` with its reason** ->
  `scripts/client_decl_gate.py:1391-1393` (the entry and its reason). Proven through the real gate: `make
  client-decls` PASS at `243d115` (23 client files, 4 configurations, 83 s); with the entry removed (F26) it fails in
  all four with the issue's exact message ("`Foundation.Date.<=` is not on the list ..."), then PASS again after the
  in-place restore. CI does not run client-decls, so `tests/unit/test_client_decl_gate_535_tester.py:41` holds the
  allowance in the unit suite (red under F26), `:48` holds that `<`, `>`, `>=` and `==` stay refused in the same sink,
  and `:54` that the engine client's sink did not gain it. The gate reported `<=` only, so the narrow edit matches
  the issue's "if the same resolution now applies" clause.

### Red to green
The range's own tests run against `ed18de5`'s `scripts/deploy_gate.py` and `scripts/brief_fields.py`: 18 failed, 12
passed. Failed: all four of `test_deploy_gate_517.py`, 14 of the 19 spellings of `test_deploy_gate_522.py:58`. The
twelve green: the five runner spellings refused before #522, the two #522 controls, the five #518 tests (tests only).
All 30 GREEN at `243d115`. #535: `make client-decls` red with the entry removed (F26), green with it.

### Fault injection
Each fault injected in this tree, the deploy-gate tests run (`tests/unit` and `conformance`, `-k "deploy_gate or
brief_fields or deploy_shipped"`, `-n 8 -x`), reverted by exact string replacement, md5 compared.

| # | fault | result |
|---|---|---|
| F1 | `protected_bases` returns the merge-base only | RED `test_deploy_gate_517.py:42`, `:55` |
| F2 | `declared` reads the first base only | RED `:42` |
| F3 | the verdicts read the first base's mode only | RED `:55` |
| F4 | `_workflow_texts` reads the first base only | RED `:89`, `test_deploy_gate_494.py` |
| F5 | `devflow_pins` reads the first base only | RED `:67` |
| F6 | `shipped_unchanged` `all` to `any` | RED `:67` |
| F7 | `devflow_pins` `all(found)` to `any(found)` | GREEN; RED `test_deploy_gate_517_tester.py:33`, `:45` |
| F8 | the workflow's named files not added to the surface | RED `test_deploy_gate_522.py:58[a-script]` |
| F9 | `pushd` dropped | GREEN; RED `test_deploy_gate_522_tester.py:30[pushd-then-relative]` |
| F10 | `cd` dropped | RED `:58[cd-then-relative]` |
| F11 | `uses: ./` dropped | RED `:58[local-uses]` |
| F12 | `working-directory:` dropped | RED `:58[working-directory]` |
| F13 | the `env -C` alternative dropped | RED `:58[env-C]` |
| F14 | `--chdir` dropped | GREEN; RED `test_deploy_gate_522_tester.py:30[env-chdir]`, `[env-chdir-equals]` |
| F15 | `re.IGNORECASE` dropped | RED `:58[expansion]` |
| F16 | `(?-i:` dropped (a lower-case `-c` read as `-C`) | RED `:78` |
| F17 | expansions not taken out | RED `:58[workspace-variable]` |
| F18 | no leading-`/` strip | RED `:58[workspace-variable]` |
| F19 | `_UNREAD_IN_WORKFLOW` not searched | RED `:58[quoted]`, `[local-uses]`, `[env-C]` |
| F20 | `/` in the runner's look-behind | GREEN; RED `test_deploy_gate_522_tester.py:30[make-by-path-in-bash-c]` |
| F21 | sha1 for every id | RED `test_deploy_gate_518.py:31` |
| F22 | the commit's `tree` regex at 40 hex | RED `:31` |
| F23 | a directory on the way by its type bits | RED `:54` |
| F24 | a nested tree error skipped in `verified_files` | RED `:69` |
| F25 | the reader's id size fixed at 20 bytes | RED `:31` |
| F26 | `Date.<=` removed from the standings sink's list | RED `make client-decls` (4 of 4); RED `test_client_decl_gate_535_tester.py:41` |

**Mutation kill-rate (advisory):** no mutation runner is wired for this stack. Hand faults: 26, 22 killed by the
range's own tests or gate, 4 green (F7, F9, F14, F20); 26 of 26 killed after this round's tests.

### Test integrity
`git diff --name-status ed18de5..243d115 -- tests conformance`: three files added, none modified or deleted. No
assertion weakened, no test skipped; no security-invariant test touched. The range's tests cite their issue and ADR
in the module docstring (`#517:`, `#522:`, `#518:`) rather than a `# covers` comment, as the deploy-gate tests have
since #410; this round's tests carry `# covers`.

### Observations (no finding)
- `scripts/deploy_gate.py:353` (`_unhashed`, #493) has its own `{40,64}` tree regex that no SHA-256 test reaches.
  Pre-existing, not on #518's list, and it fails closed (a SHA-256 repository would refuse, not pass).
- The stale-entry rule (`tests/unit/test_client_decl_gate.py:1113`) means a toolchain that binds `<=` to the standard
  library again makes `Date.<=` an unseen entry and client-decls red; #536 (print the toolchain it read) is the
  existing issue for tracing that.
- The Security-Reviewer's open items on this range are filed: #541 (four more `env`/`PATH` spellings), #534 (a stale
  `origin/HEAD`), #533 (the guard lets the change move the default branch's refs).

### Delta BLOCKING
None.

### Delta MINOR
None. The four faults that stayed green are closed by this round's tests (`6e6f5be`).

### Delta suite result
- `make check-fast` in this tree with the three tests: PASS in 221.8 s -- lint, typecheck, records (session-check,
  check-records, its self-test, install-check, harvest-context-check, shell-dialect, wave-check-all, conformance),
  swift-test, client-decls (4 configurations), test (pytest 4919 passed, 37 skipped; coverage 93.16%). The commit's
  own commit-msg hook ran it again: PASS in 202.2 s.
- `ruff check` on the three new files: all checks passed.

### Tests added this round
- `tests/unit/test_deploy_gate_517_tester.py:33`, `:45` -- D-233's "a base with no pin, or a pin that does not read,
  exempts nothing" (F7).
- `tests/unit/test_deploy_gate_522_tester.py:30` -- D-232 clause 2's `pushd`, `env --chdir`, and a runner by path or
  `./` inside a `-c` string (F9, F14, F20).
- `tests/unit/test_client_decl_gate_535_tester.py:41`, `:48`, `:54` -- #535's allowance, its narrowness, and its sink
  (F26), in the suite CI runs.

## Delta round 2026-11-01 (6e6f5be..eaee56b)

**Range:** `6e6f5beb81fc12d29d51540fc132be230d8d880b..eaee56b`, the head of `integration/fixes-1101` (draft PR #547),
54 commits, 46 files: #526, #527, #545, #533, #529, #543, #546, #534, #541, #548, #549, #544, #528, #536, #530, #531
and #525; D-234 to D-240 (`docs/decisions.md:6413`-`:6650`), D-238 and D-240 the owner's rulings. Acceptance
criteria read from `gh issue view` of each issue. Code: `scripts/deploy_gate.py`, `scripts/brief_fields.py`,
`scripts/review_need.py`, `scripts/wave_check.py`, `scripts/client_decl_gate.py`, `scripts/deploy_hosted_engine.sh`,
`scripts/ui_test.sh`, `src/app/workflows/registry.py`, the owner's `.claude/hooks/bash_guard.py` (D-236, re-pinned in
`.claude/settings.json`), `ios/Config/Engine.xcconfig`, `ios/ModelRanking/{LaunchRouting,ContentView}.swift`,
`ios/ModelRanking/Engine/ModelFamilies.swift`, `ios/UITests/IntelligenceGuideTests.swift`.
**Risk tier:** HIGH. The deploy gate (#526, #545, #534, #541, #549, #543, #531), the Bash guard (#533, #529), a
privacy setting of the Release build (#530) and the served names (#544, golden rule 3).
**Seat:** my own worktree on `review/release-delta-1101`, cut from `eaee56b`, its own `.venv` (`make install`) and the
fresh 2026-10-30 `advisor.db` (sha256 `a0362a7a5b73`). Two more detached worktrees at `eaee56b`, with this seat's
venv and their own copies of the artifact, ran the red runs and the faults. A red run wrote the pre-fix file with
`git show <fix>^:<path> >`, ran the tests and wrote `eaee56b`'s bytes back; every fault was an exact string
replacement, checked unique, md5 taken before, reverted by the reverse replacement and md5 compared after (all 114
matched; `git status` clean after each batch). The owner's guard was faulted only in a copy under a `mktemp`
directory, through a copy of `test_bash_guard_bounds.py` that reads the guard's path from the environment; planted
repositories lived under `tmp_path` or `mktemp`. No launchd service, owner data directory, hosted engine, Fly or
GitHub write was touched; nothing was pushed or deployed.
**Fresh eyes:** I wrote none of the range. My only code is the seven test files of this round.
**Cross-model routing:** author family Claude / reviewer family Claude; no second family was available in this seat.
Fresh context: the diff, the seventeen issues, D-234 to D-240 and the tests, not the implementers' sessions.

### Acceptance-criterion coverage

- **#526 / D-234: the gate refuses (`--check` fails, a deploy is refused) while a `GIT_*` is set, one test per
  variable that matters** -> `tests/unit/test_deploy_gate_526.py:53` (`--check`) and `:61` (`"fly deploy"` and
  `--judge`), each over `GIT_WORK_TREE`, `GIT_DIR`, `GIT_INDEX_FILE`, `GIT_OBJECT_DIRECTORY`,
  `GIT_ALTERNATE_OBJECT_DIRECTORIES`, `GIT_CONFIG_COUNT`, `GIT_CONFIG_PARAMETERS`, `GIT_NO_REPLACE_OBJECTS`; `:70`
  names every variable and the `unset`; `:78` a non-deploy is not refused; `:86` and `:102` the three named
  exceptions, held to the ADR's text; `:116` (the security review's M1) a variable pointing at another repository
  cannot hide the deploy. RED at `6e6f5be`'s gate (24 of 26), at `099d3ee^` (5) and at `55190fc^` (3); GREEN at
  `eaee56b`.
- **#527 / D-235: a Debug-only `-UITestIntelligence unavailable`, and a UI test that opens the guide and taps Open
  Settings** -> `ios/UITests/IntelligenceGuideTests.swift:24` ran in this round's `make ui-test` and passed (11.5 s,
  `build/ui-test/xcodebuild.log:842`); `tests/unit/test_intelligence_guide_527.py:67` (the read only under `#if
  DEBUG`), `:80` (the control), `:91` (both of the screen's reads go through it), `:99`, `:111`. RED at `d4acf7a^`
  (2 of 5; the other 3 read the new UI test file, kept in place). `make client-decls` PASS in four configurations at
  `eaee56b`, so no Release build reads the argument.
- **#545: the protected base read by full ref names, in one list for `brief_fields` and `review_need`, with a red
  test planting a tag and a `refs/origin/*` ref** -> `tests/unit/test_deploy_gate_545.py:38` (both plants), `:46`,
  `:55` (`review_need`), `:64` (one list, every name full), `:73` (the security review's M2: a tag spelled as a
  missing full ref). RED at `f9f6489^` (5 of 6) and `:73` at `cbf50e1^`; GREEN at `eaee56b`.
- **#533 / D-236 clause 1: the guard refuses writing `refs/remotes/origin/*`, `refs/heads/main` or the default branch
  by any route but a plain fetch or pull of origin** -> `tests/unit/test_bash_guard_bounds.py:1246` (52 commands:
  the issue's two routes, `-c remote.*.fetch`, `git config remote.*`, `branch -d/-D/-m` of them, `worktree add -b
  main`, `update-ref`, refmaps, mirrors, renamed sections), `:1270` (what a session needs stays allowed), and
  `conformance/test-bash-guard.py:139`. All 51 new refused cases RED on `6e6f5be`'s guard; GREEN at `eaee56b`. In
  another case (`refs/remotes/ORIGIN/x`) no test held it: F-G5 stayed green; closed by
  `tests/unit/test_bash_guard_533_tester.py:28`.
- **#529 / D-236 clause 2: the `v*` tag rule skips each option's value; a refspec that can land under
  `refs/replace/` is refused** -> `tests/unit/test_bash_guard_bounds.py:1282` (17 spellings, all RED on `6e6f5be`'s
  guard), `:1294` (listing stays allowed), `:1299` (`refs/*:refs/*`, `*:*`, RED pre-fix 4 of 4).
- **#543: `policy_root` deleted, and a test that no caller reads the merge-base alone** ->
  `tests/unit/test_deploy_gate_543.py:81` (gone), `:71` (no script reads a single protected base for policy), `:59`
  (the rule fires on the old shape, stays quiet on the union). RED at `12fee63^` (2 of 3).
- **#546: `wave_check` reads the default branch through `brief_fields.exact_ref` over `DEFAULT_BRANCHES`, with a
  test that plants the tag** -> `tests/unit/test_wave_check_546.py:38` (decision order), `:47` (`_merged`), `:58`
  (the wave base), `:66` (one list, read exactly), `:32` (control). RED at `cb63f40^` (9 of 14).
- **#534: the tip read is every default-branch ref's, so a stale `origin/HEAD` cannot stand for the branch** ->
  `tests/unit/test_deploy_gate_534.py:39` (plain and symbolic), `:46` (never fewer bases), `:61`. RED at
  `76ff793^` (3 of 4).
- **#541 / D-237: `env --c=`, `env --chd`, `env -S`, a PATH assignment, `$GITHUB_PATH`; one test per spelling** ->
  `tests/unit/test_deploy_gate_541.py:45` (the issue's four plus `sudo -D`, `--chdir=`, a checkout's `path:`, `python
  -c os.chdir`, `export PATH`, an option cluster, quoted pieces, an expansion inside the name), `:58` (a module by
  `-m` or `import`), `:71` (stays quiet on another name or a longer one). RED at `98bd585^` (15 of 17). A file whose
  name has capitals, started under another prefix, no test held: F-N7 stayed green; closed by
  `tests/unit/test_deploy_gate_541_tester.py:27`.
- **#548: `_wave_base` reads `closure/m<N>` by full ref, with a red test planting the tag** ->
  `tests/unit/test_wave_check_548.py:30` (tag, `origin/` tag, top-level refs), `:21` (control). RED at `651bfd0^`
  (4 of 5).
- **#549 / D-239: refuse while a dispatched deploy workflow starts a file without writing its name (a pattern, a name
  built at run time, a tracked symlink); the refusal names the workflow, line, shape and what to write; fail closed**
  -> `tests/unit/test_deploy_gate_549.py:92` (12 pattern spellings), `:100` (24 run-time spellings), `:111` (a symlink
  to a file and to a directory), `:124` (the refusal's words), `:134` (`--check`), `:155` (stays quiet), `:171` and
  `:187` (the real nightly workflow and tree), `:192` (fail closed). RED at `1faffb3^` (42 of 47). Twelve parts no
  test held (F-U5b to F-U28, below), closed by `tests/unit/test_deploy_gate_549_tester.py:49` (17 spellings), `:58`,
  `:65`, `:76`. One spelling D-239 covers is still let through at `eaee56b`: M2 below.
- **#544: every served model has a product name; the floor test skips the window for a category with none (restated
  by D-238)** -> `tests/unit/test_display_names.py:125` (the artifact's served names, GREEN on the fresh artifact),
  `:204` (nine media ids), `:210` (four text ids), `:214` (`FLUX.1 [dev] (FP8)`), `:220` (a spelled name kept);
  `tests/unit/test_categories.py:355` (CAT-10 per scale on the served artifact) and `:399` (D-238 clause 5's fixture);
  `tests/unit/test_media_surfaces.py:106`. RED on `6e37695^`'s registry (17 of 68); the old tests at `6e6f5be` fail
  on the fresh artifact as the issue reports (3: CAT-10's TypeError, the refinements check, the shared name), the
  symptom red. All 33 ids the issue lists are now served by a name (checked by `reconcile` over the fresh artifact).
- **D-240 clause 2: the refinements exemption as narrow as written** -> `tests/unit/test_refinements.py:75` on the
  real artifact; its source test had no fixture (F-E1 to F-E3 green), closed by
  `tests/unit/test_refinements_240_tester.py:33`.
- **#528: linear time proven without a wall-clock budget, and `xdist_group("serial")` if it must time** ->
  `tests/unit/test_arena_respelling.py:90` (a reading that waits 0.3 s off the CPU costs what it took; RED at its
  reproduce commit `55231b1`) and `:111` (CPU time, 8x ratio). The serial mark does nothing under this project's
  pytest: M1 below.
- **#536: client-decls prints the swiftc and SDK versions on its PASS and FAIL lines** -> live in this round's `make
  check`: `client-decls PASS: ... [toolchain: Apple Swift version 6.4.2 (...); iphonesimulator 27.2 (24B8118);
  iphoneos 27.2 (24B8118)]`; `tests/unit/test_client_decl_gate_536.py:58`, `:66`, `:74`, `:84`. RED at `74fb1d9^`
  (5 of 5). The type-check and no-tree FAIL lines no test reached (F-C4, F-C5); closed by
  `tests/unit/test_client_decl_gate_536_tester.py:21`, `:32`.
- **#530: Release blanks `INFOPLIST_OTHER_PREPROCESSOR_FLAGS` and `INFOPLIST_PREFIX_HEADER` after the include; the
  settings named with their reason, a test failing for each** -> `tests/unit/test_testflight_ready.py:196` (one per
  setting), `tests/unit/test_release_plist_preprocessor.py:41` (every Info.plist setting the active Xcode declares is
  classified) and `:66` (Xcode resolves a hostile local file to a Release build with none of it). RED at `26ee75a^`
  (3 of 17).
- **#531: a record nested past the recursion limit refuses in one line naming the record** ->
  `tests/unit/test_deploy_hosted.py:374` (`[torn]`, `[nested-past-the-recursion-limit]`: exit 1, no traceback, the
  sentence with the path). RED at `17c1d90^` (the nested case).
- **#525: the harness boots the device before the uninstall, tolerating already booted, and fails when the uninstall
  fails** -> `tests/unit/test_ui_test_script.py:147` (both passes, the offline pass alone), `:160`. RED at `6a0de03^`
  (3 of 5). Through the real harness: `xcrun simctl shutdown all`, then `make ui-test`: `Booting device...`
  (`build/ui-test/xcodebuild.log:2337`) before the removal, and the offline pass 2 of 2. "Tolerating already booted"
  had no test (F-S3); closed by `tests/unit/test_ui_test_script_525_tester.py:26`.

### Red to green
Each issue's tests run against the code before its fix (`git show <fix>^:<path>`), in the fault worktree: #526 24
of 26 red at `6e6f5be` (5 at `099d3ee^`, 3 at `55190fc^`); #545 5 of 6 at `f9f6489^`, M2's test at `cbf50e1^`; #534
3 of 4; #543 2 of 3; #541 15 of 17; #549 42 of 47; #546 9 of 14; #548 4 of 5; #536 5 of 5; #531 1 of 2 (the torn
record was refused before); #525 3 of 5; #530 3 of 17; #527 2 of 5; #544 17 of 68 on the registry; #533 51 of 52 and
#529 21 of 21 on the pre-fix guard copy; #528's test red at `55231b1`. Every pass in a red run is a control or a
regression test, as its docstring says. All GREEN at `eaee56b`.

### Fault injection
114 faults: 58 in the deploy gate and its readers (the deploy-gate, `brief_fields`, `review_need` and `wave_check`
tests, 571, `-n 8 -x`), 23 in the guard copy (859 guard tests), 33 in the registry, the tooling and the app (their
own tests; L4 also through `make ui-test`). Killed by the range's own tests or gates: 85. Stayed green: 29, of which
21 are closed by this round's tests (each RED under its fault, GREEN at the head) and 8 are equivalent or harmless.

| # | fault | result |
|---|---|---|
| D1-D8 | #526: harmless names refused; `GIT_*` not removed, or the harmless kept; the refusal dropped from `judge`, `check`, `--judge`, the command form; a non-deploy refused | all RED, `test_deploy_gate_526.py` |
| N1, N2, N4-N6, N8 | #541: `_named_by_name` off; no stem; no expansion strip; no look-behind; no look-ahead; `_` not a name character | all RED, `test_deploy_gate_541.py` |
| N3 | #541: the quote-only reading dropped | GREEN; equivalent: the reading with quotes and expansions both out finds every name the quote-only one finds that names the file run |
| N7 | #541: the text not lower-cased | GREEN; RED `test_deploy_gate_541_tester.py:27` |
| U1-U5, U6b, U8, U9, U12, U13, U15-U19, U22, U24, U25 | #549: off; not a verdict; fail open; no brace; no bracket; no `xargs`; no `eval`; no `-c`; no `<` target; here-document bodies read; case patterns read; reserved words read; symlinks unread; block scalars unread; `<(` unread; no `source`; `-c` for every starter; the program word unread | all RED, `test_deploy_gate_549.py` |
| U5b, U6, U7, U10, U11, U14, U23, U26, U27 | #549: no `{1..3}`; no `parallel`; `find` by `-exec` only; option values read as the file; `-m` unread; a quoted `<<` opens a here-document; `sh`/`bash` only; `>` block unjoined; `\` unjoined | GREEN; RED `test_deploy_gate_549_tester.py:49` |
| U20, U21 | #549: every redirection target read as standard input | GREEN; RED `test_deploy_gate_549_tester.py:58` |
| U28 | #549: one copy of each workflow read | GREEN; RED `test_deploy_gate_549_tester.py:65` |
| B1-B3, B7 | #545/#534: `rev-parse` for `show-ref --verify`; the first ref only; short names; `review_need`'s own list | all RED |
| B4, B5, B6 | #545: `merge-base`/`rev-parse` given the full name, not `exact_ref`'s commit | GREEN; equivalent: `exact_ref` has proven the ref exists, and git's first lookup rule reads an existing full name as itself |
| W1-W5 | #546/#548: remote filter off; `_merged`, `_wave_base`, the closure and `branch_adr_problems` by short name | all RED |
| G1-G3, G6-G23 | #533/#529 in the guard copy | 21 RED, `test_bash_guard_bounds.py:1246`, `:1282`, `:1299` |
| G4 | `_lands` maps a bare name to itself, not `refs/heads/` | GREEN; equivalent: `_default_ref` already refuses a bare protected name on every path that calls `_lands` |
| G5 | `_lands` without `casefold()` | GREEN; RED `test_bash_guard_533_tester.py:28` (5 of 5, the controls GREEN) |
| R1, R2, R4-R8, R10, R11 | #544: no capitalising; no mixed-case words; spelled names capitalised; the written name not read; brackets spaced twice; `gpt4` dropped; text ids capitalised; `muse` off the family words; capitals not from the registry | all RED |
| R3 | #544: `_media_words` keeps a name that reads as another model | GREEN; equivalent through the entry: no spelling reaches `registry.py:950` (72,613 synthetic spellings and every `raw_name` of the artifact) |
| R9 | #544: a word spelled two ways takes the first in sort order | GREEN; RED `test_display_names_544_tester.py:17` |
| E1-E3 | D-240: `required`, the row count, or both not read | GREEN; RED `test_refinements_240_tester.py:33` |
| E4 | D-240: the disclosure not asked | GREEN; equivalent while the product discloses: an assertion removed, which only a product fault turns red; a standalone artifact test of it would spend a CI skip (`docs/skip-budget.txt`, 98), so none is added |
| S1, S2 | #525: no `bootstatus`; `|| true` back | RED `test_ui_test_script.py:147`, `:160` |
| S3 | #525: `simctl boot` for `bootstatus -b` | GREEN; RED `test_ui_test_script_525_tester.py:26` |
| H1 | #531: `RecursionError` not caught | RED `test_deploy_hosted.py:374` |
| C1-C3, C6, C7 | #536: PASS, refused-binding and self-test lines without the toolchain; one SDK; no build | all RED |
| C4, C5 | #536: the type-check and no-tree FAIL lines without the toolchain | GREEN; RED `test_client_decl_gate_536_tester.py:21`, `:32` |
| X1-X3 | #530: either line removed; one narrowed to `[sdk=iphoneos*]` | all RED |
| L1, L2 | #527: the read outside `#if DEBUG`; the screen's first read not launch-aware | RED `test_intelligence_guide_527.py:67`, `:91` |
| L3 | #527: any value of `-UITestIntelligence` | GREEN; harmless: a Debug build only, and only a UI test passes the argument |
| L4 | #527: the UI test's `openSettings.tap()` removed | green on the unit tests; RED `make ui-test` (`IntelligenceGuideTests.swift:41`, Settings never in front) |

**Mutation kill-rate (advisory):** no mutation runner is wired for this stack. Hand faults: 114, 85 killed by the
range's own tests or gates, 29 green; 106 of 114 killed after this round's tests, the other 8 equivalent or harmless.

### Test integrity
`git diff --name-status 6e6f5be..eaee56b -- tests conformance`: eleven files added, eleven modified, none deleted.
Every modification adds cases or follows an owner ruling: `conformance/test-bash-guard.py` and
`test_bash_guard_bounds.py` move `git branch -D main`, `-m main old` and `-D "$b"` from allowed to refused (D-236);
`test_categories.py:355` restates CAT-10 per scale (D-238, the owner's ruling; Elo and percentage keep `<`) and
gains its fixture (`:399`); `test_refinements.py:75` gains D-240's exemption; `test_media_surfaces.py:120` and
`test_categories.py:589` take the new names (#544); `test_ios_client_contract.py:2249` the launch-aware read (D-235);
`test_arena_respelling.py` moves from wall clock to CPU time (#528); `test_testflight_ready.py:196` widens one test to
four settings (#530). `1faffb3` edits #549's red test in the fix commit: two cases added, none removed. No test
skipped, no assertion weakened beyond the two rulings; no security-invariant test deleted.

### Observations (no finding)
- The main checkout (`main`, `74f8c07`) serves the fresh artifact and is red on #544's three artifact tests until
  #547 merges, as #544 says; its post-edit hook showed it during this round (`.claude/last-check.log` there).
- #544's names are the ids' own words capitalised: `Wan2.5 I2v Preview`, `Wan V2.2 A14b`, `Pixverse V5.6`, `P
  Video`, `Ltx 2 19b`. The rule adds no word (D-104), so the vendor's casing (`PixVerse`, `I2V`, `LTX`) waits for a
  table entry; a naming choice for the owner, not a test gap.
- `brief_fields.protected_base` (the singular) has no caller left, the class of #543's `policy_root`;
  `test_deploy_gate_543.py:71` already refuses a script that calls it.
- `wave_check._default_tips(root, remote=True)` reads `refs/remotes/origin/HEAD` before `origin/main` for a backlog
  wave's decision order (#546): a stale `origin/HEAD` widens the range read (refuses more), records only.
- `test_deploy_gate_526.py:86` is named "the two named exceptions" over three; cosmetic.

### Delta BLOCKING
None.

### Delta MINOR
- **M1** `Makefile:117` (`pytest -n auto`, no `--dist loadgroup`), `tests/unit/test_arena_respelling.py:108` -- #528's
  `@pytest.mark.xdist_group("serial")` does nothing: pytest-xdist 3.8 reads the mark only under `--dist loadgroup`,
  which neither the Makefile nor `pyproject.toml` passes; measured, the two cases ran on `gw2` and `gw1` beside the
  rest at `-n 4`, and on one worker with `--dist loadgroup`. AGENTS.md section 3.3 states the mark as the way to run
  a test alone, and this is the one test that carries it. The CPU-time reading (`:90`) is the part of #528 that
  holds. Remedy: `--dist loadgroup` in `check-fast`'s and `test`'s pytest calls (or `addopts`), with a test that a
  marked pair runs on one worker. To be filed.
- **M2** `scripts/deploy_gate.py:703` (`_run_tokens`) and `:846` (`_starter_shapes`) -- D-239 is still let through by
  a redirection with a file-descriptor number: `shlex` splits `2>&1`, `2>err.log`, `3<x` into a word `2` and an
  operator, and the word is read as the starter's file, so the `<` target or the real operand is never read.
  Through the real gate on a dispatched `release.yml`: `bash < "$SCRIPT"` exit 2, but `bash < "$SCRIPT" 2>&1`,
  `bash 2>err.log scripts/*.sh` and `sh 2>/dev/null "$SCRIPT"` exit 0. The Escalate-NOW class (a gate bypass with no
  test), handed to the Security-Reviewer; exploiting it needs a change to a deploy workflow, which no agent may make
  (`.github/workflows/**`), and the real nightly workflow has no such step (`test_deploy_gate_549.py:171`). Remedy:
  read a word of digits directly before a redirection operator as that operator's descriptor, with one test per
  spelling above. To be filed. Not committed as a test: it is red at `eaee56b`, and an `xfail` would spend the skip
  budget (`tests/unit/test_skip_budget_local.py:84`).

### Delta suite result
- `make check` at `eaee56b` in this seat: PASS -- lint, typecheck, test (pytest 5201 passed, 37 skipped; coverage
  93.15%, `registry.py` 99%, its one uncovered new line `:950` the R3 path no spelling reaches), coverage-floor,
  check-records and its self-test, shell-dialect, wave-check-all, conformance (33), swift-test (734, SlowTierTests 7
  of 7), client-decls (4 configurations, with #536's toolchain line).
- `pytest -m artifact` on the fresh artifact (sha256 `a0362a7a5b73`): 50 passed.
- `make ui-test` after `xcrun simctl shutdown all`: engine up 24 executed, 0 failures (IntelligenceGuideTests
  included); engine down 2 of 2; exit 0.
- This round's seven test files: ruff clean, 32 passed; committed at `918c227`, whose commit-msg hook ran `make check-fast`: PASS in 230.8 s (pytest 5233 passed,
  37 skipped; client-decls 4 configurations). A first attempt carried an artifact-marked test, which spent a CI
  skip (99 of 98) and was refused; it was dropped (E4 above).

### Tests added this round
- `tests/unit/test_bash_guard_533_tester.py:28`, `:39` -- D-236 clause 1 in any case (F-G5), and its control.
- `tests/unit/test_deploy_gate_541_tester.py:27` -- D-237 for a file whose name has capitals (F-N7).
- `tests/unit/test_deploy_gate_549_tester.py:49`, `:58`, `:65`, `:76` -- D-239's shapes F-U5b to F-U28 reached.
- `tests/unit/test_refinements_240_tester.py:33` -- D-240 clause 2's source conditions on a fixture (F-E1 to F-E3).
- `tests/unit/test_client_decl_gate_536_tester.py:21`, `:32` -- #536's two unreached FAIL lines (F-C4, F-C5).
- `tests/unit/test_ui_test_script_525_tester.py:26` -- #525's "tolerating already booted" (F-S3).
- `tests/unit/test_display_names_544_tester.py:17` -- #544's "one way only" (F-R9).

## Upgrade delta round 2026-11-01b (918c227..7fad073)

**Range:** `918c227fdb6d3910bd750d74b43c0f571d4d16c0..7fad073d4cfb343141d300cf16d4094eb97fe2a5`, the head of
`upgrade/devflow-7.3.1` (draft PR #559), 116 files, 85 of them code to `make deploy-check`: `e147b71` (D-241,
`docs/decisions.md:6649`), `ae37759` (the owner's half: `.claude/`, `.githooks/`, `.codex/`, v7.3.1's guard with the
project's rules ported, its pin `c085b476` in `.claude/settings.json` and `.codex/hooks.json`, both matching the
file), `bc5d9b8` (DevFlow's `v7.2..v7.3.1` diff applied three-way, nineteen conflicts resolved), `7fad073` (main merged
in, `GIT_REFLOG_ACTION` scrubbed in `conformance/lib_record.py:48`). The upgrade adds no product feature; the
criteria are D-241 clause 2 (no project rule lost) and v7.3's new deploy-gate behaviour working here.
**Risk tier:** HIGH. The deploy gate, `brief_fields`, `review_need`, `wave_check` and the owner's guard.
**Seat:** my own worktree on `review/upgrade-731-tester`, cut from `7fad073`, its own `.venv` (`make install`) and the
fresh 2026-10-30 `advisor.db` (sha256 `a0362a7a5b73`). Three detached worktrees under one `mktemp` directory: one at
`918c227` (the base suite, for the skip comparison), two at `7fad073` for the faults. The owner's guard was faulted
only in a copy under that `mktemp` directory, with `scripts/` beside it so the copy's own-project gate resolves, and the
guard tests of the fault worktree (`test_bash_guard_bounds.py`, `test_bash_guard_env_split.py`,
`test_deploy_gate_dispatch.py`, `conformance/test-bash-guard.py`) edited there to read that copy; nothing under any
`.claude/`, `.githooks/` or `.codex/` was written. Every fault was an exact string replacement, checked unique, md5
taken before, reverted by replacing the injected text at its recorded offset, md5 compared after: all 51 matched, and
`git status` was clean after each batch. (A first guard run reverted by the first occurrence of the injected text, hit
another `return None` and was caught by the md5 check at GD2; the copy was rewritten from `git show HEAD:` -- it is a
throwaway copy -- and the driver changed to revert by offset before any further fault ran. One run of the gate batch
was stopped mid-fault; that fault was reverted in place by its exact reverse string and its md5 matched.) No launchd
service, owner data directory, hosted engine or Fly was touched; GitHub was only read (`gh run list`, `gh run view`,
`gh issue view`, `make doctor`); nothing was pushed or deployed.
**Fresh eyes:** I wrote none of the range. My only code is this round's commit `1a5fec0`.
**Cross-model routing:** author family Claude / reviewer family Claude; no second family was available in this seat.
Fresh context: the diff, the three commit messages, D-241, UPGRADING.md and the tests, not the upgrade's session.

### Project rules kept (D-241 clause 2): citing tests, green at `7fad073`, red when the rule is reverted
`git diff --name-status 918c227..7fad073 -- tests` is empty: every unit test of the rules below is the same file it
was at `918c227`, and each passed at `7fad073` (pytest 5231 passed, 39 skipped, the same counts as `918c227` in this
seat; the previous round's 37 skips were its own environment's). The fault column names the rule's code reverted in
`7fad073`'s copy and what went red.
- **#526 / D-234** (a caller's `GIT_*` refuses the deploy) -> `tests/unit/test_deploy_gate_526.py:53`, `:61`, `:116`.
  F-P1 (`CALLER_GIT = ()`, `scripts/deploy_gate.py:155`): RED.
- **#534** (every default-branch ref's base) -> `tests/unit/test_deploy_gate_534.py:39`, `:46`. F-P2 (the first ref
  only, `scripts/brief_fields.py:366`-`:369`): RED.
- **#541 / D-237** (`_named_by_name`) -> `tests/unit/test_deploy_gate_541.py:45`, `:58`,
  `test_deploy_gate_541_tester.py:27`. F-P4 (no name found, `scripts/deploy_gate.py:786`): RED.
- **#543** (no single-base policy reader) -> `tests/unit/test_deploy_gate_543.py:71`, `:81`; v7.3 added none
  (`policy_root` absent, `brief_fields.protected_base` still uncalled by the gate).
- **#545** (full ref names, `exact_ref`) -> `tests/unit/test_deploy_gate_545.py:38`, `:73`. F-P3 (`rev-parse` for
  `show-ref --verify`, `scripts/brief_fields.py:335`): RED.
- **#546, #548** (`wave_check` by full ref) -> `tests/unit/test_wave_check_546.py:38`, `:47`, `:58`;
  `test_wave_check_548.py:30`. F-P17 (`_default_tips` by short name, `scripts/wave_check.py:447`), F-P18 (the closure
  refs short, `:464`): both RED.
- **#549 / D-239** (`unnamed_starts`) -> `tests/unit/test_deploy_gate_549.py:92`-`:192`, `_549_tester.py:49`-`:76`.
  F-P5 (`return []` after the fail-closed read, `scripts/deploy_gate.py:1082`-`:1085`): RED.
- **#283** (base-pinned policy) -> `tests/unit/test_deploy_gate_base_policy.py:87`, `:97`, `:103`;
  `test_review_need_base_policy.py`. F-P8 (`Deploy commands`/`Deploy targets` read from the tree alone,
  `scripts/deploy_gate.py:1303`): RED. **On v7.3's two new brief lines** (`bc5d9b8`: a team-only `Deploy targets:`
  entry counts only when every protected base holds it, `:1310`; `Security-invariant tests:` only when every base and
  the tree carry it, `:255`): no test held either. F-P9 and F-P10a stayed green on every test of the range (the v7.3
  fixtures' only base is HEAD's own branch); closed by `tests/unit/test_deploy_gate_731_tester.py:101`, `:147`,
  `:157`, with their controls `:114` and `:168`. F-P10b (the line taken from whichever brief has it) was killed by
  `conformance/test-deploy-classes.py`'s first fixture.
- **The pin at every protected base (#410 / D-233)** -> `tests/unit/test_deploy_gate_517.py:67`,
  `test_deploy_gate_517_tester.py:32`, `:45`, `test_deploy_gate_pin.py`, `conformance/test-deploy-shipped.py`.
  F-P7a (`any` pin's bytes), F-P7b (`any(found)` in `devflow_pins`): RED. **On v7.3's reviewer-profile path**
  (`scripts/deploy_gate.py:609`-`:613`, the bytes less the `model:` line compared with every pin): F-P7c (the first pin
  only) stayed green; closed by `tests/unit/test_deploy_gate_731_tester.py:196` (with its control in the same test).
- **#390** (a `gh` command is read by what it starts; a rerun is a deploy) -> `tests/unit/test_deploy_gate_dispatch.py`,
  `conformance/test-bash-guard.py:637`-`:646` (kept by D-241 clause 2, v7.3 A4 beside it). F-P12 (`gh run rerun` read
  as starting nothing, `scripts/deploy_gate.py:1574`): RED.
- **D-236 (#533, #529) and the guard's other project rules** (D-185 fly and the deploy script, #410 tags and replace
  refs) in v7.3.1's guard -> `tests/unit/test_bash_guard_bounds.py:1246`, `:1270`, `:1282`, `:1294`, `:1299`;
  `test_bash_guard_533_tester.py:28`; `conformance/test-bash-guard.py:141`. Eleven faults in the copy, all RED:
  GD1 `GATE_UNDER` empty, GD2 the fetch/pull refspec rule off, GD3 `branch -d/-D/-m` unread, GD4 `TAG_SHORT_VALUED`
  empty, GD5 the `refs/replace/` pattern rule off, GD6 the `v*` tag rule off, GD7 every `fly` subcommand allowed, GD8
  `deploy_hosted_engine.sh` allowed without `--dry-run`, GD9 `worktree add -b` unread, GD10 `remote set-url origin`
  unread, GD11 `_lands` without `casefold()`.
- **D-207 clause 3** -> the deploy gate's milestone verdict only when no brief read says light
  (`scripts/deploy_gate.py:1279`): F-P11 green on the gate's unit tests, RED on `conformance/test-milestone-security.py:224`
  (part of `make check`'s conformance leg). `make closes` stays out of `check:` (`Makefile:56`); `deps` audits every
  lock (`Makefile:425`); the schema and its generator stay.
- **A policy edit is never record-only** (`scripts/review_need.py:274`, `bc5d9b8`) and **the two new policy fields**
  (`scripts/brief_fields.py:43`-`:45`): F-P13 was killed by the range's own tests; F-P15 (the two fields dropped
  from `POLICY_FIELDS`) stayed green -- a range that edits only `Deploy targets:` or `Security-invariant tests:` went
  to `none`. Closed by `tests/unit/test_review_need_731_tester.py:27` (four edits), control `:38`.
- **`.codex/` as gate code and as safety surface** (`scripts/review_need.py:96`, `scripts/deploy_gate.py:564`): F-P14,
  F-P16 RED (`conformance/test-review-need-mode.py:97`, `conformance/test-deploy-shipped.py:112`).

### v7.3's new deploy-gate behaviour, through the real entry point
Each case runs `scripts/deploy_gate.py` as a program (`--check [--target]` or the by-hand command form) in a
throwaway repository with its own `gh` on PATH.
- **Target classes** -> `conformance/test-deploy-classes.py:137` (each class owes its verdicts, `--target`, an unknown
  class guarded as production, a team-only build's `unreleased` line), `:265` (the per-change security review-need
  asks), `:340`-`:390` (the bundle review, the range start). F-V5, F-V11, F-V12, F-V13: RED.
- **Word order** -> `:229`, `:280` (production in any order; a team-only declaration decides only when it refines),
  `:257`. F-V1 (`any_order=False`), F-V6 (`<` to `<=`), F-V7 (the tie to the laxer class), F-V16: RED.
- **`--opt=value`** -> `:293`, `:316`. F-V2 (`_split` off), F-V15: RED.
- **The variable-staging rule** (an unread word may be production's option) -> `:304`, `:328`. F-V3a (`_unread`
  false), F-V3b (refining kept past an unread word): RED.
- **The `model:` exemption** -> `conformance/test-deploy-shipped.py:171`, `:255`. F-V4a (no exemption), F-V4b (every
  `model:` line stripped, the body's too): RED. On the real tree it holds: of the 85 changed code files,
  `.claude/agents/Tester.md` (`7fad073` adds only `model: sonnet`) is the one `shipped_unchanged` exempts.
- **Change classes and CI green** -> `conformance/test-deploy-classes.py:137`, `:406`. F-V9, F-V10, F-V17: RED.
  F-V8 (a failed run counted beside a passing one) stayed green -- every fixture's `gh` answers one run; closed by
  `tests/unit/test_deploy_gate_731_tester.py:181`.
- On this project's real tree (no `Deploy targets:` line, D-241 clause 7) the gate refuses `fly deploy
  --app=model-ranking`, `fly --remote-only deploy`, `fly -a model-ranking deploy`, `gh workflow run --ref=main
  nightly-hosted.yml` and `gh run rerun 123` (exit 2), and lets `fly status` through (exit 0).

### Fault injection
51 faults: 20 on the project rules in the gate and its readers, 11 in the guard copy, 20 on v7.3's new gate code.
Killed by the range's own tests or gates: 44. Stayed green: 7 -- 5 closed by this round's tests (each RED under its
fault, GREEN at `1a5fec0`), 2 equivalent or harmless.

| # | fault | result |
|---|---|---|
| P1-P5, P7a, P7b, P8, P12-P14, P16-P18 | the project rules above, reverted | all RED, the range's tests |
| P10b, P11 | the invariant line from whichever brief has it; the milestone verdict in light mode | RED, `test-deploy-classes.py`, `test-milestone-security.py:224` |
| P7c | the `model:` exemption against the first pin only | GREEN; RED `test_deploy_gate_731_tester.py:196` |
| P9 | a team-only `Deploy targets:` entry read from the tree alone | GREEN; RED `test_deploy_gate_731_tester.py:101` |
| P10a | `Security-invariant tests:` read in the tree alone | GREEN; RED `test_deploy_gate_731_tester.py:147`, `:157` |
| P15 | `Deploy targets` and `Security-invariant tests` dropped from `POLICY_FIELDS` | GREEN; RED `test_review_need_731_tester.py:27` (4 of 4) |
| V1-V7, V9-V13, V15-V17 | v7.3's classes, order, `--opt=value`, staging, `model:`, change classes | all RED, `test-deploy-classes.py`, `test-deploy-shipped.py` |
| V8 | `ci_green` counts a `failure` run | GREEN; RED `test_deploy_gate_731_tester.py:181` |
| V14 | a misspelled class (`stagin`) accepted as a class | GREEN; equivalent: only `internal` and `staging` lower what a deploy owes, so any other name owes production's verdicts either way, as the refusal shows |
| V18 | `.install-lock` read as a record | GREEN; harmless: it holds the install's file counts for `make install-check`, ships nothing and starts no deploy |
| GD1-GD11 | the guard's project rules, in the copy | all RED, the guard tests |

**Mutation kill-rate (advisory):** no mutation runner is wired for this stack. Hand faults: 51, 44 killed by the
range's own tests or gates; 49 of 51 killed after this round's tests, the other 2 equivalent or harmless.

### Test integrity
`git diff --name-status 918c227..7fad073 -- tests conformance`: nothing under `tests/` changed; in `conformance/`,
twenty files added and fourteen modified, none deleted. The modified files' 85 removed lines are rewritten lines or
v7.3's replacements, each read: `test-bash-guard.py` widens case lists (`ls -la` gains `make prune-merged`, the
gate-stamp list gains `cd scripts && python3 ./*.py write`) and moves its runner into a pool; `test-ci-diff.py` is
v7.3's ci-diff test and keeps #331's marker case (`:62`-`:66`); `test-deploy-shipped.py`, `test-review-need-mode.py`
and `test-session-check.py` only add cases (their PASS lines' counts rise: 18, 23); `lib_record.py` keeps the
project's identity scrub (#258) and adds `GIT_REFLOG_ACTION` to `_CALLER_ONLY` (`:48`), an environment fix. No test
skipped, no assertion weakened, no security-invariant test touched.

### Observations (no finding)
- `docs/devflow-pin.txt` still pins `v7.2 49f6634` (D-233: only the owner's merge moves it). So none of v7.3.1's
  shipped bytes is exempt: all 85 code files owe this delta (stricter, as #410 intends). A pin to the `v7.3.1` commit,
  merged, would let the next delta exempt them.
- D-241's clauses run 1, 2, 3, 4, 6, 7: there is no clause 5 (`docs/decisions.md:6649`-`:6697`); cosmetic.
- `make doctor`'s `ci` line said `pass -- the latest run executed steps (CI, failure)`: it reads CI liveness (did
  steps start), not green, as its help says; the failure itself is M3.
- The post-edit hook of this session runs in the main checkout (`74f8c07`), which is red on #544's three artifact
  tests until its own update lands (as the previous round noted); this seat's tree is green.

### Upgrade delta BLOCKING
None.

### Upgrade delta MINOR
- **M3** `conformance/test-prune-merged.py:83` (v7.3) -- `git merge -q --squash` ran without `-c user.name/email`.
  The CI runner has no git identity and `scrubbed_env` drops `GIT_COMMITTER_*` (#258), so CI's install-and-governance
  job failed on `7fad073` (run 41340844390: `Committer identity unknown`); a session on the owner's Mac guesses an
  identity and passes. Reproduced here with a global config of `user.useConfigOnly = true` (RED), then GREEN after the
  squash takes `*ID` as every commit of the file does; with that config every other conformance test passed too (the
  four that refused were the deploy gate refusing the probe's own `GIT_CONFIG_GLOBAL`, D-234, as it must). Fixed at
  `1a5fec0`; it reaches PR #559 only when that commit is merged onto `upgrade/devflow-7.3.1`, and CI must then be
  green there before the merge.

### Upgrade delta suite result
- `make check` at `1a5fec0` in this seat: PASS -- session-check, check-records and its self-test, install-check,
  harvest-context-check, shell-dialect, wave-check-all, conformance (51, 0 failing), lint, typecheck, test (pytest
  5245 passed, 37 skipped; coverage 93.15%), coverage-floor (55 modules), swift-test (734, SlowTierTests 7 of 7),
  client-decls (4 configurations, the toolchain line). `1a5fec0`'s commit-msg hook ran `make check-fast`: PASS in
  302.9 s.
- `pytest -m artifact` on the fresh artifact (sha256 `a0362a7a5b73`): 50 passed.
- `make doctor`: 9 checks, 3 warn, 0 fail (no `environment.md` in this seat; `deploy`, the stale verdicts this round
  closes; `prs`, merged branches not pruned).
- `make ui-test`: not run. `git diff --name-only 918c227..7fad073 -- ios scripts/ui_test.sh src` is empty, and the
  Makefile's `ui-test` recipe is unchanged.

### Tests added this round
- `tests/unit/test_deploy_gate_731_tester.py:101`, `:114` -- #283 on `Deploy targets:` (F-P9), and its control.
- `tests/unit/test_deploy_gate_731_tester.py:147`, `:157`, `:168` -- #283 on `Security-invariant tests:` (F-P10a),
  and its control.
- `tests/unit/test_deploy_gate_731_tester.py:181` -- CI green means every run (F-V8).
- `tests/unit/test_deploy_gate_731_tester.py:196` -- D-233 on the `model:` exemption (F-P7c).
- `tests/unit/test_review_need_731_tester.py:27`, `:38` -- the two v7.3 policy fields are policy edits (F-P15).
- `conformance/test-prune-merged.py:83` -- the squash merge's identity (M3).

## Run-1102 delta round 2026-11-03 (1a5fec0..970ffea)

**Range:** `1a5fec01cfe562b10f7a6040d45b121a60426bb7..970ffea` (first-parent merges into `integration/run-1102`, draft PR
#564): #557 (`--dist loadgroup`), #554 (default branch by full ref: `scripts/deploy_hosted_engine.sh`, the Makefile's
`closes`, `conformance/test-commit-identity.py`), #555 (a closure branch counts through its record,
`scripts/wave_check.py`), #556 (`make deploy-check`'s D-239 evidence line), #562 (`.deps-accept` is a policy edit, D-244),
#563 (`ci_green` names origin's repository), #553 (D-239's run reader), #566 (`scripts/standup.sh` by full ref), #568
(fixtures turn off auto gc), #552 (the refresh record's `silent`, `scripts/silent_sources.py`; D-243), #551 (D-242),
#561 (records only: the guard patch is an owner bundle, not in this tree). 45 files, 3994 insertions.
**Reviewer:** Tester subagent, fresh eyes, none of the range's code or tests written by me. `.claude/agents/Tester.md`,
`AGENTS.md` and `.agents/rules/practices.md` read from `origin/main`.
**Independent:** yes. **Cross-model routing:** author family Claude / reviewer family Claude (no second family
available here); fresh context.
**Risk tier:** HIGH (the deploy gate, review-need, wave-check).
**Seat:** worktree `$TMPDIR/wt-563` on `review/release-delta-1102` cut from `970ffea`, its own `.venv`, a copy of the
main clone's `advisor.db`; nothing pushed, no Fly or network call, no launchd service touched. Mutation runner: none
wired; the hand fault injection below stands in.

### Acceptance-criterion coverage
- #557 -> `tests/unit/test_xdist_loadgroup_557.py:32,60,65` (cites #557): a marked pair runs on one worker -- GREEN;
  red with `--dist loadgroup` removed from `pyproject.toml` (fault P1).
- #554 -> `tests/unit/test_short_name_reads_554.py:26,40,75,81,92` (cites #554): a tag named `origin/main` or `main`
  passes neither the deploy tip check nor the identity range nor a Makefile recipe -- GREEN; red when the script reads
  `git rev-parse origin/main` (H1) or the Makefile reads `origin/HEAD` by short name (M1).
- #555 -> `tests/unit/test_wave_check_555.py:21,32,42` -- GREEN; red when the closure's record is ignored (W1) or any
  of its three records is dropped (W2, W3, W4; W5, the glob, closed by `test_release_delta_1102_tester.py` below).
- #556 -> `tests/unit/test_deploy_gate_556.py:22,32,40,50` (the count is measured: 2 then 1; the no-workflow and the
  no-copy lines) -- GREEN.
- #562 -> `tests/unit/test_deps_accept_562.py` (cites #562), `conformance/test-review-need-mode.py:197-206` ("a
  `.deps-accept` change: a policy edit") -- GREEN; red when `.deps-accept` is a record again (F1) or leaves
  EXCEPTION_FILES (R1); R2 and R3 (the pin, the cuts file) red too.
- #563 -> `tests/unit/test_deploy_gate_563.py:44,58,66` -- GREEN; red when `-R` is dropped (F2), `GH_REPO` (F3) or
  `GH_HOST` (F4) is kept, or a non-GitHub origin is asked (F5). F6 (the host pattern widened) stayed green: closed below.
- #553 -> `tests/unit/test_deploy_gate_553.py:44-170` (cites #553, D-239): 18 refused shapes, 22 review shapes, the
  quiet controls -- GREEN; red when `timeout -k` (F7), `env -S` (F8), the quoted key (F11), the flow mapping (F12), the
  explicit key (F13), the `BASH_ENV` key (F14) or word (F15) is reverted.
- #566 -> `tests/unit/test_standup_566.py:60,69` -- GREEN; red on the short-name read (S1).
- #568 -> `tests/unit/test_loose_fixture_568.py` -- GREEN (the fixtures' auto gc).
- #552 (D-243) -> `tests/unit/test_silent_sources_552.py:60-160` (cites #552, D-243): the 8-day and 6-day sources, the
  exact week, an unreadable stamp, the record through `write_status` on all four exit codes, the script's listing,
  issue and refusals -- GREEN; red on `>=` (D1), the 8-day constant (D2), an unreadable stamp skipped (D5), the record
  without `silent` (D8), exit 0 for an unreadable record (Q1), the title, marker and empty-night output (Q7-Q9).
- #551 (D-242) -> `tests/unit/test_deploy_gate_551.py:62-298` (cites #551, D-242): the non-POSIX shell, the runner,
  `make`, interpreter-code and standard-input shapes, each with its quiet control, and `make deploy-check` naming the
  shape -- GREEN; red on the POSIX-shell set (F18), `gmake` (F19), the perl code letters (F26) and the Windows runner (F28).
- #561: records only (the guard patch is `docs/reviews/owner-bundle-561-security.md`'s, outside this tree): no code
  criterion to cite here.

### Fault-injection table (67 faults; each reverted by exact string and the file's md5 checked equal)
Killed by the range's own tests (35): F1-F5, F7, F8, F11-F15, F18, F19, F26, F28; R1-R3; W1-W4; S1; D1, D2, D5, D8; Q1,
Q7-Q9; H1; M1; P1.
Stayed green on the range's tests (31); closed by `tests/unit/test_release_delta_1102_tester.py` (21, all red on the
rerun): F6 (the https host pattern widened to `https?://[^/]*github.com/`: `:34`), F17 (the `\e` escape dropped: `:48`),
F20 (`_MAKE_DEPTH` 8 to 800: `:75`), F21 (`pushd` out of CHDIRS: `:59`), F22 (`--help` out of INFO_OPTIONS: `:84`), F27
(`compile` out of deno's subcommands: `:91`), F29 (`working-directory:` ignored: `:67`), W5 (the closure-review glob
dropped: `:181`), S2 (`origin/master` out of standup's candidates: `:161`), D3 and D4 (the future-stamp bound removed,
or made 0: `:107`), D6 (a zone-less stamp skipped: `:113`), D7 and D9 (the result unsorted, the `days` argument
ignored: `:119`), Q2, Q3 (a non-object record, a non-string arrival taken: `:133`), Q5 (a backtick left in a quoted
name: `:146`), Q6 (the names unsorted: `:146`), Q10 and Q11 (a name or an arrival unquoted: `:146`), Q12 (the recursion
error uncaught: `:133`).
Equivalent or harmless (11), each argued: F9, F10 (`sudo -h` / `nice -n` in the NEW wrapper table only: D-239's reader
runs both the old and the new reading and refuses the union, and the old default set holds `-n`; `-h` only refuses
more), F16 (`\n` decoded as `n`: the old reading sees the whole quoted value as one program word and refuses it
whatever the new reading decodes; no quiet case differs), F23, F24, F25 (`uv run -m`, `npx -c`, `node -p`: the
operand is a variable or a cluster the other branch refuses; not proven by a differing input, argued from the code), S3
(`base=$ref` for `$sha`: both name the same commit), Q4 (JSON object keys are always strings), Q13
(`UnicodeDecodeError` is a `ValueError`), H2, H3 (`git fetch origin main` still updates `origin/main` and `rev-parse
--verify HEAD` equals `rev-parse HEAD` for HEAD).
All 67 files byte-identical after revert (`git status` clean before the tests were added).

### Test integrity
The range changes two test assertions (`test_deploy_gate_base_policy.py:83,121`: the verdict list grows by #556's
workflows line) and `conformance/test-review-need-mode.py` (a `.deps-accept` change was "none", now a policy edit, by
#562 and D-244): each follows its code and is stricter, none weakened or skipped. No test was deleted; the skip
count is unchanged (37 local, 98 of 5509 in CI against a budget of 98, which the new file does not spend).

### Suite result
- `make check` at `970ffea`: PASS (EXIT 0) -- lint, typecheck, check-records and its self-test, wave-check-all (68
  validated), pytest offline with the artifact required: 5472 passed, 37 skipped, 469 warnings in 343 s; coverage floor
  (55 modules, floor 60%); swift-test 734 of 734 and SlowTierTests 7 of 7; client-decls 4 configurations.
- The served artifact: `advisor.db` (the 2026-10-30 file, copied from the main clone) read by the artifact tests inside
  that run (`MODEL_RANKING_REQUIRE_ARTIFACT=1`).
- This round's file: 24 passed; its commit ran `make check-fast`: PASS in 284 s.
- `make ui-test` not run: the range touches neither `ios/` nor `scripts/ui_test.sh`.

### Mocks / contract tests
`ci_green` is driven by one `gh` stub (`test_deploy_gate_563.py:_stub_gh`), reused by this round's file; no parallel
mock appeared. No new external integration; `silent_sources.py` is stdlib-only and offline.

### BLOCKING
- none

### MINOR
- **M1** `docs/reviews/owner-bundle-552-security.md`, `docs/proposals/nightly-silent-sources.md` -- #552's workflow half
  (the nightly opening or commenting the one issue from `silent_sources.py --issue`) is an owner bundle outside this
  tree, so no test runs the `gh` step end to end. The script's output contract is proven (`test_silent_sources_552.py`,
  and this round's quoting and refusal cases); the first run after the owner applies the bundle is the proof of the
  step. File as an issue to read the first nightly's issue and close it.

### Tests added this review
- `tests/unit/test_release_delta_1102_tester.py` (24 cases, commit `0238db5`): #563's look-alike hosts (`:34`); D-239's
  escape table (`:45,51`; `:45` is a control that kills no fault, see F16); D-242's `pushd`, `working-directory:`, depth, information options and
  deno/bun subcommands (`:59-91`); #552's future bound, zone-less stamps, `days`, sorting, script refusals and quoting
  (`:107-146`); #566's `origin/master` (`:161`); #555's closure-review glob (`:181`).

## Delta round 2026-11-04 (#588) (0238db5..a937ff9)

Verdict: PASS. Code files in range: `tests/unit/test_release_delta_1102_tester.py` (explicit `ids=`),
`tests/unit/test_issue_588_param_ids.py` (new). The rest is docs and merge commits.

- Criterion (#588: no node id may overflow a Linux environment string): `tests/unit/test_issue_588_param_ids.py:21`
  collects the file and asserts every node id plus the `PYTEST_CURRENT_TEST` overhead stays under 131,072 bytes. GREEN.
- Red to green: with the `5557acb` copy of the old test file in my worktree, the new test FAILED (1 failed); at
  `a937ff9` both files pass (25 passed = 24 cases + 1). The file was restored byte-identical.
- No case dropped, no assertion changed: the diff `5557acb..e53eb89` of the old test file is one comment and `ids=` with
  five ids for five parametrized inputs; the function body is untouched.
- CI on PR #564 at `a937ff9`: test (py3.12) and test (py3.14), install-and-governance, dep-audit, secret-scan all pass.
- Not run: full `make check` (the range is test-only; the two files were run directly).
- BLOCKING: none. MINOR: none new.

## Release round v1.0.0 (run v100) (a937ff9..b7bdb38)

Independent: yes (I wrote none of the range). Worktree `review/v100-tester` at `b7bdb38`; no test added, so the
reviewed head is `b7bdb38d32314daea4b4a6de501b7542be454632`. Author/reviewer family not recorded (fallback: none
available to this seat).

**Suite.** The ten test files of the range (`test_prune_merged_587`, `test_deploy_gate_570/573/576/583/551`,
`test_review_need_572`, `test_nightly_notice_580`, `test_bash_guard_never_refuses_less`, `test_loose_fixture_568`):
189 passed (the coverage-floor line in that subset run is a subset artifact, not a failure).

**Criteria, each proven and red on reversal (mutation in my worktree, restored by string replace, `git status` clean):**
- #587 `scripts/prune_merged.py` DEFAULTS back to short names: `test_prune_merged_587.py` 2 failed.
- #572 `scripts/review_need.py` `deps_accept`/`ignore-vuln` tokens removed: `test_review_need_572.py` 2 failed.
- #573 `deploy_gate.POLICY_MODULES` without `deploy_gate`: `test_deploy_gate_573.py` 4 failed.
- #570 CRLF normalised count removed: `test_deploy_gate_570.py` 1 failed.
- #576 R5 (`last[start] == k`) and R1 (`BASH_ENV` into `$GITHUB_ENV`): `test_deploy_gate_576.py` 1 and 2 failed.
- #583 `STDIN_PATHS` emptied (3 failed), `SHELL_WRAPPERS` emptied (2 failed), `busybox` branch off (1 failed):
  `test_deploy_gate_583.py`.
- #580 the patch's `continue-on-error: true` flipped: `test_580_m1_...` failed (the test applies the proposal's patch
  to a scratch copy; never empty).
- #593 is a race fix in a test; no deterministic mutation exists. It passed in the full run. Not a finding.

**#551 change (D-245).** The diff of `tests/unit/test_deploy_gate_551.py` moves the seven `make-*` cases out of
`RUNNER_QUIET` into `MAKE_NAMED_REFUSED`, same inputs, and asserts `code == 2 and "D-245" in out`. No input dropped,
no assertion loosened: it only tightens. The rest of `RUNNER_QUIET` is unchanged.

**Real nightly.** `make deploy-check` printed `workflows: nightly-hosted.yml read, 37 run command(s), no start of a
file without its name (D-239)`. Its two FAIL lines are only the reviewed heads still at `0c76d5c` (security) and
`a937ff9` (tester); this verdict moves the tester's.

**Owner bundles.**
- `b233e2598390.patch`: sha256 matched `b233e259839070dcdee47387b2849e9e14366e8d4828af5b3b1021141881b345`. Applied to
  a scratch `git archive` of `b7bdb38` committed as `main`, patch committed on a branch (so the differential's
  protected base is main's guard). `test_bash_guard_bounds.py` + `test_bash_guard_never_refuses_less.py`: 907 passed;
  `conformance/test-bash-guard.py`: PASS, 840 calls, 0 wrong verdicts. The differential ran with a real base.
- `9d89f61f` (nightly notice): `test_nightly_notice_580.py` applies it to a scratch copy: 6 passed.

## BLOCKING
- none

## MINOR
- M1 (run-1102 round) carried, unchanged. No new MINOR.

## Delta 2026-11-06 (dd34695, the version bump)

Independent: yes. `dd34695` changes `pyproject.toml` (`version` 1.0.0), `src/app/adapter/main.py` (`APP_VERSION`
1.0.0) and the four build configurations of `ios/ModelRanking.xcodeproj/project.pbxproj` (`MARKETING_VERSION` 1.0.0,
`CURRENT_PROJECT_VERSION` 8), plus the run file. The diff is exactly those values; no other file reads them. The one
test that does, `tests/unit/test_app_version.py` (`/health` serves the package's version; the package is not older
than the newest `docs/releases/` record), is 2 passed. It will keep passing when `docs/releases/v1.0.0.md` lands
(1.0.0 >= 1.0.0) and fails closed if the record names a later version. No finding; the verdict stands.

## Delta 2026-11-06b (M20) (5566380..a241247)

Independent: yes. Red at `5566380`: with `tests/unit/test_nightly_hosted.py` as it was there, `test_580_m20_...` fails
(1 failed). Green at `a241247`: that test plus all of `test_nightly_hosted.py`, 51 passed. The narrowed ban, mutated on
a scratch copy of the installed workflow (which already holds the `notice` job and passes): `continue-on-error` on
another step of `refresh` fails (`[('refresh', None)]`); a job-level key fails ("a job is allowed to fail"); the word
in a comment fails (the count check). `pull_request_target` and the pin check are untouched. Nothing else weakened. No
finding; the verdict stands.

## Delta 2026-11-06c (D-247 re-spelling) (ec4d855..be48109)

Independent: yes. No test added; the reviewed head is `be481092081db1d9c027166b935033a15f9f0114`.

**Pairs.** I joined all 30 pairs of the two D-228 entries in `data/accepted-cuts.yaml` against `video_diff.json`'s
`lost_detail` (old slug) and `gained_detail` (new name). Every old name and every new name exists; each pair has the
same organization, a rating within 6 points (most 0-1), and the same or a slightly grown vote count (the 72% on
text_to_video `wan2.7-t2v` is votes accrued over the two months between the splits). Rank moves +2 in every pair (two
new entries above). Two notes, no finding: `wan2.7-i2v` and `wan2.7-t2v` change organization label `wan` to `alibaba`
(the other Wan rows were `alibaba` already, so it is a label cleanup); `grok-imagine-video-1.5-agent` ->
`Grok Imagine Video 1.5` is the only xai 1.5 row on that board in the new split (votes 1218 -> 1260, rating 1492 ->
1486), and the Kandinsky `t2v-lite`/`t2v-pro` -> `Video Lite`/`Video Pro` pairs match on votes (1474 = 1474; 2019 -> 2026)
and are the only Kandinsky rows. So every pair is a true re-spelling, none a different model.

**Tests.** `test_accepted_cuts.py` and `test_accepted_respellings.py`: 107 passed. Mutating the data file: a dropped pair
fails (the 14/16 count), an added cut fails (2 tests: `load_accepted_cuts == {}` and the `^cuts: \[\]$` line), an extra
re-spelling board fails; file restored, `git status` clean. The cuts test is weaker only in position (a line regex, not
`endswith`), not in meaning. I did not rerun the refresh; the coordinator's local reproduction (exit 3 without, digest
`c2230c86` with) stands as reported. No finding; the verdict stands.

## Delta 2026-11-06d (the owner's bundles, D-247 retired)

**Range:** `be48109..a1cfb8f`. **Independent:** yes (`seat: independent`); I wrote none of it. **Verdict: MINOR**, 0 BLOCKING,
1 MINOR (M2 below; M1 of the run-1102 round stays open). Reviewed head `a1cfb8f84743665d6b06b49cf18b63a5e6ab4521`; no test added.

- **PR #599 (`13e2459`), the nightly bundle.** The patch extracted from `docs/proposals/nightly-silent-sources.md` has
  sha256 `9d89f61fc7184fb7aeda42f763c96b612c9abdc07cbf09933b547a32f4a7fb8d` (= the reviewed `9d89f61f`), and `cmp` against
  `git diff 13e2459^ 13e2459 -- .github/workflows/nightly-hosted.yml scripts/ci/nightly-hosted.yml` is byte-identical (166 lines).
  `test_nightly_hosted.py` and `test_nightly_notice_580.py` pass.
- **PR #600 (`5994fe3`), the guard bundle.** `git diff 5994fe3^ 5994fe3` has sha256
  `b233e259839070dcdee47387b2849e9e14366e8d4828af5b3b1021141881b345`, equal to `build/owner-bundle/b233e2598390.patch`.
  `test_bash_guard_bounds.py` and `test_bash_guard_never_refuses_less.py` pass; `conformance/test-bash-guard.py`: PASS, 840 calls, 0 wrong verdicts.
  The live guard also blocked two of my own probes (a `$(...)` program word, an `rm -rf`) as intended.
- **`d8710b5`, INV-10.** `WRITERS` gains `nightly-hosted.yml`. Mutation 1: `contents: write` planted at the top of `ci.yml`
  -> `test_every_workflow_reads_only_but_the_issue_agent` goes RED; restored byte-identical (md5). Mutation 2: `contents: write`
  in the nightly's refresh job -> that INV-10 test stays GREEN, but `test_nightly_hosted.py` goes RED (1 failed, 50 passed);
  restored byte-identical. So no fault stays green overall.
- **M2 (MINOR).** `tests/unit/test_security_surface.py:37-41,53-55`: the allowlist is per file name. The comment says "`issues: write`
  only, in its own job", but `workflow_problems` does not enforce it: any job of `nightly-hosted.yml` may hold any write scope as far as
  INV-10 goes. The nightly tests currently cover the gap, so nothing is exposed; narrowing the entry to (job, scope) would make the
  invariant say what its text says. Not filed (the owner's rule).
- **Mine, red -> green.** `ad7dacc` (`test_the_committed_file_holds_no_re_spelling_once_a_night_published_the_new_names`): RED at
  `ad7dacc` (1 failed, 106 passed, `tests/unit/test_accepted_respellings.py:341`); GREEN at `a1cfb8f`, which empties the re-spellings in
  `data/accepted-cuts.yaml` and names two writers in INV-10. The old 14/16-pair test was replaced as its own docstring said (D-247 clause 2),
  not weakened to green: the night of 2026-11-06 (`release-756fcb3`) published the names.
- **Suite.** The seven files above plus `test_security_surface.py`: 1084 passed (the 60 percent coverage floor trips only because a
  subset ran). `make deploy-check` at `a1cfb8f` prints: `workflows: nightly-hosted.yml read, 58 run command(s), no start of a file without its name (D-239)`;
  its two FAIL lines are for the heads `6e538d9` (security) and `be48109` (tester), which this verdict advances for the tester; the security
  verdict is the Security-Reviewer's.

## Delta 2026-11-08 (D-248, the privacy policy)

**Range:** `2a218b5..541d9ae`. **Independent:** yes (`seat: independent`); I wrote none of it. **Verdict: MINOR**, 0 BLOCKING,
3 MINOR (M3-M5 below; M1/M2 of earlier rounds keep their state). Reviewed head `541d9ae55eecddd74414e8d56435f6b8a2e2b54e`; no test added
(I worked in my own worktree at `541d9ae` with its own venv from `requirements/dev.lock`; removed after).

- **Red -> green.** `tests/unit/test_privacy_page.py` at `cba9fd1`: 3 failed (the page, the claims, the image); at `541d9ae`: 3 passed.
  Citing tests per D-248 clause: clause 1 (the page, its claims) `test_privacy_page.py:21-29,32-36`; clause 2 (`--no-access-log` in every
  uvicorn `CMD`) `test_privacy_page.py:39-42`; the six-route set `test_api_v1.py:541-542`. Clause 3 (word matching kept) is a
  non-change, nothing to test.
- **Mutations** (all restored; md5 of `Dockerfile` and `main.py` equal before and after, `git status` clean):
  `--no-access-log` removed from the CMD -> `test_the_engine_image_keeps_no_request_log` RED (1 failed, 2 passed);
  "no tracking and no analytics" and "could not answer" dropped from the page -> RED (2 failed, 1 passed);
  an extra route `/extra` added -> `test_api_v1.py` RED (1 failed, 28 passed); `/privacy` removed from `DECLARED_ROUTES` -> RED (1 failed);
  the CSP header removed from the response -> **stays GREEN** (32 passed): see M3.
- **Host allowlist, limiter, headers** (a throwaway probe test, removed): with `MODEL_RANKING_ALLOWED_HOSTS=model-ranking.fly.dev`,
  `/privacy` to `Host: evil.example` is 400; to the listed host 200 with `X-Content-Type-Options: nosniff` (the `_no_sniff` middleware,
  `main.py` after `_known_host`) and the CSP `default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'`; with a limit of 3, the
  4th and 5th requests from one `Fly-Client-IP` are 429 while `/health` stays 200. So `/privacy` is counted like every non-health route.
- **The policy against the code.** True: the app sends only `GET /v1/recommendations?task=&budget=` and `/v1/boards`
  (`ios/ModelRanking/Engine/EngineClient.swift:267-278,289-299`), never the typed words; the only network address is the engine's
  (`EngineClient.swift:208`); on the device it keeps `@AppStorage("language")` (`ContentView.swift:87`), the standings in Caches
  (`StandingsStore.swift:53`, purgeable, not backed up), and the gap register in Application Support with `.completeFileProtection`
  and `isExcludedFromBackup` (`FrontDoor.swift:405-432`), capped at 200 entries of 200 characters (`FrontDoor.swift:340,342`). The
  Xcode project has no package reference or third-party framework (`project.pbxproj`: no `XCRemoteSwiftPackageReference`); no
  other store (`KeptAnswers` lives inside `StandingsStore`'s file). `PrivacyInfo.xcprivacy` agrees: no tracking, no collected data,
  UserDefaults declared (CA92.1, the language). The engine's own log lines name no address (`main.py:320,730,794,838,1540`); no
  `fly.toml` or script overrides the CMD, so `--no-access-log` reaches production.
- **M3 (MINOR).** `src/app/adapter/main.py` (the `privacy` handler): no test asserts the page's `Content-Security-Policy` header; deleting it
  leaves all 32 tests green. Add one assertion on the header in `test_privacy_page.py`. Not filed (the owner's rule).
- **M4 (MINOR).** The "What the app sends" section omits a third request: `GET /v1/categories`, with no query
  (`ContentView.swift:1188`, `EngineClient.swift:285`). It carries no personal data, so nothing is untrue about the promise, but the
  sentence "the standings of every board, and for a question two ids" is not the complete list; add "the list of task categories".
- **M5 (MINOR).** "counts each network address's requests for one minute ... and then forgets them": the count resets each minute,
  but the key stays in the in-memory table until the table fills (`RATE_WINDOW_KEYS = 10_000`, `main.py:305-311`) or the process
  restarts. Never written to a log or file, so the privacy claim holds; the word "forgets" is loose. Also, the policy's "no device
  identifier" and "200 characters" have no test holding them (page text only).
- **Suite.** `test_privacy_page.py`, `test_api_v1.py`, `test_engine_host.py`, `test_rate_limit.py`: 90 passed (coverage floor off for the subset);
  `conformance/test-documented-skills.py`: PASS, 458 references, 0 dangling (the `.skill-refs-allow` entry works).

### Re-verify 2026-11-08 (541d9ae..bd843fd)

**Verdict: PASS** (M3, M4, M5 closed). Reviewed head `bd843fd1492568281290aa8650201be6fd8ff86d`. Same seat, fresh worktree and venv; no test added.

- **Red -> green.** At `200a492`, `test_privacy_page.py`: 2 failed (`test_the_policy_lists_every_request_the_app_makes`, `test_the_policy_says_what_the_limiter_holds_and_for_how_long`), 4 passed. At `bd843fd` all green; with `test_api_v1.py`, `test_engine_host.py`, `test_rate_limit.py`: 93 passed.
- **M3.** The CSP test passes at `200a492` by design (existing behaviour). Mutation: the CSP header removed from the handler -> 1 failed, 5 passed (RED); restored, md5 identical, `git status` clean.
- **M4.** The page now names "the list of task kinds it ranks", which is the `/v1/categories` request (`EngineClient.swift:285`).
- **M5.** "the count starts again every minute, and the address is dropped when the table fills or the engine restarts" matches `main.py:305-311` (stale windows are deleted at `RATE_WINDOW_KEYS`) and the in-memory-only table. True against the code. The diff `541d9ae..bd843fd` touches only the page text and the test file.

## Delta 2026-11-10 (D-249, METR removed)

**Range:** `bd843fd..32d7d70`. **Independent:** yes (`seat: independent`); I wrote none of it. **Verdict: MINOR**, 0 BLOCKING,
2 MINOR (M6, M7 below; M1-M5 of earlier rounds keep their state). Reviewed head `32d7d70` (full sha below); no test added
(own worktree at `32d7d70`, own venv from `requirements/dev.lock`, removed after).

Reviewed head (full): 32d7d70f3ebc7cb53c2b603cf7dbbe8d9a3327e4

- **Red -> green.** `tests/unit/test_metr_removed.py` at `13a814d`: 8 failed; at `32d7d70`: 8 passed.
- **Citing test per D-249 clause.** Clause 1 (not declared, no surface, no family, `/v1` 400 and omitted from `/v1/categories`):
  `test_metr_removed.py:35-44,59-67`. Clause 2 (credit and attribution deleted, a surviving row refused): `:47-56`; the boot check
  `standings_problem` on an artifact holding one METR row returns "unattributed evidence source 'metr_time_horizons'" (a clean refusal, fail
  closed, no crash; probed with a throwaway script). Clause 3 (public copy drops the rows; `LEFT_OUT` stays empty): `:70-84`. Clause 4
  (refresh record forgets the last arrival, no silent notice): `:87-99`. Clause 5 (long-job questions read as the nearest surface): **no test
  holds it**, see M6. The app files carry no `long-tasks` string: `:102-104`.
- **Fault injection** (each restored in place; md5 of `public.py` and `refresh.py` equal before and after, `git status` clean):
  `REMOVED_SOURCES` dropped from the `derive` source set in `public.py` -> `test_the_public_copy_drops_every_row_of_a_removed_source` RED
  (1 failed, 7 passed); `_forget_removed(...)` call in `refresh.py` replaced by `pass` ->
  `test_the_refresh_record_forgets_a_removed_sources_last_arrival` RED (1 failed, 7 passed).
- **Deleted tests are not weakened.** The deleted `test_metr.py`, `LongTasksRoutingTests.swift` (5 tests, also removed from the manifest) and the
  METR fixture test the removed source and surface only; the manifest (729 entries) matches the test sources one to one.
- **Suite.** test_metr_removed, categories, families, credits (+cover_citations), sources, public_artifact, refresh*, api_v1, nightly_hosted,
  calibrate_surface, category_titles and `tests/integration`: 398 passed, 30 skipped, 0 failed. (A first run showed 13 `test_nightly_hosted`
  failures: `No module named 'app'` in the script's child process because the fresh venv lacked the editable install; after
  `pip install -e .` all 67 pass. Environment, not code.) `make swift-test-parallel` did not finish in my seat (shared machine, cold build); not
  claimed. The Swift side is checked by the manifest comparison above and by grep: no `long-tasks`, `LongTasks` or `minutes` unit remains in `ios/`.
- **Leftovers grep** (`metr`, `long-tasks`, `LongTasks`, `minutes`, `time horizon`): only ADRs, process log, research and review history,
  README/architecture/prd removal notes, and the two items below.
- **M6 (MINOR).** D-249 clause 5 (a question about a long unattended job reads as the nearest surface) has no test: the deleted Swift routing
  tests were the only ones touching it and nothing replaces them (e.g. a router test that "run it overnight on a twelve hour job" resolves to
  a surviving surface, never to nothing or a crash). The router measurement (`make model-tier`) was not rerun for the removal either. Not filed.
- **M7 (MINOR, LOW).** `tests/unit/test_categories.py:394-401` still tests `_window_problem("minutes", ...)` with a docstring about "the
  long-tasks numbers"; the function is generic, so the test stays valid, but it now cites a removed surface. Reword to a neutral absolute scale.

### Re-verify 2026-11-10 (30c1aeb..7a1e6d0)

**Verdict: PASS** (M6, M7 closed). Reviewed head `7a1e6d0fd2c36e1fb1ab41d81a4da34c7cab9733`. Same seat, fresh worktree and venv; no test added.

- **M6.** `swift test --filter RemovedSurfaceRoutingTests` at `7a1e6d0`: 3 tests, 0 failures. They hold clause 5: `long-tasks` keeps no hint or
  example in either language (`RemovedSurfaceRoutingTests.swift:19-23`), `namedSurface` never names it (`:26-31`), and with `TieredRouter(model: nil)`
  three long-job questions (two English, one Turkish) each reach a served surface (`:34-39`).
- **Mutation.** A `"long-tasks"` hint re-added to `CategoryHints` in `Router.swift` -> `testLongTasksKeepsNoHintAndNoExamples` RED
  (1 failed of 3, `XCTAssertNil failed`); file restored, md5 equal before and after, `git status` clean. (My first revert deleted the wrong line;
  I restored the file from the committed blob and the md5 then matched. The worktree was throwaway.)
- **Manifest.** 732 entries, none without a test source; the only source-side extra is the `OfflineObserver` helper, not a test.
- **M7.** The docstring in `tests/unit/test_categories.py` now says "A minutes scale's numbers ... (its board left with D-249; the rule is generic)"; test body unchanged.

## Delta 2026-11-10b (D-250, releases followed)

**Range:** `7a1e6d0..bce930e` (code: `fe276e9` red test, `bce930e` feat; `32a58b0` the ADR). **Independent:** yes (`seat: independent`); I wrote none of
the range. **Verdict: MINOR**, 0 BLOCKING, 3 MINOR (M8, M9, M10) and 1 LOW (M11). Reviewed head `bce930e6dd68027bb85d562b8f71f9409f3cad5e`.
Own worktree at `bce930e`, own venv from `requirements/dev.lock` plus `pip install -e .` (Python 3.14.0 here; the project says 3.11+), removed after.

Reviewed head (full): bce930e6dd68027bb85d562b8f71f9409f3cad5e

I added one test (M9) to the main tree, **uncommitted**: `tests/unit/test_follow_releases.py`. Tests count as code for the deploy gate, so once the
author commits it the head moves past `bce930e` and the gate wants a delta over that test-only commit.

- **Red -> green.** `tests/unit/test_follow_releases.py` at `fe276e9`: 14 failed, 10 passed. At `bce930e`: 24 passed. With my M9 test: 25 passed.
- **Citing test per D-250 clause.**
  - Clause 1 (newest release, floor, rows dated by release): `test_follow_releases.py:54-66` (reads 2026-11-06, pinned file never fetched,
    `run_date` 2026-11-06), `:69-80` (older than floor, none, not-a-date), `:132-139` (payload without a date).
  - Clause 2 (weighted overall; any other weights shape fails): `:106-110` (82.0 by hand), `:113-120` (the recorded Long Agentic 2.0 / Coding 1.5 /
    Design 1.5 release), `:123-129` (7 bad shapes).
  - Clause 3 (DeepSWE reads the path the page names, newest, floor v1.1): `:143-149`, `:153-161`, and the floor at `:164-176` (shifted down by my M9 insert).
  - Clause 4 (an unfindable release fails the source, no other host): `:69-80`, `:83-88` (no script), `:91-99` (redirect off host, other host not
    called), `:164-176`.
  - Clause 5 (credit and citation name no release): `:179-187`.
  - Clause 6 (ARC-AGI-2 stays pinned): **no test cites D-250.** It is held by the older `tests/unit/test_arc_agi_2.py` (`REVISION` pinned, `:18`, `:56`) and the
    weekly contract test `tests/integration/test_scores_contract.py:87-97`, which fails when the dataset's `sha` moves. The range does not touch the ARC client,
    so I count it held; see M11.
- **Fault injection** (script on the worktree; each change reverted by string replacement and the md5 of the file compared before and after, identical every time; `git status` clean):
  - Floor dropped in LiveBench `newest_release` -> RED (`only-older-than-the-floor`; 1 failed, 70 passed).
  - LiveBench `max` -> `min` -> RED (`test_livebench_reads_the_newest_release_its_page_names`; 1 failed).
  - Weights ignored (weight 1 everywhere) -> RED (two weighted tests; 2 failed).
  - Floor dropped in DeepSWE `newest_leaderboard` -> RED (`only-older-than-v1.1`; 1 failed).
  - **DeepSWE versions compared as strings -> STAYED GREEN (71 passed).** The only two-version test pairs `v1.1` with `v1.10`, and as text `1.1` < `1.10` too,
    so it passes for the wrong reason (its docstring claims it proves numeric order). That is **M9**. I wrote
    `test_deepswe_compares_versions_as_numbers_v1_10_beats_v1_9` (`v1.9` and `v1.10`; text order picks `1.9`). With the string compare re-injected it is RED
    (1 failed, 24 passed); clean 25 passed; md5 of `datacurve.py` equal before and after.
- **Test integrity.** The edits to `test_livebench.py` and `test_datacurve.py` remove only assertions about the pinned release and the fixed URL, `TABLE_URL` and
  `RELEASE_DATE` (superseded by D-250); no negative test is deleted or weakened.
- **Contract tests** (`RUN_CONTRACT_TESTS=1 pytest tests/integration/test_scores_contract.py -k "livebench or datacurve"`): 2 passed, 6 deselected.
- **Against the real sites (read 2026-11-10).**
  - The page script `main.c61c63f5.js` lists `["20261014","20261025","20261106"]`; the client takes 2026-11-06. That release's `categories.json` carries
    `_overall_weights` {Long Agentic 2.0, Coding 1.5, Design 1.5}. Our parse: 33 rows, 0 skipped, top `claude-fable-5.2` 84.88, `gpt-6-astra` 84.45.
  - The page's own text says Fable 5.2 at xhigh scores "84.9" overall; ours is 84.88, which rounds to it. The page's code (`En`: weighted sum over the weight sum of the suites
    with a score, then `toFixed(2)`) is the computation the parser reproduces. Ours is stricter in two places: the page ignores a bad weights entry where we fail the source (safe),
    and the page ranks a model whose suite is blank ("still running ... contributes nothing to Overall") on the suites it has, where we skip the row (M10). Today no row is skipped.
  - DeepSWE: the page names `/artifacts/v1.1/leaderboard-live.json` only; the client reads it.
- **The drop in models and the nightly guard (M8).** Parsing the three releases on the site today gives 55 ranked rows (2026-10-14; I could not reproduce the 49 the code comments give),
  32 (2026-10-25) and 33 (2026-11-06). Against the 2026-10-14 raw names, 23 of 55 (42%) are absent from 2026-11-06 and 1 is new. `degradations` -> `_mostly_lost`
  (`refresh.py:213`, `MAX_SURFACE_LOSS = 0.25`, D-164 clause 2) refuses a declared board that loses 25% of its rows, and `data/accepted-cuts.yaml` holds `cuts: []`. By the code and
  the live numbers (I did not run the guard on a built artifact) the first night is very likely **refused**, and a refused night freezes the whole artifact, not only LiveBench.
  The `minimum_rows=24` floor (`sources.py:318-323`) is not the problem: it is 73% of today's 33 and 75% of the 32 of 2026-10-25, so it still catches a truncated file. But the
  board has moved 55 -> 32 -> 33 in four weeks, so "half the recorded board" is a poor proxy for it.
- **Suite.** test_follow_releases 25 passed (with M9), test_livebench 26, test_datacurve 21, test_datacurve_move 7, test_credits 40, test_credits_cover_citations 2,
  test_sources 12, test_categories 18 passed 1 skipped, test_api_v1 29: 0 failed.

- **M8 (MINOR, affects the first night).** D-250 does not say what the first night does to the D-164 guard. By the numbers above LiveBench's board loses about 42% of its rows the night
  the client first reads 2026-11-06, over the 25% limit, so the refresh will most likely refuse the publish (and every night after, while the old rows are the baseline) until the owner
  either names the 23 lost raw names in `data/accepted-cuts.yaml` (D-220 clause 3; a change to that file goes to a security review, `scripts/review_need.py` EXCEPTION_FILES) or publishes by
  hand as the guard's text says. Decide before the nightly runs: a cut entry (with `until:`) on this branch, or an owner-actions row. A later release may shrink the board again.
- **M9 (MINOR, fixed in the working tree).** The DeepSWE version-compare test did not tell numeric from text order (above). The new test is uncommitted; the author commits it.
- **M10 (MINOR, LOW).** The parser skips a row with any blank category cell (`livebench.py:190-195`), while the page ranks it on the categories it has. Today `skipped` is 0, so no
  effect; when a release is mid-run, a model the site ranks will be absent from us. D-250 clause 2 says "as the page computes it" and is silent on blanks: say so in the ADR or test the skip.
- **M11 (LOW).** Clause 6 has no test citing D-250 (held by `test_arc_agi_2.py` and the contract test; fine). The `minimum_rows=24` comment in `sources.py:317` says "49 models" for a
  release that has 55 rows on the site; reword once M8 is settled.

### Re-verify 2026-11-10b (bce930e..53b16b8)

**Verdict: MINOR** (0 BLOCKING; M8 withdrawn, M9 closed; M10 and M11 stand, LOW). Reviewed head `53b16b811196ea444e07193f797a56ea090062cd`. Same seat; fresh worktree at
`53b16b8` with its own venv, removed after. `git diff bce930e 53b16b8` touches only `tests/unit/test_follow_releases.py`, `docs/reviews/release-tester.md` and `docs/process-log.md`: no source file.

- **M8 refuted; I withdraw it.** `app.workflows.boards.declared()` (`boards.py:27-31`) returns only `ARENA_SLICES` and `EPOCH_BOARDS`, and `serving_summary` (`refresh.py:901`) guards two
  things: each surface's own board (its primary) and the declared boards no surface ranks on. LiveBench is neither; it is a family board of `everyday` (`families.py:26`). My first-round reading
  took the D-164 guard to cover every source. I reproduced the coordinator's check on a copy of the local `advisor.db` (scratchpad `a.db`, 55 livebench rows at 2026-10-14; the main tree's file not touched): a second copy
  had its livebench rows replaced by the live 2026-11-06 parse through `ingest_livebench` (33 rows, 0 skipped). `degradations(a, b, {})` returned `[]`, `upward_anomalies(a, b, a)` returned `[]`; no key with "livebench"
  in `board` or `boards`. The first night is not refused for this reason. The `minimum_rows=24` floor stays right as assessed.
- **Side observation, agreed.** The two summaries' digests were equal: a LiveBench-only change does not alter the digest, so it does not publish by itself; the new rows ride out with the next night in which a
  guarded board, a surface or a price moves. That holds for every family board and predates this range. **M12 (LOW, not filed):** worth a line in D-250 or the architecture notes, since "follow the newest release
  each night" reads as "published each night"; if the owner wants LiveBench alone to publish, hash the family boards' rows in `serving_summary`.
- **M9 closed.** At `53b16b8` `test_deepswe_compares_versions_as_numbers_v1_10_beats_v1_9` is green clean (`test_follow_releases.py` 25 passed; with test_livebench and test_datacurve 72 passed). With the DeepSWE
  `max(usable)` replaced by a string-keyed max it is RED (1 failed, 24 passed); reverted in place, md5 of `datacurve.py` `4e276a63b3e63041cc8b3b942c92c8f1` before and after, `git status` clean. The coordinator's two edits
  (a line wrapped under 120 characters, a docstring sentence no longer claiming numeric order for `v1.1`/`v1.10`) change no assertion.
- **Still standing (LOW):** M10 (blank cells skip a row, `livebench.py:190-195`), M11 (clause 6 has no D-250 citing test; the `sources.py:317` comment says 49 models for a release with 55 rows).

## Delta 2026-11-10c (M23, M24 fixes)

**Range:** `53b16b8..5df7fa9` (code: `c70806a` red tests, `5df7fa9` fix). **Independent:** yes (`seat: independent`); I wrote none of it. **Verdict: PASS**, 0 BLOCKING, 0 new findings.
Reviewed head `5df7fa928a6d70260c7a94211a316214dc917cc2`. Fresh worktree at `5df7fa9` with its own venv, removed after. The source diff is two lines of regex
(`src/app/clients/livebench.py:42-44`, `src/app/clients/datacurve.py:36-38`); no test added by me.

Reviewed head (full): 5df7fa928a6d70260c7a94211a316214dc917cc2

- **Red -> green.** At `c70806a`, `test_follow_releases.py`, `test_livebench.py` and `test_datacurve.py` together: 2 failed (`test_a_hostile_page_fails_livebench_in_linear_time`,
  `test_a_version_past_any_real_length_fails_deepswe_not_the_night`), 72 passed. At `5df7fa9`: 74 passed (`test_follow_releases.py` alone: 27 passed).
- **Fault injection** (each fix reverted by string replacement in the worktree, suite run, put back; md5 equal before and after, `git status` clean):
  - M23: the `<script[^>]*` prefix put back on `_SCRIPT` -> only `test_a_hostile_page_fails_livebench_in_linear_time` RED (1 failed, 73 passed).
  - M24: `\d{1,6}(?:\.\d{1,6}){0,3}` put back to `\d+(?:\.\d+)*` -> only `test_a_version_past_any_real_length_fails_deepswe_not_the_night` RED (1 failed, 73 passed).
  - (My first script run overwrote the two files by a read after truncating; I restored both from the `5df7fa9` blob in the throwaway worktree, checked the md5s against the
    committed ones, then re-ran the injections with a fixed script. The main tree was not involved.)
- **Contract tests against the live pages:** `RUN_CONTRACT_TESTS=1 pytest tests/integration/test_scores_contract.py -k "livebench or datacurve"`: 2 passed, 6 deselected. The tightened patterns
  still read the real LiveBench script path and DeepSWE's `v1.1`.
- **R26 (the security seat's LOW).** The M23 test asserts under 2 s; the fixed code takes well under 0.1 s on this machine (the whole file runs in 0.25 s), and the old pattern is the failing case, so the margin
  is wide on the passing side. Not a test-completeness finding.
- **Still standing from the earlier rounds (LOW):** M10, M11, M12.

## Delta 2026-11-11 (D-251, D-252: run golive-1111)

**Range:** `5df7fa9..e854b57` (code: `11988ef` red, `b123a29` fix for #605; `86cc942` for #606; merges and run-file, ADR and record commits), plus my one test commit `ac15329`.
**Independent:** yes (`seat: independent`); I wrote none of the range's code. **Verdict: MINOR** (0 BLOCKING; 1 test-completeness gap found by fault injection and closed by tests I added; 3 LOW noted, none filed per the owner's rule).
Reviewed head (full): ac15329e3ea34977ce27846c116d5e29141eaa44

Seat: worktree `$TMPDIR/golive-1111-tester` on `review/golive-1111-tester` cut from `e854b57`, the main clone's `.venv` with `PYTHONPATH` at the worktree (`app.__file__` resolved into it). Author family Claude / reviewer family Claude (no second family available).

### #605 / D-251: acceptance criteria

- **Clause 1** (an `additions:` list under a cut's terms: one declared board, this ADR, a reason, `until:`, the exact raw names; an unlisted name counts as before; past `until:` or without one fails): schema and expiry `tests/unit/test_accepted_additions.py` `test_an_addition_off_its_schema_fails_the_refresh` (13 parametrised cases: no `until`, past, over 30 days, unknown and non-ADR decision, unknown board, empty names, a name with no letter, a name twice, extra key, a board twice, not a list, unknown top-level key), `test_the_adr_must_name_the_board`; names judged: `test_accepted_additions_are_not_growth`, `test_a_new_name_no_addition_lists_still_counts`, `test_additions_named_for_one_board_excuse_nothing_on_another`, `test_a_model_with_a_name_not_listed_is_not_excused` (#478's lesson), `test_an_addition_never_excuses_a_loss`, `test_a_board_returning_is_untouched`, `test_a_first_artifact_has_nothing_to_add_to`. Through the real entry: `test_the_night_reads_the_additions_through_its_real_entry` (published with the file on disk, refused without it) and `test_a_malformed_additions_list_fails_the_night` (a malformed list raises, the night fails). Code: `refresh.py` `added`, `parse_accepted_additions`, wired after `respelled` in `_cycle`.
- **Clause 2** (one entry, `terminalbench_4`, which is the board `computer-use` in the file, ten names, `until: 2026-11-25`): `test_the_committed_terminal_bench_addition_parses_until_its_expiry` pins the ten names, the board and that 2026-11-26 fails with "past". The expiry bites at parse: `2026-11-25` is the last good night, by the shared `_check_terms`.
- **Clause 3** (proof is the real `refresh()` publishing on a copy of the served state, refusing without the entry): I reproduced it. `gh run download 42751550585 -n hosted-state` (read only), copied; `python -m app.workflows.refresh --db <copy> --fetch-epoch` on this tree: **exit 0, `"published": true`**, `surfaces_answering` 19, `largest_board_change` video_edit 1 of 12. The refusal without the entry is the hosted night 42938869001 itself (issue #605's log); I did not re-run it without the file.
- **Mitigation clause** (an entry that excused an unlisted name or board fails the test file): confirmed by the injections below.

### Fault injection on `refresh.added` (mine; one atomic sequence per row, string replace in the worktree, run `test_accepted_additions.py`, put back; md5 of `refresh.py` equal before and after, `git status` clean)

| Injection | Result with the 32 tests of the range | After my tests |
|---|---|---|
| `added` returns the candidate (no-op) | RED | RED |
| `raws <= names` to `raws & names` (a model excused by one listed name) | RED | RED |
| drop `model not in served_models` (excuse a served model's row) | RED | RED |
| the call in `_cycle` removed | RED | RED |
| drop `if name not in rows_by or not served` (a returning board) | RED | RED |
| `keys = {...} - served_keys` loses the subtraction (unlinked rows the served board holds) | **GREEN** | RED |
| the surface's ranked models not reduced (`ranked[name] - ...` removed) | **GREEN** | RED |
| `leaving - live.models.get(...)` to `leaving` | GREEN | GREEN (LOW L1) |

- **M1 (MINOR, closed by the tests I added).** Two of `added`'s judgements had no test: the unlinked-row key filter, and the subtraction from the surface's own ranked models. The second is the half of the real refusal that said "10 of 31 models" (#605): the existing fixture's new models were never priced, so they never entered `candidate.models` (I printed both summaries), and the models guard was never exercised. New in `tests/unit/test_accepted_additions.py`: `test_an_accepted_addition_leaves_the_surfaces_ranked_models_too` (control fires "5 of 17 models" without the list, `[]` with it), `test_unlinked_rows_are_excused_by_their_listed_names_only`, `test_an_unlinked_row_the_served_board_holds_is_not_excused`. They are green on the code and RED under the two injections above (35 passed; 2 injections each fail 1). The code was right; the proof was missing.
- **L1 (LOW, not filed).** `leaving - live.models.get(name, frozenset())` (`refresh.py`, the ranked-models line of `added`) subtracts a model the served surface already ranks but whose served row on this board is absent. I could not build a state where it matters (a ranked model with no row on its own board); an equivalent mutant as far as I can tell. A comment, or removing the term, would settle it.
- **L2 (LOW, not filed).** A candidate linked row whose model is new to the served board is excused when its name is listed, even when the served board held that name as an unlinked row (a row that gained its link). That is the same new/lost pair the guards would otherwise read as one loss and one gain; the effect is only to make the night more permissive for a listed name, and the list is the owner's. Noted for the entry's retirement, not a defect.
- **L3 (LOW).** `parse_accepted_cuts` and `parse_accepted_respellings` do not validate `additions` (each reads its own key), so a malformed additions entry fails the night only where `load_accepted_additions` runs. That is after the build in `_cycle`; it fails the night, as `test_a_malformed_additions_list_fails_the_night` shows. Fine.

**Adversarial summary.** An addition cannot excuse a loss (rows leave only from the candidate, never the served set; `test_an_addition_never_excuses_a_loss`), nor a row the served board holds (served models and served unlinked keys are excluded; both now pinned), nor another board's rows (per-board dict; `test_additions_named_for_one_board_excuse_nothing_on_another`), nor a model with an unlisted name (`raws <= names`), and a returning board is left alone. The digest is the candidate's (asserted in `_judged`), so what is published is unchanged. No test file was deleted or weakened in the range (`git diff` of `tests/`: 2 files, additions only).

### #606 / D-252: "Done when"

- **Versions.** `pyproject.toml` 1.1.0, `src/app/adapter/main.py` `APP_VERSION` 1.1.0, all four Xcode build configurations `MARKETING_VERSION = 1.1.0` and `CURRENT_PROJECT_VERSION = 9` (diff checked; no stray 1.0.0 or 8 left in the project file).
- **Listing names every first-submission field** (`docs/app-store-listing.md`): name (13/30), subtitle (29/30), categories, content rights, age rating questionnaire, price, promotional text (135/170), description (1,797/4,000), keywords (95/100), support URL, marketing URL (empty), copyright, privacy policy URL, App Privacy, export compliance, App Review (sign-in, contact, notes), the build. The Turkish file carries promotional text (150), description (1,791), keywords (91), name and subtitle (29), all within limits (computed).
- **Claims against the app.** `ITSAppUsesNonExemptEncryption` is `<false/>` (`ios/Config/Info.plist:9-10`); `PrivacyInfo.xcprivacy` declares no tracking, no collected data, UserDefaults CA92.1 only; no web view or link opener (the only `UIApplication.shared.open` is the Settings door, `ios/ModelRanking/SettingsDoor.swift:11`), so "opens no web page" holds; the network use is `EngineClient` (`URLSession`, same-host redirects only); `FoundationModels` is used by the Router; `abstract` is "Puzzles" in `Language.swift:554`; `tr.lproj` is in the bundle (`InfoPlist.strings`, no string since D-222). The Credits screen's publisher text is data the engine serves, not checkable from the listing alone; the in-app credits list (`Models.swift`, `Language.swift`) exists. "A source whose page reserves all rights was removed" matches D-249 (METR).
- **L4 (LOW, not filed).** The Turkish listing says the app is available in Turkish, while `tr.lproj` holds no Info.plist string; the in-app Turkish is `Language.swift`, so the claim is true of the UI, not of system dialogs. Not a factual error.
- **Owner rows** (`docs/owner-actions.md`): the 2026-11-05 and 2026-11-06 rows marked done, the privacy check uses a GET, and four go-live rows (merge, tag and night, archive and upload build 9, listing and submit) were added; one command each.
- `make deploy-check` reads this file's `**Reviewed head:**`: the range's code plus my test commit are at or before it.

### Suite

- `tests/unit/test_accepted_additions.py`, `test_accepted_cuts.py`, `test_accepted_respellings.py` at `e854b57`: 139 passed (coverage floor message is the three-file subset's, not a failure). After my tests: `test_accepted_additions.py` 35 passed, `ruff` clean.
- Full `tests/` under `-n 4` in this seat (run while I was still finishing the test file, so it holds most but not necessarily all of my three new tests): **5651 passed, 38 skipped, 0 failed** (24m46s). The commit hook (`commit-msg` -> `make check-fast`) then passed on the test commit `ac15329`. The 38 skips are the existing ones (for example `test_offline_run.py:77`, which needs an OS-level network namespace).
- Contract tests are untouched by the range (no new integration).

### Still standing from earlier rounds (LOW)

M10, M11, M12.

### Delta 2026-11-12 (M25, M26 fixes)

**Range:** `ac15329..946a89e` (code: `120bd71` red tests, `459fa2e` fix; the rest is the security verdict, the process log and D-251's text). **Independent:** yes (`seat: independent`); I wrote none of it. **Verdict: PASS**, 0 BLOCKING, 0 new findings. I added no test, so the reviewed head is the merge head.
Reviewed head (full): 946a89ec493c085929c09cb12e707d0a1353b7ff

- **Changed judgements and their tests** (`src/app/workflows/refresh.py`, `added` and `ServingSummary.eligible_models`; `tests/unit/test_accepted_additions.py`): M25, accepted arrivals leave `surfaces` and `eligible`: `test_m25_an_accepted_addition_does_not_hide_a_loss_of_ranked_models` ("lose 7 of 12 models" with 5 listed arrivals; control without them), `test_m25_an_accepted_addition_does_not_hide_a_budget_emptying`, `test_m25_an_addition_with_no_loss_still_publishes`; M26, one row per listed name: `test_m26_one_listed_name_excuses_one_row_not_a_flood` and `test_m26_a_listed_name_still_excuses_its_one_row`, each parametrised linked and unlinked.
- **Fault injection** (each a string replace in the worktree, `test_accepted_additions.py` run, put back; md5 of `refresh.py` equal before and after, `git status` clean). Baseline 43 passed.
  - the `surfaces[name] = ... - len(gone)` line removed -> RED (1 failed).
  - the `eligible[name][budget]` subtraction removed -> RED (1 failed).
  - the linked copy cap (`row.copy < leaving.get(...)`) back to `row.model in leaving` -> RED (1 failed).
  - the unlinked copy cap (`row.copy < keys[row.key]`) back to `row.key in keys` -> RED (1 failed).
  - `- live.models.get(name, frozenset())` dropped from `gone` -> GREEN: still the equivalent mutant of L1 (no state with a ranked model that has no served row on its own board). Unchanged LOW.
- **No test weakened.** `git diff ac15329..946a89e -- tests` has no removed line; 67 lines added.
- **The committed entry** still parses until its expiry: `test_the_committed_terminal_bench_addition_parses_until_its_expiry` is in the 43 green. D-251 now names `computer-use` as the board, matching the file.
- **Real data again.** The same `hosted-state` copy of 2026-11-10 through `python -m app.workflows.refresh --fetch-epoch` on this head: `"published": true`, 19 surfaces answering, largest board change video_edit 1 of 12.
- **Suite.** The refresh, accepted, respelling, board, arena, follow and serving tests under `tests/unit`: 1110 passed, 5 skipped (the Epoch bundle ones). The wider 5651-passed run of the earlier round covered the other files, whose code this range does not touch.
- **Still standing (LOW):** L1 to L4, M10, M11, M12.

## Delta 2026-11-16 (D-253, #613 and the lock, #611, #616, #614)

**Range:** `946a89e..e24838e` (PR #617 merged). **Independent:** yes (`seat: independent`); I wrote none of it.
**Verdict: PASS**, 0 BLOCKING, 0 new findings above LOW. I added no test, so the reviewed head is the merge itself.
Reviewed head (full): e24838efec3a97a8c17fea9ab33572c39f8fe167
**Seat:** worktree `wt-delta1116-tester` on `review/release-delta-1116-tester` at `e24838e`, its own `.venv`.
**Cross-model routing:** author family Claude / reviewer family Claude; no second family available. Fresh context.
**Mutation runner:** none wired; hand fault injection below.

### Acceptance criteria

- **#613 (D-253).** Expected: a submission board's arrivals publish without a ruling, while a lost served row, a flood under one name and a price change on served models still refuse.
  - arrivals publish: `tests/unit/test_submission_boards.py:84` (`test_a_submission_board_s_arrivals_publish`), control `:77` (refused without the table); at the cap `:88`, over it `:93`.
  - lost served row: `:99`. Flood under one name excuses one row: `:106`, unlinked `:264`. Other boards unchanged: `:113`. First artifact: `:119`.
  - median: control `:139`, computed `:145`, listed `:149`, a served-price change still trips `:156`.
  - fail closed and the table: `:163`, `:169`. Merge: `:132`. Through `refresh()`: `:176` (publishes, records `admitted`), `:194` (refuses without the table), `:276` (a refused night records `admitted`).
  - the security review's B1/M1/M2: `:222`, `:233`, `:241`, `:250`, `:259`, `:270`.
  - Real path, below.
- **#611.** Entry gone: `data/accepted-cuts.yaml` `additions: []`; `tests/unit/test_accepted_additions.py` `test_the_committed_terminal_bench_addition_is_retired` asserts `parse_accepted_additions(raw, today=2026-11-26) == {}`, so the file parses past the old `until:`. Green. The test it replaces was rewritten for the retirement, not weakened: the assertion is on an empty result, and the parse on the expiry day is kept. The other diff in that file removes only that test's old body.
- **#616.** Done when the three locks pin `opentelemetry-api==1.45.2` with hashes and nothing else: `git diff` of `requirements/{dev,ingest,serve}.lock` is 3 lines each (the pin and its two hashes). `scripts/lock_dependencies.py --check`: "4 lock(s) current"; `make deps` (pip-audit): "No known vulnerabilities found". Proven by the gate leg, not a unit test, which is right for a pin.
- **#614.** Docs only. `docs/app-store-listing.md` "Screenshots" holds the accepted size 1206 x 2622, both sets with their folders, the `bootstatus -b` and `,OS=26.5` recipe, the export and the `sips` resize. No test is owed.

### Real path

A copy of the 2026-11-12 served state (`state-1112`, copied to a fresh directory) through `APP_BUILD=proof PYTHONPATH=src .venv/bin/python -B -m app.workflows.refresh --db <copy>/advisor.db --fetch-epoch`, network on. Result: `"published": true`, `admitted_count` 13, 19 surfaces answering, `consecutive_refusals` 0, largest board change `arena_agent` 7 of 65. The record's `admitted` lists exactly the 13 names of #613's measurement on `computer-use's board`. The refused nights of 2026-11-13 to 15 would publish on this head.

### Fault injection

22 faults in `src/app/workflows/refresh.py` (string replace, `test_submission_boards.py` and `test_accepted_additions.py` run, put back; md5 of `refresh.py` equal after the last, `git status` clean): cap removed, cap strict (`<`), cap 1.0, served-subset check dropped, live-None guard dropped, linked names not subtracted, median adjustment off, median keeps the gone models, merge drops computed, merge drops the owner's list, the cycle ignores `computed`, `admitted` emptied on the refused and the published outcome, `admitted_count` 0, the status record's `admitted` emptied, `submission_surfaces` fail-closed off and its empty-set check off, names only, keys only, `model_prices` emptied, new-model filter off, empty-kept median 1.0. **22 killed, 0 survived.** One slot (a placeholder) was a no-op and is not counted.

### Test integrity

No test deleted or weakened; the one rewrite is #611's above. No skip added. The canonical fixtures are the file's own helpers; no parallel mock. No new integration, so no new contract test (Terminal-Bench's client is unchanged).

### Suite

`pytest tests -n 4`: **5633 passed, 90 skipped, 0 failed** (4m56s). The skips are the built-`advisor.db` and offline-namespace tests, as in earlier rounds. `make deps` clean; the lock check current. I did not run the swift suite (#618's flake; the range touches no `ios/` code).

### Findings

- **L5 (LOW, not filed).** An unlinked arrival's `admitted` entry is the spelling key, not the published name (`openaiinklingsmall1102rc17 on computer-use's board`). The record stays information only; it is hard to read.
- **L6 (LOW, not filed, not this range's).** `tests/unit/test_display_names.py::test_every_model_the_artifact_serves_is_named_by_this_code_as_a_product` is red against the served artifact of 2026-11-12 (`state-1112`, and the same copy after my real refresh): "served under their raw id: ['qwen3.5-4b', 'qwen3.7-flash']". It is green against the two other artifacts in this seat (the `wt614` and `wt613-security` builds). The range touches no registry or naming code, so this is the data of that served artifact, not D-253; the commit hook (`MODEL_RANKING_REQUIRE_ARTIFACT=1`) needs some artifact, and I committed with the green one. The full `-n 4` suite above ran without `advisor.db` and skipped those tests; with the `wt614` artifact the hook's offline run: 1 failed (this test, on the red artifact), 5686 passed before I swapped it, and the test file alone 23 passed on the green one.
- Standing and filed elsewhere: the enhancement security review's M3 (#620) and R3 (#621); M10, M11, M12, L1 to L4.


## Delta 2026-11-24 (#624, display names) (e24838e..9ce8ede)

**Range:** `e24838e..9ce8ede` (`fix/issue-624-qwen-display-names`, draft PR #626; the commits between `e24838e` and `main`'s `5122246` are review and docs only). **Independent:** yes (`seat: independent`); I wrote none of it.
**Verdict: PASS**, 0 BLOCKING, 0 new findings above LOW. I added no test, so the reviewed head is the branch tip.
Reviewed head (full): 9ce8ede587141e88f48c1bb15411da8ccb49123f
**Seat:** worktree `agent-ab377f64fc31de3df` at `9ce8ede` (fast-forwarded from `5122246`), its own `.venv`; the hosted artifact of 2026-11-24 (nightly run 45333569828) copied in as `advisor.db`, the original never written.
**Cross-model routing:** author family Claude / reviewer family Claude; no second family available. Fresh context.
**Mutation runner:** none wired; hand fault injection below.

### Acceptance criterion (#624)

Every model the hosted artifact serves has a product display name, never its raw id or a lower-case spelling of it.
- `tests/unit/test_display_names.py:125` (`test_every_model_the_artifact_serves_is_named_by_this_code_as_a_product`): at `e24838e` RED on the 2026-11-24 artifact (`served under their raw id: ['qwen3.5-4b', 'qwen3.7-flash']`); GREEN at `9ce8ede`.
- The two new parametrised tests: `:239` (`EPOCH_IDS_ON_2026_11_24`, `:201`, 3 spellings) and `:245` (`LOWER_CASE_ON_2026_11_24`, `:211`, 7 spellings). Each expected name is a literal in the test, not read from the table, so the tests are not mirrors.

### Red to green

- `edbe015` touches only `tests/unit/test_display_names.py` (+17): at its commit 4 failed, 22 passed: the artifact test and the three Epoch Qwen spellings, for the reported reason (raw id).
- `8509449` touches only `tests/unit/test_display_names.py` (+20): at its commit 11 failed (the 4 above and the 7 lower-case spellings), e.g. `assert 'muse-ember-1.0' == 'Muse Ember 1.0'`.
- `d8f80c8` (the fix, `src/app/workflows/registry.py:764-774` and `ios/ModelRanking/Engine/ModelFamilies.swift:10`) and `9ce8ede`: `test_display_names.py` 33 passed at both.

### Suite

`MODEL_RANKING_REQUIRE_ARTIFACT=1 MODEL_RANKING_REQUIRE_OFFLINE=1 sandbox-exec -f scripts/offline.sb pytest -n auto` on the hosted artifact at `9ce8ede`: **5697 passed, 36 skipped, 0 failed** (7m39s), coverage 93.21%. Every `@pytest.mark.artifact` module (`test_why_facts.py:25`, `test_unavailable_after_boot.py:31`, `test_floor_rule.py:37`, `test_display_names.py:125`) ran and passed; none is among the 36 skips (the skips are the contract tests needing `RUN_CONTRACT_TESTS=1` and the Epoch bundle tests needing `EPOCH_DATA_DIR`). Nothing red on the hosted artifact outside this range. `make swift-test`: 732 tests PASS, each named in `ios/EngineTests/test-manifest.txt`; the one-thread pool leg 7 of 7.

### Test integrity

`git diff e24838e 9ce8ede -- tests`: 37 lines added, none removed. No assertion, fixture or skip changed. `SPELLED_AS_THEIR_ID` (`test_display_names.py:34`) is untouched. No new integration, no new mock, no contract test owed.

### Names against the artifact's `scores.raw_name`

Sensible: `qwen3.5-4b_none` to Qwen3.5 4B, `qwen3.7-flash(_none)` to Qwen3.7 Flash, `doubao-seed-2.{0-lite-260428,1-pro-260628,1-turbo-260628}_high` to Doubao Seed 2.x Lite/Pro/Turbo (date in brackets), `openrouter/fireworks/ember-1` to Ember 1, `gpt-5.3-codex_high` to GPT-5.3 Codex, `meta/muse-ember-1.0` and `muse-ember-1.0_max` to Muse Ember 1.0, `openrouter/nvidia/nemotron-3.5-super-vl` to Nemotron 3.5 Super VL. I ran `derive_identity` on each spelling: the ids are the nine table keys. `ModelFamilies.swift` equals the generator: `tests/unit/test_model_families.py:37` (byte for byte) and `:23` pass; `ember` is the only word added, and it occurs in no other Swift file, so no Swift test reads it.

### Fault injection

2 faults, one atomic sequence each: (1) `"ember1": "Ember 1"` changed to `"Ember 2"`: `test_display_names.py::test_a_board_that_gives_only_a_lower_case_id_is_named_by_the_table[openrouter/fireworks/ember-1-Ember 1]` RED (killed); (2) `ember` is covered by `test_model_families.py:37` (not injected: a family word dropped from the Swift file is a byte difference). My revert of (1) first left one run of spaces short in a comment; I restored it by a string replace and `md5` of `registry.py` equals the pre-injection hash (`3dada461a5df0206094d99ba02694533`), `git status` clean. No fault stayed green.

### Findings

- **L7 (LOW, not filed).** The table is an enumeration the artifact test keeps current only after a night serves a new raw id; the next new model will turn the artifact test red the same way (as L6 of the 2026-11-16 delta said). That is the test working, not a defect of this range. L6 is closed by this range.
- **L8 (LOW, environment, not this range's).** In a worktree under `.claude/worktrees/`, `make check-fast`'s conformance leg fails 2 tests (`conformance/test-bash-guard.py`, 4 wrong verdicts, and `test-hook-claims.py`), because the Bash guard refuses on the path containing `.claude/`. The code under review does not touch either; the same legs run in the owner's checkout.
- Standing and filed elsewhere: the run-1102 round's M1; the enhancement security review's M3 (#620) and R3 (#621); M10, M11, M12, L1 to L5.

## Delta 2026-11-25 (#623, INV-52 and INV-54) (9ce8ede..cef08d1)

**Range:** `9ce8ede..cef08d1` (`fix/issue-623-inv-52-54-exceptions`; `main`'s #626 and #628 in between are docs and review files only). The only non-doc file in the range is `tests/unit/test_security_invariants.py` (+18). **Independent:** yes (`seat: independent`); I wrote none of it.
**Verdict: PASS**, 0 BLOCKING, 0 new findings above LOW. I added no test, so the reviewed head is the branch tip.
Reviewed head (full): cef08d14da6b1ab6b91efa913038d9514a6da740
**Seat:** worktree `tester-wt-1125` (branch `review/tester-delta-1125`) at `cef08d1`, read-only use of the owner's venv as interpreter.
**Cross-model routing:** author family Claude / reviewer family Claude; no second family available. Fresh context.
**Mutation runner:** none wired; hand fault injection below.

### Acceptance criterion (#623)

Each of INV-52 and INV-54 names its exception (D-251, D-253) and cites its tests.
- `tests/unit/test_security_invariants.py:742` (`test_the_growth_guard_rows_name_their_exceptions`, table `GROWTH_EXCEPTIONS` at `:733`): for both rows, `D-251`, `D-253` and the two test files must appear in the row. GREEN at `35b41e2` and `cef08d1`.
- The prose is true against the code. INV-52: the `additions:` entry of `data/accepted-cuts.yaml` is `parse_accepted_additions` / `added` (`src/app/workflows/refresh.py:514`, `:560`); the computed arrivals exist only on a board `SUBMISSION_BOARDS` names (`:237`, `submission_surfaces` `:616`), "only while every served row is kept" is `served <= now` (`arrivals`, `:645`), "at most half" is `MAX_SUBMISSION_GAIN = 0.5` (`:248`, `:653`), "neither excuses a loss" is `added` never touching served rows and taking arrivals out of the loss counts (docstring `:562-575`, D-253 clause 2). INV-54: "one row a name", "a linked name never excusing an unlinked twin" (`:589-590`) and "no arrivals on a board not named or past half new" all match `added`/`arrivals` and D-253 clause 2. The ADR text (`docs/decisions.md:7064-7091`) says the same.
- Each newly cited test, read: `test_accepted_additions.py:83` (a name no addition lists still counts: 6 of 18 refused), `:344` (M25: listed arrivals do not hide a 7 of 12 loss), `:78` (additions on one board excuse nothing on another), `:109` (a listed name already served or lost changes nothing: 3 of 12 loss refused); `test_submission_boards.py:99` (a lost served row turns the computed arrivals off), `:156` (a price change on the served models still trips beside arrivals), `:93` (over half new judged as before), `:106` (a flood under one new name excuses one row), `:113` (a board not named is judged as before), `:222` (a linked name does not excuse an unlinked twin). Each asserts on the refusal reason with literal counts, so each proves the sentence it is cited under.

### Red to green

- `15e015f` touches only `tests/unit/test_security_invariants.py` (+18): at its commit `1 failed, 16 passed`; the one failure is `test_the_growth_guard_rows_name_their_exceptions`, the reported reason (rows lack the exception words).
- `35b41e2` (the fix, `docs/security-invariants.md` rows INV-52 and INV-54): `test_security_invariants.py` 17 passed. `tests/unit/test_security_invariants.py tests/unit/test_submission_boards.py tests/unit/test_accepted_additions.py` together: **86 passed**. The existing gate (`test_the_list_holds_together`) reads every new citation as an existing declared test, so a wrong name would be red there.

### Test integrity

`git diff 9ce8ede cef08d1 -- tests`: 18 lines added, none removed or changed; nothing skipped, weakened or deleted. No new integration, no mock, no contract test owed. A full-suite run was not repeated: the range changes no `src/`.

### Fault injection

Three faults, each one atomic sequence, `md5` of `docs/security-invariants.md` equal to the pre-injection hash after each revert and `git status` clean afterwards:
1. A cited name broken (`test_an_addition_never_excuses_a_loss` to `..._lossX`): `test_the_list_holds_together` RED (killed).
2. Before it, the two `test_submission_boards.py` citations removed from INV-52: `test_the_growth_guard_rows_name_their_exceptions` RED (killed).
3. `D-253` dropped from INV-54's Source cell only: suite stays GREEN (17 passed). It stays green because the same row's Invariant cell also says "D-253"; the test reads the whole row. See L9.

My first restore of fault 2 put the removed text after the row's closing pipe and broke the row; I rewrote the row by exact string replace, and `git diff` against `HEAD` was empty (md5 equal to the committed file) before I ran anything further.

### Findings

- **L9 (LOW, not filed).** `test_the_growth_guard_rows_name_their_exceptions` reads the whole row, not the Source cell, so the `D-251; D-253 (#623)` entry in Source can be dropped while the test stays green (the prose names both ADRs in the Invariant cell). The criterion ("names its exception and cites its tests") is met; the Source column is a convention the test does not hold. Not worth a gate on its own.
- **L10 (LOW, not filed).** The test hard-codes the same four words for INV-52 and INV-54, so a future third growth guard row needs its entry added by hand. A named enumeration with its reason in the comment (`GROWTH_EXCEPTIONS`, `:731`); acceptable under AGENTS.md 3.5.
- Standing and filed elsewhere: L7, L8 of the 2026-11-24 delta; the run-1102 round's M1; M3 (#620) and R3 (#621); M10, M11, M12, L1 to L5.


## Delta 2026-11-25b (#612, TB 4.0 null model_name) (cef08d1..8930261)

**Range:** `cef08d1..8930261` (`fix/issue-612-tb4-null-model-name`; `main`'s #630 past `cef08d1` is records only). Code: `src/app/clients/terminalbench.py` (+3), `tests/unit/test_terminalbench_4.py` (+29), `tests/integration/test_scores_contract.py` (+11 -2). **Independent:** yes (`seat: independent`); I wrote none of it.
**Verdict: PASS**, 0 BLOCKING, 0 findings above LOW. I added one test (`7f9a650`), so the reviewed head is that commit, one test commit over the tip `8930261`.
Reviewed head (full): 7f9a650647fb98e1bb722bd641901a3abc85ba83
**Seat:** worktree `tester-wt-612` (branch `review/tester-delta-612`), the owner's venv as interpreter with `PYTHONPATH=src`; `app.__file__` resolves into the worktree.
**Cross-model routing:** author family Claude / reviewer family Claude; no second family available. Fresh context.
**Mutation runner:** none wired; hand fault injection below.

### Acceptance criterion (#612)

"The parser falls back to `metadata.model_display.label` when `source_filter.model_name` is null, and only then; the live contract job is no longer red for this file."
- The fallback: `src/app/clients/terminalbench.py:104-106` (`if model is None:` then the label of `about["model_display"]` when that is a dict). Proof: `tests/unit/test_terminalbench_4.py:96` (`test_a_submission_without_a_model_name_is_named_by_its_display_label`: the row is named `DeepSeek V4.1 Flash 1017`, score 40.0, harness `claude-code`, effort `max`, date `2026-10-31`, `skipped == 0`, and the other file's `model_name` still wins).
- "Only then": `:114` (`test_a_submission_with_no_model_name_and_no_usable_label_is_still_skipped`, six displays: None, `{}`, label None, label blank, label an int, a string where a dict belongs; each skipped 1) and, mine, `test_a_blank_model_name_is_not_replaced_by_the_display_label` (`""` and `"  "` are skipped, not renamed).
- The live contract: `RUN_CONTRACT_TESTS=1 pytest -n0 --no-cov tests/integration/test_scores_contract.py -k terminalbench` run live: **1 passed** (32.8 s).

### Red to green

- At `1ec3a78`'s source (the pre-fix `_row`, in a scratch copy of the tree so `pyproject`'s `pythonpath` could not pick the fixed file) with the new tests: **1 failed, 29 passed**; the failure is `test_a_submission_without_a_model_name_is_named_by_its_display_label`, `assert skipped == 0` got 1, the reported reason (#612 "skipped: 1"). The six "still skipped" cases pass on both sides by design: they are guards for the fallback's limits, not a repro.
- At `c08eeb2`/`8930261`: `test_terminalbench_4.py` green; with `test_display_names.py` and `test_submission_boards.py`: **89 passed**. With my test: `test_terminalbench_4.py` 32 passed.
- Replay on the recorded 2026-11-25 listing (`tb4-raw-2026-11-25.json`): **53 rows, skipped 22** (1 was the null file, now a row; 21 are a model's weaker rerun, which the board drops by design). The row: `DeepSeek V4.1 Flash 1017`, 40.0, `claude-code`, `max`.

### The contract assertion change: a correct narrowing, not a weakening

The old `skipped == 0` was wrong beyond #612: `skipped` also counts a model's weaker rerun (`test_two_runs_of_one_model_agent_and_effort_keep_the_better`, skipped 1), and the listing now holds 21 of them, so the old assertion could not be green on today's data whatever the parser did. The new one parses each file alone (`parse_terminalbench_4(json.dumps([entry]))`): alone a file has no rerun to lose to, so `skipped` there counts exactly what the old assertion meant, a file the parser cannot read (null name with no label, a bad accuracy, an effort off the schema, a shape change). It still asserts `len(rows) >= 10` and the score range on the whole listing, and still fails with the file names (`unread`). What it no longer sees is the count of dropped reruns, which is design, not drift. The cost is one parse per file (53 parses; the live run took 32.8 s mostly fetching). I judge it equal in strength to the intent and stronger than the old one in being able to pass.

### Night's effect (D-253)

- `derive_identity("DeepSeek V4.1 Flash 1017")` gives `deepseek-v4.1-flash1017`. The registry copy `advisor.db` already holds that model with the product name `DeepSeek V4.1 Flash 1017` (provider DeepSeek), served from other sources, so the row links to an existing model with a display name; no new alias, no unlinked row.
- The guard: `terminalbench_4` is named in `SUBMISSION_BOARDS` (`src/app/workflows/refresh.py:237`). The change adds one linked row and removes none, so `served <= now` holds, and the new rows are 1 of about 54, far under `MAX_SUBMISSION_GAIN = 0.5` (`:248`); `arrivals` (`:629-660`) then excuses the model's name, so the night is not refused for a board that grew by one. I did not replay a whole refresh: the local `advisor.db` holds only 21 `terminalbench_4` rows (older than the served artifact), so a replay would test the wrong baseline; this is reasoning from the code, stated as such.

### Test integrity

`git diff cef08d1 8930261 -- tests`: three files, additions only, plus the one changed assertion judged above. Nothing skipped, weakened or deleted; no mock added (the file's `respx` and `_submission`/`_raw` builders are the module's own). No new integration, so no new contract test owed; the existing live one is the contract for this parser.

### Fault injection

Three faults on `_row`, each as one sequence (inject, run `test_terminalbench_4.py`, restore by exact string replace), and `md5` equal to the pre-injection hash after the last restore (`d9beab20160f5683467078c421e16694`, equal to `git show 8930261:` of the file; `git status` clean afterwards):
1. The fallback off (`if False:`): **RED** (1 failed), killed.
2. The fallback no-op'd (`if model is None and False:`): **RED** (1 failed), killed.
3. The fallback widened to a blank name (`if not model:`): **stayed GREEN (30 passed)**. That is the hole: "and only then" for a `""` model_name had no test. I wrote `test_a_blank_model_name_is_not_replaced_by_the_display_label` (`""` and `"  "`); under the same fault it is now **RED** (1 failed: the `""` case; `"  "` is still skipped by the strip, so it is a control), green on the fix (32 passed).

My first script restored the file wrongly (it truncated the file before reading it back); I rewrote the file from `git show 8930261:` and compared the `md5` to the committed blob before anything else ran.

### Findings

- **L11 (LOW, closed by my test).** `model_name` `""` was not covered against the label fallback (fault 3 stayed green). Closed by `7f9a650`.
- **L12 (LOW, not filed).** The fallback fires on a missing `model_name` key as well as a null (`run.get`), which the issue's wording ("null") does not separate; the two are the same to a reader of the file and the missing key is covered by no test of its own. Behaviour is right; I did not add a third test.
- **L13 (LOW, not filed).** The row is named by the display label, a presentation string (`DeepSeek V4.1 Flash 1017`), not the repository's `provider/model` spelling the other files use; it resolves here only because the registry already knows the spelling. A label that no alias derives would arrive as an unlinked row and be judged by the same guard (D-253 counts unlinked keys), so nothing is published wrongly, but the board could miss it until an alias exists.
- Standing and filed elsewhere: L9, L10 of the previous delta; L7, L8 of the 2026-11-24 delta; the run-1102 round's M1; M3 (#620) and R3 (#621); M10, M11, M12, L1 to L5.

### Tests added this review

- `tests/unit/test_terminalbench_4.py` `test_a_blank_model_name_is_not_replaced_by_the_display_label` (commit `7f9a650`), proves "and only then" of #612 against a blank `model_name`.


## Delta 2026-11-26 (#633, D-256 plan table frozen) (7f9a650..352b994)

**Range:** `7f9a650..352b994` (`fix/issue-633-table-frozen`, three commits on `bc15177`: `ea2e81e` the ADR alone, `79825e6` the red test, `352b994` the fix; `main`'s #632 (`bc15177`) is records only past `7f9a650`). Code: `src/app/workflows/plans.py` (+31 -5), `rosters.py` (+10 -2), `schema.py` (+3 -1), `recommend.py` (+11), `data/plans.yaml` and `data/rosters.yaml` (+1 each), `tests/unit/test_plans_frozen.py` (+135). **Independent:** yes (`seat: independent`); I wrote none of it.
**Verdict: PASS**, 0 BLOCKING, 0 findings above LOW. I added one test commit (`683cfc1`), so the reviewed head is that commit, one test commit over the branch tip `352b994`.
Reviewed head (full): 683cfc132ff8b2030dde378649e4e4040290f0e3
**Seat:** worktree `seat-633t-tester` (branch `review/633-table-frozen-tester`), the owner's venv as interpreter with `PYTHONPATH=src`; `app.__file__` resolves into the worktree (`.../seat-633t-tester/src/app/__init__.py`).
**Cross-model routing:** author family Claude / reviewer family Claude; no second family available. Fresh context.
**Mutation runner:** none wired; hand fault injection below.

### Acceptance criteria (D-256)

1. Frozen table warns and exits 0, for both CLIs. Code: `plans.py:323-336` (the branch at `:329`) (`frozen = parse_plans_doc(raw).frozen`, then the `FROZEN on` print and `return 0` before any `STALE:` line), `rosters.py:215-227` (the branch at `:221`) (the same). Proof: `tests/unit/test_plans_frozen.py:67` `test_a_frozen_table_warns_and_passes_its_staleness_check` (both modules; exit 0 with `--today 2030-01-01`, `FROZEN on 2026-11-25` and `D-256` in stdout, no `STALE:`), and `:90` `test_the_shipped_plan_and_roster_files_are_frozen` (the real `data/plans.yaml:65` and `data/rosters.yaml:37`, `frozen: 2026-11-25`). GREEN.
2. A table without the flag is checked as before. `:77` `test_a_table_that_is_not_frozen_still_fails_when_stale` (both; exit 1). The existing `test_plans_staleness.py::test_cli_exit_codes_through_real_entrypoint` is unchanged and green. GREEN.
3. A malformed flag is refused with exit 2. `frozen_on` at `plans.py:45-57`; `main` catches `SourceError` and returns 2. Proof: `:84` `test_a_frozen_value_that_is_not_a_date_is_refused` (`soon`, `'2026-13-01'`, `true`, `20261125`, `''`; both modules; 10 cases, all exit 2). GREEN.
4. `.github/workflows/**` untouched: `git diff bc15177 352b994 --stat -- .github` is empty. (`contract-tests.yml:89` still runs the plans check; with the flag it now exits 0, which is the point.)
5. `recommend --subscription`. Code: `recommend.py:752-759` (`_say_if_plans_frozen`, called at `:794` only inside `if args.subscription:`, before `recommend_subscription`), to `sys.stderr`. Proof: `:105` the first stderr line is exactly `plan data frozen on 2026-11-25, not current (D-256)`; `:112` an unfrozen table prints none; `:118` a model answer (no `--subscription`) prints none; `:124` a database whose `plan_config` has the column dropped still answers (exit 0 or 1, no line); and mine, `:138` `test_the_frozen_line_stays_off_stdout_so_the_json_still_parses` (stdout has no `frozen`, and `json.loads(stdout)` is a dict). The stdout-parses half of the criterion had no test; I checked it by hand first (exit 1 with a JSON error payload, line on stderr) and then added the test. GREEN.

### Red to green

At `bc15177`'s source (a scratch export of that tree, with `data/plans.yaml`, `data/rosters.yaml` and the new test copied in, so `pyproject`'s `pythonpath` could not pick the fixed files): **15 failed, 5 passed**. The 15: both frozen-warns tests (the old CLI returns 1 on a stale table), all ten malformed-flag cases (the old parser ignores the key, so exit 1, not 2), both shipped-file tests and the subscription line (`IndexError`: stderr empty). The 5 that pass are the controls by design (not-frozen still fails x2, no line when unfrozen, no line on a model answer, the old-database case). At `352b994`: **20 passed**; at `683cfc1`: **21 passed**.

### Suite

- `tests/unit` (the whole directory, `-n6 --no-cov`, at `683cfc1`'s source): **5717 passed, 9 skipped** (the skips are owner-fetched bundles and the network-namespace test, all named in the output). I did not run `tests/integration` (live contract tests need `RUN_CONTRACT_TESTS`); the first, full run was stopped for its length and replaced by this one plus the targeted set below.
- Targeted, at `352b994`: `test_schema`, `test_plans_ingest`, `test_roster_window`, `test_subscribe`, `test_public_artifact`, `test_effort`, `test_media_surfaces`, `test_plans_frozen`: **164 passed, 1 skipped**.
- Lint: `ruff check` on the test file is clean. `black --check` would reformat the red test file `79825e6` (long parametrize lines, 100-column limit); it is the author's file and `black` is not part of the gate I was asked to prove (L14).

### Test integrity

`git diff bc15177 352b994 -- tests`: one new file only (`test_plans_frozen.py`), nothing else touched. Nothing skipped, weakened or deleted. No mock added (the file builds its database through `ingest_plans` and the real `recommend.main`). No new integration, so no contract test owed.

### The migration and the old database

- `frozen_on` is in `_MIGRATIONS` (`schema.py:180`) and in the DDL (`:100`). On a hand-built old `plan_config` (four columns): `connect()` migrated it to `[..., roster_staleness_days, frozen_on]` and kept the row (`(1, 30, 10.0, 25.0, None, None)`).
- `open_readonly` runs no migration and left the old table at four columns, as expected. `_say_if_plans_frozen` (`recommend.py:753-759`) asks `PRAGMA table_info(plan_config)` for `frozen_on` first and returns silently when it is absent, so the read-only CLI does not break on an old database; `test_a_database_built_before_the_freeze_still_answers` pins that.
- `schema.py:379` (`for table, column, _ in _MIGRATIONS`, the migrated-column check) passes with the new row (`test_schema.py` green).

### The night and the public artifact

- `public.py` does not carry plans: it deletes `plan_models` and `plans` (`public.py:45-46`) and never names `plan_config`; `test_public_artifact.py` is green. `plan_config` therefore reaches `/v1` neither with the old shape nor the new column.
- Every reader of `plan_config` in `src` names its columns: `subscribe.py:158` (`cap_dusuk, cap_orta`), `subscribe.py:320` (`SELECT 1`), `rosters.py:143` (an `UPDATE`), `:250` and `schema.py:360` (`roster_staleness_days`), `recommend.py:756` (`frozen_on`). None uses `SELECT *` or a column count. The tests that read it (`test_roster_window.py:143` and others) also name columns, and `test_effort.py:102` inserts four named columns, which still works because `frozen_on` is nullable.
- The night's refresh builds the live database with `connect()`, so it migrates and `ingest_plans` writes `frozen_on` (`plans.py:204-206`); writing the date is by `INSERT OR REPLACE`, so a later unfreeze (the key removed) writes NULL.

### `frozen_on()` edge cases (run by hand)

A YAML date: `2026-11-25`. A quoted valid date: `2026-11-25`. Absent: `None`. A datetime (`frozen: 2026-11-25 10:00:00`, which YAML loads as `datetime`): refused. `null` (`frozen:` with no value): refused. A string with surrounding blanks or a trailing newline: refused. All refusals are `SourceError`, exit 2 on the CLI. Two of these are strict by choice and untested (L15).

### Fault injection

Each as one sequence (inject by exact string replace, run `test_plans_frozen.py`, restore by exact string replace). After the last restore the `md5` of `plans.py`, `recommend.py` and `rosters.py` equalled the pre-injection hashes (`2cb3389c7546a0b98c005560bcc4bc50`, `f091ebe98fcbd88d611345ebbd2e1b5d`, `1f079e1cada8a2299dd206765c946ca8`) and `git status` was clean.
1. The plans CLI ignores the flag (`if frozen is not None:` to `if False:`): **RED** (2 failed), killed.
2. The rosters CLI ignores the flag: **RED** (2 failed), killed.
3. The stderr print dropped (`pass` in its place): **RED** (1 failed), killed.
4. The print moved to stdout (mine, after adding the stdout test): **RED** (2 failed: the stderr test and the stdout test), killed.
5. A non-date accepted (`return str(value)` before the `raise`): **RED** (10 failed), killed.
6. An impossible date string accepted (`except ValueError: return value`): **RED** (2 failed: `'2026-13-01'` in both modules), killed.
7. `ingest_plans` writes NULL instead of the date: **RED** (1 failed), killed.

Nothing stayed green.

### Night's effect

None to a deploy path: the change adds one nullable column, one stderr line on a CLI the app does not call (`recommend --subscription` is the CLI's own mode), and two yaml keys. `/v1`, the artifact and the refresh read nothing the change altered. The weekly `contract-tests.yml` plans check now exits 0 while frozen (criterion 1), so it stops being red for a stale table, which is the reported symptom.

### Findings

- **L14 (LOW, not filed).** `black --check` would reformat `tests/unit/test_plans_frozen.py` (the author's long parametrize lines, 100-column limit); `ruff` is clean. Does not affect behaviour.
- **L15 (LOW, not filed).** `frozen_on` refuses `null`, a datetime and a padded string, and no test covers those three (the five malformed cases are `soon`, an impossible date, `true`, `20261125`, `''`). Behaviour is right and strict; it means an owner who blanks the value (`frozen:`) to unfreeze gets exit 2 until the key is removed, which the ADR's wording should be read as ("remove the key").
- **L16 (LOW, not filed).** The three CLI/ingest paths each call `parse_*` before `check_*staleness`, so a doc is parsed twice per CLI run. Cost nil; noted only.
- Standing and filed elsewhere: L11 to L13 of the previous delta; L9, L10 earlier; M3 (#620) and R3 (#621); M10, M11, M12, L1 to L5.

### Tests added this review

- `tests/unit/test_plans_frozen.py:138` `test_the_frozen_line_stays_off_stdout_so_the_json_still_parses` (commit `683cfc1`), proves D-256 criterion 5's "its stdout JSON still parses".


## Delta 2026-11-26b (#639, D-257 lighter process) (683cfc1..10fe73e41f10bc78c8296c1494d499198a21bc3a)

**Range:** `683cfc1..dcea4bc` (`enhancement/issue-639-process-light`, PR #640: red tests `2a22cbc`, `b4c6c5f`, then `99a9cb5`, `e4af737`, `dcea4bc`), plus my one test commit on top. Code: `scripts/deploy_gate.py` (+88), `scripts/wave_check.py` (+42), `scripts/pr_check.py` (+29), `scripts/brief_fields.py` (docstring), `docs/project-brief.md` (the `Security-invariant tests:` line); rules text and records otherwise.
**Verdict: PASS**, 0 BLOCKING, 0 findings above LOW. I added one test file, so the reviewed head is that commit (`10fe73e`), one test commit over the branch tip `dcea4bc`.
**Independent:** yes
**Seat:** worktree `seat-639-tester` (branch `review/639-process-light-tester`), its own `.venv`; `advisor.db` copied read-only from the owner's checkout (gitignored) because `make test` sets `MODEL_RANKING_REQUIRE_ARTIFACT=1` and a fresh worktree has none (the first `check-fast` there failed on exactly that, W-108, not on code).
**Cross-model routing:** author family Claude / reviewer family Claude; no second family available. Fresh context.
**Mutation runner:** none wired; hand fault injection below.

### Acceptance criteria (D-257, the two code-bearing clauses)

Clause 2, the deploy gate (a test re-opens no verdict unless the register cites it; derived at the tree and every protected base, union; empty or unreadable register fails closed; the register is code; `.language-allow` and `.skill-refs-allow` are records; the glob form keeps its meaning; `src/` and `scripts/` stay code):
- Derivation: `deploy_gate.py:272-310` (`REGISTER_CITE`, `register_tests`, `expand_invariants`). Proof: `tests/unit/test_deploy_gate_d257.py:45` (only cited test files come out), `:50` (the register expands to itself and its citations).
- Fail closed: `expand_invariants` returns None on no citation (`:297`). Proof: `:56` (both "cites no test" and "unreadable"), `:137` (through the real `--check` entry point: a register citing no test, none at base, and the line only in the change each leave a test change refused).
- A test the register does not cite is a record; a cited one, the register, policy tests, `src/`, `scripts/` stay code: `change_class` `:376-386`. Proof: `:62`, `:68`, and `:113` (through `--check`, CI red, an uncited test change passes; `:120` a cited one is refused).
- A change can add a citation, never drop one: `policy_invariant_tests` `:325-346`, union over tree and bases. Proof: `:127` (the register edited to cite nothing, the formerly cited test changed: refused).
- Allow-lists are records: `CHECK_ALLOW_LISTS` `:187`, `is_deploy_record`. Proof: `:81` (both names, with and without the line).
- Glob form keeps v7.3 meaning, `conformance/` stays test-and-CI: `:72`.
- Takes effect only when main's brief has the line: `:137` case `line-only-in-the-change`; `policy_invariant_tests` returns None unless the tree's brief and every base's carry the line.

Clause 4, `later` needs a row of `docs/later.md`:
- Grammar: `wave_check.py:82-117` (`DISPOSITION`, `LATER`, `later_rows`, `later_keys`, `later_problem`). Proof: `tests/unit/test_findings_later.py:43` (`later` is a disposition, `laterally` is not), `:49` (first cells are the keys).
- `pr_check findings`, through the real entry point: `pr_check.py:205-215`. Proof: `test_findings_later.py:94` (row present, PASS), `:101` (no file, no row: FAIL naming the id and the file).
- `wave_check.main`'s branch (`wave_check.py:1364`) has no end-to-end test; see L18.

### The real register resolves

`register_tests(docs/security-invariants.md)` yields 68 test files (tests/, ios/, conformance/); every one exists in the tree (`Path.is_file()` for all 68). The bare spellings left in prose (`test_router_hints.py`, `test_ios_client_contract.py`, `test_readonly_uri.py`, `test_board_standings.py::...`) each also appear once with the full path, so nothing the register relies on is missed. `docs/project-brief.md:112` carries the line; main's brief does not yet, so nothing changes until it merges (as the ADR says).

### Edge cases (run by hand, then pinned)

- A citation with `::test_name`, with a class path (`::TestC::test_d`), or with `:12`: the file is yielded once, no suffix.
- A directory citation (`tests/`), a `make` target, a bare file name: not yielded.
- `tests/../../etc/x.py` in a register is yielded as a path (harmless: it only makes that spelling "code"; L19). A leading `/abs/...` is not (the regex needs `tests|ios|conformance` first).
- `_tree_file`: a symlinked register, a `../` path and an absolute path each return None (the register is then "unreadable" and fails closed). Pinned by my test below.
- A non-existent cited test: yielded (it only widens "code"); no failure, no gate hole.
- The brief line present only in the change: ignored (`:137`).
- No protected base at all: `_policy` returns None, the gate falls back to "every test is code" (fail closed).

### Suite

- `tests/unit/test_deploy_gate_d257.py` and `tests/unit/test_findings_later.py`: **29 passed** (22 s); with my file: **33 passed**.
- The other `test_deploy_gate_*.py` files were started serially and ran over the seat's patience; the ones that touch the changed code path (`_573`, `_731_tester`, `_base_policy`, `_509`, `_517`, `_dispatch`) are exercised by `make check-fast` below.
- `make check-fast`: **PASS** in 782.9 s at the test commit's tree (lint, typecheck, swift-test 176 s, records, client-decls, test: all PASS). The first run in the fresh worktree failed the `test` leg only because `advisor.db` was absent (W-108), not on any assertion.

### Fault injection

Each as one sequence (inject by exact string replace, run the two new files, restore by exact string replace, compare `md5` to the pre-injection hash; every file restored byte-identical, `git status` clean afterwards).
1. `expand_invariants` returns `[]` instead of None on an uncited register: **RED**, killed.
2. The base's empty derivation no longer fails closed (`if False:`): **RED** (1 failed of 22), killed.
3. `change_class` treats a cited test as record (the first branch off): **RED**, killed.
4a. `REGISTER_CITE` drops `ios/`: **RED**, killed.
4b. `REGISTER_CITE` drops `conformance/`: **stayed GREEN** (29 passed). Closed by `test_a_register_citing_a_conformance_test_makes_it_code`.
5. The `len(bases) != len(policies)` guard dropped: stayed green; **equivalent**, `_policy` builds `policies` from `bases` one for one (`deploy_gate.py:417`), so the lengths cannot differ, and with no base `_policy` is None.
6. `_tree_file` follows a symlink: **stayed GREEN**. Closed by `test_the_tree_reader_refuses_a_symlink_a_parent_path_and_an_absolute_path`.
7. `_tree_file` accepts `..` and absolute paths: **stayed GREEN**. Same test.
8. A derived, uncited test class is `test-and-ci` again: **RED**, killed.
9. `.skill-refs-allow` dropped from `CHECK_ALLOW_LISTS`: **RED**, killed.
10. Tree/base fail-closed inverted (`not at_base`): **RED**, killed.
11. `later_problem` always None: **RED**, killed.
12. `pr_check` reads `docs/later.md` from the working tree instead of the range's end: **stayed GREEN** (the red test's file is committed, so tree and range end agree). Closed by `test_a_later_row_only_in_the_working_tree_does_not_answer_a_finding` (untracked row, FAIL expected).
13. `wave_check.main`'s `later` branch removed: **stayed GREEN**; the branch is only reachable through a full checklist run, which no test drives (L18). The helpers it calls are now pinned by `test_wave_check_reads_the_later_file_of_the_working_tree`.

After my tests, faults 4b, 6, 7, 12 are RED; 13 and the equivalent 5 remain.

### Test integrity

`git diff 683cfc1..dcea4bc -- tests`: two new files only; nothing deleted, skipped or weakened. Both tests drive the real gate or `pr_check.py` as a subprocess through a throwaway git repository; the `gh` double is the file's own shell stub (the same pattern as `test_deploy_gate_731_tester`), not a new mock of an integration. `black --check` would reformat the author's two files and mine (project line length 100 against their longer lines; `ruff` is clean), as in L14.

### Findings

- **L17 (LOW, closed by my tests).** Faults 4b, 6, 7 and 12 stayed green: `conformance/` citations, the symlink and parent-path refusals of `_tree_file`, and the range-end read of `later.md` were unpinned. Closed in the test commit named below.
- **L18 (LOW, not filed; a row for `docs/later.md` if the owner wants it).** `wave_check.main`'s `later` branch (`wave_check.py:1364`) has no end-to-end test (fault 13 survives); heavy mode only, and no wave runs in this project's light mode. Not user-visible.
- **L19 (LOW, not filed).** `REGISTER_CITE` accepts a path with `..` inside (`tests/../../etc/x.py`). It can only add a spelling to the "code" list, never remove one, so it cannot open the gate; it is noted for the day someone reads the derived list as a set of real files.
- Standing and filed elsewhere: L14 to L16 of the previous delta; L11 to L13; L9, L10; M3 (#620) and R3 (#621); M10, M11, M12, L1 to L5. Clause 4 makes none of these a user-visible finding.

### Tests added this review

- `tests/unit/test_deploy_gate_d257_tester.py` (commit `10fe73e`): `test_a_register_citing_a_conformance_test_makes_it_code`, `test_the_tree_reader_refuses_a_symlink_a_parent_path_and_an_absolute_path`, `test_a_later_row_only_in_the_working_tree_does_not_answer_a_finding`, `test_wave_check_reads_the_later_file_of_the_working_tree`. Each is RED against its injected fault above and GREEN on `dcea4bc`'s source.

## Delta 2026-11-26c (#639, Security fixes) (4a6b9b4..81c5894)

**Range:** `4a6b9b4..7387efc` (the Security verdict merged as `02f8743`; `81b680c` red tests, `3696a97` fix for M30-M32, `564de79` red test, `7387efc` fix for M31b), plus my one test commit `81c5894`. Code: `scripts/deploy_gate.py` (+61), `scripts/wave_check.py` (+14).
**Verdict: PASS**, 0 BLOCKING, nothing above LOW. Reviewed head: 81c5894936c1d76ed6818285a5b2160bbddbd28c
**Independent:** yes
**Seat:** `seat-639-tester`, fast-forwarded to `7387efc`. **Cross-model routing:** Claude / Claude; no second family. **Mutation runner:** none; hand fault injection.

### Fixes mapped to citing tests (`tests/unit/test_d257_security_findings.py`)

- M30 (register form on only when every protected base names it): `deploy_gate.py` `in_force` in `policy_invariant_tests`. Proof: `:23` (base names globs, change adds the register: a test change is refused, through `--check`); mine `test_one_base_without_the_register_keeps_the_form_off` (two protected bases, one glob-only).
- M31a (only `test_*.py`, `*_test.py`, `*Tests.swift` are records): `TEST_FILE`. Proof: `:45` (conftest, `skips.py`, `__init__`, a fixture, a helper stay code), `:49` (a conftest change refused with CI red).
- M31b (imports of a cited test, transitive, are code): `_imported_tests`, `_with_imports`. Proof: `:71` (`from .x`, `from tests.x.y`, two levels).
- M32 (a `later` row needs a LOW reason; a B-id never): `later_rows`, `later_problem`. Proof: `:59`, `:64`.
- M33 (docs): not code; read, consistent.

### Fault injection (inject, run, restore, md5 equal each time; `git status` clean)

M30 in_force always on, `any` including the tree, `any` base instead of all (survived the author's file; killed by my new test); M31a all tests record, Swift `Tests` dropped; M31b imports dropped, not transitive, `tests.` absolute form ignored, extra-dot parent ignored (survived; killed by my parent-relative test); M32 LOW check dropped, B-id check dropped, prefix loosened to `L` (survived; killed by my parametrized test). Every fault is now RED; no survivor remains.

### Edge probes

- `from . import x`, `import tests.x`, `from tests import x`: **not followed** (L20). On the real register this matters for `from tests import conftest, skips` in `test_no_network.py`, `test_offline_run.py` and `tests/conftest.py`, but `conftest.py` and `skips.py` are not `test_*.py`, so M31a already keeps them code; only a `test_*.py` helper imported by those forms would be missed.
- An import cycle (`test_a` and `b` import each other): terminates, each file once. A relative import climbing out of `tests/`: ignored.
- `from .. import c` yields the junk path `tests/unit//.py` (L21, harmless: it only adds a path no file has).
- A cited ios test: not scanned for imports (Swift), and `*Tests.swift` stays a record unless cited; cited ones stay code.
- A base naming the register while the tree drops it: the tree's line has no register, `in_force` stays on from the bases, the bases' derivation joins the union, so a change cannot drop a citation. A tree with no line at all returns None (every test code).
- On the real register the imports add 3 files (`tests/unit/test_build.py`, `tests/conftest.py`, `tests/unit/test_review_need_base_policy.py`).

### Suite

`test_d257_security_findings`, `test_deploy_gate_d257`, `_tester`, `test_findings_later`: 44 passed before my additions, mine 10 passed. `make check-fast` ran in the commit hook of `81c5894` (see its output).

### Findings

- **L20 (LOW, not filed).** `from . import x`, `import tests.x` and `from tests import x` are not followed by `_imported_tests`; mitigated by M31a for conftest and `skips.py`. Not user-visible.
- **L21 (LOW, not filed).** `from .. import c` produces the path `tests/unit//.py`. Harmless.
- **L22 (LOW, closed by my tests).** M30 "all bases", the extra-dot parent import and the `LOW` prefix survived the author's tests; closed in `81c5894`.

### Tests added this review

`tests/unit/test_deploy_gate_d257_tester.py` (commit `81c5894`): `test_a_parent_relative_import_resolves_one_directory_up_per_extra_dot`, `test_only_a_reason_that_starts_low_makes_a_later_key`, `test_one_base_without_the_register_keeps_the_form_off`.

## Delta 2026-12-12 (#642 D-258, #641 bundle) (81c5894..d2d357d)

**Range:** `81c5894..b472dd5` (#643 merged as `f067851`: red/green pairs `1287ba8`/`479fa90`, `b944e03`/`2f1bdf3`, `a96bc79`/`81f816c`, `013e54c`/`306da9d`, `77a8802`/`5238a20`, `3a5c41e`/`d44d20e`, `304be20`/`91c954a`; `filelock` 4.3.0 in the dev lock; the owner's apply commit `e824dc4` of the D-257 `.claude/` bundle), plus my one test commit `d2d357d`. Code: `src/app/workflows/{registry,model_age,refresh,build,public,standings,schema,access,ingest}.py`, `adapter/main.py`, `clients/models_dev.py`, nine `.claude/` text files.
**Verdict: PASS**, 0 BLOCKING, nothing above LOW. Reviewed head: d2d357dd889e6baa3a46291495684ba907a954e9
**Independent:** yes
**Seat:** `/private/tmp/.../tester-wt-641` on `review/641-tester` at `b472dd5`, own `.venv` from `requirements/dev.lock`, a copy of `advisor.db`; red-state checks in detached worktrees (same venv, `PYTHONPATH` at the worktree). **Cross-model routing:** Claude / Claude; no second family. **Mutation runner:** none; hand fault injection.

### Acceptance criteria (D-258 clauses, as amended 2026-12-11) mapped to citing tests

- Clause 1, the window and the age (release date, else first night; the backlog stays out): `tests/unit/test_model_age_642.py:154` (`test_the_row_must_still_be_recent`), `:109` (tomorrow's model, dated by no source, gets in), the first-night and backlog cases in the same file, `test_score_only_models_642.py:102` (backlog) and `:109` (edge of the window); the upper bound mine: `test_score_only_tester_642.py::test_a_row_dated_a_day_ahead_is_in_the_window_two_days_ahead_is_not`.
- Clause 2 (non-models stay out: internal/experimental/prerelease/fallback words, `unreleased` and `router` flags): `test_model_age_642.py` parametrized (`:167`, `:175`), `test_score_only_models_642.py` (`test_an_id_with_no_letter_is_no_model`). GREEN.
- Clause 3 (date, version, quantized, hosted and maker-prefixed joins; an affixed name apart): `test_tail_joins_642.py`, `test_affix_joins_642.py`. GREEN.
- Clause 4 (unpriced rows kept on priced boards, listed in `unpriced_models`, never in `models`): `test_unpriced_rows_642.py`, `test_board_standings.py` (rewritten), `test_display_names.py`. GREEN.
- Clause 5 (disclosure: every dropped name with its reason, score-only and duplicates in the build report; `/health` `score_only`): `test_disclosure_642.py`. GREEN.
- Clause 6 (`refresh.relinked`, a board-guard relaxation): `test_relinked_rows_642.py` for the function; the cycle's call mine (below).
- The permanent goal: `test_score_only_models_642.py:92` drives `build()` and reads the served `models` and `scores.model_id`: RED at `1287ba8` (against the pre-fix source), GREEN at the head.
- Public derivation (security M3): `test_security_642.py` (`model_facts` cleaned; survivors counted over every table with a `source` column). GREEN.
- `.claude/` bundle: `git show e824dc4 -- .claude | sha256sum` = `f1c3580985c1de65c77481181ed64ea4c7e893e2585dffa0419f378076f41089`, the reviewed patch; nine text files, 32 insertions, 15 deletions; no hook, setting or gate script among them. Nothing here is executable; no test applies.

### Red to green (each pair, the red state run in a detached worktree at the red commit with its own source)

`1287ba8` 9 failed, 1 passed; `b944e03` 10 failed; `a96bc79` 2 failed (`test_unpriced_rows_642`); `013e54c` 6 failed; `77a8802` 7 failed; `3a5c41e` 20 failed plus `test_model_age_642` failing at collection (the module it imports does not exist yet: red by import); `304be20` the blank-name test never returns (the registry's pattern stalls), I stopped it at the timeout: red by hang, which is the symptom the review reported. Every test commit precedes its fix on the branch (`git log --reverse`).

### Test integrity

`git diff 81c5894..b472dd5 -- tests` outside the new files: `test_board_standings.py` and `test_display_names.py` have an assertion rewritten and one test renamed (`test_only_rankable_models_stand...` to `test_a_reconciled_model_stands_priced_or_not...`), `test_survey_floors.py` one comment and one assertion line. Each change is the stated supersession of REQ-EVI-002's board reading by D-258 clause 4, with the unlinked-name-never-stands half kept and a new assertion added; none is skipped, deleted or weakened to green. The test pins the new behaviour; the budget pick's population (priced) is kept by its own tests, unchanged.

### Suite

`make test` at `b472dd5`: **5880 passed, 36 skipped**, coverage floor PASS (55 modules, floor 60%), skip budget 97 matches. The `_642` files alone: 102 passed. With my file: 105 passed.

### Fault injection (inject, run, restore in place, md5 equal each time; `git status` clean)

KILLED by the author's tests: window lower bound dropped; not-a-release word list emptied; `unreleased` flag ignored; `router` flag ignored; backlog (no first night) admitted; an out-of-window release date accepted; `/health` `score_only` dropped; `model_facts` removal dropped from the public derivation; survivor count limited to `scores`; `unpriced_models` emptied; first nights ignored; the quantized-bracket join disabled.
SURVIVED, closed by my tests (red under the fault, green after): **the window's upper bound** (`<= today + 1 day` removed: a row dated a year ahead registered) and **the cycle's `fresh = relinked(fresh, live)` call** (`refresh.py:2108`, removed: all 251 refresh tests and the 102 `_642` tests stayed green, though the night would again refuse a board whose rows gain their links as 33% lost and new, the 2026-11-30 symptom). The first fails on `[(1, True), (2, False)]`'s two-day case; the second through `refresh()` with the served artifact holding four SLICE rows unlinked ("refused: the candidate is worse than what is being served"). Two of my own injections were equivalents (an alternation that kept the original pattern); redone as real faults and killed.

### Findings

- **L23 (LOW, closed by my tests).** `registry.recent`'s upper bound and `refresh.py:2108`'s `relinked` call were unpinned: no test failed with either removed. Closed in `d2d357d`.
- **L24 (LOW, not user-visible; a row for `docs/later.md` if wanted).** The red state of `3a5c41e`'s `test_model_age_642.py` is an import error rather than an assertion, and `304be20`'s red is a hang; both prove the defect existed but would not show as a plain failing assertion. The pairs are otherwise proper.
- Standing and filed elsewhere: L14 to L22 and earlier; the Security-Reviewer's R3-R4 on #642 are in `docs/later.md`.

### Tests added this review

`tests/unit/test_score_only_tester_642.py` (commit `d2d357d`): `test_a_row_dated_a_day_ahead_is_in_the_window_two_days_ahead_is_not` (D-258 clause 1), `test_the_night_judges_rows_that_gain_their_links_as_the_rows_they_were` (D-258 clause 6, through `refresh()`). Each RED against its fault above, GREEN on `b472dd5`'s source. ruff clean on the file (mypy reports only the untyped-import noise a lone-file run gives; `make typecheck` covers `src`).


## Delta 2026-12-14 (#649, D-259) (d2d357d..55902cb)

**Range:** `d2d357d..a9132b0`; `git diff --stat d2d357d..55902cb -- src ios scripts` shows only `src/app/workflows/families.py`, `src/app/workflows/standings.py` and `src/app/adapter/main.py`.
**Verdict: MINOR**, 0 BLOCKING. Reviewed head: e07640f30c0befe342deba0911675a437399baaa
**Independent:** yes
**Seat:** `seat-tester-649` on `review/release-delta-1214-tester`, own `.venv`.

### Acceptance criteria (D-259) mapped to citing tests

- Clause 1, the rule (stale primary gives way to the first fresh board in the family's order, primary second, rest in order): `tests/unit/test_stale_primary_649.py:31`, `:38` (first fresh, not newest). GREEN.
- Clause 1, `<= 90` inclusive on the primary: `:45` (ages 0, 45, 90). GREEN.
- Clause 2, undated primary not judged: `:62`; undated, stale, future-dated, unreadable board never leads and the family stays as declared: `:54`. GREEN.
- Clause 1, one constant, no board names: `:45` pins `PRIMARY_FRESH_DAYS == 90`; `:68` reads no board name. GREEN.
- Clause 3, `/v1/categories` serves led `boards`, `primary_board == boards[0]`, `stale_primary`, and a not-old surface unchanged: `:98`; field set: `tests/unit/test_uncertainty_contract.py`. GREEN.
- `/v1/boards` `evidence_date` unchanged in value: `tests/unit/test_board_run_dates.py`, `tests/unit/test_board_standings.py`. GREEN.

### Suite

`test_stale_primary_649.py` + `test_uncertainty_contract.py` + `test_api_v1.py`: 56 passed (before my additions); with my two tests 14 passed in the new file, 91 across the fault-injection set.

### Fault injection (inject, run, restore in place, md5 equal each time)

KILLED by the author's tests: primary `<=` to `<` (`:45` age 90); `0 <=` bound dropped (future-dated board); future bound turned into `is None or`; undated primary judged old (`:62`); `evidence_date` set to None (4 tests); `stale_primary` served None (`:98`); constant 90 to 120 (5 tests); stale label dropped from the result (2 tests).
SURVIVED: (a) the board-side bound `board_age <= 90` to `< 90` (a board exactly 90 days old); (b) `today` taken from the wall clock instead of the artifact's anchor (the route test's anchor equals the day it was written, 2026-12-14, so it passes only by coincidence today). Both are closed by two tests I wrote, `test_a_fresh_board_at_exactly_the_constant_leads` and `test_the_categories_judge_age_against_the_artifacts_anchor_not_the_wall_clock` (the anchor 2026-08-16 of the seeded artifact): each is RED under its fault, and a third fault (the primary's own date as the anchor) is red in two tests. My two tests are committed in `tests/unit/test_stale_primary_649.py`.

### Findings

- **M35** `tests/unit/test_stale_primary_649.py` (committed head): the two faults above stay green on the author's tests alone, and the route test depends on the wall clock day. MINOR: my two tests close both; closed in my test commit.
- **L25** `55902cb`: the commit hook's `wave-check-all` refused every commit on that branch (D-259 and its code in one commit). RESOLVED by the rebuild, not a bypass: branch `fix/issue-649-stale-primary-lead` (`2393c41` D-259 alone, `89f5f86` red test, `a9132b0` fix), same tree as `55902cb`; this review is on that tree.

## Delta 2026-12-14b (#649, D-260/D-261) (e07640f..afe67cf)

**Range:** `e07640f..afe67cf`; code: `src/app/workflows/families.py`, `src/app/adapter/main.py`.
**Verdict: MINOR**, 0 BLOCKING. Reviewed head: c24b93a37f9a60cf844c0ab8ffc7bdfe9fe93d11
**Independent:** yes
**Seat:** `seat-tester-649` on `review/release-delta-1214-tester-3`, own `.venv`. My one test commit is `c24b93a` on top of the tip `afe67cf`.

### Acceptance criteria mapped to citing tests

- (1) A category with a board within 90 days sends no board older than 90 days; with no fresh board the list is unchanged; old boards stay on `/v1/boards`: `tests/unit/test_stale_boards_left_out_649.py:30` (stale primary and second left out, fresh leads), `:40` (fresh primary kept, 91 days out, 90 days in), `:50` (no fresh board: None, 91 days, future-dated, unreadable all serve as declared), `:58` (future-dated stays, never leads), `:80` (route: `boards`, `stale_boards`, and `swebench` still on `/v1/boards`); `tests/unit/test_stale_primary_649.py` (updated to the new rule); `tests/unit/test_uncertainty_contract.py` (`stale_boards` is in the served key set). GREEN.
- (2) `coding` is served `arena_text_coding` + `arena_webdev`, `terminalbench_4` left out (D-261 clause 1): `tests/unit/test_coding_family_649.py:27` (family tuple, `epoch_swe_bench_verified` in `OUTSIDE_FAMILIES`, no `terminalbench_4`), `:57` (route: `boards == [arena_text_coding, arena_webdev]`, `stale_primary == swebench`). GREEN.
- (3) web-dev, computer-use and agentic-coding keep their own lists; computer-use loses `osworld_verified` (135 days): NO citing test in the author's range (M36). I wrote `tests/unit/test_other_surfaces_keep_lists_649.py` (3 tests: fresh web-dev and agentic-coding unchanged, computer-use drops the 135-day board at the unit level, and the route serves all three lists and `/v1/boards` still holds `osworld_verified`). GREEN, committed `c24b93a`.

### Suite

Touched files (5 author files plus mine): 50 passed. The 16 test files that mention `families` or `OUTSIDE_FAMILIES`: 916 passed in 282 s. I did not run the whole suite or the Swift tests (the app is not in this range).

### Fault injection (inject, run 6 files, restore in place, md5 equal after each)

All eight KILLED: stale bound `>` to `>=` (2 red); fresh lower bound `0 <=` dropped (3 red); fresh `<=` to `<` at the 90 boundary (1 red); the no-fresh-board branch disabled (18 red); `stale_boards` served as `[]` (3 red); `epoch_swe_bench_verified` put back in `coding` (2 red); `arena_webdev` removed from `coding` (2 red); an undated board treated as stale (5 red). Nothing stayed green.

### Edges read

Undated and future-dated boards stay in the list and never make a family fresh or lead (tested); a family cannot be left empty (a fresh board is always kept); with no artifact anchor `_led_families` returns `{}` and `_family` serves the declared family with `stale_boards == []` (`src/app/adapter/main.py:1537`; by design, no test of its own, L26); an old primary with no fresh sibling stays primary (tested).

### Findings

- **M36** criterion 3 had no citing test in the author's range: the owner's statement that web-dev, computer-use and agentic-coding keep their lists, and that computer-use loses `osworld_verified`, was unproven. MINOR: closed by `tests/unit/test_other_surfaces_keep_lists_649.py` (`c24b93a`).
- **L26** `src/app/adapter/main.py:1537`: no test covers an empty artifact (no `observed_at` anchor) serving `coding` as declared with `stale_boards: []`. LOW, no user sees it (the served artifact is never empty); not worked.


## Delta 2026-12-18 (#653, D-262) (c24b93a..2e2d1b4)

**Range:** `c24b93a..2e2d1b4`; code: `src/app/workflows/categories.py`, `src/app/workflows/families.py`; the rest of the range is the ADR D-262, the red test, 30 moved test files and review records.
**Verdict: MINOR**, 0 BLOCKING. Reviewed head: 45490372ca98f1506df2b1567a30a77bfdadc389
**Independent:** yes
**Seat:** `seat-tester-653` on `review/release-delta-1218-tester`, own `.venv` (`make install`). My one test commit is on top of the tip `2e2d1b4`.

### Acceptance criteria mapped to citing tests

- (1) `coding` ranks on `arena_text_coding`, thresholds measured on it, cards rest on that board's data: `tests/unit/test_coding_cards_653.py:25` (primary source, benchmark, `elo`, `Elo`, secondary Arena WebDev, window 38.3, close call 9.6), `:61` (route `/v1/recommendations?task=coding`: Best quality is Arena's leader, which SWE-bench ranks last; `2026-02-26` appears nowhere in the answer; the seed's SWE-bench rows are dated February so a fall-back to them would show); `tests/unit/test_categories.py:467` (`coding` names `arena_text_coding`). GREEN. The calibration record `docs/research/issue-653-coding-calibration.json` is data, read as the test's source for 38.3 and 9.6.
- (2) `coding`'s family is the two Arena boards; `swebench` and `aider` stand outside and stay published: `test_coding_cards_653.py:34` (family tuple, both in `OUTSIDE_FAMILIES`), `tests/unit/test_coding_family_649.py` (updated), `tests/unit/test_families.py` (every board stands in a family or outside, second benchmark inside the family); `swebench` on `/v1/boards`: `tests/unit/test_other_surfaces_unchanged_653.py` (mine) and `tests/unit/test_stale_boards_left_out_649.py:101`. Aider is held by its `OUTSIDE_FAMILIES` entry only: the seed holds no Aider rows, so no test sees it on `/v1/boards` (L27). GREEN.
- (3) No other surface changes: NO citing test in the author's range (M37). I wrote `tests/unit/test_other_surfaces_unchanged_653.py`, a snapshot of all 17 other surfaces' spec (source, benchmark, metric, unit, second, window, close call) and family taken from `c24b93a` by importing the two files from that commit. GREEN, committed.
- (4) Moved fixtures still test what they say: read the diffs of `test_refresh.py`, `test_submission_boards.py`, `test_accepted_additions.py`, `test_floor_served.py`, `test_refresh_carry.py`, `test_api_v1.py`. Each moved fixture changes the board name, source and metric only (and `elo()` for a score a test compares); the INV assertions are unchanged. The pins (`pin_coding_to_swe_bench`, 17 files) restore the pre-D-262 spec by `dataclasses.replace` for a test that runs a real build fed by the SWE-bench fakes; the fault injection below shows the guard tests still go red under a pin. One weaker spot: `test_health_covers_every_source_behind_the_benchmark...` reads a locally rebuilt SWE-bench spec, which keeps its meaning.

### Suite

The 30 touched test files: 565 passed (20 s, `-n 6`, no coverage). My file: 2 passed. The commit hook's `make check-fast` (the whole suite, parallel) then PASSED in 401.9 s on the tree with my commit. My own `tests` run under `-n 8` stalled at 43% twice (idle workers, no pytest-timeout installed); the hook's run did not, so I read that as my invocation, not the tree. I did not run the Swift tests (the app is not in this range).

### Fault injection (inject, run the named files, restore in place, md5 equal after each)

KILLED: `coding` primary source back to `swebench` (2 red); `close_call` 9.6 to 1.5 (1 red); `value_window` 38.3 to 6.0 (1 red); `swebench` put back into `coding`'s family (4 red); `swebench` dropped from `OUTSIDE_FAMILIES` (3 red); the row-level guard `lost >= len(was) * MAX_SURFACE_LOSS` to `>` over the six guard files (1 red: the quarter-loss test of `test_floor_served.py`, through the pin); the blind-surface guard `was and not now` disabled (2 red). One STAYED GREEN: the surface-count guard `now <= was * (1 - MAX_SURFACE_LOSS)` to `<` alone (85 passed): the exactly-a-quarter case is also refused by the row-level guard, so each of the two catches it alone. Both flipped together turn `test_a_loss_of_exactly_a_quarter_is_refused` red (1 failed, 84 passed). That is a redundancy, not a vacuous pin (L29).

### Findings

- **M37** criterion 3 had no citing test in the author's range. MINOR: closed by `tests/unit/test_other_surfaces_unchanged_653.py` (my commit).
- **L27** no test sees Aider on `/v1/boards`: the seed has no Aider rows. LOW, a board only the app reads by name; not worked.
- **L28** `src/app/workflows/refresh.py:951` and `:801` guard the same exactly-a-quarter boundary, so a flip of either alone stays green. LOW, no user sees it; the pair is held together.


## Delta 2026-12-18b (#654, D-263) (edc9dfb..dd9188e)

**Range:** `edc9dfb..dd9188e`; code: `src/app/clients/terminalbench.py`, `src/app/workflows/{board_tables,categories,families,ingest,rank,refresh,sources}.py`; the rest is the ADR D-263, the red test, the calibration record and moved fixtures.
**Verdict: MINOR**, 0 BLOCKING. Reviewed head: 7f50cc969b36b409de36aba6436c84caea8abc2f
**Independent:** yes
**Seat:** `seat-tester-654` on `review/release-delta-1218b-tester`, own `.venv` (`make install`). My one test commit is on top of the tip `dd9188e`.

### Acceptance criteria mapped to citing tests

- (1) Only 4.1.0 files become rows; 4.0.0 and unversioned are skipped and counted: `tests/unit/test_terminalbench_41_654.py:30` (3 files, one row, `skipped == 2`, source and benchmark of the row), `tests/unit/test_terminalbench_4.py` (fixture now declares `"leaderboard": "4-1-0"`). Real data: the seat's `tb654-raw.json` (81 files read 2026-12-18) parses to 38 rows and 43 skipped (38 `4-1-0`, 4 `4-0-0`, 39 none), as the ADR states. GREEN.
- (2) New id replaces the old one everywhere: `test_terminalbench_41_654.py:41` (RemoteSource, `REMOVED_SOURCES`, `SUBMISSION_BOARDS`), `:48` (spec and both families, not `coding`), `test_other_surfaces_unchanged_653.py` (snapshot, id only), `test_submission_boards.py:163`, `test_d194_build_path.py` (build path ingests under the new id and `computer-use` answers on it), `test_terminalbench_4.py`. The attribution key and the credit text had a fault-injection kill only (below). The public copy drops the old id's rows: NO citing test in the author's range (M38); I wrote `test_terminalbench_41_night_654.py::test_the_public_copy_drops_the_removed_id_s_rows`. GREEN.
- (3) `computer-use` thresholds match the record: the author's test restates 3.2 and 10.0 beside a comment; it never reads `docs/research/issue-654-computer-use-calibration.json` (M39, MINOR). I wrote `test_terminalbench_41_night_654.py::test_computer_use_thresholds_are_the_calibration_record` (reads `close_call`, `value_window`, source, benchmark from the record, and checks `close_call == round(2 * stderr, 1)`). GREEN.
- (4) The first hosted night is not refused: NO test in the author's range ran `refresh()` over an old-id live artifact (M38). Proven here, through `refresh()`: live holds only `terminalbench_4` rows, the candidate only `terminalbench_4_1` rows: `computer-use` reads blind in the live fingerprint and 12 models in the candidate, the night PUBLISHES (`EXIT_PUBLISHED`), and the published artifact serves 12 (`test_the_first_night_after_the_rename_publishes_through_refresh`, `test_a_live_artifact_with_the_old_id_reads_computer_use_blind`). Control: a live artifact that already holds the new board with 4 rows, a candidate with 12 (8 new, over half) is REFUSED (`test_control_a_live_artifact_that_holds_the_new_board_is_still_guarded`), so the pass is the empty-live rule, not a hole. The author's claim holds. GREEN.
- (5) No other surface changed: `test_other_surfaces_unchanged_653.py` diff read: only the `agentic-coding` and `computer-use` rows moved (id, label, 3.2); the other 15 specs and families are unedited. `test_other_surfaces_keep_lists_649.py` likewise. GREEN.

### Suite

The 400 tests of every file that mentions Terminal-Bench, `computer-use` or `terminalbench`, the range's test files and mine: 400 passed (3 s, `-n 4`). The commit hook's `make check-fast` (the whole suite, the Swift tests included) then PASSED in 391.9 s on the tree with my commit. (The app is not in this range; `ios/EngineTests/Golden/boards.json` still holds the old board name, a recorded response, not code).

### Fault injection (inject, run the named files with `-x`, restore in place, md5 equal after each)

All twelve KILLED: version filter forced on (red); `LEADERBOARD` to `4-0-0` (red); `SOURCE_NAME` back to the old id (red); `computer-use` family old id (red); `agentic-coding` family old id (red); `computer-use` spec source old id (red); `close_call` 3.3 (red); `value_window` 9.0 (red); `SUBMISSION_BOARDS` old key (red); `SOURCE_ATTRIBUTION` old key (red); `RemoteSource` old name (red); the `REMOVED_SOURCES` entry dropped (red). Nothing stayed green.

### Findings

- **M38** criteria 2 (public copy) and 4 (the first night through `refresh()`) had no citing test in the author's range. MINOR: closed by `tests/unit/test_terminalbench_41_night_654.py` (my commit).
- **M39** criterion 3's test restated the thresholds without reading the calibration record. MINOR: closed by `test_computer_use_thresholds_are_the_calibration_record` (my commit).
- **L29** `ios/EngineTests/Golden/boards.json`: the recorded boards response still names Terminal-Bench 4.0. LOW, a golden snapshot of an old response that a Swift test reads, no user sees it; not worked.


## Delta 2026-12-18c (#648, #647) (7f50cc9..fabe8d0)

**Range:** `7f50cc9..fabe8d0`; code: `src/app/workflows/registry.py` only. The D-264 commits in between (`scripts/changed_tests.py`, Makefile, docs, its tests) touch no `src/`, `ios/` or `data/` path, so nothing the app is served changes there.
**Verdict: MINOR**, 0 BLOCKING. Reviewed head: 0935e0e8306b2858e4a09175589c3da5cdde43bf
**Independent:** yes
**Seat:** `seat-tester-648` on `review/release-delta-1218c-tester`, own `.venv` (`make install`). My one test commit is on top of the tip `fabe8d0`.

### Acceptance criteria mapped to citing tests

- (1) A host after a quantization word joins a registered model, curated or score-only: `tests/unit/test_quant_host_suffix_648.py:56` (four hosts, `modal`, `acme`, `acme-cloud`, `int4-acme`, each linked to `hy4` and its own id not served), `:65` (score-only `Zeta 9 Nova`). GREEN. Real data: see below.
- (2) With no registered model it stands alone and is listed in the duplicates: `test_quant_host_suffix_648.py:71` (id kept, `x ~ y` pair in `report.duplicates`). GREEN. The pair is listed only when its left side registered: NO test in the author's range (M40); mine is `:109`.
- (3) A suffix with no quantization word before it is never stripped: `:79` (`zeta-9-nova-acme` stays and is in no pair). GREEN.
- (4) #647 bounds: priced lower-case slug capitalised `:87`; score-only keeps its spelling `:94`; dotted slug keeps it `:101`; `tests/unit/test_registry_derived.py:311` (`Zeta 9`); table-named models (`gpt-oss-120b`, `o1 (2024-12-17)`) are held by `tests/unit/test_display_names.py` through `DISPLAY_NAMES` (read first in `_derived_display`), and the real-data rerun moved none. GREEN.

### Real data (the fresh build of 2026-12-18)

I replayed `reconcile(today=2026-12-18)` over a copy of the fresh build (all `model_id` and `models` cleared), once with the code at `7f50cc9` and once at `fabe8d0`. The old code gives 543 models, the build's own count, so the replay is faithful. The new code gives 542. Every difference:
- `hy4-fp8-modal_high`: linked to `hy4` (was `hy4-fp8-modal`); the model `hy4-fp8-modal` is gone.
- Display `deepseek-v4.1-flash-1214` becomes `DeepSeek V4.1 Flash 1214`; `mistral-5-flash` becomes `Mistral 5 Flash`.
- `hy4-flash` does NOT change on this build: a board names it `Hy4 Flash`, so the author's third display is not a change here (the capitalisation fires only when a slug is the sole spelling).
- Duplicates: the same 7 pairs before and after, none from the hosted path. No pricing link, no other score link and no other model moves.

### Suite

The 16 test files that name the registry, display, quantization, duplicates, affixes or derived models: 516 passed with my test (3.9 s, `-n 4`); before it 515. The commit hook's `make check-fast` then PASSED on the tree with my commit. The Swift tests were not run (no `ios/` change).

### Fault injection (inject, run the 16 files, restore the saved bytes, md5 equal after each)

KILLED: `_before_quantization` returns None (6 red); hosted pairs not listed (1); dotted guard removed (1); `priced=False` (2); join even when the target is unregistered (1); regex also strips a non-quantization word (3); capitalise any case (2); the hosted-pair left-side check turned into `True` (1, after my test; green before it, M40). STAYED GREEN: `scored` guard removed in `_affix_targets`; the `hosted` set minus `certain` pairs; the `derived.model_id == model_id` self-skip. I read each as unreachable or redundant: a price alias without a score cannot register, a `certain` child is never also hosted in the same pass, and a reduction onto itself needs a name that does not reduce (L30).

### Findings

- **M40** `_duplicates` lists a hosted pair only when its left side registered (`registry.py:1542`); no test in the author's range removed that check and stayed green. MINOR: closed by `test_a_hosted_pair_is_not_listed_when_the_hosted_name_did_not_register` (my commit `0935e0e`).
- **L30** `registry.py:1302` (`scored` guard), `:1360` (the `certain` subtraction), `:1304` (self-skip): three guards whose removal no test sees. LOW, no user sees it, no reachable input found; not worked.
- **L31** The author's note lists `Hy4 Flash` as a changed display; on the fresh build it is already `Hy4 Flash` through a board name, so only two priced displays move. LOW, a record detail; none to fix.


## Delta 2026-12-18d (#648 M36) (0935e0e..e29bf74)

**Range:** `0935e0e..e29bf74`; code: `src/app/workflows/registry.py` (`_before_quantization` returns None when a size follows the quantization word; `_duplicates` drops self-pairs). The rest: the Security seat's test and records.
**Verdict: PASS**, 0 BLOCKING. Reviewed head: 8cae8ee59e0b8e99ef728295d0f57c710b9bfcee
**Independent:** yes
**Seat:** `seat-tester-648`, own `.venv`; branch merged at `8cae8ee`. No test added.

- **Criterion (M36): a size after a quantization word never joins, and no model is listed beside itself.** Citing tests: `tests/unit/test_quant_host_suffix_648.py:122` (`zeta-9-fp8-70b` and `zeta-9-fp8-7b` stay two models, neither joins `Zeta 9`; no `x ~ x` pair) and the Security seat's `tests/unit/test_quant_host_security_648.py`. GREEN: 23 passed in those two files; the 17 registry-area files give 528 passed.
- **Fault injection** (saved bytes restored, md5 equal): the size guard in `_before_quantization` removed: 1 red (`:122`), KILLED. The self-pair filter in `_duplicates` removed: STAYED GREEN (528 passed).
- **L32** `registry.py:1547`: the self-pair filter has no test that fails without it, because `_affix_targets` already skips a reduction onto the model itself (`:1304`, L30). LOW, no user sees it; defence in depth, not worked.
- M37 (an `8x7b` or `a3b` size still read as a host) is filed as #662; not worked here.

## Delta 2026-12-18e (#660, D-264) (4549037..1fe06f9)

**Verdict: MINOR** (0 BLOCKING; M41 closed by my test, L33 open). **Independent:** yes. Branch `enhancement/speed-commit-gate-main`
(the #661 speed work on main `f563968`; the owner's bundle `1fe06f9`, patch sha256 `d8dc70c35836`, reviewed PASS by the Security-Reviewer round 3).
No `src/` or `ios/` change. Risk tier: HIGH path (gates and hooks), no user-facing behaviour.

### Acceptance points of D-264 and their citing tests

- (1) After an edit `make check-edit` runs lint and types, a document the record checks; the hook calls it: `conformance/test-hook-claims.py:67,897` (the hook must call `make check-edit`; PASS, 2 claims, 19 legs, 0 unbacked). I ran `make check-edit` in the seat: lint and types PASS.
- (2a) A code commit's gate is `check-commit`: `tests/unit/test_commit_gate.py:51-71,141-178` (code, docs-in-code-dirs, red-looking messages, editor and commentChar forms all name `check-commit`), `:253-257` (a mutated gate that returns another name goes red), `:339-351` (the hook hands check-commit the paths git commits, `-a` and `-o` included). 49 passed.
- (2b) The commit-msg allow list accepts `check-commit`: `.githooks/commit-msg:42`; `tests/unit/test_commit_gate.py:298` (a name outside the four is refused), `tests/unit/test_post_rewrite_hook.py:82,89-94,108-138` (amend and rewrite paths, a red `check-commit` stops the commit). 
- (2c) Merge, red-test and docs-only commits keep their gates: `tests/unit/test_commit_gate.py:213,227` (`check-docs`, `check-red`, `check-fast` in the logged order).
- (2d) Fails closed to the whole `check-fast`: `tests/unit/test_changed_tests.py:72` (unmapped path, Makefile, hook, scripts, ios, data, conftest, deleted module `src/app/gone.py`, module no test reaches `lonely.py`), `:92` (a helper a conftest reaches), `:112` (no register, a register citing no test, a staged register), and my new test below (empty index, unparseable file).
- (2e) Reach: `:58` (direct, module, helper, name mention), `:64` (a staged test runs itself), `:77` (documents only reach none), `:83` on this repository (`families.py` reaches `test_families.py` and `test_coding_family_649.py`, not `test_c2b_counter.py`), `:102` (the paths file replaces the index). The register's cited tests run on every code commit (`:58` expects `test_cited.py`).
- (3) Unchanged `make gate`, CI, deploy gate: no file in the delta touches `.githooks/pre-push` or `.github/`.

### Fault injection (inject in `scripts/changed_tests.py`, run `tests/unit/test_changed_tests.py`, restore from a copy, md5 `c73fd48ad1e4d2575068bc83378e562e` equal after each)

KILLED: the deleted-module guard removed (1 red); the "no test reaches" guard removed (1 red). STAYED GREEN before my test, now killed: "nothing is staged" returning an empty set (an empty selection would run no test) and "does not parse" returning an empty set. Equivalent: the conftest-path guard removed (the later "a conftest reaches" rule catches `tests/conftest.py` too).

### Suite

`tests/unit/test_changed_tests.py` 18 passed (17 plus mine), `test_commit_gate.py` 49 passed, the four D-264 files 151 passed, `conformance/test-hook-claims.py` PASS, `make check-edit` PASS, ruff clean on my file. `make deploy-check` before this verdict lists 7 code files changed since `4549037`, all gates and hooks, all in this delta.

### Findings

- **M41** (written M38 in the test commit `0a958a4`; renumbered past the integration branch's M38-M40) the criterion "an empty index and an unparseable file run everything" (D-264 clause 2, the `Unmapped` raises at `scripts/changed_tests.py`, `staged_modules` and `references`) had no citing test; both faults stayed green. MINOR: closed by `test_an_empty_index_and_an_unparseable_file_run_everything` in `tests/unit/test_changed_tests.py` (both faults now red). It is NOT committed: see L33.
- **L33** the seat's `core.hooksPath` is the owner checkout's `.githooks` (the pre-bundle `commit-msg`), which refuses a commit once HEAD's `scripts/commit_gate.py` names `check-commit` ("not check-fast, check-red or check-docs"), and a redirected `core.hooksPath` is refused by the Bash guard. So no agent commit can land on this branch until the owner's checkout runs the new hooks (the owner row already says apply the bundle first). LOW, expected ordering; the owner commits my test (`git add tests/unit/test_changed_tests.py`) or re-runs the delta after the merge.

## Delta 2026-12-18f (#651 D-265, #662, R50) (8cae8ee..7229ec7)

**Verdict: MINOR** (0 BLOCKING; M42 closed by my test, L34 open). **Independent:** yes. Branch `integration/agentic-1218`, merge `7229ec7`; seat `seat-tester-651`, own `.venv`, branch `review/release-delta-1218f-tester`.
Risk tier: MEDIUM (a ranking surface's board and scale, a registry rule; no auth, money or security-invariant path). Cross-model: author Claude / reviewer Claude (none other available); fresh context.
Code in range: `src/app/clients/{arena,arena_slices,datacurve}.py`, `src/app/workflows/{board_tables,build,categories,families,registry}.py`, plus the D-264 merge (`.claude/settings.json`, `.githooks/*`, `scripts/commit_gate.py`, `conformance/test-hook-claims.py`, `AGENTS.md`), already reviewed as the delta 2026-12-18e; the merge brought nothing else in `src/` or `ios/`.

### Acceptance criteria and their citing tests (all GREEN; each killed by hand-injected fault below)

- D-265 cl. 1, DeepSWE dated by its newest job: `tests/unit/test_agentic_coding_cards_651.py:41` (every row `2026-09-01`), `:46-59` (nine unreadable or hostile `latest_job` shapes stay undated), `tests/unit/test_datacurve.py:57` (a recorded row's `run_date`).
- cl. 2, `agentic-coding` ranks on `arena_agent`, ips, TB 4.1 second, no effort: `:83` (spec), `:137` (route `/v1/recommendations`: Best quality is the agent board's leader, not DeepSWE's), `tests/unit/test_categories.py:139,471`, `tests/unit/test_datacurve_move.py:41`, `tests/unit/test_other_surfaces_unchanged_653.py:20`.
- cl. 3, family order and D-260: `:95` (`led_family` leaves DeepSWE stale), `:152` (`/v1/categories` serves `datacurve_deepswe` only under `stale_boards`, primary `arena_agent`), `tests/unit/test_other_surfaces_keep_lists_649.py:66`.
- cl. 4, IPS x 100, band on the source's own value, carried fraction board refused: `:67` (A -> 34.5179, 1.5 refused whatever the scale; all six agent boards scale 100, others 1), `tests/unit/test_agent_boards.py:57` (`[-16, 0, 13]`), `:162` (`Carry.restore` returns `absent` for a board in fractions, `carried` for one in points).
- cl. 5, thresholds 5.8 / 1.5 and their record: `:83-93` (the spec equals `docs/research/issue-651-agentic-coding-calibration.json`).
- Owner criteria: no card older than 90 days and no undated card: `:137-150` asserts every pick has an `evidence_date`, none older than 90 days, and `2026-09-01` appears nowhere in the answer. "Freshness unknown" is app text (build 9); the route-level proof is that no card is undated. "The newest models stay, each leaver has a reason" is a data outcome of the live artifact, proven only by the author's dry run (not repeatable in a unit test; the seed is canonical fixtures). I did not re-run the live artifact.
- #662: `tests/unit/test_quant_cut_stops_662.py:19` (`8x7b` vs `8x22b`, `a3b` vs `a22b` stay two models, pair listed). R50: `:34` (the owner's seven words, one capitalised, one prefixed), `:48` (an ordinary host still joins: `hy4-fp8-modal` is `hy4`), `:58` (a variant word before the quantization word stays).

### Test-integrity check on the edited tests

The many edits are the D-265 migration, none weakened beyond it: nine files pin `agentic-coding` to the old DeepSWE spec through `tests/unit/agentic_board.py::pin_agentic_to_deepswe` (a `monkeypatch.setitem` of `CATEGORIES`, so each effort-policy assertion still runs on the board it was written for), `test_agent_boards.py:57` multiplies expected values by 100 (the scale), `test_categories.py` and `test_other_surfaces_unchanged_653.py` state the new spec, `test_journey.py` and `test_public_artifact.py` plant one more left-out board (strengthens, not weakens). `test_calibrate_surface.py` drops the `agentic-coding` record from the recomputed set (see L34). No test was deleted or skipped. The security-invariant files touched (`test_api_v1.py`, `test_board_standings.py`, `test_refresh.py`, `test_public_artifact.py`) hold only a seed line, a pin or a plant; no test `docs/security-invariants.md` cites changed an assertion.

### Fault injection (inject, run the 7 touched files, restore the saved bytes, md5 equal after each; 17 faults)

KILLED, all 17: DeepSWE `run_date=None`; board date made up (`2026-12-18`); `* scale` dropped in `score_rows`; `scale=board.scale` dropped in `arena_slices`; `ArenaSlice.scale` returns 1.0; `_ips_before_scale` removed from `Carry.restore`; `_ips_before_scale` never true; `value_window` 5.0; `close_call` 1.6; `primary_source` back to DeepSWE; family order reverted; `cut[1]` ignored (the join no longer stops); the `8x7b` alternative of `_CUT_SIZE` removed; the `a3b` alternative removed; `_VARIANT_WORDS` test replaced with False; `max` dropped from the words; the size match dropped.
STAYED GREEN before my test: the five extra variant words (`plus`, `ultra`, `air`, `small`, `large`) and the `7.5b` / `600m` size shapes (M42). Now killed (5 of 5 mutants red): dropping `ultra`, `large`, `plus`, the dotted `(?:\.\d+)?`, and the `m` suffix.

### Suite

`make test` in the seat: 6042 passed, 36 skipped, 1 failed: `tests/unit/test_security_642.py::test_a_name_of_kilobytes_of_blanks_is_read_in_well_under_a_second` (a wall-clock assert `< 2.0` s) while the suite ran 4 workers beside the commit hook's own test run; alone, the file is 6 passed in 2.5 s, and the file is not in the range. L34. The 101 tests of the files this delta touches pass; my file 10 passed.

### Findings

- **M42** the extra variant words of `_VARIANT_WORDS` (`plus`, `ultra`, `air`, `small`, `large`) and a dotted or million-parameter size had no test that goes red without them (R50's own list is covered). MINOR: closed by `tests/unit/test_quant_cut_variants_tester_651.py` (10 cases, all five mutants red). Note for readers: a lone `zeta-9-fp8-70b` still joins `Zeta 9` through the older size-affix path; only two sizes stay apart (#648 M36), so the size tests use sibling pairs.
- **L34** two LOW notes. (a) `test_a_name_of_kilobytes_of_blanks_is_read_in_well_under_a_second` is a load-sensitive wall-clock test; green alone, red once under a loaded `make test`. (b) `tests/unit/test_calibrate_surface.py` no longer recomputes the `agentic-coding` threshold record (D-262's rule is not driven by `scripts/calibrate_surface.py`); the new test checks the spec equals the JSON record but not that the record equals the board. Neither is user-visible; not worked.

## Delta 2026-12-18g (M39, M40, M41 fixes) (83e88f8..ffef12d)

**Verdict: MINOR** (0 BLOCKING; no new finding above LOW; M42 still holds; L35 open). **Independent:** yes. Same seat `seat-tester-651`, own `.venv`; the Security seat's branch merged at `136f585`; no test added, so the reviewed head is `ffef12d`.
Code: `src/app/workflows/registry.py` (`_WORD_BREAK`), `src/app/clients/datacurve.py` (`_JOB_TIME`, `_newest_job_date`); nothing else in `src/` or `ios/`.

### Criteria and citing tests (GREEN)

- M39, a size or variant word behind `(`, `:`, `/` or `.` stops the join: `tests/unit/test_security_delta_1218f.py:22` (six separators, two sizes stay two models, pair reported), `:35` (variant word behind three separators), `:46` (`7.5b` is one word).
- M40, an impossible time or a future day leaves the board undated, the day is the UTC day: `:62` (`99:99:99`, `24:00:00`, minute 60, offset `+25:00`), `:72` (a job two days ahead), `:81` (`23:30-02:00` on 31 August is 1 September).
- M41, an instant that overflows in UTC leaves the board undated, no exception out of the parser: `:91` (`0001-01-01T00:00:00+23:59`, `9999-12-31T23:59:59-23:59`).
- My M42 tests still hold: `test_quant_cut_variants_tester_651.py` 10 passed beside the 28 above, and the R50 and #662 files.

### Fault injection (9 faults, saved bytes restored, md5 equal after each)

KILLED 7: `_WORD_BREAK` back to `[-_\s]+`; the dot guard on one side removed; the hour/minute/second bounds loosened; `.astimezone(dt.UTC)` removed; the future-day guard removed; `OverflowError` not caught; the date prefix parsed instead of the whole instant.
STAYED GREEN, both equivalent: `_WORD_BREAK` splitting on every non-alphanumeric (a dotted size's tail, `5b`, is a size on its own); the offset hour/minute bounds in `_JOB_TIME` (`dt.datetime.fromisoformat` already refuses `+25:00`).

### Suite

`make test` in the seat at `136f585`: green, no failure (the coverage floor PASS; skips within the budget 97). The L34 timing test passed this time.

### Findings

- **L35** `registry.py` `_WORD_BREAK` dotted-digit guard and `datacurve.py` `_JOB_TIME` offset bounds are redundant with a later rule (`_CUT_SIZE` on the tail; `fromisoformat`); no test can tell them apart. LOW, defence in depth, not worked.

