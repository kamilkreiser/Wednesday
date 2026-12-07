VERDICT: GO WITH FINDINGS

# G1 gate B2765 on OXPd PR 226 (seat X329, kit B2754A), read-only

PR 226 head d511cf500a70ed043793c1402db90224e98c7269, BASE main bd13ab8950d19fc45ecb63b1052bdc1beca76e3a.
- Instrument: GET pulls/226 at 21:34:15 AEDT showed open, not merged, 28 files, +810 -27, base sha = BASE.
- Instrument: GET compare main...d511cf50 showed ahead 1, behind 0, 28 files, merge base = BASE.
- Diff read with `git diff` in the lane clone `<lane>/clone`; `git rev-parse HEAD` there = d511cf50. The lane folder itself is not a repository.
- Read whole: the commission, the kit (62 lines) and STATUS (111 lines). The product diff (src, 12 files) and the test diff (16 files) were both read whole.
- Exception: CommonRoutesCellTests.cs (403 added lines) was read by cell signature and key asserts only, not line by line.

## Findings

**Blocker: none. Major: none.**

**Minor M1: two stray-text checks are loosened page-wide, not on the first page only.**
- Where:
  - tests/Datasec.Suite.Panel.SharePoint.Tests/SharePointV2Tests.cs:122 (SV05 helper)
  - tests/Datasec.Suite.Panel.Teams.Tests/TeamsV2Tests.cs:249 (`Stray`)
- Change: both allowed sets gain "Information" and "App guide" for every page those cells scan. At BASE the sets did not hold these words.
- Effect: a stray "Information" or "App guide" text on a deeper SharePoint or Teams page would no longer be caught. The added words are only the two link labels, and no other entry changed.
- Instrument: `git diff` BASE..head, and `git grep` at head.

**Minor M2: P17's name and two summaries no longer describe what they test.**
- P17's name: tests/Datasec.Suite.Panel.Common.Tests/CommonPageTests.cs:301 is still named `..._exports_ten_types_...` but now asserts eleven types. The summary is corrected; the name is kept on purpose (STATUS D3).
- Docs: the SR01 and TP02 summaries and names in SharePointPlacesTests and TeamsPlacesTests are stale (STATUS FOR TUESDAY).
- Records follow-up only. Instrument: `git diff`.

**Info I1: one changed file is outside owned_x329.txt.**
- File: tests/Datasec.Suite.Panel.OneDrive.Tests/OneDriveV2Tests.cs, OV02 (STATUS D2).
- The diff is 1 line removed and 2 added. The expected shell gains exactly the two links as ShellPlaces. This meets the kit's OWNED PATHS property.
- Instrument: `git diff`.

**Info I2: Universal Print's header links are drawn but not yet reachable through the host.**
- The links are drawn by HeldJobsPage.Render (src/Datasec.Suite.Panel/Apps/UniversalPrint/HeldJobsPage.cs, ShellPlaces line in the diff hunk at :73-76).
- The host still serves Universal Print's state page, because no job source is wired. The info and guide routes themselves are mapped.
- Instrument: `git diff`, plus STATUS (RELAYED).

**Info I3: the information page makes one live Graph read per open (OneDrive reads every page of the root listing).** This is the design note's accepted cost. RELAYED from STATUS, not measured.

## Answers to the six questions

**(1) Does every product change do what the kit allows and nothing more? Yes; I found no product change the kit did not order.**

Instrument: `git diff` BASE..head over src.
- CommonPaths.cs: new; ten literal paths and `Info`/`Guide` lookups. (DESIGN 1)
- CommonRoutes.cs: new; one GET handler. (DESIGN 2 and 4)
- ServerHost.cs: one added line, `CommonRoutes.Map(app);`, at :235. The phone entry line :202 is unchanged.
- Datasec.Suite.Server.csproj: one unconditional PropertyGroup, `<Version>0.1.0</Version>`. (DESIGN 3) No other csproj, package or lock file changed: none appears in `git diff --stat`.
- CommonLayout.HeaderLinks: two `hb no-c` links.
- The five first pages (BrowsePage, SitesPage, TeamsListPage, MailListPage, HeldJobsPage) pass the links through ShellPlaces. (DESIGN 5)
- Server README:18 now reads "the settings page, its confirmation and its change answer TryLater" (393), and two route rows are added. (DESIGN 6)
- Common README names both routes.
- None of the kit's never-touch files changed: PanelRoutes.cs, PanelSessions.cs, the app route files, Options, Hub, lock files, .github and build are all absent from `--stat`.

**(2) Was any check skipped or weakened? None skipped; two loosened (M1).**
- Of the 27 removed lines, each test removal is replaced by an equal or stricter expectation:
  - SR01 (SharePointPlacesTests.cs:39) and TP02 (TeamsPlacesTests.cs:59) now require the exact links on the first page and still require sign-out alone on every other page.
  - OG01 (OneDriveOriginTests.cs:44) is still an exact count, with the links added.
  - V07 (MailflowShellTests.cs:166-167) is tighter.
  - MP01's HeaderRefresh gains exactly the two links.
  - P17's list gains `CommonPaths` and is still exact.
- The only loosenings are SV05 and TV05 (M1).
- grep of added lines for `Skip =`, `SkippableFact` and `Assert.True(true)` found 0 matches.
- PanelAppRouteCellTests' new AppGraph hook `FirstListAnswer` acts only when non-zero (default 0), so landed cells are unaffected.
- Instrument: `git diff` and `grep`.

