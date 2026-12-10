# VERDICT B3014: X444 (words-only fix round on X442), G1 round 2, one reader

Reader: Opus 5.5 (claude-opus-5-5). Clock by `date`: Fri 11 Dec 2026 00:21:36 AEDT (GETs), 00:21:48 (this file). Read only: `git --no-optional-locks -C <clone>` rev-parse/diff/show; `gh api -X GET` under the OXPd_2 GH_CONFIG_DIR (by path); lane logs read. Nothing fetched, built, run or written in the repo or lane.

Read whole: commission B3014; VERDICT-X442-A.md; VERDICT-X442-B.md; kit B3009A (Stamp S1-S7, last line `READ-WHOLE-BY-TUESDAY: DONE`); seat STATUS (last line `READY B3009A-X444: 059f5b3d71654b1ae7ad8b8e0872d18e595f865d`).

Shape (rev-parse): `059f5b3d^` = 269a552da0c55b5cba101edc5ea902301171d094; `059f5b3d^^` = 70711e0b6c28d9ff78efee2be572e76f9f27b2f1 = main; `a47cf0a7^` = 087be3f3ba9b8251d806ed97f546a18bd657afbf. Two commits on main, as ruled.

## Q1. The fix commit is exactly Rule 1

Instrument: `git diff --stat 059f5b3d^ 059f5b3d` and `git diff 059f5b3d^ 059f5b3d`. 1 file, 1 insertion, 1 deletion; blob a2b0977 -> e48c386 (= kit Rule 2 `e48c3863e0d0...`).

```
@@ -45,7 +45,7 @@ any other link ends the listing (`NextLinkElsewhere`) and is never requested.
-  requested only by case, by an escaped comma or dollar, or by an empty query is requested once more (RELAYED,
+  requested only by the case of an id or of a query name, by an escaped comma or dollar, or by an empty query is requested once more (RELAYED,
```

OLD1 -> NEW1 exactly, words only, no other byte. Met.

## Q2. The rebase did not change X442's content

Instrument: `git diff 087be3f3 a47cf0a7 > p1`, `git diff 70711e0b 059f5b3d^ > p2`, `diff p1 p2`: rc 0, NO difference at all (not even hunk offsets). `git diff --raw --no-renames` both ways: the same 9 paths, all `M`, identical old and new blob shas path by path (UPR bac7f34->fb97455, IR 5a59c2f->c71a0ff, MF 6c5f7e3->4077cae, ODR a2967b9->a2b0977, SPR 03411c6->872b21e, SB 16b56e8->d13d055, DT f68955d->bc5a5a6, ET f34b19c->f5b5411, FT 7b135e2->47ab22b). `git diff --name-only 087be3f3 70711e0b`: PR 292's 10 paths (Identity.Entra, Server/Oxpd1, Server README, their tests), disjoint from the 9. The seat's patch-id equality holds by a stronger instrument. No finding.

## Q3. Verdict B Minor B1 is met

Instrument: `git show 059f5b3d:src/Datasec.Suite.OneDrive/MyDriveBrowser.cs | awk` 1-20, 85-110, 240-300; ODR 1-52.

Each case difference, against the code:
- Host (MB:253 OrdinalIgnoreCase; `Uri` lower-cases the host, so `GetLeftPart(Query)` at MB:262 gives the same string): caught as `PagingLoop`. Correctly left out. Same for scheme case (Uri lower-cases it) and an explicit default port.
- Fixed segments `me`, `drive`, `root`, `items`, `drives`, `children` (MB:272-275, ordinal list patterns) and the base path prefix (MB:256, Ordinal): a case change is `NextLinkElsewhere`, never requested. Correctly left out.
- An id (`string item` / `string drive`, IsItemId MB:86-90, regex `[A-Za-z0-9!._-]+` takes both cases): kept in the target, compared ordinal (MB:96): requested once more. Correctly included.
- A query name (`$select` vs `$SELECT`): kept verbatim by GetLeftPart(Query), ordinal: requested once more. Correctly included.
- Path escapes: `%` is outside the id regex, so an escaped id segment is refused (MB:257); escapes of unreserved characters are unescaped by `Uri`. Nothing missed.
- A query VALUE's case: the code requests it once more too (ordinal). The sentence omits it. Tuesday's reading tested: the sentence is a true statement ("a link that differs only by X is requested once more"), not a claim that the list is exhaustive, and it matches BACKLOG 132's words (kit S1: BACKLOG.md:1006, count 1). Whether Graph treats a value's case as significant (a skip token surely is; a `$select` value may not be) is UNMEASURED, as ODR:38-40 already say of Graph. Info 1, not a defect.

