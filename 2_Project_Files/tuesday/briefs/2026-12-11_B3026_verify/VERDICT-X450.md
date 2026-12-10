# VERDICT X450 (G1 round 2, reader B3026)

Started: Fri 11 Dec 2026 06:20:03 AEDT

## Progress
- Phase 0: commission read; local repo lacks head f83d74fc, will read via gh api GET.
- Phase 1: commission, kit (Stamp S1), drafter report, round 1 commission + verdicts A/B, seat STATUS read whole. Lane clone HEAD = f83d74fc (read-only git). Fri 11 Dec 2026 06:20:19 AEDT
- Phase 2: GETs: branch=f83d74fc (only b3011a ref); main=9e325e7a; compare 3eba0c4c...f83d74fc ahead 2 behind 0, 8 files all modified; PR 295 (3eba0c4c...9e325e7a) 7 files all under Adapters.Oxpd1.Agents (Action + Security) and its tests: disjoint; check-runs 4/4 success at head. Fri 11 Dec 2026 06:20:28 AEDT
- Phase 3: diff HEAD~1..HEAD = M of HR, SPR, PBT only, equal to kit TEXTS; stored message sha256 0a743bc8 = frozen; A m1 code read (PhoneLinkRoutes.cs:140-173, PanelSignIn.cs:328-351): true. Fri 11 Dec 2026 06:20:43 AEDT
- Phase 4: A m2 read against PanelShell.cs whole, all 5 SharePoint page files, CommonLayout/CommonPaths/PanelPaths: true and complete for page-emitted addresses; Info points only. Fri 11 Dec 2026 06:21:17 AEDT
- Phase 5: PB12/FitFindings/Find/Fit/Rules read at head (PBT:24-25,381-394,574-658); stylesheet read-selector rules PS:23-25,65-67,445-493; mutant logs mMedia/mImportant/mLonghand read (1 of 201 each, PB12 only, finding text as kit); hosted3.full.out read. Writing findings. Fri 11 Dec 2026 06:22:48 AEDT

Subject: OXPd_2 branch `b3011a/x445-oxpd-panel-follow-ups` at `f83d74fc4853b1b85b56ea3d51e5783af4b5b266`. Read only: the seat's lane clone (`.tools/b3020a-x450/clone`, HEAD = f83d74fc) with `git --no-optional-locks` read verbs; the seat's logs; `gh api -X GET` with OXPd_2's GH_CONFIG_DIR by path. No build, nothing written in the project, no credential file opened. Marks: MEASURED (my read), RELAYED (seat logs), DERIVED (my reasoning).

