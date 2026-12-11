From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X466 (kit B3050A): BACKLOG 486, the Universal Print launcher tile and rail link ON.** One commit. HEAVY (Panel.Tests and Server.Tests whole, then ONE whole run), serial slot AFTER X461: **REBASE-AFTER-X461**. Drafter built nothing: a failure traced to this text: STOP q.

## WHY (MEASURED by drafter B3050A at main b5569e92, by `gh api -X GET` tarball; blobs equal `contents` shas)
Aliases (and below `S/` = `src/Datasec.Suite.`, `T/` = `tests/Datasec.Suite.`): `LP` = `src/Datasec.Suite.Panel/LauncherPage.cs`, `SH` = `src/Datasec.Suite.Panel/PanelShell.cs`, `PR` = `src/Datasec.Suite.Server/Panel/PanelRoutes.cs`; tests `SPT` = `tests/Datasec.Suite.Panel.Tests/ShellPageTests.cs`, `SFT` = `tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs`, `SPL` = `tests/Datasec.Suite.Panel.Tests/ShellPlacesTests.cs`, `STP` = `tests/Datasec.Suite.Panel.Tests/StatePageTests.cs`, `PBT` = `tests/Datasec.Suite.Panel.Tests/PlaybookStyleTests.cs`, `TPT` = `tests/Datasec.Suite.Panel.Teams.Tests/TeamsPlacesTests.cs`, `USP` = `tests/Datasec.Suite.Panel.UniversalPrint.Tests/UniversalPrintSettingsPageTests.cs`, `PPC` = `tests/Datasec.Suite.Server.Tests/PanelPermissionCellTests.cs`, `PRC` = `tests/Datasec.Suite.Server.Tests/PanelRouteCellTests.cs`, `PAR` = `tests/Datasec.Suite.Server.Tests/PanelAppRouteCellTests.cs`, `PCT` = `tests/Datasec.Suite.Server.Tests/PanelCellTests.cs`, `CRT` = `tests/Datasec.Suite.Server.Tests/CommonRoutesCellTests.cs`. READ ONLY: `UPP` = `src/Datasec.Suite.Panel/Apps/UniversalPrint/UniversalPrintPaths.cs`, `PSS` = `src/Datasec.Suite.Server/Panel/PanelSessions.cs`, `UR` = `src/Datasec.Suite.Server/Panel/UniversalPrintRoutes.cs` (X461's).
- **486**: `PR:169` gives Universal Print's tile `false` whatever the session holds, and `LP:151-158` (`Target`) answers null for it (`LP:157` `_ => null,`), so the launcher (`LP:90-98`) draws the `lt-off` tile and the rail (`SH:72-76`) the `rl-x` mark. Its first page exists: `UPP:14` `/panel/universalprint/held`, served by `UR`; the host's default job source answers it 503 with the list-unavailable page (`UR:101-109`); X461's lab source lists three test jobs when `Suite:UniversalPrint:LabHeldJobs` is `on`.
- **Switched off** (PR 298): `PSS:395-410` (`IsOff`, `SwitchOff`); the launcher reads it per tile (`PR:165-168`); every rail page renders under `PanelRail.Render` with the session's off apps (`PR:916-917`), so an app the session holds off is the `rl-x` mark. No route switches Universal Print off today (callers of `SwitchOff(PanelApp.` in `src/`: OneDrive, SharePoint, Mailflow, Teams) and `UR` does not read `IsOff` (X461's file: out, FOR RECORDS).
- **DESIGN (Tuesday's, inside the product owner's 2026-12-11 instruction to build Universal Print for the Sunday test):** the tile and the rail item link the held jobs at EVERY profile (the pages render at Compact, 1 row), and are off only while the session holds Universal Print switched off, as the other apps. With the default source the link answers the 503 list-unavailable page; with the lab source on, the three jobs.