**(3) Can the status probe switch an app off, or show a token or secret? No to all three, checked at source.**
- **Switch-off:** `SwitchOff` is called only in route files: PanelRoutes.cs:228, SharePointRoutes.cs:566, TeamsRoutes.cs:293 and MailflowRoutes.cs:356. CommonRoutes.cs calls none of them and no `AddRef`/`AddHandle`. The module clients it calls (MyDriveBrowser.ListRootAsync, SharePointBrowser.SearchSitesAsync, TeamsBrowser.ListJoinedTeamsAsync, MailReader.ListAsync) have no `SwitchOff` hit. Instrument: `git grep` at head.
- **Token or secret on a page:** the page view is built from `(app, Version, service, cloud, FirstList(app))` only (CommonRoutes.cs, InfoAsync), and the result of the read is discarded.
- **Log lines:** the probe writes none itself. The landed GraphClient logs method, host, attempt, status and wait only (GraphClient.cs:105-110). The landed cell PanelCellTests.cs:554 (P17, no token in any log line) is unchanged.
- **Where the address and token come from:**
  - Tokens are `new SessionGraphTokens(broker, session.Handle, session.Device)` (CommonRoutes.cs:124), the same form as PanelRoutes.cs:217.
  - The address comes from the landed first-list clients, called as their routes call them: TeamsRoutes.cs:69, PanelRoutes.cs:219, MailflowRoutes.cs:79 (the same MailReader constructor).
  - SharePoint passes `null` where its route passes the user's search text (SharePointRoutes.cs:89), so no request value is used.
  - CI10 (CommonRoutesCellTests.cs:286-302) asserts every Graph request is a first-list address and that no app is off afterwards. That claim is RELAYED: I read the asserts but did not run the cell.

**(4) Is any request value other than path, query and session cookie read? No.**

CommonRoutes.cs reads the following from the request (instrument: reading the source):
- the route literal (:49-50);
- `PanelRoutes.NotHttps(context)` (:81, the landed scheme check);
- `LiveSessionAsync` (:86, the cookie);
- `PanelRoutes.ProfileOf(context, session)` (landed; the device's profile);
- `QueryString.HasValue` (:106, refuse only);
- `RequestServices` and `RequestAborted` (:123, :126).

`ProfileOf`'s internals were NOT TESTED by me. It is landed code shared with every route.

**(5) Do paths match case-blind at BASE too, or is that new? Is it a risk?**
- At BASE, ServerHost.cs maps every panel route with literal `MapGet`, and I found no `RouteOptions` or case setting there. Instrument: `git grep` returned no hit.
- ASP.NET Core endpoint routing matches literal segments case-insensitively by default. That is framework knowledge; I did not measure it on a landed route.
- I found no landed test that requests a case variant: `git grep` for upper-case `/panel/` paths at BASE found only StateRules href refusals. So the seat's measurement (`/panel/OneDrive/info` returns 200) is the only measurement, and whether e.g. `/panel/OneDrive/browse` answers the same is NOT TESTED.
- Risk, as a question: is it a risk if a case variant reaches the same handler? The app comes from the closure over the registration enum (CommonRoutes.cs:49-50), not from the path text. So the switch, the Compact check and the probe run the same way for any spelling. I see no bypass. A trailing slash returning 200 is the same framework default.

**(6) Checks and CodeQL on the PR head (GET check-runs for d511cf50; the pull_request run uses the merge ref). All green.**
- First read at 21:34:15 AEDT:
  - CodeQL was neutral, titled "1 configuration not found", because `/language:csharp` was still running.
  - linux, windows and Analyze (csharp) were in progress.
- Final read at 21:43:12 AEDT, all completed success:
  - CodeQL: success, "No new alerts in code changed by this pull request".
  - pull_request run 47801245315: rules 10:33:13Z, secret-scan 10:33:55Z, linux 10:40:00Z, windows 10:43:00Z.
  - Analyze: python 10:33:57Z, actions 10:33:50Z, csharp 10:39:17Z.
  - GET code-scanning/alerts for ref refs/pull/226/merge, state open: 0.
- Push run 47799090274: success, linux, windows, rules and secret-scan completed 10:20-10:27Z.
- The test totals in those runs (5552, etc.) are RELAYED from STATUS. I did not read the job logs.

## FOUND
Two Minor findings (M1 test loosening, M2 stale names) and three Info items (I1 OV02 out of list, I2 Universal Print links unreachable, I3 per-open cost). No Blocker or Major.

## TESTED
- The diff BASE..head, whole.
- Product scope against the kit.
- The probe's sources and SwitchOff call sites.
- Log statements of GraphClient.
- The request values read.
- Removed and replaced assertions, and skip markers.
- PR, compare, check-runs, workflow runs and code-scanning alerts, all by GET.

## NOT TESTED
- No build or test run by me: the seat's local totals, mutants and hosted totals are RELAYED.
- The internals of `ProfileOf`.
- Case-blind matching on a landed route (framework default, not measured).
- The 403 added lines of CommonRoutesCellTests.cs, line by line.
- Runtime behaviour of DESIGN 4's edge readings (404 counted Available, module exception counted Connected/Available), beyond reading the catch clauses at CommonRoutes.cs:148-160.

## HOW
- Read tool for the commission, kit and STATUS.
- `git -C '<lane>/clone'` read verbs only: rev-parse, log, diff, show, grep.
- `gh api -X GET` under the project GH_CONFIG_DIR.
- No writes except this file. No fetch, checkout, commit or `cd`.

GATE B2765-X329: GO WITH FINDINGS
