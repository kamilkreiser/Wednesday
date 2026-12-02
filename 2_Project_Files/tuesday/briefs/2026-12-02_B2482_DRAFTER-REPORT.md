STARTABLE: YES

# DRAFTER REPORT B2482 (Tuesday s364, 2026-12-02): kit for seat R388, the OXPd records pass of the night of 2026-12-02

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2482_SEAT-R388_oxpd2-records-night.md` (after the REVISION below: 489 lines, 118838 bytes, sha256 `0006e9cc0eb572e4d8b94dadfb659c7d551befca92bf8b22a4fa1414d6ad2262`; before it 481 lines, `61619e2d...`). Sidecar: `...night.md.measured` (`stamp_check.py <kit>` exit 0: 111 claims, 111 measured). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s364/d2482/` (`build.py`, `sidecar.py`, `jget.py`, `jsearch.py`, every GitHub and Jira answer, the board rows, the card prints, `build_final.txt`, `stamp_check_final.txt`). Drafting clock: first `date` 18:03:00 AEDT, last 18:19:18 plus the report.

## BLUF
- Records stand recorded through **C-206 and pull request 129** (CLARIFICATIONS headings 1 to 206 no gap, last at line 2734; history line 3 is R387's 16:34 entry; BACKLOG owed 1 to 277, `[x]` 107). The project folder is not a git repository and the code repository holds no records (`contents/1_Project_Definition/CLARIFICATIONS.md` and `contents/BACKLOG.md` answer 404), so "origin/main" of the records is the files, each equal to R387's manifest.
- **Dropped as already recorded:** PR 129 (C-206, line 2734), his 10:37 `remove Q29` (C-191, line 2458, read at 2520), every board row of his to 15:44:53 (C-201 to C-203).
- The kit writes 6 C-entries (C-207 screens approval; C-208 the M577 CA-certificate run with his taps/words and the B2479 corrections; C-209 q17/q29, Button Manager, part 2 received; C-210 to C-212 PRs 130, 131, 132), 1 note (under 226), 7 new owed items (278 to 284), 1 history entry, 3 Jira creates (print reconcile on the M577; screens.tsv swap; host routes and profile L11), 5 comments (OXPD2-67 Gate B, OXPD2-69 shell + scaffold, OXPD2-76 print half, OXPD2-87 device result, OXPD2-1). **No tick** (no owed item names 130 to 132 as its close).
- **PR 132 landed at 18:01:33 (main `c1feee82`)**; at 18:05:17 its merge commit read 4 of 7 check-runs completed success, `Analyze (csharp)`, `linux`, `windows` in progress: slot CHECKS-132, default LEFT TO THE SEAT (7 of 7 or STOP).

## Facts re-measured (instrument; each saved in the scratch)
- GitHub (`gh api -X GET`, OXPd `GH_CONFIG_DIR`, 18:05): PR 130 merged 05:26:49Z as `4d19333a` (head `21690c76`, parent `bdd69839`, onto `5b5e10cd`, trees `00fba5ab`/`c9967280`, 3 files 653/0); PR 131 merged 06:54:13Z as `ab64ac58` (2 commits `0b9605b6`, `61e8098f`, onto `4d19333a`, tree `97ef6aa0` both, 9 files 712/21); PR 132 merged 07:01:33Z as `c1feee82` (head `97e84e32` on `4d19333a`, onto `ab64ac58`, trees `9c8b7470`/`620d842b`, 11 files 564/0). Each merge: 1 parent, committer GitHub. Check-runs 7 of 7 completed success at `4d19333a` and `ab64ac58`. Shared paths among the three: 0, 0, 0. Open PRs 0. Heads `21690c76`, `61e8098f`, `97e84e32` each list `CodeQL` success.
- Jira (GET through `jget.py`, `.env` read in-process by key name): OXPD2-1 28 comments last 41645; OXPD2-67, -69, -87 0 each; OXPD2-76 1 (41644); newest issue OXPD2-89; OXPD2-99999 404. Searches (`project = OXPD2 AND ( text ~ ... )`): SendReconciledAsync 0, reconcile 2, Get-Jobs 1, screens.tsv 0, target_min_px 0, swapped 0, L11 0, routes 8, profile 7, Button Manager 0, RegisterTopLevelButton 0, N11 0, HttpIppTransportTests 0, scaffold 0, flaky 0; controls OXPdLib 2, certificate 10, zzqxvbnonce 0.
- Board: `kam_rulings_today.sh` (rc 0, 18:03:39 freshness, newest row 17:32:09) and `_kam_live.sh` (`kam_live_json --limit 1000 --since 2026-12-01T00:00`, 53 rows) -> 16 rows after 15:45:13, all view=tuesday, whitespace kept (SOURCES row 1).
- Cards (`decision_queue.sh show <exact id>` x5, id filter 1 each): v2 screens ruled a 15:53:28; Mac trust ruled a 16:41:31; retry ruled a 17:29:50 (recommendation b); Button Manager ruled b 17:29:53 (recommendation a); part-2 transcription OPEN (default a at 19:30 by its text).
- Scanner (`.tools/b2473-r387/proj_b1785_copy.py`, sha256 = `b1785.py` `5e766b28...`): 0 hits over every filled record and Jira text; all ten rule controls fired. THE VERBATIM CHECK part B 16 of 16 EQUAL; controls (one space, wrong time, whitespace collapse) read UNEQUAL and 17:28:30 quoted whole reads S-NAME twice.
- Dry build in memory: CLARIFICATIONS 206 -> 212 no gap, added 23 KB, 0 bytes above 126; BACKLOG 2125 -> 2175 lines, owed 1 to 284 no gap, `[x]` 107 -> 107, anchor moves to line 2160. PRIOR WORK (a) 0 for all 20 whole filled record texts; (b) literals 0 with controls 1.
- X191 STATUS (SOURCES row 16, sha256 `7e6b25e0...`) lines 91, 410, 439, 452, 461, 1528, 1536 each hold what BL-I6 names (awk NR==n). Note the commission's "FOR TUESDAY 2" is line 1536 (1537 is item 3).

## D-decisions (the drafter's, each defaulted in the kit's Q list)
- D1: X191's STATUS is the device run's own record, not one of R387's records files, so R388 does not write it; B2479's M1, m2, m3, m4 are applied in C-208's wording and carried as owed item 283 (Q4).
- D2: 17:28:30 is quoted in part: its path holds a file name with Kam's full name, which the project scanner refuses (S-NAME x2) (Q2).
- D3: the five Button Manager differences are a new owed item 284 tied to owed item 147's device run (not a note on 147).
- D4: Jobs N11 load red = new owed item 281, no Jira (one sighting) (Q5).
- D5: TK-PRINT is a new ticket (the commission's "an owed item and a ticket") beside OXPD2-76; label `oxpd-feedback-v1-1` only (a device measurement) (Q6).
- D6: the scaffold gets no ticket; it is named in the OXPD2-69 and OXPD2-1 comments (plan item (a)); Gate B is the OXPD2-67 comment (plan item (d)); "Gate" is kept out of every Jira text (scanner S-WORD).
- D7: procedural rows (passwords, "still in a meeting") recorded verbatim with the coordinator's reading named (Q7).

## Q-questions for Tuesday (defaults in the kit)
Q1 names in his quoted words (verbatim in C-209 only); Q2 17:28:30 partial; Q3 no tick; Q4 X191 STATUS not written; Q5 N11 owed item, no Jira; Q6 labels and no scaffold ticket; Q7 procedural rows kept. Slots: CHECKS-132 (default LEFT TO THE SEAT), MAIN-AT-STAMP, RULINGS-NEW (his rows after 17:32:09; the part-2 card may rule a at 19:30 by default), PANES.

## Chain step inputs (MEASURED LITERALS rule 4)
| step | inputs | produced by / exists at BASE |
|---|---|---|
| 0 | kit, project files | BASE |
| 1 | helper, scanner copy, scratch copies | step 0 |
| 2 | SOURCES 1-20, pins, GitHub, Jira | BASE (scratch rows written by the drafter) |
| 3 | fills.json, frozen texts | step 2, kit |
| 4a | TK bodies | step 3 |
| 4b/4c | filled record texts with real keys | step 4a |
| 4e | comment bodies with real keys | step 4a |
| 4f | HHMM, comment ids | step 4e, `date` |
| 5 | every sha256, ids | steps 4a-4f |

## UNMEASURED
- PR 132's hosted verdict at the squash (in progress at 18:05:17).
- The keys Jira will assign (expected OXPD2-90 to 92) and the comment ids.
- Whether `FOR-KAM.md` line 28 and `screens.tsv` are where the review says (the drafter did not open `Panel_Screens_v2/`); line numbers in BL-I1 to BL-I3 and BL-I7 are the reviews' and analyses' (relayed), not re-read at the code.
- The compiled content of the APK and Button Manager folders his rows name (never opened).
- Any board row after 17:32:09.

## Outside-the-fences disclosure
- Read the coordinator's live board through `_kam_live.sh` (as seat tuesday, decrypted) and `kam_rulings_today.sh`; read five cards by `decision_queue.sh show <id>` only (never `list`).
- Read OXPd's `4_Credentials/.env` in-process by key name through `jget.py` (copied from the B2473 drafter's scratch); nothing printed. `GH_CONFIG_DIR` named by path.
- Read R387's lane files `.tools/b2473-r387/READY.manifest` and loaded `.tools/b2473-r387/proj_b1785_copy.py` with importlib; hashed `.tools/b1785/b1785.py`; listed `.tools/` names only (to count `r388`). Never opened `.tools/b2472-x191/`, `Panel_Screens_v2/`, `Source_Documents/`, `3_Access_Keys/`.
- Ran `tmux list-panes -a` read-only. No write outside the kit, its sidecar, this report and the scratch. No Chrome, no device, no Azure, no mail.
- First reading attempt: a `kam_live_json` call without `--since` returned an older window and one with `--limit 5000` was refused by the API (HTTP 422, limit 1000); the third call used the script's own form.

## REVISION (Tuesday's ADDENDUM to B2482, before the stamp; done 18:20 to 18:22 AEDT)
- **Board frame extended to 18:08:41**, re-read at source (`kam_live_json --limit 1000 --since 2026-12-01T00:00`, 55 rows; saved `board_raw2.json`): 18:08:23 view=tuesday `transcript from call with Steve`, 1 attachment; 18:08:41 `Decision ...: a <U+2014> Transcribe it on this Mac`. New SOURCES row 1 `ALL-ROWS-AFTER-1545-v2.txt` (18 lines, sha256 `07f73ad1...5353`); its first 16 lines `cmp`-equal to the first read. `scan_record` of the 18:08:23 row whole: [] (quoted whole). The attachment's header, read by `textutil -convert txt -stdout | head -4` (name masked in the print): `1h 20m 1s`; its file name is never written (Q2 rule).
- **Card re-printed** (`decision_queue.sh show datasec-oxpd-steve-part2-local-transcribe-1202`, id 1 line): `ruled`, `choice='a'`, `ruled_ts=2026-12-02T18:09:07.673632+11:00`. New SOURCES row 6 `card2_...txt` (sha256 `9542785a...a40d`).
- **Frozen texts changed:** C-STEVE (heading span 16:39 to 18:08; the two new quoted rows and the store line; "received at 17:28, and its Teams transcript at 18:08"; NOT settled now says an analysis of the transcript was commissioned, named as analysis, its content not recorded and for the next pass, and the AuthSuite Manager scoping is being drafted, not done); J-1 last line; H-REC; H-NOTDONE. Non-frozen: title line, DRAFTER'S CLOCK (REVISED note), RECORDED THROUGH (18 rows, "Not recorded" names B2483, B2484 and the 18:15 DEV-16 card), READ FIRST, BINDING HOLD, THE AUTHORITY (rows and card state), SOURCES rows 1 and 6, VERBATIM table (18 rows, 18 of 18), P-G row 132 (Tuesday's 18:09 MAIN GREEN read RELAYED; slot kept for the stamp, the seat's own 7-of-7 re-read kept), HOLDS, FOR TUESDAY 1 (the part-2 card added to `--delivered`, five cards) and 3 (B2483 path as ANALYSIS, B2484 in progress, the DEV-16 card id open default b, NOT recorded here), RULINGS-NEW slot reads "after 18:08:41".
- **Rebuilt and re-checked:** `build.py --write` rebuilt THE FROZEN TABLE (31 texts, 50960 characters): scan hits 0, VERBATIM part B 18 of 18 EQUAL with its four controls, dry CLARIFICATIONS 206 -> 212 no gap (0 bytes above 126), dry BACKLOG 277 -> 284 `[x]` 107, PRIOR WORK (a) 0 for all 20 record texts; every table row re-verified against the parsed texts (0 bad); the phrase "not transcribed" now occurs 0 times in the kit; slot lines 12. `stamp_check.py` exit 0 (111 claims, 111 measured; ids re-keyed by literal to the moved lines, row 1 and card measurements rewritten).
- Not read: the content of the part-2 transcript, B2483 beyond its first line, B2484 beyond its commission's file name.
