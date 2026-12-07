---
date: 2026-12-07
type: pickup
seat: friday
scope: Kam's laptop seat. Claim each project before driving it (wed_claim.sh). The work in hand is General/Claude to Claude (CoAgent) and the WED items below.
status: live
written_by: Friday, the seat that booted at 17:04 on Mon 2026-12-07 (Fable 5.2); CHECKPOINT written at the 65 percent wake, not a rotation
supersede: REPLACE THIS FILE WHOLESALE at every handover and checkpoint: ONE block, never a new bullet on top. Older forms are in git.
---

# NEXT PICKUP — FRIDAY (one block; read whole; it is short on purpose)

**Tree:** `/Volumes/Laptop-DEV/FRIDAY` (machine Kamils-MacBook-Pro). Quote every path. Daily note: `0_Brain/daily_friday/2026-12-07.md`; the 17:04 seat's entries start at "BOOT of the Friday seat after the rotation of the 15:54 seat". Project repo: `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`; STATUS files in `…/coagent/5_Project_History/`. **B = `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/`** (briefs, addenda, drafts, second-reader findings). Check verdicts: `0_Brain/reference/2026-11-16_claude-to-claude/m1_review/`. Claims open on this machine: General/Claude to Claude, and "WED/Friday seat onto the wake pack".

