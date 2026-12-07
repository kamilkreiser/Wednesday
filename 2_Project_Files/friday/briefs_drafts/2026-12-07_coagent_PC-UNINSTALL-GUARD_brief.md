From Friday (Kam's laptop coordinator), 2026-12-07. RULED. READ WHOLE FIRST. Your report is your STATUS file; mail, if any, goes to friday-laptop-agent@agentmail.to.

For a NEW Opus seat, PC-UNINSTALL-GUARD, no memory. CoAgent, personal. `<repo>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`; single-quote every path, never `cd`. Cites are the drafter's [READ] at main `f3900ec` (pk test also at 2b `f7a9381`) unless [REASONED]. Main is now `f7a9381` (2b landed); of your files it changed only `pk_nsis_hooks.rs` (+38 lines, Friday's `git diff --stat`): re-read each cited line at your BASE before you rely on its number.

# The PC uninstaller deletes the data folder only when coagentd.exe has just said it holds no link.

## Why
The owner's No runs `RMDir /r "$CoAgentData"` (`hooks.nsh:128`); on his PC (WO-P1 step 8b) it FOLLOWED a junction and deleted the target's marker. NSIS reads no attributes without the banned System plugin, so CoAgent's own program answers, with real tests.

## Base, branch, STATUS, stop
- BASE = `git -C '<repo>' ls-remote origin main` at your start, in STATUS (expected `f7a9381fe2dd04451c3d476aaf9653a6baabd085`; later: its lanes by `merge-base --is-ancestor`). `git -C '<repo>' worktree add --no-track -b pc-uninstall-guard '<coagent>/worktrees/pc-uninstall-guard' BASE` (free locally; check `ls-remote`). Main moves: no merge; Friday orders it.
- STATUS `coagent/5_Project_History/STATUS_PC_UNINSTALL_GUARD.md` every 20 minutes; `STOP Q<n>`, continue the rest; after a compaction re-read brief and STATUS whole. Last lines: head sha, then `READY FOR QA PC-UNINSTALL-GUARD`.

## Case table (owner answered No; KL, KE = the boxes below)
| # | World | Outcome | Said |
|---|---|---|---|
| 1 | no link | 0: removed | - |
| 2-5 | junction at top, deeper; dir, file symlink | 4: kept | KL |
| 6 | hard link outside | not detected: 0, removed; outside content survives [REASONED] | - |
| 7 | `data` itself a link | 4 | KL |
| 7b | profile, `AppData`, `Local`, `CoAgent` a link | 4 (profile down, as `datadir.rs:878`) | KL |
| 8 | other reparse (OneDrive) | 4 [REASONED] | KL |
| 9 | link made after the check | NOT caught (R5) | - |
| 10 | removal stops half way | rest stays | - |
| 11 | unreadable folder | 3: kept | KE |
| 12 | absent | no question (`hooks.nsh:126`) | - |
| 13 | Yes, silent, passive, update | as today | - |
| 14 | `coagentd.exe` missing | `not run`: kept | KE |
| 15 | exit 1-3 (time bound), crash | kept | KE |
| 16 | nsExec `error`/`timeout` | kept | KE |
| 17 | Var unset | kept | KE |

## The subcommand
- `coagentd redirect-check --data-dir <dir>`, shaped as `ctl`/`watch` (`main.rs:88-93`). "link" is CoAgent's pairing word (`src/link.rs`).
- 0 + `none`; 4 + the first link's path; 3 + `error: <reason>` (unreadable, absent, outside the profile, time bound); 2 usage (as `:301-302`); 1 runtime (`:82-85`).
- Windows reuses `win_profile_from_env`, `win_data_dir_rule` (`datadir.rs:786`, `:722`), the loop of `:878-897`, `win_is_reparse_point` (`:816`). Unix: profile `HOME`; `is_symlink()`. Never `open_windows`: it creates the folder (`:888`).
- The walk is a pub fn with a deadline, on its own thread; `main` waits `recv_timeout(20 s)`, then `error: time bound`, 3. In `datadir.rs` (R11); one `USAGE` line.

