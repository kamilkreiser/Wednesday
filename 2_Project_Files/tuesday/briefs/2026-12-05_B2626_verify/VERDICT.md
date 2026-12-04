# GATE B2626 (G1, round 1 of 2): NexusAI PR 299, seat N221, kit B2620D, RD-1080. NOT YET LANDED

Reviewer: read-only G1 gate (Opus 5.5). Clocks from `date`: started Sat 5 Dec 2026 09:46:52 AEDT, heads read 09:47:01, last check-run read 09:50:16 AEDT.

The form is commission B2626, using the method, limits and VERDICT shape of gate B2597 (its commission and VERDICT read whole). I read kit B2620D lines 1-131 (header, WHY, FOUND 1-15, THE PROPERTY, THE DESIGN, SCOPE, REFUSE, HOLDS, THE STEPS, RECORDS) and the seat STATUS whole (365 lines).

What I wrote:
- this folder;
- the scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s405/g2626/`. It holds:
  - `repo`: a `--no-hardlinks --no-checkout` clone of the seat's clone `.tools/b2620d/clone`, which holds 626e1789, 2b0db138 and a03cad6b;
  - per-SHA files under `trees/` (head, base, M1-M6);
  - tools: `shim.js` (the drafter's, cmp-equal), my own `census.py`, `mutate.py` and `probe.js`.

What I did in NexusAI: git read verbs only (`clone` from the seat's clone), file reads of the seat's `logs/verify-linux-update.log` and `_quarantine/vf/verify-expected-counts.json`, and a read-only `require` of jsdom, expect and jest-mock from `.tools/b2620d/clone/node_modules`. I did not run jest, take a lock, or write to GitHub, Jira, mail or the board. I deleted nothing. GitHub reads were GETs under the NexusAI `GH_CONFIG_DIR`.

Runner: Node v26.13.0, plain node over jsdom. It is not jest and not a browser.

## Heads (GET 09:47:01; re-read 09:50:16)
- PR 299: `open`, merged `false`, mergeable_state `blocked` then `unstable` (one check still running).
  - Head `626e17894148114e3407e6eeed9fd179ab58490b`, base `a03cad6b82fd025a7f4a1f6b607935b94db15c90`.
  - Branch `b2620d/job-table-size-and-mode-text`, 2 commits, +155 -5, 3 files.
- main = `a03cad6b`, unmoved at both reads.
- Commits:
  - A = `2b0db138`, parent a03cad6b;
  - K = `626e1789`, parent A;
  - author email equals committer email in each commit (emails not printed).
- Blobs at head:
  - `index.js` `996c4e35` (= the kit's FOUND 6 blob-after);
  - test `d9dc0ad7` (= FOUND 7; sha256 `9edf04ac...` = the frozen table);
  - counts `0320227d`.
- **Checks on the head (09:50:16):**
  - CodeQL success ("No new alerts in code changed by this pull request"; it read `neutral`, "1 configuration not found", at 09:47:13 before the analyses finished);
  - Analyze (javascript-typescript), (actions) and (python) success;
  - scan success;
  - audit-production-deps success (2 runs);
  - **build `in_progress`**.
  - Files: `pr299-checks-last.json` (and `pr299-checks.json`, the first read).

## The six questions

**(1) Both cells now render the value as text: PASS.**
- `probe.js` lifts the shipped `updateJobTable`, `renderJobTable`, `processMediaSize`, `userNameWithInfo`, `escapeHtml` and `escapeAttrValue` from each tree, with collaborators stubbed. It renders one print row (value in `mediaSize`, size cell [6]) and one scan row (value in `scanDestination`, mode cell [8]).
- It tests 28 values:
  - `<`, `>`, `&`, `"` and `'` alone and inside text;
  - `Tabloid & "Ledger" 'x'`;
  - `<img src=x onerror="g()">`, `<b>x</b>`, `</td><td>extra`, `</tbody></table><img src=x>`, `<script>`, `<svg onload>`, `<!-- x`, `<td>`, `"><img src=x>`, `'><img src=x>` and `<iframe>`;
  - entity-shaped text `a&amp;b`, `a&lt;b`, `a&quot;b` and `a&#039;b`;
  - a no-break space;
  - empty.
- Pass condition for each value: 10 cells, 1 row, the same number of elements in the tbody as an ordinary row, the cell's `textContent` exactly the expected text (`processMediaSize(v)` for size; `v` or the `Digital` fallback for mode), and the element after the table still present.
- HEAD 996c4e35: 0 bad of 28 at the size cell and 0 bad of 28 at the mode cell.
- BASE a458c19c (red control): 16 bad of 28 at each cell.
  - Every value holding `<` adds an element or a cell, or swallows the rest of the row (`<!-- x` leaves 7 or 9 cells).
  - Every entity-shaped value decodes.
  - Every bare `&`, quote and apostrophe reads back fine at BASE too, as expected.
