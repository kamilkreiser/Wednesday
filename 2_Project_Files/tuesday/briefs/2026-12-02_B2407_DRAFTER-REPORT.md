STARTABLE: YES (once pull request 284 has landed; a launch before that ends at Step 1 with `STOPPED: NEEDS TUESDAY not yet landed`)

# B2407 DRAFTER REPORT - kit SEAT-N208, N207's branch brought onto main after pull request 284, counts regenerated

Drafter: in-session, read-only, Wed 2 Dec 2026 from 01:30:25 to about 01:40 AEDT (clocks from `date`). Commission: `2026-12-02_B2407_NEXUSAI-N207-COUNTS-AFTER-284_COMMISSION.md`, read whole; `DRAFTER_RULES.md` read whole.

## BLUF
Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2407_SEAT-N208_nexusai-n207-counts-after-284.md` (129 lines, 50724 bytes, ASCII only) and its sidecar `.measured` (132 claims, 132 measured; `stamp_check.py <kit>` exit 0). The kit is B2405A's mechanics with N207's branch and heads: M2 = a merge of main (holding pull request 284) into `7fd155b9`, the counts file taken from main whole; K3 = the counts by the project's own command; two whole-suite runs under the lock; `delta2405a.py` proof; local CodeQL with rc 0 required; one fast-forward push. HOLD 20 / REFUSE 5 stop the seat at Step 1 with `STOPPED: NEEDS TUESDAY not yet landed` unless pull request 284 is merged and its merge commit is in origin main. Predicted pair **6876/442**, the same as gate B2406.

## Facts re-measured (instrument; control)
- Heads (gh api -X GET under the NexusAI GH_CONFIG_DIR, 01:30:25 to 01:37:46): main `1a8940d7`; `heads/b2384c/...` exactly `7fd155b9`; `heads/b2384b/...` `edbf05d1`; open PRs only 284, `merged=false`, its `build` check in progress at 01:34, seven other check runs success; `heads/b2407` 0 (control `heads/records` 62).
- Path overlap (gh compare from `1a8940d7`): N207 8 paths, PR 284 8 paths; **the counts file is the only path in both** (lists in kit FOUND 2).
- Stand-in main: `refs/pull/284/merge` = `a6841dd1`, tree `ad09c865`. The drafter rebuilt the same merge in scratch (`7e90a097`), and its tree is the same `ad09c865` (control that the stand-in is the merge ref's content).
- Scratch merge of the stand-in into `7fd155b9`: rc 1, the only conflict is the counts file; 7 other porcelain lines; M2 tree `52c0a0fc` (PREDICTED for the seat).
- Cells: 23 indented `test(` across N207's six files (2,4,4,4,4,5), 0 at column 1; control rd1061 = 3 (B2405A's figure). Pair DERIVED 6853+23 / 436+6 = 6876/442.
- Tools on a stand-in K3 (counts written by the drafter, 6876/442): fillk2252 printed the K line; names2252 `count 4`; static2405b C-K 8 OK + `STATIC C-K PASS` (control with B2384B's 106x message: `STATIC C-K FAIL`); numstat `3 3`; gitleaks `no leaks found` (planted ghp_ control: `leaks found: 1`).
- delta2405a.py (old 7fd155b9, mb 1a8940d7, stand-in main, stand-in K3): `DELTA PROOF PASS` rc 0. Three controls FAIL: main given as the merge base, old head as A2 `9780dbcb`, new head as M2. `git merge-base 7fd155b9 <stand-in>` = `1a8940d7`; `is-ancestor edbf05d1 <stand-in>` rc 0 (control vs `1a8940d7` rc 1).
- Slot: `worktreeSlot()` (test-server.js blob `27c88c3b`, SLOT_COUNT 19) by node v24.22.2: `b2407-nodot/check` = **9**, band 25760-26399. Controls: 12/7/13/8/18 match kits B2405A and B2405B. lsof 0 listeners in the band (16 machine-wide). Both band ends appear in 1 SEAT kit of 12-01/12-02 (B2384C, N205's `b2384c-nodot/check`, a seat that has ended); control 27680 appears in 2. No NexusAI pane is live.
- Lock (01:33:00): sha256 `46ee8841...`, 572 lines; `slots-jest` holds `2\n`; queue-jest 0; no holder.
- Identity source `.tools/b2405b/clone`: name 13, email 47 bytes with the line feed (lengths only; noreply 1).

## D-decisions (the drafter's)
- D1. **`delta2405a.py` REUSED unchanged** (sha `64ef76a0`). Its arguments fit: old `7fd155b9`, merge base `1a8940d7`, main, K3. This was proved on the scratch clone with three controls that FAIL (above). No `delta2407.py` was written.
- D2. **New `msg-M.txt`** (sha `43edf0cc...`, 420 bytes, ASCII) in `fleet/state/s356/d2407/frozen/`. It names pull request 284's work only as "main" and its paths: no RD-106x key, no PR number, no seat, card, person or B-number. Its keys are exactly RD-1057/1058/1059, and the scan has 0 hits (control fires).
- D3. **Frozen tools from four folders, not two:** `v2133.sh`, `names2252.py` and `fillk2252.py` come from d2384B, and `delta2405a.py` from d2405/a, as commissioned. `msg-K.txt` comes from d2384C, as commissioned (B2384C's K message). **`static2405b.py` comes from d2405/b**, because B2384B's `static2384b.py` K mode demands the RD-106x keys and would FAIL this branch (measured).
- D4. The lock call uses the `/usr/bin/env -C '<VF>'` form from N207's wrapper. B2405A ran without it. The env -C form costs nothing and matches the newer kit.
- D5. CodeQL: rc 0 is required. B2405A's alert-232 twin acceptance is removed, because this branch's diff against main has no server.js line (per the commission).
- D6. The kit's PARTITION names no lane beside it. Pull request 284's branch and main belong to Tuesday.

## Q-questions for Tuesday (each with a default)
- Q-1. Sonnet builder, row C1 (model-routing.md line 91; `claude-sonnet-5-5`, models_latest.json line 23)? Default **yes**.
- Q-2. Local CodeQL at K3 against main with rc 0 required, and anything else STOPs? Default **yes**.
- Q-3. Is a delta read only (gate B2406 landing.txt's K3 rule) enough for the new head? Default **yes**.
- Q-4. Push N207's own branch forward, with no new branch? Default **yes**.
- Q-5. Accept D1 to D3 (reused delta2405a.py, the new msg-M, static2405b.py from d2405/b)? Default **yes**.

## Chain inputs (each made by an earlier step or existing at BASE)
| step | inputs |
|---|---|
| 0 | kit, 4 frozen folders, this report, kit B2405B, N207 STATUS, gate B2406 (all exist) |
| 1 | PR 284 merged (Tuesday), project checkout, origin |
| 2 | clone + fetched ref (1) |
| 3 | WT (2), main sha (1), msg-M (0) |
| 4 | M2 (3), VF/rt (4), v2133 (0) |
| 5 | counts (4), fillk/msg-K/names/static2405b (0) |
| 6 | K3 (5), delta2405a (0) |
| 7 | K3 (5), main sha (1) |
| 8 | main sha (1) |
| push | 6, 7, 8 |

## UNMEASURED
- Everything that depends on the real main after pull request 284 lands: the merge commit sha, its ancestry, the tree (only predicted as `ad09c865` / M2 `52c0a0fc`), and the real pair. All numbers for the merged tree are PREDICTED from a stand-in.
- No jest, npm, lock or CodeQL was run by the drafter. Verify logs and CodeQL timing are RELAYED from N207's STATUS. Deploy variables `total_count 0` are RELAYED from gate B2406, and organisation variables are unmeasured.
- Hosted checks of PR 284 (`build` was in progress at 01:34).

## Outside-the-fences disclosure
- Writes outside the kit, sidecar and report all went to scratch `fleet/state/s356/d2407/`:
  - a bare clone of `.tools/b2405b/clone`, with `edbf05d1` fetched from `.tools/b2405a/clone` (local paths; both read-only sources);
  - worktrees `m284` and `wt`, which got a scratch identity (`scratch@invalid`), the stand-in merge, M2 and K3;
  - `frozen/msg-M.txt` and a byte-equal copy of `delta2405a.py`;
  - `claims.txt`, `fill_sidecar.py`, `k3.diff`, `plant.txt` (made-up token), `msg-K3.txt`, `names.err`, `static-K3*.out`.
- Read-only reads of NexusAI:
  - git read verbs on two clones;
  - `config user.name/email | wc -c` of `.tools/b2405b/clone`;
  - `nexusai-lock.sh` (sha256 and wc only) and the lock dir;
  - CLARIFICATIONS line 2067 and CLAUDE.md line 273;
  - `scanlib1114.py`, read through names2252.py, whose stdout was never printed.
- Nothing was written to any project tree, GitHub, Jira, mail or a board. No production host was contacted. `3_Access_Keys/` was not read, and in `4_Credentials/` only `GH_CONFIG_DIR` was used.
- Two commands were refused by hooks: an unquoted `=====` separator, and a git write that used a variable path. Both were rerun with literal paths inside the scratch folder.
