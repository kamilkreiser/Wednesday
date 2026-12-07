GO WITH NOTES
head 93b23375a3caf5f1dfd6ff3c638e39472ae8ef63

# QA-PC-UNINSTALL-GUARD-2: independent check of lane PC-UNINSTALL-GUARD-2

Seat QA-PC-UNINSTALL-GUARD-2 (Opus, new, no memory), 2026-12-07, 21:45-22:00 AEDT. Q = `/private/tmp/qg-a4dc3c`. Evidence: `gate_pc_uninstall_guard_2_tests/` (logs/, `K_diffs.txt`, `S_W1_W8.log`, `RNK_summary.txt`, `G_find.log`, `G_grep_drop.log`, `G_rc_lines.txt`, `L_lane_logs.txt`, `facts.log`, `MANIFEST.sha256`).

## BLUF
1. The round changed only its four files. No code line of `hk` changed (204 lines; 1-154 and 158-204 equal by `cmp`). The owner's two sentences and `const KL`/`KE` are byte-identical. The five "AWAITING THE OWNER" marks are gone (5 at BASE, exit 1 at H). The BACKLOG entry is exactly the order's five lines, appended.
2. Each asked rule and control bites. At H: P green, 28 `fired`; RC 15 passed with 0 `SKIPPED`; fmt and clippy rc 0 four times. RF25/27/28, N1, N2, N4, N6-N9 and K25-K28 are all red, each on its own control. MR1 fails at the new assert `rc:380:5`. MR3 leaves no folder without `u=rwx`, and MR4 (its control) does.
3. Survivors are only those AFTER-BLIND predicted (N3, N5, MR2), plus my blind PB1, PB3 and PB5. All are Notes against the coordinator (arm b). The lane has four Minors (arm c): STATUS claims with no log behind them (fmt, the root clippy run, heavy_runs/df, exit codes). The head is right on each. Nothing ran NSIS, `makensis`, Windows or the PC.

## Facts (step 0)
- `cat-file -t 93b23375…`: `commit`. `ls-remote origin pc-uninstall-guard-2 main`: `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 refs/heads/main` / `93b23375a3caf5f1dfd6ff3c638e39472ae8ef63 refs/heads/pc-uninstall-guard-2`. Branch = H; main = BASE.
- `merge-base --is-ancestor BASE H`: 0. `log --merges BASE..H`: empty. Log: `93b23375… adc15d9 2026-12-07 21:22:42 +1100 PC-UNINSTALL-GUARD-2 W8: BACKLOG evidence from WO-G1 (daemon test targets on Windows)` and `adc15d9c… fcfe303 2026-12-07 21:22:41 +1100 PC-UNINSTALL-GUARD-2: owner's words ruled; G5b, G7, quoted /r; D-1 restore guard and exit code`.
- The lane STATUS's last two non-empty lines: `93b23375a3caf5f1dfd6ff3c638e39472ae8ef63` / `READY FOR QA PC-UNINSTALL-GUARD-2`.
- `git -C Q/gho fetch <repo> pc-uninstall-guard-2`: `FETCH_HEAD` = `93b23375…`. `id -u`: `501`. Toolchain: `rustc 1.100.0 (0ef1bc386 2026-11-09)`. `cargo fetch --locked` rc 0 for both manifests. Disk before every build was ≥19 GiB free on both volumes. `heavy_runs.sh` printed 0 each time (in each `*.log.df`).

## BLIND LIST PCUG-2
Opened 21:45:47 AEDT; closed 21:56:16; AFTER-BLIND first opened 21:56:16. The 10-minute floor (21:55:47) was respected. The full text is in STATUS.

