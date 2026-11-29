GATE B2223: GO WITH FINDINGS @ efc2646 on main a16e41f

Gate G1, ROUND 2 OF 2 of the SharePoint library and the OneDrive item-id follow-up (kit B2214, seat X108; S4: Q3 "a"
and Q8 "a" IN WORDS, the rest the defaults; every choice the coordinator's). One Opus reader (claude-opus-5-5),
in-session, read-only, for Tuesday s339. Head `efc2646d19a49927889238458d9d96d487dff4c2` on
`b2214/x108-sharepoint-r2-onedrive-id`, ONE commit, one parent `ba6734253c2d30c2a6b1b1929de6e0f1bee52f4b` (PR 71), tree
`71501a31bf7747ae40d1425e0eaabd66be985d74`, 814 files; `diff --name-status ba673425 efc2646d`: 6 rows, all M
(`SharePointFiles.cs`, `SharePointBrowser.cs`, SharePoint `README.md`, `SharePointTests.cs`, `MyDriveBrowser.cs`,
`BrowseTests.cs`), 50 insertions, 18 deletions. The commit message equals the kit's `commit-message.txt` byte for byte
(`cmp` rc 0); author and committer the repository's own identity. gh api GET at 11:46:56 and 12:59:26 AEDT: main
`d483f570` (PR 72, Teams slice 2; one parent ba673425; tree d8abba33), compare ahead 1 / behind 1 / 6 files,
`matching-refs/heads/b2214` one row = the head, open pull requests 0, open code-scanning alerts 0. **Main MOVED during the gate** to
`a16e41f56fbe08de011eb5b02efbd75b893b9710` (PR 73, Universal Print registration call, 10 files under
`src/Datasec.Suite.AdminApi/` and its tests: no overlap); read 13:42:46 and 13:50:17 AEDT; the squash was rebuilt and
re-run on it (MAIN AT THE END). Main d483f570's own push run: `HOSTED d483f570...: PASS` at 2855 / 818 / 28 / 29
(Tuesday's `fleet/state/s339/maind483/hosted.out`, last line read by the gate; its Analyze rows success, CodeQL
results 0 for csharp, python, actions). Scratch: `fleet/state/s339/g2223/` (clone by the kit's `clone.py draft`: push URL
`invalid://no-push`, no identity; worktrees `ed` = the squash tree, `red` = d483f570 plus the frozen rows only, `probe`
= the squash tree plus two untracked probe files). Every heavy job through my copy of the counting runner B2172
(`heavy.py` 89223aca..., the eleven seat tools 11 of 11 equal THE TOOLS), heavy-slots 2; 32+ released lock folders,
every `owner.txt` line 1 `B2223 gate` (not mine 0), never an `owner.txt` broken; no process of mine left. Nothing to any
printer, device, tenant, Azure, Microsoft host or HP: every request in every run went to an in-process fake handler.
No write to the project checkout, the seat's lane folder, GitHub or Jira.

## Grades (round 2 of 2): Blocker 0, Major 0, Minor 0, Info 5. Nothing blocks landing; no fix pass.

**F1 INFO (P3 coverage, the "absent" half): no cell pins an ABSENT library web address.** The head's rule is right
(probe PC: library web address absent, JSON null or `""` against lists whose web address is absent, null or `""` ->
null, never a match, 2 requests), but the gate's mutant `gAbsentWebMatched` (`!string.IsNullOrEmpty(library.WebUrl)` ->
`library.WebUrl != string.Empty`, which lets a null address match lists with no address) printed `Total 54 Failed 0 |
red NONE` (DIFFER). S06 offers only `""` (`emptyweb`), never null. Landed BASE had the same gap (`is not null` was
unguarded too); this lane's commission named the empty case only. One S06 row (library web address absent, two lists
without one) in a later SharePoint slice would pin it.

**F2 INFO (P3 edge, a named limit): a web address of only white space is not "empty".** `IsNullOrEmpty`, not
`IsNullOrWhiteSpace`: a library and a list both with webUrl `" "` (or a tab) match by web address (probe PC `lib space`,
`lib tab` -> list A, the names differing). It is an exact (case-blind) equality of two answer strings, never a guess
between two (two such lists stay `AmbiguousList`); whether Graph sends such an address is UNMEASURED. Not in the
README's limits; say it there if the panel lane cares.

