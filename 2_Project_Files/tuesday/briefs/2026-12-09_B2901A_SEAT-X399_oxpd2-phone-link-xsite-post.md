From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X399 (kit B2901A): `POST /p/{link}` refuses a POST a browser says came from another site, nothing spent (closes X398's LIMIT QS / B2897 F6). Tests first.** One commit, gate **G1**, model `claude-opus-5-5`, level opus (row C3, RELAYED from X398's kit, `fleet/specs/model-routing.md:93`). **Frozen: Rule 3's anchors. The drafter ran nothing: a failure traceable to this kit's wording is a STOP question.**

## WHY (MEASURED at b17d6619 unless marked; `SV` = `src/Datasec.Suite.Server`, `ST` = `tests/Datasec.Suite.Server.Tests`, `HB` = `src/Datasec.Suite.Panel/Hub`, `PPS` = `SV/Oxpd1/PanelPhoneSignIn.cs`, `T` = `ST/PanelPhoneSignInCellTests.cs`, `PLR` = `SV/Oxpd1/PhoneLinkRoutes.cs`, X398's, not in b17d6619: `grep -n` at BASE)
- Who decided: TUESDAY'S DESIGN CALL inside the product owner's option-3 ruling (card `datasec-oxpd-security-defaults-530035-1208` = b; X398 S1); X398 S4 QS (a) sent it to this lane, before any OXPd lab deploy.
- The gap (B2897 section 7, F6; X398 S1 LIMITS): X398's POST (its Rule 7) reads no Origin or Sec-Fetch-Site, so another site's page can auto-submit to `/p/<link>`: spent, phone sent to Microsoft without `RenderLink`'s warning (`HB/HubStrings.cs:271`, "If someone sent you this link, close this page.") (GET page only, `HB/PhoneLinkPage.cs:111-126`).
- The page's own POST is same-origin: `<form class="ph-act" method="post">`, no action, posts to the page's address (`HB/PhoneLinkPage.cs:123`), CSP `form-action 'self'` plus the authorize origin (`:85`, `:124`). HB needs nothing.
- Host name: `Suite:HostName` (`SV/Composition/SuiteHostOptions.cs:14,57`), lowercase labels only, no port (rule `:161`, applied `:129-134`); the QR link is `https://<HostName>/p/<link>`, default port (`PPS:419`); no host name, no link (`PPS:343-347`). Test host `printsuite.example.test` (`ST/CompositionRig.cs:20`); the rig's request Host is `127.0.0.1:<port>` (`T:1194`).
- Referrer: X398 Rule 7 sets `Referrer-Policy: no-referrer` on EVERY `/p/` answer. RELAYED (Fetch standard, "append a request Origin header"; UNMEASURED in a browser): a non-GET request under `no-referrer` sends `Origin: null`, so the page's own Sign in POST may carry `Origin: null` with `Sec-Fetch-Site: same-origin`. This decides Q-b.

## RULES (CLOSED; else a STOP question)
1. All in `PLR` (owned): `internal const string SameOrigin = "same-origin";`, `internal const string OpaqueOrigin = "null";` and `internal static bool FromOtherSite(IHeaderDictionary headers, string? host)`, its body exactly Rule 3's two statements.
2. **POST order:** not HTTPS: 403 (X398 Rule 7); then `if (FromOtherSite(context.Request.Headers, <SuiteHostOptions>.HostName))`: `Referrer-Policy: no-referrer` (every answer, X398 Rule 7), 404 `RenderEnded()` by `PanelRoutes.RenderAsync` (`SV/Panel/PanelRoutes.cs:856`; no-store, nosniff `:818-822`), return. No `IsLink`, `FindLive`, `Spend`, `begin`, log line or Set-Cookie before it: every link answers byte-equal to PL02. GET unchanged.
3. **Anchors (frozen), each once in `PLR`:**
   - (a statement may wrap after `&&`/`||`; the two mutant OLD texts stay on one line)
   - C1: `if (site.Count > 0 && !(site.Count == 1 && string.Equals(site[0], SameOrigin, StringComparison.Ordinal)))`, braced `return true;`, after `StringValues site = headers["Sec-Fetch-Site"];`
   - C2: `return origin.Count > 0 && !(origin.Count == 1 && (string.Equals(origin[0], OpaqueOrigin, StringComparison.Ordinal) || (host is not null && string.Equals(origin[0], "https://" + host, StringComparison.Ordinal))));`, after `StringValues origin = headers.Origin;`
