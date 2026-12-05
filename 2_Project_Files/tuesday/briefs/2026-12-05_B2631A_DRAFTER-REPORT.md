STARTABLE: YES — kit X266 serves the Teams scan and the Mailflow new message and closes owed 312 and the fakes half of 287 (all four re-read as open at bc60ff07). The SharePoint scan and the launcher tiles are cut out to later lanes (D1, Q-D1).

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2631A_SEAT-X266_oxpd2-host-teams-scan-and-mail-send-312.md`, 66731 bytes. Sidecar `.measured`: 127 claims, 127 measured, `stamp_check.py` rc 0. 9 stamp slots left as four underscores. Last line `READ-WHOLE-BY-TUESDAY: ____`.
**Reading total for the seat:** about 390 KB (DERIVED: the kit 67 KB, the source and test files on its READ WHOLE list 292 KB by `wc -c` over the sweep's BASE extract, plus CLAUDE.md, kit X216's sections and P10 to P17). That is heavy for one Opus window, hence the context band, the two PARTS and Q-D8's split alternative.

## Differences from the sweep, my source read winning (these come first)
1. **The launcher tiles cannot be done inside OXHR's owned paths.** `src/Datasec.Suite.Panel/LauncherPage.cs:46` reads "Only OneDrive, when available, is a link". `:71` reads `if (tile.App == PanelApp.OneDrive && tile.Available)` (MEASURED). So turning the `Available` flags on in `PanelRoutes.AppsAsync` changes no rendered byte. The renderer sits in the Panel root, which is OXK's by sweep B2630, and its cells are in `Panel.Tests`, also OXK's. Four landed cell files also pin every app but OneDrive as unavailable (`PanelAppRouteCellTests.cs:38`, `PanelCellTests.cs:27`, `PanelPermissionCellTests.cs:22`, `PanelRouteCellTests.cs:34`). The kit leaves all of these unchanged and names a later lane, OXHR-T.
2. **The SharePoint scan is cut out (OXHR-SP).** Its page offers up to 10 column fields (`LibraryScanPage.cs:13`). Writing them needs the library's list id through `FindLibraryListAsync(siteId, LibraryEntry, ...)`, and the session's `PanelRef.Library` keeps only the drive id and name. The parsing rules and the "upload stood, column write failed" outcome are not decided. It would also push an L lane past one window.
3. **Some libraries are not registered with the host.** `TeamsFiles`, `TeamsMessages` and `MailComposer` are not registered in `SV/Composition/LibraryWiring.cs` (grep: `SharePointBrowser` `:47` and `TeamsBrowser` `:48` are). That file is not OXHR's, so D5 and D6 build them per request from the registered `GraphClient`, as `MailflowRoutes` already does for `MailReader`.
4. **Card 212's premise reads stale.** The card says a send answered 500, 502 or 504 deletes its draft. At bc60ff07, `MailComposer.cs:171-174` `IsRefusal` excludes `InternalServerError`, `BadGateway` and `GatewayTimeout`, so the draft is kept and the outcome is unknown. So the card's default b may already be the landed behaviour (FOR TUESDAY in the kit). The kit's send route does not wait on the card (Q-D3).
5. **The OXHR row now holds 46 files.** That is the sweep's 44 plus the kit's 2 new cell files.

## BLUF
- **Code:** 9 landed files modified, 2 cell files added, all inside B2630's OXHR row (11 of 11). The seat writes the C# to frozen decisions D1 to D9 (the form of kit X253: names, routes, statuses, orders, labels and mutants are frozen, the code is not).
- **Tests:** 43 new cases (TS01 to TS07: 19; MC01 to MC06: 17; L13 and L14: 7) and 12 mutants. Hosted total 4985 -> 5028 (PREDICTED; 4985 is RELAYED from the commission, S2 measures it).
- **Gate and window:** G1, Opus (C2 under the project's model line). READY at Step 0 + 360.

## Facts re-measured (instrument, control)
- BASE: `gh api -X GET commits/main` at 10:50:09 -> `bc60ff078f99ef492ce609a035e939fbd4878b34`. All 7 check-runs `success`. Open PRs 0. `matching-refs/heads/b2631a` 0 (control `heads/b26` 13).
- Seat id X266 is free: `ls briefs | grep -i -c X266` 0 (control X265 3). `<project>/.tools` names for `x266|b2631a`: 0 (control `x26` 6). Briefs folder: 0.
- OXPD2-92 read by the project's Jira helper (`<d>/oxpd2-92.txt`). Its 12-04 comment still reads "scan, compose and send routes and the launcher's tiles ... are not built". The profile half is done (C-226).
- BACKLOG 287 (`:2204`) and 312 (`:2399`) are both `[ ]` (`grep -n -E`).
- 312 summaries: `SharePointRoutes.cs:24` and `PanelSessions.cs:367-368` printed by `awk NR`. The sites page shows the typed query back (`SitesPage.cs:37`).
- 287 fakes half: `PanelFakes.cs:617` `HandleIn` takes the first `">NAME</a>`. The v2 rows are `class="rn"` (`BrowsePage.cs:214`, `:220`; grep -c 2).
- Server.Tests at BASE: 35 `.cs` files; indented `[Fact` 110, `[Theory` 87, `[InlineData(` 397; column-1 0.
- Partition: `<d>/disjoint2631a.py` prints `pairs 9 overlapping 0` over OXHR row / kit files / lane B (OXAR row) / lane C (`build/**`, `.github/**`) / R414. All 4 controls print `True`.
- Tools: 6 copied with `cp -n`; sha256 equal to kit X264's list and its S8 heavy hash.
- `heavy-slots` reads `2\n` (`od -c`, 10:53).

