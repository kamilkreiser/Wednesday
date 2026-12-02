STARTABLE: YES (once Tuesday stamps the seven open slots, STAMP, QUESTIONS, JIRA, MODEL-AND-LEVEL, RECORDS, HARD-STOP and PANES, and re-reads the three slots the drafter filled by measurement: PREDECESSOR, RULINGS-NEW and MAIN-AT-STAMP; records still stand at R391's READY; R392 is free; v1 B2523B must NOT be launched)

# B2526: OXPd records kit R392 v2 (supersedes B2523B), drafter report

Drafter: read-only, Opus, for Tuesday s368. First `date` printed `Thu  3 Dec 2026 10:13:59 AEDT`. The kit was filled by program, its sidecar was measured, and `stamp_check` was re-run at 10:28:30.

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2526_SEAT-R392_oxpd2-records-morning-v2.md`
  - 571 lines, 143835 bytes, sha256 `161488138dd23cc0d3a1dd7df273fb2db3ff84c5f36108c0096b7ad790b01df7`, 0 bytes above 126.
  - Sidecar `.measured`: sha256 `d40dd1be...`.
  - `stamp_check.py` prints `109 claims, 109 measured, 0 not measured`, rc 0.
  - `grep -c -E '_{4}'` on the kit prints 8: the seven slots and READ-WHOLE.
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s368/d2526/`. It holds:
  - the board print `kam_msgs_40.txt`, six card prints, `coord_rows.txt` and `daily_lines.txt`;
  - the GitHub answers and eight job logs, with `mainlogs.txt`;
  - the Jira answers;
  - `make_tpl.py` with `edits_v2.py` (every v1 to v2 edit, each asserted to hit exactly once), `build2.py` (v1's `build.py` adapted) and `sidecar2.py`;
  - the outputs `build_frozen.out`, `prior_work.out`, `l148_counts.out` and `stamp_check.out`.

## BLUF
- **The records have not moved since R391.** All 23 of v1's SOURCES rows and all 7 pins equal v1's sha256 values, and `history.md` is equal too (re-hashed at 10:15:59). No `.tools/*r39*` folder exists except `b2501-r391`, and there is no STATUS for B2523B or B2526. Predecessor: R391 READY `c08e1220...`, C-226, owed items to 294, OXPD2-95. Jira is unchanged: OXPD2-1 has 31 comments (last 41666), -73 has 2, -75 has 0, -92 has 1, -95 has 0; 99999 returns 404; the newest issue is still OXPD2-95.
- **Main is `7e2c053c87471b9c8101e32e0d009231b1ac1b3d`** (pull request 148 squashed onto `a0b323bf`, merged 09:43:10 AEDT; 0 open pull requests).
  - All 8 merges (141 to 148) read 7 of 7 check-runs `completed success`. Both of `a0b323bf`'s runs that v1 saw in progress have completed success.
  - `7e2c053c` push run 46987777940, attempt 1, from its job logs: `total: 4401` on both legs, skipped 4 / 21, failed 0; guards 40 / 41 and 38 / 39 (oxpd1); `Ran 146 tests`, `UNIT-TEST FLOOR: ran 146, floor 146`, `RULES: clean (1027 files)`.
  - `a0b323bf` push run 46985073746: total 4386 on both legs, rules `RULES: clean (1026 files)`.
- **The kit now writes 10 C-entries (C-227 to C-236 expected).** In order: C-GRAPH, C-UP, **C-UP2 (new)**, C-AUTH, C-DEV16, C-L141, C-REL, C-L143, C-APPS, **C-L148 (new)**.
  - **C-UP2** quotes his six OXPd rows verbatim: 09:38:31, 09:51:40, 09:52:55, 09:54:25, 09:55:44 and 10:08:03. The quote check reads EQUAL for 6 of 6; the control (a quote one character off) reads DIFF.
  - C-UP2 also records the coordinator's acts, each named as the coordinator's:
    - the 09:31 answer and the 09:39 correction (`reference-uri-schemes-supported` = http);
    - the 443 measurement at 09:53:16;
    - the board replies of 09:53:34, 09:54:59, 09:56:35 and 10:08:55;
    - the X213 test as IN WORK, with results owed.
  - Three of the coordinator's sentences are quoted. Each is FOUND once in its board rows (3 of 3); the control, one changed character, reads NOT FOUND.
  - C-UP2's reading paragraph says the 443-only design, the pull-at-sign-in reading and the Secure page as our button are the coordinator's readings. It says the build his 10:08:03 words start is the coordinator's reading stated at 10:08:55, which he had not answered.
  - **C-L148** records pull request 148 and gate B2522. F1 goes to the note under item 290 (the same two sentences). The text says lane C is correcting it and it had not landed. F2 becomes new owed item **N7**. F3 to F5 are named, with nothing owed.
- **BACKLOG:** the same 4 ticks and 5 notes as v1 (the 290 and 291 notes now carry 148), and **7 new items N1 to N7 (295 to 301 expected)**. N1, N3, N6 and the 290 note still name lanes A and C as owed, not landed.
- **The register, the five Jira comments (still behind the JIRA slot) and the history form are as v1.** The history marker is now `the landings of pull requests 141 to 148 recorded`.

## v1 -> v2
**Kept unchanged:**
- Mechanics: every HOLD (R, R2, J, G), P-0, P-7, P-4, P-5, P-RG, P-D, P-R, P-L and THE TICK RULE (same four ticks), P-G and P-J.
- PRIOR WORK, the frozen-table method, the scanner rules, THE WORK steps, the context band and the clock.
- 23 frozen texts are byte-identical to v1 (same sha256): C-AUTH, C-DEV16, C-REL, C-L143, the four ticks, BL-NOTE-274, -292 and -294, BL-I1, BL-I2, BL-I3 and BL-I5, REG-OLD, REG-ROW and REG-SEC, J-73, J-75 and J-95, and H-JIRA-W and H-JIRA-N.

**Changed:**
1. **Kit number and lane.** B2523B becomes B2526 everywhere in the mechanics: `.tools/b2526-r392/`, the STATUS and HANDOVER names, the `.b2526.tmp` suffix, the helper `b2526.py`, the ANSWER and ADDENDUM prefixes, and the READY line. P-0 and REFUSE 4 also refuse a STATUS or lane folder left by the unlaunched v1. The LAUNCH note says never to launch v1.
2. **Title, DRAFTER'S CLOCK, RECORDED THROUGH, THE AUTHORITY and Why now** were rewritten for 10 entries, the board through 10:08:26, main `7e2c053c` and the coordinator's acts after 09:22. The re-measurement result is stated.
3. **SOURCES:**
   - Row 1 is now `kam_msgs_40.txt`. Rows 2 to 7 point at the drafter's new card prints, which are byte-equal to v1's.
   - New rows: 24 (B2522 VERDICT), 25 (B2521 ANSWER), 26 (CORRECTION-1), 27 (coordinator board-row extract), 28 (daily-note line extract), 29 (X213 kit), 30 (X212 kit) and 31 (this commission).
   - P-R has new literals for rows 1 and 24 to 31. The nonce control `qxjvbzwk` reads 0 in rows 1 to 18 and 24 to 31.
4. **P-7:** n+1 to n+10 (C-UP2 = n+3; C-AUTH, C-DEV16, C-L141, C-REL, C-L143 and C-APPS each shift by one; C-L148 = n+10). **P-4:** N1 to N7. **P-5 and PRIOR WORK:** the 141-to-148 marker, plus v1's 141-to-147 marker, which must read 0. New PRIOR WORK literals: `7e2c053c`, `port 443 is almost always open` and `pull request 148`, each 0 (`prior_work.out`).
5. **P-G:** the table gains row 148; prose says all 8 merges are 7 of 7; 148's head CodeQL is recorded; main's two push runs are read from their logs; the open-PR read and the tip are now `7e2c053c`. **TICK RULE:** 290 and 291 are re-read at `7e2c053c`, adding `PanelShell.cs:7`.
6. **Changed frozen texts:**
   - C-GRAPH: the first draft of the security document was delivered at 09:36:39; its content is not recorded.
   - C-UP: its last NOT-settled sentence now points to C-UP2.
   - C-L141 and C-APPS: the Mailflow fence and round have landed, citing C-L148.
   - BL-NOTE-290: adds 148 F1 and Mailflow.
   - BL-NOTE-291: adds 148.
   - BL-I4 and BL-I6: "at main 7e2c053c" (`LibraryWiring.cs:154` is unchanged, and `cmp` matches v1's read).
   - J-1 and J-92: add C-UP2 and 148.
   - H-HEAD, H-REC, H-LAND and H-NOTDONE are updated.
   - H-FULL now names the B2526 STATUS.
7. **New frozen texts:** C-UP2, C-L148 and BL-I7.
8. **Stamp:** PREDECESSOR, RULINGS-NEW and MAIN-AT-STAMP are filled and marked MEASURED, as the commission directs. The other seven slots and READ-WHOLE stay open. REFUSE 1 reads 8 slot lines.
9. **Questions:**
   - Q5 is extended to the two first names in the 09:51:40 and 09:55:44 rows.
   - Q8 is closed by measurement.
   - New: Q9 (the 10:08:26 sentence), Q10 (C-UP2 placement) and Q11 (the B2522 findings).
10. **HOLDS, PARTITION and FOR TUESDAY:** the delivered draft, the coordinator's readings, X213 in work, the build not started, the C numbers re-pointed (CA and AuthSuite are n+4, DEV-16 is n+5) and N5.

## Facts re-measured (instrument; control)
- **Board:** `kam_msgs.sh 40` ran at 10:14:10: rc 0, 0 bytes on stderr, 123 line feeds. All 15 quoted rows (9 from v1 and 6 new) read EQUAL. The control, a one-character change, reads DIFF.
  - The 09:38:31 row has no fractional second, so `build2.py`'s parser makes the fraction optional. All 15 rows were parsed.
- **The coordinator's rows:** taken from `chat_tuesday.json` by Python, rows from 09:22 to 10:10 with role wednesday (10 rows). The commission's "10:09" reply is the row stamped **10:08:55**, which the kit cites.
- **The 443 measurement and the security-document delivery:** daily-note lines 100, 102, 103, 109, 111, 113, 114 and 115, extracted by line prefix (1 hit for each prefix).
- **Cards:** `decision_queue.sh show <exact id>` ×6 at 10:19:40. Each returned rc 0 with an id filter of 1, and each is `cmp`-equal to v1's print.
- **GitHub (`-X GET` only):**
  - Read: 8 pull requests with their files and commits, 16 commits, and check-runs at 8 merges plus `3c052718` and `712deb8d` (12 runs each, all success, CodeQL "No new alerts...").
  - Read: 2 runs, and 8 job logs (with `--allow-escape-sequences`; escape sequences stripped before reading).
  - `CELL-WATCH` reads 0 in each log (control: `total:` found).
  - Rows 141 to 147 of the P-G table `diff`-equal v1's.
  - 148's file set shares no path with 146 or 147 (control: 142 and 147 share 4).
  - C-L148's per-file counts: 7 of 7 found in the text (control: a count one off is not found).
- **Main files at `7e2c053c`:**
  - `LibraryWiring.cs:154` still reads `ExtraScopes = ["User.Read", "Files.ReadWrite"],`.
  - Panel README line 71 is 128 characters, and line 20 still says "no landed page uses it yet."
  - `PanelShell.cs:7` still says "No landed page uses it yet".
  - K03 is at `StateLinkTests.cs:79`.
  - Mailflow README line 63 is 234 characters. That file has 6 lines over 120 characters, so N7 names line 63 only and does not claim it is the only long line.
- **Scanner:** a copy `cmp`-equal to `.tools/b1785/b1785.py`, run under `-I -B`.
  - Result: `scan_record` finds 0 problems on 189 lines and `scan_jira` 0 on 17 lines. All 10 controls fire, and a clean line passes.
  - Neither first name is on the scanner's list (`scan_record` returns 0).
  - The scratch holds no `__pycache__` (count 0).
- **PRIOR WORK:** none of the 35 whole filled texts appears in its target (control: REG-OLD found in the register). The (b) literal counts are in `prior_work.out`.

## Q-questions for Tuesday (default first; also in the kit)
- **Q1** Jira: the slot decides between five comments and NONE.
- **Q2** ticks: 84, 199, 272 and 293 (unchanged; pull request 148 ticks nothing).
- **Q3** F43 and D19 are not edited (N5).
- **Q4** the double tap is quoted as both rows.
- **Q5** the names are quoted as he typed them, in C-UP and C-UP2. No Jira text holds a name. Note that DRAFTER_RULES fence 7 is resolved by v1's C-209 precedent, as the commission directs.
- **Q6** N4 is a class item.
- **Q7** I3 and I4 go inside N1.
- **Q8** closed by measurement; the bounded re-read stays as the mechanic.
- **Q9 (my call, as the commission allows):** 10:08:26 gets ONE unquoted sentence in C-UP2: "His message of 10:08:26 speaks of the coordinator's own agents and account, not of this project, and is not recorded as a word on it." Alternatives: drop it, or quote it.
- **Q10:** C-UP2 is a new entry after C-UP; v1's C-UP keeps its text except its last NOT-settled sentence. 10:08:03 lives in C-UP2 because it answers the coordinator's Universal Print replies.
- **Q11:** B2522 F1 goes to the 290 note, F2 becomes new item N7, and F3 to F5 are named with nothing owed.
- **For the stamp, not in the kit:**
  - After READY, `decision_queue.sh --delivered` is owed for:
    - `datasec-oxpd-graph-scopes-sharepoint-teams-mail-1202` (C-227);
    - `datasec-oxpd-client-ca-out-of-first-change-1202` and `datasec-oxpd-authsuite-first-change-go-1202` (C-230);
    - `datasec-oxpd-dev16-default-print-scan-both-1202` (C-231).
  - The Universal Print card already carries a delivered mark.

## Chain inputs (each produced earlier or at BASE)
| step | inputs | produced by / exists at BASE |
|---|---|---|
| 0 | kit, project files | BASE |
| 1 | helper, scanner copy, scratch copies | step 0 |
| 2 | SOURCES 1-31, pins, GitHub, Jira | BASE (rows 27 and 28 are fixed extracts in the drafter's scratch; row 18 may still be appended to, which is printed and is not a STOP) |
| 3 | fills.json, frozen texts | step 2, kit |
| 4a | filled C texts | step 3 |
| 4b | filled BACKLOG texts | step 3 |
| 4c | REG-ROW and REG-SEC filled with `<<CL-DEV16>>` | step 4a |
| 4d | comment bodies | step 3 |
| 4e | HHMM, comment ids or the slot JIRA | step 4d, `date` |
| 5 | every sha256, ids | steps 4a-4e |

## UNMEASURED / NEVER RUN
- **No proof of PARTS 1 to 3 has run on a real output.** The seat's helper `b2526.py` does not exist, and the drafter wrote no selftest. These are R391 and v1 mechanics, unchanged; the register proof is new to this form. A failure the seat can trace to the kit's wording is a STOPPED question.
- **Read, not opened:** the X213 test and its results (in work), the security document's content (only its delivery is recorded) and the X212 review (running). X211 and X212 are recorded as owed, not landed.
- **v1's UNMEASURED items still hold:** the ticks rest on the reviews' relayed reads, and load1 40.12 comes from ADDENDUM-3's own text.
- **Pull request 148's own pull_request run on its merge ref** (run 46986374300) was read for check-run states only, not its logs. The totals the kit cites are main's push-run logs and the review's head run.
- **The commission's wording "F1 closed by lane C's E03/E08"** is recorded as "being corrected by lane C, not landed": X212 has no pull request yet.

## Outside-the-fences disclosure
- **How the kit was written:** by program (`cp -n` and then `cat` from the scratch template, then `build2.py` writes in place, as v1's `build.py` did), not with the Write tool. The sidecar was written by `stamp_check --init` and then `sidecar2.py`. The only files written outside the scratch are the kit, its sidecar and this report.
- **Files copied from v1's scratch** (`build.py`, `sidecar.py`, the scanner copy, `jget.py` and others) were copied with `cat source > scratch`. Nothing in v1's scratch was edited.
- **Job-log GETs:** the first attempt was refused by `gh` (escape sequences) and wrote 0-byte files in the scratch. They were re-issued as GETs with `--allow-escape-sequences`.
- **Hooks:** one command was refused (an `echo ====` separator) and re-issued.
- **Nothing else:** no project write, no git write, no Jira or GitHub write, no card change (`show` only), no mail, no board post, no device, Azure or browser action.
