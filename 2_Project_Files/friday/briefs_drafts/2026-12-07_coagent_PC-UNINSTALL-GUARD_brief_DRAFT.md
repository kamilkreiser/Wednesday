From Friday, 2026-12-07. DRAFT for Friday to rule. READ WHOLE FIRST.

For a NEW Opus seat, PC-UNINSTALL-GUARD, no memory. Project CoAgent, personal. Repo `R` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`. [READ] = read at main `f3900ec` (pk test also at packaging-2b `f7a9381`); [REASONED] = not read or run: the PC appendix proves it.

# The PC uninstaller deletes the data folder only when coagentd.exe has just said it holds no link.

## Why
`RMDir /r "$CoAgentData"` (`hooks.nsh:128` [READ]) runs when the owner answers No to "Keep your CoAgent data?". On his PC (WO-P1 step 8b, NSIS 3.13) `RMDir /r` FOLLOWED a junction and deleted the marker file it pointed at. NSIS cannot read file attributes without the System plugin, which the pin bans (`pk_nsis_hooks.rs:40`). So CoAgent's own program answers, where the logic has real tests.

## Base, branch, STATUS, stop
- `git -C "$R" ls-remote origin main`; record it as BASE in STATUS (expected `f3900ec28af9ea481ef8123a842ca453dc4878d8`; if later, name the lanes it holds with `git -C "$R" merge-base --is-ancestor origin/<lane> BASE`).
- `git -C "$R" worktree add --no-track -b pc-uninstall-guard '<coagent>/worktrees/pc-uninstall-guard' BASE` (name free locally [READ `ls worktrees/`]; check `ls-remote origin pc-uninstall-guard` prints nothing).
- Main moves during the round: do NOT merge; finish; Friday orders the merge-in.
- STATUS `coagent/5_Project_History/STATUS_PC_UNINSTALL_GUARD.md`, every 20 minutes. Unsettled: `STOP Q<n>`, continue what does not depend on it. After a compaction re-read this brief and STATUS whole.
- Last lines: the head sha, then `READY FOR QA PC-UNINSTALL-GUARD`.

## Case table (owner answered No; KL, KE = the boxes below)
| # | World | Outcome | Said |
|---|---|---|---|
| 1 | no link | 0, `RMDir /r`, gone | - |
| 2-5 | junction at top / deeper, dir or file symbolic link | 4, nothing removed | KL |
| 6 | hard link to an outside file | not detected: 0, name removed, outside content survives [REASONED] | - |
| 7 | `data` itself a link | tested first: 4 | KL |
| 7b | profile, `AppData`, `Local` or `CoAgent` a link | tested from the profile down (`datadir.rs:878`): 4 | KL |
| 8 | other reparse kinds (OneDrive) | 0x400: 4 [REASONED] | KL |
| 9 | link made between check and removal | NOT caught: residual R5 | - |
| 10 | removal stops half way | the rest stays (follow-up) | - |
| 11 | unreadable folder | 3, kept | KE |
| 12 | folder absent | no question (`hooks.nsh:126`) | - |
| 13 | Yes, silent, passive, update | as today (`:125-127`) | - |
| 14 | `coagentd.exe` missing at PRE | Var `not run`, kept | KE |
| 15 | exit 1, 2, 3 (time bound included), crash | kept | KE |
| 16 | nsExec `error`/`timeout` | kept | KE |
| 17 | Var unset (check never ran) | `""`, kept | KE |

## The subcommand
- `coagentd redirect-check --data-dir <dir>`: the shape of `ctl`/`watch` (`main.rs:88-93` [READ]). Not "link": that is CoAgent's word for pairing (`src/link.rs`, lane LINK-UI).
- Exit 0 + `none`; 4 + the first link's path; 3 + `error: <reason>` (unreadable, absent, outside the profile, profile unset, time bound); 2 usage (as `main.rs:301-302`); 1 runtime (`:82-85`).
- Windows: `win_profile_from_env`, `win_data_dir_rule` (`datadir.rs:786`, `:722`), the profile-down `symlink_metadata` loop of `:878-897`, then the tree; link = `win_is_reparse_point` (`:816`). Unix: profile = `HOME`, data strictly below it; link = `is_symlink()`.
- Descends only into non-link directories; stops at the first find; writes nothing. MUST NOT reuse `open_windows`: it creates the folder (`:888`).
- Time: the walk (a pub fn taking a deadline) runs on its own thread; `main` waits `recv_timeout(20 s)`, then `error: time bound`, 3.
- In `datadir.rs` (FOR FRIDAY 1). `USAGE` gains one line.

## The hook (proposed shape; no comment may hold `nsExec::` or a NEVER word: those pins read comments, `pk_nsis_hooks.rs:119-124`, `:173`)
```
Var CoAgentGuard
!macro CoAgentGuardCheck
  StrCpy $CoAgentGuard "not run"
  ${If} ${FileExists} "$INSTDIR\coagentd.exe"
  ${AndIf} $CoAgentData != ""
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
KL (R6, marked AWAITING THE OWNER in comment and STATUS): "CoAgent kept your data folder and deleted nothing: $CoAgentData. Something inside it points to another place on this PC, and deleting it could have removed files there." KE: FOR FRIDAY 2. No macro parameter (`body()` finds `!macro <name>\n`, `:97-99`). Pop order as `hooks.nsh:57-58`. Comments `:1-14` and `:117-122` gain R4's limit, R5's window, the awaited words. StrCmp's jumps [REASONED]: PC rows 1 and 2 prove them.

