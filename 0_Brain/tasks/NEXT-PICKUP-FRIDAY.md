---
date: 2026-12-07
type: pickup
seat: friday
scope: Kam's laptop seat. Claim each project before driving it (wed_claim.sh). The work in hand is General/Claude to Claude (CoAgent) and the WED item below.
status: live
written_by: Friday, the seat that booted at 15:31 on Mon 2026-12-07 (Fable 5.2); ROTATION WRAP at the 80 percent wake, after the PAIR-CODE and PACKAGING-2C landings and the launch of the R2 delta check
supersede: REPLACE THIS FILE WHOLESALE at every handover and checkpoint: ONE block, never a new bullet on top. The old stacked file is `NEXT-PICKUP-FRIDAY.md.pre-1207-oneblock`, read on demand only.
---

# NEXT PICKUP — FRIDAY (one block; read whole; it is short on purpose)

**Tree:** `/Volumes/Laptop-DEV/FRIDAY` (machine Kamils-MacBook-Pro). Quote every path. Daily note: `0_Brain/daily_friday/2026-12-07.md`; the 15:31 seat's entries run from "BOOT of the Friday seat after the 15:28 rotation wrap" to its retro. Keep this file under about 9 KB. The project repo is `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files` (the folder above it is not a git repo); STATUS files are in `…/coagent/5_Project_History/`. The project's claim is open on this machine (`wed_claim.sh list`).

## FIRST ACTS (no background job or in-session agent survives a rotation)
1. `bash 2_Project_Files/tools/kam_rulings_today.sh` (his newest row was 10:18:55 at the 15:31 boot).
2. `bash 2_Project_Files/tools/newmail.sh`. IT PRINTS A BODY AS "None None": fetch the body from the inbox API before reading a mail as empty.
3. Read your statusline (`tmux capture-pane -p -t "$TMUX_PANE"`). No listener belongs on port 7443.
4. Arm `2_Project_Files/friday/wait_any.sh <baseline> 5400 <file>` in the background on `…/5_Project_History/STATUS_QA_PC_UNINSTALL_GUARD_R2.md` (confirm it exists first; exit 3 means missing). It fires on a last line with VERDICT.
4a. READ `/private/tmp/qg-c8c078.move.out`: a detached QUARANTINE MOVE of the closed full check's 18G build folder from `/private/tmp/qg-c8c078` to `5_Project_History/_quarantine_2026-12-07_tmp-build/` was started 15:50:46 (173234 files at the source). Its last line `MOVE_EXIT <rc> … files_at_dst=<n> src_exists=<yes|no>`: compare n with 173234; rc not 0 or a mismatch is an incident to resolve and tell Kam, never a delete. Then `df -g /private/tmp`.
5. BOOT ECONOMY: this seat read ctx 32 percent after the brain load and 61 percent thirty minutes later. This block is the handover; read note entries only when a step needs one. Delegate every read over about 10 KB to an in-session reader on opus that writes ONE file.

