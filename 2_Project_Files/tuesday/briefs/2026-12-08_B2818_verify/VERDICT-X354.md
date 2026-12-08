# VERDICT B2818 on seat X354 (kit B2814, lane L2: the phone sign-in by link screens), G1 round 1 of 2

Head `29b3bcbfc61472349101ca2e432b9a002b959829` on `b2814/x354-phone-link-screens`, parent `09642cbb70b1854c6f9aeaafee9910fe411f7ac9`. Read only. The gate made no build, no test run, no push, no comment and sent no message.

## PRECONDITIONS
- STATUS last line is `READY B2814-X354: 29b3bcbfc61472349101ca2e432b9a002b959829`. MEASURED with `tail`.
- The branch ref by GET is 29b3bcbf...; main by GET is `f0daf6364d1875f34ad496c4165d104d343b619b`. MEASURED.
- Compare 09642cbb...f0daf636 by GET: ahead 1, files `src/Datasec.Suite.Server/Panel/PanelDevices.cs` and `tests/Datasec.Suite.Server.Tests/PanelDeviceCellTests.cs`. The head's 8 paths are all under `src/Datasec.Suite.Panel/Hub/` or `tests/Datasec.Suite.Panel.Hub.Tests/`, so the two share **no path**. MEASURED.

## FOUND
No Blocker. No Major. No Minor.

- **Info-1** `src/Datasec.Suite.Panel/Hub/PhoneLinkPage.cs:111,113,133`. The phone pages print `DisplayName` and `Location` through `PanelHtml.Text` with no `PanelHtml.Shorten`, so the renderer itself puts no bound on length. The only source today is the device table (main f0daf636, `PanelDevices.cs:60` `MaxLabelLength = 64`, enforced at `:177`/`:183` through `IsLabel`), which stays under the 80-unit `DisplayLimit`. Not a defect. The next lane must keep that table as the only source. Instrument: read.
- **Info-2** `PhoneLinkPage.cs:26-27`. `AuthorizeOrigin` is built from `IdnHost` and an explicit port. A configured IPv6 literal authorize host would probably give a bracketless (invalid) CSP source. That fails closed: the browser drops the source and blocks the redirect. The value comes from configuration only. UNMEASURED (no run). Instrument: read.
- **Info-3** `tests/Datasec.Suite.Panel.Hub.Tests/HubPageTests.cs:293`. The summary still says "41 keys" while `:298` asserts 65 (it was already stale at 50). This is frozen text and the seat recorded it in FOR RECORDS. Instrument: `git grep`.
- **Info-4** `tests/.../PhoneSignInPageTests.cs:233,304,305`. `Assert.Equal(HubPaths.X, "<literal>")` has expected and actual swapped. Cosmetic: the cell still fails on any change. Instrument: read.
- **Info-5** Design-note drift that the kit settles:
  - Design 1.1 step 6 says "three buttons, each a form POST". The code has ONE form (`PhoneSignInPage.cs:250`), as the kit and README say.
  - Design section 6's L2 path list omits `HubPageTests.cs`. The kit's 8-row owned list includes it.
  - Neither is a defect. Instrument: read.
- **Info-6 (for L3, not this lane)** `PhoneLinkPage.cs:118`. The phone link page's form has no form key (kit Q4 / Stamp S1, recorded). The page sets no Referrer-Policy. The default `strict-origin-when-cross-origin` sends only the origin to Microsoft on the 303, so the link does not leak. L3 may still choose to set `no-referrer` on `/p/` responses.

## ANSWERS (file:line at the head)
1. **Encoding.** Every printed value is encoded, and planted `<script>` or quote values are inert:
   - `DisplayName` and `Location`: `PanelHtml.Text` at `PhoneLinkPage.cs:111,113,133`. `PanelHtml.cs:29-60` encodes `& < > " '` and everything outside printable ASCII, so the output is safe in text and in double-quoted attributes. Planted `<b>&"'` renders `&lt;b&gt;&amp;&quot;&#39;` (pinned by L03 `PhoneLinkPageTests.cs:89-100`, and `mNameRaw` reds it). The same value through `<script>` would be `&lt;script&gt;`, so it is inert.
   - Fixed texts: `HubStrings` constants through `PanelHtml.Text`.
   - Numbers: `int.ToString(InvariantCulture)` (`PhoneSignInPage.cs:328-330`, `PhoneLinkPage.cs:136`). They are range-checked to 10..99 in the constructors (`PhoneSignInPage.cs:81-86`, `PhoneLinkPage.cs:51-52`), so a number is only ever digits.
   - URLs: compile-time `HubPaths` constants only (`:221,225,227,247,251`). The waiting page prints no address and no code as text (P06 `:216-217`).
   - The authorize origin goes only into the CSP header value, never the HTML (L01 `:43`). It is built from `Uri.IdnHost` and an integer port, so it cannot carry `;` or whitespace.
   - Who chooses each value:
     - Name and location: the operator, through the host's device table (configuration).
     - Authorize address: the operator, through settings.
     - Numbers: the host's own draw (L3).
     - `now`, `expiresAt` and `codeFallback`: the host.
     - No request value reaches any renderer in this lane, because there is no route.