## Chain inputs (from the kit)
Every step's inputs come from an earlier step, from BASE, or from the stamp. `mutants_x266.json` is written at Step 4 before `--list`. No step needs a later file.

## D-decisions (Tuesday's defaults, in the kit)
- D1: the slice.
- D2 and D4: the Teams scan GET and POST orders, with the OneDrive start shared through one helper.
- D3: `ScanTarget`.
- D5: the receiver's Teams branch: one folder read, then per file an upload and one channel message; any failure is 502.
- D6: Mailflow compose GET and POST. Every refusal before the send makes no Graph call. The outcome page is `Sent`, `NotSent` or `MayHaveBeenSent`. A create 403 is `NotAllowed` with the app left on.
- D7: 312's words.
- D8: `HandleIn` reads row links only.
- D9: no new route switches an app off.

## Q-questions for Tuesday (default first)
- **Q-D1** (STOP-class): the slice as D1. Alternatives: tiles here, which means re-partitioning `LauncherPage.cs` from OXK; or the SharePoint scan here.
- **Q-D2** (STOP-class): launch beside lane B in the second heavy slot, with lane C slot-free.
- **Q-D3** (STOP-class): send through the landed composer now; don't hold for card 212.
- **Q-D4:** the Teams folder is read at upload, not at the POST.
- **Q-D5:** one channel message per file.
- **Q-D6:** the three outcomes are 200 pages.
- **Q-D7:** `,` split, an empty piece is refused.
- **Q-D8:** one seat, READY at Step 0 + 360. Alternative: split into PART T and PART M seats now.
- **Q-D9:** one G1 gate, Opus.

## UNMEASURED
- Every test number is PREDICTED. No C# was written or compiled by the drafter.
- The hosted totals at bc60ff07 (4985) are RELAYED from commission B2631, not read from job logs.
- How Microsoft Graph answers filesFolder, the upload session, the channel post and the mail calls: every answer in the cells is a fake.
- Whether a device's form POST of the Teams scan carries the UI context header: UNMEASURED, as for OneDrive.
- The seat's real context use for about 390 KB of reading.
- Repository `.private` and `.permissions.push` are RELAYED from kit X264 FACT 8; the seat re-reads them.
- The content-wide `grep -rl X266` over briefs was stopped after 120 s and is NOT RUN. The names-only count was used.

## Outside the fences (disclosure)
- **Writes:** only the kit, its `.measured` sidecar, this report, and scratch under `fleet/state/s406/d2631a/` (`jq.py` copy, `oxpd2-92.txt`, `seat-tools/`, `disjoint2631a.py`, `disjoint.txt`, `stamp_check.out`).
- **Reads:**
  - the sweep's BASE extract, read only;
  - Jira OXPD2-92 through the project's read helper (token in-process, never printed);
  - GitHub by `gh api -X GET` under OXPd's `GH_CONFIG_DIR`;
  - `<project>/BACKLOG.md`, `CLAUDE.md`, `.tools/` listing and `heavy-slots` (read only).
- **Not done:** no lane B or C file; no `cd`; no `/tmp` write by me (one stopped background grep's output went to the harness's own task file under `/private/tmp/claude-501/`, written by the tool runner, not by a command of mine); no `decision_queue.sh` call (card 212 read from sweep B2630's scratch copy); no build, test, az, ssh, docker, Jira write, GitHub write or mail.

LAST READ: Sat  5 Dec 2026 10:59:13 AEDT
