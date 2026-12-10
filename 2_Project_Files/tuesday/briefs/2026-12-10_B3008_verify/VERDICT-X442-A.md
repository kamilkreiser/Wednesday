# VERDICT B3008A (reader A): X442, OXPd_2 branch b3004a/x442-oxpd-graph-modules-h2 at a47cf0a7

Reader A, Opus 5.5 (claude-opus-5-5). Clock by `date`: Thu 10 Dec 2026 23:51:10 AEDT. Read only: `git --no-optional-locks` show/diff/log/grep/rev-parse on the lane clone; `gh api -X GET` under the OXPd_2 GH_CONFIG_DIR. Nothing fetched, built, run or written in the repo.

Read whole: commission B3008; kit B3004A (Stamp S1-S7, `READ-WHOLE-BY-TUESDAY: DONE`); ANSWER-2; seat STATUS (last line `READY B3004A-X442: a47cf0a7...`). BACKLOG items 132 (lines 1004-1011), 169 (1300-1308), 191 (1469-1477), 193 (1485-1492), 202 (1557-1564), 203 (1565-1571), 205 (1583-1589), each line read.

## 1. The diff against Rules 1-5 and CELLS

Instrument: `git diff --stat` and full `git diff 087be3f3 a47cf0a7`; `rev-parse a47cf0a7^` = 087be3f3ba9b8251d806ed97f546a18bd657afbf (one commit, 9 files, +95 -18). The 9 paths are exactly the kit's OWNED PATHS (MF, ODR, FT, SB, SPR, IR, ET, UPR, DT), each `M`.

