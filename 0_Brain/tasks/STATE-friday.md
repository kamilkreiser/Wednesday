---
type: seat-state
seat: friday
written: 2026-12-07 18:15:59 AEDT
block_bytes: 4817
block_sha256: 8123bff569928a88c3cdc9846841086af54c1d5e380f4c8216add8481444b1f6
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-friday-archive.md. Never hand-edit, never append.
---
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