## Tests
**Red first:** write the tests, run them on the unchanged code, quote the failures in STATUS, then code.
**Mac, `crates/coagent-daemon/tests/redirect_check.rs` (`#![cfg(unix)]`, real symbolic links):** runs `CARGO_BIN_EXE_coagentd` with `env_clear()`, `HOME` = a made-up profile under `CARGO_TARGET_TMPDIR`; not the `common` module (it needs the tools folder). Rows 1-5, 7, 7b (each level, the profile too), 6 (hard link → 0, the limit pinned), 11 (chmod 000, restored; skipped as root, said), 12 (→ 3, still absent); outside the profile or `data` = profile → 3; usage → 2; two links → one path; a link to a folder holding an unreadable one → 4, not 3 (never entered); every row: whole-tree snapshot (names, kinds, sizes, mtimes) equal after; the pub fn with a past deadline → time-bound error.
**PC, `tests/win_redirect_check.rs` (`#![cfg(windows)]`):** `win_support::scratch` profile passed as the child's `USERPROFILE` (never `set_var`); junctions by `cmd /d /c mklink /J` (no Administrator, per the comment at `win_datadir.rs:221`). Rows 1-3, 6 (`hard_link` → 0), 7, 7b (`CoAgent`, `AppData`), one path, never entered, absent, outside. Rows 4, 5 (`symlink_dir`/`symlink_file`): on OS error 1314 print `UNRUN: row <n> needs the symbolic-link privilege` and return.
**`dn_help.rs`:** the help holds the new line; red control: a `main.rs` copy without it.
**Text pins (`pk_nsis_hooks.rs`):** `:173`'s count becomes its own rule, `nsExec::` = 3. New rules at the END of `check()`, after 2b's `OWNER_LINES` rule (`f7a9381:281-291`), in order:
- G1 `code(CoAgentGuardCheck)` = a `GUARD_CHECK` const.
- G2 `code(PREUNINSTALL)` = the stop insert then the check insert; the check inserted once in the file.
- G3 in the question: the line before `THE_ONE_RECURSIVE` is `StrCmp $CoAgentGuard "0" 0 coagent_data_kept`, before that the `MessageBox MB_YESNO` line, after it `Goto coagent_keep_data`, then `coagent_data_kept:`; both new boxes start `MessageBox MB_OK|MB_ICONINFORMATION`, hold `$CoAgentData`, end `/SD IDOK`.
- G4 every code line naming `$coagentguard` = the four above, in file order.

Red controls after 2b's 9-11, each asserting its own rule's message (as `:336-339`): 12 a fourth nsExec line in an added macro (count); 13 the check pointed at `"$CoAgentHome\plugin"` (G1); 14 the check insert removed (G2); 15 the two inserts swapped (G2); 16 the `StrCmp "0"` line removed (G3); 17 its jumps swapped (G3); 18 KL without `/SD IDOK` (G3); 19 `StrCpy $CoAgentGuard 0` in an added macro (G4). An older rule fires first: re-form at most twice, then `STOP Q<n>`.

