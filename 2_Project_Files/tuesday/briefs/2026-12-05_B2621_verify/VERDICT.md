# VERDICT B2621: G2 gate of X260 (OXPd text lane: owed 322, 327, 328, 329; kit B2617A), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 08:06:47 AEDT, last GET 08:12:39 AEDT, written 08:12 AEDT 2026-12-05.
Head `b2554c949e662ca522bd8bdf98f47bbd6b3baad5` on `b2617a/x260-text-owed-322-327-328-329` (pull request 183, open, `mergeable`
true; `mergeable_state` `blocked` at 08:10:01 while its PR checks ran, `clean` at 08:12:39); one parent
`589f8a12871e5c27be3de77cfe63af3d2067d8e4` = `commits/main` at 08:10:01. GET `commits/b2554c94`: author and committer
`kamil.kreiser@datasec.com.au`, 11 files, +47 -31. GH_CONFIG_DIR confirmed by `ls -d` only (no file in it read). Tarballs of
head and of `589f8a12` unpacked under `fleet/state/s401/d2621/{head,main}` (1122 files each); `diff -rq main head` lists exactly
the 11 paths; `diff -ru` (`d2621/head.diff`, 232 lines; 47 added, 31 removed) is the diff read whole below. The eleven files at
head: sha256 equal to THE FILES' AFTER column (11 of 11), at `589f8a12` to its BASE column (11 of 11).

## Answers

1. **Every new sentence says what BASE's code does, no more** (each read against its source line at BASE myself):
   - **E1** (`IppJobStatusUpdate.cs:9`-`:11`): `IsReason` (`IppRequestBuilder.cs:292`-`:293`) = length > 0 and each char a-z, 0-9,
     `-`, `_`, `.`; sent by `Reasons.Select(IppValue.Keyword)` (`:183`; `IppValue.Keyword` = `FromString(IppTag.Keyword, ...)`,
     `IppValue.cs:42`, no rule of its own); the password's encryption rule is `IsKeyword` (`IppJobPassword.cs:13` max 255,
     `:56` first char a-z). True.
   - **E2** (`IppRequestBuilder.cs:168`, the literal): guarded by `!IsReason(reason)` (`:166`); the message names exactly that
     rule. True.
   - **E10, E11** (module README `:6`-`:10`, `:86`-`:88`) against `ServerHost.cs:194`-`:215`: served = entry/`HubPaths.Prompt`
     -> `EntryPageAsync` -> `SignInPromptPage` (`:196`-`:197`, `PanelRoutes.cs:779`, `:786`), launcher (`PanelPaths.Apps`),
     OneDrive browse/scan/print, SharePoint Sites/Libraries/Folder (`:205`-`:207`), Teams Joined/Channels (`:208`-`:209`),
     Mailflow Inbox/Message (`:210`-`:211`), sign-out GET/POST. `HubPaths.Microsoft` (`:198`) -> `MicrosoftPageAsync` = 503 with
     `ErrorPage` General (`PanelRoutes.cs:792`): the error page, not a hub page (the Hub folder's pages are `SignInPromptPage`,
     `ConfirmingPage`, `LinkBadgePage`; no Microsoft page class). Census under head `src/Datasec.Suite.Server/` (`grep -r -l -i -F`):
     `Panel.Apps.Common`, `Panel.States`, `Panel.Apps.UniversalPrint`, `ConfirmingPage`, `LinkBadgePage`, `StatePage`,
     `MessageDialog`, `InformationPage`, `AppGuidePage`, `UploadResultPage`, `HeldJobsPage`, `TeamsPaths.Scan`,
     `MailflowPaths.Compose`, `SharePointPaths.Scan`, `MailComposePage`, `ChannelScanPage`, `LibraryScanPage`,
     `HubPaths.Confirming`, `HubPaths.LinkBadge`, `HubPaths.Cancel` each 0 files; controls `Panel.Hub`, `Panel.Apps.Teams`,
     `SignInPromptPage` 2 files each. Scan options and print options are pages under `Apps/Common/Options/` (`ScanOptionsPage`,
     `PrintPreviewPage`, ...), covered by "every page under `Apps/Common/`". So "no other sign-in hub page" and "the host routes
     of ... the sign-in hub's pages after its prompt" are true by page; see I2 for the Microsoft path.
   - **E3, E4, E5** (Teams): `TeamsRoutes` handles at `:78`, `:146`; `TeamsFiles`, `PostFileAsync`, `GetFilesFolderAsync` 0 files
     under the server (control `ListJoinedTeamsAsync` 1). True.
   - **E6, E7** (Mailflow): `MailflowRoutes.cs:20`-`:21` "nothing marks, moves, writes or sends"; handle `:81`; `MailComposer`,
     `SendMailAsync` 0 under the server (control `MailReader` 2). True.
   - **E8, E9** (SharePoint): handles `SharePointRoutes.cs:89`, `:151`, `:231`; `PanelRefKind` (`PanelSessions.cs:339`-`:364`) has
     Site, Library, LibraryFolder, no column kind. True ("maps every ... it lists": see I3).
   - **E17** (Jobs `:128`-`:131`): `WhichJobs = ["not-completed", "completed"]` (`PrintJobSender.cs:34`); `FindAsync` returns at the
     first list whose `Match` is non-null (`:159`-`:181`); `Match` refuses a second wanted group in ONE answer (`:338`-`:361`);
     the last find is `FindAttemptAsync` over every send's name (`:238`, `:276`-`:277`). True (see I4).
   - **E18** (Jobs `:178`-`:179`): re-run census, `grep -r -n -i -w` over head `src/**/*.cs` outside `src/Datasec.Suite.Jobs/`:
     `SendReconciledAsync` 0, `TrackAsync` 0, `FindJobAsync` 0; `Sweep` 22 lines, every one another type's own `Sweep`
     (`TokenBroker`, `SignInFlow`, `PanelSessions`, `JobMap`) or a comment; `\.Sweep\b|Sweep)` outside Jobs: 3 comment lines of
     `PanelSessions.cs`, no call. Controls: `SendAsync` 76 lines (`PanelPrinter.cs:62` `sender.SendAsync`), `WipeSession` 1
     (`PanelRoutes.cs:674`). The Lab (`src/Datasec.Suite.Lab/Commands/Print/PrintCommand.cs`) is the one other project naming
     `PrintJobSender`; it calls none of the four. True.
   - **E12-E15**: see 4. **E16**: line 5's list unchanged and true (gate B2615's m2 census); pointer dropped.
