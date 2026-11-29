STARTABLE: YES

# B2289 DRAFTER REPORT - lane L1 (seat N196), kit `2026-11-30_B2289_SEAT-N196_nexusai-l1-rd436-diagnosis.md`

Drafted by an in-session READ-ONLY drafter (Opus) under the commission `2026-11-30_B2288-B2292_NEXUSAI-L1-L2-L3-AND-RECORDS-KITS_COMMISSION.md` (section L1 only) and `DRAFTER_RULES.md`, both read whole; the sweep `2026-11-30_SWEEP-0600_datasec-actionable-lanes.md` read whole. Form read: commission B2251-B2252 whole, kit B2252 (N191) whole (both Read pages) and its drafter report whole, kit B2251 (N190) whole; kit B2256 (N192) was NOT read whole (only its launch-line form was checked by grep; the launch line form was taken from kit B2286's `launch_when_cool.sh` line, as the commission requires). N190's HANDOVER whole, its STATUS by section index and the measurement sections, ANSWER-4 and ANSWER-5. First `date` 07:07:48 AEDT; last `date` before this file 07:25:06 AEDT.

## BLUF
- **The diagnosis, from code and logs (no run):** none of the four shapes the commission named (fixed port, env var, shared temp path, host name) is shared between trees. The failing cases were the RD-591 guard refusing connections from rd436's own spawned server to its fake Microsoft server, after the guard's `lsof` lookup ended with no exit code. That is what `execFile` returns when it stops `lsof` at its 5000 ms timeout (`__tests__/helpers/test-server.js` lines 302 to 305). Each refused connection was a token request, so MSAL threw `network_error: Network request failed`, and the callback's catch (`backend/server.js` line 3556) sent `auth_failed`. The log counts agree: 2, 2 and 3 refusals in the rd436 block, against 2, 2 and 3 failed cases. Every failing line also reads `Graph calls: []`.
- **It depends on load and is host-wide, not a tree collision:** the same trees with the same code passed rd436 in N190's run 1, 16 minutes earlier, with 0 refusals. The same rd436 code passed in all 13 runs of the 11-27 experiment (N up to 5 at once), and in 10 single-holder whole-suite runs on this Mac. In all three trees of run 2, rd436 ran within the same 40 seconds (23:44) at load1 of about 6.5. rd549 took refusals in that run too (12, 4, 5) and passed. Why `lsof` was slow at that minute is UNMEASURED.
- **The kit:** one acquisition, one holder (`b2289-rd436-alone`). It runs the rd436 file ALONE three times in tree `b2289-nodot/solo` (slot 16) at BASE, with the guard's own `RD591_TRACE_FILE` on and the guard's `lsof` call timed every 2 s alongside. A frozen summariser then gives `ALONE2289 GREEN` or `RED <reasons>`, read against a closed decision table. **There is no two-tree run**, because the reading names no collision that needs one (Q-3). It writes no repo file and no `slots-jest`, and makes no commit. Fixes P-1 to P-3 are named as proposals for lane L4.
- Kit: 44775 bytes, 143 lines. Sidecar: 10738 bytes. `stamp_check.py <kit>` exits 0 (91 claims, 91 measured or classified). Frozen folder: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s345/d2289/frozen/` (5 files).

## FACTS RE-MEASURED (instrument; control)
1. Main is `11735f9bcb1e0465a95639bb67a263f7cd63262c` (`gh api -X GET .../git/ref/heads/main` at 07:08:40). Open PRs: 0. Login check `grep -c -i datasec` gives 1. Main has NOT moved since the sweep.
2. Blobs at main, fc5975f6 and d2aeecf8, by `gh api -X GET .../contents?ref=`: rd436 test `088e583c`, preload `805fb444`, stop-child `e3109609`, rd629-boot-failure `b924fbec`, package-lock `2d7dbece` and jest.config `fc1178d4` are the same at all three. test-server.js is `27c88c3b` at fc5975f6 and at main, and `ff854528` at d2aeecf8; the `diff` between those is one hunk, and it is comment text only.
3. rd436 has 14 cells (the indented `test(` count is 14; at column 1 it is 0). The six `it(`-pattern hits are all `split(`, so there are no skips.
4. Code anchors, each printed by `grep -n` at main: test-server 302, 304, 305, 321, 357, 400, 453, 464, 480; rd436 177, 200, 201, 219, 222; preload 31, 70; server.js 3390, 3556. MSAL's "Network request failed" is at `@azure/msal-common/dist/error/ClientAuthError.mjs` line 21 (msal-node 3.8.6, in N191's clone).
5. `logread2289.py` over 7 real logs gives the lines quoted in the kit's finding 5. It fires on run 2 (FAIL, refusals) and stays quiet on run 1 and on N191's plain verify (PASS, 0).
6. rd436 outcomes in 13 x2157 logs and 10 single-holder verify logs: all PASS, 0 refusal lines (`grep -m1 -o` and `grep -c -i -F`).
7. N190 load samples 23:43:55 to 23:44:41: load1 6.07 to 6.89. Peak 11.74.
8. `lsof` timed three times at 07:10 (load 5.64): 0.06 to 0.07 s. Sampler dry-run at 07:18 (load1 10.18): median 93 ms, max 156 ms.
9. `RD591_TRACE_FILE` appears only in `test-server.js` lines 399 to 401 (`git grep` in N191's clone at 29a0a1ff).
10. Lock at 07:14:59: sha256 `46ee8841...`, 572 lines. No lock directory, queue-jest 0, no `slots-jest`, released/ 5633. The `pgrep` found nothing (rc 1); the control found 7.
11. Slot 16 for `b2289-nodot/solo`, from node `worktreeSlot()` using main's helper. Control: N190's m1 gives 17. The band 30240 to 30879 appears in 0 of 48 SEAT kits of 29 and 30 Nov (control 22560: 4 kits), and `lsof` shows no listener in it.
12. Jira GET at 07:14:20: RD-1052 and RD-1054 are To Do, with no comments printed. Text is in scratch `jira/`.
13. Model routing: C2 is line 92, and `not decision-shaped` counts 1. `diagnos|investigat` counts 0 (control: `sonnet` counts 23). `claude-sonnet-5-5` is at `models_latest.json` line 23. NexusAI `CLAUDE.md` line 273: Tuesday can authorise merges and demo deploys. None are used here.
14. A name scan over the kit and its sidecar, underscore-aware, with the project's four ban-list names via kit B2252's `names2252.py` (names never printed), found 0 hits. The planted `_by_<name>_` control fired 4 of 4. The kit holds no decision-card id.

## D-DECISIONS (the drafter's, in the kit)
- D-1 No two-tree run. Two copies of a 35 s test cannot reproduce the failed minute's background load (21 rd549 lookups plus three whole suites). B2157's runs at N=3 and N=5 passed. Code rules out every per-tree shape (Q-3).
- D-2 The alone run happens three times inside ONE acquisition. That gives a small distribution of real lookup times in about 3 minutes held (Q-2).
- D-3 The guard's own trace variable is the instrument, so no repo file changes. The `lsof` sampler times the exact call shape the guard uses (Q-4).
- D-4 A trace with zero rows is RED, a "suspect zero". The premise is that the spawned server's connections take the lookup path.
- D-5 A `vanished` verdict is allowed. The guard hands such connections over and counts them, so they are not refusals.
- D-6 A rerun is allowed only for environment reds (a boot timeout or EADDRINUSE) with no guard refusal. Any guard refusal is a finding, not an environment fault.
- D-7 The wrapper sets `NEXUSAI_TEST_TREE`, which is RD-1054's caller half. The owner's `wslot=16` and `tree=` are recorded as PREDICTED, not as a STOP.
- D-8 The fix belongs to L4 (`__tests__/helpers/**` and the rd436 file). The drafter's first choice is P-1: register the pids of children a test spawns.

## Q-QUESTIONS FOR TUESDAY (each with a default; the STAMP's Q-ANSWERS must answer Q-1 to Q-7, REFUSE 1)
- **Q-1** Sonnet seat (row C2, line 92), with no gate because nothing lands. Default: yes. Alternative: Opus, with `BRIEF_SEAT_LEVEL=opus` in the launch line.
- **Q-2** Three back-to-back alone runs in one acquisition, holding the lock for about 3 minutes. It can launch at any time: it waits in the FIFO behind any L2, L3 or L4 holder. Default: yes, launch now. Alternative: one run.
- **Q-3** No two-tree run. Default: none. Alternative: Tuesday writes an ADDENDUM naming a second tree, its slot and its tag (that means 2 acquisitions, 1 holder each).
- **Q-4** `RD591_TRACE_FILE` is on for the run. Only the helper reads it. Default: yes.
- **Q-5** Link `node_modules` from N191's clone. Its package-lock blob equals main's. N191 is READY and done, and linking saves an `npm ci` of about 40 minutes. Default: yes. Alternative: run `npm ci` in the seat's own clone.
- **Q-6** This kit does not write `slots-jest`. The W6 decision is Tuesday's after the READY. Default: as the commission says. The drafter's reading of the next step: a repeat of three at once is reasonable once. If rd436 or rd549 shows a guard refusal again, P-1 or P-2 goes first.
- **Q-7** Proposals P-1 (helper: register spawned-child pids), P-2 (helper: one more lookup on an `lsof` timeout, plus a distinct verdict) and P-3 (test file: an unguarded listen, the weakest) are NOT filed. Default: Tuesday decides whether to file one for L4 after the READY. The drafter suggests P-1.
- **STOP-CLASS: none.** Every question has a default, and none blocks a start.

## UNMEASURED
- Jest, the real rd436 file under this kit, the real trace rows (how many there are and how long they take), the lock call, the clone, fetch and tree, and the live owner file's `wslot=16`/`tree=`.
- Why `lsof` exceeded 5 s at 23:44 on 11-29. The candidates: concurrent lookups from six guarded suites, file-system latency on the external drive, or another seat's work.
- Whether rd436 fails alone now (the run answers this).
- Whether P-1 to P-3 fix it.
- Three at once again, and real Linux.

## CHAIN (each step's inputs exist at BASE or are made by an earlier step)
0 read (kit, frozen folder, this report, N190 HANDOVER and STATUS) -> 1 BASE and tree (project checkout, origin, N191 node_modules) -> 1b logs (N190 and N191 logs; logread2289 from 0) -> 2 wrapper (b2095 runlane.sh; TR from 1) -> 3 run (wrapper from 2; four frozen programs from 0; TR from 1) -> 4 reading (sum.out and traces from 3).

## OUTSIDE-THE-FENCES DISCLOSURE
- **Writes:** the kit, its `.measured` sidecar and this report under `tuesday/briefs/`. Scratch under `fleet/state/s345/d2289/`: `src/` raw copies from GitHub; `jira/`; `frozen/` (5 files); `proto/` (dry-run logs); `near_ts.py`; `fill_measured.py`; `kits.txt`; `measured.v1` (the first sidecar, moved aside by `mv -n` and not deleted); `stamp_check.out`.
- **Also outside the named scratch:** one stand-in tree in the session scratchpad (`.../scratchpad/proto2289/`). It holds copies of three repo files and a ten-line node stand-in for `node_modules/jest/bin/jest.js`. No `git init` was run.
- **Reads:**
  - GitHub by `gh api -X GET` only, under the NexusAI `GH_CONFIG_DIR`.
  - Jira by GET only, through the sweep's `jq.py` (the key is read in process and never printed).
  - Git with READ verbs and `--no-optional-locks`, on N191's and other seats' clones.
  - N190, N191 and B2157 logs and owner files, read only.
- **Commands run:** `lsof` (timing and listener checks); `node -e` requiring main's `test-server.js` copy to compute slots (no test run); `pgrep`; `tmux list-panes`.
- **Not run:** no jest, npm, lock call, server boot, az, deploy, card or mail. No `cd`. Nothing deleted.
- **One more read to disclose:** an `ls -la` of the project's `3_Access_Keys/`. It printed only the modes and names of three files, to confirm that the deploy key the clone step names exists. No key content was read or hashed.
- The kit names no person and no card id.

Last date: Mon 30 Nov 2026 07:25:06 AEDT
