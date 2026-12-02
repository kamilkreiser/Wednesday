# VERDICT B2498: G2 review of OXPd seat X200 (panel shell round-2 places, `/panel/` link rule), round 1 of 2

Reviewer: Opus 5.5 (row G2), read-only. First `date` 23:14:04 AEDT, last 23:18:54 AEDT, 2026-12-02.
Head `b2493/x200-panel-shell-places` = `fa3886ae117bc7ac523982dcd38383d998853ab1`, parent `068c15e87e9a376eaae860899b9b2bfa846cebe4`.
Scratch (not the project): `/private/tmp/claude-501/-Volumes-Datasec-DEV-TUESDAY/e6262d99-b2f7-432b-b643-ea18943f74c6/scratchpad/b2498/` (tarballs of BASE and head fetched by `gh api -X GET .../tarball/<sha>`, the six files and the hosted job logs).

## What I ran (all GETs or local reads; no build, no test, no clone with a key, no browser)
- `gh api -X GET` compare BASE...head: `ahead_by 1`, `behind_by 0`, six files (2 added, 4 modified). `main` is still `068c15e8`. Open pull requests: 0.
- Both tarballs extracted. `diff -rq` BASE against head: exactly the six kit paths differ (4 changed, 2 only at head). File count 1015 at BASE, 1017 at head. Every landed test file is byte-equal.
- `census_b2493.py` (sha `9bd171bd...`, equal to THE TOOLS) over each tree's `tests/`. I parsed both outputs and compared them per row (below).
- The commit: one parent (`068c15e8`). Author and committer are both the clone's `@datasec.com.au` address. The subject starts `OXPd panel shell:`. The body is the single Co-Authored-By line.
- Hosted: check-runs and run `46877265399` (push, attempt 1, `success`, `head_sha` = head). I fetched all four job logs (`--allow-escape-sequences`, ANSI stripped, sizes 76313 / 72134 / 40637 / 43946 bytes) and grepped them. I also read the BASE push run `46858559016` linux log: `total: 4182` twice.
- I checked the seat's lane (read only): `mutants_x200.json` (sha `2eded273...`, equal to STATUS), the 13 `mt-*.log` files, `s4-compile-pass.out` and `s4-red-run.log`.
- I decoded the test constants and rows by program against `places_b2493.py` and `linkrule_b2493.py`/`legal_b2493.txt`. I also fuzzed the new pattern in Python against a WHATWG-style dot-segment reader of my own.

## The G2 brief, answered

**1. A page with no places is byte-equal to the landed shell at every profile: YES.**
- FOUND: the six-argument overload is now the one expression `=> Render(..., ShellPlaces.None, ...)`.
- With `None`, the header writes `<div class="hdr-r">` + "" + `<a class="hb" href="/panel/sign-out">Sign out</a>` + `</div></div>\n`. That is BASE `PanelShell.cs:49-50` character for character.
- The context writes `<div class="ctx"><div class="ctx-l">` + "" + `<h1 class="ttl">T</h1></div>` + "" + `</div>\n`. That is BASE `:51`.
- The only part that varies by profile is `bodyClass` (`BodyClass`, unchanged). The check order is unchanged too: profile, app, title, then content and footers. `ThrowIfNull` parameter names are the same.
- TESTED: I read BASE `:26-:59` against the head, line by line. F03 is byte-unchanged at the head, and its literal decodes equal to `FROZEN_NONE` (True). `ShellPlacesTests.FrozenNone` equals `FROZEN_NONE` (True).
- NOT TESTED: no .NET run of my own. The Compact and Large equality is DERIVED. The seat's local `Total: 158, Failed: 0` and the hosted `total: 4237, failed: 0` are RELAYED or MEASURED from logs. See I-1.

**2. Each place sits where the screens put it: YES.**
- FOUND: the header controls come before the sign-out link. The back link and `<span class="crumb">&gt;</span>` come before `<h1 class="ttl">`. `ctx-r` is the sibling after `ctx-l` and is written only when non-empty. The back link and the crumb are written only when `ContextBack` is non-empty.
- `ShellPlacesTests.FrozenPage` equals `FROZEN_PAGE` (952 bytes, sha256 `f41aa1d8f379...`).
- TESTED: source reading. The constants were decoded by program. The PLACES CHECK lines are in STATUS (`138 EQUAL, 0 DIFF, 66 DEFERRED, 64 not signed in; control FIRED`, RELAYED).

**3. The profile is read first and every place is required: YES.**
- FOUND: `string bodyClass = BodyClass(profile);` is the first statement. After it, `ThrowIfNull` runs on encodedApp, encodedTitle, places, its three members, content, footerLeft and footerRight, in the kit's order (D2).
- P03 covers `(PanelProfile)9` with null and with All3, then null places and each null member. `Assert.Throws` is exact-type in xunit, so an `ArgumentNullException` cannot pass for `ArgumentOutOfRangeException`.

