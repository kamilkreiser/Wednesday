STARTABLE: yes — kit B2591B (seat N220) is complete and `stamp_check.py` exits 0 (113 claims, 113 measured). It can launch once the Stamp fills the RD KEY slot. Lane A's relayed report expects RD-1014; the drafter read no Jira. The closed list holds three sites: index.js 8025 and 8058, and feedback-admin.js 91, which came in by Tuesday's addendum and was confirmed by the drafter's own probe.

# DRAFTER REPORT B2591 lane B (Opus drafter, read-only; Fri 4 Dec 2026, first `date` 21:31:22 AEDT, last read 21:55:02 AEDT)

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2591B_SEAT-N220_nexusai-attribute-quote-escape.md`
  - 59895 bytes; the sidecar `.measured` is 14622 bytes.
  - `stamp_check.py <kit>` exits rc 0.
- **Frozen files:** 11 new ones in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s386/d2591B/frozen/`, plus 6 unchanged ones from `s357/d2419A/frozen/`.
- **What the seat does:**
  - Swaps `escapeHtml(` for `escapeAttrValue(` on index.js lines 8025 and 8058. `escapeAttrValue` is the file's own RD-861 helper, and 10 other attribute sites in the file already use it.
  - Adds `escAttr` (the same body, over `esc`) to feedback-admin.js. The page link's href on line 91 goes through it.
  - Adds one new test file with 7 cells. Q1 to Q3 are red at main, and each is red again when its own line is put back. K1 to K4 are controls, and each can be made to fail.
  - Moves the counts by +7 tests and +1 suite.
  - Runs 3 mutants and the lane with `lane2354.sh`. Pushes once; opens no PR.
- **Seat's total reading:** about 230 KB, well inside one Opus window:
  - the kit, 60 KB;
  - this report, about 12 KB;
  - the gate VERDICT, 12 KB;
  - the named parts of kit B2578, about 35 KB;
  - kit B2419A Steps A0 and 5, about 6 KB;
  - the named sections of seat N219's STATUS, about 28 KB;
  - the frozen files, about 48 KB;
  - feedback-admin.js, 9.5 KB;
  - the index.js excerpts, about 10 KB;
  - the rest, about 10 KB.

## The census (the commission's question), by program
The instrument is `attrscan2591.py` (frozen). Its frame is one physical line. It has seven planted controls (CONTROLS PASS), and its positive control is `escapeAttrValue` in index.js: 10 attribute hits out of 11 calls. A wider 4-line frame gave the same counts on every file.

| file | helper | calls | inside an attribute | defective? |
|---|---|---|---|---|
| static/js/index.js | escapeHtml (DOM, leaves `"` and `'`) | 148 | **2: lines 8025, 8058** (`data-arg`, concatenated) | **YES, both** |
| static/js/feedback-admin.js | esc (DOM, leaves `"`) | 7 | **1: line 91** (`href`) | **YES** (probe: `data-evil` added) |
| static/js/first-run-setup.js | own escapeHtml (escapes both) | 77 | 7: 1468, 1965, 3341 x2, 3345, 3348, 3656 | no |
| static/js/settings.js | own escapeHtml (escapes both) | 42 | 7: 2079, 3119 x4, 3122 x2 | no |
| backend/bootPreflight.js | own escapeHtml (escapes both) | 5 | 1: 219 (href of a constant) | no |
| static/js/admin.js, chart-details.js, backend/services/riskAlertScheduler.js | own (escape both) | 11, 3, 2 | 0 | no |

- **Totals:** `escapeHtml` writes into an attribute in 17 places and 2 are defective, which agrees with lane A's relayed 17. Adding `esc`, there are 3 defective sites, and all three are in the closed list.
- **How "safe" was established:** `defs2591.js` lifts each file's own definition by text and tests it on both quote characters. index.js is the control: it prints false/false.
- **Other helpers built the same DOM way** (`grep -r -n -i -E 'return +[a-z]+\.innerHTML;' static/js`): exactly 2 lines, index.js:117 and feedback-admin.js:34.
- **Indirect uses:** the 4 `const x = escapeHtml(...)` values in index.js are written only as element text (DERIVED: every use was read).
- **No `static/*.html` file calls `escapeHtml`.**

