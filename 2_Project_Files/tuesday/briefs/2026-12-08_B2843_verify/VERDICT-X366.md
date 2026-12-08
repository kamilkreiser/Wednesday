# VERDICT B2843-X366: G2 code + visual gate, round 1, OXPd PR 242 head 669418d2

Security: no security-shaped finding (see Q3).

Gate read-only. Clock of the main reads: 23:44:13 to 23:47:07 AEDT 2026-12-08. No build, test, fetch, checkout or push. One file written, this one. Nothing sent to anyone.

## MEASURED STATE (GitHub GET, 23:44:13; GH_CONFIG_DIR as commissioned)
- main = 36cfa7e3cb2cbde91e35959dae5dc8c9e288d62f (unmoved since the commission). Branch b2814/x354-phone-link-screens = 669418d2262f15533213521d3d9ef21f04b18f2d. PR 242 open, head 669418d2, merged=false.
- compare main...669418d2: ahead 3, behind 0, 11 files with exactly the commission's +/- counts (HubPaths +15 -4, HubStrings +64, PhoneLinkPage A +183, PhoneSignInPage +173 -3, Hub README +41 -7, PanelAssets +6 -4, PanelStyle +94 -3, Panel README +5 -3, HubPageTests +6 -5, PhoneLinkPageTests A +243, PhoneSignInPageTests +336 -2).
- STATUS last line: `READY B2829A-X366: 669418d2262f15533213521d3d9ef21f04b18f2d` (expected; met). The seat's clone HEAD = 669418d2, origin/main = 36cfa7e3 (git rev-parse only).
- Check runs on 669418d2 (filter=all): total 12, all completed success; two ci suites (push 129923197973, pull_request 129923226240), each linux, windows, rules, secret-scan; plus CodeQL and Analyze python/actions/csharp.

## FOUND
1. MINOR, visual (phone link page, 390x844; instrument: Read of the PNGs; cmp). AFTER `render/after/png/m1-link.png` vs the approved drawing `fleet/state/s484/d2823/png/m1-link.png`: the printer badge AND everything below it (label, name, location, warning panel) sit about 16 px higher than drawn (eyeballed: "Printer:" near y 207 vs 222; panel top near 322 vs 338); the button at the foot is in place. The seat's STATUS (Step 5 (1)) says "the rest of each page is pixel-equal"; that is not so for m1-link (its own diff says rows 115-419). Cause DERIVED: in the mock the svg's `margin: 16px auto 0` collapses through the badge and pushes it down (the icon draws at the top of the disc); the build has no svg (C3), so no collapse. The build's spacing is arguably what DESIGN P4 meant, but it is not the drawing. Owner-visible, not a defect: Tuesday may accept as ruled by C3 or ask for a 16 px top margin on `.ph-badge` in PhoneLinkPage-only rule.
2. MINOR, visual (phone ended / not-finished pages, 390x844). The drawing (`m2-ended.png`, `m4-notfinished.png`) shows an exclamation mark in the grey disc; the build draws a CLOCK (`PanelStyle.cs` `.ph-badge-w::before/::after`, `PanelStyle.cs:378-379`; render `after/png/m2-ended.png`). Kit C3 required CSS-only badges but did not choose the glyph; the seat changed it. The printer badge on the link page is also a coarser shape (two overlapping rounded boxes, reads as a plus/printer) than the drawn printer icon. Layout, size, colours and position of both discs equal the drawing. Owner decision whether the clock stands.
3. MINOR, README (Q5). `src/Datasec.Suite.Panel/Hub/README.md:13-14` still says every page renders in the hub frame and "none uses the landed `.v1` frame"; the phone pages (`PhoneLinkPage`) render in the plain frame with `<body class="v1 ph">` (README:50 and :56 say so, contradicting :13-14). `README.md:33` still says "Its three ends (cancelled, expired, did not work)" for the page's ends; there are four (`PhoneSignInEnd.Mismatch`, `PhoneSignInPage.cs:231`), described at README:44. Both lines predate this round's commit (unchanged context) but are in the PR's diff scope vs main.
4. INFO, behaviour. `HubStrings.cs:263` "The code works for 5 minutes." is a fixed text, not drawn from `PhoneSignInPage.WaitLife` (:137) nor from the link's own life (`PhoneLinkWaitView.ExpiresAt`); no cell ties them. True today by coincidence of values.
5. INFO, already recorded by the seat (Open / README Limits :100-103). The link QR's 45 modules (hence 2/6/7 px a module at 90/270/315) hold only for a 30-character host; P12 (`PhoneSignInPageTests.cs:513`) pins a 30-character fixture host, so it does not test the production host. The real host's length decides whether Compact is a whole number of pixels a module. Device read of the 90 px code UNMEASURED.
6. INFO. `RenderMatch` (`PhoneSignInPage.cs:277-287`) has no script, refresh or return line: the match page stays until the panel's own inactivity timer. Branch behaviour from 29b3bcbf, outside this round's markup/CSS scope; noted for the route round.

