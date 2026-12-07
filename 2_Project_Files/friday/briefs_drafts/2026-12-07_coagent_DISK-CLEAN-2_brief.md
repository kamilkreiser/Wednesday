# DISK-CLEAN-2: free the temp volume of finished checks' compiler output (General/Claude to Claude)

From Friday, the coordinator of General/Claude to Claude (CoAgent). You are a seat of this project only. You have no mailbox: you report in your STATUS file. Read this brief whole first; after any context compaction read it and your STATUS whole again.

## Why
The volume that holds `/private/tmp` had 12 GiB free at 11:58 on Mon 2026-12-07 (`df -g /private/tmp`, read by Friday). Folders `/private/tmp/qa-*` left by this project's finished independent checks hold about 177 GiB by `du -sg` (Friday, same minute). The next check must build and may not fit.

## Authority
The owner's ruling, card `general-c2c-disk-full-old-build-output-1130`, option a, verbatim: "Yes, delete the merged lanes' build output" / "One seat of this project removes cargo target directories of merged lanes, each proven to be one before it goes; it reports the count, the GB and the free space before and after. Records stay."
Friday's reading, hers: the same ruling covers the cargo target directories inside the work folders of finished checks of MERGED lanes under `/private/tmp`. It does not cover anything else. Unmerged lanes' folders stay whole.

## Scope: a closed list
Candidates are ONLY directories that meet EVERY line below. Anything else is not touched.
1. The path is a directory at most 6 levels under a folder `/private/tmp/qa-<letters or digits>-<hex>/`, and no part of the path is a symbolic link. Its NAME does not matter: the checks used their own names for cargo's output (in `/private/tmp/qa-pk-68aacc` Friday read `tn`, `ti`, `tm5`, `tm2` at 12:0x today; 18 of the 23 tagged directories there also pass line 2). In this brief "target directory" means a directory that passes line 2, whatever its name.
2. The directory holds a file `CACHEDIR.TAG` whose first line begins `Signature: 8a477f597d28d172789f06886806bc55`, AND a file `.rustc_info.json`.
3. Its `qa-…` folder holds a git clone whose checked-out head (`git -C <clone> rev-parse HEAD`) is an ancestor of main `f3900ec28af9ea481ef8123a842ca453dc4878d8`, proven with `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' merge-base --is-ancestor <head> f3900ec28af9ea481ef8123a842ca453dc4878d8` (rc 0). rc 1, an unknown object, more than one clone with different answers, or no clone: NOT a candidate; list it under LEFT with the reason.
4. No running process has its working folder or an open file under that `qa-…` folder (`lsof +D` on the folder prints no line, and `pgrep -fl '<the qa folder name>'` prints no line). Read each command's exit code and output by itself; never chain the removal after a check in one command.
5. No file under the `qa-…` folder was changed in the last 30 minutes (`find <folder> -mmin -30 -print -quit` prints no line).

NEVER touched, whatever they hold: `/private/tmp/pc-04e53e` (a live seat's), `/private/tmp/ac-*`, anything under `/private/tmp/claude-501/`, `/private/tmp/wed_newmail`, any folder not named `qa-…`, anything under `/Volumes/`. Inside a candidate's `qa-…` folder only the directories that pass line 2 go: a directory with the tag but no `.rustc_info.json` (a cargo registry or home) stays, and so do logs, verdict files, test files, sources, mounts and the clone. If a directory that passes line 2 holds anything other than cargo's own output (look at its top level: expect `debug`, `release`, a target-triple folder, `tmp`, `CACHEDIR.TAG`, `.rustc_info.json`, `.rustdoc_fingerprint.json`), it is NOT a candidate: list it under LEFT.

## PHASE 1: list, change nothing
Write `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_DISK_CLEAN_2.md`. For every `/private/tmp/qa-*` folder one row: folder, size (`du -sg`), clone head, the ancestor test's rc, each `target` found with its size and lines 1, 2, 4, 5 as pass or fail with the command's own output. Then two lists: CANDIDATES (with the total GiB) and LEFT (with the reason each). A control: show that your `find` for `CACHEDIR.TAG` returns at least one hit somewhere, and that the ancestor test returns rc 1 for at least one folder or say plainly that none did.
Last line of the file, alone: `READY FOR GO DISK-CLEAN-2`. Then STOP and wait. Friday reads the list and writes an addendum; a line at your prompt will point to it. Remove nothing before that addendum.

## PHASE 2: only after Friday's addendum names the candidates
For each directory the addendum names, one at a time: re-run lines 2, 4 and 5; if all still pass, remove that one `target` directory with a command that names its full literal path (no variable that could be empty, no wildcard); then confirm it is gone. If any line fails now, leave it and say so.
Report: `df -g /private/tmp` before and after, the count removed, the GiB by your phase 1 sizes, everything left and why. Last line: `DONE DISK-CLEAN-2`.

## Stops
Any doubt about a path, a refusal by a hook, a folder that changed between the phases, or anything this brief does not name: write `STOP Q<n>: <the question>` as the last line and wait. Never work round a refusal. No network, no build, no git verb that writes, no change inside the project folder except your STATUS file. Update STATUS at least every 20 minutes while working.
