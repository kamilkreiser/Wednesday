From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X456 (kit B3035B, lane PA, Panel app pages): BACKLOG 244, 249, 239, 324 (code); 238, 242, 222 (FOR RECORDS only).** One commit, gate **G1**. Drafter built nothing and compiled nothing: a failure traced to this text: STOP q.

## WHY (MEASURED by drafter B3035B at bb19c12c, source by `gh api -X GET` tarball)
`OD` = `src/Datasec.Suite.Panel/Apps/OneDrive`, `ONC` = `tests/Datasec.Suite.Panel.OneDrive.Tests/OneDriveNameCutTests.cs`, `MFU` = `tests/Datasec.Suite.Panel.Mailflow.Tests/MailflowFollowUpTests.cs`, `SPV` = `src/Datasec.Suite.Panel/Apps/SharePoint/SharePointViews.cs`, `SPT` = `tests/Datasec.Suite.Panel.SharePoint.Tests/SharePointPageTests.cs`, `SPR` = `src/Datasec.Suite.Panel/Apps/SharePoint/README.md`, `OPR` = `src/Datasec.Suite.Panel/Apps/Common/Options/README.md`. READ ONLY: `BP` = `OD/BrowsePage.cs`, `SC` = `OD/ScanPage.cs`, `PP` = `OD/PrintPage.cs`, `MMP` = `src/Datasec.Suite.Panel/Apps/Mailflow/MailMessagePage.cs`, `SH` = `src/Datasec.Suite.Panel/PanelShell.cs`, `OV2` = `tests/Datasec.Suite.Panel.OneDrive.Tests/OneDriveV2Tests.cs`.
- **244 (1) / 249 (4)**: the cut cells ON01-ON04 (`ONC:11-57`) render only the v1 pages. The host serves the v2 renders (`PanelRoutes.cs:271`, `:305`, `:475`), whose four cut sites `BP:206` (heading), `BP:214` (rows), `SC:51`, `PP:63` no cell pins: `string('<c>', 77)` appears in 0 OneDrive v2 cells; `OV2` OV08 renders 200-character names at Large but asserts only the rules and the 65536 budget. The root folder's print link (no `folder` parameter) has no cut cell on either page.
- **244 (4)**: MN04 (`MFU:63`) ends with a copied `<script src="/panel/assets/panel.js">` line, so a change of the shell's script line (`SH:125`) turns it red with the footer intact.
- **239 (3)**: `LibraryItemView` (`SPV:123`) and `ColumnField` (`SPV:184`) take any kind value; an undefined one renders as an Other row or a text field. 0 casts to either enum in `src`/`tests` (control: `(ScanSetting)` 3 in Common.Tests); the house shape is `ScanChoice` (`OptionViews.cs:58-61`, `ArgumentOutOfRangeException`).
- **324** (text half): `OPR:60` says "The host, not built yet"; the host serves C1 (the server's scan options routes) and 0 Server files name `ScanPreviewPage`, `PrintPreviewPage` or `PdfProtectPage` (control `ScanOptionsPage` 1). The query-value duty and the OnlyReported duty are not written.
- Already met at bb19c12c (FOR RECORDS, no code): 238 (1) and 242 (1)-(3) by TN01/TN02 and MN01-MN04 on the v2 pages; 244 (2) and 249's edge cells by `tests/Datasec.Suite.Panel.Tests/PanelHtmlTests.cs:58-66` (80, 81, a surrogate pair); 222 has no code point for this lane.

## RULES (CLOSED; else a STOP question)
1. `SPV:122` becomes T1; `SPV:183` becomes T2. After `SPV:125` and after `SPV:186` (BASE numbers) insert T3-T6 then one blank line.
2. `SPR`: T7 inserted after `SPR:40`.
3. `OPR:60` becomes T8-T9; T10-T15 inserted after it.
4. `MFU:58` becomes T16; `MFU:63` becomes T17-T24 (`MFU:62`, `:64-65` unchanged).
5. Nothing else in a src file; no `BP`, `SC`, `PP`, `MMP`, `SH` change.
```
T1     /// <summary>One item. The handle is checked when a page renders it; a kind that names no member is refused.</summary>
T2     /// <summary>One column. The field handle is checked when a page renders it; a kind that names no member is refused.</summary>
T3         if (!Enum.IsDefined(kind))
T4         {
T5             throw new ArgumentOutOfRangeException(nameof(kind));
T6         }
T7 A kind that names none of those members is refused when its view is made (`ArgumentOutOfRangeException`).
T8   host of C2, C3 and C9, not built yet, is to ask the person to confirm the last three (the message dialog of
T9   `../../../States/`); Add changes the job as well, so that host is to give it a confirm or a form with the key.
T10 - A path the host gives is written into the page as given once it meets the link rule (`StateRules.Href`), and a query
T11   value of the handle shape meets it: the host never puts a value a person typed into a path it gives (Continue's,
T12   Cancel's or any other).
T13 - C1's note that only the options this printer reports are shown (`OptionText.OnlyReported`) is true only when the
T14   host hands the page the printer's own report. The server's scan options routes read it from the printer for the
T15   session's draft; the host of C2, C3 and C9 is to hand those pages the printer's own report in the same way.
T16     /// <summary>The message page ends its card with the no-body line, then the footer with Back, then the frame's close and the document's end as the shell writes them (read from the shell, so a change of the shell's last lines leaves this cell green); the launcher and sign-out links once (the shell's header).</summary>
T17         const string FooterEnd = "<div class=\"ftr-r\"></div></div>\n";
T18         string shell = PanelShell.Render(PanelProfile.Standard, "a", "t", string.Empty, string.Empty, string.Empty).Html;
T19         int footerAt = shell.IndexOf(FooterEnd, StringComparison.Ordinal);
T20         Assert.True(footerAt > 0);
T21         string close = shell[(footerAt + FooterEnd.Length)..];
T22         Assert.StartsWith("</div>\n", close, StringComparison.Ordinal);
T23         Assert.EndsWith("</html>\n", close, StringComparison.Ordinal);
T24         Assert.EndsWith("<p class=\"mt\">The message text is not shown on this printer.</p>\n</div></div>\n</div>\n<div class=\"ftr\"><div class=\"ftr-l\"><a class=\"btn\" href=\"/panel/mailflow/inbox\">Back</a></div>" + FooterEnd + close, html, StringComparison.Ordinal);
M1 Panel apps: cut cells for the served OneDrive pages; SharePoint kinds checked
M2 The OneDrive name-cut cells read only the v1 pages. ON05 to ON07 pin the cut
M3 at the places the served v2 pages show a name, the root folder's print link
M4 included. LibraryItemView and ColumnField refuse a kind that names no member
M5 (SP16); the SharePoint README says so. MN04 reads the frame's close from the
M6 shell, not a copied script line. The options README names what the host of
M7 C2, C3 and C9 owes. Backlog 244, 249, 239, 324.
```
T1-T24: the text after the label and ONE space is the line, leading spaces included. T17-T24 sit inside MN04 after its `html` line; T24 with BASE's `PanelShell` equals BASE's literal (drafter's reading, not compiled).

## CELLS AND PREDICTION
Each after the class's last cell, `[Fact]`, a one-line summary. Every expected string below was read from the source by the drafter and never run (PREDICTED until Step 2). Strings are the v2 markup of `OV2:13-19` and `SPT`/`SharePointNameCutTests.cs:41-59`.
- **ON05** (`ONC`) `ON05_a_long_folder_name_and_a_long_entry_name_are_cut_on_the_v2_folder_page`: `BrowsePage.Render(new FolderView("F2", n200, [Folder E1 d200, File E2 p196+".pdf", File E3 f200, Other E4 o200], null, null), PanelProfile.Standard)` holds `<title>`+n77+`...</title>`, `<h1 class="ttl">`+n77+`...</h1>`, the four v2 rows each with its 77+`...` name (the PDF row's two `print?file=E2&amp;folder=F2` hrefs), and no run of 78 of d, p, f, o, n.
- **ON06** (`ONC`) `ON06_a_long_document_name_is_cut_in_the_root_folders_print_link`: root view `FolderView(null, "n", [File E2 p196+".pdf"], null, null)`: v1 holds `<li><a href="/panel/onedrive/print?file=E2">`+p77+`...</a> <span>File</span></li>\n`; v2 (Standard) the PDF row with `href="/panel/onedrive/print?file=E2"` twice; no p78 in either.
- **ON07** (`ONC`) `ON07_a_long_folder_name_and_a_long_document_name_are_cut_on_the_v2_scan_and_print_pages`: `ScanPage.Render("F2", n200, "K1", Standard)` holds `<p class="tx">`+n77+`...</p></div>\n`; `PrintPage.Render(new EntryView("P1", p196+".pdf", EntryKind.File), "F1", "K1", Standard)` holds `<p class="tx">`+p77+`...</p></div>\n`; no 78-run.
- **SP16** (`SPT`, after SP15) `SP16_a_kind_that_names_no_member_is_refused_when_the_view_is_made`: `(SharePointItemKind)3` and `(SharePointColumnKind)5` each throw `ArgumentOutOfRangeException`; every `Enum.GetValues<>` member of both is taken and read back by `.Kind`.
Red-first (cells + Rule 4 at BASE src): **red = SP16 only**; ON05-ON07 and MN04 green (they pin BASE's behaviour; the mutants prove them).
Mutants (one at a time, undone, `git diff --quiet` on src), each run with `--filter-class` on the ONE class named; census of `tests/`: no other cell of those three classes reads the mutated lines (ON01-ON04, O08 are v1; OV08 is another class).
- **mHead** `BP:206` `PanelHtml.Shorten(view.Name)` to `view.Name` (OneDriveNameCutTests): red **ON05**.
- **mRow** `BP:214` the same at `item.Name`: reds **ON05, ON06**.
- **mScan** `SC:51` the same at `name`: red **ON07**. **mPrint** `PP:63` at `file.Name`: red **ON07**.
- **mItem** / **mCol** T3-T6 of one constructor deleted (SharePointPageTests): red **SP16** each.
- **mBack** `MMP:41` `back,` to `string.Empty,` (MailflowFollowUpTests): red **MN04**.
- **mScript** `SH:125` `<script src=` to `<script defer src=` (MailflowFollowUpTests): **0 reds** after Rule 4; with BASE's `MFU`: red **MN04** (run once in Step 2).
Any other red: STOP q. OneDrive.Tests **+3**, SharePoint.Tests **+1**, Mailflow.Tests **+0**, whole **T+4** (PREDICTED, unmeasured); tracked files +0 (6 `M`, 0 `A`): RULES = S2's.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3035b-x456`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; S6's four tools); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3035b/x456-oxpd-panel-app-pages` (push only it); launch name `Datasec/OXPd2-X456`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404), `DOTNET_ROOT` its folder.
**OWNED PATHS** (`<lane>/gate/owned_x456.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` of `ONC`, `MFU`, `SPV`, `SPT`, `SPR`, `OPR`. **Any other: STOP.**
**PARTITION** (breach = STOP), both sides. This seat owns the 6 above. **STOP list (other lanes):** PH: `src/Datasec.Suite.Server/Oxpd1/{PanelPhoneSignIn,PhoneLink,PhoneLinkRoutes}.cs`, Server `README.md`, `src/Datasec.Suite.Panel/{PanelAssets.cs,PanelStyle.cs,README.md}`, `src/Datasec.Suite.Panel/Hub/**`, `tests/Datasec.Suite.Panel.Hub.Tests/**`, `tests/Datasec.Suite.Panel.Tests/{ShellFrameTests,PlaybookStyleTests}.cs`, `tests/Datasec.Suite.Server.Tests/{PanelPhone*,PhoneLink*}.cs`; A2: `src/Datasec.Suite.Adapters.Oxpd1.Agents/**`, its tests, `src/Datasec.Suite.Adapters.Oxpd1/README.md`; F: `build/{release_guard,repo_rules,squash_scan}.py`, `build/tests/**`, `.github/workflows/ci.yml`; R: `BACKLOG.md`, `CLARIFICATIONS.md`, `SETUP_RUNBOOK.md`, Briefs STATUS of others. 0 shared. `States/StateAction.cs` is this lane's by the sweep and stays unchanged.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3035b` not 0 (control `heads/b3030a` 1); dotnet not 10.0.404; an `x456` name in `<briefs>` but this seat's; a pane S3 refuses; BASE blobs not ONC `9a94eed23a`, MFU `6b759f6e8f`, SPV `0eff565b55`, SPT `d92aa5e96b`, SPR `2f41a2c1f2`, OPR `5e121b80d2` (a moved READ ONLY file is no refuse: re-print its WHY lines and the census).

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3035B_X456_STATUS.md`: `PROGRESS B3035B-X456: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (clock by `date` in the same command).
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`, tools, owned list, `<lane>/gate/commit-message-x456.txt` (M1, a blank line, M2-M7, each without its label; sha256 `a97127cc32f8dc35`), sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): an open PR or branch on an owned path: STOP. Re-print WHY's lines (mismatch: STOP q). dotnet only via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`); print each class line and one test name the `--filter-class` must match; totals of OneDrive.Tests, SharePoint.Tests, Mailflow.Tests (a total of 0: STOP).
2. **Compile check, then tests first.** Build once with T1-T24 and the cells applied, and once per mutant text (undone after): a compile error is a STOP q. Then the cells and Rule 4 with `SPV` as at BASE: red as predicted, else STOP; mScript with BASE's `MFU`: red MN04.
3. **Rules 1-3.** 0 warnings; Failed 0; totals = Step 1's +3, +1, +0; then the eight mutants, reds as predicted.
4. **Chain:** `git add` the 6; OWNED PATHS by program (plant `BP`: fires; quarantine); lock files equal BASE; ONE whole run (`heavy.py`): `failed: 0`; `python3 -I build/repo_rules.py .` clean at S2's count.
5. **CHECKS:** `words.py` on message and added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both 0 (control `_X456_` fires); non-ASCII added 0.
6. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+4> --hardened-scan` plus `--rules --skipped-linux --skipped-windows --unit --floor --guard-linux --guard-windows`, each S2's value. **Main moved** (PH, A2, F may land first): rebase (owned conflict: STOP), Steps 1, 3, 4 again; `--total` = moved main's + 4, `--rules` moved main's. Hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-11_B3035B_X456_HANDOVER.md`, last line `HANDOVER B3035B-X456: next <step> | done <steps>`.
8. STATUS: PRIOR WORK, red-first, mutant reds, NOT RUN (device, browser); FOR RECORDS at `<sha40>`: 244 (1),(4) and 249 (4) met in cells; 239 (3) met; 324's text half met (its host duties stay open); 238 (1), 242 (1)-(3), 244 (2) already met at BASE (WHY's last bullet); 222 nothing. **LAST LINE:** `READY B3035B-X456: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md`. `awk` ranges at BASE (36709 B with CLAUDE.md): `SPV` 115-205, `ONC` 1-58, `MFU` 1-12, 56-67, `SPT` 1-15, 355-369, `SPR` 30-41, `OPR` 44-68, `BP` 150-240, `SC` 40-70, `PP` 50-75, `MMP` 35-42, `SH` 118-130, `OV2` 166-216. HEAVY: every dotnet job goes through `heavy.py`, which queues (`heavy-slots` 2 at drafting; PH may hold one), never a STOP; whole run last. No device, tenant, Azure, HP or human message; quarantine, never delete; no seat id in repo or history.md. No history.md entry, even at wrap: STATUS only. Never `-X POST` to GitHub; no Jira write.

## Questions with defaults
Q1 unpredicted red: (a) STOP q; (b) go on. Q2 a cell unwritable as described: (a) STOP q; (b) drop it. Q3 an analyzer warning on SP16's casts: (a) STOP q naming it; (b) suppress.

## Stamp
- (S1) STAMP: 11:05 by Tuesday s546 (16-item checklist run). Main MOVED after drafting: PR 299 (lane F, X458) LANDED, main = e4f7ee50e4b795ec791e9f508ab205379f5f7a85 (files ci.yml, build/release_guard.py, build/tests/test_release_guard.py by compare GET): read 'F may land first' as LANDED (disjoint). The 6 BASE blobs re-read at e4f7ee50 (raw GET + git hash-object) EQUAL the REFUSE list. Rule and mutant lines printed at e4f7ee50 and match: SPV:122-125 and 183-186, SPR:40, OPR:60, MFU:58 and 62-63, BP:206 and 214, SC:51, PP:63, MMP:41, SH:125. LIVE lanes now: X459 (heavy; PanelAssets, PanelStyle, PanelSessions, ServerHost, Server README, RequestTiming, ShellFrameTests, two Server timeout/timing cells), X460 (Panel/Apps/UniversalPrint and its tests), X457 (Agents and Agents.Tests): their owned lists by program share 0 paths with this seat's 6 (20 lines, control PanelAssets.cs fired); every one is a STOP here under OWNED PATHS. X459 does not change PanelShell.cs, so T24 and mScript stand if it lands first. The drafter compiled and ran nothing: every check is NEVER RUN on a real output, so a failure traceable to this kit's own wording is STOPPED: NEEDS TUESDAY, not the seat's to amend.
- (S2) BASE (main sha40; hosted Total T; guard counts; skipped; unit/floor; rules count): e4f7ee50e4b795ec791e9f508ab205379f5f7a85; T 6285; guards linux 48, windows 49; skipped linux 4, windows 21; unit 168 floor 168; rules 1217. Source: hosted3.out of X458 at 991c881b (run 48672774325, HOSTED PASS), whose tree 0eafb8107e52 EQUALS main e4f7ee50's tree (git/commits GET, both). So --total 6289 at this BASE (T+4).
- (S3) PANES AND SLOT: Read by Tuesday s546 (tmux list-panes): %0 tuesday; %2239 Datasec/OXPd2-X459 (LIVE, heavy); %2242 Datasec/OXPd2-X460 (LIVE, light); %2245 Datasec/OXPd2-X457 (LIVE, light); %1519, %1520, %2240, %2241 harness sleepers (start command decodes to cd TUESDAY; while :; do sleep ...): allowed, none refuses. This lane is LIGHT; every dotnet job queues in heavy.py (2 slots), never a STOP.
- (S4) Q-ANSWERS: Q1 (a) STOP q. Q2 (a) STOP q. Q3 (a) STOP q naming it. Drafter's report: Q1 (a) queue through heavy.py as written; Q2 (a) refuse at the view constructor; Q3 (a) accept the long T16 summary; Q4 (a) 15275 B accepted; Q5 (a) print the class line, one test name and each filtered total, 0 is a STOP. All Tuesday's calls.
- (S5) MODEL-AND-LEVEL: claude-sonnet-5-5 (models_latest.json levels.sonnet), BRIEF_SEAT_LEVEL=sonnet -- model-routing.md C2 multi-file build, Sonnet first -- P1 -- gauge 7d 67% (usage_gate at 11:03:52).
- (S6) TOOLS-SHA (`<src>` files): sha256 prefixes printed by Tuesday s546 (shasum -a 256 <src>/*.py): clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421. Equal means the first 16 hex characters equal.
- (S7) HARD-STOP (start, push-by, READY-by, stop): start 11:05; push-by 12:35; READY-by 13:35; stop 14:05 (HANDOVER per THE WORK 7 if not READY).

READ-WHOLE-BY-TUESDAY: DONE