No Blocker, no Major.

## ANSWERS
Q1 Screens vs the approved drawing (`fleet/state/s484/d2823/png`, mtime 19:56 on 2026-12-08, before the 20:11 ruling).
- All 12 printer renders (p1-waiting std/cmp/lrg and fallback std/cmp/lrg, p2-match std/cmp/lrg, p3-mismatch std/cmp/lrg) and m3-number are BYTE-EQUAL to the drawing PNGs (`cmp`, 13 of 13; MEASURED by this gate). Viewed: p2-match-std (blue 3 px outline, blue number, white showing through, three boxes centred with even gaps, grey Cancel), p1-waiting-cmp (whole QR inside the 480x272 content area beside its steps), p4-expired-std (no drawing exists; same frame as p3: red "!" mark, heading, line, centred).
- The rendered HTML vs the drawing's HTML (`diff`): printer pages differ only by the frame's script tag / return line and the dropped `alt=""` (C3); phone pages only by the dropped svg (C3) and a dropped line feed between blocks.
- Product CSS vs `redesign.css` (parsed out of `PanelStyle.cs:310-395`, `diff`): equal except C2 (`.ps-num` `background: none` for `transparent`, `.ph-num` no background) and C3 (`.ph-badge` pseudo-element drawing replaces `.ph-badge svg`). Placement between Shell and Legacy (`PanelAssets.cs:38`) per C1, not DESIGN G1's "after Legacy": a ruled correction.
- Differences: FOUND 1 and 2 (m1-link, m2/m4 badges). Number-match box per Kam 19:51: matches.
Q2 Behaviour after the merge.
- 5-minute QR time-out: `PhoneSignInPage.cs:137` `WaitLife = TimeSpan.FromMinutes(5)`, :143 `PollMargin` 15 s, :149 `MaxPolls` from them, :160-183 the script (past the last poll it goes to `HubPaths.Prompt`); `RenderLinkWaiting` (:247-:267) writes the same script before the end and the 5 s refresh at or after (:262-:265).
- 10-second return: `PhoneSignInPage.cs:195` `ReturnLine` (`content="10;url=/panel/hub/sign-in"`), :361 `Returning`, :236 `RenderEnded` returns through it for all four ends. Rendered `after/html/p3-mismatch-lrg.html` carries the line. Cells T03 (:211, count 12 per ANSWER-1) and P09 (:423, ReturnLine once) hold it.
Q3 Security.
- New emitted values: `PhoneLinkPage` writes the printer's display name and location (`PhoneLinkPage.cs:115`, :117, :137), each through `PanelHtml.Text`; the number (int, invariant). `RenderLinkWaiting` writes no address, no link, no code as text: the QR is the fixed path `HubPaths.PhoneQr` (cell P06 asserts 0 `https:` and 0 `microsoft`). The link page's CSP adds only the authorize origin built from `IdnHost` + port after the https/no-userinfo check (`PhoneLinkPage.cs` constructor). Every new HubStrings text is fixed ASCII and encoded where written. L03 pins the encoding of `<b>&"'` and a non-ASCII location.
- `RenderEnded` for the live typed-code flow (`src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs:499` Refused, :531-539 Declined/Expired/Refused): the heading mapping is unchanged (`PhoneSignInPage.cs:228-230`) and the texts unchanged (`HubStrings.cs:257-259`: "Sign-in was cancelled", "The code has expired", "Sign-in did not work"); the server never maps to Mismatch. Only the markup changed (white stage, "!" mark). Server cells assert words (seat: `PanelPhoneSignInCellTests.cs`), green on both hosted runs.
Q4 Can each new cell fail (product line whose change reds it; logic read, the seat's run log `logs/mutants.out` read).
- P10 (:440): `PanelAssets.cs:38` order/presence (mPartGone) and any non-ps/ph selector in `PanelStyle.cs:310-395` or any ps/ph selector in another part (mScopeLeak).
- P11 (:470): `PanelStyle.cs:316` `.ps-num` border/background/colour/sizes (mFilled), :312 `.ps` text-align (mOffCentre), the per-profile `.p-c`/`.p-l .ps-num` rules, and the markup at `PhoneSignInPage.cs:280-285`.
- P12 (:513): `PanelStyle.cs:338-341` QR sizes (mQrOdd) and the markup at `PhoneSignInPage.cs:250-256`; its module assertion depends on the fixture host (FOUND 5).
- P13 (:551): a ps/ph token on `RenderWaiting` (`PhoneSignInPage.cs:201-220`) or the error/sign-out/launcher pages (mClassOnWaiting), or a lost token on any of the seven.
- L06 (`PhoneLinkPageTests.cs:162`): `PhoneLinkPage.cs:169-170` body ReplaceOnce (mBodyPlain) and the markup at :118, :158.
- Log: `MUTANTS: 7 of 7 MATCH, 7 of 7 undone equal`, each red exactly the expected cell; `scratch/mutants_x366.json` sha256 98b84a3b... = STATUS. By the code's logic each mutant breaks the declaration or token its cell asserts: agree.
Q5 READMEs. Panel README (+5 -3): matches the code (four parts, PhoneSignIn before Legacy, ps/ph classes only on the seven screens, nine colours: the part uses only 0075AD, 0D293C, 475569, B42318, E5F3FA, F1F5F9, FFFFFF, all on `PageRuleTests.NineColours`). Hub README: new bullets match the code; FOUND 3 for two stale lines.
Q6 Repository text. Added lines (1177) and the three commit messages: grep for B-numbers, seat ids, names, `@` addresses, `datasec-rd`, `ghp_`, `.com.au`: 0 (control line fires). Hosts in tests are `example.test` / `login.microsoftonline.com` with a zero tenant GUID; names synthetic ("Lab printer 3"). Non-ASCII bytes in the 11 files at HEAD: 0 each (control `\xc3\xbc` counts 1). Secret-scan jobs: `no leaks found` x3 in each run.
Q7 Hosted proof (job logs by GET, `--allow-escape-sequences`, 23:46): both ci runs (push 48059788090, pull_request 48059798247) head_sha 669418d2, completed success. Each: linux `total: 5878` x2, `failed: 0`, `skipped: 4`, GUARD 48 / 46 oxpd1; windows `total: 5878` x2, `failed: 0`, `skipped: 21`, GUARD 49 / 47 oxpd1; rules `Ran 162 tests`, `RULES: clean (1171 files)`. Equal to STATUS (5878, 1171) and to ANSWER-0 5858 + 20.

## TESTED
- GitHub state, compare, check runs, run conclusions and job-log totals by GET.
- The whole diff (src 777 lines, tests 670 lines) read; PhoneSignInPage.cs at HEAD lines 100-381 read.
- Product CSS vs the approved CSS by parse and diff; product markup vs drawing markup by diff of the seat's rendered HTML.
- Render vs drawing: cmp of 16 PNG pairs (13 byte-equal); viewed m1-link, m2-ended (drawing and AFTER), p2-match-std, p1-waiting-cmp, p4-expired-std, PDF page 17.
- PDF: sha256 = STATUS, 20 pages, page 1 F1-F3 closed with pages, internal-name grep 0.
- Non-ASCII, names, secrets in added lines and messages.

## NOT TESTED
- No build, test or render run by this gate (read-only); renders are the seat's, taken as produced by the product code (their HTML matches the code's literal markup).
- Computed-style numbers (gaps, OVERFLOW, CSP 0 violations, qrread) not re-measured: RELAYED from `render/after/measure.txt`, `qrread.out`, `checks.out`; the byte-equal printer PNGs make them follow from the drawing's own measurements.
- Pixel offset in FOUND 1 is read by eye, not by a pixel tool (no PIL here).
- Any device or phone; CodeQL findings beyond the check-run conclusion; the R5 hash half.

## HOW
`gh api -X GET` (branches, compare, pulls/242, check-runs filter=all, runs, jobs, job logs); `git -C <clone> rev-parse / diff / show / log` (read-only); `cmp`, `diff`, `shasum`, `pdfinfo`, `pdftotext`; the Read tool on PNGs and PDF page 17; a Python parse of the C# string literals of `PanelStyle.PhoneSignIn`.

GATE B2843-X366: GO WITH FINDINGS
