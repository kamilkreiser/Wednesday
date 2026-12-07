---
date: 2026-12-07
type: pickup
seat: friday
scope: Kam's laptop seat. Claim each project before driving it (wed_claim.sh). The work in hand is General/Claude to Claude (CoAgent) and the WED item below.
status: live
written_by: Friday, the seat that booted at 15:31 on Mon 2026-12-07 (Fable 5.2); checkpoint after the PAIR-CODE landing, statusline ctx 61 percent
supersede: REPLACE THIS FILE WHOLESALE at every handover and checkpoint: ONE block, never a new bullet on top. The old stacked file is `NEXT-PICKUP-FRIDAY.md.pre-1207-oneblock`, read on demand only.
---

# NEXT PICKUP — FRIDAY (one block; read whole; it is short on purpose)

**Tree:** `/Volumes/Laptop-DEV/FRIDAY` (machine Kamils-MacBook-Pro). Quote every path. Daily note: `0_Brain/daily_friday/2026-12-07.md`; this seat's entries run from "BOOT of the Friday seat after the 15:28 rotation wrap" onward. Keep this file under about 9 KB. The project repo is `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files` (the folder above it is not a git repo); STATUS files are in `…/coagent/5_Project_History/`. The project's claim is open on this machine (`wed_claim.sh list`).

## FIRST ACTS (no background job or in-session agent survives a rotation)
1. `bash 2_Project_Files/tools/kam_rulings_today.sh` (his newest row was 10:18:55 at the 15:31 boot).
2. `bash 2_Project_Files/tools/newmail.sh`. IT PRINTS A BODY AS "None None": fetch the body from the inbox API before reading a mail as empty.
3. Read your statusline (`tmux capture-pane -p -t "$TMUX_PANE"`). No listener belongs on port 7443.
4. Arm `2_Project_Files/friday/wait_any.sh <baseline> 5400 <files…>` in the background on `STATUS_PACKAGING_2C.md` and `STATUS_PC_UNINSTALL_GUARD.md` (and on any check output file ending `.out` that is running).
5. BOOT ECONOMY: this seat read ctx 32 percent after the brain load and 61 percent thirty minutes later. This block is the handover; read note entries only when a step needs one. Delegate every read over about 10 KB to an in-session reader on opus that writes ONE file.

