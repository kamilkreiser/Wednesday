# DRAFTER REPORT B2956 (kit B2956A, seat R446, OXPd_2 records), 2026-12-10 ~07:35 AEDT

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2956A_SEAT-R446_oxpd-records-x405-x412-and-owed.md` (10238 bytes, 57 lines, sha256 058595f94938825bd9da9d2fc5f92996c086c3fc2bd7da729cf26e3a574476a6; ASCII only; 8 Stamp slots S1-S8 plus the READ-WHOLE slot). Sidecar `.measured`: 4 claims, 4 measured, `stamp_check.py` rc 0 (launch mode; read list 22404 B). Drafting was read only: GET only, no project write, no Jira, `4_Credentials/` and `3_Access_Keys/` files not opened (GH_CONFIG_DIR passed as an env value only).

## Measured at source (also in the kit)
- Main `d2abf624` = PR 282 merged (X405); 0 open PRs. At main: README 8-9 still says "unchanged from 1.8.4.1"; the 3 new service folders are present; `Oxpd1ActionNames.cs:6` still says "No contract file ... yet" (new, folded into item 458); `AgentHandlers.cs:82-85` = 300 s / 330 s; the Security lines that NA1 and I-1 cite are unchanged at main (X407's d39bb649 is not an ancestor of main, so it probably landed as a squash merge; the lines were re-read at main).
- **Already filed, not refiled:** the 20:02:57 words are C-378. The 15:36:51 HP words are C-358, so R443 did file them. The Action/Security read-back cells are BACKLOG 457 + OXPD2-111 (R445). For item 3 of the commission, the kit therefore adds a Note to 457 plus, under Q-2 a, one comment on OXPD2-111. It files no new item or ticket for it.
- **Only one new C-entry: C-379**, for Kam's 20:57:42 note, byte-checked on the board (`kam_msgs.sh 120`). The board holds an equal row at 20:57:45 (a double send). The option label holds "Thu", which the weekday rule would refuse. C-379 therefore describes the tap in the coordinator's words and quotes only his note.
- **Item 7 (X405 FOR RECORDS):** X405 closes no BACKLOG item. Its STATUS says "Deferred: nothing new". Item 140 is already ticked, and 457's cells are still owed. So there is no tick, only the 457 note.
- **X412** ticked 452 and 453 itself. Its two open points (the 02:502 run-on and the narrow C3 column) plus B2950's Minor make up item 459.
- New items 458 to 462. Tickets for 458, 459 and 460 (F1, B2950 Minor, NA1). Lines only for 461 (the Security Info items) and 462 (B2949 I1), which is Q-1 a.

## Judgment calls for Tuesday
1. **BACKLOG.md is at the project root, not inside `1_Project_Definition`.** The commission's partition ("only `1_Project_Definition/**` ... nothing outside") contradicts its own BACKLOG items. The kit names BACKLOG.md and `<lane>` as the only files outside that folder the seat may write, as "granted at the stamp". Confirm this in S1.
2. **Tool path.** The commission names `fleet/decision_queue.sh`; the tool is at `2_Project_Files/tools/decision_queue.sh`. The card store holds the passkey ruling (a, 20:58:32) but not the note, so the quote comes from the board.
3. **Label check is RELAYED.** The kit expects the label search to return only OXPD2-108 to 111 (R445's creates), but I did not query Jira. Any other key is a STOP.
4. **The 457 note quotes `GATE B2954-X405: GO WITH FINDINGS`**, which collides with the 0-hit id rule (R445's DEVIATIONS 2). The kit allowlists that one string in advance.
5. Kit size: 10238 B, just inside 10 KiB.
6. Running `kam_msgs.sh` (WED_AGENT=tuesday) is a read; I found no read marker in its header.

## Not records (report only)
- X403 D3 (IssueResponseKey/Forget): Tuesday's ruling, owed before L13.
- Seen in passing, outside this commission: X411's STATUS says Kam's 17:01:48 ruling ("Set the lab printer to 180 seconds") is not in CLARIFICATIONS (it ends at C-378). It is not in the kit; Tuesday may add it at the stamp as C-380.

DRAFTER B2956: DONE
