# DRAFTER REPORT: Seat S 150th brief (close on merge round 4), 2026-12-01

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-01_seatS150_close_on_merge_round4.md. Nothing else written. No Linear, GitHub, box or mail contact; local files and read-only tools only (decision_queue.sh show, shasum, python over local JSON).

Ordinal (read 2026-12-01, /usr/bin/grep -a -i -c on BCH history.md): 'seat s 150th' 0, 'seat s 149th' 1, 'seat s 148th' 1. So 150th is free. Note: S 149th is a READ seat (one code read, no Linear writes recorded in its history line 1), not a board seat.

## C-list: commission facts found wrong, overstated or incomplete
C1. Grant row line numbers moved again: the "CLOSE ON MERGE" row is line 10 and "close, merge and archive" is line 19 of EXPIRING-GRANTS.md today (S 148th's brief and its seat said 9 and 18). Both rows extracted by program and pasted whole (1657 and 1379 bytes). The brief tells the seat to find them by first words.
C2. "39 tickets that passed the screen, then item 3's reserve": 39 confirmed by program (39 distinct keys; 28 screened out also counted; 39 + 28 = 67 as stated). But the reserve (KS-1622, KS-1841, KS-1614) overlaps the pool: KS-1841 is already one of the 39, and KS-1622 is in the SCREENED-OUT list. Only KS-1614 is a genuinely new key. The brief states this.
C3. Ruling time: commission says live board 06:35:05; the decision store says ruled_ts 2026-12-01T06:35:56. Two instruments (board action time versus store write time; the same pair as the previous card's 21:32:55 / 21:33:16). Not a contradiction; the brief quotes the store and says so. Option a's label ("Accept it on Kintsugi") and detail were quoted verbatim from `show`.
C4. "KS-1410, KS-1466, KS-2032" are three tickets but FOUR unowned items: KS-1466 has two (the originate eight-shape cell, and the measurement numbers its own comment says go "on this ticket"). A filed ticket cannot own the second, so the default files three and leaves KS-1466 D (STAMP Q6).
C5. Filing is not covered by either grant row (grep over the grants file for file/create-ticket wording found only two unrelated EXPIRED rows), and S 148th's hard limit was "nothing filed". Precedent exists: S 134th filed KS-2368/2369/2370 under Wednesday's own LICENCE FILE with `file_ticket_s134.py`, which sets no relation. "Links it" therefore needs either body-link (default) or a new one-mutation relation tool that Wednesday licenses (STAMP Q7).
C6. "Filter to Secuura by the verdict's own project line": no such line exists. 0 of 677 verdict.md files carry a Project/Lane/Client line. The brief uses a marker filter (KS key or the word Secuura, minus Datasec markers) and reports my counts: 687 folders read, 658 Secuura-marked, 0 Datasec-marked, 19 unmarked, 10 with no verdict.md (688 entries in the glob; one is a loose file).
C7. KS-2299: S 148th's HANDOVER names it as an OWNED item of KS-2287, KS-2300 and KS-2316 (not specifically "under KS-2287"). Its title (read from S 148th's census, 30 Nov) is "Seeded organisation admins carry no organisation, so once KS-2287 merges they can set no level; KS-779 recorded them org-less"; Backlog; 0 comments then; ASSIGNED to Kam's own account. Matches the card's subject, but NOT verified on the board (the brief makes the seat do a targeted read first).
C8. The "2026-10-22 Peter label edit" is an add-and-remove pair of the label "non-systemTest" (about 09:50 to 09:55 added, 15:08 to 15:09 removed). Board-wide reach is NOT measured anywhere (S 147th says so); "sits on many tickets" is evidenced for 7 of S 147th's 16 plus KS-1466 only. A current-label filter cannot find an added-then-removed label.
C9. Size: the brief is about 43 KB, over the "about 40 KB" target. The two grant rows alone are about 3 KB and must stay whole.
C10 (carried, small). S 148th's wrap mail and HANDOVER say KS-2316's OAuth note was a "judgement call"; not re-read here and not part of this round.

## Could not establish
- Board state now (In Progress count after S 148th: 182 carried only); any ticket, PR or gate on the ten; whether the census (30 Nov) PR-merged flags still hold. The ten and their order are a census-based reading order, not a judgement.
- The Peter owed count (NOT MEASURED; method and limit are in Part D).
- Whether KS-2299's assignee being Kam makes the comment unwelcome: it is a comment, not a close; flagged only.
- The payment lesson body, the Done-rule learning line, ledger rows beyond their first 230 characters (carried).
- Tool hashes recomputed and equal: move, run, lin, am, read12, ghread, find, target, scan, plus P134 file_ticket and comment_s134b; the content of comment_s134b was not read (only its hash and its lineage as described in move_s148.py's header).

## Lean on each STAMP question
Q1 default (the ten as ordered; the screen order is the alternative but gives the deferred, open-item-heavy tickets first). Q2 default. Q3 default (the S 148th stamp's auth wording). Q4 default. Q5 default (marker filter; the seat reports counts). Q6 default (three tickets; do not file a ticket for the numbers item). Q7 lean: license filing separately and body-link only; take Kam's nod if Wednesday reads "no grant names creation" strictly, since the filing is a new write class. Q8 default (the commission's own words). Q9 default. Q10 default; usage was 91 percent at S 148th's wrap, so the launch gate matters. Q11 default.

SELF-CHECK: re-read for contradictions | no clock typed with an x digit | counts agree: pool 39 + 28 = 67, ten reads, three filings (four items), reserve overlap stated in both files.
