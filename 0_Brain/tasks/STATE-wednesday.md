---
type: seat-state
seat: wednesday
written: 2026-12-07 14:43:57 AEDT
block_bytes: 7371
block_sha256: 0d8b8c808b99e148680a42f4b74f560a924c99ac6d4be684423259a1b3e43573
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- TWO SEATS ARE LIVE. (1) GATE 437: pane %300 'QA/gate437', Opus 5.5 (row G1), lane 2_Project_Files/qa-checks/gate437-ks2396-singpass-actor-source; STATUS.md read 'IN PROGRESS' at my last read; it ends with 'VERDICT WRITTEN' and the verdict's line 1. Subject: PR 2307 (KS-2396, singpass as an actor source), head 6412a4ce65ac1c5b01acf80c8d9bc741e8c068c3, base develop adca00eff19cfc2e3085201bae43ff069fa428d9, 1 commit, 7 files +115 -4 (my GitHub API read as kksecura, Mon 7 Dec 2026 03:36:52 UTC). The build seat's figures are unchecked by me. (2) SEAT S 158TH: pane %303 'Secuura/Blockchain-S', Sonnet 5.5 (row C7), the board seat; brief briefs_staged/2026-12-07_seat_board_followups_435_436_u29.md (seven items, tickets only). EVERY write of it is plan-first: it mails ONE plan QUESTION with each text's byte count and sha256 and WAITS for my licence naming the sha256 values; the KS-2393 close needs its own licence after the follow-up is read back.
- SEAT U 29TH WRAPPED, its pane closed. Its record: !CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-29th/ (STATE.md section READ THIS FIRST for a successor on a NO GO; ks2396_comment_draft.md NOT posted, do not post as it is). Its follow-up: Security Scanning on PR 2307's head failed in the Dependency Audit job, step 'Audit-contract suites', and PR 2306's head failed the same way before its change (its reads; job log read by nobody): a standing red, in S 158th's item 3 and gate 437's question 8. KS-2396 moved Backlog to In Progress when the PR opened (GitHub integration, its Linear read).
- THE GATE LAUNCH FORM IS CONFIRMED BY A RUN: make the lane, install the stamped file as COMMISSION.md (sha256 equal), then cockpit.sh add "QA/gateNNN" "bash '<fleet/wed_build_seat.sh>' '<lane>' '<lane>/COMMISSION.md' <opus id from models_latest.json>". A project seat: SEAT_MODEL_ENV=<id> fleet/brief_and_launch.sh --to --subject --body-file.
- My three rulings on KS-2396 (told to Kam): corppass stays refused; no ticket key in the branch name; the READY and PR body say the ticket's last acceptance line is not met. Open PR 2099 (held) changes the generated yaml.
- Poller health was fresh at boot (WED-179 fixed): cat 2_Project_Files/fleet/cockpit/state/live_chat_poll.health. Kam's view: 5 rows on 7 Dec (newest 11:36:10), all read; he was told on the WED and Secuura tabs after the gate launch (not yet of S 158th).
- THE SECUURA SHARED CHECKOUT IS STALE. Read GitHub by sha as kksecura: GH_CONFIG_DIR set to the Blockchain project's 4_Credentials/.gh-config, GH_TOKEN unset.
- Stuart's post-quantum review (0_Brain/reference/2026-12-07_stuart-post-quantum-briefing/review.md): NOT read by any coordinator seat; no ticket filed, nothing to Stuart.
- This seat is on Fable 5.2 by the launcher's dated line (RULED: do not re-raise). The pack boot reads ctx 35%. Yesterday's note was not read by the 14:28 seat (bounded).
- Tool forms that refuse: an unquoted word starting with '='; git -C with an unexpanded variable; decision_queue rule and add refuse rc 7 until safe_pull has run, and safe_pull refuses a dirty tree outside dashboard/data (commit by pathspec through tools/safe_push.sh first); chat_reply refuses a count without COUNT_SOURCE and the words only, no, nothing without CHAT_ALLOW_ABSENCE; send_brief (kind brief) refuses: a provenance line not in the form 'fact | source | read YYYY-MM-DD', a source that looks like a relative path (write a full URL or an absolute path), a SELF-CHECK line whose date is not from date '+%Y-%m-%d %H:%M', a body with no heading 'RULED BY KAM, NOT YET IN AN ARTEFACT', and a subject holding stop, hold or checkpoint outside the leading position; cockpit.sh say takes <pane> <text> --mail <subject part>; pane_close.sh takes the pane id, not the name; note_entry refuses receipt verbs without --receipt on a file under 120 s old. Filter a listing narrowly before printing it.