## Scope and runs
- Files (CLOSED): `crates/coagent-daemon/src/{main,datadir}.rs`, `crates/coagent-daemon/tests/{redirect_check,win_redirect_check,dn_help}.rs`, `apps/desktop/src-tauri/windows/hooks.nsh`, `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs`. Anything else: `STOP Q<n>`.
- Scope check, must print nothing: `git -C '<wt>' diff --name-only BASE...HEAD | /usr/bin/grep -v -E '^(crates/coagent-daemon/(src/(main|datadir)\.rs|tests/(redirect_check|win_redirect_check|dn_help)\.rs)|apps/desktop/src-tauri/(windows/hooks\.nsh|tests/pk_nsis_hooks\.rs))$'`. Control: the same grep fed `crates/coagent-daemon/src/lib.rs` prints it.
- Before each run: `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` prints 0 to 2; `df -g /private/tmp` ≥ 8, `df -g /Volumes/Laptop-DEV` ≥ 2. B = `/private/tmp/pcug-<6 hex>`, each run its own empty target.
- Toolchain: `rust-toolchain.toml` says 1.100.0 [READ], but rustup reads it from the CURRENT folder [REASONED] and you never `cd`, so set `RUSTUP_TOOLCHAIN=1.100.0` and quote `rustc --version`. All UNRUN by the drafter:
  - daemon: `bash -c 'export CARGO_TARGET_DIR=B/td RUSTUP_TOOLCHAIN=1.100.0; . "<wt>/scripts/env.sh"; rustc --version; cargo build --locked --workspace --bins --manifest-path "<wt>/Cargo.toml" && cargo test --locked --no-fail-fast -p coagent-daemon --manifest-path "<wt>/Cargo.toml"'` (`env.sh` keeps a set target and finds `<coagent>/tools` from the worktree, `:7-21` [READ]; the build is what `test-daemon.sh:10` does first). The log shows `Compiling coagent-daemon` from `<wt>`.
  - app pin: same prefix with `B/ta`, `cargo test --locked --manifest-path "<wt>/apps/desktop/Cargo.toml" --test pk_nsis_hooks`; log shows `Compiling coagent-app` from `<wt>`.
  - `cargo fmt --all --check` and `cargo clippy --workspace --all-targets --locked -- -D warnings` (`scripts/check.sh:11-12`) with `--manifest-path`, for both workspaces.
- Nothing else: no app or installer build, no makensis, no PC program, nothing installed. Push `pc-uninstall-guard` only.

## PC appendix (Friday sends it; the seat writes it in STATUS whole)
Rules as WO-P1 [READ `STATUS_PACKAGING.md:286`]: no Administrator, nothing installed, silent, throwaway folders under `C:\c2c\pg` (all absent first), a dialog = record and STOP.
1. Bundle and clone of the head as WO-P1 steps 2-3 (`{{GUARD_HEAD}}`); `RUSTUP_TOOLCHAIN=1.100.0`; `cargo test --locked -p coagent-daemon --test win_redirect_check -- --test-threads=1`; every `UNRUN:` line reported; then `cargo build --release --locked -p coagent-daemon --bin coagentd`.
2. Stand-in `C:\c2c\pg\standin.nsi`: `Unicode true`, `RequestExecutionLevel user`, `SilentInstall silent`, `InstallDir C:\c2c\pg\prog` (holds the built `coagentd.exe`), stub `Var PassiveMode`/`Var UpdateMode`, `!include` the head's `hooks.nsh`; one Section: `!insertmacro NSIS_HOOK_PREUNINSTALL`, then the head's lines from after the `MessageBox MB_YESNO` line through `coagent_keep_data:`, EXTRACTED by PowerShell from the file (never typed), then `$CoAgentGuard` written to `<profile>\guard.txt`. Variants: `noprog` (InstallDir an empty folder, row 14) and `nopre` (no PRE insert, row 18). Compile with step 8b's makensis.
3. Per row, profile `C:\c2c\pg\r<n>\p`, `data` = `p\AppData\Local\CoAgent\data\sub\own.txt`, `C:\c2c\pg\r<n>\elsewhere\marker.txt`, the link by `New-Item -ItemType Junction|SymbolicLink|HardLink`; run `Start-Process cmd.exe -ArgumentList '/d /c "set USERPROFILE=C:\c2c\pg\r<n>\p&& C:\c2c\pg\standin.exe"' -Wait -PassThru` (as WO-P1 step 7). Report `guard.txt`, `"marker survives: " + (Test-Path …marker.txt)` = **`marker survives: True`** in every row, `data left:`, and the listing with `LinkType`. Rows 1-7b, 11 (deny by `icacls` on own folder; refused: UNRUN), 14, 18. A row refused for privilege: UNRUN, not a STOP. Rows 8, 9, 10, 15-17: not run on the PC.

