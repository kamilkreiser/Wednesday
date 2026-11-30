GATE B2368: GO WITH FINDINGS @ 2de6703 on main e5322eb

Reviewer: independent G1 gate, read-only, Opus. Clock at writing: `Mon 30 Nov 2026 23:07:57 AEDT` (`date`).
Scratch: `/private/tmp/claude-501/-Volumes-Datasec-DEV-TUESDAY/8917cb7f-0bf2-4771-b623-88f68c25379f/scratchpad/g/`.
**I ran one build and test of my own**: in that scratch folder only (a `git archive` of the head holding the two
props files, `global.json`, `NuGet.config`, `src/Datasec.Suite.Panel` and the SharePoint test project), with the project's
dotnet 10.0.404 and the packages already in the local NuGet cache (`--source ~/.nuget/packages`, so nothing was downloaded).
No lock, no slot, no port, no write to the project, its lanes or GitHub.

## Settled facts (each printed by a program in this gate)

- Origin: `commits/main` = `e5322eb4ee287fb66f52ccc5c51237c2a09c2684`; `refs/heads/b2359/x154-panel-sharepoint-pages` = `2de6703d65aa9c62a26d4a2d1b64ffdb377d43fe`.
  Compare `e5322eb4...2de6703d`: `ahead 1 0`, merge base `e5322eb4`, 1 commit (one parent `e5322eb4`), 10 files, **every one `added`, deletions 0**.
  The 10 paths are under `src/Datasec.Suite.Panel/Apps/SharePoint/` (8) and `tests/Datasec.Suite.Panel.SharePoint.Tests/` (2). **No landed file changed.**
  Pull requests from the branch: 0. Open pull requests: none.
- **Committed bytes = frozen MANIFEST, 10 of 10** (sha256 per file, by program, raw contents fetched at the head by
  `gh api -X GET ... contents?ref=2de6703d`, against `fleet/state/s351/d2359/seat-tools/files/sharepoint/`); also 10 of 10 found
  among the sha256 values inside `panel_lane.py` (`01b5c323...`); control: each file with one byte appended matched 0.
  `rows_sharepoint.json` = `36d4362d...` in the tools folder and in the lane's `gate/` copy (equal to the kit).
- **Red first:** `logs/red-build.log` holds 16 `error CS` lines (`grep -i -c`; control `build failed` 1). Green build log
  `0 Warning(s)`, `0 Error(s)`.
- **Mutant run's last line:** `MUTANTS: 11 of 11 MATCH, 11 of 11 undone equal` (`logs/mutants.out`, the line before the
  runner's `rc=0` footer). Each red set equals the kit's table.
- **Hosted, read at GitHub by this gate:** `check-runs` of `2de6703d`: total 4: `rules`, `secret-scan`, `linux`, `windows`,
  each `completed success`, head `2de6703d`. The seat's `hosted3.py` line `HOSTED 2de6703d...: PASS` (`--total 3563 --rules 915`)
  stands beside it; both jobs attempt 1, no re-run.
