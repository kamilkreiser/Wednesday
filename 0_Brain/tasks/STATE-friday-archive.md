---
type: seat-state-archive
seat: friday
source: entries are added ONLY by 2_Project_Files/wake/handover.sh, newest first, each the previous block verbatim. Nothing here is edited or deleted.
---

# ARCHIVED 2026-12-07 20:40:19 AEDT | block written 2026-12-07 20:38:41 AEDT | 8346 bytes | sha256 1be17dc169700165

Written by the Friday seat that booted Mon 2026-12-07 at 20:18 (wake pack), at ctx 77 percent, before its rotation. Tree /Volumes/Laptop-DEV/FRIDAY. Daily note 0_Brain/daily_friday/2026-12-07.md (this seat's entries start at "BOOT of the Friday seat after the late rotation of the 19:03 seat"). B = /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts. Project repo '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; STATUS files in '…/coagent/5_Project_History/'. Verdicts: 0_Brain/reference/2026-11-16_claude-to-claude/m1_review/. METHOD NOTES at the foot of 0_Brain/tasks/NEXT-PICKUP-FRIDAY.md hold (read lines 10 to 28 first). ALSO: an order's file name carries none of the tap gate's words (merge, push, start, deploy, continue, resume, archive, begin, proceed); wait_any.sh cannot fire when a seat's new last line equals its old one; cockpit.sh is at fleet/cockpit/cockpit.sh; never list the project's 5_Project_History or the claim list whole; hooks refuse any `cd`; a zsh glob with no match aborts the whole command; newmail.sh is never piped; safe_push.sh stages the ledger, the STATE files and NEW files only when they are named as extra arguments; note_entry.sh refuses receipt words (answered, closed %N, told) without a fresh receipt file; chat_reply.sh refuses a number word without COUNT_SOURCE. AN IN-SESSION AGENT'S PERMISSION DIALOG SITS IN FRIDAY'S OWN PANE AND HIDES THE STATUSLINE: capture the pane (tmux capture-pane -p -t %2) at every checkpoint and after every commission; every commission carries the shell rules (no removal-looking word in a command, patterns in a file with grep -f, no folder change, no glob, no $VAR:path). REPLACEMENTS: readers give `### REPLACE n` blocks (<<<OLD … OLD>>> <<<NEW … NEW>>>); apply with `python3 2_Project_Files/friday/apply_replace_blocks.py <findings> <target>` (asserts each old text once). No harness background job or in-session agent survives a rotation; a nohup job does. THIS FLOOR EATS THE WINDOW: boot 34 percent, then 43 more in twenty minutes. Delegate every read over 10 KB to a reader that writes one short file.

## FLOOR
General/Claude to Claude (claimed, OPEN). MAIN IS fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 (ls-remote 20:19); read it again before every GO; land ONE lane at a time. Order: PAIR-RESTART lands first, then SERVICES takes main in.
- %107 PAIR-RESTART: at `READY FOR LANDING CHECK PAIR-RESTART`, head d0da59aec5c374bf5ac842114ee28b52375f5e95. FRIDAY'S MERGE CHECK RUNS DETACHED (nohup, started 20:20, about 90 minutes under load): folder /private/tmp/mc-pr4d0, output /private/tmp/mc-pr4d0.out, done when it ends `MERGE CHECK OK pair-restart d0da59ae…` then `MERGE_CHECK_EXIT 0` (another exit: read check.log there at source first). THE LANDING ORDER IS FINAL BUT FOR THREE PLACEHOLDERS: B/2026-12-07_coagent_PAIR-RESTART_ADDENDUM-5_landing-fcfe303.md (read whole by Friday, second-read, ten blocks applied, name check OK). TO LAND: (1) the output file ends OK; (2) `git -C <repo> ls-remote origin main pair-restart` shows fcfe303f and d0da59ae (main moved: a merge-in order instead); (3) `python3 2_Project_Files/friday/pr5_fill.py HH:MM` with that read's time; (4) pane_prompt_check %107, then cockpit.sh say with `Friday, under your brief 2026-12-07_coagent_PAIR-RESTART_brief_R2.md: read and apply briefs_drafts/2026-12-07_coagent_PAIR-RESTART_ADDENDUM-5_landing-fcfe303.md`; (5) wait_any on STATUS_PAIR_RESTART.md for `MERGED PAIR-RESTART` or a STOP; (6) ls-remote: main d0da59ae; then `decision_queue.sh --delivered general-c2c-pair-code-restart-forgets-dead-code-1207 <the order's path>`, pane_close %107, a board line to Kam, main's new sha to the waiting lanes. Limits for Kam's line: nobody built the app or ran its tests on the merged head (the app builds the daemon crate; by two reads no app test can change); the check's blind part took 4 minutes; Minor test gaps M-1 and M-2 are on BACKLOG line 2138.
- SERVICES: THE SIXTH CHECK'S VERDICT IS GO WITH NOTES at head 4251016467f0450fba3331be6d929be202536e69 (m1_review/gate_SERVICES_R6_verdict.md, 381 lines; Friday read its lines 1 and 2 alone; pane %122 closed). Kam has the verdict line (board, 20:37), NOT the body. Two agents were commissioned at 20:36 and die with this seat; their files stay if written: (a) m1_review/gate_SERVICES_R6_verdict_READ.md (at most 110 lines, 8 sections: read it WHOLE; absent: commission a reader again, sections = verdict, NO GO criteria, findings by grade for lane and coordinator, the owner part verbatim, what ran and what did not, the six points below, before landing, mismatches); (b) B/2026-12-07_coagent_SERVICES_ADDENDUM-16_main-in_DRAFT.md and ..._ADDENDUM-16_FOR-FRIDAY.md (placeholders {{M}}, {{M_SHORT}}, {{PATHS_MAIN}}, {{PATHS_LANE}}; reads against both candidate mains; ready line `READY FOR LANDING CHECK SERVICES`; absent: commission again, models PAIR-RESTART ADDENDUM-4 and PC-UNINSTALL-GUARD ADDENDUM-4). THEN: Kam's board message with the owner part and the six points as the READ file corrects them; rule the order's open choices; a second reader; fill; pointer to %36 in the form `New file from Friday: <path>`; at its ready line Friday's merge check (root) AND coagent_app_check.sh (this lane is in the app), then a landing order.
- %68 WIZARD part 2 and %39 LAUNCH (STOP Q6): both wait for SERVICES to land.
- UNINSTALL GUARD, NEXT ROUND (PC-UNINSTALL-GUARD-2): FINAL BRIEF B/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_brief.md (101 lines, second-read, 11 blocks applied, {{BASE}} left; NOT read whole by Friday: read it whole first). Launch by friday/general_seat.sh on opus (read its header) with {{BASE}} filled from main at that moment, only when load1 is under 7 and no merge check runs. Timeout and Disconnected tests are carried to a later round with a PC order.
WED: WED-179 (Kam's board messages wake no seat): kam_rulings_today.sh at every checkpoint. After a push in this tree: git fetch, then merge-base --is-ancestor.

## FIRST WORK
1. kam_rulings_today.sh, newmail.sh (unpiped), the pane statusline; ls /private/tmp/mc-pr4d0.out and the files named above.
2. Arm wait_any on /private/tmp/mc-pr4d0.out.
3. SERVICES: the READ file, then Kam's message, then the main-in order to its second reader.
4. PAIR-RESTART: the landing, steps (1) to (6), when the check ends.

## OWED
- To Kam with the services outcome (check each against the READ file first): (1) the README's "never sent anything" is untrue as written; (2) the app's own program that has stopped answering is left running by the app; (3) a program the app STARTED that hangs still shows as running; (4) after a refused End, "does not answer" can stand after the program answers again, until the next action (Friday's own order); (5) two old start paths can still start a second program over a silent holder (in the code's doc and BACKLOG); (6) End's restart can start a program while an adoptable one answers (recorded only here: a BACKLOG line next round).
- Delivered marks open: the uninstall message (the marks come off in GUARD-2); restart-forgets-dead-code (the landing).
- Mechanism owed: name_addendum.sh --check to print every sentence of an order holding every, all, never, only, nothing, none, without, always (ledger w 3); a clock time without a source in chat_reply.sh and decision_queue.sh; state words in board lines; wait_any.sh for an unchanged last line; a wake when the coordinator's own pane shows a dialog.
- A stranded autostash from safe_push holds the usage feed alone; kept. WEEK-INSTRUCTION-FRIDAY.md lapsed 2026-09-26, not acted on, not carded.

## OPEN CARDS
general-c2c-uninstall-link-above-folder-words-1207 (opened 20:29, recommended a): the link box's second sentence is inexact when a folder ABOVE the data folder is the link. On his tap: `decision_queue.sh rule <id> <key>`; a or c = a two-line change (hooks.nsh 168, pk_nsis_hooks.rs 60) in a later round; b or no answer = one BACKLOG line.

## GRANTS IN PLAY
Headings in 0_Brain/tasks/EXPIRING-GRANTS.md: "FRIDAY: continue building everything to get Claude to Claude (General) production ready"; "FRIDAY: work with the Windows PC to build CoAgent; install what it needs"; "a second, empty Windows account on Kam's PC for one test"; "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam.

# ARCHIVED 2026-12-07 20:38:41 AEDT | block written 2026-12-07 20:32:58 AEDT | 8438 bytes | sha256 99da9482f77a0361

Written by the Friday seat that booted Mon 2026-12-07 at 20:18 (wake pack), at its 69 percent checkpoint. Tree /Volumes/Laptop-DEV/FRIDAY. Daily note 0_Brain/daily_friday/2026-12-07.md (this seat's entries start at "BOOT of the Friday seat after the late rotation of the 19:03 seat"). B = /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts. Project repo '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; STATUS files in '…/coagent/5_Project_History/'. Verdicts: 0_Brain/reference/2026-11-16_claude-to-claude/m1_review/. METHOD NOTES at the foot of 0_Brain/tasks/NEXT-PICKUP-FRIDAY.md hold (read lines 10 to 28 first). ALSO: an order's file name carries none of the tap gate's words (merge, push, start, deploy, continue, resume, archive, begin, proceed); wait_any.sh cannot fire when a seat's new last line equals its old one; cockpit.sh is at fleet/cockpit/cockpit.sh; never list the project's 5_Project_History or the claim list whole; hooks refuse any `cd`; a zsh glob with no match aborts the whole command; newmail.sh is never piped; safe_push.sh stages the ledger and the two STATE files only when they are named as extra arguments; note_entry.sh refuses the word "answered" without a receipt file. AN IN-SESSION AGENT'S PERMISSION DIALOG SITS IN FRIDAY'S OWN PANE AND HIDES THE STATUSLINE: capture the pane (tmux capture-pane -p -t %2) at every checkpoint and after every commission; every commission carries the shell rules (no removal-looking word in a command, patterns in a file with grep -f, no folder change, no glob). REPLACEMENTS: readers give `### REPLACE n` blocks (<<<OLD … OLD>>> <<<NEW … NEW>>>); a parser that asserts each old text once is in the note's method (rewrite it in scratch: it is ten lines). No harness background job or in-session agent survives a rotation; a nohup job does. A boot costs about 34 percent of the window and this floor about 35 more in fifteen minutes: delegate every read over 10 KB.

## FLOOR
General/Claude to Claude (claimed, OPEN). MAIN IS fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 (ls-remote 20:19); read it again before every GO; land ONE lane at a time.
- %107 PAIR-RESTART: at `READY FOR LANDING CHECK PAIR-RESTART`, head d0da59aec5c374bf5ac842114ee28b52375f5e95. FRIDAY'S MERGE CHECK RUNS DETACHED (nohup, started 20:20, about 90 minutes; load 9.7 at 20:31): folder /private/tmp/mc-pr4d0, output /private/tmp/mc-pr4d0.out, done when it ends `MERGE CHECK OK pair-restart d0da59ae…` then `MERGE_CHECK_EXIT 0` (another exit: read check.log there; a failure is read at source before anything else). THE LANDING ORDER IS FINAL BUT FOR THREE PLACEHOLDERS: B/2026-12-07_coagent_PAIR-RESTART_ADDENDUM-5_landing-fcfe303.md (drafted, read whole by Friday, second-read, ten replacements applied by program, name check OK). TO LAND: (1) the output file ends OK; (2) `git -C <repo> ls-remote origin main pair-restart` shows fcfe303f and d0da59ae (main moved: a merge-in order instead, no landing); (3) `python3 2_Project_Files/friday/pr5_fill.py HH:MM` with that read's time (it refuses unless the check ended OK); (4) pane_prompt_check %107, then cockpit.sh say with the pointer `Friday, under your brief 2026-12-07_coagent_PAIR-RESTART_brief_R2.md: read and apply briefs_drafts/2026-12-07_coagent_PAIR-RESTART_ADDENDUM-5_landing-fcfe303.md`; (5) wait_any on STATUS_PAIR_RESTART.md for `MERGED PAIR-RESTART` or a STOP; (6) ls-remote: main d0da59ae; then `decision_queue.sh --delivered general-c2c-pair-code-restart-forgets-dead-code-1207 <the order's path>`, pane_close %107, a board line to Kam, and main's new sha to the waiting lanes. Stated limits for Kam's line: nobody built the app or ran its tests on the merged head (the app builds the daemon crate; by two reads no app test can change, the lane adds pub items only); the check's blind part took 4 minutes; two Minor test gaps M-1 and M-2 are on BACKLOG line 2138.
- SERVICES SIXTH CHECK RUNNING: pane %122 'General/CoAgent-QA-SERVICES-R6', head 4251016467f0450fba3331be6d929be202536e69; STATUS_QA_SERVICES_R6.md (started 20:16, in its mutants at 20:27). It ends `VERDICT WRITTEN: <GO|GO WITH NOTES|NO GO>`; verdict m1_review/gate_SERVICES_R6_verdict.md. STATUS older than 20 minutes: capture the pane. At the verdict: read it whole (delegate if over 10 KB); pane_close.sh %122 after pane_prompt_check; a NO GO goes to Kam as a card (the sixth); a GO needs the merge-main round for %36 (ADDENDUM-10's round; main will be d0da59ae if PAIR-RESTART landed first), second-read, then Friday's merge check and the landing. Arm wait_any.sh on that file again (7200 s).
- %36 SERVICES seat: at READY FOR QA SERVICES R6. %68 WIZARD part 2 and %39 LAUNCH (STOP Q6): both wait for SERVICES to land.
- UNINSTALL GUARD, NEXT ROUND (lane PC-UNINSTALL-GUARD-2): B/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_brief_DRAFT.md (102 lines, NOT read by Friday) and ..._FOR-FRIDAY.md (read whole). RULED: C1 a (short round; Timeout and Disconnected tests carried with a PC order), C3 a, C4 a, C5 a. A second reader was commissioned at 20:30 for ..._PC-UNINSTALL-GUARD-2_second-reader_findings.md with REPLACE blocks; absent: commission again (the commission is in this seat's transcript only: checks A to F = buildable to the letter, red first, scope and the 204 lines of hooks.nsh, truth of each sentence, the nine items, two-way readings; also whether /private/tmp/mc-ug1/check.log ran learn_pin). THEN: read the brief whole, apply the blocks, fill {{BASE}} with main at launch, launch by general_seat.sh on opus only when load1 is under 7 and the merge check is done.
WED: WED-179 (Kam's board messages wake no seat): kam_rulings_today.sh at every checkpoint. After a push in this tree: git fetch, then merge-base --is-ancestor.

## FIRST WORK
1. kam_rulings_today.sh, newmail.sh (unpiped), the pane statusline; ls /private/tmp/mc-pr4d0.out and the files named above.
2. Arm wait_any on STATUS_QA_SERVICES_R6.md and on /private/tmp/mc-pr4d0.out.
3. PAIR-RESTART: the landing, steps (1) to (6).
4. The uninstall guard's brief: the reader's findings, then the launch.

## OWED
- To Kam with the services outcome, plain lines: (1) the README's "never sent anything" is untrue as written (every check sends one status request); (2) the app's own program that has stopped answering is left running by the app; (3) a program the app STARTED that hangs still shows as running (carried); (4) after a refused End, "does not answer" can stand after the program answers again, until the next action (Friday's own order); (5) two old start paths can still start a second program over a silent holder (in the code's doc and BACKLOG, not closed); (6) End's restart can start a program while an adoptable one answers (recorded only here: a BACKLOG line next round).
- Kam was told the floor at 20:22 (board). NOT yet told: the card below exists (it is on his tab); the landing order is ready.
- Delivered marks open: the uninstall message (card uninstall-folder-left-message-1207: the marks come off in GUARD-2); restart-forgets-dead-code (the landing).
- Mechanism owed: name_addendum.sh --check to print every sentence of an order holding every, all, never, only, nothing, none, without, always (ledger w 3); a clock time without a source in chat_reply.sh and decision_queue.sh; state words in board lines; wait_any.sh for an unchanged last line; a wake when the coordinator's own pane shows a dialog.
- A stranded autostash from safe_push holds the usage feed alone; kept. WEEK-INSTRUCTION-FRIDAY.md lapsed 2026-09-26, not acted on, not carded. Linear (28 active rows): no lesson label; WED-147 and WED-48 past due since September.

## OPEN CARDS
general-c2c-uninstall-link-above-folder-words-1207 (opened 20:29, recommended a): the link box's second sentence is inexact when a folder ABOVE the data folder is the link. On his tap: `decision_queue.sh rule <id> <key>`; a or c = a two-line change (hooks.nsh 168 and pk_nsis_hooks.rs 60) in a later round, and the PC stand-in's positions must hold; b or no answer = one BACKLOG line.

## GRANTS IN PLAY
Headings in 0_Brain/tasks/EXPIRING-GRANTS.md: "FRIDAY: continue building everything to get Claude to Claude (General) production ready"; "FRIDAY: work with the Windows PC to build CoAgent; install what it needs"; "a second, empty Windows account on Kam's PC for one test"; "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam.

# ARCHIVED 2026-12-07 20:32:58 AEDT | block written 2026-12-07 20:24:29 AEDT | 7238 bytes | sha256 a57bf30226ada823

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

# ARCHIVED 2026-12-07 20:24:29 AEDT | block written 2026-12-07 20:17:20 AEDT | 6922 bytes | sha256 111c91ff4c8ea25a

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

# ARCHIVED 2026-12-07 20:17:20 AEDT | block written 2026-12-07 20:05:38 AEDT | 7227 bytes | sha256 b2095e94a95d0723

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

# ARCHIVED 2026-12-07 20:05:38 AEDT | block written 2026-12-07 19:08:37 AEDT | 6735 bytes | sha256 499f453514123363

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

# ARCHIVED 2026-12-07 19:08:37 AEDT | block written 2026-12-07 19:01:00 AEDT | 5922 bytes | sha256 93f1716ba04c1d56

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

# ARCHIVED 2026-12-07 19:01:00 AEDT | block written 2026-12-07 18:55:11 AEDT | 5774 bytes | sha256 cb6b2432cb5e14b4

Written by the Friday seat that booted Mon 2026-12-07 at 18:37, at its 70 percent checkpoint. Tree /Volumes/Laptop-DEV/FRIDAY. Daily note 0_Brain/daily_friday/2026-12-07.md (this seat's entries start at "BOOT of the Friday seat after the rotation wrap of the 18:06 seat"). B = /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts. Project repo '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; its STATUS files in '…/coagent/5_Project_History/'. Verdicts: 0_Brain/reference/2026-11-16_claude-to-claude/m1_review/. The METHOD NOTES at the foot of 0_Brain/tasks/NEXT-PICKUP-FRIDAY.md still hold. No background job or in-session agent survives a rotation: re-arm friday/wait_any.sh on each file named below, and commission again any reader whose findings file is absent.

## FLOOR
General/Claude to Claude (claimed). MAIN IS fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 (ls-remote at this seat's boot); read it again before every GO; land ONE lane at a time.
- %36 SERVICES: head b7182a39f572eaa80a2a6360bb192b9b0497ef25. Kam ruled the card a at 18:48:37 on the live board ("One more short round, then a check of those lines"); ruled in the store. THE FIX ORDER IS WRITTEN AND RULED BUT NOT SENT: B/2026-12-07_coagent_SERVICES_ADDENDUM-13_line-says-so-and-silent-holder.md (Friday's five rulings are in this seat's 18:50 note entry). A second reader was commissioned for B/2026-12-07_coagent_SERVICES_ADDENDUM-13_second-reader_findings.md.
- %107 PAIR-RESTART: AT READY, head 981b3dd53dd746a171121f883dc5cc9bf86df389 on origin (ls-remote). Its base is the OLD main c2f59eb8d130cb592ea3a9e8f101737b1141abdb; the pane is kept for the merge-main round. ITS CHECK IS RUNNING: pane %119 'General/CoAgent-QA-PAIR-RESTART' (brief B/2026-12-07_coagent_QA-PAIR-RESTART_check_brief.md, read whole by this seat; AFTER-BLIND final not re-read by this seat). It ends VERDICT GO or NO GO PAIR-RESTART in STATUS_QA_PAIR_RESTART.md; verdict m1_review/gate_PAIR_RESTART_verdict.md. If its STATUS is older than 20 minutes, capture the pane before believing it is at work.
- %68 WIZARD part 2 and %39 LAUNCH (STOP Q6): both wait for SERVICES to land.
- PC WORK ORDER WO-G2 (build and test main at fcfe303): SENT and seen at the PC's inbox (B/2026-12-07_windows-pc_WO-G2_build-and-test-main_at-fcfe303.md, second-read, with its bundle). Results come by mail, subject '[Windows agent - Friday] WO-G2 results'. Whether the PC helper is running was not read; Kam was asked on the board to start it if closed. In its T1 log grep for UNRUN (symlink rows).
WED, our own tooling:
- The wake pack change is on main of this tree (commit 49e1622d539a3275d3f83e4170f5574e47863947); card delivered; Kam told. If a boot prompt does not name wake/WAKE-friday.md, mail the Wednesday seat and boot on the old list. Revert line, only when no launch is in progress: git show 7fc0974e2202532794030b5ecb30a6325a7d88b8 -- Launch_Wednesday.command | patch -R -p1. The Wednesday seat's four follow-up lines are her next seat's first work.
- WED-180 (the Wednesday seat's ticket): a background job force-pushed origin's main over a push of Friday's. WORKING RULE until it closes: after any push that matters, git fetch, then git merge-base --is-ancestor <sha> origin/main, at once and a minute later. A push is a call of its own.

## FIRST WORK
1. kam_rulings_today.sh, newmail.sh, the pane statusline.
2. SERVICES: read the second reader's findings WHOLE; apply each accepted replacement to the final order by a program that asserts each old text matches once; add NOTHING else after that read (a new sentence goes back to a reader). name_addendum --check as the 18:06 seat's landing entry shows; pane_prompt_check %36; then the pointer: New file from Friday: <the final order's full path>. Arm wait_any on STATUS_SERVICES.md. At READY FOR QA SERVICES R6: a short check of those lines (two files: brief and AFTER-BLIND, drafted then second-read).
3. WO-G2 results when they come: read WHOLE (delegate to a reader that writes one READ file, as B's pc_results show), then the uninstall guard's next round.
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

# ARCHIVED 2026-12-07 18:55:11 AEDT | block written 2026-12-07 18:51:28 AEDT | 5775 bytes | sha256 bba6dca5a36f79be

Written by the Friday seat that booted Mon 2026-12-07 at 18:37, at its 68 percent checkpoint. Tree /Volumes/Laptop-DEV/FRIDAY. Daily note 0_Brain/daily_friday/2026-12-07.md (this seat's entries start at "BOOT of the Friday seat after the rotation wrap of the 18:06 seat"). B = /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts. Project repo '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; its STATUS files in '…/coagent/5_Project_History/'. Verdicts: 0_Brain/reference/2026-11-16_claude-to-claude/m1_review/. The METHOD NOTES at the foot of 0_Brain/tasks/NEXT-PICKUP-FRIDAY.md still hold. No background job or in-session agent survives a rotation: re-arm friday/wait_any.sh on each file named below, and commission again any reader whose findings file is absent.

## FLOOR
General/Claude to Claude (claimed). MAIN IS fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 (ls-remote at this seat's boot); read it again before every GO; land ONE lane at a time.
- %36 SERVICES: head b7182a39f572eaa80a2a6360bb192b9b0497ef25. Kam ruled the card a at 18:48:37 on the live board ("One more short round, then a check of those lines"); ruled in the store. THE FIX ORDER IS WRITTEN AND RULED BUT NOT SENT: B/2026-12-07_coagent_SERVICES_ADDENDUM-13_line-says-so-and-silent-holder.md (Friday's five rulings are in this seat's 18:50 note entry). A second reader was commissioned for B/2026-12-07_coagent_SERVICES_ADDENDUM-13_second-reader_findings.md.
- %107 PAIR-RESTART: on its SECOND full run (/private/tmp/prr-4e0f6b). It ends READY FOR QA PAIR-RESTART in STATUS_PAIR_RESTART.md. If that STATUS is older than 20 minutes: pgrep -fl prr-4e0f6b UNPIPED and ls -l its full.log before believing it is at work; a wake ack is a call of its own. Its branch was not on origin at this seat's boot. Its base is the OLD main c2f59eb8d130cb592ea3a9e8f101737b1141abdb.
- %68 WIZARD part 2 and %39 LAUNCH (STOP Q6): both wait for SERVICES to land.
- PC WORK ORDER WO-G2 (build and test main at fcfe303): WRITTEN AND RULED, NOT SENT: B/2026-12-07_windows-pc_WO-G2_build-and-test-main_at-fcfe303.md. Its bundle was made in the old seat's scratchpad and does NOT survive: make it again (the commands are in B/2026-12-07_windows-pc_WO-G2_FOR-FRIDAY.md, FRIDAY MUST DO 2) and it must be 4246862 bytes with sha256 starting 4b27c597, or the order's line 19 is refilled by program. A second reader was commissioned for B/2026-12-07_windows-pc_WO-G2_second-reader_findings.md.
WED, our own tooling:
- The wake pack change is on main of this tree (commit 49e1622d539a3275d3f83e4170f5574e47863947); card delivered; Kam told. If a boot prompt does not name wake/WAKE-friday.md, mail the Wednesday seat and boot on the old list. Revert line, only when no launch is in progress: git show 7fc0974e2202532794030b5ecb30a6325a7d88b8 -- Launch_Wednesday.command | patch -R -p1. The Wednesday seat's four follow-up lines are her next seat's first work.
- WED-180 (the Wednesday seat's ticket): a background job force-pushed origin's main over a push of Friday's. WORKING RULE until it closes: after any push that matters, git fetch, then git merge-base --is-ancestor <sha> origin/main, at once and a minute later. A push is a call of its own.

## FIRST WORK
1. kam_rulings_today.sh, newmail.sh, the pane statusline.
2. SERVICES: read the second reader's findings WHOLE; apply each accepted replacement to the final order by a program that asserts each old text matches once; add NOTHING else after that read (a new sentence goes back to a reader). name_addendum --check as the 18:06 seat's landing entry shows; pane_prompt_check %36; then the pointer: New file from Friday: <the final order's full path>. Arm wait_any on STATUS_SERVICES.md. At READY FOR QA SERVICES R6: a short check of those lines (two files: brief and AFTER-BLIND, drafted then second-read).
3. WO-G2: read its second reader's findings whole, apply by program, bundle again, friday/windows_wo_send.sh with WO_DRY=1 first, then the send with the bundle as the one attachment; read back the attachments line. One plain line to Kam with the send: the helper must be running on the PC.
4. PAIR-RESTART at READY: python3 B/mk_qa_pair_restart.py <head from ls-remote>; read both finals whole once; launch the check with friday/general_seat.sh; arm wait_any on STATUS_QA_PAIR_RESTART.md. After its GO the lane needs a merge-main round before landing.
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

# ARCHIVED 2026-12-07 18:51:28 AEDT | block written 2026-12-07 18:42:33 AEDT | 6344 bytes | sha256 748b70e6cf2aaf49

Written by the Friday seat that booted Mon 2026-12-07 at 18:37, at its 55 percent checkpoint. Tree /Volumes/Laptop-DEV/FRIDAY. Daily note 0_Brain/daily_friday/2026-12-07.md (this seat's entries start at "BOOT of the Friday seat after the rotation wrap of the 18:06 seat"). B = /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts. Project repo '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; its STATUS files in '…/coagent/5_Project_History/'. Verdicts: 0_Brain/reference/2026-11-16_claude-to-claude/m1_review/. The METHOD NOTES at the foot of 0_Brain/tasks/NEXT-PICKUP-FRIDAY.md still hold (hooks, note and board tool forms, how each seat takes a prompt line). No background job or in-session agent survives a rotation: re-arm friday/wait_any.sh on each file named below, and expect to commission again any drafter whose files are absent.

## FLOOR
General/Claude to Claude (claimed). MAIN IS fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 (ls-remote at this seat's boot); read it again before every GO; land ONE lane at a time.
- PC-UNINSTALL-GUARD: LANDED. Never built or run on Windows at this commit.
- %36 SERVICES: head b7182a39f572eaa80a2a6360bb192b9b0497ef25, fifth check NO GO for one reason (m1_review/gate_SERVICES_R5_verdict.md; Friday read lines 7 to 20 and 268 to 312). Card to Kam open, default a (one more short round). The check pane is closed.
- %107 PAIR-RESTART: at work on its SECOND full run (its STATUS of 18:36 corrects ADDENDUM-3: its shell was one loop of two runs; run 2 in /private/tmp/prr-4e0f6b). It ends READY FOR QA PAIR-RESTART in STATUS_PAIR_RESTART.md. If that STATUS is older than 20 minutes: capture the pane, then pgrep -fl prr-4e0f6b UNPIPED and ls -l its full.log, before believing it is at work; a wake ack is a call of its own. Its branch was not on origin at this seat's boot. Its base is the OLD main c2f59eb8d130cb592ea3a9e8f101737b1141abdb.
- %68 WIZARD part 2 and %39 LAUNCH (STOP Q6): both wait for SERVICES to land.
WED, our own tooling:
- THE WAKE PACK CHANGE IS ON MAIN of this tree as commit 49e1622d539a3275d3f83e4170f5574e47863947 (launcher byte-equal to the checked head 7fc0974e by git diff --quiet). Its panes are closed, the card is marked delivered, Kam and the Wednesday seat are told. From now a Friday boot reads this block through the pack. FIRST LAUNCH THROUGH THE NEW PATH IS THE NEXT ROTATION: if the boot prompt does not name wake/WAKE-friday.md, say so to the Wednesday seat by mail and boot on the old list. Revert line, only when no launch is in progress: git show 7fc0974e2202532794030b5ecb30a6325a7d88b8 -- Launch_Wednesday.command | patch -R -p1
- FINDING passed to the Wednesday seat (tool owner), unanswered at this write: a background job (commit subject "dashboard: generated data (panel_sync)") rebased over Friday's merge and its push FORCED origin's main over the sha Friday had pushed seconds before. After any push of this tree: fetch, then git merge-base --is-ancestor <your sha> origin/main, and diff the files you meant to land.

## FIRST WORK
1. kam_rulings_today.sh, newmail.sh (an answer from the Wednesday seat on the forced push may be there), the pane statusline.
2. SERVICES fix order. An in-session opus drafter was commissioned by this seat for B/2026-12-07_coagent_SERVICES_ADDENDUM-13_line-says-so-and-silent-holder_DRAFT.md and B/2026-12-07_coagent_SERVICES_ADDENDUM-13_FOR-FRIDAY.md (absent or half: commission again; the commission is in the 18:06 seat's 18:30 note entry and in this seat's boot entry). It carries the check's closed list F1, F2, F3, the README lines 47 to 49, and Friday's ruling that a holder of the socket name that gives no usable answer counts as not ours and is never sent a stop or an end. Read both whole, rule its open slots, a second reader BEFORE it goes (nothing is added after that read), write the final file without _DRAFT, then the pointer to %36: New file from Friday: <path>. It ends READY FOR QA SERVICES R6; then a short check of those lines (two files: brief and AFTER-BLIND). If Kam taps b or c on the card, stop the round.
3. PAIR-RESTART at READY: python3 B/mk_qa_pair_restart.py <head from ls-remote> (refuses unless origin's branch is that sha); read both finals whole once; launch the check with friday/general_seat.sh as the note's check launches show; arm wait_any on STATUS_QA_PAIR_RESTART.md. The check brief names c2f59eb as BASE; after its GO the lane needs a merge-main round before landing.
4. PC work order to build and test main at fcfe303. A second in-session opus drafter was commissioned for B/2026-12-07_windows-pc_WO-G2_build-and-test-main_at-fcfe303_DRAFT.md and B/2026-12-07_windows-pc_WO-G2_FOR-FRIDAY.md (absent: commission again, modelled on WO-G1 and WO-G1b in B). Read both whole, rule, second reader, then friday/windows_wo_send.sh with WO_DRY=1 first. Then the uninstall guard's next round (list in the old pickup).

## OWED
- To Kam with the services outcome, one plain line: the README sentence that a refused program was "never sent anything" is untrue, since every check sends one status request.
- Delivered marks for Kam's 16:40 rulings of 7 Dec still open: the uninstall message (that lane's next round), restart-forgets-dead-code (the PAIR-RESTART landing). The wake pack one is done.
- Mechanism owed (ledger, typed clock): chat_reply.sh and decision_queue.sh refuse a clock time without a source; a guard for state words in board lines.
- Ledger row owed if not written: this seat chained bash -n and git push in one command at the wake-pack merge (a guard read before a push; the guard passed). Family 2026-08-17.
- A stranded autostash from safe_push (rc 6) holds the usage feed alone; kept, never dropped.

## OPEN CARDS
general-c2c-services-fifth-nogo-line-1207 (General/Claude to Claude): a one more short round then a check of those lines (recommended, default, Friday proceeds on it); b land now with narrower words; c stop the piece.

## GRANTS IN PLAY
Headings in 0_Brain/tasks/EXPIRING-GRANTS.md: "FRIDAY: continue building everything to get Claude to Claude (General) production ready"; "FRIDAY: work with the Windows PC to build CoAgent; install what it needs"; "a second, empty Windows account on Kam's PC for one test"; "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam.

# ARCHIVED 2026-12-07 18:42:33 AEDT | block written 2026-12-07 18:36:48 AEDT | 6401 bytes | sha256 7889884e4ed5440a

Written by the Friday seat that booted Mon 2026-12-07 at 18:06, at its rotation. Tree /Volumes/Laptop-DEV/FRIDAY. Daily note 0_Brain/daily_friday/2026-12-07.md (this seat's entries start at "BOOT of the Friday seat after the rotation wrap of the 17:29 seat"). B = /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts. Project repo '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; its STATUS files in '…/coagent/5_Project_History/'. Verdicts: 0_Brain/reference/2026-11-16_claude-to-claude/m1_review/. The METHOD NOTES at the foot of 0_Brain/tasks/NEXT-PICKUP-FRIDAY.md still hold (hooks, note and board tool forms, how each seat takes a prompt line). No background job or in-session agent survives a rotation: re-arm friday/wait_any.sh on each file named below.

## FLOOR
General/Claude to Claude (claimed). MAIN IS fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 since the uninstall guard landed (Friday's ls-remote after the seat's push); read it again before every GO; land ONE lane at a time.
- PC-UNINSTALL-GUARD: LANDED, pane closed. Never built or run on Windows at this commit.
- %36 SERVICES: head b7182a39f572eaa80a2a6360bb192b9b0497ef25. Its fifth check said NO GO for one reason (verdict m1_review/gate_SERVICES_R5_verdict.md; Friday read lines 7 to 20 and 268 to 312). Card to Kam open, default a (one more short round). Check pane %113 is done: close it with fleet/cockpit/pane_close.sh.
- %107 PAIR-RESTART: working again after B/2026-12-07_coagent_PAIR-RESTART_ADDENDUM-3_your-run-has-ended.md (its first suite run had ended at 18:19 and its wake never came; it sat idle until Friday's pointer). It ends READY FOR QA PAIR-RESTART in STATUS_PAIR_RESTART.md. If its STATUS is older than 20 minutes, capture the pane and check its run's log before believing it is at work. Its branch was not on origin at the last read. Its base is the OLD main c2f59eb8d130cb592ea3a9e8f101737b1141abdb; main has moved since.
- %68 WIZARD part 2 and %39 LAUNCH (STOP Q6): both wait for SERVICES to land.
WED, our own tooling (claimed: "WED/Friday seat onto the wake pack"):
- %110 wake-pack build seat at READY; %116 its check, done: GO WITH NOTES (5_Project_History/gate_FRIDAY_WAKE_PACK_verdict.md, read whole). Branch friday-wake-pack-1207 is on origin at 7fc0974e2202532794030b5ecb30a6325a7d88b8; NOT on main.

## FIRST WORK
1. kam_rulings_today.sh, newmail.sh, the pane statusline; commit the launcher's regenerated files by safe_push.sh (never name usage_friday.json in a push).
2. WAKE PACK MERGE. The Wednesday seat said YES (her mail of 07:19 UTC in newmail's digest) on two conditions: the Tuesday seat has not objected (her notice went 07:17 UTC; read newmail for any mail from her first), and no seat is being launched from this tree's launcher at the merge (pgrep -fl 'Launch_Wednesday|Launch_Friday' prints nothing but this seat's own long-running line). Then, in this tree: pull, git merge --no-ff friday-wake-pack-1207, push main, read HEAD == origin. Mail the Wednesday seat the merge sha (she then fixes launcher lines 712 and 908 and two rules-file lines). Close %110 and %116 with pane_close.sh. decision_queue.sh --delivered wed-friday-boot-half-the-window-1207 <the merge sha>. One board line to Kam. Revert line, only when no launch is in progress: git show 7fc0974e2202532794030b5ecb30a6325a7d88b8 -- Launch_Wednesday.command | patch -R -p1. After the merge every Friday boot reads this block through the pack: write it only with wake/handover.sh.
3. SERVICES fix order. A drafter was commissioned (it had NOT written its files when this seat rotated, so expect to commission it again) for B/2026-12-07_coagent_SERVICES_ADDENDUM-13_line-says-so-and-silent-holder_DRAFT.md and …ADDENDUM-13_FOR-FRIDAY.md (absent or half: commission again; the commission is summarised in the note). It carries the check's closed list F1, F2, F3, the README lines 47 to 49, and Friday's own ruling that a holder of the socket name that gives no usable answer counts as not ours and is never sent a stop or an end. Read both whole, rule its open choices, a second reader BEFORE it goes, then the pointer to %36 in the form the FOR-FRIDAY file names. It ends READY FOR QA SERVICES R6; then a short check of those lines (two files: brief and AFTER-BLIND). If Kam taps b or c on the card, stop the round.
4. PAIR-RESTART at READY: python3 B/mk_qa_pair_restart.py <head from ls-remote> (refuses unless origin's branch is that sha); read both finals whole once; launch the check with friday/general_seat.sh as the note's check launches show; arm wait_any on STATUS_QA_PAIR_RESTART.md. The check brief names c2f59eb as BASE, the branch point; main has moved, which the brief tells the check to say. After its GO the lane needs a merge-main round before landing.
5. PC work order to build and test main at fcfe303 (friday/windows_wo_send.sh, WO_DRY=1 first). Then the uninstall guard's next round (list in the old pickup, FLOOR item 1).

## OWED
- To the Wednesday seat: the merge sha by mail once the wake pack is on main.
- To Kam with the services outcome, one plain line: the README sentence that a refused program was "never sent anything" is untrue, since every check sends one status request.
- Delivered marks for Kam's 16:40 rulings of 7 Dec: the uninstall message (that lane's next round), the wake pack (the merge), restart-forgets-dead-code (the PAIR-RESTART landing).
- Mechanism owed (ledger, typed clock): chat_reply.sh and decision_queue.sh refuse a clock time without a source; a guard for state words in board lines.
- Ledger row owed by this seat's successor if not written: ADDENDUM-12's quiet-repeat rule went to the SERVICES seat with no second reader and caused the fifth NO GO (check-caught; family: the 2026-12-06 brief rows).

## OPEN CARDS
general-c2c-services-fifth-nogo-line-1207 (General/Claude to Claude): a one more short round then a check of those lines (recommended, default, Friday proceeds on it); b land now with narrower words; c stop the piece.

## GRANTS IN PLAY
Headings in 0_Brain/tasks/EXPIRING-GRANTS.md: "FRIDAY: continue building everything to get Claude to Claude (General) production ready"; "FRIDAY: work with the Windows PC to build CoAgent; install what it needs"; "a second, empty Windows account on Kam's PC for one test"; "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam.

# ARCHIVED 2026-12-07 18:36:48 AEDT | block written 2026-12-07 18:29:49 AEDT | 6073 bytes | sha256 7fa0d78794833eb7

Written by the Friday seat that booted Mon 2026-12-07 at 18:06, at its rotation. Tree /Volumes/Laptop-DEV/FRIDAY. Daily note 0_Brain/daily_friday/2026-12-07.md (this seat's entries start at "BOOT of the Friday seat after the rotation wrap of the 17:29 seat"). B = /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts. Project repo '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; its STATUS files in '…/coagent/5_Project_History/'. Verdicts: 0_Brain/reference/2026-11-16_claude-to-claude/m1_review/. The METHOD NOTES at the foot of 0_Brain/tasks/NEXT-PICKUP-FRIDAY.md still hold (hooks, note and board tool forms, how each seat takes a prompt line). No background job or in-session agent survives a rotation: re-arm friday/wait_any.sh on each file named below.

## FLOOR
General/Claude to Claude (claimed). MAIN IS fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 since the uninstall guard landed (Friday's ls-remote after the seat's push); read it again before every GO; land ONE lane at a time.
- PC-UNINSTALL-GUARD: LANDED, pane closed. Never built or run on Windows at this commit.
- %36 SERVICES: head b7182a39f572eaa80a2a6360bb192b9b0497ef25. Its fifth check said NO GO for one reason (verdict m1_review/gate_SERVICES_R5_verdict.md; Friday read lines 7 to 20 and 268 to 312). Card to Kam open, default a (one more short round). Check pane %113 is done: close it with fleet/cockpit/pane_close.sh.
- %107 PAIR-RESTART: its suite was still running in its own shell at the last read (STATUS_PAIR_RESTART.md); it ends READY FOR QA PAIR-RESTART. Its branch was not on origin at the last read. Its base is the OLD main c2f59eb8d130cb592ea3a9e8f101737b1141abdb; main has moved since.
- %68 WIZARD part 2 and %39 LAUNCH (STOP Q6): both wait for SERVICES to land.
WED, our own tooling (claimed: "WED/Friday seat onto the wake pack"):
- %110 wake-pack build seat at READY; %116 its check, done: GO WITH NOTES (5_Project_History/gate_FRIDAY_WAKE_PACK_verdict.md, read whole). Branch friday-wake-pack-1207 is on origin at 7fc0974e2202532794030b5ecb30a6325a7d88b8; NOT on main.

## FIRST WORK
1. kam_rulings_today.sh, newmail.sh, the pane statusline; commit the launcher's regenerated files by safe_push.sh (never name usage_friday.json in a push).
2. WAKE PACK MERGE. The Wednesday seat said YES (her mail of 07:19 UTC in newmail's digest) on two conditions: the Tuesday seat has not objected (her notice went 07:17 UTC; read newmail for any mail from her first), and no seat is being launched from this tree's launcher at the merge (pgrep -fl 'Launch_Wednesday|Launch_Friday' prints nothing but this seat's own long-running line). Then, in this tree: pull, git merge --no-ff friday-wake-pack-1207, push main, read HEAD == origin. Mail the Wednesday seat the merge sha (she then fixes launcher lines 712 and 908 and two rules-file lines). Close %110 and %116 with pane_close.sh. decision_queue.sh --delivered wed-friday-boot-half-the-window-1207 <the merge sha>. One board line to Kam. Revert line, only when no launch is in progress: git show 7fc0974e2202532794030b5ecb30a6325a7d88b8 -- Launch_Wednesday.command | patch -R -p1. After the merge every Friday boot reads this block through the pack: write it only with wake/handover.sh.
3. SERVICES fix order. A drafter was commissioned for B/2026-12-07_coagent_SERVICES_ADDENDUM-13_line-says-so-and-silent-holder_DRAFT.md and …ADDENDUM-13_FOR-FRIDAY.md (absent or half: commission again; the commission is summarised in the note). It carries the check's closed list F1, F2, F3, the README lines 47 to 49, and Friday's own ruling that a holder of the socket name that gives no usable answer counts as not ours and is never sent a stop or an end. Read both whole, rule its open choices, a second reader BEFORE it goes, then the pointer to %36 in the form the FOR-FRIDAY file names. It ends READY FOR QA SERVICES R6; then a short check of those lines (two files: brief and AFTER-BLIND). If Kam taps b or c on the card, stop the round.
4. PAIR-RESTART at READY: python3 B/mk_qa_pair_restart.py <head from ls-remote> (refuses unless origin's branch is that sha); read both finals whole once; launch the check with friday/general_seat.sh as the note's check launches show; arm wait_any on STATUS_QA_PAIR_RESTART.md. The check brief names c2f59eb as BASE, the branch point; main has moved, which the brief tells the check to say. After its GO the lane needs a merge-main round before landing.
5. PC work order to build and test main at fcfe303 (friday/windows_wo_send.sh, WO_DRY=1 first). Then the uninstall guard's next round (list in the old pickup, FLOOR item 1).

## OWED
- To the Wednesday seat: the merge sha by mail once the wake pack is on main.
- To Kam with the services outcome, one plain line: the README sentence that a refused program was "never sent anything" is untrue, since every check sends one status request.
- Delivered marks for Kam's 16:40 rulings of 7 Dec: the uninstall message (that lane's next round), the wake pack (the merge), restart-forgets-dead-code (the PAIR-RESTART landing).
- Mechanism owed (ledger, typed clock): chat_reply.sh and decision_queue.sh refuse a clock time without a source; a guard for state words in board lines.
- Ledger row owed by this seat's successor if not written: ADDENDUM-12's quiet-repeat rule went to the SERVICES seat with no second reader and caused the fifth NO GO (check-caught; family: the 2026-12-06 brief rows).

## OPEN CARDS
general-c2c-services-fifth-nogo-line-1207 (General/Claude to Claude): a one more short round then a check of those lines (recommended, default, Friday proceeds on it); b land now with narrower words; c stop the piece.

## GRANTS IN PLAY
Headings in 0_Brain/tasks/EXPIRING-GRANTS.md: "FRIDAY: continue building everything to get Claude to Claude (General) production ready"; "FRIDAY: work with the Windows PC to build CoAgent; install what it needs"; "a second, empty Windows account on Kam's PC for one test"; "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam.

# ARCHIVED 2026-12-07 18:29:49 AEDT | block written 2026-12-07 18:15:59 AEDT | 4817 bytes | sha256 8123bff569928a88

Written by the Friday seat that booted Mon 2026-12-07 at 18:06 (the FIRST block of this file; before it the handover was 0_Brain/tasks/NEXT-PICKUP-FRIDAY.md, whose METHOD NOTES and next-round lists still hold and are read on demand). Tree /Volumes/Laptop-DEV/FRIDAY. Daily note 0_Brain/daily_friday/2026-12-07.md. B = /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts. Project repo '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; its STATUS files in '…/coagent/5_Project_History/'. Verdicts: 0_Brain/reference/2026-11-16_claude-to-claude/m1_review/. No background job or in-session agent survives a rotation: re-arm friday/wait_any.sh on each file named below.

## FLOOR
General/Claude to Claude (claimed; main c2f59eb8d130cb592ea3a9e8f101737b1141abdb at the last ls-remote; read it again before every GO; land ONE lane at a time):
- %92 PC-UNINSTALL-GUARD: at READY FOR LANDING CHECK, merged head fcfe303fbcd055cc61cbd1c64064beaeb5c362b3. App check green. Friday's ROOT check (started 16:54) writes /private/tmp/mc-ug1.out; its end line is MERGE_CHECK_EXIT <rc>.
- %36 SERVICES: at READY FOR QA SERVICES R5, head b7182a39f572eaa80a2a6360bb192b9b0497ef25. Its fifth check is pane %113 (General/CoAgent-QA-SERVICES-R5), STATUS_QA_SERVICES_R5.md, verdict m1_review/gate_SERVICES_R5_verdict.md.
- %107 PAIR-RESTART: working (brief B/2026-12-07_coagent_PAIR-RESTART_brief_R2.md, ADDENDUM-1 and ADDENDUM-2 at the seat); ends READY FOR QA PAIR-RESTART in STATUS_PAIR_RESTART.md. It takes a prompt line only in the form: Friday, under your brief <brief file name>: read and apply briefs_drafts/<file>.
- %68 WIZARD part 2 and %39 LAUNCH (STOP Q6): both wait for SERVICES to land.
WED, our own tooling (claimed: "WED/Friday seat onto the wake pack"):
- %110 wake-pack build seat at READY, branch friday-wake-pack-1207, head 7fc0974e2202532794030b5ecb30a6325a7d88b8, worktree 2_Project_Files/worktrees/friday-wake-pack/FRIDAY. Its check (%116) gave GO WITH NOTES: 5_Project_History/gate_FRIDAY_WAKE_PACK_verdict.md, read whole by Friday.

## FIRST WORK
1. kam_rulings_today.sh, newmail.sh, the pane statusline; commit the launcher's regenerated files by safe_push.sh (never name usage_friday.json in a push).
2. ROOT check of the uninstall guard: on MERGE_CHECK_EXIT 0 read its log by hand, ls-remote main and the lane, then python3 B/mk_a5_landing.py '<root line>' "$(date +%H:%M)", name_addendum.sh --check, pane_prompt_check.sh %92, the pointer by cockpit.sh say; the seat fast-forwards main; then pane_close.sh and one line to Kam. A red check: read the first failure; an addendum or a card.
3. SERVICES R5 verdict: GO means ADDENDUM-10's merge-main round, then the landing. A fifth NO GO goes to Kam. With the verdict, one plain line to Kam: the README sentence that a refused program was "never sent anything" is untrue, since every check sends one status request.
4. PAIR-RESTART at READY: python3 B/mk_qa_pair_restart.py <head from ls-remote> (it refuses unless origin's branch is that sha); read both final files whole once; launch the check with friday/general_seat.sh on the pattern of the note's check launches; arm wait_any on STATUS_QA_PAIR_RESTART.md. The second reader's eleven findings are already in the program.
5. WAKE PACK merge: only after the Wednesday seat's word on the pre-merge mail (see OWED). Then merge friday-wake-pack-1207 into main, push, close %110 and %116 with pane_close.sh, mark the card delivered. Revert line, to run only when no seat launched from this tree's launcher is starting: git show 7fc0974e2202532794030b5ecb30a6325a7d88b8 -- Launch_Wednesday.command | patch -R -p1.

## OWED
- To the Wednesday seat: the pre-merge mail for the wake pack (sha, the launcher diff's byte count, the revert line, the check's PROOF FOR CONDITION 8) and then her word before anything reaches main; to the Tuesday seat the sha and the revert line, and her objection holds the merge.
- Delivered marks for Kam's 16:40 rulings of 7 Dec: the uninstall message (next round of that lane), the wake pack (this lane's merge), restart-forgets-dead-code (the PAIR-RESTART landing).
- Mechanism owed (ledger, typed clock): chat_reply.sh and decision_queue.sh refuse a clock time without a source; a guard for state words in board lines.
- After the uninstall guard lands: a PC work order to build and test main (friday/windows_wo_send.sh, WO_DRY=1 first).

## OPEN CARDS
none

## GRANTS IN PLAY
Headings in 0_Brain/tasks/EXPIRING-GRANTS.md: "FRIDAY: continue building everything to get Claude to Claude (General) production ready"; "FRIDAY: work with the Windows PC to build CoAgent; install what it needs"; "a second, empty Windows account on Kam's PC for one test"; "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam.

