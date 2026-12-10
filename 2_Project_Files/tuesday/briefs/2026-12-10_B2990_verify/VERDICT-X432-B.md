# VERDICT X432 (B2990B, adversarial reader): OXPd 1.x panel playbook restyle

Written Thu 10 Dec 2026, 20:17:49 to 20:20:51 AEDT (printed with `date`). Under review: `datasecau/OXPd_2` branch `b2979a/x428-oxpd1-panel-playbook-restyle` at `98575609ccac8e340eb7e6f6c1068edbb103a0c5`. All file:line references are at 98575609.

## Source checks (MEASURED)
- The branch head on GitHub is 98575609 (gh api branches). The commit has one parent, 748838db (`git log -1 --format='%H %P'`).
- 42 changed paths. Every one is in `gate/owned_x428.txt` (44 lines): `grep -vxFf` printed nothing.
- Hosted run 48503244437 (push, headSha 98575609). Jobs linux, windows, rules and secret-scan all succeeded. From the job logs: linux `total: 6229`, failed 0, succeeded 6225, skipped 4. windows `total: 6229`, failed 0, succeeded 6208, skipped 21. rules `RULES: clean (1216 files)`. This matches the STATUS claim of 6229 and 1216.
- Open code-scanning alerts on the branch ref: 0.
- The brief's `gh run view --log --allow-escape-sequences` fails with "unknown flag" on this gh. Plain `--log` worked.

## Blocker
None.

## Major
None.

## Minor
1. **Signed-out state pages are shifted right with nothing beside them.** `src/Datasec.Suite.Panel/States/StatePage.cs:108` always writes `frame rl-on`, but the rail is written only when the state is not signed out (lines 109-112). The rule at `src/Datasec.Suite.Panel/PanelStyle.cs:478` (`.p-s .rl-on .ctx, .cnt, .ftr { left: 64px }`, and 72px at Large on the next line) still moves the content and the footer. On the four signed-out states (SessionExpired, AccessBlocked, BadgeUnknown, SecureSignOut) that leaves an empty 64/72px strip at the left.
   - This is look only: nothing overflows and every control keeps working.
   - MEASURED: I rendered a page in headless Chrome at 800x600 with the shipped stylesheet (`render/files/afterF/panel.css`) and StatePage's signed-out markup. The screenshot shows the strip.
   - Fix: write `rl-on` only when the rail is written.
   - None of the 44 PNGs Kam approved is a state page, so he has not seen this.
2. **The fit check PB01 does not look at the launcher or the rail.** `GeometryFindings` (`tests/Datasec.Suite.Panel.Tests/PlaybookStyleTests.cs:369`) skips any selector that names a class from outside the design system. So `.lts li` (width and height), `.lt-*`, `.rail`, `.rl-b`, `.er` and `.lt-home .hdr-l .hb { display:none }` (PanelStyle.cs:457) are never checked for geometry. PB03 checks the launcher's markup but not its fit. Only PB06 bounds the rail's height (7 items in 504px).
   - MEASURED, today's geometry fits. Launcher at Compact 480x272, with the route's real tiles (Mailflow and Universal Print both off): `.cnt` runs from y 92 to 216, the tiles from 98 to 210, and the "Universal Print / Not available on this printer yet" text ends at 189, inside its 112px tile. Same result with the HP Forma font and without it. Screenshot checked.
   - Standard and Large launcher (DERIVED): 776 of 800 and 1234 of 1280 wide; 352 of 380 and 528 of 556 tall.
   - Content beside the rail (seat's measure log `render/u5-defects-after.txt`, which I read): content 736 and 1208 wide with scrollWidth equal to clientWidth.
   - The risk is a future change that breaks the fit without PB01 noticing. Suggest a launcher fit assertion.
   - The widening is exactly the four `.col2a`/`.col2b` selectors and width only (PlaybookStyleTests.cs:359). PB09 and PB10 check that other selectors and other properties still fire.

## Info (each try, with how)
- **(a) Behaviour, MEASURED by reading the whole src diff:**
  - The script `PanelAssets.Script` (src/Datasec.Suite.Panel/PanelAssets.cs:18) is unchanged; only a doc comment and the Stylesheet line changed.
  - `src/Datasec.Suite.Panel/Hub/` and `src/Datasec.Suite.Server/Oxpd1/` have no changes (empty diff --stat). So the phone sign-in, number-match and form-disable code paths are byte-identical, and the 12-10 number-match fix holds at source.
  - The playbook CSS touches no `.ph`, `.ps-num` or `[disabled]` selector.
  - The sign-out question keeps one POST form to /panel/sign-out with the hidden `key` (SignOutPage.cs:25) and a submit button, now in the footer. PB04 and S04 pin it whole.
  - Launcher links and their targets are unchanged (LauncherPage.cs:87). Universal Print is still never a link.
  - The routes take the profile before the session ends (PanelRoutes.cs:572 and :606).
  - `MessageDialog` now accepts a plain or a rail frame opening, exactly one. Y13 tests that. No src caller in this repo uses it.
  - NOT tested: a live printer or a browser click-through.
- **(b) External resources and CSP, MEASURED:**
  - The CSP change is `font-src 'self'` only (PanelFrame.cs:39). No new inline script and no `<img>`.
  - The font URLs are the two same-origin paths `/panel/assets/forma-*.ttf`. PB07 fires on any other URL, and `url(` is absent from the base stylesheet.
  - The font files are served only when `Suite:Panel:FontDirectory` is set (PanelRoutes.cs:629). The handler refuses HTTP, uses constant file names (no path from the request), sends no-store, and answers 404 when unset (around :655-664).
  - Nothing loads from the internet.
  - Note: the two font routes need no session and read the whole file each time with no size cap (:664). Low risk, but it means HP's licensed font is served to anyone who can reach the host. Licensing call for Kam.
- **(c) Encoding, MEASURED:**
  - The new texts are 10 constants from PanelStrings, encoded through PanelHtml.Text (LauncherPage.cs:87-89).
  - The rail uses the encoded app name only to compare against (PanelShell.cs:69); it never writes it.
  - No user text is newly rendered.
- **(d) Overflow:** see Minor 2. No overflow found at 800x600, 480x272 or 1280x800.
- **(e) Tests, MEASURED by reading the whole diff of the 39 changed test files plus the two new ones:**
  - No `[Fact]` or `[Theory]` was deleted.
  - Each edit follows the intended markup and keeps an exact pin: one `frame rl-on`, apps and sign-out link counts 1 to 2 for the rail's copies, CSP strings with `font-src`, and the class-defined checks widened to DesignSystem + Playbook.
  - R06 is renamed and inverted on purpose: the Compact launcher and the sign-out question are now on the shell, and the error page stays landed, which is still asserted.
  - Nothing was loosened to `Contains` where an exact pin existed, apart from S04, which still pins the whole form text.
- **PNGs:** all 44 in `pdf/png/` are `-std` (800x600). Compact and Large were never in the approved PDF. Whether they were rendered from 98575609 is B2990A's check.

VERDICT B2990B: GO
