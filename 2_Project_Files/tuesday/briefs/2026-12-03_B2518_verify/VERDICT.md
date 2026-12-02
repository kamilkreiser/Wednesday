# GATE B2518 (G2, round 1 of 2, Opus 5.5): OXPd Teams pages round 2, head d3e597c

Reviewed 2026-12-03, 09:05 to 09:10 AEDT, by a read-only reviewer. The commission is `2026-12-03_B2518_G2-GATE-X206_COMMISSION.md`. I wrote only this folder.

## What I read and ran (GETs only)
- Under OXPd's `GH_CONFIG_DIR`, `gh api -X GET` only:
  - `commits/main` = `0fc4f43e8e14dd3bf94a4d199878888dbfce5c94` at 09:05:09, and again at 09:08:57.
  - `git/ref/heads/b2505c/x206-teams-round2` = `d3e597c565b1e456adeab4bf8976695a1039e084`.
  - `compare main...d3e597c5`: ahead 1, behind 0, 7 files.
  - Open pull requests: 0, read at 09:05 and at 09:08.
  - `compare 81010b55...0fc4f43e`, the head's commit object, and the check-runs and Actions runs of the head and of main.
  - The four hosted job logs of run 46979734128, read with `--allow-escape-sequences`. I checked each size first (78302, 73684, 42091 and 46110 bytes) and stripped ANSI codes before any grep.
  - The body of pull request 145.
  - `matching-refs/heads/b25`, and `compare main...6698c54e`, the release-guard lane.
- I extracted the tarballs of the head and of main into my session scratchpad, never this folder. The tarball holds 0 paths matching `certificates`, `/keys/`, `.key`, `.pem` or `Source_Documents`. `diff -rq main head` shows exactly the 7 owned paths: 6 differ and 1 is only in the head (`TeamsPlacesTests.cs`).
- I read the whole diff of all 7 files, plus these files at the head:
  - `ChannelsPage.cs` and the Teams `README.md`;
  - `TeamsPlacesTests.cs`;
  - `PanelShell.cs` (the `Render` overloads and `ShellPlaces`);
  - `PageScan.cs` lines 1 to 80 in the Teams test project, and `StateAction.cs` lines 20 to 26;
  - `TeamsPaths.cs`, and the `TeamsViews.cs` cursor lines;
  - the `PanelRoutes.cs` launcher rows, and `PanelRouteCellTests.cs` R07;
  - `ci.yml` at the lines cited in `landing.txt`.
- I read the approved `r*-T2.html` `hdr-r`, `ctx-l` and `ftr-l` lines at all four resolutions.
- I ran `places_b2505c.py` and `places_b2493.py` from copies in my scratchpad (sha256 equal to THE TOOLS). rc 0, output `cmp`-equal to the drafter's `places.out`, last line `TEAMS-PLACES-CHECK: 12 EQUAL, 0 DIFF; controls FIRED`.
- I read the seat's STATUS whole (245 lines) and its lane logs: `mt-*.log`, `s4-compile-pass.out`, `s4-cp-*.log`, `s4-red-run.log`, `s5/s6/s8r/s8s-solution.log`, `s6-rules.log`, `s6-unittest.log` and `main_0fc4f43e/*`.
- I read the kit whole, ADDENDUM-2 and ADDENDUM-3, and gates B2515 and B2516 (headers and findings) for uniformity.
- NOT RUN: no build, no test, no mutant, no dotnet, no clone, no device, no Azure, no Chrome, and no CodeQL read (there is no pull request yet).

## Main re-read (the commission's first ask)
- Main is `0fc4f43e` at 09:05 and at 09:08. It holds 143, 144 and 145, and its push run is 7 of 7 success: linux, windows, rules, secret-scan and three Analyze jobs. The head is ahead 1, behind 0.
- **The Mailflow lane** has no `b2505d` branch and has not landed.
- **The release-guard lane** (`b2513/x210-oa1-release-round2` = `6698c54e`) has not landed. It is ahead 1 of main with four files: `.github/workflows/ci.yml` (+1/-1, `FLOOR=140` -> `FLOOR=146` at `:253`), `build/release_guard.py`, and two `build/tests/` files. It is disjoint by path.
- **Neither changes a verdict.** If x210 lands first, this pull request's own `pull_request` run will read the new floor (146) on the merged tree. The landing body labels its floor line as this head's push run, which stays true. Line numbers in the body do not move (one line replaced).

