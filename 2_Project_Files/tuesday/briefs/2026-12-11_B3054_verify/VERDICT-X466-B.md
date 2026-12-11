# VERDICT X466 reader B (B3054B): adversarial, a newly visible entry point

Reader B, Opus. Started Fri 11 Dec 2026 16:48:23 AEDT, written about 16:52 AEDT (by `date`). Read only: git read verbs on `<lane>/clone`, `gh api -X GET`, no dotnet run. Every run figure below is RELAYED from STATUS, not re-run.
Read whole: commission B3054, kit B3050A (Stamp S1-S7 included), drafter report, ANSWER-1/2/3, STATUS (through `READY B3050A-X466: 412bd94b...`), project CLAUDE.md.

## Subject, measured
- Clone HEAD `412bd94bceafacd3ec68fae222536f825915c6b3`. Main by GET `894acec6c1e4a3126285234538f7c71b233f41e9`; branch by GET `412bd94b...`.
- Compare GET 894acec6...412bd94b: ahead 1, behind 0, 16 files, all `modified`. Sorted GET list == sorted `<lane>/gate/owned_x466.txt` (diff empty, 16 lines). The files: LauncherPage.cs, PanelShell.cs, PanelRoutes.cs, SharePointPageTests.cs, TeamsPlacesTests.cs, PlaybookStyleTests.cs, ShellFrameTests.cs, ShellPageTests.cs, ShellPlacesTests.cs, StatePageTests.cs, UniversalPrintSettingsPageTests.cs, CommonRoutesCellTests.cs, PanelAppRouteCellTests.cs, PanelCellTests.cs, PanelPermissionCellTests.cs, PanelRouteCellTests.cs.

## 1. Switch OFF for the session: tile and rail link
- Launcher: `PanelRoutes.cs:169` `new(PanelApp.UniversalPrint, !session.IsOff(PanelApp.UniversalPrint))`. This is the only `LauncherPage.Render(` caller in src (`PanelRoutes.cs:171`). It has NO profile term. `LauncherPage.cs:92` draws a link only when `target is not null && tile.Available`. Otherwise `:98-99` draws the `lt-off` span with no href. So when switched off: not a link, at Compact, Standard and Large alike.
- Rail: `PanelShell.cs:72` `PanelRail.IsOff(app) ? null : LauncherPage.Target(app)`, and null is the `rl-x` span with no href (`:75`). `PanelRail.IsOff` holds only inside `PanelRail.Render` (`PanelShell.cs:147-170`, thread-static, synchronous `render()`). `PanelRoutes.WriteAsync` enters that scope with the session's off set whenever `LiveSessionAsync` stored the session (`PanelRoutes.cs:754`, `:916-917`). The rail has no profile term.
  - Who draws a rail: `PanelShell.Render` (28 page files under Apps/ plus SignOutPage.RenderAsk) and `StatePage.cs:113`. StatePage's only src caller is `HeldJobsPage.RenderListUnavailable`.
  - Each is rendered by a Panel route after it takes the live session (grep of RenderAsync callers vs LiveSessionAsync per Server file).
  - The hub, sign-in and phone pages (`Oxpd1/*`, `SignOutPage.RenderDone`) use HubFrame and draw no rail.
  - Result: no rail page is drawn for a session outside the off scope.
- CSS and script: `lt-off` and `rl-x` appear only in PanelStyle.cs styling (`:442-465`). Nothing turns them into a control.
- The route: `UniversalPrintRoutes.HeldAsync` (`:70-131`) is unchanged by this diff. ServerHost.cs and UniversalPrintRoutes.cs are not in the 16. It was already mapped at BASE (`ServerHost.cs:241`). It still checks HTTPS and the live session and does NOT read `IsOff` (R459).
- Does this change make R459 worse? No:
  - (a) The link is drawn only to a live session that could already GET the route directly.
  - (b) The route was already linked at BASE from Universal Print's guide and info pages (`CommonRoutes.cs:172`, Close). Those pages are IsOff-gated (`:93`). It was also linked from the 503 page's Try again (`HeldJobsPage.cs:146`).
  - (c) Nothing in src switches Universal Print off. The `SwitchOff(PanelApp.` callers are OneDrive `PanelRoutes.cs:238`, `MailflowRoutes.cs:356`, `SharePointRoutes.cs:568` and `TeamsRoutes.cs:295`. So the off state is reached only by CI15's `rig.Sessions.Find(cookie)!.SwitchOff`.
  - With the switch off, the link is hidden (CI15). A typed GET still serves, exactly as at BASE.

