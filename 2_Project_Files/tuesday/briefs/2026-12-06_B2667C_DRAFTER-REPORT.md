STARTABLE: YES — resume kit B2667C finishes lane SRVSP from Step 5 in seat X283's lane, clone and branch, which match the B2667B HANDOVER exactly (7 of 7 hashes). Main moved to 62c801ef (pull request 199, disjoint, overlap 0). The read list is 78218 B including the kit. stamp_check rc 0 (76 of 76). One STOP-class Q (Q-C1).

# B2667C drafter report (commission B2672, Tuesday s433)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2667C_SEAT-X283_oxpd2-sharepoint-scan-345-346-resume2.md`
- 28193 B, 115 lines, unstamped.
- 8 slots: S1 to S7 and the last line (`grep -c` of four underscores: 8).
- 0 non-ASCII bytes.

Sidecar: `<kit>.measured` (7675 B, 76 lines).
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s433/d2667c/`.
Clock: first `date` `Sun  6 Dec 2026 01:54:41 AEDT`; last `date` 02:01:04.

## BLUF
- **Main moved while I was measuring.**
  - 01:54:51: `commits/main` printed `43bbc0bd`, with pull request 199 open.
  - 01:56:38: it printed `62c801ef2a2c64dceae667be1ba54e4135f9824f`. That is pull request 199 squashed (`merged=true`, merged_at 14:55:24Z, one parent `43bbc0bd`): 5 files, all `modified`.
  - Overlap, computed by `<d>/tools/overlap2667c.py`: 0 with the 7 IN HAND paths and 0 with kit B2667A's STOP list. The control fired (planted paths gave INHAND 1, STOP 2).
  - Still `62c801ef` at 02:01:04.
- **The kit's BASE is Stamp S2 (`62c801ef` at drafting). The work stays on CLONE-BASE `43bbc0bd` through Steps 5 to 7.**
  - Every `<BASE>` argument in Steps 5 to 7 is CLONE-BASE.
  - Reason: check 2 of Step 7, run at S2, would print pull request 199's five files.
- **Carrying the work onto the new BASE (Q-C1).** Kit B2667A line 211 rebases an unpushed commit before the first push. Neither that line nor the project's `CLAUDE.md` names a way to carry uncommitted work before Step 6, so this is a STOP-class Q. The default is kit B2667A's own mechanism, at Step 8:
  1. Commit on CLONE-BASE.
  2. `fetch origin main`, using kit B2259 line 86's form.
  3. Run the overlap STOP check.
  4. `rebase origin/main`; any conflict means abort and STOP.
  5. Re-run the restore, the build, Server.Tests (PREDICTED 633) and the whole solution. No mutant re-run.
  6. Push and run `hosted3.py`.

  My one addition is a re-run of `checks_x283.py` at the new BASE.
- **Step 8 numbers (push run `47533231384`, attempt 1):**
  - MEASURED from the rules job log (gh GET): `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1128 files)`. So `--rules 1129` (1128 + 1), `--unit 162`, `--floor 162`.
  - `--total 5142` is PREDICTED: 5108 (kit B2668A's prediction, RELAYED) + 34. The linux and windows legs were `in_progress` at 01:59:54. S2 must read their `total:` lines.
- **Read list (`<d>/tools/readlist2667c.py` → `<d>/readlist.txt`), sized from the HANDOVER's own list:**

  | Part | Bytes |
  |---|---|
  | HANDOVER | 6539 |
  | B2667B STATUS | 14393 |
  | Kit B2667A ranges (85-101, 103-110, 112-117, 138-143, 157-164, 188-196, 209-214) | 25246 |
  | B2259 244-246 | 2919 |
  | X216 line 180 | 928 |
  | **Subtotal** | **50025** |
  | This kit | 28193 |
  | **Total** | **78218** |

  Read on demand, at most 40000 B: the `git diff` of one path, B2667A DECISIONS, CELLS, TOOLS, STANDING/HOLDS, and B2259 line 86.
- **R0 refuses if:**
  - the lane, clone or branch is missing;
  - HEAD is not CLONE-BASE;
  - the porcelain is not exactly the 7 lines, or any of the 7 file sha256 values differ;
  - the HANDOVER sha256 is not `c19778d8...`;
  - the B2667B STATUS last line is not the HANDOVER line;
  - `mutants_x283.json` sha256 is not `86e35805...`;
  - `<lane>/keep` exists, or any `s5`, `s6`, `s8` or `mt-` log exists.

  R1 re-runs nothing that the STATUS holds; it quotes those sections verbatim under `## CARRIED FROM B2667B`.

