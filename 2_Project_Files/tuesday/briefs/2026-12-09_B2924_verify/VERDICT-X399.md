# VERDICT B2924 G1 gate, round 1 of 2, FULL tier: seat X399 (kit B2901A), head 731943b29dbd723e57d690a3a4988d38f601351c

Reader: G1 gate (Opus), read only. The verdict folder was empty before this write (`ls -A | wc -l` = 0, 17:54:07).
Instruments: read-only `git rev-parse/log/diff/show/grep` in the seat's clone (HEAD 731943b2, one parent 898bfb32 = main). `gh api -X GET` with the project's GH_CONFIG_DIR: compare, commits/main, open pulls, runs by head_sha, check-runs, and job logs with `--allow-escape-sequences`. `cat`/`grep` of the lane's `logs/` and `keep/`. `shasum -a 256`. A python byte count for non-ASCII, with a planted control.
Read whole: the commission; the kit including its Stamp S1-S7; stamp prep B2915; the STATUS (96 lines); the diff (3 files); `PhoneLinkRoutes.cs` at head (219 lines) and at main through the diff; `PhoneLink.cs` at main (372 lines); VERDICT-X398. Also read: the README phone section at head (300-340) and the commit body.

## FOUND

- **F1 (Minor, test gap; `SV/Oxpd1/PhoneLinkRoutes.cs:175`, `:181`; `ST/PhoneLinkCrossSiteCellTests.cs:41-88`; code read and mutant reasoning, nothing run).** Two of Rule 4's promises have no cell:
  - "Two values of one header: refused".
  - The disagreeing pair `Sec-Fetch-Site: same-origin` with a foreign `Origin`.

  These mutants would all survive the 11 cases:
  - dropping `site.Count == 1 &&` (or indexing `site[^1]`);
  - dropping `origin.Count == 1 &&`;
  - an early `return false` when Sec-Fetch-Site is `same-origin`.

  The code is right today. No current browser sends either shape, so the risk is low. The kit's CENSUS did not ask for these cells, and STATUS lists the two shapes as DERIVED, so this is not a seat deviation. Suggested for round 2 or a later lane: XS06, a Theory with `same-origin` + `https://other.example.test`, two `Sec-Fetch-Site` lines (`same-origin`, `same-origin`), and two `Origin` lines (`H`, `H`); each refused.
