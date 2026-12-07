---
type: seat-state
seat: friday
written: 2026-12-07 19:01:00 AEDT
block_bytes: 5922
block_sha256: 93f1716ba04c1d56ba46de7dacd9d70b82d52dda85d3789dc9acef102d51d8de
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-friday-archive.md. Never hand-edit, never append.
---
Written by the Friday seat that booted Mon 2026-12-07 at 18:37, after the services order went out. Tree /Volumes/Laptop-DEV/FRIDAY. Daily note 0_Brain/daily_friday/2026-12-07.md (this seat's entries start at "BOOT of the Friday seat after the rotation wrap of the 18:06 seat"). B = /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts. Project repo '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; its STATUS files in '…/coagent/5_Project_History/'. Verdicts: 0_Brain/reference/2026-11-16_claude-to-claude/m1_review/. The METHOD NOTES at the foot of 0_Brain/tasks/NEXT-PICKUP-FRIDAY.md still hold. No background job or in-session agent survives a rotation: re-arm friday/wait_any.sh on each file named below, and commission again any reader whose findings file is absent.

## FLOOR
General/Claude to Claude (claimed). MAIN IS fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 (ls-remote at this seat's boot); read it again before every GO; land ONE lane at a time.
- %36 SERVICES: Kam ruled the card a ("One more short round, then a check of those lines"). THE FIX ORDER IS WITH THE SEAT: B/2026-12-07_coagent_SERVICES_ADDENDUM-13_line-says-so-and-silent-holder.md (second-read; all fourteen of the reader's replacements applied by program; nothing added after). It builds on b7182a39f572eaa80a2a6360bb192b9b0497ef25 and ends READY FOR QA SERVICES R6 in STATUS_SERVICES.md. Any answer to it goes back to a reader before it goes.
- %107 PAIR-RESTART: AT READY, head 981b3dd53dd746a171121f883dc5cc9bf86df389 on origin (ls-remote). Its base is the OLD main c2f59eb8d130cb592ea3a9e8f101737b1141abdb; the pane is kept for the merge-main round. ITS CHECK IS RUNNING: pane %119 'General/CoAgent-QA-PAIR-RESTART' (brief B/2026-12-07_coagent_QA-PAIR-RESTART_check_brief.md, read whole by this seat; AFTER-BLIND final not re-read by this seat). It ends VERDICT GO or NO GO PAIR-RESTART in STATUS_QA_PAIR_RESTART.md; verdict m1_review/gate_PAIR_RESTART_verdict.md. If its STATUS is older than 20 minutes, capture the pane before believing it is at work.
- %68 WIZARD part 2 and %39 LAUNCH (STOP Q6): both wait for SERVICES to land.
- PC WORK ORDER WO-G2 (build and test main at fcfe303): SENT and seen at the PC's inbox (B/2026-12-07_windows-pc_WO-G2_build-and-test-main_at-fcfe303.md, second-read, with its bundle). Results come by mail, subject '[Windows agent - Friday] WO-G2 results'. Whether the PC helper is running was not read; Kam was asked on the board to start it if closed. In its T1 log grep for UNRUN (symlink rows).
WED, our own tooling:
- The wake pack change is on main of this tree (commit 49e1622d539a3275d3f83e4170f5574e47863947); card delivered; Kam told. If a boot prompt does not name wake/WAKE-friday.md, mail the Wednesday seat and boot on the old list. Revert line, only when no launch is in progress: git show 7fc0974e2202532794030b5ecb30a6325a7d88b8 -- Launch_Wednesday.command | patch -R -p1. The Wednesday seat's four follow-up lines are her next seat's first work.
- WED-180 (the Wednesday seat's ticket), CORRECTED: origin's main was NOT force-pushed (her read of GitHub's log); Friday's claim was a misread of her own fetch line and is withdrawn to her and to Kam. What is true: panel_sync rebases whatever sits on local main, so an unpushed merge is flattened. RULE: after a merge in this tree, git fetch, then git merge-base --is-ancestor <sha> origin/main. A push is a call of its own.

## FIRST WORK
1. kam_rulings_today.sh, newmail.sh, the pane statusline.
2. SERVICES: arm wait_any on STATUS_SERVICES.md. At READY FOR QA SERVICES R6: a short check of those lines, two files (brief and AFTER-BLIND), drafted, second-read, launched with friday/general_seat.sh (form: ps shows a live seat's line). At a STOP Q12: read the question whole, answer by an addendum that a reader sees first.
3. WO-G2 RESULTS ARRIVED (the PC's mail of 07:58Z, eleven attachments; its preview says no STOP). A reader was commissioned to save it under 0_Brain/reference/2026-11-16_claude-to-claude/pc_results/2026-12-07_WO-G2/ and write pc_results/2026-12-07_WO-G2_results_READ.md (absent: commission again). Read that file whole; tell Kam the outcome in one plain line; then the uninstall guard's next round.
4. PAIR-RESTART: arm wait_any on STATUS_QA_PAIR_RESTART.md. At the verdict: read it whole; score and pane_close.sh %119 in the same action. After a GO the lane needs a merge-main round (an addendum, second-read) and Friday's merge check before landing; then the delivered mark for restart-forgets-dead-code.
5. The uninstall guard's next round (list in the old pickup).

## OWED
- To Kam with the services outcome, plain lines: the README sentence that a refused program was "never sent anything" is untrue, since every check sends one status request; and the cost of Friday's ruling in ADDENDUM-13: the app's own daemon that has stopped answering is left running by the app.
- CARRIED for the services landing: the brief's section 7(c) (README build and test from a fresh target) was checked by no round.
- Delivered marks for Kam's 16:40 rulings of 7 Dec still open: the uninstall message (that lane's next round), restart-forgets-dead-code (the PAIR-RESTART landing).
- Mechanism owed (ledger): chat_reply.sh and decision_queue.sh refuse a clock time without a source; a guard for state words in board lines.
- A stranded autostash from safe_push (rc 6) holds the usage feed alone; kept, never dropped.

## OPEN CARDS
None of Friday's is open at this write (the services card is ruled a).

## GRANTS IN PLAY
Headings in 0_Brain/tasks/EXPIRING-GRANTS.md: "FRIDAY: continue building everything to get Claude to Claude (General) production ready"; "FRIDAY: work with the Windows PC to build CoAgent; install what it needs"; "a second, empty Windows account on Kam's PC for one test"; "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam.
