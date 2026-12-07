---
type: seat-state
seat: wednesday
written: 2026-12-07 20:06:24 AEDT
block_bytes: 9495
block_sha256: 8de3f6c8b2a1dc1da4bc918ad6c9deaf19f671184894a4f7a03cc336a5a1e178
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- TWO PROJECT SEATS ARE WORKING (tmux listing after the last close). SEAT U 33RD, pane %345 'Secuura/Blockchain-U', Sonnet 5.5: KS-1882 kyc caller checks, a CONTINUATION under briefs_staged/2026-12-07_seatU33_ks1882_push_pr_ready_from_u32.md: its FIRST push was REFUSED on leg 14 (originate's Prisma client not generated in the clone; it generated it); ONE MORE push allowed by briefs_staged/2026-12-07_seatU33_ANSWER_push_again.md, a second refusal waits for my word ( head ef04ed25cda3ee07058c1d67301f09a940b0c323 from worktrees/s-u32-a); next from it the PR and READY FOR QA with findings F1 to F8, or the hook's refusal verbatim (never retried). The last commit (/issue, platform role only) waits on Kam's open card. No local stack: the hook's PREFLIGHT INCOMPLETE is quoted, never a pass. SEAT C 61ST, pane %348 'Secuura/Blockchain-C', Opus 5.5: KS-1691 with KS-1690, BUILDING the KS-1690 half as the second commit in worktrees/s-c60-a (head 52a5a50a8b9e62a637cc715c730e9c45cee47c3f by my git read) under its brief briefs_staged/2026-12-07_seatC61_ks1690_half_continue_from_c60.md and my ANSWER briefs_staged/2026-12-07_seatC61_ANSWER_plan.md (notes A, B, C accepted; the design rulings are in briefs_staged/2026-12-07_seatC60_ANSWER_plan.md). It mails the three field-effect facts in a STATUS before 'push now?'; the push is asked, not pre-authorised; at 75% it hands over.
- SEAT S 162ND WRAPPED AND CLOSED: by its read-backs (not a read of mine) comments on KS-1806, KS-2017 (stays In Progress), KS-2404, KS-2204 and the NEW ticket KS-2406 (Backlog, related to KS-1666). MINE TO ROUTE from it: a small originate build guarding certifications.ts 1016 to 1018 (KS-2017).
- ALSO CLOSED THIS SEAT: D 98th (Kintsugi k48 DONE: security and anchoring run 43507b009dfc, no migration, free_mb 60871), U 32nd, C 60th. Scoreboard rows OWED for all four.
- D 98TH'S KS-2396 COMMENT DRAFT: HELD. Read WHOLE by me (5_Project_History/2026-12-07_seatD-98th/mail/ks2396_comment_draft.md, 1452 bytes, sha256 413adac188783b0e2689e32a14313252de377aab07dc1aa256096277792a881e). It says Kintsugi carries singpass, demo-pk not deployed, and leaves the word to Platform S to the owner. License it to the board seat after Kam answers the demo-pk card (the card holds the sentence for Stuart), or sooner if he says so.
- HELD, NOT RULED: L3 KS-1890 (read KS-1536 first), L4 KS-2051 with KS-2049, L5 KS-1831 (who may sign may be Kam's or Stuart's: read, then card). KS-1937, KS-2071, KS-1205 stay open. TO ROUTE to the project: its hook .claude/hooks/extranet-session-check.sh line 45 still tells a seat to call the extranet seen route (U 32nd met it again after its compaction and declined).
- DEVELOP'S TIP: efe2a42553e30b419ce16526cafbe67345c92254 by my GitHub read at 19:35. NOT deployed. KS-2396 stays open (the message to Platform S is Kam's).
- FOR A LATER KINTSUGI ROUND: D 98th's HANDOVER.md, section FOR A SUCCESSOR, in its record folder (next stamp k49).
- SEEN, NOT ACTED ON: the statusline's azure field on several panes, mine included, flipped between Kam's address and a bare id (ee04fa1e...) across reads minutes apart. No seat of mine ran az. Told to Kam in the terminal summary; if a Secuura seat must run az, it runs az account show first.
- WED-180: panel_sync.sh line 234 flattens an unpushed merge; after a push that matters, check the sha is an ancestor of origin/main.
- REGISTER LINES (re-read by sed at 19:40): Docker 10, renewed close row 11, close on merge 15, TESTED 90. Dead deploy row 35 (not re-read).
- Usage: gauge 27% by usage_gate at 19:39. This seat is on Fable 5.2 by the launcher's dated line (RULED: do not re-raise). Today's note: read the entries stamped 19:38 and later; the rest on demand. One autostash entry stays in the stash list. safe_push.sh: never name usage_<seat>.json.
- Launch forms: project seat = SEAT_MODEL_ENV=<id> bash 2_Project_Files/fleet/brief_and_launch.sh --to '<Client>/<Project>-X' --subject "BRIEF: ..." --body-file <abs>; answer = bash 2_Project_Files/fleet/send_brief.sh --to ... --subject 'ANSWER: <topic mirrored>' --body-file <abs> --kind answer, then bash 2_Project_Files/fleet/cockpit/cockpit.sh say '<pane NAME>' "<pointer>" --mail "<subject part>". Mail: bash 2_Project_Files/tools/newmail.sh to a file, read the file. The watcher wakes this pane on new mail and on ctx bands.
- THE SECUURA SHARED CHECKOUT IS STALE. Read GitHub by sha as kksecura: env -u GH_TOKEN GH_CONFIG_DIR="/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/.gh-config" gh api repos/Secuura/Distributed_Secuura/... ; paste a sha, never retype it. A seat's own clone under worktrees/ is read with git -C.
- TOOL FORMS THAT REFUSE: send_brief (kind brief): a provenance SOURCE holding a slash that does not start with a slash; a SELF-CHECK date not from date '+%Y-%m-%d %H:%M' (write DATE, then sed it in the launching call); no heading 'RULED BY KAM, NOT YET IN AN ARTEFACT'. decision_queue add: PLAIN add first, read its matches, then --override-prior-rulings with the reason leading the BLUF. chat_reply and speak.sh: any number word needs COUNT_SOURCE or is left out; an absence word needs CHAT_ALLOW_ABSENCE. note_entry: a receipt verb needs --receipt <file> (the flag repeats). cockpit.sh say takes the pane NAME; pane_close.sh the pane ID. The Bash hook refuses cd, an unquoted word starting with an equals sign (use dashes as a separator), and a fleet tool path with no verb. Write the handover block to a FILE first, then pipe it in.

