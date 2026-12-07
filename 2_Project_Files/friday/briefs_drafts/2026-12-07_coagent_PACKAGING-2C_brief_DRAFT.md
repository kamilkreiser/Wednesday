From Friday (Kam's laptop coordinator), 2026-12-07. DRAFT for Friday to rule. READ WHOLE FIRST.

# PACKAGING-2C: three loose pins, the words, the carried list

New Opus seat PACKAGING-2C, no memory; CoAgent (personal).
- `<repo>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'`. Single-quote paths. Never `cd`.
- Tags:
  - [READ]: opened at main `f7a9381fe2dd04451c3d476aaf9653a6baabd085`.
  - [RAN]: the drafter ran it with read verbs today.
  - [REASONED]: not run.
- `pm` = `apps/desktop/scripts/package-mac.sh`; `ps` = `apps/desktop/src-tauri/tests/pk_scripts.rs`.

## Why
Read whole: `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PACKAGING_2B_verdict.md`. Two mutants survived with every test green [READ :50, :55, :80-82]:
- **k1**: an awk line before pm:143 cuts the path at a space and prints a false "no image … is attached".
- **k6**: `set -eu` silences the trap's "hdiutil info failed".

**k5** is caught only by a control's anchor (:54, :126). Every rule is text: `code()` drops blank and `#` lines and trims (ps:67-73), and `has_window` wants consecutive code lines (ps:174-176) [READ].

## Base, branch, files
- **BASE**: `git -C '<repo>' ls-remote origin main`, recorded in STATUS; expect `f7a9381…`. If it moved: `git -C '<repo>' diff --name-only f7a9381fe2dd04451c3d476aaf9653a6baabd085 <BASE> -- apps/desktop/scripts/package-mac.sh apps/desktop/src-tauri/tests/pk_scripts.rs` must print nothing, else `STOP Q1` (fires once, costs one addendum).
- **Worktree**: `git -C '<repo>' worktree add --no-track -b packaging-2c '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/packaging-2c' <BASE>`. The name is free [RAN].
- **Push** `packaging-2c` only. Never main, and no merge.
- **CLOSED LIST**: `apps/desktop/src-tauri/tests/pk_scripts.rs` only, for items 1-4.
  - Every pin is on lines BASE has (pm:42, :142-145, :168-172 [READ]), so `pm` is not on the list.
  - Any other file: `STOP Q<n>`, meanwhile continue the rest.
- **STATUS**: `coagent/5_Project_History/STATUS_PACKAGING_2C.md`. `STATUS_PACKAGING_2.md` is not yours.

## Items, in this order
Each new rule fails on its OWN message. Each red control asserts a phrase of that message, quoted in STATUS. Each pin says what the line before it, or a setting above it, can undo.

**1. P1: window from the awk program** (coordinator Note 1).
- **Rule**: `PATH_CAPTURE` (ps:157-161) gains pm:142 ``hdiutil info | /usr/bin/awk -v root="$target_real/" '``: window pm:142-145 [READ]. It stays at ps:361-366 with the same message, so control 17 holds.
- **Control 20 = k1**: `    { $0 = $1 " " $2 " " $3 }` after pm:142, whose anchor occurs once [RAN `grep -c -F`]. It must fail with "the path capture". No older rule sees it: the F-3 list (ps:311-319) and the IMAGE_RECORD count (ps:356) let k1 through.
- **Before it**: pm:140 `images_ours() {`. Rename it, define it elsewhere, and the window is still green [REASONED] (FOR FRIDAY 1-2).
- **Above**: pm:89 puts `$kit` first in PATH, so `hdiutil` is found by lookup. The stand-in needs that, so it is a limit to state, not a pin.

**2. P2: shell options** (coordinator Note 2).
- **Rule**, right after the NEVER loop:
  - `code(mac)[0] == "set -euo pipefail"`;
  - no other code line holds `pipefail` (any case) or `set +`;
  - message "(the shell options)".
- **Why**: a failed `hdiutil info` heads a pipe (pm:142), so pm:168, :181, :191 and :213 see it only through pipefail [READ; REASONED: `$(…)` inherits it].
- **Controls**: 21 = k6 `set -eu`; 21b `set +o pipefail` after pm:42; 21c `true` above pm:42.
- **At BASE**: pm:1-41 are all `#` lines; :42 is the only `pipefail`; there is no `set +` [RAN awk/grep].
- **Above**: comments only. `code()` drops the shebang, and pm:4 runs `bash`. `SHELLOPTS`/`BASH_ENV` act before :42 resets the options [REASONED].
- **Not caught**: `local -`, `eval`.

**3. P3: list and loop as one window** (coordinator Note 3).
- **Rule**: a 5-line const `DETACH_LIST` + `DETACH_LOOP` = pm:168-172 [READ]. Keep the 4-line rule (ps:374) and the loop rule (ps:380-386), and check the window AFTER the loop rule, message "(the list and the loop)". Controls 10 and 18 then keep their reasons (FOR FRIDAY 3).
- **Control 22 = k5**: `  new="$(images_ours)"` between pm:171 and :172, anchored on the loop line, which occurs once [RAN]. It must fail with "(the list and the loop)", not at an `assert_ne!`.
- **Before it**: pm:167 without `new` makes `new` global, which is harmless here. pm:166: a second `detach_ours` would be the one pm:208 calls [REASONED].
- **Above**: no `IFS` anywhere [RAN]; one set above would change pm:172's split (FOR FRIDAY 2).

**4. Words** (lane Notes, verdict :98-105).
- **W2**: ps:156 and :361 say "captured whole". Rewrite as "the awk program from its `hdiutil info` line to the record line, as one window (k1)".
- **Header**: a PACKAGING-2c paragraph at ps:21-31 (your words, tested against your head).
- **W3**: STATUS_PACKAGING_2.md:604 cites `:136-137` and `:28-31`; 2b changed pm:137-138 and :31-32 [RAN `git diff -U0`]. Correct it in your STATUS only.
- **W1**: DEFERRED.

**5. Carried list: reading only.**
- **Note 6** (`gate_PACKAGING_2_verdict.md:170`, W list :133-140; found true at 2B :86-90): re-read each at BASE and write closed/open. Open in `ps`: fix. Open elsewhere: `STOP Q<n>`.
- **C-3** (:179, "R1's value is pinned by no test"): the check is `plutil` on the owner's build. That build waits for SERVICES, LAUNCH and WIZARD, none of them on main [RAN `git log --oneline f7a9381..<head>`: 5, 2, 2]. Re-check the BACKLOG text (STATUS_PACKAGING_2.md:631-638) against BASE.
- **C-4** (:180, "README.md:108-112 still calls the old value the placeholder"): README is WIZARD's (lane ruling C). :108 is unchanged [READ]. Check that the replacement (STATUS_PACKAGING_2.md:296-300) still anchors at BASE.
- **Note 4**: DEFERRED.

## Runs and disk
- **Folder**: B = `/private/tmp/p3-<6 hex>`; one empty target per run.
- **Before each heavy run**:
  - `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh`;
  - `df -g /private/tmp /Volumes/Laptop-DEV`;
  - floors 8 and 2 GiB (the drafter read 64 and 85 [RAN]); below a floor: `STOP Q<n>`;
  - delete nothing.
- **Dev run** [UNRUN]: `CARGO_TARGET_DIR='<B>/dev2c' cargo test --locked --manifest-path '<wt>/apps/desktop/Cargo.toml' --test pk_scripts -- --nocapture`, the manifest form ps:100 uses.
- **Proof**: the in-test controls. BASE is green, and each rule shows red only through its control. No on-disk mutants (FOR FRIDAY 6).
- **Suite** [UNRUN]:
  - A fresh `git archive` into `B/fa2c`, target `B/fa2cT`. fmt `--check`, clippy `--all-targets -D warnings`, tests. No licence runs.
  - Copy `/private/tmp/p2-b22025/tools/{suite-nolic.sh,bytescan.py}` [RAN: present], sha256 first; changes go in STATUS before the run.
  - Control lines: 88 (2B :56) + 5 = 93. If BASE moved, count first. Quote per test program.
- **Nothing else**: no app build, no image, no `hdiutil`, no stand-in. crates.io only.

## Scope checks (unfiltered list beside each)
**S1** must print nothing:
```
git -C '<wt>' diff --name-only <BASE>...HEAD | /usr/bin/grep -v -x -F 'apps/desktop/src-tauri/tests/pk_scripts.rs'
```
[RAN, printf] `ps` alone printed nothing. `ps` + `pm` + `hooks.nsh` printed those two.

**S2**, same list through:
```
/usr/bin/grep -E '^(crates/coagent-daemon/(src/(main|datadir)|tests/(redirect_check|win_redirect_check|dn_help))\.rs|apps/desktop/src-tauri/(windows/hooks\.nsh|tests/pk_nsis_hooks\.rs))$'
```
It must print nothing. [RAN]
- `ps` alone: nothing.
- The seven guard files + `ps`: 7 lines.
- Over `f3900ec...f7a9381`: the `pk_nsis_hooks.rs` line.

## Final
- S1 and S2 with their controls.
- The suite's `Compiling coagent-app` line from your copy, every control line, `SUITE fail=0`.
- The byte scan.
- `ls-remote origin packaging-2c main`.
- STATUS every 20 minutes, last line `IN PROGRESS: …`.
- End: the head SHA alone on a line, then `READY FOR QA PACKAGING-2C`.

## DEFERRED UNTIL THE GUARD LANDS
Both are in `pk_nsis_hooks.rs`, which is in the guard's closed list.
- **W1** (2B :98-101): "`pk_nsis_hooks.rs:13-16` says more than the rule does. The comment says "(any case, any form)", and its limit names only `!define`. … Fix: drop "any form", and say "a name assembled by `!define` or a macro parameter (`$${X}`)"."
- **Note 4's remainder** (`gate_PACKAGING_2_verdict.md:162-164`): "Not counted: … `!define`". 2B :93 adds the macro parameter.

## RULED BY THE COORDINATOR
1. Order: P1, P2, P3; the word Notes; Notes 4 and 6, C-3, C-4.
2. Partition: PC-UNINSTALL-GUARD is building now with `hooks.nsh`, `pk_nsis_hooks.rs`, `crates/coagent-daemon/src/{main,datadir}.rs` and three daemon tests. Touch none of them. Items that need them are DEFERRED; S2 proves it.
3. Every pin answers the before/above question and has its own red control.
4. `STOP Q<n>` while you continue the rest. After any compaction, re-read this brief and your STATUS whole, and say so.

## FOR FRIDAY TO RULE
1. **P1's extent.** Ruled pm:142-145. Drafter: pm:140-146 (`images_ours() {` … `}`), which ties the awk to the name. Control 20b would be a rename.
2. **A P4 rule.** The three functions each defined once, and no `IFS` line; controls 23 (a second `images_ours`) and 23b (`IFS=,`). Drafter: yes.
3. **P3's shape.** Drafter: keep the 4-line rule plus the window. Replacing it would make control 10 fire on the wrong rule.
4. **W3.** Drafter: 2C STATUS only.
5. **Note 6, C-3, C-4.** Drafter: reading only. The owner build is not in this round.
6. **Seat's on-disk mutants.** Drafter: none; the check runs k1, k5 and k6.
7. **A moved BASE.** Drafter: go on if both files are unchanged.

## NOT READ / UNRUN
- Not read:
  - the guard brief beyond :76-109;
  - the evidence folders;
  - the PART 1 verdict outside :120-199;
  - pm:61-119 and :231-245.
- UNRUN: every cargo run, the suite, the byte scan, every control.
- Which rule fires first is [REASONED] from ps:217-469.

## FOR THE CHECK'S DRAFTER
Tell round (c)'s check to read only the closed list and the three line ranges (pm:42, :140-146, :166-172), then write its blind list in STATUS BEFORE it opens any item, control or case table. The list holds at least eight mutants, each with the rule predicted to catch it, covering for each range a line before, a line after, a setting above, a redefined function, `IFS` and `PATH`. Start and end times are written down, and the list closes no sooner than 10 minutes after it starts. Then the check reads the orders and runs its mutants on disk. A wrong prediction is recorded, never repaired.