2. **No old false clause is left in a rewritten sentence.** The census of every OLD phrase (`grep -c -i -F`, main | head):
   `each a keyword` 1|0; `reason of the update is not a keyword` 1|0; Teams `The host (not built yet)` 1|0, `The host runs them`
   1|0, `host routes and the handle table` 1|0; Mailflow `The host (not built yet)` 1|0, `host routes and the handle table` 1|0;
   SharePoint `routes are not built yet` 1|0, `host routes and the handle table` 1|0; module `Mailflow or States page` 1|0,
   `The sign-in prompt page` 1|0, `the Universal Print pages` 1|0, `print options (copies)` 1|0; the four `PageScan.cs`
   `ahead of the app test projects' copies` 1|0 each; Jobs `when both are listed the find refuses` 1|0, `the Limits below name
   what it does not` 1|0, `Nothing calls` 1|0. Controls `not built` (module) 1|1, `PollInterval` (Jobs) 3|3.
   **Siblings in the same owned files:** one stays false (m1, SharePoint `:60`-`:61`, named by the seat as (viii), not by the
   kit) and one reads oddly beside the new Limits line (I1, Jobs `:158`). Module README `:43`-`:46` (tag list) and `:50`
   (OneDrive folder page the host serves) agree with the new text.
3. **Every `.cs` change is a comment line, but the one literal.** The 47 added and 31 removed lines: `IppJobStatusUpdate.cs` 3
   `///` added, 1 removed; the four `PageScan.cs` 3 `///` added, 2 removed each; `IppRequestBuilder.cs` one line, the literal
   at `:168` (141 characters; every other added line at most 120, READMEs at most 118, by `awk`). Added lines above 0x7E: 0
   (control fires on `café`). B-number/seat/`oxpd2`/person/`owed` in added lines: 0 (control: the commission 8). **No test
   reads that exception's `.Message`:** over the whole head `tests/` tree, `reason of the update|not a keyword|hyphen,
   underscore` 0 lines (rc 1; control `Reasons|the job password holds no octet` 3 in `InfraRequestTests.cs`); the reason
   refusals are `Assert.ThrowsAny<ArgumentException>` only (`InfraRequestTests.cs:246`-`:248`); the file's two `.Message` reads
   (`:310`-`:311`) are of the job-password refusal. No `src/` file calls `IppRequestBuilder.UpdateJobStatus` (0 hits; only the
   record's own declaration), so the new text reaches no rendered byte and no log today; no test or build tool reads
   `IppRequestBuilder.cs` as text (`grep -r -l` over `tests/` and `build/` for `IppRequestBuilder.cs|Ipp/`: 0).
4. **The four panel copies stay byte-equal; the four app copies are untouched.** Head: Panel, Hub, Common, Panel.UniversalPrint
   `289e2dd2...` x4 (= kit AFTER); Mailflow, OneDrive, SharePoint, Teams `b550681f...` x4, equal to main's. `diff` panel vs
   Teams copy at head: lines 8-10 (the comments) and 19 (`"div", "h3", "b",` against `"div",`) only, so "allows two tags more,
   h3 and b" is true; the library's `tests/Datasec.Suite.UniversalPrint.Tests` holds no `PageScan.cs` (8 files named so, all
   listed above), so "Universal Print test projects" can only mean the panel one.
5. **Each owed item's closing condition holds at head.** 322: "both sentences name the character rule" (E1, E2; census 0|0).
   327: "each sentence says which routes are mapped and which are not, with a census that the old sentence is gone" (answer 2,
   11 sentences 0 at head). 328: "the four sentences say the panel copy allows h3 and b more, with a census" (4 x 0). 329:
   ":129 says the find refuses when both are listed in the same list and one in each list gives the not-completed one" (now
   `:129`-`:131`, true) "and either line 5 drops its pointer ... or the Limits add TrackAsync and FindJobAsync" (both done).
   The BACKLOG items stay `[ ]` (read only); closing them is the records lane's.
6. **PR 183 title and body are true of the diff.** Title (= commit subject, 240 characters, the Q-A1 include form): every
   clause matches a hunk; it says "corrected", not that any item is closed. "the panel READMEs" means the four changed ones
   (I5). Body: the Co-Authored-By line; the compare link `589f8a12...b2554c94` (= the parent and head); "Seat hosted line:
   HOSTED b2554c94...: PASS" = the last line of the lane's `s7-hosted3-read3.out` (sha256 `546420fb...`, as STATUS says): run
   47423604947 attempt 1, linux and windows `total: 4948` x2, skipped 4/21, failed 0, guards 48/49, rules `ran 159, floor 159`,
   `RULES: clean (1122 files)`; CELL-WATCH 0 in the four job logs (control `total: 4948` 2 per leg log). `pulls/183`:
   additions 47, deletions 31, changed_files 11, commits 1.

## CHECKS

`commits/b2554c94.../check-runs` read by GET at 08:12:39 AEDT: 12 rows, **all `completed success`**. Push run `47423604947`
(suite 128244740282): linux, windows, rules, secret-scan. Pull request run `47425273116` (event `pull_request`, attempt 1, suite
128249255714): linux, windows, rules, secret-scan (linux and windows were `in_progress` at 08:10:10). PR dynamic CodeQL
`47425266561` (suite 128249235818): Analyze (actions), (python), (csharp) (csharp `in_progress` at 08:10:10). `CodeQL`
(github-advanced-security, suite 128249581299): success, "No new alerts in code changed by this pull request" (it read
`completed neutral`, "1 configuration not found", at 08:10:10 while Analyze (csharp) ran). `pulls/183` at 08:12:39: `mergeable`
true, `mergeable_state` `clean`.
**CHECKS: 12 of 12 success at Sat 5 Dec 2026 08:12:39 AEDT.**

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | `src/Datasec.Suite.Panel/Apps/SharePoint/README.md:60`-`:61` (unchanged; BASE `:59`-`:60`) | "the host checks each value by the SharePoint module's rules before it writes one". The host writes no column value: `SharePointFiles`, `ColumnValue`, `LibraryColumn` 0 lines under head `src/Datasec.Suite.Server/` (rc 1; control `SharePointBrowser` 3 in `SharePointRoutes.cs`), and the same file's new `:6`-`:7` says no route serves the scan page (S6). A sibling in an owned file that says more than the code (the class of gates B2609 m1 and B2615 m2). Named by the seat as OUTSIDE THE FRAME (viii); the kit's Q-A2 sweep missed it. | Owed to the next OXPd records pass or text round: say the module checks each value, and that no host route writes one yet. Not a fix round. |
| I1 | Info | `src/Datasec.Suite.Jobs/README.md:158` against `:178`-`:179` | "an expired job's files stay until the next call that touches it or the host's `Sweep`", while `:178`-`:179` says no other project calls `Sweep` (census, answer 1). The same pair stood at BASE (`:156` against `:176` "Nothing calls ... `Sweep` yet"). Not false as an upper bound, but it implies a host call that does not exist, and it leaves out the new spool's start (`:11`). | Records pass may reword ("or a `Sweep` call"). |
| I2 | Info | module README `:6`-`:10`, `:86`-`:88`; `ServerHost.cs:198`; `PanelRoutes.cs:792` | `/panel/hub/microsoft` IS mapped and answers 503 with the General error page. "no other sign-in hub page" and "the host routes of ... the sign-in hub's pages after its prompt" are true by page (no Microsoft page class; `ConfirmingPage`/`LinkBadgePage` unrouted), and "the error page" covers the 503. The README does not say the Microsoft path answers 503 (the Hub README, OUTSIDE THE FRAME (i), is the place). | No action in this lane. |
| I3 | Info | Teams README `:5`-`:6`, SharePoint `:5`-`:6`, Mailflow `:5` | "maps every team and channel [every site, library and folder item; every message] it lists to a handle": the routes give a handle only to the entries shown after the slice (`TeamsRoutes.cs:78`, `:146`; `SharePointRoutes.cs:89`, `:151`, `:231`; `MailflowRoutes.cs:81`), as their summaries say ("Every ... shown gets a handle"). The verb "lists" is BASE's wording kept. | No action. |
| I4 | Info | Jobs README `:129`-`:131` | "two jobs of the call in one list refuse the find" holds for a list the find reaches: with one job in not-completed and two in completed, the find returns the not-completed one and never reads completed (`PrintJobSender.cs:177`-`:180`). The clause before it ("the first list that names a job of the call gives the result") orders it right. | No action. |
| I5 | Info | PR 183 title | "the panel READMEs say which pages the host serves": the four changed READMEs; the Hub README still says "The host (not built yet)" (OUTSIDE THE FRAME (i), Q-A4). Elliptical, not false. | No action. |
| I6 | Info | STATUS DEVIATIONS D-1, D-7 | A stray `cd /dev/null 2>/dev/null` (failed, changed nothing); `hosted3.py` hit HTTP 502 twice on a job record and passed on the third plain read, no job re-run (all attempt 1 by GET). Process only. | Recorded. |

Counts: Blocker 0, Major 0, Minor 1, Info 6.

## FOUND / TESTED / HOW

- **FOUND:** one 11-path, `M`-only commit on `589f8a12`, each file byte-equal to the kit's AFTER column; every `.cs` change a
  `///` line but the one Q-A1 literal, which no test reads and no `src/` code calls; the four panel scanner copies equal, the
  four app copies untouched; every new sentence true at BASE's source (the routes, the hub's 503 Microsoft path, the last find,
  the four-member census); every OLD sentence gone, so each item's closing condition holds; PR title and body true; 12 of 12
  checks green with CodeQL "No new alerts". One Minor: an untouched SharePoint Limits sentence says the host writes column values.
