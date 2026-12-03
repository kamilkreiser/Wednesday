STARTABLE: YES

# B2561A drafter report: lane A (OP1 L11 round 2), seat X234, OXPd_2

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2561A_SEAT-X234_oxpd2-l11-app-read-routes.md` (271 lines, 9 unfilled slots = S1 to S8 + the last line). Sidecar `.measured` beside it: 107 claims, 107 measured; `stamp_check.py <kit>` exit 0 (run after the last edit). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s373/d2561A/`. Drafter's first `date` 09:14:44 AEDT, last before this report 09:28:27 AEDT (both printed). Model of the drafter: Opus.

## BLUF
- **Round 2 of L11 is scoped to the seven READ routes** (SharePoint sites/search, libraries, library folder; Teams joined, channels; Mailflow inbox, message): 14 paths (4 A, 10 M, all under `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/`), 12 cells / 36 cases (L01 to L12), 3 R07 rows re-pinned, 13 mutants, ONE G1 gate. The write routes (two scans, compose/send) and the launcher tiles are round 3 (Q-A1, Q-A2).
- **Why the split (measured):** a scan's destination is a My Drive folder only (`ScanRoutes.cs:205` `files.UploadAsync(scan.FolderItemId, ...)`, `:513` `record PanelScan(PanelSession Session, SpoolJobId Job, string? FolderItemId)`); SharePoint (library + column values) and Teams (channel + post) each need a new destination, and compose needs OXPD2-80's send-retry rule. Kit X201's Q-L1 already judged all apps in one round "far past one seat's window".
- **Tuesday's Q2 ruling (no scope-list edit) needs no work at all:** the sign-in already asks Graph `.default` (`LibraryWiring.cs:157`, PR 152) and the Server README already lists the seven permissions (`README.md:348` to `:354`).
- **Owed 293 is DROPPED from the lane: already DONE on main** by PR 143 (`030e7ac3`): R10 rows at `PanelRouteCellTests.cs:337` to `:341` (absolute, `%c0%ae`, `%252e`, `apps.` `:340`, `apps%20` `:341`), R11 every-entry-once at `:362`, Server README `:36` "A final `/` is not refused", OneDrive README `:11` "is the one the host serves". `BACKLOG.md:2219` still `[ ]`: a records pass closes it (FOR RECORDS in the kit).
- **Partition with lane B (X235):** A touches no `src/Datasec.Suite.Panel/**` file and no Panel test project; B owns a new `Apps/<Hub>/` and `tests/Datasec.Suite.Panel.Hub.Tests/`: 0 paths in common. Device seats X228/X233 write no repo path.

