# VERDICT X432-A: reader B2990A (whole lane), G1 gate round 1

Reader: B2990A, in-session Opus (claude-opus-5-5) for Tuesday s533. Started `date` = Thu 10 Dec 2026 20:17:48 AEDT; findings settled 20:20:14 AEDT (clocks printed by `date`, not typed). Under review: `datasecau/OXPd_2`, branch `b2979a/x428-oxpd1-panel-playbook-restyle` at 98575609ccac8e340eb7e6f6c1068edbb103a0c5. Read-only. Nothing in `!CODING` was written, and nothing was sent to anyone.

## Read whole
The commission B2990. Kit B2986A with its `.measured` file. ANSWER-2 and ANSWER-3 of B2984A X431. ANSWER-1 of B2986A X432. B2984A X431 ANSWER-1 was also read whole, for context. The X432 STATUS. The full diff 748838db..98575609, file by file: all 15 src files and all 27 test files. The test files were read through their changed lines. PlaybookStyleTests.cs (new, 527 lines) was read by its cells and helpers. PanelFontCellTests.cs (new) was read whole. CLARIFICATIONS C-383 to C-385 (lines 4402-4430) were read for the owner's design words.

## Verified at source (MEASURED unless marked otherwise)
- **One parent.** `rev-list --parents -n1 98575609` gives 98575609 748838db. Remote refs by `gh api -X GET`: the branch is at 98575609 and main is at 748838db.
- **Owned paths.** 42 paths changed. Running `comm` against the sorted `owned_x428.txt` (44 lines) gives 0 paths outside it. Control: the 2 owned paths that were not changed (Panel/README.md and Server/README.md) are listed. Main's own commit (e0ef..748838db) touched 5 Oxpd1 Agents files and no Panel or Server-panel file.
- **Hosted run 48503244437, attempt 1.** All 4 check runs (linux, windows, rules, secret-scan) completed with success on head 98575609. The job log totals were read with `gh run view --log`:
  - linux: total 6229 (x2), succeeded 6225, skipped 4, failed 0, 0 Warning(s), 0 Error(s), GUARD clean 48 and 46.
  - windows: total 6229 (x2), succeeded 6208, skipped 21, failed 0, GUARD clean 49 and 47.
  - rules: Ran 162 tests, UNIT-TEST FLOOR ran 162 floor 162, RULES: clean (1216 files).
  - secret-scan: "no leaks found" x3.
  - These equal the STATUS claim of `--total 6229 --rules 1216`.
- **Code scanning.** Open alerts on ref `refs/heads/b2979a/x428-oxpd1-panel-playbook-restyle`: 0. Repo-wide: 0. Control: CodeQL analyses exist on refs/heads/main at 748838db (3 listed), so the endpoint works. No CodeQL analysis has run on the branch itself (see I3).
- **DesignSystem untouched.** I parsed the string constants of PanelStyle.cs at 748838db and at 98575609. DesignSystem, Shell, PhoneSignIn and Legacy are byte-equal. Only Playbook is new (8541 chars).
  - Playbook (PanelStyle.cs:395-500) uses 6 colours: #0075AD, #0D293C, #475569, #E5F3FA, #F1F5F9, #FFFFFF.
  - Font sizes are 14/16/18/20/24 px only, so none is below 14.
  - There is 0 `url(`, `@import` or `http`.
- **ANSWER-2.** The `.er` rules at PanelStyle.cs:494-495 are `padding: 10px 16px`, `p margin 0 0 6px`, `line-height 22px`. There is no launcher geometry change: the Compact offset was ruled a crop artefact (C-384).
- **ANSWER-3.**
  - The four width rules are present at PanelStyle.cs:480-483: 418/290 at Standard, 712/460 at Large.
  - PB01's GeometryFindings exempts `width` on exactly those four selectors (PlaybookStyleTests.cs:359).
  - The three cells are present: PB08 (:69) is the positive cell, PB09 (:79) checks that width elsewhere still fires, and PB10 (:89) checks that another property on the four still fires.
- **ANSWER-1 (X432).** PanelStyle.cs:396 now reads "(the playbook's design language)". Diffing the quarantined `PanelStyle.cs.before-a1` against 98575609 gives one line, 396c396. The commit message reads "agreed design system".
- **Tests not weakened.** Across the whole test diff, the only removed test method line is R06 in PanelRouteCellTests.cs. It was renamed and rewritten to pin the new Compact shell for the launcher and sign-out pages, and it still pins that the error page stays landed. 12 `[Fact]`/`[Theory]` attributes were added. Every other edit to an existing assertion follows the new markup: the frame becomes `frame rl-on`, the apps and sign-out link counts go 1 to 2 (the rail), the CSP gains `font-src 'self'`, and the class allow-list widens to DesignSystem plus Playbook.

