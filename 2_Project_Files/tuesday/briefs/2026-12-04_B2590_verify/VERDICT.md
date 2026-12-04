**SECURITY-SHAPED ISSUE BEYOND THIS PR (F1): two row attributes in `static/js/index.js` are built as `data-arg="' + escapeHtml(<hostname>) + '"` (lines 8025 and 8058, the same at BASE). `escapeHtml` leaves `"` as it is, so a hostname holding a quote closes the attribute and adds new ones (probe: `data-g2590` added at head and at BASE; control `MFP-01` adds none). It is a text field, not a count, so it sits outside RD-1064 and outside this diff. It goes to Tuesday for a new ticket and a G1 decision.**

# GATE B2590 (G1, round 1 of 2): NexusAI PR 296, seat N219, kit B2578, RD-1064. ALREADY LANDED

Reviewer: read-only G1 gate (Opus 5.5). Clocks come from `date`: started Fri 4 Dec 2026 21:18:18 AEDT, heads read 21:18:45, last probe 21:23:07 AEDT.

The form is commission B2590, using the method, fences and VERDICT shape of B2577 (both read whole), the kit B2578 (219 lines, read whole) and the B2577 VERDICT (read whole). I read the seat STATUS by section: BLUF, Lane, Verify, CodeQL, Candidates, FOR RECORDS and Corrections, plus the last line.

