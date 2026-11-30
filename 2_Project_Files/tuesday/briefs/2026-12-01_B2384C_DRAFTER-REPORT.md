STARTABLE: YES
# B2384C DRAFTER REPORT - lane L2 (erasure): RD-1058, RD-1057, RD-1059, seat N205

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2384C_SEAT-N205_nexusai-l2-erasure-1058-1057-1059.md` (187 lines; sidecar `.measured` 116 lines, `stamp_check.py <kit>` rc 0, 116 of 116 claims). Drafter: in-session Opus, read-only. First `date` 05:06:19 AEDT, last 05:24:36 AEDT (before this file). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2384C/` (`dataErasure.js` raw, `src/` tarball of main, `jira/`, `proto/`, `frozen/`, `standin/`).

## BLUF
- All three bugs REPRODUCE at main `96636801` on this Mac, by the tickets' own probes run as plain node against copies of the erasure files (no jest, no npm, no lock). The fixes (7 frozen blocks in `backend/dataErasure.js`, +58/-2) turn exactly the red probe rows, leave the 8 control rows unchanged, and each of three mutants reverts exactly its key's rows. So red-first is SHOWN at probe level for every key; the jest cells are the seat's (13 cells in 3 new files, closed lists).
- The kit is the B2354C form plus a Step M (the measurement the B2354 plan advised): the seat re-runs the same probes at its BASE first, and a BASE red row that does not reproduce is a STOP naming the key.
- **Slots (Tuesday's mid-task message):** `b2384c-nodot/run` = 7, `b2384c-nodot/check` = 9 (main's `worktreeSlot()` formula by node, SLOT_COUNT 19; controls `b2354c-nodot/run` 15 and `check` 10 equal kit B2354C's; L3's `b2384a-nodot/lane` 17 and `whole` 16 recomputed by the same program). Neither is 16 or 17. Bands 24480-25119 and 25760-26399, 0 listeners at 05:12:59.

## BASE-dependent facts (each re-measured; instrument named)
1. main `96636801d096601bfe665c1fb47db67c87ed9a0e` (gh GET 05:06:24 and 05:20:05); open PRs 0; `matching-refs/heads/b2384c` 0 (control records 62); code-scanning open 22, 0 in `backend/dataErasure.js`.
2. `backend/dataErasure.js` blob `9fdb3851...` (gh `.sha` = `git hash-object`), 1774 lines. Every line the tickets cite at PR 267 reads the same at `96636801` (`grep -n -F`: 61, 63, 69, 97, 334, 340, 345-347, 378-386, 415, 1176). The sweep's "UNMEASURED" anchors are now measured.
3. Counts file 6822 / 431 (tarball). Predicted K pair = BASE + 13 tests, + 3 suites.
4. Lock sha256 `46ee8841...`, 572 lines; `slots-jest` = `2\n`; queue-jest 0; no lock dir. Header lines 2-4 and 146-170 read: a caller names its tree by `NEXUSAI_TEST_TREE` or runs alone.
5. `deploy-demo.yml`: push to main, `paths-ignore` `**.md`, `docs/**`, `tests/**`; both jobs `if: vars.CI_DEPLOY_ENABLED == 'true' && ...` (lines 53, 91); Actions variables total_count 0; last run on 96636801 "Deploy demo skipped". A landing triggers it and both jobs skip.
6. Merge rule: NexusAI `CLAUDE.md` line 273 ("Tuesday can authorise: merges"), `CLARIFICATIONS.md` line 2067 ("Never squash, never rebase").
7. Model rows: `model-routing.md` line 94 (C4, data-destroying, Opus first, "read-only measurement first"), line 108 (G1); `models_latest.json` line 17 `claude-opus-5-5`.
8. Live panes at 05:12: `Datasec/OXPd2-R368`, `Datasec/OXPd2-X161`, `tuesday` (+6 unnamed). **No `Datasec/NexusAI-R369` pane was listed** although the commission says R369 is live (RELAYED; Tuesday to check). REFUSE 2 allows N203, N204, R369 beside N205.

## Frozen sentence sources
- Ticket quotes: Jira GET at 05:06:42 (`jira/RD-105[789].txt`, description only, 0 comments each).
- PROBE lines: `proto/m-base.out`, `proto/m-applied.out`, `proto/m-M[123].out` (real runs, 05:17:45 onward).
- apply / CHECK / mutant blob lines: real runs on `proto/fixed` and `proto/mut`.
- STATIC lines: `static-A-standin.out` (13 OK, PASS) and `static-A-fire.out` (FAIL on a planted RD-744, "decided by", "card").
- fillk line: `msgK-filled.txt`.

