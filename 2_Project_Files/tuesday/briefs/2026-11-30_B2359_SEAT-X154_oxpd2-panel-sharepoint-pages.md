From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is the SharePoint lane of the three panel app-page lanes of plan B2356 (rank 4: PSP SharePoint panel pages); the other two (Teams X155, Mailflow X156) are NOT yours.** Every file, folder and branch of yours carries `X154`, `x154` or `b2359-x154`; any `.tools/b*` folder, branch, STATUS or `owner.txt` without it is NOT yours: read it as a claim only, never write it, never break its lock. Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit); **DERIVED** = source reading or arithmetic, not run; **RELAYED** = read in another record; **UNMEASURED** = nobody has; **PREDICTED** = a number this kit expects your run to print, never run by anyone in your setting. Drafted 2026-11-30 by a read-only drafter (Opus) for Tuesday s351 (commission B2358-B2359, lane P); the drafter's first `date` printed `Mon 30 Nov 2026 20:41:03 AEDT`; writing started at `Mon 30 Nov 2026 21:01:15 AEDT` (`date`). **One commit on a NEW branch `b2359/x154-panel-sharepoint-pages` cut from `main` (BASE, Stamp S2; the drafter read `b09ab9eff67321b47e7fc241fb9dceaa790f4cb1`, pull request 96's squash, one parent `ee89ecfd`), adding 10 files inside the two owned folders and changing none.** **THE CODE AND THE CELLS ARE FROZEN IN A TOOL** (the form of kit B2355's frozen `apply2355.py`): `panel_lane.py` holds the sha256 of every file it writes, and the files sit beside it; you apply them, you never type them. What the drafter RAN (MEASURED, scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2359`): `gh api -X GET` reads (main, pull requests, the tree of `b09ab9ef`, 904 blobs, `truncated=false`); a scratch clone `<d>/clone` at `b09ab9ef`; `hosted3.py` over BASE's push run (PASS; control FAIL 4); **in scratch copies of that clone, with the project's dotnet 10.0.404, single-project builds and test-executable runs (no wave lock, no slot, no port): the frozen files applied by `panel_lane.py` (dry run, tests only, whole), red first, green, the shell cells `Datasec.Suite.Panel.Tests`, `check`, `words.py`, and every frozen mutant through `mutants_c3.py apply`/`undo` with a direct build and run** (`<d>/realrun.out`, `<d>/controls.out`). **The drafter did NOT run the whole solution, `mutants_c3.py run` (it needs the heavy runner), a publish, the release guard, `repo_rules.py`, the unit tests of `build/tests`, gitleaks or a hosted run of a head of this lane; took no lock; made no commit; pushed nothing.** Every `file:line` below was printed by program over `b09ab9ef`.

**Purpose (commission B2358-B2359, lane P, RELAYED):** "SharePoint, Teams and Mailflow app pages in `Panel/Apps/<App>/**` and their `Panel.<App>.Tests` ... Three kits, pairwise disjoint and disjoint from W1, N7a and X151; each against the landed app libraries (SharePoint, Teams slice 3, Mailflow slice 2) with fakes; the panel page form of the landed panel pages (PR 86) and the OneDrive page." **All three are drafted; each is one seat's round** (DERIVED: pull request 86 built the shell and the OneDrive pages in one round, 21 files and 2310 added lines, MEASURED `gh api pulls/86`; this lane adds 10 files).

## BLUF
1. **Four pages** in `src/Datasec.Suite.Panel/Apps/SharePoint/`: the site list with one GET search form (`SitesPage`), a site's libraries (`LibrariesPage`), a library folder (`LibraryFolderPage`) and the scan page with one field per offered column (`LibraryScanPage`), each a pure function of its own view model (D1), in the page form of pull request 86 (D4).
2. **Paths under `/panel/sharepoint/`** and the texts in this folder (D2): no root file of the Panel changes, so the three panel lanes cannot collide.
3. **Bounds:** 25 entries a list page; 10 columns on the scan page (D6); a typed search text shown again up to 255 characters (D7); every page at its worst case within 65536 bytes.
4. **Frozen:** 10 files (8 under `Apps/SharePoint/`, 2 under the test project), 13 cells (33 test cases), 11 mutants. The drafter's applied copy printed `Total: 33, Errors: 0, Failed: 0` and `DRAFTER-MUTANTS: 11 of 11 MATCH, 11 of 11 undone equal` (MEASURED).
5. **Size (DERIVED):** about 39 heavy jobs (HEAVY), one seat, one G1 gate, round 1 of 2.

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY** (stale; read the origin). **Your clone: `<project>/.tools/b2359-x154/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`, branch `b2359/x154-panel-sharepoint-pages` cut at Step 1. Lane folder `<project>/.tools/b2359-x154` (`<lane>`; absent at drafting, MEASURED: zsh `no matches found` for `.tools/b2359*` at 20:41). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2359/seat-tools/` (READ and COPY only). **Port block: none.** The pages are pure functions: no cell binds a socket (DERIVED from THE NEW CELLS; the drafter's runs left `lsof -nP -iTCP:47780-47789 -sTCP:LISTEN` at 0 lines, MEASURED).

**You do NOT** open, comment on or merge a pull request; push any ref but `b2359/x154-panel-sharepoint-pages`; push to `main`; force-push (no `--force`, no +, no `--force-with-lease`); amend, reset or rebase a PUSHED commit; change a repository or organisation setting; call Jira; write any file of `<repo>` or of any `<project>/.tools/b*/**` but `<lane>`; write `heavy-slots` or a lock folder but through the runner; change ANY path outside THE OWNED PATHS; write any byte of THE CODE or THE NEW CELLS by hand (only `panel_lane.py` writes them; only `mutants_c3.py` edits them for a mutant and undoes it); add a package, a `ProjectReference`, a project file or a lock-file line; change any file of `src/Datasec.Suite.Panel/` outside `Apps/SharePoint/` (the root files `PanelStrings.cs`, `PanelPaths.cs`, `LauncherPage.cs`, the module `README.md`, the csproj and the lock file included), of `src/Datasec.Suite.Panel/Apps/OneDrive/**`, of the other two app folders and their test projects (`src/Datasec.Suite.Panel/Apps/Teams/**`, `tests/Datasec.Suite.Panel.Teams.Tests/**`, `src/Datasec.Suite.Panel/Apps/Mailflow/**`, `tests/Datasec.Suite.Panel.Mailflow.Tests/**`), of `tests/Datasec.Suite.Panel.Tests/**`, `tests/Datasec.Suite.Panel.OneDrive.Tests/**`, `src/Datasec.Suite.SharePoint/**`, `src/Datasec.Suite.Server/**`, `tests/Datasec.Suite.Server.Tests/**` (lanes X151 and N7a), `src/Datasec.Suite.Adapters.Oxpd1/**` and its tests (lane W1), `contracts/**`; touch the slnx, the props, `.github/**`, `build/**`, `packaging/**`, `deploy/**`; connect to any printer, device, tenant or host; read anything under `Source_Documents/`, any key folder, the NAS library, `<project>/4_Credentials/.env` or a sibling project; write the project's records; message a human. **No az, no docker, no ssh** beyond what `git` runs for the origin. **No HTTP to any host**, but `gh api -X GET` under the project `GH_CONFIG_DIR` and `git` clone, fetch and push to the origin. Never delete (quarantine to `<lane>/_quarantine/`). Never type cd. **Every name, handle and text in the cells is SYNTHETIC; hosts are under `example.test` only.**

model: claude-opus-5-5 (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json` line 17, MEASURED `grep -n`). Why Opus: `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (MEASURED `awk NR==7`). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE G1 gate** (`fleet/specs/model-routing.md:108`, row G1 "security surfaces", MEASURED `sed -n 108p`): these pages render names and text from a user's SharePoint sites and libraries into the printer's browser. **Round count: this lane is new (PRIOR WORK); this is round 1 of 2.**

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy). 2. `<project>/CLAUDE.md`. 3. `<project>/1_Project_Definition/CLARIFICATIONS.md`, at least its last six entries whole (C-154 to C-159 at drafting; `## C-159` at line 2194, MEASURED `grep -n`). 4. The headers of THE TOOLS (`sed -n 1,40p`), and `panel_lane.py` WHOLE. 5. In `<clone>` at BASE, whole: every file of `src/Datasec.Suite.Panel/` (the `.cs` files, `Apps/OneDrive/*.cs`, the README); every file of `tests/Datasec.Suite.Panel.OneDrive.Tests/` and `tests/Datasec.Suite.Panel.Tests/`; every file of `tests/Datasec.Suite.Panel.SharePoint.Tests/`; `src/Datasec.Suite.SharePoint/README.md` and `src/Datasec.Suite.SharePoint/SiteEntry.cs`, `LibraryEntry.cs`, `LibraryItem.cs`, `LibraryColumn.cs` and the public signatures of `SharePointBrowser.cs`. 6. Every file `panel_lane.py` writes for `sharepoint` (`<lane>/gate/files/sharepoint/**`), whole, BEFORE Step 3. 7. Plan `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2356_OXPD-NEXT-LANES.md` §3 (READ ONLY).
**NOT on your list:** any other kit; any other seat's STATUS; any other lane's branch or clone; the NAS library.

## THE AUTHORITY (quoted, never paraphrased)
- **The lane and every default** are the coordinator's: commission B2358-B2359 lane P (Purpose above) on plan B2356 §3 rank 4 ("`.../Apps/SharePoint/**`, `tests/Datasec.Suite.Panel.SharePoint.Tests/**` ... NOW, idle slot", RELAYED). Priority (RELAYED from kit B2356): the product owner's "a working copy before Christmas, as many agents as the code partition allows".
- **The panel module's own rules** (`src/Datasec.Suite.Panel/README.md`, MEASURED by reading at `b09ab9ef`): "each page is a pure function of its own view model"; "The module references no other project and no package"; "every link, source and form target a path of the server under `/panel/`"; "an item id of the service is never rendered".
- **The plan's partition rule** (plan B2356 §3, RELAYED): "The three panel lanes must not edit `PanelStrings.cs` or `PanelPaths.cs` (both at the Panel root). Each keeps its strings and paths inside its own `Apps/<App>/` folder".
- **Landing rule** (`<project>/CLAUDE.md:82`, MEASURED `grep -n -i squash`): Tuesday lands by SQUASH, pinned to the reviewed head. Seats push a branch only.
- **No invented facts; no tool download** (`<project>/CLAUDE.md`, RELAYED).
- **Every choice inside this lane (D1 to D8, Q1 to Q7) is Tuesday's as coordinator, none the product owner's.**

## THE DECISIONS OF THIS COMMIT (each Tuesday's default; each a Question at the stamp)
- **D1 (Q1): own view models, no reference.** The pages render view models of this folder; the Panel project gains NO `ProjectReference` to `Datasec.Suite.SharePoint`. Why: the module's rule above, and the library's result types cannot be built outside it (their constructors are `internal`, `SiteEntry.cs:6`, `LibraryEntry.cs:6`, `LibraryItem.cs:21`, `LibraryColumn.cs:25`, MEASURED `grep -n`; `src/Datasec.Suite.SharePoint/Datasec.Suite.SharePoint.csproj` gives `InternalsVisibleTo` to `Datasec.Suite.SharePoint.Tests` only, MEASURED by reading). The README's table names, for each view value, the library member the host reads it from.
- **D2 (Q2): strings and paths in this folder.** `SharePointStrings` (internal) and `SharePointPaths` (public) live in `Apps/SharePoint/`; the shell's texts (`Apps`, `Sign out`, `Cancel`, `More`, and the others the pages reuse) are read through `PanelStrings.Get`, unchanged. No `PanelText` key, no `PanelPaths` constant and no `PanelRenderFailure` member is added: the failures are the landed `BadHandle` and `TooManyEntries`.
- **D3 (Q3): the launcher is unchanged.** `LauncherPage` keeps showing SharePoint as not available (`ShellPageTests.S01` pins it, MEASURED: 3 lines of `Not available on this printer yet` in `ShellPageTests.cs`); linking it is a later shell line, after the host serves these pages.
- **D4: the page form of pull request 86.** Every page goes through `PanelFrame.Render` (one CSP value, one script tag), every value through `PanelHtml.Text` (and `Shorten` for a display name), every handle, cursor and form key through `PanelHtml.Handle` before any text is built; at most 25 entries a list page; every page at its worst case within 65536 bytes.
- **D5: `PageScan.cs` is copied byte for byte** from `tests/Datasec.Suite.Panel.OneDrive.Tests/PageScan.cs` (sha256 `6e65982785535bd65cf68bf4d781086a1cfac0af42bfd780cf796dc9dda8247b`, the same as `tests/Datasec.Suite.Panel.Tests/PageScan.cs`, MEASURED `shasum -a 256`).
- **D6 (Q4): at most 10 columns** on the scan page (`LibraryScanPage.MaxColumns`); an 11th is `TooManyEntries`. A text, number or currency column is a text field; a date column a text field with the hint `(YYYY-MM-DD)`; a yes/no column a check box whose value is `yes`. Each field is named `col-` and the host's field handle (`SharePointPaths.ColumnFieldPrefix`), never a column name.
- **D7 (Q5): the typed search text** is shown again, encoded, when it is at most 255 characters (the library's private `MaxQueryLength`, `SharePointBrowser.cs:34`, MEASURED); a longer text is not shown (an empty box). The More link carries the host's cursor only (`?page=`), never the text (the page rule allows only handle values in a query, `PageScan.cs:36`, MEASURED by reading).
- **D8 (Q6): no print and no item link.** A document and any other item are text on the folder page (the library has no print path yet: its README "Not built in this slice: the print path", MEASURED by reading).

## THE OWNED PATHS (closed list, by PROPERTY first; the PARTITION from both sides)
**The property.** In `<clone>`, the diff `BASE..HEAD` (`git diff --name-status --no-renames`) holds exactly 10 rows, every one `A`, every path one of `panel_lane.py`'s MANIFEST paths for `sharepoint` and every byte equal to its MANIFEST sha256: **`python3 -I '<lane>/gate/panel_lane.py' sharepoint check '<clone>' <BASE>` prints `CHECK sharepoint: PASS (10 files)`** (MEASURED on the drafter's applied copy `<d>/t_sharepoint`). No file is modified, deleted or renamed; no project file, lock file or shared file changes. (`S` = `src/Datasec.Suite.Panel/Apps/SharePoint`, `T` = `tests/Datasec.Suite.Panel.SharePoint.Tests`)
| Path | A | What |
|---|---|---|
| `S/LibrariesPage.cs` | A | a site's libraries (sha256 `a00afe84be06...`) |
| `S/LibraryFolderPage.cs` | A | a library folder and its two address helpers (sha256 `4da21a047493...`) |
| `S/LibraryScanPage.cs` | A | the scan page with the column fields (sha256 `fb761de3dbaa...`) |
| `S/README.md` | A | the folder README (sha256 `18bca5d337fc...`) |
| `S/SharePointPaths.cs` | A | the paths (sha256 `c6eda46c0341...`) |
| `S/SharePointStrings.cs` | A | the texts (9) (sha256 `241f038d9a74...`) |
| `S/SharePointViews.cs` | A | the view models and the two kinds (sha256 `99d12d5ddcc5...`) |
| `S/SitesPage.cs` | A | the site list (GET search form, sites, More, footer) (sha256 `0f16ecbce943...`) |
| `T/PageScan.cs` | A | the byte copy of D5 (sha256 `6e6598278553...`) |
| `T/SharePointPageTests.cs` | A | SP01 to SP13 (sha256 `137a969c05c9...`) |

**NOT yours:** every other path; the landed `T/SkeletonTests.cs`, `T/Datasec.Suite.Panel.SharePoint.Tests.csproj` and `T/packages.lock.json` (unchanged; their blob ids at BASE are in Stamp S2). Outside `<clone>`: `<project>/1_Project_Definition/Briefs/2026-11-30_B2359_X154_*` and `<lane>/**`.

**The partition from both sides** (`<d>/disjoint.py`, MEASURED `date` 20:59:49: frame the 904 blob paths of `b09ab9ef` plus the 28 MANIFEST paths of the three lanes; `overlaps total: 0`; controls fired: N7a against X151 29, this folder set against `src/Datasec.Suite.Panel/**` 8 for SharePoint, the shared set against `PanelStrings.cs` 1, W1 against `Oxpd1Writer.cs` 1):
- **The other two panel lanes** (Teams X155, Mailflow X156: `src/Datasec.Suite.Panel/Apps/Teams/**`, `tests/Datasec.Suite.Panel.Teams.Tests/**`, `src/Datasec.Suite.Panel/Apps/Mailflow/**`, `tests/Datasec.Suite.Panel.Mailflow.Tests/**`): 0. **They may run beside you**; each lands alone in any order (no shared path, DERIVED).
- **W1** (kit B2358 SEAT-X153: 6 paths under `src/Datasec.Suite.Adapters.Oxpd1/` and `tests/Datasec.Suite.Adapters.Oxpd1.Tests/`, RELAYED from its OWNED PATHS table): 0.
- **X151** (kit B2355: 7 paths under `tests/Datasec.Suite.Server.Tests/`, RELAYED) and **N7a / X152** (kit B2356: `src/Datasec.Suite.Server/**`, `tests/Datasec.Suite.Server.Tests/**`, RELAYED): 0. N7a mounts the OneDrive pages only; the host routes of THESE pages are a later lane.
- The shared files (slnx, props, `.github/**`, `build/**`, `contracts/**`, the Panel root files, `Apps/OneDrive/**`, the two landed panel test projects): 0.

## SHARED FILES AND MAIN
- **NO line in:** `Datasec.Suite.slnx`, `Directory.Packages.props`, `Directory.Build.props`, `NuGet.config`, `global.json`, `.gitignore`, the root `README.md`, `.github/**`, `build/**`, `contracts/**`, `packaging/**`, `deploy/**`, any file of `src/Datasec.Suite.Panel/` outside `Apps/SharePoint/`. The slnx already lists `tests/Datasec.Suite.Panel.SharePoint.Tests/Datasec.Suite.Panel.SharePoint.Tests.csproj` (`Datasec.Suite.slnx:51`, MEASURED `grep -n`), and the Panel csproj already gives it `InternalsVisibleTo` (`src/Datasec.Suite.Panel/Datasec.Suite.Panel.csproj:5`, MEASURED `cat -n`).
- **BASE is `main` as Stamp S2 names it.** At Step 1, print the blob ids of every file under the two owned folders (`git ls-tree -r <BASE> -- src/Datasec.Suite.Panel/Apps/SharePoint tests/Datasec.Suite.Panel.SharePoint.Tests`): **3 rows at `b09ab9ef`, the folder `Apps/SharePoint` absent** (`<d>/owned_blobs.txt`, MEASURED); they must equal S2's list, or STOP.
- **Rebase, BEFORE your first push only, and only if `main` moved:** a change since BASE in `src/Datasec.Suite.Panel/**` or `tests/Datasec.Suite.Panel*/**` is a STOP before the rebase (a sibling panel lane landing touches only its own folders and is NOT such a change: name it and go on). ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY`. After a rebase: Steps 4 and 5 again, `check` against the new BASE, and `hosted3.py` on the new BASE.
- **The CI predicates that judge you** (`.github/workflows/ci.yml` at `b09ab9ef`, MEASURED `grep -n`): `FLOOR=121` at line 245; the test step `dotnet test -c Release --no-build` over the solution (lines 49 and 107); the publish lines `dotnet publish src/Datasec.Suite.Server` (lines 79 and 110). **BASE's hosted numbers at `b09ab9ef`** (MEASURED, `<d>/hosted-base.out`, `date` 20:43:27): `--total 3530 --rules 904 --skipped-linux 4 --skipped-windows 21 --unit 121 --floor 121 --hardened-scan --guard-linux 32 --guard-windows 33` printed `HOSTED b09ab9eff67321b47e7fc241fb9dceaa790f4cb1: PASS`; control `--total 3531` printed FAIL 4 (`<d>/hosted-base-ctl.out`). **Your head's numbers (PREDICTED):** total = S2's total + 32 (the drafter's run of the test executable printed `Total: 33` against BASE's `Total: 1`, MEASURED), rules = S2's rules + 10, unit, floor and the two guard counts unchanged (the Server does not reference the Panel at `b09ab9ef`: 9 `ProjectReference` lines, 0 naming the Panel, MEASURED `grep -c -i`; if N7a has landed in BASE the Panel assembly is published, and this lane adds no assembly). At `b09ab9ef` that is `--total 3562 --rules 914`.

## FACTS (re-print each at YOUR BASE)
1. **The origin** (MEASURED `gh api -X GET`, 20:41 to 21:00): `commits/main` = `b09ab9eff67321b47e7fc241fb9dceaa790f4cb1` (pull request 96, one parent `ee89ecfd`); 96 pull requests, 94 merged, 0 open; `matching-refs/heads/b2359` 0 rows; the repository `private=true push=true`.
2. **What this lane builds on** (MEASURED `cat -n` over `<d>/clone` at `b09ab9ef`): `PanelFrame.cs:39` (the CSP value), `:42` (`Render`); `PanelHtml.cs:29` (`Text`), `:74` (`Shorten`), `:96` (`Handle`), `:16` (`HandleLimit = 128`); `PanelRenderException.cs:7` (`BadHandle`), `:10` (`TooManyEntries`); `PanelStrings.cs:104` (`Get`); `PanelPaths.cs:10` (`Apps`), `:13` (`SignOut`); `Apps/OneDrive/BrowsePage.cs:13` (`MaxEntries = 25`); `PanelFrame.cs:36` (`PageBudget = 65536`).
   - The SharePoint library (MEASURED `grep -n` at `b09ab9ef`): `SiteEntry.cs:17` (`DisplayName`); `LibraryEntry.cs:17` (`Name`); `LibraryItem.cs:6` (`LibraryItemKind`), `:36` (`Name`), `:39` (`Kind`); `LibraryColumn.cs:4` (`ColumnKind`), `:36` (`DisplayName`), `:39` (`Kind`); `SharePointBrowser.cs:34` (`MaxQueryLength = 255`, private), `:70` (`SearchSitesAsync`), `:111` (`ListLibrariesAsync`), `:192` (`ListColumnsAsync`), `:236` (`ListFolderAsync`).
3. **The landed cells that pin the OLD answers (a census by program, `git grep -i -c -F` over `tests`, `build`, `.github` and `src` at `b09ab9ef`, `<d>/census_old.txt`):**
   - `/panel/sharepoint`, `Apps.SharePoint`, `Apps/SharePoint`: **0 files each** (controls: `/panel/onedrive` 3 files, `PanelText` 8 files). No landed cell names a route or a namespace this lane adds.
   - `Not available on this printer yet`: `ShellPageTests.cs` 3 lines (`S01` counts 4 such spans for the five tiles): **unchanged by D3**.
   - `PanelText` keys: `ShellPageTests.S09` asserts 31 keys and 31 distinct texts: **unchanged by D2**.
   - `GetExportedTypes`: `PageRuleTests.R07` reads every public property of the Panel assembly and refuses a name holding `token`, `secret`, `password` or `credential`. **This lane adds public properties** (`Handle`, `Name`, `Kind`, `Field`): none holds those words, and the drafter's run of `Datasec.Suite.Panel.Tests` beside the applied files printed `Total: 63, Errors: 0, Failed: 0` (MEASURED).
   - So **no landed cell changes**, and no landed cell may turn red (a red of one is a STOP).
4. **The cell census at `b09ab9ef`** (MEASURED `<d>/count_cells.py`, indented): `Datasec.Suite.Panel.SharePoint.Tests` 1 `.cs` file, Fact 1, Theory 0, InlineData 0, column-1 0 (control fired). With the frozen files (MEASURED on `<d>/t_sharepoint`): 3 `.cs` files, Fact 12, Theory 2, InlineData 21, column-1 0.
5. **Toolchain by PATH:** `<project>/.tools/dotnet/dotnet` `10.0.404` (MEASURED `--version`; `global.json` pins `10.0.404` with `rollForward` `disable`). `/opt/homebrew/bin/gitleaks` `8.30.1` (MEASURED `version`). The test framework is xunit.v3 (the test csproj's one `PackageReference`, MEASURED by reading). Local CodeQL is NOT runnable on this machine (RELAYED from kit B2259 FACTS 6).
6. **The machine at drafting** (MEASURED between 20:41 and 21:00): `<project>/.tools/heavy-slots` is the two bytes `2` and a line feed (`od -c`). No `wave1-heavy.lock.d*` folder (zsh `no matches found`). `df -g` showed 773 GiB free on `/Volumes/Datasec_DEV`.

## PRIOR WORK (read by the drafter)
| Where | What it gives | Kept or not |
|---|---|---|
| Pull request 86 (panel pages, squash `21bf8ff8`) | the frame, the encoding, the handle rule, the shell texts, the OneDrive pages, `PageScan.cs` | USED through its internal API (the test project has `InternalsVisibleTo`); no file of it changes |
| Pull requests 68 and 74 (the SharePoint library, slice 1 and its follow-up) | the SharePoint library whose results these pages show | READ only; no reference added (D1) |
| Plan B2356 §3 | this lane and its partition | as THE AUTHORITY |
**PRIOR-WORK CHECK (Step 1):**
- `matching-refs/heads/b2359` must list no `b2359/x154` branch (another panel lane's `b2359/x15*` branch is NOT yours and not a refuse); no pull request from a `b2359/x154` branch.
- `git -C '<clone>' ls-tree -r HEAD -- src/Datasec.Suite.Panel/Apps/SharePoint` prints nothing (control: the same for `Apps/OneDrive` prints 4 rows, MEASURED at `b09ab9ef`).
- `git -C '<clone>' grep -c -F 'SitesPage' HEAD -- src tests` finds nothing, rc 1 (control: `git grep -c -F 'BrowsePage' HEAD -- src` at least 1).

Print the table (`ALREADY-ON-MAIN`, `WORK`) with the line that proves each row.

## THE CODE (FROZEN: `panel_lane.py`'s files for `sharepoint`; you read them whole and never edit them)
Namespace `Datasec.Suite.Panel.Apps.SharePoint`. The public and internal names (each found by `grep -n -F` in its file at Step 6; any other public or internal member is a finding):
- `SharePointViews.cs`: `enum SharePointItemKind { Folder, File, Other }`; `enum SharePointColumnKind { Text, Number, Currency, Boolean, DateTime }`; sealed `SiteView(string handle, string name)` (`Handle`, `Name`; `ToString` `site`); `SitesView(string? query, IReadOnlyList<SiteView> sites, string? next)`; `LibraryView(string handle, string name)` (`ToString` `library`); `LibrariesView(string site, string name, IReadOnlyList<LibraryView> libraries, string? next)`; `LibraryItemView(string handle, string name, SharePointItemKind kind)` (`ToString` the kind); `LibraryFolderView(string site, string library, string? folder, string name, IReadOnlyList<LibraryItemView> items, string? next, string? up)`; `ColumnField(string field, string name, SharePointColumnKind kind)` (`Field`, `Name`, `Kind`; `ToString` the kind); `LibraryScanView(string site, string library, string? folder, string name, IReadOnlyList<ColumnField> columns)`.
- `SharePointPaths.cs` (public static): `Sites = "/panel/sharepoint/sites"`, `Libraries = "/panel/sharepoint/libraries"`, `Folder = "/panel/sharepoint/folder"`, `Scan = "/panel/sharepoint/scan"`, `ColumnFieldPrefix = "col-"`.
- `SharePointStrings.cs` (internal): `enum SharePointText` (9 keys: `FindSite`, `Search`, `NoSites`, `AllSites`, `NoLibraries`, `AllLibraries`, `ScanTitle`, `ScanDetails`, `DateHint`); `SharePointStrings.Get`.
- `SitesPage.cs`: `MaxEntries = 25`; `MaxQueryLength = 255`; `Render(SitesView)`; internal `AppendFooter(StringBuilder)`.
- `LibrariesPage.cs`: `Render(LibrariesView)`. `LibraryFolderPage.cs`: `Render(LibraryFolderView)`; internal `Address(site, library, folder, page)`, `ScanAddress(site, library, folder)`. `LibraryScanPage.cs`: `MaxColumns = 10`; `Render(LibraryScanView, string key)`.

**The README (`S/README.md`):** the pages; the table of each view value and the library member the host reads it from; this folder's rules (paths, handles, bounds, texts, forms); the limits (UNMEASURED device drawing; the value forms SharePoint takes); not built. **No README sentence states how HP's device or Microsoft Graph behaves as fact.**

## THE NEW CELLS (FROZEN in `T/SharePointPageTests.cs`; every expected markup line below was printed green by the drafter's run)
`T/PageScan.cs` is the byte copy of D5. The cells, class `SharePointPageTests` (labels `SharePointPageTests.SP<two digits>`):
| Cell | Arrangement | Asserts (at least) |
|---|---|---|
| SP01 `[Fact]` | the site list of two sites, then none with a cursor | the GET form `<form method="get" action="/panel/sharepoint/sites">` with `name="q" value=""` and `Search`; `<li><a href="/panel/sharepoint/libraries?site=S1">Sales</a></li>`; `HR &amp; Pay`; the footer; `<title>SharePoint</title>`; `<p>No sites found.</p>`; More `?page=N1` |
| SP02 `[Fact]` | typed texts `a"<b`, 255 and 256 characters | `value="a&quot;&lt;b"`; 255 shown; 256 not shown (`value=""`) |
| SP03 `[Fact]` | a site of one library, a cursor; then none | `All sites`; `/panel/sharepoint/folder?site=S1&amp;library=L1`; More `?site=S1&amp;page=N1`; the site name as the title; `This site has no libraries.` |
| SP04 `[Fact]` | a library root of a folder, a file and an other item; a folder with and without a parent | `All libraries` at the root; the scan link without and with `&amp;folder=F2`; the folder link; a file and an other as text; no print; `Up one folder` to `U1`, or to the root when the parent is null; More with the folder and the cursor; `This folder is empty.` |
| SP05 `[Fact]` | the scan page of a folder and of the root, no column | the whole form: hidden `site`, `library`, `folder` (absent at the root), `key`, `Scan`, Cancel to the folder; `<title>Scan to SharePoint</title>`; no details line |
| SP06 `[Fact]` | five columns, one of each kind; then 10 and 11 columns | each kind's exact field line (`col-C1` to `col-C5`, the check box, the date hint); 10 fields render; 11 is `TooManyEntries` |
| SP07 `[Theory]` 5 rows | a hostile name in every place of every page | `PageScan.All` empty on all four pages; the encoded name present |
| SP08 `[Theory]` 16 rows | `a/b` in each place that takes a handle (site, cursor, library, folder, up, item, field, key, ...) | `BadHandle` |
| SP09 `[Fact]` | 25 and 26 entries on each list page | 25 `<li>`; 26 is `TooManyEntries` |
| SP10 `[Fact]` | each page at its worst case (128-character handles, 200 quotes as names, 25 entries, 10 columns) and in plain shapes | every rule passes; the CSP value; within 65536 bytes; a `WEIGHT` line each |
| SP11 `[Fact]` | the texts | 9 keys, plain ASCII, distinct, none equal to a shell text |
| SP12 `[Fact]` | `ToString` of the four item views | neither the handle nor the name |
| SP13 `[Fact]` | the scanners of this copy | each fires on its planted shape |

**Counts (MEASURED on the drafter's applied copy):** the test executable prints `Total: 33, Errors: 0, Failed: 0` (BASE: `Total: 1`). Write `<lane>/scratch/cells.txt` at Step 3 (indented `[Fact`, `[Theory`, `[InlineData` per test file, BASE's and yours; column-1 0).

## THE MUTANTS (FROZEN: `<lane>/gate/rows_sharepoint.json`, sha256 in THE TOOLS; never edited, never copied into `<clone>`)
One suite (`sp`: the project `tests/Datasec.Suite.Panel.SharePoint.Tests/Datasec.Suite.Panel.SharePoint.Tests.csproj`, the executable `tests/Datasec.Suite.Panel.SharePoint.Tests/bin/Release/net10.0/Datasec.Suite.Panel.SharePoint.Tests`, the prefix `src/Datasec.Suite.Panel/Apps/SharePoint/`). Each row is ONE edit whose OLD text occurs once in its file (MEASURED: `mutants_c3.py apply` accepted each on the applied copy). `mutants_c3.py <rows> --list` prints last `LIST: 11 mutants, 1 suites, 14 cells` (MEASURED).
| Name | Behaviour broken | Expected red (at least) | The assertion it breaks | Drafter's red (MEASURED, direct build and run) |
|---|---|---|---|---|
| `mQueryNotEncoded` | the typed text not encoded | SP02, SP07 | SP02 `value="a&quot;&lt;b"`; SP07 `PageScan.All` empty | SP02 SP07 SP10 |
| `mQueryBoundOff` | 256 typed characters shown | SP02 | SP02 `name="q" value=""` for 256 | SP02 |
| `mItemNameNotEncoded` | an item name not encoded | SP07 | SP07 `PageScan.All` empty | SP07 |
| `mItemBoundOff` | 26 items render | SP09 | SP09 `TooManyEntries` for 26 items | SP09 |
| `mColumnBoundOff` | 11 columns render | SP06 | SP06 `TooManyEntries` for 11 | SP06 |
| `mKeyUnchecked` | the form key not checked | SP08 | SP08 row `key` `BadHandle` | SP08 |
| `mScanLinkDropsFolder` | the scan link loses the folder | SP04 | SP04 scan link `&amp;folder=F2` | SP04 |
| `mBooleanAsText` | a yes/no column as a text field | SP06 | SP06 the check box line of `col-C4` | SP06 |
| `mUpIgnoresParent` | Up goes to the root, not the parent | SP04 | SP04 `folder=U1">Up one folder` | SP04 |
| `mItemNameInText` | a site view's text holds its name | SP12 | SP12 no `Name9` | SP12 |
| `mFieldWithoutPrefix` | a field named by its handle alone | SP06 | SP06 `name="col-C1"` | SP06 |

**The run's last line must read `MUTANTS: 11 of 11 MATCH, 11 of 11 undone equal`** (PREDICTED through the heavy runner; the drafter's direct driver printed `DRAFTER-MUTANTS: 11 of 11 MATCH, 11 of 11 undone equal`, MEASURED `<d>/real_sharepoint/mut.out`). **A mutant that does not MATCH is `STOPPED: NEEDS TUESDAY <name> <reds>`;** you change no row.

## THE REQUIRED SECTION: what is each property handed that is NOT the tested shape?
**The properties:**
- (P1) no value of a view reaches a page but through `PanelHtml.Text` (and `Shorten` for a name) or, for a handle, cursor, field or key, through `PanelHtml.Handle`;
- (P2) every link, source and form target is a path under `/panel/sharepoint/` or a landed shell path, with query values that are handles only;
- (P3) no service id, no typed address and no text of the user's SharePoint sites and libraries beyond the view's names reaches a page;
- (P4) every bound of THE CODE holds (25 entries a list page, 10 columns, a typed text of 255) and every page at its worst case is within 65536 bytes;
- (P5) no landed cell changes or turns red, and no file outside THE OWNED PATHS changes.

**At least these shapes;** any other you meet: name it in STATUS with its cell or a named limit; add no cell.
**OUTSIDE THE FRAME (name each in STATUS BY READING, or UNMEASURED; no new cell):**
- (i) a site, library or column name of more than 80 characters with combining marks (each unit is a reference; the font may not draw it);
- (ii) two columns given the same field handle (the host's handle table owns uniqueness);
- (iii) a typed text with a control character (shown encoded as `&#65533;`; the library refuses it before any request);
- (iv) how the panel browser submits a GET form and a check box (UNMEASURED);
- (v) a library whose items change between page 1 and page 2 (the host's cursor).

**Platform:** no cell returns early on any platform. **ONE hosted leg red alone is `STOPPED: NEEDS TUESDAY <leg> red alone on <cell>`.**

## THE CONTROLS
- **Red first (Step 3):** `panel_lane.py sharepoint apply '<clone>' --tests-only` writes the 2 test files only; build the test project through the runner: it must FAIL to compile (MEASURED on the drafter's copy: build rc 1, 16 lines `error CS`). A compile error counts as red for every new cell; say so. A build that passes is `STOPPED: NEEDS TUESDAY red first built`.
- **Green (Step 4):** the test executable `Total: 33, Errors: 0, Failed: 0` (MEASURED by the drafter); the whole solution `failed: 0` (PREDICTED; its other numbers are yours to print).
- **A red of a landed cell is a STOP.** A red of a frozen cell is `STOPPED: NEEDS TUESDAY <cell> <message>` (the drafter's run was green, so a red points at the setting: say what differs).
- **Selectors: NONE.** Every run is the whole solution or a test executable whole (`'<clone>/tests/Datasec.Suite.Panel.SharePoint.Tests/bin/Release/net10.0/Datasec.Suite.Panel.SharePoint.Tests' -noColor`, through `heavy.py`, its `Total:` line printed). **A `Total:` of 0, or none, is a STOP.**

## THE TOOLS (`<src>`: copy, check, run unchanged)
`<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2359/seat-tools/`. Five programs were copied by the drafter from kit B2356's tools (`fleet/state/s351/d2356/seat-tools/`, `cp -n`; the same five sha256 as kit B2356 lists); `panel_lane.py`, its `files/` folder and the three rows files are the drafter's. Their sha256 (MEASURED `shasum -a 256`; a difference is a STOP):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
01b5c3239b57e3be36d40f29cc078d2b4fcb1b7da453180e763753dfe593c0d1  panel_lane.py
36d4362dc5fd3fac744f7165df54195856e40ebcb91fc90a4f271f308a4c9d07  rows_sharepoint.json
HEAVY-SHA (Stamp S8)                                               heavy.py
```
**`panel_lane.py --self` must print last `SELF: 28 of 28 equal`** (MEASURED): it hashes every frozen file of `files/` (all three lanes') against the MANIFEST inside it, so its own sha256 pins every byte you apply. **Each tool's real-input path, as the drafter RAN it (MEASURED, `<d>/realrun.out`, `<d>/controls.out`):**
- `panel_lane.py sharepoint apply ... --dry-run` printed `DRY-RUN sharepoint: 10 would be added`; `--tests-only` printed `APPLIED sharepoint: 2 added, 0 same, 10 in the manifest`; the whole apply then printed `APPLIED sharepoint: 8 added, 2 same, 10 in the manifest`; `check` printed `CHECK sharepoint: PASS (10 files)`, before and after the mutants.
- Its controls FIRED: a second apply on the applied copy printed `APPLY sharepoint: REFUSED 9`; a planted line in `PanelStrings.cs` and in `Apps/SharePoint/SitesPage.cs` printed `CHECK sharepoint: FAIL 2`; `check-range` over pull request 86 printed `CHECK sharepoint: FAIL 31`; the Teams check over the SharePoint copy printed `CHECK teams: FAIL 19`; one byte appended to a frozen file printed `SELF: 27 of 28 equal` and `APPLY teams: REFUSED 1`, writing nothing.
- `mutants_c3.py`: `--list`, `apply` and `undo` RAN on real input (11 applies, 11 `undone: ... equal True`); its `run` verb (which calls `heavy.py`) was NOT run by the drafter, and RAN on real input in seat X137's lane (`MUTANTS: 6 of 6 MATCH, 6 of 6 undone equal` in `<project>/1_Project_Definition/Briefs/2026-11-30_B2296_X137_STATUS.md`, RELAYED).
- `words.py --control` printed `CONTROL FIRED: 13 of 13` (MEASURED); `words.py` over the 10 frozen files printed `WORDS: clean (10 files)` and over the frozen commit message `WORDS: clean` (MEASURED).
- `hosted3.py` RAN on BASE (PASS; control FAIL 4). `clone.py` and `run_step.py`: NEVER RUN by this drafter; both ran in every OXPd lane since kit B1813 (RELAYED from kit B2356's THE TOOLS).

## THE WORK
0. **Step 0 and STATUS-NOW** into `<project>/1_Project_Definition/Briefs/2026-11-30_B2359_X154_STATUS.md`.
   - FIRST line `PROGRESS B2359-X154: PENDING`, written within your first 5 minutes.
   - **The REFUSE checks come FIRST.**
   - Copy the kit into `Briefs/` as `2026-11-30_B2359_X154_oxpd2-panel-sharepoint-pages.md` (`cp -n`, `cmp`, sha256, 0 unfilled slots).
   - Print `date`, `LC_ALL=C uptime` and `df -g`.
   - **Target READY = Step 0 + 240 minutes; the branch push by Step 0 + 210, or STOP; HARD STOP = Stamp S7.**
   - The LAST line is a `WORKING:` line, updated after each step. STATUS is built whole and `os.replace`d.
1. **PRIOR-WORK CHECK, then setup** (kit B2259 Step 1's form, with these names):
   - `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`. Then `cp -Rc '<src>' '<lane>/gate'`, and the eight sha256 values of THE TOOLS (with S8's): STOP unless all are equal. `panel_lane.py --self`: `SELF: 28 of 28 equal`, or STOP.
   - `words.py --control`: its last line must start `CONTROL FIRED: 13 of 13`.
   - The toolchain (FACTS 5). `gh api -X GET repos/datasecau/OXPd_2 --jq .private` must print `true`.
   - `clone.py '<clone>' seat`: three `equals the checkout's: True`. `rev-parse HEAD` must equal S2. `status --porcelain` 0 lines.
   - **The owned folders' blob ids must equal S2's list (3 rows, `Apps/SharePoint` absent), or STOP.**
   - `switch -c b2359/x154-panel-sharepoint-pages`.
   - **BASE's hosted run:** `hosted3.py` with S2's numbers; its last line must be `HOSTED <BASE>: PASS`, or STOP.
   - **BASE's local runs (HEAVY):** the locked restore with `CI=true` (rc 0, then 0 porcelain lines); the build (`0 Warning(s)`, `0 Error(s)`); the test executable of `Datasec.Suite.Panel.SharePoint.Tests` alone: `Total: 1` (MEASURED at `b09ab9ef` by the drafter).
   - Write `predictions.txt` (sha256 printed) BEFORE any change: `CHECK sharepoint: PASS (10 files)`; `Total: 33, Errors: 0, Failed: 0`; `failed: 0`; `11 of 11` MATCH; `RULES: clean (<S2 rules + 10> files)`; `HOSTED <sha40>: PASS`.
2. **READ WHAT YOU BUILD ON** (READ WHOLE items 5 and 6). Write `<lane>/scratch/reading.md`: each FACTS-2 pointer at YOUR BASE by `grep -n -F` (a pointer not found is a STOP; a moved line is followed and named); for each view value of the README's table, the library member at YOUR BASE by `grep -n -F` (a member not found is `STOPPED: NEEDS TUESDAY`); the `ci.yml` restore, test, publish and `FLOOR=` lines. **If the source differs from this kit, follow the source and say so under DEVIATIONS.**
3. **RED FIRST.**
   - `panel_lane.py sharepoint apply '<clone>' --dry-run`: last line `DRY-RUN sharepoint: 10 would be added`.
   - `panel_lane.py sharepoint apply '<clone>' --tests-only`: last line `APPLIED sharepoint: 2 added, 0 same, 10 in the manifest`.
   - HEAVY: build the test project; it must FAIL to compile (THE CONTROLS). Print the count of `error CS` lines.
   - Write `cells.txt`.
4. **GREEN, then the mutants:**
   - `panel_lane.py sharepoint apply '<clone>'`: last line `APPLIED sharepoint: 8 added, 2 same, 10 in the manifest`.
   - `git diff --stat` prints nothing (no tracked file changed) and `git status --porcelain` lists exactly the 10 MANIFEST paths as `??`.
   - HEAVY build (`0 Warning(s)`, `0 Error(s)`). The test executable `Total: 33, Errors: 0, Failed: 0`. The executables of `Datasec.Suite.Panel.Tests` (`Total: 63` beside the applied files, MEASURED) and `Datasec.Suite.Panel.OneDrive.Tests` (`Total: 31` at `b09ab9ef`, MEASURED) whole, `Failed: 0`. The whole solution `failed: 0` with `TIMEOUT=1800` (a hang in `Server.Tests` is X151's subject: `STOPPED: NEEDS TUESDAY Server.Tests hang <cell>`, never a re-run).
   - Print the sha256 of `<lane>/gate/rows_sharepoint.json` into STATUS and `predictions.txt` (it must equal THE TOOLS').
   - `mutants_c3.py '<lane>/gate/rows_sharepoint.json' --list`: last line `LIST: 11 mutants, 1 suites, 14 cells`, or STOP.
   - One `run` call (`mutants_c3.py '<lane>/gate/rows_sharepoint.json' '<clone>' '<lane>/keep' run '<lane>' 'B2359 seat X154'`). Its last line must read `MUTANTS: 11 of 11 MATCH, 11 of 11 undone equal`.
   - Then `panel_lane.py sharepoint check '<clone>' <BASE>`: `CHECK sharepoint: PASS (10 files)`; the build and the executable once more, `Failed: 0`.
5. **THE CHAIN as the runner runs it** (kit B2259 Step 5's form):
   - `git add` of exactly the 10 MANIFEST paths (by name, never `-A`); `git diff --cached --name-status <BASE>` prints 10 `A` rows.
   - The locked `--force` restore with `CI=true`, every lock file equal to its hash at BASE (`git diff --stat -- '*.json'` prints nothing).
   - Build; the whole solution `failed: 0`; the two `dotnet publish` lines of `ci.yml` into `<lane>/out/{linux,windows}`.
   - `release_guard.py` on each; print both `GUARD:` lines and the file list's difference against a publish of BASE: **no difference** (DERIVED: no assembly added); any difference is a STOP.
   - `unittest discover -s build/tests` (`Ran <S2's unit> tests`, `OK`).
   - `repo_rules.py` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'`: `RULES: clean (<S2's rules + 10> files)` (the 10 staged files are tracked in the index).
6. **CHECKS before the commit:**
   - (1) `panel_lane.py sharepoint check '<clone>' <BASE>`: `CHECK sharepoint: PASS (10 files)` (its controls are THE TOOLS' FIRED lines; re-fire one: `panel_lane.py teams check '<clone>' <BASE>` must print `CHECK teams: FAIL`).
   - (2) every FROZEN name of THE CODE by `grep -n -F` in its file (a name not found is a STOP).
   - (3) `words.py` over the 10 added files and the commit message: `WORDS: clean (11 files)`.
   - (4) B-number (`B2[0-9]{3}`) and three-digit seat id (`X1[0-9]{2}`) counts 0 over the added files and the commit message, underscore-aware; controls `_B2359_` and `_X154_` FIRE.
   - Then the scanner (gitleaks, kit B2259 Step 6 (b)) and `CodeQL local: NOT RUN`.
7. **Commit, push by sha, the hosted run** (kit B2259 Step 7, its names changed):
   - ONE commit with EXACTLY this message (written to `<lane>/scratch/message.txt` by a `python3 -I` script, then `git commit -F`; MEASURED `words.py` clean; subject 206 characters):
     ```
OXPd panel: the SharePoint pages (the site list with its search, a site's libraries, a library folder and the scan page with its column fields) as pure renderers over their own view models, with their cells

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
     ```
   - `git log --format='%h %ae | %ce'` shows ONE row whose two addresses equal the clone's `user.email` (compared in-process).
   - The neutral scan; `merge-base --is-ancestor origin/main HEAD` rc 0.
   - Push by sha to `refs/heads/b2359/x154-panel-sharepoint-pages` (no force). Read back by `gh api -X GET`: `ahead_by` 1, `behind_by` 0.
   - `hosted3.py <sha40> ... --wait` with S2's numbers moved by this lane (`--total <S2 + 32>`, `--rules <S2 + 10>`, the rest S2's), last line `HOSTED <sha40>: PASS`. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.**
8. **CONTEXT BAND AND HANDOVER** (kit B2259 Step 8): at about 70%, start no new step. At about 75%, stop at a safe boundary and write `<project>/1_Project_Definition/Briefs/2026-11-30_B2359_X154_HANDOVER.md`, last line `HANDOVER B2359-X154: next <step> | done <steps>`.
9. **STATUS sections:** Step 0 | Toolchain | BLUF | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS | PREDICTIONS | THE READING | RED FIRST | THE CODE (every FROZEN name by `grep -n`) | GREEN | THE MUTANTS | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish is EXACTLY one of:** `READY B2359-X154: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2359-X154: next <step> | done <steps>`.

## CHAIN INPUTS
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S2 to S8 | Tuesday's stamp |
| 1 | `<src>` (six programs, `files/`, the rows file, `heavy.py`); the origin; BASE's push run; S2's blob list | the drafter's scratch; Tuesday (S8); GitHub |
| 2 | the files at BASE; the frozen files in `<lane>/gate/files/sharepoint/`; plan B2356 §3 | Step 1's clone and copy; the briefs folder |
| 3 | the clone restored and built; `panel_lane.py` | Step 1 |
| 4 | the red tree; `panel_lane.py`; `mutants_c3.py` and the rows file | Steps 3, 1 |
| 5 | the green tree, mutants undone | Step 4 |
| 6 | the staged tree; `words.py`; the message | Steps 5, 1, this kit |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Steps 6, 1 |

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- Lane SharePoint pages (plan B2356 rank 4): the SharePoint pages (the site list with its search, a site's libraries, a library folder, the scan page with one field per offered column). Pure renderers over their own view models; nothing serves them yet; run against synthetic views only.
- **Owed to a later host lane (after N7a):** the routes under `/panel/sharepoint/`, the handle table for sites, libraries, folders, items and column fields, the form key check, the scan start and `SharePointFiles.UploadAsync` then `SetColumnValuesAsync` with the typed values checked by the module's rules.
- **Owed to a later shell line (shared Panel root files, after the three panel lanes land):** the launcher link to SharePoint (`LauncherPage`, `ShellPageTests.S01`), and the module README's "Not built" line, which still names the SharePoint pages (`src/Datasec.Suite.Panel/README.md:57`, MEASURED `grep -n`).

## FOR TUESDAY
- **THE G1 BRIEF** (round 1 of 2 of the SharePoint lane; Tuesday commissions it): read `<BASE>..<head>` whole, the red-first error count, the rows file and each mutant's reds, and `panel_lane.py check`'s line. Ask:
  - whether any view value reaches a page without `PanelHtml.Text` or `PanelHtml.Handle`;
  - whether any link, form target or query value can leave `/panel/` or carry a non-handle value;
  - whether a service id or a typed value can reach a page;
  - whether every bound holds at its edge (25 and 26 entries, 10 and 11 columns, 255 and 256 typed characters);
  - whether a README line states a device or Microsoft behaviour as fact;
  - whether a column field name can carry anything but `col-` and a handle, and whether the check box can submit a value but `yes`.

  Plus the hosted run on both legs. CodeQL: the pull request's own run.
- **Landing order:** the three panel lanes share no path; each squash lands alone, in any order. After the first lands, a sibling's head is behind `main` by that squash only; main's push run after each landing checks the combined tree (the drafter built and ran all three folders together with `Datasec.Suite.Panel.Tests` and `Datasec.Suite.Panel.OneDrive.Tests` green: `Total: 63` and `Total: 31`, `Failed: 0`, MEASURED in `<d>/btree`).

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is created)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` must print 0 (control: `STAMPED` counts at least 1). The last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- S8 names no sha256, or `<src>/heavy.py` does not hash to it. `<src>/panel_lane.py` or `<src>/rows_sharepoint.json` does not hash to THE TOOLS'.
- Stamp S2 does not name a `main` sha40.
- **Any pane whose name holds `OXPd2` but yours and those S3 allows.** Also more than ONE `Datasec/OXPd2-X154` pane.
- The origin's `main` is not S2 at Step 1, or a branch named `b2359/x154*` exists, or `src/Datasec.Suite.Panel/Apps/SharePoint` exists at `main`.
- `.private` or `.permissions.push` does not print `true`, or `gh auth status` is not logged in.
- dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing; the deploy key, `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB is free.
- **`heavy-slots` holds anything but `2` and a line feed** (absent is NOT a refuse).
- **Load, a held slot or a moved `main` after the clone is NOT a refuse.**

## HEAVY
Kit B2259's HEAVY section applies **token for token** (RELAYED; read it there: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md`, section `## HEAVY` at line 244, MEASURED `grep -n`), with its names changed to `<lane>` and `'B2359 seat X154'`, and ONE change: **this lane has NO unlocked restore; every restore carries `CI=true`** (no lock file changes). In short:
- every heavy job goes through `<lane>/gate/heavy.py`, in the foreground, ONE at a time, under runner v3 (S8);
- `ORPHAN` lines are ended by pid only;
- allow 30 minutes of waits a job and about 150 in all (about 39 jobs, DERIVED: Step 1 3, Step 3 1, Step 4 6 + 22 + 2, Step 5 5);
- one simple command per shell call;
- a long run (the whole solution, the mutants, `hosted3.py --wait`) is ONE background call.

## STANDING LINES
**PRIOR-WORK CHECK** (a READY without `## PRIOR WORK` is returned unread). **No message to any human. No Jira call. No person signed in anywhere: every name in a cell is synthetic.** Never skip a failure. **Never delete** (MOVE to `_quarantine`). Not run = NOT RUN. **Source beats this kit for pointers and counts; a FROZEN byte, a cell's assertion or a mutant row is never changed by you.** **No invented fact:** every statement about HP's device, Microsoft Graph, SharePoint, .NET or the browser carries its source or UNMEASURED. Shell: no cd; absolute single-quoted paths; `git -C ... --no-optional-locks` for reads; `/usr/bin/grep -i` with a positive control per count; underscore-aware name scans; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. Git identity: the clone's own; never `git -c user.name/user.email`, never `GIT_AUTHOR_*`/`GIT_COMMITTER_*`. Landing is Tuesday's. **NOTHING is deployed, released or sent. No Azure, no spend, no printer, no tenant.**

## HOLDS
- No path outside the property. No file modified, deleted or renamed. No landed test line changed.
- **No package. No `ProjectReference`. No line in the slnx, `.gitignore` or `ci.yml`. No file under `build/**`, `contracts/**`, `deploy/**` or `packaging/**`, or in any folder named in "You do NOT". No `InternalsVisibleTo` added. No change to `FLOOR`.**
- No test `Timeout`, retry, platform condition or environment switch. No socket. No reflection beyond the landed cells'.
- A mutant is never committed. The rows file never sits inside `<clone>`.
- No download, `sudo`, `brew` or `apt-get`. **No test selector.** No git identity override.
- No real or real-looking address, id, name or token (hosts under `example.test` only).
- No read of `Source_Documents/`, `4_Credentials/` beyond `GH_CONFIG_DIR`, a key folder or the NAS library.
- STATUS and a HANDOVER are built whole, written to a temp file beside the target, then `os.replace`d (encode the ADDED bytes; `cmp` the prefix).
- No az, docker or ssh of your own.
- **No repository text that names who decided anything. No customer-facing word.**

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1: own view models, no reference (D1).** Default: yes. Alternative: the Panel references `Datasec.Suite.SharePoint`. Cost: the Panel csproj and lock file change (shared by all three lanes, so the lanes run one after another), the module's "references no other project" rule breaks, and the result types still cannot be built in a cell (their constructors are internal).
- **Q2: strings and paths in this folder (D2).** Default: yes. Alternative: new `PanelText` keys and `PanelPaths` constants. Cost: the three lanes collide on two root files, and `ShellPageTests.S09`'s 31 changes.
- **Q3: the launcher unchanged (D3).** Default: yes, until the host serves these pages. Alternative: link the tile now. Cost: a root file, `S01` changes, and a link to a route nobody serves.
- **Q4: 10 columns, the field kinds (D6).** Default: as D6. Alternative: every offered column. Cost: an unbounded page; the 65536-byte budget is no longer proved.
- **Q5: the typed text (D7).** Default: shown again up to 255 characters, never in a link. Alternative: not shown again. Cost: the user retypes a search to refine it.
- **Q6: no print from SharePoint (D8).** Default: none in this lane. Alternative: a print link like OneDrive's. Cost: a link to a path the library cannot serve (no download in slice 1).
- **Q7: names and window.**
  - Default: `X154`, `b2359-x154`, `b2359/x154-panel-sharepoint-pages`, pane `Datasec/OXPd2-X154`.
  - READY at Step 0 + 240, push by Step 0 + 210, one G1 gate round 1 of 2, Opus. It may run beside the two other panel lanes, W1, X151 and N7a (no shared path; they share the two heavy slots).

## NOT DECIDED BY THIS KIT (for Tuesday)
1. The host lane that serves these pages (routes, handles, the form key, the calls to `Datasec.Suite.SharePoint`), after N7a.
2. The shell line that links the launcher tile and updates the module README (after the three panel lanes land).
3. Whether the typed column values need a confirmation page before the scan (none here).

## Stamp
The unstamped copy of this kit reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 22:00 AEDT 2026-11-30 by Tuesday s352 (Opus 5.5). Read WHOLE with the Read tool (all 339 lines, two pages) and the B2359 drafter report whole; re-printed in the stamp actions: OXPd main, Tuesday's own hosted3.py run on it with a failing control, the owned folders' blob ids at e5322eb4 against <d>/owned_blobs.txt (9 of 9 equal, Apps/SharePoint, Apps/Teams, Apps/Mailflow absent; controls: Apps/OneDrive present, a planted change unequal), the compare b09ab9ef...e5322eb4 (1 commit, 7 paths, all under tests/Datasec.Suite.Server.Tests/) and a census of its six landed .cs files for /panel/sharepoint, /panel/teams, /panel/mailflow, Apps.SharePoint, Apps.Teams, Apps.Mailflow, 'Not available on this printer yet', PanelText, GetExportedTypes (0 each; control Oxpd1 66), the tool sha256s, panel_lane.py --self 'SELF: 28 of 28 equal', heavy-slots and the lane.
- (S2) BASE (the origin's `main` sha40 at the stamp; its hosted numbers for Step 1 (`--total`, `--rules`, skipped, `--unit`, `--floor`, guards; MEASURED by the drafter at `b09ab9ef`: 3530, 904, 4, 21, 121, 121, 32, 33); the blob ids of the two owned folders at BASE (3 at `b09ab9ef`, `<d>/owned_blobs.txt`); open pull requests; `matching-refs/heads/b2359`): main = e5322eb4ee287fb66f52ccc5c51237c2a09c2684 (gh api git/ref/heads/main read by Tuesday s352; PR 97's squash, one parent b09ab9ef). ITS HOSTED NUMBERS, MEASURED by Tuesday s352 with hosted3.py 969fe376...: --total 3531 --rules 905 --skipped-linux 4 --skipped-windows 21 --unit 121 --floor 121 --hardened-scan --guard-linux 32 --guard-windows 33 printed 'HOSTED e5322eb4ee287fb66f52ccc5c51237c2a09c2684: PASS' rc 0; control --rules 904 printed FAIL 1, rc 1 (fleet/state/s352/hosted_e5322eb4*.out). So your head's numbers by the kit's own rule: --total 3563 (3531 + 32), --rules 915 (905 + 10), the rest S2's. The owned folders' blob ids at e5322eb4: the 3 rows of tests/Datasec.Suite.Panel.SharePoint.Tests (csproj e3c9cbd3..., SkeletonTests.cs 19194a6c..., packages.lock.json eae3b81e...) EQUAL <d>/owned_blobs.txt; src/Datasec.Suite.Panel/Apps/SharePoint absent. Open pull requests 0 (control: state=closed lists 97, 96, 95). matching-refs/heads/b2359: 0 rows (control: heads/b2 lists b2005/... and more).
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes and which may run beside this one; `<lane>` absent; the slot folders; `heavy-slots`): Live OXPd2 pane at the stamp: %906 Datasec/OXPd2-X149 (kit B2363, the Relay open, Azure only). THIS SEAT IS LAUNCHED ONLY AFTER X149's STATUS ENDS (its gate refuses any OXPd2 pane not on its beside list), so at your Step 0 a pane named Datasec/OXPd2-X149 is a refuse. Panes ALLOWED beside this seat: Datasec/OXPd2-X153 (W1), Datasec/OXPd2-X155, Datasec/OXPd2-X156 (the other two panel lanes) and Datasec/OXPd2-X152 (N7a): 0 shared paths each by the drafter's disjoint.py; they share the two heavy slots. Any other OXPd2 pane is a refuse. <lane> .tools/b2359-x154 absent. Slot folders: no wave1-heavy.lock.d* folder. heavy-slots: od -c prints '2 \n'.
- (S4) Q-ANSWERS (Q1 to Q7): Q1 yes, own view models and no reference (D1). Q2 yes, strings and paths in this folder (D2). Q3 yes, the launcher unchanged until the host serves these pages (D3). Q4 as D6: at most 10 columns, the field kinds as listed. Q5 as D7: the typed text shown again up to 255 characters, never in a link. Q6 as D8: no print from SharePoint in this lane. Q7 the default names and window: X154, b2359-x154, b2359/x154-panel-sharepoint-pages, pane Datasec/OXPd2-X154; READY at Step 0 + 240, push by Step 0 + 210, one G1 gate round 1 of 2, Opus; it may run beside W1 X153, the other two panel lanes and N7a. Every answer is Tuesday's as coordinator.
- (S5) LAUNCH WINDOW (until; load1; live seats beside; waiters): From X149's final STATUS line until 02:00 AEDT 2026-12-01; load1 decided by launch_when_cool; live seats beside: those S3 allows; waiters: one at a time.
- (S6) PORT BLOCK AND MODEL RECEIPT (no port: pure renderers; level opus; both variables inside the quotes): No port: pure renderers. Level opus: BRIEF_SEAT_LEVEL=opus and CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude inside the quotes. model: claude-opus-5-5 -- OXPd CLAUDE.md:7 newest Opus, gate row G1 security surfaces -- P1 -- Tuesday statusline 7d:81% (the Datasec no-90%-stop grant).
- (S7) HARD STOP (absolute latest start; READY = Step 0 + 240; push by Step 0 + 210; hard stop Step 0 + 270): Absolute latest start 02:00 AEDT 2026-12-01; READY = Step 0 + 240; push by Step 0 + 210; hard stop Step 0 + 270.
- (S8) HEAVY-SHA (the sha256 of `<src>/heavy.py` as Tuesday places it; runner v3 `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28` at drafting, RELAYED from kit B2356 S8): <src>/heavy.py placed by Tuesday s352 with cp -n from fleet/state/s339/d2232/runner-v3/heavy.py (rc 0): sha256 df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 (runner v3). The seven other files of THE TOOLS hash to its values, 7 of 7, printed by Tuesday s352.

**Launch (Tuesday), after the Stamp, with no OXPd pane live but those S3 names, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X154 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2359_SEAT-X154_oxpd2-panel-sharepoint-pages.md'"`. **"Launched" means BOTH, within 5 minutes of the waiter's exit: the pane `Datasec/OXPd2-X154` shows the seat's statusline, AND `<project>/1_Project_Definition/Briefs/2026-11-30_B2359_X154_STATUS.md` exists.** No az. Nothing deploys. **Your commission is THIS file (read-only);** Step 0 copies it unchanged into `1_Project_Definition/Briefs/`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s352 at 22:00 AEDT 2026-11-30, with the Read tool, all 339 lines.
