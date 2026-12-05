STARTABLE: YES — kit B2668A (seat X284, lane SRVR: owed 340, 341, 342, 289 and X282's README candidate) is drafted at main 43bbc0bd; 20 frozen edits over 5 files; 4 STOP-class Qs, each with a default.

# Drafter report, kit B2668A (commission B2668, Tuesday s431)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2668A_SEAT-X284_oxpd2-agent-span-signin-server-readme-340-342.md` (243 lines, 70512 bytes, sha256 `360761ae...`). Sidecar `.measured` beside it (187 lines, sha256 `6e7f233a...`). Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s431/d2668a/`. Seat tools `<d>/seat-tools/` (9 files). The drafter's first `date` printed 00:50:03 AEDT. Its last `date` before this report printed 01:06:13.

## BLUF
- **Main did not move.** `git ls-remote origin refs/heads/main` printed `43bbc0bd5d0bd7007b1c728f35d12c25bfab905e` at 00:50:18 and again at 01:06:13. Its seven check-runs were `completed success` at 00:58:20, and its push run is `47527018735`. Open pull requests: 0. `matching-refs/heads/b2668a` and `heads/b2667a` each returned 0 (the X283 seat had pushed nothing).
- **Pull request 198 is built on, not undone.** Its patch to the Server README (`compare/1dd593c6...43bbc0bd`) changes four places: the launcher paragraph (`:250`-`:253`), the read-page tail (`:312`-`:314`), the later-round lines (`:336`-`:337`) and the Limits lines (`:527`-`:528`). The kit leaves the first two untouched. E17 and E19 replace the two pairs of lines PR 198 left behind. Its other edits keep PR 198's launcher words.
- **The change is frozen: 20 edits in 5 files, no added file.** The files are `SV/Oxpd1/AgentRoute.cs`, `AgentFrameRecorder.cs` and `SignInRoutes.cs`, `ST/AgentFrameRecorderCellTests.cs` and `SV/README.md`. The diff is 145 added and 36 removed lines. The prototype is `<d>/proto-git`; `git diff --stat` there printed `5 files changed, 145 insertions(+), 36 deletions(-)`.
  - **340:** `ReadMark.Read(Span)` now reads into its own array and clears it. FR11 gains a row `nospan`, which reads `ReadMark` over `NoSpanStream`. The row's control proves that the stream underneath would leave bytes in the shared pool.
  - **341:** the two summaries and the two README sentences are corrected.
  - **342:** 4 route rows are added, the receiver row is corrected, two route paragraphs are added, the read-page paragraph now names its seven routes, and three later-round sentences are narrowed to the SharePoint library scan.
  - **The opening paragraph** (X282's candidate) is corrected too.
  - **289:** no code change. The seat records W11 (D5).
- **Prototype:** the 5 AFTER hashes are in THE FILES. Nothing was compiled or tested, so every test number is PREDICTED: Server.Tests +1 and hosted total 5107 -> 5108, rules 1128, unit and floor 162.
- **stamp_check:** exit 0 (187 claims, 187 measured). Its `--selftest` printed `selftest: OK`. Tool selftests: `edits_x284.py rawcheck --control` printed opener 2 and verbatim-close 0; `words.py --control` printed `CONTROL FIRED: 13 of 13`; `mutants_c3.py --list` printed `LIST: 2 mutants, 1 suites, 220 cells`.

## Facts re-measured (instrument; control)
- **Owed items** (`/usr/bin/grep -n -i '^<n>\. '` over `<project>/BACKLOG.md`, sha256 `5cbe02f2`): 289 at :2234, 340 at :2645, 341 at :2652, 342 at :2659. Control: 343 at :2666. All four read `[ ]`.
- **The sweep row's MEASURED and CARRIED lines, at 43bbc0bd:**
  - 340: `AgentRoute.cs:166`-`:170` is unchanged since the sweep. The capture summary is at `AgentFrameRecorder.cs:85`-`:86` and the README pool sentence at `:143`-`:145`.
  - 341: `SignInRoutes.cs:24`-`:26` and `:93`-`:96`. In the README, `:164`-`:167` and `:610`-`:611` (the item said 607-608 at 4d75e7a5; the lines have moved down by 3).
  - 342: the sweep's `:333`-`:334` is now `:336`-`:337` (PR 198 moved it), plus `:426`-`:427` and `:527`-`:528`. The routes are at `ServerHost.cs:210`-`:211` and `:214`-`:215`. The SharePoint routes are the three GETs at `:205`-`:207`; no SharePoint scan route is mapped.
  - 289: W11 is at `CompositionCellTests.cs:202`, with 19 rows (`:257`, `:260`).
- **Log-line census.** Over `SV/**`, `.LogInformation(`, `.LogWarning(` and `CreateLogger` matched 2 lines: `AgentFrameRecorder.cs:68` and `SignInRoutes.cs:186`. Control: the files naming `ILogger` are exactly those 2.
- **Base hashes:** the BASE hashes of `AgentRoute.cs`, `AgentFrameRecorder.cs` and the cell file equal kit B2631B's AFTER hashes.
- **Partition** (`<d>/tools/disjoint2668a.py` over the 1128-file tree):
  - SRVR row: 15 files.
  - Kit paths inside that row: 5 of 5.
  - Overlap with SRVSP's kit: 0 of 7.
  - Kit paths inside the SRVSP glob: 0.
  - All 3 controls returned True.
  - Kit B2667A's own property refuses `SV/Oxpd1/` and `SV/README.md`.
- **Test counts:** AFTER labels 220 = BASE labels 220. Indented `[InlineData(` 463 -> 464. Column-1 0.
- **Mutants** (`mMarkSpanThrough`, `mMarkSpanDropsBytes`): each OLD occurs once in AFTER. `apply` and `undo` on `<d>/proto-git` printed `equal True` for both (no build).
- **Scans over the 145 added lines:**
  - `words.py`: `WORDS: clean (1 files)`. The first draft hit `review` once; the line was reworded.
  - B-number and seat-id scan (underscore-aware): 0. Control: 3.
  - `oxpd2`: 0. Control: 1.
  - Non-ASCII, tab and CR: 0. Control: 2.
  - Banned calls: 0 each.
  - gitleaks: `no leaks found`. The planted control printed `leaks found: 2`.
  - rawcheck: `RAW-OPENERS TOTAL 0`.
- **Hosted numbers at BASE** (run 47527018735 logs): `total: 5107` on both legs, skipped 4/21, guards 48/49 (46/47), `Ran 162 tests`, floor 162, `RULES: clean (1128 files)`, CELL-WATCH 0.
- **Repository state:** dotnet `10.0.404`; gitleaks `8.30.1`; `heavy-slots` holds `2` and a line feed; no lock folder exists. `.tools` has 0 matches for x284 or b2668 (control x28: 3). `Briefs` has 0 (control: 7).

## D-decisions (Tuesday's defaults, all in the kit)
D1: fix `ReadMark`'s span read; leave the capture stream's code and narrow its summary. D2: FR11 row `nospan` with a second control. D3: the 341 text names `SuiteHostException` of any kind, the category, the level, the six keys and `another setting`. D4: the scope of 342 as above, plus the opening paragraph. D5: 289 is recorded with no code change. D6: no new field or value.

## Q-questions (8; each with a default)
- **STOP-class: Q-D1** (the form of 340), **Q-D2** (the FR11 row), **Q-D3** (the wording of 341), **Q-D4** (the scope of 342: three later-round sentences and the opening paragraph).
- Others: Q-D5 (289 recorded, no code), Q-D6 (one G1 gate), Q-D7 (Opus C3, round 1 of 2), Q-D8 (names, READY at Step 0 + 165, launched beside SRVSP).
- **Ordering with SRVSP.** If SRVSP lands first, its changes to `ServerHost.cs`, `TeamsRoutes.cs` and `ScanRoutes.cs` are a deliberate STOP in SHARED FILES AND MAIN: the README has to be re-measured against the new route map. This is a re-measure, not a widening of this lane. The alternative to launching beside SRVSP is to launch after it lands and refresh the kit.

## UNMEASURED / NEVER RUN
- Nothing was compiled. The `NoSpanStream` primary-constructor stream and `ReadMark`'s new span read have not been through the analyzers (TreatWarningsAsErrors is on). The kit's Step 3 compiles first, and a compile error there is a STOP.
- Untested: the base span read's pool behaviour on `NoSpanStream` (GENERAL KNOWLEDGE; the row's second control is the proof), the Detailed W11 lines, and every Step 7 check on a real staged tree.
- Not read by the drafter: the pane list (S3 is Tuesday's) and decision cards (none were needed).

## Chain inputs
The full table is in the kit's CHAIN INPUTS. Each step's inputs exist at BASE or are made by an earlier step.

## Outside the fences (disclosure)
- **Scratch git repository.** I created a git repository in scratch (`<d>/proto-git`, holding BASE's five files, not a clone of the project) and committed once with `-c user.name=drafter -c user.email=drafter@invalid`, to print the expected diff. Nothing was pushed, and the repository has no remote.
- **Two Bash calls refused by hooks, nothing run:** a `git init` given through a shell variable (I re-ran it with a literal path inside scratch), and an `rm -rf` of a scratch folder (I overwrote the folder instead).
- **All other project actions were read-only:** git read verbs, `gh api -X GET`, and the tarball. There was no Jira, card, mail, board, az or HTTP to any host.
- **Files written:** the kit, its sidecar, this report, and the scratch folder.
