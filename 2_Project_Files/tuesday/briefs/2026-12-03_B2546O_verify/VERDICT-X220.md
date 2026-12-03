# G2 REVIEW (code-only), lane O head 2: the panel documents, round 2 (read-only reviewer, Opus 5.5)

Reviewed 2026-12-03 from 15:58 AEDT (`date`). Head `3a8f77a0326fcac567c65af3fd7878705a9cca7c` on
`b2534a/x220-panel-docs-round2`. Acceptance: kit B2534A (read whole; "THE G2 BRIEF" is the question list), BASE `7618be4a` (S2).

## What was re-read by GET (OXPd_2's own GH_CONFIG_DIR, `gh api -X GET` only)
- `git/ref/heads/main` = `7618be4a...`; branch ref = `3a8f77a0...`; open pull requests 0.
- `compare 7618be4a...3a8f77a0`: `ahead`, ahead_by 1, behind_by 0, 3 files.
- Run 47037779427: head_sha `3a8f77a0...`, push, run_attempt 1, `success`; jobs windows, linux, rules, secret-scan each
  `success` at attempt 1; check runs at the head 4, all success. The per-line numbers (total 4639 = 4639 + 0, rules 1081 =
  1081 + 0, Ran 146 = floor 146, guards 40/41, edition 38/39) are RELAYED from the seat's STATUS.

## The diff `7618be4a..3a8f77a0`, read whole
`--name-status --no-renames`: `M` `src/Datasec.Suite.Panel/Apps/OneDrive/BrowsePage.cs`, `M .../Apps/SharePoint/README.md`,
`M src/Datasec.Suite.Panel/README.md`; 10 insertions, 8 deletions. No other path.
- Every changed byte is one of the 5 edits: each head file's sha256 equals the `frozen_sha_b2534a.txt` head column and the
  `frozen/` copy (`97994d16...`, `a4a85e6d...`, `545355a1...`); each BASE blob equals the base column (`e7cc9ddc...`,
  `06f4a7ce...`, `fb97bed5...`). Instrument: `git show <sha>:<path> | shasum -a 256`.
- `BrowsePage.cs`: one `-` and one `+` line, both `    /// <summary>...` at `:12`; no code token moves; line count kept.

## Each NEW sentence at source (head tree, `git grep`)
- F1 `BrowsePage.cs:12` TRUE: `MaxEntries` is read only by the landed `Render(FolderView)` (`:17`, `:32`); the Server calls only
  `BrowsePage.PageSize(profile)` (`PanelRoutes.cs:177`) and `BrowsePage.Render(view, profile)` (`:244`); `MaxEntries` in
  `src/Datasec.Suite.Server` 0 (control `PageSize` 1).
- F2 `README.md:48-50` TRUE: `PageSize` Compact 2, Standard 5, Large 7 (`BrowsePage.cs:128-133`; Server README `:27` agrees);
  landed 25. Each of the five app folders' READMEs names its lists' bounds: Mailflow `:41`, OneDrive `:17` and `:26`,
  SharePoint `:47`, Teams `:41`, UniversalPrint `:44`.
- F3 `Apps/SharePoint/README.md:5-6` TRUE: the host's route map names no SharePoint route; `PanelRoutes.cs:139` lists
  SharePoint as not available (S2's re-print; this gate saw the UniversalPrint twin at `:142`).
- F4 `README.md:45-47` TRUE in structure: seven strings classes, `PanelStrings` (`PanelStrings.cs:101`), `StateStrings`
  (`States/StateStrings.cs:86`) and one `<App>Strings` in each of the five `Apps/<App>/` folders. Whether every text a page
  shows really comes from them was not re-audited page by page (UNMEASURED by this gate; the module's tests own it).
- F5 `README.md:51-52` TRUE: `method=\"post\"` 10 and `name=\"key\"` 10, per file equal, in 8 files (SignOutPage 1/1, OneDrive
  PrintPage 2/2, ScanPage 2/2, SharePoint LibraryScanPage 1/1, Teams ChannelScanPage 1/1, Mailflow MailComposePage 1/1,
  UniversalPrint HeldJobsPage 1/1, PullPromptPage 1/1). The only other `method=` is GET (`SitesPage.cs:42`).
- No OLD sentence left, none read by a test or tool: RELAYED census `head` rc 0, `elsewhere 0`, files 1081, plant control
  fired (STATUS THE CENSUS). Not re-run by this gate.
- Compile and executables (RELAYED): build 0 warnings 0 errors with `Panel.dll` newer than the edited file; the eight panel
  executables at their measured BASE Totals (167, 63, 69, 45, 49, 1, 1, 37), Failed 0.

## Findings
- **Info I1 (landed staleness since X216, `ac7e196`; seat named it, owed with the known Not-built line):** in the module README
  `:17` the Pages list has no `Apps/UniversalPrint/`; `:43-44` "the copy in each app's test project (OneDrive, SharePoint, Teams,
  Mailflow)" leaves out `tests/Datasec.Suite.Panel.UniversalPrint.Tests/PageScan.cs`, which also holds `"div"` (`git grep -l`);
  `:6-7` names no Universal Print page among those not served. Each is incomplete, not made false by this head. Gate B2525 F7
  and F8 and the `:84` "the Universal Print pages" line stay OWED, as the commission says.
- **Info I2 (record text):** the kit's FOR RECORDS, which the seat copied unchanged, says "Still open: F7 and F8 (after the
  Server lane lands)"; X211 has landed on this BASE (STATUS OUTSIDE THE FRAME (i): `PanelRoutes.cs:170`, `:211`), so F7 and F8
  are owed now. The landing text below says so.
- **Info I3 (process):** STATUS DEVIATIONS D-1: one read-only `shasum` ran under `(cd ... && ...)` in Step 0, which the kit's
  fences forbid. No file changed; the hashes were re-printed from absolute paths. No effect on the head.
- **Info I4 CodeQL:** no pull request yet; 4 check runs, no CodeQL result. Read the PR's before landing.

## Merge and landing
Main `7618be4a`, behind_by 0: merges cleanly. Its three `src/Datasec.Suite.Panel/` paths share none with X221's
`{.github/workflows/ci.yml, build/tests/test_oxpd1_edition.py, build/tests/test_release_followups.py}`. No `build/tests` cell reads
these files. Landing order: any. If X221 lands first the rules floor becomes 149; this head adds no cell.

## Verdict
Every changed byte is one of the 5 frozen edits; the one `.cs` change is a `///` line with the line count kept; each NEW
sentence is true at source; no OLD sentence remains (RELAYED census). No Blocker, Major or Minor.

GATE B2546-X220: GO WITH FINDINGS @ 3a8f77a
