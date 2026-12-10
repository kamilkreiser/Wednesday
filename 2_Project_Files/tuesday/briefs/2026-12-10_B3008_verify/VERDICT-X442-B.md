# VERDICT B3008B: X442 (OXPd_2 Lane H part 2), reader B (adversarial)

Read at `date` Thu 10 Dec 2026 23:50:49 AEDT. Subject `a47cf0a7a4cb124cbc39911b9b9d01ee27923ae2` on main `087be3f3ba9b8251d806ed97f546a18bd657afbf`.
Instruments: Read of the commission, kit (Stamp included), ANSWER-2, STATUS, all whole; `git --no-optional-locks -C <clone>` `log`, `diff --stat/--no-renames 087be3f3 a47cf0a7` (whole diff read), `show a47cf0a7:<path>` by awk range, `grep` at a47cf0a7; BACKLOG.md items 132 (l.1004-1011), 169 (1300-1307), 191 (1469-1476), 193 (1485-1492), 202 (1557-1564), 203 (1565-1571), 205 (1583-1589) read whole; `gh api -X GET` check-runs, branches, PR 292 and its files.

## 1. Diff against Rules 1-5 and CELLS
`git log`: one commit, parent 087be3f3, subject = ANSWER-2's (a). `diff --stat`: 9 files, +95 -18, exactly MF, ODR, FT, SB, SPR, IR, ET, UPR, DT (all M). No DM, GC, fake or Server path.
- MF:180-183 `if (entry.Size is null) throw MalformedItem` after NotAFile (MF:175-178), before the bound (MF:185); MF:192 `if (entry.Size != bytes.Length)`. Doc MF:151-152 and MF:157 as Rule 1.
- SB:132-133 "absent, empty or only white space" (comment only).
- READMEs: ODR:5, ODR:47-49, ODR:82-84, ODR:111; SPR:143-144; IR:66-67; UPR:100-108 (six bullets). As Rules 1-5.
- Cells: F11 row `nosize` (FT:201, ItemText FT:361); F12 `over` now sized 5 (GoodItem FT:367-368); E13 429/503 (ET:167-183); D12 plain/plus (DT:276-308), DT:59 "D01 to D12".
- Only other change: `GoodItem` lost its `shape` parameter (4 call sites in FT updated). A necessary consequence of "over gets size 5"; behaviour of every other caller unchanged (they passed non-`over` shapes, size 5 before and after). Info.

## 2. README truth at a47cf0a7 and BACKLOG reach
- ODR download rule / MF summary: true (MF:174-195).
- ODR:111 stored name not compared: true (MF:138-144 compares kind and size only).
- ODR:5 "four children forms below": true (ODR:20-21; MB:267-277).
- ODR:47-49: no length bound (MB:249-263 has none): true. Repeat check ordinal (`HashSet` Ordinal MB:96, `GetLeftPart(Query)` MB:262): true. **Minor B1:** "a link that differs ... only by case ... is requested once more" is wider than the code: case in the host is folded (host compared case-blind MB:253, and Uri normalises the host in `GetLeftPart`, so it IS caught as a loop), and case in the fixed segments (`me`, `drive`, `children`...) fails `IsChildrenPath` (NextLinkElsewhere, never requested). BACKLOG 132 says it precisely: "the case of an id or of a query name". The seat wrote the kit's Rule 3 words; the sentence is on the safe side of nothing but is not true for every case difference. Not blocking.
- SPR:143-144: SharePoint reads members only via `Present` = `TryGetProperty` (SB:570-571); no `JsonSerializer`/`EnumerateObject` in the module (grep 0). True.
- IR:66-67: CS:136-145 wraps the GraphCallException as GraphFailed; GC:509-513 throws NotResent for 429/503 when not resendable; pinned by E13. True.
- UPR:100-102: PC:48 65536; DM:203 base64 through Utf8JsonWriter; DM:254 262144; DM:110-112 ArgumentException; BuildAssertion has no length check (DM:75-98). True.
- UPR:103: DM:160-163 `digits.Length > 5`, `NumberStyles.None` takes leading zeros. True.
- UPR:104: DM:91-95 checks only length == SignatureBytes (DM:37, 256). True.
- UPR:105: DM:91 no try. True.
- UPR:106: DM:211-227 no time, no random. True. **Info B2:** the signed text also depends on the client id (DM:220); "one completion and one nonce" is the BACKLOG 205 wording; same for one client id.
- UPR:107-108: PC:82-84 reads no status; PC:101-109 poll 200/202 else UnexpectedStatus. True. (ReadSubmitted also applies the interval rule, PC:134ff; omitted, Info.)
- BACKLOG reach (STATUS FOR RECORDS read against the items): 169 met only for the sizeless download and the stored-name README line; its time-out, allocation, default Authorization header and unbound host points are untouched and STATUS does not claim them: must stay open. 193 met for the summary comment and the "two members" point (as a module-wide limit); ids ending in a dot (C-122) and pointers to 180/186 remain. 132: README opening and length/repeat points met; query options and dot-ids still open. 202: last open point (identity card PATCH) met; item can close. 203: "name the limit in the README" met plus D12; can close. 205 named limits all in UPR; its "Not built" list is not a limit to be met here. 191: the "any 2xx" Info met; its host-rule and first-service-run points remain. No item is claimed further than the code meets.

