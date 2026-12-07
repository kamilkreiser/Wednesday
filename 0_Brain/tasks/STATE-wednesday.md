---
type: seat-state
seat: wednesday
written: 2026-12-07 14:39:03 AEDT
block_bytes: 7186
block_sha256: 849d56392a6a8c7e364246a7b6493457f31fc79a6f9015d32eed3837ab394f2f
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- GATE 437 IS RUNNING: pane %300 'QA/gate437', Opus 5.5 (row G1), lane 2_Project_Files/qa-checks/gate437-ks2396-singpass-actor-source (COMMISSION.md sha256 aa81498f9684aeca, equal to briefs_staged/2026-12-07_gate_ks2396_commission.md). Its STATUS.md read 'IN PROGRESS' at the launch; it ends with 'VERDICT WRITTEN' and the verdict's line 1. Subject: PR 2307 (KS-2396, singpass as an actor source), head 6412a4ce65ac1c5b01acf80c8d9bc741e8c068c3, base develop adca00eff19cfc2e3085201bae43ff069fa428d9, 1 commit, 7 files +115 -4: read by me on the GitHub API as kksecura at Mon 7 Dec 2026 03:36:52 UTC. The seat's own figures stay unchecked by me (the gate's job).
- SEAT U 29TH (pane %297, Sonnet 5.5, ctx 73% at my last read) is told to wrap: briefs_staged/2026-12-07_seatU29_ANSWER_ready_wrap.md (no ticket comment; STATE.md brought up to date; a NO GO fix round goes to a successor). Its wrap mail had not come when this block was written. Its READY and CORRECTION are read whole: hook 'PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED. Nothing failed.'; KS-2396 moved Backlog to In Progress at 03:36:23Z by the GitHub integration (its Linear read). Close its pane with the fleet's pane tool only after its wrap mail is read.
- THE GATE LAUNCH FORM IS CONFIRMED BY A RUN: make the lane, install the stamped file as COMMISSION.md (sha256 equal), then cockpit.sh add "QA/gateNNN" "bash '<fleet/wed_build_seat.sh>' '<lane>' '<lane>/COMMISSION.md' <opus id from models_latest.json>".
- My three rulings on KS-2396 (told to Kam): corppass stays refused; no ticket key in the branch name; the READY and PR body say the ticket's last acceptance line is not met. Open PR 2099 (held) changes the generated yaml.
- Poller health file was 18 s old at boot (WED-179 fixed); read its age at boot: cat 2_Project_Files/fleet/cockpit/state/live_chat_poll.health. Kam's view: 5 rows on 7 Dec (newest 11:36:10), all read; told on the WED and Secuura tabs after the launch.
- THE SECUURA SHARED CHECKOUT IS STALE. Read GitHub by sha as kksecura: GH_CONFIG_DIR set to the Blockchain project's 4_Credentials/.gh-config, GH_TOKEN unset.
- Stuart's post-quantum review (0_Brain/reference/2026-12-07_stuart-post-quantum-briefing/review.md): NOT read by any coordinator seat; no ticket filed, nothing to Stuart.
- This seat is on Fable 5.2 by the launcher's dated line (RULED: do not re-raise). The pack boot reads ctx 35%. Yesterday's note was not read by the 14:28 seat (bounded).
- Tool forms that refuse: an unquoted word starting with '='; git -C with an unexpanded variable (write the path out); decision_queue rule and add refuse rc 7 until safe_pull has run, and safe_pull refuses a dirty tree outside dashboard/data (commit by pathspec through tools/safe_push.sh first; the launcher dirties both boot digests and the rules card at every launch); chat_reply refuses a count without COUNT_SOURCE and the words only, no, nothing without CHAT_ALLOW_ABSENCE; send_brief refuses a provenance line not in the form 'fact | source | read YYYY-MM-DD' and a subject holding stop, hold or checkpoint outside the leading position; cockpit.sh say takes <pane> <text> --mail <subject part>, in that order; note_entry refuses receipt verbs without --receipt on a file under 120 s old. Filter a listing narrowly before printing it (ls piped to grep on 'gate' printed about 190 lines).

## FIRST WORK
- Health file age, kam_rulings_today.sh, newmail.sh (Seat U 29th's wrap), then the gate's STATUS.md.
- ON THE VERDICT: read verdict.md WHOLE. GO or GO WITH NOTES at the PR's current head (re-read the head on GitHub) leads to ONE merge seat on a head-pinned GO under the TESTED row (fleet/send_go_merge_seat.sh exists: read its header first). NO GO goes to a successor build seat with the verdict's exact fix; Seat U 29th's STATE.md is in its record folder 5_Project_History/2026-12-07_seatU-29th/.
- After the merge: a deploy card for Kam (Kintsugi, demo-pk); telling Stuart is his. KS-2396 does not close on the merge (its last acceptance line).
- Card secuura-kintsugi-deploy-2304-2305-2306-1207 (open): on a, one Kintsugi deploy seat for develop as it stands.
- The board seat for the gate 435 and 436 follow-ups may launch (tickets only); add Seat U 29th's three findings to its list.

## OWED
- A board seat (one round, SHORT brief): gate 435 follow-ups G2 to G5, G8 as one KS-937 follow-up; a KS-2393 follow-up for gate 436's G2 fragment half, G3 and G4, after which KS-2393 may close under CLOSE ON MERGE; the Dependency Audit CI failure if no ticket owns it; KS-2400's priority; U 28th's items; what moved KS-2393 from Backlog to In Progress (likely the same GitHub integration that moved KS-2396: unproved); U 29th's three findings (no tsconfig.test.json for anchoring's tests, tsconfig.json line 25; unused UNREADABLE at the ks1868 test line 46; Node v26.8.1 on this host where the repo names 24).
- AT THE WRAP: THREE ledger rows. (1) the 7 Dec morning seat: ended a turn idle without checking that the path that wakes it for Kam was alive; a card title that said three where its BLUF listed four; a handover line with an approximate typed clock; a build launch deferred for context. (2) the 14:00 seat: two listings printed whole; a brief into a refusal for a malformed provenance line; panel messages refused for a count and for an absence; a mail refused for a routing word in its subject; a note entry refused twice. (3) the 14:28 seat: a greeting refused by the absence guard; a listing filter too wide; a hook refusal on an unexpanded variable; a stamp sentence that said the READY had not arrived when it was unread; a tap with its arguments in the wrong order. Then the retro block of the 7 Dec note and the history entry. doctor.sh and live_chat_poll.sh were edited today: no new machine-local tool.
- Scoreboard rows: today's three drafters, the reviewer, Seat U 29th and gate 437; the 1 Dec seats.
- GRANTS REGISTER TIDY (promised to Friday): by the register's rule 3, move every row marked DEAD, EXPIRED, ENDED or SUPERSEDED below the Expired heading, verbatim, row count asserted equal; then mail Friday and Tuesday.
- NOT DONE: the weekly consolidation and its AUDIT NOTE (due 7 Dec; heavy); boot steps 6 and 7 since the 06:04 boot; WED-179's last piece (a day-time reader of the health age).
- Stuart's briefing: read review.md whole before any ticket; wait for Kam's word on which.
- Carried: S 152nd items 2 and 4; KS-562 layout; Blockchain CLAUDE.md lines 224-227 stale; Kam: Secuura env GH_TOKEN 401, principal secuura-mail-claude-deploy, preflight F-02 at every Secuura launch; KS-2103 gate note; D 94th findings; ARTEX norma review; WED-177 re-ask; 195 ruled Secuura cards with no delivered mark.

## OPEN CARDS
- secuura-kintsugi-deploy-2304-2305-2306-1207 (Kam; default: nothing deploys).
- secuura-stuart-meeting-items-1207 (Kam; this week's meeting list; the pack is unread by me).

## GRANTS IN PLAY
- TESTED merge row open-ended. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Close/merge/archive and board clearing to END OF SUNDAY 2026-12-13 (my reading of his tap b). Deploy DEAD: card each deploy. Usage: stop file 100; gauge 13% by the usage gate at the gate launch.