## FIRST ACTS (no background job or in-session agent survives a rotation)
1. `bash 2_Project_Files/tools/kam_rulings_today.sh` (newest row 16:40:49 at the 17:04 read; no tap open). Look for his answer on card `general-c2c-pair-restart-damaged-file-1207`.
2. `bash 2_Project_Files/tools/newmail.sh`.
3. Statusline: `tmux capture-pane -p -t "$TMUX_PANE"`. `df -g /private/tmp /Volumes/Laptop-DEV` (55 and 21 GiB free at the 17:04 boot).
4. Commit the launcher's regenerated files by `safe_push.sh` first (name the paths), or `wed_claim.sh` and `safe_pull.sh` refuse. A claims list that prints two lines is a REFUSAL (rc 9), not an empty list.
5. `tail -2 /private/tmp/mc-ug1.out` (the ROOT landing check, started 16:54; a line `MERGE_CHECK_EXIT <rc>` ends it; empty and `pgrep -fl coagent_merge_check` listing it = still running). Then arm `2_Project_Files/friday/wait_any.sh <baseline> 7200 /private/tmp/mc-ug1.out` and a second one, bound 5400, on `…/5_Project_History/STATUS_SERVICES.md`, both in the background.
6. `ls -l B | grep -i -E 'PAIR-RESTART|QA-SERVICES-R5|ADDENDUM-5|FRIDAY-WAKE-PACK'`: the four drafters' files named below. A drafter that had not finished at a rotation left NO file or a half one: commission it again from the note's words (each commission is summarised in the note's 17:09 and 17:11 entries).
7. BOOT ECONOMY: the brain load cost 39 percent at the 17:04 boot. Grants rows by grep, not the file whole. Delegate reads over about 10 KB to an in-session Opus reader that writes ONE file.

## FLOOR — General/Claude to Claude (main = `c2f59eb8d130cb592ea3a9e8f101737b1141abdb` by `git ls-remote origin main`; read it again before every GO; land ONE lane at a time)
1. **PC-UNINSTALL-GUARD (%92, cockpit name `General/CoAgent-PC-UNINSTALL-GUARD`): at `READY FOR LANDING CHECK`, merged head `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` on origin.** Friday's APP check is green and read by hand (`/private/tmp/ac-ug1.out`). The seat's STATUS section `## ADDENDUM-4` is READ WHOLE by Friday: its figures match the order's (387 passed, redirect_check 15, 24 and 36 fired lines, fmt and clippy rc 0). **Only the ROOT check is open.** When it ends `MERGE_CHECK_EXIT 0`: read its log by hand (real Compiling lines from the clone, no FAILED, no panicked), then the landing order. A DRAFTER is writing `B/2026-12-07_coagent_PC-UNINSTALL-GUARD_ADDENDUM-5_landing-c2f59eb_DRAFT.md` (laid against the brief and addenda; slot `<ROOT CHECK LINE>`). Before it goes: Friday reads it whole, a SECOND READER attacks it, every fact re-read in the action that fills it, FOR FRIDAY part cut, `friday/name_addendum.sh --check`, `fleet/cockpit/pane_prompt_check.sh %92`, then `fleet/cockpit/cockpit.sh say '<cockpit name>' "New file from Friday: <path>"`. The seat fast-forwards main; last line `MERGED PC-UNINSTALL-GUARD`; then `fleet/cockpit/pane_close.sh` and a line to Kam in the lane's own words. A red root check: read the first failure; an order to the seat as an addendum, or a card.
   Next round's list (after landing): remove the AWAITING THE OWNER marks (Kam ruled option a, the fuller sentences, which are the placeholders); one line to Kam that the first sentence is untrue when the link is ABOVE the data folder; Notes LR2-1, CR2-1, CR2-2, CR2-3; the merged head was never built for Windows; Timeout and Disconnected tests; D-7, D-8; PC items 2 to 4; `learn_pin.rs` run by no step; a BACKLOG line on tests that do not build on Windows.
2. **SERVICES (%36, `General/CoAgent-SERVICES`): WORKING on round 5** under `B/2026-12-07_coagent_SERVICES_ADDENDUM-11_end-and-file-away-status.md` (delivered; the reader's six fixes in; Kam's ruling "Fix the code, one short check"). It ends `READY FOR QA SERVICES R5` with the head sha above it, or `STOP Q10`. A DRAFTER is writing the check as `B/2026-12-07_coagent_QA-SERVICES-R5_check_brief_DRAFT.md`, `…_AFTER-BLIND_DRAFT.md` and `…_FOR-FRIDAY.md`. On the READY line: read the three files, fill `<HEAD5>` from ls-remote, a second read, then launch the check seat with `friday/general_seat.sh` (read its header; Opus; gauge in the receipt). No merge of main in this round. A fifth NO GO goes to Kam. Carry to the check's AFTER-BLIND and the BACKLOG: state 2g (a started daemon that never answered gets no restart after a stranger leaves).
3. **PAIR-RESTART (new small lane; Kam: "Land now, close it right after"): NO SEAT YET.** Draft and second-reader findings read whole by Friday. A DRAFTER is writing the ruled brief `B/2026-12-07_coagent_PAIR-RESTART_brief.md` and `…_brief_FOR-FRIDAY.md` (three blockers, fourteen fixes, Friday's rulings on missing rows M1 to M7; Q-B abort, Q-C clamp 600 s, Q-D no red-control row, Q-E the seat appends to CLARIFICATIONS.md). Then: Friday reads both, a short second read, launch with `friday/general_seat.sh`, its check brief drafted the hour it launches. **CARD OPEN to Kam: `general-c2c-pair-restart-damaged-file-1207`** (Q-A; default a = refuse the start; the seat builds a and marks every site; the lane does not wait). Shares BACKLOG.md with SERVICES (append only).
4. **WIZARD (%68): part 2 waits for SERVICES and LAUNCH to land. LAUNCH (%39): STOP Q6, waits for SERVICES.**
5. DISK: old build folders are in `5_Project_History/_quarantine_2026-12-07_tmp-build/` (git-ignored); Kam's note allows the NAS for this project's leftovers.

## WED — our own tooling
- **FRIDAY ONTO THE WAKE PACK (Kam ruled a): lane OPEN, claimed.** Measured at 17:09: `wake/wake_pack.py --seat friday --out <scratch>` exit 0, 142246 bytes, about 35562 tokens of 60000. A DRAFTER is writing `B/2026-12-07_wed_FRIDAY-WAKE-PACK_brief_DRAFT.md` and `…_FOR-FRIDAY.md` inside the Wednesday seat's closed scope (the note's 13:55 entry: Friday's launcher branch backed up first, her boot prompt, the generated pack, STATE-friday.md through handover.sh, a doctor check; pack tools and the other seats' files read-only; prove the other two boot prompts unchanged). Then: Friday reads both, a second reader, a cockpit build seat. The launcher is shared by three seats: nothing goes in without the fallback path and the byte-identical proof.
- OWED, by mail to the Wednesday seat (send_brief.sh) before anyone builds: `safe_push.sh` has no merge rule for `0_Brain/dashboard/data/models_latest.json`.
- MECHANISM OWED (ledger w=4 typed clock): `chat_reply.sh` and `decision_queue.sh add/amend` refuse a clock time without CLOCK_SOURCE; a guard for state words in board lines.
- CANDIDATES: wait_any.sh (stale IN PROGRESS); newmail.sh "None" bodies; chat_reply.sh override quoting each flagged word; the no-cd hook reading a variable as another project; wed_claim.sh list printing its refusal where a caller greps for rows.
- `WEEK-INSTRUCTION-FRIDAY.md` lapsed (2026-09-26): not acted on. Linear: no lesson-labelled WED issue (control: label proposal printed 31).

## CARDS: one open on Friday's tab: `general-c2c-pair-restart-damaged-file-1207`. Delivered marks owed for the ruled cards of 16:40 except the disk card, each when its artefact exists (services: the order is delivered, mark it; uninstall message: next round; wake pack: the lane; restart: the lane).

## GRANTS IN PLAY (grep these headings in `0_Brain/tasks/EXPIRING-GRANTS.md`)
"FRIDAY: continue building everything to get Claude to Claude (General) production ready" · "FRIDAY: work with the Windows PC to build CoAgent; install what it needs" · "a second, empty Windows account … for one test" · "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam.

## METHOD NOTES
- `note_entry.sh --stdin <<'EOF'`: the only tool call in its message; a receipt verb needs `--receipt <file written in the last 120 s>`.
- `chat_reply.sh --project WED "<text>"`: a count needs COUNT_SOURCE; only, nothing, never need CHAT_ALLOW_ABSENCE. No typed clock times; no reader or seat named as running before its launch output is read.
- `decision_queue.sh add --json < file`: a card that matches earlier rulings needs a PLAIN add first (it refuses and prints the matches), then the same JSON with `_override_prior` and a line in the BLUF.
- Hooks refuse: any `cd`; a bare word starting with `=`; a foreground `sleep`; `git pull --autostash`.
- Every order: drafter laid against the lane's brief and addenda; second reader BEFORE it goes; every path in a commission printed by `ls -d` first; a reader's "old text" is matched against the draft's real words (fix 5 of the services order did not match as quoted).
- PC orders: `friday/windows_wo_send.sh '<subject>' <body> [attachment]`, `WO_DRY=1` first.

## NOT READ by the 17:04 seat
INDEX.md, the scoreboard, the 12-06 note, the other seats' ledgers, EXPIRING-GRANTS past line 51, today's note before the 15:54 seat's entries, the lane briefs themselves (SERVICES, PC-UNINSTALL-GUARD), the WIZARD readiness file.
