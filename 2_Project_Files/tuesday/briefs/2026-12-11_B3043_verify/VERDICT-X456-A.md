# VERDICT X456 reader A (B3043, G1 round 1) - written 2026-12-11 11:40:14 AEDT

Read only. No dotnet run by this reader: every test, mutant and total below is RELAYED from the seat's STATUS. No GitHub write.

## Subject, re-read
- main by GET: e4f7ee50e4b795ec791e9f508ab205379f5f7a85. compare main...b3035b/x456-oxpd-panel-app-pages by GET: ahead 1, behind 0, head 1331ae86c2c80a924c83d3505f8ba0092b216100, files 6, all "modified": Common/Options/README.md, SharePoint/README.md, SharePoint/SharePointViews.cs, MailflowFollowUpTests.cs, OneDriveNameCutTests.cs, SharePointPageTests.cs.
- gate/owned_x456.txt printed: the same 6 paths, each M. Equal.
- Clone HEAD: 1331ae86c2c80a924c83d3505f8ba0092b216100. diff --stat e4f7ee50..1331ae86: 6 files, 96 insertions, 5 deletions.
- Author and committer: kamil.kreiser@datasec.com.au (configured identity).

## 1. Diff against the kit's RULES and frozen texts (checked by program, not by eye)
- SPV: BASE with line 122 -> T1, 183 -> T2, T3-T6 + blank after 125 and after 186 EQUALS head. True.
- SPR: BASE + T7 after line 40 EQUALS head. True.
- OPR: BASE with line 60 -> T8-T15 EQUALS head. True.
- MFU: BASE with 58 -> T16, 63 -> T17-T24, 62 and 64-65 unchanged EQUALS head. True.
- Commit message EQUALS M1, blank, M2-M7. True.
- Rule 5: no BP, SC, PP, MMP, SH change; no other src line changed. The cells ON05-ON07 and SP16 sit after each class's last cell, [Fact], one-line summary, as the kit names. No change the kit did not name: 0 findings.
- Added lines and message: non-ASCII 0; X4nn ids 0; B-numbers 0.

## 2. Changed comments and README sentences true at 1331ae86
- SharePointViews.cs:122 and :188 (T1, T2) "a kind that names no member is refused": true, the guard at :126-129 and :192-195 throws ArgumentOutOfRangeException when !Enum.IsDefined(kind). Members: SharePointItemKind Folder, File, Other (:4-14), so (SharePointItemKind)3 is undefined; SharePointColumnKind Text, Number, Currency, Boolean, DateTime (:17-33), so (SharePointColumnKind)5 is undefined.
- SharePoint/README.md:41: true by the same lines.
- Common/Options/README.md:60-61: "host of C2, C3 and C9, not built yet" true (README:6-7 says the host draws C1 only; 0 Server files name ScanPreviewPage, PrintPreviewPage or PdfProtectPage, control ScanOptionsPage 1). "the last three" = Rescan, Remove, Cancel job (README:58). "Add changes the job" and is a link: ScanPreviewPage.cs:27 writes AddHref with OptionLayout.Link, a plain anchor (OptionLayout.cs:129-130).
- README:62-64: true. StateRules.Href (States/StateAction.cs:38-47) returns the path as given once it matches PanelLink (:22-23), whose query values are [A-Za-z0-9_-]+, the handle shape; the views pass AddHref, CancelHref and the others through StateRules.Href (OptionViews.cs:183-184, 245-249, 349-351).
- README:65-67: true. OptionText.OnlyReported is drawn by ScanOptionsPage.cs:36 and :85; ScanOptionRoutes.cs:9-21 says a draft with no report reads the device's (IPanelDeviceOptions) for the session's draft.
- MFU T16 summary: true of the cell; the frame's close is read from PanelShell.Render (the shell writes footer, then "</div>\n", script, "</body>\n", "</html>\n" at PanelShell.cs:123-127).
- New cell summaries (ON05-ON07, SP16): each matches its assertions.

## 3. Cells call what the host serves; reds; expected lines
- Host serves the v2 renders: PanelRoutes.cs:271 BrowsePage.Render(view, profile); :305 ScanPage.Render(..., profile); :475 PrintPage.Render(..., profile); MailflowRoutes.cs:157 MailMessagePage.Render(view, profile). ON05, ON07, MN04 call those overloads; ON06 calls both v1 and v2 (v1 as a record, v2 the served one).
- Expected lines read against source: ON05 title/h1 via PanelShell.cs:112 and :121 with heading from BrowsePage.cs:206; the four rows match AppendRow BrowsePage.cs:214-237 (folder link, PDF row with print href "?file=E2&amp;folder=F2" twice, plain file span, Other row without a type tag). ON06 v1 row matches BrowsePage.cs:99-110 path, v2 row matches :223 with f null (no folder parameter). ON07 matches ScanPage.cs:51-53 and PrintPage.cs:62-63. The 77 + "..." cut is PanelHtml.Shorten, pinned by PanelHtmlTests.cs:57-67. SP16 casts are undefined values (above).
- Mutants (RELAYED from STATUS): red-first SP16 only; mHead ON05; mRow ON05, ON06; mScan ON07; mPrint ON07; mItem SP16; mCol SP16; mBack MN04; mScript 0 red, and with BASE's MFU red MN04. Eight red as predicted.
- mScript's 0 is BY DESIGN: the kit predicts "0 reds after Rule 4", and T16 says a change of the shell's last lines leaves MN04 green; that is exactly backlog 244 point (4) closed. MN04 still pins the footer (mBack red) and the shell's close (EndsWith ... + close).
- Totals (RELAYED): OneDrive 69 -> 72, SharePoint 73 -> 74, Mailflow 51 -> 51; whole 6289, failed 0.

