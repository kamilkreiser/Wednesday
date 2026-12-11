# VERDICT X466 reader A (B3054, G1 round 1, whole lane). Started Fri 11 Dec 2026 16:48:20 AEDT, written 16:50:18 AEDT (date).

Read whole: commission B3054; kit B3050A with its Stamp; drafter report; ANSWER-1, -2, -3; seat STATUS (through READY); OXPd_2 CLAUDE.md. Read verbs only; no dotnet run by this reader (every run below is RELAYED from STATUS). No write outside this file.

## Subject, measured
- Clone HEAD (`git --no-optional-locks rev-parse HEAD`): 412bd94bceafacd3ec68fae222536f825915c6b3; parent 894acec6c1e4a3126285234538f7c71b233f41e9; worktree clean. Author and committer kamil.kreiser@datasec.com.au (repo identity).
- `gh api -X GET .../compare/894acec6...b3050a/x466-oxpd-up-launcher-tile-on`: status ahead, ahead_by 1, behind_by 0, one commit 412bd94b; 16 files, all `modified`. Main by GET: still 894acec6.
- GET file list (printed): LauncherPage.cs, PanelShell.cs, PanelRoutes.cs, SharePointPageTests.cs, TeamsPlacesTests.cs, PlaybookStyleTests.cs, ShellFrameTests.cs, ShellPageTests.cs, ShellPlacesTests.cs, StatePageTests.cs, UniversalPrintSettingsPageTests.cs, CommonRoutesCellTests.cs, PanelAppRouteCellTests.cs, PanelCellTests.cs, PanelPermissionCellTests.cs, PanelRouteCellTests.cs. Sorted, it EQUALS `<lane>/gate/owned_x466.txt` (16 paths, sha256 b71dfb22...0e67 = STATUS); the gate list minus `keep/owned_x466.15.txt` is exactly `tests/Datasec.Suite.Panel.SharePoint.Tests/SharePointPageTests.cs` (ANSWER-3's path 16). Local `diff --name-status --no-renames 894acec6 412bd94b`: the same 16, all M; +90 -53.
- Gate files: etable-x466.txt 185 lines 9853 B sha256 2bdfc959...8d90 (= Rule 2) and byte-equal to the kit's E-TABLE fence (awk extract, cmp); commit-message-x466.txt sha256 715e3380...2eaf = the raw message of commit 412bd94b (sha256 of the commit object's message part equal).

