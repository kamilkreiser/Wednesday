This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat PACKAGING-2 only. It CORRECTS ADDENDUM-3 (PART 2a) after a second reader laid it against the code at `ae0714e`, your brief and ADDENDUM-1. Where this file and ADDENDUM-3 differ, this file wins. Report under "## ADDENDUM-4" in `STATUS_PACKAGING_2.md`: say first what you had already done under ADDENDUM-3 that this changes. If you already edited or committed anything this file now forbids, do NOT revert by yourself: end on `STOP Q<n>` and say what.

The reader's file, to read whole: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PACKAGING-2_ADDENDUM-3_second-reader_findings.md` (11 findings). UNVERIFIED BY THE COORDINATOR: she read that file whole, not the code. The code wins where it disagrees; say so in STATUS.

# The coordinator's rulings on the eleven findings

1. **WITHDRAWN BY NAME: "and append to `BACKLOG.md`" and "amend that BACKLOG line by an appended line".** Ruling C of your brief stands: you commit no BACKLOG words. The scope is the TWO files only. If a fix closes or changes the reused-number line, append a line to the MERGE-IN BACKLOG text in your STATUS.
2. **WITHDRAWN BY NAME: "The network: none".** Your brief's rule stands: crates.io only.
3. **Minor 2's row is NOT a behavioural test inside `pk_scripts.rs`.** That file stays "read as text (none is run here)". In it: a text rule that pins the shape of the fix, with a red control on its own assertion. The case table's printed lines come from stand-in runs in your own build folder (the check's `l2world.sh` and `l2run.sh` may be copied there, never committed), and before any such run you show `command -v hdiutil` resolving to the stand-in. What this gives up: a committed row that proves the behaviour; the independent check will run the stand-in scenarios itself.
4. The L-2 rule and controls 10 and 11, and the new 10b, MAY be rewritten where a fix changes the lines they match. Each must still fire on its own assertion, quoted in STATUS. If you choose the `image-path` shape: records separated by newlines, never by word splitting, and the stand-in's target folder contains a space.
5. The case table gets a SIXTH row, in this round: `hdiutil info` fails inside the trap. The closing lines must then say the check could not be made, never "no image … is attached".
6. Note 3: the script exits 1 (the header's "a step or a check failed"), with a `package-mac.sh` line naming what failed; not `refuse` (which exits 2). One stand-in run row in STATUS; the L-2 record rule and control 11 follow the new line.
7. Note 5 covers BOTH pins: `MAC_PIN` gains the Mac "differs" line and `WIN_PIN` the PC one, each with its own red control, all inside `pk_scripts.rs`. `package-windows.ps1` is not touched.
8. Control 10b applies K-4's exact edit (`package-mac.sh:144` to `echo "$d"`) and asserts that its error names the filter.
9. The scope check before the stop line: `git diff --name-only ae0714ec1b16b2dc87dd3c03707b38e61030c5b1...HEAD | /usr/bin/grep -v -E '^apps/desktop/(scripts/package-mac\.sh|src-tauri/tests/pk_scripts\.rs)$'` prints nothing, with one control line showing the same grep prints a planted other path.
10. Comments in the two files that describe a line you change are updated in the same commit. Note 6's other words stay out.
11. Of your brief's section 6, PART 2a needs: the suite from a fresh copy of the head with its own target, a `Compiling coagent-app` line from that copy, and every red control's line quoted. The clean-clone run, the licence runs and the byte scan are not needed for this round (a script and a test file); the coordinator's own app check runs before any merge.

Everything else in ADDENDUM-3 stands: the branch `packaging-2a` from main `ae0714e`, the item order, stand-in `hdiutil` only, no for-owner build, the stop line `READY FOR QA PACKAGING-2A` with the head sha on the line above.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.