## RULES (CLOSED; else a STOP question)
1. Apply the E-TABLE to BASE, by program; nothing else. Kinds: `R` = on BASE line n, the text after `- ` occurs exactly ONCE (count by program; else STOP q) and becomes the text after `+ `; `A` = insert the `+ ` lines after BASE line n; `D` = delete BASE lines a-b. A line `+` alone (or `+ ` and nothing) is an empty line. The prefixes `- ` and `+ ` are two characters; everything after them is the text, leading spaces included. Per file, apply in DESCENDING BASE line order (ties in table order). Files keep LF and no BOM; the edits add no byte outside ASCII.
2. The E-TABLE is the block between the line ```` ```E-TABLE ```` and the next ```` ``` ```` (both excluded), joined by LF with a final LF: 185 lines, 9853 B, sha256 `2bdfc9596e8e52aabe28ba7d9640ac3676b5c6fc1c31a40fd0727370fb7d8d90`. Extract it to `<lane>/gate/etable-x466.txt` by program; another sha256: STOP q.
3. After Rule 1, each owned file's sha256 equals AFTER (the drafter applied the table to the b5569e92 blobs; X461 owns none of these 15 files, so S2's BASE must hold the same blobs). A mismatch: STOP q.
```E-TABLE
E01 LP 4 A
+ using Datasec.Suite.Panel.Apps.UniversalPrint;
E02 LP 52 R
- OneDrive, SharePoint, Teams and Mailflow, when available, are each a link to the app's first page (My Drive's root,
+ OneDrive, SharePoint, Teams, Mailflow and Universal Print, when available, are each a link to the app's first
E03 LP 53 R
- the site list, the joined teams, the inbox). An app that is not available, and Universal Print whatever its flag (the
+ page (My Drive's root, the site list, the joined teams, the inbox, the held print jobs). An app that is not
E04 LP 54 R
- host wires no job source yet, so its pick page answers only that the list is unavailable), is shown as not available yet.
+ available is shown as not available yet.
E05 LP 150 R
- The first page of an app the launcher links; null for Universal Print, whose job source the host does not wire yet.
+ The first page of an app the launcher and the rail link; for Universal Print, the held print jobs.
E06 LP 156 A
+         PanelApp.UniversalPrint => UniversalPrintPaths.Held,
E07 SH 57 R
- (Universal Print, which the launcher links to no page, a mark that
+ (an app with no first page, a mark that
E08 SH 60 R
- is a mark that is not a link, as Universal Print is.
+ is a mark that is not a link.
E09 PR 145 R
- Universal Print not (its pick
+ Universal Print so too at every
E10 PR 146 R
- /// page and pull dialog are served, over a job source the host does not wire yet).
+ /// profile (its pick page lists what the job source the host wires answers).
E11 PR 169 R
- new(PanelApp.UniversalPrint, false),
+ new(PanelApp.UniversalPrint, !session.IsOff(PanelApp.UniversalPrint)),
E12 SPT 12 R
- The launcher of the five apps, all available: OneDrive, SharePoint, Teams and Mailflow are each a link to the app's
+ The launcher of the five apps, all available: OneDrive, SharePoint, Teams, Mailflow and Universal Print are each
E13 SPT 13 R
- first page, in that order; Universal Print is not ready.
+ a link to the app's first page, in that order.
E14 SPT 16 R
- S01_the_launcher_links_four_apps_to_their_first_pages_and_shows_universal_print_as_not_ready
+ S01_the_launcher_links_the_five_apps_to_their_first_pages
E15 SPT 24 R
- <li><span class=\"lt-off\"><span class=\"lt-i lt-up\"></span><span class=\"lt-n\">Universal Print</span><span class=\"lt-d\">Your held print jobs</span><span class=\"lt-g\">Printing</span><span class=\"lt-w\">Not available on this printer yet</span></span></li>\n
+ <li><a href=\"/panel/universalprint/held\"><span class=\"lt-i lt-up\"></span><span class=\"lt-n\">Universal Print</span><span class=\"lt-d\">Your held print jobs</span><span class=\"lt-g\">Printing</span></a></li>\n
E16 SPT 27 R
- Assert.Equal(1, Count(html, "<span class=\"lt-w\">
+ Assert.Equal(0, Count(html, "<span class=\"lt-w\">
E17 SPT 135 R
- in the list (Universal Print: the same
+ in the list;
E18 SPT 136 R
- /// page as not available); not available, never a link.
+ /// not available, never a link.
E19 SPT 143 R
- [InlineData(PanelApp.UniversalPrint, "")]
+ [InlineData(PanelApp.UniversalPrint, "/panel/universalprint/held")]
E20 SPT 150-155 D
E21 SFT 64 R
- <span class=\"rl-b rl-x\"><span class=\"lt-i lt-up\"></span><span class=\"rl-t\">Universal Print</span></span>
+ <a class=\"rl-b\" href=\"/panel/universalprint/held\"><span class=\"lt-i lt-up\"></span><span class=\"rl-t\">Universal Print</span></a>
E22 SPL 28 R
- <span class=\"rl-b rl-x\"><span class=\"lt-i lt-up\"></span><span class=\"rl-t\">Universal Print</span></span>
+ <a class=\"rl-b\" href=\"/panel/universalprint/held\"><span class=\"lt-i lt-up\"></span><span class=\"rl-t\">Universal Print</span></a>
E23 SPL 51 R
- <span class=\"rl-b rl-x\"><span class=\"lt-i lt-up\"></span><span class=\"rl-t\">Universal Print</span></span>
+ <a class=\"rl-b\" href=\"/panel/universalprint/held\"><span class=\"lt-i lt-up\"></span><span class=\"rl-t\">Universal Print</span></a>
E24 STP 39 R
- <span class=\"rl-b rl-x\"><span class=\"lt-i lt-up\"></span><span class=\"rl-t\">Universal Print</span></span>
+ <a class=\"rl-b\" href=\"/panel/universalprint/held\"><span class=\"lt-i lt-up\"></span><span class=\"rl-t\">Universal Print</span></a>
E25 TPT 18 R
- <span class=\"rl-b rl-x\"><span class=\"lt-i lt-up\"></span><span class=\"rl-t\">Universal Print</span></span>
+ <a class=\"rl-b\" href=\"/panel/universalprint/held\"><span class=\"lt-i lt-up\"></span><span class=\"rl-t\">Universal Print</span></a>
E26 PBT 32 R
- the first page (none for Universal Print).
+ the first page.
E27 PBT 39 R
- (PanelApp.UniversalPrint, "up", "Universal Print", null),
+ (PanelApp.UniversalPrint, "up", "Universal Print", "/panel/universalprint/held"),
E28 PBT 126 R
- /// Universal Print never a link; no image;
+ /// no image;
E29 PBT 172 R
- available ? 4 : 0
+ available ? 5 : 0
E30 PBT 173 R
- available ? 1 : 5
+ available ? 0 : 5
E31 PBT 229 R
- launcher order (Universal Print not a link), Sign out
+ launcher order, each a link, Sign out
E32 PBT 245 R
- Assert.Equal(1, Count(html, "rl-on-app\"" + (label == "Universal Print" ? ">" : " href=")));
+ Assert.Equal(1, Count(html, "rl-on-app\" href="));
E33 USP 183 R
- "/panel/sign-out", "/panel/teams/joined"];
+ "/panel/sign-out", "/panel/teams/joined", "/panel/universalprint/held"];
E34 USP 200 R
- Assert.Equal(8, Hrefs(planted).Length);
+ Assert.Equal(9, Hrefs(planted).Length);
E35 PPC 21 R
- Teams and Mailflow on, Universal Print not.
+ Teams, Mailflow and Universal Print on.
E36 PPC 28 R
- new(PanelApp.UniversalPrint, false),
+ new(PanelApp.UniversalPrint, true),
E37 PRC 37 R
- Universal Print not served.
+ Universal Print on.
E38 PRC 44 R
- new(PanelApp.UniversalPrint, false),
+ new(PanelApp.UniversalPrint, true),
E39 PAR 40 R
- every app on but the one named off; Universal Print never.
+ every app on but the one named off.
E40 PAR 47 R
- new(PanelApp.UniversalPrint, false),
+ new(PanelApp.UniversalPrint, off != "UniversalPrint"),
E41 PAR 549 R
- the launcher links OneDrive, SharePoint and Teams, and Mailflow but at Compact, to
+ the launcher links OneDrive, SharePoint, Teams, Mailflow but at Compact, and
E42 PAR 550 R
- each app's first page in that order, and every link it draws answers 200; at Compact the inbox it does not link
+ Universal Print, to each app's first page in that order; every link it draws answers 200 but the held print jobs,
E43 PAR 551 R
- /// is 403.
+ /// which answer 503 with the list-unavailable page over the host's own job source; at Compact the inbox it does not
E44 PAR 551 A
+     /// link is 403.
E45 PAR 575 R
- new(PanelApp.UniversalPrint, false),
+ new(PanelApp.UniversalPrint, true),
E46 PAR 580 R
- "/panel/teams/joined" }
+ "/panel/teams/joined", "/panel/universalprint/held" }
E47 PAR 581 R
- "/panel/mailflow/inbox" };
+ "/panel/mailflow/inbox", "/panel/universalprint/held" };
E48 PAR 583 R
- foreach (string link in links)
+ foreach (string link in links.Where(path => path != "/panel/universalprint/held"))
E49 PAR 586 A
+ 
+         using HttpResponseMessage held = await rig.GetAsync(client, "/panel/universalprint/held", cookie);
+         Assert.Equal(HttpStatusCode.ServiceUnavailable, held.StatusCode);
+         Assert.Equal(HeldJobsPage.RenderListUnavailable(profile).Html, await held.Content.ReadAsStringAsync(Ct));
E50 PAR 12 A
+ using Datasec.Suite.Panel.Apps.UniversalPrint;
E51 PCT 27 R
- four apps on, Universal Print not.
+ the five apps on.
E52 PCT 34 R
- new(PanelApp.UniversalPrint, false),
+ new(PanelApp.UniversalPrint, true),
E53 CRT 393 A
+ 
+     /// <summary>
+     /// Universal Print on a new session at the Standard profile is a launcher tile and a rail item, each a link to its held
+     /// jobs; once the session holds it switched off, the launcher draws its not-available tile and the rail its mark.
+     /// </summary>
+     [Fact(Timeout = HostRig.CellTimeoutMilliseconds)]
+     public async Task CI15_universal_print_is_a_launcher_and_rail_link_until_the_session_switches_it_off()
+     {
+         var graph = new AppGraph();
+         await using PanelRig rig = await PanelAppRouteCellTests.StartAsync(graph, PanelProfile.Standard);
+         using HttpClient client = rig.Client();
+         string cookie = await rig.OpenAsync(client);
+         using HttpResponseMessage launcher = await rig.GetAsync(client, "/panel/apps", cookie);
+         Assert.Equal(HttpStatusCode.OK, launcher.StatusCode);
+         Assert.Equal(1, Count(await launcher.Content.ReadAsStringAsync(Ct), "<li><a href=\"/panel/universalprint/held\"><span class=\"lt-i lt-up\">"));
+         using HttpResponseMessage linked = await rig.GetAsync(client, "/panel/onedrive/guide", cookie);
+         Assert.Equal(HttpStatusCode.OK, linked.StatusCode);
+         Assert.Equal(1, Count(await linked.Content.ReadAsStringAsync(Ct), "<a class=\"rl-b\" href=\"/panel/universalprint/held\"><span class=\"lt-i lt-up\">"));
+ 
+         rig.Sessions.Find(cookie)!.SwitchOff(PanelApp.UniversalPrint);
+         using HttpResponseMessage off = await rig.GetAsync(client, "/panel/apps", cookie);
+         Assert.Equal(HttpStatusCode.OK, off.StatusCode);
+         string tiles = await off.Content.ReadAsStringAsync(Ct);
+         Assert.Equal(1, Count(tiles, "<li><span class=\"lt-off\"><span class=\"lt-i lt-up\">"));
+         Assert.Equal(0, Count(tiles, "href=\"/panel/universalprint/held\""));
+         using HttpResponseMessage marked = await rig.GetAsync(client, "/panel/onedrive/guide", cookie);
+         Assert.Equal(HttpStatusCode.OK, marked.StatusCode);
+         string body = await marked.Content.ReadAsStringAsync(Ct);
+         Assert.Equal(1, Count(body, "<span class=\"rl-b rl-x\"><span class=\"lt-i lt-up\"></span><span class=\"rl-t\">Universal Print</span></span>"));
+         Assert.Equal(0, Count(body, "href=\"/panel/universalprint/held\""));
+         Assert.Equal(0, graph.Total);
+     }
```
**AFTER** (sha256 of each file after Rule 1; lines by `wc -l`): `LP` 2f88ba5bfad0403bcd9e58e81501f1f2e47e1cf10c53be394910c7f4a00c4b40 161; `SH` 391f422424119eeccf025dbbba4276fb30107f55142ff54addb928780c6faa57 171; `PR` 0fc2704abad157d5f46f5c606dd85cdb4b9e257036cdca7f157c086c8c8f5a26 943; `SPT` f769a5fd759c79f546fa81a4ac0b8aeaccfdc358accc425627065f58ae091245 234; `SFT` fc5c5c11f6ac8baecd5e6c1278df5162952f3100e5593fd1e315e08672af5892 331; `SPL` 4359d065969037a8cc9b81d321ef471e96e87ed83a2ec149d5ca3ee7ce4ec940 222; `STP` ea750b413eb29eb6630cb5fdeca0baaf9d1c1b6ac4f0e3911398b8514831087f 548; `PBT` 8ae5a81d10a363e8798bbf6f5c129770d3fcc68c404682221e2462f2cbb90222 661; `TPT` 5c23555ca438e0b785d0440d2551071f571c885f5b8e5fc0194dbe22a247cbdc 154; `USP` 4faac91d8d838122769d9cc4331a1816cef681c998bdb6995ad4ac8304332506 361; `PPC` 9d21202cce737ffae8a60f996b48eb878a307e784402f68c81846350cc2273e5 143; `PRC` 510732ebb3f254e49f98793ed22034cc4725bed82d41db425c65852d3e467a78 494; `PAR` 214788f1fd083bfa671c4e35fe3e9e5340c9b24b77865ed6547ae8f6c5526e98 1145; `PCT` b2b84aa7a1df7a18463f79077ff4404870033dffb3088c280fdc44cc07322185 1021; `CRT` baa547bcef12a4e37f4e52c596fbeb57db3832735780affe21a84f663017d17b 462.
**Message** (`<lane>/gate/commit-message-x466.txt`, the six lines below joined by LF with a final LF, line 2 empty; sha256 `715e338010a692134c0d391c2a60bffcb61208d014c04c4ca34718ab90982eaf`):
```
Panel: Universal Print is a launcher tile and a rail link to its held jobs

The launcher drew Universal Print as not available and the rail drew it as a
mark, whatever the session held. Its first page is now the held jobs list:
the launcher offers it at every profile unless the session holds it switched
off, and the rail marks it then as it marks any app off. Cell CI15. Backlog 486.
```