## Tuesday's addendum, point by point (each re-measured)
**(1) Key RD-1014.**
- I did not read Jira, so this stays RELAYED.
- Prior work is consistent with it. Pull request 274 ("RD-1014: the dashboard writes outside values as text") moved the template-form `data-arg="${escapeHtml(` sites to `escapeAttrValue`, including the sibling rows 7463 and 7485.
- Its cell C1 counts only the template form, which is why the concatenated 8025 and 8058 were missed.
- The kit keeps the key as a Stamp slot. RD-1014 is in `static2591.py`'s allowed key set, and `fillkey2591.py` checks its shape.

**(2) The census of 17 with 2 defective:** confirmed (table above).

**(3) feedback-admin.js:91:**
- **Confirmed:** `esc` leaves `"`. Probe: `x" data-evil="1` adds `data-evil`; an ordinary URL adds none.
- **Who can write it:** `POST /api/feedback` stores `page_url` as sent (`backend/routes/feedback.js:251`). `feedbackItemWriteGate` (`server.js:22456`) asks for an admin only on PATCH, DELETE and triage. "Any signed-in user" stands, with `requireAuth` RELAYED from a comment at `feedback.js:289`.
- **Included** as P3 (the helper) and P4 (the href).
- **Can a `javascript:` URL reach the href? YES, before and after this fix** (`probe-js-scheme.out`: href `"javascript:alert(1)"` at main and applied). Whether it runs depends on the CSP:
  - the app's helmet CSP is strict by default (`CSP_STRICT !== 'false'`, `server.js:849`): with report-only off, `script-src` has no `'unsafe-inline'` (`server.js:969-973`);
  - `nginx.conf:52` sends a second policy that does include `'unsafe-inline'`, and both policies are enforced;
  - not measured in a browser.
- The kit names this as **C-1, a separate item, not fixed**. REFUSE 7 forbids adding a scheme check.

## Facts re-measured with instruments (selection; the kit's FOUND 1 to 15 hold the rest)
- **main:** `b3305881`. Blobs: index.js `0a6480cc`, feedback-admin.js `cc132877`, counts `7c9b358f` (6979/453). Open PRs 0; `heads/b2591` 0.
- **Applier (TRIAL):** BASE 4/4; apply gives blob-afters `a458c19c` and `49a2e31c`; a second apply is REFUSED; APPLIED 4/4; `node --check` passes; revert is `cmp`-equal.
- **Cells (plain-node runner):**
  - at base: `CELLS 7 FAILED Q1,Q2,Q3`;
  - applied: `CELLS 7 FAILED -`;
  - mutants M1, M2, M3: exactly Q1, Q2, Q3;
  - controls: escapeHtml changed reds K3; the drum attribute encoded reds Q2,K1,K2; the href encoded reds Q3,K4.
- **Neighbours (runner):** rd1014 32, rd861 20 and rd1064-a 38 cells; all green at base and applied.
- **Lane dry-run** (lane2354.sh, fake jest, two product paths): 8 of 8 judge lines PASS. Judge control FAIL fired.
- **static2591.py on a stand-in tree:**
  - commit A: 17 OK, PASS;
  - commit K: 9 OK, PASS;
  - the 4 planted messages each FAIL;
  - KEY unset FAILs;
  - a changed escapeHtml body FAILs, and so does a changed esc body.
- **fillkey2591.py:** refuses `RD-10x4`.
- **Wrappers made by program from N219's:** the lane wrapper differs on 14 of 19 lines; the other two on 7 of 13 each.
- **Slots:** lane 10 (26400-27039), whole 8 (25120-25759). lsof shows 0 listeners on each.
- **Live panes:** `%0` Tuesday and `%1379` R402 (NexusAI records).

## Chain inputs (each input is made by an earlier step or exists at BASE)
This is the kit's chain table, reproduced:
- Step 1b needs BASE and `npm ci` (Step 1).
- Step 3 needs WT (Step 2).
- Step 4 needs the applied WT (Step 3) and LN (Step 2).
- Step 5 needs a green lane (Step 4) and the RD KEY slot (Stamp).
- Step 6 needs A (Step 5).
- Step 7 needs Step 6's counts file and `names.bin` (Step 5).
- Step 8 needs K (Step 7).
- Step 9 needs Steps 7 and 8 green.
- Every frozen input is copied at Step 0.