## The hook (proposed; comments must hold no `nsExec::` or NEVER word: `pk_nsis_hooks.rs:119-124`, `:173` read them)
```
Var CoAgentGuard
!macro CoAgentGuardCheck
  StrCpy $CoAgentGuard "not run"
  ${If} ${FileExists} "$INSTDIR\coagentd.exe"
  ${AndIf} $CoAgentData != ""
  ${AndIf} $UpdateMode <> 1
    nsExec::ExecToStack '"$INSTDIR\coagentd.exe" redirect-check --data-dir "$CoAgentData"'
    Pop $CoAgentGuard
    Pop $CoAgentOut
  ${EndIf}
!macroend
PREUNINSTALL: !insertmacro CoAgentStopDaemon, then !insertmacro CoAgentGuardCheck
CoAgentDataQuestion, after its MessageBox MB_YESNO line:
    StrCmp $CoAgentGuard "0" 0 coagent_data_kept
    RMDir /r "$CoAgentData"
    Goto coagent_keep_data
    coagent_data_kept:
    StrCmp $CoAgentGuard "4" 0 coagent_guard_failed
    MessageBox MB_OK|MB_ICONINFORMATION "<KL>" /SD IDOK
    Goto coagent_keep_data
    coagent_guard_failed:
    MessageBox MB_OK|MB_ICONINFORMATION "<KE>" /SD IDOK
    coagent_keep_data:
```
KL (R6; AWAITING THE OWNER in comment and STATUS): "CoAgent kept your data folder and deleted nothing: $CoAgentData. This folder, or something inside it, points to another place on this PC, and deleting it could have removed files there." KE (R12): "CoAgent kept your data folder and deleted nothing: $CoAgentData. It could not check that deleting it was safe." No macro parameter (`body()`, `:97-99`). Comments `hooks.nsh:1-14`, `:117-122` gain R4, R5 and the awaited words. StrCmp jumps [REASONED]: PC rows 1-2 prove them.

## Tests
**Red first:** write the tests, run them on the unchanged code, quote the failures in STATUS, then code.
**Mac, `crates/coagent-daemon/tests/redirect_check.rs` (`#![cfg(unix)]`, real symlinks):** the built `coagentd`, `env_clear()`, `HOME` = a made-up profile under `CARGO_TARGET_TMPDIR` (not `common`, which needs the tools folder). Rows 1-5, 6 (0: the limit), 7, 7b (every level), 11 (chmod 000; skipped as root, said), 12 (3, still absent); outside the profile 3; usage 2; two links, one path; a link to a folder holding an unreadable one gives 4, not 3 (never entered); tree snapshot (names, kinds, sizes, mtimes) unchanged after every row; past deadline gives the time bound.
**PC, `tests/win_redirect_check.rs` (`#![cfg(windows)]`):** a `win_support::scratch` profile as the child's `USERPROFILE`; junctions by `cmd /d /c mklink /J` (no Administrator, says `win_datadir.rs:221`). Rows 1-3, 6, 7, 7b, one path, never entered, absent, outside. Rows 4-5 by `symlink_dir`/`_file`: OS error 1314 prints `UNRUN: row <n>`, returns.
**`dn_help.rs`:** the new line shown; red: `main.rs` copy without it.
**Pins:** `:173`'s count becomes its own rule (= 3). After 2b's last rule (`f7a9381:281-291`): G1 `code(CoAgentGuardCheck)` = a `GUARD_CHECK` const. G2 `code(PREUNINSTALL)` = stop insert, then check insert (once in the file). G3 in the question: `MessageBox MB_YESNO…`, the `StrCmp … "0"` line, `THE_ONE_RECURSIVE`, `Goto coagent_keep_data`, then `coagent_data_kept:`; both new boxes `MessageBox MB_OK|MB_ICONINFORMATION`, with `$CoAgentData`, ending `/SD IDOK`. G4 code lines naming `$coagentguard` = the shape's four, in order.
Red controls after 2b's 9-11, each asserting its own rule's message (as `:336-339`): 20 the `$UpdateMode` line removed (G1; R13); 12 a fourth nsExec line (count); 13 the check aimed at `"$CoAgentHome\plugin"` (G1); 14 check insert removed, 15 inserts swapped (G2); 16 `StrCmp "0"` removed, 17 its jumps swapped, 18 KL without `/SD IDOK` (G3); 19 `StrCpy $CoAgentGuard 0` in an added macro (G4). Older rule first: re-form twice at most, then `STOP Q<n>`.