## RULED BY THE COORDINATOR (binds you; wins over any section above)
- R1 Route C: no NSIS scan. One read-only `coagentd` subcommand: tests the folder, every folder from the profile down to it, everything under it; never enters a link; stops at the first; creates nothing; bounds its own time. 0 = `none`, 4 = path, other = error. Windows link = attribute 0x400; Unix = symbolic link.
- R2 Run in PREUNINSTALL after the stop, by ONE more pinned `nsExec::ExecToStack` line (count 2 → 3, own red control); exit code in a Var; delete ONLY on exactly `0`. Everything else keeps.
- R3 `system::call` stays in NEVER. Nothing uses the System plugin.
- R4 Any link keeps everything and says so. No walking removal. Hard links not detected: a limit in STATUS and the comment; PC row 6 proves the outside file survives.
- R5 The window between check and removal is a named residual, stated in comment and STATUS; not closed.
- R6 KL as above, the owner's to rule, marked so; `/SD IDOK`. Row 10's box is out of this round: follow-up.
- R7 Scope closed as listed; 2b touches `pk_nsis_hooks.rs`: controls from 12, rules after 2b's.
- R8 Base from `ls-remote` at start; no merge of your own; scope check against your recorded base.
- R9 Runs only as listed, own targets, floors, heavy-runs check; push only `pc-uninstall-guard`.
- R10 PC: `cargo test` of the Windows file in `C:\c2c` plus one stand-in run per row, `marker survives: True`, silent, no Administrator; privilege rows UNRUN.

## FAULTS OF THE FIRST DRAFT, HOW MET
1 no macro parameter (`CoAgentGuardCheck` reads `$CoAgentData`). 2 row 10's box dropped (R6); no `ClearErrors` needed. 3 every literal has `-C` or `--manifest-path`. 4 scope check from the recorded BASE, no merge. 5 boxes `/SD IDOK`, stand-in silent. 6 profile from the made-up `USERPROFILE` per child; no new `ReadEnvStr` or `StrCpy $CoAgentHome/Data` in hooks.nsh. 7 gone: no System line (R3). 8 controls reach their own rules; the Var's start is `not run`. 9 the stand-in includes the head file, inserts the real PRE hook, extracts the arm; NSIS still first compiles on the PC (stated). 10 `merge-base --is-ancestor`, `Compiling` lines, 2 GiB floor.

## FOR FRIDAY TO RULE
1. R7 says "one new module beside datadir.rs", but a module needs `pub mod` in `lib.rs:25-43` [READ], which R7 does not list. Drafter: code in `datadir.rs`, no new module.
2. KE, the box when the check could not answer (rows 11, 14-18). Drafter's placeholder, the owner's to rule: "CoAgent kept your data folder and deleted nothing: <path>. It could not check that deleting it was safe."
3. KL says "Something inside it", false for rows 7 and 7b (the folder or one above it is the link). For the owner's card.
4. A Windows type-check on the Mac (`scripts/windows/build.sh` kit) is outside R9; without it the Windows test and `cfg(windows)` code first compile on the PC.
5. The check also runs during updates (PRE always runs): up to 20 s added. Skip when `$UpdateMode = 1`?

## NOT READ / UNRUN
UNRUN: everything. NOT READ: NSIS sources and manual (StrCmp, `/SD`, nsExec without `/TIMEOUT`, label scope); the bundler template (hook order is `STATUS_PACKAGING.md:163-176`'s reading); whether `mklink /J` needs no Administrator; whether rustup reads the toolchain file from the current folder.
