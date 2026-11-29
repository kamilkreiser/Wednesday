# FOR RECORDS: gate B2273 (G1), OXPd lane N3 round 1, the panel pages (kit B2261, seat X127)

For the records pass. Round 1 of 2 of lane N3. Every number here was measured by the gate (Opus, read-only, scratch
`fleet/state/s343/g2273/`) unless marked RELAYED. Verdict: see `VERDICT.md` (first line).

## What lands

- Branch `b2261/x127-panel-pages` at `e5939b4a12d76679985f242258aa1ea5de3d8ad4`, ONE commit, one parent `07afc5fc`
  (PR 85, main at every gate read), tree `f4a8bd7e41addde63f794e3ab8ce5c2e6eac3a08` (883 files), 21 rows (20 A, 1 M),
  all under `src/Datasec.Suite.Panel/`, `tests/Datasec.Suite.Panel.Tests/` and `tests/Datasec.Suite.Panel.OneDrive.Tests/`;
  2310 insertions, 1 deletion; its message the kit's `commit-message.txt` byte for byte. No rebase (main unmoved
  from the seat's Step 1 to its push).
- The panel pages, first slice (plan r2 L4 in part; lane N3 of plan B2258): the launcher, sign-out (question and done),
  an error page by kind, and under `Apps/OneDrive/` a folder page with an opaque next-page cursor, a scan page and a
  print page (PDF only), as pure C# renderers over the module's own view models (`RenderedPage`: markup, CSP value,
  byte count). `PanelHtml.Text` (printable ASCII; D4), `Shorten` (80 units, 77 + `...`; D6), `Handle`
  (`[A-Za-z0-9_-]{1,128}` by character; D5); every address a `/panel/` constant; one ES5 script and one colour-free
  stylesheet (`PanelAssets`, byte-equal to THE ASSETS); 31 strings in `PanelStrings`; `PageScan` (six scanners, D9)
  byte-equal in both test projects.
- Checked: pins `Total: 63` and `Total: 31` (RELAYED, seat's logs); whole solution `total: 3408`, `failed: 0`,
  `succeeded: 3404`, `skipped: 4` (seat, RELAYED; hosted: MEASURED below); `MUTANTS: 18 of 18 MATCH, 18 of 18 undone
  equal` (seat's run, RELAYED; the gate re-read every row's OLD text once in the head's files and each mutant's red
  cells in its `mt-*.log`); `checks_n3.py` 12 of 12 PASS, every control FIRED (gate run); `words.py` clean over the
  2310 added lines and the message; gitleaks dir and git clean (control rc 1); WEIGHTs (RELAYED): launcher 748,
  sign-out ask 627, signed out 321, error 545, browse 22098, scan 1444, print 1438 bytes, budget 65536.
- Hosted push run of the head (run 46267669523): `HOSTED e5939b4a...: PASS` at 3408 / 883 / 30 / 31, linux succeeded
  3404 skipped 4, windows 3387 / 21 (control 3409: FAIL 4). Main `07afc5fc`: PASS at 3316 / 863 / 30 / 31, CodeQL
  csharp/python/actions 0 results.
- The gate's probe (scratch copy, never committed): 1650 pages rendered from 412 names (the five of O03, seven edge
  names, 400 fuzzed from 53 pieces) and 3399 renders of 309 handle values, parsed by Python's `html.parser`: 0 pages
  with a finding (every tag, attribute, address and script as D9; structure equal to the benign page; the encoded and
  the decoded name where THE MARKUP puts it); handles accepted exactly when `[A-Za-z0-9_-]{1,128}` (198 of 3399), every
  refusal `BadHandle` with the fixed message and no value; THE MARKUP byte-equal for six pages.