## THE G2 BRIEF (kit line 207), answered
1. **Each Teams page gives each place exactly the approved controls, words and order.**
   - T2 (`ChannelsPage.cs:37`, `:59`) passes `new ShellPlaces(string.Empty, back, string.Empty)` with `back` = `<a class="btn btn-q" href="/panel/teams/joined">My teams</a>`.
   - The shell writes `back + <span class="crumb">&gt;</span>` before `<h1 class="ttl">` (`PanelShell.cs:52`, `:68`). That matches the approved `ctx-l` at all four resolutions: `button.btn.btn-q` "My teams", then `span.crumb` `&gt;`, then the title. MAP-1 turns the button into a link.
   - The approved `ctx-r` is empty, and none is written.
   - T1 and T5 are unchanged and keep the six-argument overload, which is `ShellPlaces.None`. No page writes a header control.
   - TP01 pins `ctx`, `ftr-l` and `hdr-r` whole on each profile, and the whole Standard page. TP02 pins T1 and T5. TP03 pins the five-index order. The places check gave 12 EQUAL with both controls FIRED.
2. **Every approved control left out is on THE MAPPING with its source.**
   - Header Search, Refresh and More: MAP-T1. The README `## Not built` (head `:57` to `:59`) names all three with true reasons:
     - there is no search in the module (`src/Datasec.Suite.Teams/README.md:159` "search");
     - a view carries `Next` and no cursor of its own (`TeamsViews.cs:37`, `:81`);
     - no menu is built.
   - The user: MAP-2.
   - The empty `ctx-r`: MAP-T2.
   - The approved T2 footer pager ("Page 1 of N", Next) is round 1's landed More. It is not a place, so it is out of round 2's scope.
3. **TP04 counts the whole planted tag, and the refusal is the dot segment alone.** Yes.
   - `Count(planted, "<a class=\"btn btn-q\" href=\"/panel/../x\">My teams</a>") == 1`, after asserting that `href="/panel/teams/joined"` occurs once in the page (`TeamsPlacesTests.cs:104` to `:106`).
   - `Tags(planted)` is empty, while `Origins(planted)` and `All(planted)` are not empty.
   - The legal plant `/panel/x` gives `All` empty (`:110`). So the only difference that is refused is the dot segment.
   - All nine clean pages pass `All`.
4. **Line 37 is untouched and equal to `StateAction.cs:23`.**
   - The Teams `PageScan.cs` is `cmp`-equal between main and head (rc 0).
   - `cmp <(sed -n 37p PageScan.cs) <(sed -n 23p StateAction.cs)` at the head gives rc 0.
   - Lines 8 to 9 are untouched (Q-T4).
5. **Each landed cell kept its meaning.**
   - TM02 still pins the channel row, More and the title. Its back assertion is now a literal of the context's back link and mark, not the product helper.
   - TM09 checks 9 -> 8 (D3).
   - TV03 checks the `ftr-l` classes `btn btn` -> `btn`.
   - TV07 still pins Scan after the card and Cancel in the footer. It now pins More alone in `ftr-l` and the joined address in neither `cnt` nor `ftr-l`.
   - The labels are unchanged. No other landed line changed: the diff of `TeamsPageTests.cs` and `TeamsV2Tests.cs` is exactly these four cells and their summaries.
6. **The mutants are real.**
   - The `mt-*.log` files show Total 45, with the `[FAIL]` sets exactly as STATUS lists them:
     - the four back mutants each red TP01 ×3, TP03, TP04 and TM02 (6);
     - `mTpPlacesOnList` and `mTpHeaderOnScan` each red TP02 ×3;
     - `mTpOriginOld` reds TP04 alone, at `TeamsPlacesTests.cs(108)` `Assert.NotEmpty(PageScan.Origins(planted))`. So the old rule admits the dot segment and the clean pages still pass, which is the intended failure point.
   - `mTpBackEmpty` reds TP04 at the plant count (Expected 1, Actual 0). That is correct: with no back link there is nothing to plant.
   - COMPILE-PASS: 7 of 7 built, each `0 Warning(s)` / `0 Error(s)`, and each undone equal True.
   - RED-PROOF: `Total: 37, Failed: 4`, exactly TM02, TM09, TV03 and TV07.
