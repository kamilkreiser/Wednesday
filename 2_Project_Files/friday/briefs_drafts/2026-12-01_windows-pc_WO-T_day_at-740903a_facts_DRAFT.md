---
date: 2026-12-01
type: facts file for the DRAFT order WO-T (day) at 740903a (nothing sent, nothing run on the PC)
order: 2026-12-01_windows-pc_WO-T_day_at-740903a_DRAFT.md (same folder)
model: 2026-11-30_windows-pc_WO-T_day_at-945087d_DRAFT.md + its facts file
---

# WO-T (day) at 740903a: facts, diff, guard, open points

Tags: [RAN] = run by this drafter on the Mac; [READ file:line] = read in that file; [DR] = the drafter's own choice or inference.

## What I read (whole)

- Yesterday's draft (31 lines, 8690 bytes) and its facts file (58 lines). [READ]
- `2026-12-01_windows-pc_WO-T_reprepare_at-740903a.md` (95 lines, the order as SENT). [READ]
- Friday's scratch copy of the re-prepare results mail, `scratchpad/wores.txt` (438 lines). It is a copy, not the mail; I could not check it against the mail itself. [READ]
- `0_Brain/reference/2026-11-16_claude-to-claude/30_T-session-sheet_REHEARSED_2026-12-01.md` (281 lines, whole). [READ]
- `2_Project_Files/friday/windows_wo_send.sh` (81 lines). [READ]

## Facts the draft rests on