## D-decisions (the drafter's, inside the commission)
- **D-1:** a NEW test file, not cells added to rd1014. Every existing test file stays untouched, and the key is unknown at freeze time.
- **D-2:** the helper row P3 has no mutant. Line 92 is its only caller, so removing the helper reds Q3 and K4 with an error rather than exactly one cell.
- **D-3:** the first draft (index.js only) was moved, not deleted, to `s386/d2591B/_quarantine/` (kit-v1, frozen-v1) when the addendum arrived.

## Q-questions for Tuesday (each with a default; the STAMP slot carries the Q-ANSWERS line)
- **Q-1 Model.** Default: an Opus builder on row C3 (model-routing.md line 93), then a G1 gate (line 108), round 1 of 2.
- **Q-2 Fix at the index.js sites.** Default: `escapeAttrValue`, the file's own helper (prior work), not a change to `escapeHtml` and not DOM building.
- **Q-3 Test file.** Default: a new, keyless `__tests__/attribute-values-stay-one-attribute.test.js` with 7 cells.
- **Q-4 Key.** Default: the RD KEY Stamp slot, taken from R403's STATUS with Tuesday's Jira GET. RD-1014 is expected (RELAYED).
- **Q-5 feedback-admin.js fix.** Default: a new `escAttr` beside `esc`, mirroring `escapeAttrValue`. The alternative is an inline `.replace` on line 91 alone: one line, but it creates a second pattern.
- **Q-6 Branch.** Default: `b2591/attribute-values-one-attribute`. GitHub's default merge message will carry it, as in gate B2590 F5 (Info).
- **Q-7 Landing.** Default: `--min-checks 7`, as relayed by the commission. The measured check-runs on 296's head were 8, with `audit-production-deps` twice.
- **Q-8 Seat and slots.** Default: seat N220, slots 10 and 8. Slot 8 equals N219's `b2578-nodot/whole`; N219 has landed and is not live.
- **Q-9 BASE.** Default: origin/main at Step 1. If main has moved, it is accepted only when both product blobs are unchanged; otherwise Step 1b decides.
- **Q-10 Verify cut.** Default: as kit B2578: 3 acquisitions, both whole-suite verifies, CodeQL once.
- **Q-11 Partition.** Default: N220 may run beside R402 or R403. They share no path, and the jest lock serialises jest runs.
- **Q-12 Records.** Default: records go into STATUS only. The kit drafts no Jira text, because lane A owns RD-1014's text.
- **Q-13 `javascript:` scheme.** Default: a separate item (C-1), not fixed here, by Tuesday's addendum ruling.

## UNMEASURED
- jest itself, `npm ci`, CodeQL, gitleaks and any push. The cells were run by the plain-node runner only.
- A real browser: whether the CSP blocks a `javascript:` href, and what `openPrinterDetailModal` does with a tampered `data-arg`.
- Real Linux.
- RD-1014's state and text: no Jira read.
- Who writes printer host names (the feeds).
- The exact `requireAuth` mount: RELAYED from a code comment.

## Outside the fences (disclosure)
- One stray write to `/tmp` at 21:40: a shell redirect left `/tmp/claude-501-kits.txt` (4096 bytes, a list of kit names) by mistake. It is not deleted (the hooks refuse a delete outside the scratchpad); Tuesday may move it to quarantine.
- No project write, no Jira, no mail, no PR.
- Reads in NexusAI were all read verbs: `git show` on gate B2590's clone, and read-only `require` of jsdom, expect and jest-mock from `.tools/b2578/clone/node_modules`.
- One `tmux list-panes -a` (read-only).
- Git write verbs (init, add, commit) ran only on stand-in repos inside my scratch folder (`s386/d2591B/trial*`).
- No ledger, card store, briefs_staged, scoreboard, WEDNESDAY or FRIDAY tree was read.

LAST READ: 21:55:02 AEDT
