**SECURITY-SHAPED ISSUE BEYOND B2566 F1'S SITE (F1 below): `updateUserTable` / `renderUserTable` in static/js/index.js write accumulated sheet and pixel counts raw (lines 5599, 5604, 5605, 5608-5610, 5663 at the head); a text `totalSheetsUsed` from the data makes elements (probe: 5 `img` in the one-user view, 1 in the all-users view; control 0). It is the same raw-count mechanism, it was already there before this branch (it is raw at BASE too), and this PR does not touch it. Per the commission it goes to Tuesday for a G1 decision.**

# GATE B2577 (G2, round 1 of 2): NexusAI seat N218, RD-1064 printer-detail percent, branch `b2571/rd1064-printer-detail-percent`

Reviewer: read-only G2 gate (Opus 5.5). Clocks from `date`: started Fri 4 Dec 2026 15:10:30 AEDT; heads read 15:10:38; probes 15:12:34; workflows and variables re-read 15:13:16 AEDT.
Form: commission B2577, with the form, fences and rules of B2564 -> B2550 -> B2455 (read whole), and gate B2566's VERDICT (read whole).
Writes: only this folder, plus the commission's scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s377/d2577/` (a clone of the seat's clone with K fetched from the seat's `wt`, checked out at K; `probe/probe.js`; BASE's index.js copy; PR 294's body). In NexusAI I used only read verbs and read-only `require` of jsdom from `.tools/b2571/clone/node_modules`. I took no lock and ran no jest. I ran no write verb in any project and deleted nothing.