## What I ran (all in scratch, read-only toward NexusAI)
gh GET (ref, pulls, contents, tarball, variables, runs, alerts, matching-refs); Jira GET via a copy of the sweep's `jq.py` (key in process, never printed); node v24.22.2 probes on copies; `apply2384c.py` check/apply/revert-refusal; `mut2354.py` do/undo; `static2384c.py` on a stand-in git repo in scratch; `stamp_check.py --init` and check; `lsof`, `od`, `shasum`, `tmux list-panes`.
**NEVER RUN:** jest, npm, the lock, `lane2354.sh` (reused unchanged from kit B2354C; three test files go through its own TFS/REDS loops, read not run), `v2133.sh`, gitleaks, CodeQL, any push.

## Chain inputs (each made by an earlier step or present at BASE)
0 read: kit, frozen folder, this report | 1: checkout, origin, npm ci | 1b: LN, apply2384c.py | M: LN, WT, PR0 (Step 1), frozen tools (Step 0) | A0: WT with M2's applied file | 5: A0 files, LN, frozen lane/judge/mut/nb, reds.tsv | 6: Step 5, static, names, msg-A | 7: A, VF, v2133 | 8: Step 7 counts, fillk, msg-K | 9: K | 10: BASE | push: 8, 9, 10.

## D-decisions (mine)
- D1 One kit and one commit A for the three keys (one file, one lane, one counts commit).
- D2 RD-1058: keep the JavaScript `realpathSync` FIRST (existing cells N10/N11 inject it) and return the kernel's answer after its success. Measured: when the kernel's target is absent, JS itself answers ENOENT, so only "both paths exist" was ever wrong.
- D3 RD-1057: a physical key (`_physicalName`) for the set only; RD-745's lexical "inside" test stays.
- D4 RD-1059: snapshot only the live stores, after `_snapshotRefusedNames` (rd744-a V4 injects the FIRST lstat) and never calling `recoveryCopiesFor` (the N8-1 cells throw at its 5th call). Remove the new file and push a failure carrying the EARLIER inode. Rd744-a V1 stays green because the text holds "an operator must confirm the other name is removed".
- D5 Test files written by the seat to closed lists. Each cell is a probe of the same letter in the frozen `probe2384c.js`.

## Q-questions for Tuesday (each with a default)
- Q-1 Opus builder (C4) and G1 gate, round 1 of 2? Default yes.
- Q-2 One kit, one commit A for three keys? Default yes.
- Q-3 RD-1058's target is the kernel's answer after a JS success? Default yes.
- Q-4 RD-1057's physical census key, lexical inside test kept? Default yes.
- Q-5 RD-1059 at live stores only. A store whose other names are all ours and that is replaced mid-run reads as a failure (fail-closed dead end, operator confirms). Siblings, tree files and recovery copies are left under RD-1059. Default yes.
- Q-6 K committed by the seat, regenerated by Tuesday at a later landing (L1 and L3 change the same file)? Default yes.
- Q-7 Step M by plain node probes, no lock, under `b2384c-nodot/probe`? Default yes.
- Q-8 RD-1059's acceptance says "with the outside canary named". A hard link has no target path, so the kit names the inode and asserts the canary intact. Default: that reading, and the records note says so.

## UNMEASURED
Every jest cell and run; the 28 neighbours (green by reading only: FOUND 4); real Linux, musl and network shares; gitleaks; CodeQL on the change; whether R369's pane is live; the stand-in lane run with three test files.

## Outside-the-fences disclosure
- Reads outside my folders: the commission, the sweep, `DRAFTER_RULES.md`, the form kit, the B2354 plan, report and commission (grep), and the R369 kit (grep), all in `tuesday/briefs`. Also the s351 frozen folder (copied 6 unchanged files), NexusAI `CLAUDE.md` line 273, `CLARIFICATIONS.md` (grep), the lock and its folder (`ls`, `od`), `.tools/b2095/runlane.sh` lines 1-8, `model-routing.md`, `models_latest.json`.
- Not read: `3_Access_Keys/`, `4_Credentials/` (`jq.py` read the `.env` in process, printing nothing), `fleet/briefs_staged/`, `scoreboard.md`, `_ledger.md`, WEDNESDAY/FRIDAY trees.
- Writes: these two files plus the sidecar, and scratch only. No cd, no delete, no jest, no npm, no lock, no Jira or GitHub write.
- A first `git -C <var> init` for the stand-in was refused by the no-cd hook (variable path) and re-run with a literal path inside TUESDAY scratch.
- Last measured date: Tue 1 Dec 2026 05:24:36 AEDT.
