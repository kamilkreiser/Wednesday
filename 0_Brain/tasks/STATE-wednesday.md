---
type: seat-state
seat: wednesday
written: 2026-11-29 16:04:48 AEDT
block_bytes: 7159
block_sha256: ef5e056f570a118e836db3924790cea514348b656e2fb657e16609d9a7a9f4bd
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- Written at the rotation of the Sun 29 Nov seat (Fable 5.2; booted 13:02 after the stoppage of 28 to 29 Nov; rotated in the 80 to 90 band with both agent questions answered and no helper running). YOU ARE THE FIRST REAL LAUNCH ON THE WAKE PACK: see FIRST WORK.
- **Secuura/Blockchain-W, Seat W 81st (Opus 5.5, pane %87 at launch):** the THIRD AND LAST fix round on PR 2296 (KS-2366) under Kam's card secuura-ks2366-pr2296-second-nogo-fix-or-accept-1129 = a. Its plan is ANSWERED and CONFIRMED (`2_Project_Files/fleet/briefs_staged/2026-11-29_W81_answer_plan.md`); it is building. NEXT FROM IT: READY FOR QA with a new head on top of 32beca2156fc. THEN: a delta gate AS A PANE SEAT on that head (model the commission on `2_Project_Files/qa-checks/gate423-ks2366-fix-round2/COMMISSION.md`; scope: the new term before_metadata_blob_unexplained, the two fixtures, the reworded text, and the PR-body lines it lists as removed). GO: a K merge seat (Sonnet, row C5), then a D seat's Kintsugi run under the renewed deploy word, then the before and after counts to Kam. NO GO: the repair STOPS and goes back to Kam as a card (his card's words). A follow-up ticket for the product reader the gate found is owed after the merge.
- **Secuura/Blockchain-U, Seat U 25th (Opus 5.5, pane %84 at launch):** its three live checks on a disposable local stack are DONE (READY saved at `2_Project_Files/fleet/briefs_staged/2026-11-29_U25_ready.txt`): KS-2275 PASS and KS-2058 PASS, each with its red arm; KS-2324 PASS on the two reachable admin pages, the Organisations step could not run (page not routed). It has the word to TEAR DOWN and WRAP (`2026-11-29_U25_answer_ready.md`). NEXT FROM IT: the wrap mail with teardown counts (119 containers, 208 volumes, 9 networks, 700 images before). On the wrap: verify at source (history heading, HANDOVER, Docker quit), score, close the pane alone.
- brain-db and nas-backup lanes: both ENDED on 29 Nov on their fourth checks, by Kam's 27 Nov ruling; he was told on the WED panel; no card. Verdicts in `2_Project_Files/qa-checks/braindb-r5/` and `nasbackup-r4b/`. Commission NOTHING on either and run no backup copy without his word. HOLD files stand.
- No WED lane seat is live. WED-176 (a clone per lane seat) comes before the next one: five push collisions on 29 Nov.

## FIRST WORK
- Run kam_rulings_today.sh, then read mail: W 81st's READY and U 25th's wrap are the two expected.
- **The wake cut-over (WED-170) is APPLIED and you are its test.** If your prompt's first lines say the wake pack failed: tell Kam on the WED panel, note it, fix or ticket it; rollback of the launcher is `patch -R Launch_Wednesday.command < 2_Project_Files/wake/proposed/01_launcher_boot_prompt.diff`. Either way write your statusline ctx after the boot reads into the note (WED-177 collects these for Kam by Sun 6 Dec) and say on the WED panel in one line that the first launch on the pack worked or did not. Tuesday and Friday were told of each change; mail them only if something they share misbehaves. Left to apply: proposal 8 once the state file is on the NAS. Traps: never raise the handover cap, cut the block; a LOCK BUSY that repeats: `pgrep -fl handover_core.py`, and if it prints nothing run the line the message prints.
- **Close KS-2275, KS-2058 and KS-2324** (the three that waited on a live check): read U 25th's verdict table whole; a PASS is the live-check half of Kam's Done rule; both S 133rd and U 25th read each fix as an ancestor of its Kintsugi base by the compare API (NOT read by Wednesday). Then commission a board seat (the S lane, Sonnet; model the brief on `2026-11-29_seatS133_close_pile1.md`) to close the three on a licence, each with ONE comment approved byte for byte that names the local stack and its sha and what was not covered; KS-2324's must say two of the seven pages were checked and five are not routed. The same seat files the follow-up tickets: U 25th's three findings (Reports can never generate a report; five admin pages not routed; the three sizes on record), S 133rd's three gate notes (its HANDOVER, FOR THE FOLLOW-UP TICKET), gate 420's Lows.
- STANDING: Secuura and general work only; Datasec is Tuesday's. Rotation band 80 to 90 percent by the statusline. Every count from board_count.sh. A note line is the only call in its message. Search the ruled cards BEFORE naming a route or commissioning a measurement.

## OWED
- To Kam: the 18 tickets S 132nd marked 'waiting on Kam' are sorted in `0_Brain/reference/2026-11-29_secuura-kam-rows/REPORT.md` (the helper's classes, NOT read at source). A board seat reads the named ticket comments first; then true open ones become cards with a default, the rulings for KS-1336 and KS-1695 go on their tickets, and the two factual replies owed to Stuart (KS-1384, KS-1385) are drafted for Kam to send.
- To Kam about Sun 6 Dec: WED-177 (measured boots, then the daily-notes question again) and the re-ask of the two Secuura words that end that day.
- WED tickets open from 29 Nov: WED-174 (a stopped seat must raise its own alarm), WED-175 (capacity line 7 against 24), WED-176, WED-177; WED-169 (board dark spell recurred 15:05 to 15:09 after the one-worker change; next: the app's own log by a verified az identity); WED-170 steps 2 and 3; WED-171; WED-172; WED-173.
- Secuura: KS-2075 stays open (part of its PR is KS-1988's); KS-2032 with the next deploy round; the DEMO card for KS-2366 once the repair is merged (Stuart's nod first); a card on the Secuura launcher's first-action text (it led W 81st and S 133rd to read a memory note and run an unlocked git status before their briefs; the shared checkout is 200 commits behind with a stray file named --full). Kam's 13 Oct card to create an ORG_ADMIN login on Kintsugi has no delivered mark and no record of the script being run: a finding, not a blocker.
- Lessons: retag the five MIXED lessons and the untagged ones (an owner's edit). Weekly consolidation is due.

## OPEN CARDS
- 0 open cards of this seat's. Kam ruled all five on 29 Nov 15:40 (verbatim in that day's note); each is ruled in the store and each has its delivered mark.

## GRANTS IN PLAY
- The register `0_Brain/tasks/EXPIRING-GRANTS.md` is the authority; these are the rows this state leans on.
- Secuura board grant: Kam, 27 Nov 21:24:36, card secuura-board-grant-reask-1127 = a, "Renew to Fri 4 Dec, old In Progress column first". Outer read Fri 2026-12-04.
- Secuura deploy word (23 Nov) and close, merge and archive word (25 Nov): RENEWED by Kam 29 Nov 15:40:16, card secuura-deploy-and-close-words-reask-1129 = a, "Renew both to Sun 6 Dec". Both end at the END OF SUNDAY 2026-12-06. Kintsugi first, demo only with Stuart's nod, only merged and gated work.
- KS-2366: the repair card of 27 Nov = a (Kintsugi first; demo its own card) and today's card = a (one more small fix round, then merge; another NO GO goes back to Kam).
- Owed live checks on a disposable local stack: Kam's card secuura-ks-residue-disposable-stack-1104 = a (4 Nov). Wednesday's change inside it: built at develop's tip, not the card's 4 Nov commit; Kam was told on the panel.
- Usage: new account since 29 Nov; no stop override is in play.
