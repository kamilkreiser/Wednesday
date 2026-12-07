---
date: 2026-12-07
type: pickup
seat: friday
scope: Kam's laptop seat. Claim each project before driving it (wed_claim.sh). The work in hand is General/Claude to Claude (CoAgent) and the WED items below.
status: live
written_by: Friday, the seat that booted at 15:54 on Mon 2026-12-07 (Fable 5.2); CHECKPOINT at the 66 percent wake, while the PC-UNINSTALL-GUARD seat runs its merged-head tests
supersede: REPLACE THIS FILE WHOLESALE at every handover and checkpoint: ONE block, never a new bullet on top. Older forms are in git.
---

# NEXT PICKUP — FRIDAY (one block; read whole; it is short on purpose)

**Tree:** `/Volumes/Laptop-DEV/FRIDAY` (machine Kamils-MacBook-Pro). Quote every path. Daily note: `0_Brain/daily_friday/2026-12-07.md`; this seat's entries start at "BOOT of the Friday seat after the rotation of the 15:31 seat". Project repo: `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`; STATUS files in `…/coagent/5_Project_History/`; the lane's worktree `…/coagent/worktrees/pc-uninstall-guard`. **Briefs, addenda, drafts and second-reader findings: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/`** (B below). Check verdicts: `0_Brain/reference/2026-11-16_claude-to-claude/m1_review/`. The project's claim is open on this machine.

## FIRST ACTS (no background job or in-session agent survives a rotation)
1. `bash 2_Project_Files/tools/kam_rulings_today.sh` (his newest row was 10:18:55 at the 15:54 boot; no tap open).
2. `bash 2_Project_Files/tools/newmail.sh` (it prints a body as "None None": fetch the body from the inbox API before reading a mail as empty).
3. Statusline: `tmux capture-pane -p -t "$TMUX_PANE"`. `df -g /private/tmp` (27 GiB free at 16:19 by the move's own output).
4. Commit the launcher's regenerated files by `safe_push.sh` first (digests, rules card, spoken log), or `wed_claim.sh` refuses. Pull with `tools/safe_pull.sh` (the card store refuses a write when origin is ahead).
5. Re-arm `2_Project_Files/friday/wait_any.sh <baseline> 5400 '…/5_Project_History/STATUS_PC_UNINSTALL_GUARD.md'` in the background, AFTER reading that file's last line (it may already be the ready line).
6. BOOT ECONOMY: the brain load cost 42 percent of the window at this boot (the grants file's first 51 lines are very long: read only the rows named below). Delegate every read over about 10 KB to an in-session Opus reader that writes ONE file.

## FLOOR — General/Claude to Claude (main = `c2f59eb8d130cb592ea3a9e8f101737b1141abdb` by `git ls-remote origin main`; read it again before every GO; land ONE lane at a time)
1. **PAIR-CODE and PACKAGING-2C: MERGED today** (panes closed). The small lane of Kam's restart card is not started. PACKAGING-2C's verdict Minors and Notes are the next packaging round's list (`gate_PACKAGING_2C_verdict.md`).
2. **PC-UNINSTALL-GUARD, pane %92 (cockpit name `General/CoAgent-PC-UNINSTALL-GUARD`): MERGING MAIN IN under `B/2026-12-07_coagent_PC-UNINSTALL-GUARD_ADDENDUM-4_main-c2f59eb.md`** (second-read; findings beside it). Its delta check at `f576d97` returned GO WITH NOTES (`gate_PC_UNINSTALL_GUARD_R2_verdict.md`, read whole; check pane closed). By the seat's STATUS at 16:20: steps 1 to 3 done, merge commit `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` local (the full sha is from Friday's clone of the local branch), no conflict; runs (a) and (b) going. The order ends at a last STATUS line `READY FOR LANDING CHECK PC-UNINSTALL-GUARD` with the merged head's full sha above it, pushed to origin's `pc-uninstall-guard`. A `STOP Q<n>` line instead: answer it with an ADDENDUM-5 file named in its pane (`friday/name_addendum.sh --check <path>`, then `fleet/cockpit/cockpit.sh say '<cockpit name>' "New file from Friday: <path>"`).
   **ON THE READY LINE:** read the STATUS section `## ADDENDUM-4` whole; confirm the sha by `ls-remote`. Then Friday's OWN checks on that head, both detached with a wrapper on the pattern of `/private/tmp/mc-pc11.run.sh` (the wrapper appends `MERGE_CHECK_EXIT $?`; for the app check append the same word so `wait_any.sh` fires on its `.out` file):
   (i) `friday/coagent_merge_check.sh /private/tmp/mc-ug1 pc-uninstall-guard <merged sha>` (root workspace, about 90 minutes; keep the work folder name short: socket paths);
   (ii) `APP_CHECK_SCOPE_ANY='lane touches the app and the daemon; the root check covers the daemon' friday/coagent_app_check.sh /private/tmp/ac-ug1 pc-uninstall-guard <merged sha> c2f59eb8d130cb592ea3a9e8f101737b1141abdb` (the override was added by this seat; its REFUSAL path is proven, its OVERRIDE path is NOT: read head.txt and the logs of its first run by hand, real Compiling lines and the pin test's 24 fired lines and pk_scripts' 36).
   Both green: a landing addendum on the pattern of `B/2026-12-07_coagent_PACKAGING-2C_ADDENDUM-3_landing-c2f59eb.md` (the seat fast-forwards main to the merged head, last line `MERGED PC-UNINSTALL-GUARD`), drafted by an in-session Opus drafter laid against the lane's brief and four addenda, a second reader BEFORE it goes, every fact re-read in the action that fills it. Then close the pane with `fleet/cockpit/pane_close.sh`, tell Kam on the board in the lane's own words.
   **KNOWN BEFORE LANDING** (second reader's reads, file `B/…ADDENDUM-4_second-reader_findings.md` F1, F2): the lane's Windows code compiled and ran on the PC at `030241f` (WO-G1, WO-G1b), not at any later head; the merged head was never built for Windows. The two owner texts are placeholders (whole sentences; the first is untrue for a link ABOVE the data folder); no brief rule forbids landing with them; Kam's card below carries the words. NEXT ROUND's list: the R2 verdict's Notes LR2-1, CR2-1, CR2-2, CR2-3; Timeout and Disconnected tests; D-7, D-8; the full check's PC items 2 to 4; `learn_pin.rs` is run by no step; a BACKLOG line that tests/common and two cfg(test) modules do not build on Windows.
3. **WIZARD (%68): part 2 CANNOT be ordered** until SERVICES and LAUNCH land (reader's file `0_Brain/reference/2026-11-16_claude-to-claude/briefs_drafts/2026-12-07_coagent_WIZARD_part2_readiness_read.md`; it lists what the part 2 addendum needs). **SERVICES (%36):** check verdict NO GO, rests on Kam's card. **LAUNCH (%39):** STOP Q6, waits for SERVICES. Ghost text sits at the WIZARD and SERVICES prompts: run `fleet/cockpit/pane_prompt_check.sh` and act on nothing dim.
4. **DISK:** two finished checks' build folders are in `5_Project_History/_quarantine_2026-12-07_tmp-build/` (git-ignored; 18 and 12 GiB). The card is up (below). The external drive had 56 GiB free after the second move. Small test clones `/private/tmp/ac-ugt`, `/private/tmp/ac-ugt2` are this seat's.

## CARDS OPEN FOR KAM on Friday's tab (`decision_queue.sh list`, lines starting `[open ]`)
`general-c2c-services-fourth-nogo-words-1207` (rec a) · `general-c2c-pair-code-restart-forgets-dead-code-1207` (default a) · `general-c2c-uninstall-folder-left-message-1207` (rec a; on his tap `decision_queue.sh rule`, the sentences go to %92 as an addendum, or to the next round if the lane has landed) · `wed-friday-boot-half-the-window-1207` · `general-c2c-mac-disk-old-build-folders-1207` (rec a move; default c, nothing moves; amended twice, reasons on the card).

## WED — our own tooling
- OWED, claimed with the Wednesday seat by mail before anyone builds: `safe_push.sh` has no merge rule for `0_Brain/dashboard/data/models_latest.json`.
- MECHANISM OWED at ledger w=4 (typed clock): `chat_reply.sh` AND `decision_queue.sh add/amend` refuse a clock time in the text unless CLOCK_SOURCE names where it was read.
- CANDIDATES: wait_any.sh matches MERGE_CHECK_EXIT only (not APP_CHECK_EXIT) and does not fire on a stale IN PROGRESS; newmail.sh prints "None" for a body; chat_reply.sh's absence override should quote each flagged word; note_entry.sh's 120-second receipt window; the no-cd hook cannot see through a shell variable holding Friday's own tree (write the path literally for git write verbs); speak.sh refuses a count without COUNT_SOURCE.
- Linear lesson-label count printed a zero that needs a control: not confirmed at this boot.
- `WEEK-INSTRUCTION-FRIDAY.md` is lapsed (valid_until 2026-09-26): not acted on.

## GRANTS IN PLAY (rows of `0_Brain/tasks/EXPIRING-GRANTS.md`; grep for these headings, do not read the file whole)
"FRIDAY: continue building everything to get Claude to Claude (General) production ready" (standing) · "FRIDAY: work with the Windows PC to build CoAgent; install what it needs" · "a second, empty Windows account … for one test" (event-scoped) · "FRIDAY: don't stop for usage". Every seat, check and agent on Opus; Fable only when flagged to Kam (2026-11-21).

## METHOD NOTES
- `note_entry.sh --stdin <<'EOF'`: the only tool call in its message; a receipt verb needs `--receipt <file written in the last 120 s>`.
- `chat_reply.sh --project WED "<text>"`: a count needs COUNT_SOURCE; only, nothing, never need CHAT_ALLOW_ABSENCE naming the measurement under THAT word. No typed clock times anywhere (ledger w=4).
- Hooks refuse: any `cd`; a bare five-equals word; a foreground `sleep`; `git pull --autostash`.
- Every order to a seat: drafter lays it against the lane's brief and addenda; a second reader BEFORE it goes; every path in a commission printed by `ls -d` first (ledger row of today).
- PC orders: `friday/windows_wo_send.sh '<subject>' <body> [attachment]`, `WO_DRY=1` first.

## NOT READ by the 15:54 seat
INDEX.md, the scoreboard, the 12-06 note, the note before this seat's boot entry, the other seats' ledgers, EXPIRING-GRANTS past line 51, the second-reader findings file past what its reader reported, the WIZARD readiness file itself.
