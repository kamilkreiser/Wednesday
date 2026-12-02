# GATE B2516 (G2, round 1 of 2): OXPd SharePoint pages round 2, head 933dfcb

Reviewer: independent, read-only, Opus 5.5 (row G2). Started 08:22 AEDT, closed about 08:40 AEDT 2026-12-03.
Head `b2505b/x205-sharepoint-round2` = `933dfcb86f101ec88d2b4b2e051dde29351613e0` (re-read by GET at 08:26:45: the ref is unchanged).

## What I read and ran (read only)
- GETs under OXPd's own `GH_CONFIG_DIR`: the refs of main and of the head; `compare 81010b55...933dfcb8` (ahead 1, behind 0, 9 files: 1 added, 8 modified, all under `src/Datasec.Suite.Panel/Apps/SharePoint/` and `tests/Datasec.Suite.Panel.SharePoint.Tests/`); the pull requests (all and open); PR 141's body; PR 143's files; `compare 81010b55...030e7ac3`; the head's runs, jobs and check runs; the four hosted job logs (`--allow-escape-sequences`, sizes 46 039 / 77 625 / 73 763 / 42 137 bytes before any grep).
- `git archive` (read only, from the seat's clone, by sha) of the head and of `81010b55` into my session scratchpad; `git diff 81010b55 933dfcb8` whole for the 9 files; `git hash-object`, `cmp`, `shasum` and `stat` over those copies and over the clone's working tree; the seat's STATUS, `landed_cells.md`, `s4-compile-pass.out`, `s5-mutants.out`, `mutants_x205.json`, the `mt-*`/`mb-*` logs, `s5-jobs.out`, `s5-solution.log`, `s6-chain.out`, `s6-solution.log`; `places_b2505b.out`; `sr05_rows_b2505b.txt`.
- One Python program of my own in the scratchpad (`chk5.py`, `python3 -I -B`): it decodes the nine constants and the eight SR05 rows from the head's `SharePointPlacesTests.cs` and compares them with the `FROZEN` lines and the rows file.
- NOT RUN: any dotnet build, test or mutant (the commission forbids it; the seat's local runs and the hosted run are the run evidence); `places_b2505b.py` (I read its output and its controls; I did not run it); CodeQL (no pull request is open yet, so no CodeQL result exists for this head); no device, Azure, Chrome or Jira.

## Main re-read (the commission's first ask)
- At 08:23:34 main was `81010b55` and PR 143 was OPEN. At 08:26:45 main was `030e7ac384e214f0e317d7aad23895aef4b6a422`: **PR 143 has landed** (`compare 81010b55...030e7ac3`: 1 commit, 10 files, every one under `src/Datasec.Suite.Server/` or `tests/Datasec.Suite.Server.Tests/`). The head now reads `diverged`, ahead 1, behind 1 against the new main. None of PR 143's paths is in this lane's nine paths, in `PanelShell.cs` or in `States/`. The kit's partition found no reader of SharePoint markup outside `S/` and `T/`, and the 10 changed paths do not alter that. **It does not change the verdict.** It does change the landing: the pull request's own `pull_request` run (ci.yml `:8`) checks the merged tree. That run's total is main's own push-run total plus 18, not 4333. Main's push run `46974103600` was in progress at 08:26.
- The OneDrive lane: `b2505a/x204-onedrive-round2` = `ceadc654` is NOT on main (ahead 1, behind 0 of `81010b55`; its files are `Apps/OneDrive/README.md` and `tests/Datasec.Suite.Panel.OneDrive.Tests/OneDriveOriginTests.cs`). It is disjoint by path and changes no verdict.

## The G2 brief, answered (the kit's FOR TUESDAY, line 223; Stamp S4 = all defaults)
1. **Does each SharePoint control with an action sit in the approved place, order, class and label?** YES.
   - S3 back: `<a class="btn btn-q" href="/panel/sharepoint/sites">{site name | Sites at Compact}</a>`, passed as `ShellPlaces.ContextBack`. The shell writes the `crumb` after it and then `h1.ttl` Libraries (`PanelShell.cs:53`, `:69` at head).
   - S4 back: `All libraries` / `Up one folder` with the same targets, in the same place.
   - TESTED: SR02 and SR03 pin the whole `ctx-l` to the nine FROZEN texts. My `chk5.py` printed `constants 9 of 9; sr05 rows equal True 8`, and its control fired. SR04 pins the order: ctx-l < btn-q < crumb < h1 < cnt.
   - Every other difference is on N-1 to N-3 or A-1 to A-3. `places_b2505b.out` reads 15 ALLOWED, each naming its N/A row, 0 DIFF, and both CONTROLs FIRED.
2. **Does any page write a control in a place its approved screen leaves empty?** NO.
   - No `HeaderControls` and no `ContextControls` are passed anywhere: the diff passes `new ShellPlaces(string.Empty, back, string.Empty)` twice. SR01 pins `hdr-r` = Sign out alone and `ctx-r` 0 times on all four pages at three profiles.
   - S4 at Compact keeps a back where the approved Compact S4 draws only the title. That is A-2, ruled at Q-S6.
3. **Is each way back written once, in the context?** YES.
   - Both `StringBuilder left = new();` lines carry no back. SR04 counts each back once in the WHOLE page. SV03 and SV08 pin the footer to More alone.
   - `mSpLibBackInFooter` and `mSpFolderBackInFooter` MATCH, and SR04 turned red in each.
4. **Does every landed cell keep its meaning (L1 to L8 only)?** YES. The diff of the three landed files is exactly L1 to L8, plus the three summaries L4, L5 and L7 allow. No method name moves and no cell is deleted. See I-3 and I-4 for two residues.
5. **Is `T/PageScan.cs` byte-equal to its BASE blob, with line 37 equal to `StateAction.cs:23`?** YES.
   - At head the blob is `005bb73120289198d2ce34f1dae154bcb3372686`. Line 37 `cmp` `StateAction.cs:23`: rc 0. `cmp` with the Panel copy's line 37: rc 0. Both are 140 bytes. My control (one character changed) gave rc 1.
   - `tests/Datasec.Suite.Panel.Tests/` and every Panel source outside `Apps/SharePoint` are `diff -r` equal between base and head.
6. **Does SR05 prove the plant is in the page and refused for its link alone?** YES.
   - The clean tag is in the page once and `PageScan.All(page)` is empty. Then the planted tag is in the page once, `Tags(planted)` is empty (well-formed), `Origins(planted)` is not empty and `All(planted)` is not empty.
   - Its 8 rows equal `sr05_rows_b2505b.txt` in order.
   - `mSpOriginOld` (the old line 37) reads `Failed 8`, all SR05: 8 `[FAIL]` lines for SR05 in `mt-mSpOriginOld.log`.
7. **Are the mutants real?** YES.
   - Each row of `mutants_x205.json` is one edit of the behaviour the kit names.
   - In `s5-mutants.out`, each `applied:` line gives the file's sha256 before the edit: LibrariesPage `381d85d1…`, SharePointLayout `7cfd01eb…`, LibraryFolderPage `dcf2f089…`, PageScan `ce6f7923…`. Each EQUALS the sha256 of the same file at head (`shasum` over my `git archive`). So the mutants ran on the committed product text.
   - Every row is `MATCH | undone equal True`, and the last line is `MUTANTS: 10 of 10 MATCH, 10 of 10 undone equal`.
   - Extra reds outside the expected cells (SN02, SR04, SR05 under `mSpLibNoPlaces`, and so on) are all inside the suite's own cell list, so none is a DIFFER.
   - The 1 to 2 s rebuilds are real: e.g. `mt-mSpLibLabelOneWay.log` shows SR02 Compact expecting `Sites` and reading `Sales`.
8. **The hosted run and CodeQL.** Push run `46972012718`, attempt 1, ran on `933dfcb8`. The linux checkout fetched `+933dfcb86f101ec88d2b4b2e051dde29351613e0`. Its four jobs completed `success`:
   - linux: `total: 4333`, `failed: 0`, `succeeded: 4329`, `skipped: 4`, `0 Warning(s)`, `0 Error(s)`. `TEST-STEP: dotnet test rc 0, bound 480 s`. `GUARD: clean (40 files)` and `(38 files; edition oxpd1)`.
   - windows: `total: 4333`, `failed: 0`, `succeeded: 4312`, `skipped: 21`, `GUARD: clean (41 files)` and `(39 files; edition oxpd1)`.
   - rules: `Ran 140 tests`, `OK`, `UNIT-TEST FLOOR: ran 140, floor 140`, `RULES: clean (1022 files)`.
   - secret-scan: `PLANTED-CONTROL secret-scan: rc 1`, `found under a neutral name 25 of 25`, `objects of this commit not among them 0`, `no leaks found`.
   - `CELL-WATCH` 0 in all four logs. The check runs on the head are the same four, all success.
   - **CodeQL: no result exists.** No pull request is open, and CodeQL runs on the pull request. It is a landing condition (landing.txt), not a finding.

## Added to the brief by the commission
**(a) Uniformity ("a control is written only where a path of the app exists").**
- Every control this lane writes is a back link whose `href` is one of `SharePointPaths` (`Sites`, `Libraries`, `Folder`). The same targets were already written in round 1 (the footer). So no control without a path is added. Only the place and the class change.
- The host serves no SharePoint page at this head (`PanelRoutes.cs` names SharePoint twice: the summary at `:118` and the launcher's not-available tile at `:135`). So, unlike OneDrive, nothing here reaches a device yet.
- Every approved control left out is named, with a reason that holds at source. I tested each reason as follows:
  - **Refresh.** "No view carries the current page's cursor." True: `SitesView`, `LibrariesView` and `LibraryFolderView` carry `Next` only (`SharePointViews.cs:65`, `:107`, `:161`).
  - **Header Search and S1's Search sites.** These do have a path (`/panel/sharepoint/sites`, the GET search form). They are left out as duplicates of the form already at the top of S1, which is a true reason. Under the strict wording of the rule, a path exists, so this is a reasoned exception, not a pathless one. Q-S1 and Q-S2 at S4 rule it. I record it as consistent, not a finding.
  - **More, Select, Columns and Group.** No module path exists. True: `SharePointPaths` holds 4 paths and a prefix, none for these.
  - **The user's name.** Not written (MAP-2).
  - **S6's title.** Not written (A-3).
  - **S5.** Not built.
  - Every one is listed in the README's `## Not built` or `## Limits` (see I-2 for a duplicated mention).

**(b) The seat's two "Open" items.**
- README lines 10 to 12 are a false statement now shipped in this head: finding **F1**, Minor.
- The `AllSites` summary is not a false statement about behaviour, and it follows the accepted `FindSite` precedent: Info **I-1**.

## Is the evidence that matters on the final tree?
- **ON the final tree:**
  - the chain's `s6-*` (restore, build, eight panel executables, `s6-solution` `total: 4333`, `failed: 0`, publish, guards, unittest 140, rules 1022);
  - the hosted run.
  - The clone's reflog shows the fast-forward to `81010b55` at 07:42:17 and the commit at 08:13:25. `s6-chain` began after 07:42. The nine files are unchanged since the mutant run's undo, at 07:41: `status --porcelain` is 0 lines and the working-tree files equal head.
- **NOT on the final base:**
  - the mutant run (07:40 to 07:41);
  - `s5-solution`, the run with the 2 Lab reds;
  - the red proof `s4red2`;
  - COMPILE FIRST.
  - All four ran on `b7608eca` plus the uncommitted tree. **For the nine files that tree equals the final one**, as shown above: the pre-mutation sha256 values equal head, and the test files were last written at 07:12:45, before the green and mutant runs. `b7608eca...81010b55` changes only `.github/workflows/ci.yml` and `build/**`, which no test executable compiles. So the mutant evidence holds for the final tree. It was not re-run there, by the kit's rule (no mutant re-run after a move).
- Neither base is the CURRENT main (`030e7ac3`). Only the pull request's own run will test the merged tree.

## Reds recorded away
- Only two reds were recorded: `Datasec.Suite.Lab.Tests…Oxpd1CaStoreTests.U06` (30s 980ms) and `…ProbeTests.P07` (35s 072ms). Each reads `OperationCanceledException : The operation was canceled.`, and `s5-jobs.out` prints load averages `37.38 33.86 25.77` right after the run's end.
- They meet ANSWER-2 and every condition of ADDENDUM-3 (message, 29 to 40 s, load1 > 25, no Lab path touched).
- `s5-solution.log` holds exactly 2 `failed` lines, both Lab. **No Panel or Server red was recorded away.**
- `s6-solution` on the final tree read `failed: 0`, and the hosted run has 0 failed on both legs.

## Findings
**F1 (Minor). The SharePoint README's Pages paragraph now says something false.**
- FOUND: `src/Datasec.Suite.Panel/Apps/SharePoint/README.md:10-12` at head reads "the header (Apps, the app's name, Sign out) and the title are the shell's; the page writes the content and the footer's two places."
- After D1 and D2, `LibrariesPage` and `LibraryFolderPage` also write the context's back link: the diff passes `new ShellPlaces(string.Empty, back, string.Empty)`, and SR02 and SR03 pin it.
- The sentence was true at `81010b55` and is false at `933dfcb8`. It is in a file this lane changed. The kit's D6 did not name it, so the seat left it and flagged it as Open (STATUS FOR TUESDAY).
- TESTED: read in `git archive` of head and base. NOT tested: any other README of the module (none is in the diff).
- HOW: one clause in a follow-up, or in this lane's round 2 if there is one: "…the page writes the content, the footer's two places and, on S3 and S4, the context's back link." This does not block landing. It is documentation, and no cell reads it.

**I-1 (Info).** `SharePointText.AllSites` keeps its summary "The link back to the site list." (`SharePointStrings.cs:15-16`), and no page renders it now. This matches `FindSite` after round 1 (gate B2490 F3) and Q-S4 as stamped (both stay unused). The summary describes the text, not a page, so it is stale rather than false. HOW: take it with the removal of the unused texts, whenever that is ruled.

**I-2 (Info).** README `## Not built` now names Select, Columns and Group on S4 twice in one paragraph: "Print, Select, Columns and Group on a library (S4)" (landed) and the added "Select, Columns and Group (S4), in the context's right place" (D6's text, followed exactly). HOW: merge them in the same follow-up as F1.

**I-3 (Info).** The method name `SV08_the_folder_pages_footer_holds_back_more_and_scan` still says the footer "holds back". Its summary is corrected (L7), and the kit forbids renaming methods. HOW: none this round.

**I-4 (Info).** L8 admits `&gt;` as an allowed text on every SharePoint page in SV05, so a stray `>` text anywhere would now pass SV05. This is exactly the kit's L8, and SR02, SR03 and SR04 pin the only legitimate `&gt;` place by place. HOW: none. Recorded so a later reader knows SV05 is weaker by that one text.

**I-5 (Info).** The seat's READ WHOLE was partial: gates B2498 and B2490, kit X202's cells and mutants, and kit X195's sections were not read whole. The seat recorded this under DEVIATIONS. I found no decision in the diff that depended on an unread section; every FROZEN text and row checks out. HOW: none.

**I-6 (Info).** Landing condition, not a defect: main moved to `030e7ac3` (PR 143, Server only) after the head was cut. The pull request's own run on the merged tree, and its CodeQL, must both be green before the merge. That run's expected total is main `030e7ac3`'s push-run total + 18. Rules is that run's count + 1, and the floor is 140.

GATE B2516: GO WITH FINDINGS @ 933dfcb
