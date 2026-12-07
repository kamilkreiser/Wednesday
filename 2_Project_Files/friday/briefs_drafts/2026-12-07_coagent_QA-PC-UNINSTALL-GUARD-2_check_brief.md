From Friday, 2026-12-07. READ WHOLE FIRST. It holds NO answers. The drafter's readings, the drafter's findings on the lane's order, the seat's claims worth attacking and Friday's rulings are in `<bd>/2026-12-07_coagent_QA-PC-UNINSTALL-GUARD-2_AFTER-BLIND.md`, opened only after your blind list is in STATUS.

**Head** `93b23375a3caf5f1dfd6ff3c638e39472ae8ef63` (= `H`; the line above `READY FOR QA PC-UNINSTALL-GUARD-2` in the lane STATUS). Its parent `adc15d9ccfa8d411f0fa395078cc2c20b02d8363` (= `C1`). **Fixed:** `BASE` = `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` (main when the lane was sent, and still main at Friday's last `ls-remote`).

Client: General. Project CoAgent. You are a NEW seat **QA-PC-UNINSTALL-GUARD-2**, on Opus, no memory: the INDEPENDENT CHECK of one test-only round. Aim 45 minutes; bound 90 (section 7). You report in STATUS; you are answered only by a `<bd>/2026-12-07_coagent_QA-PC-UNINSTALL-GUARD-2_ADDENDUM*` file named in your pane.

**Names.** `<proj>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent`; `<repo>` = `<proj>/2_Project_Files` (READ ONLY); `<wt>` = `<proj>/worktrees/pc-uninstall-guard-2` (the lane's; never run in it); `<lane-tmp>` = `/private/tmp/pcug2-357281` (the lane's scratch; never run or write in it); `<rev>` = `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review`; `<bd>` = `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts`; `Q` = `/private/tmp/qg-<6 hex>`. Files: `hk` = `apps/desktop/src-tauri/windows/hooks.nsh`; `pk` = `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs`; `rc` = `crates/coagent-daemon/tests/redirect_check.rs`; `mn` = `crates/coagent-daemon/src/main.rs`; `BL` = `BACKLOG.md`. Line numbers below are at `H` unless said. Single-quote every path. SHAs in full; never `$VAR:path` in zsh (write `git show <full sha>:<path>`). Never the local branch `main`; use SHAs and `ls-remote`. A failing literal: corrected ONCE, said in STATUS.

# Did the round change the four files it was allowed and no other, take off the five "AWAITING THE OWNER" marks without touching a code line of `hk` or the owner's two sentences, and does each new rule (G5b, G7, the quoted `/r`, G6's trim) and each new control (25-28) bite a real edit, with the D-1 test's restore guard and exit-code assert doing what they say? Nothing else.

**Scope, CLOSED.** Only `BASE..H`. NOT: what the two earlier checks settled (the hook's reading, the Windows code, the case table, controls 1-24's design); the whole daemon suite; `build.sh`; any app, installer, `makensis`, Windows build or PC step; `<lane-tmp>` except reading its logs in section L; the earlier checks' `Q` folders.

## 0. First acts
1. Verdict FIRST, one line `IN PROGRESS`: `<rev>/gate_PC_UNINSTALL_GUARD_2_verdict.md`; evidence `<rev>/gate_pc_uninstall_guard_2_tests/` (logs as you go; `MANIFEST.sha256` last). Before making them, `ls '<rev>'` filtered with `/usr/bin/grep -i -e guard_2` must print nothing (quote it); if either exists: `STOP Q0`.
2. STATUS `<proj>/5_Project_History/STATUS_QA_PC_UNINSTALL_GUARD_2.md`; last line `IN PROGRESS: …`, `STOP Q<n>: …` or, at the end, `VERDICT <GO | GO WITH NOTES | NO GO> PC-UNINSTALL-GUARD-2 93b23375a3caf5f1dfd6ff3c638e39472ae8ef63`; updated at least every 15 minutes, each time by `date`.
3. 6 hex: `python3 -B -c 'import secrets; print(secrets.token_hex(3))'`; make `Q`. `id -u` quoted.
4. Facts (`git --no-optional-locks -C '<repo>'`; one differs: `STOP Q1`): `cat-file -t` of `H` prints `commit` (if not: `STOP Q1`, no fetch in `<repo>`); `ls-remote origin pc-uninstall-guard-2 main` (branch = `H`; quote main as you see it: a main past BASE is NOT a difference here and no STOP); `merge-base --is-ancestor BASE H` exits 0; `log --merges --oneline BASE..H` empty; `log --format='%H %p %ad %s' --date=iso BASE..H` quoted; the lane STATUS `<proj>/5_Project_History/STATUS_PC_UNINSTALL_GUARD_2.md`: its last two non-empty lines only.

## 1. THE BLIND PART
Before you read the lane's order, the lane STATUS (beyond step 0.4), either earlier verdict, any test log or AFTER-BLIND. Under STATUS `BLIND LIST PCUG-2`, `date` at its start.
- Read `git diff BASE H` whole (four files), and `git show H:apps/desktop/src-tauri/tests/pk_nsis_hooks.rs` lines 216-491 (`code()` and `check()`).
- **(a)** For the variable `$CoAgentHome`: each rule of `check()` that counts or pins a write to it, by file:line, and for each the forms of a second write it sees and does not see (mid-line, case, spacing, quoted name, another instruction than `StrCpy`/`ReadEnvStr`). The same for a recursive `RMDir` (the forms of its switch) and for a name built by the preprocessor (G7).
- **(b)** Up to five one-line edits, to `hk` or to either test file, that you predict would still slip past G5b, G7, the quoted-`/r` rule, G6, or the D-1 test's guard (for `hk`: the pin test stays green; for a test file: its tests stay green and every control still fires, while a catch is lost: name the catch). Each: file:line at `H`, exact text, what it would let through, why it slips.
- `date` when the list closes, NO SOONER than 10 minutes after its start; next line, the `date` you first open AFTER-BLIND. A wrong prediction is recorded in the verdict, never repaired.

## 2. Then read WHOLE
AFTER-BLIND first (its rulings bind; it names what else to read); the lane's order `<bd>/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_brief.md` (101 lines); the lane STATUS whole; in `<rev>/gate_PC_UNINSTALL_GUARD_R2_verdict.md` the notes CR2-1, CR2-2, CR2-3, LR2-1; in `<rev>/gate_PC_UNINSTALL_GUARD_verdict.md` Note C3 with D-7 and D-8. **The lane STATUS's clock times are typed, not measured: take none as evidence.**

## 3. Where you work
Only `Q`, your STATUS, the verdict, the evidence folder. **Never `cd`.** Nothing in the owner's home.
- `git init 'Q/gho'`; `git -C 'Q/gho' fetch '<repo>' pc-uninstall-guard-2`; `FETCH_HEAD` = `H` (if not: `STOP Q2`). Copies by `git -C 'Q/gho' archive <sha> | tar -x -C 'Q/<d>'` (make `Q/<d>` first; then `ls` one file in it): `Q/h` (`H`, never edited); `Q/b` (`BASE`, never edited, only for `diff`); `Q/k<name>` (`H` + ONE edit, named in section 4, made with your editing tool). `diff -r` of each `Q/k<name>` against `Q/h` kept in `K_diffs.txt`, one line each (two for MR4).
- **Toolchain**, exactly as the earlier checks: `Q/tools/cargo/bin` → `<proj>/tools/cargo/bin`, `Q/tools/rustup` → `<proj>/tools/rustup`; `RUSTUP_TOOLCHAIN=1.100.0`; ONE `cargo fetch --locked` per manifest (root, `apps/desktop`) before the first build, nothing else on the network. Each run's `CARGO_TARGET_DIR` under `Q` is set before `env.sh`:
  `env -i HOME='Q/home' TMPDIR='Q/tmp' PATH=/usr/bin:/bin:/usr/sbin:/sbin COAGENT_TOOLS='Q/tools' RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR='Q/<target>' /bin/bash -c '. "Q/<copy>/scripts/env.sh" && rustc --version && <cargo command>' > '<log>' 2>&1; echo "rc=$?"`
- **Targets.** Head runs (section 4 T): each its OWN EMPTY target (`Q/hT1` …). Pin-test mutants (R, N, K, B on `pk` or `hk`): one shared target `Q/TP`, run one at a time, lean (`CARGO_PROFILE_DEV_DEBUG=0 CARGO_INCREMENTAL=0`). `rc`/`mn` mutants (MR1-MR4, B on `rc`): each its OWN EMPTY target `Q/kMR<n>T`, lean (their scratch lands under `<target>/tmp/rc` and must not mix). A run counts only if its log shows `Compiling coagent-app v0.0.1 (Q/<copy>/apps/desktop/src-tauri)` or `Compiling coagent-daemon v0.0.1 (Q/<copy>/crates/coagent-daemon)` for the copy it claims; quote that line and the `Finished` line for each run.
- **Disk.** Before each build: `df -g /private/tmp` and `df -g /Volumes/Laptop-DEV` (floors 8 and 2 GiB; below: `STOP Q-DISK`, delete nothing) and `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` (must print 0-2; else wait, say so).

## 4. What to check (CLOSED)
**S. Scope** (git, at source). `diff --name-only BASE H` quoted whole, then piped to `/usr/bin/grep -v -x -E` with the lane order's four-file pattern (prints nothing); control: the same pattern on `echo crates/coagent-daemon/src/main.rs` prints it. `git diff -U0 BASE H -- apps/desktop/src-tauri/windows/hooks.nsh` quoted whole (its hunks, each changed line's first character). `git show` of `hk` at `H` and at `BASE`, each piped to `wc -l`. `diff` of `Q/b` and `Q/h`'s `hk` with lines 155-157 left out of both (two `sed -n '1,154p;158,204p'` into files under `Q`, then `cmp`): quote rc. The owner's two sentences: `hk:168`, `hk:171` and the `const KL` and `const KE` lines of `pk`, each compared `BASE` to `H` by `cmp` of the line taken out by `/usr/bin/grep -n -F -e 'const KL'` (and `KE`) and `sed -n '168p'` (and `171p`): quote each rc.
**W1. The marks.** The order's grep: `git grep -n -i 'awaiting the owner'` on `BASE` (lists five: quote them) and on `H` (lists none; quote the exit code). The control is the `BASE` run.
**T. The order's "Runs", once, at `H`** (TESTED; default profile; own empty target each). **P** the pin test; **RC** `cargo build --locked --workspace --bins` then the `redirect_check` test with `--nocapture`; **F** `cargo fmt --all --check` and `cargo clippy --locked --workspace --all-targets -- -D warnings`, each for `Q/h/Cargo.toml` and `Q/h/apps/desktop/Cargo.toml` (four runs). P: `test result:` line; every `fired` line quoted; your count; for each control the rule its message starts with; controls 1-24's lines against `<rev>/gate_pc_uninstall_guard_R2_tests/logs/P.log`'s (byte compare, `diff` quoted). RC: `test result:` line, passed count, every `SKIPPED`/`NOTE`/`UNRUN` line, `id -u`. F: each rc and every warning line.
**R. Red first, re-proved by you** (TESTED; control in, rule out). Each its own copy, P's literal into `Q/TP`:
- **RF25**: `pk:344-363` (G5b's comment and loop) made blank.
- **RF27**: `pk:476-484` (G7's comment and `if` block) made blank.
- **RF28**: `pk:381` `&& t.iter().any(|x| x.trim_matches('"') == "/r")` → `&& t.iter().any(|x| x == "/r")`.
Per run: rc, the first failing line (quote), the count of `fired` lines, and whether controls 1-24 fired on their own rules first.
**N. Mutants of the new rules** (TESTED). Each its own copy, into `Q/TP`:
- **N1** `pk:355` `t.join(" ").contains(needle)` → `l.to_lowercase().contains(needle)`.
- **N2** `pk:355` `.contains(needle)` → `.starts_with(needle)`.
- **N3** `pk:348` `("ReadEnvStr", "readenvstr"),` made blank.
- **N4** `pk:354` `.map(str::to_lowercase)` → `.map(str::to_string)`.
- **N5** `pk:481` `.is_some_and(|w| w.to_lowercase() == "!define")` → `.is_some_and(|w| w == "!define")`.
- **N6** `pk:381` `trim_matches('"')` → `trim_start_matches('"')`.
- **N7** `pk:381` `trim_matches('"')` → `trim_end_matches('"')`.
- **N8** `pk:487` `l.trim_end().ends_with('\\')` → `l.ends_with('\\')`.
- **N9** `pk:487` `l.trim_end().ends_with('\\')` → `l.trim_end_matches('\t').ends_with('\\')`.
**K. Mutants of the new controls** (TESTED). Each its own copy, into `Q/TP`:
- **K25** `pk:689`: `strcpy  $CoAgentHome` → `strcmp  $CoAgentHome`.
- **K26** `pk:699`: `"    ; x \\ \n    {}\n"` → `"    ; x  \n    {}\n"`.
- **K27** `pk:706`: `!define CG CoAgentGuard` → `!undef CG`.
- **K28** `pk:711`: `RMDir \"/r\"` → `RMDir \"/x\"`.
For R, N, K: per run rc, `test result:` line, the first failing line (quote) or "survives (green)", the count of `fired` lines. A mutant that survives with the test green is a finding (rated in AFTER-BLIND).
**G. The D-1 guard and the exit-code assert** (READ, then TESTED). READ: in `H`'s `rc`, quote `rc:359-372` and `rc:378-387`; say what drops `_restore` and when, on the normal path, the root-skip path and a panic; say whether any value declared before `_restore` has a `Drop` that could act on `sub` first (`/usr/bin/grep -n -i -e 'impl drop' -e 'fn remove_scratch'` on `rc`). TESTED, each its own copy and own empty target, RC's test literal (`--test redirect_check -- --nocapture`):
- **MR1** (the order's mutant) `mn:336` `            3` → `            0`. Quote the D-1 failure's `panicked at` line and say which `rc` line it names.
- **MR2** `rc:367` `let _restore = Restore(&sub);` → `let _ = Restore(&sub);`. Quote `test result:` and every `SKIPPED` line.
- **MR3** a line `    panic!("qg MR3");` inserted after `rc:367`. Then `find 'Q/kMR3T/tmp/rc' -type d -name sub` (control: prints the left folder) and `find 'Q/kMR3T/tmp/rc' -type d ! -perm -u=rwx` (quote; empty or not); `ls -laR 'Q/kMR3T/tmp/rc'` stderr quoted.
- **MR4** MR3's insert AND `rc:364` (the `Drop`'s `let _ = std::fs::set_permissions(...)` line) made blank (two-line edit). The same two `find`s; then `chmod u+rwx` on each folder the second `find` printed, and that `find` again (quote: empty).
**W8. BACKLOG.** `git diff BASE H -- BACKLOG.md` quoted whole: one hunk, `+` lines only, at the end; `git show` of `BL` at `BASE` and `H` each piped to `wc -l`; the five `+` lines against the order's W8 block (`diff` of the two texts in files under `Q`).
**B. Your blind edits** (TESTED): up to three of (b), each its own copy (into `Q/TP` for `pk`/`hk`, own target for `rc`); red (quote) or survives, against your prediction.
**L. The lane's claims** (READ, then against your runs). Each RAN figure in the lane STATUS (W1-W8, "Runs", "Scope check"): yours beside it. In this section alone, and only after you have opened AFTER-BLIND, you may read (and write nothing in) the logs in `<lane-tmp>` (`run1.log`-`run5.log`, `rc1.log`, `rc2.log`, `clippy.log`, `clippy2.log`, `mut3.log`, `mut6.log`): for each STATUS claim, say whether a log holds its `Compiling` line, its rc or red line, and its `Finished` line, and which claims have none.

## 5. NO GO (CLOSED)
(B-1) a path outside the four files changed in `BASE..H`; a merge; `H` not a descendant of `BASE`; `ls-remote` ≠ `H`; a changed `hk` line outside 155-157; `hk` not 204 lines; either owner sentence or `const KL`/`const KE` changed; a `BL` line other than the appended five changed; (B-2) an "awaiting the owner" mark left at `H`; (B-3) P, RC, fmt or clippy red at `H`; P not `ok. 1 passed` with 28 `fired` lines; RC not 15 passed; a `SKIPPED D-1` line at `H`; (B-4) a lane RAN claim contradicted by your run where the head is wrong too. Else Major, Minor, Note, by Friday's rating rule in AFTER-BLIND section 5: any Major there (its arm a) is NO GO. You do not test what NSIS does with any form (no `makensis`): where a finding rests on NSIS behaviour, say it is UNVERIFIED.

## 6. The verdict
Line 1 exactly `GO`, `GO WITH NOTES` or `NO GO`; line 2 `head 93b23375a3caf5f1dfd6ff3c638e39472ae8ef63`. Then BLUF (three points); facts; BLIND LIST PCUG-2 with its three times and each prediction against its run; S, W1, T, R, N, K, G, W8, B, L, each FOUND / TESTED (and NOT tested) / HOW; findings against the lane (rating, file:line, reproduction, fix); **"Findings against the coordinator's rulings"** (the lane's order and this brief); **for the owner** (three plain sentences: what changed, whether it holds, and what nobody ran: no Windows build, no `makensis`, nothing on the PC); NOT CHECKED.

## 7. Rules
- **Bounds.** Aim 45 minutes; past 90, what is left goes under NOT CHECKED and you finish without asking. After any compaction: re-read this file, every addendum, your STATUS whole (after the blind part, AFTER-BLIND too); say so.
- **Redos.** A run lacking its `Compiling … (Q/<copy>/…)` line: redone ONCE in a fresh empty target, then `STOP Q<n>`. Each STOP once per question; continue what does not depend on it.
- **Shell.** No command holding a removal-looking word (the two-letter remove command, delete, prune, clean, reset, in any case): a pattern holding one goes in a file under `Q`, used with `/usr/bin/grep -f`; or read the file with your reading tool. No glob characters in a command; list a folder and filter with `/usr/bin/grep -i`. No `$VAR:path`. No foreground `sleep`.
- **Never:** edit, commit, push or fix anything of the lane; run in `<wt>`, `<lane-tmp>` or another seat's folder; run `build.sh`, `makensis`, an installer or the app; start a model or session; install anything; touch the owner's home, `~/.claude` or Keychain; remove a file.
- Done: `VERDICT <line 1> PC-UNINSTALL-GUARD-2 93b23375a3caf5f1dfd6ff3c638e39472ae8ef63` last in STATUS; `pgrep -fl qg-<hex>` empty; `du -sh Q` quoted.
