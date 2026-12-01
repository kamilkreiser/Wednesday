STARTABLE: YES

# B2414 DRAFTER REPORT: records kit for pull requests 115 to 117 (seat R375)

Drafter: in-session, read-only, commission B2414. Drafted 2026-12-02 from 04:18 to 04:33 AEDT (clocks from `date`). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2414/` (gh answers, job logs, raw files, `texts.py`, `build_kit.py`, `measure.py`, dry builds).

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2414_SEAT-R375_oxpd2-records-115-117.md` (349 lines, sha256 `e6ace654...`). Sidecar `.measured`: 177 claims, 177 measured. `stamp_check.py <kit>` exits 0.
- What the kit records:
  - 3 C-entries (prototype C-183 to C-185).
  - 1 tick: item 204.
  - 1 evidence line under item 247: the hosted P13 stall and the local S23 stall.
  - 1 note under item 250, which is NOT ticked.
  - 4 new owed items (prototype 259 to 262): one per landing, plus the answered-call checks quoted verbatim from the Server lane's STATUS.
  - 1 history entry. No Jira.
- **Item 250 point (4) is not ticked, by THE TICK RULE.** Half (ii) holds: B2409 says `item 250 point (4) can close as "sized"`. Half (i) fails: item 250's text has no "stays open until" clause and does not name pull request 116. A BACKLOG item also has only one box, and points (5) and (6) still stand. BL-NOTE-250 says that points (1) to (3) were answered by pull request 115 (B2408: F1, F2 and F3 CLOSED) and point (4) by pull request 116 as sized.
- **The F1 binding is enforced by program.** C-L117 and BL-L117 place the gain in the upload phase and say a receipt after 330 s is still lost with `502`. B2410's HOW span is quoted verbatim, and F1 is quoted whole in the kit. The phrases `receipt is held`, `protects the receipt` and `outlives` count 0 in every text.
- **The MAIN117 fill reads PASS.** At 04:32 the coordinator's `main_ccaa11e2/hosted3.out` read `HOSTED ccaa11e2...: PASS` and `hosted rc=0`, with total 3956 on both legs and rules 972. The fill is therefore `PASS, total 3956 on both legs, rules 972 files`. The seat re-reads it at Steps 2 and 4.

## Facts re-measured (instrument -> result)
- **Pull requests and main.** `gh api -X GET` of pulls/115 to 117, their files and commits, `commits/<sha>` and check-runs at the 3 squashes and 3 heads, read 04:18 to 04:21:
  - Main is ccaa11e2. The chain e83e3bdd -> 89d64c90 -> a8a07d6a -> ccaa11e2 has one parent at each step.
  - `compare/e83e3bdd...main` reads ahead 3, behind 0.
  - 0 open pull requests and 0 open code-scanning alerts.
- **Check runs.**
  - Each of the 3 squashes reads 7 of 7 success. ccaa11e2 had 3 runs in progress at 04:19; all 7 read success by 04:32.
  - Each of the 3 heads reads 12 of 12 success.
