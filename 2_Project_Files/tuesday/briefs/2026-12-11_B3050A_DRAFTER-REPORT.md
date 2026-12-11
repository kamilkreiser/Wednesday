STARTABLE: YES, once X461 (kit B3039B) has landed and S2 names its merge. The kit refuses to start before that (REBASE-AFTER-X461).

# B3050A drafter report: lane A, seat X466, BACKLOG 486 (Universal Print launcher tile and rail link ON)

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3050A_SEAT-X466_oxpd-up-launcher-tile-on.md` (26014 B by `wc -c`) plus its `.measured` (51 lines, none TODO, 8824 B). `stamp_check.py <kit>` rc 0 in both modes; in STAMP mode (`STAMP_CHECK_REPO` = the drafter's b5569e92 tree) the read list passes by RANGES (kit + files read whole 38180 B).
- Main re-read: `b5569e9207b003ee2bddff3e8378fe98344934c3` (PR 304), by `gh api -X GET repos/datasecau/OXPd_2/branches/main` with the project GH_CONFIG_DIR, `date` Fri 11 Dec 2026 14:26:37 AEDT. No open PR. `matching-refs/heads/b3050a` 0 (control b2836 4). X461 has no branch yet (`matching-refs/heads/b3039b` empty) and no Briefs file (x461 count 0, control x453 2).
- **The cause, measured:** `PanelRoutes.cs:169` gives Universal Print `false`, AND `LauncherPage.Target` answers null for it (`LauncherPage.cs:157` `_ => null,`). Turning the tile on takes BOTH: the target (`UniversalPrintPaths.Held` = `/panel/universalprint/held`) and the flag. The rail follows from the target alone; switched-off apps are already marked by PR 298's `PanelRail.Render` (`PanelRoutes.cs:916-917`).
- **Change:** 53 edit rows over 15 files (3 src: `LauncherPage.cs`, `PanelShell.cs` (summary text only), `PanelRoutes.cs`; 12 tests), frozen as an E-TABLE in the kit with sha256 checks on the table and on every file after it. New cell **CI15** in `CommonRoutesCellTests.cs` is the red-proof: the tile and the rail item link the held jobs on a new Standard session, and both are off (launcher `lt-off`, rail `rl-x`) once the session holds Universal Print switched off. **Server.Tests +1, whole T+1.**
- **HEAVY:** yes. Panel.Tests, Panel.Teams.Tests, Panel.UniversalPrint.Tests and Panel.Hub.Tests are run whole. Server.Tests is run whole once (Step 1 total, Step 4 green), plus by class for red-first and the mutants. Then one whole-solution run.

## Facts re-measured (instrument, control)
- **The census of pins**, over `tests/` at b5569e92 (`/usr/bin/grep -r -i -c`; a positive control in each family):
  - `rl-x`: 8 lines in 6 files.
  - The Universal Print `rl-x` span: exactly 5 lines, `ShellFrameTests.cs:64`, `ShellPlacesTests.cs:28,51`, `StatePageTests.cs:39`, `TeamsPlacesTests.cs:18`. The B3039B report's other two pointers are not span pins. `PlaybookStyleTests.cs:405` is the generic rail helper, and the pin behind it is the `Apps` table row `PBT:39` (target null). `CommonRoutesCellTests.cs:387` is CI14's Teams span.
  - `lt-up` adds one line, `ShellPageTests.cs:24`.
  - `UniversalPrint, false`: 5 Server.Tests lines, `PanelPermissionCellTests.cs:28`, `PanelRouteCellTests.cs:44`, `PanelAppRouteCellTests.cs:47,575`, `PanelCellTests.cs:34`.
  - A grep for `PanelApp.UniversalPrint` found pins beyond the commission's patterns: `ShellPageTests.cs:143` (S10's empty-target row and its `on == off` branch, `:150-154`), `PlaybookStyleTests.cs:39`, `:172-173` and `:245`, and `ShellPageTests.cs:27`.
  - A grep for sorted href lists found `UniversalPrintSettingsPageTests.cs:183,200` (U32, the rail's hrefs).
  - Two hits are not pins and are left unchanged: `PhoneSignInPageTests.cs:594` (a class check only) and `CommonRoutesCellTests.cs:402` (a path table).
- **L15** (`PanelAppRouteCellTests.cs:557`) GETs every launcher link and wants 200. With the tile on, the held link answers 503 over the default source (`UniversalPrintRoutes.cs:101-109`), so L15 changes: it now expects the held link and its 503 list-unavailable page (E41-E49).
- **PA trees:** exactly ONE pin line, `TeamsPlacesTests.cs:18` (row E25). OneDrive, SharePoint and Mailflow tests have 0 `rl-x` hits; the control is the Teams hit.
- **PH collision:** PH's kit B3035A edits `SFT:225-226` (its item 500) and `PBT:339`. So this kit does NOT touch `SFT:225`'s stale words "as Universal Print is", which sit on the line beside PH's edit. Its SFT and PBT rows are E21 and E26-E32 only.
- The E-TABLE was applied by the drafter's program to the 15 b5569e92 blobs:
  - Result: "applied 53 edits; bad 0".
  - Blob shas equal `gh api contents` for LP, PR, CRT and TPT.
  - The AFTER sha256s come from that run.
- **Frozen texts:**
  - words.py (S6's `<src>` copy) on the message and the 87 added lines prints `WORDS: clean (2 files)`; its control prints `CONTROL FIRED: 13 of 13`.
  - The seat-id regex finds 0 in both (control `_X466_` gives 1).
  - Non-ASCII in the kit and the table: 0.
- **Name clashes:** none of the 16 type names in `Apps/UniversalPrint` is declared elsewhere in `src/` or `tests/`. So the new `using` in `LauncherPage.cs` and `PanelAppRouteCellTests.cs` adds no clash (count 0 each, by a program that prints every name).
- Toolchain: `<project>/.tools/dotnet/dotnet --version` gives 10.0.404. Tests run on MTP (`global.json`); the seats' records use `--filter-class` (X453 and X459 STATUS).
- `<src>` tools: sha256 equal to template S6's (clone, heavy, hosted3, words).
- Landing is by SQUASH (`<project>/CLAUDE.md:82`).

## Chain inputs (each made by an earlier step or present at BASE)
| Step | Inputs | Made by |
|---|---|---|
| 0 | kit, Stamp | Tuesday |
| 1 | `<src>` tools, BASE (S2 with X461), the kit's E-TABLE fence | Tuesday / BASE / kit |
| 2 | etable file, BASE files | Step 1 |
| 3 | the test rows of the table | Steps 1-2 |
| 4 | all rows, the AFTER table, mutant texts | kit, Step 2 |
| 5 | owned list, green tree | Steps 1, 4 |
| 6 | message file, staged diff | Steps 1, 5 |
| 7 | commit | Step 6 |

## D-decisions (drafter's)
- **D1** The tile is on at EVERY profile, Compact included. The Universal Print pages render at Compact (1 row; `UniversalPrintLayout.cs:10`), unlike Mailflow. Off only while the session holds it switched off, the same rule as the other apps.
- **D2** The red-proof cell is CI15 in `CommonRoutesCellTests.cs`, beside CI14 (X453's rail cell). It reuses CI14's rig and `Count`, and switches Universal Print off by the session (`rig.Sessions.Find(cookie)!.SwitchOff`), because no route switches it off today.
- **D3** The `PanelAppRouteCellTests` Tiles helper's Universal Print row becomes `off != "UniversalPrint"`, the same shape as the other rows.
- **D4** Summary comments that the change makes false are corrected in the owned files. Three READMEs are left as a FOR RECORDS follow-up: `S/Panel/README.md:20` and `S/Server/README.md:388` are PH's, and `S/Panel/Apps/UniversalPrint/README.md:113-114` is a wrapped list item.
- **D5** The mutants are mTileOff (17 predicted reds: every Server cell whose launcher bytes now expect the link) and mSwitchIgnored (CI15 only). Red-first predicts 18 cases.

## Questions for Tuesday (each with a default)
- **Q1** When the job source is not wired, the tile links a page that answers 503 "list unavailable". (a) The tile is on always, as the commission says; Sunday's test turns the lab source on (X461's key) so the page lists 3 jobs. (b) The tile is on only when a source is wired. That needs X461's types in `PanelRoutes` and the rail, and a new design. Default (a).
- **Q2** Profiles. (a) On at every profile (D1). (b) Standard and Large only, as Mailflow is off at Compact. Default (a).
- **Q3** `UniversalPrintRoutes.cs` (X461's) does not refuse a switched-off Universal Print, unlike the other apps' routes. Nothing switches it off today. (a) File a BACKLOG item through the records lane (R458 or later). (b) Ignore. Default (a).
- **Q4** Model. (a) Opus `claude-opus-5-5` (`models_latest.json` level opus; the project CLAUDE.md says every OXPd agent runs on the newest Opus). (b) Sonnet per routing row C2 (`fleet/specs/model-routing.md:92`). Default (a).
- **Q5** Kit size is 26014 B, over the usual range. 9853 B of it is the frozen E-TABLE, which lets the seat check by sha256 instead of retyping. Default (a) accept.
- **Q6** L15's method name keeps "every_link_answers_200". Its summary now says the held link answers 503. (a) Keep the name; renaming changes no count. (b) Rename it. Default (a).
- **Q7** PH re-stamp after this lands. PH's SFT and PBT blob shas change; its own lines (SFT:17, 188, 197-198, 225-226, PBT:339) are untouched. (a) Tuesday re-measures PH's BASE blobs and folds "as Universal Print is" (`SFT:225`) into PH's item 500 edit. Default (a).

## UNMEASURED
- Not run by the drafter: any C# compile, any test run, any build (no lock held, none run).
- The red-first, mutant and green red sets are PREDICTED from reading the cells.
- The hosted totals.
- The page byte budgets with the longer rail (about +25 B a rail page).
- X461's landed text: its new `PanelLabHeldJobsCellTests.cs` is re-censused at Step 1.
- The M577 render of the tile.

## Outside the fences
- I wrote the kit, its `.measured` and this report.
- Scratch is under `/private/tmp/claude-501/s/726394650616/scratchpad/b3050a/`: the b5569e92 tarball by `gh api -X GET`, the applier, the before and after trees, and the message. A stale local clone and three earlier after-trees were moved into that folder's `_quarantine`, not deleted.
- `gh` GET calls only. Git reads only, of the project's local checkout (`log -1 origin/main`, which is stale at 244ec06). No project write; no Azure, tenant, device, board or message action.
- The BACKLOG read was `sed` and `grep` of `<project>/BACKLOG.md` lines 3919-3928 (item 486).

DRAFTER B3050A: DONE
