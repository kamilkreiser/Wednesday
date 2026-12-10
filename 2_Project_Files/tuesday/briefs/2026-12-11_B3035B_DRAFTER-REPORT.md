# B3035B drafter report (OXPd_2 lane PA, seat X456)

- Fri 11 Dec 2026 09:16:29 AEDT: started; kit file absent, drafting.
- Fri 11 Dec 2026 09:21:01 AEDT: read commission, sweep B3034, DRAFTER_RULES, template B3030A (+ .measured, commission, report), BACKLOG 238/239/242/244/249/222/324; main GET bb19c12c (open PRs 0); source via gh tarball at bb19c12c; designing.
- Fri 11 Dec 2026 09:22:50 AEDT: design chosen (6 M paths: 3 test files, SharePointViews.cs, 2 READMEs; cells ON05-ON07, SP16, MN04 rewrite); frozen texts clean; writing kit.
- Fri 11 Dec 2026 09:25:27 AEDT: kit and sidecar written; stamp_check rc 0 (launch and stamp mode); writing report body.

STARTABLE: YES after the stamp. Kit X456 (lane PA) puts BACKLOG 244, 249, 239 and 324 (its text half) into one commit. It owns 6 paths, all `M` and 0 `A`. It adds 4 cells (ON05, ON06, ON07, SP16) and rewrites one (MN04). It changes one src file, `SharePointViews.cs`, and two READMEs. 238, 242 and 222 are FOR RECORDS only: their PA points are already met at bb19c12c or belong to the host lane. It is light (Panel projects only, no Server.Tests).

## Outputs
- Kit `2026-12-11_B3035B_SEAT-X456_oxpd-panel-app-pages.md`: 15275 B by `wc -c`. That is above the 10 KB template size, because 24 frozen lines are carried (see Q4). The Stamp slots S1 to S7 end in `____`, and the last line is `READ-WHOLE-BY-TUESDAY: ____`.
- Sidecar `.measured`: 28 claims, 28 measured. `stamp_check.py` gives rc 0 in launch mode. With `STAMP_CHECK_REPO` set to my tarball tree at bb19c12c it also gives rc 0, with a READ-LIST total of 139311 B. That figure is an upper bound because it sizes whole files.
- **Owned paths** (all `M`):
  - `tests/Datasec.Suite.Panel.OneDrive.Tests/OneDriveNameCutTests.cs`
  - `tests/Datasec.Suite.Panel.Mailflow.Tests/MailflowFollowUpTests.cs`
  - `src/Datasec.Suite.Panel/Apps/SharePoint/SharePointViews.cs`
  - `tests/Datasec.Suite.Panel.SharePoint.Tests/SharePointPageTests.cs`
  - `src/Datasec.Suite.Panel/Apps/SharePoint/README.md`
  - `src/Datasec.Suite.Panel/Apps/Common/Options/README.md`
  - These are disjoint from what the sweep lists for PH, A2, F and R, and the kit names those lanes' paths as a STOP list. `States/StateAction.cs` belongs to this lane by the sweep, but the kit leaves it unchanged.
- **Seat read list** (awk ranges at bb19c12c, `wc -c`): ranges 24543 B plus CLAUDE.md 12166 B = **36709 B**. With the kit it is 51984 B.

## Facts measured (main GET bb19c12c819a55b1ef045375f0ac84c43f59e1eb at 09:16:35; open PRs 0)
- Source was read through `gh api -X GET .../tarball/bb19c12c` into my scratchpad, and blob shas came from `git/trees/bb19c12c?recursive=1` (truncated false, 1479 entries). The local clone is stale, as the sweep says, so I did not read it.
- **244 (1) / 249 (4).** OneDrive's cut cells ON01 to ON04 and O08 render only the v1 pages. The host serves the v2 renders (`PanelRoutes.cs:271,305,475`). The v2 cut sites are `BrowsePage.cs:206` and `:214`, `ScanPage.cs:51` and `PrintPage.cs:63`.
  - `grep -c -F ", 77)"` gives 0 in OneDriveV2Tests.cs (control: 8 in OneDriveNameCutTests.cs).
  - OV08 renders 200-character names, but it asserts only PageScan and the 65536 budget, so a dropped cut stays green there (PREDICTED; quotes at 6 B each stay far under budget).
  - The root print link (no `folder` parameter, `BrowsePage.cs:111-115` for v1 and `:223` for v2) has no cut cell.
- **244 (4).** MN04 (`MailflowFollowUpTests.cs:63`) is the only line in that file holding `panel.js`. The shell writes the script line at `PanelShell.cs:125`. Mailflow.Tests can call the internal `PanelShell.Render`, because the Panel csproj line 7 grants InternalsVisibleTo.
- **239 (3).** Casts to `(SharePointItemKind)` or `(SharePointColumnKind)` in src plus tests: 0 (control: `(ScanSetting)` in 3 test lines). The host maps every module kind to a defined member (`SharePointRoutes.cs:246-250`, `:531-535`). The fix copies the `ScanChoice` shape (`OptionViews.cs:58-61`).
- **324.** Server files naming `ScanPreviewPage`, `PrintPreviewPage` or `PdfProtectPage`: 0 (control `ScanOptionsPage`: 1). `OnlyReported` is drawn only by C1 (`ScanOptionsPage.cs:36,85`). The C1 host reads the printer's report for the draft (relayed from the summary of `ScanOptionRoutes.cs`, lines 13-21 and 138-139).
- **Already met at BASE (FOR RECORDS):**
  - 244 (2) and 249's edge cells are met by `PanelHtmlTests.cs:58-66` (80, 81 and a surrogate pair).
  - 238 (1) and 242 (1)-(3) are met by TN01/TN02 and MN01-MN04 on the v2 pages, as relayed from the BACKLOG Evidence lines. I confirmed the cells exist.
