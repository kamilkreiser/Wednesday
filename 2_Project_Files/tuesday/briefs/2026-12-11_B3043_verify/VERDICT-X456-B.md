# VERDICT X456 reader B (adversarial), B3043 G1 round 1
Clock by date: Fri 11 Dec 2026 11:39:34 AEDT. Read only; no dotnet run (the seat's runs are relayed from STATUS and its logs/ folder); no GitHub write; nothing written under !CODING.

## Subject, re-read
- GET compare e4f7ee50..1331ae86: status ahead, ahead_by 1, behind_by 0; six files, all "modified": Common/Options/README.md, SharePoint/README.md, SharePoint/SharePointViews.cs, MailflowFollowUpTests.cs, OneDriveNameCutTests.cs, SharePointPageTests.cs. Equal to gate/owned_x456.txt (six M lines, same paths).
- GET refs: main = e4f7ee50e4b795ec791e9f508ab205379f5f7a85 (not moved); branch b3035b/x456-oxpd-panel-app-pages = 1331ae86c2c80a924c83d3505f8ba0092b216100.
- Clone HEAD (rev-parse): 1331ae86c2c80a924c83d3505f8ba0092b216100.

## 1. The product change, SharePointViews.cs
The only src code change is a guard in two constructors: LibraryItemView (SharePointViews.cs:123-129) and ColumnField (:189-195) throw ArgumentOutOfRangeException(nameof(kind)) when !Enum.IsDefined(kind). No rendering code changed.
- Before/after for a panel user, per input shape. The guard reads only the kind; name and handle are untouched (name still ThrowIfNull first, so null name with any kind is ArgumentNullException as before; handle still checked at render).
  - empty / very long / non-ASCII / markup-character / null name: identical output before and after. Output point: LibraryFolderPage.cs:53 and LibraryScanPage.cs:76 both do PanelHtml.Text(PanelHtml.Shorten(name)) at the point of output, so every name is cut and HTML-encoded where it is written; the kind label strings are PanelHtml.Text of fixed strings; handles go through PanelHtml.Handle. Unchanged by this commit.
  - Defined kind (Folder/File/Other; Text/Number/Currency/Boolean/DateTime): identical output.
  - Undefined kind (e.g. (SharePointItemKind)3): before, an "Other" row (LibraryFolderPage.cs:63 else branch) or a plain text field (LibraryScanPage.cs:87 else branch); after, the view cannot be made (throw). Neither enum is [Flags], so Enum.IsDefined is exact; 3 and 5 are each one past the last member.
- Callers of the changed members (git grep at 1331ae86, src and tests): src has exactly two constructions, SharePointRoutes.cs:253 (kind from an exhaustive switch at :246-251 with "_ => Other") and SharePointRoutes.cs:311 (KindOf at :529-535 with "_ => DateTime"). Both can only yield defined members, so no served path reaches the throw and no caller depends on the old output. Test constructions (SharePointNameCutTests, SharePointPageTests, SharePointPlacesTests, SharePointV2Tests, Server PanelAppRouteCellTests, PanelSharePointScanCellTests) all pass named members; .Kind and ToString unchanged.
- Info: were an undefined kind ever reached at SharePointRoutes.cs:253/311, the throw happens before RenderAsync, so it would surface as an unhandled route error rather than a rendered refusal page. Unreachable today by the exhaustive switches; not a finding against this change.

## 2. Could a cell pass with its defect present
- ON05 (v2 BrowsePage, PanelProfile.Standard, which is what PanelRoutes.cs:271 serves via BrowsePage.Render(view, profile)): exact title, h1 and four full v2 row strings, plus page-wide DoesNotContain of a 78-run for each of d,p,f,o,n. A substring elsewhere cannot rescue it: any uncut site anywhere on the page turns it red. BP:214 is the shared name line for all four row branches, so mRow covers every kind. Proved by mHead (BP:206) red ON05 and mRow (BP:214) red ON05, ON06.
- ON06 (root print link, no folder parameter): v2 row asserted exactly with href print?file=E2 twice and no p78. Proved by mRow. Info: its v1 half pins a page the host no longer serves; it is extra, not load-bearing, and no mutant targets it.
- ON07 (v2 ScanPage and PrintPage, the renders PanelRoutes.cs:305 and :475 serve): exact p.tx strings plus page-wide no-78-run. Proved by mScan (SC:51) and mPrint (PP:63), each red ON07.
- SP16: calls the real constructors, not a helper copy; asserts the throw and read-back of every member. Proved by mItem and mCol, each red SP16. Red-first at base: SP16 red only.
- MN04: now reads the close from PanelShell.Render itself (not a copied script line), with StartsWith "</div>\n" and EndsWith "</html>\n" on the derived close. mBack (MMP:41) red MN04. mScript 0 red is by design (T16 says a change of the shell's last lines leaves it green); the seat also showed base MFU goes red under mScript, so the cell's old brittleness is the thing removed. Residual: a defect shared by shell and page close would pass, which is the stated design.
- Relayed and spot-checked in logs/: mut-mHead ON05; mut-mRow ON05 ON06; mut-mScan ON07; mut-mPrint ON07; mut-mItem SP16; mut-mCol SP16; mut-mBack MN04; mut-mScript Passed; red-mScript-baseMFU MN04. Matches the kit's prediction exactly.

## 3. Hosted and hygiene
- GET check-runs on 1331ae86: total_count 4; windows, linux, secret-scan, rules all completed/success. CodeQL not run on the branch head (seat noted; read on the PR) - Info.
- hosted3.out (run 48681287445, attempt 1): linux total 6289, skipped 4 (passed 6285); windows total 6289, skipped 21 (passed 6268); guards 48 linux / 49 windows; unit 168 floor 168; RULES clean (1217 files); HOSTED PASS. Equals STATUS's hosted line and S2 base + 4 (6285 + 4 = 6289; 3 OneDrive + 1 SharePoint + 0 Mailflow).
- Rules 1217 with 0 files added: consistent. The diff is 6 M, 0 A, so the file count the rules job reads cannot move from base's 1217.
- Commit message and every added line: grep for non-ASCII, X4nn, Bnnnn, s5nn, Tuesday, Wednesday and person names: 0 hits. Author is the configured identity (no person name in the message or files). No seat id, B-number, person name or non-ASCII.

## Findings
- Blocker: none. Major: none. Minor: none.
- Info: (a) throw at view construction is before RenderAsync in SharePointRoutes, unreachable via its exhaustive switches; (b) ON06's v1 half pins an unserved page, extra only; (c) MN04's mScript 0 red is by design; (d) CodeQL not on the branch head.

VERDICT B3043B: GO
