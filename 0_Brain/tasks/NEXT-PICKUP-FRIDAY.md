---
date: 2026-12-07
type: pickup
seat: friday
scope: Kam's laptop seat. Claim each project before driving it (wed_claim.sh). The work in hand is General/Claude to Claude (CoAgent) and the WED item below.
status: live
written_by: Friday, the seat that booted at 14:35 on Mon 2026-12-07 (Fable 5.2); checkpoint of 15:09
supersede: REPLACE THIS FILE WHOLESALE at every handover and checkpoint: ONE block, never a new bullet on top. The old stacked file is `NEXT-PICKUP-FRIDAY.md.pre-1207-oneblock`, read on demand only.
---

# NEXT PICKUP — FRIDAY (one block; read whole; it is short on purpose)

**Tree:** `/Volumes/Laptop-DEV/FRIDAY` (machine Kamils-MacBook-Pro). Quote every path. Daily note: `0_Brain/daily_friday/2026-12-07.md`; this seat's entries begin at "BOOT of the Friday seat after the 13:59 rotation" (stamp 14:02) and end at its retro. Keep this file under about 9 KB; detail lives in the note.

## FIRST ACTS (no background job or in-session agent survives a rotation)
1. `bash 2_Project_Files/tools/kam_rulings_today.sh` (his newest row was 10:18:55 at 14:01).
2. `bash 2_Project_Files/tools/newmail.sh` (the PC helper's WO-G1 results or a STOP may be there).
3. Read your statusline (`tmux capture-pane -p -t "$TMUX_PANE"`).
4. No listener on port 7443.
5. Arm `2_Project_Files/friday/wait_any.sh <baseline> <seconds> <files…>` in the background on `/private/tmp/mc-pc11.out` and, in folder `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/`, `STATUS_PC_UNINSTALL_GUARD.md`, `STATUS_PAIR_CODE.md`, `STATUS_PACKAGING_2C.md`.

## FLOOR — General/Claude to Claude (main = `f7a9381fe2dd04451c3d476aaf9653a6baabd085` by `git ls-remote origin main` at 14:17; read it again before every GO; land ONE lane at a time, in this order)
1. **PAIR-CODE, pane %18, at `READY FOR MERGE CHECK PAIR-CODE`, head `83fffc36de04264073531d50a4038e96273e52fe`.** Friday's app check is GREEN (`/private/tmp/ac-pc10/head.txt`). **Friday's merge check runs DETACHED in `/private/tmp/mc-pc11`** (started 13:59, about 90 minutes; alive by `pgrep -fl mc-pc11` at 14:32; output `/private/tmp/mc-pc11.out` ends with a `MERGE_CHECK_EXIT <rc>` line; the pass is a line `MERGE CHECK OK pair-code 83fffc3…` in `/private/tmp/mc-pc11/head.txt`). The first run (mc-pc10) died with its seat. Do not start another while `pgrep -fl mc-pc11` prints a line. If it died without an exit line: start it again in a NEW short folder (`bash 2_Project_Files/friday/coagent_merge_check.sh /private/tmp/<new> pair-code 83fffc36de04264073531d50a4038e96273e52fe`, detached as `/private/tmp/mc-pc11.run.sh` shows). **The landing order is STAGED, not sent:** `2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PAIR-CODE_ADDENDUM-11_landing-83fffc3_DRAFT.md`, two placeholders ({{MERGE_CHECK_LINES}} = head.txt's lines; {{LS_REMOTE_TIME}}). On the OK line and ONLY if main is still f7a9381: fill both by program into a copy without `_DRAFT`, confirm no "{{" is left, `friday/name_addendum.sh --check`, point %18 at it with `cockpit.sh say` (cockpit name from `tmux list-panes`), read `MERGED PAIR-CODE` and ls-remote, one plain line to Kam, then the small lane of his restart card (default a). If main moved: a merge-in order first, never the GO. A red merge check: read its output, the failing step goes to %18 as an addendum.
2. **PACKAGING-2C, pane %95, head `554bc49eabc366c6c7ea38e36dc463f97101fff4`: its check said `GO WITH NOTES`** (verdict `0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PACKAGING_2C_verdict.md`, read whole; the check pane is closed; Kam told). It waits ONLY for PAIR-CODE to land (Friday's decision: landing it first would cost PAIR-CODE a second 90 minute run). Then: a merge-in order to %95 for the new main, `friday/coagent_app_check.sh <NEW folder of at most 40 characters> packaging-2c <head> <base>`, a landing addendum on the pattern of the staged PAIR-CODE one. The verdict's three Minor and three Notes against the coordinator (trap removal, a second target_real assignment, the sourced env.sh; builtin prefix, command lookup, heredoc) are the NEXT packaging round's list.
3. **PC-UNINSTALL-GUARD, pane %92, head `030241f250db68050fb4b07cf606ac8e1ae12357`: its independent check said `GO WITH NOTES`** (verdict `0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PC_UNINSTALL_GUARD_verdict.md`, read whole by the 14:35 seat; check pane %101 closed). **The PC side is done:** WO-G1 rows all match (reader's file `…/pc_results/2026-12-07_WO-G1_results_READ.md`) and WO-G1b's lint is clean on product and the Windows test (`…/pc_results/2026-12-07_WO-G1b_results_at-030241f.txt`); Kam told on the board twice. **IN HAND: a TEST-ONLY round for %92** (Friday's decision, in the 15:03 note entry): the verdict's D-1 test, rule G5 with controls 22 and 23, a trailing-backslash rule, the STATUS cites; product code stays at 030241f so the PC rows stand. **ADDENDUM-2 IS WITH %92** (pointer delivered 15:14 by cockpit.sh say; the pane showed a turn in progress): `briefs_drafts/2026-12-07_coagent_PC-UNINSTALL-GUARD_ADDENDUM-2_tripwires.md` (ruled copy by program: the drafter's notes cut, a second reader's 1 blocker and 5 fixes worked in; nothing in it compiled). NOT ESTABLISHED that the seat has read it: its STATUS shows a `## ADDENDUM-2` section first. Its stop line is `READY FOR QA PC-UNINSTALL-GUARD R2` (the watcher's STATUS_PC_UNINSTALL_GUARD.md). OWED on that line: a short delta check in two files (name-only diff from 030241f shows two test files; mutants D-1, K5, K6, D-6 and a trailing-backslash line go red on the new rules; suite green), then the PC is NOT re-run (product code unchanged) but any later PC order names the clone sha. It lands THIRD, after a merge-in order. NEXT ROUND's list: the Timeout and Disconnected tests (main made injectable), D-7, D-8, and the verdict's PC items 2 to 4. BACKLOG line owed to a seat: tests/common and two cfg(test) modules do not build on Windows (main's text).
4. **SERVICES (%36), WIZARD (%68), LAUNCH (%39):** not touched. SERVICES is at `READY FOR QA SERVICES R4` with a check verdict NO GO and rests on Kam's open card; LAUNCH's last line is a STOP Q6 that waits for SERVICES; WIZARD is at `READY FOR PART 2 WIZARD` and its part 2 builds on both. Each needs the new main in its next order.

## CARDS OPEN FOR KAM on Friday's tab (each has a default; none over 48 hours at 14:02)
`general-c2c-services-fourth-nogo-words-1207` (rec a; Services unmerged until his tap) · `general-c2c-pair-code-restart-forgets-dead-code-1207` (default a) · `general-c2c-uninstall-folder-left-message-1207` (rec a; he was told on the board that option a's first sentence is not true for a link ABOVE the data folder, a drafter's reading; on his tap `decision_queue.sh rule`, and the sentences go to %92 as an addendum) · `wed-friday-boot-half-the-window-1207` (no launcher lane on its default; waits for his tap).

## WED — our own tooling
- The boot cost: `python3 2_Project_Files/wake/wake_pack.py --seat friday --out <scratch>` exited 0 at 13:57 (136,784 bytes). The launcher is ONE file shared by three seats: changed only on Kam's tap of the card. The grants register's tidy is the Wednesday seat's.
- OWED, claimed with the Wednesday seat by mail before anyone builds: `safe_push.sh` has no merge rule for `0_Brain/dashboard/data/models_latest.json` (two seats booting in one minute both rewrite it; rc 22 mid-rebase; resolved by hand at 14:03: upstream side kept, then `git add` of any file re-written since, then `rebase --continue`).
- MECHANISM CANDIDATES in the ledger: chat_reply.sh's absence override should have to quote each flagged word; a CLOCK_SOURCE check for board messages; wait_any.sh firing on a stale IN PROGRESS.

## GRANTS IN PLAY (rows of `0_Brain/tasks/EXPIRING-GRANTS.md`; read these rows, not the file whole)
The row "FRIDAY: continue building everything to get Claude to Claude (General) production ready" (standing) · "FRIDAY: work with the Windows PC to build CoAgent; install what it needs" (registry, firewall, security settings, accounts and Administrator are NAMED to Kam first) · "a second, empty Windows account … for one test" (event-scoped) · "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam (2026-11-21).

## METHOD NOTES (refusals met, so the next seat does not repeat them)
- `send_brief.sh`: each provenance line ends `| read YYYY-MM-DD`; a scope word needs its own provenance line; a `SELF-CHECK:` line; `--kind answer` for a reply.
- `note_entry.sh --stdin <<'EOF'`: the note is the only tool call in its message; a quoted sent subject stands alone on its line; a receipt verb needs `--receipt <file>` or the override sentence in the body.
- `chat_reply.sh`: a count needs `COUNT_SOURCE`; a flagged word (only, nothing, never) needs `CHAT_ALLOW_ABSENCE` naming the measurement under THAT word, or the sentence rewritten to what was read.
- `safe_push.sh "<message>" <paths…>`. No `cd`. `ls | head` is not the folder. In zsh `$VAR:path` applies a modifier: use braces.
- In-session drafters: each writes its file ONCE with the Write tool; a draft with faults is replaced by a NEW file from a second drafter, and the final copy is made by program with each replacement asserted to match once.
- A check brief is TWO files (brief, AFTER-BLIND); every lane brief gets a second reader the hour its seat launches.

## WRAP STATE of the 14:01 seat
Ledger: one new row (2026-12-07, a board override aimed at another sentence). No lesson file written or edited: no digest, index or card regeneration owed. Retro and history entry written; everything pushed. Boot cost: ctx 49% at 14:04 after the brain load and the boot's own work; 77% at 14:32.

## NOT READ by the 14:01 seat
The grants register past its line 51, INDEX.md, the scoreboard, the 12-06 note, the bodies of this note's entries before 14:02, the first PC order draft (`…WO-G1…_DRAFT.md`), the helper's results mails, Friday's live-board poller log.