## 2. Default job source (lab off)
- `ServerHost.cs:143` registers `PanelHeldJobSource.Read(configuration)`. Absent, empty or `off` gives `NotWiredHeldJobs` (`LabHeldJobs.cs:24-28`). Its `ListAsync` throws `PanelHeldJobsException` (`PanelHeldJobs.cs:49-50`).
- That exception becomes `HeldAsync:103-107`: 503 with `HeldJobsPage.RenderListUnavailable(profile)`.
- That page (`HeldJobsPage.cs:133-147`) offers only Apps (`/panel/apps`), Try again (Held) and the rail (the same links the session already has). No release, pull or print control.
- L15 pins the 503 status and the page bytes at all three profiles (`PanelAppRouteCellTests` E49 rows). STATUS relays L15 green.
- Signed-out or other-role sessions: none gains a link. The launcher and rail pages all need a live panel session. The signed-out and hub pages draw no rail. The target route needs the same live session (403 SignInAgain otherwise). There is no role concept in PanelSessions.cs (grep `role`: 0).
- No page now links to a route that a session which could not reach it before can reach.

## 3. SP04 narrowing (`SharePointPageTests.cs:67-70` at 412bd94b), plant reasoning
The cut runs from `<div class="rail">` to the first `</div>\n` after it.
- Today: `PanelShell.Rail` (`:65-84`) holds only `a` and `span`, and it closes with `</span></a></div>\n`. So the cut is exactly the rail.
- `LibraryFolderPage` cannot write into the rail: `Rail(encodedApp)` takes only the app name. So every page-owned place stays checked: header, ctx back and controls, cnt rows, footer.
- Plant, a print action outside the rail: a row link or button in cnt, a footer action, or a ctx control whose href holds `print`. Each lies outside the cut, so line 70 reds. ANSWER-3 PROOF 2 is a relayed red on exactly that (row link `/panel/sharepoint/print?site=S1`, failed at :70).
- Plant, a Universal Print link outside the rail: its href holds `universalprint`, which contains `print`. Red.
- Plant, a nested div in the rail: the first `</div>\n` can only come EARLIER, so the cut can only shrink. The rest of the rail then stays in the checked text. If the rail's Universal Print href is in that rest, the test goes red (loud, a false red, never a silent pass). A nested close with no LF changes nothing.
- Plant, no rail: `railFrom` is -1, so `IndexOf(...,-1)` throws and the test reds (loud).
- **Minor M1 (future fragility, no effect today):** if the rail's own close ever loses its LF, the cut runs on to the next `</div>\n`. That is the end of the ctx block (`PanelShell.cs:121`), so the back link, the title and the ctx controls (`ShellPlaces.ContextControls`) would leave the print check unseen. Today the library page passes `string.Empty` there (`LibraryFolderPage.cs:81`). Suggested later hardening, not for this PR: assert that the cut text ends with the rail's Sign out (`rl-so`) anchor plus `</div>\n`, or that it contains exactly one `<div`.
- Info I1 (from before this change, unchanged): the check is ordinal lower-case `print` on the Standard root only. A label `Print` with no lower-case href would pass. The folder pages (`inner`, `underRoot`) were never checked. Both were true of line 67 at BASE.

## 4. Hosted and hygiene
- check-runs GET on 412bd94b: total 4. linux completed success, windows completed success, rules completed success, secret-scan completed success.
- STATUS hosted line: PASS, run 48721166203, total 6339 on both legs (skipped 4 and 21), rules clean 1229, unit 168 floor 168. `<lane>/logs/hosted3.out` agrees: `total: 6339` x2 per leg, `RULES: clean (1229 files)`. Main has not moved (GET 894acec6).
- Commit message: the raw `cat-file` body is byte-equal to `gate/commit-message-x466.txt` (sha256 715e3380...2eaf = kit).
- Over the message plus the 90 added lines:
  - Non-ASCII 0.
  - Seat ids, B, S and R numbers, person or seat names: 0, by `[XBSR][0-9]{3,4}|Kam|Kreiser|Tuesday|Wednesday|Friday|seat|drafter`. The positive control (`X466`, `B3054`, `Kam`) fired 3.
  - `Backlog 486` is the allowed records line.
- Author and committer are the repo's configured identity (`kamil.kreiser@datasec.com.au`, git metadata, not message text). Info only.
- Seat errors relayed from STATUS:
  - The `cd` had no effect on files.
  - The mutant-binary whole run was quarantined. A valid rebuilt run followed: 6339 failed 0.
  - The committed tree is the Rule 3 AFTER set plus ANSWER-3's one file.
  - Neither error reaches what was committed.

## Findings
- Blocker: none.
- Major: none.
- Minor M1: the SP04 cut depends on the rail's close being `</div>\n`. A future rail without that LF would hide the ctx block from the print check. No effect at 412bd94b.
- Info I1: SP04's print check is lower-case ordinal and covers the Standard root only (true before this change).
- Info I2: R459 (Held does not read IsOff) is unchanged and not made worse. The link is hidden while switched off, the route was already linked at BASE, and no src path switches Universal Print off.

VERDICT B3054B: GO
