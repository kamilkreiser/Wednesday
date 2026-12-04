STARTABLE: YES (after the Stamp; BASE is pull request 295's head 0ea115aa, NOT main: 295 was open and unmerged at 15:34:54 (its build check in_progress), so the kit's BASE RULE picks 0ea115aa unless 295 has landed by the seat's Step 1, then main; every product and test byte is frozen and was applied, reverted, compiled and run by a plain-node runner on copies; the reused lane ran end to end on a stand-in with a fake jest; jest itself is the seat's first measurement)

# B2578 DRAFTER REPORT: NexusAI, RD-1064's user table counts (gate B2577 F1), seat N219

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2578_SEAT-N219_nexusai-rd1064-user-table-counts.md` (176 lines, sha256 prefix `794ee2797fb76641` at 15:34:54) and its sidecar `.measured` (95 claims, 95 measured; `stamp_check.py <kit>` exit 0). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2578/` (frozen/ (8 files), M (tarball of 0ea115aa), Ma (census copy), proto/, proto-applied/, redfirst/, mut/ + mut.log, rv/, trial/ (two scratch git trees, a fake jest, lane.out, static-*.out), tools/ (shim.js, shim2.js, shim-json.js, fakejest.js, probe-coerce.js, probe-cost.js, sweep.py, mkmut.py), scan/, jira/, branches.txt, pr295-body.txt, sweep-*.txt, probe-*.out). Model of this drafter: Opus. Read window: 15:20:36 to 15:34:54 AEDT (`date`); load1 1.35 at 15:30.

## BLUF
- **The fix is seven lines, all through `escapeHtml`** (index.js at `0ea115aa`): 5599, 5604, 5605, 5608, 5609, 5610 in `updateUserTable`; 5663 in `renderUserTable`. Gate B2577's lines are unmoved. The pixel cells escape the `toLocaleString()` output, so a number's grouping is kept.
- **Escape, not coercion (Q-2), measured both ways** (`probe-coerce.js`). Numbers 0, 1234 and 1234567 read the same either way (`1,234,567`). A text "5" reads `05` today and escaped, but `5` coerced. Markup reads `NaN` coerced, and as text after `0` escaped. So the escape keeps every display of today except the markup one, and it matches the eight landed RD-1064 sites and PR 295.
- **Eight frozen cells in the existing rd1064-a file.** D12 to D18 are one per site, in both views. K2 is a number control (zero and grouped figures) that passes before and after. One harness, `userTable`, runs the shipped `updateUserTable` with `renderUserTable` lifted beside it, so the all users view runs end to end. On the plain-node runner:
  - applied: 21 cells green;
  - red-first: exactly D12 to D18 (K2 green);
  - each of the seven mutants M1 to M7: exactly its own cell.
- **Tooling:** kit B2571's `lane2571.sh` is reused byte for byte. It ran end to end on a stand-in, and its judge fails when told the wrong set. `static2578.py` comes from `static2571.py`: on commit A it gives 15 OK and PASS, on K 8 OK and PASS, and each of 4 planted messages FAILs. Counts move 6954 to 6962 tests; suites stay 453 (DERIVED).
- **Sweep of the two functions:** apart from the seven, every interpolation is a constant, an escaped value, a counter or a number format. A text `costPerJob` makes both views throw a TypeError (probe-cost.js): that is not markup, so it is recorded as C-5.
- **RD-1064 cannot close on this landing.** My wider read found FOUR more raw count writes of the same shape outside the two functions, not probed: `updateMetrics` 5501 and 5503, `openUserDetail` 6489, `renderJobTable` 6735. They are Candidates C-1 to C-4, and JT-1 says the ticket stays open (Q-8).
- **Census:** two landed files lift these functions, rd778 and rd861. Six cells pin output (names, `data-arg`, title, "Detailed Breakdown"); none pins a count cell. Both files read green over the applied script on the plain-node runner.