## 0. Under gate (MEASURED by GET)
- `matching-refs/heads/b3011a`: one ref, f83d74fc. Main = `9e325e7a`.
- Compare 3eba0c4c...f83d74fc: ahead 2, behind 0, 8 files, all `modified` (X445's 8). Compare 9e325e7a...f83d74fc: ahead 2, behind 1, merge base 3eba0c4c.
- PR 295 (3eba0c4c...9e325e7a): 7 files, all under `src/Datasec.Suite.Adapters.Oxpd1.Agents/{Action,Security}/` and its tests. 0 shared with the branch's 8: disjoint. (Info: it touches Agents/Action as well as Agents/Security; still disjoint.)
- Check-runs at f83d74fc: 4 of 4 (`linux`, `windows`, `rules`, `secret-scan`) completed success, head_sha f83d74fc.
- `git diff 2221894a HEAD~1 -- src tests` is empty: the rebased X445 commit is byte-equal to the round-1 commit on every source and test path.

## 1. A m1, Hub README (true at the head)
- `Hub/README.md:53-56` now says the phone-side pages are served at `PhoneLinkPage.PathPrefix` and the link, GET and POST, "but for the number to tap on the printer ... `PhoneLinkRoutes.CallbackAsync` serves it on the sign-in's callback, `Oxpd1SignInRoutes.CallbackPath`, where a sign-in that did not finish is drawn too".
- Code: `ServerHost.cs:205` maps GET `Oxpd1SignInRoutes.CallbackPath` (`SignInRoutes.cs:38`, class `Oxpd1SignInRoutes` at `:32`) to `PanelSignInRoutes.CallbackAsync`; `PanelSignIn.cs:344-346` hands a state a spent phone link awaits to `PhoneLinkRoutes.CallbackAsync`; that renders `RenderNumber` (`PhoneLinkRoutes.cs:167`) or `RenderNotFinished` (`:172`). `ServerHost.cs:217-218` map `PhoneLinkRoutes.Path` = `PathPrefix + "{link}"` (`PhoneLinkRoutes.cs:49`), whose handlers never call `RenderNumber`. TRUE.
- Info i1: the code's own summary `PhoneLinkPage.cs:68` still reads "The four pages the PHONE shows ... at the host's address PathPrefix and a link". Outside the closed list; a later doc lane.

## 2. A m2, SharePoint README (true at the head, complete for what the shell and pages emit)
- `Apps/SharePoint/README.md:44-49`. Every address the shell writes (`PanelShell.cs`, read whole): `PanelPaths.Apps` (:64, :116), `LauncherPage.Target` per app (:71, :78; Universal Print a span, :74), `PanelPaths.SignOut` (:82, :102), `PanelPaths.Stylesheet` (:112), `PanelPaths.Script` (:124). Each is named. The rail's SharePoint target is `SharePointPaths.Sites` (`LauncherPage.cs:154`), so "each other app's first page" is exact.
- The five page files (`SitesPage`, `LibrariesPage`, `LibraryFolderPage`, `LibraryScanPage`, `SharePointLayout`): every href and form action is built from `SharePointPaths` (`SitesPage.cs:44,55,63`; `LibrariesPage.cs:45,54,60`; `LibraryFolderPage.cs:40,41,56,72,75,90,108`; `LibraryScanPage.cs:45,59`). The only other source is `CommonLayout.HeaderLinks(CommonApp.SharePoint)` (`SitesPage.cs:66`; `CommonLayout.cs:82-84`) = `CommonPaths.SharePointInfo/Guide`, under `/panel/sharepoint/` (`CommonPaths.cs:18,21`). TRUE, and I found no address the sentence misses among those the shell or the pages emit.
- Info i2: the font addresses `PanelPaths.FormaRegular/FormaBold` are emitted by the stylesheet's `@font-face` (`PanelFont.cs:14-15`), not by a page; the scan POST's 302 goes to `CommonPaths.SharePointScanResult` (`Server/Panel/PanelRoutes.cs:382,444`), a host header, also under `/panel/sharepoint/`. Neither is an address of the folder's pages; record only.

## 3. B m1 + m2, PB12 and PB11's doc comment
- **Red for each banned shape (MEASURED code, RELAYED runs).** `FitFindings` (`PlaybookStyleTests.cs:623-635`): `Unread` (`:47`, `@media|!\s*important`, IgnoreCase) over the comment-stripped text, plus every name in `FitLonghands` (`:45`, OrdinalIgnoreCase) on a selector equal to one of `FitSelectors` (`:43`) plain or under `.p-s `/`.p-c `/`.p-l `. PB12 (`:381-394`) plants `@MEDIA`, `! Important` and 7 x 7 x 4 = 196 single rules (`Assert.Single`), and a scope control that is empty. Mutant logs: mMedia `["@media"]`, mImportant `["!important"]`, mLonghand `[".p-c .lts li margin-top"]`; each total 201, failed 1, PB12 the only red.
- **Green on the real stylesheet.** `step2-Panel.log` total 201 failed 0; hosted 6271 failed 0 both legs (run 48623966401). By my read of `PanelStyle.cs` at the head: no `@media`, `!important`, `@supports`, `@layer`, `@import`; the read-selector rules (`:23-25, 65-67, 445-446, 458-459, 466-467, 475-477, 485, 490, 492-493`) carry none of the 7 names; the bounds present are on `.hb`, `.btn`, `.v1.ph`, `.ph .ph-btn`, `.er`, `.er a.er-b`, `.v1 a, .v1 button`, none a read selector.
- **Exact matching, agrees with PB11's reader.** Both split the group on `,` and trim, after `Rules` (`:638-658`) collapsed white space; `Find` (`:575-593`) uses `Contains(selector)` (ordinal equality) and `Fit` (`:600-602`) asks `"." + p + " " + selector`, then the plain selector. `FitFindings` tests the same four forms by `==`. They agree.
- **PB11's comment (`:337-339`)**: each named limit is true of the reader: longhands and bounds are never looked up (`Find` matches one exact name); padding/border on the tile's box are not read; `!important` precedence is ignored (the value is split on spaces and a side taken); a more-class selector is not equal to the four forms; an `@media` wrapper is skipped and its inner rule read as unconditional (`Rule` regex `:25`; the mMedia log shows PB11 green with it).
- **Minor m1 (records, no code now).** `PlaybookStyleTests.cs:339` says PB12 pins the stylesheet free of "longhands and bounds on them"; PB12 bans exactly the three longhands of what PB11 reads (`margin-top`, `margin-left`, `padding-left`, `:45`) and the four bounds. A `margin-bottom`, `margin-right` or `padding-top` on a read selector passes PB12 (PB11 does not read those sides of the shorthand either). The commit message (body line 4-5) states it exactly ("no longhand or bound of what PB11 reads"); the doc sentence is wider than the code.
- **Kit vs STATUS mutants.** The kit's three one-line `PS` mutants map to `PS:493` (mMedia), `:492` (mImportant), `:459` (mLonghand), which are the lines quoted in the kit; STATUS records Failed 1 of 201, PB12 only, `git checkout` + `diff --quiet` after each. Equal to the kit and to S1(1) (N = 200 MEASURED at base, N+1 = 201).
- **LIMITS outside PB12's frame (not defects):** logical properties (`margin-block-start`, `margin-inline-start`, `padding-inline-start`, `inset`, the last overriding `.cnt`/`.rail` top and bottom); `var()` (in a side PB11 reads it fails closed at the px assert, `:617-618`; in a side it does not read it is unseen); a property name in upper case (`Find` compares names case-sensitively, `:584`, so `HEIGHT: 300px` is unread by PB11 and not banned by PB12); other at-rules that change cascade or condition (`@supports`, `@layer`, `@container`, `@import`); selectors PB11 does not read (combinators, element-qualified, more classes, e.g. `.rl-on .rl-b`); the sides of the shorthand PB11 does not read (bottom/right margin, top padding).

## 4. A i1, the commit message
- Stored message (`git cat-file commit`) sha256 `0a743bc8...` = the kit's frozen MESSAGE; ASCII. Body: "At Compact PB11 asserts that the rail is hidden (display: none)." TRUE: `PlaybookStyleTests.cs:362-366` asserts `Find(rules, ".p-c .rail", "display") == "none"` and returns; `PanelStyle.cs:477` is `.p-c .rail { display: none; }`.
- Author and committer: the configured `@datasec.com.au` identity, both commits.

## 5. Nothing outside the closed list (HEAD~1..HEAD)
- `diff --name-status --no-renames HEAD~1 HEAD`: M of HR, SPR, PBT only; numstat 3/1, 5/3, 39/1 (+47 -5). Every hunk is one of NEW1, NEW2, FIELDS, NEW3, CELL, HELPER, byte-equal to the kit's TEXTS. No product file. Added lines: non-ASCII 0; seat-id and B-number patterns 0.

## Findings
- Blocker: none. Major: none.
- Minor m1: `PlaybookStyleTests.cs:339` "longhands" is wider than the three PB12 bans (`:45`). Records; a later test-text lane may say "the longhands it reads".
- Info i1: `PhoneLinkPage.cs:68` summary still places all four phone pages at `PathPrefix`.
- Info i2: fonts via `@font-face` (`PanelFont.cs:14-15`) and the scan's 302 to `CommonPaths.SharePointScanResult` (`PanelRoutes.cs:444`) are not page addresses; the README sentence stays true.
- Info i3: PR 295 touches Agents/Action as well as Agents/Security; disjoint from the 8 files.
- LIMITS as listed in section 3.

## PR BODY

Panel: signed-out state pages keep no rail strip; launcher and rail fit pinned; texts current

What changed
- The four signed-out state pages (SessionExpired, AccessBlocked, BadgeUnknown, SecureSignOut) now write the plain frame `<div class="frame">`, as the sign-in hub's frame does. They no longer write `frame rl-on`, so they keep no empty 64/72 px strip for a rail they do not draw. The ten signed-in states are unchanged (`frame rl-on` and the rail).
- The launcher's Universal Print texts now give the real cause of the off tile: the host wires no job source yet, so its pick page answers only that the list is unavailable. There is no code change and the tile stays off.
- The Hub README now says what the host serves for the phone sign-in, printer side and phone side. On the phone side the link's page is at the link's path (GET and POST), and the number to tap on the printer is served on the sign-in's callback, where a sign-in that did not finish is drawn too.
- The SharePoint README's path sentence now names each exception to its own paths: the shell's launcher and sign-out links, each other app's first page from the rail, the stylesheet and the script, and the site list's information and guide links (the only common paths, also under /panel/sharepoint/). Its column sentence matches the code.
- The module README's Forms bullet records the single-space class rule of the number match.

Cells
- Y14 (Theory over Compact, Standard, Large): a signed-out state writes the plain frame once, no `rl-on` and no rail. Each of the ten others writes `frame rl-on` once and the rail once. Y12 and Y11 were adjusted to the plain frame.
- PB11 (Theory): the launcher's five tiles fit the frame in each profile, and the rail's items fit at Standard and Large, in px read from the one stylesheet. At Compact PB11 asserts that the rail is hidden (display: none). Its doc comment names what its reader does not read.
- PB12 (Fact): the stylesheet holds no @media, no !important, and no longhand or min/max bound of what PB11 reads on a selector it reads. Each shape planted fires (196 planted rules, each a single finding), and a scope control stays empty.
- P16 (Theory): on the number match, every class value of a form or button is single-spaced tokens. Inputs, other attributes and other elements are not pinned.

Red first and mutants (measured by the lane, relayed here)
- Before the change: Y14 x3 and Y12 red.
- Signed-out frame change undone: Y14 x3 and Y12 red.
- Launcher tile height 160px to 190px: PB11 Standard red.
- Rail item height 44px to 80px: PB11 Standard and PB06 red.
- A tab inside the number button's class: P16 x3, P15 x3, P08 and P11 x3 red.
- The Large rail's Sign out rule wrapped in @media: PB12 red only (Failed 1 of 201).
- `!important` on the Large rail item's height: PB12 red only (Failed 1 of 201).
- `margin-top: 60px` on the Compact tile (a real overflow PB11 does not read): PB12 red only (Failed 1 of 201).
- Each mutant was undone with a clean `git diff --quiet`.
- Totals: Panel.Tests 194 to 201, Panel.Hub.Tests 105 to 108. The local Release whole run was 6271 total, failed 0, skipped 4, with 0 warnings.

Hosted (relayed from the lane's hosted reader, run 48623966401, attempt 1)
- linux and windows: total 6271 each, failed 0, skipped 4 / 21, 0 warnings, guards clean (48 / 49 files).
- rules: 166 unit tests ran, floor 166, RULES clean (1217 files).
- secret-scan: success, planted controls fired.

Limits (not pinned)
- PB12 does not cover logical properties (margin-block-start, margin-inline-start, padding-inline-start, inset), var() values, property names in upper case, at-rules other than @media, selectors PB11 does not read, or the sides of a shorthand PB11 does not read.

NOT RUN
- Device and browser. The four signed-out pages and the launcher were not measured on a render.

Records
- Backlog 485 met in markup (render unmeasured), 489 met, 470 met (single-space classes pinned; the script still splits on spaces only).
- 486: cause recorded, the tile stays off.
- 465: README lines met; the 503 cells after a matched pick stay open.
- 239: the folder README's address and column sentences met; its other points stay open.

VERDICT B3026: GO
