From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is lane B of commission B2388 (the wave after X161: the OneDrive pages' name-cut cells and the Agents library's two wording lines); lane A (N7b on the new main, seat X162), lane C (records, seat R370) and lane D (the next app lanes, seats X164, X165) are NOT yours.** Every file, folder and branch of yours carries `X163`, `x163` or `b2388-x163`; any `.tools/b*` folder, branch, STATUS or `owner.txt` without it is NOT yours: read it as a claim only, never write it, never break its lock. Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit); **DERIVED** = source reading or arithmetic, not run; **RELAYED** = read in another record; **UNMEASURED** = nobody has; **PREDICTED** = a number this kit expects your run to print, never run by anyone in your setting. Drafted 2026-12-01 by a read-only drafter (Sonnet) for Tuesday s354 (commission B2388, lane B); the drafter's last `date` before writing printed `Tue  1 Dec 2026 18:13:12 AEDT`. **A TEST-AND-DOC lane: one commit on a NEW branch `b2388/x163-onedrive-cuts-agents-wording` cut from `main` (BASE, Stamp S2): ONE new test file (4 cells) in `tests/Datasec.Suite.Panel.OneDrive.Tests/` and two text edits in `src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/` (one XML comment, one README paragraph). No code statement of any `src/` file changes.** **BASE is PREDICTED:** `main` `21764321695af27d50539d0b32dceed20dce7e28` (PR 106 squash, one parent `7c4dede5`), read by `gh api -X GET commits/main` at drafting (MEASURED, the drafter's own command; open pull requests 0); Stamp S2 re-prints it.