- **TESTED (read-only):** the commission; B2603's Limits; the B2599 VERDICT for the form; kit B2617A whole (two pages) with its
  Stamp; STATUS whole; the diff whole; the five READMEs whole at head; `IppJobStatusUpdate.cs` whole; at BASE
  `ServerHost.cs:180`-`:225`, `PanelRoutes.cs:770`-`:800`, `IppRequestBuilder.cs:138`-`:194`, `:285`-`:296`,
  `IppJobPassword.cs:8`-`:60`, the first 30 lines of `TeamsRoutes`/`MailflowRoutes`/`SharePointRoutes.cs`, `PanelSessions.cs:336`-`:366`,
  `PrintJobSender.cs:28`-`:38`, `:150`-`:300`, `:330`-`:380`; head `Jobs/README.md` `:1`-`:20`, `:105`-`:180`; the Hub, Common,
  Options, States, UniversalPrint folder listings; `InfraRequestTests.cs:235`-`:255`, `:300`-`:315`; `SurfaceTests.cs:70`-`:100`;
  BACKLOG 322, 327, 328, 329 whole (awk); lane `s7-hosted3*.out`, the four `hosted-read3` job logs (counts), `s4-*.log`
  Total/Failed lines, `s4-build.log` tail; GETs `pulls/183`, `commits/main`, `commits/b2554c94`, check-runs (twice), actions runs
  by head_sha.
- **NOT TESTED:** no build, test or run of my own (no dotnet); the PR run's job logs (conclusions only); CodeQL beyond its
  check-runs; the local checks K1-K7 and `words.py` beyond STATUS (re-done in part: widths, ASCII, name scan, census, hashes).
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR (tarballs into `fleet/state/s401/d2621/`); `diff -rq`/`diff -ru`,
  `sed -n`, `awk`, `shasum -a 256`, `/usr/bin/grep -i` with positive controls; `python3 -I` only to print the PR JSON. Nothing
  written in any project; no credential file opened.

GATE B2621-X260: GO WITH FINDINGS