## 3. Cells against mutants (code read)
- mSizeOptionalDl (MF:180-183 removed, MF:192 back to `is long size &&`): `nosize` item has address, size null -> `null > 16` false -> fetch -> rig answers 17 bytes over bound 16 -> TooLarge, 2 requests; F11 expects MalformedItem, 1 -> red. Other F11 rows unaffected. Holds.
- mAssertionBound (DM:49 -> 1048576): plus assertion ~699k chars (BACKLOG 203 measured 699730 for 65536 bytes); `Assert.True(length > MaxAssertionLength)` fails and so would `Assert.Throws` -> red. plain (~125k) unaffected. Holds. FB EF BE -> base64 "++++" checked by the cell's own `Assert.Equal(new string('+', 87380), ...)`.
- mResendAll (GC:511 condition -> false): PATCH 429/503 goes to the throttle path -> Throttled or time-out, not NotResent -> E13 asserts `NotResent` -> red. E08 (400/403) unaffected. Holds.
- F12 `over` size 5: body 17 > bound 16 -> FetchAsync returns TooLarge (MF:222-223) before MF:192, 200, 2 requests. The row now tests the bound, not the old sizeless path. Holds.

## 4. Who reaches DownloadAsync
`git grep DownloadAsync` at a47cf0a7 over src and tests: one product caller, `src/Datasec.Suite.Server/Panel/PanelRoutes.cs:525`; its catch (PR:527) includes `DriveFileException` -> `503 TryLater` (PR:529). ScanRoutes:274 uses only `UploadAsync`. No Oxpd1 caller. Server test fake gives every item a size (`tests/Datasec.Suite.Server.Tests/PanelFakes.cs:233`), so no Server cell exercised a sizeless print before. Nothing else that printed before stops printing: a sized item now fails only where it failed before (the plain compare equals the old one when size is given). Server README:438 "any failure 503 TryLater" stays true. Whether real Graph ever omits `size` on a file item is UNMEASURED (Info B3).

## 5. Hosted
`<lane>/logs/` holds `HOSTED a47cf0a7a4cb124cbc39911b9b9d01ee27923ae2: PASS`. GET check-runs on a47cf0a7: rules, windows, secret-scan, linux: completed/success (4 of 4). Branch head GET = a47cf0a7. Main GET = 087be3f3 (not moved). PR 292 GET: open, unmerged, head 277a23b9, 10 files all under `Identity.Entra/`, `Server/Oxpd1/`, Server README and their tests: disjoint from all 9 paths and from PanelRoutes; changes nothing relied on here.

## Findings
- B1 Minor: ODR:47-48 "differs ... only by case" wider than the code (host case folded and caught; fixed-segment case refused). Suggest "by the case of an id or of a query name" in a later round or the records.
- B2 Info: UPR:106 omits the client id as an input of the signed text.
- B3 Info: real-Graph sizeless file items UNMEASURED; the refusal is the safe side.
- B4 Info: `GoodItem` signature change in FT, forced by F12 `over`.
No Blocker, no Major.

VERDICT B3008B: GO
