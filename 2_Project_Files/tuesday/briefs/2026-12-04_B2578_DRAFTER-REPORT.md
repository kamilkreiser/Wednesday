STARTABLE: YES (after the Stamp; WIDENED on Tuesday's answer to Q-8; BASE is pull request 295's head 0ea115aa, NOT main: 295 was open and unmerged at 15:48:54, so the kit's BASE RULE picks 0ea115aa unless 295 has landed by the seat's Step 1, then main; every product and test byte is frozen and was applied, reverted, compiled and run by a plain-node runner on copies; the reused lane ran end to end on a stand-in with a fake jest; jest itself is the seat's first measurement; RD-1064 still does NOT close on this landing: the whole-file sweep found two more raw count places, R-1 and R-2, outside the four Tuesday brought in (Q-12))

# B2578 DRAFTER REPORT (widened): NexusAI, RD-1064's remaining count writes, seat N219

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2578_SEAT-N219_nexusai-rd1064-user-table-counts.md` (193 lines, sha256 prefix `05784f9dcb9532fa` at 15:48:54). Its sidecar `.measured` has 116 claims, 116 measured; `stamp_check.py <kit>` exits 0.

Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2578/`:
- `frozen/` (8 files);
- `M/` (the tarball of 0ea115aa);
- `r3/`: the applied, red-first, mutant, revert and census copies, all made by `tools/rerun.sh`, output `rerun3.out`;
- `trial3/` (stand-in git trees and a fake jest);
- the tools: `tools/probe4.js`, `probe-extra.js`, `probe-coerce.js`, `probe-coerce2.js`, `probe-cost.js`, `sweep.py`, `mkmut2.py`, `widen_apply.py`;
- the outputs: `sweep-dispo.txt`, `probe4-K.out`, `probe-extra.out`, `probe-coerce*.out`;
- `jira/JT-1_RD-1064.v2.txt`;
- `_quarantine/`: the first draft's kit, its sidecar, frozen files, and the first widened round (`round2a`, which failed the static checker's card scan; see FOUND 11).

Model of this drafter: Opus. Read window: 15:20:36 to 15:48:54 AEDT (`date`), widened from 15:36:05. load1 was 4.99 at 15:48.

## BLUF
- **All four sites Tuesday brought in were probed first, and all four are raw.** The method was gate B2577's `probe.js` form: lift the shipped function into vm + jsdom, plant markup, count `img`, run a numeric control (`probe4-K.out`).
  - 5501 Total Impressions value: control `1237`; markup 1 `img`.
  - 5503 its simplex and duplex line: control `Simplex: 3 | Duplex: 1234`; markup 1 `img`, for either field.
  - 6489 user detail sheets: control `1234`; markup 1 `img`, for a print job or a scan job.
  - 6735 job table sheets, end to end through `updateJobTable`: control `1234`; markup 1 `img`, for a print job or a scan job.
  - Each is fixed through `escapeHtml` (P8 to P11). Line 5503 holds two escapes, so it has two cells.
- **Totals:** 11 product rows, 12 escapes; 14 new cells (D12 to D23, plus the controls K2 and K3); 12 mutants. On the plain-node runner:
  - applied: 27 cells green;
  - red-first: exactly D12 to D23;
  - each mutant M<k>: exactly D<11+k>, 12 of 12;
  - revert: `cmp` equal.
  - Counts 6954 -> 6968 tests, suites 453 (DERIVED: 27 - 13 cells). Lane judge lines PREDICTED 53 (1 + 40 + 12).
