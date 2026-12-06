# DRAFTER-REPORT: brief for Seat K 102nd (PR 2306, KS-2393)

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-06_seatK102_merge_pr2306.md, 12648 bytes (wc -c), over the 8 to 10 KB target: the three-finding body plan and the non-fast-forward steps took the room. No at-sign (grep -c 0). Ends with the exact SELF-CHECK line, no date.

## Wrong, overstated or unconfirmed
C1. Gate verdict line count: confirmed 78 lines by `wc -l`. Line 1 confirmed exact (grep count 1). The file is 20435 bytes, sha256 05211ee39617...; line 1 plus newline is 82 bytes, sha256 13b0405ccd2c... (my own measure, NOT put in the brief; the brief tells the seat to measure the file sha256 itself).
C2. Not confirmed by me (no GitHub read, none was in scope): every PR 2306 pin (head, base.sha, 6 files +316 -4, 1 commit, mergeable true / unstable, body 8592 bytes, sha256 56519a80cc28). The gate's own reads (verdict Pins) agree with every one of them; the verdict says the same head and develop tip at two reads. Carried, marked "carried here, not re-read by the drafter" in PROVENANCE.
C3. Gate tree f2fdb7afb8e4: confirmed as the gate's figure (Q1b: both orders rc 0, tree f2fdb7afb8e4, 588 passed). Not re-measured by me. Brief labels it the gate's, not Wednesday's.
C4. The "gate's smallest change" texts quoted in the brief are verbatim from verdict lines 16, 18 and 24. One nuance: for G436-2306-5 the gate gave two fragments (push-history clause, "names a host that cannot resolve") but NOT the old strings; for -2 it gave the replacement for body AND fragment but the old body paragraph is unseen by me. The seat finds the old strings in the live body; I did not read the body.
C5. Your phrase "line 37" does not apply: in merge_k101.py the row line for pin 65f30315 is line 39 (twelve `if PIN ==` lines, K 101st HANDOVER also says 39); the brief says new line goes after it, and that the earlier twelve stay byte-identical. Measured with grep -n on merge_k101.py (lines 26, 28, 30 to 39).
C6. The ordinal counts measured now: 'seat k 102nd' 0, 'seat k 101st' 1, 'seat k 100th' 1. 5_Project_History/2026-12-06_seatK-102nd does not exist yet.
C7. Authority row confirmed at EXPIRING-GRANTS.md line 87, cell begins "We approve and merge our own TESTED Platform K work", "OPEN-ENDED ... stands until Kam withdraws it". The brief quotes the first cell only.
C8. Your claim "no required status checks in the develop ruleset" is the gate's reading (Q-line G436-2306-9); the brief says so and adds the gate's own caveat that a list outside the ruleset is NOT TESTED (branch protection endpoint 404).
C9. K 101st's "tools live in that record folder": confirmed (tools/: after_go_k101.py, merge_k101.py, pr_k101.py, mail_send_k101.py, ghx.sh). Not run or read line by line; I grepped for tree and parent handling only.

## Carried unread (not upgraded)
C10. PR 2306 GitHub state (C2); the live body text and its old strings; KS-2393's Linear state (the gate reports only that the seat saw it move Backlog to In Progress by something unidentified; the brief carries it as a gate remark); K 101st's tools beyond grep of tree, parent, PIN lines.
C11. K 101st's mail tool naming and the history.md top-entry shape: taken from its HANDOVER, not opened.

## Steps added from the K 101st record (not in your list)
C12. Boot ordinal check and KS state read-only via ks_states (K 101st boot). Clone must carry refs/pull/2306/head, and its blobless single-branch clone may not suffice for merge-tree (brief says so).
C13. K 101st traps 4 (two lines starting `Refs `) and 9 (GO subject and squash line checked by program before `run`) put in the brief. Body self-hold guard (DECLARED 1: scans ADDED lines only) is needed again because the template banner `Do not merge` stays; named in step 3.
C14. The kit already has the non-fast-forward path (K101_EXPTREE, tree assertion first, UNION-AUTO for shared paths; after_go STOP 22 when the merge tree differs from the GO's). The brief tells the seat to set it to its own measured tree and say why if it names a UNION exemption (paths are disjoint, so none expected). Also the pr tool must generalise from two edits to three findings / four strings.
C15. Wrap: history.md guards and pre-edit copy; mail kinds restricted to QUESTION, READY, MERGED, WRAP so no subject carries stop, hold or checkpoint (the brief body does use "halt").

## Decisions left for the coordinator
D1. Brief length 12648 bytes vs 8 to 10 KB: trim, or accept.
D2. Whether the plan QUESTION should wait for your licence of NEW sha256 (brief says yes) AND whether the READY needs a second licence after the patch; written as one licence (the ANSWER), then READY, then GO.
D3. Whether edit G436-2306-5 counts as two strings under one licence (brief: yes, four strings in all).
D4. The stamps: brief quotes no clock; PROVENANCE line 1 says the coordinator's read time is "in the coordinator's own read"; fill the stamp from your own record if you want it explicit.
D5. KS-2393 note: the gate says it moved Backlog to In Progress unexplained; the brief only asks the seat to read before and after.
