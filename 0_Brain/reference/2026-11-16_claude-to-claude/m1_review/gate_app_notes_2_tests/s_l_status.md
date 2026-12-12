
**(L)** 16:17:09 to 16:17:10, `Q/logs/l_rows.log`: every row as expected, every control fired. What it shows:
- `workfolder.rs:24-28` holds in each mode run (link, another real folder, nothing there, and the same two one folder further up).
- The `echo` corner (`plan.rs:220-221`): with `echo` a silent function the file refuses without its line, exit 1; with `echo` a function that is `exit 0` the file ends with exit **0**, nothing started. So "prints one line and exits 1" is false in modes 2 and 3; "before `exec`" holds in each. RULED 5 of the AFTER-BLIND: a Major against the lane (older code), not a NO GO.
- README:87 "with two exceptions": a function named `cd` that fails without a word gives a third: exit 1, no words at all, over a folder that is there. The order's words (RM87-NEW): against the coordinator.
- `plan.rs:214-217`: rows (i) to (iv) of the AFTER-BLIND hold for seven places of the byte in the list. The half before it, "one byte above 0x7F in any value would stop the list", is too wide: a valid letter (C3 A9) in UTF-8 and the byte E9 in an 8-bit locale stop nothing. The order's words (PL-NEW): against the coordinator. The name whose own value holds the byte is removed here (a Note; the doc does not speak of it).
- Uninstall modes (probe `zz_layout`): M-a, M-c the usual folder; M-d (through a link, another letter case, with `..`) the same folder on the disk but not equal by path, so condition (i) refuses and "a data folder elsewhere" is not what happened; M-e the other folder, words true; M-f `a/data` gives `a` (the words are true and of no use), `data` alone gives NO service (the AFTER-BLIND expected the folder `""`: a correction of it); M-g no service.

IN PROGRESS: the mutant chain m1 m3 a1 a2 a3 o1 o2 o3, one at a time (`Q/logs/m_*`)
