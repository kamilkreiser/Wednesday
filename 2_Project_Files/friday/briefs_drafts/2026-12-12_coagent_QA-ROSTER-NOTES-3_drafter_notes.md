# QA-ROSTER-NOTES-3: drafter notes (IN PROGRESS)

Drafter for Friday, 2026-12-12. Writes only in B. Launches, sends, builds and runs nothing.

## Read so far (whole)
- B/2026-12-12_coagent_ROSTER-NOTES_ADDENDUM-3_fix-round-after-second-no-go.md (435 lines by Read; 434 by wc -l per the lane).
- REV/gate_ROSTER_NOTES_2_verdict.md (254 lines).
- B/2026-12-12_coagent_QA-ROSTER-NOTES-2_check_brief.md (180 lines) and _AFTER-BLIND.md (137 lines): the model.
- lane STATUS `STATUS_ROSTER_NOTES.md` :296-418 (ADDENDUM-3 to the end; file 418 lines, 97 307 bytes at read).
- `ls` of REV/gate_roster_notes_2_tests and its M/ folder (M/ holds x9, y2, y4, y5, yl, yp, reach .diff; qa_rn2_probe.rs; logs).
- No REV/gate_ROSTER_NOTES_3_verdict.md and no gate_roster_notes_3_tests at the read (grep -i 'notes_3' over `ls` REV: exit 1, no match; positive control: the same ls lists gate_ROSTER_NOTES_2_verdict.md).

## Early observations on the lane's record (to go to AFTER-BLIND)
- STATUS :297-299: the heading's `date` was taken AFTER the first read, the lane says so (order: "at the moment you open this file"). A record slip, said by the lane: Note at most.
- STATUS :301: "READ 13:40 onward" is not a `date` output copied from a log (record rule "Times").
- STATUS :336-340: three slot reads, two 5-minute waits, written with log names.
- STATUS :343-347: every mutant as its row; [DR*] cells TRUE as measured.
- (p2) ran in archives of T3, not N3; T3..N3 is BACKLOG only (to be shown).
- Closing (b)'s three logs: the lane names b_fmt_check.log, b_clippy.log, b_list_N3.log; whether each holds rev-parse + porcelain is not said in STATUS.

## Read and run since (14:11-14:20)
- git diff N N3 whole (258 lines, 12 858 bytes, to /private/tmp/qrn3-drafter/diff_N_N3.txt); lane brief :107-176, :233-253.
- ev2/M/{x9,y2,y4,y5,yl,yp}.diff, mut.sh, probe_copies.txt, qa_rn2_probe.rs whole.
- RAN: ls-remote 14:11:01-14:11:03 (main = M, roster-notes = N3, audit-notes 77bac8fe); merge-base: M ancestor of N3 rc 0, N3 of M rc 1; merge-base N3 AN3 = M; M..N3 17 paths, M..AN3 21, shared BACKLOG.md only.
- RAN anchors.py, scope.py, blprefix.py, tally.py, logrec.py (all under /private/tmp/qrn3-drafter/py/).
- DEVIATION: one empty heredoc (`cat > tally.py <<EOF`) at 14:12, against the shell rules; it wrote an empty file, which the Write tool then overwrote. Nothing else.

## Still to write
- the brief, the AFTER-BLIND, these notes' final form.