## FUNCTION (restyle = look only?)
- **Forms, POST targets and hidden fields (MEASURED in the diff).**
  - The sign-out form keeps `method="post" action="/panel/sign-out"` and the hidden `key` (SignOutPage.cs:24-27). Only the button gains classes and moves to the footer.
  - No other form, input or button markup changed.
  - `PanelAssets.Script` is not in the diff, so panel.js is unchanged.
  - The phone pages m1-m4 are HTML byte-equal before and after (RELAYED from STATUS), and HubFrame.cs is not in the diff. So the number-match script and markup are untouched.
- **Routes (MEASURED, ServerHost.cs:252-253).**
  - There are 2 new GET routes, `/panel/assets/forma-{regular,bold}.ttf`. They return 404 unless `Suite:Panel:FontDirectory` is set, the file names are fixed constants, and HTTPS is required (PanelRoutes.cs:633-668). PB05b pins traversal and query attempts.
  - No existing route changed its checks. The launcher and sign-out now pass the device profile (PanelRoutes.cs:168, 572-573, 606, 619).
- **Text pinned by tests.** All existing strings are kept. 10 new strings were added (PanelStrings.cs; 34 -> 44 keys, pinned). The SignInAgain error still has no link (ErrorPage.cs).
- **Behaviour that did change, inside the commissioned scope:**
  - The launcher moved from the landed frame to the shell (v2), and its Sign out link moved to the header.
  - Every app page gains the rail's links.
  - The CSP gains `font-src 'self'` (PanelFrame.cs:39). It allows the page's own server only.

## Findings
### Blocker
None.

### Major
None.

### Minor
- **M1: the rail links apps that are switched off for this session.** DERIVED, not tested live.
  - Where: `src/Datasec.Suite.Panel/PanelShell.cs:61-79`. `Rail(string encodedApp)` takes no availability input, and the loop at :66 (`Enum.GetValues<PanelApp>()`) links every app that has a target.
  - The launcher marks an off app as a non-link `lt-off` tile (PanelRoutes.cs:162-165, LauncherPage.cs:91-98). But on every page inside an app, the rail still links that app's first page.
  - Tapping it gets 403 NotAllowed from the server (PanelRoutes.cs:194 for OneDrive, CommonRoutes.cs:93, SharePointRoutes.cs:552, TeamsRoutes.cs:279, MailflowRoutes.cs:213). So nothing is exposed, but it is a new link that leads to an error page.
  - Mailflow at Compact is not reachable this way, because `.p-c .rail { display: none; }` (PanelStyle.cs:477).
  - This also differs from the launcher-odoff PNG, where OneDrive is shown as off.
  - Suggested follow-up, not a blocker: pass the session's tiles into Rail and draw an off app as `rl-x`.

### Info
- **I1: the PNGs and PDF were not rendered from 98575609 itself, but are equivalent to it.**
  - The STATUS places the render at 18:45-18:53, from the pre-commit working tree (`render/tool-after` has a ProjectReference to `clone/src/Datasec.Suite.Panel`; `out/after` is dated 18:46). That was before the 18:55:50 ANSWER-1 edit, the commit and the rebase.
  - The only difference in Panel source is the PanelStyle.cs:396 doc comment (MEASURED diff of before-a1 vs 98575609, one line). Main's commit touches no Panel file.
  - The rendered `render/out/after/panel.css` (36513 B) is byte-equal to DesignSystem+Shell+PhoneSignIn+Playbook+Legacy as parsed from PanelStyle.cs at 98575609. MEASURED, EQUAL True; a control mutation of 418px to 419px is not found.
  - The PDF sha256 is b6648d89e4cb32c974ca1e3e117bb65ad4431d6131cdadea420d8eb130d2bf28 (MEASURED, equal to STATUS). So the pages the owner approved are the code at 98575609.
  - The renderer drives the Panel library, not the Server routes. The profile threading in PanelRoutes is covered by cells R06 and PanelAppRouteCellTests, not by the renders.
- **I2: the installed `gh` has no `--allow-escape-sequences` flag** ("unknown flag"). The log was read with `gh run view --log` redirected to a scratch file instead.
- **I3: CodeQL has not analysed the branch.** Its analyses are on main only. There are 0 open alerts on the branch ref and repo-wide. The first CodeQL pass over this code will be on the PR or on main after landing.
- **I4: the look, against the owner's words (C-383).** The landing page is app cards: icon tile, name, one-line description and uppercase tag, as in the 17:04:55 image. Every page inside an app has the cut-down left icon rail, with the current app marked. HP Forma sits behind one setting with the default off, so the printer font stays as C-281 rules; the 800x600 PNGs use the default font.
- **I5: small look points seen in the PNGs, inside the approved design.**
  - The sign-out question shows "Apps" as the header's app name, and Sign out appears three times: header, rail door and footer button (signout-ask-std).
  - The signed-out state pages carry `frame rl-on` with no rail (StatePage.cs:108-113; S4 Q1 ruling), so their content starts 64 px in.
  - There is a 40 px empty band under the frame at 800x600 (pre-existing, recorded in STATUS).