- **F2 (Minor, residual LIMIT, documented; `SV/README.md:320-325`, PLR:23-25, commit body "Limit that remains").** A phone browser that sends no Fetch Metadata is still exposed. Another site can make the POST carry `Origin: null` (its own `no-referrer` policy or a sandboxed frame). With no `Sec-Fetch-Site`, that POST passes and spends the link without the warning. Q-b (a) was chosen on purpose (S4) and the gap is stated honestly in all three places. It is not a defect of this lane. It matters most on older phone browsers. Which iOS Safari versions lack Sec-Fetch-Site is UNMEASURED (the stamp prep's "16.4" is from memory). FOR RECORDS: post-Christmas review, Q-b (b).
- **F3 (Nit, deployment assumption; PLR:174-181).** Two things weaken the check without any code change:
  - `same-origin` trusts the whole host origin, not the one page. Any HTML injection on another route of the same host would pass.
  - A reverse proxy that strips `Sec-Fetch-*` quietly reduces the check to the Origin check, so F2 then applies to every browser.

  Neither is stated in the README. FOR RECORDS for the lab deploy: confirm that the front end passes `Sec-Fetch-Site` and `Origin` through unchanged.
- **F4 (Nit, untested branch, accepted LIMIT; PLR:181 `host is not null &&`).** The null-host branch (only `null` passes) has no cell. A live link cannot exist without a host name (PPS:479-483), so the branch is unreachable today. Stamp F14 already records this as a LIMIT, and STATUS line 69 states it. Agreed.
- **F5 (Nit, commission wording).** VERDICT-X398 has no finding labelled F6. The "F6" is B2897 F6, the cross-site gap that X398 left open; VERDICT-X398's own cross-site finding is F3. Closure is in the X398 table at the end of section 2.

No Blocker. No Major.

## TESTED (with how)

1. **Kit Rules and OWNED PATHS** (`git diff --stat 898bfb32 731943b2` and the compare by GET agree: ahead 1, behind 0; PLR +39 -5, SV/README.md +7 -2, A PhoneLinkCrossSiteCellTests.cs +210; equal to Tuesday's compare). Nothing outside the OWNED list. HB, PPS, `T` and X398's test file are untouched. CLARIFICATIONS.md is untouched.
   - Rule 1:
     - `SameOrigin = "same-origin"` is at PLR:60 and `OpaqueOrigin = "null"` at :63.
     - `internal static bool FromOtherSite(IHeaderDictionary headers, string? host)` is at :172.
     - The body is the two StringValues declarations plus C1 and C2 (:174-181). The declarations are what Rule 3's "after" requires (D5).
   - Rule 2:
     - The order in PostAsync is the not-HTTPS 403 (:90-94), then Referrer-Policy (:96), then the check (:97-101).
     - The check uses `context.RequestServices.GetRequiredService<SuiteHostOptions>().HostName` (F13 exactly) and then 404 `RenderEnded` through `PanelRoutes.RenderAsync`.
     - Nothing of LinkOf, IsLink, Spend, begin, a log line or Set-Cookie comes before it.
     - GetAsync (:66-85) is unchanged.
   - Rule 3: C1 and C2 match the frozen text byte for byte. Each `grep -c -F` of the full statement prints 1, and each mutant OLD text (`site.Count > 0 &&`, `origin.Count > 0 &&`) prints 1, on one line each.
   - Rule 4:
     - Header names go through the header dictionary, so any case matches.
     - Values are compared Ordinal and exact.
     - A Count of 2 is refused.
     - An absent header allows.
   - Rule 5: the README has one hunk, in the phone section only (@@317), right after the ":319-320" sentence. Its wording is identical to B2915 section 12. The Limits section is not edited.
   - Beyond the Rules, all allowed:
     - `using Datasec.Suite.Server.Composition;` (PLR:4) is needed for F13 and recorded as D5.
     - The PLR class summary clause (:23-25) is allowed by S1, B2911 F3.
   - Stamp corrections, judged:
     - F1 and F2 (REFUSE wording) were applied as written.
     - F3: the six dead branches equal STATUS line 8.
     - F4: rules 1175 is right; hosted shows `RULES: clean (1175 files)`.
     - F6: the LIMIT wording is in the README, PLR and the commit body. The claim is technically sound: under the Fetch standard the submitting document's referrer policy decides `Origin: null`.
     - F7: the insertion point after base :86 is confirmed by the @@-84 hunk.
     - F10 and F11: method names start `XS01_`..`XS05_`; there are 4 Theories with 3/3/2/2 rows and 1 Fact, 11 cases.
     - F12: main has not moved (GET commits/main = 898bfb32 at 17:5x); open PRs 0.
     - F13: used exactly.

     No Stamp correction is wrong that I found.
2. **SECURITY: every way a browser or anyone else can send the POST** (code read of PLR:172-182; Kestrel behaviour RELAYED/from memory where marked).
   - Sec-Fetch-Site:
     - Exactly `same-origin`: C1 passes, and Origin decides.
     - `same-site`, `cross-site` or `none`: refused (XS01). Safe: no legitimate Sign in carries these.
     - Absent: falls to Origin (XS02, XS03, XS05).
   - Origin:
     - Absent: allowed (XS05, a pre-Origin client).
     - `null`: passes C2, and Sec-Fetch-Site decides. Alone it spends (XS03 row 1; this is F2's LIMIT). With `cross-site` it is refused (XS03 row 2).
     - `https://<HostName>`: allowed (XS04 row 1).
     - Another host, a sibling subdomain, `http://`, an explicit port (`:443`, `:8443`), a trailing `/`, or a value in another case: all refused, by the ordinal exact compare (XS02 covers host, sibling and scheme; port, slash and case are DERIVED).
   - Referer only: ignored (Q-d a). Every `/p/` answer is `no-referrer`, so the page's own form sends none. A Referer-only client is in the "neither header" LIMIT.
   - Both headers disagree:
     - `cross-site` + `H`: refused by C1.
     - `same-origin` + a foreign Origin: refused by C2 (DERIVED, no cell: F1).
   - A header repeated (two lines): Kestrel keeps both as StringValues Count 2, so refused. A single comma-joined value (`same-origin, cross-site`, as a proxy may make) is not equal, so refused. Both safe (DERIVED, no cell: F1).
   - Odd case or whitespace:
     - Name case is case-insensitive in the dictionary.
     - Kestrel trims leading and trailing whitespace from values (RELAYED, UNMEASURED), so a padded `same-origin` passes. That is harmless: it carries the same meaning.
     - Inner whitespace, value case or an empty value: refused.
     - A broken header line (whitespace before the colon, obs-fold) is a 400 from Kestrel before routing (RELAYED).
   - Who else chooses values: anyone outside a browser chooses both, or sends neither and spends, which is no change from X398 (bound: the printer's 1-of-3 pick, PhoneLink.cs:61). The new code takes no capability away from such a client and grants none. What a refused caller gets is the 404 ended page, byte-equal to any link that is not live, with no Set-Cookie and no Location. That answer does not depend on the link, so it reveals neither whether the link exists nor its state.
   - Bypass by method or content:
     - GET reaches GetAsync, which spends nothing (PhoneLink.TrySpend is reached only from Spend in PostAsync).
     - HEAD: ServerHost:214-215 maps only GET and POST. HEAD reaches GetAsync at most, or gets a 405. No spend either way (ASP.NET Core HEAD handling RELAYED, UNMEASURED).
     - Method override: no `UseHttpMethodOverride`, `X-HTTP-Method` or MapMethods in `src` (`git grep` at head: empty, control `PhoneLinkRoutes.` 5 hits). No CORS middleware.
     - Content type: no body is read, and the check reads only the two headers. Any content type (form, text/plain, no-cors fetch, sendBeacon) carries the browser's Sec-Fetch-Site.
   - State change before the check: only the 403 for HTTP and the Referrer-Policy header (both X398's). The singleton options read changes nothing. A refusal spends, cancels and looks up nothing. The cells prove the link is still Linked with `SignInState` null after each refused row.
   - Header values in output: FromOtherSite returns a bool, and RenderEnded takes no argument. No log line, exception or ToString touches the values.
3. **Cells.**
   - None passes for the wrong reason that I found. Every refused row asserts all of these:
     - 404, the RenderEnded bytes, its CSP, no-store, no-referrer, no Set-Cookie and no Location;
     - then Linked with no SignInState;
     - then a `same-origin` POST of the SAME link gives 302 with ONE phone key cookie, and the state becomes Away.

     So a 404 from routing, from a link that is not live, or from a spend cannot pass.
   - Must-succeed cells exist:
     - the legitimate same-origin Sign in, both with the host Origin and with `null` (XS04);
     - a browser with no Fetch Metadata (XS03 row 1, Origin null alone; XS05, neither header).

     Each asserts the 302 to the authorize address, no-referrer and one Set-Cookie, then that a second identical POST is 404.
   - Rule 2's "before any lookup" is pinned in effect. The only lookup in POST is inside Spend, and a check moved after it would spend the link, which every refused row would catch.
   - Existing cells: none weakened. The diff adds one test file. X398's PL cells send neither header (B2915 measured 0), so their path through C1 and C2 is unchanged. Gaps: F1.
4. **Mutants** (`logs/mutants.out`, `mb-*.log`, `mt-*.log`, `keep/pre-*`).
   - Both builds: `0 Warning(s)`, `0 Error(s)`. Both test runs reach `Total: 1223`.
   - mSiteOpen: 4 red. These are XS01 (cross-site, same-site, none) and XS03 (cross-site, False), each `Assert.Equal() Failure ... Expected: NotFound Actual: Found`.
   - mOriginOpen: 3 red. These are XS02 (other host, sibling, http), each with the same NotFound vs Found assertion.
   - No time-out, load or compile error. No red outside the expected sets. `MUTANTS: 2 of 2 MATCH, 2 of 2 undone equal`, rc 0.
   - `keep/pre-mSiteOpen` and `keep/pre-mOriginOpen` PhoneLinkRoutes.cs both have sha256 deddb0d9..., which equals the committed head blob's sha256 (`git show 731943b2:...` piped to shasum). So the mutants ran on the committed text.
5. **Hosted by GET on this head.** Run 48244981813: ci, push, branch b2901a/x399-phone-link-xsite-post, completed success, attempt 1. Check-runs: linux, windows, rules and secret-scan, all success.
   - linux job 148101100491: `total: 5992` x2, `failed: 0`, `skipped: 4`, 0 Warning(s), 0 Error(s), GUARD clean 48 / 46 oxpd1.
   - windows job 148101100768: `total: 5992` x2, `failed: 0`, `skipped: 21`, 0 Warning(s), 0 Error(s), GUARD clean 49 / 47 oxpd1.
   - rules job 148101100792: `Ran 162 tests`, `RULES: clean (1175 files)`.

   All equal STATUS lines 49 and 89 and the expected 5992 / 1175. CodeQL is not on this push, as the commission expects (it runs on the PR).
6. **Repository text.**
   - Non-ASCII bytes in the 259 added diff lines: 0; in the commit body: 0. Each control (the same text plus a planted u-umlaut) counts 2, the two bytes of the planted character.
   - `grep -i -E` for B-numbers, `X###`/`R###` seat ids, tuesday, wednesday, kam, kreiser, seat, `ghp_`, secret, password over the added lines and the body: one hit, `AdminPasswordSecret=devices/synthetic-phone/admin`. That is a synthetic secret-store reference name in a test config arg, the same pattern as X398's cells. It is not a secret.
   - No owner name or seat id. Every serial, key and address is SYNTHETIC.
7. **README vs behaviour.**
   - The new sentence matches the code exactly:
     - Sec-Fetch-Site other than `same-origin`, Origin other than `https://<Suite:HostName>` or `null`, or either header twice: 404 with the ended page, before any lookup, nothing spent.
     - The LIMIT: neither header, or `null` with no Sec-Fetch-Site, still spends.
     - A sibling host is refused.
   - It omits only the unreachable null-host case (F4).
   - The PLR class summary (:23-25) and the commit body say the same.
   - Stale words: `git grep -i 'not served yet|not yet|not landed'` over the three owned files gives two old README lines that are not stale. README:333 "The printer's pick of the number is not served yet" is still true: the pick is S4's, not landed. README:317 "not yet ended" describes MaxSpent. No stale word was added and none is left that this lane makes false.

**VERDICT-X398 findings, closed or not:**

| X398 finding | Closed here? | Why |
|---|---|---|
| F3 (repository text silent on the cross-site POST gap) | CLOSED | README:320-325, PLR:23-25 and the commit body now state the refusal and the remaining LIMIT. |
| B2897 F6 / X398 LIMIT QS (the gap itself) | CLOSED for every browser that sends Fetch Metadata or a real Origin | It stays open, as documented, for a browser with neither, and for attacker-chosen `Origin: null` without Sec-Fetch-Site (F2 above). |
| F1 (TryHold race) | NOT closed | Not this lane: it needs a change to PhoneLink.cs (S4). |
| F2 (`begin` not pinned for Ended/Full) | NOT closed | Not this lane. |
| F4, F5 (nits) | Untouched | Not this lane. |

## NOT TESTED

- No build, test or mutant re-run by me. I read the logs, the hosted job logs and the code; I reproduced nothing.
- CodeQL: on the PR later, per the commission.
- Real browser behaviour is UNMEASURED: whether the page's own button sends `Origin: null` with `same-origin`, and which phone browsers lack Sec-Fetch-Site. The cells set the headers by hand. This is the class's stated ASSUMPTION.
- Kestrel's handling of repeated headers, whitespace trimming and HEAD routing: RELAYED from knowledge, not exercised.
- F1's surviving mutants: reasoned, not run.

## HOW

I re-derived the diff myself and matched it to the compare by GET. I checked each Rule and anchor against the head blob by line number and by `grep -c -F` of the frozen text. I walked each header shape in question (2) through PLR:172-182 by hand, and checked each method and content-type bypass against ServerHost's mapping and a `src`-wide grep. I checked the mutant and hosted claims against the raw lane logs and the GET job logs, not against STATUS. The pre-mutant copies were sha-matched to the committed blob.

GATE B2924-X399: GO WITH FINDINGS
