# VERDICT B2851-X375: G2 code + visual gate, round 1, branch b2846a/x375-phone-badges-as-drawn head 1d5858e8

Security: no security-shaped finding (see Q3).

Gate read-only. Clock of the reads: 01:04:11 to 01:06:21 AEDT 2026-12-09. No build, test, fetch, checkout or push. One file written, this one (plus zoom crops of the PNGs in the session scratchpad, outside the repo and the project). Nothing sent to anyone.

## MEASURED STATE (GitHub GET; GH_CONFIG_DIR as commissioned)
- STATUS last line: `READY B2846A-X375: 1d5858e8008a78d252cff699fc08c6f4cd7e8700` (met).
- main = f4748798bb7469021b6969dfa797423659e2cc2c at 01:04:11 and again at 01:06:01 (unmoved). Branch = 1d5858e8008a78d252cff699fc08c6f4cd7e8700 both times.
- compare f4748798...1d5858e8: status ahead, ahead 1, behind 0, merge base f4748798; exactly the four files with the commission's counts (PhoneLinkPage.cs +1 -1, Hub/README.md +7 -3, PanelStyle.cs +8 -7, PhoneLinkPageTests.cs +59 -1), each modified.
- Clone (`git -C <clone>`, read-only): HEAD 1d5858e8, one parent f4748798, author kamil.kreiser@datasec.com.au (the configured identity); working tree clean.

## FOUND
1. MINOR, visual (m2-ended and m4-notfinished, 390x844; instrument: Read of the PNGs and of 8x zoom crops made with `sips` from `<mocks>/m2-ended.png`, `render/after/png/m2-ended.png`, `m4-notfinished.png`). The ring and disc match the drawing; the "!" does not quite: the build's bar is heavier (3.8 px wide, `PanelStyle.cs:380` `width: 3.8px`) than the drawing's (about 2.5 px stroke, rounded both ends), and because `border-radius: 1.9px` rounds the one box, the bar's bottom and the dot's top are square, so the dot reads as a half-round block rather than a round dot. It still reads as "!" at 1x, and it is inside the 208 px / rows 334-367 budget the kit accepted (Q2 a). The PDF (page 1) and STATUS call every remaining pixel "anti-aliased edges"; for the ended badge part of it is this shape difference. The FROZEN CSS is the kit's (Tuesday's), not the seat's choice; owner-visible only on close look. Tuesday may accept or ask for a two-element mark in a later round.
2. INFO, test design. L07 and L08 (`PhoneLinkPageTests.cs:231-263`) pin the CSS rules as exact whole-line strings: they red on any edit to those eight lines (so every mutant MATCHes), but they measure no layout. The layout proof is the seat's render/proof (Q1), not a cell. Acceptable for a frozen drawing; noted so a later restyle knows these cells are change-detectors.
3. INFO, README wording. `Hub/README.md:13-15` "in the design system's markup, but the phone's pages (`PhoneLinkPage`, below): they render in the landed `.v1` frame" is awkward grammar but correct in fact (only `PhoneLinkPage.cs:168` calls `PanelFrame.Render` in Hub/).

No Blocker, no Major.

