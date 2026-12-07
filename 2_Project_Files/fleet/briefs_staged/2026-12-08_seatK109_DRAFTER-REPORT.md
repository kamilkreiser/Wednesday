# DRAFTER REPORT: Seat K 109th brief (PR 2314)

Draft: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatK109_merge_pr2314_DRAFT.md, `wc -l -c`: 69 lines, 18547 bytes (the form: 70 lines, 19185 bytes; I removed five blank lines to get under its line count).

READ whole: the K 108th form; gate 444 verdict (62 lines, 13273 bytes); the builder's READY mail; the builder's pr_body.md (2634 bytes, ends with a newline); K 108th's HANDOVER.md and DECLARED.md; the GO sent to K 108th. Listed: K 108th's record folder, tools/, evidence/, mail/. Grepped: merge_k108.py (last `if PIN ==` line 53, KS-1690 line 58), squash_check_k108.py (closing-word control form exists), history.md ordinal counts (109th 0, 108th 1), EXPIRING-GRANTS.md lines 61 and 11.

NOT read or not checkable: live GitHub (PR, title, files, checks, develop), PR 2314's four files, PR 2312's file list (the no-overlap claim is the builder's one line), the content of any K 108th tool beyond those greps, whether `worktrees/s-k108-base` holds refs/pull/2314/head, the Linear ticket.

Disagreements and oddities:
- The instruction says the PR 2313 form cites line 61 only; the form also cites line 11 (renewal to end of Sunday 2026-12-13). I kept both. Line 11 itself says that date is Wednesday's reading, not stated by Kam; the draft says so.
- The form's tool pr_k108 refuses a body PATCH, so this row needs a new small tool; the draft orders one (pr_body_k109.py). Not in the instruction.
- The PR title is not in any source I read; the draft makes a closing word or missing `Refs KS-1831` in the live title a QUESTION. The squash subject is the unedited title, so "Refs KS-1831" in the message depends on it.
- The order of the body append (after the plan ANSWER, before READY) is my reading of "BEFORE the merge" plus "READY carries the body section as appended"; the instruction did not fix it.
- The gate's R3 widening (expired, pending_certification, unmapped) is the gate's wording; the body section omits line numbers (3404, 3678) on purpose. The gate says R3 first appeared only in the READY mail, which the builder's mail confirms.
- The gate's body byte count: 2634 bytes vs the API's 2625 characters (multibyte); the draft tells the seat to measure bytes and check the old body is an exact prefix.
- Closing-word grep over the builder's body: 0 hits, no positive control run.
