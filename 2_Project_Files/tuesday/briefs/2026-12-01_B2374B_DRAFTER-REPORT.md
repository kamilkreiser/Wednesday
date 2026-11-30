STARTABLE: YES
# B2374 lane B drafter report: kit `2026-12-01_B2374B_SEAT-X158_oxpd2-panel-page-cells.md` (+ `.measured`, 68 claims, 68 measured)

Drafter: read-only Opus, Tuesday s353. First `date` `Tue  1 Dec 2026 01:19:34 AEDT`; kit written by `01:28:50`. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2374B/`.
STARTABLE once Tuesday stamps S1 to S8 after pull requests 100 and 101 land (the kit refuses a `main` without `Apps/Mailflow/MailMessagePage.cs`).

## What the lane is
Test-only. 3 new files (one per panel app test project), 10 `[Fact]` cells: TN01-02, SN01-04, MN01-04. They pin the 13 `Shorten` call sites the gates found unpinned (Teams 3, SharePoint 7, Mailflow 3), the Mailflow Cc line's own bound, and the message page's footer. 16 frozen mutants (13 sites, 2 for the Cc bound, 1 for the footer). No product file, csproj, lock file or landed test line changes.

## BASE-dependent facts the stamp must re-measure (S2)
1. `main` sha40 after PR 100 and PR 101 squash. Predicted panel tree = `7969ce0a` + PR 100's 9 files. MEASURED: `PANEL PATHS equal 66 of 66` and `ALL PATHS differ 0` (scratch commit `b91be597` vs the GitHub trees of `7969ce0a` and `fd38f501`).
2. Hosted numbers. RELAYED for `7969ce0a`: total 3584, rules 924, skipped 4/21, unit 121, floor 121, guards 32/33 (`fleet/state/s353/main_7969ce0a/hosted3.out`). BASE adds PR 100 (+20 tests, +9 files, RELAYED from kit B2359) and PR 101 (UNMEASURED delta). Head = S2 + 10 tests, + 3 rules files (DERIVED).
3. The 15 blob rows of the three test folders (`<d>/owned_blobs.txt`), with none of the 3 MANIFEST paths among them.
4. The FACTS-2 pointers: TeamsListPage.cs:45; ChannelsPage.cs:45, :59; SitesPage.cs:54; LibrariesPage.cs:45, :58; LibraryFolderPage.cs:59, :87; LibraryScanPage.cs:39, :55; MailListPage.cs:68, :72, :94; MailMessagePage.cs:23, :24, :35, :47, :50, :53; PanelHtml.cs:13, :19, :74, :83. Each mutant OLD text must count 1 in its file (MEASURED at `b91be597` through `mutants_c3.py apply`, 16 of 16).
5. BASE totals per executable: Teams 22 (DERIVED), SharePoint 33 and Mailflow 21 (RELAYED from gates B2368 and B2371). Head totals 24, 37 and 25 (MEASURED in scratch).
6. Is PR 100 or PR 101 changed before landing? If PR 100's head moves off `fd38f501`, the Mailflow pointers and both MN02 and MN03 must be re-read.

## Sources of the frozen texts
- The commit message (`<d>/message.txt`) is the drafter's own. It was written from the commission's lane B text and the three VERDICT "FOR RECORDS" paragraphs (B2367, B2368, B2371). `words.py`: `WORDS: clean (4 files)` over it and the 3 cells. Subject is 164 characters.
- Cell docstrings and assertions: each expected string comes from the page source at `b91be597` (FACTS 2), and each was printed green by the scratch run.
- The FOR RECORDS lines in the kit are RELAYED-only text for STATUS. They name no person, card or seat.

## Ran (MEASURED)
- `gh api -X GET`: main, open pulls, two recursive trees, pulls/100/files, pulls/101/files, matching-refs/heads/b2374 (0).
- A scratch clone: local clones and fetches from the three panel lanes' clones, read only toward them.
- `cells_lane.py`:
  - `--self`: `SELF: 3 of 3 equal`
  - dry-run, apply, check: `CHECK cells: PASS (3 files)`
  - controls: planted line `FAIL 1`, one byte appended `SELF: 2 of 3 equal`, check-range same sha `FAIL 3`
- `mutants_c3.py --list`: `LIST: 16 mutants, 3 suites, 47 cells`. `apply` and `undo` of all 16 printed 16 applied and 16 `equal True`, with no build.
- `words.py`: control and run.
- stamp_check.py: init, then filled by program.
- **ONE build, scratch only**: `dotnet build` of a scratch `.slnx` listing the 3 panel app test projects, `CI=true`, offline from `~/.nuget/packages`. It printed `0 Warning(s)`, `0 Error(s)`.
- The 3 test executables whole: `Total: 24`, `Total: 37`, `Total: 25`, each `Failed: 0`.

## NEVER RUN
- No mutant was built or run: every expected red is DERIVED, and the seat's `mutants_c3.py run` is the first measurement.
- Also not run: the whole solution, `Datasec.Suite.Panel.Tests`, the OneDrive tests, publish, release_guard, repo_rules, build/tests unittest, gitleaks, CodeQL, hosted3.py, clone.py, run_step.py and heavy.py.
- No lock taken, no push, no commit in any project repo. The only commit is the local scratch commit `b91be597`, made with a `-c user.name/email` scratch identity and never pushed.

## Landed cells that pin anything this lane changes
- The lane changes no product byte, so no landed cell's answer moves.
- A census of every distinctive token added, run with `git grep -i -c -F` over tests, src, build and .github at `b91be597`, found 0 files each. The tokens were: TeamsNameCutTests, SharePointNameCutTests, MailflowFollowUpTests, TN01, TN02, SN01, SN04, MN01, MN04, NameCut and FollowUp. The control `TM07` found 1 file.

## Notes for Tuesday
- Q3 sets the gate tier to G2 by Opus. Q4 leaves out OneDrive's 4 `Shorten` sites, since no gate named them.
- `<d>/ctl/tools` is a control copy that holds one deliberately altered file. It is not the tools folder: `<src>` is `<d>/seat-tools/`.