## ANSWERS
Q1 Screens vs the approved drawing (`fleet/state/s484/d2823/png`).
- Looked at myself: drawing vs AFTER m1-link (full and 8x crop of the badge), w320_m1-link AFTER, m2-ended and m4-notfinished (full and 8x crops), PDF pages 1-5.
- Link page: badge, "Printer:", name, location, warning panel and button sit where drawn (by eye full-page; by `proof.txt` bands AFTER offset 0 on every text band, 216/242/287/358 = drawing). The printer is now paper, body, tray and light, matching the drawn icon's shapes; at 8x the tray sits about 1 px wider/left and the body stroke is a touch thinner: anti-alias class, accepted (Q2 a).
- Small phone 320x568: badge and text bands as drawn (bands AFTER 0 except the badge band +1).
- Ended / not-finished: the ring with "!" replaces the clock; disc, heading and line in place. FOUND 1 on the mark's shape.
- Renders are of HEAD: `render/after/html/panel.css` `.ph-badge*`/`.ph-pr*` lines `diff`-equal to `PanelStyle.cs:373-380` at 1d5858e8 (8 lines, unescaped); AFTER m1-link.html holds `ph-pr` 1, BEFORE 0.
- `proof.py` read whole: it CAN fail. (1) fails on any printer screen or m3-number above 0 px, or a phone screen above 400 px or with diff rows outside the badge rows, or an unreadable / size-mismatched pxdiff; the BEFORE numbers it prints (16574, 489, 489, 26540) would fail the same test. (2) fails on any non-badge band offset or a band-count change. (3) compares the disc top to the drawing's. (4) requires 20 pages, 0 violations, control >= 1. (5) requires byte-equal HTML and a DIFFER control. Limits: pxdiff ignores channel differences up to 24; (2) excludes the badge band by design, so the badge's own shape is judged only by the 400 px budget (which is why FOUND 1 passes it). `pxdiff.swift` and `bands.swift` read: they do what proof.py says.
- PDF `<lane>/pdf/phone-badges-as-drawn.pdf` sha256 92f71378e9a7b36c34d1101309940dd36c8d8747b3ae235ed3b090b287a63d12 = STATUS; 274982 bytes = STATUS; 5 pages viewed.
Q2 CSS reach.
- `git grep ph-badge|ph-pr` at 1d5858e8 over the repo: product users are only `Hub/PhoneLinkPage.cs:118` (link page) and `:158` (`Ended`, used by `RenderEnded` :128 and `RenderNotFinished` :147). `PanelStyle.cs:373-380` is the only CSS; no other part (DesignSystem, Shell, Legacy) names these classes. The rules ship in the one shared stylesheet (`PanelAssets.cs:38`) to every page, but no other page carries the classes, so no other screen can shift. m3-number has no badge (`RenderNumber` :131-142) and renders 0 px vs the drawing; the 12 printer screens 0 px; o-error/sign-out/launcher HTML byte-equal (proof (5)).
- Cascade read: `.ph-badge-w` (:378) and `.ph-badge-w::before` (:379) follow `.ph-badge`/`::before` (:373-374) at equal specificity, so the ended badge's margin 0 and full ring border (the `border` shorthand resets the bottom width set to 0 at :374) win; `.ph-badge-w::after` declares its own `content`/`position` since the old shared `::after` rule is gone. Renders confirm.
Q3 Behaviour and security.
- The only markup change is the fixed literal `<span class=\"ph-pr\"></span>` at `PhoneLinkPage.cs:118`; no string, path, code, token, address, policy or encoding call changed (diff read whole; `PanelHtml.Text` calls :114-:121 unchanged; CSP `ReplaceOnce` :122 unchanged). `PhoneSignInPage.cs`, `HubStrings.cs`, `HubPaths.cs`: `git diff --stat` empty.
- 5-minute QR time-out untouched: `PhoneSignInPage.cs:137` `WaitLife = TimeSpan.FromMinutes(5)`, :143 `PollMargin = TimeSpan.FromSeconds(15)`. 10-second return untouched: `PhoneSignInPage.cs:195` `ReturnLine` (`content="10;url=" + HubPaths.Prompt`), :361 `Returning`.
Q4 Can each cell fail (product line; logs read `logs/mt-*.log`).
- L06 (`PhoneLinkPageTests.cs:195-200` literal): reds on `PhoneLinkPage.cs:118` (mSpanGone: `Assert.Equal() Failure ... Expected 1 Actual 0`).
- L07 (:231-247): reds on `PanelStyle.cs:373` margin (mBadgeUp) and on `PhoneLinkPage.cs:118` (mSpanGone); also on any edit to :374-377 (whole-line pin), and on `ph-pr` appearing on the number/ended pages.
- L08 (:254-263): reds on `PanelStyle.cs:380` (mClockBack) and :378 (mWLow); also on :379.
- Log: `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`; each red is an `Assert.Equal` failure, `Errors: 0`, no time-out or load error. `scratch/mutants_x375.json` sha256 a672c6f5... = STATUS.
Q5 README. `Hub/README.md:13-15` (the `.v1` frame line) true: only PhoneLinkPage uses `PanelFrame.Render` in Hub/. `:34` "four ends (Declined, Expired, Refused, Mismatch)" = `PhoneSignInEnd` at `PhoneSignInPage.cs:35-47`. `:60-63` the two badges: link page printer on a pale blue disc, 16 px top margin, `ph-badge` holding one empty span `ph-pr`; ended/not-finished "!" in a grey ring, `ph-badge ph-badge-w`: matches the code. FOUND 3 (wording only).
Q6 Existing tests. The one removed test line is L06's expected link literal (`<div class="ph-badge"></div><p class="ph-lbl">`), replaced by the same literal with the span: same assertion, same `Count == 1`. Added: two `[Fact]`s (L07, L08) and two rule arrays. No `Skip`, no removed `[Fact]`, no assertion weakened. Local Hub 96 -> 98 Failed 0 (STATUS, RELAYED); hosted 5902 -> 5904 (below).
Q7 Hosted proof (GET, job logs with `--allow-escape-sequences`; plain GET refused for escape sequences). Check runs on 1d5858e8: 4, all completed success (linux, windows, rules, secret-scan), push run 48075060483 attempt 1, head_sha 1d5858e8, conclusion success. linux job 147507736756: `total: 5904` x2, `succeeded: 5900`, `skipped: 4`, `failed: 0`, `0 Warning(s)`, `0 Error(s)`, GUARD clean 48 and 46 oxpd1. windows job 147507737299: `total: 5904` x2, `succeeded: 5883`, `skipped: 21`, `failed: 0`, GUARD 49 and 47 oxpd1. rules job: `Ran 162 tests` OK, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1172 files)`. secret-scan: planted control `leaks found: 1`, `no leaks found` x2 on the scans. All equal STATUS (5904 = S2 5902 + 2; 1172). No pull_request run (no PR open), as the commission says.
Q8 Repository text. Added diff lines and the commit message: grep `B[0-9]{4}|X[0-9]{3}|seat|tuesday|kam|kreiser|@|ghp_|.com.au|datasec-rd` (-i): 0 each (control line `B2846 x375` counts 1). Non-ASCII in the whole diff 0 and in the message 0 (control `\xc3\xbc` counts 1). Test fixture values synthetic ("Lab printer 3", zero tenant GUID). No secret.

## TESTED
- GitHub: branches, compare, check runs, run, four job logs by GET.
- Diff read whole; PhoneLinkPage.cs 100-180, PhoneSignInPage.cs 33-52 and the time-out/return lines, README 10-63 at HEAD.
- proof.txt, proof.py, pxdiff.swift, bands.swift read whole; mutants.out, mt-*.log, mutants json read.
- Renders viewed with the Read tool (drawing and AFTER, plus 8x crops); PDF 5 pages viewed; PDF sha256 and bytes checked; served CSS of the AFTER renders diffed against HEAD.
- Non-ASCII, names, secrets on added lines and message.

## NOT TESTED
- No build, test or render run by this gate; pixel counts, bands, CSP and byte-equality RELAYED from the seat's proof (tools read, logic checked, not re-executed). The offsets in FOUND 1 are by eye on zoom crops, not a pixel tool.
- Any real phone browser (seat NOT RUN as well); CodeQL (no CodeQL run on this push-only head).

## HOW
`gh api -X GET` (branches, compare, commits/<sha>/check-runs?filter=all, actions/runs/48075060483, actions/jobs/<id>/logs --allow-escape-sequences); `git -C <clone> rev-parse / status / log / show / diff / grep` (read-only); `shasum`, `grep`, `diff`, `sips` (crops into the scratchpad); the Read tool on PNGs and PDF pages 1-5.

GATE B2851-X375: GO WITH FINDINGS