- Rule 1 (169): MF:180-183 `if (entry.Size is null) { throw ... MalformedItem }` after the NotAFile check (MF:175-178) and before the bound (MF:185); MF:192 `if (entry.Size != bytes.Length)`. Summary MF:151-152 and returns MF:157 rewritten; ODR:82-84 download rule; ODR:111 slice-2 limit (stored name not compared, under `### Limits of slice 2`, heading ODR:97). Matches.
- Rule 2 (193): SB:132-133 "absent, empty or only white space"; SPR:143-144 bullet under `## Limits` (SPR:98). Matches.
- Rule 3 (132): ODR:5 sentence; ODR:47-49 bullet after the fragment bullet. Matches.
- Rule 4 (202): IR:66-67 under `## Limits` (IR:51). Matches.
- Rule 5 (203, 205, 191): UPR:100-108, six bullets as ruled. Matches.
- Cells: F11 row `nosize` (FT:201, item text FT:361: a file, the address, no size); F12 `over` now size 5 (via GoodItem, FT:367-368); E13 429/503 (ET:167-183, E08's rig); D12 `plain`/`plus` (DT:277-309) and DT:59 "D01 to D12". Matches.
- Other change, named (Info, within an owned file): `GoodItem(string shape, ...)` lost its `shape` parameter (FT:367-368), so its four callers changed (FT:235, 270, 282, 299). Every shape but `over` already got size 5, so only `over` changes behaviour, which is the ruled F12 change. F13's loop (FT:268-272) now gives `over` a size of 5; its assertions are text-only and the whole run passed. Nothing else.

## 2. README sentences against the code at a47cf0a7

Each checked by `git show a47cf0a7:<path>` with awk ranges:
- ODR:5 "four children forms below": the forms are at ODR:20-21 and MB:267-277 (IsChildrenPath). True.
- ODR:47-49: Followable (MB:249-264) has no length check; `requested` is `HashSet(StringComparer.Ordinal)` (MB:96); the compare is on `GetLeftPart(UriPartial.Query)` (MB:262-263); the page bound is at MB:101-103. The case/comma/dollar/empty-query detail is marked RELAYED (BACKLOG 132 line 1006). True as written.
- ODR:82-84 and MF:151-152/157: MF:175-195 as shown. True. ODR:111: the upload path compares size only (MF 138-144 per the WHY; the name is not read). True.
- SB:132-133: SB:158 `!string.IsNullOrWhiteSpace(library.WebUrl)`. True.
- SPR:143-144: `Present` (SB:570-571) is `element.TryGetProperty(...)`, used for `size` at SB:294; the module has no duplicate-member rule. True (the last-copy reading itself is relayed from UPR:82-83).
- IR:66-67: CsaStore PATCH (CsaStore.cs:136-145) catches GraphCallException as `GraphFailed`; GC:509-513 throws `NotResent` with the status for a POST/PATCH under the default rule. True; E13 pins it.
- UPR:100-102: MaxCertificateBytes 65536 (PC:48), MaxAssertionLength 262144 (DM:49), check DM:254, TokenForm throws ArgumentException (DM:110-113), Header writes the base64 through Utf8JsonWriter (DM:195-209). True; D12 pins both sides.
- UPR:103: Seconds (DM:160-163) takes 1-5 digits with NumberStyles.None. True.
- UPR:104: DM:91-95 checks only `signature.Length != SignatureBytes` (DM:37, 256). True.
- UPR:105: DM:91 calls the signer with no try. True.
- UPR:106: Claims (DM:211-227) writes nonce, grant, resource, client, redirect, iss; no time, no random. True.
- UPR:107-108: SubmitAsync (PC:76-85) reads only the body; the poll (PC:101-109) reads 202, 200, else UnexpectedStatus. True.
No BACKLOG item is claimed further than the code meets (see the last section; STATUS's FOR RECORDS claims points, not closures).

## 3. The cells test what they claim (mutant results in STATUS are RELAYED; read here)

- F11 `nosize` under mSizeOptionalDl (Rule 1 code undone): the item passes NotAFile, the bound (null > 16 is false), has an address, so the 17-byte answer (FT:212) is fetched: TooLarge with 2 requests, against expected MalformedItem with 1 (FT:214). Red. At BASE the same. Red-first holds.
- F12 `over` with size 5: 5 <= 16 passes MF:185; FetchAsync's ReadBoundedAsync returns null at 17 bytes, TooLarge 200 (MF:222-223), 2 requests. Green before and after; it no longer leans on a sizeless item.
- E13 under mResendAll (GC:511 whole condition read `false`): a PATCH answered 429/503 is waited on and resent up to MaxThrottleRetries (GC:516-525), ending `Throttled` or a time-out; the cell asserts `NotResent`, the status and 5 requests (ET:178-181). Red both rows.
- D12 under mAssertionBound (DM:49 -> 1048576): `plus` builds a header of about 524 kB (87380 `+`, each six characters) whose base64url is about 699 k characters, under 1048576, so `Assert.True(assertion.Length > MaxAssertionLength)` and the Throws both fail. Red. `plain`: (byte)(i*7) gives mixed base64 (few `+`), assertion about 125 k, within either bound; the EndsWith on the form holds since the assertion's characters are unreserved. Green under the mutant, as predicted.

## 4. Who reaches DownloadAsync with a sizeless item

Instrument: `git grep -n "DownloadAsync\|MyDriveFiles" a47cf0a7 -- '*.cs'`. Production callers: one, PanelRoutes.cs:525 (LibraryWiring.cs:43 only constructs; ScanRoutes.cs:274 calls UploadAsync only). PR:527 catches `DriveFileException` (and four others) and answers 503 `PanelError.TryLater` (PR:529); nothing is printed, nothing is zeroed in vain (`document` is never assigned). So a sizeless item gives 503 TryLater, as Q1 (a) ruled. Before, such an item was fetched and printed. Nothing else that printed before is now refused: the plain compare at MF:192 is equal in effect to the old one for a sized item, and the new check is reached only when Size is null. A Size of 0 with a 0-byte body still passes. No Server cell pins the sizeless 503 (Info; it rides the generic catch at PR:527; whether a Server cell pins that catch for other kinds was not read here).

## 5. Hosted

`<lane>/logs/hosted3.out` ends `HOSTED a47cf0a7a4cb124cbc39911b9b9d01ee27923ae2: PASS` (rules: 162 unit, floor 162, RULES clean 1217). Check-runs on a47cf0a7 by GET: rules, windows, secret-scan, linux: each `completed success`. Branch head by GET = a47cf0a7. Main by GET = 087be3f3 (not moved). PR 292 is open, not merged (head 277a23b9); its 10 files are under Identity.Entra, Server/Oxpd1, Server README and their tests: disjoint from the 9 paths and from everything read above (PanelRoutes.cs is not among them). It changes nothing this verdict relies on; if it lands first, the branch needs the usual rebase and hosted run.

## Findings

- Blocker: none.
- Major: none.
- Minor: none.
- Info 1: GoodItem's `shape` parameter removed (section 1); behaviour change only for `over`, as ruled.
- Info 2: BACKLOG 132's class-summary point (`MyDriveBrowser.cs:12` "of the same forms") is untouched; MB was read-only in the kit, so 132 stays in part.
- Info 3: the sizeless-download 503 on the print route has no Server-level cell; it is reached by the PR:527 catch of DriveFileException.
- Info 4: PR 292 open and disjoint (section 5).
- Info 5: local CodeQL not run (none here); the pull request's code scanning is the read.

## PR BODY

OneDrive, SharePoint, Identity, Universal Print: a sizeless download is refused; limits written down

A My Drive download item that gives no size is now refused before its download address is requested, and the review limits of five landed Graph modules are written into their READMEs and pinned by cells where a cell can pin them.

Code (one file):
- `src/Datasec.Suite.OneDrive/MyDriveFiles.cs`: `DownloadAsync` refuses an item with no size as `MalformedItem` before the size bound and before the download address is requested; the length check after the download is a plain compare with the item's size. On the panel's print route such an item now answers 503 TryLater (the route's existing catch of `DriveFileException`) instead of being printed.
- `src/Datasec.Suite.SharePoint/SharePointBrowser.cs`: comment only; the library-address rule is skipped when the address is absent, empty or only white space, as the code already does.

READMEs (limits written down):
- OneDrive: the download item rule; the stored item's name of an upload is not compared with the name sent; a next page only by the four children forms; no next-link length bound of its own, the ordinal repeat check, and the page bound for a query that changes every page.
- SharePoint: an answer that names a member twice is read by its last copy.
- Identity: the card write answered 429 or 503 is not sent again (`GraphFailed` around the Graph layer's `NotResent`); whether the service acted is unmeasured.
- Universal Print: the certificate bound and the assertion bound composed; `"00005"` read as 5 s; the signature is not verified; a signer's exception leaves as itself; two builds over one completion and nonce sign the same text; the submit takes any success status with a readable registration id.

Cells (all against fakes):
- OneDrive F11 row `nosize`: refused as `MalformedItem`, one request. F12 row `over` now carries size 5 (still `TooLarge`, 200, two requests).
- Identity E13 (429, 503): `GraphFailed`, inner `NotResent` with that status, 5 requests.
- Universal Print D12 (`plain`, `plus`, 65535-byte certificates): the assertion is built both ways; the token form takes `plain` and refuses `plus` with `ArgumentException`.

Tests: OneDrive 98 -> 99, Identity 135 -> 137, AdminApi 92 -> 94; whole suite 6254, failed 0. Each new cell was seen red against its mutant (the size check removed; the assertion bound raised; the throttle no-resend condition removed). Hosted checks linux, windows, rules and secret-scan pass on this commit.

Not measured: nothing here has run against Microsoft Graph, a tenant, the registration service or a printer.

Records: meets points of BACKLOG items 169, 193, 132, 202, 203, 205 and 191 (see the records note).

## Which BACKLOG items

Closes (every open point the item names is met at a47cf0a7):
- 202: the last module point, the identity store's card-collection PATCH, now has its cell and reason: `tests/Datasec.Suite.Identity.Tests/EnrolTests.cs:167-183` (E13) and `src/Datasec.Suite.Identity/README.md:66-67`. The other modules were met by PR 291 (item note line 1564); the rest is Info.
- 203: its own clause is "align the two bounds or name the limit in the README": named at `src/Datasec.Suite.AdminApi/UniversalPrint/README.md:100-102`, pinned by `tests/Datasec.Suite.AdminApi.Tests/UniversalPrint/DeviceTokenMessagesTests.cs:277-309` (D12). The bounds stay unaligned (Report Q3 a), which the clause allows.
- 205: every named limit of its line 1585 is now written: member twice (`UPR:82-83`, already), `00005` (`UPR:103`), signature not verified (`UPR:104`), signer's exception (`UPR:105`), same text (`UPR:106`). Its Not built list is later slices' work, not a limit; the records pass may keep it open on that reading (Tuesday's call).

Met in part (stays open):
- 169: the download half of the sizeless point is met (`src/Datasec.Suite.OneDrive/MyDriveFiles.cs:180-183`, `:192`; `src/Datasec.Suite.OneDrive/README.md:82-84`; F11 `nosize` at `tests/Datasec.Suite.OneDrive.Tests/FileTests.cs:201`, `:361`) and the stored name is named (`README.md:111`). Not met: the download time-out with no cell, the allocation at the bound, the unbound download host and the client's default Authorization header (the last two already README lines, not changed here).
- 193: the stored answer read by its last member is named (`src/Datasec.Suite.SharePoint/README.md:143-144`) and the summary now matches the code (`src/Datasec.Suite.SharePoint/SharePointBrowser.cs:132-133`). Left: ids ending in a dot (kept rule C-122) and the pointers to items 180 and 186.
- 132: `src/Datasec.Suite.OneDrive/README.md:5` and `:47-49` meet the README opening and the link-length/ordinal points. Left: the class summary `src/Datasec.Suite.OneDrive/MyDriveBrowser.cs:12` ("of the same forms"), a query option outside the five, ids of dots, and the old branch (product owner's).
- 191: "any 2xx with a valid id is taken as a submit" is named (`src/Datasec.Suite.AdminApi/UniversalPrint/README.md:107-108`). Left: the endpoint-rule forms, the cancelled token (item 186), the retry set, and the Not built and first-service-run lists.

VERDICT B3008A: GO
