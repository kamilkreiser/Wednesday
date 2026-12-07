---
type: seat-state
seat: wednesday
written: 2026-12-07 15:15:09 AEDT
block_bytes: 7842
block_sha256: 053ec2c2ec88fbaae1e1c697d157f10ad56928cc5b89b0c0c1e727004708679a
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- PR 2307 (KS-2396, singpass as an actor source) IS MERGED: squash 43507b009dfcaa3e92f97ca76760feff470f8c6a = develop's tip, tree d8d329b4f8836a47995bfbfb79e73f2e453dfa47, one parent adca00eff19cfc2e3085201bae43ff069fa428d9, seven files, PR body unchanged; all read by me on the GitHub API as kksecura at 2026-12-07T04:13:22Z. NOT deployed. KS-2396 stays open (its last acceptance line: telling Platform S which instances carry it, a deploy and a message, both Kam's). Kam told on the Secuura tab (bf-2ffcb493dad8).
- SEAT K 103RD, pane 'Secuura/Blockchain-K' (%306, Sonnet 5.5): merged on my head-pinned GO (briefs_staged/2026-12-07_seatK103_GO_pr2307.md). ITS MERGED MAIL WAS NOT YET IN at my last mail check: read it WHOLE (first line if KS-2396 moved), then send the WRAP word (model briefs_staged/2026-12-06_seatK102_WRAP_word.md; send_brief --kind answer, then cockpit.sh say 'Secuura/Blockchain-K' "<text>" --mail "<subject part>"), and ask in it whether it ran any az command (its statusline azure field read a GUID ee04fa1e-... after the merge, an address at launch: observed, unexplained). After its wrap mail: close %306 by id, score it.
- SEAT U 30TH, pane 'Secuura/Blockchain-U' (%309, Sonnet 5.5): the KS-2400 build (Stuart: fresh local stacks cannot start; Alpine 3.25 dropped the PostgreSQL 16 client). Brief briefs_staged/2026-12-07_seat_ks2400_postgres_client_base_image.md (stamped). MY RULING, conditional, FINAL AT ITS PLAN ANSWER: route (a) postgresql17-client plus a guard IF AND ONLY IF the demo-service dump and restore round trip is measured under Docker with pg_restore exiting 0 (resetService.ts throws on any pg_restore rejection, read by me at the pin); otherwise route (b), the three images pinned to node:24-alpine3.24. It builds NOTHING before my ANSWER. Docker was NOT running on this host (my docker info); the seat never starts it; no edit under .github/workflows. IN ITS PLAN ANSWER SAY: develop moved from its pin adca00ef to 43507b009dfc by the merge of PR 2307 (seven paths, none a Dockerfile or script: its forward-move rule applies). Its gate is a fresh commission after its READY.
- S 158TH wrapped and closed. By its wrap mail: KS-2402 and KS-2403 filed, comments on KS-1149 and KS-1707, KS-2393 commented and Done. Score owed.
- Launch forms confirmed by runs today: a gate = lane + COMMISSION.md (sha256 equal) + cockpit.sh add "QA/gateNNN" "bash '<fleet/wed_build_seat.sh>' '<lane>' '<lane>/COMMISSION.md' <opus id>"; a project seat = SEAT_MODEL_ENV=<id> bash fleet/brief_and_launch.sh --to "Secuura/Blockchain-<letter>" --subject "BRIEF: ..." --body-file <abs path>.
- THE SECUURA SHARED CHECKOUT IS STALE. Read GitHub by sha as kksecura: GH_CONFIG_DIR set to the Blockchain project's 4_Credentials/.gh-config, GH_TOKEN unset. Measure a PR body in BYTES by program.
- Poller healthy (cat 2_Project_Files/fleet/cockpit/state/live_chat_poll.health). Kam's view on 7 Dec: five rows, newest 11:36:10, all read.
- Stuart's post-quantum review (0_Brain/reference/2026-12-07_stuart-post-quantum-briefing/review.md): NOT read by any coordinator seat; no ticket filed.
- This seat is on Fable 5.2 by the launcher's dated line (RULED: do not re-raise). The pack boot plus today's note read ctx 40%.
- TOOL FORMS THAT REFUSE: send_brief (kind brief): a provenance line not 'fact | source | read YYYY-MM-DD'; a relative-looking source; a SELF-CHECK date not from date '+%Y-%m-%d %H:%M'; no heading 'RULED BY KAM, NOT YET IN AN ARTEFACT'; stop, hold or checkpoint in a subject. decision_queue add: run the PLAIN add first, read its matches, then --override-prior-rulings with the reason leading the BLUF (the override before a plain add is itself refused). chat_reply: COUNT_SOURCE for a count; only, no, nothing trip the absence guard. note_entry: a receipt verb (also answered, closed) needs --receipt <file under 120 s old> or NOTE_ALLOW_RECEIPT_VERB=1 with the reason. cockpit.sh say takes the pane NAME; pane_close.sh takes the pane ID. The Bash hook refuses cd.

