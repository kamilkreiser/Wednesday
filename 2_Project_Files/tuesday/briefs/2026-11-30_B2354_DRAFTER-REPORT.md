STARTABLE: B2354A YES, B2354B YES, B2354C YES (each after its STAMP answers its own Q-section below; B2354A also needs Q-1's N)

# B2354 DRAFTER REPORT - NexusAI next kits: B2354A (L1, seat N199, `slots-jest`), B2354B (L2, seat N200, RD-1048), B2354C (L3, seat N201, RD-1014 kit 3), and the PLAN

Drafted by an in-session READ-ONLY drafter (Opus) under `2026-11-30_B2354_NEXUSAI-NEXT-KITS_COMMISSION.md` (read whole) and `DRAFTER_RULES.md` (read whole). Read whole: the 06:00 sweep; kit B2289 (form for L1) and kit B2288 (form for L2/L3; 182 lines, two pages); N196's STATUS (B2289, 132 lines); the live lock `session-tools/nexusai-lock.sh` (572 lines). Read in part: kit B2251 (HOLDs, REFUSE, Steps 8 to 10), B2290's report BLUF, B2157's report (numbers lines), N190's `measure2251.sh`, `measure-body2251.sh` and `measure-run.txt`. First `date` 20:21:04 AEDT; last `date` before this file 20:47:25 AEDT.

Files written: the three kits, their sidecars (`stamp_check.py` rc 0: A 85 claims, B 119, C 98, each 0 not measured), `2026-11-30_B2354_NEXUSAI-NEXT-PLAN.md`, this report. Frozen folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2354/frozen/` (scratch, per the commission): 4 byte copies (`judge2139.py`, `v2133.sh`, `names2252.py`, `fillk2252.py`, `cmp` equal to kit B2290's) and 15 new files, 19 in all by `ls | wc -l` (`measure2354.sh`, `body2354.sh`, `judge2354a.py`, `lane2354.sh`, `mut2354.py`, `static2354.py`, `apply2354b.py`, `hunk2354b.txt`, `mut2354b.tsv`, `nb2354b.txt`, `apply2354c.py`, `mut2354c.tsv`, `nb2354c.txt`, `msg-B-K.txt`, `msg-C-K.txt`; sha256 and bytes in each kit's table).

## BLUF
- **K-L1 (B2354A, N199, Sonnet, no gate):** RD-1052's last step, kit B2251's form: ONE exclusive live hold around N whole-suite verifies at once on N distinct worktree slots (via a scratch base whose `slots-jest` is N), a closed pass rule (`MEASURE2354 PASS N=<N>`), then `slots-jest` = N by one atomic rename, then a sleep proof. **Recommendation Q-1: N = 2** (evidence below). Rollback = move the one file to `.tools/b2354a/_quarantine/` (absent means one holder). The lock reads `slots-jest` once per call at its start (lines 137 to 143; one character 1 to 8 after `tr -d ' \t\r\n'`; anything else = one slot with a stderr line), so the rollback and the write take effect for calls that start after them.
- **K-L2 (B2354B, N200, Sonnet, G2):** RD-1048 is still To Do; the shape is the one Tuesday ruled in B2288's STAMP (Q-3 = a): regenerate in the PUT only when the text differs from the stored text, with create's fallback. 14 frozen lines (`apply2354b.py`), applied blob `f12808be...`, numstat 14/0; rd893's source cell C1 still reads all 1 and order true on the applied copy (the drafter's reproduction). The seat writes the test file to a closed list of 8 cells.
- **K-L3 (B2354C, N201, Opus, G1):** rows remain: `census2290.py` prints `TOTAL hits=73` at main (control `81` at `11735f9b`). Kit 3 = `first-run-setup.js` (27 lines, 30 writes: 24 census rows read as outside values + 2851, 4951, 3588's `data.mappingCount`) and `settings.js` 3119, by the frozen `apply2354c.py` (28 lines; applied census `TOTAL hits=12`, all code-set or constant). **Found a trap:** `settings.js`'s `escapeHtml` writes nothing for `false` (RD-1016), so `data-arg-4` takes `escapeHtml(String(user.is_active))`; a bare `escapeHtml(user.is_active)` would make every inactive user's edit dialog read active-false as empty. The seat writes the 16 jsdom cells (rd1039's form).
- **Partition:** K-L2 and K-L3 share NO product or test file; the ONE shared file is `scripts/verify-expected-counts.json` (each branch must carry its own K, because `verify-suite.sh` fails a count above or below the committed pair; Tuesday regenerates K at the second landing: Q-6). The jest lock is the serialiser until K-L1 writes `slots-jest`; every wrapper in B and C declares `NEXUSAI_TEST_TREE`, so after the write they may hold side by side on slots 14 / 2 and 15 / 10.
- **Actionable after these three: 67** (70 now; by program; PLAN section 3).

## FACTS RE-MEASURED (instrument; control)
1. Main `23a84f9fc41d925bef5b9901d5e3a0cd2811500d` (`gh api -X GET .../git/ref/heads/main` at 20:21:45, 20:44:34 and 20:47:25); PRs 272 to 277 all `closed` with `merged_at` set (274 RD-1014 part, 275 RD-1050/1049, 276 RD-1041, 277 records); `compare 11735f9b...main` ahead 14, 12 files. Open pull requests 0 at 20:21:45, **1 at 20:47:25: #278 `records/b2351-history`, files `HISTORY.md` only** (no kit path).
2. Jira (GET only, `count.sh` -> `board_count.sh`, token in process): `project = RD AND ( statusCategory != Done )` `TOTAL=933` (sweep: 922); `status = "To Do"` `TOTAL=371`; `status = "Testing"` `TOTAL=346`; the dump (`jq.py dump`, every page) 933 rows: To Do 371, Testing 346, Release Ready 199, In Progress 8, Put on Hold 7, Declined 2. Every count printed "(limit was 5001, so this is a real count and not a cap)".
3. Actionable set: the sweep's `actionable.k` 61 lines (control: the sweep says 61); 59 still To Do (RD-1049, RD-1050 now Testing); 11 To Do keys new since the sweep (`comm -13` of the To Do sets): RD-1057 to RD-1067 (records-pass-1130 gate findings); 70 actionable now; 0 of the 70 not To Do (`comm -23` control). After RD-1052, RD-1048, RD-1014: 67.
4. Lock: sha256 `46ee8841...f9b3`, 572 lines; base `queue-docker queue-jest released`, `queue-jest` 0, no lock dir, no `slots-jest`, `released/` 5663; `pgrep` for lock/jest/verify printed nothing (control `claud[e]` 11). Panes: `tuesday` + 2 unnamed; NexusAI 0.
5. Machine: `Apple M5 Max`, 18 CPUs (6 + 12), 137438953472 bytes, pressure 1; load averages 4.86 (20:27), 2.39 (20:44), 6.36 (20:47).
6. Counts at main: blob `d9895741...`, 6798 tests / 429 suites. Last single runs at that pair: 1446.549 s and 1513.62 s (`.tools/b2299/logs`); ceiling 1741 s (1.15 x 1513.62 = 1740.663).
7. Slots by main's `worktreeSlot()` (node) and python sha256 mod 19 (controls 16 and 17): A w1 5, w2 3, w3 17; B lanerun 14, verify3 2; C run 15, check 10. **`b2354a-nodot/m1`, `m2`, `m3` all compute 6** (why the A trees are named w1 to w3). 0 listeners in all eight bands; band edges appear in one finished seat's kit each.
8. Blobs at main: `backend/server.js` `7f38e8d0...`, `backend/jsonStorage.js` `84052ae0...`, `static/js/first-run-setup.js` `235c7682...` (unchanged since `11735f9b`), `static/js/settings.js` `07c2d16b...`, `static/js/index.js` `ab285419...`; the two new test paths absent from main's tree (1155 entries, truncated false).
9. Frozen-program runs (scratch only): `judge2354a.py` fire on N190's real logs -> `MEASURE2354 FAIL N=3 ... w1-refusals=28 ...`; quiet on PR 276's real plain log twice -> `MEASURE2354 PASS N=2`; pair control -> FAIL. `apply2354b.py` and `apply2354c.py`: check BASE, apply, second apply REFUSED, check APPLIED, revert to base bytes (`cmp`), `node --check` rc 0. `mut2354.py` M1 to M3 for both: do, node-check, undo, second undo REFUSED. `lane2354.sh` end to end on a stand-in repository with a stand-in jest (all step lines; a wrong red prediction -> `JUDGE red FAIL`). `static2354.py B-A` -> `STATIC B-A PASS` (13 OK) and FAIL on a message with a build and seat id. gitleaks: clean -> `no leaks found`, planted key pair -> `leaks found: 2`.

## D-DECISIONS (the drafter's; each is a Q below where it is a default)
- D-1: K-L1 measures before it writes (B2251's order), not write-then-measure through the live lock: the exclusive hold keeps other callers from joining the measurement.
- D-2: K-L1's write needs NO HOLDER, not an idle queue (waiters are allowed: each read the count at its start); B2251 required idle. Reason: lock lines 137 to 143 read the count once per call; a waiter that read 1 only stays conservative.
- D-3: K-L2 and K-L3 product bytes are frozen (`apply2354b.py`, `apply2354c.py`), but the TEST FILES are seat-written to closed cell lists with closed PREDICTED red sets, with ONE allowed correction of a seat-written cell (HOLD 70). The drafter could not write and dry-run two real-server/jsdom test files inside the fences; this is weaker than B2288/B2290's frozen test files, and said so.
- D-4: one generic lane runner `lane2354.sh` for both B and C (red-first, apply, green with neighbours, mutants, restore).
- D-5: K-L3 takes no real-browser probe (rd1039's precedent: jsdom cells; the gate decides).

## Q-QUESTIONS FOR TUESDAY (each kit's STAMP answers ITS section; each has a default)
**Kit B2354A (Q-1 to Q-6):**
- **Q-1 N.** Default **2**. Evidence: B2157 (11-27) N=3 2.9x and N=5 4.5x throughput, load1 at most 11.7, memory 88% free, rd436 green in all 13 logs; N190 (11-29) N=3 at a main with RD-1051: rd436 red in all three trees by RD-591 guard refusals (28/12/16 refusal lines; one `lsof` over its 5000 ms budget at 23:44, cause UNMEASURED); N196 (11-30) rd436 alone 3/3 green, lookups 105 to 115 ms. N=2 halves the concurrent guarded lookups against 3 and gives about 2x. 3 after lane L4 takes B2289's P-1 or P-2 and one N=3 re-measure passes. (Answer 3: the kit runs unchanged with `3`.)
- **Q-2** Sonnet seat, no gate (row C2; frozen programs, one file written on a PASS). Default yes.
- **Q-3** one exclusive live hold around N inner verifies on a scratch base (B2251's form). Default yes.
- **Q-4** `node_modules` linked from N198's clone `.tools/b2299/clone` (lock blob `2d7dbece`, equal to main's; jest 29.7.0). Default yes.
- **Q-5** ceiling 1741 s per tree. Default yes.
- **Q-6** the pass rule adds 0 `[RD-591] refused` lines and PASS lines for rd436, rd549, rd490 in every tree. Default yes.
**Kit B2354B (Q-1 to Q-7):**
- **Q-1** Sonnet builder (C2, line 92), G2 gate (line 109; no security label). Default yes.
- **Q-2** the shape: regenerate when the text differs, create's fallback, inactive rows included (B2288 Q-3 = a, applied). Default yes.
- **Q-3** the seat writes the test file to the closed list (8 cells), one correction allowed (HOLD 70). Default yes.
- **Q-4** the hunk sits directly above the store line (keeps rd893 C1: measured on the applied copy). Default yes.
- **Q-5** neighbours = the 8 files naming `risk-conditions/`. Default yes.
- **Q-6** each branch commits its own K; Tuesday regenerates K at the second landing (the one shared file of B and C). Default yes.
- **Q-7** RD-1048 alone (RD-1063 and RD-1067, both security, filed 11-30, are the next L2 kit). Default yes.
**Kit B2354C (Q-1 to Q-7):**
- **Q-1** Opus builder (C3, line 93), G1 gate (line 108), round 1 of 2 for this diff. Default yes.
- **Q-2** the first-run error lines belong to RD-1014 (the ticket asks; its 11-30 records note lists the file as still open under it). Default yes.
- **Q-3** `first-run-setup.js`'s own `escapeHtml` (escapes both quotes) for content and double-quoted attributes; no `escapeAttrValue` added there. Default yes.
- **Q-4** `escapeHtml(String(user.is_active))` for `data-arg-4`. Default yes.
- **Q-5** jsdom cells, no real browser in this kit. Default yes.
- **Q-6** as B's Q-6. Default yes.
- **Q-7** the cut excludes `index.js` (RD-1008 chat region; RD-1064 and RD-1065 are their own tickets). Default yes.

## CHAIN TABLES
Each kit carries its own chain table (every step's inputs made by an earlier step or present at BASE): B2354A 8 rows, B2354B 11 rows, B2354C 11 rows.

## UNMEASURED
Every jest run, `npm ci`, verify, CodeQL and push of all three kits; `measure2354.sh` and `body2354.sh` end to end (the body writes into NexusAI trees and calls the live lock); the two seat-written test files and so every red set (PREDICTED); why one `lsof` exceeded 5000 ms on 11-29; real Linux; a real browser for C; whether any server text reaching the first-run page holds markup (the ticket's own unmeasured line); the 11 new keys' lanes beyond their titles and file paths (PLAN section 3 is title-level).

## OUTSIDE-THE-FENCES DISCLOSURE
- No test run of the project: the only "jest" run was a 6-line stand-in node file inside the session scratchpad (not the project's jest), to dry-run `lane2354.sh`. `node --check` ran on scratch copies of main's files.
- Git WRITE verbs ran only in the session scratchpad (two throwaway repositories for the lane and static dry runs); in NexusAI clones only READ verbs (`grep`, `show`, `cat-file`, `rev-parse`, `for-each-ref`, `hash-object` of scratch copies).
- Jira: GET only (dump, counts, 15 issue reads), token in process via the sweep's `count.sh`/`jq.py` copied to scratch.
- Writes outside the five named files: the scratch folder `d2354/` (raw files, Jira text, frozen programs, prototypes, `_quarantine/pycache-frozen-2030` (a `__pycache__` the drafter's `py_compile` made in `frozen/`, moved, not deleted)) and the session scratchpad. Nothing deleted; no `cd`; no lock taken; no token printed.
- Hook refusals during drafting (all mine, all fixed, nothing ran): a `git init` with a variable path (refused; moved to a scratch script with literal paths); a stray `rm -f /dev/null` token (refused; removed); an `echo =====` separator (refused by the zsh hook).
