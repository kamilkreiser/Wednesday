STARTABLE: YES

# B2332 DRAFTER REPORT (lane N, NexusAI records, seat R360)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2332_SEAT-R360_nexusai-records-prs-267-275.md` (about 91 kB, 49 labelled text lines, 0 bracket mismatches). Sidecar: `...267-275.md.measured`, `stamp_check.py` rc 0 (87 claims, 87 measured). Drafter scratch and every program and raw output: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s349/d2332/`. Reads between 16:20:59 and 16:40:51 AEDT 2026-11-30 (clocks from `date`).

## BLUF
- **Recorded through pull request 265 / C-338 / section 118** (read from the records, printed by program): `CLARIFICATIONS.md` 1031578 bytes, 3332 lines, sha256 `6e6fcbeb7d1f7638`; `HISTORY.md` at main 10573 lines, `7f30e517076f2c17`, last heading PR 265; Jira newest label `records-pass-1127`. **Nine landings unrecorded: 267 to 275** (266 is the history of 265). Main `622a8a6f` (the merge of 275), 0 open PRs.
- **B2203 (R346, 267-270) and B2291 (R356, 271-273 plus the lock) never ran**: no STATUS, no `.tools/b2203` or `.tools/b2291`, no records branch. The coordinator's addendum is answered: 267-270 are unrecorded, so the ONE kit covers them, and it says both kits are superseded and must not be launched (REFUSE 2 stops if either was launched after all).
- **Form chosen to keep the kit readable:** B2203 (280 kB) and B2291 (130 kB) are bound as FROZEN APPENDICES A and B by file sha256 and by each text line's own sha256 bracket; their 98 + 56 text lines are taken by program, never retyped. The kit carries only Part C (274, 275, the RD-1041 ruling), the unified WORK, ROW order, CLOSED LIST, REFUSE, Stamp, and SEVEN REPLACEMENT lines where an appendix text is no longer true.
- **Conflicts found and corrected (the REPLACEMENTS):** (1) B2291 said whether the rd436 test fails alone "is not measured" and its diagnosis is owed; B2289 (READY) has since run it alone 3 times, 14/14 green. Replaced: B's T-1052-Recommendation, E-C4-2, E-C4-3, H-10. (2) B2203 said the lock "cannot tell" an old tree, that a holder is tested by process id alone "as in the installed lock", and that RD-1052 stays open "for the install"; the lock was replaced on 11-29 (46ee8841, RD-1053/1055 in it). Replaced: A's T-1051-Recommendation, T-1052-Recommendation, H-11. (3) `T-1052-Recommendation` is a label in BOTH appendices: the kit says each replacement is per appendix.
- **Still true and kept as frozen:** every scan expectation (22 open / 222 fixed / 7 dismissed; analyses 29/0/0 at all nine merge commits), every ticket's state (all To Do, 0 comments, RD-745 1, RD-1014 2; nothing updated since), no issue created since (1052, max RD-1056), the lock (46ee8841, 572 lines, slots-jest absent), and all 31 appendix markers at 0.
- **Demo deploy:** 622a8a6f's Deploy demo run 46346498528 and 274's 46335235545 concluded skipped, both jobs skipped, 0 pending; Actions variables 0. The texts record the skip; none claims a deploy.
- **A live pane:** `Datasec/NexusAI-N198` runs B2299 (RD-1041 build, stamped 16:24). Its kit writes no Jira and no records, so it is not a REFUSE 6 hit; its landing may move main (not a stop).

## What the kit writes (each gated by its slot)
- **Jira:** creates up to 11 (A 6, B 1, C 4: NEW-COUNTS, NEW-RECS by CREATE-274; NEW-RACE, NEW-BLOB by CREATE-275); comments 23 (A 11, B 9, C 3: RD-1014 no move, RD-1050 and RD-1049); moves to Testing up to 15 (A 7, B 6, C 2 by MOVE-275). RD-1052 and RD-1014 each take two comments, one per part. **RD-1041 is not written.**
- **CLARIFICATIONS:** one append of three sections (119, 120, 121 PREDICTED), 11 entries (C-339 to C-349 PREDICTED; numbered by program at the append). C-349 records the product owner's 11-30 RD-1041 ruling, option a, label quoted.
- **History:** one branch `records/b2332-history`, three entries, one commit, `Records: history for pull requests 267 to 275`.