7. **Hosted run and CodeQL.**
   - Push run 46979734128, attempt 1, all four jobs `success`.
   - linux: `total: 4386`, `failed: 0`, `succeeded: 4382`, `skipped: 4`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (40 files)`, `(38 files; edition oxpd1)`.
   - windows: `total: 4386`, `failed: 0`, `succeeded: 4365`, `skipped: 21`, `GUARD: clean (41 files)`, `(39 files; edition oxpd1)`.
   - rules: `Ran 140 tests`, `OK`, `UNIT-TEST FLOOR: ran 140, floor 140`, `RULES: clean (1026 files)`.
   - secret-scan: `PLANTED-CONTROL secret-scan: rc 1`, neutral `25 of 25`, `no leaks found`.
   - CELL-WATCH: 0 lines and `[FAIL]` 0 in both legs. The control: `total:` is found in each.
   - The Teams assembly `passed` on linux.
   - Arithmetic: main `0fc4f43e` push run `total: 4378` + 8 = 4386, and `RULES: clean (1025 files)` + 1 = 1026. Both are read in `main_0fc4f43e/`.
   - CodeQL: no pull request yet, so it has not run on this head (F4).

## Added by the commission
- **(a) Uniformity with the SharePoint and Mailflow lanes.**
  - The one control written has a real `TeamsPaths` address (`TeamsPaths.Joined` = `/panel/teams/joined`, `TeamsPaths.cs:10`). It is the address of the built T1 page that the landed `All teams` button already used.
  - The markup is identical to SharePoint's back link: `<a class="btn btn-q" href="…">…</a>` (`SharePointLayout.cs:45` and `TeamsLayout.cs:46`). The same `ShellPlaces(string.Empty, back, string.Empty)` shape is used on all three pages that pass a back link.
  - No host route serves either app (R07 rows `/panel/sharepoint/sites` and `/panel/teams/joined`, `PanelRouteCellTests.cs:247` to `:248`). So "a route exists" means an address of a built page in both lanes alike.
  - Each approved control left out is named with a true reason (answer 2). The Mailflow lane has not landed, so there is nothing to compare there yet.
  - Two differences, both stamped: see I-5.
- **(b) The removed `TeamsText.AllTeams`.**
  - `grep -rn AllTeams` over the whole head tree gives rc 1 (no line). `grep -rn -i "all teams"` gives 0 lines.
  - Control at main: 3 `AllTeams` lines and 4 `all teams` lines, all in the 7 touched files.
  - `Enum.GetValues<TeamsText>` has two readers: TM09 (count, now 8) and the `Stray` allow-list (`TeamsV2Tests.cs:250`). Neither loses meaning, because no page shows the text.
  - No `(TeamsText)` cast or stored ordinal exists anywhere.
  - The back link's label is the existing `TeamsTitle` "My teams" (`TeamsStrings.cs:41`).
- **(c) README or summary sentences the change makes false.**
  - The Teams `README.md` at the head is true in every sentence I checked: Pages `:10` to `:18`, Rules `:43`, and Not built `:54` to `:59`.
  - The `ChannelsPage` summary (`:5` to `:9`) is true. The other Teams summaries (`TeamsListPage.cs:7`, `ChannelScanPage.cs:8`) are untouched and still true.
  - One sentence outside the lane is false, and this change adds a second contradiction to it: I-1.

## Is the evidence on the final tree?
- **On the final head `d3e597c5`:**
  - the 7 files are byte-equal to `seat-tools/frozen/` (`cmp` rc 0 ×7, sha256 equal to THE TOOLS);
  - the local `s8s` restore, build, eight panel executables (Teams `Total: 45, Failed: 0`) and whole solution (`total: 4386`, `failed: 0`);
  - the hosted run.
- **On the S2 tree `81010b55` plus the same 7 files:** the mutants, RED-PROOF, COMPILE FIRST, the local publish and guards, `Ran 140 tests` OK, and `RULES: clean (1022 files)`.
  - `compare 81010b55...0fc4f43e` touches no path under `Apps/Teams/`, `tests/Datasec.Suite.Panel.Teams.Tests/`, `States/` or a Panel root file. So, for the 7 files and every mutant target (`TeamsListPage.cs`, `ChannelScanPage.cs`, `PageScan.cs`), that tree equals the final one.
- **The `RULES: clean (N files)` lines in STATUS:**
  - `1022` is the local `s6-rules`, on the pre-rebase staged tree on S2.
  - `1025` is main `0fc4f43e`'s hosted push run.
  - `1026` is the hosted rules job of this head (`d3e597c5`), and I read it in the job log.
- **No Panel or Server red was recorded away.**
  - `s5-solution.log` holds exactly one `failed ` cell line, Lab `ProbeTests.P05` (31 s 321 ms, `TaskCanceledException`), and the only failed `.dll` is Lab.
  - `s6`, `s8r` and `s8s` each hold 0 failed lines, with `failed: 0`.

## Findings

### I-1 (Info): the Panel module README still says no landed page uses `ShellPlaces`; Teams is now the second one that does
- FOUND: `src/Datasec.Suite.Panel/README.md:18` to `:20` at the head says a page may give three optional places (`ShellPlaces`) "...; no landed page uses it yet." SharePoint (pull request 145, `LibrariesPage.cs:65` and `LibraryFolderPage.cs:81`) and now Teams (`ChannelsPage.cs:59`) pass places. Also, `PanelShell.cs:7` says "No landed page uses it yet" about the shell, which the Teams pages have used since round 1.
- TESTED: I grepped the head tree's `*.md` files for `places`, `back link`, `breadcrumb` and `ShellPlaces`. This README line is the only other statement of the kind. It was already false at main `0fc4f43e`, so this change does not create it. NOT TESTED: XML docs outside `src/Datasec.Suite.Panel/`.
- HOW: the README and `PanelShell.cs` are shell files, and the kit's HOLDS forbid any Panel root file in this lane. Carry it to the next round that touches the shell (gate B2515 F4 already names the `PanelShell.cs:7` half). It does not block.

### I-2 (Info): the mutants, red-proof, compile pass, local publish, guards, unittest and rules ran on the S2 tree, not on the final base
- FOUND: STATUS DEVIATIONS and FOR TUESDAY say so. The kit's rebase rule (no mutant re-run) allows it.
- TESTED: `compare 81010b55...0fc4f43e` (21 files: Server, OneDrive and SharePoint paths only). The head's 7 files are `cmp`-equal to frozen. The final tree's local `s8s` and hosted runs are green. The only thing in the test binary that differs between the two trees is SharePoint code compiled into `Datasec.Suite.Panel.dll`, and no Teams cell reads it. NOT TESTED: I ran no mutant myself.
- HOW: none needed. Recorded so the landing reader knows which tree each line comes from.

### I-3 (Info): ADDENDUM-3 condition 3 (the uptime line beside P05) exists only in STATUS, not in a lane file
- FOUND: STATUS line 116 records `load averages: 35.74 30.25 25.36` at 08:10:08 "same command after the run". `s5-solution.log` holds no uptime line, and no lane log or scratch file holds `35.74` (the one hit is an unrelated hosted secret-scan line).
- TESTED: `grep -r 35.74` over `logs/` and `scratch/`, and `grep` of P05's line and message in `s5-solution.log` (31 s 321 ms, `TaskCanceledException`). Conditions 1, 2 and 4 hold in the log. NOT TESTED: the load itself.
- HOW: as in gate B2515 F2. The same tree's later local runs and the hosted run are green, and P05 is Lab, which this lane does not build into. It does not block. A future kit could ask for the uptime line to be appended to the run's log.

### I-4 (Info): there is no pull request yet, so the merged-tree `pull_request` run and CodeQL have not run on this head
- FOUND: open pull requests: 0 at 09:08:57. The check-runs of `d3e597c5` are the four push jobs only.
- TESTED: check-runs and Actions runs by GET. Main's own CodeQL (three Analyze jobs) on `0fc4f43e` is `success`.
- HOW: open the pull request. Before `gh pr merge`, require its `pull_request` run (`ci.yml:8`) and CodeQL to be green on the merged tree. If x210 lands first, expect `UNIT-TEST FLOOR: ran 146, floor 146` there.

### I-5 (Info): two stamped differences from the SharePoint lane
- FOUND:
  - The back-link helper is `TeamsLayout.Back` (Q-T3), where SharePoint has `SharePointLayout.Crumb`. The bytes it writes are the same.
  - Teams removes its unused back text (`AllTeams`, Q-T2). SharePoint kept its unused `All sites` (pull request 145, Limits).
- TESTED: read both helpers, and the body of pull request 145.
- HOW: both are Tuesday's stamped choices (S4) and neither is wrong. If one style is wanted across apps, decide it in the Mailflow kit or a later shell round.

## Verdict
Every question of THE G2 BRIEF and the three additions holds:
- T2 passes exactly the approved back link, in the approved words and order, and T1, T5 and the header pass nothing.
- Every control left out is named with a true reason.
- TP04 counts the whole planted tag and refuses on the dot segment alone. Line 37 is untouched and equal to `StateAction.cs:23`.
- The landed cells keep their meaning, and the mutants are real.
- The 7 files are byte-equal to the frozen ones, and the hosted push run is green at 4386 / 1026 / 140.

Five Info findings, none blocking. Land after the pull request's own run and CodeQL are green on the merged tree. `landing.txt` is written; the pull request number is `<n>` until the pull request is opened.
GATE B2518: GO WITH FINDINGS @ d3e597c