## Heads (GET under the NexusAI GH_CONFIG_DIR, 15:10:38)
- main = `5ab8cec8ddcef3ed7b4c13428cc05ad3b45844c8` (PR 294's merge commit, parents `57d04a6a` and `6d466419`), equal to the seat's BASE. Main has not moved.
- `refs/heads/b2571/rd1064-printer-detail-percent` = `0ea115aa15dbdb3944add6c3cbe598141c11bbbb` = K, the seat's READY line.
- `compare main...K`: **ahead 2, behind 0**, status `ahead`, merge base `5ab8cec8`. Files (3): `__tests__/rd1064-a-dashboard-count-fields-are-text.test.js` +12 -0; `scripts/verify-expected-counts.json` +2 -2; `static/js/index.js` +1 -1.
- Commits: A `abb7774278c598e35ccd7c5adee05e6acfe549d5`, parent `5ab8cec8` (BASE); K `0ea115aa...`, parent A. These are as the kit says.
- Open PRs 0. Check runs on K: 1 (`audit-production-deps`, success; the branch push). There is no PR yet, so no PR build and no PR CodeQL.

## Judged item by item

1. **The site and its row: PASS.** At K, `static/js/index.js:7843` reads `<td><strong>${escapeHtml(c.percent)}%</strong></td>`, which is the kit's frozen P1 byte for byte (I decoded the `mut2571.tsv` M1 columns from base64: `do` is exactly this line back to `${c.percent}`). Blobs: index.js `988690d3` -> `3071d4d6`, and the test `26324bf6` -> `46036a51`. Both equal FOUND 5. I read every interpolation of `renderPrinterDetailHtml` (7830-7876) at K:
   - `supplyColourDot` writes the attribute through `escapeAttrValue`. Colour, capacity (`escapeHtml(c.capacity.toLocaleString())` or `-`), capacityUnit, productNumber and serialNumber all go through `escapeHtml`.
   - `${label}` is one of three constant strings. All 12 device and network fields and the licence badge are escaped. `capturedAt` goes through `new Date(..).toLocaleString()`, which gives date text or "Invalid Date".
   - **No sibling cell in that row or function is left raw.** `escapeHtml` (line 113) leaves quotes as they are. That is safe here because the percent is element text, not an attribute.
   - One more thing about the fix: the same `consBlock` template renders the Toner cartridges, Image drums and Developer tables, so P1 covers all three percents, not only toner (F5).
   - Outside this function, the same mechanism is still raw in the user table (F1).
2. **The cell is real: PASS.** Lane JSONs read by program:
   - `a1-redfirst.json`: 13 tests, 1 failed (D11). Its message reads `hostile: 1, text: "%"` against the expected `hostile 0, text MARK%`.
   - `b1-M1.json`: 13 tests, 1 failed (D11).
   - `a3-green.json`: 40 suites, 577 tests, 0 failed.
   - Judge logs: red `want ['D11'] got ['D11']` for both. `cell()` (test line 71) counts `HOSTILE` elements and reads textContent.
   - **Q-9: my own probe** (plain node and jsdom, lifting the shipped `renderPrinterDetailHtml`, `escapeHtml`, `escapeAttrValue` and `supplyColourDot`):

     | percent | K | BASE |
     |---|---|---|
     | absent | `%` | `undefined%` |
     | null | `%` | `null%` |
     | 40 | `40%` | `40%` |
     | 0 | `0%` | `0%` |
     | markup | the markup as text, 0 `img` | 1 `img`, text `%` |
     | object with `toString` `<b>x</b>` | read back as text | made a `<b>` element |

     Q-9 holds. No cell pins it (F4).
3. **Commits: PASS.**
   - A changes exactly index.js and the rd1064-a file. K changes exactly the counts file.
   - A's message is byte-equal to the frozen `msg-2571-A.txt` (sha256 `0648f398...`), checked by `cmp` of the cat-file body. It has 0 non-ASCII bytes.
   - K's message is `RD-1064: suite counts 6954 tests in 453 suites, written by the project's own command`.
   - `/usr/bin/grep -c -i -E 'B25[0-9][0-9]|N2[0-9][0-9]|seat|card|brief|ruling|decided|kam|tuesday|wednesday|owner'` gives 0 for both messages (positive control `seat N218 B2571`: 1).
   - Identity of both commits: `88359143+kamilDatasec@users.noreply.github.com | 88359143+kamilDatasec@users.noreply.github.com`. That equals `user.email` of the seat clone and of `2_Project_Files`.
4. **Counts, verify and CodeQL: PASS.**
   - K's counts read 6954 tests and 453 suites, with 453 `__tests__/*.test.js` at K. That is BASE 6953/453 plus 1 test and 0 suites, as the kit DERIVED.
   - Both logs read `VERDICT: PASS — 6954/6954 tests passed across 453 suites (jest exit 0)`, with 453 PASS-suite lines, 0 FAIL and 0 EADDRINUSE each.
   - `cq/c1/cq.out`: `results head 29 base 29`, `KEPT total 0 high+ 0`, `NEW total 0 high+ 0`, `RESULT rc 0 PASS (KEPT high+ 0, NEW high+ 0)`. `cq.rc` reads `cq rc=0`.
   - Lane: 3 acquisitions, judge lines 42 of 42 PASS. These agree with the kit's predictions.
5. **JIRA-TEXTS: one overstates (F2).**
   - JT-1, JT-2 and JT-3 agree with what landed in PR 294 as gate B2566 measured it. I re-counted the cells at K: rd1075-a 9, rd1065-a 5, rd1060-a 8, rd1064-a 13. PR 294's checks were 7 distinct names, all success. The 6953/453 suite counts were confirmed.
   - JT-4's "does the same for the last one" and FR-1's "this was RD-1064's last raw site found" overstate (F1).

## Findings

**F1 (Minor for this PR; security-shaped; it was already there before this branch, outside the diff): sheet and pixel counts in the user table are still written raw.**
- FOUND: `updateUserTable` (index.js 5512 at K) builds `user.sheets += job.totalSheetsUsed || 0` and the same for duplex, simplex and pixels (5547-5554). When the value is text, `+=` joins it on as text (`0<img…>`). The one-user branch then writes `${stats.sheets}` (5599), `Simplex Sheets: ${stats.simplexSheets}` (5604), `Duplex Sheets: ${stats.duplexSheets}` (5605) and three `.toLocaleString()` pixel cells (5608-5610) raw into `tbody.innerHTML`. `toLocaleString` on a string gives the string back. `renderUserTable` writes `${u.sheets}` (5663) raw. The jobs come from the server JSON (`printJobs = data.printJobs`, line 1337). `printJobs`/`scanJobs` are `++` counters (safe), and `cost.toFixed` throws on text rather than injecting.
- TESTED: `probe/probe.js` lifts the shipped `updateUserTable` and `renderUserTable` (helpers stubbed: `getFilteredData`, `calculateJobCost`, pagination, `userNameWithInfo` = escapeHtml).
  - With the text value: K gives 5 `img` (one-user view) and 1 `img` (all-users view).
  - Control with the count 5: 0 and 0, sheets cell "5".
  - BASE is identical, so this is not a regression.
  - NOT tested: whether any data source sends these fields as text (UNMEASURED, as with the supply percent), a real browser, and other raw count writes beyond these two functions. I swept only `${…percent…}` interpolations: the 3 other hits (3842 `Math.round`, 5600 and 5664 `toFixed`) are numeric.
- HOW: `node probe.js <index.js> <jsdom>` against K and against BASE's index.js (`git show 5ab8cec8:static/js/index.js`).
- Effect: this does not block this landing. **RD-1064 should not be closed on this PR**, or the user table needs its own ticket. Whether this needs a G1 is Tuesday's call (first line).

**F2 (Minor): JT-4 and FR-1 claim this PR finishes RD-1064.**
- Sentences that overstate:
  - JT-4: "does the same for the last one, the toner percent of the printer detail". (Its earlier line "the toner percent" is correct but narrower than the fix: F5.)
  - STATUS FR-1 (STATUS:214): "this was RD-1064's last raw site found".
  - The kit's title, "RD-1064'S LAST RAW WRITE", says the same.
- Suggested JT-4 wording: "does the same for the toner percent of the printer detail … Not changed here: the user table's sheet and pixel counts (index.js 5599-5610, 5663) are still written raw."
- TESTED: F1's probe. HOW: read JT-4 (kit line 124) and STATUS lines 213-216.

**F3 (Minor, records): STATUS header and BLUF were never finished.**
- FOUND: STATUS line 1 still reads `B2571 STATUS (placeholder, Step 0 running)`, and `## BLUF` (line 7) still reads `- (filled at READY)`. The kit's STATUS FILE section lists BLUF as a section. Everything else in READY is present: PRIOR WORK, NOT TESTED, DEFAULTS PENDING, last line `READY B2571: 0ea115aa…`.
- HOW: `Read` of the STATUS, 430 lines, whole.

**F4 (Info): Q-9 (absent or null percent shows `%`) is measured but pinned by no cell.**
- D11 plants only MARK, 40 and 0. My probe and the drafter's FOUND 6 both measured absent and null as `%`. The commit message states the change. A later edit could bring back `undefined%` with every cell green. Low risk; nothing needs to change now.

**F5 (Info): the fix covers more than "toner".**
- `consBlock` (7835) renders the Toner cartridges, Image drums and Developer tables from one template, so P1 escapes the percent of all three. D11 drives a `tonerCartridge`. The commit message, JT-4 and the PR title name only the toner cartridge. This understates; it does not overstate.

**F6 (Info): the push's rc was masked by a pipeline filter (seat-disclosed, STATUS:206).**
- Superseded: my GET read `refs/heads/b2571/rd1064-printer-detail-percent` = K, and `compare` reads ahead 2 behind 0.

## Deploy (re-read 15:10-15:13)
- `deploy-demo.yml` at K is blob `597b3487`, unchanged from BASE. It runs `on: push: branches: [main]` (lines 26-28), with `paths-ignore` covering only `**.md`, `docs/**` and `tests/**` (29-32). So a landing STARTS it, because it touches `static/**` and `__tests__/**`.
- Both jobs are gated `vars.CI_DEPLOY_ENABLED == 'true'` (lines 53 and 91). Repository variables 0, organisation variables 0, environment `demo` 0, `dev` 0. The newest deploy-demo run (main `5ab8cec8`, push) concluded `skipped`. Its jobs will skip.
- `deploy.yml` runs on `workflow_dispatch` only (lines 14-15). This review deployed nothing.

## Not tested by this gate
- The PR's hosted build and CodeQL (no PR yet).
- I did not re-run jest: the commission fences it. I read the seat's JSONs and logs instead.
- Real Linux, a real browser, and whether any feed sends a text percent or a text sheet count.
- Raw count writes elsewhere in index.js beyond the percent sweep and the user table.

## Landing
See `landing.txt`. Open the PR (base main), wait for its hosted build and CodeQL to read green with at least the 7 check names (HOLD 23), then merge by MERGE COMMIT pinned to `0ea115aa15dbdb3944add6c3cbe598141c11bbbb`. Never squash, never rebase (CLARIFICATIONS.md:2067). Do not close RD-1064 on it (F1, F2).

GATE B2577-N218: GO WITH FINDINGS @ 0ea115a
