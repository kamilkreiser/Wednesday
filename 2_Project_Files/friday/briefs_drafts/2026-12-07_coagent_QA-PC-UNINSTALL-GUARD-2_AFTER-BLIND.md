AFTER-BLIND FILE for the QA-PC-UNINSTALL-GUARD-2 check. Do NOT read before your BLIND LIST PCUG-2 is in STATUS. Write in STATUS the `date` at which you first opened this file (the blind list's close is the line before it).

The round's head is `93b23375a3caf5f1dfd6ff3c638e39472ae8ef63` (`H`); `C1` = `adc15d9ccfa8d411f0fa395078cc2c20b02d8363` (W1-W6); `BASE` = `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`. Names as in your brief (`hk`, `pk`, `rc`, `mn`, `BL`, `<lane-tmp>`).

Drafted for Friday on 2026-12-07 after the lane wrote READY. Everything below is the drafter's: readings, none a finding until your run shows it. Line numbers are at `H` [READ by `git show`/`diff`/`log`/`ls-remote`/`cat-file` in `<repo>`, and by `ls`/`stat`/`grep` of the logs in `<lane-tmp>`; read verbs only; nothing built or run by the drafter].

**Read now, whole:** the lane's order `<bd>/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_brief.md` (101 lines) and the lane STATUS. Earlier notes this round answers: `<rev>/gate_PC_UNINSTALL_GUARD_R2_verdict.md` lines 75 (LR2-1), 79 (CR2-1), 80 (CR2-2), 81 (CR2-3); `<rev>/gate_PC_UNINSTALL_GUARD_verdict.md` lines 58-59 (D-7, D-8) and 109-112 (Note C3).

## Facts (drafter's reads)
- `ls-remote origin pc-uninstall-guard-2 main`: branch = `H`, main = `BASE`. `cat-file -t H`: commit. `log BASE..H`: two commits, `C1` (parent `BASE`) and `H` (parent `C1`), no merge; author dates one second apart.
- `diff --stat BASE H`: `BL` +5, `pk` +71/-7, `hk` 3/3, `rc` +15; four files. `git diff --stat C1 H`: `BL` only.
- `hk` is 204 lines at `BASE` and at `H`; lines 1-154 and 158-204 compared equal (`cmp` of `sed -n '1,154p;158,204p'` of both). `const KL` and `const KE` appear in the diff as context lines, not as `+`/`-` lines.
- `BL`: 2136 lines at `BASE`, 2141 at `H`; the one hunk is `@@ -2134,3 +2134,8 @@`, `+` lines only.
- `git diff --stat f576d97e17c07093ec90d34a9c48d51871fc5964 BASE` over `hk`, `pk`, `rc`, `mn`, `src/datadir.rs` printed nothing, so the R2 check's `P.log` (24 `fired` lines) ran these files as they stood at `BASE`.
- `rc` holds 15 `#[test]` at `H` (`grep -n`); the round added none.

## 1. Readings of the diff
- **G5b** (`pk:344-363`): over `code(s)`, each line's lower-cased words joined by one space; counts lines that CONTAIN `readenvstr` and `strcpy $coagenthome`; each must be 1. Placed after G5a (`pk:324-343`), before the empty-USERPROFILE rule (`pk:364`). At `H` the counts are 1 each (`hk:43`, `hk:47`; the lane's green run is its evidence; REASONED by the drafter).
- **G7** (`pk:476-484`): over `lines` (= `code(s)`, `pk:368`), the FIRST word lower-cased equal to `!define`. Between G5 (`pk:464-475`) and G6 (`pk:485-489`), as ordered.
- **Quoted switch** (`pk:380-381`): rustfmt split the condition over two lines; the compare is `x.trim_matches('"') == "/r"` on lower-cased words. Message unchanged.
- **G6** (`pk:487`) is unchanged by the round; control 26 (`pk:695-703`) is the only control whose line ends in `\` plus a space.
- **Controls 25-28** (`pk:684-713`), in the `controls` vec; the loop (`pk:715-723`) asserts `assert_ne!(m, s)` (the edit changed something), `expect_err` (it fired) and `e.contains(rule)` (contains, not starts-with). the comment `Red controls 12-24` (`pk:550` at `BASE`) is now `12-28` at `pk:584`; header `pk:28-30` names G5b, G7, quoted `/r`, controls 25-28.
- **D-1** (`rc:352-395`): `struct Restore<'a>(&'a Path)` and its `Drop` (`rc:361-366`) are declared inside the test after the chmod (`rc:359`); bound `let _restore = Restore(&sub);` (`rc:367`). `w`, `sub`, `link`, `before` are declared before it; `grep -n -i 'impl drop'` finds only `rc:362`, so nothing declared earlier acts on `sub` on unwinding. The explicit restores stay (`rc:369`, `rc:378`). The new assert `assert_eq!(s.code, Some(3), …)` is `rc:380-386`, before `says_error` (`rc:387`).
- **`mn:336`** is the `3` after `println!("error: {e}");` (`mn:335`) in the `Ok(Err(e))` arm.

## 2. Expected outcomes (REASONED from `git show H:pk` and `H:rc`; nothing run)
- **RF25**: first failure `RED CONTROL 25 (strcpy, two spaces, $CoAgentHome in the middle of an IfThen line) did not fire: ()`, after 24 `fired` lines. **RF27**: `RED CONTROL 27 (...) did not fire`, after 26. **RF28**: `RED CONTROL 28 (...) did not fire`, after 27.
- **N1** (no space collapse): control 25's two spaces no longer match: red on 25. **N2** (`starts_with`): `hk:43` and `hk:47` still count 1; control 25 does not start with the needle: red on 25. **N4** (no lower-casing): `hk:43` and `hk:47` count 0 on the real file: red at `pk:497` `check(&s).unwrap()` with `G5b: "ReadEnvStr" is in 0 code lines`, zero `fired` lines.
- **N3** (G5b's `readenvstr` row gone): no control writes a second `ReadEnvStr` (any form): **expected to SURVIVE (green, 28 fired)**. A mid-line lower-case `readenvstr` would then pass the old loop (case-exact), G5a (first token) and G5b.
- **N5** (G7 case-exact): control 27 is lower case `!define`: **expected to SURVIVE**. `!DEFINE CG CoAgentGuard` would then pass.
- **N6**, **N7** (one-sided trim): `"/r"` becomes `/r"` or `"/r`: red on 28.
- **N8** (no trim; the lane's `mut3`): red on 26 after 25 `fired`. **N9** (trims tabs only): control 26 ends in a space: red on 26; control 24 ends at `\` and still fires.
- **K25** (`strcmp`): nothing counts `strcmp $coagenthome`: red on 25. **K26** (no backslash): red on 26. **K27** (`!undef`): no rule sees `StrCpy $${CG} 0`: red on 27. **K28** (`/x`): red on 28.
- **MR1**: D-1 fails at `rc:380:5` (`left: Some(0)`, `right: Some(3)`); rows 11 and 12 and `outside_the_profile` fail too (the lane's `mut6` shows four failed, 11 passed).
- **MR2** (`let _ =`): the guard drops at once and sets 0o700, so `symlink_metadata(&link)` succeeds and the test takes the root-skip branch (`rc:368-373`): **expected 15 passed, green, one line `SKIPPED D-1: running as root`** although `id -u` is 501. The only sign is the SKIPPED line; your T run's count of it is the order's acceptance.
- **MR3**: D-1 fails on `qg MR3`; the guard restores the mode; the second `find` prints nothing; the first prints the left `sub`. **MR4**: the second `find` prints `sub` (the control); after `chmod u+rwx`, nothing.

## 3. Drafter's findings on the lane's order (faults in the order are the coordinator's)
- **CF-1 (Note). Base checks 1 and 2 compare `BASE` with itself.** Order step 1 runs `merge-base --is-ancestor fcfe303… fcfe303…` and step 2 `diff --stat fcfe303… fcfe303…`: neither can fail: with the cites read at `BASE` itself they are empty checks. That main had not moved is shown by step 1's first command (`ls-remote origin main` must print `fcfe303…`), which can fail and passed (lane STATUS line 10). Fix in the template: when the cite sha is `BASE`, drop the two empty checks; when it differs, compare it with `ls-remote` main.
- **CF-2 (Note against the coordinator, by Friday's rule, arm b; a later round). G5b's `readenvstr` row has no red control** (N3). The order asked for both rows and one control (25, `StrCpy`). Fix: control 29, a mid-line lower-case `readenvstr` (e.g. `${IfThen} 1 = 1 ${|} readenvstr  $CoAgentHome TEMP ${|}` after the same anchor), asserting `G5b:`.
- **CF-3 (Note against the coordinator, by Friday's rule, arm b; a later round). G7's "any case" has no control** (N5). Fix: control 27 written `!DEFINE`, or a second control.
- **CF-4 (Note against the coordinator, by Friday's rule, arm b; a later round; UNVERIFIED in NSIS, and the check does not test it). The quoted-switch rule trims double quotes only.** NSIS also quotes strings with `'` and `` ` `` (drafter's knowledge of NSIS syntax, not read at source here), so `RMDir '/r' "$CoAgentHome\plugin"` passes `pk:381` (REASONED). The order fixed the form `trim_matches('"')`. Test-only fix: trim all three quote marks, with a control.
- **CF-5 (Note against the coordinator, by Friday's rule, arm b; a later round; UNVERIFIED in NSIS, and the check does not test it). G7 sees `!define` only.** Other ways to make a name for `$${X}`: a macro parameter (`!macro M X` … `StrCpy $${X} 0` with `!insertmacro M CoAgentGuard`), `!searchreplace`, `!searchparse` (drafter's knowledge; not read at source). None is caught by G4 or G7 (REASONED). Whether NSIS builds a variable this way at all is the open PC item D-7.
- **CF-6 (Note against the coordinator, by Friday's rule, arm b; a later round; pre-existing gap; the check does not test what NSIS does with these forms). No rule pins every code line naming `$CoAgentHome`**, as G5 does for `$CoAgentData`. G5b counts `StrCpy`/`ReadEnvStr` only, so another writer (`GetFullPathName $CoAgentHome …`, `Pop $CoAgentHome`, `StrCpy "$CoAgentHome" …` if NSIS takes a quoted name) passes (REASONED). CR2-1 (R2 verdict line 79) named this as the other fix; the order chose the counts.
- **CF-7 (Note against the coordinator, by Friday's rule, arm b; a later round). The root-skip branch cannot tell root from a chmod that did not bite** (MR2): it says `running as root` without reading the uid. Pre-existing in the D-1 test's design.

## 4. The seat's claims worth attacking
Friday's observation (to be tested, not assumed): by the seat's pane the lane took about six minutes of work. **What the logs show (drafter READ `stat` and `grep`):** in `<lane-tmp>`, mtimes run in this order: `run1.log`-`run4.log` within about 30 seconds of each other, `rc1.log`, `clippy.log`, `clippy2.log`, `run5.log`, `rc2.log`, then `mut3.log` and `mut6.log` about 11 seconds apart (the mutants ran after the commit, perhaps side by side). `Compiling` line counts: `run1` 294, `run2`-`run5` 1 each, `rc1` 118, `rc2` 1, `clippy` 188, `clippy2` 0 (it holds one `Checking coagent-app` line and `Finished … in 0.45s`), `mut3` 294, `mut6` 118. `clippy.log` ends `Finished … in 20.06s`. So fresh builds on this machine finish in tens of seconds, and six minutes fits the logs. Your own `Finished` lines are the measure; take this as a reading.

Claims in the lane STATUS with NO quoted output behind them (re-run these first):
1. Runs 1-3: failing lines quoted, but no `Compiling` line, no `Finished` line, and no `rustc --version` per run (the order's Runs section asks each `Compiling` line).
2. Run 4: "rc 0, ok. 1 passed, 28 lines hold fired": no line quoted. The final pin run (`run5.log`) is named only as "Pin test (B/ta)".
3. "Controls 1-24 fired" in run 1 and "No control fired on another rule's message": summaries, no lines (the harness's `e.contains(rule)` assert makes a green run carry this).
4. The 28 `fired` lines with their rules: listed by rule, not quoted.
5. fmt's first pass "rc 1 on two of my own lines": no log named, no output; the fix "by hand to rustfmt's shape".
6. fmt and clippy rc 0, four times: no `Checking`/`Finished` line quoted; `clippy2.log` shows only `coagent-app` checked on the shared target.
7. `mut3`: no `Compiling … (<lane-tmp>/mut3/…)` line quoted in STATUS (the log holds one for `coagent-app`).
8. `mut6`: no `Compiling` line quoted in STATUS (the log holds two for `coagent-daemon` from `mut6`); its failure message is quoted with `...` in place of the path.
9. W6's guard: "proof by reading" only (your MR2-MR4 test it).
10. "heavy_runs printed 1 every time" and the `df` figures (given as ranges): no per-run output.
11. "Main did not move … ls-remote at 21:23:44": a typed clock time; your step 0.4 is the evidence.
Claims WITH quoted output: base checks; the W1 grep (five, then none); the four red lines; the W6 mutant's `panicked at … redirect_check.rs:380:5`; `test result: ok. 15 passed`, `SKIPPED D-1` count 0, `id -u` 501; the scope check and its control; `ls-remote` after the push.
Also attack: the lane passed `<wt>` into `bash -c` as `$0`/`$1` instead of the order's literal (said in its STATUS line 6).

## 5. FRIDAY'S RULINGS (hers; these bind you)
1. Nothing in this lane changes product code. A finding that needs a product change is a **Note for a later round**. The check does not test what NSIS does with any form (no `makensis`, no Windows build, nothing on the PC) and says so in the verdict; a finding resting on NSIS behaviour is UNVERIFIED.
2. **RATING RULE (Friday's).** (a) Something the LANE BRIEF asked for that is absent, wrong, or whose own asked proof does not hold on the head (a control that does not fire on its rule, a rule that does not bite when the brief's own red-first or mutant is repeated, a scope breach, a changed code line of `hk`, a changed owner sentence): **Major, and the verdict is NO GO.** (b) A test gap inside the four files that the lane brief did NOT ask to close (for example a surviving mutant of a rule half that the brief gave no control for): a finding **AGAINST THE COORDINATOR, rated Note**, carried to a later round; it does not by itself stop a GO WITH NOTES. (c) A false or unsupported sentence in the lane's STATUS, with the head right: **Minor**. This replaces the earlier wording that called any test gap inside the four files a fix round: a fix round holds for arm (a) alone.
3. CF-4, CF-5 and CF-6 are Notes for a later round (arm b). You do not test what NSIS does with them, and you say so.
4. The split of targets (pin-test mutants share `Q/TP`, one at a time; `rc`/`mn` mutants each an own empty target), aim 45 / bound 90, the last-line form, MR2-MR4 and K25-K28 stand as in your brief. You may READ `<lane-tmp>`'s logs in section L alone, after opening this file; you write nothing there.

**The ratings, by Friday's rule:**
P-1. A path outside the four files, a code line of `hk` changed, `hk` not 204 lines, an owner sentence or `const KL`/`KE` changed, a mark left, a `BL` line other than the five appended changed: Major, NO GO, by Friday's rule, arm (a).
P-2. A survivor among RF25, RF27, RF28 (the brief's red-first repeated), N8 (the brief's W3 mutant), K25-K28 (an asked control not firing on its own text), and N1, N2, N4, N6, N7, N9 (each caught by an asked control, 25, 26 or 28, or by the real file under the brief's "any case"): Major, NO GO, by Friday's rule, arm (a). N3 and N5 surviving (CF-2, CF-3: rule halves the brief gave no control for): Note against the coordinator, by Friday's rule, arm (b).
P-3. MR1 not failing at the new assert (`rc:380`), or MR3 leaving a folder without `u=rwx` (the guard the brief asked for does not hold): Major, NO GO, by Friday's rule, arm (a). MR2 surviving (CF-7): Note against the coordinator, by Friday's rule, arm (b).
P-4. A lane STATUS sentence that is false or has no output behind it, with the head right: Minor, by Friday's rule, arm (c). If your run shows the head wrong as well: arm (a).
P-5. A blind-list survivor that the lane brief did not ask to cover: Note against the coordinator, by Friday's rule, arm (b); never against the lane.
P-6. A control among 1-24 firing on another rule than the lane brief's Runs list gives it: Major, NO GO, by Friday's rule, arm (a). The same rule with bytes differing from the R2 `P.log`: no arm fits; record it as a Note and say so (Friday has not ruled this case).
CF-1 (the order's base checks compare `BASE` with itself) is not a test gap: Note against the coordinator, outside the three arms.