## 4. Backlog items
- 244 (1) "the OneDrive pages' own four name places have no cut cell": MET in cells on the served v2 pages (ON05 heading and rows, ON07 scan and print).
- 244 (4) "one Mailflow cell anchors on the shell frame's script line, so a later change of that line turns it red with the footer intact": MET (MN04 reads the close from the shell; mScript 0 red).
- 244 (2) "the cut's behaviour at a surrogate pair and at the edge of 80 and 81 characters is pinned by no cell": already met at BASE by PanelHtmlTests.cs:57-67 (80, 81, a surrogate pair). Record only. 244 (3) and (5): open, not this lane.
- 249 (4) "the print link at the root (no folder parameter) with a long name has no cut cell of its own": MET by ON06; the shell edge cells named in the same point are the 244 (2) cell. 249 (1)-(3), (5) (Agents texts, the device's credential): open, not this lane.
- 239 (3) "an undefined item or column kind renders as plain text or a text field with no failure": MET (guard + SP16). 239 (4)-(6) stay open; (1) and (2) have their earlier records. Item stays unticked.
- 324 text half: "Add, Rescan, Remove and Cancel job" confirm duty, "a page's continue and cancel paths may carry a query value of the handle shape ... the host must never put a typed value there", and "the text that only the options this printer reports are shown is true only when the host hands the page the device's own report" are now WRITTEN (README:60-67). The host duties stay open ("this item stays open until that lane lands").
- 238 (1) "the name-shortening step pinned only on the scan page": records only; its 2026-12-01 Evidence line (PR 103 cells) stands; not re-run here.
- 242 (1)-(3) "name-shortening ... at no call site, the Cc bound ..., the message page's footer unasserted": records only; met at BASE per its 2026-12-01 Evidence line, footer now pinned more strongly by MN04.
- 222: no code point for this lane; nothing.

## Findings
- Info 1: the new guard is not reachable from the host today: SharePointRoutes.cs:247-250 and :530-535 map the module's kinds by switch with a default arm, so only defined values reach LibraryItemView and ColumnField. The guard protects later callers; no caller depends on the old behaviour (0 casts to either enum in src; 2 in tests, both SP16).
- Info 2: CodeQL has no check run on the branch head (GET: linux, windows, rules, secret-scan all success; 4 runs); it is read on the pull request.
- Info 3: commit carries no Co-Authored-By trailer (the message is pinned by the kit); add at squash if wanted.
- Info 4: STATUS notes local repo_rules "R5 hash half NOT RUN"; the hosted rules check is success.
No Blocker, no Major, no Minor.

## PR BODY
Panel apps: cut cells for the served OneDrive pages; SharePoint kinds checked

What changed
- SharePoint: LibraryItemView and ColumnField refuse a kind that names no member of SharePointItemKind or SharePointColumnKind (ArgumentOutOfRangeException when the view is made). The host maps the module's kinds by a switch with a default arm, so no page it serves changes. The SharePoint README says so.
- Common options README: names what the host of C2, C3 and C9 owes: a confirm for Rescan, Remove and Cancel job, and a confirm or a keyed form for Add; no typed value in any path it gives; the printer's own report handed to those pages, as the scan options routes already do for C1.
- Tests only otherwise: no OneDrive, Mailflow or shell source changed.

Cells
- ON05: the v2 folder page cuts a long folder name in the title and the heading, and a long entry name in its row for a folder, a PDF, another file and anything else.
- ON06: the root folder's print link (no folder parameter) cuts a long document name, v1 and v2.
- ON07: the v2 scan and print pages cut a long folder name and a long document name.
- SP16: an undefined item kind and column kind are refused; every member is taken and read back.
- MN04 now reads the frame's close from the shell, so a change of the shell's script line no longer turns it red while the footer is still pinned.

Mutants (one at a time, measured by the lane)
- Heading cut dropped: ON05 red. Row cut dropped: ON05, ON06 red. Scan page cut dropped: ON07 red. Print page cut dropped: ON07 red. Either kind guard removed: SP16 red. Back link removed from the message page: MN04 red. Shell script line changed: 0 red (by design); with the old MN04: red.
- Red first: SP16 only, with the view code as before.

Hosted (commit 1331ae86)
- linux 6289 tests, 6285 passed, 4 skipped; windows 6289 tests, 6268 passed, 21 skipped; failed 0; guards 48 and 49; unit 168, floor 168; rules 1217. Checks linux, windows, rules and secret-scan success. Totals: OneDrive tests 69 to 72, SharePoint 73 to 74, Mailflow 51 unchanged.

NOT RUN
- Device and browser. CodeQL is read on this pull request (it did not run on the branch head).

Records
- Backlog 244 points 1 and 4, 249 point 4 and 239 point 3 met; 324's text half met, its host duties stay open; 238 point 1, 242 points 1 to 3 and 244 point 2 were already met before this change; 222 nothing.

VERDICT B3043A: GO
