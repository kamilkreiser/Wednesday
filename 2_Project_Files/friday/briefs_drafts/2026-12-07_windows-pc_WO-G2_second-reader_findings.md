BLOCKERS 0, FIXES 3, NOTES 7

Second read of `2026-12-07_windows-pc_WO-G2_build-and-test-main_at-fcfe303.md` (61 lines, 8614 bytes by `wc -l`/`wc -c`; cited O:n). Repo read only with `git show/ls-tree/log/diff/bundle verify/list-heads`. Nothing run on Windows. My list was made before reading the FOR-FRIDAY notes.

## FIXES

**F1. O:26-27: the "v exit" line reports git's exit, not rustc's.** REASONED (not run). In `& { rustc -vV; cargo -V; cargo clippy -V; git --version; 'pwsh ' + ... }`, `$LASTEXITCODE` holds the last NATIVE program's exit, `git --version`; the string is not a program. A missing clippy or a broken rustc still writes `v exit 0` to exits.txt, which the mail copies as the step's exit (O:61). The step is judged by v.log content (O:27), so no wrong STOP; the label misleads.
Old: ` rustc must start `rustc 1.100.0`, else STOP. Clippy missing: the line is the answer, go on.`
New: ` rustc must start `rustc 1.100.0`, else STOP. Clippy missing: the line is the answer, go on. The "v exit" line is the exit of git --version only (the last program in the block); judge this step by v.log.`

**F2. O:61: the results mail does not ask for four things the steps produce, nor for commands as typed.** VERIFIED AT SOURCE (by text). O:15 says "send the whole list" (rustup), O:23 "Send the two eol lines", O:56-57 print two listings, but the RESULTS MAIL list (O:61) names none of them or step 1's status output. A helper with no memory follows the mail list. WO-G1b asked "the command as you typed it" (WO-G1b:40). That mattered: its results say "I added | Out-Null after Tee-Object" (`pc_results/2026-12-07_WO-G1b_results_at-030241f.txt`, the L1 block). WO-G2 drops that ask.
Old: `the HEAD line of step 1;`
New: `the whole rustup toolchain list of step 0; the HEAD line, the status output and the two eol lines of step 1; both listings of step 7 (C:\c2c\g2 and C:\c2c\g2\out); every command as you typed it, marking any change you made to it;`

**F3. O:10: "Delete nothing." conflicts with what T1-T3 do, by design.** VERIFIED AT SOURCE for the deletes. `win_support/mod.rs` `remove_scratch` calls `std::fs::remove_dir_all` on each test's own folder under `CARGO_TARGET_TMPDIR` (= C:\c2c\g2\t\tmp). win_redirect_check.rs:253 calls `remove_dir(&target)`. Cargo also replaces its own outputs in C:\c2c\g2\t. A literal helper could take this as a breach of the rules. Positive control that it did not before: WO-G1 1a ran the same tests under a narrower deletion rule and went on (WO-G1_results_READ.md:22, 10 passed, no STOP). So this is a FIX, not a BLOCKER.
Old: `Delete nothing.`
New: `Delete nothing by your own hand (cargo and the tests remove only their own files inside C:\c2c\g2\t; that is expected).`

## NOTES

**N1. Size.** VERIFIED AT SOURCE: `wc -c` gives 8614. FOR-FRIDAY:71 asks Friday to check "`wc -c` stays under 8192". F1-F3 add about 400 bytes. The sender has no size cap (`windows_wo_send.sh:19` refuses only bodies of 200 bytes or less). Friday's own limit, Friday's call.

