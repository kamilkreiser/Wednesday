From Friday, Sat 2026-12-12 09:55 AEDT. Seat DISK-CLEAN-4 only. ADDENDUM-2 to your brief `2026-12-12_coagent_DISK-CLEAN-4_brief.md`: PHASE 2, the removal. READ WHOLE. Friday read your PASS C method, controls and totals herself (STATUS lines 454 to 466 and 568 to 577) and rows 1 to 29 of its table; all 75 rows were read by a second reader, who also re-ran the checks of step 1 on all 64 at 09:51 (all passed).

## Authority
The owner's answer of 2026-12-12 09:04 on card `general-c2c-drive-14gb-scratch-95gb-1212` (your brief quotes it), in Friday's narrower reading of ADDENDUM-1: COMPILER OUTPUT alone. This addendum is the exception to the project's rule 3 (never delete: move to quarantine) for the directories it names and for nothing else.

## The directories of PHASE 2
Exactly the rows of your PASS C table whose last column begins `(i) candidate`: **64 directories, 25.51 GiB** (= 26746020 KiB, the sum of their `du -sk` figures in your `dc4/c.out`), the row marked F1-dir (`tmp/gb/04aa62/target-r5`) among them (it sits beside worktrees, not inside one; the scripts beside it name it only as a target folder, and no symbolic link anywhere under `tools/tmp`, `tools/target`, `worktrees` or `2_Project_Files` points into any of the 64).
NOT in PHASE 2, by name: the 11 class (iii) rows `target/pom`, `target/policy-mode-final-red`, `target/m2-policy-strict-scratch`, `target/policy-mode-start-red`, `target/qpcr2-616b8d/tools/cargo/registry`, `target/qpcr2-616b8d/tgt-head`, `…/tgt-M6`, `…/tgt-M1`, `…/tgt-base7`, `…/tgt-clippy`, `tmp/pob/b3a4b7/r2/tt_e_c0`; every class (ii) row (you found none); the six empty tags; `pn/d2c35f/target` and every other directory without cargo's tag; everything PASS C did not list.

Before any removal, write under a heading `## PHASE 2 LIST` in STATUS the 64 as a numbered list of FULL absolute paths, made by program from the table: the path column with its backticks taken off, prefixed with `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/`, in the table's order. Show by program, each with its output:
- the count is 64;
- the 64 RELATIVE paths (as in the table, no backticks), one per line, through `LC_ALL=C sort | shasum -a 256`, give `1940d6dfa6987f15a158d5ec53a16f1c1ee540a92770964fe2d29ff1c4164a2f`;
- no path is in the list twice; no path is inside another path of the list;
- none is one of the 11 paths named above;
- for each path, every component from `tools` down: it CONTAINS none of the brief's never-candidate names (`scanner-wire` … `peer`, the whole list) nor `quarantine`, `evidence`, `record`; it BEGINS with none of `qan qsw qkt qrn qdl qwz2 u-c1`; and it is not, as a whole component, any name of your PROTECTED list (with the `?` ones: `an`, `scanner`, `aun`, `dl`, `kt`, `rn`, `rln`, `sw`, `ph`, `la` and the rest). Expected: no hit. (The short forms `an` and `la` occur INSIDE `target-win-plant1`, `target-win-plant2` and `t-rel-pla`; that is not a hit under the whole-component test, and you need not report it.)
- the sum of their `du -sk` figures in `c.out` is 26746020 KiB. Do NOT sum the table's two-decimal GiB column: it gives 25.60 by rounding.
Any of these not as named: `STOP Q<n>`, nothing removed.
Keep your reference tag: copy `tools/tmp/ae5/f0011b/tgt/scratch/CACHEDIR.TAG` (itself in the list, row 60) into your scratchpad BEFORE the first removal, `cmp -s` the copy against the original once, and say where it is.

## Method, one directory at a time, in the list's order
For each path P of the list:
1. Re-run, each in its own command, and read the output before anything else: (a) `P/CACHEDIR.TAG` is a regular file and `cmp -s` against your scratchpad copy gives exit code 0 (read by itself); (b) `ls -1A 'P'`: every name is one of `debug`, `release`, `tmp`, `doc`, `CACHEDIR.TAG`, `.rustc_info.json`, `.rustdoc_fingerprint.json`, `x86_64-pc-windows-msvc`, and nothing else; (c) `find 'P' -mmin -1440 -print -quit` prints no line; (d) `lsof +D 'P'` prints no line (an extra check only: its silence on this volume is unproven; (c) is the guard); (e) P is a directory, and no component of P from `tools` down is a symbolic link (`test -L` on each).
2. All five as named: in the NEXT command, the one removal, exactly as in DISK-CLEAN-3: `rm -rf '<P>'` with P's full literal path in single quotes and nothing else in the command: no variable, no wildcard, no loop, no command substitution, no trailing slash, no second path. Read its exit code by itself. Then `ls -d '<P>'` in a command of its own: it must fail with "No such file or directory". Only then is P counted as removed.
3. Any of (a) to (e) not as named, or P already missing before you act: leave it, write which line failed with its output (or "missing before removal"), go to the next path. That is not a STOP, and a missing P is not counted as removed.
4. The removal exits non-zero, OR is refused by a hook, OR `ls -d` still shows P afterwards (P partly removed or untouched): `STOP Q<n>`, quoting the command's words and the output of `ls -1A '<P>' | head -20`. Do NOT run the removal again, do not rephrase it, do not touch the next path.
Never chain a removal after a check in one command.
After every tenth removal: `df -g /Volumes/Laptop-DEV` and one STATUS line (how many removed, how many left as failed, the free figure). While you work the last line is `PHASE 2 UNDER WAY <n> of 64`.

## What stays, whatever it looks like
The parent folder of each P (even if P's removal leaves it empty) and every sibling of P (for `target/windows/x86_64-pc-windows-msvc`: `_logs`, `release`, `.rustc_info.json` stay); every file and folder not in the list; every log, repository, worktree, quarantine folder, fixture and source copy; everything outside `tools/target` and `tools/tmp`; anything under `/private/tmp` other than your own scratchpad.

## Report
`df -g /Volumes/Laptop-DEV` before the first removal and after the last; the count removed (expected 64), the GiB by your PASS C `du -sk` figures, each path left and why. Last line, alone: `DONE DISK-CLEAN-4`. Your brief's Stops section binds as written.