## FIRST WORK
- Health file age, kam_rulings_today.sh, newmail.sh (S 158th's plan QUESTION; licence each write by its sha256 after reading each text whole), then the gate's STATUS.md.
- ON THE VERDICT: read verdict.md WHOLE. GO or GO WITH NOTES at the PR's current head (re-read the head on GitHub) leads to ONE merge seat on a head-pinned GO under the TESTED row (fleet/send_go_merge_seat.sh exists: read its header first). NO GO goes to a successor build seat with the verdict's exact fix. Then close the gate's pane by id and score Seat U 29th and the gate.
- After the merge: a deploy card for Kam (Kintsugi, demo-pk); telling Stuart is his. KS-2396 does not close on the merge (its last acceptance line).
- Card secuura-kintsugi-deploy-2304-2305-2306-1207 (open): on a, one Kintsugi deploy seat for develop as it stands.

## OWED
- Tell Kam on the Secuura tab that the board seat runs (one line, when its plan arrives).
- AT THE WRAP: THREE ledger rows. (1) the 7 Dec morning seat: ended a turn idle without checking that the path that wakes it for Kam was alive; a card title that said three where its BLUF listed four; a handover line with an approximate typed clock; a build launch deferred for context. (2) the 14:00 seat: two listings printed whole; a brief into a refusal for a malformed provenance line; panel messages refused for a count and for an absence; a mail refused for a routing word in its subject; a note entry refused twice. (3) the 14:28 seat: a greeting refused by the absence guard; a listing filter too wide; a hook refusal on an unexpanded variable; a stamp sentence that said the READY had not arrived when it was unread; a tap with its arguments in the wrong order; a pane close by name refused; the board brief sent into THREE refusals in a row without reading the first refusal whole (provenance source form, the SELF-CHECK date form again, the missing RULED BY KAM heading). Then the retro block of the 7 Dec note and the history entry. doctor.sh and live_chat_poll.sh were edited today: no new machine-local tool.
- Scoreboard rows: today's four drafters, the reviewer, Seat U 29th, gate 437, S 158th; the 1 Dec seats.
- GRANTS REGISTER TIDY (promised to Friday): by the register's rule 3, move every row marked DEAD, EXPIRED, ENDED or SUPERSEDED below the Expired heading, verbatim, row count asserted equal; then mail Friday and Tuesday.
- NOT DONE: the weekly consolidation and its AUDIT NOTE (due 7 Dec; heavy); boot steps 6 and 7 since the 06:04 boot; WED-179's last piece (a day-time reader of the health age).
- Stuart's briefing: read review.md whole before any ticket; wait for Kam's word on which.
- Carried: S 152nd items 2 and 4; KS-562 layout; Blockchain CLAUDE.md lines 224-227 stale; Kam: Secuura env GH_TOKEN 401, principal secuura-mail-claude-deploy, preflight F-02 at every Secuura launch; KS-2103 gate note; D 94th findings; ARTEX norma review; WED-177 re-ask; 194 ruled Secuura cards with no delivered mark (send_brief's count today).

## OPEN CARDS
- secuura-kintsugi-deploy-2304-2305-2306-1207 (Kam; default: nothing deploys).
- secuura-stuart-meeting-items-1207 (Kam; this week's meeting list; the pack is unread by me).

## GRANTS IN PLAY
- TESTED merge row open-ended. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Close/merge/archive and board clearing to END OF SUNDAY 2026-12-13 (my reading of his tap b). Deploy DEAD: card each deploy. Usage: stop file 100; gauge 13% by the usage gate at the S 158th launch.
