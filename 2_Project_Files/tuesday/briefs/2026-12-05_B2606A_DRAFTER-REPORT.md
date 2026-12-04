STARTABLE: yes — kit B2606A (seat R406, NexusAI NR1 records) built at main d9800db3; all 8 keys To Do exactly as the never-stamped kit B2581E read them; 36/36 pointers PASS, 19/19 review quotes found, 0 scanner hits in 34 forms x 2 scanners; stamp_check rc=0 (75 of 75 measured)

**Differences from the sweep (B2604C section 3, RELAYED) found by my own GET:**
- None in state. All 8 keys are To Do, with the comment counts, labels and links the sweep and B2581E name.
- One wording difference. The sweep row says "RD-1060 (built by PRs 293 and 294)". At GitHub, PR 293 built RD-1071 only, and PR 294 built RD-1075, RD-1065 and RD-1060.
- PRIOR WORK: kit `2026-12-04_B2581E_SEAT-R399_nexusai-records-prs-287-292-293-294.md` (seat R399) was drafted for these exact 8 keys and never stamped. There is no `.pre-stamp`, no STATUS and no `.tools/b2581e/`, and none of its 8 markers is on the board (0 each).
- This kit reuses B2581E's 24 texts, changed by program in only three ways:
  - `main 5ab8cec8` becomes `main d9800db3` (24 places);
  - main's whole-suite figures become 6986 of 6986 across 454 (2 texts);
  - the markers change from `-04DEC` to `-05DEC` (8).

# B2606A DRAFTER REPORT (lane A, NR1, seat R406; read-only drafter, Opus)

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2606A_SEAT-R406_nexusai-nr1-records-prs-287-292-293-294.md`, **67982 bytes** (`wc -c`). Its sidecar `.measured` has 75 lines, and `stamp_check.py <kit>` gives rc=0.
**Reading total for the seat:** about 98 kB:
- the kit, 68 kB;
- `.tools/b2589b/post.py`, 15.3 kB, read by section;
- `.tools/b2604b/lib.py`, 11.2 kB;
- `payload_comment_1004.json`, 3.6 kB.

The four VERDICT files (44 kB) are not read whole. `quotes.tsv` checks each relayed line instead. The HANDOVER band is at 70/75%.
**Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s394/d2606a/`. Nothing was written anywhere else except the kit, its sidecar and this report.

## BLUF
- **Eight existing RD keys get one comment each, and at most one move each to Testing** (id 31). Moving a code change to Testing is the project's own flow: NexusAI `CLAUDE.md` line 302.
- **No create, no link, no records file, no git write.**
- **Proposed moves: 7 MOVE, and NONE for RD-1079.** RD-1079 is met for new entries but stays open for entries without a birth time (gate B2550 F-4). The commission says a key that is not fully met gets a comment naming what is left and stays To Do; its text does that.
- **NEEDS KAM: none.**
- **No gate is needed.** This seat writes records only, and every text was frozen from verdicts that were already gated.