## FLOOR — General/Claude to Claude (main = `83fffc36de04264073531d50a4038e96273e52fe` by `git ls-remote origin main` after the PAIR-CODE push; read it again before every GO; land ONE lane at a time, in this order)
1. **PAIR-CODE: MERGED** (last STATUS line `MERGED PAIR-CODE`; Kam told on the board; its pane %18 is CLOSED through `pane_close.sh`). The small lane of Kam's restart card (default a) is not started.
2. **PACKAGING-2C, pane %95, at `READY FOR MERGE CHECK PACKAGING-2C`, head `c2f59eb8d130cb592ea3a9e8f101737b1141abdb`** (main merged in; parents 554bc49 and 83fffc3; the name-only diff from main is its one test file). Friday's app check is GREEN: `/private/tmp/ac-2c2/head.txt` ends `APP CHECK OK packaging-2c c2f59eb…` (26 ok lines, 0 failed, four licence runs exit 0; the logs were read for real compile lines). **The landing order is DRAFTED, not sent:** `2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PACKAGING-2C_ADDENDUM-3_landing-c2f59eb_DRAFT.md`, two placeholders ({{APP_CHECK_LINES}} = head.txt's lines; {{LS_REMOTE_TIME}}). A second reader's findings go beside it as `…ADDENDUM-3_second-reader_findings.md` (an in-session agent: if that file is missing, commission the read again). Then, ONLY if main is still 83fffc3: apply the findings, fill both by program into a copy without `_DRAFT` (how: the note entry on the PAIR-CODE landing), confirm no "{{" is left, `friday/name_addendum.sh --check <path>`, `fleet/cockpit/cockpit.sh say 'General/CoAgent-PACKAGING-2C' 'New file from Friday: <path>'`, read `MERGED PACKAGING-2C` and ls-remote, one plain line to Kam, close the pane. If main moved: a merge-in order first. The verdict's three Minor and three Notes against the coordinator are the NEXT packaging round's list. NOTE: `wait_any.sh` does not fire on an app check (it matches MERGE_CHECK_EXIT only; the app check writes APP_CHECK_EXIT).
3. **PC-UNINSTALL-GUARD, pane %92 (cockpit name `General/CoAgent-PC-UNINSTALL-GUARD`): full check `GO WITH NOTES` at `030241f250db68050fb4b07cf606ac8e1ae12357`; the PC side is done at that head.** The seat is on a TEST-ONLY round under `…ADDENDUM-2_tripwires.md` and `…ADDENDUM-3_count-rows.md`; remote branch still 030241f at 15:40. Stop line: `READY FOR QA PC-UNINSTALL-GUARD R2`.
   **ON THAT LINE: the delta check.** RULED TEMPLATES exist, written by an in-session drafter with Friday's rulings and READ WHOLE by Friday (one sentence of hers added: a main that differs from BASE is no STOP): `briefs_drafts/2026-12-07_coagent_QA-PC-UNINSTALL-GUARD-R2_check_brief_RULED-TEMPLATE.md` (`{{HEAD}}` four times) and `…-R2_AFTER-BLIND_RULED-TEMPLATE.md` (`{{HEAD}}` once). They already carry ADDENDUM-3 (section C on the count loop, mutants M6 and M7, ratings R-6 to R-9). Make the final copies by program (placeholder from `git ls-remote`, headings compared, names without `_RULED-TEMPLATE`: the brief names its answers file as `…-R2_AFTER-BLIND.md`); launch as the earlier check was (the 14:20 note entry: the waiter and `cockpit.sh add`, opus); close its pane on the verdict. The PC is NOT re-run for a test-only head (the name-only diff from 030241f must show exactly two test files). The lane lands THIRD, after a merge-in order for the main of that hour (its brief's R8 forbids merging main: supersede by name).
   NEXT ROUND's list: Timeout and Disconnected tests (main made injectable), D-7, D-8, the verdict's PC items 2 to 4. BACKLOG line owed to a seat: tests/common and two cfg(test) modules do not build on Windows, so `--all-targets` cannot run there.
4. **SERVICES (%36), WIZARD (%68), LAUNCH (%39):** not touched. SERVICES is at `READY FOR QA SERVICES R4` with a check verdict NO GO and rests on Kam's open card; LAUNCH's last line is a STOP Q6 that waits for SERVICES; WIZARD is at `READY FOR PART 2 WIZARD`. Each needs the new main in its next order.
5. **DISK:** the volume under `/private/tmp` had 13 GiB free at 15:40 (lane floor 8). Friday's own old check folders there are about 2 GiB each (`mc-pc10`, `mc-pc11`, `ac-pc10`, older `ac-*`); `mc-pc11` and `ac-pc10` are quoted as evidence in the PAIR-CODE landing addendum. If a floor is near, card Kam or move the oldest of Friday's OWN folders; never another seat's.

## CARDS OPEN FOR KAM on Friday's tab (each has a default; `stale_card_escalate.sh` printed 0 over 48 hours at 15:32)
`general-c2c-services-fourth-nogo-words-1207` (rec a) · `general-c2c-pair-code-restart-forgets-dead-code-1207` (default a) · `general-c2c-uninstall-folder-left-message-1207` (rec a; on his tap `decision_queue.sh rule`, the sentences go to %92 as an addendum) · `wed-friday-boot-half-the-window-1207` (waits for his tap).

## WED — our own tooling
- OWED, claimed with the Wednesday seat by mail before anyone builds: `safe_push.sh` has no merge rule for `0_Brain/dashboard/data/models_latest.json`.
- MECHANISM CANDIDATES: newmail.sh prints "None" for a body the list row does not carry; chat_reply.sh's absence override should quote each flagged word; a CLOCK_SOURCE check for board messages; wait_any.sh firing on a stale IN PROGRESS; note_entry.sh's 120-second receipt window is shorter than one read-then-write turn.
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

## NOT READ by the 15:31 seat
INDEX.md, the scoreboard, the 12-06 note, the bodies of today's note before its own boot entry, Linear, the other seats' ledgers, EXPIRING-GRANTS past line 51, the packaging order's findings file past its FIXES section.
