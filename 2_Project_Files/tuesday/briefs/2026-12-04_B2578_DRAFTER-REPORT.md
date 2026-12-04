STARTABLE: YES (after the Stamp; FINAL widening on Tuesday's Q-12 answer: R-1 and R-2 are FIXED in the kit, so RD-1064 can close when this lands; BASE is main 5ae33fff604324cf04b80bf4d1deec9c74b0da0c: pull request 295 LANDED at 16:01:55 AEDT as that merge commit, re-read by GET at 16:05:40, and its tree 32d994c4 is the same tree as 0ea115aa's, so every fact measured at 0ea115aa holds byte for byte; every product and test byte is frozen in s379/d2578/frozen and was applied, reverted, compiled and run by a plain-node runner on copies; the lane ran end to end on a stand-in with a fake jest; jest itself is the seat's first measurement)

# B2578 DRAFTER REPORT (final widening): NexusAI, RD-1064's remaining count writes, seat N219

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2578_SEAT-N219_nexusai-rd1064-user-table-counts.md` (218 lines, sha256 prefix `a9df2e43933dca41` at 16:08:12). Its sidecar `.measured` has 119 claims, 119 measured; `stamp_check.py <kit>` exits 0.

This report was written by a SECOND drafter, re-commissioned after the first died with its seat's rotation. The first drafter had begun this widening at 15:51 (in `s378/d2578/`: `r4/`, `trial4/`, `tools/widen2_apply.py`, `mkmut3.py`, and a changed `frozen/`) but left no kit or report for it. I did not trust that work unchecked. I copied it into `s379/d2578/`, changed it (one number control per site, below), and re-ran every check myself. **The s378 `frozen/` folder is superseded; the kit names the s379 one.**

Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s379/d2578/`:
- `frozen/` (8 files);
- `r5/` (applied, red-first, mutant, revert and census copies, and the two control copies `ctl-k4` and `ctl-k5`);
- `trial5/` (stand-in git trees and a fake jest);
- the tools: `tools/rerun5.sh`, `split_k4.py`, `mkmut3.py`, `fill_sidecar.py`, `probe-r12.js`, `probe4.js`, `sweep.py`;
- the outputs: `rerun5.out`, `ctl.out`, `probe4-K.out`, `probe-r12-K.out`, `probe-r12-applied.out`, `census.out`, `census-rd1014.out`, `sweep-final.txt`, `sweep-base.txt`, `sweep-concat.txt`, `lines.out`, `measure.out`, `sc1.out`, `sc2.out`;
- `jira/` (JT-1 v3, JT-2, `scan.out`);
- `old/` (a copy of the sidecar before this rewrite).

Read the first drafter's s378 files read-only: `M/` (the tarball of 0ea115aa), `proto/`, its probes and outputs. Model of this drafter: Opus. Read window: 15:56:29 to 16:08:12 AEDT (`date`). load1 was 4.69 at 16:01:58.

## BLUF
- **Q-12 done: R-1 and R-2 are FIXED in this kit.** Rows P12 to P19 are frozen in `apply2578.py`. Each site was probed first, one field at a time, on `0ea115aa`:
  - **R-1** `displayRiskLevelResults` titles, 9337 (high), 9343 (medium), 9349 (low), `${totalResults}`, built as `0 += resultCount` (9209, 9218): markup gives 1 `img` per title; control 7 reads `7 total results`. Fixed by **P12, P13, P14**, cells **D24, D25, D26**, mutants **M13, M14, M15**.
  - **R-2** `showFullResultsModal`, through `insertAdjacentHTML` (2983):
    - `data.multiplier` (2928): **P15**, **D27**, **M16**;
    - `user.avgDaily` (2940): **P16**, **D28**, **M17**;
    - `user.maxExceeding` (2945): **P17**, **D29**, **M18**;
    - `user.exceedRatio` (2950): **P18**, **D30**, **M19**;
    - `user.exceedingDays` (2955): **P19** first escape, **D31**, **M20**;
    - `user.totalDays` (2955): **P19** second escape, **D32**, **M21**.
    - Each field alone gives 1 `img` (6 of 6); the control gives 0. Applied: 0 `img`, the markup shown as text (`probe-r12-applied.out`).
  - **Number controls, one per site, as Tuesday asked:**
    - **K4** (risk titles): 7 for each level, plus 0 and 1234.
    - **K5** (window): 2.5, 3, 1234, the server's text `2.0`, 0 and 30, plus the text `N/A`.
    - The first drafter's draft had one K4 for both sites. I split it.
    - Both can fail, shown on copies (`ctl.out`): a grouped low title turns `K4` red alone; a coerced ratio turns `D30,K5` red.
- **Totals:** 19 product rows (21 escapes) in 7 functions; 25 new cells (D12 to D32, K2 to K5); 21 mutants. On the plain-node runner (`rerun5.out`):
  - applied: 38 cells green;
  - red-first: exactly D12 to D32;
  - **each mutant M<k>: exactly D<11+k>, 21 of 21 red, each only its own cell**;
  - revert: `cmp` equal, 2 of 2;
  - blob-afters: index `0a6480cc`, test `065475d2`; numstat `19 19` and `197 0`.
  - Counts 6954 -> **6979** tests, suites 453 (DERIVED: 38 - 13 cells). Lane judge lines PREDICTED **62** (1 + 40 + 21).
- **Escape, not coercion, at R-1 and R-2:**
  - R-1 is the same `0 +=` sum shape as the user table: a text `"5"` reads `05` today, escaped `05`, coerced `5`.
  - R-2: **the server sends the ratio as text.** `backend/server.js` 10677 `(maxExceeding / avgDaily).toFixed(1)`, and `'N/A'` at 13098, 13605, 13729 and 13921. Coercion would print `2` for `2.0` and `0` or `NaN` for `N/A`; K5 pins both.
- **Final sweep: 43 hits over the applied file, none a raw count written as HTML.** At 0ea115aa it read 59. The 16 frame hits escaped here are the difference; R-2's other five fields carry no frame word. A concatenation scan of `'...' + x` into HTML sinks reads 0, and its planted control reads 1. **RD-1064 can close on landing**: JT-1 says so, with the sha slots.
- **Q-13 done:** JT-2, the new-ticket text for the job table's media size (6736) and scan destination (6738), is drafted for Tuesday to file. The seat files nothing.
- **Census:** two landed files already lift these functions:
  - rd1014 lifts `showFullResultsModal` (U04, the user NAME) and `displayRiskLevelResults` (U12, U13, A03, K3: the table rows);
  - rd1064-a lifts `displayRiskLevelResults` in `riskLevelSheets` (the row's sheets cell).
  - Not one cell pins an edited title or window field. Each output literal (`total results`, `times more than their average`, `Average daily`, `Max single day`, `x average`, `Days exceeding threshold`, `total days`, `Full Analysis Results`) is in 0 test files.
  - On the runner, rd1014 reads 32 of 32 at base and applied; rd778 17/17 and rd861 20/20, unchanged.
- **BASE moved during drafting (Tuesday's message):** pull request 295 merged at 05:01:55Z into `5ae33fff`.
  - Measured: the compare `0ea115aa...5ae33fff` has 0 files; the trees are equal (`32d994c4`); five blobs match by contents GET at both shas.
  - The kit now says BASE = main `5ae33fff` (the BASE RULE's first branch), HOLD 23's 295-first precondition is met, and Step 1 prints `git diff --stat 0ea115aa <BASE>` (empty PREDICTED).
  - The local b2571 clone lacks `5ae33fff` and fetching is forbidden to me, so the GitHub compare stands in for `git diff`.

## Facts re-measured with instruments (this drafter)
| fact | instrument | reading | control |
|---|---|---|---|
| heads | `gh api -X GET` 15:56:29, 16:05:40 | 295 open at 15:56; at 16:05: closed, merged, `5ae33fff`; main `5ae33fff`; `heads/b2578` 0; open PRs 0; `heads/b2571/...` still `0ea115aa` | tree of `5ab8cec8` differs (`e2b9b49a`) |
| BASE equal to 0ea115aa | compare, `git/commits` trees, `contents` x5 | files 0; tree `32d994c4` both; 5 blobs equal | |
| R-1, R-2 at base | `probe-r12.js` (`cmp` equal to s378's) | R-1 1 img x3; R-2 1 img x6 | ctl 0 |
| applied | `probe-r12-applied.out` | 0 img everywhere | |
| applier | `rerun5.sh` | BASE 21 of 21 -> `065475d2` / `0a6480cc` -> REFUSED -> APPLIED 21 -> revert cmp 2/2 | |
| behaviour | `shim.js` | 38 green; red-first D12-D32; base 13 green | K2-K5 green at red-first |
| mutants | `mut2354.py` x21 | M<k> -> D<11+k> only | undo `0a6480cc` each |
| K controls | `ctl.out` | `FAILED K4`; `FAILED D30,K5` | |
| lane | `lane2571.sh` on trial5, fake jest | 26 judge lines, 26 PASS, porcelain 0 | told D12 / D31 wrongly: `JUDGE red FAIL` |
| static | `static2578.py` | A: 15 OK PASS; K: 8 OK PASS (6979) | 4 planted: 1 FAIL each |
| census | `git grep -i` at 0ea115aa; shim2 | see BLUF | `renderPrinterDetailHtml` 1 file |
| sweep | `sweep.py`; concat scan | 43 (base 59); 0 | planted concat 1 |
| JT-1, JT-2 | the project scanner, a copy (`GH_CFG` the only diff line) | every class 0, also with underscores split; 0 non-ASCII | `controls()` ok True |
| lock base | `ls`, `od -c` at 16:07:10 | `slots-jest` `2\n`; queues 0; released b2578 0 | b2571 3 |

## Chain inputs
Unchanged in shape: every step's input is made by an earlier step or exists at BASE. The table is printed in the kit as "The chain". The frozen folder is now s379.

## D-decisions
- **D-1:** escape at the write for all 19 rows (reasons above; R-2's ratio text decides it).
- **D-2:** one cell per escape. P19 holds two escapes, so it gets D31 and D32, and M20 and M21 each remove one.
- **D-3:** **one number control per widened site, K4 and K5** (Tuesday: "a number control each"), with the server's own text shapes in K5.
- **D-4:** P12 to P19 match the END of their line, so the emoji at each line's start is never in a frozen text. That keeps committed text ASCII, and `static2578.py` checks that no non-ASCII is added.
- **D-5:** the BASE text names `5ae33fff` as expected, but the rule is unchanged, so a later main is taken by the rule with HOLD 20.

## Questions for Tuesday (each with a default)
- **Q-1** Opus builder (C3, line 93), then a G1 gate, round 1 of 2 (line 108). Default: yes.
- **Q-2** Escape, not coercion, at all 19 rows. Default: yes.
- **Q-3** 25 frozen cells in the existing rd1064-a file: tests +25, suites +0. Default: yes.
- **Q-4** The BASE RULE, unchanged; expected branch: main `5ae33fff`. Default: yes.
- **Q-5** `lane2571.sh` reused, with 21 mutants. Default: yes.
- **Q-6** The same cut as kit B2571. Default: yes.
- **Q-7** Records into STATUS only; JT-1 and JT-2 by Tuesday after landing. Default: yes.
- **Q-8** ANSWERED (15:36).
- **Q-9** Slots 6 and 8. Default: yes.
- **Q-10** Branch `b2578/rd1064-user-table-counts`. Default: yes.
- **Q-11** The cells pin running totals as text. Default: accept.
- **Q-12** ANSWERED (final widen): done as above.
- **Q-13** ANSWERED: JT-2 drafted.

## For a NEW ticket (found during the final sweep; NOT in the kit)
- **C-3** (drafted as JT-2): `renderJobTable` writes 6736 `${j.sizeDisplay}` and 6738 `${j.mode}` raw: 1 `img` each.
- **C-4** (no text drafted): a text `costPerJob` makes `toFixed` throw in both user table views (5600, 5664). It is not markup.
- **Not a finding, for the record:** `processMediaSize(job.mediaSize)` and the scan `mode` also appear at 5870 and 6121, and at 5879 and 6130. Those are CSV exports through `esc()`, not HTML.
- No other raw count site was found.

## JIRA-TEXTS (also in the kit; files in `s379/d2578/jira/`)
- **JT-1 RD-1064:** names all six places and says "so this ticket can close". Its slots are PR number, merge sha, head sha, tests, suites and `[NEW TICKET KEY]`.
- **JT-2 NEW:**
  - Summary: "Job table: the media size and the scan destination are written into the page as HTML".
  - BLUF; the two sites with their source lines at main `5ae33fff` (6736 via 6657 and 6207; 6738 via 6667); the probe (1 `img` each, control 0); the proposal.

## UNMEASURED
- Not run: jest anywhere, `npm ci`, CodeQL, gitleaks, the push.
- job-type-filter on the runner (`test.each` missing).
- Every shape outside the sweep's frame.
- A local `git diff 0ea115aa 5ae33fff` (the clone lacks the merge commit; the GitHub compare and the tree equality stand in).
- RD-1064's current Jira state (RELAYED).
- The live pane list; this drafter did not re-read it.
- A real browser, real Linux, and whether any feed sends a count as text.

## NEEDS KAM
None.

## Outside-the-fences disclosure
- **Writes:** only the kit, its sidecar, this report (each through a temp file and `os.replace`), and my s379 scratch.
- **Scratch git trees:**
  - `trial5/ln` and `trial5/wt` are copies of the first drafter's stand-in trees.
  - `trial5/wt2` is a local clone of `trial5/ln`. One commit was made there with `git -c user.name=trial` to stage K for the static check.
  - None has a remote, and none is a project repo.
  - I replaced the stand-in's `node_modules/.bin/jest` wrapper so it points at my fakejest copy.
- **Read-only uses in NexusAI:**
  - git READ verbs on `.tools/b2571/clone` (`grep`, `cat-file`);
  - `require` of jsdom, expect and jest-mock;
  - `ls` and `od` of the lock base;
  - reads of N218's wrappers, logs and STATUS.
  - No write in NexusAI, no lock, no Jira, and no GitHub write.
- **No delete:** one `rm -rf` of my own s379 copies was refused by a hook before it ran; I used fresh folder names instead.

READY-FOR-STAMP B2578: kit sha256 prefix a9df2e43933dca41, report finished after `date` printed 16:08:12 AEDT 2026-12-04