## Facts re-measured (03:32:02 to 03:42:36 AEDT by `date`)
**GitHub** (`gh api -X GET` under the NexusAI GH_CONFIG_DIR):
- main is `d9800db3` (PR 297's merge).
- Pulls 287, 292, 293 and 294 are merged, with the merge commits, parents and commit/file/line counts in THE CHAIN.
- `compare/<each merge>...main`: behind 0 for all four.
- Since `5ab8cec8`, only index.js (+22 -22), feedback-admin.js, two tests and the counts file changed. Every other evidence path has a blob equal to B2581E's.
- Check-runs: 8 per commit, as the kit says. d7105916's audit failure is the tar advisory.
- All five Deploy demo runs read `completed skipped`.
- Build logs, bytes printed first: 6911/448, 6919/449, 6953/453 and 6986/454 (main). `Z PASS` counts equal the suite counts, and `Z FAIL` is 0.
- main's per-file PASS lines are 1 each for all ten files.
- main's audit log reads passed with 0 FAIL lines. The control (the d7105916 log) reads 1 FAIL line, for tar.
- The lock versions are as the kit says (617 entries).
- Dependabot: 0 open / 122 fixed. Code scanning: 22 / 223 / 7. Actions variables: 0 / 0 / 0.

**Jira** (`rd.py`, 03:34:41; all comments read, sorted client-side):
- The 8 keys are as BLUF (2).
- The existing comments are 41677 (RD-1076) and 41641 (RD-1073). Both are records notes in the BLUF/Recommendation/Detail heading form, with markers. Neither is a person's reply.
- Each key has 10 transitions, with exactly one `(31, In Review, Testing)`.
- RD-99999999 returns 404.

**Pointers:** `evid.py` over `pointers.tsv` gives 36 PASS and 0 DIFF at d9800db3. The planted E29 at line 1519 reads DIFF, as it should.

**Review quotes:** all 19 `quotes.tsv` rows have count 1. The planted quote reads 0.

**Board search:** `terms.txt` has 32 rows (03:36:32 to 03:36:39).
- Both marker sets (`-05DEC` and `-04DEC`) read 0.
- "pull request 294" and "5ab8cec8" each match only RD-1064. That ticket is RD-1064's own record, not a duplicate.
- `key > RD-1081` reads 0.
- Controls: docker 70, LAND-291-1077-03DEC 1, DSADV-287-02DEC 1, FBADMIN-297-05DEC 1 (RD-1081).

**Scanners** (`scan2606.py`): I ran both on my scratch copies.
- `scanlib1114`: copy sha256 `8b505e226be3ec38`; its controls return ok True.
- `scan1947`: copy sha256 `3707dc37c4795fbf`; selftest gives 67 ok and 0 FAIL.
- Coverage: 24 texts plus both fill-ins, 34 forms, each scanned as written and with underscores as spaces.
- Result: 0 hits, 0 bytes above 126, every bracket equal to its sha.
- Every control listed in the kit fired.

**Panes:**
- No pane name holds NexusAI (0). The control, `tuesday`, reads 1.
- The four OXPd2 X253 to X256 panes are OXPd builds.

## Chain inputs (MEASURED LITERALS rule 4)
| Step | inputs | produced by |
|---|---|---|
| 0 | kit; both scanner sources; `pointers.tsv`, `pointers_planted.tsv`, `quotes.tsv`, `terms.txt`, `search.out` | exist at BASE (project files; drafter scratch) |
| 1 | GitHub/Jira GETs; raw files; pointer and quote files | GET; Step 0 copies |
| 2 | `terms.txt`, `search.out` | Step 0 |
| 3 | THE TEXTS from the Step-0 copy; scanners | Step 0 |
| 4 | payloads, comment check, DONE-WHEN READ, snapshots | Steps 1 and 3 (snapshots taken in Step 4 before the first write) |
| 5 | before-snapshot | Step 4 |

## D-decisions (the drafter's)
- **D-1 Comment shape: headings BLUF / Recommendation / Detail, one paragraph each, with the marker at the end of Detail** (B2581E's shape and the shape of the existing comments 41641 and 41677 on these keys). R405's paragraph-only doc was used for a different text set. The form of the kit (sections, slots, scanners, STATUS, last line) is R405's.
- **D-2 Texts reused verbatim from B2581E, changed only by program in the three classes above.** B2581E's evidence still holds at d9800db3 (36/36), and every relayed review line was re-found. I re-wrote no sentence, so B2581E's sentence-source table carries over (the kit's evidence table, re-pointed at d9800db3).
- **D-3 Markers changed to `-05DEC`.** The `-04DEC` strings are searched as well (0 each), so a late B2581E run would be caught.
- **D-4 No text names PRs 295 to 297.** Main's move past `5ab8cec8` is handled by pointer re-runs, not by words.

## Q-questions for Tuesday (each with a default)
- **Q-1** Comment shape: headings (D-1). Default: headings.
- **Q-2** RD-1079 move. Default **NONE**. It gets the comment only and stays To Do, because it is open for old-form entries (B2550 F-4). Alternative: a later pass files a follow-on key for old entries and then moves RD-1079.
- **Q-3** RD-1076 move. Default **MOVE**. B2550 F-1, F-2 and F-3 (test and measurement gaps, no code defect) are named as limits in its comment. No new key is filed; a test-only follow-on is owed to a later build lane.
- **Q-4** RD-1073 move. Default **MOVE**. Its acceptance was met at PR 290 (comment 41641). The only condition the review set (that the new-link shape have a ticket) is met by RD-1079.
- **Q-5** The two shapes in B2566 F2 (first-run-setup.js 4503 and 3380, still raw at main). Default: named in C75-DETAIL, with no create. Sweep lane NL3b owns first-run-setup.js.
- **Q-6** Records files (CLARIFICATIONS/HISTORY/JIRA.md) for PRs 287 to 297. Default: owed to one later records-file pass. The commission holds this lane to R405's limits, Jira only.
- **Q-7** Hard stop. Default: the stamp clock plus 120 minutes. The 15 writes are paced by the marker polls.
- **Q-8** Launch. Default: now. No NexusAI pane was open at drafting. NL3a (RD-1080, a build) writes no Jira and may run alongside; never run beside another `Datasec/NexusAI-R*` pane.

## UNMEASURED
- Every red-first set and the container probe: RELAYED from the verdicts, not re-run.
- `do_move` in `.tools/b2589b/post.py`: I read its signature only (grep), not the body.
- The seat's own helper and selftest: not written by me.
- Whether a person reads the existing comments differently. I judged them by their form: markers and BLUF headings.

## Outside the fences
- **Writes:** none outside the kit, the sidecar, this report and my scratch.
- **GitHub:** GET only. **Jira:** GET only. No `decision_queue.sh`, no card read.
- **Sidecar:** to change it I moved the first two versions to `scratch/old/` and re-ran `--init`; nothing was deleted.
- **The one tool I executed in scratch:** `scan1947.py --selftest` on my own copy.
- **Not read:** WEDNESDAY, FRIDAY, `briefs_staged/`, `scoreboard.md` and `_ledger.md`.

LAST READ: Sat  5 Dec 2026 03:42:36 AEDT