- **I6: the font file read is unbounded.** `PanelRoutes.cs:664 File.ReadAllBytesAsync` reads the whole file on every GET, with no size cap. The path comes from operator config only, the names are fixed, and the response is no-store.

## RENDER CHECK (13 PNGs viewed with the Read tool, `<L>/pdf/png/`, 44 files, all 800x600 at 18:52)
| PNG | Seen | Against CSS/markup at 98575609 |
|---|---|---|
| launcher-all-std | 3+2 card grid; UP card dashed "Not available on this printer yet"; header Sign out only; no rail | `.lts li` 240x160 with 16 px margin; `.lt-off` dashed; `.lt-home .hdr-l .hb` hidden (PanelStyle.cs:430-445): matches |
| launcher-odoff-std | OneDrive dashed/off, no description or tag | `.lt-off .lt-d,.lt-g display:none` (:440): matches |
| signout-ask-std | rail, card question, Cancel quiet at left, Sign out primary at right | SignOutPage.cs:22-28: matches |
| signout-done-std | "Sign in" header, card "You are signed out.", no link | HubFrame, SignOutPage.cs:38-41: matches |
| onedrive-browse-std | rail, OneDrive marked, rows, Next and Scan | rl-on-app (:486): matches |
| sharepoint-sites-std | rail, SharePoint marked, search, rows | matches |
| teams-list-std | rail, Teams marked | matches |
| mailflow-inbox-std | rail, Mailflow marked, New email | matches |
| mailflow-compose-std | two columns beside the rail, no inner scroll | col2a 418 / col2b 290 (:480-481): matches |
| up-held-std | rail, UP marked (span rl-x), checkboxes, Print selected | matches |
| error-signinagain-std | one card with blue top border, no link | `.er` (:494-496), ErrorPage.cs: matches |
| phone-match-std | three number buttons, Cancel | unchanged (byte-equal, RELAYED) |
| phone-waiting-std | QR and steps, Continue | unchanged |

The Compact (480x272) and Large shots are in the PDF, not in `png/`, and were not viewed (NOT tested). Their fit is RELAYED from the STATUS (OVERFLOW 0 and CNTOVER 0 on 66+4; seat re-measured).

## NOT tested
- I built and ran nothing locally (read-only). The hosted run is the build evidence.
- I did not render or measure any page myself. Fit and CSP results are RELAYED except the panel.css equality above.
- I did not tap a rail link on a live server for M1 (DERIVED from source).
- I did not view the PDF's Compact and Large pages.

## PR draft (plain; no seat ids or B-numbers)
**Title:** Panel: the playbook look, app cards on the landing page and a left icon rail inside every app

**Body:**
This restyles the printer panel pages (OXPd 1.x) to the playbook design language as one stylesheet layer over the design system. The design system's rules are unchanged.

- Landing page: one card per app with an icon, the app's name, a one-line description and a small tag. The whole card is the link. An app that is off, or not yet served, is shown as a dashed card that is not a link.
- Inside every app, at Standard and Large: a narrow left icon rail with Apps, the five apps (the current one marked) and Sign out. At Compact the header's Apps button stays and there is no rail.
- The sign-out question moves onto the shell, and the signed-out page onto the sign-in frame. The error page is one card on the landed frame and fits the Compact screen.
- Beside the rail, the Mailflow compose columns narrow by width only (418/290 at Standard, 712/460 at Large).
- HP Forma sits behind one setting, `Suite:Panel:FontDirectory`. Absent (the default) keeps the printer's own font and serves no font. Set to a folder, it adds two @font-face rules and serves the two files by fixed names. No font file is in the repository. The page policy gains `font-src 'self'`.
- No route, form field, POST target or script changed behaviour. The phone sign-in pages are byte-equal.

Tests: PlaybookStyleTests (PB01-PB04, PB06-PB10), PanelFontCellTests (PB05a, PB05b) and StatePageTests Y13 are new. Cells that pin the shell's bytes, the policy text, the class allow-list or link counts are updated for the rail and the layer. Hosted CI: linux and windows 6229 tests, 0 failed. Rules: 162 unit tests and 1216 files clean. Secret scan clean.

Known follow-up: the rail links every app, including one that is switched off for the session (the server answers 403 there). The landing page already shows such an app as off.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

VERDICT B2990A: GO
