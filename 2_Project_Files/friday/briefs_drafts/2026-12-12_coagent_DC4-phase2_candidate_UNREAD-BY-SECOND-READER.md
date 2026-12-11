From Friday, SENT-TIME. Seat DISK-CLEAN-4 only. ADDENDUM-2 to your brief `2026-12-12_coagent_DISK-CLEAN-4_brief.md`: PHASE 2, the removal. READ WHOLE. Friday read your PASS C method, controls and totals herself (STATUS lines 454 to 466 and 568 to 577) and rows 1 to 29 of its table; rows 30 to 75 were read by a second reader, not by Friday.

## Authority
The owner's answer of 2026-12-12 09:04 on card `general-c2c-drive-14gb-scratch-95gb-1212` (your brief quotes it), in Friday's narrower reading of ADDENDUM-1: COMPILER OUTPUT alone. This addendum is the exception to the project's rule 3 (never delete: move to quarantine) for the directories it names and for nothing else.

## The directories of PHASE 2
Exactly the rows of your PASS C table whose last column begins `(i) candidate`: **64 directories, 25.51 GiB by your own total**, the row marked F1-dir (`tmp/gb/04aa62/target-r5`) among them (it sits beside worktrees, not inside one, and no repository is above it by your walk). NOT in PHASE 2: the 11 rows of class (iii), every row of class (ii) (you found none), the six empty tags, `pn/d2c35f/target` and every other directory without cargo's tag, and everything PASS C did not list.
Before any removal, write under a heading `## PHASE 2 LIST` in STATUS the 64 as a numbered list of FULL absolute paths (each begins `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/target/` or `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/`), taken from the table by program, and show by program: the count is 64; no path is in the list twice; no path is inside another path of the list; no path contains a PROTECTED name of your brief as a path component; none is one of the 11 class (iii) paths; the sum of their PASS C sizes is the total you wrote. Any of these not as named: `STOP Q<n>`, nothing removed.

## Method, one directory at a time, in the list's order
For each path P of the list:
1. Re-run, and read the output before anything else: (a) `P/CACHEDIR.TAG` is a regular file byte-identical to your reference tag (`cmp -s`, exit code read by itself; say once where the reference copy is kept, and keep it OUTSIDE every listed path, in your scratchpad); (b) `ls -1A 'P'`: every name is one of `debug`, `release`, `tmp`, `doc`, `CACHEDIR.TAG`, `.rustc_info.json`, `.rustdoc_fingerprint.json` or a target-triple folder name, and nothing else; (c) `find 'P' -mmin -1440 -print -quit` prints no line; (d) `lsof +D 'P'` prints no line; (e) no component of P from `tools` down is a symbolic link (`test -L` on each), and P is a directory.
2. All five as named: in the NEXT command, the one removal, naming P's full literal path in single quotes: no variable, no wildcard, no loop, no command substitution, no second path in the command. Then `ls -d 'P'` in a command of its own: it must fail with "No such file or directory".
3. Any of (a) to (e) not as named, or P missing before you act: leave it, write which line failed with its output, go to the next path. That is not a STOP.
Never chain a removal after a check in one command. A removal command that fails or is refused by a hook: `STOP Q<n>` with the words, quoted; do not rephrase the command to get past it and do not try the next path.
After every tenth removal: `df -g /Volumes/Laptop-DEV` and one STATUS line (how many removed, how many left as failed, the free figure). While you work the last line is `PHASE 2 UNDER WAY <n> of 64`.

## What stays, whatever it looks like
The parent folder of each P (even if P's removal leaves it empty); every file and folder not in the list; every log, repository, worktree, quarantine folder, fixture and source copy; everything outside `tools/target` and `tools/tmp`; anything under `/private/tmp` other than your own scratchpad.

## Report
`df -g /Volumes/Laptop-DEV` before the first removal and after the last; the count removed (expected 64), the GiB by your PASS C sizes, each path left and why. Last line, alone: `DONE DISK-CLEAN-4`. Your brief's Stops section binds as written.
