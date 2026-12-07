BLOCKERS 1, FIXES 9, NOTES 6

### REPLACE 1 [check_brief] (blocker: `grep -n` prefixes the line number; `const KL` is `pk:60` at BASE and `pk:63` at H (3 header lines added, diff hunk `@@ -17,7 +17,7` / `@@ -25,6 +25,9`), so `cmp` differs on an unchanged line and B-1 gives a false NO GO)
<<<OLD
`/usr/bin/grep -n -F -e 'const KL'` (and `KE`)
OLD>>>
<<<NEW
`/usr/bin/grep -F -e 'const KL'` (and `KE`; no `-n`: the line's number moves when the header comment grows, and a number prefix would make `cmp` differ on an unchanged line)
NEW>>>

### REPLACE 2 [check_brief] (fix: P and RC have no literal and no `--manifest-path`; without one cargo runs against the seat's working folder. The R2 model spelled both, R2 check_brief line 34; lane order lines 86-88)
<<<OLD
**P** the pin test; **RC** `cargo build --locked --workspace --bins` then the `redirect_check` test with `--nocapture`; **F** `cargo fmt --all --check` and `cargo clippy --locked --workspace --all-targets -- -D warnings`, each for `Q/h/Cargo.toml` and `Q/h/apps/desktop/Cargo.toml` (four runs).
OLD>>>
<<<NEW
**P** `cargo test --locked --manifest-path "Q/<copy>/apps/desktop/Cargo.toml" --test pk_nsis_hooks -- --nocapture`; **RC** `cargo build --locked --workspace --bins --manifest-path "Q/<copy>/Cargo.toml" && cargo test --locked -p coagent-daemon --manifest-path "Q/<copy>/Cargo.toml" --test redirect_check -- --nocapture`; **F** `cargo fmt --manifest-path "M" --all --check` and `cargo clippy --locked --manifest-path "M" --workspace --all-targets -- -D warnings`, `M` each of `Q/h/Cargo.toml` and `Q/h/apps/desktop/Cargo.toml` (four runs). Here `<copy>` is `h`; a mutant uses its own copy.
NEW>>>

### REPLACE 3 [check_brief] (fix: `cargo fmt --check` prints no `Compiling` or `Finished` line, so as written the two fmt runs never "count", are redone once, then STOP (section 7). Clippy is fine: daemon and app both have a `build.rs` (ls-tree at H), and the lane's fresh clippy.log holds `Compiling coagent-daemon`)
<<<OLD
quote that line and the `Finished` line for each run.
OLD>>>
<<<NEW
quote that line and the `Finished` line for each run. A `cargo fmt --check` run compiles nothing and prints neither line: it counts by its rc and its output, quoted (section 7's redo rule does not apply to it).
NEW>>>

### REPLACE 4 [check_brief] (fix: contradicts step 0.4, which runs `ls-remote origin` over the network)
<<<OLD
before the first build, nothing else on the network.
OLD>>>
<<<NEW
before the first build; nothing else on the network but step 0.4's `ls-remote`.
NEW>>>

### REPLACE 5 [check_brief] (fix: `diff -r` never prints one line (header, `NcN`, `<`, `---`, `>`); a literal seat may take a 5-line diff as a failure)
<<<OLD
kept in `K_diffs.txt`, one line each (two for MR4).
OLD>>>
<<<NEW
kept in `K_diffs.txt`, each showing one changed line (two for MR4).
NEW>>>

### REPLACE 6 [check_brief] (fix: the edit text is not unique; the same whole line stands at pk:334, 354, 379, 415 (grep -n -F at H); an editing tool matching by text refuses or edits the wrong one)
<<<OLD
- **N4** `pk:354` `.map(str::to_lowercase)` → `.map(str::to_string)`.
OLD>>>
<<<NEW
- **N4** `pk:354` (inside G5b's loop) `.map(str::to_lowercase)` → `.map(str::to_string)`; the same line stands at `pk:334`, `pk:379` and `pk:415`: leave those, find this one by its number.
NEW>>>

### REPLACE 7 [check_brief] (fix: `            3` is the whole of mn:336 AND mn:340 (Timeout arm); `grep -c -x -F` = 2 at H)
<<<OLD
- **MR1** (the order's mutant) `mn:336` `            3` → `            0`.
OLD>>>
<<<NEW
- **MR1** (the order's mutant) `mn:336` `            3` → `            0`: the `3` right after `println!("error: {e}");` (`mn:335`); the same text stands at `mn:340`: leave it.
NEW>>>

### REPLACE 8 [check_brief] (fix: leak; "every `SKIPPED` line" tells the seat MR2's answer (AFTER-BLIND section 2, CF-7) before its blind list. Neutral form)
<<<OLD
Quote `test result:` and every `SKIPPED` line.
OLD>>>
<<<NEW
Quote `test result:` and every line holding `D-1`.
NEW>>>

## AFTER-BLIND BLOCKS

### REPLACE 9 [AFTER-BLIND] (fix: CF-1 is half false. Lane order step 1's FIRST command, `ls-remote origin main` must print `fcfe303…` (order line 14), can fail and does show main had not moved; it passed (lane STATUS line 10). Only the merge-base and diff are empty checks; its proposed fix is what that command already does)
<<<OLD
neither can fail, so neither shows that main had not moved since the cites. It held this time (main = `BASE` at `H`). Fix in the template: compare the drafter's cite sha with `ls-remote` main.
OLD>>>
<<<NEW
neither can fail: with the cites read at `BASE` itself they are empty checks. That main had not moved is shown by step 1's first command (`ls-remote origin main` must print `fcfe303…`), which can fail and passed (lane STATUS line 10). Fix in the template: when the cite sha is `BASE`, drop the two empty checks; when it differs, compare it with `ls-remote` main.
NEW>>>

### REPLACE 10 [AFTER-BLIND] (fix: Friday's rulings say "you do not test NSIS" only for CF-4/5/6 (ruling 3); the second reader's brief asks it to stand as hers in general)
<<<OLD
1. Nothing in this lane changes product code. A finding that needs a product change is a **Note for a later round**.
OLD>>>
<<<NEW
1. Nothing in this lane changes product code. A finding that needs a product change is a **Note for a later round**. The check does not test what NSIS does with any form (no `makensis`, no Windows build, nothing on the PC) and says so in the verdict; a finding resting on NSIS behaviour is UNVERIFIED.
NEW>>>

## NOTES
1. Leaks the blocks do not cure (brief, read whole before the blind list): section 4 lists **N3** ("`("ReadEnvStr", "readenvstr"),` made blank") and **N5** ("`w == "!define"`"), the two expected survivors (CF-2, CF-3), among biters; **MR2** ("`let _ = Restore(&sub);`") is CF-7. Section 1(a)'s categories "quoted name, another instruction than `StrCpy`/`ReadEnvStr`" point at CF-6, "the forms of its switch" at CF-4, "a name built by the preprocessor" at CF-5. The R2 model also listed its mutants in the brief (R2 check_brief lines 41-47), so this is precedent, not new: see FOR FRIDAY 1.
2. `scripts/env.sh` at H sets no `RUSTFLAGS`: N1 (leaves `t` unused), MR3 (unreachable code after the panic) and MR4 (tuple field never read) build with warnings only; their expected outcomes stand.
3. MR4's `find ... ! -perm -u=rwx` will also print "Permission denied" for entries inside the 0o400 `sub` and exit non-zero; the brief asks the `ls -laR` stderr quoted for MR3 only. Expected noise, not a failure.
4. Section 7 "Never ... remove a file": the rc tests themselves call `remove_dir_all` on their own scratch under `Q/<target>/tmp/rc` (rc:45-51). True for the seat, not for the program it runs.
5. Section 0.4 reads "its last two non-empty lines only" of the lane STATUS; the brief names no tool for it (read tool with offset, or `tail`): fine, but a seat may read the whole file to find them.
6. Item 3 holds at source everywhere I read (list below); no wrong number found beyond the uniqueness faults in REPLACE 6-7.

## CHECKED AND HOLDS
- Facts: ls-remote branch = H, main = BASE; H parent adc15d9, its parent BASE; author dates 21:22:41/42; `diff --stat BASE H` = BL +5, pk 78 (+71/-7), hk 6 (3/3), rc +15; `C1..H` BL only; local `refs/heads/pc-uninstall-guard-2` = H (the `git fetch '<repo>' pc-uninstall-guard-2` works); BL 2136 -> 2141, one hunk `@@ -2134,3 +2134,8 @@`; `f576d97..BASE` over hk, pk, rc, mn, datadir.rs empty; R2 verdict head = f576d97; R2 P.log 24 `fired` lines, Compiling line from `qg-7e84ce/h`.
- Every pk/rc/mn/hk line number in both files at H: 216-491, 324-343, 344-363, 348, 354, 355, 364, 368, 380-381, 464-475, 476-484, 481, 485-489, 487, 497, 584 (550 at BASE), 684-713, 689, 695-703, 699, 706, 711, 715-723, 28-30; rc 352-395, 359, 361-367, 368-373, 378-387, 380 (assert at 380-386), 15 `#[test]`, `impl Drop` only at 362; mn 335-336; hk 43, 47, 155-157, 168, 171, 204 lines. BASE's five "awaiting the owner" lines: hk:156, pk:20, 58, 61, 544.
- Every mutant's edit text occurs at its line; unique except N4 and MR1 (REPLACE 6-7). Expected outcomes follow from the code: RF25/27/28 red on their own control after 24/26/27 `fired`; N1, N2 red on 25; N3, N5 survive; N4 red at pk:497 with 0 `fired`; N6, N7 red on 28; N8, N9 red on 26; K25-K28 red on their control; MR1 at rc:380:5 plus rows 11, 12 and outside (rc:172/422); MR2 `let _ =` drops at once, root-skip, 15 green with one SKIPPED line; MR3 restored, MR4 left 0o400.
- Paths: verdict and tests folder names follow the R2 pattern and do not exist yet (`ls` filtered by `guard_2` prints nothing); `STATUS_QA_PC_UNINSTALL_GUARD_2.md` does not exist; `heavy_runs.sh` exists; `<proj>/tools/cargo` and `rustup` exist; `<lane-tmp>` holds the eleven logs named in section L; AFTER-BLIND section 4's Compiling counts (294,1,1,1,1,118,1,188,0,294,118), `clippy2` and `20.06s`, mut3/mut6 Compiling lines all read true.
- Last-line forms, aim 45 / bound 90, "for the owner" naming no Windows build, no makensis, nothing on the PC: present. Rating rule arms (a)(b)(c) stand as Friday's, ruling 2; lane tmp logs readable only in section L after AFTER-BLIND: brief line 69 and ruling 4.
- Absolutes checked true: "no control writes a second ReadEnvStr", "control 26 is the only control whose line ends in `\` plus a space", "grep finds only rc:362", hk has no `!define` and no `readenvstr`/`strcpy $coagenthome` beyond 43/47, "the round added none" (`#[test]`).
- Shell: no command in either file holds rm/delete/prune/clean/reset or an unquoted glob; `-perm -u=rwx` is BSD-find symbolic mode; every path is single-quoted; no `$VAR:path` (literal SHAs at `git show`).

## FOR FRIDAY
1. N3, N5 and MR2 (the expected survivors) and the section 1(a) categories sit in the brief the seat reads before its blind list. Keep them (R2 precedent; the seat still has to predict which survive), or move N3, N5 and MR2 to AFTER-BLIND as "also run".
2. Whether a B-1 `cmp` false difference (REPLACE 1, if left unfixed) would be read by the seat as a fault in the brief rather than NO GO: the fix removes the question.

## NOT READ
The R2 AFTER-BLIND model (only the R2 check_brief, lines 14, 18-47, 55); the lane worktree; the R1 and R2 verdicts beyond the cited lines and line 1-2; the lane tmp logs beyond `Compiling`/`Checking`/`Finished` counts; any `Q` folder of earlier checks. Nothing built or run.