## Facts re-measured with instruments
| fact | instrument | reading | control |
|---|---|---|---|
| main | `gh api -X GET .../commits/main` 15:20:40, 15:34:54 | `5ab8cec8...` both | |
| PR 295 | `pulls/295` 15:20:40, 15:34:54 | open, merged false, head `0ea115aa...`; build `in_progress` | the other 7 check runs `success` (15:28) |
| K's ancestry | `git cat-file -p`, `log -3` on `.tools/b2571/clone` | parent `abb77742`, grandparent `5ab8cec8` | |
| blobs at K | tarball + `git hash-object`; `git ls-tree` | index.js `3071d4d6`, rd1064-a `46036a51`, counts `8a536b07` (6954/453) | 453 `__tests__/*.test.js` = suites |
| the sites | `grep -n -F` | 5599, 5604, 5605, 5608-5610, 5663, each 1 line | escaped forms 0 |
| applier | check / apply / apply / check / revert | BASE 9 -> blob-afters `a05d269d` (test), `09cb13d1` (index) -> REFUSED rc 1 -> APPLIED 9 -> cmp equal 2/2 | |
| behaviour | `tools/shim.js` | applied 21 green; red-first D12-D18; base 13 green | received hostile 1, text without markup |
| mutants | `mut2354.py` do / `node --check` / runner / undo, x7 | M<k> -> D<11+k> each | undo blob `09cb13d1` each |
| lane | `lane2571.sh` on stand-in (fake jest, 3 neighbours) | 12 judge lines, 12 PASS, porcelain 0 | told D12 / D13 wrongly: `JUDGE red FAIL` |
| static | `static2578.py` + `names2252.py` (count 4) | A: 15 OK PASS; K: 8 OK PASS | 4 planted: 1 FAIL each |
| census | `git grep` at K; shim/shim2 on M and Ma | rd778 17/17 green both, rd861 20/20 green both | `renderPrinterDetailHtml` 1 file |
| coerce vs escape | `probe-coerce.js` | as BLUF | markup raw: 1 element |
| cost | `probe-cost.js` (applied) | text cost THREW TypeError, both views | text sheets: duplex `0%`, 0 elements |
| wider sweep | `sweep.py` | 59 count-like unwrapped at K, 52 applied | the 7 are the difference |
| neighbours | `grep -l -E` over 453 files | 37, less rd1064-a, plus 3 = 39; equals nb2571 (`diff` empty) | MISSING 0 |
| slots | worktreeSlot formula | lane 6, whole 8 | b2571 lane 7, whole 15 (= kit B2571) |
| ports | `lsof` 15:27:37; scan of 59 SEAT kits of 12-03/04 | 0 and 0; no kit names either band | listeners 12; `24480` in 2 kits |
| lock | `ls`, `od -c` 15:27:42 | slots-jest `2\n`; queues empty; released b2578 0 | b2571 3 |
| seat id | `ls briefs | grep -o SEAT-N[0-9]*` | max 218; N219 0 files; "N219" only in the commission | N218 in 10 files |
| panes | `tmux list-panes` 15:27:25, 15:34:54 | `tuesday` only | |
| prior work | branches GET (558), Briefs ls, search/issues | 1 hit: N218's b2571 branch; Briefs 0; PRs RD-1064 294, 295 | b2571 1; B2571 2 |
| deploy | ls-tree K, awk; variables GET | deploy-demo blob `597b3487` (unchanged), gated; variables 0 | |
| Jira text | copy of `scanlib1114.py` (GH_CFG path changed) | every class 0, and 0 with underscores split | `controls()` ok True |

## Chain inputs (DRAFTER_RULES measured literals 4)
Printed in the kit as "The chain". Every step's inputs are made by an earlier step or exist at BASE:
- the 13 frozen files and N218's wrappers at Step 0;
- BASE and PR 295's state at Step 1;
- `WT`, `LN` and `VF` at Step 2;
- A at Step 5;
- the counts file at Step 6;
- K at Step 7.

