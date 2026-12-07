# DRAFTER REPORT, Seat S 169th brief, 2026-12-08

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatS169_rulings_posts_and_gate442_444_followups_DRAFT.md
Size: wc -c 21942 bytes (cap 22 KB; the stamp text will add to it, so the coordinator should check wc -c after stamping). To fit I cut prose, not the PROVENANCE block. At-sign count 0 (tr -cd, whole file); control: the same method counts 27 of the hash character. Placeholders <<COORDINATOR STAMP>> and <<SELF-CHECK TIME>> present once each. The heading RULED BY KAM, NOT YET IN AN ARTEFACT present once, with the six rulings under it inside PART B. Clock times in the brief are copied from sources (06:55:24 to 06:57:49 from the daily note; 06:56:47, 06:58:17, 06:58:20, 06:58:23 from decision_queue show; 16:21:15Z from K 109th's wrap; merged_at from the daily note); none typed by me.

## Read whole
- S 168th brief as sent; S 168th DRAFTER-REPORT; S 167th brief as sent; S 167th licence (ANSWER_licence); S 167th HANDOVER.md; S 167th drafts T2 and T3 and T4, each title and body (I also ran shasum on all six: T2 body 76c3df34..., T3 body c6309ebc..., T4 body 81282b47...); S 168th HANDOVER.md, DECLARED.md, drafts C2_KS-1727 and C3_KS-1148; S 168th ANSWER_licence; gate 442 verdict (168 lines); gate 444 verdict (62 lines); K 110th wrap mail; K 109th wrap mail; C 65th READY mail; C 65th ks1831_comment_draft.md; C 66th plan mail (batch_20261207T202518Z.txt); seatC66_ANSWER_plan.md; the show output of all six ruled cards.

## Read in part
- EXPIRING-GRANTS.md: lines 11 and 13 only, by sed (conditions quoted exactly).
- Daily note 2026-12-08: line 95 (Kam's verbatim answers) and the entry starting '- 07:20' (PR 2312 merge), by sed and grep; line 53 only the heading.
- S 168th ANSWER_x1_link and NOTE_context_line_85: first 800 to 1200 characters only. S 168th T_X1 title and body: first 20 lines.
- BACKLOG.md: first 40 lines and a grep for ticket keys only (path confirmed, 1335 lines).
- decision_queue.sh list: filtered by grep for KS-2049, KS-1831 and wallet.
- history.md: grep counts only ('seat s 169th' 0, 'seat s 168th' 1, 'seat s 167th' 1, random token 0). Record folder for the 169th: absent.

## NOT read
- Any live Linear or GitHub state (no call made); KS-1890, KS-1831, KS-2049, KS-1148, KS-1727, KS-1739 on the board; any code; any tool source; S 167th's C1, C2 and T1, T5 to T7b bodies; S 165th folders; the batch mail of K 108th.

## Wrong or differing from this commission, against the sources
1. Tool path: decision_queue.sh is NOT at fleet/decision_queue.sh. It is at /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh (I ran `show` there; it works). The brief gives the real path.
2. Times: the commission says Kam answered 06:56 to 06:57. The daily note says live board 06:55:24 to 06:57:49, and the store's ruled_ts are 06:56:47, 06:58:17, 06:58:20, 06:58:23, 06:58:27, 06:58:30. The C 66th reads the briefed 06:56 and 06:57 as board-view times. The brief gives both sets, labelled.
3. KS-2049 card: decision_queue show prints no "note: build it now"; that words appears only in the daily note's verbatim line (line 95). The brief quotes the daily's form.
4. "PART C" is two things: in the commission it is gate findings; in the S 167th brief it is the KS-1890 comment. I found that S 167th's "PART C" is an INSTRUCTION only (its brief's PART C, its HANDOVER line 11, its licence item 5): no draft file exists in its drafts folder. The brief puts it as A4 and says so. The S 167th licence says T2 to T4 "are NOT read by me yet"; the coordinator has not read their bodies.
5. BACKLOG.md: the commission says the S 167th and S 168th briefs name it. They do not (grep). The real path is /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/BACKLOG.md. The commission says the seat "records them in BACKLOG.md". The file sits in the shared checkout (K 110th and K 109th both say so) and the S briefs forbid git there, so I wrote that the seat DRAFTS the entries in its record folder and edits the file only on a licence by path and sha256. That is my design choice, flagged as the coordinator's decision in the brief.
6. Gate 442: findings match the commission (two Mediums, two Lows, Notes N1 to N5). Gate 444 has 8 findings: G444-2314-1 Medium, -2 Low, -3 to -8 Notes. The commission names only -2 from it; the unspent nonce is -4, the case-sensitive guard -5, the stale e2e lines -6. All four items of D2 are in the sources. The C 65th's mail gives the mapDbStatus gap and the dead anchor refusal (documents 1632) as its own finding, not by a gate id.
7. C 65th draft: the shasum matches b79a3d3e... and 883 bytes. The draft is stale (it says PR 2314 is awaiting its gate, and who-may-sign is an open card; both now false). The brief says rewrite as a new file.
8. KS-1148: Peter subscribes and has commented (the card's BLUF) and S 168th's tool refused a comment there for that reason (S 168th HANDOVER); the coordinator ruled that a post there is a message to a person. So the KS-1148 ruling comment is marked "expect HELD" in the brief. This follows the commission's "no comment may address or mention-tag Peter".
9. E2: S 168th's HANDOVER says the wallet-signature test red is already on KS-1727 with a cause named Node 26 and KS-1739; the commission says draft a new ticket. The brief says search first and comment there if it fits. I did not open KS-1727 or KS-1739.
10. E3: the ks860 red is a C 66th base run (1745 of 1747). The gates measured 1746 of 1747 (gate 443, whole package), so ks860 is a second red seen only by the C 66th. The brief says so.

## Could not establish
- Whether node 24 encodes cbor whole: in no file. The brief says not established and tells the seat to ask the coordinator for the C 66th's node 24 result.
- Whether any ticket exists for the deleted-mapping gap, sign-wallet, cbor, ks860 or the gate findings (no board access).
- Subscribers of KS-1890, KS-1831 and KS-2049 (the brief makes the seat list them and treat Peter or Stuart as HELD).
- Whether PR 2312's merge commit equals develop's tip now (the daily's read said so at its time).
- Whether the KS-1148 ruling comment replaces S 168th's C3: my reading is no (different fact); the seat decides.

## Other
- The deploy precondition (JWT scopes of a real provisioning key; whether Platform S sends tenantSlug) is from K 110th's wrap and gate 442's NOT TESTED and FACTS sections; the brief puts it in the A4 KS-1890 comment, or the deploy-owner ticket, or a new ticket, at the seat's search. That placement is my proposal as coordinator's decision, marked so.
- No Done move is commissioned; the brief states that nothing closes a ticket and quotes the S 168th form's evidence rule in my words.
- Fixed to the S 168th form: section order, seat rules, mail forms, licence pattern. The "RULED BY KAM" block moved up into PART B, as the commission asked.