## Scope and runs
- Files (CLOSED): `crates/coagent-daemon/src/{main,datadir}.rs`, `crates/coagent-daemon/tests/{redirect_check,win_redirect_check,dn_help}.rs`, `apps/desktop/src-tauri/{windows/hooks.nsh,tests/pk_nsis_hooks.rs}`. Else `STOP Q<n>`.
- Scope check, prints nothing: `git -C '<wt>' diff --name-only BASE...HEAD | /usr/bin/grep -v -E '^(crates/coagent-daemon/(src/(main|datadir)|tests/(redirect_check|win_redirect_check|dn_help))\.rs|apps/desktop/src-tauri/(windows/hooks\.nsh|tests/pk_nsis_hooks\.rs))$'`; control: fed `crates/coagent-daemon/src/lib.rs`, it prints it.
- Before each run: `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` prints 0-2; `df -g` ≥ 8 on `/private/tmp`, ≥ 2 on `/Volumes/Laptop-DEV`; B = `/private/tmp/pcug-<6 hex>`, an empty target per run.
- You never `cd`, so rustup misses `rust-toolchain.toml` [REASONED]: set `RUSTUP_TOOLCHAIN`. UNRUN literals:
  - `bash -c 'export CARGO_TARGET_DIR=B/td RUSTUP_TOOLCHAIN=1.100.0; . "<wt>/scripts/env.sh"; rustc --version; cargo build --locked --workspace --bins --manifest-path "<wt>/Cargo.toml" && cargo test --locked --no-fail-fast -p coagent-daemon --manifest-path "<wt>/Cargo.toml"'` (`env.sh:7-21` keeps the target, finds `<coagent>/tools`; build first as `test-daemon.sh:10`). Log: `Compiling coagent-daemon` from `<wt>`.
  - Same with `B/ta`: `cargo test --locked --manifest-path "<wt>/apps/desktop/Cargo.toml" --test pk_nsis_hooks`. Log: `Compiling coagent-app`.
  - fmt `--check`, clippy `--all-targets --locked -- -D warnings` (`check.sh:11-12`), both workspaces.
- No app or installer build, no makensis, nothing on the PC, nothing installed.

## PC appendix (Friday sends it; the seat writes it in STATUS whole)
WO-P1's rules (`STATUS_PACKAGING.md:286`): no Administrator, nothing installed, silent, `C:\c2c\pg` absent first, a dialog = record, STOP.
1. Clone your final head (written out in full) as WO-P1 steps 2-3; `RUSTUP_TOOLCHAIN=1.100.0`; `cargo test --locked -p coagent-daemon --test win_redirect_check -- --test-threads=1` (report `UNRUN:` lines); build `coagentd` release.
2. Stand-in `.nsi` as step 8b's (`:321`) plus `InstallDir C:\c2c\pg\prog` (that `coagentd.exe`), stub `Var PassiveMode`/`UpdateMode`, `!include` the head's `hooks.nsh`; Section: `!insertmacro NSIS_HOOK_PREUNINSTALL`, the question's lines after `MessageBox MB_YESNO` through `coagent_keep_data:` EXTRACTED by PowerShell, `$CoAgentGuard` to `<profile>\guard.txt`. Variants: empty InstallDir (14), no PRE (17).
3. Per row: profile `C:\c2c\pg\r<n>\p` with `data\sub\own.txt`, `r<n>\elsewhere\marker.txt`, the link by `New-Item -ItemType`; run by `cmd.exe /d /c "set USERPROFILE=…&& <stand-in>"` (WO-P1 step 7). Report `guard.txt`, **`marker survives: True`**, `data left:`, the `LinkType` listing. Rows 1-7b, 11 (`icacls` deny), 14, 17; privilege refused: UNRUN. Not run: 8-10, 15, 16.