## Facts re-measured (instrument, at main `86a7a2f13df587f4852a81c0a2300ab05f8b4a54`)
| Fact | Value | Instrument / control |
|---|---|---|
| main, open PRs | `86a7a2f1`, 0 open | `gh api -X GET git/ref/heads/main`; `pulls?state=open` length |
| sweep's at-source line | `PanelRoutes.cs:141` to `:143` `new(PanelApp.SharePoint, false)` etc. | `grep -n -E 'PanelApp\.(SharePoint|Teams|Mailflow|UniversalPrint)'` -> 141..144 |
| routes at BASE | `ServerHost.cs:195` launcher ... `:205` scan receiver; no app route | `grep -n -E 'app\.(Map|Use)'` |
| libraries not referenced | Server csproj 13 `ProjectReference`, 0 lines naming SharePoint/Teams/Mailflow | `grep -c -i`; control `datasec.suite.onedrive` 1,1,2 in the three locks, the three app names 0,0,0 |
| libraries package-free | `PackageReference` 0 in each of the three csproj; each references only Graph | `grep -c -i`, `cat` |
| entry points public | `SharePointBrowser` `:70/:111/:236`, `TeamsBrowser` `:51/:62`, `MailReader` `:55/:75/:92/:107` | `grep -n` (class decls `public sealed partial class`) |
| renderer signatures and bounds | seven `public static RenderedPage Render(<view>, PanelProfile)`; `MailListPage.MaxEntriesFor` public (5/7, Compact refused); `SharePointLayout.RowsPerPage` and `TeamsLayout.RowsPerPage` INTERNAL (2/5/7); `BrowsePage.PageSize` public (2/5/7); sites bound = RowsPerPage - 1 (`SitesPage.cs:24`) | `grep -n`, `sed -n` |
| renderer link names | `?site=`, `&amp;library=`, `&amp;folder=`, `?team=`, `?message=`, `?page=`; SitesPage More link drops `q` (`:61`) | `grep -n -o -E '"[?&][a-z]+='` over the three app folders |
| rig takes a cell's own Graph | `PanelFakes.cs:443` `also` param; `:487` `services.AddSingleton(http)`; `:500-501` also last | `grep -n`, `sed -n 443,510p` |
| census of landed pins | R07 rows `:247` to `:249` (3); launcher tiles `false` in 3 files (9 lines) | `grep -rn -i -E` over tests outside `tests/Datasec.Suite.Panel*`; control `PanelPaths.OneDriveBrowse` in 5 files |
| Server test census | `[Fact` 95, `[Theory` 69, `[InlineData(` 323, `[MemberData` 1, column-1 0; label `L` unused | indented-pattern `grep -c` over `T/*.cs` |
| BASE push run 47070268187 | linux/windows `total: 4692` x2, `failed: 0`, skipped 4/21; GUARD 42 (40 oxpd1) / 43 (41 oxpd1); `RULES: clean (1083 files)`; floor 149/149; CELL-WATCH 0 | job logs `gh api -X GET --allow-escape-sequences`; control `total: 4692` counts 2 per leg |
| tarball | 1083 files, 0 key/cert paths | `tar -tzf | grep -c -E 'certificates|/keys/|.key$|.pem$'` -> 0; file count = RULES count (control) |
| tools | 5 runners sha256 equal to X230's list; X230's heavy.py `df9add82...` | `shasum -a 256` |
| `heavy-slots` | `2\n` | `od -c` |
| lane folder | absent (`x234|b2561` 0; control `x23` 3) | `ls .tools | grep -c -i` |
| dotnet | `10.0.404` | `<project>/.tools/dotnet/dotnet --version` |
| load at drafting | `3.87 2.42 1.69` | `LC_ALL=C uptime` (09:19) |
| OXPD2-92 | Backlog; Done-when quoted; 2026-12-03 comment "SharePoint, Teams and Mailflow routes ... not built" | `<d>/jq.py issue` (project `.env` in-process) -> `<d>/jira_92.txt` |
| model | `CLAUDE.md:7` "every agent on this project runs on the newest Opus"; `models_latest.json:17` `claude-opus-5-5`; routing C2 `:92`, G1 `:108` | `awk NR==7`, `grep -n` |
| landing rule | `CLAUDE.md:82` SQUASH, `--match-head-commit`, one parent | `grep -n -i squash` |
| PRIOR WORK | PR 140 `8221dd32` (round 1, X201), 143 `030e7ac3` (R10/R11), 145/146/148 (app pages), 152 `c3310cde` (`.default`); `matching-refs/heads/b2561` 0 | `gh api -X GET pulls/<n>`, `commits?path=...PanelRouteCellTests.cs` |

