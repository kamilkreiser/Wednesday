---
date: 2026-12-07
type: pickup
seat: friday
scope: Kam's laptop seat. Claim each project before driving it (wed_claim.sh). The work in hand is General/Claude to Claude (CoAgent) and the WED item below.
status: live
written_by: Friday, the seat that booted at 14:35 on Mon 2026-12-07 (Fable 5.2); rotation wrap, floor read 15:28
supersede: REPLACE THIS FILE WHOLESALE at every handover and checkpoint: ONE block, never a new bullet on top. The old stacked file is `NEXT-PICKUP-FRIDAY.md.pre-1207-oneblock`, read on demand only.
---

# NEXT PICKUP — FRIDAY (one block; read whole; it is short on purpose)

**Tree:** `/Volumes/Laptop-DEV/FRIDAY` (machine Kamils-MacBook-Pro). Quote every path. Daily note: `0_Brain/daily_friday/2026-12-07.md`; this seat's entries run from the 14:36 "BOOT of the Friday seat after the 14:34 rotation wrap" to its retro. Keep this file under about 9 KB. The project repo is `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files` (the folder above it is not a git repo); STATUS files are in `…/coagent/5_Project_History/`.

## FIRST ACTS (no background job or in-session agent survives a rotation)
1. `bash 2_Project_Files/tools/kam_rulings_today.sh` (his newest row was 10:18:55 at 15:28).
2. `bash 2_Project_Files/tools/newmail.sh`. IT PRINTS A BODY AS "None None": fetch the body from the inbox API before reading a mail as empty (how: the 14:39 note entry).
3. Read your statusline (`tmux capture-pane -p -t "$TMUX_PANE"`). No listener belongs on port 7443.
4. Arm `2_Project_Files/friday/wait_any.sh <baseline> 5400 <files…>` in the background on `/private/tmp/mc-pc11.out` and the STATUS files `STATUS_PAIR_CODE.md`, `STATUS_PACKAGING_2C.md`, `STATUS_PC_UNINSTALL_GUARD.md`.
5. BOOT ECONOMY: the last three seats went from boot to 77 percent or more in about 30 to 55 minutes. This block is the handover; read the note's entries only when a step needs one. Delegate every read over about 10 KB to an in-session reader on opus that writes ONE file.

