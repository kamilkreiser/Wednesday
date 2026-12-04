STARTABLE: yes — kit B2620D (seat N221, NexusAI RD-1080, lane NL3a) is complete; `stamp_check.py <kit>` exits 0 (127 claims, 127 measured). RD-1080 is open (To Do, no comments) and unfixed at main `a03cad6b`; the closed list is two sites, index.js 6736 and 6738, both confirmed by the drafter's census and by red-first cells.

# DRAFTER REPORT B2620 lane D (Opus drafter, read-only; Sat 5 Dec 2026, first `date` 08:27:52 AEDT)

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2620D_SEAT-N221_nexusai-rd1080-job-table-size-and-mode-text.md`
  - **52801 bytes**; the sidecar `.measured` is 17 KB; plain ASCII; 5 Stamp slots left as four underscores.
- **Model kit (the commission's rule: the newest NexusAI build kit):** `2026-12-04_B2591B_SEAT-N220_nexusai-attribute-quote-escape.md` (seat N220, landed as pull request 297). Seat N220's real wrappers and STATUS are the worked example.
- **Frozen files:** 10 new ones in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s401/d2620d/frozen/`, plus 6 unchanged ones from `s357/d2419A/frozen/` (sha256 equal to kit B2591B's table, re-hashed by `shasum` at drafting).
- **What the seat does:**
  - Wraps `${j.sizeDisplay}` (line 6736, the size cell) and `${j.mode}` (line 6738, the mode cell) of `renderJobTable`'s row template in the file's own `escapeHtml`. The status, printer and sheets cells of the same row already use it (RD-1064).
  - Adds one new test file, `__tests__/rd1080-job-table-size-and-mode-are-text.test.js`, with 6 cells. D1 and D2 are red at main, and each is red again when its own line is put back. K1 to K4 are controls, and each was made to fail by a planted change.
  - Moves the counts by +6 tests and +1 suite (6986/454 to 6992/455).
  - Runs 2 mutants and the lane with `lane2354.sh`. Pushes once to `b2620d/job-table-size-and-mode-text`; opens no PR.
- **This is the ticket's own proposal, point by point.** RD-1080 asks for: escapeHtml at both places; a cell per place, red before the change; a mutant per escape; and an A4 and Email control.
- **Seat's total reading:** about 180 KB, well inside one Opus window:
  - the kit, 53 KB;
  - this report, 11 KB;
  - kit B2591B's Steps, HOLDs and band, about 35 KB;
  - N220's STATUS sections, 25 KB (measured by heading);
  - the frozen files, 40 KB;
  - N220's wrappers, 4 KB;
  - the index.js excerpts, about 10 KB;
  - the rest, about 5 KB.
- **The earlier lane D drafter's partial run:** it died with seat s401. Its files (`census2620.py`, `apply2620.py`, a test file, a tarball) were found in `s401/d2620d/`.
  - I moved them unread into `s401/d2620d/_prior_s401/` at 08:28 (`mv -n`, nothing deleted) and re-derived everything from a fresh tarball.
  - Nothing of theirs is used. Every frozen file in the kit was written and measured in this run.

## The census (by program, `census2620.py`, frozen)
- **Frame:** the row template of `renderJobTable`, every `${...}` in it: 12 interpolations.
- **Planted controls** (`--plant`, all three fire, `CONTROLS PASS`): the printer cell unescaped reads `unknown 1`; a `statusBadge` taken from the data FAILS the constant shapes; the applied shape reads `defect 0`.

| class | count | which |
|---|---|---|
| escaped | 4 | `userNameWithInfo`, `escapeHtml(j.jobStatus)`, `escapeHtml(j.printer)`, `escapeHtml(j.sheetsDisplay)` |
| constant | 6 | time (from `toLocaleString`), type x2 (`'Print'`/`'Scan'`), statusBadge (4 literals), ecoMode (`Yes`/`No`/`N/A`), costDisplay (`toFixed(2)`). The program prints the assignment lines each one rests on. |
| **defect** | **2** | **6736 `j.sizeDisplay`, 6738 `j.mode`** |
| unknown | 0 | |

- **After the change:** escaped 6, defect 0.
- **Other places that write these fields:** `exportJobHistoryCSV` and `exportAllTabsCSV`. Both write through `csvCell` into a CSV file, not into the page.
- **Other files naming these fields:**
  - `static/index.html`: a canvas id.
  - `sustainability-ui.js`: a settings input built with DOM calls.
  - Neither is markup.
- **The closed list is complete at two sites.**

## Facts re-measured with instruments (selection; the kit's FOUND 1 to 15 hold the rest)
- **Heads:** main is `a03cad6b` (PR 298, records, on top of PR 297's merge). I re-read it at 08:44:07, unmoved. Open PRs 0; `heads/b2620d` 0 (control: `b2591` 1).
- **Blobs:** index.js `a458c19c` (9430 lines); counts `1d1d408b` (6986/454). The new test path is absent (404; control 200).
- **Ticket:** RD-1080 is To Do, with 0 comments (Jira GET with the sweep's read helper, 08:28:54). PR search for `RD-1080`: 0 (control `RD-1064`: 3). Branches: 561, none match (control 1).
- **Applier (TRIAL, `rerun.out`):** BASE 2/2. Apply gives blob-after `996c4e35`. A second apply is REFUSED rc 1. APPLIED 2/2. `node --check` passes. Revert is `cmp`-equal.
- **Cells (plain-node runner):**
  - at base: `CELLS 6 FAILED D1,D2`;
  - applied: `CELLS 6 FAILED -`;
  - mutants M1 and M2: exactly D1 and D2.
- **K controls (`r1ctl/ctl.out`):**
  - escapeHtml also escaping `"` reds K4;
  - the size cell escaped twice reds D1,K2;
  - the cost cell URI-encoded reds K3;
  - the mode cell upper-cased reds D2,K1,K2.
- **Neighbours (runner, base and applied, equal):** rd1064-a 38, attribute-values 7, rd1014 32 and 16, rd861 20 cells, all green. `job-type-filter` uses `test.each`; jest measures it at Step 4.
- **Lane dry run (lane2354.sh, fake jest, one product path):** 7 of 7 judge lines PASS. The judge control FAIL fired.
- **static2620.py on a stand-in tree:**
  - commit A: 16 OK, PASS;
  - commit K: 9 OK, PASS;
  - six planted message lines each FAIL;
  - a changed escapeHtml body FAILs.
- **Wrappers:** made by the frozen `mkwrap2620.py` from N220's. The lane wrapper differs on 14 of 19 lines; the other two on 7 of 13 each.
- **Landing count:** `pr_checks_wait.sh` on PR 297 printed `ALL GREEN ... 7 gated checks`, so `--min-checks 7`. This follows the 12-05 s401 ledger row: N is taken from the tool, not from a hand count.
- **Slots:** lane 4 (22560-23199), whole 12 (27680-28319). lsof shows 0 listeners on each. The 57 kits of 12-04 and 12-05 name no band edge.
- **Disjointness** (`tools/disjoint2620d.py`): `pairs 119 overlapping 0`; the planted control overlaps 1. Lane D is the only NexusAI lane of B2620.
- **Code scanning:** 22 alerts open on main, none in `static/js/`. Actions variables: 0, so a landing starts Deploy demo with its jobs skipped.

## Chain inputs (each made by an earlier step or existing at BASE)
- Step 1b needs BASE and npm (Step 1).
- Step 2 needs BASE and N220's wrappers (exist).
- Step 3 needs WT (Step 2).
- Step 4 needs WT applied (Step 3), and LN and the lane wrapper (Step 2).
- Step 5 needs a green lane (Step 4).
- Step 6 needs A (Step 5).
- Step 7 needs Step 6's counts file and `names.bin` (Step 5).
- Step 8 needs K (Step 7); `runcq.sh` is made there by `mkwrap2620.py` into an empty folder.
- Step 9 needs Steps 7 and 8 green.
- Every frozen input is copied at Step 0.
- The key is frozen in the message files, so the kit has no key slot.

## D-decisions (the drafter's, inside the commission)
- **D-1: a NEW test file named for the key** (the key is known), not cells added to rd1064-a. Every existing test file stays untouched.
- **D-2: the key RD-1080 is written into `msg-2620-A.txt` and `msg-2620-K.tmpl`, with no Stamp slot and no `fillkey` step.**
  - This follows the 12-04 s385 ledger row: a value already knowable is filled before launch and scanned by the scanners the seat runs.
  - `static2620.py` adds a `b`-plus-four-digits scan, because the project's records scanner reads that as a B-number.
- **D-3: tree and branch names carry the lane letter** (`b2620d`). Records lanes used `b2616d` and `b2604b`. N220's `nb2591.txt` therefore becomes `nb2620d.txt` under the program's replacement, so the neighbour file is named that way.
- **D-4: K4 (an escapeHtml pin) is kept.** It is the cell that would catch someone changing `escapeHtml` itself, which the property depends on.

## Q-questions for Tuesday (each with a default; the STAMP slot carries the Q-ANSWERS line)
- **Q-1 Model.** Default: an Opus builder on row C3 (model-routing.md line 93), then a G1 gate (line 108), round 1 of 2. The alternative is C2 Sonnet: the edit is two words and fully frozen, but the surface is markup injection.
- **Q-2 Fix.** Default: `escapeHtml` at the two cells, which is element text, the ticket's proposal. Escaping inside `updateJobTable` is rejected: it would change the sort keys.
- **Q-3 Test file.** Default: a new `__tests__/rd1080-job-table-size-and-mode-are-text.test.js` with 6 cells.
- **Q-4 Key.** Default: RD-1080 frozen in the messages. RD-1064 is allowed as a named neighbour in the text.
- **Q-5 Branch.** Default: `b2620d/job-table-size-and-mode-text`. GitHub's default merge message will carry it, as gate B2590 F5 noted (Info).
- **Q-6 Landing.** Default: `--min-checks 7`, measured on PR 297 by `pr_checks_wait.sh`.
- **Q-7 Seat and slots.** Default: seat N221, slots 4 and 12. Neither is shared with any kit of 12-04 or 12-05.
- **Q-8 Main moving (HOLD 20).** Default: push anyway past a records mover (HISTORY.md, JIRA.md) and name it; Tuesday orders a counts follow-on if the counts file moved.
- **Q-9 BASE.** Default: origin/main at Step 1. A moved main is accepted only if index.js is still `a458c19c` and the test path is absent; otherwise Step 1b decides.
- **Q-10 Verify cut.** Default: as kit B2591B: 3 acquisitions, both whole-suite verifies, CodeQL once.
- **Q-11 Sequencing in NexusAI.** Default: NL3b (RD-1081, RD-1014's rows) waits for this landing, because both write the counts file. NR2 (RD-1079 records) may run beside it, since it shares no path.
- **Q-12 Records.** Default: records go into STATUS only. RD-1080's Jira move and comment belong to the next NexusAI records pass after landing.

## UNMEASURED
- jest itself, `npm ci`, CodeQL, gitleaks and any push. The cells were run by the plain-node runner only.
- `job-type-filter` under jest: the runner cannot run `test.each`.
- Who writes a job's media size or scan destination (the feeds). The ticket says the same.
- A real browser and real Linux.

## Outside the fences (disclosure)
- **Writes:** only my two files, the sidecar `.measured` (written by `stamp_check.py --init`, then filled), and my scratch folder `s401/d2620d/`.
  - In that folder I moved the dead drafter's partial run into `_prior_s401/` (`mv -n`).
  - Git write verbs (init, add, commit) ran only on stand-in repos inside it (`trial/wt`, `trial/ln`).
- **No project write, no Jira write, no mail, no PR, no board post.**
- **Reads in NexusAI:**
  - read verbs only;
  - read-only `require` of jsdom, expect and jest-mock from `.tools/b2578/clone/node_modules`;
  - one read-only Jira GET of RD-1080 through the sweep's `jq.py`, which reads the project `.env` in-process and prints no token;
  - `pr_checks_wait.sh`, GET only, on merged PR 297.
- **Machine reads:** one `tmux list-panes -a`, one `lsof`, and the lock folder (`od -c`, `find`).
- **Nothing under `/tmp`.** Scratch lists went to the session scratchpad.
- No ledger other than `_ledger_laptop_datasec.md` (12-04 and 12-05 rows) was read; no card store, `briefs_staged`, scoreboard, WEDNESDAY or FRIDAY tree.

LAST READ: 08:44:56 AEDT