**4. Can a refused shape pass, and does every landed path pass, in .NET? (commission (a))**
- The pattern at head (`StateAction.cs:22-23`) is `@"^/panel(?:/[a-z-]+(?:\.[a-z-]+)*)+(?:\?[a-z]+=[A-Za-z0-9_-]+(?:&amp;[a-z]+=[A-Za-z0-9_-]+)*)?\z"` with `RegexOptions.CultureInvariant` only. It is equal to D4 (True).
- .NET semantics (from the .NET regex rules as documented; DERIVED, not run by me):
  - Without `Multiline`, `^` is the start of the string.
  - `\z` is the absolute end. Unlike `$`, it does not match before a final `\n`.
  - Without `IgnoreCase`, a class such as `[a-z]` compares by ordinal code-point range, and `CultureInvariant` changes nothing. It only affects case-insensitive matching, so U+212A KELVIN SIGN and dotted I cannot fold into `[a-z]`.
  - `0-9` in a class is the ASCII range. The pattern uses no `\d` or `\w`, which would admit Unicode digits and letters.
  - Each repetition is delimited (`/` between segments, `.` between runs, `&amp;` between pairs; no value class holds its delimiter), so there is no ambiguous nesting and no catastrophic backtracking.
- What a segment can be: a segment must start and end with `[a-z-]`, and a dot may only sit between two such runs. So no segment can be `.` or `..` or empty, and the path cannot end in `/`. `%`, `\`, `;`, `#`, `&` (outside the literal `&amp;` of the query), `:`, whitespace and control characters are in no path class.
- Every shape the commission names is refused (DERIVED from the classes):
  - upper-case `%2E` and `/panel/.%2e`: the `%` is refused;
  - a tab or other control character: refused (a browser would strip a tab, but it never reaches the browser);
  - U+2024 and U+FF0E: not in `[a-z-]`;
  - `;` path parameters: refused;
  - HTML entities such as `&period;` and `&#46;`: `&` is refused in the path;
  - `//host`: `^/panel` blocks it;
  - `/PANEL`: refused.
- Nothing the pattern admits can be resolved outside `/panel/<segment>`: an admitted path has no dot segment, no encoded dot and no backslash. DERIVED.
- MEASURED in .NET by the seat (RELAYED from logs I read):
  - the 24 K01 rows and 21 K02 rows are green at the head (`s5-panel` `Total: 158, Failed: 0`; hosted `failed: 0` both legs);
  - the RED-PROOF over BASE's rule gave `Total: 46, Failed: 16` (`s4-red-run.log`), the 15 `old=True` rows plus K03.
- The decoded K01 rows equal `REFUSE` in order, and the K02 rows equal `legal_b2493.txt` in order (True, by my program).
- MEASURED by me, in Python `re` (`\Z` for `\z`), NOT .NET: 21 extra shapes, all refused. These were `%2E%2e`, `.%2E`, `.\t.`, `\t..`, `apps\t`, U+2024 x2, U+FF0E x2, `apps;/../admin`, `..;/admin`, `..;x`, a combining dot, U+212A, `apps\n`, `apps\r\n`, `#x`, a query holding `/../..`, `&period;`, `&#46;`, `/PANEL/apps` and `?a=%2e`.
- MEASURED by me, in Python, a fuzz of 200000 strings over `{a,b,-,.,/,%2e,%2E,\,;,TAB,?,x=1,&amp;,U+2024,U+FF0E,..,//}` (seed 2498): the new pattern admitted 335, and 0 of them escape `/panel/` by my browser reading. Control: the old pattern admitted 294 strings that escape (FIRED).
- UNMEASURED: none of the extra shapes was run through .NET's `Regex`. The HP panel browser's URL reading is UNMEASURED (OXPD2-74).

**5. Did any landed cell change? NO.** Every landed file under `tests/` is byte-equal BASE to head (`diff -rq`).

**6. THE CENSUS at the head (commission (c)): UNCHANGED for every landed row.**
- My per-row comparison of `census_b2493.py` at BASE (FRAME 294 `.cs` files) and at the head (296). The counts below are the landed entries:

| Row | BASE | Head |
|---|---|---|
| L1 | 1 | 1 |
| L2 | 1 | 1 |
| L3 | 3 | 3 |
| L4 | 0 | 0 |
| L5 | 0 | 0 |
| L6 | 11 | 11 |
| L7 | 0 | 0 |
| L8 | 3 | 3 |
| L9 | 5 | 5 |
| L10 | 0 | 0 |
| L11 | 0 | 0 |
| L12 | 13 | 13 |
| L13 | 10 | 10 |
| L14 | 15 | 15 |
| L15 | 15 | 15 |