4. Header NAMES: any case (header dictionary). VALUES: ordinal, exact; two values of one header: refused. Absent headers: allowed (old browsers; any non-browser forges both anyway).
5. **`SV/README.md`, phone section only** (X398's `/p/` text): one sentence of Rules 2-4 and the LIMIT lines of SECURITY. CLARIFICATIONS.md: NOTHING.

## CENSUS (NEW `ST/PhoneLinkCrossSiteCellTests.cs`, class `PhoneLinkCrossSiteCellTests`: X398 is not landed at drafting, so NOT appended to its `PhoneLinkRouteCellTests`; rig `PhoneRig.StartAsync` (`T:1215`), `Browser()` (`T:1262`); private helpers are written as own copies as X398 S1 (9); editing `T` or X398's test file: STOP)
Every refused row: 404, `RenderEnded` bytes, no Set-Cookie; then a `Sec-Fetch-Site: same-origin` POST of the link: 302 (Linked, nothing spent). `H` = `"https://" + CompositionRig.HostName`.
- **XS01** Theory, Sec-Fetch-Site only: `cross-site`, `same-site`, `none`.
- **XS02** Theory, Origin only: `https://other.example.test`, `https://x.printsuite.example.test` (sibling), `http://printsuite.example.test`.
- **XS03** Theory, `Origin: null`: alone: 302 spent (Q-b a); with `Sec-Fetch-Site: cross-site`: refused.
- **XS04** Theory, controls that spend: (`same-origin`, `H`), (`same-origin`, `null`): 302, one Set-Cookie, Away; a second POST: 404.
- **XS05** Fact, no headers: 302, Away (X398's PL03 path unchanged).
PREDICTED 5 cells, 11 cases. X398's PL cells send neither header (its CENSUS): unchanged, DERIVED.

## PLACES
**BASE** = S2's main (must hold X398's squash: GET its PR merged; REFUSE AT ONCE otherwise). `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2901a-x399`; `<clone>` = `<lane>/clone`; `<src>` as X398's (READ-ONLY); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `X398K` = `<briefs>/2026-12-09_B2891A_SEAT-X398_oxpd2-phone-link-routes.md`. Branch `b2901a/x399-phone-link-xsite-post`, push only it. Launch name `Datasec/OXPd2-X399`. Never `cd`.
**OWNED PATHS:** `git diff --name-status --no-renames <BASE>` = exactly `M SV/Oxpd1/PhoneLinkRoutes.cs`, `A ST/PhoneLinkCrossSiteCellTests.cs`, `M SV/README.md` (phone section only). **Anything else (`HB/`, `PPS`, `T`, X398's test file included): STOP.**

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; GET of X398's PR (head `b2891a/x398-phone-link-routes`) not `merged` true, or its `merge_commit_sha` not S2's, or `compare/<it>...<BASE>` `behind_by` not 0; `PLR` absent at BASE; `<lane>` exists; `matching-refs/heads/b2901a` by GET not 0 (control `heads/b2836`: 4, RELAYED); a `<src>` sha256 not S6's; `<project>/.tools/dotnet/dotnet --version` not 10.0.404; a pane S3 does not allow; an `x399` name in `<briefs>`; `git grep -n -w -e FromOtherSite -e OpaqueOrigin -e PhoneLinkCrossSiteCellTests -- SV ST` not empty (control `-w PhoneLinkRoutes`: 1+ file).

## THE WORK (each step as `X398K`'s same step, names x399)
0. FIRST line of `<briefs>/2026-12-09_B2901A_X399_STATUS.md`: `PROGRESS B2901A-X399: PENDING` within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in that command).
1. **Setup** (subject `Phone sign-in: the link page refuses a Sign in posted from another site`). Re-print WHY and `PLR`'s POST by `grep -n`. BASE heavy: restore, build, `ST` whole; Total (0: STOP).
2. **Tests first:** the build fails only on `FromOtherSite`, `SameOrigin` or `OpaqueOrigin` (a name no test uses is not printed; fewer is not a STOP; any other name is). Else STOP.
3. **Rules 1-5.** `0 Warning(s)`; `ST` whole Failed 0; Total change +11 (else STOP question).
4. **Mutants** (`<lane>/scratch/mutants_x399.json`, sha256 in STATUS first; suite `server`; cells the 5 XS labels; MATCH = `mutants_c3.py:140`; OLD once per apply `:65-68`, RELAYED from B2897 section 5):
   - mSiteOpen C1 `site.Count > 0 &&` -> `site.Count > 99 &&`. Red XS01 XS03.
   - mOriginOpen C2 `origin.Count > 0 &&` -> `origin.Count > 99 &&`. Red XS02.
   ONE `run`, owner `'B2901A seat X399'`: 2 of 2 MATCH, undone equal. Compile error or DIFFER: STOP question.
5. **Chain** (`git add` the 3 by name); `repo_rules.py .` = S2's count + 1 (PREDICTED 1176).
6. **CHECKS**; `grep -c -i -e sec-fetch -e origin` on `PPS` and `HB/PhoneLinkPage.cs` unchanged from BASE.
7. **Commit, push, hosted** with `--total <S2's total + 11>` (PREDICTED 5992) `--rules <Step 5's count>`. Red: STOP, never re-run.
8. **CONTEXT:** ~70% no new step; ~75% HANDOVER `HANDOVER B2901A-X399: next <step> | done <steps>`.
9. STATUS; FOR RECORDS: the LIMITS below; **LAST LINE:** `READY B2901A-X399: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## SECURITY (into STATUS with what the cells proved)
**Who chooses:** anyone, both headers. Not access control: a link holder's non-browser client sends none and spends (X398's LIMIT; bound: S4's 1-of-3 pick, `SV/Oxpd1/PhoneLink.cs:61`). It stops a victim's BROWSER driven by another site (XS01-XS03), before any lookup (Rule 2). **Three inputs not of the tested shape:** (1) name case (`origin`, `SEC-FETCH-SITE`): same header (Rule 4), DERIVED; (2) a header twice: `Count` 2 or a joined `a, b`, refused, DERIVED (Kestrel's join UNMEASURED); (3) `Origin: <H>:443` or a trailing `/`: refused (ordinal); browsers never serialise so (RELAYED, URL standard). **LIMITS:** a browser sending neither header, or `Origin: null` without `Sec-Fetch-Site`, still spends without the warning (Q-b); same-site siblings are refused.

## READ LIST, HEAVY, HOLDS
At BASE: `<project>/CLAUDE.md`; whole: `PLR`, `HB/PhoneLinkPage.cs`; `X398K` Rules 7, 9, CENSUS, Steps 1, 4-7, 9 and Stamp; `T` 1178-1284; `SV/Composition/SuiteHostOptions.cs` 120-162. ONE OXPd slot via `heavy.py`; 247, 204 RECORDED as `X398K`; other holds as `X398K`. **No history.md entry.** Tuesday's OXPd lab deploy hold stands until this lane and S4 land.

## Questions with defaults
Q-a refusal answer: (a) 404 `RenderEnded()`, byte-equal to PL02; (b) 403 `RenderNotFinished()`; (c) 303 to the GET page so the warning shows. Q-b `Origin: null`: (a) passes the Origin check, `Sec-Fetch-Site` decides (WHY's referrer line: refusing it may refuse the page's own button); (b) refused AND the GET answer becomes `Referrer-Policy: same-origin`; (c) refused alone (risks the button). Q-c the GET form: (a) nothing (it posts same-origin, `HB/PhoneLinkPage.cs:123`). Q-d Referer fallback: (a) none (every `/p/` answer is `no-referrer`, so no Referer comes). Q-e host: (a) `Suite:HostName`, ordinal, never the caller-chosen request Host (`T:1194` vs `CompositionRig.cs:20`); null host: any Origin but `null` refused. Q-f a mutant compile error: (a) STOP question.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main holding X398's squash), X398's PR and merge sha, hosted total, rules count: ____ (PREDICTED from X398: total 5981 + 11 = 5992, rules 1175 + 1 = 1176)
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS (Q-a to Q-f): ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