**N2. The sender's guard passes.** VERIFIED AT SOURCE: the regex of windows_wo_send.sh:24-38, run by python3 on the order, gives WHERE `[c2c\g2]`, DO NOT TOUCH 10 paths, one of them the bare `C:\c2c` from "any other folder that already exists under C:\c2c" (O:7). The guard compares whole normalised strings, so `c:\c2c` != `c:\c2c\g2`: in both 0. `grep -c '<<'` = 0, `grep -c '{{'` = 0. Nothing in the guard would refuse it.

**N3. Bundle and tree.** VERIFIED AT SOURCE. Scratch `g2.bundle`: `wc -c` 4246862, sha256 4b27c597...59ce3e (= O:19). `bundle verify`: "records a complete history". `list-heads`: fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 refs/heads/pc-uninstall-guard. `origin/main` resolves to fcfe303 (local `main` is 18005d6, stale). Each literal exists at fcfe303: packages coagent-daemon (`[lib]` coagent_daemon, `[[bin]]` coagentd), coagent-cli (`[[bin]]` coagent), coagent-relay (no `[lib]`, src/lib.rs present). Test files win_redirect_check, pc_code_win, win_datadir, win_guards, win_guest, win_rules are all in `ls-tree`. hooks.nsh and Cargo.toml exist.

**N4. Step 1's status STOP cannot trip on line endings.** VERIFIED AT SOURCE: `.gitattributes` at fcfe303 is `* text=auto eol=lf`. Positive control: the same clone, checkout and status ran clean under WO-G1 (READ.md:20, `status []`, `i/lf w/lf`). `Cargo.lock` is unchanged 030241f..fcfe303 (`git diff --quiet`, exit 0), so `--locked` holds and no download is expected. WO-G1 saw none (READ.md:81, registry the same size before and after).

**N5. Expected counts are right for the tree; T3's source is unnamed in the order.** VERIFIED AT SOURCE. `#[test]` counts at fcfe303: win_redirect_check 10, pc_code_win 1, win_datadir 8 (1 `#[ignore]`), win_guards 5, win_guest 7 (1 `#[ignore]`), win_rules 16. win_redirect_check and win_support are unchanged since 030241f (`diff --quiet` exit 0). The helper's own 5 for win_guards is in `windows/2026-11-23_WO-11_results.md:20-21` and WO-10:52. WO-8:71 and WO-9:66 show 4: the fifth test came in a074aca (2026-11-23), so "your own counts" holds from WO-10 on. A citation would stop a memoryless helper from doubting the figure. Optional: old `Expected, your own counts from an earlier order:` new `Expected, your own counts (WO-10, WO-11):`.

**N6. B2 serves T3 correctly.** VERIFIED AT SOURCE: `win_support::coagent()` = `CARGO_BIN_EXE_coagentd` with the file name `coagent.exe`, asserted to exist. `cargo test` puts coagentd in C:\c2c\g2\t\debug, and B2 (no `--release`) builds coagent into the same folder. B1's release coagentd is not used by any test. That is fine: B1 is a build check only.

**N7. PowerShell and what was dropped.** REASONED, with positive controls.
(a) Version: the order assumes PowerShell 7. Under 5.1, Tee-Object writes UTF-16 and `2>&1` wraps each cargo stderr line as a NativeCommandError record. Under 7, the WO-G1 logs were one byte per character (1b.log 27,799 = 26,629 + CRLF, READ.md:23). The `$LASTEXITCODE`-after-`| Tee-Object` form gave a true 101 under WO-G1 (READ.md:23) and WO-G1b (L3 exit 101). Step 2 records the version, which settles it.
(b) `Set-Content` (O:57) adds a final line break, so each out\*.txt is 1-2 bytes bigger than its log. `[string]$null` on an empty log gives "": no error.
(c) O:58's `Downloaded` count also matches cargo's summary line ("Downloaded N crates ..."), so one download prints 2. The logs go whole anyway.
(d) Dropped against WO-G1/G1b, beyond the stand-in rows: the symlink-privilege read (WO-G1:17). T1 prints `UNRUN:` for rows 4-5 if symlinks are refused, and T1.log comes whole, so Friday should grep it. Also dropped: dn_help check (WO-G1b L3, known exit 101), the coagentd.exe copy and size (WO-G1 1c), and WO-G1b's `UNRUN` count. None hides a result this order asks for.
(e) The win_guest relay binds 127.0.0.1 (win_support/mod.rs doc line 9). win_guest ran under WO-8/10/11 with no STOP reported. A firewall dialog on loopback is unlikely but not ruled out. The STOP stands.

## How

Read tool on: the order, WO-G1, WO-G1b, WO-G1_results_READ.md, the WO-G1b results, windows_wo_send.sh, and FOR-FRIDAY (after my list). Counts with `grep -c -F` (each old text above counted 1). The guard regex was run by python3 on the order. `git -C '<repo>' show fcfe303:<file>` for the Cargo.toml files, .gitattributes, rust-toolchain.toml, build.rs, win_support/mod.rs and the six test files. `diff --stat`/`--quiet 030241f fcfe303`. `log` on the win test files. `bundle verify/list-heads`. `shasum -a 256` and `wc -c` on the scratch bundle.