2. **Purity.**
   - No route, no I/O, no clock and no randomness in either file: `grep` of the diff for `DateTime.Now`, `UtcNow`, `Random`, `Guid`, `File.`, `HttpClient` and `Log` found nothing.
   - Time is a parameter: `RenderLinkWaiting(view, profile, now)` at `PhoneSignInPage.cs:215`, compared at `:229`.
   - No secret, token, user, tenant or subject in any page:
     - `PageScan.Secrets` is empty in P06, L01, L04 and L05.
     - The test authorize address is the all-zero tenant GUID (synthetic) and is absent from the HTML (L01 `:43`).
     - `ToString` is redacted on `PhoneLinkView`, `PhoneNumberView` and `PhoneMatchView` (`PhoneLinkPage.cs:40,64`, `PhoneSignInPage.cs:108`).
   - There is no logging.
3. **Match form.**
   - Exactly one `<form method="post" action="/panel/hub/phone/match">` holds three submit buttons `name="pick" value="0|1|2"` (`PhoneSignInPage.cs:250,328-330`). The value is the button's place, never its number (pinned by P08 `:288-300`).
   - The action is the compile-time constant `HubPaths.PhoneMatch` (`HubPaths.cs:41`). Cancel is `HubPaths.PhoneCancel` (`:254`) and the fallback is `HubPaths.PhoneCode` (`:225`).
   - No input reaches any `action`, `formaction` or `href`. `PageScan.Tags` refuses any attribute off its list, which excludes `formaction`, `target` and `on*` (`PageScan.cs:22-25`).
   - CSP `form-action 'self'` and `base-uri 'none'` (`PanelFrame.cs:39`) stop a `<base>` or off-site post.
   - The phone form has no action, so it posts to its own address. Only that page widens `form-action`, and only by the configured origin.
   - Nothing lets a page submit elsewhere.
4. **CSP.**
   - Neither renderer writes an inline script, `style=` or `on*=` (`grep` of the diff found nothing).
   - Printer pages keep `HubFrame`'s policy (`PhoneSignInPage.cs:233`, `HubFrame.cs:46`). The QR `<img src="/panel/hub/phone/qr">` is same-origin, so `img-src 'self'` covers it, and the script is the external `HubPaths.PhoneScript`.
   - Phone pages remove the frame's script tag (`PhoneLinkPage.cs:153-154`) and keep `PanelFrame.ContentSecurityPolicy`.
   - The only loosening is the link page's `form-action 'self' <authorize origin>` (`:120`). It is the design note's CSP catch (section 1.1 step 4) and is pinned exactly by L02 (`PhoneLinkPageTests.cs:68-76`), which also pins the other three phone pages at the unchanged policy and pins `PanelFrame.ContentSecurityPolicy` itself (`:67`).
   - `ReplaceOnce` throws if the frame's shape changes (`:157-166`), so the change cannot silently drop the policy edit.
