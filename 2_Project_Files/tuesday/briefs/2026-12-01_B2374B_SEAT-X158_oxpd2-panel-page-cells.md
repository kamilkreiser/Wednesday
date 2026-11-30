From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is lane B of commission B2374 (the panel follow-up cells); lane A (W1 scrub order, seat X157), lane C (records) and lane D (NexusAI) are NOT yours.** Every file, folder and branch of yours carries `X158`, `x158` or `b2374-x158`; any `.tools/b*` folder, branch, STATUS or `owner.txt` without it is NOT yours: read it as a claim only, never write it, never break its lock. Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit); **DERIVED** = source reading or arithmetic, not run; **RELAYED** = read in another record; **UNMEASURED** = nobody has; **PREDICTED** = a number this kit expects your run to print, never run by anyone in your setting. Drafted 2026-12-01 by a read-only drafter (Opus) for Tuesday s353 (commission B2374, lane B); the drafter's first `date` printed `Tue  1 Dec 2026 01:19:34 AEDT`; writing started at `Tue  1 Dec 2026 01:24:58 AEDT` (`date`). **A TEST-ONLY lane: one commit on a NEW branch `b2374/x158-panel-page-cells` cut from `main` (BASE, Stamp S2), adding 3 test files (one in each of the three panel app test projects) and changing none; no product file changes.** **BASE is PREDICTED:** `main` after pull request 100 (the Mailflow pages, head `fd38f501`) and pull request 101 (the W1 writer record, head `60c9200c`) squash; the drafter built it as `main` `7969ce0aff3e6bfcc474c8ffa22a0c05720f206b` plus pull request 100's nine added files, and printed, by program over `gh api -X GET git/trees/<sha>?recursive=1` of `7969ce0a` and of `fd38f501` against `git ls-tree -r` of that scratch commit, `PANEL PATHS equal 66 of 66` and `ALL PATHS differ 0` (MEASURED; pull request 101's 6 files are all under `src/Datasec.Suite.Adapters.Oxpd1/` and `tests/Datasec.Suite.Adapters.Oxpd1.Tests/`, MEASURED `gh api pulls/101/files`, and are not in that scratch tree). **THE NEW CELLS ARE FROZEN IN A TOOL** (the form of kit B2359's `panel_lane.py`): `cells_lane.py` holds the sha256 of every file it writes, and the files sit beside it; you apply them, you never type them. What the drafter RAN (MEASURED, scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2374B`): `gh api -X GET` reads (main, the open pull requests, two recursive trees, the files of pull requests 100 and 101, `matching-refs/heads/b2374`); a scratch clone `<d>/clone` (a local clone of the Mailflow lane's clone at `fd38f501`, plus the SharePoint and Teams heads `2de6703d` and `9eb8434b` fetched from their lanes' clones, their two folders checked out into one scratch commit `b91be597c4ec8fe2ca219f659d896ae7de724c2e`, the predicted BASE's panel tree); `cells_lane.py` (`--self`, dry run, apply, check, its controls); `mutants_c3.py --list` and every row through `apply` and `undo` (no build); `words.py`; **ONE build, in scratch only: `dotnet build` of a scratch `.slnx` listing the three panel app test projects (`<d>/logs/build.log`: `0 Warning(s)`, `0 Error(s)`), then the three test executables whole (`<d>/logs/run-*.log`)**. **The drafter did NOT build or run any mutant (`mutants_c3.py run` needs the heavy runner; every mutant's red below is DERIVED), the whole solution, a publish, the release guard, `repo_rules.py`, the unit tests of `build/tests`, gitleaks or a hosted run of a head of this lane; took no lock; made no commit in the project; pushed nothing.** Every `file:line` below was printed by program over the scratch commit `b91be597`.

**Purpose (commission B2374, lane B, RELAYED):** "Gaps all three found by mutants: `PanelHtml.Shorten` is not asserted at any single call site on any of the three apps' pages; Mailflow's Cc bound is exercised only through To; the Mailflow message page's footer is never asserted. A TEST-ONLY lane: new cells in the three panel test projects ... each red under the gate's mutant and green on BASE. No product file changes; if a cell cannot be written without one, STOP-question it." Sources (RELAYED, each VERDICT read whole by the drafter): gate B2367 (Teams) F1; gate B2368 (SharePoint) finding 1 (mutant `gShortenDroppedEverywhere`, MEASURED by that gate: `Total: 33, Errors: 0, Failed: 0`); gate B2371 (Mailflow) findings 1 to 3 (mutants `gShortenSubject`, `gShortenSender`, `gShortenRecipients`, `gCcUnbounded`, `gMessageFooterDropped`, each `Failed: 0`, MEASURED by that gate).

## BLUF
1. **Ten new cells in three new files, no product change:** `TeamsNameCutTests` TN01 and TN02; `SharePointNameCutTests` SN01 to SN04; `MailflowFollowUpTests` MN01 to MN04 (each a `[Fact]`).
2. **They pin every `PanelHtml.Shorten` call site of the three apps' pages one by one (13 sites; the 2 on the Teams scan page are already pinned by TM07), the Cc line's own bound (10 shown, the rest counted, beside a To line of 13) and the message page's footer.**
3. **Sixteen frozen mutants, one per call site plus two for the Cc bound and one for the footer;** each turns its cell red (DERIVED by reading; the seat's `mutants_c3.py run` is the first measurement).
4. **The drafter's one scratch build printed** `Datasec.Suite.Panel.Teams.Tests  Total: 24`, `Datasec.Suite.Panel.SharePoint.Tests  Total: 37`, `Datasec.Suite.Panel.Mailflow.Tests  Total: 25`, each `Errors: 0, Failed: 0` (MEASURED); BASE's are 22, 33 and 21 (DERIVED: minus the 2, 4 and 4 new cells; 33 and 21 RELAYED from gates B2368 and B2371).
5. **Size (DERIVED):** about 51 heavy jobs (HEAVY), one seat, one gate (Q3), round 1 of 2.

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY** (stale; read the origin). **Your clone: `<project>/.tools/b2374-x158/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`, branch `b2374/x158-panel-page-cells` cut at Step 1. Lane folder `<project>/.tools/b2374-x158` (`<lane>`; absent at drafting, MEASURED `ls -d` of the `.tools/*/clone` folders: the newest is `b2359-x156`). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2374B/seat-tools/` (READ and COPY only). **Port block: none.** The cells are pure render calls: no cell binds a socket (DERIVED from THE NEW CELLS; `lsof -nP -iTCP:47780-47789 -sTCP:LISTEN` printed 0 lines at 01:22, MEASURED).

**You do NOT** open, comment on or merge a pull request; push any ref but `b2374/x158-panel-page-cells`; push to `main`; force-push (no `--force`, no +, no `--force-with-lease`); amend, reset or rebase a PUSHED commit; change a repository or organisation setting; call Jira; write any file of `<repo>` or of any `<project>/.tools/b*/**` but `<lane>`; write `heavy-slots` or a lock folder but through the runner; change ANY path outside THE OWNED PATHS; write any byte of THE NEW CELLS by hand (only `cells_lane.py` writes them; only `mutants_c3.py` edits a product file for a mutant and undoes it); change ANY product file (`src/**`), the landed test files (`TeamsPageTests.cs`, `SharePointPageTests.cs`, `MailflowPageTests.cs`, each `PageScan.cs` and `SkeletonTests.cs`), a csproj or a lock file; add a package, a `ProjectReference` or a project; touch `tests/Datasec.Suite.Panel.Tests/**`, `tests/Datasec.Suite.Panel.OneDrive.Tests/**`, `src/Datasec.Suite.Adapters.Oxpd1/**` and its tests (lane A, seat X157), `src/Datasec.Suite.Server/**` and `tests/Datasec.Suite.Server.Tests/**` (X152 / N7a), `contracts/**`, the slnx, the props, `.github/**`, `build/**`, `packaging/**`, `deploy/**`; connect to any printer, device, tenant or host; read anything under `Source_Documents/`, any key folder, the NAS library, `<project>/4_Credentials/.env` or a sibling project; write the project's records; message a human. **No az, no docker, no ssh** beyond what `git` runs for the origin. **No HTTP to any host**, but `gh api -X GET` under the project `GH_CONFIG_DIR` and `git` clone, fetch and push to the origin. Never delete (quarantine to `<lane>/_quarantine/`). Never type cd. **Every name and handle in the cells is SYNTHETIC; addresses are under `example.test` only.**

model: claude-opus-5-5 (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json` line 17, MEASURED `sed -n 17p`). Why Opus: `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (MEASURED `grep -n`). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE gate, G2** (`fleet/specs/model-routing.md:109`, row G2 "tests-only ... and follow-ups whose mechanism a prior gate already measured", MEASURED `grep -n`), run by Opus because the mechanism sits on a G1 surface (the same row, column O55: "1st if the follow-up's mechanism sits on a G1 surface") (Q3). **Round count: this lane is new (PRIOR WORK); this is round 1 of 2.**

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy). 2. `<project>/CLAUDE.md`. 3. `<project>/1_Project_Definition/CLARIFICATIONS.md`, at least its last six entries whole. 4. The headers of THE TOOLS (`sed -n 1,40p`), and `cells_lane.py` WHOLE. 5. In `<clone>` at BASE, whole: `src/Datasec.Suite.Panel/PanelHtml.cs`, `PanelFrame.cs`; every `.cs` file of `src/Datasec.Suite.Panel/Apps/Teams/`, `Apps/SharePoint/` and `Apps/Mailflow/`; `tests/Datasec.Suite.Panel.Teams.Tests/TeamsPageTests.cs`, `tests/Datasec.Suite.Panel.SharePoint.Tests/SharePointPageTests.cs`, `tests/Datasec.Suite.Panel.Mailflow.Tests/MailflowPageTests.cs`. 6. Every file `cells_lane.py` writes (`<lane>/gate/files/cells/**`), whole, BEFORE Step 3. 7. The three gate verdicts (READ ONLY): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2367_verify/VERDICT.md`, `.../2026-11-30_B2368_verify/VERDICT.md`, `.../2026-11-30_B2371_verify/VERDICT.md`.
**NOT on your list:** any other kit; any other seat's STATUS; any other lane's branch or clone; the NAS library.

## THE AUTHORITY (quoted, never paraphrased)
- **The lane and every default** are the coordinator's: commission B2374 lane B (Purpose above). Priority (RELAYED from the commission): "a working copy before Christmas, as many agents as the code partition allows".
- **The panel module's own rules** (`src/Datasec.Suite.Panel/README.md`, RELAYED from kit B2359): "each page is a pure function of its own view model". `PanelHtml.cs:71` (MEASURED `grep -n`): "A display name over <see cref="DisplayLimit"/> units becomes its first 77 units and three dots"; `PanelHtml.cs:13` `DisplayLimit = 80`; `:19` `Ellipsis = "..."`.
- **Landing rule** (`<project>/CLAUDE.md:82`, MEASURED `grep -n -i squash`): Tuesday lands by SQUASH, pinned to the reviewed head. Seats push a branch only.
- **No invented facts; no tool download** (`<project>/CLAUDE.md`, RELAYED).
- **Every choice inside this lane (D1 to D5, Q1 to Q5) is Tuesday's as coordinator, none the product owner's.**

## THE DECISIONS OF THIS COMMIT (each Tuesday's default; each a Question at the stamp)
- **D1 (Q1): new files, new classes; no landed test line changes.** Each test project gains ONE file with its own class (`TeamsNameCutTests`, `SharePointNameCutTests`, `MailflowFollowUpTests`) and its own two-letter cell prefix (`TN`, `SN`, `MN`), so the landed `TeamsPageTests`, `SharePointPageTests` and `MailflowPageTests` (and their mutant rows of kit B2359) stay byte for byte. Why: the landed classes are not `partial` (MEASURED by reading: `public class TeamsPageTests`), and editing a landed frozen file reopens its gate.
- **D2: one cell per page, one mutant per call site.** A page with two name places (a list entry and the title, or two labels) has one cell asserting both; each place has its own mutant, so a dropped cut at ANY single site turns a named cell red (the gates' gap: B2371 measured each single-site mutant `Failed: 0`).
- **D3: the cut is asserted as the exact markup line**, the name of 200 of one letter shown as its first 77 and `...`, with `DoesNotContain` of 78 of that letter on the whole page. Titles are asserted in both `<title>` and `<h1>` (`PanelFrame.Render` writes the encoded title into both, MEASURED by reading `PanelFrame.cs`). The surrogate-pair rule of `Shorten` is the shell's and is not re-tested here (OUTSIDE THE FRAME (i)).
- **D4 (Q2): the Cc bound is pinned on its own line,** 13 Cc beside 13 To (each line its own `and 3 more`, `Count` of `<span>and 3 more</span>` = 2), 10 Cc (no `more`) and 11 Cc (`and 1 more`). Two mutants break it from each side: the loop bound exempting Cc, and the and-more line skipped for Cc.
- **D5: the message page's footer is pinned in place:** the no-body line, then the footer, then the frame's `<script ` tag, as one contiguous string, and exactly one link to `/panel/apps` and one to `/panel/sign-out`.

## THE OWNED PATHS (closed list, by PROPERTY first; the PARTITION from both sides)
**The property.** In `<clone>`, the diff `BASE..HEAD` (`git diff --name-status --no-renames`) holds exactly 3 rows, every one `A`, every path one of `cells_lane.py`'s MANIFEST paths and every byte equal to its MANIFEST sha256: **`python3 -I '<lane>/gate/cells_lane.py' cells check '<clone>' <BASE>` prints `CHECK cells: PASS (3 files)`** (MEASURED on the drafter's applied scratch copy). No file is modified, deleted or renamed; no project file, lock file or shared file changes.
| Path | A | What |
|---|---|---|
| `tests/Datasec.Suite.Panel.Teams.Tests/TeamsNameCutTests.cs` | A | TN01, TN02 (sha256 `066258be74dd...`) |
| `tests/Datasec.Suite.Panel.SharePoint.Tests/SharePointNameCutTests.cs` | A | SN01 to SN04 (sha256 `89fa8025f9c0...`) |
| `tests/Datasec.Suite.Panel.Mailflow.Tests/MailflowFollowUpTests.cs` | A | MN01 to MN04 (sha256 `73e2fcb94911...`) |

**NOT yours:** every other path, among them the 15 landed files of the three test folders (their blob ids at the predicted BASE are in `<d>/owned_blobs.txt`, 15 rows, MEASURED `git ls-tree -r`; Stamp S2 re-prints them at the real BASE). Outside `<clone>`: `<project>/1_Project_Definition/Briefs/2026-12-01_B2374_X158_*` and `<lane>/**`.

**The partition from both sides** (DERIVED from the paths; RELAYED from commission B2374):
- **Lane A** (seat X157: `src/Datasec.Suite.Adapters.Oxpd1/**`, `tests/Datasec.Suite.Adapters.Oxpd1.Tests/**`): 0 shared paths. **It may run beside you.**
- **X152 / N7a** (`src/Datasec.Suite.Server/**`, `tests/Datasec.Suite.Server.Tests/**`): 0. It may land before or after you.
- **Lanes C and D** write no OXPd code path (records; another repository): 0.
- The shared files (slnx, props, `.github/**`, `build/**`, `contracts/**`, every `src/**` file, the other panel test projects): 0.

## SHARED FILES AND MAIN
- **NO line in:** `Datasec.Suite.slnx` (it already lists the three test projects, `Datasec.Suite.slnx:49`, `:51`, `:52`, MEASURED `grep -n -i Panel`), `Directory.Packages.props`, `Directory.Build.props`, `NuGet.config`, `global.json`, `.gitignore`, the root `README.md`, `.github/**`, `build/**`, `contracts/**`, `packaging/**`, `deploy/**`, any file under `src/`.
- **BASE is `main` as Stamp S2 names it** (PREDICTED: `main` after pull requests 100 and 101). At Step 1, print the blob ids of every file under the three test folders (`git ls-tree -r <BASE> -- tests/Datasec.Suite.Panel.Teams.Tests tests/Datasec.Suite.Panel.SharePoint.Tests tests/Datasec.Suite.Panel.Mailflow.Tests`): **15 rows at the predicted BASE, none of the three MANIFEST paths among them** (`<d>/owned_blobs.txt`, MEASURED); they must equal S2's list, or STOP.
- **Rebase, BEFORE your first push only, and only if `main` moved:** a change since BASE in `src/Datasec.Suite.Panel/**` or `tests/Datasec.Suite.Panel*/**` is a STOP before the rebase (X152's landing touches only `src/Datasec.Suite.Server/**` and `tests/Datasec.Suite.Server.Tests/**` and is NOT such a change: name it and go on). ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY`. After a rebase: Steps 3 and 5 again, `check` against the new BASE, and `hosted3.py` on the new BASE.
- **The CI predicates that judge you** (`.github/workflows/ci.yml`, RELAYED from kit B2359 at `b09ab9ef`; re-print at YOUR BASE): `FLOOR=121`; the test step `dotnet test -c Release --no-build` over the solution; the two `dotnet publish src/Datasec.Suite.Server` lines. **The hosted numbers of `main` `7969ce0a`** (RELAYED from Tuesday s353's `fleet/state/s353/main_7969ce0a/hosted3.out`, last line `HOSTED 7969ce0aff3e6bfcc474c8ffa22a0c05720f206b: PASS`): `total: 3584` on both legs, `skipped: 4` and `skipped: 21`, `GUARD: clean (32 files)` and `(33 files)`, `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (924 files)`. **BASE's numbers are Stamp S2's** (they add pull requests 100 and 101). **Your head's numbers (PREDICTED):** total = S2's total + 10 (the ten new `[Fact]` cells; the drafter's runs printed 24, 37 and 25 against BASE's 22, 33 and 21, DERIVED as above), rules = S2's rules + 3, unit, floor, skipped and the two guard counts unchanged (no assembly, no src file).

## FACTS (re-print each at YOUR BASE)
1. **The origin** (MEASURED `gh api -X GET`, 01:19:59): `commits/main` = `7969ce0aff3e6bfcc474c8ffa22a0c05720f206b` (one parent `8e88a0e5`); open pull requests: 101 (`60c9200c`, `b2358/x153-w1-writer-record`) and 100 (`fd38f501`, `b2359/x156-panel-mailflow-pages`); `matching-refs/heads/b2374` 0 rows.
2. **The call sites this lane pins** (MEASURED `grep -n Shorten` over `src/Datasec.Suite.Panel/Apps/*/*.cs` at `b91be597`, `grep -c` per file: 15 in these three apps, 13 of them pinned here, plus 4 in `Apps/OneDrive/` which are NOT this lane's):
   - Teams: `TeamsListPage.cs:45` (team name); `ChannelsPage.cs:45` (channel name), `:59` (title). (`ChannelScanPage.cs:23`, `:24` are pinned by the landed TM07.)
   - SharePoint: `SitesPage.cs:54` (site); `LibrariesPage.cs:45` (library), `:58` (title); `LibraryFolderPage.cs:59` (item, every kind), `:87` (title); `LibraryScanPage.cs:39` (where the scan goes), `:55` (column label).
   - Mailflow: `MailListPage.cs:68` (`Subject`, used by the inbox line and the message page's title), `:72` (`Sender`, used by the inbox line and the From line); `MailMessagePage.cs:50` (each recipient).
   - The Cc bound: `MailMessagePage.cs:47` (the loop bound) and `:53` (the and-more line), both in `AppendRecipients`, called for To at `:23` and for Cc at `:24`. The footer: `MailMessagePage.cs:35` (`MailListPage.AppendFooter(b);`); `MailListPage.cs:94` (`AppendFooter`).
   - The shell: `PanelHtml.cs:13` (`DisplayLimit = 80`), `:19` (`Ellipsis`), `:74` (`Shorten`); `PanelFrame.cs` writes the title in `<title>` and `<h1>` and the `<script src=` line right after the body.
3. **The landed cells that pin the OLD answers** (MEASURED `git grep -i -c -F` over `tests`, `src`, `build`, `.github` at `b91be597`): `TeamsNameCutTests`, `SharePointNameCutTests`, `MailflowFollowUpTests`, `TN01`, `TN02`, `SN01`, `SN04`, `MN01`, `MN04`, `NameCut`, `FollowUp`: **0 files each** (control `TM07`: 1 file). No landed cell names a class or a label this lane adds; THE NEW CELLS change no product byte, so **no landed cell changes and none may turn red** (a red of one is a STOP).
4. **The cell census** (MEASURED, indented, over the three frozen files): Fact 2, 4 and 4; Theory 0; InlineData 0; column-1 0.
5. **Toolchain by PATH:** `<project>/.tools/dotnet/dotnet` `10.0.404` (MEASURED `--version`; `global.json` pins `10.0.404` with `rollForward` `disable`, MEASURED `cat`). gitleaks `8.30.1` and local CodeQL NOT runnable: RELAYED from kit B2359 FACTS 5. The test framework is xunit.v3 (each test csproj's one `PackageReference`, MEASURED by reading the Teams one).
6. **The machine at drafting** (MEASURED 01:22:59): `LC_ALL=C uptime` load averages `3.79 2.72 3.20`.

## PRIOR WORK (read by the drafter)
| Where | What it gives | Kept or not |
|---|---|---|
| Pull requests 98, 99 and 100 (Teams, SharePoint, Mailflow pages; kit B2359) | the pages and their landed cells and mutant rows | READ only; no file of them changes |
| Gates B2367, B2368, B2371 | the gaps and their measured survivor mutants | as the Purpose |
**PRIOR-WORK CHECK (Step 1):**
- `matching-refs/heads/b2374` must list no `b2374/x158` branch; no pull request from a `b2374/x158` branch.
- `git -C '<clone>' grep -c -F 'NameCutTests' HEAD -- tests` finds nothing, rc 1 (control: `git grep -c -F 'TeamsPageTests' HEAD -- tests` at least 1).
- `git -C '<clone>' ls-tree -r HEAD -- tests/Datasec.Suite.Panel.Mailflow.Tests/MailflowFollowUpTests.cs` prints nothing.

Print the table (`ALREADY-ON-MAIN`, `WORK`) with the line that proves each row.

## THE CODE
**None.** No product file changes. A cell that cannot go green on BASE without a product change is `STOPPED: NEEDS TUESDAY <cell> needs <file>`.

## THE NEW CELLS (FROZEN in `cells_lane.py`'s three files; every expected markup string below was printed green by the drafter's run)
Every name is 200 of ONE letter, so its cut is that letter 77 times and `...`; each cell also asserts that 78 of the letter appear nowhere on the page.
| Cell | Arrangement | Asserts (at least) |
|---|---|---|
| `TeamsNameCutTests.TN01` | the joined teams, one team of 200 `t` | the whole `<li>` line with 77 `t` and `...` |
| `TeamsNameCutTests.TN02` | a team's channels: title 200 `n`, one channel of 200 `c` | the `<li>` line with 77 `c`; `<title>` and `<h1>` with 77 `n` |
| `SharePointNameCutTests.SN01` | the site list, one site of 200 `s` | the whole `<li>` line |
| `SharePointNameCutTests.SN02` | a site's libraries: title 200 `n`, one library of 200 `l` | the `<li>` line; `<title>` and `<h1>` |
| `SharePointNameCutTests.SN03` | a library's root: title 200 `n`; a folder (`d`), a file (`f`) and an other item (`o`) of 200 each | each kind's whole `<li>` line; `<title>` and `<h1>` |
| `SharePointNameCutTests.SN04` | the scan page: folder name 200 `n`, one text column of 200 `c` | the "saved in" line; the column's label line with its empty field |
| `MailflowFollowUpTests.MN01` | the inbox, one read message: sender 200 `f`, subject 200 `s` | the whole `<li>` line (subject, sender, the UTC time, no marks) |
| `MailflowFollowUpTests.MN02` | a message page: sender `f`, one To `t`, one Cc `c`, subject `s`, 200 each | the From, To and Cc lines as one string; `<title>` and `<h1>` with 77 `s` |
| `MailflowFollowUpTests.MN03` | 13 To and 13 Cc; 10 Cc; 11 Cc | 10 Cc spans and `<span>c9</span> <span>and 3 more</span></p>`; no `c10`; 2 `and 3 more`; 10 Cc with no `more`; 11 Cc `and 1 more` |
| `MailflowFollowUpTests.MN04` | a message page | the no-body line, the footer and `<script ` as one string; one `/panel/apps` link, one `/panel/sign-out` link |

**Counts (MEASURED, the drafter's scratch run, `<d>/logs/run-*.log`):** `Datasec.Suite.Panel.Teams.Tests  Total: 24, Errors: 0, Failed: 0`; `Datasec.Suite.Panel.SharePoint.Tests  Total: 37, Errors: 0, Failed: 0`; `Datasec.Suite.Panel.Mailflow.Tests  Total: 25, Errors: 0, Failed: 0`. Write `<lane>/scratch/cells.txt` at Step 3 (indented `[Fact`, `[Theory`, `[InlineData` per test file, BASE's and yours; column-1 0).

## THE MUTANTS (FROZEN: `<lane>/gate/rows_cells.json`, sha256 in THE TOOLS; never edited, never copied into `<clone>`)
Three suites (`tm`, `sp`, `mf`: each the landed suite of kit B2359's rows file with the new labels added to its `cells`; projects and executables unchanged). Each row is ONE edit of a product file whose OLD text occurs once in its file (MEASURED: `mutants_c3.py apply` accepted all 16 on the drafter's applied copy and `undo` printed `equal True` 16 times, `<d>/logs/apply_undo.out`). `mutants_c3.py <rows> --list` prints last `LIST: 16 mutants, 3 suites, 47 cells` (MEASURED).
| Name | Site | Expected red (at least) | Measured survivor in the gate | Drafter's red |
|---|---|---|---|---|
| `mTeamNameUncut` | `TeamsListPage.cs:45` | TN01 | B2367 F1 (DERIVED by that gate) | DERIVED, NOT RUN |
| `mChannelNameUncut` | `ChannelsPage.cs:45` | TN02 | B2367 F1 (DERIVED by that gate) | DERIVED, NOT RUN |
| `mChannelsTitleUncut` | `ChannelsPage.cs:59` | TN02 | B2367 F1 (DERIVED by that gate) | DERIVED, NOT RUN |
| `mSiteNameUncut` | `SitesPage.cs:54` | SN01 | B2368 `gShortenDroppedEverywhere` (MEASURED by that gate, all 7 at once) | DERIVED, NOT RUN |
| `mLibraryNameUncut` | `LibrariesPage.cs:45` | SN02 | same | DERIVED, NOT RUN |
| `mLibrariesTitleUncut` | `LibrariesPage.cs:58` | SN02 | same | DERIVED, NOT RUN |
| `mItemNameUncut` | `LibraryFolderPage.cs:59` | SN03 | same | DERIVED, NOT RUN |
| `mFolderTitleUncut` | `LibraryFolderPage.cs:87` | SN03 | same | DERIVED, NOT RUN |
| `mScanFolderNameUncut` | `LibraryScanPage.cs:39` | SN04 | same | DERIVED, NOT RUN |
| `mColumnNameUncut` | `LibraryScanPage.cs:55` | SN04 | same | DERIVED, NOT RUN |
| `mSubjectUncut` | `MailListPage.cs:68` | MN01, MN02 | B2371 `gShortenSubject` (MEASURED) | DERIVED, NOT RUN |
| `mSenderUncut` | `MailListPage.cs:72` | MN01, MN02 | B2371 `gShortenSender` (MEASURED) | DERIVED, NOT RUN |
| `mRecipientUncut` | `MailMessagePage.cs:50` | MN02 | B2371 `gShortenRecipients` (MEASURED) | DERIVED, NOT RUN |
| `mCcUnbounded` | `MailMessagePage.cs:47` (the bound exempts Cc) | MN03 | B2371 `gCcUnbounded` (MEASURED) | DERIVED, NOT RUN |
| `mCcMoreDropped` | `MailMessagePage.cs:53` (no and-more line for Cc) | MN03 | B2371 `gCcUnbounded` (its `:53` half, MEASURED) | DERIVED, NOT RUN |
| `mMessageFooterDropped` | `MailMessagePage.cs:35` | MN04 | B2371 `gMessageFooterDropped` (MEASURED) | DERIVED, NOT RUN |

**The run's last line must read `MUTANTS: 16 of 16 MATCH, 16 of 16 undone equal`** (PREDICTED; no mutant of this rows file has been built by anyone). Why each red is DERIVED: every expected cell asserts the cut markup (`77 letters + "..."`) or the bound or footer line at exactly the site the row edits, and asserts the absence of 78 of the letter; the edit removes exactly that. **A mutant that does not MATCH is `STOPPED: NEEDS TUESDAY <name> <reds>`;** you change no row and no cell.

## THE REQUIRED SECTION: what is each property handed that is NOT the tested shape?
**The properties:**
- (P1) each of the 13 `Shorten` call sites of FACTS 2 not pinned by TM07 has a cell that is red when that site alone loses its cut;
- (P2) the Cc line is bounded by its own cell (10 shown, the rest counted), independent of the To line;
- (P3) the message page's footer is asserted in place;
- (P4) the new cells are green on BASE and change no product byte;
- (P5) no landed cell changes or turns red, and no file outside THE OWNED PATHS changes.

**At least these shapes;** any other you meet: name it in STATUS with its cell or a named limit; add no cell.
**OUTSIDE THE FRAME (name each in STATUS BY READING, or UNMEASURED; no new cell):**
- (i) the cut at a surrogate pair (`PanelHtml.cs:83`, the shell's rule; `Datasec.Suite.Panel.Tests` is its home);
- (ii) the 80/81 edge of `DisplayLimit` on these pages (the shell's constant; a mutant of it is outside every suite prefix here);
- (iii) the OneDrive pages' four `Shorten` sites (`Apps/OneDrive/`, not named by the three gates);
- (iv) how the panel browser draws a cut name (UNMEASURED);
- (v) a name that is long only after encoding (200 quotes: the landed TM08, SP10 and MF09 weigh it against the budget).

**Platform:** no cell returns early on any platform. **ONE hosted leg red alone is `STOPPED: NEEDS TUESDAY <leg> red alone on <cell>`.**

## THE CONTROLS
- **Green on BASE (Step 3):** the three test executables `Total: 24`, `Total: 37`, `Total: 25`, each `Failed: 0` (MEASURED by the drafter); the whole solution `failed: 0` (PREDICTED). A compile error or a red new cell on BASE is `STOPPED: NEEDS TUESDAY <cell> <message>` (the drafter's run was green, so a red points at the setting: say what differs).
- **Red under the mutants (Step 4):** each new cell red under its rows (THE MUTANTS). This is the lane's red proof: the new cells are written against code that already behaves, so no red-first build exists.
- **A red of a landed cell is a STOP.**
- **Selectors: NONE.** Every run is the whole solution or a test executable whole (`'<clone>/tests/Datasec.Suite.Panel.<App>.Tests/bin/Release/net10.0/Datasec.Suite.Panel.<App>.Tests' -noColor`, through `heavy.py`, its `Total:` line printed). **A `Total:` of 0, or none, is a STOP.**

## THE TOOLS (`<src>`: copy, check, run unchanged)
`<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2374B/seat-tools/`. Five programs were copied by the drafter from kit B2359's tools (`fleet/state/s351/d2359/seat-tools/`, `cp -n`; the same five sha256 as kit B2359 lists); `cells_lane.py` (kit B2359's `panel_lane.py` below its first paragraph, but for its MANIFEST, its app name and its usage name: `diff` MEASURED), its `files/` folder and `rows_cells.json` are the drafter's. Their sha256 (MEASURED `shasum -a 256`; a difference is a STOP):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
9f5a12badc8abbe3cbce00085b6601bce60711872eeef5d878df35e6f0a5c3b8  cells_lane.py
dc0d11fd1468faffbce7d0db8ef0e392b3317d0086f53ab4972b2efc441187ce  rows_cells.json
HEAVY-SHA (Stamp S8)                                               heavy.py
```
**`cells_lane.py --self` must print last `SELF: 3 of 3 equal`** (MEASURED): it hashes every frozen file of `files/` against the MANIFEST inside it, so its own sha256 pins every byte you apply. **Each tool's real-input path, as the drafter RAN it (MEASURED):**
- `cells_lane.py cells apply ... --dry-run` printed `DRY-RUN cells: 3 would be added`; the apply printed `APPLIED cells: 3 added, 0 same, 3 in the manifest`; `check` printed `CHECK cells: PASS (3 files)`, before and after the 16 applies and undoes.
- Its controls FIRED: a planted line in the landed `TeamsPageTests.cs` printed `CHECK cells: FAIL 1` (then `git checkout` of that file, and `PASS` again); one byte appended to a copy of a frozen file printed `SELF: 2 of 3 equal`.
- `mutants_c3.py`: `--list`, `apply` and `undo` RAN on real input (16 applies, 16 `undone: ... equal True`); its `run` verb was NOT run by the drafter, and RAN on real input in seat X137's lane (RELAYED from kit B2359's THE TOOLS).
- `words.py --control` printed `CONTROL FIRED: 13 of 13` (MEASURED); `words.py` over the 3 frozen files and the frozen commit message printed `WORDS: clean (4 files)` (MEASURED).
- `hosted3.py`, `clone.py` and `run_step.py`: NEVER RUN by this drafter; each ran in kit B2359's lanes (RELAYED: gates B2367, B2368 and B2371 read their seats' `HOSTED ...: PASS` lines).

## THE WORK
0. **Step 0 and STATUS-NOW** into `<project>/1_Project_Definition/Briefs/2026-12-01_B2374_X158_STATUS.md`.
   - FIRST line `PROGRESS B2374-X158: PENDING`, written within your first 5 minutes.
   - **The REFUSE checks come FIRST.**
   - Copy the kit into `Briefs/` as `2026-12-01_B2374_X158_oxpd2-panel-page-cells.md` (`cp -n`, `cmp`, sha256, 0 unfilled slots).
   - Print `date`, `LC_ALL=C uptime` and `df -g`.
   - **Target READY = Step 0 + 240 minutes; the branch push by Step 0 + 210, or STOP; HARD STOP = Stamp S7.**
   - The LAST line is a `WORKING:` line, updated after each step. STATUS is built whole and `os.replace`d.
1. **PRIOR-WORK CHECK, then setup** (kit B2259 Step 1's form, with these names):
   - `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`. Then `cp -Rc '<src>' '<lane>/gate'`, and the eight sha256 values of THE TOOLS (with S8's): STOP unless all are equal. `cells_lane.py --self`: `SELF: 3 of 3 equal`, or STOP.
   - `words.py --control`: its last line must start `CONTROL FIRED: 13 of 13`.
   - The toolchain (FACTS 5). `gh api -X GET repos/datasecau/OXPd_2 --jq .private` must print `true`.
   - `clone.py '<clone>' seat`: three `equals the checkout's: True`. `rev-parse HEAD` must equal S2. `status --porcelain` 0 lines.
   - **The three test folders' blob ids must equal S2's list (15 rows, no MANIFEST path), or STOP.**
   - `switch -c b2374/x158-panel-page-cells`.
   - **BASE's hosted run:** `hosted3.py` with S2's numbers; its last line must be `HOSTED <BASE>: PASS`, or STOP.
   - **BASE's local runs (HEAVY):** the locked restore with `CI=true` (rc 0, then 0 porcelain lines); the build (`0 Warning(s)`, `0 Error(s)`); the three test executables whole: `Total: 22`, `Total: 33`, `Total: 21` (DERIVED for 22; RELAYED from gates B2368 and B2371 for 33 and 21).
   - Write `predictions.txt` (sha256 printed) BEFORE any change: `CHECK cells: PASS (3 files)`; `Total: 24`, `Total: 37`, `Total: 25`, each `Failed: 0`; `failed: 0`; `16 of 16` MATCH; `RULES: clean (<S2 rules + 3> files)`; `HOSTED <sha40>: PASS`.
2. **READ WHAT YOU BUILD ON** (READ WHOLE items 5 to 7). Write `<lane>/scratch/reading.md`: each FACTS-2 pointer at YOUR BASE by `grep -n -F` (a pointer not found is a STOP; a moved line is followed and named); each mutant row's OLD text by `grep -c -F` in its file (must be 1); the `ci.yml` restore, test, publish and `FLOOR=` lines. **If the source differs from this kit, follow the source and say so under DEVIATIONS.**
3. **GREEN ON BASE.**
   - `cells_lane.py cells apply '<clone>' --dry-run`: last line `DRY-RUN cells: 3 would be added`.
   - `cells_lane.py cells apply '<clone>'`: last line `APPLIED cells: 3 added, 0 same, 3 in the manifest`.
   - `git diff --stat` prints nothing (no tracked file changed) and `git status --porcelain` lists exactly the 3 MANIFEST paths as `??`.
   - HEAVY build (`0 Warning(s)`, `0 Error(s)`). The three executables whole: `Total: 24`, `Total: 37`, `Total: 25`, each `Failed: 0`. The whole solution `failed: 0` with `TIMEOUT=1800` (a hang in `Server.Tests` is X152's subject: `STOPPED: NEEDS TUESDAY Server.Tests hang <cell>`, never a re-run).
   - Write `cells.txt`.
4. **RED UNDER THE MUTANTS:**
   - Print the sha256 of `<lane>/gate/rows_cells.json` into STATUS and `predictions.txt` (it must equal THE TOOLS').
   - `mutants_c3.py '<lane>/gate/rows_cells.json' --list`: last line `LIST: 16 mutants, 3 suites, 47 cells`, or STOP.
   - One `run` call (`mutants_c3.py '<lane>/gate/rows_cells.json' '<clone>' '<lane>/keep' run '<lane>' 'B2374 seat X158'`). Its last line must read `MUTANTS: 16 of 16 MATCH, 16 of 16 undone equal`.
   - Then `cells_lane.py cells check '<clone>' <BASE>`: `CHECK cells: PASS (3 files)`; `git diff --stat` prints nothing; the build and the three executables once more, `Failed: 0`.
5. **THE CHAIN as the runner runs it** (kit B2259 Step 5's form):
   - `git add` of exactly the 3 MANIFEST paths (by name, never `-A`); `git diff --cached --name-status <BASE>` prints 3 `A` rows.
   - The locked `--force` restore with `CI=true`, every lock file equal to its hash at BASE (`git diff --stat -- '*.json'` prints nothing).
   - Build; the whole solution `failed: 0`; the two `dotnet publish` lines of `ci.yml` into `<lane>/out/{linux,windows}`.
   - `release_guard.py` on each; print both `GUARD:` lines and the file list's difference against a publish of BASE: **no difference** (DERIVED: no src file changes); any difference is a STOP.
   - `unittest discover -s build/tests` (`Ran <S2's unit> tests`, `OK`).
   - `repo_rules.py` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'`: `RULES: clean (<S2's rules + 3> files)`.
6. **CHECKS before the commit:**
   - (1) `cells_lane.py cells check '<clone>' <BASE>`: `CHECK cells: PASS (3 files)` (re-fire one control: `cells_lane.py cells check-range '<clone>' <BASE> <BASE>` must print `CHECK cells: FAIL 3`, every MANIFEST path missing).
   - (2) every cell label of THE NEW CELLS by `grep -n -F` in its file (a label not found is a STOP).
   - (3) `words.py` over the 3 added files and the commit message: `WORDS: clean (4 files)`.
   - (4) B-number (`B2[0-9]{3}`) and three-digit seat id (`X1[0-9]{2}`) counts 0 over the added files and the commit message, underscore-aware; controls `_B2374_` and `_X158_` FIRE.
   - Then the scanner (gitleaks, kit B2259 Step 6 (b)) and `CodeQL local: NOT RUN`.
7. **Commit, push by sha, the hosted run** (kit B2259 Step 7, its names changed):
   - ONE commit with EXACTLY this message (written to `<lane>/scratch/message.txt` by a `python3 -I` script, then `git commit -F`; MEASURED `words.py` clean; subject 164 characters, MEASURED `wc -c`):
     ```
OXPd panel: cells for the name cut at each place the Teams, SharePoint and Mailflow pages show a name, for the Cc line's own bound and for the message page's footer

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
     ```
   - `git log --format='%h %ae | %ce'` shows ONE row whose two addresses equal the clone's `user.email` (compared in-process).
   - The neutral scan; `merge-base --is-ancestor origin/main HEAD` rc 0.
   - Push by sha to `refs/heads/b2374/x158-panel-page-cells` (no force). Read back by `gh api -X GET`: `ahead_by` 1, `behind_by` 0.
   - `hosted3.py <sha40> ... --wait` with S2's numbers moved by this lane (`--total <S2 + 10>`, `--rules <S2 + 3>`, the rest S2's), last line `HOSTED <sha40>: PASS`. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.**
8. **CONTEXT BAND AND HANDOVER** (kit B2259 Step 8): at about 70%, start no new step. At about 75%, stop at a safe boundary and write `<project>/1_Project_Definition/Briefs/2026-12-01_B2374_X158_HANDOVER.md`, last line `HANDOVER B2374-X158: next <step> | done <steps>`.
9. **STATUS sections:** Step 0 | Toolchain | BLUF | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS | PREDICTIONS | THE READING | GREEN ON BASE | THE NEW CELLS (every label by `grep -n`) | THE MUTANTS | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish is EXACTLY one of:** `READY B2374-X158: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2374-X158: next <step> | done <steps>`.

## CHAIN INPUTS
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S2 to S8 | Tuesday's stamp |
| 1 | `<src>` (six programs, `files/`, the rows file, `heavy.py`); the origin; BASE's push run; S2's blob list | the drafter's scratch; Tuesday (S8); GitHub |
| 2 | the files at BASE; the frozen files in `<lane>/gate/files/cells/`; the three verdicts | Step 1's clone and copy; the briefs folder |
| 3 | the clone restored and built; `cells_lane.py` | Step 1 |
| 4 | the green tree; `mutants_c3.py` and the rows file | Steps 3, 1 |
| 5 | the green tree, mutants undone | Step 4 |
| 6 | the staged tree; `words.py`; the message | Steps 5, 1, this kit |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Steps 6, 1 |

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- Panel follow-up cells: cells for the display-name cut at each place the Teams, SharePoint and Mailflow pages show a name (thirteen places not pinned before), for the Mailflow Cc line's own bound and for the Mailflow message page's footer. No product file changed. These close the three test gaps found when the Teams, SharePoint and Mailflow pages were checked before landing.
- **Still open, not this lane's:** the OneDrive pages' four name places (OUTSIDE THE FRAME (iii)); the host lane's handle table and the server-side check of the posted handles (gates B2367 F2, F3; B2371 finding 4); the README wording of the SharePoint folder (gate B2368 finding 3); the module README's "Not built" lines (the shell line).

## FOR TUESDAY
- **THE GATE BRIEF** (G2 by Opus, round 1 of 2; Tuesday commissions it): read `<BASE>..<head>` whole (3 added test files), the rows file and each mutant's reds, and `cells_lane.py check`'s line. Ask:
  - whether each of the 13 call sites has a cell that is red when it alone loses its cut (the mutant run's 13 name rows);
  - whether MN03 is red when the Cc line alone loses its bound or its and-more line, while the To line keeps its own;
  - whether MN04 pins the footer in place;
  - whether any product file, landed test line, csproj or lock file changed;
  - whether a cell could pass with the cut gone (a `Contains` that a 200-letter name also satisfies).

  Plus the hosted run on both legs. CodeQL: the pull request's own run.
- **Landing order:** no shared path with lane A or X152; lands alone, in any order after BASE.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is created)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` must print 0 (control: `STAMPED` counts at least 1). The last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- S8 names no sha256, or `<src>/heavy.py` does not hash to it. `<src>/cells_lane.py` or `<src>/rows_cells.json` does not hash to THE TOOLS'.
- Stamp S2 does not name a `main` sha40, or S2's `main` does not hold `src/Datasec.Suite.Panel/Apps/Mailflow/MailMessagePage.cs` (pull request 100 not landed).
- **Any pane whose name holds `OXPd2` but yours and those S3 allows.** Also more than ONE `Datasec/OXPd2-X158` pane.
- The origin's `main` is not S2 at Step 1, or a branch named `b2374/x158*` exists, or a MANIFEST path exists at `main`.
- `.private` or `.permissions.push` does not print `true`, or `gh auth status` is not logged in.
- dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing; the deploy key, `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB is free.
- **`heavy-slots` holds anything but `2` and a line feed** (absent is NOT a refuse).
- **Load, a held slot or a moved `main` after the clone is NOT a refuse.**

## HEAVY
Kit B2259's HEAVY section applies **token for token** (RELAYED; read it there: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md`, section `## HEAVY` at line 244, MEASURED `sed -n 244p`), with its names changed to `<lane>` and `'B2374 seat X158'`, and ONE change: **this lane has NO unlocked restore; every restore carries `CI=true`** (no lock file changes). In short:
- every heavy job goes through `<lane>/gate/heavy.py`, in the foreground, ONE at a time, under runner v3 (S8);
- `ORPHAN` lines are ended by pid only;
- allow 30 minutes of waits a job and about 150 in all (about 51 jobs, DERIVED: Step 1 5, Step 3 5, Step 4 32 + 4, Step 5 5);
- one simple command per shell call;
- a long run (the whole solution, the mutants, `hosted3.py --wait`) is ONE background call.

## STANDING LINES
**PRIOR-WORK CHECK** (a READY without `## PRIOR WORK` is returned unread). **No message to any human. No Jira call. No person signed in anywhere: every name in a cell is synthetic.** Never skip a failure. **Never delete** (MOVE to `_quarantine`). Not run = NOT RUN. **Source beats this kit for pointers and counts; a FROZEN byte, a cell's assertion or a mutant row is never changed by you.** **No invented fact:** every statement about HP's device, Microsoft Graph, .NET or the browser carries its source or UNMEASURED. Shell: no cd; absolute single-quoted paths; `git -C ... --no-optional-locks` for reads; `/usr/bin/grep -i` with a positive control per count; underscore-aware name scans; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. Git identity: the clone's own; never `git -c user.name/user.email`, never `GIT_AUTHOR_*`/`GIT_COMMITTER_*`. Landing is Tuesday's. **NOTHING is deployed, released or sent. No Azure, no spend, no printer, no tenant.**

## HOLDS
- No path outside the property. No file modified, deleted or renamed. No landed test line changed. No product file changed.
- **No package. No `ProjectReference`. No line in the slnx, `.gitignore` or `ci.yml`. No file under `build/**`, `contracts/**`, `deploy/**` or `packaging/**`, or in any folder named in "You do NOT". No `InternalsVisibleTo` added. No change to `FLOOR`.**
- No test `Timeout`, retry, platform condition or environment switch. No socket. No reflection.
- A mutant is never committed. The rows file never sits inside `<clone>`.
- No download, `sudo`, `brew` or `apt-get`. **No test selector.** No git identity override.
- No real or real-looking address, id, name or token (addresses under `example.test` only).
- No read of `Source_Documents/`, `4_Credentials/` beyond `GH_CONFIG_DIR`, a key folder or the NAS library.
- STATUS and a HANDOVER are built whole, written to a temp file beside the target, then `os.replace`d (encode the ADDED bytes; `cmp` the prefix).
- No az, docker or ssh of your own.
- **No repository text that names who decided anything. No customer-facing word.**

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1: new files and classes (D1).** Default: yes. Alternative: append the cells to the landed `*PageTests.cs` files. Cost: three landed frozen files change (their sha256 in kit B2359's `panel_lane.py` and the gates' FROZEN 9-of-9 checks no longer hold for main), and the landed mutant rows' MATCH sets would need re-reading.
- **Q2: the Cc bound from both sides (D4).** Default: two mutants (the loop and the and-more line). Alternative: one (the gate's `gCcUnbounded` as one row). Cost: none either way; two rows say which half broke.
- **Q3: the gate.** Default: ONE G2 gate by Opus (tests-only, on a G1 surface). Alternative: no gate (G3). Cost: the mutant run is the only check of the cells' strength.
- **Q4: scope.** Default: the 13 named sites of the three apps only; the OneDrive pages' 4 sites stay out (no gate named them). Alternative: add OneDrive cells (a fourth file in `tests/Datasec.Suite.Panel.OneDrive.Tests/`). Cost: a re-draft; that project's landed cells read first.
- **Q5: names and window.**
  - Default: `X158`, `b2374-x158`, `b2374/x158-panel-page-cells`, pane `Datasec/OXPd2-X158`.
  - READY at Step 0 + 240, push by Step 0 + 210, one gate round 1 of 2, Opus. It may run beside lane A (X157) and X152 (no shared path; they share the two heavy slots).

## NOT DECIDED BY THIS KIT (for Tuesday)
1. Whether the OneDrive pages get the same cells (Q4).
2. The host lane (routes, handle table, server-side check of posted handles) and the shell line (launcher tiles, module README).

## Stamp
The unstamped copy of this kit reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 01:35 AEDT Tue 1 Dec 2026 by Tuesday s353. Read whole by Tuesday with the Read tool (313 lines) with its drafter report; stamp_check 68 claims, 68 measured; THE TOOLS sha256 re-printed equal; cells_lane.py --self printed SELF: 3 of 3 equal; heavy.py placed (S8).
- (S2) BASE (the origin's `main` sha40 at the stamp, after pull requests 100 and 101; its hosted numbers for Step 1 (`--total`, `--rules`, skipped, `--unit`, `--floor`, guards; RELAYED for `7969ce0a`: 3584, 924, 4, 21, 121, 121, 32, 33); the blob ids of the three test folders at BASE (15 at the predicted BASE, `<d>/owned_blobs.txt`); open pull requests; `matching-refs/heads/b2374`; the FACTS-2 pointers and each mutant OLD text count re-printed at BASE): origin main dc916df63fe63fe17111b114b2e898d330f799cb (pull request 101's squash, parent 80eed6cd = pull request 100's), read by gh api in the command printed 01:34:52. Its hosted numbers, by Tuesday's hosted3.py run (fleet/state/s353/main_dc916df6/hosted3.out, last lines 'HOSTED dc916df6...: PASS', 'hosted rc=0'): --total 3640, --rules 935, --skipped-linux 4, --skipped-windows 21, --unit 121, --floor 121, --guard-linux 32, --guard-windows 33. Open pull requests: 102 only. matching-refs heads/b2374: 0. The three test folders' blob ids at dc916df6 EQUAL fleet/state/s353/d2374B/owned_blobs.txt: 15 of 15 path and blob equal, none only on one side, no MANIFEST path among them (a program over the recursive tree, truncated false). Pull request 101 touched only Adapters.Oxpd1 paths, so the panel source the FACTS-2 pointers and mutant OLD texts were measured on (the drafter's b91be597 = 7969ce0a plus pull request 100's files) is dc916df6's panel tree. Head predictions: --total 3650 (3640 + 10), --rules 938 (935 + 3), the rest equal to BASE's.
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes and which may run beside this one; `<lane>` absent; the slot folders; `heavy-slots`): Live panes named OXPd2: 0 (tmux list-panes, command printed 01:35:08). X157 and X158 are stamped together and MAY run beside each other (owned paths disjoint: Adapters.Oxpd1 vs the three panel test folders) and beside the two NexusAI seats Datasec/NexusAI-N202 (%930) and Datasec/NexusAI-R367 (%934), another repository. No b2374 lane folder under .tools (zsh: no matches found); no wave1-heavy.lock.d folder; heavy-slots holds '2' and a line feed (od -c). Open pull requests: 102 only (b2356/x152-n7a-panel-routes, Server paths, BLOCKED by a CodeQL alert and NOT landing during your run; a replacement PR from lane X160 may open later, Server paths only).
- (S4) Q-ANSWERS (Q1 to Q5): Q1: new files and classes (D1). Q2: two Cc mutants (D4). Q3: ONE G2 gate by Opus. Q4: the OneDrive pages' four sites stay out of this lane; Tuesday owes them as a later cells lane. Q5: the default names and window.
- (S5) LAUNCH WINDOW (until; load1; live seats beside; waiters): Now, through launch_when_cool.sh, after X157's waiter. load1 5.04 at the command printed 01:35:08. Live beside: X157 (lane A) and the two NexusAI seats.
- (S6) PORT BLOCK AND MODEL RECEIPT (no port: pure render calls; level opus; both variables inside the quotes): No port of its own. Level opus, CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude inside the quotes. model: claude-opus-5-5 -- OXPd CLAUDE.md:7 (every agent on the newest Opus) -- P1 OXPd -- weekly gauge 87% (statusline read in this session).
- (S7) HARD STOP (absolute latest start; READY = Step 0 + 240; push by Step 0 + 210; hard stop Step 0 + 270): Latest start 02:45 AEDT Tue 1 Dec 2026; READY = Step 0 + 240 minutes; push by Step 0 + 210; hard stop Step 0 + 270.
- (S8) HEAVY-SHA (the sha256 of `<src>/heavy.py` as Tuesday places it; runner v3 `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28`, RELAYED from kit B2359 S8): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 (Tuesday copied heavy.py from fleet/state/s351/d2358/seat-tools by cp -n into <src>; shasum -a 256 of the placed file prints this value)

**Launch (Tuesday), after the Stamp, with no OXPd pane live but those S3 names, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X158 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2374B_SEAT-X158_oxpd2-panel-page-cells.md'"`. **"Launched" means BOTH, within 5 minutes of the waiter's exit: the pane `Datasec/OXPd2-X158` shows the seat's statusline, AND `<project>/1_Project_Definition/Briefs/2026-12-01_B2374_X158_STATUS.md` exists.** No az. Nothing deploys. **Your commission is THIS file (read-only);** Step 0 copies it unchanged into `1_Project_Definition/Briefs/`.

READ-WHOLE-BY-TUESDAY: DONE 01:35 AEDT Tue 1 Dec 2026 (Tuesday s353, Read tool, 313 lines, every line printed)