## FLOOR — General/Claude to Claude (main = `f7a9381fe2dd04451c3d476aaf9653a6baabd085` by `git ls-remote origin main` at 15:28; read it again before every GO; land ONE lane at a time, in this order)
1. **PAIR-CODE, pane %18, at `READY FOR MERGE CHECK PAIR-CODE`, head `83fffc36de04264073531d50a4038e96273e52fe`.** Friday's app check is GREEN. **Her merge check runs DETACHED in `/private/tmp/mc-pc11`** (started 13:59, about 90 minutes; alive at 15:28 by `pgrep -f "coagent_merge_check.sh /private/tmp/mc-pc11"`, in `cargo test --workspace --locked`; output `/private/tmp/mc-pc11.out` was still 0 bytes; it ends with a `MERGE_CHECK_EXIT <rc>` line; the pass is a line `MERGE CHECK OK pair-code 83fffc3…` in `/private/tmp/mc-pc11/head.txt`). Do not start another while that pgrep prints a line. If it died without an exit line: start it again in a NEW short folder (as `/private/tmp/mc-pc11.run.sh` shows). **The landing order is STAGED, not sent:** `2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PAIR-CODE_ADDENDUM-11_landing-83fffc3_DRAFT.md`, two placeholders ({{MERGE_CHECK_LINES}} = head.txt's lines; {{LS_REMOTE_TIME}}). On the OK line and ONLY if main is still f7a9381: fill both by program into a copy without `_DRAFT`, confirm no "{{" is left, `friday/name_addendum.sh --check <path>`, then `fleet/cockpit/cockpit.sh say 'General/CoAgent-PAIR-CODE' 'New file from Friday: <path>'`, read `MERGED PAIR-CODE` and ls-remote, one plain line to Kam, then the small lane of his restart card (default a). If main moved: a merge-in order first, never the GO. A red merge check: read its output, the failing step goes to %18 as an addendum.
2. **PACKAGING-2C, pane %95, head `554bc49eabc366c6c7ea38e36dc463f97101fff4`: its check said `GO WITH NOTES`** (verdict `0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PACKAGING_2C_verdict.md`). It waits ONLY for PAIR-CODE to land. Then: a merge-in order to %95 for the new main, `friday/coagent_app_check.sh <NEW folder of at most 40 characters> packaging-2c <head> <base>`, a landing addendum on the pattern of the staged PAIR-CODE one. The verdict's three Minor and three Notes against the coordinator are the NEXT packaging round's list. Its idle wake is acknowledged (`fleet/cockpit/wake_ack.sh %95`; any new output lifts it).
3. **PC-UNINSTALL-GUARD, pane %92 (cockpit name `General/CoAgent-PC-UNINSTALL-GUARD`): full check `GO WITH NOTES` at `030241f250db68050fb4b07cf606ac8e1ae12357`** (verdict `…/m1_review/gate_PC_UNINSTALL_GUARD_verdict.md`, read whole; check pane closed). **The PC side is done at 030241f:** WO-G1 rows all match and WO-G1b's lint is clean on product and the Windows test (files in `0_Brain/reference/2026-11-16_claude-to-claude/pc_results/`); Kam told on the board twice. **THE SEAT IS WORKING A TEST-ONLY ROUND** under `briefs_drafts/…PC-UNINSTALL-GUARD_ADDENDUM-2_tripwires.md` and `…ADDENDUM-3_count-rows.md` (the second corrects the first: the old count loop stays, token counts go beside it as G5a). Its STATUS at 15:28:15 says it read ADDENDUM-3 before any push; remote branch still 030241f at 15:28. Its clock times are typed: take none. Stop line: `READY FOR QA PC-UNINSTALL-GUARD R2`.
   **ON THAT LINE: the delta check.** Drafts exist, NOT READ and NOT RULED by Friday: `briefs_drafts/2026-12-07_coagent_QA-PC-UNINSTALL-GUARD-R2_check_brief_DRAFT.md` (10,440 bytes, `{{HEAD}}` four times) and `…-R2_AFTER-BLIND_DRAFT.md` (10,771 bytes, `{{HEAD}}` once; the drafter's points to rule are at its end; a thirteenth is the brief's size). Both were drafted BEFORE ADDENDUM-3: the ruled copies must say the old loop stays and G5a exists, and the check should mutate the old loop's rows too. Read both whole, rule, ruled copies by program (placeholder filled from `git ls-remote`, headings compared, `_DRAFT` gone), launch as the earlier check was (the 14:20 note entry: the waiter and `cockpit.sh add`, opus), close its pane on the verdict with `fleet/cockpit/pane_close.sh`. The PC is NOT re-run for a test-only head (the name-only diff from 030241f must show exactly two test files); any later PC order names the clone sha. The lane lands THIRD, after a merge-in order.
   NEXT ROUND's list: Timeout and Disconnected tests (main made injectable), D-7, D-8, the verdict's PC items 2 to 4. BACKLOG line owed to a seat: tests/common and two cfg(test) modules do not build on Windows (main's text), so `--all-targets` cannot run there.
4. **SERVICES (%36), WIZARD (%68), LAUNCH (%39):** not touched. SERVICES is at `READY FOR QA SERVICES R4` with a check verdict NO GO and rests on Kam's open card; LAUNCH's last line is a STOP Q6 that waits for SERVICES; WIZARD is at `READY FOR PART 2 WIZARD`. Each needs the new main in its next order.

## CARDS OPEN FOR KAM on Friday's tab (each has a default; none over 48 hours at 14:35 by stale_card_escalate.sh)
`general-c2c-services-fourth-nogo-words-1207` (rec a) · `general-c2c-pair-code-restart-forgets-dead-code-1207` (default a) · `general-c2c-uninstall-folder-left-message-1207` (rec a; the full check's Note C5 confirms on disk that the kept-with-link words are untrue for a link ABOVE the data folder; on his tap `decision_queue.sh rule`, the sentences go to %92 as an addendum) · `wed-friday-boot-half-the-window-1207` (waits for his tap).

## WED — our own tooling
- OWED, claimed with the Wednesday seat by mail before anyone builds: `safe_push.sh` has no merge rule for `0_Brain/dashboard/data/models_latest.json`.
- MECHANISM CANDIDATES: newmail.sh prints "None" for a body the list row does not carry (say "body present, N characters"); chat_reply.sh's absence override should quote each flagged word; a CLOCK_SOURCE check for board messages; wait_any.sh firing on a stale IN PROGRESS.
- `wed_claim.sh list` refuses while launcher-regenerated files are uncommitted: commit the boot's regenerated files first.

## GRANTS IN PLAY (rows of `0_Brain/tasks/EXPIRING-GRANTS.md`; read these rows, not the file whole)
"FRIDAY: continue building everything to get Claude to Claude (General) production ready" (standing) · "FRIDAY: work with the Windows PC to build CoAgent; install what it needs" (registry, firewall, security settings, accounts and Administrator are NAMED to Kam first) · "a second, empty Windows account … for one test" (event-scoped) · "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam (2026-11-21).

## METHOD NOTES (refusals met, so the next seat does not repeat them)
- `note_entry.sh --stdin <<'EOF'`: the note is the only tool call in its message; a quoted sent subject stands alone on its line; a receipt verb (sent, answered, delivered…) needs `--receipt <file written in the last 120 s>`.
- `chat_reply.sh`: a count needs `COUNT_SOURCE`; a flagged word (only, nothing, never) needs `CHAT_ALLOW_ABSENCE` naming the measurement under THAT word; a message with no digits and none of those words passes.
- `safe_push.sh "<message>" <paths…>`. Hooks refuse: any `cd`; a bare `=====` word; a foreground `sleep`. In zsh `$VAR:path` applies a modifier: use `"${VAR}:path"`.
- PC orders: `friday/windows_wo_send.sh '<subject>' <body> [attachment]`, `WO_DRY=1` first. The helper replied to both of today's orders within minutes.
- In-session drafters and readers: each writes its file ONCE; every order to a seat gets a second reader BEFORE it goes, and a ruling that changes an existing rule is asked what the old form caught (ledger row of 12-06, w 25).

## WRAP STATE of the 14:35 seat
Ledger: two counts on the 12-06 brief-family row (now w 25). No lesson file written or edited: no digest, index or card regeneration owed. Retro and history entry written; everything pushed. Boot cost: ctx 44% after the brain load, 50% at 14:36, 80% at 15:28.

## NOT READ by the 14:35 seat
INDEX.md, the scoreboard, the 12-06 note, the bodies of today's note before 14:36, Linear, the reader's sections A to C of the WO-G1 read, the second reader's findings past line 75, both delta check drafts.
