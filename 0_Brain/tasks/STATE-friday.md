---
type: seat-state
seat: friday
written: 2026-12-07 18:51:28 AEDT
block_bytes: 5775
block_sha256: bba6dca5a36f79be4f1bcb7edbc86db5044c176b29919bf421a0368683bbcba2
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-friday-archive.md. Never hand-edit, never append.
---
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
