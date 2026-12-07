# DRAFTER-REPORT: 2026-12-07_seat_board_followups_435_436_u29.md

## Read whole
- Model brief: briefs_staged/2026-12-06_seatS157_board_after_ks2399.md (9622 B), whole.

## Read in part
- Gate 435 verdict.md: first 9000 of 18421 bytes (BLUF, pins, findings G1 to G10 up to the start of G10's tail). Findings G2 to G5, G8 complete.
- Gate 436 verdict.md: first 10000 of 20435 bytes (BLUF, G1 to G10, start of TESTED Q1 to Q2). G2 to G4 and G9 complete.
- Daily note 2026-12-06: only passages matching 'dependency audit', 'KS-2400', 'U 28th', 'KS-2393 ... Backlog' (python context extractor); 2026-12-07 note: the one KS-2400 match and 'U 28th' line numbers.
- Seat U 28th's HANDOVER.md (grep lines only), mail/12_READY.txt line 46, mail/14_wrap.txt line 15; Seat S 157th's HANDOVER.md lines 1 to 12 and its tools listing; history.md counts.

## Ordinal
Highest S ordinal in scoreboard.md and the 7 Dec note by grep -o: S 157th (3 hits; 154th to 156th 2 each). history.md: 'seat s 157th' 1, 'seat s 158th' 0. So S 158th. The brief file name uses no ordinal, as instructed.

## Carried without checking
- Everything from Seat U 29th (item 7 figures, the KS-2396 move at 03:36:23Z, actor bot GitHub, PR 2307): from the commission only; no file or Linear read.
- CLOSE ON MERGE row and its expiry (end of Monday 2026-12-14): from the commission; EXPIRING-GRANTS.md not opened.
- Gate 436 line 1 head sha used as the close condition: read from the verdict.
- "KS-2400 has no priority set" and the S 157th filings: from the 6 Dec note, not Linear.
- That KS-1707's 2026-11-12 comment carries the GHSA-gcqx item: from S 157th's HANDOVER line, not Linear. KS-2401 is per that handover only the glob override item.
- PR 2305 and PR 2306 merge state: not read; the brief tells the seat to read it.

## Doubts
- Item 5: the 6 Dec note has no "U 28th's items" list. I took U 28th's own READY/wrap "open for you to route" items (a), (b), (c). If Wednesday meant other things (the 6 Dec drafter's "six open decisions", the 3 harness faults, or uncommitted vault note lines, which the seat cannot route), the brief is wrong there. Item (b) is probably the same as the deepmerge baseline row S 157th already handled.
- Gate 436's G2 "fragment half": the verdict names the body paragraph and "the flow fragment" but no fragment path; the brief tells the seat to find it.
- Gate 435 G2/G3 line citations are as the verdict gives them (suite lines 408 to 463, guard comment 90 to 98); G3's fix list refers to the fragments without paths.
- Item 6's timestamp 03:36:23Z is as given; `date -u` in this shell printed 03:40 on 2026-12-07, so that event is only minutes old by this machine's clock; I did not reconcile with the daily note's 14:39 local entry.
- Provenance lines for commission-carried facts cite "commission text from Wednesday" as the source, which is not a file; adjust if you want a path.
- SELF-CHECK line left for Wednesday to fill (no clock typed).
- Size aimed under 9 KB; see wc -c in the final message.

## Not understood in the model brief
- "Ordinal [W: ...]" bracket convention, and "keys only inside python": followed literally, not interpreted. Why S 157th's brief says "Four Linear writes ... each on its own licence" while STEPS batches A, B, C: I mirrored the plan-first/one-licence-per-write pattern.
