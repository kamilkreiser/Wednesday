---
type: seat-state-archive
seat: friday
source: entries are added ONLY by 2_Project_Files/wake/handover.sh, newest first, each the previous block verbatim. Nothing here is edited or deleted.
---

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