## Facts re-measured (instrument; output file in `raw/`)
gh.out (274/275 PRs, files, commits, trees, check-runs, runs), logs.out (4 Build logs: VERDICT lines 28021, 28034, 28215, 28228; 6752/426, 6776/428; Z FAIL 0, EADDRINUSE 0; Deploy demo skipped, pending 0), scan.out (alerts, analyses at 9 merge commits), tickets.out (26 keys), markers.out and markers_c.out (31 + 7 markers 0, controls 1), dup.out (Part C searches), pointers.out and pointers2.out (pointers at the merge commits, absent-literal controls `[]`), build.out (bracket check of both appendices; 98 scans, 0 problems, 13 controls fired), card_rd1041.out (the one card, by `show`).

## D-decisions (drafter's, each Tuesday's to overturn)
- D-1 Appendices by reference, not a 400 kB full-text kit (the addendum asked for smaller).
- D-2 Part order A, B, C in one seat; all Jira first, then one CLARIFICATIONS append, then one history branch.
- D-3 RD-1041: entry only, no Jira write (B2299's kit leaves the comment and move to the records pass after its landing).
- D-4 Appendix A's 268 note on RD-1014 (T-1014) kept as is: true for 268; Part C's 274 note follows it.
- D-5 The limiter gap of 275 held, not ticketed (same row-per-request class as the limiter's own refusal); named in the RD-1050 comment and the entry.

## Q-questions for Tuesday (each default already assumed in the kit)
- Q-1 Model: Sonnet (rows C7, C8, G3; the texts were drafted by Opus). The seat's read is large (this kit plus about 205 kB of appendix ranges plus sources); Parts are handover boundaries. Default Sonnet; Opus changes only the word inside the quotes.
- Q-2 Accept the appendix form (B2203/B2291 bound by sha256, seven replacements)? Default yes.
- Q-3 Slots: drafter recommends JIRA WRITE; MOVE-267, -268, -269, -270, -271, -272, -249, -LOCK, -275 MOVE; CREATE-267, -268, -269, -273, -274, -275 NEW; CREATE-270 NONE; RECORDS WRITE; HISTORY WRITE. Kit defaults stay DRY/NONE/HOLD until stamped.
- Q-4 Part C creates: file all four (COUNTS, RECS, RACE, BLOB)? Default yes; RECS is a display defect only.
- Q-5 RD-1041 left unwritten now (D-3)? Default yes.
- Q-6 Keep A's 268 note on RD-1014 (D-4)? Default yes.
- Q-7 One history branch, three entries, one commit? Default yes.
- Q-8 Hard stop: stamp clock plus 5 hours (default).

## Chain inputs (each produced earlier or present at base)
Step 0: kit, appendices (present, sha256 fixed), scanner `.tools/b2131/scan1947.py` (present, 3707dc37). Step 1: Step 0's copies. Step 2: repo config (present). Step 3: GitHub/Jira (present). Step 4: Step 3's reads and Step 1's helpers. Step 5: Step 4's payloads. Step 6: Step 5's read-backs. Step 7: Step 6's entry-numbers.txt and Step 2's identity check.

## UNMEASURED
The configured-email sha256 prefix (RELAYED be76c2c1); the transitions list for keys other than RD-1038 (RELAYED from B2291's drafter); 267-273 hosted facts beyond merge sha/head/time (RELAYED from the appendices, not changed since: past check-runs are fixed); the seat-side programs (text taker, ADF, posting, three-section append, history helper) never ran on a real output.

## Outside-the-fences disclosure
One decision card read with `decision_queue.sh show datasec-nexusai-rd1041-setup-status-roles-1130` into scratch (the id matched 1 line), as the commission allowed; `kam_rulings_today.sh` once. Jira and GitHub GETs only. Nothing written in any project folder. I wrote the kit, its sidecar and this report; two earlier sidecar versions of my own were moved by `os.replace` into `fleet/state/s349/d2332/_quarantine/`.
