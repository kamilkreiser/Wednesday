STARTABLE: YES, once X459 (kit B3037A) has landed and S2 names its merge. The kit refuses to start before that.

# B3039B drafter report: lane UP2, seat X461 (Universal Print lab job source)

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3039B_SEAT-X461_oxpd-up-lab-held-jobs.md` (16166 B by `wc -c`), plus its `.measured` (42 lines, none TODO). `stamp_check.py <kit>` gave rc 0. It printed 9 advisory UNRESOLVED repo paths, because there is no `<clone>` at drafting.
- **Scope:**
  - `LabHeldJobs` (new) and `PanelHeldJobSource.Read` under the key `Suite:UniversalPrint:LabHeldJobs`. Absent, empty or `off` gives NotWired (today's behaviour). `on` gives the lab source. Any other value refuses the build by its key.
  - One line of ServerHost (`SV:143`).
  - Summary text in `PanelHeldJobs.cs` and `UniversalPrintRoutes.cs`.
  - A new cells file with LB01 to LB08 (16 cases, PREDICTED). LB01 is the off-by-default cell. Mutant mDefaultOn turns LB01, LB02[absent], LB02[empty], UP05 and UP17 red.
- **Items:**
  - 400 is met through the host when the lab source is on.
  - 486 (the launcher tile) is a FOLLOW-UP. Turning the UP target on changes the rail in `ShellFrameTests.cs:64`, which holds the `rl-b rl-x` span for `lt-up` (measured). That file belongs to PH and also to X459 per B3037A. Turning it on also needs `PanelRoutes.cs:169` (`new(PanelApp.UniversalPrint, false),`). Other rail pins: `ShellPlacesTests.cs:28,51`, `StatePageTests.cs:39`, `PlaybookStyleTests.cs:405`, `TeamsPlacesTests.cs:18`.
  - 367 is out: the lab source uses no JobMap.
- Main is `bb19c12c819a55b1ef045375f0ac84c43f59e1eb`. Read by `gh api -X GET repos/datasecau/OXPd_2/branches/main` with the project's GH_CONFIG_DIR (gh works with it now) at 10:28:23 AEDT by `date`. The census scratch clone in this session's scratchpad (`oxpd2main`, HEAD bb19c12c) was used for line reads. Its blobs for HJ, UR, SV and UT equal the `gh api contents` shas.

## Facts re-measured (instrument, control)
- `SV:143` is the only `NotWiredHeldJobs` registration: `grep -c -F` of the line gives 1.
- `git grep -c -i NotWiredHeldJobs` at bb19c12c found 4 files: HJ, UR, `SV` and the Server README.
- `LabHeldJobs` and `PanelHeldJobSource` count 0 at bb19c12c (control: the NotWiredHeldJobs count fires).
- `LH` and `LT` answer gh 404 at bb19c12c.
- X459's kit B3037A owns `SV` and inserts H1, H2 and a blank line before `SHO:185`. So line 143 does not move. Its OWNED PATHS are PSS, SHO, SRM, PA, PS, SFT, STC, RTM and RTC; `PanelRoutes.cs` is READ ONLY in it. The commission and census both said PanelRoutes was X459's; the kit was corrected to match B3037A.
- UP1's kit B3039A owns `PanelUniversalPrintCellTests.cs` (its alias UPC). This kit holds that file READ ONLY and only predicts UP05 and UP17 as mutant reds. The moved-main clause asks for the census to be redone if UP1 lands first.
- **Mutant census:** cells with no held-jobs fake that GET held or pull are exactly UP05 (`UT:150`) and UP17 (`UT:453`). UP32 and UP42 touch settings only. `CommonRoutesCellTests.cs:402` names the path but never GETs it. Instrument: a grep for `UniversalPrintPaths.(Held|Pull|Release)` and the literal paths across `tests/` gave 4 files. Two of them are Panel tests, which render pages and do not use the host.
- No shipped config turns the lab source on: `LabHeldJobs` in `*.json` and `packaging` counts 0 (control `Suite__` in packaging: compose.json 2, README 1).
- **T-PDF:** the Python mirror gives 602 B, sha256 `c32420e5…eba16`. poppler reads it as 1 A4 page; the text extracts.
- **Frozen texts:**
  - words.py on M1 to M5 and T1 to T9: `WORDS: clean (2 files)`. The control run printed `CONTROL FIRED: 13 of 13`.
  - The seat-id regex found 0 in both (control `_X461_` gives 1).
  - T lines are at most 120 characters (`HJ` doc lines max 120 at BASE).
- Toolchain: dotnet `<project>/.tools/dotnet/dotnet --version` gave 10.0.404.
- Tools `<src>` sha256 equal template S6's: clone.py 6dc83945…, heavy.py df9add82…, hosted3.py 969fe376…, words.py 1863886b….
- **Read list:** CLAUDE.md is 12166 B. The awk ranges are 38384 B (`wc -c` per range). Total 50550 B, under 60 KB.
- Landing is by SQUASH (`<project>/CLAUDE.md:82`).
- No open PRs (`gh api pulls?state=open` returned empty). `matching-refs/heads/b3039b` gave 0 (control b2836 gave 4).

## Chain inputs (each made by an earlier step or present at BASE)
| Step | Inputs | Made by |
|---|---|---|
| 0 | kit, Stamp | Tuesday |
| 1 | `<src>` tools, BASE (S2) | Tuesday / BASE |
| 2 | Rules 1-3, LT text | the kit |
| 3 | compiled tree | Step 2 |
| 4 | green tree, mutants | Steps 2-3 |
| 5 | owned list, staged files | Steps 1, 4 |
| 6 | message file, diff | Steps 1, 5 |
| 7 | commit | Step 6 |

## D-decisions (drafter's)
- **D1** `PanelHeldJobSource` lives in the new `LH`, so `HJ` gets a summary edit only. `Read` returns a factory, so `SV` changes ONE line.
- **D2** The lab source is stateless. A released job is listed again, so the Sunday tester can print repeatedly. Jobs print with `IppPanelPrinter`'s fixed job name "OneDrive document" (`PP:37`), because `PanelPrinter.cs` is not owned. This is a limit, written down here.
- **D3** The LB05 and LB06 releases go through the pull dialog. That way no pick-page row markup is parsed, and UP1 can change it.
- **D4** The new cells live in a new file, so there is no conflict with UP1's ownership of `UT`.

## Questions for Tuesday (each with a default)
- **Q1** Kit size is 16166 B, over the 6-14 KB range. It is cut down already; the frozen T and PDF texts and the 8-lane STOP list carry the size. Sibling kits B3035A-E and B3039A are 15-22 KB. Default: (a) accept.
- **Q2** Model: (a) Opus, as the template X453 used (a build seat touching a print path and a config gate); (b) Sonnet per routing row C2 (`fleet/specs/model-routing.md:92`). Default (a).
- **Q3** Who sets `Suite__UniversalPrint__LabHeldJobs=on` on the lab image before Sunday? It is a deploy step outside this kit, and how the lab image takes its configuration is UNMEASURED. Default: (a) Tuesday names it in the Sunday step sheet.
- **Q4** Lane S (B3034) still holds `Server/Panel/**`. Default: (a) take UR, HJ and LH out of S, as the census Q5 says.
- **Q5** The heavy slot order. Default: (a) X459, then X461. PH collides with X459 on its own files, not on any of this kit's.

## UNMEASURED
- No C# compile or test run; no build (no lock held).
- The hosted totals.
- `TestPage()`'s C# bytes.
- The M577 render of the lab pages, and how the printer handles the PDF.
- The lab image's configuration path.
- X459's landed line numbers.

## Outside the fences
- I wrote only the kit, its `.measured` and this report.
- Scratch files are under `/private/tmp/claude-501/s/612115903179/scratchpad/b3039b/`. Two earlier `.measured` skeletons were moved there, not deleted.
- The census's scratch clone was read only.
- Only `gh` GET calls; no project write; no Azure, tenant, device, board or message action.
- One stray `sha256sum` with no argument hung and was stopped (TaskStop).

DRAFTER B3039B: DONE