- **My own scratch run of the head:** `Datasec.Suite.Panel.SharePoint.Tests  Total: 33, Errors: 0, Failed: 0` (the seat's number).

## The six questions

1. **Any view value to a page without `PanelHtml.Text` or `PanelHtml.Handle`?** No. Every name goes through
   `PanelHtml.Text(PanelHtml.Shorten(..))` (`SitesPage.cs:54`, `LibrariesPage.cs:45`, `:58`, `LibraryFolderPage.cs:59`, `:87`,
   `LibraryScanPage.cs:39`, `:55`); the typed text through `PanelHtml.Text` (`SitesPage.cs:37`); every handle, cursor, field and
   key through `PanelHtml.Handle` (`SitesPage.cs:25`, `:29`, `:53`; `LibrariesPage.cs:19`, `:20`, `:24`, `:44`;
   `LibraryFolderPage.cs:20` to `:28`, `:62`; `LibraryScanPage.cs:22` to `:29`, `:54`). Every other appended string is a constant
   or a `SharePointStrings`/`PanelStrings` text, also through `Text`. Control: my mutant `ctlSiteNameNotEncoded` (site name
   appended raw) turned 3 cells red.
2. **Any link, form target or query value leaving `/panel/` or carrying a non-handle?** No. Every `href`/`action` is a
   `SharePointPaths` constant (`SharePointPaths.cs:11` to `:20`) or `PanelPaths.Apps`/`SignOut` (`/panel/apps`, `/panel/sign-out`,
   `PanelPaths.cs:10`, `:13`), followed only by handle values (`LibraryFolderPage.cs:91` to `:119`). The typed text never enters a
   link: the More link of the site list carries `?page=` only (`SitesPage.cs:62`). `PageScan.Origins` (`PageScan.cs:35-36`) runs
   over every page in SP07 and SP10.
3. **A service id or a typed value to a page?** No service id: the views carry host handles and names only
   (`SharePointViews.cs`), the Panel has no reference to the SharePoint module (no `ProjectReference` changed: no csproj in the
   diff). The only typed value shown is the user's own search text, encoded and bounded (D7). Typed column values are never
   rendered: every field is `value=""` (`LibraryScanPage.cs:65`, `:70`).
4. **Every bound at its edge?** Yes, each pinned both sides: 25 render / 26 `TooManyEntries` on all three list pages (SP09,
   `SitesPage.cs:32`, `LibrariesPage.cs:27`, `LibraryFolderPage.cs:31`); 10 render / 11 `TooManyEntries` (SP06,
   `LibraryScanPage.cs:32`); 255 shown / 256 not (SP02, `SitesPage.cs:37`, `Length > 255` in UTF-16 units, the same measure as
   the module's `SharePointBrowser.cs:78`). Control: my mutant `ctlSitesBoundOff` turned 1 cell red.
5. **A README line stating a device or Microsoft behaviour as fact?** No. The device's drawing and SharePoint's value forms are
   both marked UNMEASURED (`S/README.md:46` to `:49`); line 28's claim that the two enums mirror the module's was checked against
   `LibraryItem.cs:6-16` and `LibraryColumn.cs:4-20` at BASE (same members, same order). Two wording slips, Finding 3.
6. **A column field name other than `col-` + a handle; a check box value other than `yes`?** No. The name is
   `SharePointPaths.ColumnFieldPrefix + PanelHtml.Handle(column.Field)` (`LibraryScanPage.cs:54`), each field pre-checked at `:29`;
   the check box value is the literal `yes` (`LibraryScanPage.cs:58`). SP06 pins all five field lines; SP08 row `field` pins the
   refusal.

## Findings (ranked; none blocks the landing)

1. **LOW-MEDIUM: no cell pins `PanelHtml.Shorten` at any of the seven name places (MEASURED).** My scratch mutant
   `gShortenDroppedEverywhere` (every `PanelHtml.Text(PanelHtml.Shorten(` replaced by `PanelHtml.Text((` in the four pages) built and
   printed `Total: 33, Errors: 0, Failed: 0`; its controls fired (above). Encoding still holds, so nothing unsafe reaches a page,
   but the kit's P1 names `Shorten` and the 65536-byte budget proof (P4) rests on it: without it a name's length is unbounded and
   no frozen cell would notice. Owed: one cell, a name over 80 units shown as its first 77 and `...` on each page (round 2 or a
   later lane; frozen cells were not changed by this gate).
2. **LOW: SP10's worst case is not the heaviest (MEASURED, confirms the seat's DERIVED).** With names of U+FFFF (8 bytes a unit,
   300 units, shortened), a 255-unit typed text of U+FFFF and 128-character handles, my scratch weights were
   `22904 25572 30749 10620` bytes (sites, libraries, folder, scan): the heaviest is 47 % of 65536.
3. **LOW: two README wording slips (`S/README.md`).** `:33` "every address is a path under `/panel/sharepoint/`", yet every list
   page's footer links `/panel/apps` and `/panel/sign-out` (`SitesPage.cs:73-74`). `:35-36` "a ... column name is never rendered",
   yet its own table (`:26`) feeds `ColumnField.Name` from `LibraryColumn.DisplayName`, which is "its name when the answer gave
   none" (`LibraryColumn.cs:35`): a column's name can be shown as a label (never as a field name). Neither is a device or Microsoft
   fact; a later lane's line.
4. **LOW (the seat's, confirmed by reading):** an undefined `SharePointItemKind`/`SharePointColumnKind` value renders as a plain
   text line / text field (`LibraryFolderPage.cs:71`, `LibraryScanPage.cs:67`) with no failure; nothing leaves unencoded.
5. **INFO:** the first-pass handle checks of site handles are unobservable (my mutant removing `SitesPage.cs:29` stays green,
   because `:53` checks again and no page is returned on a throw); harmless, the documented "checked before any text is built" is
   not testable. The same mutant on folder items (checking only non-file items) turned 1 cell red, so SP08's `item` row is real.
6. **INFO (the seat's):** the module README (a root file) goes stale on landing: `src/Datasec.Suite.Panel/README.md:36`
   ("exactly three POST forms") and `:57` (SharePoint pages not built). Owed to the later shell line.
7. **INFO:** the site list's More link drops the typed text by design (D7); the host's cursor must carry the search. Owed to the
   host lane with the handle table.
8. **INFO:** CodeQL is not part of `ci.yml` (it is the only workflow file at the head; its four jobs are at lines 24, 85, 114,
   231). `main`'s check runs show `Analyze (csharp|actions|python)` from outside it; the branch push had 4 check runs. The pull
   request's own CodeQL result is the check to read before the squash.

## What the frozen cells cannot fail on (adversarial summary)

`Shorten` removal (Finding 1, MEASURED); the order of the first-pass handle checks (Finding 5); a heavier-than-SP10 page within
the budget (Finding 2, MEASURED); an undefined enum value (Finding 4); duplicate field handles and a browser's submit behaviour
(outside the frame, the host's or UNMEASURED). Every other property the brief names has a cell that turns red, shown by the
seat's 11 mutants and my three controls.

## FOR RECORDS

The SharePoint panel pages (the site list with its GET search, a site's libraries, a library folder, and the scan page with one
field per offered column, at most 10) landed as pure renderers over their own view models in `Apps/SharePoint/`, with 13 cells
(33 test cases), 10 added files and no landed file changed; the committed bytes equal the frozen manifest, 11 of 11 mutants
matched, and the hosted linux, windows, rules and secret-scan jobs passed at `2de6703d` on `main` `e5322eb4`. An independent G1
gate found no value reaching a page unencoded, no link or form target leaving `/panel/`, no service id rendered, and every bound
pinned at its edge; it measured one test gap (the name-shortening step has no cell) and the heaviest page at 30749 bytes of 65536.
Owed: a cell for name shortening; two README wording fixes in this folder; the host routes and handle table; the shell line that
links the launcher tile and updates the module README.