**Predicted counts (by program, `<d>/count_cells.py`):** 3 Fact + 9 Theory / 33 rows = 36 cases; T/ after 98 / 78 / 356; hosted total 4692+36 = 4728; rules 1083+4 = 1087; guards +6 per leg (DERIVED from gate B2556's measured +2 per added assembly: dll+pdb), 48 (46) / 49 (47): PREDICTED, the seat's Step 6 lines rule.

## Chain inputs (MEASURED LITERALS rule 4)
| Step | Inputs | Produced by / present at |
|---|---|---|
| 0 | kit, Stamp S1-S8 | Tuesday's stamp |
| 1 | `<src>` + heavy.py; origin; S2 numbers | drafter scratch (`seat-tools/`, hashed); Tuesday S8; GitHub |
| 2 | files at BASE | Step 1 clone |
| 3 | clone at BASE; D1's three lines | Step 1; kit |
| 4 | restored tree; D2-D9; cells; mutant names; empty keep-compile | Step 3; kit; Step 1 |
| 5 | compiled tree; json; empty keep | Step 4 |
| 6 | green tree; clone-base | Step 5; Step 6 |
| 7 | staged tree; words.py; message file | Steps 6, 1, a file before 7 |
| 8 | commit; origin/main; hosted3.py; Step 6 guard lines | Steps 7, 1, 6 |
No step needs a later step's output. Red proof (b) needs D7 in place and D9 not yet applied: Step 4 says D9 AFTER red proof (b).

## D-decisions (Tuesday's defaults, written into the kit)
D1 three `ProjectReference` (no edition condition) + two unlocked restores (X230 form); D2 SharePointBrowser/TeamsBrowser singletons, MailReader per request at `MaxEntriesFor(profile)`; D3 a second, typed handle table (`PanelRefKind`, `AddRef`, `TryGetRef`), OneDrive table untouched; D4 six PanelRoutes helpers private -> internal, nothing else; D5/D6 three new route files, frozen order (https, session, IsOff, query, one listing, 403 on root list switches app off, slicing by `BrowsePage.PageSize`, sites one fewer, Mailflow refused at Compact); D7 seven `MapGet` after `ServerHost.cs:200`; D8 README sentences `:329`, `:358`, `:457`; D9 R07 rows `:247-249` -> `/zzz` paths.

## Questions for Tuesday (each with a default; also in the kit as Q-A1..Q-A7)
1. **Q-A1 (STOP-CLASS) scope:** read routes only this round. Default: yes. Alt (b) all ten routes (scan-destination redesign + two writes + send in one seat); (c) SharePoint alone whole.
2. **Q-A2 (STOP-CLASS) launcher tiles:** stay unavailable until round 3. Default: yes (tiles now would offer Scan/New message buttons to unserved routes).
3. **Q-A3 page sizes:** Server uses `BrowsePage.PageSize` (equal 2/5/7) and one fewer for sites; no Panel file changes. Default: yes. Alt: public `PageSize` on five panel pages (five Panel files + test projects join the lane; would also touch the Panel module beside lane B).
4. **Q-A4 handle table:** second typed table. Default: yes. Alt: widen `PanelItem`.
5. **Q-A5/A6/A7:** seat writes code to frozen names (X230 form); Opus, one G1 gate on Opus 5.5, round 1 of 2; READY Step 0 + 330, push by + 300.
6. **(for the records lane, not this seat)** close owed 293 in `BACKLOG.md` on PR 143's proof lines above. Default: add to the next OXPd records pass.

## UNMEASURED
- The Server executable's local `Total:` at BASE (one `MemberData` makes it not derivable; the seat prints it).
- The lock-file shape after D1 (PREDICTED three `Project` entries per lock, NEVER RUN); the guard deltas (+6 per leg, DERIVED).
- The exact Graph paths each library sends for the cell-local `AppGraph` (the seat reads each library's README and cells at Step 2).
- Whether `also`'s `HttpClient` registration reaches `GraphClient` exactly as FACT 5 derives (Step 2 proves it; `LibraryWiring.cs:33` resolves `HttpClient`, `PanelFakes.cs:487` registers the rig's).
- Nothing was compiled: every C# text the seat writes is uncompiled until Step 4.
- Lane B's (X235) kit was not read (written in parallel); partition is from commission B2561's and sweep B2560's ownership lines.

## Outside-the-fences disclosure
- Reads in the project folder (read-only, no write): `BACKLOG.md` (item 293, 294 by `awk`), `1_Project_Definition/CLARIFICATIONS.md` (C-225, C-226 headings and text), `CLAUDE.md` lines 7 and 82; `ls` of `<project>/.tools` and `od -c` of `heavy-slots`; `<project>/.tools/dotnet/dotnet --version`.
- One card read: `decision_queue.sh show datasec-oxpd-graph-scopes-sharepoint-teams-mail-1202` into `<d>/card_scopes.txt`, read through a filter on that id. No `list`.
- Copies into my scratch only: `seat-tools/` (5 runners, `cp -n` from `s372/d2552/seat-tools/`), `jq.py` (`cp -n` from the sweep's `d2560/`), the tarball and its extraction, the four job logs.
- Other kits read for partition/form: X201 (whole), X230 (whole), gate B2556 VERDICT (whole); X228 and X233 kits by `grep` only.
- Two shell slips, no effect: one command assigned a harmless variable `cd_=1`/`cd_none=1` (no `cd` was run; every path absolute); one read loop sent stderr to `/dev/null` (`... MailReader}.cs 2>/dev/null`), a read of three files that all exist (each listed by `ls` before it, and each printed lines in that same read), so no error was hidden.
- No GitHub or Jira write; no az, ssh, docker; no host, device or tenant contacted; no file outside my kit, sidecar, report and scratch written.