**F3 INFO (P1 edge, a named limit): a stored answer with two `size` properties is read by its LAST one.** Probe PB:
`{"size":null,"size":10}` and `{"size":11,"size":10}` -> RETURNED size 10; `{"size":10,"size":null}` and
`{"size":10,"size":11}` -> `MalformedItem`. The rule "the size is the length sent" holds for the value the reader takes
(System.Text.Json's `TryGetProperty` gives the last of a repeated property, MEASURED here, not documented by this
module); a duplicate property is not refused anywhere in the module's item reader (landed, not this lane's). Every other
size shape is refused (below).

**F4 INFO (P5 edge, pre-existing, the coordinator's kept rule): ids that END in a dot, or are three or more dots, pass
both modules' id rules and are sent as written.** Probes PA (both modules): `<folder>.`, `<drive>.`, `<site>.`, and in
OneDrive `...`, `....`, `a.`, `.a`, `!`, `-` -> the request goes, e.g. `GET .../sites/<site>./drives`, `POST
.../me/drive/items/<id>.:/scan-0001.pdf:/createUploadSession`, `GET .../me/drive/items/...` (`.NET Uri` keeps `...`
as a segment; `.` and `..` alone are refused by the rules). Same shape as gate B2222's limit 5 for the Teams drive rule
(gate B2208 F3's recommendation, not taken by the coordinator's Q5 there). Not a `$` remnant; whether the service trims
such a segment is UNMEASURED. Neither README names it.

**F5 INFO (process, the kit's text):** the kit's THE CODE line says E08 adds "four `## Limits` items"; the frozen
`edits-code.json` adds THREE (F8, F7, F5), which is what the commit message says ("three column and upload limits").
The head is the frozen text exactly (below); only the kit's prose miscounts. My own process: one probe build refused by
the compiler (`CS1010`: the file writer turned three `\u` escapes into the raw characters, U+2028 among them, a line
break inside a string); re-escaped by program and rebuilt; no other slip.

## Round-1 discharge (gate B2209, round 1 of 2; and the OneDrive line-feed gap)

| B2209 item | State | The code line and the cell that prove it |
|---|---|---|
| F1 MINOR, a stored item with no size returned | **DISCHARGED** | `SharePointFiles.cs:118` `if (stored.Size != length)`; S11 `nosize`, `sizenull` red at the old code (gate's red run on d483f570 + rows: `Total: 54, Failed: 3`), green at the head; mutant `mSizeMissingKept` MATCH (both rows red); probe PB: no size, null, 0, -1, -10, Int64.Max, Int64.Max+1, 2^64, 1e30, `"12"`, `"10"`, 10.0, 1e1, `true`, a folder of size 10, folder-and-file, no facet, `file: null` -> all `MalformedItem` after 2 requests; only a file of size 10 returns (and F3's duplicate case) |
| F2 MINOR, four rules unguarded | **DISCHARGED** | S11 `folder`, S11 `httpsession`, S06 `twoname`, S08 `nform` (SharePointTests.cs:282, :283, :144, :208); B2209's own four mutants now each MATCH with exactly their row red (`gFolderStored` S11 folder, `gSchemeUnchecked` S11 httpsession, `gByNameAmbiguous` S06 twoname, `gEtagKeyAnyForm` S08 nform), were `red NONE` at round 1 |
| F4 INFO, README client header rule | **DISCHARGED** | SharePoint `README.md:26-28` ("The `GraphClient` handed in must be built over an `HttpClient` that carries no default Authorization header") |
| F6 INFO, empty web address matched | **DISCHARGED** (empty) / owed coverage for absent (F1 above) | `SharePointBrowser.cs:158` `!string.IsNullOrEmpty(library.WebUrl) &&`; S06 `emptyweb` red at the old code (list A returned), green at the head; mutant `mEmptyWebMatched` MATCH |
| F3 INFO, session host unbound | named limit, kept (`README.md:104` at the head) | owed to the host or panel lane |
| F5 INFO, stored name not compared | named limit, now written (`README.md:103`) | owed to the host or panel lane |
| F7 INFO, what "editable" reads | named limit, now written (`README.md:99-102`), as Q3 "a" | owed to the panel lane |
| F8 INFO, columns carry no list id | named limit, now written (`README.md:97-98`), as Q4 | owed to the panel lane |
| F9 INFO, process | closed at round 1 | - |
| F10 INFO, cancelled token sends one request | NOT this lane's (the Graph layer) | owed to a Graph-layer lane |
| OneDrive line feed (B2193 F1; B2208 F7; **B2222 F7**: `IsItemId` ending in `$`, `MyDriveBrowser.cs:87` at ba673425) | **DISCHARGED: this head closes B2222 F7** | `MyDriveBrowser.cs:87` `[GeneratedRegex("^[A-Za-z0-9!._-]+\\z", ...)]`; O03 `lf` red at the old code (`Actual: Tuple (null, 1)`: one request sent), green at the head; mutants `mItemIdDollar` and the gate's `gUpperZ` (`\z` -> `\Z`, which also matches before a final line feed) each MATCH on O03 `lf`; probe PA: listing, upload folder id and download all refuse every trailing shape with 0 requests; probe PB: an answer item id or a next link ending in a line feed (or `%0A`) is now refused too (`OneDriveBrowseException`) |

Still owed (not new): B2209 F3, F5, F7, F8 to the host and panel lanes; F10 to the Graph layer; B2193 F9 (OneDrive's
own upload `MyDriveFiles.cs:141` and download `:187` still take a stored item with no size, `entry.Size is long ... &&`,
the shape this lane removed from SharePoint; Teams refuses it too) to a later OneDrive lane; Teams' own `$` rules are
lane X107's (closed at B2222).

## What was measured (FOUND / TESTED / HOW)

- **`<BASE>..<head>` read whole against the frozen edits.** `apply_edits.py` (sha256 7fbf7dab) of `edits-rows.json`
  (14 of 14 found once) then `edits-code.json` (9 of 9) over a worktree at d483f570 (the six owned files there equal
  their e078e6f6 and ba673425 blobs) wrote the same sha256s as the seat's STATUS, and `git diff efc2646d --` the four
  folders printed nothing (rc 0): each changed file is BASE plus the frozen edits, nothing else. Read by hand: the 50
  added lines (`added.txt`, byte-equal to the seat's `checks-rb2/added.txt`). No landed row changed its expectation:
  S06's landed rows keep their lists and library; S08's two landed places read the same path and the same arguments
  (`place == "root" ? root : folder` became `place == "folder" ? folder : root`) and the same expected key; S11's
  `nosession`, `taken`, `sizediffers` keep their answers, kind and request count; O03's landed tokens map as before.
- **Red first, re-run by the gate on main d483f570 + `edits-rows.json` only:** build 0 Warning(s) 0 Error(s);
  SharePoint `Total: 54, Errors: 0, Failed: 3`, exactly S06 `emptyweb`, S11 `nosize`, S11 `sizenull`; OneDrive
  `Total: 94, Errors: 0, Failed: 1`, exactly O03 `lf` (`Expected (ArgumentException, 0)`, `Actual (null, 1)`). Equal
  to the seat's red logs (read).
- **The squash tree** (d483f570 + the 6 head blobs = `b2e2916b7fd54d66f355515e169c2d6a8670b2a3`, 818 files; `git
  merge-tree --write-tree` the same tree; the head tree = ba673425's tree + the 6 blobs = 71501a31, so the two rebases
  carried nothing but the 6 blobs, Tuesday's point c): locked restore (CI=true) rc 0; build 0 Warning(s) 0 Error(s);
  SharePoint 54 / 0 failed; OneDrive 94 / 0 failed; whole solution `total: 2863`, `failed: 0`, `succeeded: 2859`,
  `skipped: 4` (2855 + 8); `RULES: clean (818 files)`; `Ran 117 tests` OK. File overlap with PR 72: none.
- **The seven mutants, re-run by the gate on the squash tree from the seat's rows file** (sha256 d53e2ded..., equal
  to the seat's STATUS; `--list` `LIST: 7 mutants, 2 suites, 41 cells`): `MUTANTS: 7 of 7 MATCH, 7 of 7 undone equal`,
  each turning exactly its intended row(s) red (logs read: mSizeMissingKept nosize+sizenull; gFolderStored folder;
  gSchemeUnchecked httpsession; gByNameAmbiguous twoname; mEmptyWebMatched emptyweb; gEtagKeyAnyForm nform;
  mItemIdDollar lf), equal to the seat's run. **The gate's three:** `gUpperZ` MATCH (O03 lf), `gSizeNonNegOnly`
  (`stored.Size != length` -> `stored.Size < 0`) MATCH (S11 sizediffers, nosize, sizenull), `gAbsentWebMatched` DIFFER
  (F1). After the runs the worktree equals the squash tree; rebuilt and both executables green again (post-run).
  Evidence: `evidence-mutants.txt`, `evidence-gate-mutant-rows.json`.
- **The kit's bolded questions:** a stored item with no size, a null size, a folder or an http session can still be
  returned -- NO (S11 rows; probe PB; an http session is `MalformedSession` with 1 request, no piece). An empty or
  absent library web address can match a list -- NO (probe PC: 8 shapes; white space is F2). An id ending in a line
  feed or any other trailing character the old `$` let through can reach a request in either module -- NO (`$` let
  only a final `\n` through; every SharePoint rule already ended in `\z`; probe PA below). A landed row changed its
  expectation -- NO (read above).
- **Tuesday's point (a), every trailing shape through the real request builders** (probe PA; `evidence-probe-*.txt`):
  `\n`, `\r\n`, `\r`, U+0085, U+2028, a trailing space, `%0A` written literally, and beyond them a tab, NUL, U+200B,
  `/`, U+FF0E, U+000B, U+000C, a leading `\n`: REFUSED (`ArgumentException`, 0 requests) in every position of both
  modules: SharePoint site id (folder listing and `ListLibrariesAsync`), drive id and folder id (listing and upload),
  file name; OneDrive folder listing, upload folder id, download id. A trailing DOT: refused in file names (both
  modules); TAKEN in ids, the exact `Uri.AbsoluteUri` sent (masked): `https://graph.example.test/v1.0/sites/<site>./drives`,
  `.../sites/<site>/drives/<drive>./items/<folder>/children?$top=20&...`, `.../drives/<drive>/items/<folder>./children?...`,
  `POST .../sites/<site>/drives/<drive>/items/<folder>.:/scan-0001.pdf:/createUploadSession`,
  `.../me/drive/items/<id>./children?$select=...`, `POST .../me/drive/items/<id>.:/scan-0001.pdf:/createUploadSession`,
  `GET .../me/drive/items/<id>.` (F4).
- **Tuesday's point (b), the size rule** (probe PB, length 10): size 0 refused; negative refused; above Int64 as a JSON
  number (9223372036854775808, 2^64, 1e30) refused; `"12"` and `"10"` as strings refused; a size on a folder item
  refused (the Kind test first); each `MalformedItem` page 1 item 1 after 2 requests, the piece sent with no
  Authorization header. Returned only: a file of size 10 (status 201 or 200, a `remoteItem` beside it ignored), and
  the duplicate-property case F3.
- **Tuesday's point (c):** the head tree = ba673425's tree with the 6 head blobs (`71501a31` both ways, MEASURED), and
  STATUS's two rebases (onto 43edfe24, then ba673425) changed no owned path (the 6 blobs at e078e6f6 = at ba673425).
  The seat ran the red-first, mutants and per-executable runs only on e078e6f6 (its DEVIATIONS say so); the gate re-ran
  them on d483f570: same results.
- **Tuesday's point (d):** no hand-written clock survives in committed text: a clock or date pattern (control fired on
  a planted line) counts 0 in the commit message and 0 in the 50 added lines; the SharePoint and OneDrive READMEs at
  the head hold no clock. The seat's two slips (10:31, 10:25) were in its STATUS WORKING lines only, never committed.
- **Hosted run on both legs, re-read from GitHub** (`hosted3.py efc2646d ... --total 2809 --rules 814 --skipped-linux 4
  --skipped-windows 21 --unit 117 --floor 117 --hardened-scan --guard-linux 28 --guard-windows 29`, no --wait):
  `HOSTED efc2646d...: PASS`, run 46207338238 attempt 1, four jobs success, no check run beside the four; linux
  succeeded 2805, windows 2788; the SharePoint and OneDrive test dlls `passed` on both legs; `failed Datasec.` and
  `NU1004` 0 lines in both job logs (control `Datasec.` 223 and 257). Negative control `--total 2810`: `FAIL 4`, rc 1.
  Evidence: `evidence-hosted-head.txt`.
- **words.py and gitleaks:** `words.py --control` `CONTROL FIRED: 13 of 13`; over the 50 added lines and the message:
  `WORDS: clean (2 files)`; B-number grep 0 and 0 (control: the kit 39). gitleaks 8.30.1: planted control (a token built
  from two halves and random characters, never printed) rc 1 `leaks found: 1`, quarantined; the 6 head blobs, the
  added lines, the message and the diff under neutral names (9 files) rc 0 `no leaks found`; `gitleaks git` over
  `ba673425..efc2646d` rc 0 `no leaks found`.
- **CodeQL:** not runnable locally (kit FACTS 6); the pull request's own run is the check (landing.txt step 3).
- **Adversarial beyond the kit (three shapes outside each property):** P1: duplicate `size` (F3), `true` as a size
  (refused), `file: null` with a size (refused). P2: covered by the landed session rule (http, the gate did not
  re-probe hosts: B2209 F3 stands). P3: white-space address (F2), an uppercased address (match, the documented
  case-blind rule), a trailing slash or a decoded `%20` (no match, documented in `README.md:91`), two lists named
  `Documents` (`AmbiguousList`), a name differing in case (no match, ordinal). P4: N-form eTag (S08 row). P5: dots
  (F4), `!`/`-` alone (taken, in the class), leading line feed, answer ids and next links ending in a line feed (all
  refused). P7: no message or `ToString` changed by this diff (read: no new exception text, no new `ToString`).
- **Seat deviations, read:** two rebases before the first push (accepted: protected paths unchanged, chain re-run, and
  the gate's squash and re-runs cover the moved main); long lock waits (no BLOCKED, no orphan); two clock slips in
  STATUS only (point d). The seat's 43 lock folders: STATUS says every owner line `B2214 seat X108` (not re-read by
  this gate beyond the STATUS line; no other seat's lock was named moved).

## MAIN AT THE END (a16e41f5)
Main a16e41f5 (one parent d483f570, tree 83373ab3): its push run `HOSTED a16e41f5...: PASS` at 2908 / 825 / 28 / 29
(Tuesday's `fleet/state/s339/maina16e/hosted.out`, last line read); CodeQL results 0 (csharp, python, actions); open
alerts 0. The head's 6 paths at a16e41f5 equal their ba673425 blobs. Squash tree: a16e41f5's tree + the 6 head blobs =
`3b4d754acf4165fe26b174d62d7724add23ac158`, 825 files (= `git merge-tree --write-tree`). On it (worktree `sq2`, a second
draft clone), through the counting runner: locked restore rc 0; build 0 Warning(s) 0 Error(s); SharePoint 54 / 0 failed;
OneDrive 94 / 0 failed; whole solution `total: 2916`, `failed: 0`, `succeeded: 2912`, `skipped: 4` (2908 + 8);
`RULES: clean (825 files)`. The mutants, red-first and probes ran on the d483f570 squash (the same 6 blobs; PR 73 touches
only AdminApi), not repeated on a16e41f5.

## For the records
Land on a16e41f5 per landing.txt (T 2916, rules 825, guards 28 / 29, squash tree 3b4d754a). F1 one S06 row and F2/F4
README lines are for a later SharePoint or OneDrive slice; B2193 F9 (OneDrive's missing-size rule) is the OneDrive
module's next owed item.