## D-decisions (the drafter's, in the kit as Tuesday's defaults)
- D-1: escape at the write (P1 to P7), not coercion at accumulation or at the write. The reasons are in BLUF. Coercion at accumulation would also change sums of numeric text, which is a product change beyond the ticket.
- D-2: one cell per site, plus K2, so that each mutant has its own red cell (as the commission asks). S1's NEW_TEXTS list is left alone, because editing it would edit an existing cell.
- D-3: the cells pin the running total as text, starting `0`. That is today's accumulation, and it is honest about what the page shows. A later coercion at accumulation would have to change D12 to D18 on purpose (Q-11).
- D-4: reuse `lane2571.sh` unchanged. It already handles an edited existing test file, many SPEC rows and a comma list of red tokens.
- D-5: the seat writes its wrappers by program from N218's, which are the latest real files.

## Questions for Tuesday (each with a default)
- **Q-1** Tier: Opus builder (row C3, line 93). Then a G1 gate, round 1 of 2 (line 108), as the commission says. Default: yes.
- **Q-2** Escape, not coercion. Default: yes.
- **Q-3** Eight frozen cells (D12 to D18 and K2) in the EXISTING rd1064-a file: tests +8, suites +0. Default: yes.
- **Q-4** The BASE RULE. If PR 295 has landed by Step 1 (and main contains `0ea115aa`), base on main. Otherwise base on `0ea115aa`, and Tuesday lands 295 before this branch's PR. Default: yes.
- **Q-5** `lane2571.sh` reused, with seven mutants. Default: yes.
- **Q-6** The same cut as kit B2571: 3 acquisitions and both verifies. Default: yes.
- **Q-7** Records into STATUS only (Candidates C-1 to C-5, FOR RECORDS FR-1 to FR-4). JT-1 is posted by Tuesday after landing, after Tuesday's own corrected JT-4 for PR 295. Default: yes.
- **Q-8** C-1 to C-4 (four raw count writes outside the two functions) are NOT in this kit, and RD-1064 stays open. Default: a later commission. Alternatively Tuesday widens this kit by ADDENDUM before launch (not drafted).
- **Q-9** Jest slots 6 (`b2578-nodot/lane`) and 8 (`whole`). Default: yes.
- **Q-10** Branch `b2578/rd1064-user-table-counts`. Default: yes.
- **Q-11** D12 to D18 pin a text count as `0` followed by the text (the running total). Default: accept.

## UNMEASURED
- Not run: jest anywhere (the lane, the 39 neighbours under jest, both verifies), `npm ci`, CodeQL, gitleaks and the push.
- PREDICTED, not run: that the 37 neighbours the plain-node runner did not run stay green (P1 to P7 change text no landed cell reads).
- Not probed: C-1 to C-4.
- Not read by me: RD-1064's current Jira state. It is RELAYED; I did not read Jira.
- A real browser, real Linux, and whether any feed sends a count as text.

## NEEDS KAM
None.

## Outside-the-fences disclosure
- **Writes:** only this report, the kit, its `.measured` sidecar, and scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2578/`. None of the following: a write in NexusAI, a `.tools` change, a lock touched, a Jira or GitHub write, a card read, or HTTP to any hosted host.
- **Scratch git trees:** I made two in my scratch (`trial/ln`, `trial/wt`). I committed to `trial/wt` with `git -c user.name=trial -c user.email=trial@example.invalid`. It is a stand-in with no remote, never a project repo. I name it here because the identity rule is in DRAFTER_RULES.
- **Read-only uses inside NexusAI:**
  - git READ verbs (`cat-file`, `log`, `ls-tree`, `grep`) on `.tools/b2571/clone`;
  - `require()` of jsdom, expect and jest-mock from `.tools/b2571/clone/node_modules`;
  - read: N218's STATUS, wrappers, logs and cq.out; N217's `raw/jira/RD-1064.txt`; the lock folder;
  - copied into my scratch: `session-tools/b1375/scanlib1114.py` (its `GH_CFG` path changed) and N217's runner (via d2571's copy).
- **Fetched by GET:** one tarball of `0ea115aa` (80 MB), unpacked in my scratch.

READY-FOR-STAMP B2578: kit sha256 prefix 794ee2797fb76641, report finished after `date` printed 15:34:54 AEDT 2026-12-04