- File: `q1-probe-head-vs-base.txt` (probe source inside).
- NOT tested: a real browser or its CSP, real Linux, a live feed (C-1).

**(2) `escapeHtml` is the right helper for this context: PASS. Neither value reaches an attribute.**
- Body (index.js 113-118, unchanged by this PR): null or undefined gives `''`; otherwise `div.textContent = text; return div.innerHTML`. That is the HTML serializer's text-node escape: `&`, `<`, `>` and U+00A0 are escaped, and quotes are left as they are.
- Both cells are `td` element content. In element content the tokenizer only leaves the data state at `<` and decodes only `&` references, so escaping those two is sufficient. Quotes are inert there. This is derived from the spec and checked in jsdom (`q2-escapehtml.txt` prints the shipped body's output for `<`, `>`, `&`, `"`, `'`, nbsp, `<img ...>`, `</td>`, null, undefined and 0).
- Every use of `sizeDisplay` and `mode` in `updateJobTable`/`renderJobTable` at head is listed in `q2-escapehtml.txt`: the assignments (6657, 6659, 6665, 6667), the row object (6682, 6684), the sort keys (6719, 6721, compared as raw lower-cased text, not written) and the two `td` sites (6736, 6738).
- No `title=`, `data-*` or other attribute carries either value. `displayJobsForPage` only toggles `style.display`. The `jobTableBody` id has 2 readers, both listed (6694, 7740).

**(3) Census: no other data value is written raw in the row template. 0 new findings.**
- Frame: the single template literal from `const allJobRows = data.map(j => \`` to its closing `` `); `` (index.js 6728-6741 at both SHAs). One template serves both the print and the scan branch of `updateJobTable`. Every `${...}` is classified: escaped if it starts `escapeHtml(` or `userNameWithInfo(`, raw otherwise.
- HEAD: 12 interpolations, 6 escaped, 6 raw.
- Positive control BASE: 12 interpolations, 8 raw, including 6736 `j.sizeDisplay` and 6738 `j.mode`.
- Each HEAD raw value traced to its assignment (read):
  - 6730 `j.time`: `timeDateObj.toLocaleString()` of a Date (6633).
  - 6732 `j.type` (twice): the literal `'Print'`/`'Scan'` written after the `...job` spread (6565, 6566), so the job's own `type` cannot override it. `applyJobTypeFilter` only filters (`static/js/job-type-filter.js`, read).
  - 6733 `j.statusBadge`: four literals (6642-6649).
  - 6737 `j.ecoMode`: `'Yes'`/`'No'` (6658) or `'N/A'` (6666).
  - 6739 `j.costDisplay`: `toFixed(2)` (6660, 6668) of `calculateJobCost(job).totalCost || 0`. That is a product of numbers (4081-4100), so the result is a number or NaN, never a string from the data.
  - The print branch's `mode` is `'Duplex'`/`'Simplex'` (6659). The scan branch's `sizeDisplay` is `fSize.toFixed(2) + ' MB'` or `'N/A'`. Both are escaped now anyway.
- This agrees with the seat's frozen `census2620.py` (STATUS `## Census`: `escaped 4 constant 6 defect 2` at BASE, `escaped 6 constant 6 defect 0` at head).
- Outside the frame, read only and not a census: the `openUserDetail` row template (6476-6483) and `showUserInfoModal`'s recent-jobs row (6419) write every data string through `escapeHtml`. Their raw values are literals, a `toFixed` and a counter.
- File: `q3-census.txt` (census source inside).

**(4) The cells: PASS. One survivor class (F1).**
- Head: `CELLS 6 FAILED -`.
- The head test over BASE's product: `FAILED D1,D2`, exactly the kit's red-first set, with K1 to K4 green.
- Mutation (my own `mutate.py`, one exact replacement over the head file, count 1, `node --check` rc 0 each):
  - **M1** (6736 back to `${j.sizeDisplay}`, blob `5c50b510` = the seat's M1): red **D1** only.
  - **M2** (6738 back, blob `f210fabe` = the seat's M2): red **D2** only.
  - M5 (size double-escaped): red D1, K2.
  - M6 (mode cell writes the size): red D2, K1, K2.
  - **Survivors:** M3 and M4 (each site escapes `<` only, not `&`) stay green (F1).
- The seat's jest lane, as STATUS `## Lane` relays it:
  - red-first exactly D1,D2;
  - M1 red exactly D1, M2 exactly D2;
  - 42 green files, 615 tests;
  - 45 of 45 judge lines PASS.
  - My plain-node readings agree with it. I did not re-run jest.
- File: `q4-cells-and-mutants.txt`.

**(5) The counts file is the project command's output: PASS.**
- The diff touches `_updated`, `tests` (6986 to 6992) and `suites` (454 to 455) only. `_why` is unchanged.
- The head blob `0320227d` equals the seat's quarantined linux-update output (`.tools/b2620d/_quarantine/vf/verify-expected-counts.json`, same blob, cmp rc 0).
- Re-running the writer (`scripts/verify-suite.sh` 320-333 at head: `JSON.stringify(e, null, 2) + "\n"`) over BASE's file with 6992, 455 and the head `_updated` gives identical bytes (cmp rc 0). Control: with tests 6993, cmp rc 1.
- Arithmetic:
  - suites: top-level `__tests__/*.test.js` is 454 at BASE and 455 at head (`__tests__/helpers/` is in `testPathIgnorePatterns`);
  - tests: the new file has 6 indented `test(` cells, so 6986 + 6 = 6992.
- Seat log `verify-linux-update.log` line 27903: `VERDICT: PASS — 6992/6992 tests passed across 455 suites (jest exit 0)`, with EADDRINUSE 0 and 455 PASS-suite lines.
- `_updated` 2026-12-04T22:18:08.912Z = 09:18:08 AEDT, the STATUS Step-6 end clock.
- I did not run the suite myself.
- File: `q5-counts.txt`.

**(6) Messages and body name no person and no ruling. Nothing changes outside the three files. One Info wording point (F2).**
- A case-insensitive grep of the commit messages and the PR body for `kam|kreiser|tuesday|wednesday|ruling|ruled|decided|approved|N221|B26xx|b2620|card|seat|owner` finds 0 and 0. Controls: `RD-1080` 2 in the messages, `escapeHtml` 1 in the body.
- The messages are plain ASCII (0 bytes above 127). The body's 4 such bytes are the attribution emoji.
- Commit A's claims, each shown by the STATUS or the diff:
  - the two cells through `escapeHtml`, as the status, printer and sheets cells (RD-1064);
  - `escapeHtml` and the other cells unchanged (escapeHtml bytes identical, product numstat 2 2);
  - 6 cells;
  - D1 and D2 each fail before the change and again when their own line is put back;
  - K1 to K4 controls.
- Commit K's claim (the project's own command) is confirmed by (5).
- PR body: "two commits on main a03cad6b", "the existing escapeHtml" and "lands by merge commit (never squash), after its QA gate" are true. "a value from a device" is not shown by the STATUS (F2).
- `git diff --name-status a03cad6b 626e1789`: exactly `A` the test file, `M` the counts file, `M` index.js.
  - Per commit: A = index.js 2 2 plus the test 150 0; K = the counts file 3 3.
  - The product diff is exactly the two wrapped values.
- Files: `q6-commit-messages.txt`, `q6-pr299-body.txt`, `q6-product-diff.txt`.

## Findings (Blocker 0, Major 0, Minor 0, Info 3)

**F1 (Info): the cells do not pin `&` handling at the two sites.**
- FOUND: a site that escapes `<` but not `&` (M3 at the size cell, M4 at the mode cell) leaves all 6 cells green. K2's ampersand is followed by a space, which the parser reads as a plain `&` either way.
- TESTED: under M3 my probe reads `a&amp;b`, `a&lt;b`, `a&quot;b` and `a&#039;b` back decoded (4 bad) with 0 elements added. Head reads all four exactly.
- Effect: only how the value displays. No element can be added without `<`. The product is correct today.
- NOT tested: under jest.
- Optional: add `a&lt;b` to D1 and D2 or K2.

**F2 (Info): the PR body's "a value from a device" is not shown by the STATUS.**
- The STATUS (C-1) and the kit's PROPERTY (i) record who writes a media size or scan destination (the print log feed / Log Analytics source) as UNMEASURED.
- "A value from the print log" or "a value from the job data" would match the record.

**F3 (Info): this gate's instrument and the check still running.**
- My cell, mutant and probe readings come from plain node over jsdom, not jest and not a browser. They agree with the seat's relayed jest lane.
- The hosted `build` was still `in_progress` at 09:50:16. Its result is not part of this verdict. The PR lands by merge commit only after it is green.

## Not tested by this gate
- jest itself, and the whole suite (relayed from the STATUS; the counts check in (5) is by bytes and arithmetic);
- a real browser and the page's CSP; real Linux beyond the hosted build (still running);
- who writes `mediaSize` or `scanDestination`, and whether any feed sends markup (C-1);
- a census beyond the frame: other tables were read only in part (named in (3)).

## Records
- PR 299 may land by merge commit, pinned to 626e1789, once `build` is green.
- No new ticket from the census.
- F1 and F2 are optional test hardening and wording, not a fix round.

GATE B2626-N221: GO WITH FINDINGS @ 626e178