## FIRST WORK
- Health file age, kam_rulings_today.sh, newmail.sh to a file. K 103rd's MERGED mail and wrap; U 30th's plan QUESTION (answer with the final route).
- Card secuura-ks2400-docker-for-proof-1207: on a or c, run docker info myself, then tell U 30th Docker answers; on b or silence the pinned-base route stands.
- Card secuura-kintsugi-deploy-develop-43507b00-1207: on a or b, brief ONE Kintsugi deploy seat (D lane) for develop at 43507b009dfc; it measures the box first.

## OWED
- AT THE WRAP: FOUR ledger rows. (1) the 7 Dec morning seat: ended a turn idle without checking that the path that wakes it for Kam was alive; a card title that said three where its BLUF listed four; a handover line with an approximate typed clock; a build launch deferred for context. (2) the 14:00 seat: two listings printed whole; a brief into a refusal for a malformed provenance line; panel messages refused for a count and for an absence; a mail refused for a routing word in its subject; a note entry refused twice. (3) the 14:28 seat: a greeting refused by the absence guard; a listing filter too wide; a hook refusal on an unexpanded variable; a stamp sentence that said the READY had not arrived when it was unread; a tap with its arguments in the wrong order; a pane close by name refused; the board brief sent into THREE refusals in a row; a launch subject without the launcher's match word; a tap and its note in one command; a pane read and its close in one command. (4) the 14:59 seat: a cd refused by the hook; a grep -l that printed about 90 file names whole; a PR body measured with two wrong instruments first; note entries refused three times by the receipt guard; two cards into the prior-ruling refusal (one with the override before any plain add); a panel message refused on the word 'only'; a speak refusal left unread; a tap by pane id refused. Then the retro block of the 7 Dec note and the history entry. doctor.sh and live_chat_poll.sh were edited today: no new machine-local tool.
- Scoreboard rows owed: S 158th, K 103rd, U 30th when done, today's six drafters, the reviewer, the 1 Dec seats.
- GRANTS REGISTER TIDY (promised to Friday): by the register's rule 3, move every row marked DEAD, EXPIRED, ENDED or SUPERSEDED below the Expired heading, verbatim, row count asserted equal; then mail Friday and Tuesday.
- FROM S 158TH, mine to route: the Dependency Audit red is owned by KS-1148 item (a), a workflow edit the ticket marks as Kam's (a CARD for Kam; Peter subscribes there); Actions runs on PR heads and develop pushes while the project notes call it retired (KS-1138 item 2; tell Kam in one line).
- NOT DONE: the weekly consolidation and its AUDIT NOTE (due 7 Dec; heavy); boot steps 6 and 7 since the 06:04 boot; WED-179's last piece.
- Stuart's briefing: read review.md whole before any ticket; wait for Kam's word on which.
- Carried: S 152nd items 2 and 4; KS-562 layout; Blockchain CLAUDE.md lines 224-227 stale; Kam: Secuura env GH_TOKEN 401, principal secuura-mail-claude-deploy, preflight F-02 at every Secuura launch; KS-2103 gate note; D 94th findings; ARTEX norma review; WED-177 re-ask; the ruled Secuura cards with no delivered mark.

## OPEN CARDS
- secuura-kintsugi-deploy-develop-43507b00-1207 (Kam; rec b; default: nothing deploys). The earlier deploy card is WITHDRAWN as superseded.
- secuura-ks2400-docker-for-proof-1207 (Kam; rec c; default: no Docker, pinned base).
- secuura-stuart-meeting-items-1207 (Kam; this week's meeting list; the pack is unread by me).

## GRANTS IN PLAY
- TESTED merge row open-ended (register line 88). Close, merge, archive and board clearing to END OF SUNDAY 2026-12-13 (register line 9, my reading of his tap b). CLOSE ON MERGE to END OF MONDAY 2026-12-14. Deploy DEAD: card each deploy. Usage: stop file 100; gauge 15% by a seat's statusline.