- **Paths.** Pull requests 116 and 117 share no path (the intersection is empty). All 9 paths of 117 are under the Server folders.
- **Job 142758014529** (main 89d64c90, push run, attempt 1, linux, failure; the run's attempt 2 read success):
  - `PanelCellTests.P13` failed with `(2m 00s 000ms)` and the 120000 ms timeout.
  - CELL-WATCH reads `step start | sync | 45 s`, `futex_do_wait` and `futex fd none`, with 0 inotify descriptors.
  - `.NET File Watch` appears 0 times. `Console logger x3` appears once, and the HOST-CENSUS lines report 3 console loggers.
  - Totals: 3924 total, 1 failed.
  - None of this is already in the records (P13 and S23 count 0 in all 3 files).
- **Jobs 142829464028 and 142829463529** (pull request 117's own checks): HEAD is `db066d5 Merge e1dae070... into a8a07d6a...`, total 3956, failed 0, `RULES: clean (972 files)`.
- **The 204 search** (`grep -F` census of the X170, X171 and X172 STATUS files): no red of item 204's class appears on a tree that holds pull request 116's change.
  - X170: 11 of the matching lines are planted old forms in the forced proof, and 3 are prose.
  - X171 and X172: every red ran on e83e3bdd or 89d64c90.
- **The record files.** All three equal R373's manifest, and the history strip uses h = 3. R373's last line and its manifest agree: C-179 to C-182, new owed 254 to 258. P-7, P-4 and P-5 were checked in the dry build.
- **LOCATE:** 5 prefixes, each matching exactly one open item.
- **TICK RULE literals:**
  - Item 204: 1 and 1 in the item, and 1 in B2409.
  - Item 250: 0 and 0 in the item, and 1 in B2409.
- **P-C:** 22 pointer lines, each found at its line in the raw file at its ref.
- **Verbatim spans:** both X171 spans and the B2410 span occur exactly once in their sources.
- **Scanners:** the project scanner copy (`cmp`-equal, `5e766b28...`) reports 0 problems on every filled text and every line, and its 6 controls fired. P-T reads 0, and its controls fired.
- **Dry build:**
  - CLARIFICATIONS: 2392 -> 2416 line feeds.
  - BACKLOG: 1959 -> 1990 line feeds, `[x]` 96 -> 97, owed items 1 to 262.
  - history: 543 -> 550 line feeds.
  - Every proof by position passed.

## D-decisions
- **D1:** No infrastructure line, because the R373 form has no place for one. The fact behind it was measured by the drafter: `attempts/1/jobs` shows `rules` job 142822632207 as `in_progress` with conclusion `success`. CK116 writes 7 of 7 from the latest attempt.
- **D2:** No note lines under items 251 and 252. C-L116 and C-L117 name the points that each landing answers, and say each item stays open.
- **D3:** The answered-call point gets its own item, N4, filed in the lane's own words: two spans copied verbatim, each proven to be a substring found exactly once.
- **D4:** C-L115 records that main's linux job at 89d64c90 failed on attempt 1 and then passed on a re-run. Without that, "7 of 7" would hide the red.
- **D5:** The commission gave line 1936 for item 258. That is its first line; the block ends at line 1942, and the kit says so.

## Q-questions for Tuesday (defaults already in the kit)
- **Q3:** Tick 204; do not tick 250 (a note instead). Alternative: rule 250 closed, which means a re-draft.
- **Q4:** N4 stays its own item.
- **Q5:** No notes under 251 or 252.
- **Q6:** Omit the infrastructure line.
- **Q7:** MAIN117 is taken from P-M only.

## Step input table (rule 4)
- **Step 0:** uses BASE files and makes the copies.
- **Step 1:** scratch copies only.
- **Step 2:** BASE, GitHub, the SOURCES, the live P-M file and the Step-0 copies.
- **Step 3:** the fills from Step 2 and the kit copy from Step 0.
- **Step 4:** the proofs from Step 3, re-read live.
- **Step 5:** the outputs of Step 4.

No step needs a file that a later step makes.

## UNMEASURED
- The launch line was not run.
- The model routing has no row for a records pass; line 18 holds the Opus override.
- The STOP branches of P-M were run only on scratch strings inside the build program.

## Outside the fences
- I read the coordinator's s356 and s357 scratch: the R373 drafter's scripts, `hosted3.out` x3 and `pr117_checks.out`.
- I read the three lane STATUS files beyond their P-R literals in order to pick them, and the B2392 to B2394 verdict headers.
- `tmux list-panes` was read-only.
- All GitHub access was `-X GET`, including one `contents` metadata GET for `Oxpd1PanelScanStarter.cs`.
- No Jira, Azure or mail. I did not read `3_Access_Keys/`, `Source_Documents/` or `.tools/b2375-x159/`.
- My only writes were the kit, the sidecar, this report and the d2414 scratch.
