SECOND READER on `2026-12-07_coagent_PACKAGING-2_PART2b_brief.md`, 2026-12-07. Read verbs only, at `f3900ec`; nothing built or run. [READ] = verified by reading the source named; [DR] = reasoned.

## Findings

1. **Lane brief section 5 lines contradicted without being named overtaken** (the class Friday looks for first). WHAT BINDS keeps "the lane brief … section 5" whole, and only PART 1 items, the PART 2 outline and ADDENDA 2, 3, 5 are overtaken. But:
   - Lane brief :131 "Push only `packaging-2`." / PART 2b :18 "Push `packaging-2b` only".
   - Lane brief :125 "Every changed copy is its own worktree in B with its own empty target." / PART 2b :64 "dev runs reuse `B/dev2a`" (the 2a target, STATUS_PACKAGING_2 :496, :538, built for another worktree).
   - Lane brief :127 floors "8 GiB and 2 GiB" / PART 2b :63-65 names 8 GiB only.
   Under RULED 7 a careful seat must `STOP Q<n>` on each. [READ] Fix: one addendum line: "Section 5's push line reads `packaging-2b`; dev runs use a new empty target `B/dev2b` (or: reuse of `B/dev2a` is allowed, by name); the 2 GiB floor on `/Volumes/Laptop-DEV` stands."

2. **"text rules only in `pk_scripts.rs`" contradicts item 4.** PART 2b :9 glosses ADDENDUM-4 rulings 3, 4, 10 so. Ruling 3 (ADDENDUM-4 :9) says only that `pk_scripts.rs` stays "read as text (none is run here)"; item 4 puts a new text rule in `pk_nsis_hooks.rs`. Ruling 10 says "the two files"; the round has three. [READ] Fix: "both test files stay text-only (no behavioural test); comments describing a changed line are updated in the same commit, in all three files."

3. **Item 2: control 18 probably cannot reach the new rule's own assertion as placed.** Items 1, 3, 4 name where their rule sits in `check()`; item 2 does not. The rewritten `DETACH_LOOP` rule (`pk_scripts.rs:341-346`) requires the NEW loop line once. Control 18 ("the old silent form") puts back `package-mac.sh:165` and so removes that line: if the new take-first rule sits after `:341`, or its window holds the loop line, control 18 fires on "leave alone", control 10's phrase. [DR from `pk_scripts.rs:189-352`: `check()` returns at its first failing rule] Fix: the new rule is a window over the take-first block only (`if ! new=…; then` … `fi`, not the loop line), checked BEFORE the `DETACH_LOOP` rule; control 10 replaces only the new loop line; control 18 asserts the new phrase and `!e.contains("leave alone")`.

4. **The stand-in harness writes into another seat's folder as copied.** PART 2b :41 sends the seat to the check's `l2world.sh`, `l2run.sh`. `gate_packaging_2a_tests/l2run.sh:4` is `Q=/private/tmp/qa-2a-d02748`, and `:7` sets `HOME` and `TMPDIR` under it. [READ] (The same trap was finding 6 against 2a.) Fix: "copy both to B (sha256 first), point `l2run.sh:4` at B, and write each change in STATUS before the first run."

5. **FINAL omits what RULED 4 keeps, and the suite script runs what it forbids.** RULED 4: "no licence runs by you; keep the byte scan". FINAL (:69-72) does not list the byte scan. The 82 control lines came from `B/tools/suite.sh`, which runs four `cargo deny … licenses` (STATUS_PACKAGING_2 :530); re-running it as is breaks RULED 4. [READ] Fix: FINAL adds "the byte scan (STATUS_PACKAGING :341)" and "the suite without its four licence runs".

6. **The scope check can print nothing for the wrong reason.** PART 2b :20 has no `-C '<worktree>'`, and the seat may not `cd`: run from any other folder, `git diff` errors to stderr and the grep prints nothing = a false PASS. The planted-path control pipes `printf` into the grep, so it cannot see this. [DR] Fix: `git -C '<coagent>/worktrees/packaging-2b' diff --name-only …`, and quote the unfiltered list (expected: the three paths) beside the empty output.

## Checked and sound
- THE SPLIT counts: `f3900ec...origin/{services,launch,wizard}` give 38, 30, 10 names with 0 of the three files [RAN read verbs].
- Item 1: `IMAGE_RECORD` = `pk_scripts.rs:116`, pins `package-mac.sh:142` only; `:140-142` is three consecutive code lines; no earlier rule reads `:140`, so control 17 (K-9) reaches the new rule; placed after `:328`, control 14 still fires on "device AND file".
- Item 2: `:165`, `:174`, `:175`, `:184`, `:185` as cited. All six table rows follow from the script with L1 taken first (the info calls after the bundler: L1, L2, `images_kept`, `images_gone`; `||` short-circuits at `:184`). World g in the 2a harness has disk91 under T, so "left alone disk91" holds. 6 + 5 = 11 rows.
- Item 3: `package-windows.ps1:100-106` are the seven pin lines; `:103` is the first `if ($code -ne 0) {`, and `:125`, `:160` continue on the same line; no rule before `pin_before_build(WIN…)` reads `:101-104`, so control 19 reaches the new rule; controls 13 and 16 fire first in `pin_before_build`.
- Item 4: `pk_nsis_hooks.rs:258-270`, comparison `:263`, check `:266`; `hooks.nsh:96`, `:113`, `:125` are the only code lines holding `$coagentowner` (the `Var` line has no `$`). N-a's `t[1]` is `"$coagentowner"` (quoted), `extra2`, and `\`/`1` for the three controls, so none is caught early; control 8 still fires at `:266`.
- Items 5a-d: every cited line exists and every edit is inside the closed list; `SKIP_DIRS` = `pk_identifier_one_place.rs:67`; `:40` and `:138` hold "8f2ead0"; STATUS :296-300 hold the README replacement.
- "82 plus six" = 88 (STATUS :530: 76 + 6). Control 10 is rewritten, not added. Note: the new `pk_nsis_hooks` controls 9-11 print the same "red control 9/10/11 fired" prefixes as `pk_scripts`; quote them per test binary.
- RULED 6: `hooks.nsh:128` is `RMDir /r "$CoAgentData"`.

## NOT READ
- `STATUS_PACKAGING_2.md` other than :1-16, :85-89, :288-300, :371, :416, :491-538, :589-590. The packaging-2b worktree and branch exist already; their content was not read.
- `env.sh`, `stage-programs.sh`, `heavy_runs.sh`; the 2A verdict's evidence logs; the ADDENDUM-3 second-reader file; ADDENDA 2 and 5.
