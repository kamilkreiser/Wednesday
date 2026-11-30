---
date: 2026-11-30
type: facts file for the DRAFT order WO-T (day) at 945087d (nothing sent, nothing run)
order: 2026-11-30_windows-pc_WO-T_day_at-945087d_DRAFT.md (same folder)
---

# WO-T (day): facts, open points, findings

## What I read (whole unless said)

- `2026-11-30_windows-pc_WO-T_prepare_at-945087d.md` (87 lines) and `..._prepare_part-2_at-945087d.md` (20 lines).
- `2026-11-23_windows-pc_WO-14_C2_day.md`, `..._WO-14_start_the_agent.md`, `..._WO-14_stop.md`.
- `0_Brain/reference/2026-11-16_claude-to-claude/28a_WO-T_command_list_DRAFT_2026-11-29.md` (whole; rows D1 to D6 used).
- `0_Brain/reference/2026-11-16_claude-to-claude/28_T-session-sheet_REHEARSED_2026-11-29.md` lines 40 to 239 only (the owner's steps 1 to 25; lines 1 to 39 and 240 to 273 seen only through grep hits: line 24 the rulings, the rehearsal tags for steps 4, 7, 12, 16, 21); steps 4, 7, 12, 16, 21 used.
- `!CODING/Claude to Claude/coagent/CLAUDE.md` (whole).
- `2_Project_Files/friday/windows_wo_send.sh` (whole).
- Not in the brief's list, read because it shows what WO-14 actually SAW: `0_Brain/reference/2026-11-16_claude-to-claude/windows/2026-11-23_WO-14_4_results.md` (whole). Every "WO-14 saw" in the order comes from it.
- Card name `general-c2c-win-mac-relay-home-network-1120` and its quoted answer: from sheet 28 line 24 (and 27 line 19). Its card letter is not quoted there; the order cites the quoted text, not a letter.

## OPEN POINTS

1. **The Mac's address versus the time of sending.** D1 is meant to run before the owner comes to the PC, but the address is first printed by sheet step 1 on the Mac. Either the coordinator reads the Mac's address itself before sending (if it runs on that Mac), or the order goes out after sheet step 1, or the address follows in a second short mail. Coordinator's choice.
2. **The sender does NOT catch `{{MAC_ADDRESS}}` left unfilled.** `windows_wo_send.sh` refuses only `<<` (line 20). The order holds `{{` twice; grep `{{` to 0 before sending.
3. **How the helper sees the PC's Claude and counts model runs (UNVERIFIED).** The helper is itself a Claude Code session, so "a claude process" is not a signal. The draft watches for a process whose command line holds `C:\c2c\woT\plugin-g` (only run-agent.cmd's `claude` has it) plus woT-agent.log appearing. Not run anywhere: whether Claude Code 2.1.330 on Windows shows as claude.exe or node.exe, and whether its command line is readable without Administrator. The log file is the fallback signal; the count rests on the watcher.
4. **WO-14 relied on mails for two moments** ("START THE AGENT", `..._start_the_agent.md`; "STOP", `..._stop.md`) and on the owner speaking to the helper (WO-14 results: "owner said yes at the keyboard", the stick's letter, "owner reported none" for dialogs). Today the owner acts from his sheet. Proposed polling form, used in the draft: D2 coagentd process with `C:\wdcT\prof\g` + a "started" line in g.log (2 s); D3 a new Removable volume (5 s) then woT-join.log with an "exit" line (2 s); D4 status.cmd every 5 s; D5 the plugin-g process or woT-agent.log appearing (2 s), end = "exit" line in woT-agent.log + process gone; D6 coagentd gone + g.log ending "coagentd: stopped". Confirm.
5. **The helper shows the step-4 lines at once on receipt** (it cannot see the owner arrive); sheet step 4 says "the three lines the PC's helper shows". The helper's screen is the only place the owner reads them, besides his sheet, which already holds them. UNVERIFIED that the owner looks at the helper's window; WO-14's results suggest he did.
6. **Dialogs.** WO-14: "A firewall prompt: do not answer it; the owner decides (Cancel expected)". The draft keeps "the helper answers none; the owner decides" and drops "Cancel expected" (the PC side only connects out; WO-14 saw no prompt). The sheet has no line telling the owner what to do with a Windows dialog. Coordinator: say whether "Cancel expected" goes back in.
7. **`echo %ERRORLEVEL%` after the Ctrl-C** is dropped: sheet step 21 does not ask for it and WO-14 could not record it (the owner closed the windows). The final reply has no exit code for W1.
8. **Inventions with no model in WO-14** (choose or cut): the watcher's 3-hour cap; "STILL WAITING" once after 30 minutes; the copy of woT-join.log into the steps log (because join.cmd's `>` overwrites it on a second join); "read your inbox once a minute between polls"; the "PROGRAM STOPPED EARLY" mail (it answers sheet step 4's "If the window comes back to its prompt: tell the coordinator (the helper reads g.log)").
9. **Length.** The order is 8690 bytes, about twice WO-14's 4142: the polling for each moment (absent in WO-14) and the four hashes account for most of it. Cutting D1 d)'s new watcher parts would save the most.
10. **The 1120 relay card's letter** is not in what I read; the order quotes its answer text.

## Findings against the coordinator's inputs

- **F1. WO-T (prepare)'s DO NOT TOUCH catch-all now covers the day's own folders.** Its line ends "and every other folder that already exists"; after the preparation, `C:\c2c\woT` and `C:\c2c\tT` exist. "RULES, WHERE and DO NOT TOUCH by reference" would therefore forbid the day's work if read literally. The draft restates DO NOT TOUCH as "every other folder not named under WHERE".
- **F2. WO-14's stop order gave the helper NO right to end a process**: it told the helper to show the owner the Ctrl-C and, if the run had not ended, "let it end first (give it one minute)". So no exception is quoted; the only process the helper may end is its own watcher. (WO-T prepare's "end THAT pid only" was for the rehearsal daemon and does not carry over.)
- **F3. 28a D2/D3 say WO-14's helper "showed" the join line after the owner brought the stick; WO-14's results show the helper learned the stick from the owner (`~11:27 USB stick = drive E:`).** Today the helper must detect it (Get-Volume poll). UNVERIFIED that a stick shows as DriveType Removable on this PC; WO-14 saw "Removable exFAT".
- **F4. join.cmd writes `C:\c2c\logs\woT-join.log` with `>`** (prepare step 9a): a second join (after invite_refused) overwrites the first answer. Hence the copy in D3.
- **F5. The brief asks for "settings checksums BEFORE into a new log"**: the draft also compares them with prepare's `woT-settings-after.txt`, which the helper holds, so a change between preparation and the day shows.
- **F6. Sender guard checked by hand** (same regex, read verbs only): WHERE names 7 folder strings, DO NOT TOUCH 3, in both 0. `grep -c '<<'` on the order = 0; control on `windows_wo_send.sh` = 4.
- **F7. coagent CLAUDE.md rule 2** (model id read from the models file, never typed from memory): the id is already inside run-agent.cmd, written by the coordinator at preparation; D1 b) checks that file's hash, so nobody types an id today. Rule 1 (checksums before and after): D1 c), D6. Rule 4 (nothing opened beyond loopback without the owner's word): the PC's outbound link and Test-NetConnection rest on the 1120 relay card, as in WO-14.

## Carried from WO-14 without a run at 945087d (UNVERIFIED; written as "WO-14 saw" or "report what you see")

- g.log's start lines (D2) and stop lines (D6), and that a `C2T-` count of 0 is right for the PC's log (WO-14: `C2W-` count 0).
- status.cmd from the helper's own shell answering `"ok":true` with `"gate":"off"`, `"session":null` before the join (the rehearsal's status-q.cmd ran at this commit, the real data folder did not).
- `"paired":true`, exit 0, and an answer holding no part of the line (D3).
- `"connected":true` within 60 s (D4; WO-14: first poll).
- The watcher's form (WO-14 watched coagentd and g.log's size only; the plugin-g, coagent-mcp.exe and two-log parts are new).
- `dir /a ws-g` showing 0 files; Test-NetConnection's TcpTestSucceeded field.
- "PC agent finished" on W3 (the echo is in run-agent.cmd; never run).

## Not read

- The corrected sheet being rehearsed now (the brief says its PC steps' file names do not change).
- The helper's two results mails of today (used as given in the brief), the WO-14 mails 1 to 3 (`2026-11-23_WO-14_1..3`), WO-7, WO-11, WO-13.
- `run-agent.cmd`'s live text on the PC (the prepare order's text and the given hash only).
