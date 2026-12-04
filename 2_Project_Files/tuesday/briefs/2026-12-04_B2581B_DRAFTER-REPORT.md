STARTABLE: YES (after Tuesday's stamp of S1 to S8; `stamp_check.py` exits 0 with 233 of 233 claims measured)

# B2581B drafter report: lane B, seat X241, sweep lane OX2 (OXPd common pages)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2581B_SEAT-X241_oxpd2-common-pages.md` (+ `.measured`).
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s379/d2581B/`. This drafter was re-commissioned after the first B2581B drafter ended before writing its report. Its scratch under `s378/d2581B/` was read as unverified input only (its prototype had chosen the same three pages). Every fact was re-measured, and nothing of its was copied into the kit without a new measurement.

## BLUF
- **Scope (Q-B1, STOP-class): C4, C5 and C6 only.** These are the upload result, the information page and the app guide: renderers in the NEW `src/Datasec.Suite.Panel/Apps/Common/` plus cells in the landed, empty `tests/Datasec.Suite.Panel.Common.Tests/`. There are 9 added files, no modified file and no shared file. C1, C2, C3 and C9 are deferred, each with a reason measured at BASE:
  - **C9:** the page must show the word `password`, and the module's page rules refuse that word on any page (`PageScan.cs:26`-`:29`; README `:63`).
  - **C1 and C3:** each option is gated on what the device reports (screens doc `:180`, `:182`; README Not built `:84`-`:85`; the ticket's "Waits on" line).
  - **C2:** page images, and `img` is not on the tag list (`PageScan.cs:18`).
- **Size:** 18 cells, 36 cases, 12 mutants. Lane executable `Total: 1` -> `37`; hosted `4786` -> `4822`; rules `1099` -> `1108` (all PREDICTED).
- **Gate and time:** one G2 gate (Q-B7). READY target is Step 0 + 120, as the commission sets. HEAVY estimates about 100 minutes of heavy work, so Q-B9 offers + 180 as the alternative.
- **Owned paths, as written in the kit:**
  - `src/Datasec.Suite.Panel/Apps/Common/`: `CommonViews.cs`, `CommonStrings.cs`, `CommonLayout.cs`, `UploadResultPage.cs`, `InformationPage.cs`, `AppGuidePage.cs`, `README.md`
  - `tests/Datasec.Suite.Panel.Common.Tests/`: `PageScan.cs`, `CommonPageTests.cs`

  All nine are `A` rows.
- **NEEDS KAM: none.** Every D and Q is Tuesday's call as coordinator. C9 will eventually need a decision on the shared secrets rule, but that is not for this round.

## Facts re-measured (instrument; control)
- OXPd `main` = BASE `a1c8eadc0483b162a71b898f8ccd27cb75885bd4` (`gh api -X GET commits/main`, 15:56). Open PRs: 0. `matching-refs/heads/b2581`: 0 (control `heads/b25`: 25). `.private` and `.permissions.push` are both `true`.
- Tarball of BASE: 1354 entries. Paths matching `certificates|/keys/|.key|.pem`: 0.
- `Apps/Common` is absent at BASE (control: `Apps/UniversalPrint` holds 8 files).
- The Common test project has 3 files. It is at slnx `:49` and `InternalsVisibleTo` `csproj:9`. Its lock file is `cmp`-equal to UP's.
- `PageScan.cs` sha256 is `af120ffc...` (the Hub and UP copies are equal; OneDrive, SharePoint, Teams and Mailflow hold the older `ce6f7923...`; the kit says which one to copy).
- Push run `47265771367`, attempt 1, all 7 check-runs success:
  - linux `total: 4786` (×2), skipped 4, failed 0, guards 48 / 46
  - windows `total: 4786` (×2), skipped 21, guards 49 / 47
  - rules: `Ran 149 tests`, floor 149/149, `RULES: clean (1099 files)`
  - CELL-WATCH: 0 (control: total line, 2 hits)
- `heavy-slots` reads `2\n` (`od -c`). `.tools/` has no `x241|b2581` name (control `x23`: 7) and no lock folder.
- dotnet `10.0.404`. Load at 16:01: `6.40 4.20 3.65`. Free space 689 GiB.
- OXPD2-81 is Backlog, stamp 2026-11-30T10:31:33, 0 comments (Jira helper, in-process `.env`). Its description is identical to s378's copy apart from the header.
- Approved C4/C5/C6 frames were read at 800x600, 480x272 and 1280x800 (`screens_c456.txt`).
- Every guide label was checked against a landed key and the landed page that draws it (FACT 11 lines, by `grep -n`).
- Every frozen markup class is defined in `PanelStyle.DesignSystem` (python count, each ≥1).
- **Prototype** (`tools/proto.py`, the drafter's re-statement, not the C# scanners):
  - 45 pages clean; controls fire for img, zzq, off-panel origin and password.
  - Content is equal across the 3 profiles for 14 pages.
  - 32 texts, all distinct, printable ASCII.
  - `proto-checks.txt` holds every frozen cell literal at count 1.

## D-decisions (all Tuesday's defaults)
| Decision | Default |
|---|---|
| Folder | Namespace `Apps.Common` |
| C4 (result) | Final state only: a tagged summary using the landed Done/Warning/Error tags; failed rows are listed with a full and a short cause (NameExists, NoAccess, NotConfirmed); uploaded items are counted, not listed. OneDrive, SharePoint and Teams only. More than 1 / 4 / 6 failed rows is `TooManyEntries` (the UP fit arithmetic re-derived). No Retry and no Cancel. |
| C5 (information) | Statuses are host-measured or Not checked; no "(example)". The version must be digits and dots in 2 to 4 parts. |
| C6 (guide) | Each tip's label is read from the landed strings table of the page that draws it. Apps comes first and Sign out last. No paging and no gesture. |
| Shared code reused | The landed `PanelShell`, `StateRules.Tag`, `Button` and `Href`, and `PanelText.App*`. |

## Q-questions (each with its default)
- **Q-B1:** scope is C4, C5 and C6 (STOP-class).
- **Q-B2:** folder is `Apps/Common`.
- **Q-B3:** no Retry on the result (STOP-class).
- **Q-B4:** no example marks on the information page.
- **Q-B5:** no guide paging.
- **Q-B6:** Tuesday's words for the texts the screens do not give.
- **Q-B7:** a G2 gate.
- **Q-B8:** Opus, round 1 of 2.
- **Q-B9:** READY at Step 0 + 120.

## Chain inputs
| Step | Input | Produced by |
|---|---|---|
| 1 | `<src>` + `heavy.py` | `<src>`: the drafter; `heavy.py`: Tuesday, S8 |
| 3 | `PageScan.cs` | at BASE |
| 4 | the Step 1 clone and the Step 3 files | Steps 1 and 3 |
| 5 | `mutants_x241.json` | Step 3 |
| 6 | the green tree | Step 5 |
| 7 | the message file | written before Step 7 |
| 8 | S2's numbers | the stamp |

No step needs a later step's file.

## UNMEASURED and NEVER RUN
- **Never compiled:** no C# of this lane, and none of the 12 mutant NEW texts (Step 4 compiles them; a compile error is a STOP question).
- **Not checked by the drafter:** the `[.. failed]` collection expression and `ArgumentOutOfRangeException.ThrowIfNegative`'s ParamName (GENERAL KNOWLEDGE); fit and glyph widths on a device.
- **Not seen:** lane A's own owned list (no B2581A kit was on disk).
- **Never run by the drafter:** the seat tools (they hash equal to kit X235's).
- **Sidecar caveat:** many lines measure seat-command literals against kit X235's identical wording (RELAYED form), not by a run.

## Outside the fences
- **Reads:** `DRAFTER_RULES.md`, commissions B2581 and B2561, sweep B2580, kit X235 (whole) and its `.pre-stamp` Stamp section; seat-tool and `stamp_check` headers by `sed`; OXPd `CLAUDE.md`, `CLARIFICATIONS.md` (`grep`), `Panel_Screens_v2` (READ ONLY).
- **Writes, only:** the kit, its `.measured`, this report, and scratch under `s379/d2581B/`.
- **Not done:** no write to any project, repository, tracker or mail; no az, ssh or docker; no host HTTP; no `decision_queue`. HPSM was not touched.
- **Deviation from the commission:** it names scratch under `s378/d2581B/`; this drafter wrote under `s379/d2581B/` as its launch message instructed.
