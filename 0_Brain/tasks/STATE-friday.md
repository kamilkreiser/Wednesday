---
type: seat-state
seat: friday
written: 2026-12-07 19:08:37 AEDT
block_bytes: 6735
block_sha256: 499f453514123363e09508ce8059653cba1743421cd575ee7ac5e6a17e2da339
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-friday-archive.md. Never hand-edit, never append.
---
Written by the Friday seat that booted Mon 2026-12-07 at 19:03 (the first boot on the wake pack; ctx 37 percent after the load), at its 50 percent checkpoint. Tree /Volumes/Laptop-DEV/FRIDAY. Daily note 0_Brain/daily_friday/2026-12-07.md (this seat's entries start at "BOOT of the Friday seat after the rotation of the 18:37 seat"). B = /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts. Project repo '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; its STATUS files in '…/coagent/5_Project_History/'. Verdicts: 0_Brain/reference/2026-11-16_claude-to-claude/m1_review/. The METHOD NOTES at the foot of 0_Brain/tasks/NEXT-PICKUP-FRIDAY.md still hold (28 lines; read them before the first tool use on the board, the note or a seat). No background job or in-session agent survives a rotation: re-arm friday/wait_any.sh on each file named below, and commission again any drafter whose files are absent. BOOT ECONOMY: never `ls -la` the project's 5_Project_History or the claim list whole (about 160 and 56 lines); grep them. Hooks refuse any `cd`: absolute paths.

## FLOOR
General/Claude to Claude (claimed, OPEN by the claim list). MAIN IS fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 (ls-remote at this seat's boot); read it again before every GO; land ONE lane at a time.
- %36 SERVICES: on fix round 6 under B/2026-12-07_coagent_SERVICES_ADDENDUM-13_line-says-so-and-silent-holder.md (Kam's card ruled a: "One more short round, then a check of those lines"). It builds on b7182a39f572eaa80a2a6360bb192b9b0497ef25 and ends READY FOR QA SERVICES R6 in STATUS_SERVICES.md. Any answer to it goes back to a reader before it goes. ITS CHECK IS BEING DRAFTED AHEAD: B/2026-12-07_coagent_QA-SERVICES-R6_check_brief_DRAFT.md, ..._AFTER-BLIND_DRAFT.md, ..._FOR-FRIDAY.md (an in-session opus drafter; the head is the placeholder {{HEAD}}). If the three files are absent, commission again from the R5 pair as the model.
- %107 PAIR-RESTART: AT READY, head 981b3dd53dd746a171121f883dc5cc9bf86df389 on origin. Its base is the OLD main c2f59eb8d130cb592ea3a9e8f101737b1141abdb; the pane is kept for the merge-main round; its idle wake is acked. ITS CHECK IS RUNNING: pane %119 'General/CoAgent-QA-PAIR-RESTART' (brief B/2026-12-07_coagent_QA-PAIR-RESTART_check_brief.md). Its blind list and the AFTER-BLIND opening time are in its STATUS (read by this seat). It ends VERDICT GO or NO GO PAIR-RESTART in STATUS_QA_PAIR_RESTART.md; verdict m1_review/gate_PAIR_RESTART_verdict.md (tracked in this tree: commit it by name before a claim listing or a rotation if it changed). If its STATUS is older than 20 minutes, capture the pane before believing it is at work.
- %68 WIZARD part 2 and %39 LAUNCH (STOP Q6): both wait for SERVICES to land.
- PC WORK ORDER WO-G2: DONE AND READ. The reader's file 0_Brain/reference/2026-11-16_claude-to-claude/pc_results/2026-12-07_WO-G2_results_READ.md was read whole by this seat: main at fcfe303 builds, lints and passes its Windows tests on the PC; two tests ignored by design; the commands as typed were not in the mail. Kam told on the board.
- UNINSTALL GUARD, NEXT ROUND (lane PC-UNINSTALL-GUARD-2): a build brief is being drafted by an in-session opus drafter: B/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_brief_DRAFT.md and ..._FOR-FRIDAY.md. Absent: commission again from the nine-item list in the old pickup, line 19. Then: Friday's rulings on its slots, a second reader, name_addendum.sh --check, launch by friday/general_seat.sh only when load1 by uptime is under 7 (it read 6.93 at this seat's boot).
WED, our own tooling:
- The wake pack boot works for Friday (this boot). Revert line, only when no launch is in progress: git show 7fc0974e2202532794030b5ecb30a6325a7d88b8 -- Launch_Wednesday.command | patch -R -p1.
- WED-179 (Linear, In Progress): Kam's live-board messages wake no seat since 1 Dec. Run kam_rulings_today.sh at every checkpoint and after every wake.
- RULE until WED-180 closes: after a merge or push in this tree, git fetch, then git merge-base --is-ancestor <sha> origin/main. A push is a call of its own.

## FIRST WORK
1. kam_rulings_today.sh, newmail.sh, the pane statusline.
2. Arm ONE wait_any on STATUS_SERVICES.md and STATUS_QA_PAIR_RESTART.md (5400 seconds).
3. SERVICES at READY FOR QA SERVICES R6: read the seat's round-6 STATUS section whole; rule the check drafter's slots; a second reader on the pair; fill {{HEAD}} by program from ls-remote; launch with friday/general_seat.sh (form: ps shows a live seat's line; or cockpit.sh add as the 18:54 entry of the note shows). At a STOP Q12: read the question whole, answer by an addendum that a reader sees first.
4. PAIR-RESTART at the verdict: read it whole; score and pane_close.sh %119 in the same action. After a GO the lane needs a merge-main round (an addendum, second-read; %107 takes ONLY the line form in the method notes) and Friday's merge check before landing; then the delivered mark for restart-forgets-dead-code.
5. The uninstall guard's next round, as on the floor.

## OWED
- To Kam with the services outcome, plain lines: the README sentence that a refused program was "never sent anything" is untrue, since every check sends one status request; and the cost of Friday's ruling in ADDENDUM-13: the app's own daemon that has stopped answering is left running by the app.
- To Kam, one line once the drafter has explained it at the code: the first sentence of the uninstall message is untrue when the link is ABOVE the data folder.
- CARRIED for the services landing: the brief's section 7(c) (README build and test from a fresh target) was checked by no round.
- Delivered marks for Kam's 16:40 rulings of 7 Dec still open: the uninstall message (that lane's next round), restart-forgets-dead-code (the PAIR-RESTART landing).
- Mechanism owed (ledger): chat_reply.sh and decision_queue.sh refuse a clock time without a source; a guard for state words in board lines.
- A stranded autostash from safe_push (rc 6) holds the usage feed alone; kept, never dropped.
- The week instruction file WEEK-INSTRUCTION-FRIDAY.md still says status live with valid_until 2026-09-26: lapsed, not acted on; not carded by this seat.

## OPEN CARDS
None of Friday's is open by the previous block and the stale-card tool's line at this boot (0 over 48 h); the queue itself was not listed by this seat.

## GRANTS IN PLAY
Headings in 0_Brain/tasks/EXPIRING-GRANTS.md: "FRIDAY: continue building everything to get Claude to Claude (General) production ready"; "FRIDAY: work with the Windows PC to build CoAgent; install what it needs"; "a second, empty Windows account on Kam's PC for one test"; "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam.
