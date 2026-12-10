# VERDICT B3018 Reader B (adversarial): OXPd_2 X445 at 2221894a73c5c094c7e3e02daedf55a828d3f1ce

Written 2026-12-11 01:22 AEDT (printed by `date`). Read only: clone `.tools/b3011a-x445/clone` (HEAD 2221894a) with `git --no-optional-locks` read verbs, the seat's logs, gh GETs. No dotnet run. Commission read whole; kit, ANSWER-1, seat STATUS, BACKLOG 485/489/470 read whole.

Subject confirmed by GET: branch `b3011a/x445-oxpd-panel-follow-ups` = 2221894a; main = 6ca09c66 (unmoved); compare ahead 1 behind 0; 8 files, all `modified`, exactly the kit's OWNED PATHS.

## 1. Rule 1 (signed-out plain frame)

- `SignedOut(state)` (StatePage.cs:55-71): true for SessionExpired, AccessBlocked, BadgeUnknown, SecureSignOut only; the other 10 false; unknown value throws. The frame line (StatePage.cs:109) and the rail (StatePage.cs:111-114) use the same predicate, so no signed-in state is without `rl-on` and no signed-out state draws a rail. Y14 pins both directions x3 profiles with counts 10/4.
- Callers of `StatePage.Render` in src: ONE, `HeldJobsPage.RenderListUnavailable` (HeldJobsPage.cs:133) with `ServiceUnavailable` (signed in: unchanged bytes, keeps `frame rl-on` + rail). No served page currently renders a signed-out state; Rule 1 changes renderer output only. Tests: StateLinkTests (Loading), HubPageTests:68.
- `MessageDialog.Over` (MessageDialog.cs:12-28) already accepts either opening (`FrameStart` plain or `FrameStartRail`) once; a dialog over a signed-out state still works. `<div class="frame rl-on">` does not contain `<div class="frame">` so the count is exact.
- CSS: every `rl-on` selector is `.p-s .rl-on ...` / `.p-l .rl-on ...` (PanelStyle.cs:478-484): `left: 64/72px` on ctx/cnt/ftr, col2a/col2b widths, `.hdr-l .hb` hidden. Signed-out state pages use `cnt cnt-full` (top only, PanelStyle.cs:68-70), have no col2 and their header has no `.hb` (StatePage.cs:147-149). Without `rl-on` cnt/ftr sit at `left: 0`, which is the intent. Compact has no `.p-c .rl-on` rule (PB05 asserts none), so Compact bytes-on-screen are unchanged. No rule breaks at Compact, Standard or Large.

## 2. PB11 (launcher and rail fit)

Arithmetic, mine, from PanelStyle.cs at 2221894a:
- Standard: cols floor((800-8)/(240+16)) = 3; rows 2; 2x(16+160) = 352 <= 600-112-108 = 380. Rail 600-56-40 = 504; above = 504-8-44 = 452; 6x(8+44) = 312 <= 452; 10+44 = 54 <= 64.
- Compact: floor((480-2)/(88+6)) = 5; 1x(6+112) = 118 <= 272-92-56 = 124; `.p-c .rail` display none.
- Large: floor((1280-22)/(380+24)) = 3; 2x(24+240) = 528 <= 800-128-116 = 556. Rail 800-64-40 = 696; above = 696-8-48 = 640; 6x(8+48) = 336 <= 640; 12+48 = 60 <= 72.
All equal the kit's DERIVED. Item count: `PanelShell.Rail("x")` writes 7 `class="rl-b` (menu, 5 apps incl. the `rl-b rl-x` span, Sign out `rl-b rl-so`); `rl-bars` sits on `class="rl-i rl-bars"` so it is not counted; 7-1 = 6. Launcher uses `.cnt` (PanelShell.cs:121) so `.cnt` top/bottom is the right box. Shorthand side picking (1-4 values; 3 values left = parts[1]) is correct CSS. Non-px, negative, `auto` values fail closed (the px assert).