## Facts re-measured (instrument; control)
- **Clone**, git READ verbs with `--no-optional-locks`, 01:54:51 to 01:57:22:
  - Branch `b2667a/x283-oxpd2-sharepoint-scan-345-346`.
  - HEAD and `origin/main` are both `43bbc0bd`. BASE RULE rc 0 (`1dd593c6`).
  - Porcelain: 7 lines (6 ` M`, 1 `??`). Diff stat: `6 files changed, 539 insertions(+), 14 deletions(-)`. Diff text sha256 `7692b514...`.
  - The 7 working-file sha256 values, line counts and byte counts equal the HANDOVER's In hand, 7 of 7.
- **Lane:**
  - gate 6 of 6 equal to THE TOOLS (heavy.py `df9add82...`).
  - `mutants_x283.json` `86e35805...`, `cells.txt` `d02e7584...`, `predictions.txt` `fcd86e47...`, `status_b2667b.py` `64535560...` (its TARGET and BODY at `:13` and `:14` name B2667B).
  - `keep` absent (rc 1). `keep-compile` holds 13 `pre-*` folders.
  - Logs: `s5`/`s6`/`s8`/`mt-` 0, with control `s4` 15.
- **Records:**
  - HANDOVER sha256 `c19778d8...` (6539 B, equal to the commission's figure).
  - STATUS `9093e2c5...`; its last line is the HANDOVER line.
  - The seat's copy of kit B2667A is `499810f6...`, equal to Tuesday's.
- **Processes, slots and panes:**
  - `pgrep -fl 'b2667a-x28[3]'` printed nothing (rc 1); control `tmu[x]` printed 375 lines.
  - No `wave1-heavy.lock.d*`. `heavy-slots` reads `2 \n`.
  - Panes at 01:55:05: only `Datasec/OXPd2-X284`. At 01:59:54: no OXPd2 pane (control `tuesday` 1).
- **Repository and backlog:**
  - `.private` and `.permissions.push` both true. `matching-refs/heads/b2667a` 0 (control `heads/b26` 25).
  - BACKLOG 345 and 346 read `[ ]` (control 344 `[x]`).
  - Briefs `b2667c` 0 (control `b2667b` 3).
- **Kit scans:** 0 non-ASCII bytes, tabs or carriage returns. Person names, underscore-aware: 0 (control `_by_<name>_` fires). Card-like ids: 0.

## D-decisions (drafter's, within B2667A/B2667B)
- D-C1: CLONE-BASE versus BASE. The same `<BASE>` substitution covers Step 6's lock-file and name-status reads and Step 7 check (2).
- D-C2: the CONTEXT BAND allows the seat's own ESTIMATE when the statusline cannot be read. This follows the B2667B STATUS, DEVIATIONS 1.
- D-C3: `reading.md` is dropped from the read list, because Step 3 is done (the HANDOVER's list omits it).
- D-C4: R0 adds a "Step 5 already began" refuse, based on the log names.

## Q for Tuesday
- **Q-C1 (STOP-class): how the uncommitted work reaches the new BASE.**
  - Default: kit B2667A line 211's rebase at Step 8, with B2259 line 86's fetch form and `checks_x283.py` re-run. Cost: a second whole-solution run.
  - Alternative: stash, fetch, fast-forward and pop before Step 5. This is invented and writes `refs/stash`.
- Q count: 1. B2667A's Q-S1, Q-S2, Q-S3 and Q-S6 stay as stamped.

## CHAIN INPUTS
This is the kit's table. Every input is present at drafting or comes from an earlier step. Step 8's `origin/main` comes from MAIN MOVED (1), inside Step 8, before its use.

## UNMEASURED / NEVER RUN
- Hosted `total:` for `62c801ef`.
- Local Server.Tests 633 after the rebase. This is PREDICTED, and the +1 is RELAYED from kit B2668A.
- `git diff --name-only 43bbc0bd origin/main` in the clone. It cannot be run without a fetch; I measured the equivalent with gh `compare` instead.
- The rebase.
- Everything heavy.

## Outside the fences
None.
- I wrote only the kit, the sidecar, this report, and scratch files under `<d>`. `<d>/hosted/rules.raw` and `rules.log` hold the rules job log, read by gh GET.
- No fetch, build, lock or write in `<lane>` or `<clone>`. No card, Jira, mail, az or device.
