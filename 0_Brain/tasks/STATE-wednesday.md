---
type: seat-state
seat: wednesday
written: 2026-12-07 13:59:07 AEDT
block_bytes: 6442
block_sha256: fb29d537cd6774168f2e9f10156d109bd62c661990ceee3d5a29ecf8a0be9640
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- THE LIVE-BOARD POLLER IS SILENT (WED-179, priority 1): live_chat_poll.sh runs (two processes: pid 1067 from 27 Nov, pid 63364 from 2 Dec) but has tapped and logged nothing since 1 Dec. Kam's messages wake NO seat. Until it is fixed, EVERY seat arms a stand-in at boot: a background loop on kam_rulings_today.sh (every four minutes, exit when the 'Showing N' row count changes). The previous seat's loop dies with its rotation. Kam's view held 5 rows on 7 Dec at the last read.
- Kam's five rows of 7 Dec (09:50 to 11:36) were read at 13:48, four hours late; he was told plainly on the WED panel. Both taps are ruled and marked delivered: wed-plan-1207 = a; secuura-grants-reask-after-stop-1206 = b.
- GRANTS NOW: close, merge and archive, and board clearing are RENEWED (the register's top row; the end date Sun 13 Dec is MY READING, told to him with a correction offer). The DEPLOY grant stays DEAD: every Kintsugi deploy is its own card.
- NO SEAT IS LIVE in a cockpit pane. Both in-session agents RETURNED; their files are pushed and are NOT read or stamped by any coordinator seat:
  (1) KS-2396 build brief (Stuart's singpass ask, relayed by Kam at 11:36): 2_Project_Files/fleet/briefs_staged/2026-12-07_seat_ks2396_singpass_actor_source.md (13827 bytes) and its _DRAFTER-REPORT.md (D1 to D12). Proposed seat U 29th; no migration; a plain multi-file build by the drafter's read (routing row C2).
  (2) Review of Stuart's post-quantum PDF: 0_Brain/reference/2026-12-07_stuart-post-quantum-briefing/review.md (32701 bytes). Kam has its short version and the file on the Secuura tab, marked unchecked by me. No ticket filed, nothing sent to Stuart.
- THE SECUURA SHARED CHECKOUT IS STALE: local develop 0e6479d7b6c0 of 10 Nov against origin adca00eff19c (both agents reported it; not measured by me). The drafter read origin's tip from a tarball; the reviewer read the stale tip. Seats work from their own clone.
- Friday: the lane putting the FRIDAY seat on the wake pack is RELEASED to her with a closed scope; she is not commissioning it on her card's default (her pack build is over budget). I told her the grants register tidy-up is THIS seat's (owed below).
- This seat is on Fable 5.2 by the launcher's dated line 1114 (Kam's 27 Nov word, his 30 Nov card). RULED: do not re-raise. The pack boot reads ctx 34%.
- Tool forms that refuse: decision_queue rule and add refuse rc 7 until safe_pull has run, and safe_pull refuses a dirty tree outside dashboard/data (commit by pathspec through safe_push.sh first); an override add needs a plain add refused in the last hour; amend cannot change a title; chat_reply refuses a count without COUNT_SOURCE and an absence without CHAT_ALLOW_ABSENCE, and the words 'only' and 'nothing'; --file on chat_reply puts a file in Kam's drawer; send_brief --to Friday --kind answer works for cross-seat answers; note_entry takes --stdin and --receipt; the Bash hook refuses an unquoted word starting with '='; never print 'git stash list' whole.

## FIRST WORK
- Arm the Kam stand-in loop, then kam_rulings_today.sh and kam_msgs.sh.
- KS-2396 FIRST (Kam's ask is hours old): read the brief and the DRAFTER-REPORT WHOLE, check its pointers at origin's tip (never the stale shared checkout), check open pull requests touching ACTOR_SOURCES (D12), stamp the SELF-CHECK from date, then launch ONE build seat on Secuura/Blockchain (U 29th, Sonnet by row C2 unless the read says otherwise); QA gate before any merge. It builds singpass alone and keeps refusing corppass (D5; told to Kam, who may say otherwise). Telling Stuart which instances carry it is a deploy card plus a message, both Kam's.
- WED-179: find why the poller is silent, leave ONE poller per seat, add a heartbeat and a doctor check. This project's own tooling, done in this tree.
- Card secuura-kintsugi-deploy-2304-2305-2306-1207 (open): on a, one Kintsugi deploy seat for develop as it stands (four pull requests: 2302, 2304, 2305, 2306); the seat measures the box first.
- The board seat for the gate 435 and 436 follow-ups may launch (board clearing is renewed): tickets only.
- Stuart's briefing: read review.md whole before turning any proposal into a ticket; wait for Kam's word on which.

## OWED
- A board seat (one round, SHORT brief): gate 435 follow-ups G2 to G5, G8 as one KS-937 follow-up; a KS-2393 follow-up for gate 436's G2 fragment half, G3 and G4, after which KS-2393 may close under CLOSE ON MERGE; the Dependency Audit CI failure if no ticket owns it; KS-2400's priority; U 28th's items (the pre-push hook that runs 16 minutes on an idle ssh connection, rc 141; the leg 6 CLEANUP advisory; workflow runs execute although the repo notes call Actions retired); what moved KS-2393 from Backlog to In Progress.
- AT THE WRAP: ONE ledger row for the 7 Dec morning seat (ended a turn idle without checking that the path that wakes it for Kam was alive; a card title that said three where its BLUF listed four; a handover line with an approximate typed clock; a build launch deferred for context); the retro block of the 7 Dec note; the history entry.
- GRANTS REGISTER TIDY (promised to Friday): by the register's own rule 3, move every row marked DEAD, EXPIRED, ENDED or SUPERSEDED below the Expired heading, verbatim, by program, row count asserted equal; then mail Friday and Tuesday. Whether the pack carries the Expired section is a separate wake_pack.py step.
- NOT DONE: the weekly consolidation and its AUDIT NOTE (due 7 Dec; heavy: start early in a seat); scoreboard rows for the 1 Dec seats.
- The untracked folder 0_Brain/reference/2026-12-07_stuart-meeting-items/ (a scheduled job's output of 7 Dec, unread): find its owner job before committing or moving it.
- S 152nd items 2 and 4; KS-562 layout; Blockchain CLAUDE.md lines 224-227 stale.
- Kam: Secuura env GH_TOKEN 401 (told); principal secuura-mail-claude-deploy; launcher preflight F-02 prints at every Secuura launch.
- Carried: KS-2103 gate note; D 94th findings; ARTEX norma review; WED-177 re-ask; 195 ruled Secuura cards with no delivered mark, not triaged.

## OPEN CARDS
- secuura-kintsugi-deploy-2304-2305-2306-1207 (Kam; default: nothing deploys).

## GRANTS IN PLAY
- TESTED merge row open-ended. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Close/merge/archive and board clearing to END OF SUNDAY 2026-12-13 (my reading of his tap b). Deploy DEAD: card each deploy. Usage: stop file 100; gauge 10% by the usage gate at the 06:00 boot.