1. Commit `740903aebd9d0d8fe98dd08911f953236abc2cea`. [READ reprepare:3; wores:2 HEAD]
2. U set: source `C:\c2c\mU`, programs `C:\c2c\tU\debug`, helper files `C:\c2c\woU\` (status.cmd, join.cmd, start-T.txt, run-agent.cmd, plugin-g, plugin-q, ws-g), rehearsal `C:\wdcUq`, session folder `C:\wdcU` (data `C:\wdcU\prof\g`) NOT created, logs `C:\c2c\logs\woU-*`. [READ reprepare:11, 55-56, 59-87; wores:383-403, 438 "C:\wdcU was not created"]
3. Day-file hashes and sizes pinned in D1 b), from the results mail: status.cmd `74B3BAA1…F734D14F` 135 B [READ wores:341]; join.cmd `1A82E0A7…3152A76A8` 388 B [READ wores:301]; start-T.txt `2572089D…9B91D4E8` 146 B [READ wores:331]; run-agent.cmd `C9837A2B…AFF9BEC0` 808 B [READ wores:324]. The helper's own length check: text = file size for all four [READ wores:416-422].
4. The four files' texts: identical to the T files except T→U in folder and log names (fc outputs and the helper's substitution check). [READ wores:160-264]. run-agent.cmd writes `C:\c2c\logs\woU-agent.log`, runs in `C:\c2c\woU\ws-g` with `--plugin-dir C:\c2c\woU\plugin-g` [READ wores:325-329]; join.cmd writes `C:\c2c\logs\woU-join.log` with `>` [READ wores:310].
5. `woU-settings-after.txt` exists, identical to BEFORE (settings.json 8278791D…, settings.local.json A8AFD89F…). [READ wores:280-284] D1 c) compares with it.
6. Rehearsal at 740903a: g.log showed the Windows notice, "created a new device identity …", "started: key id …, IPC socket ready", then idle exit / "stopped" [READ wores:266-270]; status-q showed `"ok":true`, `"gate":"off"`, `"session":null`, exit 0 [READ wores:47-48]. Cited in D2 beside WO-14.
7. Sheet steps match the order's polling: step 4 three lines with `C:\wdcU\prof`, `C:\c2c\tU\debug\coagentd.exe`, `C:\wdcU\g.log`, "the helper … shows PC ready" [READ sheet30:80-87]; step 7 `C:\c2c\woU\join.cmd X:\c2c-line.txt` "the join line the helper shows" [READ sheet30:106-111]; step 12 `C:\c2c\woU\run-agent.cmd` in W3 [READ sheet30:156-160]; step 16 "PC agent finished", "the helper reads the agent's log" [READ sheet30:188]; step 21 Ctrl-C once in W1, log should end "Ctrl-C received; stopping" and "stopped" [READ sheet30:229]. The sheet's step-4 lines are byte-identical in content to D1 e)'s three PC: lines (minus the "PC: " prefix). [DR, compared by eye]
8. File name `start-T.txt` keeps its letter T inside the U set (it is a file name, not a folder). [READ reprepare:78; wores:331] Draft keeps `start-T.txt`.
9. Sender guards: `<<` refuses (windows_wo_send.sh:20); folder guard regex `[A-Za-z]:\\[A-Za-z0-9_\\\-]+` on lines beginning `WHERE.` / `DO NOT TOUCH`, compared after `rstrip("\\.").lower()` (:24-38). [READ]

## Guard check [RAN]

Sender's regex and norm copied into `python3 -I` (`scratchpad/guard_check.py`), run on the draft:
- **WHERE names 8 folder strings, DO NOT TOUCH 8, in both 0.** WHERE: `c:\c2c\tu\debug`, `c:\c2c\wou`, `c:\wdcu`, `c:\wdcu\prof\g`, `c:\c2c\logs\wou-day-`, `…\wou-join`, `…\wou-agent`, `…\wou-settings-after`. DNT: `c:\c2c\mt`, `c:\c2c\tt`, `c:\c2c\wot`, `c:\wdct`, `c:\wdctq`, `c:\c2c\mu`, `c:\wdcuq`, `c:\c2c\wou\plugin-q`.
- Planted controls on the DO NOT TOUCH line: `C:\c2c\woU` → both 1 (fires); `C:\C2C\TU\DEBUG\.` → both 1 (fires: case and trailing `\.` normalised). **`C:\c2c\tU` → both 0 (does NOT fire)**: see open point 5.
- `{{MAC_ADDRESS}}`: 2 in the draft (line 3 and D2), as yesterday (2). [RAN grep -o]
- `<<`: 0 in the draft; control 4 in `windows_wo_send.sh`. [RAN]
- T-set names in the draft: only on the DO NOT TOUCH line (line 10); `945087d` 0 times; `woT-` 0 times. [RAN grep -n -i]
- Size: 31 lines, 9077 bytes (yesterday 8690). [RAN wc]

## Diff against yesterday's draft (old → new, why)

1. Commit `945087df…` → `740903ae…` (line 3, and FINAL subject `(day, 945087d)` → `(day, 740903a)`): the PC was re-prepared at 740903a. [READ reprepare:3]
2. Line 3 adds "on the U set you prepared today (WO-T re-prepare). Yesterday's T set is NOT used: leave it exactly as it is.": the brief's fallback rule; the helper holds both sets. [DR]
3. Every `C:\c2c\tT\debug` → `C:\c2c\tU\debug`, `C:\c2c\woT` → `C:\c2c\woU` (incl. run-agent.cmd, status.cmd, join.cmd, plugin-g, ws-g), `C:\wdcT…` → `C:\wdcU…`, `woT-day-*` → `woU-day-*`, `woT-join.log` / `woT-agent.log` → `woU-…`, `woT-settings-after.txt` → `woU-settings-after.txt`: fact 2, 4. [READ]
4. RULES and D1 c): "WO-T (prepare)" → "WO-T (re-prepare)": today's order is the one whose RULES and step 4 the helper last ran; its RULES carry WO-11's and the prepare's (reprepare:9). [DR]
5. WHERE adds "you read C:\c2c\logs\woU-settings-after.txt (read only)": D1 c) reads it; yesterday's WHERE did not name the prepare's settings file. [DR]
6. DO NOT TOUCH: "every folder WO-T (prepare) lists; C:\c2c\mT, C:\wdcTq, C:\c2c\woT\plugin-q" → "every folder WO-T (re-prepare) lists, among them yesterday's whole T set C:\c2c\mT, C:\c2c\tT, C:\c2c\woT, C:\wdcT, C:\wdcTq; also C:\c2c\mU, C:\wdcUq, C:\c2c\woU\plugin-q": the T set is the fallback and must stay untouched; mU/wdcUq/plugin-q are today's source, rehearsal and rehearsal plugin, not used on the day (same roles as mT, wdcTq, woT\plugin-q yesterday). The re-prepare's own list already holds the T set (reprepare:12). [READ + DR]
7. D1 a): adds "any C:\c2c\logs\woU-day-* file" to the must-not-exist list: the day's own new logs must be new files (WHERE says "your new files"). Invention, see open point 6. [DR]
8. D1 b): four T hashes → four U hashes from the results mail, "in C:\c2c\woU:" placed once, and a byte size on each (yesterday only run-agent.cmd had one): fact 3. [READ wores]
9. D1 d): "New today, beside WO-14's form:" → "Also:", and "If a new part does not work" → "If a part does not work": the parts are no longer new to this order's text; meaning unchanged. [DR]
10. D2: "(WO-14 saw …)" → "(WO-14, and your rehearsal daemon at 740903a today, saw …)"; "WO-14 saw "gate":"off"" → "WO-14 and today's status-q.cmd saw …": fact 6, evidence at this commit. [READ wores:47, 266-268]
11. Nothing else changed: D3 to D6, Waiting and FINAL REPLY keep yesterday's text with only the U names (diff run word by word). [RAN diff]

## OPEN POINTS

1. **The Mac's address versus the time of sending** (carried, yesterday's 1). Options: (a) Friday reads the address itself before sending; (b) send after sheet step 1; (c) address in a second short mail. Recommend (a) if Friday runs on that Mac, else (b). Cost: (b) delays D1 until the owner has started.
2. **The sender does not catch `{{MAC_ADDRESS}}` left unfilled** (carried). Options: grep `{{` to 0 after `wo_fill_mac_address.py` (expects 2: the draft holds 2); or add a `{{` refusal beside line 20 of the sender. Recommend the grep now; the sender change later. Cost: one command.
3. **The PC's Claude seen through `C:\c2c\woU\plugin-g` in a command line** (carried, UNVERIFIED): claude.exe vs node.exe, readable without Administrator. woU-agent.log is the fallback signal. Recommend keep. Cost: none.
4. **The re-prepare's DO NOT TOUCH catch-all** ("every other folder that already exists", reprepare:12) now covers the U set itself (tU, woU exist), exactly as yesterday's F1 for the T set. The draft says "every folder WO-T (re-prepare) lists" (the named list) and restates the catch-all as "every other folder not named under WHERE". Options: (a) keep; (b) drop the by-reference clause and name only. Recommend (a) — the T set is also named explicitly. Cost: none.
5. **The folder guard is exact-string only** [RAN]: a parent folder on DO NOT TOUCH does not collide with a child on WHERE (`C:\c2c\tU` on DNT vs `C:\c2c\tU\debug` on WHERE → 0). No risk in this draft (the T and U names are disjoint, and nothing on DNT is a parent of a WHERE folder: `C:\c2c\woU\plugin-q` is a CHILD of WHERE's `C:\c2c\woU`, as yesterday's `C:\c2c\woT\plugin-q`). Options: (a) leave; (b) make the guard also refuse a prefix in either direction (it would then refuse this draft's `woU\plugin-q`, so the order would need "plugin-q" named by words, not path). Recommend (a) for today; record for the sender. Cost of (b): a sender change plus a rewording.
6. **D1 a)'s new "any woU-day-* file"** check: not in yesterday's draft. Options: keep (catches a leftover from a dry run); cut (back to yesterday's text). Recommend keep. Cost: ~40 bytes.
7. **Yesterday's open points 6, 7, 8 (dialogs "Cancel expected"; no `echo %ERRORLEVEL%` after Ctrl-C; the inventions: 3-hour cap, STILL WAITING, join-log copy, inbox once a minute, PROGRAM STOPPED EARLY)**: I did not see a ruling on them; the draft carries yesterday's text unchanged. Options: Friday confirms they were ruled as written, or reopens them. Recommend confirm as written (the sheet still says nothing on dialogs). Cost: none.
8. **Hashes rest on Friday's scratch copy of the mail**, not the mail itself. Options: (a) accept; (b) re-read the mail in the inbox and compare the four lines. Recommend (b), one read. Cost: one API call.

## Not confirmed

- That `wores.txt` is verbatim the mail (open point 8).
- Anything on the PC itself: no run there. "WO-14 saw" items stay UNVERIFIED at 740903a except the two the rehearsal daemon showed (fact 6).
- The day's g.log stop lines and `"paired":true` on the PC: sheet steps 7, 21 are "not rehearsed" for the PC (sheet30:263, 277).