ODR:47-49 is TRUE at 059f5b3d. Met.

## Q4. Hosted

- Lane `logs/hosted-head.log` last line: `HOSTED 059f5b3d71654b1ae7ad8b8e0872d18e595f865d: PASS` (rules: Ran 162, floor 162, RULES: clean (1217 files)).
- GET check-runs on 059f5b3d: linux, windows, rules, secret-scan: each `completed success` (4 of 4; no CodeQL Analyze on the branch push).
- GET branch b3004a/x442-oxpd-graph-modules-h2 = 059f5b3d71654b1ae7ad8b8e0872d18e595f865d; main = 70711e0b (not moved); open PRs: none.
- Main's counts the head run was held to: `logs/main-70711e0b/job-*.log` give total 6256 (x2 each leg), GUARD 48/49, UNIT-TEST FLOOR 162/162, RULES clean 1217; so 6261 = 6256 + 5 is right. Info 2: `hosted-main.log` and `hosted-main-wait.log` each end `HOSTED 70711e0b...: FAIL` because hosted3.py was run on main with default expectation counts (192, 53, 46) only to read main's numbers (the first also before linux/windows finished); main's own runs are all success (wait log 00:11:40, 7 of 7). Not a red; the STATUS does not name these two lines.

## Findings

- Blocker: none.
- Major: none.
- Minor: none.
- Info 1: a query value's case is also requested once more by the code and is not named; the sentence stays true and matches BACKLOG 132 (Q3).
- Info 2: two `HOSTED 70711e0b...: FAIL` lines in the lane logs are count-reading probes of main, not reds (Q4).
- Info 3: ODR:48 is now 142 characters, over the file's usual wrap (kit Rule 2 noted the file has longer lines); words only, cosmetic.
- Carried from round 1, records only: A Info 1-5, B2-B4.

## PR BODY

OneDrive, SharePoint, Identity, Universal Print: a sizeless download is refused; limits written down

A My Drive download item that gives no size is now refused before its download address is requested, and the review limits of five landed Graph modules are written into their READMEs and pinned by cells where a cell can pin them.

Code (one file):
- `src/Datasec.Suite.OneDrive/MyDriveFiles.cs`: `DownloadAsync` refuses an item with no size as `MalformedItem` before the size bound and before the download address is requested; the length check after the download is a plain compare with the item's size. On the panel's print route such an item now answers 503 TryLater (the route's existing catch of `DriveFileException`) instead of being printed.
- `src/Datasec.Suite.SharePoint/SharePointBrowser.cs`: comment only; the library-address rule is skipped when the address is absent, empty or only white space, as the code already does.

READMEs (limits written down):
- OneDrive: the download item rule; the stored item's name of an upload is not compared with the name sent; a next page only by the four children forms; no next-link length bound of its own, and the ordinal repeat check: a link differing only by the case of an id or of a query name, by an escaped comma or dollar, or by an empty query is requested once more (case in the host is folded and caught as a repeat; case in a fixed path segment is refused before any request); the page bound for a query that changes every page.
- SharePoint: an answer that names a member twice is read by its last copy.
- Identity: the card write answered 429 or 503 is not sent again (`GraphFailed` around the Graph layer's `NotResent`); whether the service acted is unmeasured.
- Universal Print: the certificate bound and the assertion bound composed; `"00005"` read as 5 s; the signature is not verified; a signer's exception leaves as itself; two builds over one completion and nonce sign the same text; the submit takes any success status with a readable registration id.

Cells (all against fakes):
- OneDrive F11 row `nosize`: refused as `MalformedItem`, one request. F12 row `over` now carries size 5 (still `TooLarge`, 200, two requests).
- Identity E13 (429, 503): `GraphFailed`, inner `NotResent` with that status, 5 requests.
- Universal Print D12 (`plain`, `plus`, 65535-byte certificates): the assertion is built both ways; the token form takes `plain` and refuses `plus` with `ArgumentException`.

Tests: OneDrive 98 -> 99, Identity 135 -> 137, AdminApi 92 -> 94. Each new cell was seen red against its mutant (the size check removed; the assertion bound raised; the throttle no-resend condition removed). The branch is rebased onto main 70711e0b (the change's content is unchanged by the rebase; main's new paths are disjoint); whole suite on the head 6261 (main's 6256 + 5), failed 0. Hosted checks linux, windows, rules and secret-scan pass on the head commit.

Not measured: nothing here has run against Microsoft Graph, a tenant, the registration service or a printer.

Records: meets points of BACKLOG items 169, 193, 132, 202, 203, 205 and 191 (see the records note).

VERDICT B3014: GO