What I wrote:
- this folder;
- the scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s385/g2590/`, which holds a clone of the seat's clone checked out at c97d77a3, per-SHA copies of `index.js` under `trees/`, the probes, the mutator and the sweeps.

What I did in NexusAI: git read verbs only, and a read-only `require` of jsdom, expect and jest-mock from `.tools/b2578/clone/node_modules`. No jest, no lock, no GitHub, Jira, mail or board write, and nothing deleted. GitHub reads were GETs under the NexusAI `GH_CONFIG_DIR`.

Runner: the drafter's plain-node `shim.js` (copied into my scratch) over jsdom, under Node v26.13.0 (PATH). It is not jest. The seat's jest lane is cross-checked below.

## Heads (GET, 21:18:45)
- PR 296 state: `closed`, merged `true`, merged at 2026-12-04T10:17:23Z.
  - Head: `c97d77a3b42d0f25525c26d0942dbd24af0e5754`.
  - Base: `5ae33fff604324cf04b80bf4d1deec9c74b0da0c`.
  - Merge commit: `b33058810396feeea18d36ce74198a893775a315`, parents `5ae33fff` and `c97d77a3`.
- The merge commit's tree `579f0864...` equals c97d77a3's tree (`git rev-parse c97d77a3^{tree}`). So what landed is the head, byte for byte.
- `main` = `b3305881`, unmoved.
- Commits:
  - A = `a80d5e4c`, parent 5ae33fff.
  - K = `c97d77a3`, parent A.
  - Both have identity `88359143+kamilDatasec@users.noreply.github.com` (author and committer).
- `git diff --numstat 5ae33fff c97d77a3`: test file `197 0`, counts file `2 2`, `index.js` `19 19`.
- Blobs: `index.js` `3071d4d6` -> `0a6480cc`, test `065475d2`. Both equal the kit's FOUND 9.
- Hosted checks on the head: 7 gated, all success (Tuesday's `pr296_wait.out` table, read).

## The six questions

**(1) The 21 writes: PASS.**
- Probe: the shipped test file's harnesses (copied at c97d77a3), driven by my own cases. The planted markup is a second marker, `<b class="g2590">x</b>`, not the cells' MARK, and the element count includes it. File: `q1-probe-head-vs-base.tsv`.
- Markup at HEAD: each of the 21 writes adds 0 elements and reads the markup back as text. Running totals read `0` and then the markup.
- Markup at BASE (red control): each write adds 1 element.
  - For the three risk titles, the harness counts only HOSTILE, so I ran a separate count: `b` elements 1/1/1 at BASE and 0/0/0 at head. File: `q1-probe-risk-titles.txt`.
- Numbers read the same at head and BASE:
  - zero;
  - 1234;
  - grouped pixels `1,234,567` and `1,235,801`;
  - the tile sum `1237`;
  - `1234567`;
  - NaN for the risk titles;
  - the ratio text `2.0`, `12.5` and `N/A`.
- NOT tested: a real browser, real Linux, and a live feed.

**(2) The 25 cells: PASS.**
- The shipped test file:
  - at HEAD: `CELLS 38 FAILED -`;
  - HEAD's test over BASE's `index.js`: `FAILED D12..D32`, exactly the 21, with K2 to K5 green;
  - BASE's own test over BASE: `CELLS 13 FAILED -`.
- Mutation, by my own mutator (`mutate.py`, not the frozen tsv):
  - It finds every `${escapeHtml(..)}` on the 19 changed lines (21 sites), removes one at a time, and runs `node --check` (rc 0 each) and the cells.
  - Each mutant is red on exactly its own cell: M1-M21 map to D27, D28, D29, D30, D31, D32, D19, D20, D21, D12 to D18, D22, D23, D24, D25 and D26. That is 21 of 21, well over the 5 asked. File: `q2-mutants.txt`.
- The K cells can fail:
  - dropping P4's `toLocaleString` turns K2 red;
  - coercing the ratio turns D30 and K5 red.
- The seat's jest lane agrees: in `.tools/b2578/logs/b2578-lane.out`, `JUDGE red PASS` 22, `JUDGE green PASS` 40, FAIL 0, judge lines 62.

**(3) FR-3: TRUE in the frame.**
- I re-ran the drafter's `sweep.py` at head: 551 interpolations, 43 hits. The output is `cmp`-equal to `s379/d2578/sweep-final.txt`.
- I read every one of the 43 at its line. None is a raw count from the data written as HTML. They are:
  - debug, alert, clipboard and `textContent` lines;
  - the counters `printJobs` and `scanJobs`;
  - `d.count`, a `+= 1` counter at line 6348;
  - `.length` values;
  - `toFixed` values;
  - escaped or `formatNumber` values. `formatNumber` returns `'0'` for anything `isNaN`, so markup cannot pass it.
  - `totalUsers`, which is written only after a `> 10` number test;
  - line 7563's `sheets`, which is written only after `> 1000`. A sum holding markup is NaN at that test.
- Beyond the frame, with my own sweeps (`q3-sweeps.txt`), I found no raw count either:
  - 47 hits on wider count words (avg, max, days, ratio, size, colour and others), all constants, demo data, escaped values, sizes or lengths;
  - interpolations split over lines: 2 hits, both escaped;
  - the 33 direct `innerHTML =` sinks;
  - concatenation into an HTML sink with a count word: 0 (control 1);
  - the consumables `+` rows, which go through `_renderTonerCell` (`parseFloat`, then `Math.round`).
- On the way I found F1 (an attribute, not a count).
- NOT swept: other files in `static/js/` and `static/*.html`.

**(4) Nothing outside the 21 writes changed: PASS.**
- `index.js` changes on exactly the 19 lines of the kit's table: 2928, 2940, 2945, 2950, 2955, 5501, 5503, 5599, 5604, 5605, 5608, 5609, 5610, 5663, 6489, 6735, 9337, 9343 and 9349.
- On each line the only change is the `escapeHtml(` wrapper: 21 sites, each removable back to BASE's bytes, as `mutate.py` asserts. File: `index-diff.txt`.
- Line counts are equal (9430).

**(5) Commits and the PR body name no ruling and no person: PASS (F5 Info).**
- `grep -c -i -E 'B2[0-9]{3}|N2[0-9]{2}|seat|card|brief|ruling|ruled|decided|decision|approv|kam|kamil|kreiser|tuesday|wednesday|owner|coordinator|drafter|gate|jira'`:
  - message A: 0;
  - message K: 0;
  - PR body: 1, the heading `## Local verification (from the seat STATUS)`.
  - Positive control: 1.
- Message A is `cmp`-equal to the frozen `msg-2578-A.txt`. Both messages have 0 non-ASCII bytes.
- Every claim in the PR body is shown in the STATUS:
  - linux-update at A and plain at K, both `VERDICT: PASS — 6979/6979 tests passed across 453 suites (jest exit 0)` (re-read in both seat logs);
  - CodeQL `RESULT rc 0 PASS (KEPT high+ 0, NEW high+ 0)` (re-read in `cq/c1/cq.out`);
  - the counts going from 6954 to 6979.
  - "each fails before the change and fails again when its own escape is taken out" is true: (2) above.

**(6) JT-1 v3: true of what landed (F2 and F3 are Info).**
- With its slots filled as below, JT-1 is accurate:
  - PR 296;
  - merge `b33058810396feeea18d36ce74198a893775a315`;
  - head `c97d77a3b42d0f25525c26d0942dbd24af0e5754`;
  - 6979 tests in 453 suites;
  - the JT-2 key once JT-2 is filed: JT-1's `[NEW TICKET KEY]` slot needs JT-2 filed first.
- Its sweep sentence drops the frame (F3), but nothing I swept contradicts it.
- In my reading RD-1064 MAY close on this landing. Whether it moves to Testing or Done is not my call; that is Tuesday's.

## Findings (Blocker 0, Major 0, Minor 1, Info 5)

**F1 (Minor; security-shaped; already there before this PR; outside RD-1064 and outside the diff): `escapeHtml` used inside a double-quoted attribute at `static/js/index.js:8025` and `:8058`.**
- FOUND:
  - `renderPrinterStatusConsumables` builds `'<tr ... data-arg="' + escapeHtml(printer.printerHostName || '') + '">'`.
  - `renderDrumStatus` builds the same with `escapeHtml(s.hostname)`.
  - `escapeHtml` (line 113: a `div.textContent` read back as `innerHTML`) does not escape `"`. The file's `escapeAttrValue` (10 uses) is the attribute helper.
- TESTED: `probe_attr.js` lifts the shipped `escapeHtml` and builds line 8058's opening `tr`:
  - hostname `x" data-csp-fn="g2590" data-g2590="1` gives a new attribute `data-g2590`, at HEAD and at BASE;
  - control `MFP-01` gives none.
- NOT tested:
  - whether the page's CSP blocks an inline handler attribute;
  - what the click handler does with a tampered `data-arg`;
  - whether any feed sends a quote in a hostname;
  - a real browser.
- HOW: `node probe_attr.js <node_modules parent> <index.js>` for head and BASE; `grep -c -E` for the attribute form (2 sites). Output: `f1-attr-probe.txt`.
- Effect: it does not affect this landing or RD-1064's close. It needs its own ticket, or it can be folded into JT-2's text-field ticket. Tuesday decides on a G1.

**F2 (Info): an absent count now shows as empty instead of `undefined`. This is not disclosed and no cell pins it.**
- `escapeHtml(null/undefined)` returns `''`. The server's `N/A` shapes for the full results window (`backend/server.js` 13093-13105, 13598-13619, 13914-13928) send no `maxExceeding`.
- So at HEAD, "Max single day" reads `sheets`, where BASE read `undefined sheets` (probe row `server N/A shape`).
- This is an improvement, and "a number reads exactly as before" stays true. But the commit message, JT-1 and the STATUS do not mention it, and no cell pins it.

**F3 (Info): JT-1's sweep sentence is broader than the measured frame.**
- The sentence: "found no other count read from the data that is still written as HTML by static/js/index.js".
- The frame was one-line interpolations naming a count word, plus `+` concatenation.
- STATUS FR-2 says it is RELAYED (the seat did not re-run it). I re-ran it, equal, and added three wider sweeps with 0 counterexamples. So the sentence holds as far as anyone has measured.
- Optional wording: "found no other ... in the file's template values and concatenations".

**F4 (Info): "Six places" in message A, the PR body and JT-1 counts the six groups of the list.**
- The change is 21 writes in 7 functions (updateUserTable and renderUserTable are one group). The list itself is complete and correct, so nothing overstates.

**F5 (Info): two process words reach GitHub. Neither names a person or a ruling.**
- The PR body says "from the seat STATUS".
- The merge commit's message on main carries the branch name `b2578/rd1064-user-table-counts`. That is GitHub's default text, and the name the kit set (Q-10). PR 295's merge did the same.

**F6 (Info): the gate's instrument.**
- My cell and mutant readings come from the plain-node shim under Node v26.13.0, not jest under v24.22.2.
- They agree with the seat's jest lane (22 red PASS, 40 green PASS) and with both whole-suite verifies. The hosted build is the first real Linux reading, and it was green.

## Not tested by this gate
- jest itself (fenced);
- a real browser;
- the page's CSP;
- real Linux beyond the hosted build;
- whether any feed sends a count or a hostname as text or with a quote;
- files other than `static/js/index.js`.

## Records
- RD-1064 may close on JT-1 v3 with the slots filled as in (6). Testing vs Done is Tuesday's call.
- JT-2 is filed first so its key fills JT-1.
- F1 is a new ticket, or part of JT-2, at Tuesday's choice.

GATE B2590-N219: GO WITH FINDINGS @ c97d77a