Reader limits (shapes it misreads so a real overflow could pass), none present in the stylesheet today:
- B-m1 (Minor) Only the property name `margin`/`padding`/`height`/`width`/`top`/`bottom` is read: a later longhand (`margin-top`, `padding-left`), `min-height`, a `padding` or `border` on the content-box `li`, or `!important` on an earlier rule are ignored.
- B-m2 (Minor) Only the exact selectors `.p-x <sel>` and `<sel>` are read: a higher-specificity rule (`.p-s .lt-home .lts li`, `.p-l .rail .rl-b`, `.rl-on .rl-b`) is missed. `Rules()` has no `@media` handling (the `[^{}]+\{[^{}]*\}` regex would mis-take the inner rule's selector as the `@media ...` text plus selector), so a media-scoped override is also missed. The stylesheet has no `@media` and no `!important` today (grep 0).
- Info: the rail width check ignores the rail's 1px `border-right` inside its border-box width (63 usable, 54/60 used: no effect).
Mutants only move Standard (mTileTall, mRailTall); Compact and Large rows are pinned by arithmetic, not by a mutant. Info.

## 3. P16 (single-space classes)

- Regex `^[^\s]+( [^\s]+)*$` rejects tab, LF, CR, FF, doubled, leading, trailing space and NBSP (.NET `\s` is Unicode); controls in the cell prove three cases.
- `BrowserAttributes` HtmlDecodes the value (PhoneSignInPageTests.cs:818), so `&#9;` is caught. Limits, not findings (scope stays):
  - Info: `WebUtility.HtmlDecode` does not know the HTML5 named refs `&Tab;` / `&NewLine;`; `class="x&Tab;ps-num"` would pass the cell while a browser yields a tab.
  - Info: a duplicated `class` attribute: the test keeps the LAST (dictionary overwrite), a browser the FIRST.
  - Info: `BrowserAttribute` reads double-quoted values only; a single-quoted or unquoted class drops out, but the premise `Assert.Equal(7, values.Count)` then reds, so that hole is closed.
  - Info: zero-width characters (U+200B) are not `\s`; they pass the regex and would also break the script's `' ps-num '` match.
  - Info: scope is the match page's form/button only; the script reads `className` of every form and button on any page. Today `ps-pick`/`ps-num` are emitted only at PhoneSignInPage.cs:285/370-371 (grep), so no other emitter exists to mis-split.

## 4. Texts

Checked true at 2221894a:
- T1: HubFrame.cs:37 writes `<div class="frame">`.
- T2/T3: ServerHost.cs:143 registers `NotWiredHeldJobs`; PanelHeldJobs.cs throws on every read; UniversalPrintRoutes summary "the pick page answers 503 with its list-unavailable state". LauncherPage.Target still null for Universal Print.
- T4: ServerHost.cs:211 (Phone GET), :215 MatchAsync, :216 CancelAsync; `HubPaths.PhoneCode` has 0 routes (grep: only HubPaths.cs:45 and the page). The host draws the waiting page with `codeFallback: false` (PanelPhoneSignIn.cs:639), so the unrouted button is never drawn by the host.
- T5: PhoneLinkRoutes.cs:49 `Path = PhoneLinkPage.PathPrefix + "{link}"`; ServerHost.cs:217-218 GET and POST.
- T6: SitesPage.cs:66 `CommonLayout.HeaderLinks(CommonApp.SharePoint)` is the only non-SharePointPaths link source in the folder; other pages use PanelShell (rail and sign-out). Info: the shell's stylesheet/script addresses under `/panel/assets/` are not named in the exception; a reader would not act wrongly on it.
- T7: SharePointRoutes.cs:311 builds `ColumnField` from `column.DisplayName`; LibraryScanPage.cs:76 renders `ColumnField.Name` (that display name), never `LibraryColumn.Name`. True.
- T8: PanelAssets.cs:29,33 `' ' + className + ' '`; script unchanged (not in the diff).
- No sentence overstates ("served", "wired", "every") beyond the code.
- B-m3 (Minor, records): BACKLOG 485's fix shape also asks for "the four pages measured on a render at each size"; the seat's NOT RUN (device, browser) means that half is unmeasured. Met in markup and by CSS reasoning above; the records line should say render UNMEASURED rather than a bare "met".

Hygiene: non-ASCII in added lines 0, in the commit message 0; grep of added lines for `X4nn`, `Bnnnn`, tuesday, wednesday, a person's name: 0 (the word "Backlog" appears in the commit message, not in added file lines: expected). Author and committer `@datasec.com.au` configured identity.

## 5. Hosted

Check-runs on 2221894a by GET: 4, `linux`, `windows`, `rules`, `secret-scan`, each completed success, head_sha 2221894a. `logs/hosted3.out`: total 6270 both legs both jobs (= S2 6261 + measured 9), skipped 4 linux / 21 windows, failed 0, 0 warnings, guards 48 / 49, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1217 files)`, secret-scan planted controls fired, run 48563799259 attempt 1. All equal S2.

Mutant logs agree with ANSWER-1 (a): red-Panel failed 4 (Y14 x3 + Y12); mStripKept 4 (Y14 x3 + Y12); mTileTall 5 (BASE 4 + PB11 Standard); mRailTall 6 (BASE 4 + PB11 Standard + PB06); mTabToken (Hub) 10 = P16 x3 + P15 x3 + P08 + P11 x3. Whole run local 6270, failed 0, skipped 4.

## Findings

- Blocker: none. Major: none.
- Minor: B-m1, B-m2 (PB11 reader limits: longhands, `!important`, higher-specificity selectors, `@media`; none in today's stylesheet; record as limits), B-m3 (485 render half unmeasured; say so in records).
- Info: as listed in sections 2-4.

VERDICT B3018B: GO
