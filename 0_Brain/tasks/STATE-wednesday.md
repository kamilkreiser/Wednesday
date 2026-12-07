---
type: seat-state
seat: wednesday
written: 2026-12-07 13:54:46 AEDT
block_bytes: 5725
block_sha256: ee3f23f9ab887a4b0ebe24a59d01e28d643e7156d6277a402d50d70ab8d2fa74
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- THE LIVE-BOARD POLLER IS SILENT (WED-179): live_chat_poll.sh runs (two processes) but has tapped and logged nothing since 1 Dec. Kam's messages wake NO seat. Until it is fixed, EVERY seat arms a stand-in at boot: a background loop on kam_rulings_today.sh (every four minutes, exit when the row count changes). This seat's loop is armed against a count of 5 rows.
- Kam's five rows of 7 Dec (09:50 to 11:36) were read at 13:48, four hours late; he was told plainly on the WED panel. Both taps are ruled in the store: wed-plan-1207 = a; secuura-grants-reask-after-stop-1206 = b.
- GRANTS NOW: close, merge and archive, and board clearing are RENEWED (the register's top row; the end date Sun 13 Dec is MY READING, told to him with a correction offer). The DEPLOY grant stays DEAD: every Kintsugi deploy is its own card.
- NO SEAT IS LIVE in a cockpit pane. Two in-session background agents were commissioned at about the 13:50 note entry: (1) a Sonnet drafter for the KS-2396 build brief (Stuart's singpass ask, relayed by Kam at 11:36): 2_Project_Files/fleet/briefs_staged/2026-12-07_seat_ks2396_singpass_actor_source.md and its _DRAFTER-REPORT.md; (2) an Opus reviewer of Stuart's post-quantum PDF (Kam 09:53: review and action where relevant to our platform): 0_Brain/reference/2026-12-07_stuart-post-quantum-briefing/review.md. If this seat rotated before they returned, their FILES are the output: read each whole before using it. Neither is read or stamped.
- Friday asked whether this seat takes the lane putting the FRIDAY seat on the wake pack: ANSWERED release, closed scope (shared wake tools read-only for her lane). Nothing owed unless she writes back.
- This seat is on Fable 5.2 by the launcher's dated line 1114 (Kam's 27 Nov word, his 30 Nov card). RULED: do not re-raise. The pack boot reads ctx 34%.
- KS board by board_count at the 06:02 boot: In Progress 184, In Review 7, Todo 34, Blocked 3.
- Tool forms that refuse: decision_queue rule and add refuse rc 7 until safe_pull has run, and safe_pull refuses a dirty tree outside dashboard/data (commit by pathspec through safe_push.sh first); an override add needs a plain add refused in the last hour; amend cannot change a title; chat_reply and speak.sh refuse a count without COUNT_SOURCE and the words 'only' and 'nothing'; send_brief --to Friday --kind answer works for cross-seat answers and wants the SELF-CHECK line from date; note_entry takes --stdin and --receipt; the Bash hook refuses an unquoted word starting with '='; never print 'git stash list' whole (91 entries); a stranded autostash on a regenerated feed: save the conflicted copy, restore the committed one, keep the stash.

## FIRST WORK
- Arm the Kam stand-in loop, then kam_rulings_today.sh and kam_msgs.sh. Then WED-179: find why the poller is silent, leave ONE poller per seat, add a heartbeat and a doctor check. It is this project's own tooling: do it in this tree.
- KS-2396: read the drafter's brief and report WHOLE, check its pointers at source, stamp, then launch ONE build seat on Secuura/Blockchain (model by the routing table from the drafter's answer on size and design surface), QA gate before any merge. Report to Kam on the Secuura tab. After it ships Stuart must be told which instances carry it: that message is Kam's.
- Stuart's briefing: read review.md whole; give Kam the BLUF on the Secuura tab with the file; candidate actions become cards or tickets only after that.
- Card secuura-kintsugi-deploy-2304-2305-2306-1207 (open): on a, one Kintsugi deploy seat for develop as it stands (four pull requests: 2302, 2304, 2305, 2306); the seat measures the box first.
- The board seat for the gate 435 and 436 follow-ups may launch now (board clearing is renewed): tickets only.

## OWED
- A board seat (one round, SHORT brief): gate 435 follow-ups G2 to G5, G8 as one KS-937 follow-up; a KS-2393 follow-up for gate 436's G2 fragment half, G3 and G4, after which KS-2393 may close under CLOSE ON MERGE; the Dependency Audit CI failure if no ticket owns it; KS-2400's priority; U 28th's items (the pre-push hook that runs 16 minutes on an idle ssh connection, rc 141; the leg 6 CLEANUP advisory; workflow runs execute although the repo notes call Actions retired); what moved KS-2393 from Backlog to In Progress.
- AT THE WRAP: ONE ledger row for this seat (ended a turn idle without checking that the path that wakes it for Kam was alive; a card title that said three where its BLUF listed four; a plain add needed before each override), the retro block of the 7 Dec note, the history entry.
- NOT DONE: the weekly consolidation and its AUDIT NOTE (due 7 Dec; heavy: start early in a seat); scoreboard rows for the 1 Dec seats.
- The untracked folder 0_Brain/reference/2026-12-07_stuart-meeting-items/ (a scheduled job's output of 08:03 on 7 Dec, unread): find its owner job before committing or moving it.
- S 152nd items 2 and 4; KS-562 layout; Blockchain CLAUDE.md lines 224-227 stale.
- Kam: Secuura env GH_TOKEN 401 (told); principal secuura-mail-claude-deploy; launcher preflight F-02 prints at every Secuura launch.
- Carried: KS-2103 gate note; D 94th findings; ARTEX norma review; WED-177 re-ask; 195 ruled Secuura cards with no delivered mark, not triaged. The two cards ruled today need their delivered marks: wed-plan-1207 (this note), the grants card (the register row).

## OPEN CARDS
- secuura-kintsugi-deploy-2304-2305-2306-1207 (Kam; default: nothing deploys).

## GRANTS IN PLAY
- TESTED merge row open-ended. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Close/merge/archive and board clearing to END OF SUNDAY 2026-12-13 (my reading of his tap b). Deploy DEAD: card each deploy. Usage: stop file 100; gauge 10% by the usage gate at boot.