## BLUF
1. **Four new cells in one new file, `OneDriveNameCutTests` ON01 to ON04 (each a `[Fact]`), no product statement changed.** They pin the display-name cut (77 characters and three dots) at the OneDrive pages' own four `Shorten` sites: the folder page's title (`BrowsePage.cs:77`), each entry's label (`:100`), the print page's file name (`PrintPage.cs:32`), the scan page's folder name (`ScanPage.cs:19`).
2. **Correction of the gate's premise (MEASURED by the drafter): the entry-label site `BrowsePage.cs:100` already has ONE cell, the landed `O08_a_long_entry_name_is_shortened`** (an `Other` entry of 200 `n`, `OneDrivePageTests.cs:137`), so the gate's "no cut cell" is true of three sites and half true of the fourth: O08 pins the label for ONE kind, ON02 pins it for all four kinds in their own markup. The mutant row for `:100` therefore expects O08 and ON02 both red.
3. **Two frozen text edits close gate B2381's F2:** the two Agents-library texts that said the device presents the network credential as HTTP Basic now say HP's security model overview says so (cited, RELAYED) and that no device has shown it (UNMEASURED). **The cited source is real and says it** (MEASURED: its `### HTTP Authentication` section, lines 187 to 191, holds "optional network credentials to be used by the device in the HTTP basic authentication header when it accesses the endpoint"), so the edit is a cite-and-mark, not a retreat from a claim HP never made.
4. **Four frozen mutants** (one `Shorten` wrapper deleted each) and the one-command tools of kits B2374B (`mutants_c3.py`, `hosted3.py`, `words.py`, `clone.py`, `run_step.py`, byte for byte) plus `onedrive_lane.py` (kit B2374B's `cells_lane.py`'s shape with an `M` status for the two text files).
5. **Predicted hosted head:** total 3771 (main's 3767 + 4), rules 949 (948 + 1 new tracked file), everything else equal to BASE's (DERIVED; the drafter ran no build, see NOT RUN).

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY** (stale; read the origin). **Your clone: `<project>/.tools/b2388-x163/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`, branch `b2388/x163-onedrive-cuts-agents-wording` cut at Step 1. Lane folder `<project>/.tools/b2388-x163` (`<lane>`; absent at drafting: `ls -d '<project>/.tools/'*x163*` printed no match, MEASURED; the newest `.tools/b*` folders are `b2377-x160`, `b2383-x161`). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2388B/seat-tools/` (READ and COPY only). **Port block: none.** The cells are pure render calls: no cell binds a socket (DERIVED from THE NEW CELLS).

**You do NOT** open, comment on or merge a pull request; push any ref but `b2388/x163-onedrive-cuts-agents-wording`; push to `main`; force-push (no `--force`, no +, no `--force-with-lease`); amend, reset or rebase a PUSHED commit; change a repository or organisation setting; call Jira; write any file of `<repo>` or of any `<project>/.tools/b*/**` but `<lane>`; write `heavy-slots` or a lock folder but through the runner; change ANY path outside THE OWNED PATHS; write any byte of the three frozen files by hand (only `onedrive_lane.py` writes them; only `mutants_c3.py` edits a product file for a mutant and undoes it); change a landed test file (`OneDrivePageTests.cs`, `PageScan.cs`, `SkeletonTests.cs`), a csproj or a lock file; add a package, a `ProjectReference` or a project; touch `src/Datasec.Suite.Server/**` and `tests/Datasec.Suite.Server.Tests/**` (lane A, seat X162), `tests/Datasec.Suite.Panel.Tests/**`, any other `src/Datasec.Suite.Panel/**` file, any other file of `src/Datasec.Suite.Adapters.Oxpd1.Agents/**` (among them `IssuedOxpd1CallbackCredential.cs`: Q4), `contracts/**`, the slnx, the props, `.github/**`, `build/**`, `packaging/**`, `deploy/**`; connect to any printer, device, tenant or host; read anything under `Source_Documents/`, any key folder, the NAS library, `<project>/4_Credentials/.env` or a sibling project; write the project's records; message a human. **No az, no docker, no ssh** beyond what `git` runs for the origin. **No HTTP to any host**, but `gh api -X GET` under the project `GH_CONFIG_DIR` and `git` clone, fetch and push to the origin. Never delete (quarantine to `<lane>/_quarantine/`). Never type cd. **Every name and handle in the cells is SYNTHETIC.**

model: **claude-opus-5-5** (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json` line 17, MEASURED `sed -n 17p`; the Sonnet id is `claude-sonnet-5-5` at line 23). Why Opus: `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (MEASURED `sed -n 7p`); the commission's "(Sonnet)" beside this lane is read as the DRAFTER's model (Q1). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE gate, G2** (`fleet/specs/model-routing.md:109`, row G2 "tests-only, spec-only, docs, ... and follow-ups whose mechanism a prior gate already measured", MEASURED `grep -n -i`) (Q3). **Round count: this lane is new (PRIOR WORK); this is round 1 of 2.**

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy). 2. `<project>/CLAUDE.md`. 3. `<project>/1_Project_Definition/CLARIFICATIONS.md`, at least its last six entries whole. 4. The headers of THE TOOLS (`sed -n 1,40p`), and `onedrive_lane.py` WHOLE. 5. In `<clone>` at BASE, whole: `src/Datasec.Suite.Panel/PanelHtml.cs`, `PanelFrame.cs`; the four files of `src/Datasec.Suite.Panel/Apps/OneDrive/`; `tests/Datasec.Suite.Panel.OneDrive.Tests/OneDrivePageTests.cs`; `src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/README.md` and `Oxpd1CallbackCredentials.cs`; `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1NetworkCredential.cs` (lines 1 to 14). 6. The three frozen files (`<lane>/gate/files/od/**`), whole, BEFORE Step 3. 7. The two gate verdicts (READ ONLY): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2380_verify/VERDICT.md` and `.../2026-12-01_B2381_verify/VERDICT.md` (finding F2).
**NOT on your list:** any other kit; any other seat's STATUS; any other lane's branch or clone; the NAS library.

## THE AUTHORITY (quoted, never paraphrased)
- **The lane and every default** are the coordinator's: commission B2388 lane B (RELAYED): "OneDrive name-cut cells + the Agents-library wording ... A test-only lane for the cells ... plus the two doc lines ... mark UNMEASURED or cite, never assert."
- **The panel module's own rules** (`src/Datasec.Suite.Panel/README.md`, RELAYED from kit B2359): "each page is a pure function of its own view model". `PanelHtml.cs:71` (MEASURED `grep -n`): "A display name over <see cref="DisplayLimit"/> units becomes its first 77 units and three dots"; `PanelHtml.cs:13` `DisplayLimit = 80`; `:19` `Ellipsis = "..."`.
- **Gate B2380** (RELAYED, `Outside the frame`): "the OneDrive pages' 4 `Shorten` sites". **Gate B2381 F2** (RELAYED): `Oxpd1CallbackCredentials.cs:21` ("that the device presents as HTTP Basic when it calls the server") and `Callbacks/README.md:5` ("which the device presents as HTTP Basic"); "cited, not bare; but the Basic scheme itself is unmeasured on a device. A later round of the Agents lane may mark it so."
- **The wording's source (MEASURED by the drafter, a file you must NOT read: Source_Documents is off your list):** HP's `oxpd-security-model-overview.md`, section `### HTTP Authentication` at line 187; line 189 holds "optional network credentials to be used by the device in the HTTP basic authentication header when it accesses the endpoint"; line 191 holds "makes a second request with the network credentials" (the device may try without them first). The project's analysis C1 section 4.2 relays it (`C1_oxpd1-platform-specs-sdk.md:100`, MEASURED `grep -n -i`: "Endpoint registrations may carry optional network credentials that the device presents as HTTP Basic"). HP's schema line (`contracts/oxpd1/hp/http__www.hp.com_schemas_imaging_OXPd_common_2010_04_14/common.xsd:693`, MEASURED, a file under `contracts/` you MAY read): "The network credentials to be used when accessing the URI (may be null if no credentials are needed to access the URI)." The word Basic occurs 0 times in `common.xsd` (MEASURED `grep -c -i`). **So: HP's overview says it (RELAYED); no OXPd 1.x device has been run by this project (UNMEASURED).**
- **Landing rule** (`<project>/CLAUDE.md:82`, MEASURED `grep -n -i squash`): Tuesday lands by SQUASH, pinned to the reviewed head. Seats push a branch only.
- **No invented facts; no tool download** (`<project>/CLAUDE.md`, RELAYED). **Every choice inside this lane (D1 to D6, Q1 to Q6) is Tuesday's as coordinator, none the product owner's.**

## THE DECISIONS OF THIS COMMIT (each Tuesday's default; each a Question at the stamp)
- **D1 (Q2): a new file, a new class, no landed test line changes.** `OneDriveNameCutTests` with prefix `ON`; `OneDrivePageTests` (not `partial`, MEASURED by reading: `public class OneDrivePageTests`) stays byte for byte, as kit B2374B's D1.
- **D2: one cell per page, one mutant per site.** ON01 folder title; ON02 the entry label in all four kinds; ON03 the print page; ON04 the scan page.
- **D3: the cut is asserted as the exact markup line**, the name of 200 of one letter shown as its first 77 and `...`, with `DoesNotContain` of 78 of that letter on the whole page. The folder title is asserted in both `<title>` and `<h1>` (`PanelFrame.cs:52` and `:56`, MEASURED `grep -n -F`). The print file is 196 `p` plus `.pdf` (200 characters; `PrintPage.IsPrintable` judges the FULL name, `PrintPage.cs:12`), so it cuts to 77 `p` and `...`.
- **D4: ON04 names a folder, not the root:** `ScanPage.Render(null, ...)` shows the app's own name (`ScanPage.cs:17-19`), so the cut is reachable only with a handle.
- **D5 (Q4): the doc edits say what HP's text says and what is unmeasured, and nothing more.** No behaviour of any code changes; no cell reads either text (census in FACTS 4). The README's Limits bullet (UNMEASURED: whether a device sends the Basic value with its first call or only after a challenge) is NOT edited: it already marks the open half.
- **D6: the text edits are frozen whole files** (`M` rows of `onedrive_lane.py`: the BASE blob id is checked before the write), so no seat judgement enters the wording.

## THE OWNED PATHS (closed list, by PROPERTY first; the PARTITION from both sides)
**The property.** In `<clone>`, the diff `BASE..HEAD` (`git diff --name-status --no-renames`) holds exactly 3 rows: 2 `M` and 1 `A`, every path one of `onedrive_lane.py`'s MANIFEST paths and every byte equal to its MANIFEST sha256: **`python3 -I '<lane>/gate/onedrive_lane.py' od check '<clone>' <BASE>` prints `CHECK od: PASS (3 files)`** (MEASURED on the drafter's rig, see THE TOOLS). No file is deleted or renamed; no project file, lock file or shared file changes.
| Path | Status | What | sha256 of the frozen file |
|---|---|---|---|
| `tests/Datasec.Suite.Panel.OneDrive.Tests/OneDriveNameCutTests.cs` | A | ON01 to ON04 | `bf20896f3511dd008262565f924c5c32a4ce5e0986c25a5605225738e45fea29` |
| `src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/Oxpd1CallbackCredentials.cs` | M | lines 21 to 23 of the class comment (blob at BASE `42a5518f2cae8efca4d4fbd59f33991cdb9c7046`) | `b0d125a92c27c96c2cdbae864f809eae0e2c72af93316705c20ec313bf87e770` |
| `src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/README.md` | M | lines 5 to 9 (blob at BASE `0345645f93139f8f4e870c7897d2dcda413420ee`) | `b567bc7034bb1018e19f0693d6920345f5ff6df5f44120b8b0315349a73c6b3d` |

**NOT yours:** every other path, among them the 5 landed files of the OneDrive test folder (blob ids at BASE in `<d>/owned_blobs.txt`, 5 rows, MEASURED over the recursive tree; none is a MANIFEST path; Stamp S2 re-prints them).
**The partition from both sides** (DERIVED from the paths; RELAYED from commission B2388):
- **Lane A** (seat X162: `src/Datasec.Suite.Server/**`, `tests/Datasec.Suite.Server.Tests/**`): 0 shared paths. It may run beside you (they share the two heavy slots).
- **Lane C** (records) writes no code path: 0. **Lane D** (the next app lanes): its kits' owned folders are Tuesday's to compare with these three paths at the stamp (UNMEASURED by this drafter: they were being drafted beside it).
- **Earlier kits** (X157 `Adapters.Oxpd1`; X158 the three other panel test projects, which named the OneDrive pages as outside; X160 and X162 Server): none names `Callbacks/` or the OneDrive test folder as owned (MEASURED `grep -c` of the six kits' `Adapters.Oxpd1.Agents` and `Panel.OneDrive.Tests|Apps/OneDrive` counts; X157's text fences the Agents folder OUT, X158's names the OneDrive folder as "not yours", X162's names the Server folders only).
- The shared files (slnx, props, `.github/**`, `build/**`, `contracts/**`, every other `src/**` file, the other test projects): 0.

## SHARED FILES AND MAIN
- **NO line in:** `Datasec.Suite.slnx` (it already lists the OneDrive panel test project), `Directory.Packages.props`, `Directory.Build.props`, `NuGet.config`, `global.json`, `.gitignore`, the root `README.md`, `.github/**`, `build/**`, `contracts/**`, `packaging/**`, `deploy/**`, any other file under `src/`.
- **BASE is `main` as Stamp S2 names it.** At Step 1, print the blob ids of every file under `tests/Datasec.Suite.Panel.OneDrive.Tests` (`git ls-tree -r <BASE> -- tests/Datasec.Suite.Panel.OneDrive.Tests`): **5 rows at the predicted BASE, none of the MANIFEST paths among them**; they must equal S2's list, and the two `M` rows' blob ids must equal the table above, or STOP.
- **Rebase, BEFORE your first push only, and only if `main` moved:** a change since BASE in `src/Datasec.Suite.Panel/**`, `tests/Datasec.Suite.Panel.OneDrive.Tests/**` or `src/Datasec.Suite.Adapters.Oxpd1.Agents/**` is a STOP before the rebase (lane A's landing touches only the Server folders and is NOT such a change: name it and go on). ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY`. After a rebase: Steps 3 and 5 again, `check` against the new BASE, and `hosted3.py` on the new BASE.
- **The CI predicates that judge you** (`.github/workflows/ci.yml` at `21764321`, MEASURED `grep -n -i`; re-print at YOUR BASE): restore `dotnet restore --locked-mode` (`:41`, `:102`); build `dotnet build -c Release --no-restore` (`:43`, `:104`); the test step `dotnet test -c Release --no-build` (`:49` linux with a diagnostic bound, `:107` windows); the two `dotnet publish src/Datasec.Suite.Server` lines (`:79`, `:110`) each followed by `release_guard.py`; `FLOOR=121` (`:245`); `python3 -I build/repo_rules.py .` (`:252`). **The hosted numbers of `main` `21764321`** (MEASURED by Tuesday's `hosted3.py`, last lines of `fleet/state/s354/main_21764321/hosted3.out`, re-read by the drafter: `HOSTED 21764321695af27d50539d0b32dceed20dce7e28: PASS`): `total: 3767` on both legs, `succeeded: 3763` (linux) and `3746` (windows), `skipped: 4` and `skipped: 21`, `GUARD: clean (34 files)` and `(35 files)`, `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (948 files)`. **Your head's numbers (PREDICTED):** total = S2's total + 4, succeeded + 4 on both legs, rules = S2's rules + 1, unit, floor, skipped and both guard counts unchanged (no assembly, no `src` statement, no publish file).

## FACTS (re-print each at YOUR BASE)
1. **The origin** (MEASURED `gh api -X GET`, 18:06 to 18:13): `commits/main` = `21764321695af27d50539d0b32dceed20dce7e28`; open pull requests 0; the recursive tree holds 948 blobs (`<d>/tree.txt`); `OneDriveNameCutTests` and `ON01_` occur in 0 files of `tests`, `src`, `build` (a program over the extracted tarball; control: `O08_a_long_entry_name_is_shortened` 1 file).
2. **The four sites** (MEASURED `grep -n -F Shorten` over `src/Datasec.Suite.Panel/Apps/OneDrive/*.cs` at `21764321`, 4 hits in 4 lines; `OneDriveViews.cs` 0): `BrowsePage.cs:77` (the folder page's title, taken only when `folder` is not null), `:100` (`label`, used by all four entry kinds, `AppendEntry` `:98-126`); `PrintPage.cs:32`; `ScanPage.cs:19` (taken only when the folder handle is not null). The shell: `PanelHtml.cs:13` (`DisplayLimit = 80`), `:19`, `:74` (`Shorten`); `PanelFrame.cs:52` and `:56` write the title twice.
3. **The landed cells that pin the OLD answers** (MEASURED, a program over every `.cs` file of `tests/` at `21764321`, 260 files): `Shorten` is named in 1 test file (`PanelHtmlTests.cs`, the shell's own cell); the OneDrive suite's cut is pinned by ONE cell, `O08` (`OneDrivePageTests.cs:137`, an `Other` entry of 200 `n`, `:139-141`): it goes red under the `:100` mutant and is green under the other three. **THE NEW CELLS change no product byte, so no landed cell changes and none may turn red** (a red of one is a STOP). No test reads a README or a doc comment: `README` occurs in test files only in 4 comment lines (none a reader). Of the 260 test files, 72 open a file or a folder (a program over `File.Read*`, `File.Open*`, `File.Exists`, `Directory.Enumerate*`, `Directory.Get*`, `new FileStream`; control: `HostCellTests.cs` and `CellWatch.cs` are in the set); 9 lines among them read a path under the repository's `src`: 8 read a project file (`*.csproj`) and 1 reads the Lab's own `Commands/Oxpd1` source folder (`LabCertTests.cs:92`); none names `Oxpd1.Agents`, `Callbacks` or a README as a path (DERIVED from the reading line only: a reader whose path is built in a helper would escape this regex, UNMEASURED, so the seat re-runs it at BASE and reads each helper).
4. **The text edits' census** (MEASURED, the phrase `presents as HTTP Basic`, case-insensitive, over `tests/` 0 files, over `src/` 2 files: exactly the two frozen files; after the edit 0 in both; control: the BASE counts are 1 and 1). The two other words in the same folder that say the device presents a credential are `IssuedOxpd1CallbackCredential.cs:16` and `:19` ("The user name the device presents", "The password the device presents"): they assert no scheme (Q4, outside this lane). `Accessories/README.md:44` already marks the same matter UNMEASURED.
5. **The cell census** (MEASURED, indented, per file): `OneDrivePageTests.cs` Fact 10, Theory 4, InlineData 20; `SkeletonTests.cs` Fact 1; the frozen `OneDriveNameCutTests.cs` Fact 4, Theory 0, InlineData 0; column-1 `[` lines 0 in all three. So the OneDrive suite prints `Total: 31` at BASE and `Total: 35` at your head (DERIVED: 10 + 1 + 20 = 31; xunit counts each InlineData row; PREDICTED, never run).
6. **Toolchain by PATH:** `<project>/.tools/dotnet/dotnet` `10.0.404` (MEASURED `--version`; `global.json` pins `10.0.404` with `rollForward` `disable`, MEASURED `cat`). gitleaks `8.30.1` and local CodeQL NOT runnable: RELAYED from kit B2359 FACTS 5. The test framework is xunit.v3 (the csproj's one `PackageReference`, MEASURED by reading; the csproj blob `e3c9cbd3...` equals the Teams, SharePoint and Mailflow projects').
7. **The machine at drafting** (MEASURED 18:14): `LC_ALL=C uptime` load averages `3.33 3.61 2.81`; `heavy-slots` holds `2` and a line feed (`od -c`).

## PRIOR WORK (read by the drafter)
| Where | What it gives | Kept or not |
|---|---|---|
| The OneDrive pages' landing and its cells O01 to O14 (`OneDrivePageTests.cs`) | the pages and their landed cells | READ only; no landed line changes |
| Kit B2374B (lane of seat X158) and its gate B2380 | the form, the tools and the survivor list | the form and five tools copied byte for byte; the OneDrive sites were its OUTSIDE THE FRAME (iii) |
| Gate B2381 F2 | the two texts | closed by the two `M` rows |
**PRIOR-WORK CHECK (Step 1):**
- `matching-refs/heads/b2388` must list no `b2388/x163` branch; no pull request from one.
- `git -C '<clone>' grep -c -F 'OneDriveNameCutTests' HEAD -- tests` finds nothing, rc 1 (control: `git grep -c -F 'OneDrivePageTests' HEAD -- tests` at least 1).
- `git -C '<clone>' ls-tree -r HEAD -- tests/Datasec.Suite.Panel.OneDrive.Tests/OneDriveNameCutTests.cs` prints nothing.

Print the table (`ALREADY-ON-MAIN`, `WORK`) with the line that proves each row.

## THE CODE
**None.** No product statement changes. The two `M` rows change an XML comment and a README paragraph; the cells need no product change. A cell that cannot go green on BASE is `STOPPED: NEEDS TUESDAY <cell> needs <file>`.

The frozen text, as `diff -u` of BASE's blob against the frozen file (MEASURED by `diff -u` at drafting; the seat's `check` pins the bytes):
```
@@ -18,9 +18,9 @@
 
 /// <summary>
 /// The per-device callback credentials of the OXPd 1.x agents. An agent registration may carry network credentials
-/// (HP common:WebResource, its networkCredentials, common.xsd) that the device presents as HTTP Basic when it calls the
-/// server (the project's analysis C1, section 4.2, from HP's security model overview; whether a device sends them at
-/// once or only after a challenge is UNMEASURED). A credential is the device key as the user name and 32 random bytes
+/// (HP common:WebResource, its networkCredentials, common.xsd) that HP's security model overview says the device sends
+/// in the HTTP basic authentication header (the project's analysis C1, section 4.2); that a device does so, and whether
+/// at once or only after a challenge, is UNMEASURED. A credential is the device key as the user name and 32 random bytes
 /// written as 43 base64url characters as the password; only the SHA-256 of the password is kept, in the host's store. A
 /// check accepts exactly "Basic" (any letter case), one space and standard base64 with padding of the user name, a
 /// colon and the password, and compares hashes in constant time; a value not of that form, or a device with no stored
```
```
@@ -2,10 +2,11 @@
 
 This folder holds the per-device callback credential of the OXPd 1.x agents and the endpoint that checks it before an
 authentication agent call is read. The design gives every device callback a per-device secret: on OXPd 1.x, the network
-credentials of the device's registration, which the device presents as HTTP Basic (the architecture, section 6.1; the
-project's analysis C1, section 4.2). Later slices bring: the store over the server's secret store, the host's wiring of
-the checked endpoint, the registration that writes the issued credential into the device's agent record, the same check
-in front of the accessories callback, and the device run that measures what a device sends.
+credentials of the device's registration, which HP's security model overview says the device sends as HTTP Basic (the
+architecture, section 6.1; the project's analysis C1, section 4.2; UNMEASURED on any device, see Limits). Later slices
+bring: the store over the server's secret store, the host's wiring of the checked endpoint, the registration that writes
+the issued credential into the device's agent record, the same check in front of the accessories callback, and the
+device run that measures what a device sends.
 
 ## What it does
 
```
Why each sentence says what it says: "HP's security model overview says the device sends" = the overview's line 189 (RELAYED, above); "that a device does so, and whether at once or only after a challenge, is UNMEASURED" = the overview's line 191 says "the device may make the first connection attempt with or without the network credentials", and nothing in this project has run a device (the README's Limits bullet, `:35` at BASE, `:36` after the edit, already says so); "common.xsd" and "analysis C1, section 4.2" are the two sources the BASE text already cited. The README paragraph grows by one line, so the Limits bullet moves from line 35 to 36 (DERIVED: one inserted line above it).

## THE NEW CELLS (FROZEN in `files/od/tests/Datasec.Suite.Panel.OneDrive.Tests/OneDriveNameCutTests.cs`)
Every name is 200 of ONE letter (the print file 196 `p` plus `.pdf`), so its cut is that letter 77 times and `...`; each cell also asserts that 78 of the letter appear nowhere on the page.
| Cell | Arrangement | Asserts (at least) |
|---|---|---|
| `OneDriveNameCutTests.ON01` | a folder page: folder `F2` named 200 `n`, no entries | `<title>` and `<h1>` with 77 `n` and `...` |
| `OneDriveNameCutTests.ON02` | a folder page `F2` with four entries of 200 characters: a folder `d`, a PDF document `p` (196 `p` plus `.pdf`), another document `f`, an other item `o` | each kind's whole `<li>` line (the print link carries `&amp;folder=F2`) |
| `OneDriveNameCutTests.ON03` | the print page of the 200-character PDF | the `<p>File to print: <span>` line |
| `OneDriveNameCutTests.ON04` | the scan page of folder `F2` named 200 `n` | the `<p>The scan will be saved in: <span>` line |

**Every expected markup line was checked by the drafter against a Python port of the four pages' own lines** (`BrowsePage.cs:40-126`, `PrintPage.cs:31-32`, `ScanPage.cs:17-22`, `PanelFrame.cs:52,56`, `PanelStrings.cs` for `Folder`, `File`, `File to print:`, `The scan will be saved in:`): `LITERALS in port output: 8 of 8` (MEASURED; control: a literal with 78 `n` was not found). **That is the drafter's reading in a second language, not the C# compiler: no build was run (NOT RUN).** The compile and the green run are YOUR Step 3. The file, whole:
```
using Datasec.Suite.Panel.Apps.OneDrive;
using Xunit;

namespace Datasec.Suite.Panel.OneDrive.Tests;

/// <summary>Each place a OneDrive page shows a name cuts a long one to 77 characters and three dots.</summary>
public class OneDriveNameCutTests
{
    /// <summary>A folder page: a long folder name is cut in the title.</summary>
    [Fact]
    public void ON01_a_long_folder_name_is_cut_in_the_title_of_its_page()
    {
        string html = BrowsePage.Render(new FolderView("F2", new string('n', 200), [], null, null)).Html;
        Assert.Contains("<title>" + new string('n', 77) + "...</title>", html, StringComparison.Ordinal);
        Assert.Contains("<h1>" + new string('n', 77) + "...</h1>", html, StringComparison.Ordinal);
        Assert.DoesNotContain(new string('n', 78), html, StringComparison.Ordinal);
    }

    /// <summary>A folder page: a long entry name is cut for each kind (a folder, a PDF document, any other document, anything else).</summary>
    [Fact]
    public void ON02_a_long_entry_name_is_cut_for_each_kind_of_entry()
    {
        EntryView[] entries =
        [
            new("E1", new string('d', 200), EntryKind.Folder),
            new("E2", new string('p', 196) + ".pdf", EntryKind.File),
            new("E3", new string('f', 200), EntryKind.File),
            new("E4", new string('o', 200), EntryKind.Other),
        ];
        string html = BrowsePage.Render(new FolderView("F2", "n", entries, null, null)).Html;
        Assert.Contains("<li><a href=\"/panel/onedrive/browse?folder=E1\">" + new string('d', 77) + "...</a> <span>Folder</span></li>\n", html, StringComparison.Ordinal);
        Assert.Contains("<li><a href=\"/panel/onedrive/print?file=E2&amp;folder=F2\">" + new string('p', 77) + "...</a> <span>File</span></li>\n", html, StringComparison.Ordinal);
        Assert.Contains("<li><span>" + new string('f', 77) + "...</span> <span>File</span></li>\n", html, StringComparison.Ordinal);
        Assert.Contains("<li><span>" + new string('o', 77) + "...</span></li>\n", html, StringComparison.Ordinal);
        foreach (char c in "dpfo")
        {
            Assert.DoesNotContain(new string(c, 78), html, StringComparison.Ordinal);
        }
    }

    /// <summary>The print page: a long document name is cut where the page names the file to print.</summary>
    [Fact]
    public void ON03_a_long_document_name_is_cut_on_the_print_page()
    {
        string html = PrintPage.Render(new EntryView("P1", new string('p', 196) + ".pdf", EntryKind.File), "F1", "K1").Html;
        Assert.Contains("<p>File to print: <span>" + new string('p', 77) + "...</span></p>\n", html, StringComparison.Ordinal);
        Assert.DoesNotContain(new string('p', 78), html, StringComparison.Ordinal);
    }

    /// <summary>The scan page: a long folder name is cut where the scan goes.</summary>
    [Fact]
    public void ON04_a_long_folder_name_is_cut_on_the_scan_page()
    {
        string html = ScanPage.Render("F2", new string('n', 200), "K1").Html;
        Assert.Contains("<p>The scan will be saved in: <span>" + new string('n', 77) + "...</span></p>\n", html, StringComparison.Ordinal);
        Assert.DoesNotContain(new string('n', 78), html, StringComparison.Ordinal);
    }
}
```
**Counts:** `Datasec.Suite.Panel.OneDrive.Tests  Total: 35, Errors: 0, Failed: 0` (PREDICTED, FACTS 5). Write `<lane>/scratch/cells.txt` at Step 3 (indented `[Fact`, `[Theory`, `[InlineData` per test file, BASE's and yours; column-1 0).

## THE MUTANTS (FROZEN: `<lane>/gate/rows_onedrive.json`, sha256 in THE TOOLS; never edited, never copied into `<clone>`)
One suite `od` (the landed OneDrive suite plus ON01 to ON04: 19 cell labels). Each row is ONE edit of a product file whose OLD text occurs once in its file (MEASURED: a program counted 1 in each of the four files; `mutants_c3.py` `apply` and `undo` RAN on a copy of the four files: 4 applies, `undone: ... equal True` 4 times, all four files equal BASE after, and a repeated `apply` of a name refused because its keep folder exists; `<rows> --list` printed last `LIST: 4 mutants, 1 suites, 19 cells`).
| Name | Site | Expected red (at least) | Drafter's red |
|---|---|---|---|
| `mBrowseTitleUncut` | `BrowsePage.cs:77` | ON01 | DERIVED, NOT RUN |
| `mEntryNameUncut` | `BrowsePage.cs:100` | ON02, O08 | DERIVED, NOT RUN |
| `mPrintNameUncut` | `PrintPage.cs:32` | ON03 | DERIVED, NOT RUN |
| `mScanNameUncut` | `ScanPage.cs:19` | ON04 | DERIVED, NOT RUN |

**The run's last line must read `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`** (PREDICTED; no mutant of this rows file has been built by anyone). Why each red is DERIVED: every expected cell asserts the cut markup at exactly the site the row edits, and the absence of 78 of the letter; the edit removes exactly that; O08 asserts `DoesNotContain` of 78 `n` on a page whose only long name is the entry's label. **A mutant that does not MATCH is `STOPPED: NEEDS TUESDAY <name> <reds>`;** you change no row and no cell. (Other landed cells may turn red under a mutant only if they are in the suite's 19 labels: "at least these, nothing outside the suite".)

## THE REQUIRED SECTION: what is each property handed that is NOT the tested shape?
**The properties:**
- (P1) each of the four `Shorten` sites of FACTS 2 has a cell that is red when that site alone loses its cut;
- (P2) the entry label's cut is asserted in each kind's own markup (folder link, print link, text with the file kind, text alone);
- (P3) the new cells are green on BASE and change no product byte; the two texts say what THE CODE says and no cell or tool reads them;
- (P4) no landed cell changes or turns red, and no file outside THE OWNED PATHS changes.

**At least these shapes;** any other you meet: name it in STATUS with its cell or a named limit; add no cell.
**OUTSIDE THE FRAME (name each in STATUS BY READING, or UNMEASURED; no new cell):**
- (i) the cut at a surrogate pair (`PanelHtml.cs:83`, the shell's rule; `Datasec.Suite.Panel.Tests` is its home);
- (ii) the 80/81 edge of `DisplayLimit` on these pages (the shell's constant);
- (iii) how the panel browser draws a cut name (UNMEASURED);
- (iv) a name that is long only after encoding (200 quotes: the landed O13 weighs it against the budget);
- (v) the root page's own name (`BrowsePage.cs:76`, the app's name, never a folder's) and the scan page at the root (`ScanPage.cs:18`): no folder name is shown there, so no cut is reachable;
- (vi) the two other "device presents" comments (`IssuedOxpd1CallbackCredential.cs:16`, `:19`): Q4.

**Platform:** no cell returns early on any platform. **ONE hosted leg red alone is `STOPPED: NEEDS TUESDAY <leg> red alone on <cell>`.**

## THE CONTROLS
- **Green on BASE (Step 3):** the OneDrive test executable `Total: 35`, `Failed: 0` (PREDICTED); the whole solution `failed: 0` (PREDICTED). A compile error or a red new cell on BASE is `STOPPED: NEEDS TUESDAY <cell> <message>` (the cells were never compiled by the drafter, so a compile error is possibly the kit's: say exactly what the compiler printed; **never edit a frozen file**).
- **Red under the mutants (Step 4):** each new cell red under its row (THE MUTANTS). This is the lane's red proof: the new cells are written against code that already behaves, so no red-first build exists.
- **A red of a landed cell outside THE MUTANTS' expected sets is a STOP.**
- **Selectors: NONE.** Every run is the whole solution or the test executable whole (`'<clone>/tests/Datasec.Suite.Panel.OneDrive.Tests/bin/Release/net10.0/Datasec.Suite.Panel.OneDrive.Tests' -noColor`, through `heavy.py`, its `Total:` line printed). **A `Total:` of 0, or none, is a STOP.**

## THE TOOLS (`<src>`: copy, check, run unchanged)
`<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2388B/seat-tools/`. Five programs were copied by the drafter from kit B2374B's tools (`cp -n`; the same five sha256 as that kit lists, MEASURED `shasum -a 256`); `onedrive_lane.py`, `files/od/`, `rows_onedrive.json` and `message.txt` are the drafter's. Their sha256 (a difference is a STOP):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
b16b7ef3fdad53eb2b9ddb76a634627d5a1e6fdd712636257cdf76b0aeb8c648  onedrive_lane.py
17445f28d13db4914a35ed96e9cde0821d8073f328b18dce0d8a4275c9f9208f  rows_onedrive.json
13075b3180633ad0a7a9448721ff5a31207964559943c0ffbfcd560ca1029fd9  message.txt
HEAVY-SHA (Stamp S8)                                                 heavy.py
```
**`onedrive_lane.py --self` must print last `SELF: 3 of 3 equal`** (MEASURED): it hashes every frozen file of `files/od/` against the MANIFEST inside it, so its own sha256 pins every byte you apply. **Each tool's real-input path, as the drafter RAN it (MEASURED, on a scratch git repository `<d>/rig` holding the three BASE blobs of the two `M` paths and of `OneDrivePageTests.cs`, committed once):**
- `onedrive_lane.py od apply ... --dry-run` printed `DRY-RUN od: 1 would be added, 2 would be replaced`; the apply printed `APPLIED od: 1 added, 2 replaced, 3 in the manifest`; `check` printed `CHECK od: PASS (3 files)`; `git diff --stat` then listed the 2 `M` files (8 insertions, 7 deletions) and `status --porcelain` the `??` file.
- Its controls FIRED: `check` BEFORE the apply printed `CHECK od: FAIL 3` (the 2 `M` rows still equal BASE, so their hashes differ, and the new file is missing); a second `apply` printed `APPLY od: REFUSED 4`; one byte appended to a frozen text printed `CHECK od: FAIL 1`.
- `mutants_c3.py`: `--list`, `apply` and `undo` RAN on real input (4 applies, 4 undone, equal); its `run` verb was NOT run by the drafter, and RAN on real input in kit B2374B's lane (RELAYED: gate B2380 read that lane's `mutants-run.out` whole: each red set equal to its expected set, every undo equal).
- `words.py --control` printed `CONTROL FIRED: 13 of 13` (MEASURED); `words.py` over the 3 frozen files and the frozen commit message printed `WORDS: clean (4 files)` (MEASURED).
- `hosted3.py`, `clone.py` and `run_step.py`: NEVER RUN by this drafter; each ran in kit B2374B's lane (RELAYED: gate B2380 read the four hosted job logs of that lane's head, each `completed success`).
- **The lane's working-directory form:** every tool above takes ABSOLUTE paths (`<clone>`, `<lane>`, `<src>`), none reads a relative path. The only relative paths are the ones `heavy.py` and `mutants_c3.py` hand to `dotnet` (a csproj under `tests/...`, `src/Datasec.Suite.Server`, `out/...`) and to `python3 -I build/...`: they resolve against heavy.py's fourth argument, the working folder, which for EVERY job of this lane is `<clone>` (never `<lane>`, never `<repo>`).

## THE WORK
0. **Step 0 and STATUS-NOW** into `<project>/1_Project_Definition/Briefs/2026-12-01_B2388_X163_STATUS.md`.
   - FIRST line `PROGRESS B2388-X163: PENDING`, written within your first 5 minutes.
   - **The REFUSE checks come FIRST.**
   - Copy the kit into `Briefs/` as `2026-12-01_B2388_X163_oxpd2-onedrive-cut-cells-agents-wording.md` (`cp -n`, `cmp`, sha256, 0 unfilled slots).
   - Print `date`, `LC_ALL=C uptime` and `df -g`.
   - **Target READY = Step 0 + 180 minutes; the branch push by Step 0 + 150, or STOP; HARD STOP = Stamp S7.**
   - The LAST line is a `WORKING:` line, updated after each step. STATUS is built whole and `os.replace`d.
1. **PRIOR-WORK CHECK, then setup** (kit B2374B Step 1's form, with these names):
   - `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`. Then `cp -Rc '<src>' '<lane>/gate'`, and the sha256 values of THE TOOLS (with S8's): STOP unless all are equal. `onedrive_lane.py --self`: `SELF: 3 of 3 equal`, or STOP.
   - `words.py --control`: its last line must start `CONTROL FIRED: 13 of 13`.
   - The toolchain (FACTS 6). `gh api -X GET repos/datasecau/OXPd_2 --jq .private` must print `true`.
   - `clone.py '<clone>' seat`: three `equals the checkout's: True`. `rev-parse HEAD` must equal S2. `status --porcelain` 0 lines.
   - **The OneDrive test folder's blob ids must equal S2's list (5 rows, no MANIFEST path), and the two `M` paths' blob ids must equal the OWNED PATHS table, or STOP.**
   - `switch -c b2388/x163-onedrive-cuts-agents-wording`.
   - **BASE's hosted run:** `hosted3.py` with S2's numbers; its last line must be `HOSTED <BASE>: PASS`, or STOP (Tuesday's own run of `21764321` is in S2; read it, and run your own only if S2's BASE differs).
   - **BASE's local runs (HEAVY):** the locked restore with `CI=true` (rc 0, then 0 porcelain lines); the build (`0 Warning(s)`, `0 Error(s)`); the OneDrive test executable whole: `Total: 31` (DERIVED).
   - Write `predictions.txt` (sha256 printed) BEFORE any change: `CHECK od: PASS (3 files)`; `Total: 35` with `Failed: 0`; `failed: 0`; `4 of 4` MATCH; `RULES: clean (<S2 rules + 1> files)`; `HOSTED <sha40>: PASS`.
2. **READ WHAT YOU BUILD ON** (READ WHOLE items 5 to 7). Write `<lane>/scratch/reading.md`: each FACTS-2 pointer at YOUR BASE by `grep -n -F` (a pointer not found is a STOP; a moved line is followed and named); each mutant row's OLD text by `grep -c -F` in its file (must be 1); the `ci.yml` restore, test, publish and `FLOOR=` lines; FACTS 3's reader census re-run by your own program over `tests/` (every file that opens a file, with the paths it opens). **If the source differs from this kit, follow the source and say so under DEVIATIONS.**
3. **GREEN ON BASE.**
   - `onedrive_lane.py od apply '<clone>' --dry-run`: last line `DRY-RUN od: 1 would be added, 2 would be replaced`.
   - `onedrive_lane.py od apply '<clone>'`: last line `APPLIED od: 1 added, 2 replaced, 3 in the manifest`.
   - `git diff --stat` lists exactly the 2 `M` paths (8 insertions, 7 deletions) and `git status --porcelain` lists exactly the 2 `M` rows and the `??` row.
   - HEAVY build (`0 Warning(s)`, `0 Error(s)`). The OneDrive executable whole: `Total: 35`, `Failed: 0`. The whole solution `failed: 0` with `TIMEOUT=1800` (a hang in `Server.Tests` is not this lane's: `STOPPED: NEEDS TUESDAY Server.Tests hang <cell>`, never a re-run).
   - Write `cells.txt`.
4. **RED UNDER THE MUTANTS:**
   - Print the sha256 of `<lane>/gate/rows_onedrive.json` into STATUS and `predictions.txt` (it must equal THE TOOLS').
   - `mutants_c3.py '<lane>/gate/rows_onedrive.json' --list`: last line `LIST: 4 mutants, 1 suites, 19 cells`, or STOP.
   - One `run` call (`mutants_c3.py '<lane>/gate/rows_onedrive.json' '<clone>' '<lane>/keep' run '<lane>' 'B2388 seat X163'`). Its last line must read `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`.
   - Then `onedrive_lane.py od check '<clone>' <BASE>`: `CHECK od: PASS (3 files)`; `git diff --stat` unchanged from Step 3; the build and the OneDrive executable once more, `Failed: 0`.
5. **THE CHAIN as the runner runs it** (kit B2374B Step 5's form):
   - `git add` of exactly the 3 MANIFEST paths (by name, never `-A`); `git diff --cached --name-status <BASE>` prints 2 `M` rows and 1 `A` row.
   - The locked `--force` restore with `CI=true`, every lock file equal to its hash at BASE (`git diff --stat -- '*.json'` prints nothing).
   - Build; the whole solution `failed: 0`; the two `dotnet publish` lines of `ci.yml` into `<lane>/out/{linux,windows}`.
   - `release_guard.py` on each; print both `GUARD:` lines and the file list's difference against a publish of BASE: **no difference** (DERIVED: no statement changes); any difference is a STOP.
   - `unittest discover -s build/tests` (`Ran <S2's unit> tests`, `OK`).
   - `repo_rules.py` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'`: `RULES: clean (<S2's rules + 1> files)`.
6. **CHECKS before the commit:**
   - (1) `onedrive_lane.py od check '<clone>' <BASE>`: `CHECK od: PASS (3 files)` (re-fire one control: `od check-range '<clone>' <BASE> <BASE>` must print `CHECK od: FAIL 3`, every MANIFEST path missing).
   - (2) every cell label of THE NEW CELLS by `grep -n -F` in its file (a label not found is a STOP); `/usr/bin/grep -c -i -F 'presents as HTTP Basic'` over the two edited files prints 0 and 0 (control: the same count over BASE's blobs, by `git show <BASE>:<path>`, prints 1 and 1).
   - (3) `words.py` over the 3 added or changed files and the commit message: `WORDS: clean (4 files)`.
   - (4) B-number (`B2[0-9]{3}`) and three-digit seat id (`X1[0-9]{2}`) counts 0 over the three files and the commit message, underscore-aware: pattern `(?<![A-Za-z0-9])(B2[0-9]{3}|X1[0-9]{2})(?![0-9A-Za-z])` after splitting on `_` first; controls `_B2388_` and `_X163_` FIRE.
   - Then the scanner (gitleaks, kit B2259 Step 6 (b)) and `CodeQL local: NOT RUN`.
7. **Commit, push by sha, the hosted run** (kit B2374B Step 7, its names changed):
   - ONE commit with EXACTLY the message in `<lane>/gate/message.txt` (sha256 in THE TOOLS; `git commit -F`; `words.py` clean over it, MEASURED; its subject is 206 characters, MEASURED `len`). Its text, whole:
     ```
OXPd OneDrive pages: cells for the name cut at each place a page shows a name; the Agents library's two texts on how a device sends a network credential cite HP's overview and mark it unmeasured on a device

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
     ```
   - `git log --format='%h %ae | %ce'` shows ONE row whose two addresses equal the clone's `user.email` (compared in-process); the repo's own identity only, never `git -c user.name` or `user.email`, never `GIT_AUTHOR_*` or `GIT_COMMITTER_*`.
   - The neutral scan; `merge-base --is-ancestor origin/main HEAD` rc 0.
   - Push by sha to `refs/heads/b2388/x163-onedrive-cuts-agents-wording` (no force). Read back by `gh api -X GET`: `ahead_by` 1, `behind_by` 0.
   - `hosted3.py <sha40> ... --wait` with S2's numbers moved by this lane (`--total <S2 + 4>`, `--rules <S2 + 1>`, the rest S2's), last line `HOSTED <sha40>: PASS`. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.**
8. **CONTEXT BAND AND HANDOVER** (kit B2259 Step 8): at about 70% context, start no new step. At about 75%, stop at a safe boundary (files whole, processes stopped by pid, ports free) and write `<project>/1_Project_Definition/Briefs/2026-12-01_B2388_X163_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps), last line `HANDOVER B2388-X163: next <step> | done <steps>`.
9. **STATUS sections:** Step 0 | Toolchain | BLUF | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS | PREDICTIONS | THE READING | GREEN ON BASE | THE NEW CELLS (every label by `grep -n`) | THE MUTANTS | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish is EXACTLY one of:** `READY B2388-X163: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2388-X163: next <step> | done <steps>`.

## CHAIN INPUTS
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S2 to S8 | Tuesday's stamp |
| 1 | `<src>` (five programs, `onedrive_lane.py`, `files/od/`, the rows file, `message.txt`, `heavy.py`); the origin; BASE's push run; S2's blob list | the drafter's scratch; Tuesday (S8); GitHub |
| 2 | the files at BASE; the frozen files in `<lane>/gate/files/od/`; the two verdicts | Step 1's clone and copy; the briefs folder |
| 3 | the clone restored and built; `onedrive_lane.py` | Step 1 |
| 4 | the green tree; `mutants_c3.py` and the rows file | Steps 3, 1 |
| 5 | the green tree, mutants undone | Step 4 |
| 6 | the staged tree; `words.py`; the message | Steps 5, 1, this kit |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Steps 6, 1 |

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- OneDrive pages: four cells for the display-name cut at each place the OneDrive pages show a name (the folder page's title, each entry in all four kinds, the print page's file, the scan page's folder). Before, one cell pinned the entry label for one kind of entry; the other three places had none. No code statement changed. The OXPd 1.x callback credential's class comment and README no longer say as a fact that the device presents its network credential as HTTP Basic: they say HP's security model overview says the device sends it in the HTTP basic authentication header, and that no device has been run to show it.
- **Still open, not this lane's:** the two other "the device presents" comments of the Agents callback folder (`IssuedOxpd1CallbackCredential.cs`, user name and password); the host lane's handle table and the server-side check of posted handles; the surrogate-pair and 80/81 edge cells of the shell.

## FOR TUESDAY
- **THE GATE BRIEF** (G2, round 1 of 2; Tuesday commissions it): read `<BASE>..<head>` whole (1 added test file, 2 text-only changes), the rows file and each mutant's reds, and `onedrive_lane.py check`'s line. Ask:
  - whether each of the four `Shorten` sites has a cell that is red when it alone loses its cut (the 4 mutant rows), and whether ON02 pins all four entry kinds in their own markup;
  - whether any product statement, landed test line, csproj or lock file changed (the diff of the two text files holds comment and README lines only);
  - whether each new text is true to HP's overview as quoted (line 189) and marks the device behaviour UNMEASURED, and says nothing the BASE text did not already cite;
  - whether a cell could pass with the cut gone (a `Contains` that a 200-letter name also satisfies).

  Plus the hosted run on both legs. CodeQL: the pull request's own run (a test file and two text files only).
- **Landing order:** no shared path with lane A or the Server folders; lands alone, in any order after BASE.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is created)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` must print 0 (control: `STAMPED` counts at least 1). The last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- S8 names no sha256, or `<src>/heavy.py` does not hash to it. `<src>/onedrive_lane.py`, `<src>/rows_onedrive.json` or `<src>/message.txt` does not hash to THE TOOLS'.
- Stamp S2 does not name a `main` sha40, or S2's `main` does not hold `src/Datasec.Suite.Panel/Apps/OneDrive/ScanPage.cs`, or holds `OneDriveNameCutTests.cs`, or either `M` path's blob differs from the OWNED PATHS table.
- **Any pane whose name holds `OXPd2` but yours and those S3 allows.** Also more than ONE `Datasec/OXPd2-X163` pane.
- The origin's `main` is not S2 at Step 1, or a branch named `b2388/x163*` exists.
- `.private` or `.permissions.push` does not print `true`, or `gh auth status` is not logged in.
- dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing; the deploy key, `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB is free.
- **`heavy-slots` holds anything but `2` and a line feed** (absent is NOT a refuse).
- **Load, a held slot or a moved `main` after the clone is NOT a refuse.**

## HEAVY
Kit B2259's HEAVY section applies **token for token** (RELAYED; read it there: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md`, section `## HEAVY` at line 244, MEASURED `sed -n 244p`), with its names changed to `<lane>` and `'B2388 seat X163'`, and ONE change: **this lane has NO unlocked restore; every restore carries `CI=true`** (no lock file changes). In short:
- every heavy job goes through `<lane>/gate/heavy.py`, in the foreground, ONE at a time, under runner v3 (S8), its working folder `<clone>` (THE TOOLS: the working-directory form);
- `ORPHAN` lines are ended by pid only;
- allow 30 minutes of waits a job and about 90 in all (about 22 jobs, DERIVED: Step 1 4, Step 3 4, Step 4 8 + 2, Step 5 5);
- one simple command per shell call;
- a long run (the whole solution, the mutants, `hosted3.py --wait`) is ONE background call.

## STANDING LINES
**PRIOR-WORK CHECK** (a READY without `## PRIOR WORK` is returned unread). **No message to any human. No Jira call. No person signed in anywhere: every name in a cell is synthetic.** Never skip a failure. **Never delete** (MOVE to `_quarantine`). Not run = NOT RUN. **Source beats this kit for pointers and counts; a FROZEN byte, a cell's assertion, a frozen sentence or a mutant row is never changed by you.** **No invented fact:** every statement about HP's device, Microsoft Graph, .NET or the browser carries its source or UNMEASURED. Shell: no cd; absolute single-quoted paths; `git -C ... --no-optional-locks` for reads; `/usr/bin/grep -i` with a positive control per count; underscore-aware name scans; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. Git identity: the clone's own. Landing is Tuesday's. **NOTHING is deployed, released or sent. No Azure, no spend, no printer, no tenant.**

## HOLDS
- No path outside the property. No file deleted or renamed. No landed test line changed. No product statement changed.
- **No package. No `ProjectReference`. No line in the slnx, `.gitignore` or `ci.yml`. No file under `build/**`, `contracts/**`, `deploy/**` or `packaging/**`, or in any folder named in "You do NOT". No `InternalsVisibleTo` added. No change to `FLOOR`.**
- No test `Timeout`, retry, platform condition or environment switch. No socket. No reflection.
- A mutant is never committed. The rows file never sits inside `<clone>`.
- No download, `sudo`, `brew` or `apt-get`. **No test selector.** No git identity override.
- No real or real-looking address, id, name or token.
- No read of `Source_Documents/`, `4_Credentials/` beyond `GH_CONFIG_DIR`, a key folder or the NAS library.
- **Records files:** this lane rewrites no records file. STATUS and a HANDOVER are built whole, ENCODED whole, written to a temp file beside the target, then `os.replace`d (encode the ADDED bytes only if the file already holds non-ASCII bytes; `cmp` the prefix against a before-copy).
- No az, docker or ssh of your own.
- **No repository text that names who decided anything. No customer-facing word.**

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1: the seat's model.** Default: Opus (`<project>/CLAUDE.md:7`). Alternative: Sonnet (the commission's lane label); cost: it runs against the project's own model line unless Tuesday overrides it, and the launch line changes to `BRIEF_SEAT_LEVEL=sonnet`.
- **Q2: new file and class (D1).** Default: yes. Alternative: append ON01 to ON04 to the landed `OneDrivePageTests.cs`; cost: a landed frozen file changes and O08's neighbours move.
- **Q3: the gate.** Default: ONE G2 gate (tests and text only; row G2 of `model-routing.md:109` names Sonnet first, Opus where the mechanism sits on a G1 surface; the Agents callback credential is an auth surface, but only a comment changes). Alternative: no gate (G3); cost: the mutant run is the only check of the cells' strength and nobody reads the wording against HP's text.
- **Q4: scope of the wording.** Default: the two named lines only. Alternative: also `IssuedOxpd1CallbackCredential.cs:16` and `:19` ("the device presents" the user name and password; no scheme named); cost: a third `M` row, a re-freeze and a re-hash.
- **Q5: the cell for the entry label.** Default: ON02 for all four kinds although O08 already pins the site for one kind (the mutant row names both). Alternative: drop ON02 and keep ON01, ON03, ON04; cost: the entry label's cut is then pinned for the `Other` kind only.
- **Q6: names and window.**
  - Default: `X163`, `b2388-x163`, `b2388/x163-onedrive-cuts-agents-wording`, pane `Datasec/OXPd2-X163`.
  - READY at Step 0 + 180, push by Step 0 + 150, one gate round 1 of 2. It may run beside lane A (X162) (no shared path; they share the two heavy slots).

## NOT DECIDED BY THIS KIT (for Tuesday)
1. Whether lane D's kits (seats X164, X165) own any of the three paths (compare at the stamp).
2. The host lane (routes, handle table, server-side check of posted handles) and the shell line (launcher tiles, module README).

## Stamp
The unstamped copy of this kit reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 18:33 AEDT 2026-12-01 by Tuesday s355: the kit read whole (Read tool: lines 1-12 printed by head at boot, 8-391 by Read); re-printed at source by gh api -X GET raw at 21764321: BrowsePage.cs:77 ': PanelHtml.Text(PanelHtml.Shorten(view.Name));' and :100 'string label = PanelHtml.Text(PanelHtml.Shorten(entry.Name));', PrintPage.cs:32 '.Append(PanelHtml.Text(PanelHtml.Shorten(file.Name)))...', ScanPage.cs:19 ': PanelHtml.Text(PanelHtml.Shorten(name));' (4 Shorten hits in the three files); each of the four rows' OLD text counted 1 in its file by a python3 -I program over those raw files.
- (S2) BASE (the origin's `main` sha40 at the stamp; its hosted numbers for Step 1 (`--total`, `--rules`, skipped, `--unit`, `--floor`, guards; RELAYED for `21764321`: 3767, 948, 4, 21, 121, 121, 34, 35); the blob ids of the OneDrive test folder at BASE (5 at the predicted BASE, `<d>/owned_blobs.txt`) and of the two `M` paths; open pull requests; `matching-refs/heads/b2388`; the FACTS-2 pointers and each mutant OLD text count re-printed at BASE): main 21764321695af27d50539d0b32dceed20dce7e28 (gh api commits/main 18:31:14); hosted numbers for Step 1 RELAYED from Tuesday's hosted3.py of 21764321 (PASS): --total 3767, --rules 948, skipped 4 linux and 21 windows, --unit 121, --floor 121, guards 34 linux and 35 windows. Recursive tree 948 blobs, truncated false. OneDrive test folder, 5 blobs equal to <d>/owned_blobs.txt: csproj e3c9cbd3b30203abebc6016e191047a9950ad51d, OneDrivePageTests.cs 43c00c4f3219927914e90c6e96ec8b9f47ba5646, PageScan.cs 23d6590048bee138504a131391069efdbf352d03, SkeletonTests.cs 08c6bd2af0461aca5cd650c19dc464e05cbba60f, packages.lock.json eae3b81ec7c31df331ad256cd77103552c0424d9 (no OneDriveNameCutTests.cs); M paths Oxpd1CallbackCredentials.cs 42a5518f2cae8efca4d4fbd59f33991cdb9c7046 and Callbacks/README.md 0345645f93139f8f4e870c7897d2dcda413420ee (both equal the OWNED PATHS table); ScanPage.cs present (6a4a0073). Open pull requests 0; matching-refs/heads/b2388 0 rows.
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes and which may run beside this one; `<lane>` absent; the slot folders; `heavy-slots`): live Datasec/OXPd2 panes, each allowed beside this one: X162 (%976, lane A, Server folders only), X164 (%973) and X165 (%970) (lane D); R370 (lane C, records only) may launch later. Lane D's kits name none of your three paths (counts of 'Panel.OneDrive.Tests', 'Callbacks/' and 'Adapters.Oxpd1.Agents' are 0 in both kits; control 'Oxpd1' 36 and 33). <lane> .tools/b2388-x163 absent (ls shows only b2388-x164 and b2388-x165); heavy-slots reads '2' and a line feed (od -c). Four seats share the two heavy slots: a runner wait is expected and is not a refuse.
- (S4) Q-ANSWERS (Q1 to Q6): Q1 Opus (project CLAUDE.md:7; the commission's Sonnet was the drafter's model); Q2 yes, new file and class; Q3 ONE G2 gate, round 1 of 2; Q4 the two named lines only (IssuedOxpd1CallbackCredential.cs:16 and :19 stay a FOR RECORDS item); Q5 ON02 for all four kinds; Q6 the names and window as written, beside lane A. All Tuesday's calls as coordinator, none the product owner's.
- (S5) LAUNCH WINDOW (until; load1; live seats beside; waiters): now, until the hard stop; load1 7.99 at the stamp; live seats beside: X162, X164, X165; one waiter (launch_when_cool.sh) for this launch.
- (S6) PORT BLOCK AND MODEL RECEIPT (no port: pure render calls; level; both variables inside the quotes): no port (pure render calls); model claude-opus-5-5, level opus; CLAUDE_CONFIG_DIR and BRIEF_SEAT_LEVEL inside the quotes as the kit's launch line.
- (S7) HARD STOP (absolute latest start; READY = Step 0 + 180; push by Step 0 + 150; hard stop Step 0 + 210): latest start 19:30 AEDT 2026-12-01; HARD STOP 22:32 AEDT 2026-12-01 (stamp plus 4 hours, printed by date -v+240M; the kit's Step 0 + 210 also applies, whichever comes first).
- (S8) HEAVY-SHA (the sha256 of `<src>/heavy.py` as Tuesday places it; runner v3 `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28`, RELAYED from kit B2374B S8): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28: Tuesday placed <src>/heavy.py by cp -n from fleet/state/s351/d2356/seat-tools/heavy.py at the stamp (rc 0) and hashed it with shasum -a 256 (equal to runner v3).

**Launch (Tuesday), after the Stamp, with no OXPd pane live but those S3 names, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X163 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2388B_SEAT-X163_oxpd2-onedrive-cut-cells-agents-wording.md'"`. **"Launched" means BOTH, within 5 minutes of the waiter's exit: the pane `Datasec/OXPd2-X163` shows the seat's statusline, AND `<project>/1_Project_Definition/Briefs/2026-12-01_B2388_X163_STATUS.md` exists.** No az. Nothing deploys. **Your commission is THIS file (read-only);** Step 0 copies it unchanged into `1_Project_Definition/Briefs/`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s355 at 18:33 (Read tool, whole kit)
