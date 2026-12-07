---
date: 2026-12-07
type: pickup
seat: friday
scope: Kam's laptop seat. Claim each project before driving it (wed_claim.sh). The work in hand is General/Claude to Claude (CoAgent) and the WED item below.
status: live
written_by: Friday, the seat that booted at 13:42 on Mon 2026-12-07 (Fable 5.2)
supersede: REPLACE THIS FILE WHOLESALE at every handover and checkpoint: ONE block, never a new bullet on top. The previous file (110,215 bytes of stacked bullets) is `NEXT-PICKUP-FRIDAY.md.pre-1207-oneblock`, read on demand only.
---

# NEXT PICKUP — FRIDAY (one block; read whole; it is short on purpose)

**Tree:** `/Volumes/Laptop-DEV/FRIDAY` (machine Kamils-MacBook-Pro). Quote every path. Daily note: `0_Brain/daily_friday/2026-12-07.md`; this seat's entries begin at "BOOT of the Friday seat after the rotation (launcher boot; clock read by `date` at the first tool call: 13:42".

**WHY ONE BLOCK (Friday's decision, 2026-12-07, told to Kam on the board):** this file had grown to 105 KB and with the rules card and the grants register cost 41% of the window at boot; six seats in two hours. Keep this file under about 9 KB. Detail lives in the note; this file points at it. When the wake pack comes (WED below) this block moves to `tasks/STATE-friday.md` through `2_Project_Files/wake/handover.sh`.

## FIRST ACTS (no background job or in-session agent survives a rotation)
1. `bash 2_Project_Files/tools/kam_rulings_today.sh` (his newest row was 10:18:55 at 13:42).
2. `bash 2_Project_Files/tools/newmail.sh`.
3. Read your statusline (`tmux capture-pane -p -t "$TMUX_PANE"`).
4. No listener on port 7443 (a work order's control needs it absent; ledger 2026-12-07).
5. Arm `2_Project_Files/friday/wait_any.sh` in the background on the STATUS files named below (folder `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/`).

## FLOOR — General/Claude to Claude (main = `f7a9381fe2dd04451c3d476aaf9653a6baabd085` by `git ls-remote origin main` at 13:49; read it again before every GO; land ONE lane at a time)
- **PAIR-CODE, pane %18, at `READY FOR MERGE CHECK PAIR-CODE`, head `83fffc36de04264073531d50a4038e96273e52fe`.** Its STATUS sections ADDENDUM-8, 9, 10 are read. Friday's app check is GREEN (`/private/tmp/ac-pc10/head.txt`). **Friday's merge check was started at 13:43 in `/private/tmp/mc-pc10` as a background job of the 13:42 seat (about 90 minutes).** Read `/private/tmp/mc-pc10/head.txt` and `/private/tmp/mc-pc10.out`: the line `MERGE CHECK OK pair-code 83fffc3…` is the pass. If that line is absent and `pgrep -fl coagent_merge_check` prints nothing, the run died with the seat: start it again in a NEW short folder (`bash 2_Project_Files/friday/coagent_merge_check.sh /private/tmp/<new> pair-code 83fffc36de04264073531d50a4038e96273e52fe`, background) and say so in the note. **A SECOND RUN, DETACHED, SURVIVES THE ROTATION: `/private/tmp/mc-pc11` (started 13:59 by its own head.txt stamp, script `/private/tmp/mc-pc11.run.sh` under nohup in its own session, tty `??` by `ps`; output `/private/tmp/mc-pc11.out`, which ends with a `MERGE_CHECK_EXIT <rc>` line; pass = `MERGE CHECK OK` in `/private/tmp/mc-pc11/head.txt`). Read this one FIRST; arm wait_any on `/private/tmp/mc-pc11.out`; the tool header says about 90 minutes. Either run's OK line on this exact sha is the pass; do not start a third while `pgrep -fl mc-pc11` prints a line.** **The landing order is STAGED, not sent:** `2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PAIR-CODE_ADDENDUM-11_landing-83fffc3_DRAFT.md`, two placeholders ({{MERGE_CHECK_LINES}} = head.txt's lines; {{LS_REMOTE_TIME}}). On the OK line and ONLY if main is still f7a9381: fill both by program into a copy without `_DRAFT`, confirm no "{{" is left, `friday/name_addendum.sh --check`, point %18 at it with `cockpit.sh say` (cockpit name from `tmux list-panes`), read `MERGED PAIR-CODE` and ls-remote, one plain line to Kam, then the small lane of his restart card (default a). If main moved: a merge-in order first, never the GO.
- **PACKAGING-2C, pane %95, at `READY FOR QA PACKAGING-2C`, head `554bc49eabc366c6c7ea38e36dc463f97101fff4`** (ADDENDUM-1's B1 to B10 each answered in its STATUS). **Its independent check runs in pane %98 `General/CoAgent-QA-PACKAGING-2C`, opus, launched 13:52:00**, under `briefs_drafts/2026-12-07_coagent_QA-PACKAGING-2C_check_brief.md` + `…QA-PACKAGING-2C_AFTER-BLIND.md`. STATUS `STATUS_QA_PACKAGING_2C.md` (last line will be `VERDICT WRITTEN: …`); verdict `0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PACKAGING_2C_verdict.md`. Aim 90 minutes after its blind part, bound three hours; if its STATUS is older than 20 minutes, capture the pane before writing that it works. ON THE VERDICT: read it WHOLE; close %98 with `fleet/cockpit/pane_close.sh`; on GO or GO WITH NOTES, and only after PAIR-CODE has landed: a merge-in order to %95 for the new main, then `friday/coagent_app_check.sh <NEW folder of at most 40 characters> packaging-2c <head> <base>`, then a landing addendum on the pattern of the staged PAIR-CODE one. A NO GO: its closed fix list to %95 as an addendum laid against the lane brief, with a second reader.
- **PC-UNINSTALL-GUARD, pane %92**, branch `pc-uninstall-guard` (not on the remote at 13:43), brief `briefs_drafts/2026-12-07_coagent_PC-UNINSTALL-GUARD_brief.md` + ADDENDUM-1 (R14 withdrawn). STATUS `STATUS_PC_UNINSTALL_GUARD.md`, file time 13:31:45; at 13:56 its own test run was alive (8 processes under `/private/tmp/pcug-1ead85`, its daemon log written that minute). Stop line `READY FOR QA PC-UNINSTALL-GUARD`; a `STOP Q` is ruled the same hour. AT ITS READY: a check brief in TWO files by an in-session drafter on opus (commission on the pattern of this seat's boot note entry; common commission `briefs_drafts/2026-12-06_coagent_brief-drafter_common-commission.md`), read whole, rule, ruled copies by program with headings compared, launch through `tuesday/tools/launch_when_cool.sh` with `friday/general_seat.sh` (the exact form: `ps -axo command | grep general_seat.sh` shows a live one). The PC appendix goes to the Windows helper by Friday only, with `friday/windows_wo_send.sh`. Deferred until this lane lands: the two word items in `pk_nsis_hooks.rs`.
- **SERVICES (%36), WIZARD (%68), LAUNCH (%39):** not touched by this seat. Their last STATUS lines at 13:42: SERVICES `READY FOR QA SERVICES R4` with a check verdict NO GO (STATUS_QA_SERVICES_R4.md, 10:59); WIZARD `READY FOR PART 2 WIZARD` (10:32). What each is owed is in the old file's bullets and the note; each needs main f7a9381 (and whatever lands next) in its next order.
- **Order of landings:** PAIR-CODE, then 2C, then the guard; each later one needs a merge-in order for the new main first.

## CARDS OPEN FOR KAM on Friday's tab (each has a default; nothing waits)
`general-c2c-services-fourth-nogo-words-1207` (rec a) · `general-c2c-pair-code-restart-forgets-dead-code-1207` (default a) · `general-c2c-uninstall-folder-left-message-1207` (rec a; on his tap `decision_queue.sh rule`, and if b or c the two sentences go to %92 as an addendum) · `wed-friday-boot-half-the-window-1207` (see WED below). Stale-card run at 13:45: none over 48 hours.

## WED — the boot cost (our own tooling)
- The Wednesday seat RELEASED the wake pack piece to Friday (her mail, 02:53Z; scope in the note entry "THE WEDNESDAY SEAT'S REPLY ON THE WAKE PACK"). **Measured:** `python3 2_Project_Files/wake/wake_pack.py --seat friday --out <scratch>` exits 3, over budget: 242,006 bytes, the grants register 108,494 and the old pickup 106,620 of it. **So no launcher lane is commissioned on the card's default** (Kam told on the board, id beginning bf-cd1f097e6ff1d). Done by this seat: this file is one block. NEXT: run the same command again and read its table (the state part should now be a few KB).
- **The grants register's tidy is the WEDNESDAY SEAT'S** (her second mail, 02:56Z: the register's own rule 3 covers moving dead rows below the Expired heading; she does it by program with the row count asserted and mails Friday and Tuesday when it lands; NOT done today). Friday does not edit the register's dead rows.
- The launcher is ONE file shared by three seats: changed only on Kam's tap of the card, after listing what reads this file and the rules card, with the other two seats' boot prompts proved unchanged.
- At boot, to save window: the rules card's "Most reinforced" section first and the family sections on demand is option c of that card and is NOT ruled; the boot prompt still says whole.

## GRANTS IN PLAY (rows of `0_Brain/tasks/EXPIRING-GRANTS.md`; read these rows, not the file whole)
Row 29 (continue building Claude to Claude to production ready; standing) · row 35 (work with the Windows PC; install what it needs) · row 23 (a second Windows account for one test; event-scoped) · row 43 (do not stop for usage). Every seat, check and agent on Opus; Fable only when flagged to Kam (2026-11-21).

## METHOD NOTES (this seat's refusals, so the next one does not repeat them)
- `send_brief.sh`: each provenance line ends `| read YYYY-MM-DD`; any scope word (reversible, local) needs its own provenance line; a `SELF-CHECK:` line with a generated time; `--kind answer` for a reply. `--to "Wednesday"` reaches the Wednesday seat.
- `note_entry.sh`: a quoted sent subject stands alone on its line; a receipt verb needs `--receipt <file>` or `NOTE_ALLOW_RECEIPT_VERB=1` with the reason in the body; the note is the only tool call in its message.
- `chat_reply.sh`: a count needs `COUNT_SOURCE`; a negative needs `CHAT_ALLOW_ABSENCE` with the measurement.
- `safe_push.sh "<message>" <paths…>`; `fleet/state/sent_log.txt` is ignored by git.
- No `cd` in any command. A git pathspec with a star printed nothing where files had changed: use the unfiltered name list. `ls | head` is not the folder.
- In-session agents: write each file ONCE with the Write tool; never a command that rewrites or removes a file.

## WRAP STATE of the 13:42 seat
Ledger: one count (the 12-06 brief-family row, now w 23) and one new row (2026-12-07, a capped listing written as the whole). No lesson file written or edited (no digest, index or card regeneration owed). Retro: the note's entry "SESSION RETRO and ROTATION WRAP of the seat that booted at 13:42". History entry prepended. Everything pushed. Boot cost: 41% after the brain load, 58% at 13:46:50, 72% at 13:55:49 (each a statusline read with `date` in the same command).

## NOT READ by the 13:42 seat
The old pickup below its line 28, the grants register past its line 52, INDEX.md, the scoreboard, Linear, the bus inbox, the 12-06 note, Friday's live-board poller log (the Wednesday seat reports hers silent since 1 Dec, her ticket WED-179).