- Decisions (RELAYED from the kit's Stamp S4): Q1 "a" and Q2 "a" in words; Q3 to Q12 as stamped. Every choice is the
  coordinator's.

## Deviations to record (RELAYED from the kit's FOR RECORDS, with the gate's measurement where it has one)

- D1: pure C# renderers in place of C9's Razor Pages (`02_architecture.md:370`). MEASURED: no project or lock file
  changed, no reference added; `using` lines `System...` and `Datasec.Suite.Panel...` only (check 6).
- D2: one ES5 template for both platforms; the `p2` template (Chromium 87) not built. MEASURED: one script, ES5 rule 0
  findings over it.
- D8: no style guide existed in `1_Project_Definition/` (the drafter's search, RELAYED), so the stylesheet sets no
  colour; a palette waits for the product owner's approval of the screen designs sent 2026-11-27 (S4 Q12, RELAYED).
  MEASURED: R03's words 0 in the stylesheet, its control fires.
- D10: no Workpath string copied; WP3.12 (the UI languages) still open. The 31 strings are the drafter's own.
- The seat's own (its STATUS DEVIATIONS, RELAYED): one `cd` before a `shasum` in Step 1 (a read; the kit's rule is
  never to type cd); the README re-wrapped after check 12 failed on a needle split over two lines (no word changed;
  Step 6 and `repo_rules.py` run again, Steps 3 to 5 not; the gate finds it sound, VERDICT I5); two OUTSIDE THE FRAME
  corrections of the kit's text (the five-not-ready launcher is the larger, 748 vs 725 bytes; an 80-unit name with a
  high half at index 79 shows `&#65533;`): both confirmed by the gate; the Write tool's `(backslash)u00E9` turned back by program.
- S2's BASE `07afc5fc` (3316 / 863) in place of the kit's `e0419ca0` numbers (3186 / 849): totals 3408 and 883.

## Owed (each to its own lane; none the seat's)

- **Round 2 of lane N3 (gate findings, VERDICT.md):** the items graded there, at the round's choice.
- **N7, the host lane** (kit FOR TUESDAY, RELAYED): set `Content-Security-Policy` from
  `RenderedPage.ContentSecurityPolicy` and `Content-Type: text/html; charset=utf-8`; serve `PanelAssets.Script` at
  `/panel/assets/panel.js` and `PanelAssets.Stylesheet` at `/panel/assets/panel.css`; map every item id to a handle of
  D5 within the user's session and refuse any handle it did not make (two entries with one handle render twice: the
  host's to prevent); check the form key on every POST and refuse a second job; check the device's credential on every
  page request (02:611); render `ErrorPage` for every refusal, its reference a handle the log can be searched by; map
  `DriveEntry` to `EntryView` (no Graph id rendered).
- **The panel device test (L-C76 and the L4 screens):** the M577 renders each page and runs the ES5 script; whether
  WebKit 534 honours the CSP header; a second press of a form button; 25 entries on 800 x 600 and the layout on
  640 x 240 monochrome; how the panel font draws references outside ASCII (combining marks, U+FFFD).
- Not built (RELAYED): the sign-in prompt page (N1), the QR device-code page, the SharePoint, Teams, Mailflow and
  Universal Print pages, scan settings, print options, other languages, the `p2` template, the host routes, the handle
  table and the form-key check (N7).
- The style decision (Q12) and the UI languages (WP3.12): open, not this lane's.

## The N7 host lane's list (what this lane hands it)

1. Public types: `RenderedPage` (`Html`, `ContentSecurityPolicy`, `ByteCount`), `PanelRenderException`
   (`Failure`: BadHandle, TooManyEntries, NotPrintable, BadTiles), `PanelText`, `PanelPaths` (seven paths), `PanelAssets`
   (`Script`, `Stylesheet`), `PanelApp`, `AppTile`, `LauncherPage`, `SignOutPage`, `PanelError`, `ErrorPage`; under
   `Datasec.Suite.Panel.Apps.OneDrive`: `EntryKind`, `EntryView`, `FolderView`, `BrowsePage` (`MaxEntries` 25),
   `ScanPage`, `PrintPage` (`IsPrintable`).
2. Routes to mount: GET `/panel/apps`, GET and POST `/panel/sign-out`, GET `/panel/onedrive/browse` (`folder`, `page`),
   GET and POST `/panel/onedrive/scan` (`folder`; form `folder`, `key`), GET and POST `/panel/onedrive/print` (`file`,
   `folder`; form `file`, `key`), GET the two assets.
3. A `PanelRenderException` is a refusal: render `ErrorPage` (never echo the value); its message holds the failure's
   name only (gate probe: 3201 refusals, each the fixed message).
4. Every page is at most 65536 bytes and printable ASCII plus line feeds: no transcoding is needed.
5. The CSP value forbids inline script and every origin but the server's; the pages carry none, so the header can be
   sent as is.