- Every row is equal (`ALL LANDED ROWS EQUAL True`).
- The additions are all in `ShellPlacesTests.cs` and `StateLinkTests.cs`: L1 +1, L2 +1, L3 +1, L4 +9, L5 +10, L6 +3, L8 +7, L10 +12, L12 +2, L13 +3, L14 +6, L15 +4. That is the seat's 59 rows. L7, L9 and L11 got 0 additions.
- These numbers match the kit's table and STATUS CHECK (4).

**7. The five `PageScan.Origin` copies (commission (d)).**
- FOUND (`grep -rn -F '[a-z/.-]+'` over the head's `tests/` and `src/`): exactly five lines. Each is `PageScan.cs:37` in Panel, OneDrive, SharePoint, Teams and Mailflow, and each is still `@"^/panel/[a-z/.-]+(...)?$"`. That is the old segment rule, and it ends in `$`, not `\z`.
- There is no product hit outside `StateAction.cs` (0 product lines hold the old text).
- This is Q-C5's default as stamped. The gap is real for the next rounds, though (M-2).

**8. Are the mutants real? (commission (e)) YES. 13 of 13 are each ONE edit, and every red is inside the suite's 12 cells.**
- Each row's OLD occurs exactly once in the COMMITTED head file. My count over the tarball is 13 of 13 x1, and none spans a line.
- The head sha256 values equal the files the mutants ran over: `PanelShell.cs` `aabac5dc...` and `StateAction.cs` `44238ad1...`, the same as STATUS.
- The compile pass reads `COMPILE-PASS: 13 of 13 built, 13 of 13 undone equal, files equal True`.
- My parse of each `mt-<name>.log`: the `[FAIL]` line count equals the log's `Failed:` in all 13. The expected cells are red in all 13. There are no reds outside the 12 cells.
- Exactly-expected (9 rows): `mCtxRightAlways`, `mCtxRightInLeft`, `mBackAfterTitle`, `mHeaderAfterSignOut`, `mPlaceNullTaken`, `mProfileAfterPlaces`, `mLinkTooStrict`, `mLinkNoEnd`, `mLinkSlashTail`.
- Extra reds inside the 12 cells (4 rows), each explained by the cells' text (I-2):
  - `mCrumbLost` +P05, P07;
  - `mCrumbAlways` +P05;
  - `mLinkOld` +K03;
  - `mLinkDotSegment` +K03.
- So the strict reading of (e), "the expected cells are the only reds", holds for 9 of 13 rows. The kit's column says "Expected red (at least)", so all 13 are MATCH by the kit.

**9. Hosted run and CodeQL.**
- Run `46877265399`, attempt 1, event `push`, `head_sha` = head, conclusion `success`. Check-runs at the head: linux, windows, rules and secret-scan, all `success`.
- linux: `0 Warning(s)`, `0 Error(s)`; `total: 4237` (x2), `failed: 0`, `succeeded: 4233`, `skipped: 4`; `TEST-STEP: dotnet test rc 0, bound 480 s`; `GUARD: clean (40 files)` and `(38 files; edition oxpd1)`.
- windows: `0 Warning(s)`, `0 Error(s)`; `total: 4237` (x2), `failed: 0`, `succeeded: 4216`, `skipped: 21`; `GUARD: clean (41 files)` and `(39 files; edition oxpd1)`.
- rules: `Ran 133 tests`, `UNIT-TEST FLOOR: ran 133, floor 133`, `RULES: clean (1017 files)`.
- secret-scan: `PLANTED-CONTROL secret-scan: rc 1`, `no leaks found` (x2 shown), and `PLANTED-CONTROL neutral-scan: ... found under a neutral name 25 of 25, rc 1`.
- CELL-WATCH lines: 0 in linux and 0 in windows.
- Arithmetic: 4182 (BASE run `46858559016` linux, read by me) + 55 = 4237. Rules: 1015 + 2 = 1017.
- CodeQL: NOT on the head. No pull request is open yet, and `.github/workflows/` holds only `ci.yml`, so CodeQL runs as the repository's default setup, which ran on `main`'s push for BASE (RELAYED). UNMEASURED for this head (I-3).

**10. Other checks.**
- D1, D4 (pattern, doc, States README) and D6 (a), (b) with ANSWER-1's words, and (c): each occurs verbatim at the head (whitespace-folded match, True).
- `approved` occurs 0 times in `P/README.md`.
- There is no raw string literal (0 `"""` in the four C# files).
- `PanelStyle.cs`, the csproj files, lock files, `ci.yml`, `StatePage.cs`, `MessageDialog.cs` and `PageScan.cs` are untouched (`diff -rq`).

## Findings

- **M-2 (Minor) The test-side link scanners still read the old rule. It is the only check that round-2 place markup will meet.**
  - FOUND: all five `PageScan.Origin` copies (`PageScan.cs:37` in Panel, OneDrive, SharePoint, Teams and Mailflow test projects) keep `^/panel/[a-z/.-]+(...)?$`. That admits `/panel/../admin`, `/panel/.`, `/panel//x` and `/panel/apps/` (THE LINK CHECK's `old=True` rows). Because of `$`, it also admits a value ending in `\n`.
  - `ShellPlaces` markup is "written as given" (D1; `PanelShell.cs` appends `HeaderControls`, `ContextBack` and `ContextControls` without `StateRules.Href`). So when the app lanes' round 2 put links into the places, a dot-segment href would pass both the product and every `PageScan.All`/`Origins` cell (P06 included).
  - TESTED: grep at the head; the pattern text was read. NOT TESTED: no .NET run of the scanner.
  - HOW (owed, not for this round): before or with app round 2, tighten each copy's `Origin` to D4's pattern ending `\z` (the Panel copy first, as Q-C5's alternative names), or route place hrefs through one rule. Add a planted dot-segment control to an app lane's scan cell.
  - This round is within the stamped Q-C5 default. It is not a block.

- **M-1 (Minor) K03's "at least twice" assertion is vacuous for the dialog's actions.**
  - FOUND: K03's base page is `StatePage.Render(Standard, Loading, ...)` with primary `/panel/apps`. That page already holds `href="/panel/apps">` twice before any dialog:
    - the signed-in header's Apps link (`StatePage.cs:136`; `SignedOut(Loading)` is false at `:57`; `PanelPaths.Apps` = `"/panel/apps"`);
    - the primary button (`:94`, `:119`).
  - So `Assert.True(Count(html, "href=\"/panel/apps\">") >= 2)` (`StateLinkTests.cs:89`) holds even if `MessageDialog.Over` wrote neither action.
  - The refusal halves of K03 are real: `mLinkOld` and `mLinkDotSegment` turn K03 red.
  - This is the kit's frozen assertion ("at least twice"), so it is the kit's defect and not the seat's.
  - TESTED: source reading. NOT TESTED: no mutant that drops a dialog action.
  - HOW: in a later round, count `>= 4`, or count inside `<div class="dlg-f">`. `MessageDialog.cs` is not changed by this lane, so the gap is pre-existing coverage and not a regression.

- **I-1 (Info) P01's per-profile equality is tautological after D3.**
  - Because the six-argument overload now delegates to the seven-argument one, `landed == none` at Compact and Large cannot fail.
  - Equality with BASE at those two profiles rests on the source reading in answer 1 and on the landed profile cells (F02, F05, F08), which are byte-unchanged and green.
  - At Standard, P01 and F03 pin the bytes to `FROZEN_NONE`. That is the real pin, and `mCtxRightAlways` and `mCrumbAlways` prove it fires.

- **I-2 (Info) Four mutant rows red more than their expected cells, all inside the 12 cells.**
  - `mCrumbLost` also reds P05 (the back-only page wants one crumb) and P07 (the `crumb` token is missing).
  - `mCrumbAlways` also reds P05 (the header-only page wants 0 crumbs).
  - `mLinkOld` and `mLinkDotSegment` also red K03 (secondary `/panel/../admin` is admitted).
  - Each is explained by the cell's text. The kit says "at least". The seat reported all four in FOR TUESDAY.

- **I-3 (Info) CodeQL has not run on this head.**
  - There is no pull request yet, and the push run carries only the four `ci.yml` jobs.
  - The pull request's own `pull_request` run (`ci.yml:8`) and CodeQL's checks must be green on `fa3886ae...` before the merge command in `landing.txt` is run.

- **I-4 (Info, cosmetic) One long README line.**
  - `src/Datasec.Suite.Panel/README.md:71` is 128 characters. It is the only line over 120 in the file (BASE: 0), because ANSWER-1 replaced the words without re-wrapping, as instructed.
  - No rule reads it (`RULES: clean (1017 files)`).

## Outside this review
- How the panel browser draws `ctx-r` and `a.btn.btn-q` is UNMEASURED (OXPD2-74, OXPD2-82).
- Which app passes which places belongs to the app round-2 lanes.
- The Large blank column is named in the README Limits (D5, Q-C2).

GATE B2498: GO WITH FINDINGS @ fa3886a