5. **Cells can fail; mutants by logic.** Every new or changed cell asserts exact counts or strings and can fail:
   - **mQrAnyHost**: `evil.example` passes the mutated `IdnHost.Length > 0`, so P07 `:274` is red.
   - **mQrAnyPath**: `Link[..21]` passes `Length > 3`, so P07 is red.
   - **mFallbackAlways**: `End != default` draws the form on `html`, so P06 `:218` and `:219` are red on all three rows.
   - **mSameNumbers**: `(47,47,93)` no longer throws, so P08 `:315` is red.
   - **mCspSelfOnly**: P02's exact policy string at L02 `:68-70` is red.
   - **mNameRaw**: raw `<b>` gives L03 `:90` and `:92` red.
   - Each reds exactly the set the kit names, as the seat's run recorded (6 of 6 MATCH).
   - **D-5 / ANSWER-1 (Tuesday's s483 ruling).** Line 231 is `Assert.Equal(["tags: tag not allowed at " + offered.IndexOf("<img", ...)], PageScan.Tags(offered))`, so it checks the OFFERED page, the one with the form. VERIFIED. It can fail in each of these cases:
     - Any second disallowed tag adds a second entry.
     - A disallowed attribute on the img adds `attribute not allowed at <same index>`.
     - A missing img gives `at -1` against an empty list.
     - The seat's planted `<i>x</i>` on line 221 went red, recorded as `Actual [... 570, ... 932, ... 936]`. The `<b>` that ANSWER-1 suggested would not fire, because `b` is allowed (`PageScan.cs:19`), and the seat recorded this as D-6. It is correct.
   - The only diff of the landed `PhoneSignInPageTests.cs` from `<aft>` is lines 221 and 231. Blob sha256 `8ee7573b...74af` equals D-4. The other 7 blobs equal S6's `<aft>` sha256 (8 of 8 MEASURED by the gate).
6. **Scope and text.**
   - The diff stat lists exactly the 8 rows of `owned_x354.txt` (2 A, 6 M).
   - No `PanelFrame.cs`, `PanelStyle.cs`, Server, lock or `.github` file is touched.
   - `grep` of the whole diff for `B28nn`, `X35n`, `seat`, `Tuesday`, `Wednesday`, `Kam`, `ghp_`, `password` and `token` finds no B-number, seat id or person name in repository text. The hits are the existing `PageScan.Secrets` calls and the word "tokens" in a CSS-class helper.
   - The commit identity is the repo's configured one, as in prior commits.
   - The only secret-shaped literal is the all-zero GUID in a test, which is synthetic.
7. **Hosted proof by GET on 29b3bcbf.**
   - 4 check runs, all `completed success`: rules, linux, secret-scan and windows. All have head_sha 29b3bcbf.
   - Job logs (`--allow-escape-sequences`):
     - linux `total: 5824` x2, `failed: 0`, GUARD 48 and 46 (oxpd1).
     - windows `total: 5824` x2, `failed: 0`, GUARD 49 and 47 (oxpd1).
     - rules `Ran 162 tests`, `RULES: clean (1169 files)`.
   - These equal the seat's 5824 and 1169. MEASURED.

## TESTED
- The STATUS last line.
- The branch ref and main by GET.
- The compare 09642cbb...f0daf636.
- The diff stat.
- Read whole:
  - `PhoneLinkPage.cs`
  - the diffs of `PhoneSignInPage.cs`, `HubPaths.cs`, `HubStrings.cs`, `README.md` and `HubPageTests.cs`
  - `PhoneSignInPageTests.cs` 150-330
  - `PhoneLinkPageTests.cs`
- `PanelFrame.cs` 1-63, `PanelHtml.cs` 1-60 and `PageScan.cs` 1-120.
- The `HubFrame.cs` grep.
- The frozen mutants JSON and the owned list.
- The kit, the STATUS, ANSWER-1, and design note sections 1, 4 and 6.
- The blob sha256 of all 8 against `<aft>` and D-4.
- `PanelDevices.cs` at f0daf636 (label cap).
- The check runs and three job logs by GET.

## NOT TESTED
- No build, test run or mutant run by the gate. Cell red and green outcomes are taken from the code's logic plus the seat's recorded runs and the hosted logs.
- CodeQL (not read).
- How the M577 browser and phone browsers draw these pages, or follow the 303 under the widened `form-action` (Safari in particular): UNMEASURED.
- The IPv6 `IdnHost` behaviour in Info-2.
- The product owner's approval of the screens. This is the code half only, and landing still waits on that approval.

## HOW
- `git -C '<clone>' diff/show/grep/log`, read-only verbs only (no fetch, checkout or commit).
- `gh api -X GET` with `GH_CONFIG_DIR` passed as an env var: compare, branches/main, git/ref, check-runs, and jobs/{id}/logs.
- `shasum -a 256` of blobs against `<aft>`.
- The Read tool on the commission and the kit.
- `cat`, `sed` and `grep` on the briefs and the design note.

GATE B2818-X354: GO WITH FINDINGS
