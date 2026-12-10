# VERDICT X445 Reader A (commission B3018, G1 round 1, whole lane)

Reader A, claude-opus-5-5. Read started after the commission was opened. Reading ended at Fri 11 Dec 2026 01:22:18 AEDT (`date`). The subject was OXPd_2 branch `b3011a/x445-oxpd-panel-follow-ups` at `2221894a73c5c094c7e3e02daedf55a828d3f1ce`, parent `6ca09c66f07b1ead1bec3a23fc2910fdea10f589`, one commit. Every read used `git --no-optional-locks` read verbs only, in the lane clone. I ran no build, made no GitHub call and wrote nothing under `!CODING`. Scratch is in my own scratchpad.

I read these whole: the commission, the kit, ANSWER-1, the drafter report, the seat STATUS, and the BACKLOG items 485, 486, 489, 470, 465 and 239 (extracted by awk). Marks used: MEASURED (my read at 2221894a), RELAYED (the seat's logs and STATUS), DERIVED (my arithmetic).

## 1. The diff against the kit (MEASURED)
- `diff --name-status --no-renames 6ca09c66..2221894a` gives exactly the 8 OWNED PATHS, all `M`. There are 201 lines added and 31 removed, and no `PS`, `PSP`, `SH` or Server path. That matches PARTITION.
- **Rule 1.** `StatePage.cs:109` is `b.Append(SignedOut(state) ? "<div class=\"frame\">\n" : "<div class=\"frame rl-on\">\n");`, byte for byte the rule (the line moved from 108 because the summary gained a line). T1 is at `StatePage.cs:77-78`, wrapped at the summary's width.
- **Rule 2.** `LauncherPage.cs:54` holds T2 with `///` kept, and `LauncherPage.cs:150` is T3 verbatim. There is no code change.
- **Rule 3.** In `Hub/README.md`, T4 is at 39-40 and T5 at 52-53. In `Apps/SharePoint/README.md`, T6 is at 44-46 and T7 at 48-49. A word-level diff (`--word-diff=porcelain`) of the three READMEs shows the T4-T8 words as the ONLY word changes. Everything else is reflow at width 120 inside the touched bullets. That includes the pre-existing overlong "because the frame's script disables..." line inside the T4 bullet, which Rule 3's "reflow" covers.
- **Rule 4.** T8 was added to the Forms bullet of `README.md` (67-71). The script `PanelAssets.cs` was not touched.
- **M1-M5.** The commit subject and body equal M1 and M2-M5, with a blank line between. The author and committer are both the configured `@datasec.com.au` identity.
- **CELLS.**
  - Y14 is new, at `StatePageTests.cs:429-461`.
  - Y12 asserts `shell[..9]` and then line 9 is `<div class="frame">` for a signed-out state, else `shell[9]` (`:409-410`). Its doc comment was reworded to match (Info: a test text the T list does not name, but it is part of the Y12 edit CELLS asks for).
  - Y11 cuts at `<div class="frame` (`:372`).
  - PB11 is at `PlaybookStyleTests.cs:325-371`, with helpers `Find` and `Fit` (`:551-597`).
  - P16 is at `PhoneSignInPageTests.cs:680-710`, with regexes `FormOrButton` and `SingleSpaced`.
  - I found nothing the kit did not name.

## 2. Truth of each new sentence at 2221894a (MEASURED)
- **T1 (true).** The signed-out states are exactly 4: `StatePage.cs:62-64,70`. The plain frame is `StatePage.cs:109`, which equals the hub's `HubFrame.cs:37`. No rail is written when signed out (`StatePage.cs:111-114`). The strip is `rl-on`'s offset (`PanelStyle.cs:478-479`, left 64/72 px). The plain frame drops that offset.
- **T2 (true).** `ServerHost.cs:143` registers `NotWiredHeldJobs` as `IPanelHeldJobs`. `UniversalPrintRoutes.cs:59-60` says every read fails, so the pick page answers 503 list-unavailable (`:105`, `HeldJobsPage.RenderListUnavailable`). The tile is still off (`LauncherPage.cs:157`, `PanelRoutes.cs:166`).
- **T3 (true).** Same evidence as T2.
- **T4 (true).**
  - `ServerHost.cs:211` maps `HubPaths.Phone` to `PanelPhoneSignInRoutes.PageAsync`. That handler draws `PhoneSignInPage.RenderLinkWaiting`, `RenderMatch` and `RenderEnded` (`PanelPhoneSignIn.cs:639,643,655`).
  - Match and Cancel posts are mapped (`ServerHost.cs:215-216`).
  - `HubPaths.PhoneCode` occurs in `src` only at `HubPaths.cs:6,9,45`, `PhoneSignInPage.cs:246,262` and the READMEs. It has 0 references in `src/Datasec.Suite.Server`.
  - Info: the host also passes `codeFallback: false` (`PanelPhoneSignIn.cs:639`), so the host never draws the code button at all.
- **T5 (true, but incomplete; Minor m1).** `ServerHost.cs:217-218` maps `PhoneLinkRoutes.Path` for GET and POST, and `PhoneLinkRoutes.cs:49` is `Path = PhoneLinkPage.PathPrefix + "{link}"`. Those serve `RenderLink`, `RenderEnded` and `RenderNotFinished` (`PhoneLinkRoutes.cs:82,86,101,115,128,131`). However, `RenderNumber` (and a further `RenderEnded`/`RenderNotFinished`) is served by `PhoneLinkRoutes.CallbackAsync` (`:140`, `:167`, `:172`). That handler is reached from the sign-in callback (`PanelSignIn.cs:346`, route `Oxpd1SignInRoutes.CallbackPath`, `ServerHost.cs:205`), not under `/p/`. The sentence does not say "only", so it is not false. But a reader could take the number page to be at `/p/<link>`.
- **T6 (true in what it names; Minor m2).**
  - The SharePoint pages' own addresses are `SharePointPaths`: `SitesPage.cs:44,55` and `LibraryScanPage.cs:45`.
  - The site list's header links are `CommonLayout.HeaderLinks(CommonApp.SharePoint)` (`SitesPage.cs:66`, `CommonLayout.cs:82-84`, `CommonPaths.Info/Guide`). Only `SitesPage` passes them, which matches "the site list's links".
  - Two loose points:
    - The shell's links to the apps and the sign-out are `PanelPaths.Apps`, `PanelPaths.SignOut` and the per-app targets (`PanelShell.cs:64,78,82,102,116`), not `CommonPaths`. The trailing `(CommonPaths)` reads as attached to the info/guide links only, which is right, but the sentence is ambiguous.
    - Every page also links the stylesheet `PanelPaths.Stylesheet` (`PanelShell.cs:112`), which is neither. Also, `CommonPaths.SharePointInfo/Guide` are themselves under `/panel/sharepoint/` (`CommonPaths.cs:18,21`).
  - None of this is actionable wrongly; it is a README precision point the kit froze.
- **T7 (true).** `ColumnField` is built from `column.DisplayName` (`SharePointRoutes.cs:311`). The label is rendered from `ColumnField.Name`, that display name (`LibraryScanPage.cs:76`). `LibraryColumn.Name` (`src/Datasec.Suite.SharePoint/LibraryColumn.cs`) is used only for values and refs on the server (`SharePointRoutes.cs:478,488,510,523`, `PanelSessions.cs:562`), never in markup.
- **T8 (true).** The script matches class tokens by `' ' + className + ' '` and `indexOf` (`PanelAssets.cs:29,33`). The emitter writes `ps-pick` and `ps-num` (`PhoneSignInPage.cs:370-371`) and `btn ps-sec` (`:288`), all single-spaced.
- **Commit message (true, one Info).** "PB11 fits ... the rail in each profile": at Compact PB11 asserts that the rail is `display: none` (`.p-c .rail`, `PanelStyle.cs:477`) instead of fitting it. That is correct behaviour; the wording is loose (Info i1).

## 3. Cells (MEASURED code, RELAYED logs, DERIVED numbers)
- **Each cell calls the product.**
  - Y14 and Y12 call `StatePage.Render` through `V(...)`.
  - PB11 reads `PanelAssets.Stylesheet` and `PanelShell.Rail("x")`, and the launcher it models is `PanelShell.RenderLauncher` (frame `lt-home`, no `rl-on`, `.cnt`; `PanelShell.cs:115,121`). So `.cnt` top/bottom and the full frame width are the right box.
  - P16 calls `PhoneSignInPage.RenderMatch`.
- **Reds measured in the seat's logs** (`logs/red-Panel.log`, `mStripKept.log`, `mTileTall.log`, `mRailTall.log`, `mTabToken.log`, `step3-*.log`, my grep of `failed` lines):
  - BASE: Y14 x3 + Y12. That is ANSWER-1's (a).
  - mStripKept: Y14 x3 + Y12 (4). Equal to ANSWER-1.
  - mTileTall: BASE 4 + PB11 Standard. Equal to the kit.
  - mRailTall: BASE 4 + PB11 Standard + PB06. Equal to ANSWER-1.
  - mTabToken (Hub.Tests): P16 x3 + P15 x3 + P08 + P11 x3 (10). Equal to ANSWER-1.
  - After the rules: Panel.Tests 200 failed 0, Panel.Hub.Tests 108 failed 0.
- **PB11 DERIVED, by my own arithmetic from `PanelStyle.cs` at 2221894a.**
  - Inputs: `.frame` 800x600 / `.p-c` 480x272 / `.p-l` 1280x800 (23-25). `.lts` pad-left 8 / 2 / 22 (445, 458, 466). `.lts li` 240x160 m16,16 / 88x112 m6,6 / 380x240 m24,24 (446, 459, 467). `.cnt` 112/108, 92/56, 128/116 (65-67). `.rail` top 56 bottom 40 width 64, and `.p-l` top 64 width 72 (475-476). `.rl-b` 44x44 m8,10 and `.p-l` 48x48 m8,12 (485, 492). `.rl-so` bottom 8 (490; `.p-l` sets none).
  - Standard: cols floor(792/256) = 3, rows 2, 2x176 = 352 <= 600-112-108 = 380. Rail 6x52 = 312 <= 504-8-44 = 452, and 10+44 = 54 <= 64.
  - Compact: cols floor(478/94) = 5, rows 1, 118 <= 124.
  - Large: cols floor(1258/404) = 3, 2x264 = 528 <= 556. Rail 6x56 = 336 <= 696-8-48 = 640, and 12+48 = 60 <= 72.
  - All of these equal the kit's DERIVED line.
  - Mutants: mTileTall Standard gives 2x206 = 412 > 380 (red; Compact and Large override the height). mRailTall Standard gives 6x88 = 528 > 504-8-80 = 416 (red; Large overrides).
  - Items = 7 `class="rl-b` less 1 `rl-so` = 6 (`PanelShell.cs:64,74/78,82`).

## 4. BACKLOG points (quoted)
- **485: MET.** Closing words: "this item stays open until those pages keep no empty strip, or the product owner accepts it". Rule 1 and Y14 meet that. The fix shape's "the four pages measured on a render at each size" is NOT RUN (browser): the records line says so.
- **489: MET.** Closing words: "this item stays open until a cell fit-checks the launcher and the rail". PB11 does, and mTileTall and mRailTall red it. PB01 itself is unchanged, and the item does not ask that it change.
- **470: MET** on its second branch. Closing words: "this item stays open until both split on HTML white space or a cell pins single-space class attributes". P16 pins the only emitter's form and button classes (`PhoneSignInPage.cs:370-371`, `:288`). The script and the test model (`PhoneSignInPageTests.cs` `EnabledAfter`) still split on spaces only, by ruling (S4 Q4 a).
- **486: cause recorded, no code.** Closing words: "this item stays open until the cause is measured and the tile is a link when the app is on, or the off tile is shown to be right". The cause is now written at `LauncherPage.cs:54,150` (no job source wired; `ServerHost.cs:143`). PB03 pins the off tile. Whether that counts as "shown to be right" is the records seat's call; the kit says the tile stays off.
- **465: README half met.** "this item stays open until lines 39 and 51 say what is served and each 503 path is pinned by a cell". The lines now say what is served. The 503 cells after a matched pick (`OpenAsync`) are still open.
- **239: README half met.** Point (2), the folder README's address and column sentences, is fixed by T6 and T7. Points (3), (4) and (6), and the module README point (5), are not touched. They stay open with the item.

## Findings
- **Minor m1 (T5).** The phone side's `RenderNumber` is served on the sign-in callback, not at `PathPrefix` and the link (`PhoneLinkRoutes.cs:140,167`; `PanelSignIn.cs:346`). The sentence is incomplete, not false. It could gain "and the number page on the sign-in's callback" in a later README lane.
- **Minor m2 (T6).** The `(CommonPaths)` attribution is ambiguous: the shell's app and sign-out links are `PanelPaths` (`PanelShell.cs:64,82,102,116`), and the stylesheet link is a further address that the sentence does not cover (`PanelShell.cs:112`). The text is accurate where it is precise; it is a later README precision point.
- **Info i1.** The commit body's "fits ... the rail in each profile": at Compact PB11 asserts that the rail is hidden.
- **Info i2.** The host never draws the code button (`codeFallback: false`, `PanelPhoneSignIn.cs:639`). T4 is still true.
- **Info i3.** T2 and T3 lines are 129 and 142 columns, not reflowed (seat's note). `repo_rules` is clean at 1217 (RELAYED).
- **Info i4.** The Y12 doc comment was reworded with the Y12 edit.
- I found no Blocker and no Major. Added lines (201) and the commit message have non-ASCII 0. Seat-id and B-number regex: 0 (the control `_X445_` fires). Person names: 0.

## PR BODY

Panel: signed-out state pages keep no rail strip; launcher and rail fit pinned; texts current

What changed
- The four signed-out state pages (SessionExpired, AccessBlocked, BadgeUnknown, SecureSignOut) now write the plain frame `<div class="frame">`, as the sign-in hub's frame does. They no longer write `frame rl-on`, so they keep no empty 64/72 px strip for a rail they do not draw. The ten signed-in states are unchanged (`frame rl-on` and the rail).
- The launcher's Universal Print texts now give the real cause of the off tile: the host wires no job source yet, so its pick page answers only that the list is unavailable. There is no code change and the tile stays off.
- The Hub README now says what the host serves for the phone sign-in, printer side and phone side. The SharePoint README's path and column sentences now match the code. The module README's Forms bullet records the single-space class rule of the number match.

Cells (each a Theory over Compact, Standard, Large)
- Y14: a signed-out state writes the plain frame once, no `rl-on` and no rail. Each of the ten others writes `frame rl-on` once and the rail once. Y12 and Y11 were adjusted to the plain frame.
- PB11: the launcher's five tiles and the rail's items fit the frame in each profile, in px read from the one stylesheet. At Compact it checks that the rail is hidden.
- P16: on the number match, every class value of a form or button is single-spaced tokens. Inputs, other attributes and other elements are not pinned.

Red first and mutants (measured by the lane, relayed here)
- Before the change: Y14 x3 and Y12 red.
- Signed-out frame change undone: Y14 x3 and Y12 red.
- Launcher tile height 160px to 190px: PB11 Standard red.
- Rail item height 44px to 80px: PB11 Standard and PB06 red.
- A tab inside the number button's class: P16 x3, P15 x3, P08 and P11 x3 red.
- Each mutant was undone with a clean `git diff --quiet`.
- Totals: Panel.Tests 194 to 200, Panel.Hub.Tests 105 to 108 (+9). The local Release whole run was 6270 total, failed 0, with 0 warnings.

Hosted (relayed from the lane's hosted reader, run 48563799259, attempt 1)
- linux and windows: total 6270 each, failed 0, skipped 4 / 21, 0 warnings, guards clean (48 / 49 files).
- rules: 162 unit tests ran, floor 162, RULES clean (1217 files).
- secret-scan: success, planted controls fired.

NOT RUN
- Device and browser. The four signed-out pages and the launcher were not measured on a render.

Records
- Backlog 485 met, 489 met, 470 met (single-space classes pinned; the script still splits on spaces only).
- 486: cause recorded, the tile stays off.
- 465: README lines met; the 503 cells after a matched pick stay open.
- 239: the folder README's address and column sentences met; its other points stay open.

VERDICT B3018A: GO
