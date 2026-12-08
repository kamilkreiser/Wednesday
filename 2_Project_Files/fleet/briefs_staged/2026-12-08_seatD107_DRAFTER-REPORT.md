# DRAFTER REPORT: Seat D 107th brief (demo-pk rest clear-out, slow runner)

Draft: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD107_demo_pk_clear_out_the_rest_slow_runner_DRAFT.md
Bytes (wc -c): 8992. At-sign count (tr -cd '\100' | wc -c): 0. Positive control, same count on REC106/tools/demo_run_d106.sh: 4.
Subject lines in the draft: 3, none holds STOP, GO, WRAP or HOLD (checked by program, case-insensitive). PROVENANCE: 10 lines, all of the form '- fact | absolute path | read 2026-12-08', every path exists. Last line is the literal placeholder. The card line is byte-equal to line 57 of the D 106th brief (checked by program).

## REST LIST (computed here)
- shasum -a 256: b12f0e3e8f2ecf8e83e945fcf1ebcd0d5b2065293143ff3d58f049c96fdf4b70; wc -l 295; 13489 bytes; one trailing newline.
- sed -n '42,336p' remove_demo.list | cmp against remove_demo_rest.list: EQUAL (same sha256).
- By program against REC106/evidence/remove_demo.table: 295 unique refs on 187 ids; every one of those ids has all its tags on the rest list; the first 41 lines' 31 ids share no id with the rest.

## READ WHOLE
REC106 HANDOVER.md, STATE.md, DECLARED.md; tools demo_clear_d106.sh, demo_run_d106.sh, demo_readD_d106.sh, demo_hostkey_d106.sh, build_list_d106.py; evidence compare_after_d106.txt, clear_run_summary.txt, K1_hostkey.out, keep_sets_demo.txt, L1_run.txt, L2_run.txt, launch_preflight_verbatim.txt; mail/06_status_clear_body.txt. The D 106th brief; both ANSWERs to D 106th.
## READ IN PART
REC106 send_d106.py (lineage and refusal lines 1 to 12, 45 to 60); watch_d106.py (header); clear_run.out (last lines, TAG and Deleted counts); L1/L2_readD.out (df and nproc lines only); mail/07_wrap.txt (pane line); REC100 HANDOVER.md (section heads, lines 15 to 40 incl. PROTECTED SETS); history.md (identity greps only: 107th 0 and 0, 106th heading at line 1, no seatD-107th folder); D 105th brief (line 1, row C6).

## OPEN QUESTIONS
1. The read licence. The commission puts the fresh listing BEFORE the one QUESTION, so the draft makes the brief itself the licence for one key scan and one listing (saved as REC/mail/demo_read.licence; demo_run_d106.sh line 22 and demo_hostkey_d106.sh line 17 refuse without that file). D 106th's form had Wednesday license the kit before any connection (D 106th brief line 3; ANSWER kit line 7). Confirm the brief may license the read with a kit Wednesday has not yet seen.
2. Context line. The commission says do not start the runner at 70 or more; Wednesday's ANSWER to D 106th (2026-12-08_seatD106_ANSWER_demo_pk_clear_out_list_yes_run_it_once.md line 9) WITHDREW the 70 line for 75, because a fresh seat must re-key the kit. The draft says 70. Confirm.
3. Wall-clock cap. Left to the seat (commission). Worst case at the per-tag ceiling is 295 x 180 s, about 14.75 h; Wednesday may want to set the ceiling in the ANSWER.
4. Listing tool. The draft has the seat run REC106/tools/demo_readD_d106.sh in place, unedited, so the kept content pin 8c18a4beb7121d9479c3e37f0688c5d73428949db7b7929c601e9d0d5c36e160 (ANSWER kit line 9; demo_run_d106.sh line 26) still holds; its output header will read DEMOREAD_D_D106. A drafter's choice, not in the commission: confirm or ask for a _d107 copy with a new pin.
5. build_list_d106.py run in place (its line 58 hard-codes d15/d16 as current rollback; d14 is kept via OUT_TAGS, line 22) as a second check that the fresh list is byte-equal to the rest list: a drafter's addition; strike if unwanted.

## WRONG OR CONTRADICTORY IN D 106th's RECORD
- Load stop wording: HANDOVER.md line 28 and the D 106th brief line 37 say "load above 4"; the runner (demo_clear_d106.sh line 25, pattern [4-9].*) stops at 4.00 or above, as the ANSWER (line 7) says. No effect on the run (4.22).
- DECLARED.md does not list demo_clear_d106.sh, its .tmpl or build_list_d106.py; HANDOVER.md line 34 points to them as "plus".
- STATE.md ends at 02:23Z (list QUESTION sent); the run, the stop and the rest list are recorded only in HANDOVER FINAL and the STATUS mail.
- remove_demo_rest.list was written "by program" (mail/06_status_clear_body.txt; HANDOVER line 7) but no saved tool writes it (no file in tools/ names it); its content is verified above independently.
- HANDOVER.md line 25 ("never past ctx 70") is in the superseded part and is overtaken by the ANSWER's 75; the STATUS (pane 70 before the start, "under your 75") is consistent with the ANSWER.