## 1. Diff against the kit's rules, the E-table and ANSWER-1/2/3
- Independent applier (this reader's own program, scratchpad apply.py) parsed 53 rows, applied them to the 15 BASE blobs at 894acec6 in descending line order (Rule 1), each R row's `-` text found exactly once on its line (bad 0). Result vs the 412bd94b blobs: 15 of 15 BYTE-EQUAL; sha256 prefixes equal the kit's AFTER table (LP 2f88ba5b, SH 391f4224, PR 0fc2704a, SPT f769a5fd, SFT fc5c5c11, SPL 4359d065, STP ea750b41, PBT 8ae5a81d, TPT 5c23555c, USP 4faac91d, PPC 9d21202c, PRC 510732eb, PAR 214788f1, PCT b2b84aa7, CRT baa547bc); line counts equal the kit's.
- File 16 (SharePointPageTests.cs): one hunk only, @@ -64,7 +64,10 @@: line 67 `Assert.DoesNotContain("print", root, ...)` replaced by one comment line citing LibraryFolderPage.cs:9 plus three lines (railFrom, railTo, DoesNotContain over the page with the rail cut out). Inside SP04 only, as ANSWER-3 permits ("one line, or a small helper inside SP04 only" + one comment line).
- ANSWER-1 (SPT:207, CRT:387, SFT:232, PBT:405 unchanged non-pins): none of those lines is in the diff. ANSWER-2 changes predictions only.
- Partition: no STOP-list path touched (X461's landed files, PH's files, PA paths other than TPT:18 and ANSWER-3's SP04 line, records files): the 16-path list holds none.
- **Any change no table row or answer names: NONE.** Finding: none.

## 2. Comments and commit message, true at 412bd94b
Added or changed comments, each checked against code at 412bd94b:
- LP:52-55 (launcher summary): true. LP:89-98 draws `<li><a href=target>` when `target is not null && tile.Available`, else the lt-off tile; Target now gives UniversalPrintPaths.Held for Universal Print (LP:158).
- LP:151 "The first page of an app the launcher and the rail link; for Universal Print, the held print jobs": true (LP:92 launcher, SH:72 rail both call Target).
- SH:56-60: true. "(an app with no first page, a mark that is not a link)" now describes a case no defined app hits (all five have targets; Rail iterates Enum.GetValues only): true as a rule, vacuous today. Info.
- PR:142-147: "Universal Print so too at every profile (its pick page lists what the job source the host wires answers)": true in substance. PR:169 is `!session.IsOff(PanelApp.UniversalPrint)` with no profile term; over the host's default NotWiredHeldJobs the pick page lists nothing and answers 503 list-unavailable (UniversalPrintRoutes.cs:59-61, 103-107). Wording loose, not false. Info.
- PBT:32, PBT:123-126, PBT:229; SPT:11-13, SPT:134-136; PPC:21, PRC:37, PAR:41, PAR:548-552, PCT:27; CRT:395-398 (CI15 summary): each true against the code and the cells' assertions at 412bd94b (PAR:574-596 asserts the five tiles, the expected link lists with /panel/universalprint/held, 200 for each other link, 503 + RenderListUnavailable(profile) for held; CRT CI15 asserts link then lt-off/rl-x after SwitchOff).
- SharePointPageTests.cs:67 comment: "LibraryFolderPage.cs:9: no item is printable here" = LibraryFolderPage.cs:9 at 412bd94b ("folder, the page's primary action, in the footer's right place. No item is printable here."). True.
- Unchanged comments now false at 412bd94b: SFT:225 "... the rail's mark that is not a link, as Universal Print is" (an owned file). **Minor**: kit-sanctioned (PARTITION leaves it for PH's item 500; Stamp S4 Q7), recorded in STATUS OUT. Outside the owned set, also false and recorded OUT: src/Datasec.Suite.Panel/README.md:20, src/Datasec.Suite.Server/README.md:388, src/Datasec.Suite.Panel/Apps/UniversalPrint/README.md:113-114. Info (FOR RECORDS, as the kit says).
- L15's method name still says "every_link_answers_200" while the held link answers 503 (PAR:557 vs PAR:592). Info (drafter Q6 (a), accepted in Stamp S4).
- Commit message, line by line: "The launcher drew Universal Print as not available and the rail drew it as a mark, whatever the session held" = BASE PR:169 `false` and BASE LP:157 `_ => null` (both re-printed in STATUS and the Stamp): true. "Its first page is now the held jobs list" = LP:158: true. "the launcher offers it at every profile unless the session holds it switched off" = PR:169 (no profile term): true. "the rail marks it then as it marks any app off" = PR:916-917 `PanelRail.Render(Enum.GetValues<PanelApp>().Where(live.IsOff)...)` and SH:72: true. "Cell CI15" = CRT:400: true. "Backlog 486": the commission's item. The message is silent on the SP04 narrowing: true but incomplete. Info (the squash PR body below carries it).
- Seat ids, B-numbers, person names in the added lines (90) and the message: 0 (control string fires 1). Non-ASCII bytes in the added lines: 0 of 13014.

## 3. Runs (RELAYED from STATUS; this reader ran no dotnet)
- RED-FIRST (test rows only, LP/SH/PR at BASE): 17 reds = Panel.Tests S01, S10 [UniversalPrint], PB03 x3, PB06, F03, P01, P02, Y02 (10); Panel.Teams.Tests TP01 x1 (Standard); Panel.UniversalPrint.Tests U32; Server L15 x3, CI15. Kit predicted 18; ANSWER-2 corrected to 17 (TP01's whole-page compare is at Standard only, TPT:37-40). MATCHES the amended prediction.
- GREEN (all 53 rows): 0 warnings; Panel.Tests 202, Teams 48, UniversalPrint 89, Hub 108 (+0 each), Server.Tests 1291 (+1, CI15); failed 0; Rule 3 AFTER 15 of 15. As predicted.
- MUTANTS (five Server classes, total 313): mTileOff 17 = G02, G03 x2, R06, L11 x3, L13 x5, L15 x3, P06, CI15; mSwitchIgnored 1 = CI15. Both EXACTLY as predicted; each undone (PR sha back to AFTER), each build rebuilt.
- WHOLE RUN (valid, after ANSWER-3): total 6339 (= T 6338 + 1) failed 0 succeeded 6335 skipped 4; no RECORDED class. repo_rules RULES clean 1229 (= S2).
- HOSTED: STATUS: hosted3.py rc 0, "HOSTED 412bd94b...: PASS", run 48721166203 attempt 1, total 6339 both legs, skipped 4/21, guards 48/49, rules 168 tests floor 168, RULES clean 1229, secret-scan no leaks. Cross-check by this reader (`gh api -X GET .../commits/412bd94b.../check-runs`): linux, rules, windows, secret-scan all completed success.
- One unpredicted red occurred in between (SP04, PA's file, a "print" substring inside the rail's new href); handled by STOP + ANSWER-3, not by the seat's own fix. Correct process.

### SP04 narrowing, judged
- Does the cut remove ONLY the rail? YES at 412bd94b. PanelShell.Rail (SH:62-86) emits exactly one `<div class="rail">` with no nested div: the menu link, one `<a>` or `<span>` per app, the Sign out link, then `</a></div>\n` (SH:84). Labels are PanelHtml.Text-encoded strings and cannot hold `</div>\n`. So the first `</div>\n` after `<div class="rail">` is the rail's own close; the cut is the rail, whole, and nothing else (STATUS PROOF 3: rail chars 447..1289 of 2135; the full root holds the held href 1 and "print" 1, the narrowed input 0 and 0). The header (SH:117-119) precedes the rail and stays in the input; ctx, cnt and ftr (SH:121-123) follow and stay in the input.
- Does it still fail on a print action in the library page? YES, relayed: ANSWER-3 PROOF 2 planted a product-side row `<span class="ra"><a class="btn" href="/panel/sharepoint/print?site=S1">Print</a>` in LibraryFolderPage.cs; SP04 failed at SharePointPageTests.cs:70 (the narrowed line) on that href; restored, `git diff --quiet` rc 0, rebuilt, SP04 green. Reasoning agrees: content is emitted inside `<div class="cnt">` after the rail and is never inside the cut.
- If the rail ever gained a nested div: the cut can only get SHORTER (it stops at the first `</div>\n`, which would be the nested close if that close carries a newline, else still the rail's own close). A shorter cut leaves the rest of the rail, with the held href, in the input, so SP04 goes RED: a loud false alarm, never a silent pass; content is never cut. If the rail vanished, IndexOf(..., -1) throws ArgumentOutOfRangeException: red. Only a double fault (the rail losing its own trailing newline) would extend the cut to the next `</div>\n`, the ctx line (SH:121), which would then hide the context's back place; the cnt and ftr regions stay checked. Info.
- Verdict on the narrowing: sound, narrow, fail-safe. No finding above Info.

### Seat errors, judged for effect on what was committed
- The `cd` at Step 2 (all paths absolute): no effect. The committed 15 blobs equal this reader's own E-table application byte for byte; file 16 is ANSWER-3's change only.
- The first whole run on the mSwitchIgnored binary (a missed rebuild after Step 4's undo): no effect on the commit. Source was AFTER throughout (PR sha 0fc2704a); that run's CI15 red is exactly the mutant's own predicted red, which also shows the mutant build was live. The seat quarantined its five logs, rebuilt (dll mtime moved), redid the whole run (and again after ANSWER-3: 6339 failed 0). Hosted CI built 412bd94b from source independently: 6339 both legs, all four checks success. Info.

## Findings
- Blocker: none.
- Major: none.
- Minor: SFT:225 comment ("as Universal Print is") false at 412bd94b; kit-sanctioned for PH's item 500 and recorded OUT.
- Info: three READMEs false (recorded OUT); SH:57 rule now vacuous; PR:146 wording loose over the default source; L15's name says 200 (accepted Q6); commit message silent on SP04 (PR body carries it); SP04 cut double-fault edge; both seat errors without effect; UniversalPrintRoutes does not refuse a switched-off Universal Print (R459, recorded OUT; reader B's question).

## PR BODY
Universal Print is now a launcher tile and a rail link to its held print jobs.

What changed
- The launcher draws the Universal Print tile as a link to the held print jobs page (/panel/universalprint/held) at every profile (Compact, Standard and Large), and the left rail on every app page links it too.
- Both are off while the session holds Universal Print switched off, the same rule as the other apps: the launcher then draws its not-available tile and the rail its mark that is not a link.
- Before this change the launcher drew Universal Print as not available and the rail drew it as a mark whatever the session held: the launcher's tile flag was fixed at false and the launcher had no first page for it.
- With the host's default job source the held jobs page answers 503 with its list-unavailable page; with the lab job source switched on in configuration it lists the lab's test jobs.
- Source: LauncherPage.cs (the held jobs page as Universal Print's first page), PanelRoutes.cs (the tile reads the session's switch), PanelShell.cs (summary text only). Tests: the pinned launcher and rail markup and the tile tables across the Panel, Teams, Universal Print and Server test projects now expect the link.

SharePoint test SP04 narrowed, and why
- SP04 asserted that the library root page contains no "print" text anywhere. The rail on that page now carries the Universal Print link, whose href holds "print", so the assertion failed on the rail, not on the page.
- The rule SP04 guards is LibraryFolderPage.cs:9: no item is printable on the library page. The assertion now checks the page with the rail cut out (from the rail's opening div to its own closing div, as the shell emits it). A planted print action in a library row still fails SP04 on that line; the rail's held jobs link no longer counts.

Cells
- New: CI15 (CommonRoutesCellTests): on a new Standard session the launcher tile and the rail item link the held jobs; once the session holds Universal Print switched off, the tile is the not-available tile, the rail shows the mark, and no held jobs link remains.
- Changed: L15 (PanelAppRouteCellTests) at Compact, Standard and Large expects the held jobs link and that it answers 503 with the list-unavailable page over the host's default job source; every other link still answers 200.
- Totals: Server.Tests +1 (CI15); Panel.Tests, Panel.Teams.Tests, Panel.UniversalPrint.Tests, Panel.Hub.Tests and Panel.SharePoint.Tests +0.

Mutants (measured on the five Server panel cell classes, each undone)
- Tile flag back to false: 17 reds (G02, G03 x2, R06, L11 x3, L13 x5, L15 x3, P06, CI15), as predicted.
- Switch ignored (flag always true): 1 red (CI15), as predicted.

Hosted
- Run 48721166203 at this head: total 6339 on both legs (main 6338 + 1), skipped 4 (linux) and 21 (windows), guards clean (48 and 49 files), rules clean (1229 files), unit 168 at floor 168, secret scan no leaks. Checks linux, windows, rules and secret-scan: success.

NOT RUN
- The M577 device render of the launcher tile and the rail link.
- A browser.

Records
- Backlog 486 met in markup. Still to follow, not in this change: three READMEs that still describe Universal Print as not available, one stale test comment in ShellFrameTests.cs, and the held jobs route's own refusal of a switched-off Universal Print.

VERDICT B3054A: GO
