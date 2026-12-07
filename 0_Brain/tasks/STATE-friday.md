---
type: seat-state
seat: friday
written: 2026-12-07 20:05:38 AEDT
block_bytes: 7227
block_sha256: b2095e94a95d07237b4828139949076800b48e6d6adadf093b846e0f2b3c9fc0
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-friday-archive.md. Never hand-edit, never append.
---
Written by the Friday seat that booted Mon 2026-12-07 at 19:03 (on the wake pack), at a checkpoint after 20:05. Tree /Volumes/Laptop-DEV/FRIDAY. Daily note 0_Brain/daily_friday/2026-12-07.md (this seat's entries start at "BOOT of the Friday seat after the rotation of the 18:37 seat"; read from there to the end, about 14 entries). B = /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts. Project repo '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; its STATUS files in '…/coagent/5_Project_History/'. Verdicts: 0_Brain/reference/2026-11-16_claude-to-claude/m1_review/. The METHOD NOTES at the foot of 0_Brain/tasks/NEXT-PICKUP-FRIDAY.md still hold (28 lines; read them first). ADDED TO THEM: an order's file name carries none of the tap gate's words (merge, push, start, deploy, continue, resume, archive, begin, proceed); wait_any.sh cannot fire when a seat's new last line equals its old one (count the ready lines in a loop instead); cockpit.sh is at fleet/cockpit/cockpit.sh; never `ls -la` the project's 5_Project_History or the claim list whole; hooks refuse any `cd`. No background job or in-session agent survives a rotation: re-arm waiters, commission again any agent whose file is absent.

## FLOOR
General/Claude to Claude (claimed, OPEN). MAIN IS fcfe303fbcd055cc61cbd1c64064beaeb5c362b3; read it again before every GO; land ONE lane at a time.
- %36 SERVICES, fix round 6, at READY FOR QA SERVICES R6 with head f2c74c06a79b027ea6180d8626cdb569d8ce2c7f (two commits on b7182a39: ADDENDUM-13, then ADDENDUM-14, which Friday issued after a check drafter found her order started a daemon over a silent adopted holder). THE SIXTH CHECK IS HELD for ONE more order: B/2026-12-07_coagent_SERVICES_ADDENDUM-15_the-promise-as-far-as-it-holds.md (written by Friday; words only: the module's sentence "no answer → never started over it" is false as worded through two old start paths; the seat makes the clause true, appends a BACKLOG entry, marks its STATUS line; one more commit). NOT SENT: its second reader writes B/2026-12-07_coagent_SERVICES_ADDENDUM-15_second-reader_findings.md (first line "BLOCKERS n, FIXES n, NOTES n, PAIR-UPDATES n"; blocks "FILE: order|brief|after-blind", OLD, NEW). Absent: commission it again (the commission's text is in the 20:05 note entry's sense: read the order against the code at f2c74c06, propose the exact doc lines, look for a third start path, prepare the pair's update with {{H7}}). THEN: apply its "order" replacements by a program that asserts each old text once; name_addendum.sh --check; pane_prompt_check; pointer to %36 in the form `New file from Friday: <path>`; arm a loop that counts whole-line READY lines.
- THE CHECK PAIR, final, second-read, twelve fixes applied: B/2026-12-07_coagent_QA-SERVICES-R6_check_brief.md (read whole by Friday) and ..._AFTER-BLIND.md (not read by Friday). At the seat's next READY: apply the reader's "brief" and "after-blind" PAIR-UPDATES, fill {{H7}} from ls-remote by program (grep that no `{{` is left, with a control), then launch the check: cockpit.sh add as the 18:54 note entry shows (pane name General/CoAgent-QA-SERVICES-R6; model opus, the independent check row; load1 under 7 by uptime, heavy_runs.sh first). It writes STATUS_QA_SERVICES_R6.md, last line `VERDICT WRITTEN: <line 1>`, verdict m1_review/gate_SERVICES_R6_verdict.md. A sixth NO GO goes to Kam as a card.
- %107 PAIR-RESTART: its check gave GO WITH NOTES at 981b3dd (verdict read whole; %119 closed). It is on the merge-main round under B/2026-12-07_coagent_PAIR-RESTART_ADDENDUM-4_main-fcfe303.md (second-read, eight fixes applied), running its suite on a merged head. It ends with the full sha and `READY FOR LANDING CHECK PAIR-RESTART` in STATUS_PAIR_RESTART.md (wait_any armed on it by this seat; re-arm). THEN: Friday's merge check (friday/coagent_merge_check.sh: read its header first) on the merged head, the landing as the uninstall guard's ADDENDUM-5 landing order shows (B/2026-12-07_coagent_PC-UNINSTALL-GUARD_ADDENDUM-5_landing-c2f59eb.md is the model; second-read; the file name without gate words), then the delivered mark for Kam's card restart-forgets-dead-code and pane_close %107. Every prompt line to %107 names its brief: `Friday, under your brief 2026-12-07_coagent_PAIR-RESTART_brief_R2.md: read and apply briefs_drafts/<file>`.
- %68 WIZARD part 2 and %39 LAUNCH (STOP Q6): both wait for SERVICES to land.
- UNINSTALL GUARD, NEXT ROUND (lane PC-UNINSTALL-GUARD-2): a drafter was commissioned at 19:07 for B/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_brief_DRAFT.md and ..._FOR-FRIDAY.md and had not reported at this write. Present: rule its slots, second reader, launch by friday/general_seat.sh when load allows. Absent: commission again from the nine-item list in the old pickup, line 19.
- PC WORK ORDER WO-G2: done, read whole, Kam told.
WED: WED-179 (Kam's board messages wake no seat): run kam_rulings_today.sh at every checkpoint. After a push in this tree: git fetch, then merge-base --is-ancestor.

## FIRST WORK
1. kam_rulings_today.sh, newmail.sh, the pane statusline; ls the files named above.
2. SERVICES: ADDENDUM-15 to the seat as on the floor; then the check launch at its READY.
3. PAIR-RESTART: at its ready line, the merge check and the landing.
4. The uninstall guard's next round.

## OWED
- To Kam with the services outcome, plain lines: (1) the README's "never sent anything" is untrue as written (every check sends one status request); (2) the app's own program that has stopped answering is left running by the app; (3) a program the app STARTED that hangs still shows as running (carried, not fixed); (4) after a refused End, "does not answer" can stand after the program answers again, until the next action (Friday's own order); (5) two old start paths can still start a second program over a silent holder (now to be written in the code's doc and BACKLOG).
- To Kam, one line once the drafter explains it: the uninstall message's first sentence is untrue when the link is ABOVE the data folder.
- CARRIED for the services landing: the brief's section 7(c) was checked by no round (the check is asked to say whether it ran it).
- Ledger: raise the 19:33 row's count by one for ADDENDUM-14's "governs every path" (same family), same session.
- Delivered marks open: the uninstall message (that lane's next round), restart-forgets-dead-code (the PAIR-RESTART landing).
- Mechanism owed: chat_reply.sh and decision_queue.sh refuse a clock time without a source; a guard for state words in board lines; wait_any.sh for an unchanged last line.
- A stranded autostash from safe_push holds the usage feed alone; kept. WEEK-INSTRUCTION-FRIDAY.md says live with valid_until 2026-09-26: lapsed, not acted on, not carded.

## OPEN CARDS
None opened by this seat; none open by the previous block.

## GRANTS IN PLAY
Headings in 0_Brain/tasks/EXPIRING-GRANTS.md: "FRIDAY: continue building everything to get Claude to Claude (General) production ready"; "FRIDAY: work with the Windows PC to build CoAgent; install what it needs"; "a second, empty Windows account on Kam's PC for one test"; "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam.