- **Lane facts:**
  - `<lane>` b3035b-x456 is absent.
  - `matching-refs/heads/b3035b` gives 0 (control b3030a: 1).
  - Briefs names with x456: 0 (control x453: 2).
  - dotnet is 10.0.404.
  - `<src>` sha256 values are equal to S6 of B3030A.
  - `.tools/heavy-slots` = 2, and no `heavy-light-projects` file exists, so every Panel test run takes a heavy slot.

## Frozen texts checked at drafting (extracted from the kit by program)
- T1-T24 equal my frozen file line for line. The commit message M1-M7 is 509 B, sha256 `a97127cc32f8dc352abd5897581a3299de5679da6966839313be2b9b3d109eec`. The kit's sha16 `a97127cc32f8dc35` was rebuilt from the kit's M lines.
- `words.py frozen_M.txt frozen_T.txt` gives `WORDS: clean (2 files)`, rc 0. `--control` gives `CONTROL FIRED: 13 of 13`.
- Seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])`: 0 in both files (control `a_X456_b`: 1). Non-ASCII: 0.
- Kit scan for a person's name, "ruling", "product owner", "decided" or a card id: 0 hits (underscore-aware; control `x_by_Kam_y datasec-oxpd-a`: 2).
- Line lengths: the message is at most 77 chars. T16 (MN04's summary) is 322 chars, in line with that file's existing summaries (Q3).

## Chain inputs (DRAFTER_RULES MEASURED LITERALS 4)
| Step | Inputs | Made by |
|---|---|---|
| 0 | kit, Stamp, `<src>` | Tuesday / BASE |
| 1 | `<src>` tools, M lines, origin at S2 | Step 0 / kit / GitHub |
| 2 | clone, T1-T24, cell specs | Step 1 / kit |
| 3 | Step 1 totals, Step 2 tree | Steps 1-2 |
| 4 | 6 staged files, owned list | Steps 1, 3 |
| 5 | message file, diff | Steps 1, 4 |
| 6 | commit, S2 counts | Step 5 / Stamp |

## D-decisions
- D1: the cells pin BASE behaviour. Their proof is the eight mutants, which are class-filtered so the predictions are exact. Red-first applies to SP16 only.
- D2: 239 (3) is fixed by refusing an undefined kind (`ArgumentOutOfRangeException` in the two view constructors, the `ScanChoice` shape), not by a new `PanelRenderFailure` member. That member would live in Panel core, outside this lane.
- D3: MN04 reads the frame's close from `PanelShell.Render` (internal, visible to Mailflow.Tests), so it no longer copies the script line. The mScript mutant proves it.
- D4: 324 is text only (`OPR`). The three host duties stay open for the host lane of C2, C3 and C9, and the item stays open.
- D5: 222, 238 and 242 get no code. The STATUS FOR RECORDS line says why.

## Questions for Tuesday (defaults)
- Q1, heavy slot. With heavy-slots 2 and no light-projects file, PA's Panel test runs compete with PH for the second slot. (a) **Default:** queue through `heavy.py` as written. (b) Tuesday writes `.tools/heavy-light-projects` naming the three Panel test projects.
- Q2, 239 fix shape. (a) **Default:** refuse at the view constructor. (b) Pin the BASE fallback with a cell and a README line only.
- Q3, the 322-char summary in T16. (a) **Default:** accept; the file's existing summaries run long too. (b) Shorten it.
- Q4, kit size 15275 B. (a) **Default:** accept. (b) Trim the frozen MN04 body to a description.
- Q5, `--filter-class`. The spelling is xunit v3's and I did not run it. (a) **Default:** the seat prints the class line, one test name and each filtered total, and a total of 0 is a STOP.

## UNMEASURED / PREDICTED
- Nothing was built, compiled or run. These are all PREDICTED, and the Step 2 compile check is the backstop:
  - every expected markup string in ON05 to ON07 (read from source and the OV2 consts);
  - SP16's red at BASE;
  - the eight mutants' reds;
  - the test deltas +3, +1, +0 and T+4;
  - that T17-T24 compile under TreatWarningsAsErrors.
- BASE's T and S2's counts are Tuesday's to fill.

## Outside the fences
None crossed:
- OXPd_2 reads were `gh api -X GET` only (commits, pulls, trees, tarball, matching-refs) under the project's GH_CONFIG_DIR.
- On disk I used ls on `.tools` and Briefs, read X453's logs, and ran one `dotnet --version`.
- I ran no git verb on the project clone and no build or test. I opened no file under `4_Credentials` or `3_Access_Keys`, and used no `cd`.
- I read no `decision_queue.sh` card, because this lane needs none.
- A hook refused one `rm` of a nonexistent file next to my kit before it ran, so nothing was deleted. The tarball and scratch files are in `/private/tmp/claude-501/s/203893933550/scratchpad/b3035b/`.
- I wrote only the kit, its `.measured` and this report. One `.measured.new` temp file was moved onto the sidecar by `mv`, so it does not remain.

DRAFTER B3035B: DONE