## RULED BY THE COORDINATOR (binds you; wins over any section above)
- R1 Route C, no NSIS scan: one read-only `coagentd` subcommand tests the folder, each folder from the profile down, everything under it; never enters a link; stops at the first; creates nothing; bounds its own time. 0 `none`, 4 path, else error. Windows: any reparse point (0x400); Unix: symlink.
- R2 Run in PREUNINSTALL after the stop by ONE more pinned `nsExec::ExecToStack` line (count 3, own red control), exit code in a Var; delete ONLY on exactly `0`; anything else KEEPS.
- R3 `system::call` stays in NEVER; no System plugin.
- R4 Any link keeps EVERYTHING and says so; no walking removal. Hard links undetected: a stated limit; PC row 6 proves the outside file survives.
- R5 The check-to-removal window is a named residual (comment, STATUS); not closed.
- R6 KL is the owner's: placeholder marked awaiting him, `/SD IDOK`. No half-way box: follow-up.
- R7 Scope closed as listed; controls from 12, rules after 2b's.
- R8 Base = main at your start; never merge on your own; scope check from that base.
- R9 Only the runs listed, own targets, heavy-runs, floors; push only `pc-uninstall-guard`.
- R10 PC: the Windows tests in `C:\c2c`, one stand-in run per row, `marker survives: True`, silent, no Administrator; privilege rows UNRUN.

## RULED ON THE DRAFTER'S FIVE POINTS (binds you, with R1 to R10; where one differs from a section above, this wins)
- R11 No new module: all new product code is in `datadir.rs` and `main.rs`; `lib.rs` is not touched. This narrows R7.
- R12 KL and KE are the OWNER'S words and are on a card to him today. Build on the two placeholders above, each marked AWAITING THE OWNER in a comment and in STATUS, each held ONCE in `hooks.nsh` and once as a const in the pin test, so new words are a two-line change. KL was corrected by Friday ("This folder, or something inside it"): the draft's form was false for rows 7 and 7b.
- R13 Updates: the check does not run when `$UpdateMode` is 1: ONE `${AndIf} $UpdateMode <> 1` line inside `CoAgentGuardCheck`, so G1 pins it; red control 20. What running it always protected: nothing reads the result in an update (`NSIS_HOOK_POSTUNINSTALL`'s body sits inside `${If} $UpdateMode <> 1`, `hooks.nsh:149` at `f7a9381`, read by Friday), and a wrong skip keeps the folder, since the Var starts `not run`. [REASONED by Friday, unread: that `$UpdateMode` is already set when PREUNINSTALL runs.] If you find it is not, say so in STATUS; no STOP.
- R14 A Windows type-check on this Mac is ALLOWED, once, after the Mac suites are green and before READY: read `scripts/windows/README.md`, then `bash '<wt>/scripts/windows/build.sh' --offline` (heavy-runs and the floors first). It builds the programs for Windows with no network; it compiles the `cfg(windows)` PRODUCT code, NOT `tests/win_redirect_check.rs`: say that in STATUS. Exit 0: quote its `coagentd` line. Exit 1 from your own files: fix. Exit 1 from a file outside your scope, exit 2, or a refused cache: write `UNRUN: windows type-check (<its line>)` and go on. Never `--fill-cache`, never without `--offline`, nothing installed. Friday read only the script's first 30 lines.
- R15 Not in this round: the plugin-folder removals in POSTUNINSTALL (`hooks.nsh:152-155` at `f7a9381`: two named `Delete` lines, two plain `RMDir`). Name them in STATUS as a residual (a link at `plugin` could take those two named files from where it points); no code.
- R16 Count the `RMDir` lines of `hooks.nsh` at your BASE and write the count in STATUS (Friday's note said five, the first drafter's search four). Do not edit `STATUS_PACKAGING.md`; if its lines 189 and 486 are stale against your BASE, say so in your own STATUS.
- R17 A second reader is reading this brief now. Its findings reach you as `…PC-UNINSTALL-GUARD_ADDENDUM-1…`, marked unverified, by a short pointer in your pane: confirm with a `## ADDENDUM-1` section in STATUS. After any compaction re-read this brief, every addendum and STATUS whole.

## NOT READ / UNRUN
UNRUN: everything. NOT READ: NSIS manual and sources (StrCmp, `/SD`, nsExec timeout, labels); the bundler template (hook order per `STATUS_PACKAGING.md:163-176`); `mklink /J` without Administrator; rustup's toolchain-file lookup.
