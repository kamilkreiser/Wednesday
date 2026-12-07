---
type: seat-state
seat: friday
written: 2026-12-07 20:24:29 AEDT
block_bytes: 7238
block_sha256: a57bf30226ada823cfb8c345387d3d476be275d20e76fdca40f6c81cc8d9aea3
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-friday-archive.md. Never hand-edit, never append.
---
Written by the Friday seat that booted Mon 2026-12-07 at 20:18 (wake pack), at its 53 percent checkpoint. Tree /Volumes/Laptop-DEV/FRIDAY. Daily note 0_Brain/daily_friday/2026-12-07.md (this seat's entries start at "BOOT of the Friday seat after the late rotation of the 19:03 seat"). B = /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts. Project repo '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; STATUS files in '…/coagent/5_Project_History/'. Verdicts: 0_Brain/reference/2026-11-16_claude-to-claude/m1_review/. METHOD NOTES at the foot of 0_Brain/tasks/NEXT-PICKUP-FRIDAY.md hold (read lines 10 to 28 first). ALSO: an order's file name carries none of the tap gate's words (merge, push, start, deploy, continue, resume, archive, begin, proceed); wait_any.sh cannot fire when a seat's new last line equals its old one; cockpit.sh is at fleet/cockpit/cockpit.sh; never list the project's 5_Project_History or the claim list whole; hooks refuse any `cd`; a zsh glob with no match aborts the whole command (ls the folder and filter with /usr/bin/grep -i); newmail.sh is never piped. AN IN-SESSION AGENT'S PERMISSION DIALOG SITS IN FRIDAY'S OWN PANE AND HIDES THE STATUSLINE: capture the pane (tmux capture-pane -p -t %2) at every checkpoint and after every commission; every commission carries the shell rules (no removal-looking word in a command, patterns in a file with grep -f, no folder change, no glob). No harness background job or in-session agent survives a rotation; a nohup job does.

## FLOOR
General/Claude to Claude (claimed, OPEN). MAIN IS fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 (ls-remote 20:19); read it again before every GO; land ONE lane at a time.
- SERVICES SIXTH CHECK RUNNING: pane %122 'General/CoAgent-QA-SERVICES-R6', head 4251016467f0450fba3331be6d929be202536e69. STATUS_QA_SERVICES_R6.md (started 20:16; facts section holds by its own lines). It ends `VERDICT WRITTEN: <GO|GO WITH NOTES|NO GO>`; verdict m1_review/gate_SERVICES_R6_verdict.md. STATUS older than 20 minutes: capture the pane. At the verdict: read it whole; pane_close.sh %122 after pane_prompt_check; a NO GO goes to Kam as a card (the sixth); a GO needs the merge-main round for %36 (ADDENDUM-10's round), second-read, then Friday's merge check and the landing. This seat's waiter on that file dies with the seat: arm wait_any.sh again (7200 s).
- %36 SERVICES seat: at READY FOR QA SERVICES R6, waiting for that verdict.
- %107 PAIR-RESTART: at `READY FOR LANDING CHECK PAIR-RESTART`, head d0da59aec5c374bf5ac842114ee28b52375f5e95 (one commit on merge commit 2afe7bc5, parents 981b3dd5 and main). Its "## ADDENDUM-4" STATUS section READ WHOLE by this seat. FRIDAY'S OWN MERGE CHECK IS RUNNING DETACHED (nohup, started 20:20; root check, about 90 minutes): folder /private/tmp/mc-pr4d0, output /private/tmp/mc-pr4d0.out; done when that file ends `MERGE CHECK OK pair-restart d0da59ae…` then `MERGE_CHECK_EXIT 0` (any other exit: read check.log in the folder). The app check is NOT run (its tool refuses a lane outside apps/desktop). LANDING ORDER: a drafter was commissioned for B/2026-12-07_coagent_PAIR-RESTART_ADDENDUM-5_landing-fcfe303_DRAFT.md and ..._ADDENDUM-5_FOR-FRIDAY.md (model: the uninstall guard's ADDENDUM-5 landing file; placeholders {{MC_OK_LINE}}, {{MC_EXIT_LINE}}, {{LSREMOTE_TIME}}; FOR-FRIDAY also answers whether an app test can be changed by this lane). If the files are absent, commission again. THEN: read both whole, rule its open choices, a second reader, fill the placeholders by program from the output file and a fresh ls-remote (main must still be fcfe303f), name_addendum.sh --check, pane_prompt_check %107, pointer `Friday, under your brief 2026-12-07_coagent_PAIR-RESTART_brief_R2.md: read and apply briefs_drafts/<file>`. After main moves: the delivered mark for Kam's card restart-forgets-dead-code, pane_close %107, main's new sha told to every waiting lane.
- %68 WIZARD part 2 and %39 LAUNCH (STOP Q6): both wait for SERVICES to land.
- UNINSTALL GUARD, NEXT ROUND (lane PC-UNINSTALL-GUARD-2): a drafter was commissioned at 20:22 for B/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_brief_DRAFT.md and ..._FOR-FRIDAY.md (base as {{BASE}}). Absent: commission again from the nine-item list in the old pickup, line 19. Present: read both whole, rule, second reader; no build seat while load1 is 7 or more.
WED: WED-179 (Kam's board messages wake no seat): kam_rulings_today.sh at every checkpoint. After a push in this tree: git fetch, then merge-base --is-ancestor.

## FIRST WORK
1. kam_rulings_today.sh, newmail.sh (unpiped), the pane statusline; ls the files named above.
2. Arm wait_any on STATUS_QA_SERVICES_R6.md and on /private/tmp/mc-pr4d0.out.
3. PAIR-RESTART: the landing order to its second reader; the landing when the merge check is OK.
4. The uninstall guard's next-round brief.

## OWED
- To Kam with the services outcome, plain lines: (1) the README's "never sent anything" is untrue as written (every check sends one status request); (2) the app's own program that has stopped answering is left running by the app; (3) a program the app STARTED that hangs still shows as running (carried); (4) after a refused End, "does not answer" can stand after the program answers again, until the next action (Friday's own order); (5) two old start paths can still start a second program over a silent holder (in the code's doc and BACKLOG, not closed); (6) End's restart can start a program while an adoptable one answers (recorded only here: a BACKLOG line next round).
- To Kam, one line once the drafter explains it: the uninstall message's first sentence is untrue when the link is ABOVE the data folder.
- Kam was told the floor at 20:22 (board, bf-9fc42fdb95e0e): pairing-restart in its landing check, the sixth services check at work, the uninstall round being drafted.
- Ledger: both rows the last block owed are WRITTEN (the every-path row at w 3, folded into the census lesson; the ctx 100 row). No lesson file was written or edited by this seat, so no digest or index step is owed by it.
- Delivered marks open: the uninstall message; restart-forgets-dead-code (the PAIR-RESTART landing).
- Mechanism owed: name_addendum.sh --check to print every sentence of an order holding every, all, never, only, nothing, none, without, always (ledger w 3); a clock time without a source in chat_reply.sh and decision_queue.sh; state words in board lines; wait_any.sh for an unchanged last line; a wake when the coordinator's own pane shows a dialog.
- A stranded autostash from safe_push holds the usage feed alone; kept. WEEK-INSTRUCTION-FRIDAY.md lapsed 2026-09-26, not acted on, not carded. Linear (28 active rows, one page): no lesson label; WED-147 and WED-48 past due since September.

## OPEN CARDS
None opened by this seat; none open by the previous blocks.

## GRANTS IN PLAY
Headings in 0_Brain/tasks/EXPIRING-GRANTS.md: "FRIDAY: continue building everything to get Claude to Claude (General) production ready"; "FRIDAY: work with the Windows PC to build CoAgent; install what it needs"; "a second, empty Windows account on Kam's PC for one test"; "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam.
