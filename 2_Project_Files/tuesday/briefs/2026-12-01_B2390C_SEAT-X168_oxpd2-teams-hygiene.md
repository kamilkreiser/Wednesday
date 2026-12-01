From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is lane C of commission B2390 (the next startable lanes after wave B2388): the Teams module's channel-message web address; lanes A (the card path, seat X166), B (Mailflow, seat X167) and D (records, seat R371) are NOT yours, nor are the live seats of wave B2388 (X162, X163, X164, X165, R370).** Every file, folder and branch of yours carries `X168`, `x168` or `b2390-x168`; any `.tools/b*` folder, branch, STATUS or `owner.txt` without it is NOT yours: read it as a claim only, never write it, never break its lock. Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit); **DERIVED** = source reading or arithmetic, not run; **RELAYED** = read in another record; **UNMEASURED** = nobody has; **PREDICTED** = a number this kit expects your run to print, never run by anyone in your setting. Drafted 2026-12-01 by a read-only drafter (Sonnet) for Tuesday s355 (commission B2390, lane C); the drafter's last `date` before writing printed `Tue  1 Dec 2026 18:47:22 AEDT`. **A PRODUCT-AND-TESTS lane with frozen files: one commit on a NEW branch `b2390/x168-teams-address-chars` cut from `main` (BASE, Stamp S2): THREE whole files replaced by their frozen versions (`M` rows), none added, none deleted: one product method of `src/Datasec.Suite.Teams/TeamsMessages.cs` (a check of the characters of the web address, and one private helper), `src/Datasec.Suite.Teams/README.md` (two paragraphs) and `tests/Datasec.Suite.Teams.Tests/TeamsMessageTests.cs` (10 new theory rows, 8 switch cases, two summaries).** **BASE is PREDICTED:** `main` `21764321695af27d50539d0b32dceed20dce7e28` (PR 106 squash), read by `gh api -X GET commits/main` at drafting (MEASURED, the drafter's own command; open pull requests 0); Stamp S2 re-prints it.

## BLUF
1. **Owed item 214, closed in code: the attachment's web address of a channel message is refused (`MalformedFileItem`, no message sent) when the cut text holds any character outside printable ASCII without the space (0x21 to 0x7E).** Before: a leading or trailing space, a tab, a line feed, CR LF, a no-break space and a bidi override were taken and posted as written (the item's symptom, RELAYED). The new rule is the item's own words "refuse a cut text holding a control, white-space or format character (or any character outside printable ASCII without the space)", read as its second form (Q1).
2. **Ten new theory rows, no new test method:** eight in `M05` (a leading space, a trailing space, a tab, a line feed, CR LF, a no-break space, a bidi override, an accented letter: every one a shape the BASE code takes) and two in `M07` (a tail after the action text that holds an accented letter and CR LF is cut away and so is not checked; the first and last printable ASCII characters, the exclamation mark and the tilde, are taken). The item asks for M05 rows for a leading space, a line feed and a tab: those three are among the eight.
3. **Six frozen mutants** (one edit of the new product lines each), one tool of this lane (`teams_lane.py`, kit B2388B's `onedrive_lane.py` with three `M` rows) and the five tools of kit B2374B byte for byte.
4. **Predicted hosted head:** total 3777 (main's 3767 + 10: the Teams test executable runs 169 cells at BASE and 179 at the head), rules 948 (no file added), everything else equal to BASE's (DERIVED; the drafter ran no build, see NOT RUN).
5. **The decision that is Tuesday's at the stamp (Q1):** printable ASCII only (default; the repository's own precedent for a header value) or "control, white-space and format characters only" (alternative; lets an accented letter written raw into a web address through). Which one Microsoft Graph's `webUrl` needs is UNMEASURED: the README now says so and makes the first tenant run read the form.

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY** (stale; read the origin). **Your clone: `<project>/.tools/b2390-x168/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`, branch `b2390/x168-teams-address-chars` cut at Step 1. Lane folder `<project>/.tools/b2390-x168` (`<lane>`; absent at drafting: `ls -d '<project>/.tools/'*x168*` printed no match, MEASURED; the newest `.tools/b*` folders are `b2388-x163`, `b2388-x164`, `b2388-x165`, `b2388c-r370`). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2390C/seat-tools/` (READ and COPY only); `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2390C/` (the drafter's scratch: its evidence files `tree.json`, `pointers.txt`, `counts.out`, `port.out`, `disjoint_out.txt`; READ only, never required: every fact is re-printed by you). **Port block: none.** The cells are calls over an in-process fake handler: no cell binds a socket (DERIVED from `TeamsMessageFake.cs`, `MessageRig`: an `HttpClient` over `FakeUploadGraph`).

**You do NOT** open, comment on or merge a pull request; push any ref but `b2390/x168-teams-address-chars`; push to `main`; force-push (no `--force`, no +, no `--force-with-lease`); amend, reset or rebase a PUSHED commit; change a repository or organisation setting; call Jira; write any file of `<repo>` or of any `<project>/.tools/b*/**` but `<lane>`; write `heavy-slots` or a lock folder but through the runner; change ANY path outside THE OWNED PATHS; write any byte of the three frozen files by hand (only `teams_lane.py` writes them; only `mutants_c3.py` edits a product file for a mutant and undoes it); change a landed test file other than `TeamsMessageTests.cs` as frozen, a csproj or a lock file; add a package, a `ProjectReference` or a project; touch `src/Datasec.Suite.Server/**`, `tests/Datasec.Suite.Server.Tests/**`, `src/Datasec.Suite.Onboarding/**`, `src/Datasec.Suite.Adapters.Oxpd1/**` and their test folders (live seats), `src/Datasec.Suite.Mailflow/**` (lane B), the `Accessories/` and `Callbacks/` folders of the Agents library (lane A and X163), `src/Datasec.Suite.Graph/**`, `contracts/**`, the slnx, the props, `.github/**`, `build/**`, `packaging/**`, `deploy/**`; connect to any printer, device, tenant or host; read anything under `Source_Documents/`, any key folder, the NAS library, `<project>/4_Credentials/.env` or a sibling project; write the project's records; message a human. **No az, no docker, no ssh** beyond what `git` runs for the origin. **No HTTP to any host**, but `gh api -X GET` under the project `GH_CONFIG_DIR` and `git` clone, fetch and push to the origin. Never delete (quarantine to `<lane>/_quarantine/`). Never type cd. **Every name, address and id in the cells is SYNTHETIC (hosts under `example.test`).**

model: **claude-opus-5-5** (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json` line 17, MEASURED `sed -n 17p`; the Sonnet id is `claude-sonnet-5-5` at line 23). Why Opus: `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (MEASURED `sed -n 7p`); the commission's "(Sonnet)" beside this lane is read as the DRAFTER's model and its line "The seat runs on Opus" governs (Q2). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE gate, G2** (`fleet/specs/model-routing.md:109`, row G2 "tests-only, spec-only, docs, config/CI, tooling, and follow-ups whose mechanism a prior gate already measured", MEASURED `sed -n 109p`; this lane is the follow-up of the Teams module's third slice, whose gate measured the same call) (Q2). **Round count: this lane is new (PRIOR WORK); this is round 1 of 2 on lane X168.**

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy). 2. `<project>/CLAUDE.md`. 3. `<project>/1_Project_Definition/CLARIFICATIONS.md`, at least its last six entries whole. 4. `<project>/BACKLOG.md`: items 214 and 215 whole. 5. The headers of THE TOOLS (`sed -n 1,40p`), and `teams_lane.py` WHOLE. 6. In `<clone>` at BASE, whole: `src/Datasec.Suite.Teams/TeamsMessages.cs`, `src/Datasec.Suite.Teams/README.md`, `tests/Datasec.Suite.Teams.Tests/TeamsMessageTests.cs`, `TeamsMessageFake.cs`, `TeamsFake.cs`, `TeamsUploadFake.cs`; `src/Datasec.Suite.Graph/GraphToken.cs` (the precedent of Q1, lines 1 to 30). 7. The three frozen files (`<lane>/gate/files/tm/**`), whole, BEFORE Step 3.
**NOT on your list:** any other kit; any other seat's STATUS; any other lane's branch or clone; the NAS library.

## THE AUTHORITY (quoted, never paraphrased)
- **The lane and every default** are the coordinator's: commission B2390 lane C (RELAYED): "Owned (plan B2388D row 6): `src/Datasec.Suite.Teams/**`, `tests/Datasec.Suite.Teams.Tests/**`. Scope: owed item 214, read WHOLE at source."
- **Owed item 214, whole at `<project>/BACKLOG.md:1603` to `:1609`** (MEASURED `sed -n 1603,1609p`; the drafter read it again at 18:43; item 215 follows at `:1610`). Its text, verbatim:
```
214. - [ ] Teams module: the attachment's web address of a channel message is checked as the platform reads it and then posted as the raw text, so leading or trailing spaces, tabs, line breaks, a no-break space and a bidi override are posted as written
    - Where: `src/Datasec.Suite.Teams/TeamsMessages.cs:216` to `:226` (the cut address checked through the platform's address parse, the raw text returned), and the module's README line on a line break in an address at `src/Datasec.Suite.Teams/README.md:127` to `:129`, at main 07afc5fc, by this pass's read
    - Symptom: Measured by the reader of the review of pull request 83 with a probe against the landed fake (macOS arm64, relayed): an address with a leading or trailing space, a tab, a line feed, CR LF, a no-break space or a U+202E override is taken and posted with those characters; the README says that whether the platform takes an address holding a line break is unmeasured, and it is now measured: it does. Graded Minor, not blocking: nothing posts to a tenant in this lane
    - Why deferred: owed to the second round of the Teams module's third slice, before any tenant run: refuse a cut text holding a control, white-space or format character (or any character outside printable ASCII without the space), with M05 rows for a leading space, a line feed and a tab, and the README line corrected; this item stays open until that round lands
    - Source: the reader of the review of pull request 83, 2026-11-29 (gate G1, round 1 of 2 of the message, GO WITH FINDINGS at c4fa94b): its finding F1 (Minor)
    - Jira: none (searched before filing: `ContentUrlOf` in 0 issues of Jira OXPD2, by this pass)
    - Discovered: 2026-11-29 by the reader of the review of the Teams module's third slice
```
  **The item states what to build in its "Why deferred" line: "refuse a cut text holding a control, white-space or format character (or any character outside printable ASCII without the space), with M05 rows for a leading space, a line feed and a tab, and the README line corrected".** Its "Where" names `TeamsMessages.cs:216` to `:226` and the README line at `:127` to `:129`: at BASE `ContentUrlOf` is declared at `TeamsMessages.cs:216` and its closing brace is `:226`, and the README's line-break bullet starts at `README.md:127` (MEASURED by a program over the BASE blobs, FACTS 2), so the item's pointers hold at BASE exactly.
- **The sibling rule the second form copies** (MEASURED `grep -n` over `src/` at `21764321`): `src/Datasec.Suite.Graph/GraphToken.cs:4` ("It holds only printable ASCII (0x21 to 0x7E, so no space, CR or LF: a header") and `:25` ("A token holds printable ASCII only (0x21 to 0x7E)."); `src/Datasec.Suite.Adapters.Oxpd2/Device/SolutionTokenGrant.cs:24` (`if (b < 0x21 || b > 0x7E)`).
- **The module's own rules** (RELAYED from its README, which you read whole): the attachment's address is the web address with `&action=default` and all that follows cut off (the source app's recipe, A2 call 15), and "must be an absolute https address of at most 8192 characters with no user info; else `MalformedFileItem`" (`README.md:78` to `:80` at BASE). Every statement about Microsoft Graph in it is UNMEASURED or marked so.
- **Landing rule** (`<project>/CLAUDE.md:82`, MEASURED `grep -n -i squash`): Tuesday lands by SQUASH, pinned to the reviewed head. Seats push a branch only.
- **No invented facts; no tool download** (`<project>/CLAUDE.md`, RELAYED). **Every choice inside this lane (D1 to D7, Q1 to Q6) is Tuesday's as coordinator, none the product owner's.**

## THE DECISIONS OF THIS COMMIT (each Tuesday's default; each a Question at the stamp)
- **D1 (Q1): the rule is "every character of the cut text is 0x21 to 0x7E".** One private static method `IsPrintableAscii(string)`, called in `ContentUrlOf` after the length bound and before the platform's address parse. Why this form: it is the item's own second wording, it is provable in one line with no Unicode table (a control, a space, a no-break space, a bidi override and an accented letter all fall outside it), and the repository already holds the same bound for a header value.
- **D2: the check is on the CUT text** (`cleaned`, the text that is posted as written), not on the whole `webUrl`: what the cut removes is never sent. The item says "a cut text". Row `M07` with a tail that holds an accented letter and CR LF pins it; mutant `mCheckBeforeCut` removes it.
- **D3: the three files are frozen whole** (`M` rows of `teams_lane.py`: the BASE blob id is checked before the write), so no seat judgement enters a statement, a comment or a README word.
- **D4 (Q4): ten rows, no new method.** The item asks for three rows in `M05`; the item's own symptom lists seven shapes (a leading or trailing space, a tab, a line feed, CR LF, a no-break space, a bidi override), so `M05` gets eight (the seven, with the space in both positions, plus an accented letter, the shape that tells the two forms of D1 apart) and `M07` two.
- **D5 (Q3): only the message's web address.** The same "Uri.TryCreate then use" pattern sits in `TeamsFiles.ReadSessionAddress` (`TeamsFiles.cs:134` to `:139` at BASE, the upload session's address), and in two other modules (`src/Datasec.Suite.OneDrive/MyDriveFiles.cs:315`, `src/Datasec.Suite.SharePoint/SharePointFiles.cs:249`, MEASURED `grep -n`); none is the item's subject (an address the module sends bytes to, parsed into a `Uri`, is not text posted into a message) and none changes.
- **D6: the README says what is measured and what is not.** The two paragraphs change (the channel-message rule, the Limits bullet on a line break). The platform's address parse takes a space, a tab, a line break, a no-break space and a bidi override (the item's symptom: measured on macOS arm64, RELAYED); whether Graph ever answers an address with a raw non-ASCII character is UNMEASURED, said as such, and the first tenant run is told to read the address form (item 215 already lists "the web address's form and host" for that run).
- **D7: no `InternalsVisibleTo`, no new public member.** `IsPrintableAscii` is private; the Teams tests reach no new member.

## THE OWNED PATHS (closed list, by PROPERTY first; the PARTITION from both sides)
**The property.** In `<clone>`, the diff `BASE..HEAD` (`git diff --name-status --no-renames`) holds exactly 3 rows, all `M`, every path one of `teams_lane.py`'s MANIFEST paths and every byte equal to its MANIFEST sha256: **`python3 -I '<lane>/gate/teams_lane.py' tm check '<clone>' <BASE>` prints `CHECK tm: PASS (3 files)`** (MEASURED on the drafter's rig, see THE TOOLS). No file is added, deleted or renamed; no project file, lock file or shared file changes.
| Path | Status | What | BASE blob id | sha256 of the frozen file |
|---|---|---|---|---|
| `src/Datasec.Suite.Teams/TeamsMessages.cs` | M | `ContentUrlOf` and one new private method | `7b4e1971a0cefbd1c7532308b06eaa4b30bbc6bc` | `e083356813da7ce678e9bda6ac61d5b6093e5e82bd8d556726bd27b25d1f5541` |
| `src/Datasec.Suite.Teams/README.md` | M | the channel-message rule and one Limits bullet | `062f0ae8e76afbe15308ba5eda1176c517cc2481` | `1fe7b3c164212f54cf7f16cde9b81023a22caa6594482def0ea27c235ffc4eef` |
| `tests/Datasec.Suite.Teams.Tests/TeamsMessageTests.cs` | M | 10 theory rows, 8 switch cases, 2 summaries | `ded50f6f19cce600245c4d4c533fcbb36c3d6b90` | `f3d5648a5e6b574b21d62ed6ab1813b52cb26b46571cbd9ff8f2983ad58894e9` |

**NOT yours:** every other path, among them the other 19 files of the two Teams folders (22 blobs at BASE: `git ls-tree -r <BASE> -- src/Datasec.Suite.Teams tests/Datasec.Suite.Teams.Tests` printed 22 rows, and its output hashed to sha256 `c38dec72405c7c925306901c8a38c49c82d58c5a2a3e10ef16ef0f4c2b6761ea`, MEASURED on the drafter's scratch clone at `21764321`; Stamp S2 re-prints both).
**The partition from both sides** (DERIVED from the paths; the program `<d>/tools/disjoint.py` over the 1192-entry tree of `21764321`, `<d>/disjoint_out.txt`, MEASURED 18:41: `pairs 36; overlaps total: 0`, its six planted controls each above their floor):
- **Live seats of wave B2388** (X162 Server folders; X163 `Panel.OneDrive.Tests/OneDriveNameCutTests.cs` and two files of `Agents/Callbacks/`; X164 Onboarding folders; X165 `Adapters.Oxpd1` folders; R370 records): 0 shared paths with the two Teams folders.
- **Lanes A and B of this commission** (X166: `Agents/Accessories/**`, that project's csproj and lock file and its test counterparts; X167: `src/Datasec.Suite.Mailflow/**`, `tests/Datasec.Suite.Mailflow.Tests/**`): 0 shared paths, proved in the same program run (the lanes' owned-path lists are the commission's, RELAYED); 22, 9 and 18 owned blobs at the tree for X168, X166 and X167.
- **Unkitted lanes of plan B2388D** (D6 Graph: `src/Datasec.Suite.Graph/**`; D7 Universal Print): 0 shared paths. **Semantic coupling with D6:** the Teams cells `M09`, `M12` and `M13` go through `GraphClient.SendAsync`'s rules; a landing in `src/Datasec.Suite.Graph/**` is NOT a STOP but is named, and Steps 3 and 5 run again on the new BASE with that layer's changed lines read.
- The shared files (slnx, props, `.github/**`, `build/**`, `contracts/**`, every other `src/**` file, the other test projects): 0. **No project outside the two Teams folders references `Datasec.Suite.Teams` but the slnx** (`git grep -l -F 'Datasec.Suite.Teams'` over the tree at `21764321` listed 22 files: 12 under `src/Datasec.Suite.Teams/`, 8 under `tests/Datasec.Suite.Teams.Tests/`, the slnx and `src/Datasec.Suite.Panel/Apps/Teams/README.md`, which names `TeamsMessages.PostFileAsync` in prose: not owned, not changed; MEASURED).

## SHARED FILES AND MAIN
- **NO line in:** `Datasec.Suite.slnx`, `Directory.Packages.props`, `Directory.Build.props`, `NuGet.config`, `global.json`, `.gitignore`, the root `README.md`, `.github/**`, `build/**`, `contracts/**`, `packaging/**`, `deploy/**`, any other file under `src/` or `tests/`.
- **BASE is `main` as Stamp S2 names it.** At Step 1, print `git ls-tree -r <BASE> -- src/Datasec.Suite.Teams tests/Datasec.Suite.Teams.Tests`: **22 rows at the predicted BASE; its sha256 must equal S2's; the three MANIFEST paths' blob ids must equal the OWNED PATHS table**, or STOP (`teams_lane.py apply` refuses on a blob that differs).
- **Which landings since BASE are a STOP and which are not (the lane runs beside four build seats and may start after more landings):**
  - **STOP, before the rebase:** any change since the predicted BASE in `src/Datasec.Suite.Teams/**` or `tests/Datasec.Suite.Teams.Tests/**` (the frozen files were cut from BASE's blobs); a change to `Directory.Build.props`, `Directory.Packages.props`, `global.json` or a Teams lock file (the build's and the restore's rules move).
  - **Named, NOT a STOP, Steps 3 and 5 again on the new BASE:** a landing in `src/Datasec.Suite.Graph/**` or `tests/Datasec.Suite.Graph.Tests/**` (read the changed lines against cells `M09`, `M12`, `M13`), a change to `.github/workflows/ci.yml` or `build/**` (re-print the CI lines below).
  - **NOT a STOP, and not named beyond one line:** the landings of X162, X163, X164, X165 (Server, OneDrive tests, Agents `Callbacks/`, Onboarding, `Adapters.Oxpd1`), of X166 (`Agents/Accessories/**`), of X167 (Mailflow), records, and of any other path outside the two Teams folders and the Graph layer.
- **Rebase, BEFORE your first push only, and only if `main` moved:** ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY`. After a rebase: Steps 3 and 5 again, `check` against the new BASE, and `hosted3.py` on the new BASE.
- **The CI predicates that judge you** (`.github/workflows/ci.yml` at `21764321`, MEASURED `grep -n -i`; re-print at YOUR BASE): restore `dotnet restore --locked-mode` (`:41`, `:102`); build `dotnet build -c Release --no-restore` (`:43`, `:104`); the test step `dotnet test -c Release --no-build` (`:49` linux with a diagnostic bound, `:107` windows); the two `dotnet publish src/Datasec.Suite.Server` lines (`:79`, `:110`) each followed by `release_guard.py` (`:81`, `:112`); `FLOOR=121` (`:245`); `python3 -I build/repo_rules.py .` (`:252`). **The hosted numbers of `main` `21764321`** (MEASURED by Tuesday's `hosted3.py`, last lines of `fleet/state/s354/main_21764321/hosted3.out`, re-read by the drafter 18:4x: `HOSTED 21764321695af27d50539d0b32dceed20dce7e28: PASS`): `total: 3767` on both legs, `skipped: 4` and `skipped: 21`, `GUARD: clean (34 files)` and `(35 files)`, `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (948 files)`. **Your head's numbers (PREDICTED):** total = S2's total + 9, succeeded + 9 on both legs, rules = S2's rules (no file is added), unit, floor, skipped and both guard counts unchanged (no assembly, no project, no publish file: the Teams assembly is not in the published Server).

## FACTS (re-print each at YOUR BASE)
1. **The origin** (MEASURED `gh api -X GET`, 18:36 to 18:41): `commits/main` = `21764321695af27d50539d0b32dceed20dce7e28`; open pull requests 0; `matching-refs/heads/b2390` 0 rows and `matching-refs/heads/b2388` 0 rows; the recursive tree `43866d18a9652e1ff07536e9f3303b43ce51434b` holds 948 blobs and `truncated` is False (`<d>/tree.json`). `.private` prints `true`.
2. **The sites** (MEASURED by a program over the BASE blobs, `<d>/pointers.txt`): `TeamsMessages.cs` BASE lines 272: `ContentUrlOf` at `:216` (declaration; its summary starts `:211`), the cut at `:219`, `Uri.TryCreate(cleaned` at `:221`, `ReadPost` at `:229`; after the frozen file (294 lines): `ContentUrlOf` at `:218`, `IsPrintableAscii(cleaned)` at `:223`, `Uri.TryCreate(cleaned` at `:224`, the new method at `:237` and its test at `:241`, `ReadPost` at `:251`. `README.md` BASE 148 lines: the channel-message rule at `:78`, the line-break bullet at `:127` (after: 156 lines, `:130`). `TeamsMessageTests.cs` BASE 324 lines: `M05` at `:115`, `M07` at `:159`, the `weblong` row at `:114` and its case at `:318`, `ItemShape` at `:296` (after: 350 lines, `M05` `:127`, `M07` `:177`, `ItemShape` `:314`).
3. **The landed cells that pin the OLD answers** (MEASURED, a program over every `.cs` file of `tests/` at `21764321`, 260 files): `webUrl` and `ContentUrl` (any case) are named in the Teams test folder (`TeamsMessageTests.cs` 11 lines, `TeamsMessageFake.cs` 3 lines, MEASURED `<d>/counts.out`) and in `SharePointFakes.cs` and `SharePointTests.cs` of `SharePoint.Tests`, a different module that names no Teams type; `TeamsMessages` is named in 0 test files outside `tests/Datasec.Suite.Teams.Tests`. **Every landed cell that posts a message (`M01`, `M02`, `M10`, `M11`, `M12`, `M13` and the `M07` rows) uses a web address of printable ASCII only** (the fake's `WebUrl`, `https://files.example.test/sites/synthetic/General/scan-0001.pdf?web=1&action=default&mobileredirect=true`, and the `M07` rows; a Python port of the predicate (`<d>/tools/port.py`, `<d>/port.out`) over the fake's address, the four landed `M07` rows and the four landed `M05` address shapes printed True for each, MEASURED), so **no landed cell changes its answer: none may turn red** (a red of one is a STOP). The landed `M05` rows `webhttp`, `webrelative`, `webuserinfo` and `weblong` are ASCII too and keep their refusals from the code that refused them before. **No test reads a README or a doc comment:** 75 of the 260 test files open a file or a folder (a program over `File.Read*`, `File.Open*`, `File.Exists`, `File.WriteAll*`, `Directory.Enumerate*`, `Directory.Get*`, `new FileStream`; control: `HostCellTests.cs` is in the set); none of them is in `tests/Datasec.Suite.Teams.Tests`, and `README` occurs in 4 comment lines of test files outside it, none naming the Teams module (DERIVED from the reading line only: a reader whose path is built in a helper would escape this regex, UNMEASURED, so the seat re-runs it at BASE and reads each helper).
4. **The cell census** (MEASURED, indented, per file, the pattern `^[ \t]+\[Fact` and the like; column-1 `[` lines 0 in all four): `SkeletonTests.cs` Fact 1; `TeamsTests.cs` Fact 5, Theory 8, InlineData 50; `TeamsUploadTests.cs` Fact 6, Theory 5, InlineData 42; `TeamsMessageTests.cs` Fact 4, Theory 9, InlineData 61. **BASE `Total: 169`** (DERIVED: 16 facts + 153 InlineData rows; xunit counts each row; PREDICTED, never run).
5. **The arithmetic, recounted by program** (MEASURED, `<d>/counts.out`, the indented pattern over the frozen file and over BASE's blob; column-1 `[` lines 0): InlineData lines in the frozen `TeamsMessageTests.cs` 71 against 61 at BASE, so 10 new rows (8 in `M05`, 2 in `M07`), Fact 4 and Theory 9 in both; Teams.Tests head `Total: 179` = 169 + 10 (PREDICTED), hosted total = S2's + 10.
6. **Toolchain by PATH:** `<project>/.tools/dotnet/dotnet` `10.0.404` (MEASURED `--version` at 18:41; `global.json` pins `10.0.404` with `rollForward` `disable`, RELAYED from kit B2388B FACTS 6). Use it as `DOTNET_ROOT` and first on `PATH` (the runner does, token for token from kit B2259's HEAVY). gitleaks `8.30.1` and local CodeQL NOT runnable: RELAYED from kit B2359 FACTS 5. The test framework is xunit.v3 (the Teams test csproj's one `PackageReference`, MEASURED by reading). `TreatWarningsAsErrors` is true (`Directory.Build.props`, MEASURED by reading), so a warning in the frozen C# is a build failure: **a compile error or a warning is `STOPPED: NEEDS TUESDAY <message>`, never an edit of a frozen file.**
7. **The machine at drafting** (MEASURED 18:41): `LC_ALL=C uptime` load averages `8.97 11.32 8.79`; `heavy-slots` holds `2` and a line feed (`od -c`); four seats (X162 to X165) hold the two heavy slots, so this lane starts when they finish.

## PRIOR WORK (read by the drafter)
| Where | What it gives | Kept or not |
|---|---|---|
| The Teams module's third slice (pull request 83, landed) and owed item 214 | the code and cells this lane changes | READ whole; no landed cell changes its answer |
| Kit B2388B (lane of seat X163) | the form, `onedrive_lane.py`'s shape, the tools | the form, the five tools byte for byte, `teams_lane.py` and the mutant rows file the drafter's |
**PRIOR-WORK CHECK (Step 1):**
- `matching-refs/heads/b2390` must list no `b2390/x168` branch; no pull request from one.
- `git -C '<clone>' grep -c -F 'IsPrintableAscii' HEAD -- src tests` finds nothing, rc 1 (control: `git grep -c -F 'ContentUrlOf' HEAD -- src` prints a count of 1 file with 3 lines, the drafter's read at `21764321`).
- `git -C '<clone>' grep -c -F 'weblead' HEAD -- tests` finds nothing, rc 1 (control: `git grep -c -F 'weblong' HEAD -- tests` prints 2 for `TeamsMessageTests.cs`).

Print the table (`ALREADY-ON-MAIN`, `WORK`) with the line that proves each row.

## THE CODE (FROZEN in `files/tm/src/Datasec.Suite.Teams/TeamsMessages.cs`)
The frozen text, as `diff` of BASE's blob against the frozen file (MEASURED by `git diff -U2` on the drafter's scratch rig at `21764321`; the seat's `check` pins the bytes). **No other statement of the file changes.** **The drafter ran NO build** (the C# below was never compiled: NOT RUN; the compile is YOUR Step 3, and a compile error is possibly the kit's: say exactly what the compiler printed).
```
--- a/src/Datasec.Suite.Teams/TeamsMessages.cs
+++ b/src/Datasec.Suite.Teams/TeamsMessages.cs
@@ -211,6 +211,8 @@ public sealed partial class TeamsMessages
     /// <summary>
     /// The web address with <see cref="ActionDefault"/> and all that follows cut off (the text as written when it holds
-    /// none), when what is left is an absolute https address of at most <see cref="MaxAddressLength"/> characters with
-    /// no user info; else null. Its host is not bound: which hosts Microsoft names in a web address is UNMEASURED.
+    /// none), when what is left is of at most <see cref="MaxAddressLength"/> characters, holds only printable ASCII
+    /// without the space (see <see cref="IsPrintableAscii"/>) and is an absolute https address with no user info; else
+    /// null. The text that is left is the text posted, as written, so it is the text that is checked (what the cut
+    /// removes is not checked). Its host is not bound: which hosts Microsoft names in a web address is UNMEASURED.
     /// </summary>
     private static string? ContentUrlOf(string webUrl)
@@ -219,4 +221,5 @@ public sealed partial class TeamsMessages
         string cleaned = cut < 0 ? webUrl : webUrl[..cut];
         return cleaned.Length <= MaxAddressLength
+            && IsPrintableAscii(cleaned)
             && Uri.TryCreate(cleaned, UriKind.Absolute, out Uri? address)
             && string.Equals(address.Scheme, Uri.UriSchemeHttps, StringComparison.Ordinal)
@@ -226,4 +229,23 @@ public sealed partial class TeamsMessages
     }
 
+    /// <summary>
+    /// True when every character of the text is printable ASCII without the space, 0x21 to 0x7E: so no control, no
+    /// white space (a space, a tab, a line break, a no-break space), no format character (a bidi override) and nothing
+    /// beyond ASCII. The platform's address parse alone takes some of them (a space, a tab or a line break at an end, a
+    /// no-break space; measured on macOS arm64 only), so this rule is the module's own.
+    /// </summary>
+    private static bool IsPrintableAscii(string text)
+    {
+        foreach (char c in text)
+        {
+            if (c < '!' || c > '~')
+            {
+                return false;
+            }
+        }
+
+        return true;
+    }
+
     /// <summary>The answer to the post: a JSON object whose <c>id</c> is 1 to 64 ASCII letters or digits (this module's own rule); else null.</summary>
     private static ChannelPost? ReadPost(ReadOnlyMemory<byte> body)
```
Why each line: `ContentUrlOf` keeps its order (cut, then length, then the platform's parse, then https, then no user info) and gains one test between the length and the parse; the helper walks the characters once and answers false at the first one below `!` (0x21) or above `~` (0x7E), so it also refuses DEL (0x7F). The empty text passes the helper and is refused by `Uri.TryCreate` as before. A Python port of the helper over the eight new `M05` shapes refused all 8, and over the six `M07` addresses (the four landed and the two new) accepted all 6 after the cut (MEASURED, `<d>/port.out`; controls: the same port with the check applied to the whole text before the cut refused the accented-letter row and no other, with the lower bound at the space it refused 6 of the 8, with the upper bound at U+00FF it refused 6 of the 8). **That is the drafter's reading in a second language, not the C# compiler.**

## THE TEXTS (FROZEN in `files/tm/src/Datasec.Suite.Teams/README.md`)
```
--- a/src/Datasec.Suite.Teams/README.md
+++ b/src/Datasec.Suite.Teams/README.md
@@ -77,6 +77,9 @@ this has been measured against Microsoft Graph.
   hexadecimal digits separated by hyphens anywhere in the eTag (kept as written, no change of case); an eTag without
   one is `MalformedFileItem`. The attachment's address is the web address with `&action=default` and all that
-  follows cut off (as written when it holds none), and must be an absolute https address of at most 8192 characters
-  with no user info; else `MalformedFileItem`. The answer to the
+  follows cut off (as written when it holds none), and must be of at most 8192 characters, hold only printable
+  ASCII without the space (0x21 to 0x7E, so no space, tab, line break, no-break space, bidi override or any other
+  character beyond ASCII, at either end or inside) and be an absolute https address with no user info; else
+  `MalformedFileItem`. The check is on the cut text, which is the text posted as written; what the cut removes is
+  not checked. The answer to the
   post must be a JSON object whose `id` is 1 to 64 ASCII letters or digits; else `MalformedMessage` (the message may
   have been posted). The result is a `ChannelPost` (`MessageId`). The post goes through the Graph layer by its method's
@@ -126,6 +129,11 @@ this has been measured against Microsoft Graph.
   address is not bound to a host; a web address whose action text starts with `?action=default` is not cut (the source
   app cuts `&action=default`); a line break in a web address is not handled as the source app's cut handles it (its
-  cut stops at a line break and keeps what follows; here such an address is cut to its end, and whether .NET takes an
-  address holding a line break is UNMEASURED). What Graph answers to the post, and the form of a message id, are
+  cut stops at a line break and keeps what follows; here the address is cut at the action text, and a text left
+  holding a line break is refused as above). The platform's address parse takes a space, a tab, a line break, a
+  no-break space and a bidi override in an address (measured against the tests' fake on macOS arm64 before the
+  character rule, relayed), so the character rule is what refuses them. Whether Microsoft Graph ever answers a web
+  address holding a character beyond printable ASCII (a name with an accent written in a path, not percent-encoded)
+  is UNMEASURED: such an address is refused here and no message is posted (it fails closed), so the first tenant run
+  must read the form of the web address. What Graph answers to the post, and the form of a message id, are
   UNMEASURED (the tests' fake answers 201 with an id of digits).
 - After a 429 or a 503 on the message post the Graph layer does not send it again (`NotResent`): whether the service
```
Why each sentence says what it says: the rule's first paragraph states what the code does; "measured against the tests' fake on macOS arm64 before the character rule, relayed" is the item's own symptom ("Measured by the reader of the review of pull request 83 with a probe against the landed fake (macOS arm64, relayed)"); "Whether Microsoft Graph ever answers a web address holding a character beyond printable ASCII ... is UNMEASURED" is true of this project (no tenant has been called); the line that said ".NET takes an address holding a line break is UNMEASURED" is replaced because the item records it as measured. The README grows by 8 lines, so the Limits bullet moves from line 127 to 130 (DERIVED: 3 inserted lines above it in the first hunk).

## THE CELLS (FROZEN in `files/tm/tests/Datasec.Suite.Teams.Tests/TeamsMessageTests.cs`)
Every address is under `example.test`. Each new `M05` shape is one the BASE code takes (the item's symptom, RELAYED), so it is red at BASE by the item's own measurement and green after the frozen product file. The edit, as `diff`:
```
--- a/tests/Datasec.Suite.Teams.Tests/TeamsMessageTests.cs
+++ b/tests/Datasec.Suite.Teams.Tests/TeamsMessageTests.cs
@@ -93,5 +93,9 @@ public class TeamsMessageTests
     }
 
-    /// <summary>A file read again that is not the file given, in the drive and folder given, with an eTag GUID and an https web address, sends no message.</summary>
+    /// <summary>
+    /// A file read again that is not the file given, in the drive and folder given, with an eTag GUID and an https web
+    /// address of printable ASCII without the space (a space, a tab, a line break, a no-break space, a bidi override or
+    /// an accented letter in the address), sends no message.
+    /// </summary>
     [Theory]
     [InlineData("notjson")]
@@ -113,4 +117,12 @@ public class TeamsMessageTests
     [InlineData("webuserinfo")]
     [InlineData("weblong")]
+    [InlineData("weblead")]
+    [InlineData("webtrail")]
+    [InlineData("webtab")]
+    [InlineData("weblf")]
+    [InlineData("webcrlf")]
+    [InlineData("webnbsp")]
+    [InlineData("webbidi")]
+    [InlineData("webaccent")]
     public async Task M05_a_file_read_again_it_cannot_take_sends_no_message(string shape)
     {
@@ -151,5 +163,9 @@ public class TeamsMessageTests
     }
 
-    /// <summary>The attachment's address is the web address with the action text and all after it cut off, or the web address as written when it holds none.</summary>
+    /// <summary>
+    /// The attachment's address is the web address with the action text and all after it cut off, or the web address as
+    /// written when it holds none; the text that is left is checked, so what the cut removes may hold any character, and
+    /// the first and the last printable ASCII character (the exclamation mark, the tilde) are taken.
+    /// </summary>
     [Theory]
     [InlineData("https://files.example.test/s/scan-0001.pdf?web=1&action=default&mobileredirect=true", "https://files.example.test/s/scan-0001.pdf?web=1")]
@@ -157,4 +173,6 @@ public class TeamsMessageTests
     [InlineData("https://files.example.test/s/scan-0001.pdf?a=1&action=default", "https://files.example.test/s/scan-0001.pdf?a=1")]
     [InlineData("https://files.example.test/s/scan-0001.pdf?action=default&b=1", "https://files.example.test/s/scan-0001.pdf?action=default&b=1")]
+    [InlineData("https://files.example.test/s/scan-0001.pdf?web=1&action=default&name=\u00E9\r\n", "https://files.example.test/s/scan-0001.pdf?web=1")]
+    [InlineData("https://files.example.test/s/~scan-0001.pdf?web=!1", "https://files.example.test/s/~scan-0001.pdf?web=!1")]
     public async Task M07_the_web_address_is_cut_at_the_action_text(string webUrl, string expected)
     {
@@ -317,4 +335,12 @@ public class TeamsMessageTests
             case "webuserinfo": o["webUrl"] = "https://user@files.example.test/s/scan-0001.pdf"; break;
             case "weblong": o["webUrl"] = "https://files.example.test/" + new string('a', TeamsMessages.MaxAddressLength); break;
+            case "weblead": o["webUrl"] = " https://files.example.test/s/scan-0001.pdf"; break;
+            case "webtrail": o["webUrl"] = "https://files.example.test/s/scan-0001.pdf "; break;
+            case "webtab": o["webUrl"] = "https://files.example.test/s/scan-0001.pdf\t"; break;
+            case "weblf": o["webUrl"] = "https://files.example.test/s/scan-0001.pdf\n"; break;
+            case "webcrlf": o["webUrl"] = "https://files.example.test/s/scan-0001.pdf\r\n"; break;
+            case "webnbsp": o["webUrl"] = "https://files.example.test/s/scan-0001.pdf\u00A0"; break;
+            case "webbidi": o["webUrl"] = "https://files.example.test/s/scan-\u202E0001.pdf"; break;
+            case "webaccent": o["webUrl"] = "https://files.example.test/s/scan-\u00E9.pdf"; break;
             default: throw new ArgumentOutOfRangeException(nameof(shape));
         }
```
| Cell row | Arrangement | Asserts (the cell's own assertion, unchanged) |
|---|---|---|
| `M05` `weblead` | the file read again has a `webUrl` with a leading space | `MalformedFileItem`, page 0, item 0, one request |
| `M05` `webtrail`, `webtab`, `weblf`, `webcrlf` | a trailing space, tab, line feed, CR LF | the same |
| `M05` `webnbsp`, `webbidi`, `webaccent` | a trailing no-break space, a bidi override inside the path, an accented letter inside the path (written as `\u` escapes: **the frozen file holds no byte above 0x7E**) | the same |
| `M07` row 5 | a tail after the action text that holds an accented letter and CR LF | the posted `contentUrl` is the text before the action text |
| `M07` row 6 | an address holding `~` in the path and `!` in the query | the posted `contentUrl` equals the address |
**Counts:** `Datasec.Suite.Teams.Tests  Total: 179, Errors: 0, Failed: 0` (PREDICTED, FACTS 4 and 5). Write `<lane>/scratch/cells.txt` at Step 3 (indented `[Fact`, `[Theory`, `[InlineData` per test file, BASE's and yours; column-1 0).

## THE MUTANTS (FROZEN: `<lane>/gate/rows_teams.json`, sha256 in THE TOOLS; never edited, never copied into `<clone>`)
One suite `tm` (the Teams test project: 38 cell labels, 1 + 13 + 11 + 13, recounted by program). Each row is ONE edit of `TeamsMessages.cs` whose OLD text occurs once in the FROZEN file (MEASURED: `mutants_c3.py apply` and `undo` RAN on the drafter's rig after `teams_lane.py tm apply`: 6 applies, `undone: ... equal True` 6 times, the tree equal to the frozen state after; `--list` printed last `LIST: 6 mutants, 1 suites, 38 cells`). **A mutant is applied to the tree AFTER `teams_lane.py apply`** (Step 4).
| Name | The edit | Expected red (at least) | Row-level reading (no verdict) | Drafter's red |
|---|---|---|---|---|
| `mAsciiCheckOff` | the call `IsPrintableAscii(cleaned)` becomes a call on the empty text: the BASE behaviour | `M05` | all 8 new shapes whose platform parse takes them: the red-first proof | DERIVED, NOT RUN |
| `mSpaceTaken` | the lower bound `!` becomes the space | `M05` | `weblead`, `webtrail` | DERIVED, NOT RUN |
| `mBeyondLatin1Taken` | the upper bound `~` becomes U+00FF | `M05` | `webnbsp`, `webaccent` (the bidi override is above U+00FF and stays refused) | DERIVED, NOT RUN |
| `mCheckBeforeCut` | the text checked is the whole `webUrl`, not the cut text | `M07` | the `M07` accented-letter row | DERIVED, NOT RUN |
| `mTildeRefused` | the upper bound `~` becomes `}` | `M07` | the `M07` edge row | DERIVED, NOT RUN |
| `mBangRefused` | the lower bound `!` becomes `"` | `M07` | the `M07` edge row | DERIVED, NOT RUN |
**The run's last line must read `MUTANTS: 6 of 6 MATCH, 6 of 6 undone equal`** (PREDICTED; no mutant of this rows file has been built by anyone). **A mutant that does not MATCH is `STOPPED: NEEDS TUESDAY <name> <reds>`;** you change no row and no cell. (Other landed cells may turn red under a mutant only if they are in the suite's 38 labels.) **Row-level reading (information, never a stop):** after the run, for each mutant print, from `<lane>/logs/mt-<name>.log`, the `[FAIL]` lines that hold each listed shape's literal (`grep -c -F`; control: the same count for a shape that must not fail under that mutant is 0); a listed shape that does NOT fail under its mutant is NAMED in STATUS (the platform's own parse already refuses it, a fact about .NET), the cell stays.
**Known survivor, named (DERIVED):** a mutant that moves the upper bound from `~` to U+007F (taking only DEL) is killed by no cell: no row holds DEL, and whether the platform's parse takes DEL is UNMEASURED. It is in OUTSIDE THE FRAME, not a cell to add.

## THE REQUIRED SECTION: what is each property handed that is NOT the tested shape?
**The properties:**
- (P1) a cut text holding a character outside 0x21 to 0x7E, at the start, the end or inside, is refused with `MalformedFileItem` and sends no message (the item's six symptom shapes plus an accented letter);
- (P2) a cut text of printable ASCII, the first (`!`) and the last (`~`) included, is taken and posted as written;
- (P3) the check is on the text that is posted: what the cut removes is not checked;
- (P4) no landed cell changes its answer, no file outside THE OWNED PATHS changes, and the two summaries and the README say what the code does and what is unmeasured.

**At least these shapes;** any other you meet: name it in STATUS with its cell or a named limit; add no cell.
**OUTSIDE THE FRAME (name each in STATUS BY READING, or UNMEASURED; no new cell):**
- (i) what Microsoft Graph really puts in `webUrl` (percent-encoded, or raw non-ASCII for a name with an accent, a space): UNMEASURED; under the default the module fails closed on a raw non-ASCII address; the first tenant run reads it;
- (ii) printable ASCII that is not a valid address character (a backslash, `<`, `>`, a quote, `{`, `|`): the platform's parse decides, the text is posted as written; not changed;
- (iii) DEL (0x7F) and the C1 controls: refused by the helper (above `~`), no cell holds either (the survivor above);
- (iv) the host, the fragment and the port: not bound, as before; an address `https://x` with no path is taken;
- (v) a lone surrogate in the text: refused by the helper (above `~`); the JSON reader's own handling (`InvalidOperationException` caught in `ReadItem`) is unchanged;
- (vi) the upload session's address (`TeamsFiles.ReadSessionAddress`) and the two sibling modules' address readers: the same pattern, not changed (D5, Q3);
- (vii) the length bound counts UTF-16 units, as before; the helper runs after it.

**Platform:** no cell returns early on any platform. **ONE hosted leg red alone is `STOPPED: NEEDS TUESDAY <leg> red alone on <cell>`** (a leg-only red would be a difference in the platform's address parse, which is the one thing this lane's rows lean on for their red-first proof).

## THE CONTROLS
- **Green on BASE (Step 3, after the apply):** the Teams test executable `Total: 179`, `Failed: 0` (PREDICTED); the whole solution `failed: 0` (PREDICTED). A compile error, a warning or a red cell is `STOPPED: NEEDS TUESDAY <cell> <message>`; **never edit a frozen file**.
- **Red under the mutants (Step 4):** the cells named in THE MUTANTS red under each row. `mAsciiCheckOff` is the red-first proof: the new `M05` rows are written against code that takes them at BASE.
- **A red of a landed cell outside THE MUTANTS' expected sets, or a red on the frozen tree itself, is a STOP.**
- **Selectors: NONE.** Every run is the whole solution or the test executable whole (`'<clone>/tests/Datasec.Suite.Teams.Tests/bin/Release/net10.0/Datasec.Suite.Teams.Tests' -noColor`, through `heavy.py`, its `Total:` line printed). **A `Total:` of 0, or none, is a STOP.**

## THE TOOLS (`<src>`: copy, check, run unchanged)
`<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2390C/seat-tools/`. Five programs copied by the drafter from kit B2388B's tools (`cp -n`; the same five sha256 as that kit lists, MEASURED `shasum -a 256`); `teams_lane.py`, `files/tm/`, `rows_teams.json` and `message.txt` are the drafter's; `heavy.py` is placed by Tuesday (S8). Their sha256 (a difference is a STOP):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
4186d5531c3362b02fa055230e7e04a9a1a1e07156dd958f2128aedd5ce9e091  teams_lane.py
d894f611d8216527cf08e0eec1c3b2010f3c695d2a5572804aae515361d7c155  rows_teams.json
a79e352a051c1cf8d39d32b866737e6b05f50df05223df478e9344d757412c5a  message.txt
HEAVY-SHA (Stamp S8)                                                 heavy.py
```
**`teams_lane.py --self` must print last `SELF: 3 of 3 equal`** (MEASURED): it hashes every frozen file of `files/tm/` against the MANIFEST inside it, so its own sha256 pins every byte you apply. **Each tool's real-input path, as the drafter RAN it (MEASURED, on a scratch clone `<d>/rig` of the origin at `21764321`, local, no push URL used):**
- `teams_lane.py tm apply ... --dry-run` printed `DRY-RUN tm: 0 would be added, 3 would be replaced`; the apply printed `APPLIED tm: 0 added, 3 replaced, 3 in the manifest`; `check` printed `CHECK tm: PASS (3 files)`; `git diff --stat` then listed the 3 `M` files (64 insertions, 8 deletions) and `status --porcelain` 3 ` M` rows.
- Its controls FIRED: `check` BEFORE the apply printed `CHECK tm: FAIL 3`; a second `apply` printed `APPLY tm: REFUSED 4` (three blobs not the base blobs, and the work tree not clean); one byte appended to a frozen text printed `CHECK tm: FAIL 1` and, removed again, `CHECK tm: PASS (3 files)`; `check-range` over BASE..BASE printed `CHECK tm: FAIL 3`.
- `mutants_c3.py`: `--list`, `apply` and `undo` RAN on real input (6 applies, 6 undone, equal); its `run` verb was NOT run by the drafter, and RAN on real input in kit B2374B's lane (RELAYED: a gate read that lane's `mutants-run.out` whole).
- `words.py --control` printed `CONTROL FIRED: 13 of 13` (MEASURED); `words.py` over the 3 frozen files printed `WORDS: clean (3 files)` and over `message.txt` `WORDS: clean (1 files)` (MEASURED).
- `python3 -I -B build/repo_rules.py` over the drafter's rig with the three frozen files applied (not committed) printed `RULES: clean (948 files)` (MEASURED; its source-documents half NOT RUN here).
- `hosted3.py`, `clone.py` and `run_step.py`: NEVER RUN by this drafter; each ran in kit B2374B's lane (RELAYED).
- **The lane's working-directory form:** every tool above takes ABSOLUTE paths (`<clone>`, `<lane>`, `<src>`), none reads a relative path. The only relative paths are the ones `heavy.py` and `mutants_c3.py` hand to `dotnet` (a csproj under `tests/...`, `src/Datasec.Suite.Server`, `out/...`) and to `python3 -I build/...`: they resolve against heavy.py's fourth argument, the working folder, which for EVERY job of this lane is `<clone>` (never `<lane>`, never `<repo>`).

## THE WORK
0. **Step 0 and STATUS-NOW** into `<project>/1_Project_Definition/Briefs/2026-12-01_B2390_X168_STATUS.md`.
   - FIRST line `PROGRESS B2390-X168: PENDING`, written within your first 5 minutes.
   - **The REFUSE checks come FIRST.**
   - Copy the kit into `Briefs/` as `2026-12-01_B2390_X168_oxpd2-teams-hygiene.md` (`cp -n`, `cmp`, sha256, 0 unfilled slots).
   - Print `date`, `LC_ALL=C uptime` and `df -g`.
   - **Target READY = Step 0 + 210 minutes; the branch push by Step 0 + 180, or STOP; HARD STOP = Stamp S7.**
   - The LAST line is a `WORKING:` line, updated after each step. STATUS is built whole and `os.replace`d.
1. **PRIOR-WORK CHECK, then setup** (kit B2388B Step 1's form, with these names):
   - `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`. Then `cp -Rc '<src>' '<lane>/gate'`, and the sha256 values of THE TOOLS (with S8's): STOP unless all are equal. `teams_lane.py --self`: `SELF: 3 of 3 equal`, or STOP.
   - `words.py --control`: its last line must start `CONTROL FIRED: 13 of 13`.
   - The toolchain (FACTS 6). `gh api -X GET repos/datasecau/OXPd_2 --jq .private` must print `true`.
   - `clone.py '<clone>' seat`: three `equals the checkout's: True`. `rev-parse HEAD` must equal S2. `status --porcelain` 0 lines.
   - **The Teams folders' 22 `ls-tree` rows must hash to S2's sha256 and the three MANIFEST paths' blob ids must equal the OWNED PATHS table, or STOP.**
   - `switch -c b2390/x168-teams-address-chars`.
   - **BASE's hosted run:** Tuesday's own run of `21764321` is in S2; read it, and run your own `hosted3.py` only if S2's BASE differs (its last line must be `HOSTED <BASE>: PASS`, or STOP).
   - **BASE's local runs (HEAVY):** the locked restore with `CI=true` (rc 0, then 0 porcelain lines); the build (`0 Warning(s)`, `0 Error(s)`); the Teams test executable whole: `Total: 169` (DERIVED).
   - Write `predictions.txt` (sha256 printed) BEFORE any change: `CHECK tm: PASS (3 files)`; `Total: 179` with `Failed: 0`; `failed: 0`; `6 of 6` MATCH; `RULES: clean (<S2 rules> files)`; `HOSTED <sha40>: PASS`.
2. **READ WHAT YOU BUILD ON** (READ WHOLE items 4 to 7). Write `<lane>/scratch/reading.md`: each FACTS-2 pointer at YOUR BASE by `grep -n -F` (a pointer not found is a STOP; a moved line is followed and named); each mutant row's OLD text by `grep -c -F` in the FROZEN file (must be 1); the `ci.yml` restore, test, publish and `FLOOR=` lines; FACTS 3's reader census re-run by your own program over `tests/` (every file that opens a file, with the paths it opens). **If the source differs from this kit, follow the source and say so under DEVIATIONS.**
3. **THE FROZEN TREE, GREEN.**
   - `teams_lane.py tm apply '<clone>' --dry-run`: last line `DRY-RUN tm: 0 would be added, 3 would be replaced`.
   - `teams_lane.py tm apply '<clone>'`: last line `APPLIED tm: 0 added, 3 replaced, 3 in the manifest`.
   - `git diff --stat` lists exactly the 3 `M` paths (64 insertions, 8 deletions) and `git status --porcelain` lists exactly the 3 ` M` rows.
   - HEAVY build (`0 Warning(s)`, `0 Error(s)`). The Teams executable whole: `Total: 179`, `Failed: 0`. The whole solution `failed: 0` with `TIMEOUT=1800` (a hang in `Server.Tests` is not this lane's: `STOPPED: NEEDS TUESDAY Server.Tests hang <cell>`, never a re-run).
   - Write `cells.txt`.
4. **RED UNDER THE MUTANTS:**
   - Print the sha256 of `<lane>/gate/rows_teams.json` into STATUS and `predictions.txt` (it must equal THE TOOLS').
   - `mutants_c3.py '<lane>/gate/rows_teams.json' --list`: last line `LIST: 6 mutants, 1 suites, 38 cells`, or STOP.
   - One `run` call (`mutants_c3.py '<lane>/gate/rows_teams.json' '<clone>' '<lane>/keep' run '<lane>' 'B2390 seat X168'`). Its last line must read `MUTANTS: 6 of 6 MATCH, 6 of 6 undone equal`.
   - The row-level reading of THE MUTANTS, printed.
   - Then `teams_lane.py tm check '<clone>' <BASE>`: `CHECK tm: PASS (3 files)`; `git diff --stat` unchanged from Step 3; the build and the Teams executable once more, `Failed: 0`.
5. **THE CHAIN as the runner runs it** (kit B2388B Step 5's form):
   - `git add` of exactly the 3 MANIFEST paths (by name, never `-A`); `git diff --cached --name-status <BASE>` prints 3 `M` rows.
   - The locked `--force` restore with `CI=true`, every lock file equal to its hash at BASE (`git diff --stat -- '*.json'` prints nothing).
   - Build; the whole solution `failed: 0`; the two `dotnet publish` lines of `ci.yml` into `<lane>/out/{linux,windows}`.
   - `release_guard.py` on each; print both `GUARD:` lines and the file list's difference against a publish of BASE: **no difference** (DERIVED: no project the Server references changes: the 22-file list of the partition names no Server file); any difference is a STOP.
   - `unittest discover -s build/tests` (`Ran <S2's unit> tests`, `OK`).
   - `repo_rules.py` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'`: `RULES: clean (<S2's rules> files)`.
6. **CHECKS before the commit:**
   - (1) `teams_lane.py tm check '<clone>' <BASE>`: `CHECK tm: PASS (3 files)` (re-fire one control: `tm check-range '<clone>' <BASE> <BASE>` must print `CHECK tm: FAIL 3`).
   - (2) every cell label of THE CELLS by `grep -n -F` in its file (a label not found is a STOP): the eight shapes `weblead`, `webtrail`, `webtab`, `weblf`, `webcrlf`, `webnbsp`, `webbidi`, `webaccent` each on exactly 2 lines of `TeamsMessageTests.cs` (the row and its case); control: `weblong` on exactly 2.
   - (3) `words.py` over the 3 changed files and the commit message: `WORDS: clean (4 files)`.
   - (4) B-number (`B2[0-9]{3}`) and three-digit seat id (`X1[0-9]{2}`) counts 0 over the three files and the commit message, underscore-aware: pattern `(?<![A-Za-z0-9])(B2[0-9]{3}|X1[0-9]{2})(?![0-9A-Za-z])` after splitting on `_` first; controls `_B2390_` and `_X168_` FIRE.
   - (5) bytes above 0x7E in the three files: 0 (a program; control: a planted `e` with an acute accent in a copy is counted, at least 1), and no tab character in the test file.
   - Then the scanner (gitleaks, kit B2259 Step 6 (b)) and `CodeQL local: NOT RUN`.
7. **Commit, push by sha, the hosted run** (kit B2388B Step 7, its names changed):
   - ONE commit with EXACTLY the message in `<lane>/gate/message.txt` (sha256 in THE TOOLS; `git commit -F`; `words.py` clean over it, MEASURED; its subject is 208 characters, MEASURED `len`). Its text, whole:
     ```
OXPd Teams module: the web address of a channel message's attachment is refused when it holds a space, a control, a format character or anything beyond printable ASCII; cells for each and the README corrected

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
     ```
   - `git log --format='%h %ae | %ce'` shows ONE row whose two addresses equal the clone's `user.email` (compared in-process); the repo's own identity only, never `git -c user.name` or `user.email`, never `GIT_AUTHOR_*` or `GIT_COMMITTER_*`.
   - The neutral scan; `merge-base --is-ancestor origin/main HEAD` rc 0.
   - Push by sha to `refs/heads/b2390/x168-teams-address-chars` (no force). Read back by `gh api -X GET`: `ahead_by` 1, `behind_by` 0.
   - `hosted3.py <sha40> ... --wait` with S2's numbers moved by this lane (`--total <S2 + 10>`, the rest S2's: `--rules` S2's, `--skipped-linux 4 --skipped-windows 21 --unit 121 --floor 121 --guard-linux 34 --guard-windows 35`), last line `HOSTED <sha40>: PASS`. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.**
8. **CONTEXT BAND AND HANDOVER** (kit B2259 Step 8): at about 70% context, start no new step. At about 75%, stop at a safe boundary (files whole, processes stopped by pid, ports free) and write `<project>/1_Project_Definition/Briefs/2026-12-01_B2390_X168_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps), last line `HANDOVER B2390-X168: next <step> | done <steps>`.
9. **STATUS sections:** Step 0 | Toolchain | BLUF | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS | PREDICTIONS | THE READING | THE FROZEN TREE | THE CELLS (every label by `grep -n`) | THE MUTANTS (with the row-level reading) | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish is EXACTLY one of:** `READY B2390-X168: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2390-X168: next <step> | done <steps>`.

## CHAIN INPUTS
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S2 to S8 | Tuesday's stamp |
| 1 | `<src>` (five programs, `teams_lane.py`, `files/tm/`, the rows file, `message.txt`, `heavy.py`); the origin; BASE's push run; S2's `ls-tree` hash | the drafter's scratch; Tuesday (S8); GitHub |
| 2 | the files at BASE; the frozen files in `<lane>/gate/files/tm/` | Step 1's clone and copy |
| 3 | the clone restored and built; `teams_lane.py` | Step 1 |
| 4 | the green frozen tree; `mutants_c3.py` and the rows file | Steps 3, 1 |
| 5 | the green tree, mutants undone | Step 4 |
| 6 | the staged tree; `words.py`; the message | Steps 5, 1, this kit |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Steps 6, 1 |

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- Teams module, the channel message: the attachment's web address is checked as the text that is posted: it is refused (`MalformedFileItem`, no message) when the cut text holds a character outside 0x21 to 0x7E (a space, a tab, a line break, a no-break space, a bidi override, an accented letter). Before, a leading or trailing space, a tab, a line feed, CR LF, a no-break space and a bidi override were taken and posted as written (owed item 214: this lane closes it, which the records pass ticks after landing). Ten theory rows (8 in `M05`, 2 in `M07`); the README's two paragraphs say what the code does and mark unmeasured whether Microsoft Graph ever answers a raw non-ASCII address.
- **Still open, not this lane's:** the same pattern in `TeamsFiles.ReadSessionAddress` and the OneDrive and SharePoint address readers (D5); the first tenant run's reading of the web address's form (item 215); DEL and C1 controls have no cell.

## FOR TUESDAY
- **THE GATE BRIEF** (G2, round 1 of 2 on lane X168; Tuesday commissions it): read `<BASE>..<head>` whole (3 files changed), the rows file and each mutant's reds with the row-level reading, and `teams_lane.py check`'s line. Ask:
  - whether the check is on the text that is posted (the cut text) and nowhere else (D2), and whether a character `0x21` to `0x7E` can reach the post that the platform's parse takes but the posted message mishandles (the outside-the-frame shapes (ii));
  - whether each new `M05` shape is one the BASE code takes (the red-first proof of `mAsciiCheckOff`, row by row) and whether any new row is green for the wrong reason (a shape the platform's parse already refuses);
  - whether the README says only what is measured and marks the rest UNMEASURED;
  - whether any landed cell changed its answer (the diff of the test file adds rows, cases and two summaries only).

  Plus the hosted run on both legs. CodeQL: the pull request's own run (one product method and tests).
- **Landing order:** no shared path with any live lane; lands alone, in any order after BASE (a landing in the Graph layer first is named, not a STOP).

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is created)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` must print 0 (control: `STAMPED` counts at least 1). The last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- S8 names no sha256, or `<src>/heavy.py` does not hash to it. `<src>/teams_lane.py`, `<src>/rows_teams.json` or `<src>/message.txt` does not hash to THE TOOLS'.
- Stamp S2 does not name a `main` sha40, or S2's `main` lacks `src/Datasec.Suite.Teams/TeamsMessages.cs`, or holds `IsPrintableAscii`, or any MANIFEST path's blob differs from the OWNED PATHS table.
- **Any pane whose name holds `OXPd2` but yours and those S3 allows.** Also more than ONE `Datasec/OXPd2-X168` pane.
- The origin's `main` is not S2 at Step 1, or a branch named `b2390/x168*` exists.
- `.private` or `.permissions.push` does not print `true`, or `gh auth status` is not logged in.
- dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing; the deploy key, `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB is free.
- **`heavy-slots` holds anything but `2` and a line feed** (absent is NOT a refuse).
- **Load, a held slot or a moved `main` after the clone is NOT a refuse** (a moved `main` is read against SHARED FILES AND MAIN).

## HEAVY
Kit B2259's HEAVY section applies **token for token** (RELAYED; read it there: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md`, section `## HEAVY` at line 244, MEASURED `sed -n 244p`), with its names changed to `<lane>` and `'B2390 seat X168'`, and ONE change: **this lane has NO unlocked restore; every restore carries `CI=true`** (no lock file changes). In short:
- every heavy job goes through `<lane>/gate/heavy.py`, in the foreground, ONE at a time, under runner v3 (S8), its working folder `<clone>` (THE TOOLS: the working-directory form);
- `ORPHAN` lines are ended by pid only;
- allow 30 minutes of waits a job and about 150 in all (about 28 jobs, DERIVED: Step 1 4, Step 3 4, Step 4 12 + 2, Step 5 6);
- one simple command per shell call;
- a long run (the whole solution, the mutants, `hosted3.py --wait`) is ONE background call.

## STANDING LINES
**PRIOR-WORK CHECK** (a READY without `## PRIOR WORK` is returned unread). **No message to any human. No Jira call. No person signed in anywhere: every name in a cell is synthetic.** Never skip a failure. **Never delete** (MOVE to `_quarantine`). Not run = NOT RUN. **Source beats this kit for pointers and counts; a FROZEN byte, a cell's assertion, a frozen sentence or a mutant row is never changed by you.** **No invented fact:** every statement about Microsoft Graph, .NET or the platform's address parse carries its source or UNMEASURED. Shell: no cd; absolute single-quoted paths; `git -C ... --no-optional-locks` for reads; `/usr/bin/grep -i` with a positive control per count; underscore-aware name scans; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. Git identity: the clone's own. Landing is Tuesday's. **NOTHING is deployed, released or sent. No Azure, no spend, no printer, no tenant. Nothing posts to Teams: every message is a fake's.**

## HOLDS
- No path outside the property. No file added, deleted or renamed. No landed test line changed but as the frozen file says. No product statement changed but as the frozen file says.
- **No package. No `ProjectReference`. No line in the slnx, `.gitignore` or `ci.yml`. No file under `build/**`, `contracts/**`, `deploy/**` or `packaging/**`, or in any folder named in "You do NOT". No `InternalsVisibleTo` added. No change to `FLOOR`.**
- No test `Timeout`, retry, platform condition or environment switch. No socket. No reflection.
- A mutant is never committed. The rows file never sits inside `<clone>`.
- No download, `sudo`, `brew` or `apt-get`. **No test selector.** No git identity override.
- No real or real-looking address, id, name or token (hosts under `example.test` only).
- No read of `Source_Documents/`, `4_Credentials/` beyond `GH_CONFIG_DIR`, a key folder or the NAS library.
- **Records files:** this lane rewrites no records file. STATUS and a HANDOVER are built whole, ENCODED whole, written to a temp file beside the target, then `os.replace`d (encode the ADDED bytes only if the file already holds non-ASCII bytes; `cmp` the prefix against a before-copy).
- No az, docker or ssh of your own.
- **No repository text that names who decided anything. No customer-facing word.**

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1 (the one that changes frozen bytes): the character rule.** Default: every character of the cut text is 0x21 to 0x7E (the item's second wording; the repository's rule for a token header, `GraphToken.cs:4`). Alternative: refuse only a control, white-space or format character (the item's first wording; `char.IsControl`, `char.IsWhiteSpace`, the format category), letting an accented letter written raw through; cost: the helper, one `M05` row (`webaccent`), the mutant `mBeyondLatin1Taken`, the README sentence and the `M07` row 5 change, so three files are re-frozen and re-hashed (a new drafter pass), and a character class the item did not list (a private-use or unassigned code point) is taken. Benefit of the alternative: a real Graph address with a raw accented letter would be posted instead of refused. Which Graph sends is UNMEASURED.
- **Q2: the seat's model and the gate.** Default: Opus (`<project>/CLAUDE.md:7`; the commission says so) and ONE G2 gate, round 1 of 2. Alternative: Sonnet (`BRIEF_SEAT_LEVEL=sonnet`), or no gate (G3); cost: it runs against the project's own model line, or the six mutants are the only check of the rows.
- **Q3: scope.** Default: the message's web address only (D5). Alternative: also `TeamsFiles.ReadSessionAddress` (`TeamsFiles.cs:134` to `:139`), whose cells `U06` pin its refusals; cost: a fourth `M` row, a re-freeze and a re-hash, and an address nobody posts into a message.
- **Q4: the rows.** Default: eight in `M05`, two in `M07` (D4). Alternative: exactly the item's three (`weblead`, `weblf`, `webtab`) and no `M07` row; cost: the no-break space, the bidi override, CR LF, the trailing space and the accented letter lose their cells, and mutants 3, 4, 5 and 6 would have no expected cell (the rows file changes).
- **Q5: names and window.**
  - Default: `X168`, `b2390-x168`, `b2390/x168-teams-address-chars`, pane `Datasec/OXPd2-X168`.
  - READY at Step 0 + 210, push by Step 0 + 180, one gate round 1 of 2. It may run beside every live seat and lanes A and B (no shared path); all share the two heavy slots.
- **Q6: the launch time.** Default: when a heavy slot is free (`launch_when_cool.sh` waits for load); four seats hold both slots at drafting. Alternative: launch now; cost: the seat waits at its first job (a runner wait is not a refuse).

## NOT DECIDED BY THIS KIT (for Tuesday)
1. Whether the first tenant run's reading of the web address form (item 215) belongs to the Teams lane or a records pass.
2. The sibling address readers (D5): a later lane.

## Stamp
The unstamped copy of this kit reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 18:52 AEDT 2026-12-01 by Tuesday s355: the kit read whole (Read tool, lines 1-452 in two pages); re-printed at source by gh api -X GET raw at 21764321 (command printed 18:52:17): TeamsMessages.cs (272 lines) :216 'private static string? ContentUrlOf(string webUrl)', :219 'string cleaned = cut < 0 ? webUrl : webUrl[..cut];', :221 '&& Uri.TryCreate(cleaned, UriKind.Absolute, out Uri? address)', :229 'private static ChannelPost? ReadPost(ReadOnlyMemory<byte> body)'; IsPrintableAscii on 0 lines at BASE; each of the 6 mutant rows' OLD text counted 1 in the frozen TeamsMessages.cs by a python3 -I program.
- (S2) BASE (the origin's `main` sha40 at the stamp; its hosted numbers for Step 1 (`--total`, `--rules`, skipped, `--unit`, `--floor`, guards; RELAYED for `21764321`: 3767, 948, 4, 21, 121, 121, 34, 35); the `ls-tree` rows and sha256 of the two Teams folders at BASE (22 rows at the predicted BASE) and the three `M` paths' blob ids; open pull requests; `matching-refs/heads/b2390`; the FACTS-2 pointers and each mutant OLD text count re-printed at BASE): main 21764321695af27d50539d0b32dceed20dce7e28 (gh api commits/main 18:52:17); hosted numbers for Step 1 RELAYED from Tuesday's hosted3.py of 21764321 (PASS): --total 3767, --rules 948, skipped 4 linux and 21 windows, --unit 121, --floor 121, guards 34 and 35. The two Teams folders hold 22 blobs at BASE; their rows in git ls-tree -r form ('<mode> blob <sha>\t<path>', path order) hash to sha256 c38dec72405c7c925306901c8a38c49c82d58c5a2a3e10ef16ef0f4c2b6761ea (equal to the drafter's); M paths TeamsMessages.cs 7b4e1971a0cefbd1c7532308b06eaa4b30bbc6bc, README.md 062f0ae8e76afbe15308ba5eda1176c517cc2481, TeamsMessageTests.cs ded50f6f19cce600245c4d4c533fcbb36c3d6b90 (all equal the OWNED PATHS table). Open pull requests 0; matching-refs/heads/b2390 0 rows.
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes and which may run beside this one; `<lane>` absent; the slot folders; `heavy-slots`): live Datasec/OXPd2 panes, each allowed beside this one: X162 (%976), X163 (%979), X164 (%973), X165 (%970), R370 (%982, READY and idle), R371 (%985, records only); X167 (Mailflow, stamped, not yet launched) and X166 (Agents Accessories, waits for X162) may run beside it later; none owns a Teams path (the drafter's disjoint.py, 36 pairs, 0 overlaps). <lane> .tools/b2390-x168 absent (the glob .tools/*x168* matched nothing); heavy-slots reads '2' and a line feed (od -c).
- (S4) Q-ANSWERS (Q1 to Q6): Q1 the default: printable ASCII without the space, 0x21 to 0x7E (it fails closed on a raw non-ASCII address; the first tenant run reads the form, item 215); Q2 Opus, ONE G2 gate, round 1 of 2; Q3 the message's web address only (TeamsFiles.ReadSessionAddress and the sibling readers stay a later lane); Q4 eight M05 rows and two M07 rows; Q5 names and window as written; Q6 launch when a heavy slot frees (after X167, one waiter at a time). CORRECTION by Tuesday: the line in SHARED FILES AND MAIN that says 'total = S2's total + 9' is a drafter slip: the head total is S2's + 10 (10 new rows, FACTS 5; the BLUF's 3777; Step 7's --total <S2 + 10>, which governs). All Tuesday's calls as coordinator, none the product owner's.
- (S5) LAUNCH WINDOW (until; load1; live seats beside; waiters): after X167's launch is verified and a heavy slot frees (X163, X164 or X165 at a final line), until 22:00 AEDT 2026-12-01 (the latest start); load1 about 8 at the stamp; one waiter (launch_when_cool.sh) at a time.
- (S6) PORT BLOCK AND MODEL RECEIPT (no port: calls over a fake handler; level; both variables inside the quotes): no port (calls over an in-process fake handler); model claude-opus-5-5, level opus; CLAUDE_CONFIG_DIR and BRIEF_SEAT_LEVEL inside the quotes as the kit's launch line.
- (S7) HARD STOP (absolute latest start; READY = Step 0 + 210; push by Step 0 + 180; hard stop Step 0 + 240): latest start 22:00 AEDT 2026-12-01; HARD STOP 00:52 AEDT 2026-12-02 (stamp plus 6 hours, printed by date -v+360M; the kit's Step 0 + 240 also applies, whichever comes first).
- (S8) HEAVY-SHA (the sha256 of `<src>/heavy.py` as Tuesday places it; runner v3 `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28`, MEASURED by the drafter at drafting on `fleet/state/s351/d2356/seat-tools/heavy.py`): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28: Tuesday placed <src>/heavy.py by cp -n from fleet/state/s351/d2356/seat-tools/heavy.py at the stamp (rc 0) and hashed it with shasum -a 256 (runner v3); the other eight tool hashes equal THE TOOLS.

**Launch (Tuesday), after the Stamp, with no OXPd pane live but those S3 allows, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X168 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2390C_SEAT-X168_oxpd2-teams-hygiene.md'"`. **"Launched" means BOTH, within 5 minutes of the waiter's exit: the pane `Datasec/OXPd2-X168` shows the seat's statusline, AND `<project>/1_Project_Definition/Briefs/2026-12-01_B2390_X168_STATUS.md` exists.** No az. Nothing deploys. **Your commission is THIS file (read-only);** Step 0 copies it unchanged into `1_Project_Definition/Briefs/`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s355 at 18:52 (Read tool, whole kit)