## CENSUS AND PREDICTION
**Census** (drafter, frame `tests/` at b5569e92, `/usr/bin/grep -r -i -c`; control: each pattern's own hit list is non-empty): `rl-x` 8 lines in 6 files; the Universal Print rail span (E21-E25's `-` text) on exactly 5 lines (`SFT:64`, `SPL:28`, `SPL:51`, `STP:39`, `TPT:18`); `lt-up` adds `SPT:24`; `UniversalPrint, false` on 5 lines (`PPC:28`, `PRC:44`, `PAR:47`, `PAR:575`, `PCT:34`); `PanelApp.UniversalPrint` adds `SPT:143`, `PBT:39`, `CRT:402` (a path table, unchanged) and `T/Panel.Hub.Tests/PhoneSignInPageTests.cs:594` (class check only: NOT a pin, unchanged); rail href lists: `USP:183` (the only sorted-href list holding `/panel/teams/joined`); counts that pin Universal Print off: `SPT:27`, `PBT:172-173`, `PBT:245`. PA test trees: ONE pin line, `TPT:18` (E25). The drafter's reading of the change (UNMEASURED by a build): the rail adds about 25 B per rail page; `PBT` PB11 counts 6 rail items either way.
**Selectors** (MTP, `--filter-class`): Server classes `Datasec.Suite.Server.Tests.PanelCells.{PanelPermissionCellTests,PanelRouteCellTests,PanelAppRouteCellTests,PanelCellTests,CommonRoutesCellTests}` (each `public sealed class` in that namespace; `PanelCellTests` is `partial`: its class name is still the test name's). Print each class line and one test name (CI14, L15) at BASE; a filtered total of 0: STOP.
**Red-first** (the 12 test files' E rows applied, `LP`, `SH`, `PR` at BASE): reds EXACTLY 18 cases: Panel.Tests `S01`, `S10` [UniversalPrint row], `PB03` x3, `PB06`, `F03`, `P01`, `P02` (ShellPlaces), `Y02`; Panel.Teams.Tests `TP01` x3; Panel.UniversalPrint.Tests `U32`; Server.Tests `L15` x3, `CI15`. (`G02`, `G03`, `R06`, `L11`, `L13`, `P06` stay GREEN here: their expected launcher is `LauncherPage.Render`, which at BASE draws Universal Print off whatever its flag.)
**Green** (all 53 rows): 0 warnings, Failed 0; totals Panel.Tests +0, Panel.Teams.Tests +0, Panel.UniversalPrint.Tests +0, Panel.Hub.Tests +0, Server.Tests **+1** (CI15); whole **T+1**; tracked files +0 (15 `M`). All PREDICTED.
**Mutants** (run on the Server classes above, each undone, `git diff --quiet` after):
- **mTileOff**: `PR:169` back to `            new(PanelApp.UniversalPrint, false),`: reds EXACTLY `G02`, `G03` x2, `R06`, `L11` x3, `L13` x5, `L15` x3, `P06`, `CI15` (17 cases).
- **mSwitchIgnored**: `!session.IsOff(PanelApp.UniversalPrint)` on `PR:169` becomes `true`: red **CI15** only.
Any other red, in any run: STOP q (the two DRAFTER classes 247 and 204 below are RECORDED, not a STOP, in a LOCAL whole run only).

## PLACES
**BASE** = S2's main, which MUST hold X461's merge (REBASE-AFTER-X461: the heavy slot order is X461, then this kit, then PH X455). `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3050a-x466`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; S6's tools); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3050a/x466-oxpd-up-launcher-tile-on` (push only it); launch name `Datasec/OXPd2-X466`; never `cd`; no port. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404 at drafting), `DOTNET_ROOT` its folder.
**OWNED PATHS** (`<lane>/gate/owned_x466.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` of the 15 aliases `LP`, `SH`, `PR`, `SPT`, `SFT`, `SPL`, `STP`, `PBT`, `TPT`, `USP`, `PPC`, `PRC`, `PAR`, `PCT`, `CRT`. **Any other: STOP.**
**PARTITION** (breach = STOP), both sides. STOP list: **UP2 X461** `S/Server/Panel/{PanelHeldJobs,LabHeldJobs,UniversalPrintRoutes}.cs`, `S/Server/ServerHost.cs`, `T/Server.Tests/PanelLabHeldJobsCellTests.cs`; **PH X455** (kit B3035A) `S/Server/Oxpd1/{PanelPhoneSignIn,PhoneLink,PhoneLinkRoutes}.cs`, `S/Server/README.md`, `S/Panel/{PanelAssets.cs,PanelStyle.cs,README.md,Hub/**}`, `T/Panel.Hub.Tests/**`, `T/Server.Tests/{PanelPhone*,PhoneLink*}.cs`; **SHARED with PH: `SFT`, `PBT`**: this kit owns them now (rows E21, E26-E32 only; PH's lines `SFT:17`, `:188`, `:197-198`, `:225-226` and `PBT:339` are untouched; `SFT:225`'s words "as Universal Print is" are left for PH's edit of the line beside it); **PH is re-stamped after this lands**; **PA** `S/Panel/Apps/{Teams,SharePoint,Mailflow,OneDrive,Common}/**`, `S/Panel/States/StateAction.cs`, `T/Panel.{Teams,SharePoint,Mailflow,OneDrive}.Tests/**`, EXCEPT the one pin line `TPT:18` (E25); **lane B** (no repo path); **records R458** `BACKLOG.md`, `CLARIFICATIONS.md`, `SETUP_RUNBOOK.md`. Landed and free: UP1 (PR 300; `USP` two lines here). OUT (FOR RECORDS, no edit): `S/Panel/README.md:20` and `S/Server/README.md:388` (PH's) and `S/Panel/Apps/UniversalPrint/README.md:113-114` still say Universal Print is shown as not available; `UR` does not refuse a switched-off Universal Print.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; S2 not naming X461's merge in BASE; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3050a` not 0 (control `heads/b2836` 4); dotnet not 10.0.404; an `x466` name in `<briefs>` but this seat's; a pane S3 refuses; a BASE blob (first 10 hex) not: `LP` 717b0db128, `SH` dafd4f408a, `PR` cdb9747a2b, `SPT` 635b1ab7c3, `SFT` 065e09c53c, `SPL` dd0fbd8a1a, `STP` b834dad7d0, `PBT` 2b59ac020e, `TPT` b8f099fb87, `USP` 844eb6b730, `PPC` 995234e604, `PRC` df41bfd386, `PAR` 104a25b23b, `PCT` 56cb80932a, `CRT` 249b82d102 (S2 may re-name them; then Rule 3's AFTER no longer holds: STOP q).

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3050A_X466_STATUS.md`: `PROGRESS B3050A-X466: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (clock by `date`, same command).
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`, tools, owned list, etable (Rule 2), message file, each sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`, project `GH_CONFIG_DIR`): an open PR or branch on an owned path: STOP. **Census at BASE** (re-run, not copied): the census patterns above over `tests/` at BASE (X461's `PanelLabHeldJobsCellTests.cs` included); a hit on a line no E row names, other than `CRT:402` and `PhoneSignInPageTests.cs:594`: STOP q with the line. Re-print WHY's lines at BASE (mismatch: STOP q). dotnet only via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`); print the totals of Panel.Tests, Panel.Teams.Tests, Panel.UniversalPrint.Tests, Panel.Hub.Tests and Server.Tests; any 0: STOP.
2. **Compile first** (the drafter compiled nothing): all 53 rows, then each mutant's text once (one at a time, undone): a compile error is a STOP q, never your own fix.
3. **Red-first**: the test files' rows only (`LP`, `SH`, `PR` at BASE): the four Panel projects whole and the Server classes; reds as predicted, else STOP.
4. **Green**: all 53 rows; Rule 3 (AFTER) by program; 0 warnings; Failed 0; totals as predicted; both mutants, reds as predicted.
5. **Chain**: `git add` the 15; OWNED PATHS by program (plant `S/Panel/PanelAssets.cs` in a scratch list: fires; quarantine); lock files equal BASE; ONE whole run (`heavy.py`): `failed: 0` (RECORDED, not a STOP: class 247, a `Datasec.Suite.Server.Tests` cell ending at its 120 s bound with a CELL-WATCH `step start` line; class 204, a red ALONE of `ContextTests.N08`, `ContextTests.N14`, `ScanTests.S08`, `ScanTests.S11`, `WriteTests.W05` (`Datasec.Suite.Adapters.Oxpd1.Tests`) or the Lab cell `Oxpd1WriteTests.V04` with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch); `python3 -I build/repo_rules.py .` clean at S2's count.
6. **CHECKS**: `words.py` on the message and the added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both 0 (control `_X466_` fires); non-ASCII added 0.
7. **Commit, push, hosted**: ONE commit `-F`; the repo's configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+1> --hardened-scan` plus `--rules --skipped-linux --skipped-windows --unit --floor --guard-linux --guard-windows`, each S2's value. **Main moved**: rebase (owned conflict: STOP), Steps 1, 4, 5 again; `--total` moved main's + 1. Hosted red: STOP, never re-run. Tuesday lands by SQUASH (`<project>/CLAUDE.md:82`).
8. **CONTEXT**: ~70% no new step; ~75% `<briefs>/2026-12-11_B3050A_X466_HANDOVER.md`, last line `HANDOVER B3050A-X466: next <step> | done <steps>`.
9. STATUS: PRIOR WORK, census, red-first, mutant reds, NOT RUN (device, browser); FOR RECORDS at `<sha40>`: 486 met in markup (the launcher tile and the rail item link the held jobs at every profile; off while the session holds it switched off; device render UNMEASURED); OUT items above. **LAST LINE:** `READY B3050A-X466: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md`. `awk` ranges at BASE: `LP` 44-104, 148-159; `SH` 55-86; `PR` 142-172, 750-756, 908-920; `PSS` 391-410; `UPP` 1-41; `SPT` 11-30, 134-160; `PBT` 32-40, 128-176, 228-257; `PAR` 40-48, 548-590; `CRT` 368-393, 412-421. HEAVY: `heavy.py` queues, never a STOP; whole run last. No device, tenant, Azure, Graph, Universal Print service or HP action; no human message; quarantine, never delete; no seat id in the repo. No history.md entry, even at wrap: STATUS only.

## Questions with defaults
Q1 unpredicted red: (a) STOP q; (b) go on. Q2 a row's `-` text not once on its line: (a) STOP q; (b) none. Q3 an analyzer warning on an edited line: (a) STOP q naming it; (b) suppress.

## Stamp
- (S1) STAMP: 15:41 by Tuesday s551 (16-item checklist run; kit read whole with the Read tool, 257 lines; drafter report read whole). Main MOVED after drafting (b5569e92): compare GET b5569e92...894acec6 ahead 1 behind 0, 5 files, all X461's (PR 305: LabHeldJobs.cs, PanelHeldJobs.cs, UniversalPrintRoutes.cs, ServerHost.cs, PanelLabHeldJobsCellTests.cs); NONE of the 15 owned files changed (contents GET at 894acec6, all 15 blob prefixes equal to REFUSE AT ONCE), so Rule 3's AFTER holds. Re-printed at 894acec6 by Tuesday: LP:151-158 (Target, `_ => null,`), PR:165-169 (`new(PanelApp.UniversalPrint, false),` at 169), UPP:14 (Held = /panel/universalprint/held), UR:101-109 (503 RenderListUnavailable); UR holds 0 `IsOff` (control PR 7). CORRECTIONS (state words falsified by the landing): REBASE-AFTER-X461 is SATISFIED (X461 is main's 894acec6); read every UP2 X461 row of PARTITION as LANDED (its paths are main's, no X461 lane or pane exists; a diff touching them is still OUT of this kit's owned list, so still a STOP); WHY's 'X461's file' and PLACES' 'X461's' mean landed code; the drafter report's 'X461 has no branch yet' is history. Your Step 1 census at BASE includes X461's landed PanelLabHeldJobsCellTests.cs (the kit already says so). Who decided: the DESIGN line's 'product owner's 2026-12-11 instruction' is Kam's live-board message 10:08 view=tuesday ('Please build universal print and everything else you can'), read verbatim by kam_rulings_today.sh at this boot; the design itself (every profile, off when switched off) is the drafter's D1 approved by Tuesday, not Kam's. Outside the frame (checklist 11), for 'at EVERY profile': (1) Compact and Large are covered by L15's launcher rows, CI15 runs Standard only; (2) the lab source ON (three jobs) is X461's cells, not this kit's; (3) the device render on the M577 is UNMEASURED (NOT RUN, say so in STATUS).
- (S2) BASE (main sha40 holding X461's merge; hosted Total T; guards; skipped; unit/floor; rules count; the 15 blobs): 894acec6c1e4a3126285234538f7c71b233f41e9 (X461's squash merge of PR 305, parent b5569e92; main_checks_wait 7 of 7 success); T 6338; guards linux 48, windows 49; skipped linux 4, windows 21; unit 168 floor 168; rules 1229; the 15 blobs as REFUSE AT ONCE (contents GET at 894acec6, all equal). Source: main's own push run 48713828064, read by Tuesday s551 with <src>/hosted3.py --total 6338 --rules 1229 --skipped-linux 4 --skipped-windows 21 --unit 168 --floor 168 --guard-linux 48 --guard-windows 49 --hardened-scan: 'HOSTED 894acec6...: PASS' rc 0 (total: 6338 on both legs; GUARD clean 48 and 49 files; RULES: clean (1229 files); Ran 168 tests). So Step 7: --total 6339 (T+1), --rules 1229 (15 M, no added file).
- (S3) PANES AND SLOT: Read by Tuesday s551 (tmux list-panes -a): %0 tuesday; %1519, %1520 harness sleepers. No OXPd seat live; this is the ONE heavy seat. In session (no OXPd repo writes, no dotnet): drafter B3052 (HPSM-POC web analysis, another project, read only). matching-refs heads/b3050a 0 (control heads/b2836 4); open PRs 0; x466 names in <briefs> 0 (control x461 2); <lane> absent. This lane's dotnet jobs queue in heavy.py, never a STOP.
- (S4) Q-ANSWERS: Q1 (a) STOP q (with the RECORDED classes as written). Q2 (a) STOP q. Q3 (a) STOP q naming it. Drafter's report Q1-Q7: all (a): tile on always (Sunday's lab image turns X461's source on); every profile; UR's switched-off gap goes to the records lane as a BACKLOG item (R459); Opus; 26014 B accepted; L15's name kept; PH re-stamped by Tuesday after this lands with SFT:225 folded into its item 500. All Tuesday's calls. The red-first (18) and mutant (17, 1) sets are the DRAFTER'S PREDICTION from reading, never run: a differing red set is STOPPED: NEEDS TUESDAY, never your amendment.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json levels.opus), BRIEF_SEAT_LEVEL=opus -- model-routing.md build seat on a print path (drafter's Q4 a, as X461), Opus -- P1 -- gauge unmeasured at stamp (read at launch).
- (S6) TOOLS-SHA (`<src>` files): sha256 prefixes printed by Tuesday s551 (shasum -a 256 <src>/*.py): clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421, mutants_c3.py 08e43be70cb1e3e8 (not used by this kit). Equal means the first 16 hex characters equal.
- (S7) HARD-STOP (start, push-by, READY-by, stop): start 15:41; push-by 17:21; READY-by 18:21; stop 18:51 (HANDOVER per THE WORK 8 if not READY).

READ-WHOLE-BY-TUESDAY: DONE
