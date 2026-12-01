STARTABLE: YES

# B2419A DRAFTER REPORT: lane A, seat N209, NexusAI NL3, RD-1071 (in-session drafter for Tuesday s357; read-only)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2419A_SEAT-N209_nexusai-rd1071-summary-counts.md` (173 lines; 5 four-underscore lines: four Stamp slots and the last line). Sidecar: `<kit>.measured` (119 claims, 119 measured; `stamp_check.py <kit>` exit 0). Frozen folder: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2419A/frozen/` (12 files). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2419A/`. Read whole: the commission B2419, DRAFTER_RULES.md, the sweep B2418, kit B2384A (the form) and ADDENDUM-1 of kit B2354C, review B2385's VERDICT.md lines 1 to 40, commission B2407 lines 1 to 30 (the N206/N208 form).

## BLUF
- **RD-1071 is NOT fixed on main** (the commission's re-check): at main `768b7c1c` the five writes it names are still raw (`awk NR==n` on the raw script: 3251 `${userColumns.length}`, 3616 `${healthPct}%`, 3621 `${v.withData}`, 3625 `${v.missing}`, 3629 `${data.totalRecords || 0}`). The script's blob is `db40c3c5`, the same as RD-1070's landing (PR 283), so nothing has changed it since.
- **The kit is the form of kit B2384A (N203, READY, landed as PR 283), on the same file:** 5 frozen lines by `apply2419a.py`, a frozen 8-cell test file, five mutants (one per line), a counts commit K, local CodeQL, one push, no PR. Opus builder (C3, line 93), G1 gate (line 108).
- **W06 is the cell for the review's main point** (B2385 F1): it drives the passed path of `validateAndShowMapping` with the real `showValidationDetails`. At BASE it reads `hostile` 4: the four summary values. The result line, which RD-1070 escaped, holds.
- **Lanes A and B are disjoint by file.** The sweep's NL3 owns `static/**`, `tests/e2e/**`, `riskAlertScheduler.js` (RD-396 only) and the rd490 wrapper. NL2 owns `backend/dataErasure.js` and new `rd1072-*` and `rd1073-*` tests. The counts file is the one shared generated file. **A lands first** (Q-6). After A lands, B's counts are regenerated on the merged tree by an N206/N208-form follow-on.

## Facts re-measured (instrument; control)
| fact | instrument | control |
|---|---|---|
| main `768b7c1cea0a8e1675edac51d02522263df94f48`; open PRs: 286 only (`HISTORY.md`) | `gh api -X GET .../git/ref/heads/main`, `pulls?state=open`, `pulls/286/files` at 06:11:24 | PRs 281/283/284/285 read merged, with their merge shas |
| RD-1071 text byte-equal to the sweep's read; To Do; 0 comments | `jq.py issue` (GET, token in process) then `diff` | `diff` printed nothing and `SAME` |
| script blob `db40c3c5e05c1d52a4c98ebd90a68ce84dbfbfe2`, 5131 lines | `git hash-object` on the tarball copy = contents API `.sha` | equal to kit B2384A's blob-after |
| five lines and their context (3234, 3245, 3275, 3603, 3608 to 3612, 2946) | `awk NR==n` on the raw file | `grep -c -F '${healthPct}%'` 1, its escaped form 0 |
| counts at main 6876 / 442 | python json read of the tarball's `scripts/verify-expected-counts.json` | file has 6 lines; the `_updated` key is present |
| apply / revert / check, numstat 5/5, `node --check` | the frozen `apply2419a.py` on `proto/` copies | a second apply REFUSED rc 1; revert `cmp`-equal to base |
| red sets: base `W01..W06,C1`; applied none; M1 to M5 exactly their rows | `gen/shim.js` (plain node, NOT jest; jsdom/expect/jest-mock from `.tools/b2384a/clone`) | K1 green on every copy; each base red is a hostile count, read in `proto/base.out` |
| rd1070 (11 cells) and rd1014 (16 cells) neighbours green on base AND applied | the same runner | both C1s pin other lines; FAILED `-` on both copies |
| census: 0 landed test files name `score-circle`, `stat-value`, `userColumns.length`, `${healthPct}`, `${v.withData}`, `${v.missing}` | `grep -l -F` over 444 `__tests__/*.test.js` | `showValidationDetails` 1 file, `validateAndShowMapping` 2 files |
| 27 neighbours present | the `test -f` loop over `nb2419a.txt` | 27 of 27; 0 duplicates |
| static checks: A-A 14 OK PASS, A-K 8 OK PASS; `names2252 count 4` | `static2419a.py` on a stand-in git repo in scratch | a planted bad message gave 2 FAIL and `STATIC A-A FAIL` |
| gitleaks `no leaks found` on the stand-in | gitleaks 8.30.1 | (the seat runs the planted-key control, as N203 did) |
| slots: lane 6, whole 12; NL2's pattern names give 10 and 15 | `worktreeSlot()` reimplemented from `test-server.js:90` | b2354c run/check 15/10 and b2384a lane/whole 17/16, all equal to the earlier kits |
| bands 23840-24479 and 27680-28319: 0 listeners | `lsof -nP -iTCP:<band> -sTCP:LISTEN` at 06:12:52 | all listeners: 14 |
| `slots-jest` reads `2\n`; `queue-jest` is empty; lock sha `46ee8841...`, 572 lines | `od -c`, `ls`, `shasum`, `wc` | same as kit B2384A |
| N209 free; `heads/b2419*` 0 | `ls` and `grep -l -w` over the briefs; `matching-refs` | N203: 3 kits; `heads/records`: 63 |
| deploy gates `vars.CI_DEPLOY_ENABLED` (53, 91); repo variables 0; main's Deploy demo skipped | `grep -n` on the tarball's deploy-demo.yml; `actions/variables`; `actions/runs?head_sha=` | Build success on the same sha |
| code-scanning open: 22, 0 in this file | `gh api -X GET code-scanning/alerts?state=open --paginate` | `backend/server.js`: 13 |

## D-decisions (the drafter's, overrulable)
- D1. Five mutants, one per line, not the subset B2384A used. Each one costs one jest run of one file.
- D2. The test file is generated by `gen/gen.py`, which joins `head.js`, the NEW_LINES read by ast from `apply2419a.py`, and `cells.js`. It is never retyped. The head is copied from the frozen rd1070 head with the doc comment and payload names changed.
- D3. The form departure (2) that N203 disclosed (moving VF from A to K) is written into Step 8 as a step.
- D4. A Step 1c is added: the frozen text and each mutant get one `node --check` before the lane (the DRAFTER_RULES compile line). JS has no separate compile, so this is the nearest equivalent.

## Q-questions for Tuesday (each with a default)
- Q-1. Opus builder (C3, line 93) and G1 gate, round 1 of 2? Default: yes.
- Q-2. Use the drafter-frozen test file, allowing one cell correction under HOLD 70? Default: yes.
- Q-3. Change only the ticket's five lines, leaving 1915 out as the ticket says? Default: yes.
- Q-4. An absent `withData` or `missing` now writes nothing where it wrote `undefined`. Accept this? Default: yes. Review B2385 Q-4 already accepted the same shape for RD-1070.
- Q-5. jsdom cells only, no real browser? Default: yes.
- Q-6. Lane A lands first, and B's counts are regenerated after it by an N206/N208-form follow-on? If B lands first, A gets the follow-on instead. Default: A first.
- Q-7. Jest slots 6 and 12? Default: yes. Tell B's drafter or seat if its tree names differ from `b2419b-nodot/lane` and `whole`.
- Q-8. Five mutants? Default: yes.

## The chain (inputs made by an earlier step or existing at BASE)
Step 0 reads the kit, the frozen files and this report. Step 1 makes the clone, BASE and trees. Step 1b uses LN and apply (Step 0). Step 1c uses BASE and the frozen files. A0 uses WT, the test file and apply. Step 5 uses A0's files, LN, lane2354/mut/nb/judge and reds.tsv (A0). Step 6 needs Step 5 green, static2419a, names2252 and msg-A. Step 7 uses A, VF and v2133. Step 8 uses Step 7's counts, fillk2252 and msg-2419a-K. Step 9 uses K. Step 10 uses Step 1's BASE. The push needs 8, 9 and 10 green. No step uses something that a later step makes.

## UNMEASURED
- jest itself: the lane, the 27 neighbours, both verifies, `npm ci`, CodeQL and the push.
- rd1039 and rd861: the prototype runner does not run them on either copy.
- A real browser and real Linux.
- Where each answer's field comes from.
- The organisation's Actions variables.
- Lane B's actual tree names and slots.
- Whether lane B's kit says A lands first.

## Outside-the-fences disclosure
- **Writes:** only the kit, its sidecar, this report, and scratch under `fleet/state/s357/d2419A/`. The scratch holds a tarball of main fetched by GET, `proto/` copies, and a stand-in git repo where the drafter ran `git init`, `commit` and `add` with a scratch-only identity. No project repo was written.
- **Reads, all read-only:**
  - the NexusAI `.gh-config` (`gh -X GET` only);
  - the project `.env` read in-process by `jq.py`, with no token printed;
  - `.tools/b2384a/clone/node_modules`;
  - seat N203's STATUS;
  - `scanlib1114.py`, piped into the static check and never printed;
  - `nexusai-lock.sh` (hash only);
  - the lock folder (`od`, `ls`).
- **Not used:** no jest, no npm in the project, no lock, no HTTP to any host other than the GitHub and Jira APIs. No Source_Documents, 3_Access_Keys or card store was read. Every recursive search carried the three `--exclude-dir` flags.
- Drafting window: first `date` Wed 2 Dec 2026 06:10:51 AEDT; last below.

Last `date` before writing this report: Wed  2 Dec 2026 06:22:44 AEDT