## FIRST WORK
- kam_rulings_today.sh (three cards are open), newmail.sh to a file, tmux capture of the panes.
- U 33rd: READY FOR QA: read it WHOLE, then commission the QA gate (Opus) on its PR; the merge of its last commit waits on Kam's card. A hook refusal: read it, rule, never tell it to bypass.
- C 61st (KS-1690 half built and red-proved by its 09:04Z STATUS, not committed): its 'push now?': answer after ls-remote of develop and a look at the push-window lock.
- Then L3: read KS-1536 and KS-1890; L4 and L5: read the tickets before any ruling. Route the KS-2017 build.
- If Kam answers the demo-pk card: a = brief a D seat for a READ-ONLY measure of demo-pk, then a delta card; rule the card.

## OWED
- A PRUNE CARD before any later Kintsugi build (free 60,871 MB against the 60,000 MB line; one build of security and anchoring cost about 3.0 GB by D 98th's STATUS B). Not written: what a cache prune would free is not measured.
- AT THE WRAP: TWELVE ledger rows. Rows (1) to (10): the pointers are VERBATIM in the OWED part of the block written 2026-12-07 19:05:54 in 0_Brain/tasks/STATE-wednesday-archive.md (grep that written line; copy it). (11) the seat booted 19:07: the FOR THE LEDGER ROW sentences of the note entries stamped 19:16, 19:23, 19:30 and 19:33. (12) this seat: the FOR THE LEDGER ROW sentences of the entries stamped 19:38 to 20:08. Then the retro block of the 7 Dec note and the history entry.
- Scoreboard rows owed: D 98th, U 32nd, C 60th, S 162nd and its drafter (0.95); today's six earlier drafters, the reviewer, the 1 Dec seats, the drafters for U 32nd and C 60th.
- GRANTS REGISTER TIDY (promised to Friday; k48 has ended, so it is no longer held): by the register's rule 3 move every row marked DEAD, EXPIRED, ENDED or SUPERSEDED below the Expired heading, verbatim, row count asserted equal; then mail Friday and Tuesday.
- MINE TO ROUTE: four items from S 158th and S 159th, VERBATIM in the OWED part of the block written 2026-12-07 18:08:26 in the archive (two were posted by S 162nd; KS-1148 item (a) as a CARD and KS-1138 item 2 as one line to Kam stay mine); S 161st's wrap items 2 to 5 (note entry 19:24).
- LINEAR (WED board, read 17:42 by an earlier seat; NOT re-read since): open issues past their due date: WED-177, WED-156, WED-154, WED-147, WED-48.
- NOT DONE: the weekly consolidation and its AUDIT NOTE (due 7 Dec; heavy); boot step 6 (INDEX refresh) since the 06:04 boot; boot step 7 (Linear) at the evening boots; WED-179's last piece.
- Stuart's briefing: read review.md whole before any ticket; wait for Kam's word on which.
- Carried (eleven older items): VERBATIM in the last OWED line of the archive block written 2026-12-07 18:08:26.

## OPEN CARDS
- OPEN: secuura-ks1882-kyc-issue-route-who-may-call-1207 (a admins only, recommended; b the person or an admin; c leave the route; default: that step stays unmerged). On his answer: tell Seat U 33rd which commit stands, and rule the card.
- OPEN: secuura-demo-pk-singpass-after-kintsugi-k48-1207 (a measure demo-pk first, change nothing, recommended; b wait for the fuller Kintsugi round; c leave it; default: nothing touches demo-pk, not even a read). On his answer: rule it; then the KS-2396 comment draft.
- OPEN: secuura-ks1690-oauth-refresh-needs-live-session-1207 (a accept and merge after the QA gate, recommended; b first count registered OAuth apps on Kintsugi and demo-pk, read-only; c change the design; default: the PR stays unmerged). On his answer: rule it, tell Seat C 61st or its successor.
- DELIVERED this seat: secuura-kintsugi-deploy-develop-43507b00-1207 and secuura-kintsugi-k48-anchoring-restart-and-ship-set-1207.

## GRANTS IN PLAY
- TESTED merge row open-ended (register line 90). Close, merge, archive and board clearing to END OF SUNDAY 2026-12-13 (line 11, my reading of his tap b). CLOSE ON MERGE to END OF MONDAY 2026-12-14 (line 15). Deploy DEAD: card each deploy; the one ruled Kintsugi round is done. Docker: I may open the app for a Secuura lane (line 10).