- **Escape, not coercion, at every site.** I measured both (`probe-coerce.js`, `probe-coerce2.js`):
  - numbers read the same either way;
  - coercion turns a text count into a wrong figure (`"12 pages"` reads `0`, `"5"` summed reads `5` instead of today's `05`);
  - escaping keeps today's display for everything but markup.
- **The whole-file sweep has 47 hits, each with a disposition** (below). **TWO raw count places remain, both probed:**
  - **R-1** `displayRiskLevelResults` titles, `${totalResults}` (9337, 9343, 9349), summed `0 + resultCount` from the server: 1 `img`.
  - **R-2** `showFullResultsModal` (2928 to 2955): six numeric fields from the chat answer, written by `insertAdjacentHTML`: 6 `img`.
  - **So RD-1064 cannot close when this lane lands, unless Tuesday widens once more or moves R-1 and R-2 to their own ticket (Q-12).** JT-1 names both and says the ticket stays open. The kit also carries the one-sentence swap for the case where they are fixed.
- **Two more raw writes found beside 6735, NOT counts:** the job table's media size (6736) and scan destination (6738), 1 `img` each. They are text fields, outside RD-1064's property; Candidate C-3 (Q-13).
- **Census:** the five edited functions are read by rd778, rd861 and job-type-filter. Before and after the change, the runner reads rd778 17 of 17 and rd861 20 of 20 green. job-type-filter needs `test.each`, which the runner lacks, so I did not run it; it reads `updateJobTable`'s source, which this kit does not edit. No landed cell pins an edited count cell.

## Per-site dispositions (Tuesday's four)
| site | probe (control / markup) | disposition | why escape |
|---|---|---|---|
| 5501 `updateMetrics` tile value `${simplexSheets + duplexSheets}` | `1237` / 1 img | RAW -> P8, cell D19, mutant M8 | coercion: a text sum shows `0` or `NaN`; escape keeps today's figures |
| 5503 its line, simplex | `Simplex: 3` / 1 img | RAW -> P9 (first escape), cell D20, mutant M9 | as above |
| 5503 its line, duplex | `Duplex: 1234` / 1 img | RAW -> P9 (second escape), cell D21, mutant M10 | as above |
| 6489 `openUserDetail` `<td>${sheets}</td>` | `1234` / 1 img (print and scan) | RAW -> P10, cell D22, mutant M11 | coercion turns a text count into `0`; the page total above already coerces by design (6447), and the row shows what the job holds |
| 6735 `renderJobTable` `<td>${j.sheetsDisplay}</td>` | `1234` / 1 img (print and scan; end to end via `updateJobTable`) | RAW -> P11, cell D23, mutant M12 | as 6489; the escape sits at the write, so the sort's `sheetsNum` is untouched |
No site was found to be not raw.

## The sweep (frame and every hit)
- **Program:** `tools/sweep.py` over the applied `static/js/index.js` (blob `f098cdf8`).
- **What it matches:** every `${...}` on one line (one level of nested braces) whose expression matches `/sheets|pixel|percent|capacity|count|total|pages|jobs|impression/i`, and that is not wrapped by `escapeHtml(`, `escapeAttrValue(`, `formatNumber(`, `formatCurrency(`, `formatCost(`, `Number(`, `Math.`, `parseInt(` or `parseFloat(`, and does not end in `.toFixed(n)`.
- **Result:** 551 interpolations, 47 hits. Before the kit there were 59; the 12 escapes are the difference.

| # | line | expression | disposition |
|---|---|---|---|
| 1 | 238 | `retryCount + 1` | not HTML (debugWarn) |
| 2-3 | 895 | `issueCount`, plural choice | number (`status.issues.length`, 891); constant |
| 4-5 | 2364, 2375 | top lists `formatNumber(u.sheets \|\| 0)` | number format (`formatNumber` returns `'0'` for NaN) |
| 6-7 | 2827, 2834 | `data.totalUsers`, `user.totalDays` | not HTML (clipboard `writeText`, 2838) |
| 8 | 2921 | `data.totalUsers` (modal title) | number-gated: stored only when `fullData.totalUsers > 10` (3200); markup compares false (DERIVED) |
| **9** | **2955** | **`user.totalDays`** | **RAW: R-2** (probe: 6 img with its five sibling fields) |
| 10 | 3211 | `fullData.totalUsers` | number-gated (same `if` at 3200) |
| 11 | 4013 | scan/print choice | constant |
| 12-13 | 5139, 5162 | avg daily | not HTML (debugLog) |
| 14-15 | 5464 | colour and B&W shares | `toFixed` or 0 |
| 16-17, 19-20 | 5597, 5598, 5661, 5662 | print and scan jobs | counters |
| 18 | 5600 | `duplexPercent` | `toFixed` or 0 (probe-cost: `0%` with text sheets) |
| 21 | 6400 | `d.count` | counter (6348) |
| 22-23 | 6656, 6663 | `sheetsNum` into `sheetsDisplay` | not a sink; written at 6735 through `escapeHtml` (P11) |
| 24-25, 29-30 | 7468, 7844 | capacity, unit | escaped (pull request 294) |
| 26 | 7563 | `sheets` in an alert issue | number-gated (`sheets > 1000`, 7559; DERIVED) |
| 27-28 | 7702, 7736 | page counts | `textContent` |
| 31-32 | 8333 | import counts | `alert()` |
| 33-39 | 9124, 9164 (x4), 9219, 9225 | query counts | not HTML (debugLog) |
| 40, 42, 44 | 9337, 9343, 9349 | `queryCount` | number (`data.length`, 9245) |
| **41, 43, 45** | **9337, 9343, 9349** | **`totalResults`** | **RAW: R-1** (`0 + resultCount`, 9218; probe: 1 img, control `7 total results`) |
| 46-47 | 9406 | totals | not HTML (debugLog) |

Found by reading hit 9's template, outside the frame's words: 2928 `data.multiplier`, 2940 `user.avgDaily`, 2945 `user.maxExceeding`, 2950 `user.exceedRatio` and 2955 `user.exceedingDays`, all RAW (R-2).

**Not swept (outside the frame):**
- interpolations split over lines or nested deeper than one level;
- string concatenation (`'...' + x`);
- expressions with no count word, apart from R-2's five;
- every other `static/js/*.js` file and `static/*.html`.

## Facts re-measured with instruments (additions to the first draft; the first draft's rows stand)
| fact | instrument | reading | control |
|---|---|---|---|
| heads | `gh api -X GET` 15:48:54 | main `5ab8cec8`; PR 295 open, merged false, head `0ea115aa`; `heads/b2578` 0 | |
| four probes | `probe4.js` on 0ea115aa | 5501, 5503 (both), 6489, 6735: 1 img each; plus text 6736, 6738 | numeric control 0 img each |
| R-1, R-2 | `probe-extra.js` on applied | R-1 1 img; R-2 6 img | R-1 `7 total results`, R-2 0 img |
| applier | `rerun.sh` | BASE 13 of 13 -> blob-afters `f25e92cd` (test), `f098cdf8` (index) -> REFUSED -> APPLIED 13 -> revert cmp 2/2 | |
| behaviour | `shim.js` | applied 27 green; red-first D12-D23; base 13 green | K2, K3 green at red-first |
| mutants | `mut2354.py` x12 | M<k> -> D<11+k> only | undo `f098cdf8` each |
| lane | `lane2571.sh` on trial3, fake jest | 17 judge lines, 17 PASS, porcelain 0 | told D12 / D22 wrongly: `JUDGE red FAIL` |
| static | `static2578.py` | A: 15 OK PASS; K: 8 OK PASS (6968) | 4 planted: 1 FAIL each |
| census | `git grep`; shim2 | rd778 17/17, rd861 20/20 at both | `renderPrinterDetailHtml` 1 file |
| JT-1 | scanner copy | every class 0, also with underscores split | `controls()` ok True |

## Chain inputs
Unchanged from the first draft. Every step's input is made by an earlier step or exists at BASE; the table is printed in the kit as "The chain".

## D-decisions
- **D-1:** escape at the write for all eleven rows (reasons in the table above).
- **D-2:** one cell per escape, so 5503 gets two cells, D20 and D21. Each mutant M9 and M10 removes one escape from the whole applied line, so each turns only its own cell red.
- **D-3:** the user detail and the job table cells read one job's value, so the planted text reads back exactly. The tile and the user table pin running totals (`0` then the text).
- **D-4:** D23 drives `updateJobTable` end to end (with `renderJobTable` and `processMediaSize` lifted beside it), not `renderJobTable` with a hand-made row, so the cell covers the path that copies the job's sheets.
- **D-5:** the tile is found by its `.metric-label` text, not the `metric-card` class, and the cells say "tile". The project's static card scan (the `\bcard\b` pattern) fired on the first widened draft: 12 hits, `STATIC P-A FAIL`. The rename fixed it, and that run is quarantined.
- **D-6:** R-1, R-2 and the job table's text fields are named, not fixed. Tuesday's answer brought in C-1 to C-4 only.

## Questions for Tuesday (each with a default)
- **Q-1** Opus builder (C3, line 93), then a G1 gate, round 1 of 2 (line 108). Default: yes.
- **Q-2** Escape, not coercion, at all eleven rows. Default: yes.
- **Q-3** Fourteen frozen cells in the existing rd1064-a file: tests +14, suites +0. Default: yes.
- **Q-4** The BASE RULE, unchanged. Default: yes.
- **Q-5** `lane2571.sh` reused, with twelve mutants. Default: yes.
- **Q-6** The same cut as kit B2571. Default: yes.
- **Q-7** Records into STATUS only; JT-1 posted by Tuesday after landing, after the corrected JT-4 for PR 295. Default: yes.
- **Q-8** ANSWERED by Tuesday at 15:36: widen with C-1 to C-4. Done.
- **Q-9** Slots 6 and 8. Default: yes.
- **Q-10** Branch `b2578/rd1064-user-table-counts`. Default: yes.
- **Q-11** The cells pin running totals as text. Default: accept.
- **Q-12** R-1 (`displayRiskLevelResults` titles, 3 lines, one expression) and R-2 (`showFullResultsModal`, 6 fields) are not in this kit, so RD-1064 stays open. Default: not in this kit.
  - The alternative is to widen once more by ADDENDUM, before launch: about 2 rows, 4 to 7 cells and as many mutants, of the same form. Then JT-1 takes the closing sentence the kit spells out.
  - Or Tuesday moves R-1 and R-2 to a new ticket. Then RD-1064 closes on its dashboard count fields, and the JT sentence changes.
- **Q-13** The job table's media size and scan destination (6736, 6738) are raw TEXT fields, not counts. Default: a new ticket (the RD-1014 shape), not this kit.

## UNMEASURED
- Not run: jest anywhere, `npm ci`, CodeQL, gitleaks, the push.
- job-type-filter on the runner (`test.each` missing).
- Every file and shape outside the sweep's frame.
- Not read by me: RD-1064's current Jira state. It is RELAYED.
- A real browser, real Linux, and whether any feed sends a count as text.

## NEEDS KAM
None.

## Outside-the-fences disclosure
- **Writes:** as in the first draft. Only the kit, its sidecar, this report (each rewritten through a temp file and `os.replace`), and my scratch.
- **Scratch git trees:** two more stand-in trees (`trial3/ln`, `trial3/wt`), committed with `git -c user.name=trial`. They have no remote and are not project repos.
- **Read-only uses in NexusAI:** as before (git READ verbs on `.tools/b2571/clone`, `require` of jsdom, expect and jest-mock). No write in NexusAI, no lock, no Jira, and no GitHub write.
- **Quarantine, not delete:** superseded drafts and runs were moved into `_quarantine/` in my scratch.

READY-FOR-STAMP B2578: kit sha256 prefix 05784f9dcb9532fa, report finished after `date` printed 15:48:54 AEDT 2026-12-04