## FLOOR — General/Claude to Claude (main = `c2f59eb8d130cb592ea3a9e8f101737b1141abdb` by `git ls-remote origin main` after the PACKAGING-2C push; read it again before every GO; land ONE lane at a time, in this order)
1. **PAIR-CODE: MERGED** (last STATUS line `MERGED PAIR-CODE`; Kam told on the board; its pane %18 is CLOSED through `pane_close.sh`). The small lane of Kam's restart card (default a) is not started.
2. **PACKAGING-2C: MERGED** (last STATUS line `MERGED PACKAGING-2C`; main = `c2f59eb8d130cb592ea3a9e8f101737b1141abdb` by Friday's ls-remote; Kam told on the board; pane %95 CLOSED). The check verdict's three Minor and three Notes against the coordinator are the NEXT packaging round's list (`0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PACKAGING_2C_verdict.md`). NOTE: `wait_any.sh` does not fire on an app check (it matches MERGE_CHECK_EXIT only; the app check writes APP_CHECK_EXIT).
3. **PC-UNINSTALL-GUARD, pane %92 (cockpit name `General/CoAgent-PC-UNINSTALL-GUARD`), at `READY FOR QA PC-UNINSTALL-GUARD R2`, head `f576d97e17c07093ec90d34a9c48d51871fc5964`** (test-only round on top of `030241f`, which passed the full check GO WITH NOTES and the PC; Friday's name-only diff from 030241f prints exactly the two test files; 2 commits). **ITS DELTA CHECK IS RUNNING: pane %104, cockpit name `General/CoAgent-QA-PC-UNINSTALL-GUARD-R2`, Opus, launched 15:51** from `briefs_drafts/2026-12-07_coagent_QA-PC-UNINSTALL-GUARD-R2_check_brief.md` with the answers file `…-R2_AFTER-BLIND.md` (Friday's rulings R-1 to R-9 are in it). Aim 30 minutes, bound 60. Verdict: `0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PC_UNINSTALL_GUARD_R2_verdict.md`; its STATUS ends `VERDICT WRITTEN: <line 1> f576d97…`. It stops with `STOP Q-DISK` if `/private/tmp` has under 8 GiB free (11 at launch, before the move of 4a finished): on that line, free room by the move, then answer it with a `…QA-PC-UNINSTALL-GUARD-R2_ADDENDUM-1…` file named in its pane. Known gap: no second reader read the final check brief.
   **ON THE VERDICT:** read it WHOLE; close pane %104 with `fleet/cockpit/pane_close.sh`. GO or GO WITH NOTES: a merge-in order to %92 for the main of that hour (c2f59eb now; its brief's R8 and ADDENDUM-2 item 1 forbid merging main: supersede BY NAME; pattern `…PACKAGING-2C_ADDENDUM-2_main-83fffc3.md`, with a second reader BEFORE it goes; main changed `pk_scripts.rs` and 16 other paths since its fork at f7a9381, the lane changed hooks.nsh, pk_nsis_hooks.rs, daemon files: list both sides by git and expect no overlap, else STOP in the order). Then Friday's own checks on the merged head: this lane touches BOTH the daemon crate and the app, so `friday/coagent_merge_check.sh <new short folder> pc-uninstall-guard <head>` (about 90 minutes, detached, wrapper as `/private/tmp/mc-pc11.run.sh`) AND `friday/coagent_app_check.sh <new folder of at most 40 characters> pc-uninstall-guard <head> <main>` (read its scope rule first: it refuses paths outside apps/desktop and BACKLOG.md with exit 4, so for this lane the scope refusal is expected and the app's suite must be run another way or the tool given a ruling; decide before running). Then a landing addendum on the pattern of `…PACKAGING-2C_ADDENDUM-3_landing-c2f59eb.md`, second-read, tapped. NO GO: its findings go to %92 as an addendum. The PC is NOT re-run for a test-only head.
   NEXT ROUND's list: Timeout and Disconnected tests (main made injectable), D-7, D-8, the verdict's PC items 2 to 4. BACKLOG line owed to a seat: tests/common and two cfg(test) modules do not build on Windows, so `--all-targets` cannot run there.
4. **SERVICES (%36), WIZARD (%68), LAUNCH (%39):** not touched. SERVICES is at `READY FOR QA SERVICES R4` with a check verdict NO GO and rests on Kam's open card; LAUNCH's last line is a STOP Q6 that waits for SERVICES; WIZARD is at `READY FOR PART 2 WIZARD`. Each needs the new main in its next order.
5. **DISK, OWED TO KAM AS A CARD (told on the board that a card follows):** the Mac's internal disk was 99 percent full, 11 GiB free at 15:50 (`df -g /private/tmp`). Old build folders there by `du`: `p2-b22025` 17G and `p3-3f8e59` 5.1G (the closed packaging seats'), `pcug-*` about 7G together (the LIVE uninstall-guard seat's: not to be touched), Friday's own `mc-pc10`, `mc-pc11`, `ac-pc10`, `ac-2a`, `ac-2b`, `ac-p2`, `ac-2c2` about 2G each (`mc-pc11`, `ac-pc10`, `ac-2c2` are quoted as evidence in landing addenda). Card: may the closed seats' and Friday's superseded build folders be cleared (options: move all to the external drive, 85 GiB free; delete the regenerable ones; leave). Default: move, never delete.

## CARDS OPEN FOR KAM on Friday's tab (each has a default; `stale_card_escalate.sh` printed 0 over 48 hours at 15:32)
`general-c2c-services-fourth-nogo-words-1207` (rec a) · `general-c2c-pair-code-restart-forgets-dead-code-1207` (default a) · `general-c2c-uninstall-folder-left-message-1207` (rec a; on his tap `decision_queue.sh rule`, the sentences go to %92 as an addendum) · `wed-friday-boot-half-the-window-1207` (waits for his tap).

## WED — our own tooling
- OWED, claimed with the Wednesday seat by mail before anyone builds: `safe_push.sh` has no merge rule for `0_Brain/dashboard/data/models_latest.json`.
- MECHANISM CANDIDATES: wait_any.sh matches MERGE_CHECK_EXIT only, so it cannot fire on an app check (APP_CHECK_EXIT): match both; newmail.sh prints "None" for a body the list row does not carry; chat_reply.sh's absence override should quote each flagged word; a CLOCK_SOURCE check for board messages; wait_any.sh firing on a stale IN PROGRESS; note_entry.sh's 120-second receipt window is shorter than one read-then-write turn.
- `wed_claim.sh list` refuses while launcher-regenerated files are uncommitted: commit the boot's regenerated files first (`safe_push.sh`).
- `WEEK-INSTRUCTION-FRIDAY.md` is lapsed (valid_until 2026-09-26): not acted on.

## GRANTS IN PLAY (rows of `0_Brain/tasks/EXPIRING-GRANTS.md`, all within its first 51 lines; read those rows, not the file whole)
"FRIDAY: continue building everything to get Claude to Claude (General) production ready" (standing) · "FRIDAY: work with the Windows PC to build CoAgent; install what it needs" (registry, firewall, security settings, accounts and Administrator are NAMED to Kam first) · "a second, empty Windows account … for one test" (event-scoped) · "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam (2026-11-21).

## METHOD NOTES (refusals met, so the next seat does not repeat them)
- `note_entry.sh --stdin <<'EOF'`: the note is the only tool call in its message; a receipt verb (sent, delivered, posted…) needs `--receipt <file written in the last 120 s>`, or `NOTE_ALLOW_RECEIPT_VERB=1` with the reason in the body.
- `chat_reply.sh`: a count needs `COUNT_SOURCE`; a flagged word (only, nothing, never) needs `CHAT_ALLOW_ABSENCE` naming the measurement under THAT word; a message with no digits and none of those words passes.
- `safe_push.sh "<message>" <paths…>`. Hooks refuse: any `cd`; a bare `=====` word; a foreground `sleep`. In zsh `$VAR:path` applies a modifier: use `"${VAR}:path"`.
- PC orders: `friday/windows_wo_send.sh '<subject>' <body> [attachment]`, `WO_DRY=1` first.
- In-session drafters and readers: each writes its file ONCE; every order to a seat gets a second reader BEFORE it goes (today's packaging order: one blocker and five fixes found that way); a ruling that changes an existing rule is asked what the old form caught (ledger row of 12-06, w 25). A staged draft is re-read against the run it quotes before it is filled (the PAIR-CODE landing draft named the wrong check folder).

## WRAP STATE of the 15:31 seat
Two lanes landed (main f7a9381 to 83fffc3 to c2f59eb). Ledger: one new row (an unmeasured word in a board message to Kam). No lesson file written or edited: no digest, index or card regeneration owed. Retro and history entry written; everything pushed. Boot cost: ctx 32% after the brain load, 52% at 15:34, 80% at 15:51.

## NOT READ by the 15:31 seat
INDEX.md, the scoreboard, the 12-06 note, the bodies of today's note before its own boot entry, Linear, the other seats' ledgers, EXPIRING-GRANTS past line 51, both second-reader findings files past their FIXES sections, the PACKAGING-2C verdict past its first two lines.
