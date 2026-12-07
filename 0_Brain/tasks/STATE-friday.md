---
type: seat-state
seat: friday
written: 2026-12-07 20:17:20 AEDT
block_bytes: 6922
block_sha256: 111c91ff4c8ea25a23f2eb4057d52c391a2ffdddd0e5cd0efab4901e773d50d9
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-friday-archive.md. Never hand-edit, never append.
---
Written by the Friday seat that booted Mon 2026-12-07 at 19:03, at its ROTATION (its statusline read ctx 100 percent at 20:17: it ran past the band unseen, because a permission dialog of an in-session agent hid the statusline for about 70 minutes). Tree /Volumes/Laptop-DEV/FRIDAY. Daily note 0_Brain/daily_friday/2026-12-07.md (this seat's entries start at "BOOT of the Friday seat after the rotation of the 18:37 seat"; the last is the rotation entry). B = /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts. Project repo '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; STATUS files in '…/coagent/5_Project_History/'. Verdicts: 0_Brain/reference/2026-11-16_claude-to-claude/m1_review/. METHOD NOTES at the foot of 0_Brain/tasks/NEXT-PICKUP-FRIDAY.md hold (read first). ADDED: an order's file name carries none of the tap gate's words (merge, push, start, deploy, continue, resume, archive, begin, proceed); wait_any.sh cannot fire when a seat's new last line equals its old one (loop on the head line instead); cockpit.sh is at fleet/cockpit/cockpit.sh; never list the project's 5_Project_History or the claim list whole; hooks refuse any `cd`; AN IN-SESSION AGENT'S PERMISSION DIALOG SITS IN FRIDAY'S OWN PANE AND HIDES THE STATUSLINE: capture the pane (tmux capture-pane -p -t %2) at every checkpoint, and tell every agent to keep search patterns out of shell text (patterns in a file, grep -f) and to use no removal-looking word in a command. Read ctx by: tmux capture-pane -p -t %2 -S -50 piped to grep -o 'ctx:[0-9]*%'. No background job or in-session agent survives a rotation.

## FLOOR
General/Claude to Claude (claimed, OPEN). MAIN IS fcfe303fbcd055cc61cbd1c64064beaeb5c362b3; read it again before every GO; land ONE lane at a time.
- SERVICES SIXTH CHECK IS RUNNING: pane %122 'General/CoAgent-QA-SERVICES-R6' (cockpit add output read: "added (%122)"; gauge 62 percent by the gate; its STATUS file existed at 20:16 by ls; a capture showed it working). Brief B/2026-12-07_coagent_QA-SERVICES-R6_check_brief.md (read whole by Friday before two rounds of reader updates; not re-read after them), AFTER-BLIND B/..._QA-SERVICES-R6_AFTER-BLIND.md (not read by Friday). Head 4251016467f0450fba3331be6d929be202536e69 = three commits on b7182a39 (ADDENDUM-13, 14, 15; the seat's three STATUS sections read whole by Friday). It ends `VERDICT WRITTEN: <GO|GO WITH NOTES|NO GO>` in STATUS_QA_SERVICES_R6.md; verdict m1_review/gate_SERVICES_R6_verdict.md. STATUS older than 20 minutes: capture the pane. At the verdict: read it whole; pane_close.sh %122 after pane_prompt_check; a NO GO goes to Kam as a card (the sixth); a GO needs the merge-main round for %36 (ADDENDUM-10's round, as the pair's RULED 4 says), second-read, then Friday's merge check and the landing.
- %36 SERVICES seat: at READY FOR QA SERVICES R6, waiting for that verdict.
- %107 PAIR-RESTART: AT `READY FOR LANDING CHECK PAIR-RESTART`, merged head d0da59aec5c374bf5ac842114ee28b52375f5e95 (its STATUS last two lines, read 20:16; its idle wake acked). Its "## ADDENDUM-4" STATUS section is NOT read by Friday yet. NEXT: read that section whole (its suite exits, the 7 and 5 path proofs, the scope check); ls-remote main and pair-restart; friday/coagent_merge_check.sh (read its header first) on d0da59ae; then a landing order modelled on B/2026-12-07_coagent_PC-UNINSTALL-GUARD_ADDENDUM-5_landing-c2f59eb.md (a drafter, a second reader; file name without gate words), pointer `Friday, under your brief 2026-12-07_coagent_PAIR-RESTART_brief_R2.md: read and apply briefs_drafts/<file>`; after main moves: the delivered mark for Kam's card restart-forgets-dead-code, pane_close %107, and main's new sha told to every waiting lane.
- %68 WIZARD part 2 and %39 LAUNCH (STOP Q6): both wait for SERVICES to land.
- UNINSTALL GUARD, NEXT ROUND (lane PC-UNINSTALL-GUARD-2): its drafter sat about 69 minutes on a permission dialog, was stopped and RESUMED by message at 20:16 with rules for its shell commands; it had written no file. Look for B/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_brief_DRAFT.md and ..._FOR-FRIDAY.md; absent (the agent does not survive this rotation): commission again from the nine-item list in the old pickup, line 19, with those shell rules in the commission.
WED: WED-179 (Kam's board messages wake no seat): kam_rulings_today.sh at every checkpoint. After a push in this tree: git fetch, then merge-base --is-ancestor.

## FIRST WORK
1. kam_rulings_today.sh, newmail.sh, the pane statusline; ls the files named above.
2. Arm wait_any on STATUS_QA_SERVICES_R6.md (7200 s).
3. PAIR-RESTART: the merge check and the landing, as on the floor.
4. The uninstall guard's next round.

## OWED
- To Kam with the services outcome, plain lines: (1) the README's "never sent anything" is untrue as written (every check sends one status request); (2) the app's own program that has stopped answering is left running by the app; (3) a program the app STARTED that hangs still shows as running (carried); (4) after a refused End, "does not answer" can stand after the program answers again, until the next action (Friday's own order); (5) two old start paths can still start a second program over a silent holder (now written in the code's doc and BACKLOG, not closed); (6) End's restart can start a program while an adoptable one answers (not recorded anywhere but here: a BACKLOG line next round).
- To Kam, one line once a drafter explains it: the uninstall message's first sentence is untrue when the link is ABOVE the data folder.
- Kam was last told the floor at about 19:33 (board). NOT yet told: the pairing-restart lane is at its landing check; ADDENDUM-15; the sixth check launched.
- Ledger (same family as the 19:33 row, raise its count by two): ADDENDUM-14's "governs every path"; ADDENDUM-15's first draft "without a fresh probe". And one NEW row: this seat reached ctx 100 percent unseen (statusline hidden by an agent's dialog; no capture of its own pane for an hour).
- Delivered marks open: the uninstall message; restart-forgets-dead-code (the PAIR-RESTART landing).
- Mechanism owed: a clock time without a source in chat_reply.sh and decision_queue.sh; state words in board lines; wait_any.sh for an unchanged last line; a wake when the coordinator's own pane shows a dialog.
- A stranded autostash from safe_push holds the usage feed alone; kept. WEEK-INSTRUCTION-FRIDAY.md lapsed 2026-09-26, not acted on, not carded.

## OPEN CARDS
None opened by this seat; none open by the previous blocks.

## GRANTS IN PLAY
Headings in 0_Brain/tasks/EXPIRING-GRANTS.md: "FRIDAY: continue building everything to get Claude to Claude (General) production ready"; "FRIDAY: work with the Windows PC to build CoAgent; install what it needs"; "a second, empty Windows account on Kam's PC for one test"; "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam.
