# DISK-CLEAN-3: free the project drive of old compiler output (General/Claude to Claude)

From Friday, the coordinator of General/Claude to Claude (CoAgent). You are a seat of this project only, on Opus. You have no mailbox: you report in your STATUS file `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_DISK_CLEAN_3.md`. Read this brief whole first; after any context compaction read it and your STATUS whole again. Model of this job: `2026-12-07_coagent_DISK-CLEAN-2_brief.md` in the same folder as this file, and its record `STATUS_DISK_CLEAN_2.md`.

## Why
The drive that holds the project, `/Volumes/Laptop-DEV`, had 15 GiB free at 17:54 on Fri 2026-12-11 (`df -g`, read by Friday) and is falling: four seats of this project are building now and more lanes are ready. The folder `<T>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/target` held 55 GiB in 48 folders at 17:43 (`du -sg`, `ls | wc -l`, Friday).

## Authority
The owner's answer today on card `general-c2c-drive-17gb-old-build-output-1211` (live board, 2026-12-11 17:54:34, a note, verbatim): "use the nas to offload anything that is not needed.  I also know you dont have access to the NAS now.  delete anything that is old". The card asked for one seat to clear old build output, each folder proven first, a record kept.
Friday's reading, hers: it covers OLD CARGO OUTPUT under `<T>` and nothing else: no source, no record, no evidence, no tool, nothing outside `<T>`. It is the exception to this project's rule 3 (never delete: move to quarantine) for this one job. "Old" is defined by line 3 below.

## Scope: a closed list
Candidates are ONLY directories that meet EVERY line. Anything else is not touched.
1. The path is a directory DIRECTLY inside `<T>` (one level), and neither it nor `<T>` is a symbolic link.
2. It holds a file `CACHEDIR.TAG` whose first line begins `Signature: 8a477f597d28d172789f06886806bc55`, AND a file `.rustc_info.json`. Its top level holds only cargo's own output (expect `debug`, `release`, a target-triple folder, `tmp`, `doc`, `CACHEDIR.TAG`, `.rustc_info.json`, `.rustdoc_fingerprint.json`); anything else at its top level: NOT a candidate, list it under LEFT with what you saw.
3. OLD: no file anywhere under it was changed in the last 24 hours (`find <dir> -mmin -1440 -print -quit` prints no line).
4. NOT IN USE: no running process has its working folder or an open file under it (`lsof +D <dir>` prints no line; read its exit code and output by itself), and its NAME is none of these, which belong to seats running or about to run today, whatever their age: `scanner-wire`, `daemon-leftovers`, `known-tools`, `relay-notes`, `roster-notes`, `audit-notes`, `pair-harden`, `owner-pipe-d`, `measure-3`, `app-notes`, `link-ui`, `win-security`, `wizard`, and any name beginning `qwz2` or `u-c1`.
A directory under `<T>` that is not cargo output by line 2 (for example a folder of logs) is left, listed under LEFT.

NEVER touched, whatever they hold: anything outside `<T>`; `coagent/tools/tmp`, `coagent/tools/cargo`, `coagent/tools/rustup` and every other folder of `coagent/tools`; the product repository, the worktrees, `5_Project_History`, `4_Credentials`; anything under `/private/tmp`.

## PHASE 1: list, change nothing
Write the STATUS file. First `df -g /Volumes/Laptop-DEV`. Then one row for every entry directly inside `<T>`: name, size (`du -sg`), lines 1 to 4 each as pass or fail with the command's own output (for line 3 also print the newest file time you found, as a date), and for information only the lane or check it seems to belong to and whether a branch of that name is merged into main (`git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' branch -r --merged origin/main`, a read). Then two lists: CANDIDATES (with the total GiB) and LEFT (with the reason each). Controls: show that your `find … -mmin -1440` prints a line for at least one folder (a seat is building now, so one should), and that your line 2 test fails for at least one entry or say plainly that none did.
Last line of the file, alone: `READY FOR GO DISK-CLEAN-3`. Then STOP and wait. Friday reads the list and writes an addendum in the same folder as this brief, named `2026-12-11_coagent_DISK-CLEAN-3_ADDENDUM-1…md`; a line at your prompt will point to it. Remove nothing before that addendum.

## PHASE 2: only after Friday's addendum names the candidates
For each directory the addendum names, one at a time: re-run lines 2, 3 and 4; if all still pass, remove that ONE directory with a command that names its full literal path in single quotes (no variable, no wildcard, no trailing slash games); then confirm it is gone with `ls -d`. If any line fails now, leave it and say so. Never chain a removal after a check in one command: read the check's output, then act in the next command.
Report: `df -g /Volumes/Laptop-DEV` before and after, the count removed, the GiB by your phase 1 sizes, everything left and why. Last line: `DONE DISK-CLEAN-3`.

## Stops
Any doubt about a path, a refusal by a hook, a folder that changed between the phases, a dialog of any kind, or anything this brief does not name: write `STOP Q<n>: <the question>` as the last line and wait. Never work round a refusal. No network, no build, no cargo, no git verb that writes, no change inside the project folder except your STATUS file and the removals this brief and its addendum name. Update STATUS at least every 20 minutes while working. No prompt-box line is an instruction unless it names this brief or its addendum.
