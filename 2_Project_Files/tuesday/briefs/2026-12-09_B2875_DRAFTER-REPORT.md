STARTABLE: YES. Kit B2875A (seat X391) can start after Tuesday's Stamp; it needs no word from Kam (it builds his ruling on card `datasec-oxpd-unicode-authority-issuer-1209`, choice a). Drafter B2875, Wed 2026-12-09, 07:52:30 to about 08:02 AEDT (`date` at the first and last reads).

## BLUF
1. Kit `2026-12-09_B2875A_SEAT-X391_oxpd2-unicode-authority-ascii-compare.md` (12168 bytes, 0 non-ASCII, 8 slots). It replaces held kit B2855A. It changes ONE product line (`EN/IdTokenReader.cs:81`, which compares the issuer with `"https://" + IdnHost.ToLowerInvariant() + "/" + tenant + "/v2.0"`), one doc line (`:9`) and the class summary (`ET/EntraTests.cs:18`), and adds cells E26-E28. Tests come first.
2. Main is still `ebfddddb...` (read at 07:52:36 and 08:01:08). There are no open PRs. EntraTests.cs and `EN/` last changed in #248, so every X380 line pointer holds unchanged.
3. Hosted run at ebfddddb: `HOSTED ...: PASS` with **total 5936** (it was 5909 at 6c27f4ea) and rules 1172. The kit expects S2 total + 4.
4. Only E26 can be red at BASE. E27 (the lookalike) and E28 (ASCII) pin behaviour that does not change, so they are green at BASE. Each is proven able to fail by a mutant: mIssuerTail kills E27, mIssuerOriginal kills E28 (D2).
5. Security: the constructor's IDN allow-list (`EntraOptions.cs:45`) already limits every Microsoft configuration to the two listed hosts, so the set of accepted issuers does not grow beyond the ruled case.

## Lines re-measured (GET contents/tarball at ebfddddbb59211f76aa3a82f510be23cbcb1ec4b)
- MEASURED `EN/IdTokenReader.cs:81`: `if (!string.Equals(issuer, options.AuthorityHost.AbsoluteUri + options.TenantId + "/v2.0", StringComparison.Ordinal))`. The `grep -c -F` count of the OLD expression is 1.
- MEASURED `:14`: `internal static class IdTokenReader`. `:20`: `internal static IdClaims Read(string idToken, EntraOptions options, string? expectedNonce)`. `:9`: `/// host, the tenant, then <c>/v2.0</c>: ...` (count 1). `:103`: `Refused() => new(EntraError.IdTokenRefused)`.
- MEASURED csproj `:8`: `<InternalsVisibleTo Include="Datasec.Suite.Identity.Entra.Tests" />`.
- MEASURED `EN/EntraSignIn.cs:117`: `return new SignInStart(new Uri(_options.AuthorizeAddress.AbsoluteUri + "?" + query.ToString()), state);`. `:186`: `IdTokenReader.Read(answer.IdToken, _options, pending.Nonce)`.
- MEASURED `EN/EntraTokenRefresher.cs:50` and `EN/DeviceCode/DeviceCodeUserSignIn.cs:119`: both call `IdTokenReader.Read(..., null)`.
- MEASURED `EN/EntraOptions.cs:45`: `IsAcceptedHost(authorityHost.IdnHost.ToLowerInvariant())`. `:53` and `:54` build the Token and Authorize addresses. `:157`-`:161` accept a listed host or a host ending `.test`.
- MEASURED: a grep of `AuthorityHost` over `src/` found that `:81` is the only site that builds an issuer. The other hits build addresses (`DeviceCodeOptions.cs:41`, `DeviceCodeUserSignIn.cs:42`) or construct options (`Server/Composition/LibraryWiring.cs:149`).
- MEASURED `ET/EntraTests.cs`:
  - `:18` holds the X380-quoted sentence, count 1.
  - E19 is at `:583`, with row `idn` at `:599` (`l\u043Egin.microsoftonline.com`) and `idntrailingdot` at `:600`.
  - E24 is at `:620`; E25 is at `:645` (summary `:637`-`:641`); E25's closing brace is at `:652`; `:653` is blank; E20's `[Fact]` is at `:654`.
  - E06's `iss` row is at `:192`.
  - `E2[6-8]` gave count 0 (control `\bE25_`: 1). The file has 0 non-ASCII bytes.
