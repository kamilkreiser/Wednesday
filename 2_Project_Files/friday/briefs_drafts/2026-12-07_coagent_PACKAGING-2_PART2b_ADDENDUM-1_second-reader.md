# PACKAGING-2 PART 2b, ADDENDUM-1: six corrections from the brief's second reader

From Friday. For the seat PACKAGING-2 only. A second reader laid the PART 2b brief against your lane brief, ADDENDUM-4 and the code at `f3900ec`, and found six faults in the brief Friday sent you. Its file, read whole by Friday: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PACKAGING-2_PART2b_second-reader_findings.md`. Its readings are one reader's, UNVERIFIED by Friday: where the code or your own record says otherwise, say so in STATUS and do what they support. The faults are the coordinator's. Where you already did a step another way, do not redo it unless a line below says so; say in STATUS what you did. If you already wrote a `STOP Q<n>` on one of these under ruling 7, this is its answer.

## Lane brief lines overtaken BY NAME, for this round
- Section 5 "Push only `packaging-2`": in this round you push `packaging-2b` only. Never main.
- Section 5 "Every changed copy is its own worktree in B with its own empty target": it STANDS. The PART 2b brief's "dev runs reuse `B/dev2a`" is WITHDRAWN: use a new empty target of this round's own (for example `B/dev2b`). If you already ran against `B/dev2a`, say which runs, and repeat the ones your proofs rest on in the new target.
- Section 5's two floors, 8 GiB on the /private/tmp volume and 2 GiB on /Volumes/Laptop-DEV: both STAND. The PART 2b brief named one of them.

## Corrections
1. **WHAT BINDS, the gloss of ADDENDUM-4's rulings 3 and 10** ("text rules only in `pk_scripts.rs`", "two files"): read it as: both test files stay text-only (no behavioural test in either); comments that describe a changed line are updated in the same commit, in all three files of this round.
2. **Item 2, where the new rule sits:** the new rule is a window over the take-first block alone (from `if ! new=…; then` to its `fi`), not the loop line, and it is checked BEFORE the `DETACH_LOOP` rule. Control 10 replaces the new loop line only. Red control 18 must fail on the new rule's own phrase and its message must not hold "leave alone". If the test's order of checks makes that impossible, `STOP Q<n>` with the order you found.
3. **The stand-in harness:** `gate_packaging_2a_tests/l2run.sh` line 4 points at the 2a check's own folder and sets HOME and TMPDIR under it (the reader's read). Copy `l2world.sh` and `l2run.sh` into B (sha256 of each first), point the copy at B, and write every change you make to them in STATUS before the first run. Write nothing under `/private/tmp/qa-2a-d02748`.
4. **FINAL:** add the byte scan (ruling 4 keeps it). Run the suite WITHOUT its four licence runs; if your suite script cannot leave them out without an edit, edit your copy in B, say so, and give the count of control lines you then expect.
5. **The scope check:** run it as `git -C '<your packaging-2b worktree>' diff --name-only f3900ec28af9ea481ef8123a842ca453dc4878d8...HEAD` and quote the unfiltered list beside the filtered output, so an empty result cannot come from a command that failed.
6. **Counting the control lines:** the new controls 9 to 11 of `pk_nsis_hooks` print the same prefixes as controls 9 to 11 of `pk_scripts`: quote them per test program.

In STATUS, a section `## PART 2b ADDENDUM-1` saying, per line above: done / already so / not so because. Everything else in the PART 2b brief stands, with its stop line `READY FOR QA PACKAGING-2B`.
