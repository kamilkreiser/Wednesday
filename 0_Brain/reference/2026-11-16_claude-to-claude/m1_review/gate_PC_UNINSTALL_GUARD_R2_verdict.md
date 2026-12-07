GO WITH NOTES
head f576d97e17c07093ec90d34a9c48d51871fc5964

# Gate verdict: PC-UNINSTALL-GUARD R2, delta check H1..H2 (seat QA-PC-UNINSTALL-GUARD-R2, Opus, 2026-12-07)

Q = `/private/tmp/qg-7e84ce` (`id -u` = '501', not root). STATUS = `coagent/5_Project_History/STATUS_QA_PC_UNINSTALL_GUARD_R2.md`. Evidence = `gate_pc_uninstall_guard_R2_tests/` (`logs/`, `K_diffs.txt`, `MANIFEST.sha256`). Brief: `2026-12-07_coagent_QA-PC-UNINSTALL-GUARD-R2_check_brief.md`; rulings: its AFTER-BLIND file.

## BLUF
1. **No NO GO condition holds.** The round touched exactly the two test files (`pk`, `rc`); `hk`, `dd`, `mn` and every product path are byte-identical H1→H2; two plain commits, no merge, `ls-remote` = H2.
2. **Green at H2, run by me:** P `ok. 1 passed` with 24 `fired` lines (1-21 byte-equal to the full check's T2.log; 22, 23 on `G5:`, 24 on `G6:`); RC `ok. 15 passed`, D-1 ran (no `SKIPPED`); fmt and clippy `-D warnings` rc 0 in both workspaces.
3. **Every ordered tripwire bites:** M1-M7 all red, each on the rule AFTER-BLIND 3a expects (M1 D-1; M2/M3/M4 `G5:`; M5 `G6:`; M6 the old loop; M7 `G5a:`). The unreadable-entry test left no folder without `u=rwx`. My three blind edits all survive as I predicted. They are rated Notes: two against the coordinator's orders (R-3) and one Note-level observation. The lane gets one Note.

## Facts (section 0)
- `ls-remote origin pc-uninstall-guard main`: `c2f59eb8d130cb592ea3a9e8f101737b1141abdb refs/heads/main` (= Friday's last read; ≠ BASE, not a difference here), `f576d97e17c07093ec90d34a9c48d51871fc5964 refs/heads/pc-uninstall-guard` (= H2).
- `merge-base --is-ancestor H1 H2` exit 0; `log --merges --oneline H1..H2` empty.
- `log --format='%H %p %ad %s' --date=iso H1..H2`:
  - `f576d97e17c07093ec90d34a9c48d51871fc5964 6c81074 2026-12-07 15:28:24 +1100 PC-UNINSTALL-GUARD ADDENDUM-3 tests: the three whole-text count rows kept as at 030241f; token counts added as G5a`
  - `6c81074646af02a08ece141a2dfed346e3117eb2 030241f 2026-12-07 15:15:26 +1100 PC-UNINSTALL-GUARD ADDENDUM-2 tests: D-1 entry-level unreadable row, pins G5 and G6, red controls 22-24`
- Lane STATUS last two non-empty lines: `f576d97e17c07093ec90d34a9c48d51871fc5964` / `READY FOR QA PC-UNINSTALL-GUARD R2`.

## BLIND LIST PCUG-R2 (in STATUS)
Started **Mon 7 Dec 2026 15:51:57 AEDT**. Closed **16:02:07**, which is more than 10 minutes after the start. AFTER-BLIND was first opened at **16:02:07**, on the next line. Runs P, RC, F and M1-M7 were started before the list closed (15:54-15:58). Their logs stayed unread until after 16:02.
- **(a)** From `git show H2:hk` alone I listed 15 code lines: 31, 45, 48, 57, 61, 68, 76, 82, 107, 109, 161, 162, 164, 168, 171. I left out 158 and 200 (the macro name `CoAgentDataQuestion`), the comments, and 47/177-180 (the path is spelled there, but not the variable). **Against G5 and AFTER-BLIND:** G5 holds 14 lines, without 31 (`Var CoAgentData` has no `$`). AFTER-BLIND §1 lists 31 among "lines a reader may list that G5 does not hold, and are not faults". So my 31 is a difference in reading, not a fault in G5. My other 14 lines match G5 exactly.
- **(b) predictions against their runs** (section B): all three predicted to slip; **all three survived**. No wrong prediction.

## S. Scope: FOUND clean · TESTED (git) · HOW `git --no-optional-locks -C <repo>`, logs/S_scope.log
- `diff --name-only H1..H2`: `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs`, `crates/coagent-daemon/tests/redirect_check.rs`. Control `diff --name-only BASE..H1` lists seven paths (pk, hk, dd, mn, dn_help, rc, win_redirect_check).
- `diff --stat H1 H2 -- crates/coagent-daemon/src apps/desktop/src-tauri/windows apps/desktop/src-tauri/src`: prints nothing. `diff --stat H1 H2 -- hk dd mn`: nothing (logs/L_checks.log).
- `rev-list --count H1..H2` = **2** (allowed by ADDENDUM-3 item 3): `6c81074` holds both files; `f576d97` holds pk only.

## T. Green at H2: FOUND green · TESTED · HOW default profile, own empty targets `Q/hT_*`, toolchain `rustc 1.100.0 (0ef1bc386 2026-11-09)`
- **P** (logs/P.log, `Compiling coagent-app v0.0.1 (/private/tmp/qg-7e84ce/h/apps/desktop/src-tauri)`): `test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.07s`. **24** lines hold `fired` (my count, `grep -c`). The rule each control's message starts with: 1-3 `hooks.nsh holds`; 4 `poll bound is`; 5 `the data question is not behind the owner-run guard`; 6, 7 `CoAgentOwnerRun is`; 8 `$CoAgentOwner is set outside CoAgentOwnerRun`; 9, 10, 11 `$CoAgentOwner is named in other code lines than its two writes and its one read`; 12 `nsExec:: appears 4 times, not 3`; 13, 20 `G1:`; 14, 15 `G2:`; 16, 17, 18, 21 `G3:`; 19 `G4:`; **22 `G5:`**, **23 `G5:`**, **24 `G6: a line ends in a backslash: "    ; x \\"`**. All 24 lines are quoted whole in logs/P.log:302-325.
- **Controls 1-21 against T2.log:** the 21 `red control` lines of T2.log (its lines 300-320) and of P.log (302-322) are **byte-equal** (`cmp`; logs/T2_controls_1_21.txt, logs/P_controls_1_21.txt). R-9 not engaged.
- **RC** (logs/RC.log, `Compiling coagent-daemon v0.0.1 (/private/tmp/qg-7e84ce/h/crates/coagent-daemon)`): `test result: ok. 15 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 1.28s`; `d1_an_entry_that_cannot_be_read_says_error ... ok`. **No `SKIPPED`, `NOTE` or `UNRUN` line** (grep exit 1).
- **F:** `cargo fmt --all --check` rc 0 (root) and rc 0 (apps/desktop). fmt compiles nothing, so its logs have no `Compiling` line. `cargo clippy --workspace --all-targets --locked -- -D warnings` rc 0 (root) and rc 0 (apps/desktop). Each clippy log has its `Compiling … (Q/h/…)` line. The pre-existing manifest warning `unused workspace dependency rand_core` (Cargo.toml:38) appears once.
- **Why RC and not the whole daemon suite:** S shows every product file identical between H1 and H2. `rc` is the only daemon file the round changed. The full check ran the whole suite green at H1. clippy `--all-targets` still compiles every target at H2. AFTER-BLIND RULED 1 accepts this.
- NOT tested: the whole daemon suite and `dn_help` (by ruling); anything on Windows.

## C. The count loop: FOUND kept exactly, G5a added beside it · READ (git)
- Removed (`-`) lines of `git diff H1 H2 -- pk`: exactly one, `-    // Red controls 12-21: each fires its own rule.`.
- The loop **at H1, pk:280-291**: rows `("ReadEnvStr ", 1)` (pk:281), `("StrCpy $CoAgentHome ", 1)` (pk:282), `("StrCpy $CoAgentData ", 2)` (pk:283); `if s.matches(v).count() != n` (pk:285); message `"{v:?} appears {} times, not {n}"` (pk:287).
- **At H2, pk:309-320**: the same text byte for byte, with the rows at pk:310, :311, :312 and `s.matches(v).count()` at pk:314. The lane's proof grep (`grep -c -E '^-.*\("(ReadEnvStr |StrCpy \$CoAgentHome |StrCpy \$CoAgentData )"'`) gives `0` when I run it.
- **G5a, pk:321-340**: rows `("ReadEnvStr", &["readenvstr"][..])` (pk:325) and `("StrCpy $CoAgentHome", &["strcpy", "$coagenthome"][..])` (pk:326), over `code(s)`, lower-cased, split on whitespace, first tokens (pk:328-334). The error is at pk:337: `"G5a: {name:?} starts {n} code lines (any case, any spacing), not 1"`. **It sits after the old loop (ends pk:320) and before the empty-USERPROFILE rule (pk:341)**, so before G5 (pk:439-450) and G6 (pk:451-455). That is where ADDENDUM-3 item 1 orders it. R-6 not engaged.

## M. The new tripwires bite: FOUND all red, each on its own rule · TESTED (lean, own copy `Q/k<n>`, own empty target `Q/k<n>T`) · HOW logs/M1-M7.log; K_diffs.txt
Each run has its `Compiling … (/private/tmp/qg-7e84ce/k<n>/…)` line; heavy_runs printed 0 before each; df stayed at or above 19 GiB on /private/tmp and 67 GiB on the Laptop-DEV volume.
- **M1** (dd:**1235**, found by `grep -n 'unreadable.get_or_insert(p);'`, blanked; RC's line): `test result: FAILED. 14 passed; 1 failed`. The failing test was `d1_an_entry_that_cannot_be_read_says_error`, which panicked at `redirect_check.rs:172:5` (`says_error`) with `expected exit 3: "none\n" ""` and `left: Some(0)`, `right: Some(3)`. That is its own test.
- **M2** (`      strcpy $CoAgentData $CoAgentHome` after hk:199): red, `G5: $CoAgentData is named in other code lines than its writes, the stop, the check and the question: [...]` — own rule.
- **M3** (`    StrCpy  $CoAgentData "$CoAgentHome\plugin"` between the `${EndIf}` lines at hk:84/85): red, `G5: …` — own rule.
- **M4** (`    GetFullPathName $CoAgentData "$CoAgentHome"` after hk:194): red, `G5: …` — own rule.
- **M5** (`    ; reviewed \` before hk:163): red, `G6: a line ends in a backslash: "    ; reviewed \\"` — own rule.
- **M6** (`    ${IfThen} 1 = 1 ${|} StrCpy $CoAgentHome "$TEMP" ${|}` after hk:194): red, `"StrCpy $CoAgentHome " appears 2 times, not 1` — the old loop, the catcher AFTER-BLIND names.
- **M7** (`    strcpy  $CoAgentHome "$TEMP"` after hk:194): red, `G5a: "StrCpy $CoAgentHome" starts 2 code lines (any case, any spacing), not 1` — the catcher AFTER-BLIND names.
No mutant survived, and none went red on another rule. R-2 and R-7 are not engaged.

## D. The unreadable-entry test's own safety: FOUND safe · READ + TESTED
- READ (`rc` at H2): the mode is restored at rc:370 (`set_permissions(&sub, …0o700)`), after `coagentd(...)` (rc:366-369) and **before every assertion** (rc:371 snapshot, rc:372 `says_error`, rc:373-378 stdout). The root-skip path restores at rc:361 and removes its scratch folder at rc:362 before `return` (rc:364). The passing path removes it at rc:379. Every path that returns removes its scratch folder.
- TESTED after M1, in its target `Q/k1T`: `find 'Q/k1T/tmp/rc' -type d -name sub` printed `/private/tmp/qg-7e84ce/k1T/tmp/rc/d199239-0/p/AppData/Local/CoAgent/data/sub`, the scratch folder the failed run left behind (control). `find 'Q/k1T/tmp/rc' -type d ! -perm -u=rwx` printed **nothing**. `ls -laR 'Q/k1T/tmp/rc'` exited 0 with **empty stderr** (logs/D_lsR_stderr.txt, 0 bytes). R-8 not engaged.

## B. My blind edits: all three SURVIVE, as predicted · TESTED (lean, own copies k8-k10) · HOW logs/B1-B3.log
- **B1** (hk, after line 194: `    ${IfThen} 1 = 1 ${|} strcpy  $CoAgentHome "$TEMP" ${|}`): `ok. 1 passed`. **Survives, as predicted.** The old loop is case- and space-exact, G5a reads only the first tokens, and G5 needs `$coagentdata`. M6 and M7 together slip past all three.
- **B2** (pk:453 `…l.trim_end().ends_with('\\')…` → `…l.ends_with('\\')…`): `ok. 1 passed`, 24 `fired`, and control 24 still fires on `G6:`. **Survives, as predicted.** The catch lost: a line ending in `\` followed by spaces or tabs.
- **B3** (rc:372 `    says_error(&s, "unreadable");` blanked): `ok. 15 passed`, no `SKIPPED`. **Survives, as predicted.** My blind assumption that `says_error` asserts exit 3 is confirmed (rc:172). The catch lost in D-1 is the exit code. M1 itself would still go red there, on the stdout assert (rc:373-378: it prints `none`). Rows 11 and 12 still pin exit 3 for unreadable folders in general, so only a fault in the entry arm's exit code alone would get through.

## L. The lane's claims (ADDENDUM-2, ADDENDUM-3 sections): no RAN figure contradicted · READ against my runs
- Red proof (at 6c81074): `FAILED. 14 passed; 1 failed`, D-1 at `redirect_check.rs:172:5`, `expected exit 3: "none\n" ""`, `Some(0)`/`Some(3)`. My M1 at H2 gives **the same, byte for byte**. `rc` is identical between 6c81074 and H2: `git diff --stat 6c81074..H2 -- rc` printed nothing.
- `redirect_check` `ok. 15 passed`, 0 `SKIPPED D-1`, `id -u` 501: **equal** to mine.
- Pin test at f576d97: `ok. 1 passed`, 24 `fired`, 12 `nsExec:: appears 4 times, not 3`, 13/20 G1, 14/15 G2, 16/17/18/21 G3, 19 G4, 22/23 G5, 24 `G6: a line ends in a backslash: "    ; x \\"`: **equal**.
- fmt rc 0 ×2, clippy rc 0 ×2, the `rand_core` warning: **equal**.
- Grep proof count `0`, the only removed line, name-only scope, `ls-remote`: **equal**.
- L1 cites fixed on lane STATUS lines 71-72 (`:196-199`; `:164` `/r`, `:198`, `:199`, `:201`): **seen**.
- NOT checked against a run of mine: the whole daemon suite figure (84 ok lines, 371 passed, at 6c81074; out of scope). The lane's clock times are not evidence (Friday).

## Findings against the lane
- **Note LR2-1** (rc:366-370, READ; not run). Between the chmod (rc:359) and the restore (rc:370), `coagentd()` can panic through `c.output().unwrap()` or `String::from_utf8(...).unwrap()` (rc:142-146). If it does, `sub` is left at 0o400 under `<target>/tmp/rc`, and a later `rm -rf` cannot empty it. This needs a spawn failure or non-UTF-8 output. Neither happened in any of my runs, and the order asked for this pattern (restore before any assertion), so it is a Note. Fix: run `coagentd` inside `std::panic::catch_unwind`, or restore the mode in a drop guard created right after the chmod.
No Major or Minor against the lane.

## Findings against the coordinator's rulings
- **Note CR2-1 (R-3; B1 survives).** ADDENDUM-3 item 1 gives two catchers for a second `$CoAgentHome` write: the exact-substring loop (mid-line, exact case) and G5a (first tokens, any case). Neither sees a write that is both **mid-line and lower case or double-spaced**: `${IfThen} 1 = 1 ${|} strcpy  $CoAgentHome "$TEMP" ${|}` is green at H2. Effect, if NSIS accepts it (UNVERIFIED): POSTUNINSTALL's two named `Delete`s, two plain `RMDir`s and the final `RMDir "$CoAgentHome"` would aim under `$TEMP`. `$CoAgentData` is already set, so the recursive removal and the check are unaffected. Fix: count lower-cased, whitespace-collapsed code lines that **contain** `strcpy $coagenthome` (and `readenvstr`) anywhere, or pin every code line naming `$coagenthome`, as G5 does for `$coagentdata`. Add a control with B1's text.
- **Note CR2-2 (R-3; B2 survives).** Control 24 ends its line exactly at `\`, so nothing tests G6's `trim_end()`. A one-word edit of the test drops the trailing-whitespace case and every control still fires. Whether NSIS continues a line after `\` + spaces is UNVERIFIED (PC item 4 of the full check). Fix: a control 25 with `    ; x \ ` (a trailing space), asserting `G6:`.
- **Note CR2-3 (B3 survives).** The order asks D-1 for both the exit code and the stdout. Nothing pins the exit-code half on its own: blanking `says_error` keeps every test green, and M1 is still caught by stdout. The residual risk is small because rows 11 and 12 pin exit 3 for the shared `Unreadable` mapping. Fix, if wanted: an assert `s.code == Some(3)` written in the test itself.
- The full check's Minor C1 (AT/D-2, D-3) and Note C3 (D-7, D-8, the allow-list) remain open by order (R-4). They are not findings here.

## For the owner
This round added only test checks, and the program and the uninstaller script are unchanged. I confirmed that every new check fails when the script or the program is broken in the ways it is meant to catch, and that all tests pass at the new head. Three narrow gaps remain in how the checks themselves are written. None affects the decision to delete your data, and they are listed for a later round.

## NOT CHECKED
- The whole daemon suite, `dn_help`, `cargo test --workspace` (by ruling; product identical by S).
- Anything settled at H1 (worlds, the hook's reading, the Windows code, the case table, red first); anything on Windows or in NSIS (no makensis, no PC). All NSIS meanings cited above are UNVERIFIED.
- Whether B1's NSIS line and B2's trailing-whitespace continuation behave as reasoned in real NSIS.
- Seat slips, said: twice I used `cd` into my own evidence folder, against the brief. The first was a read-only Bash call. The second was a subshell that wrote `MANIFEST.sha256` with relative paths. Neither wrote anywhere else. The first tool link was made one level off (`Q/tools/cargo -> …/cargo/bin`). It was moved, not removed, to `Q/quarantine/cargo_mislink`, and the correct link was made before any cargo run. P's build wrote `Q/h/apps/desktop/src-tauri/gen/` (Tauri's build script); `Q/h` was never edited by me.