| # | Prediction (edit at H) | Predicted | Run | Matches |
|---|---|---|---|---|
| PB1 | hk: after hk:47, `    ExpandEnvStrings $CoAgentHome "%USERPROFILE%"` | slips (green) | `test result: ok. 1 passed`, 28 fired (kB1) | yes |
| PB2 | hk: after hk:47, `    StrCpy "$CoAgentHome" "$CoAgentHome\.."` | slips | NOT tested (limit of three) | - |
| PB3 | hk: after hk:198, `      ${IfThen} 1 = 1 ${|} RMDir /r "$CoAgentHome\plugin" ${|}` | slips (green) | `test result: ok. 1 passed`, 28 fired (kB3) | yes |
| PB4 | hk: after hk:198, `      RMDir '/r' "$CoAgentHome\plugin"` | slips | NOT tested (it is AFTER-BLIND's CF-4) | - |
| PB5 | rc:364 `0o700` → `0o400` in the guard's Drop | green, catch lost on panic | `test result: ok. 15 passed` (kB5) | yes |

No prediction was wrong. My (a) reading of G5b, G7 and the quoted-`/r` rule agrees with AFTER-BLIND section 1. My (a) adds three forms that AFTER-BLIND does not list:
- a mid-line recursive RMDir (PB3);
- `!tempfile`/`!getdllversion`/`!gettlbversion` as further symbol-defining commands;
- the Drop's mode itself being unpinned (PB5).

## S. Scope (FOUND, at source; `S_W1_W8.log`)
- `diff --name-only BASE H`: `BACKLOG.md`, `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs`, `apps/desktop/src-tauri/windows/hooks.nsh`, `crates/coagent-daemon/tests/redirect_check.rs`. Piped to `grep -v -x -E` with the order's pattern: prints nothing (rc 1). Control: `echo crates/coagent-daemon/src/main.rs` through the same pattern prints the path (rc 0).
- `diff -U0 BASE H -- hk`: one hunk, `@@ -155,3 +155,3 @@`, three `-` and three `+` lines. Every changed line's first character after the sign is `;`.
- `git show … hk | wc -l`: 204 at H, 204 at BASE. My first literal put `$H:path` in zsh (the `:a` modifier, which the brief warned of); I corrected it ONCE to full SHAs.
- `cmp` of `sed -n '1,154p;158,204p'` of BASE and H `hk`: rc 0.
- `cmp` of hk:168 BASE/H: rc 0. hk:171: rc 0. `grep -F -e 'const KL'` BASE/H: rc 0. `const KE`: rc 0.

## W1. The marks (FOUND)
`git grep -n -i 'awaiting the owner'` at BASE lists five: `pk:20`, `pk:58`, `pk:61`, `pk:544`, `hk:156` (quoted in the log; rc 0, this is the control). At H: nothing, rc 1.

## T. Head runs (TESTED, each in its own empty target)
- **P** (`Q/hT1`): `Compiling coagent-app v0.0.1 (/private/tmp/qg-a4dc3c/h/apps/desktop/src-tauri)`, `Finished \`test\` profile [unoptimized] target(s) in 25.55s`, `test result: ok. 1 passed; 0 failed; …`. rc 0.
  - 28 `fired` lines (my count). They are on these rules: 1-3 NEVER; 4 poll bound; 5 owner-run guard; 6, 7 CoAgentOwnerRun; 8 `$CoAgentOwner is set outside`; 9-11 `$CoAgentOwner is named`; 12 `nsExec:: appears 4 times, not 3`; 13, 20 `G1:`; 14, 15 `G2:`; 16, 17, 18, 21 `G3:`; 19 `G4:`; 22, 23 `G5:`; 24 `G6:`; 25 `G5b:`; 26 `G6:`; 27 `G7:`; 28 `recursive removals are`. This matches the order's Runs list.
  - Controls 1-24: `diff` of the R2 `P.log` `fired` lines (24) against H's first 24: rc 0, empty (byte-identical).
- **RC** (`Q/hT2`): `Compiling coagent-daemon v0.0.1 (/private/tmp/qg-a4dc3c/h/crates/coagent-daemon)` (dev, then test), `Finished \`dev\` … in 8.64s`, `Finished \`test\` … in 0.35s`, `test result: ok. 15 passed`. rc 0. `SKIPPED`/`NOTE`/`UNRUN` lines: none. `id -u` `501`.
- **F**:
  - fmt root (`hT3`): rc 0, no output.
  - fmt desktop (`hT4`): rc 0, no output.
  - clippy root (`hT5`): rc 0, `Compiling coagent-daemon v0.0.1 (/private/tmp/qg-a4dc3c/h/crates/coagent-daemon)`, `Finished \`dev\` … in 9.96s`. Warning lines: `warning: unused workspace dependency \`rand_core\`` and `warning: workspace (manifest) generated 1 warning`. These are pre-existing, already in BACKLOG at lines 191 and 2110 (two entries on the same thing).
  - clippy desktop (`hT6`): rc 0, `Compiling coagent-app v0.0.1 (/private/tmp/qg-a4dc3c/h/apps/desktop/src-tauri)`, `Finished \`dev\` … in 20.89s`, no warning.

## R. Red first, re-proved (TESTED, shared `Q/TP`, lean)
Each log has its `Compiling coagent-app v0.0.1 (/private/tmp/qg-a4dc3c/k<name>/apps/desktop/src-tauri)` line and its `Finished` line (`RNK_summary.txt`).
- **RF25**: rc 101, `test result: FAILED. 0 passed; 1 failed`, `RED CONTROL 25 (strcpy, two spaces, $CoAgentHome in the middle of an IfThen line) did not fire: ()` at `pk_nsis_hooks.rs:717:27`. 24 fired.
- **RF27**: rc 101, `RED CONTROL 27 ($CoAgentGuard built from a !define in an added macro) did not fire: ()`. 26 fired.
- **RF28**: rc 101, `RED CONTROL 28 (a quoted "/r" in an added macro) did not fire: ()`. 27 fired.
- In all three, controls 1-24 fired first on their own rules: `cmp` of each run's first 24 `fired` lines against H's is rc 0.

## N. Mutants of the new rules (TESTED, `Q/TP`)
| Mutant | rc | First failing line | fired |
|---|---|---|---|
| N1 | 101 | RED CONTROL 25 … did not fire | 24 |
| N2 | 101 | RED CONTROL 25 … did not fire | 24 |
| **N3** | **0** | **survives (green), `ok. 1 passed`** | 28 |
| N4 | 101 | `pk_nsis_hooks.rs:497:15`: `called \`Result::unwrap()\` on an \`Err\` value: "G5b: \"ReadEnvStr\" is in 0 code lines (anywhere, any case, any spacing), not 1"` | 0 |
| **N5** | **0** | **survives (green), `ok. 1 passed`** | 28 |
| N6 | 101 | RED CONTROL 28 … did not fire | 27 |
| N7 | 101 | RED CONTROL 28 … did not fire | 27 |
| N8 | 101 | RED CONTROL 26 (a comment ending in \ and a space before StrCmp "0") did not fire | 25 |
| N9 | 101 | RED CONTROL 26 … did not fire | 25 |

## K. Mutants of the new controls (TESTED, `Q/TP`)
| Mutant | rc | First failing line | fired |
|---|---|---|---|
| K25 (`strcmp`) | 101 | RED CONTROL 25 … did not fire | 24 |
| K26 (no `\`) | 101 | RED CONTROL 26 … did not fire | 25 |
| K27 (`!undef CG`) | 101 | RED CONTROL 27 … did not fire | 26 |
| K28 (`/x`) | 101 | RED CONTROL 28 … did not fire | 27 |

Every result above matches AFTER-BLIND section 2's expectation. `K_diffs.txt` shows each copy against `Q/h`: one changed line each, two for MR4; RF25 and RF27 blank their whole asked ranges.

## G. The D-1 guard and the exit-code assert
**READ.** `rc:359-372` and `rc:378-387` are quoted in `G_rc_lines.txt`. `grep -n -i -e 'impl drop' -e 'fn remove_scratch'`: `45:fn remove_scratch(p: &Path) {` and `362:    impl Drop for Restore<'_> {`. So the only Drop in the file is the guard.

`_restore` (rc:367) is declared after `w`, `sub`, `link` and `before`. Locals drop in reverse order, so it drops before any of them:
- normal path: at the end of the function, after the explicit restore (rc:378) and `remove_scratch`. Its `set_permissions` on a path that no longer exists errs, and `let _` discards that.
- root-skip path: at `return`, after rc:369's restore and `remove_scratch`.
- panic: during unwinding, so `sub` gets 0o700. The scratch tree is left in place, readable.

Nothing declared before it has a Drop that could act on `sub` first.

**TESTED** (each in its own empty target, lean):
- **MR1** (`Q/kMR1T`): `Compiling coagent-daemon v0.0.1 (/private/tmp/qg-a4dc3c/kMR1/crates/coagent-daemon)`, `Finished \`test\` … in 8.59s`, `test result: FAILED. 11 passed; 4 failed`. D-1: `thread 'd1_an_entry_that_cannot_be_read_says_error' (…) panicked at crates/coagent-daemon/tests/redirect_check.rs:380:5:` / `D-1: exit 3 (kept): …` / `left: Some(0)` / `right: Some(3)`. rc:380 is the new `assert_eq!(s.code, Some(3), …)`. Also failing: row11 and row12 (rc:172) and outside_the_profile (rc:422).
- **MR2** (`Q/kMR2T`): `Compiling coagent-daemon v0.0.1 (/private/tmp/qg-a4dc3c/kMR2/crates/coagent-daemon)`, `test result: ok. 15 passed`, rc 0. The only line holding `D-1` is `SKIPPED D-1: running as root`, though `id -u` is 501. Survives: CF-7.
- **MR3** (`Q/kMR3T`): `Compiling coagent-daemon v0.0.1 (/private/tmp/qg-a4dc3c/kMR3/crates/coagent-daemon)`, `test result: FAILED. 14 passed; 1 failed`, D-1 `panicked at …redirect_check.rs:368:5` (`qg MR3`).
  - `find … -type d -name sub` (control): `/private/tmp/qg-a4dc3c/kMR3T/tmp/rc/d177933-2/p/AppData/Local/CoAgent/data/sub`.
  - `find … -type d ! -perm -u=rwx`: empty.
  - `ls -laR` stderr: empty (rc 0).
- **MR4** (`Q/kMR4T`): `test result: FAILED. 14 passed; 1 failed`.
  - First `find`: `/private/tmp/qg-a4dc3c/kMR4T/tmp/rc/d178416-2/p/AppData/Local/CoAgent/data/sub`.
  - Second `find`: the same path (the control fires).
  - `chmod u+rwx` on it (rc 0), then the second `find` again: empty.
- So the guard is what restores the mode (MR3 against MR4). Its absence or early drop (MR2) is not caught.

## W8. BACKLOG (FOUND)
- `git diff BASE H -- BACKLOG.md`: one hunk `@@ -2134,3 +2134,8 @@`. The only `+` lines are the five added at the end; no `-` content line.
- `wc -l`: 2136 at BASE, 2141 at H.
- `diff` of the order's W8 block against the five `+` lines: rc 0, empty.

## B. My blind edits (TESTED)
- PB1 (kB1, `Q/TP`): `ok. 1 passed`, 28 fired: survives, as predicted.
- PB3 (kB3, `Q/TP`): `ok. 1 passed`, 28 fired: survives, as predicted.
- PB5 (kB5, `Q/kB5T`): `Compiling coagent-daemon v0.0.1 (/private/tmp/qg-a4dc3c/kB5/crates/coagent-daemon)`, `ok. 15 passed`: survives, as predicted.

## L. The lane's claims against my runs and its logs (READ `<lane-tmp>` logs only; `L_lane_logs.txt`)
| Lane claim | Mine | Lane log holds |
|---|---|---|
| Base checks, W1 grep 5 → 0 | the same | (git; no log needed) |
| Run 1 red on 25, controls 1-24 fired | RF25 the same | `run1.log`: Compiling app and daemon (`<wt>`), Finished 45.27s, red line, 24 fired; no rc |
| Run 2 red on 27 | RF27 the same | `run2.log`: Compiling, Finished, red line, 26 fired; no rc |
| Run 3 red on 28 | RF28 the same | `run3.log`: Compiling, Finished, red line, 27 fired; no rc |
| Run 4 / final: rc 0, ok. 1 passed, 28 fired | P the same | `run4.log`, `run5.log`: Compiling, Finished, `ok. 1 passed`, 28 fired; no rc |
| mut3: red on 26 after 25 fired | N8 the same | `mut3.log`: `Compiling coagent-app … (/private/tmp/pcug2-357281/mut3/…)`, Finished 23.23s, red line, 25 fired |
| mut6: 11 passed 4 failed, D-1 at rc:380:5 | MR1 the same | `mut6.log`: Compiling daemon from `mut6`, Finished, red lines, `11 passed; 4 failed` |
| RC: 15 passed, SKIPPED D-1 0, `id -u` 501 | the same | `rc1.log`, `rc2.log`: Compiling, Finished, `ok. 15 passed`, no SKIPPED |
| fmt: first pass rc 1, final rc 0 ×2 | rc 0 ×2 | **no log at all** |
| clippy rc 0 for root and desktop; only warning `rand_core` | rc 0 ×2; `rand_core` only on root | `clippy.log` and `clippy2.log` both check the DESKTOP crate set (app + daemon + proto…, no scanner/hook/mcp/cli); **no log of the root clippy**; neither clippy log holds `rand_core` (it is in `rc1.log`, from the build) |
| heavy_runs "printed 1 every time", df ranges | 0 and ≥19 GiB in mine | **no output kept** |
| Scope check printed nothing + control | the same | (git) |
| Main did not move (typed time 21:23:44) | `ls-remote` main = BASE | typed clock: not evidence; my step 0.4 is |

No lane log holds an exit code; the `rc` figures in STATUS are claims. The `test result` lines in the logs agree with them.

## Findings against the lane
- **Minor L-1 (arm c).** Lane STATUS line 71: "the first pass gave rc 1 … Final: `cargo fmt --check` rc 0 … rc 0". No fmt log exists in `<lane-tmp>`, and no output is quoted. Head right: my fmt runs are rc 0 ×2. Fix: keep a log per run and quote the rc.
- **Minor L-2 (arm c).** Lane STATUS line 72: "clippy … rc 0 for `<wt>/Cargo.toml` … The only warning was `unused workspace dependency rand_core`". Both kept clippy logs are of the desktop manifest; the root clippy run has no log, and the warning sentence is not backed by any clippy log. Head right: my root clippy is rc 0, with the `rand_core` warning only.
- **Minor L-3 (arm c).** Lane STATUS line 66: "heavy_runs.sh printed 1 every time", and `df` given as ranges. No output kept.
- **Minor L-4 (arm c).** No lane log holds an exit code. Every "rc 0/101" in STATUS is unrecorded, though each is consistent with the log's `test result` line.
- **Note L-5.** Lane STATUS line 34 names `pk:550` as the comment it changed; at H that line is `pk:584` (550 is its BASE number). The lane passed `<wt>` as `$0`/`$1` instead of the literal and said so (STATUS line 6); I see no effect on any result.

## Findings against the coordinator's rulings (the lane's order and this brief)
- **Note CF-2 (arm b; N3 survives).** G5b's `readenvstr` row has no control. Fix: control 29, a mid-line lower-case `readenvstr` asserting `G5b:`.
- **Note CF-3 (arm b; N5 survives).** G7's "any case" has no control. Fix: control 27 written `!DEFINE`, or a second control.
- **Note CF-7 (arm b; MR2 survives).** A guard dropped at once makes D-1 take its root-skip branch, saying `SKIPPED D-1: running as root` as uid 501, and the suite stays green. Fix: the skip branch checks the uid (or the test asserts it is not root when the chmod bit), so a non-biting chmod is red.
- **Note B-PB3 (arm b; my blind PB3, new; NSIS UNVERIFIED).** The recursive-removal rule looks only at lines whose first token is `rmdir`. `${IfThen} 1 = 1 ${|} RMDir /r "$CoAgentHome\plugin" ${|}` inserted in POSTUNINSTALL is green. If NSIS/LogicLib runs it, that is a second recursive removal. This is the same mid-line gap that CR2-1 found for `StrCpy`, now on the rule that matters most. Fix: make the rule look for `rmdir` ANYWHERE in the line's lower-cased tokens (as G5b does), with a control carrying PB3's text.
- **Note B-PB1 (arm b; = CF-6; NSIS UNVERIFIED).** `ExpandEnvStrings $CoAgentHome "%USERPROFILE%"` between hk:47 and hk:48 is green, and it would move the data folder (and so the check and the one `RMDir /r`) to `<USERPROFILE>\data`. Fix: pin every code line naming `$coagenthome`, as G5 does for `$coagentdata`.
- **Note B-PB5 (arm b; my blind PB5).** The guard's Drop mode is not pinned: `0o400` there is green, because the guard acts only on a panic. Fix if wanted: a panic-path test (MR3's shape, run as its own test with `#[should_panic]` or `catch_unwind`) that then checks the mode of `sub`.
- **Note CF-4, CF-5 (arm b; Friday's ruling 3; not tested, NSIS UNVERIFIED).** Quote marks `'` and the backtick around `/r`; macro parameters, `!searchreplace`/`!searchparse` (and, my reading, `!tempfile`/`!getdllversion`/`!gettlbversion`) as other ways to build `$${X}`.
- **Note CF-1 (outside the arms).** The order's base checks 1 and 2 compared BASE with itself; only `ls-remote origin main` could fail, and it passed.
- **Note (P-6 case).** None arose: controls 1-24 are byte-identical to R2's `P.log`.
- **Open (not the lane's).** BACKLOG holds two entries for the same `rand_core` warning (lines 191 and 2110 at H). Pre-existing; flagged for a merge of the two, not changed here.

## For the owner
This round changed only tests and comments: it took the "awaiting the owner" marks off your two uninstall messages (their words did not change), and it added four more tripwires to the uninstaller's test plus a safety fix to one daemon test. I re-ran everything on this Mac, and every tripwire the order asked for catches its own deliberately broken edit. A few odd spellings, found by me and the drafter, still get past; they are listed for a later round. Nobody built the Windows installer, ran `makensis`, or tried anything on the PC: whether NSIS would even accept those odd spellings is unknown.

## NOT CHECKED
- Anything NSIS does with any form (no `makensis`, no Windows build, no PC step).
- PB2 and PB4 (not run; limit of three blind edits).
- The whole daemon suite, `build.sh`, the app and installer, the earlier checks' `Q` folders.
- `learn_pin` (W7; the order said no work).
