From Friday, 2026-12-07. DRAFT for Friday to rule. READ WHOLE FIRST.

For a NEW seat on Opus, PC-UNINSTALL-GUARD, no memory. Project: CoAgent, personal. [READ] = the drafter opened it at main `f3900ec28af9ea481ef8123a842ca453dc4878d8`; [REASONED] = not read or run: proven by the PC appendix before you rely on it.

# The PC uninstaller's "delete my data" answer must never remove anything outside the data folder.

**Why.** `hooks.nsh:128` `RMDir /r "$CoAgentData"` runs when the owner answers No to "Keep your CoAgent data?" (`:127`) [READ]. On the owner's PC (WO-P1 step 8b, NSIS 3.13) `RMDir /r` FOLLOWED a junction and deleted `marker.txt` in its target. The guard sits inside the owner's ruling "Ask, with keep selected".

## Base, branch, stop
- `git ls-remote origin main`. If it prints `f3900ec…`: `git worktree add --no-track -b pc-uninstall-guard '<coagent>/worktrees/pc-uninstall-guard' f3900ec28af9ea481ef8123a842ca453dc4878d8` (name free on origin and in `worktrees/` [READ]). If it prints a commit holding `packaging-2b` (`f7a9381…`), branch from that. Anything else: `STOP Q1`.
- `packaging-2b` (not on main; check in progress) adds a rule at the end of `check()` and controls 9-11 at the test's end (`pk_nsis_hooks.rs:281-291`, `:363-378` at f7a9381 [READ]). Number yours from 12. When 2b lands, merge main: keep 2b's lines first in both conflicting tails.
- STATUS: `coagent/5_Project_History/STATUS_PC_UNINSTALL_GUARD.md`, every 20 minutes, last line `IN PROGRESS: …`. Unsettled: `STOP Q<n>`, continue what does not depend on it. After a compaction re-read this brief and STATUS whole.
- Last lines: the head sha, then `READY FOR QA PC-UNINSTALL-GUARD`.

## The case table (rule A; "K" = the owner's kept-folder words, FOR FRIDAY 2)
| # | World | Outcome, in order | Printed |
|---|---|---|---|
| 1 | no link anywhere | scan clean → `RMDir /r` → folder gone | nothing (as today) |
| 2 | junction at the top of `data` | scan finds it → nothing removed | K |
| 3 | junction deeper (`data\sub\j`) | same | K |
| 4 | directory symbolic link | same | K |
| 5 | file symbolic link | same | K |
| 6 | hard link to a file outside | not detected; its name removed; the outside content survives (a delete removes one name) [REASONED] | nothing |
| 7 | `data` itself a link | the scan tests `data` itself first → nothing removed | K |
| 7b | `CoAgent`, `AppData\Local` or `AppData` a link | tested from `AppData` down → nothing removed (the daemon refuses these too, `datadir.rs:853-856` [READ]) | K |
| 8 | other reparse kinds, OneDrive placeholder | as row 2: reparse attribute [REASONED] | K |
| 9 | link made between question and removal | the scan runs AFTER No, just before `RMDir /r`; a link made after its last read is NOT caught: residual, stated in STATUS and the comment | nothing |
| 10 | removal stops half way (a locked file) | rest left in place; error flag set [REASONED] | "CoAgent could not remove all of its data folder: <path>. What is left is still there." |
| 11 | a folder the scan cannot read | treated as a link: nothing removed (fail to keeping) | K |
| 12 | folder absent | no question (`:126` [READ]), nothing removed | nothing |
| 13 | owner answers Yes, or silent | jump to `coagent_keep_data` (`:127`, `:129` [READ]); no scan; nothing changes | nothing |

