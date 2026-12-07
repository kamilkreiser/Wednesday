---
type: seat-state
seat: wednesday
written: 2026-12-07 14:07:21 AEDT
block_bytes: 6576
block_sha256: 263533e8ee9e230cc1f7cd053598ee791921474e45246d7630fc22c07ad3b9b0
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- ONE SEAT IS LIVE: Seat U 29th (Secuura/Blockchain-U, pane %297, Sonnet 5.5 by its statusline), building KS-2396 (singpass as an actor source) under the brief 2_Project_Files/fleet/briefs_staged/2026-12-07_seat_ks2396_singpass_actor_source.md, sent and verified at its inbox on 7 Dec (03:03:38Z). It was in its boot ritual at the last pane read; NO plan mail had arrived yet. Its flow: PLAN mail (QUESTION, topic plan confirmation) then WAITS; 'push now?' then WAITS; READY FOR QA then WAITS. Each wait is this seat's to answer.
- The brief's three rulings are MINE (told to Kam on the Secuura panel): corppass stays refused; no ticket key in the branch name; the READY says the ticket's last acceptance line (telling Platform S which instances carry it) is not met by the PR. Pins I checked at origin develop adca00eff19c: anchorSchema.ts 129, 202, 393; index.ts 495, 609; anchoring.openapi.ts 291, 292; VOCABULARY.md 138; anchorReadback.ts 39 to 54. NOT re-read by me: yaml lines, codec file, migrations, test line numbers. Open PR 2099 (held) changes the generated yaml.
- WED-179 IS FIXED AND PROVEN: the poller had hung inside one fetch since 2 Dec 09:28 (one poller and its child, not two pollers). live_chat_poll.sh now bounds every fetch at 90 s; doctor.sh FAILS on a health line over 600 s old. Restarted 14:05:34; its catch-up tap reached this pane. Kam's live-board rows wake the seat again. The stand-in loop is no longer required at boot; check the health file's age instead (cat 2_Project_Files/fleet/cockpit/state/live_chat_poll.health). WED-179 is In Progress with one piece left (a day-time reader of the health age).
- Kam's view held 5 rows on 7 Dec at the last read (newest 11:36), all read; no tapped-but-open card.
- GRANTS: close, merge and archive, and board clearing are RENEWED to the end of Sun 13 Dec (the date is MY READING, told to him). The DEPLOY grant is DEAD: every Kintsugi deploy is its own card.
- THE SECUURA SHARED CHECKOUT IS STALE (local develop 0e6479d7b6c0 of 10 Nov; origin adca00eff19c, read by me through the GitHub API as kksecura with GH_CONFIG_DIR set to the Blockchain project's 4_Credentials/.gh-config). Seats work from their own clone; I read files from GitHub by sha.
- Review of Stuart's post-quantum PDF: 0_Brain/reference/2026-12-07_stuart-post-quantum-briefing/review.md, NOT read by any coordinator seat. Kam has its short version. No ticket filed, nothing sent to Stuart.
- This seat is on Fable 5.2 by the launcher's dated line (RULED: do not re-raise). The pack boot reads ctx 38%.
- Tool forms that refuse: the Bash hook refuses any cd and an unquoted word starting with '='; decision_queue rule and add refuse rc 7 until safe_pull has run, and safe_pull refuses a dirty tree outside dashboard/data (commit by pathspec through safe_push.sh first; the launcher dirties both boot digests and the rules card at every launch); chat_reply refuses a count without COUNT_SOURCE (the words 'one pull request' count) and an absence without CHAT_ALLOW_ABSENCE; send_brief refuses a provenance line not in the form 'fact | source | read YYYY-MM-DD'; never print pgrep -fl or an ls of tools/ or fleet/ whole.

## FIRST WORK
- Read the health file's age, then kam_rulings_today.sh and newmail.sh.
- Seat U 29th: answer its PLAN mail (send_brief.sh --kind answer; check its edit list against the brief's items 1 and 4, its branch name, its yaml regeneration command); answer 'push now?'; at READY FOR QA commission ONE QA gate (Opus, tier by the routing table's G rows) before any merge; merge on a head-pinned GO under the TESTED row. After the merge: a deploy card for Kam (Kintsugi, demo-pk) and the message to Stuart are both his.
- Card secuura-kintsugi-deploy-2304-2305-2306-1207 (open): on a, one Kintsugi deploy seat for develop as it stands; the seat measures the box first.
- The board seat for the gate 435 and 436 follow-ups may launch (board clearing is renewed): tickets only.
- Stuart's briefing: read review.md whole before turning any proposal into a ticket; wait for Kam's word on which.

## OWED
- THE STUART MEETING CARD of this week was NOT added (the job's run.log ends 'FAILED step=card: decision_queue add rc=7 ... PULL FIRST'): read 0_Brain/reference/2026-12-07_stuart-meeting-items/run.log and items.md, then add the card by hand or re-run the job's card step.
- A board seat (one round, SHORT brief): gate 435 follow-ups G2 to G5, G8 as one KS-937 follow-up; a KS-2393 follow-up for gate 436's G2 fragment half, G3 and G4, after which KS-2393 may close under CLOSE ON MERGE; the Dependency Audit CI failure if no ticket owns it; KS-2400's priority; U 28th's items (the leg 6 CLEANUP advisory; workflow runs execute although the repo notes call Actions retired); what moved KS-2393 from Backlog to In Progress.
- AT THE WRAP: TWO ledger rows. (1) the 7 Dec morning seat: ended a turn idle without checking that the path that wakes it for Kam was alive; a card title that said three where its BLUF listed four; a handover line with an approximate typed clock; a build launch deferred for context. (2) the 14:00 seat: two listings printed whole; a brief sent into a refusal for a malformed provenance line; a panel message refused for a count. Then the retro block of the 7 Dec note and the history entry.
- GRANTS REGISTER TIDY (promised to Friday): by the register's own rule 3, move every row marked DEAD, EXPIRED, ENDED or SUPERSEDED below the Expired heading, verbatim, row count asserted equal; then mail Friday and Tuesday.
- NOT DONE: the weekly consolidation and its AUDIT NOTE (due 7 Dec; heavy: start early in a seat); scoreboard rows for the 1 Dec seats and for today's drafter and reviewer; boot steps 6, 7 and 10a of this seat (project histories and INDEX.md, the Linear counts, the fleet-activity card: the morning seat did them at 06:04).
- S 152nd items 2 and 4; KS-562 layout; Blockchain CLAUDE.md lines 224-227 stale.
- Kam: Secuura env GH_TOKEN 401 (told); principal secuura-mail-claude-deploy; launcher preflight F-02 prints at every Secuura launch.
- Carried: KS-2103 gate note; D 94th findings; ARTEX norma review; WED-177 re-ask; 195 ruled Secuura cards with no delivered mark, not triaged.

## OPEN CARDS
- secuura-kintsugi-deploy-2304-2305-2306-1207 (Kam; default: nothing deploys).

## GRANTS IN PLAY
- TESTED merge row open-ended. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Close/merge/archive and board clearing to END OF SUNDAY 2026-12-13 (my reading of his tap b). Deploy DEAD: card each deploy. Usage: stop file 100; gauge 12% by the usage gate at the launch.
