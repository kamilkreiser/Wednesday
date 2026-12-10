# B2979 drafter report: OXPd 1.x panel restyle to the playbook design language (kit B2979A, seat X428)

Drafted Thu 2026-12-10, about 15:40 to 16:00 AEDT (`date`). Read only toward OXPd_2: BASE read from a GET tarball of main.

## BASE (MEASURED)
- main `e0ef74f4561409b0c2bf44f4c43baf40ab57bb83` (gh api GET, commit (#287), the X419 landing), as the commission expected. Open PRs 0; `heads/b2979` 0.
- Hosted at e0ef74f4 (ci run 48467084181, job logs by GET): linux total 6210 failed 0 skipped 4; windows total 6210 failed 0 skipped 21; `RULES: clean (1212 files)`.
- The local OXPd_2 working copy is on an old branch (`b1764/wp03-ci-skeleton`): all code reads below are from the tarball, not that copy.

## What Kam's photo shows (MEASURED from the code)
The landed launcher: `src/Datasec.Suite.Panel/LauncherPage.cs:72-91` (plain `<ul class="apps">` links and Sign out) inside `PanelFrame.cs:55-56` (`<body class="v1">` and an `h1`), styled only by the five `.v1` rules at `PanelStyle.cs:399-404`. Everything else served already draws through the design system's shell (`PanelShell.cs:37-77`) or the hub frame (`Hub/HubFrame.cs:19-45`).

## Second addition (Kam 15:48:51, folded in as kit D7)
Verbatim: "The initial apps landing page should give you the option of which app.  Once a person chooses the app, every subsequent page should have the cut down nav bar on the left (just like HPSM - poc)". The reference is his screenshot only (`fleet/state/kam_attachments_1210/new/f-58dd0a113aaf_...png`, viewed). HPSM-POC code was not read or cited. Both rulings are verbatim in the kit's WHY.
- The launcher is the app picker, with icons and no rail.
- Every shell page inside an app gets a left icon rail in `P/PanelShell.cs`, after the header line `:66-68`. Top to bottom: a menu button to the picker, the five app icons with the current one marked, and Sign out at the bottom. Icons only, no labels.
- **Can the M577 carry it?** DERIVED yes, UNMEASURED on the device. At 800 x 600 a 64 px rail fills the 504 px between the 56 px header and the 40 px native-bar reserve. Seven 44 px items with 8 px gaps take 364 px, which fits. Content keeps 736 px. The rail uses the same absolute px positioning the shell already uses, with no flex. Large uses a 72 px rail.
- **Fallback:** no rail at Compact (480 x 272), which keeps the header's Apps button as today.
- The menu button does not expand into labels: that would need a script change (panel.js is pinned to 802 bytes, F09) or flex. It returns to the picker.
- The shell is not told which apps are available. A rail link to an app switched off for the session answers NotAllowed, as a stale launcher link does today. This is LIMIT L7, and Q6 offers a smaller rail.
- The rail moves content 64 px right, so geometry is no longer fully frozen. One exception is allowed (`left` of `.ctx`, `.cnt` and `.ftr` under `rl-on`). A fit cell that goes red because of the narrower content is a STOP question.
- Census: the shell markup is pinned in 7 test files, 15 sites (MEASURED).

## Pages in scope (route -> renderer)
| Page | Route | Renderer | Change |
|---|---|---|---|
| Launcher (the "initial screen") | `GET /panel/apps`, `ServerHost.cs:219` -> `PanelRoutes.cs:145-169` | `LauncherPage.cs:53-92` | redrawn as icon tiles on the shell, at the device's profile |
| Sign-out question | `GET /panel/sign-out`, `ServerHost.cs:248` -> `PanelRoutes.cs:572` | `SignOutPage.cs:9-22` | onto the shell |
| Signed out | `POST /panel/sign-out` -> `PanelRoutes.cs:617` | `SignOutPage.cs:25-29` | onto the hub frame (no links) |
| Error page | `PanelRoutes.cs:847`, `:872` | `ErrorPage.cs:38-70` | stays fluid v1 (no session, no profile), wrapped in a styled card |
| OneDrive v2 (3), SharePoint (4), Teams (3), Mailflow (3), Universal Print (6), Common (`ServerHost.cs:245-247`), hub prompt (`PanelRoutes.cs:828-831`), printer phone sign-in | `ServerHost.cs:204-247` | unchanged renderers | restyled by the one stylesheet layer only |
Out: the phone's own pages (`Hub/PhoneLinkPage.cs`, approved 12-08), the unserved OneDrive v1 overloads, panel.js.

## Approach
A new cosmetic part `PanelStyle.Playbook`, between PhoneSignIn and Legacy in `PanelAssets.cs:49`. The approved `DesignSystem` constant is not touched: its bytes are pinned by `ShellFrameTests.cs:124-126`. Geometry is frozen for design-system classes (colour, border, radius, weight and spacing of letters only), so every per-app fit cell that reads sizes from `DesignSystem` stays true. The playbook's palette maps almost exactly onto the nine approved colours (navy, blue, ice, page, muted). Rounded white surfaces, a light top band, outlined header buttons, an eyebrow class, and icon tiles drawn in CSS.

## Panel LIMITS (each with its fallback)
- Gradients, shadows and transparency are refused by R03 (`PageRuleTests.cs:13`) and UNMEASURED on WebKit 534. The playbook's gradient banner and soft shadows are drawn flat.
- Nine colours only (`PageRuleTests.cs:12`). A tenth (for example the playbook's light line #DCE8F1) is Kam's to rule, because it reopens point B's checked colour pairs.
- Web font: the CSP has no `font-src` (`PanelFrame.cs:39`) and R03 refuses `url(`. Part F adds both behind a setting. Whether WebKit 534 loads a TTF is DERIVED yes but UNMEASURED.
- No images (`Panel/README.md:56`): icons are CSS-drawn. No HP or Microsoft marks, which also means no HP logo like the playbook's.
- Absolute positioning in px, no flex (`PanelStyle.cs:304`). Border-radius and `::before`/`::after`: DERIVED supported, UNMEASURED. The browser is WebKit 534 with ES5 only (C-336, MEASURED by X317).
- 800 x 600 for the M577, with its 40 px Home/Back reserve UNMEASURED. Smallest text 14 px, smallest target 44 px.
- Accessibility constraint: control borders keep a ratio of at least 3:1, so the playbook's very light borders are used only on surfaces that are not controls. Blue text goes only on white (#0075AD on ice is 4.47:1).

## PARALLEL SPLIT DECISION (Kam 15:41:06, "whichever flow is better / faster")
**ONE kit.** A split collides on shared files:
- Every restyle lane writes the one stylesheet: all parts live in `PanelStyle.cs` and are joined at `PanelAssets.cs:49`. The part order is pinned at `ShellFrameTests.cs:127-128` and `Hub.Tests/PhoneSignInPageTests.cs:459-461`.
- Per-app lanes would have nothing disjoint to change. The OneDrive, SharePoint, Teams, Mailflow, Universal Print and Common pages all render through `PanelShell.cs:37-77`, so they are restyled by the layer, not by their own files. No app renderer is edited.
- The rail lives in the one shell file (`PanelShell.cs:37-77`), which every app page renders through. It cannot be split per app.
- The launcher lane depends on the layer's new classes. A font lane would share `PanelRoutes.cs` (stylesheet route `:621` vs launcher `:168` / sign-out `:572`) and `ShellPageTests.cs` (CSP const `:9` vs launcher cells `:16-80`) with the main lane. Zero shared files is the partition rule.

Lane order: X428 alone in the heavy slot (Steps 1-4, 7). Its render step (5) is not a heavy build. If speed matters more than one review, Tuesday can strike Part F (Q1 c) and give it a follow-on kit after X428 lands.

## Size estimate (PREDICTED)
- Main part: the Playbook CSS layer (about 60 to 90 rules), the launcher rewrite with five CSS icons and three profiles, the left rail in the shell (about 30 rules plus markup), sign-out on the shell, the error card, 5 new cells, and a census of about 17 test files. About 600 to 900 lines.
- Part F: options key, 2 routes, the font CSS part, the CSP in 7 test files / 9 sites (MEASURED), 1 cell. About 150 to 250 lines.
- Seat time: about 5 to 6 h including renders and the PDF; about 4.5 h without Part F.
- Hosted total grows from 6210 by the cells added. RULES grows from 1212 by 1 (2 with Part F).

## Questions with defaults
- Q1 font: (a, default) printer font, HP Forma served and switchable by `Suite:Panel:FontDirectory`, off by default, with no font file committed; (b) HP Forma on by default; (c) Part F struck into its own kit.
- Q2 launcher: (a, default) same pass, icons only; (b) its own lane.
- Q3 icons: (a, default) CSS-drawn, no image; (b) PNG icons via a new asset route.
- Q4 sign-out and error: (a, default) in this pass (error stays fluid); (b) leave as landed.
- Q5 gate: (a, default) G1 with a render check, as X366; (b) G2.
- Q6 rail items: (a, default) the menu (to the picker), the five apps and Sign out; (b) the menu, the current app's first page and Sign out only.

## Needs Kam (none blocks the stamp)
- The screenshots and PDF this seat makes, to approve or amend. Tuesday sends them.
- HP Forma licence: whether the font may be served from our server to printers. Part F commits no font file and reads it from a configured folder. His 12-05 ruling (try it on the M577 at the next printer session) stands.
- The rail at Compact (none) and the unexpanding menu: his to amend on the renders.
- His C-143 answer 4 ("the feedback's colour set replaces the playbook colours") is honoured: the playbook's layout and shapes, in the approved nine colours. A tenth colour or a gradient would be his card.

## FOR RECORDS
- BACKLOG 280's restyle of the landed pages would be closed by X428.
- `Panel/README.md:75` ("no page has been shown on a printer") is now false: Kam's 15:33:46 photo.
- The README's opening says no Common page is served, but `ServerHost.cs:245-247` maps them.

## Outputs
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2979A_SEAT-X428_oxpd1-panel-restyle-playbook.md` (27237 B, with D7). Sidecar `.measured`: 30 claims, 30 measured.
- stamp_check: rc 0 in launch mode, and rc 0 in STAMP mode with `STAMP_CHECK_REPO` = the e0ef74f4 tarball. The read list is 147605 B of the 153600 cap (`P/README.md` was dropped from it to make room); ranged files count whole.

DRAFTER B2979: DONE