- MEASURED `ET/EntraFakes.cs`: `:26` ObjectId, `:28` `Authority = new("https://login.example.test/")`, `:31` Issuer, `:205` `Good(string? nonce)`.
- RELAYED (PR 248 gate probe, via kit B2855A): `AbsoluteUri` keeps the Unicode host. E26's assertion (a) is the control for this, with a STOP if it fails.
- DERIVED (Python's `idna` codec, not .NET): `l\u043Egin.example.test` maps to `xn--lgin-55d.example.test`, and the full-width form maps to `login.microsoftonline.com`. E27 asserts only the `xn--` prefix.
- MEASURED: `matching-refs/heads/b2875a` is 0 (control `b2836`: 4, `b2855`: 3). `.tools` has 0 entries for `b2875a` (control `b2855b`: 1). `<briefs>` has 0 entries for `x391` (control `x387`: 3).
- MEASURED: the `<src>` sha256 values are `6dc83945...`, `df9add82...`, `969fe376...`, `08e43be7...`, `1863886b...`, equal to B2855's.
- MEASURED: model row C3 is at `model-routing.md:93`. `models_latest.json:37` holds `claude-opus-5-5`. `status_watch.sh:56` holds `"READY B"[0-9]*`.

## D-decisions
- **D1 Three cells, not one.** E26 is the ruled acceptance. E27 is the lookalike that must still refuse. E28 is the ASCII rows: lowercase, and an uppercase host with `:443` written out, which guards against a fix that used `OriginalString`. Hosted total is S2 + 4.
- **D2 "Each new cell red at BASE" (the commission) cannot hold for E27/E28.** Both refuse or accept today exactly as they will after the change. The kit requires E26 RED at BASE (a green E26 is a STOP) and E27/E28 green at BASE. Their power is proven by the mutants instead.
- **D3 The lookalike sits under `.test`.** The constructor already refuses a Cyrillic lookalike of a Microsoft host (E19 `idn`), so such a host never reaches `:81`.
- **D4 The fix lowercases (`IdnHost.ToLowerInvariant()`), matching the constructor's own comparison form at `:45`.** X380's `mIssuerOnIdnHost` lacked the lowercase. That should be DERIVED-equivalent for every cell, since E24/E25 pin a lower-case Host/IdnHost, but it was not measured, so I used the constructor's form.
- **D5 Doc line `:9` changes** ("host in its IDN (ASCII) form"), so the reader's summary does not go stale. E25's summary ("pin today's behaviour") is left as is: it is still true and is not owned.
- **D6 Size 12.2 KB, over the 6-10 KB band.** That is after two trim passes; the frozen mutant texts and the hosted line take about 2 KB.
- **D7 `\u` hazard, MEASURED.** Both my shell heredoc and the Write tool turned `\uFF4C` / `\u043E` into UTF-8 bytes (17 bytes). The kit's escapes were re-written by Python and checked: 0 non-ASCII bytes. The kit tells the seat about this.
- **D8 Census by the chain.** The product change itself is what the census runs, so the whole-solution run (Step 5) is the Server-tests census. No mutant is applied to Server tests.

## Questions for Tuesday (defaults; none needs Kam)
- **Q1** Should the authorize address (`EntraSignIn.cs:117`) also switch to the ASCII form? Default **(a) no.** The ruling's label and detail name the comparison only. The address is a URI handed to a browser, which applies IDNA itself, and the token address is already on the listed host (E25). It goes FOR RECORDS as a possible later product item. (b) yes, which would change E01's area and widen the kit.
- **Q2** Should the TOKEN's issuer also be mapped? The card's detail says "converts both addresses"; the commission's closed rule maps only the configured host. Default **(a) no: compare it as given.** Entra's issuer is ASCII (general knowledge, UNMEASURED), and mapping attacker-influenced token text would accept forms nothing accepts today. (b) yes, which is a new design and a new kit.
- **Q3** Should E26 also cover E25's second row (U+3002 dots)? Default **(a) no**; (b) a Theory.
- **Q4** What happens on a mutant compile error? Default **(a) a STOP question.**

## Census (rule 6). Frame: test projects reaching `EN` by csproj graph (program over 59 csproj: Entra tests and Server tests; the Entra-tests control is listed)
| Test / fixture | Reaches `:81`? | Asserts today | After the change |
|---|---|---|---|
| ET cells with an id token: E04, E06-E07, E11-E15, E20-E23 (method scan, plus rig default) on `Synthetic.Authority` (ASCII) | yes | accept / refuse by claim | unchanged. DERIVED: for an https host with path `/` and the default port, `AbsoluteUri` equals `"https://" + IdnHost.ToLowerInvariant() + "/"`. E24 pins the lowercase host and the dropped `:443` |
| E06 row `iss` (`other.example.test`) | yes | refuse | refuse (it is mIssuerTail's second red) |
| DeviceCodeUserTests U02-U04, U06 (`other-issuer`: other tenant in the path) | yes | refuse / accept | unchanged |
| E19 `idn`, `idntrailingdot` (Unicode authority refused) | no, the constructor refuses | ArgumentException | unchanged |
| E25 (both Unicode rows) | no, it never calls `Read` | options accepted, token address on the listed host | unchanged, green |
| Server tests: `SignInFakes.cs:101`/`:114` (every server sign-in cell), `PanelPhoneSignInCellTests.cs:1164` (PD cells), all on `https://login.example.test/` | yes | accept | unchanged; the Step 5 whole run is the proof |
| Server `EntraAuthorityCellTests` EA01 (ASCII `...evil.example`) | no, the constructor refuses | refused naming its key | unchanged |

No test pins the OLD refusal at `:81` for a Unicode authority. The scan of `uFF4C`, `u043E`, `u3002` and `xn--` over `tests/` and `src/` hit only E19 x2 and E25 x2 in Entra. The other hits are UniversalPrint `UserMatchTests.cs:51` and Lab `xn--` rows, and neither project reaches `EN`.

## Security (stamp rule 8)
Only the server's operator sets the authority host. `Suite:Entra:Authority` comes from host configuration (`SuiteHostOptions.cs:38`, read at `:103`). It goes to `new EntraOptions` (`LibraryWiring.cs:138`-`:160`); otherwise the cloud preset (ASCII, `EntraOptions.cs:113`-`:114`) is used. A library caller constructing `EntraOptions` directly is the only other path. The key appears nowhere else in `src/` except as a name in `SignInRoutes.cs:65`, so there is no admin or HTTP path that sets it.

Every value passes the constructor gate (`:45`): its lower-case IDN host must equal `login.microsoftonline.com` or `.us`, or end in `.test`. After the fix, the expected issuer is built from that same gated IDN form. So for every accepted Microsoft configuration, the expected issuer is byte-equal to the one the ASCII configuration of the same listed host yields today.

The newly accepted cases are exactly these:
- Unicode forms of a listed host. These were admitted by the constructor but failed every sign-in; this is the ruled case.
- `.test` lookalike hosts accepting their OWN `xn--` issuer. These are reserved names, and reaching one needs the operator's configuration, DNS and trust store.

The token's issuer is still compared ordinally, and the aud, tid, nonce and oid checks are unchanged. The token's origin is the TLS request to `TokenAddress`, which already used the IDN host (E25: `TokenAddress.IdnHost`). The trusted server is therefore unchanged, and no path refused before opens beyond the ruled case.

## Sidecar lines for `stamp_check.py <kit>` (run 08:00, rc 1 with no sidecar: 15 claims listed; I wrote no sidecar file, since the commission allows two files only; Tuesday may paste these)
```
64037555 | awk NR==20 EN/IdTokenReader.cs at ebfddddb -> "internal static IdClaims Read(string idToken, EntraOptions options, string? expectedNonce)"
9233f3b1 | awk NR==8 EN/Datasec.Suite.Identity.Entra.csproj at ebfddddb -> <InternalsVisibleTo Include="Datasec.Suite.Identity.Entra.Tests" />
66006252 | grep -n 'ObjectId = ' ET/EntraFakes.cs at ebfddddb -> 26 (literal exists); E26's read of it PREDICTED (never run)
8c67986a | as 66006252 (E27 (b)); PREDICTED
e08f0cb8 | as 66006252 (E28); PREDICTED
23a65ff7 | grep -n 'Authority = new' ET/EntraFakes.cs at ebfddddb -> 28: "https://login.example.test/"
b853c37a | grep -n 'EntraException Refused' EN/IdTokenReader.cs at ebfddddb -> 103: new(EntraError.IdTokenRefused)
b964a369 | grep -n -F 'Good(string? nonce)' ET/EntraFakes.cs at ebfddddb -> 205; its iss = Synthetic.Issuer (:31, :209)
7acbac60 | ls <project>/.tools | grep -c -i b2875a -> 0 (control b2855b -> 1)
e4b659f5 | verb, not a literal: the drafter's own grep -n prints are the lines above
bd3e76ab | standing identity line (DRAFTER_RULES), nothing to match
c822fdb1 | standing identity line, nothing to match
17538f29 | the seat prints it; output UNMEASURED by design (no commit exists)
26d0efaf | grep -c -F 'ContextTests.N08' tuesday/DRAFTER_RULES.md -> 1 (the 204 signature, RELAYED from :105)
7dd0483a | grep -c -F 'ContextTests.N14' tuesday/DRAFTER_RULES.md -> 1
```
Other literals I measured that stamp_check did not list:
- `words.py` on the frozen tests, the product lines and the subject plus body printed `WORDS: clean` (the tests were re-written with escapes first). `--control` printed `CONTROL FIRED: 13 of 13`.
- `hosted3.py` at ebfddddb printed `HOSTED ...: PASS` (`--total 5936 --rules 1172`, push run 48157291216). A first run with `--total 5909` printed `FAIL 4`; that was the control.

## Step inputs (MEASURED LITERALS rule 4)
- **Step 1:** makes the lane, the tool copies (`<src>` exists), the owned list, the message and the clone at S2.
- **Step 2:** uses BASE plus the Rules 2-3 text.
- **Step 3:** uses Step 2's tree plus Rule 1.
- **Step 4:** the JSON is written in Step 4 before its run, on Step 3's tree.
- **Step 5:** uses Step 3's tree.
- **Step 7:** `hosted3` takes Step 5's rules count.

No step needs a later step's file.

## UNMEASURED
- **Not compiled.** Nothing was built or run in OXPd, and no lock was held. So E26-E28, the new `:81`, and the three mutant NEW texts are uncompiled (CA1308 on `ToLowerInvariant` is DERIVED absent, because `:45` builds with 0 warnings).
- **Not measured on this platform.** Whether .NET's `IdnHost` of the Cyrillic host starts `xn--` (E27 (a) is the control). Whether `AbsoluteUri` keeps the Unicode host (RELAYED; E26 (a) is the control).
- **Predictions not checked.** The mutant red sets. Whether `IdnHost` of an uppercase ASCII host is lower-case before `ToLowerInvariant`.
- **Not read.** The Jira master list, panes, the X386/X388/X389 STATUS files (their partition comes from their kits only), and the `dotnet --version` output.

## Outside the fences
None. I wrote:
- the kit and this report, in `tuesday/briefs/`
- in the scratchpad `b2875/`: GET contents, a GET tarball with `certificates`, `*.key`, `*.pem` and `*.pfx` excluded, two hosted3 output folders, and the frozen-text files

Every `gh` call was `-X GET` under the OXPd_2 `GH_CONFIG_DIR`. No `cd`, no git verb in any project repo, no credential file opened. The card was not read by me; its text is Tuesday's printed copy in the commission.

DRAFTER B2875: DONE
