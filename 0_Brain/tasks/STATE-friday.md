---
type: seat-state
seat: friday
written: 2026-12-07 18:42:33 AEDT
block_bytes: 6344
block_sha256: 748b70e6cf2aaf4929e4c64f0f4e0dc697ccfde047e79e96ca5eed415d60357e
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-friday-archive.md. Never hand-edit, never append.
---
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