## Recommendation: A
- **(A) conservative:** any reparse point under `data`, or `data` or a folder above it being one, keeps EVERYTHING and says so. The scan only reads and stops at the first find, never entering a link. Cost: with a link present (CoAgent makes none [REASONED]) the owner deletes the folder himself.
- **(B) walking:** delete file by file, removing each link unfollowed. Needs a recogniser for every link kind, which cannot be finished (Friday's preference), and per-file `Delete` lines that break `pk_nsis_hooks.rs:223` [READ]. Cost: a half-removed folder whenever it meets an unknown kind, and far more code on a deletion path.

## How, in NSIS
- `hooks.nsh` uses LogicLib (`:24`) and nsExec (`:56`, `:63`) only [READ]. The bundler fetches NSIS 3.13 and `nsis_tauri_utils` (`package-windows.ps1:19-20` [READ]).
- **No NSIS instruction returns attributes; `IfFileExists` follows links** [REASONED]. Reading `FILE_ATTRIBUTE_REPARSE_POINT` (0x400, as `datadir.rs:803-818` does [READ]) needs the System plugin: `System::Call 'kernel32::GetFileAttributesW(w …) i .r0'`, or FileFunc.nsh's `${GetFileAttributes}`, which wraps it [REASONED].
- **The pin bans `system::call`** (`pk_nsis_hooks.rs:40` [READ]); `!include FileFunc.nsh` would pass it doing the same thing. Do not choose: `STOP Q<n>` (FOR FRIDAY 4).
- `GetFileAttributes` on a link returns the link's own attributes, not its target's [REASONED: PC row 2 proves it].
- The scan walks with `FindFirst`/`FindNext`/`FindClose` and a pushed list of folders [REASONED]. No `${If}` inside `CoAgentDataQuestion`: `:253-257` allows one [READ]. Put the scan in its own macro.
- Not proposed: `dir /A:L /S` through nsExec (a third `nsExec::` line breaks `:173` [READ]).
- Hard links: a link count needs `GetFileInformationByHandle` and a structure through System [REASONED]. Proposed: not detected; row 6 is proven on the PC.
- Proposed shape (yours to correct):
  `MessageBox … IDYES coagent_keep_data`
  `!insertmacro CoAgentLinkScan "$CoAgentData"` (sets `$CoAgentLinks` to `none`, or else shows K)
  `StrCmp $CoAgentLinks "none" 0 coagent_keep_data`
  `RMDir /r "$CoAgentData"`
  Any value but `none` keeps.

## The text pin (`pk_nsis_hooks.rs`)
- New rule: in `CoAgentDataQuestion`, the two code lines just before `THE_ONE_RECURSIVE` are exactly the scan line naming `"$CoAgentData"` and the `StrCmp … "none" 0 coagent_keep_data` line. `CoAgentLinkScan`'s body is pinned as exact code lines (as `OWNER_RUN` is): it tests 0x400, the folder itself and those above, and keeps on a failed read.
- Place it LAST in `check()`, after 2b's rule: older controls keep their reasons; new ones touch only the guard and reach it. Each asserts the new rule's own phrase, as control 8 does (`:336-339`).
- Red controls, from 12: (a) the scan line removed; (b) the `StrCmp` line removed; (c) the two lines moved after `RMDir /r`; (d) the scan pointed at `"$CoAgentHome\plugin"`; (e) the jumps swapped (`StrCmp $CoAgentLinks "none" coagent_keep_data 0`); (f) the 0x400 test removed from the macro body. If an older rule catches one first, re-form it at most twice, then `STOP Q<n>`.
- Update the module comment (`:1-12`) and the hooks comment (`:117-122`) in the same commit.

## Scope (CLOSED)
- Files: `apps/desktop/src-tauri/windows/hooks.nsh`, `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs`. Any other file: `STOP Q<n>`. Scope check: `git diff --name-only <base>...HEAD | /usr/bin/grep -v -E '^apps/desktop/src-tauri/(windows/hooks\.nsh|tests/pk_nsis_hooks\.rs)$'` prints nothing. Control: a planted `pk_scripts.rs` path prints.
- Runs: `cargo test --test pk_nsis_hooks` only, own empty target under `/private/tmp`, after `heavy_runs.sh` and `df -g /private/tmp` (floor 8 GiB). No app or installer build, no makensis, nothing installed. No PC program: the appendix goes in STATUS; Friday sends it. Push `pc-uninstall-guard` only. As `…PACKAGING-2_brief.md` section 5 [READ]; nothing overtaken.

## PC WORK ORDER APPENDIX (for the Windows helper, sent by Friday)
Step 8b's world [READ `STATUS_PACKAGING.md:321`]: `%LOCALAPPDATA%\tauri\NSIS-3.13\makensis.exe`; a stand-in `.nsi` with `Unicode true`, `RequestExecutionLevel user`, `SilentInstall silent`, run by `Start-Process -Wait -PassThru`; throwaway folders `C:\c2c\pkguard\<row>` (absent first), never a real data folder. No Administrator, nothing installed, any dialog recorded and STOP.
- Stand-in (the seat writes it whole in STATUS): `!include` the head's `hooks.nsh` with stub `Var PassiveMode`/`Var UpdateMode`; set `$CoAgentData` to the row's `data`; run the scan, `StrCmp` and `RMDir /r` as the hook does; write `removed`, `kept: <first link>` or `errors` to `<row>\result.txt`.
- Per row: `<row>\data\sub\own.txt`, `<row>\elsewhere\marker.txt`, then the link by `New-Item -ItemType` `Junction` (2, 3, 7: `data` itself; 7b: a stand-in `CoAgent` folder), `SymbolicLink` (4, 5) or `HardLink` (6: `data\hl.txt` → the marker). Row 10: own.txt held by `[IO.File]::Open(…,'Open','Read','None')` during the run. Row 11: a subfolder denying the user read, no Administrator [REASONED].
- Report per row: `result.txt`; `"marker survives: " + (Test-Path …\elsewhere\marker.txt)`, which must be **`marker survives: True`** in every row; `data left:`; and the `Get-ChildItem -Recurse -Force … | Select FullName,Attributes,LinkType` listing. Rows 4 and 5: if a symbolic link is refused for privilege, record the words and continue: those rows are UNRUN, not a STOP. Row 8 (no cloud provider in a throwaway folder) and row 9 (timing) are not run.

## FOR FRIDAY TO RULE
1. A or B. Drafter: A.
2. K, the owner's words (his; to card). (a) "CoAgent kept your data folder and deleted nothing: <path>. Something inside it points to another place on this PC, and deleting it could have removed files there." (b) "Your CoAgent data was kept: <path>. It holds a link to another folder, so nothing was deleted."
3. Hard links: out of detection; in the guarantee only if PC row 6 shows `marker survives: True`. Drafter: so.
4. The System plugin against the `system::call` ban (`pk_nsis_hooks.rs:40`): lift the ban for one pinned line, allow `FileFunc.nsh`, or neither (then A cannot be built and the delete arm should keep always). Drafter: one pinned `System::Call` line, so the pin reads what runs.
5. Row 7b was added by the drafter. `hooks.nsh:152-155` delete through `$CoAgentHome\plugin` untested for links [READ]: in scope? Drafter: STATUS words only.
6. Base: start on f3900ec, merge 2b later (drafter), or wait for 2b.
7. Not readable here: the bundler template, NSIS 3.13's `FileFunc.nsh`, the NSIS manual.

## NOT READ / UNRUN (by the drafter)
- UNRUN: everything. No build, test, makensis or PC step.
- NOT READ: the tauri-bundler 2.11.0 template (not in this Mac's cargo registry); NSIS sources and manual; the WO-P1 results mail; whether this Mac has makensis; the 2b gate verdict past "IN PROGRESS".
