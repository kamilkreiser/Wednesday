STARTABLE: YES (on two conditions: Stamp S4 confirms Q1 "a" and Q3 "a" in words. Either answered otherwise makes it NOT STARTABLE as drafted.)

# B2259 DRAFTER REPORT: kit X125, OXPd lane N1 (sign-in wired on the OXPd 1.x route)

Read-only drafter (Opus) for Tuesday s342, commission `tuesday/briefs/2026-11-29_B2259-B2261_OXPD-N1-N2-N3-KITS_COMMISSION.md`, section B2259 only. `DRAFTER_RULES.md` read whole. Clocks by `date`: first `Sun 29 Nov 2026 20:48:10 AEDT`; GitHub reads 20:48:36 to 21:11:42; writing started 21:04:00; the last kit edit 21:12:46.
**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md`, 105347 bytes, sha256 `94b742b647b9519f78c423c14b2f8710f181623ffe155df21e304634365648a6`. Sidecar `.measured`: 195 lines. `stamp_check.py <kit>` printed `195 claims, 195 measured, 0 not measured` and exited 0.
**Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s342/d2259/`. It holds `tree.json`, the raw files in `src/` and `tests/`, `facts.py` with `facts.out`, `count_cells.py` with `count_cells.out`, the hosted reads, `fill_measured.py`, and `seat-tools/` (five tools, byte copies).

## BLUF
1. **Q1 (STOP-CLASS) is settled by HP's text in the library copy, with file and line.** The device sends the context id as the HTTP header `OXPd.AuthenticationContextId`. It comes on the prompt page's INITIAL request only.
   - Source: `/Volumes/DEV-Working/Datasec/Friday/2026-11-19_oxpd-friday-work-and-library/OXPd/OXPd1-NET-Java/Docs/oxpd-authentication-service-specification.md:148`. HP's words: "The initial request will include an OXPd.AuthenticationContextId header, in addition to the usual OXPd.UIContextId header."
   - Three other HP sources agree:
     - The 1.8.4.1 package's `OXPdLib-1.8.4.XML`. Line 32994 is `BrowserTargetCommon` and line 1554 is `userPromptTarget`. Lines 33302 and 33303 are the example request: `OXPd.UIContextId: ...` followed by `<Other OXPd Context IDs may be included here>`. Its 45 IPQFS macros include none for an authentication or server context id.
     - The browser specification, line 577: the JavaScript attribute `window.OXPd.AuthenticationContextId`.
     - HP's demonstration prompt page `UserPrompt.aspx.cs`. Line 27 reads the header. Lines 37 to 40 say the server context id reaches the page only through the IPQFS.
   - The project's design says the same at `02_architecture.md:516`.
   - **The landed writer registers no IPQFS and no server context id** (`Oxpd1Writer.cs:896` to `:903`). So the page gets a GET carrying the header, and nothing else names the context.
2. **The caveat Tuesday must weigh for Q1.** The explicit sentence is in HP's portal specification (`Docs/`). That file is not inside the 1.8.4.1 package.
   - **The 1.8.4.1 package itself never names `OXPd.AuthenticationContextId`.** `grep -r -l -i -F` over the package found no file; the control `OXPd.UIContextId` was found in at least five files.
   - Its CHM, `OXPdLib/DotNet/Help/OXPdLib-1.8.4.chm` (4024511 bytes), is compressed and was NOT read. No extractor is on this machine, and none was installed.
   - My reading is that HP's documentation does settle the question. If Tuesday reads "pinned 1.8.4.1 documentation" strictly as the package only, the kit is NOT STARTABLE, and S4 says so.
3. **Q3 (STOP-CLASS, found while drafting): the user's name and e-mail.** Entra's public API gives only the object id: `EntraUserGrant.ObjectId` at `:35`; `IdClaims(string ObjectId, string TenantId)` is `internal` at `IdTokenReader.cs:107`. Q7 forbids an Entra edit.
   - Default: one Graph `GET me?$select=displayName,mail,userPrincipalName` at the callback, through the landed `GraphClient`, under `User.Read`.
   - Alternatives: wait for N5, or answer with the object id as the user name.
4. **The lane:**
   - The Agents `Succeeded` answer, carrying the UPN, name, e-mail and session handle as HP's `opaqueAuthenticationToken` (02:513), validated against the committed xsd.
   - Prompt-page and callback routes over `EntraSignIn`.
   - The post-prompt handler and the sign-out handler over the landed `TokenBroker`.
   - The 1.x route behind `Oxpd1CheckedAgentEndpoint`.
   - `EntraTokenRefresher` wired.
   - About 20 paths in the four owned folders. One `ProjectReference`, and two lock files change by one project entry each.
   - Cells: G10 to G12 and S01 to S19 are new; A05, A07 and W10 are rewritten; A01 to A10 get the credential. 18 frozen mutants.
5. **Form difference (Q8): no prototype.** THE CODE, THE NEW CELLS and THE MUTANTS are frozen by name, behaviour and expected red cells. The seat writes the code, the cells and the mutant rows file before its green run. A prototype of this size (two projects, three routes, a flow, about 30 cells) did not fit a drafting window.
6. **Two real gaps go FOR RECORDS:**
   - The landed record registers `enableSignoutNotification` false (`Oxpd1Writer.cs:903`).
   - The record carries no network credential.
   - So, until the writer's lane lands both, a real device's post-prompt will be answered `401` by the newly checked route.

## FACTS RE-MEASURED (instrument named)
- **The origin** (`gh api -X GET`, project `GH_CONFIG_DIR`):
  - main is `e0419ca0a8fbab3152d61b56710c32c948ab2896` (PR 81).
  - Open pull requests: 0.
  - `matching-refs/heads/b2259`: 0 rows.
  - `.private` and `.permissions.push` are both `true` (21:11:42).
  - The branches `b2239/x122-mailflow-slice2` and `b2240/x123-teams-slice3` are on the origin (`matching-refs/heads/b22`).
- **The tree of `e0419ca0`** (`git/trees?recursive=1`): 1085 entries, 849 blobs, `truncated False`.
  - The four owned folders hold 44 files: Server 15, Server.Tests 9, Agents 12, Agents.Tests 8.
  - `src/Datasec.Suite.Server/Oxpd1` holds 2 entries; the control `Oxpd2` holds 4.
- **BASE's push run** (`hosted3.py`; tools copied byte-equal from `fleet/state/s340/d2239/seat-tools`, checked by `cmp`):
  - With `--total 3186 --rules 849 --skipped-linux 4 --skipped-windows 21 --unit 117 --floor 117 --hardened-scan --guard-linux 30 --guard-windows 31` it printed `HOSTED e0419ca0...: PASS`, rc 0.
  - The control `--total 3187` printed `FAIL 4`, rc 1.
  - The logs hold GUARD 30 and 31, RULES 849 and `Ran 117 tests`.
- **The cell census** (`count_cells.py`, indented pattern):
  - Server.Tests: Fact 30, Theory 9, InlineData 31, column-1 0.
  - Agents.Tests: Fact 17, Theory 17, InlineData 128, column-1 0.
  - The executables' `Total:` is not measured (no test run). Step 1 prints it.
- **Every `file:line` in the kit** was printed by `facts.py`, 94 pointers, each found by a substring search. Three are found twice, and the kit uses the right one: `authenticationInfo` (`:159` and `:202`) and the two XML-doc example lines (17388/17389 and 33302/33303).
- **Toolchain:** `.tools/dotnet/dotnet --version` printed `10.0.404`; gitleaks printed `8.30.1`. Runner v3 sha256 is `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28`.
- **Machine, 21:00:31:** load `4.32 10.56 14.82`; `heavy-slots` holds `2\n`.
  - Panes `Datasec/OXPd2-R353` (%728) and `Datasec/OXPd2-X124` (%713). The X124 seat's folder `.tools/b2245-x124` exists.
  - `<lane>` `.tools/b2259-x125` is absent.
  - X125 appears in the commission only. The underscore-aware scan's control fired.
- **The landed cells this lane must change:** `A05` (`AgentRouteCellTests.cs:108`, which expects 500 on the prompt calls); `A07` (`:156`, `Assert.IsType<NotWiredAgentHandler>` at `:163`); `W10` (`CompositionCellTests.cs:172`, `Assert.IsType<NotWiredTokenRefresher>` at `:178`). And every A-cell, because the route now demands a credential.
- **The Server's lock file already holds** `datasec.suite.graph`, `datasec.suite.secrets` and `datasec.suite.sessions` (lines 28, 53 and 56). These are Identity.Entra's three references. So adding Entra should add one project entry and no package. This is DERIVED; the seat proves it at Step 3.

## D-DECISIONS (each Tuesday's default; the kit's D1 to D14)
- D1: the context id is taken from the header only, as one nonce-rule value.
- D2: the flow's binding: 64 contexts for 10 minutes, mirroring `EntraOptions`.
- D3: the start is a `302` to `SignInStart.Address`, limited to 6 per caller per 60 s.
- D4: the callback: the state is removed first and the code redeemed once; `error` means Canceled.
- D5: Graph `me` (Q3).
- D6: the user values and HP's bounds.
- D7: the post-prompt answer.
- D8: the pre-prompt answers Continued.
- D9: sign-out through `broker.SignOut`. The landed record never enables it.
- D10: the checked endpoint on the route; the hash store is `SecretStoreCallbackHashStore`.
- D11: the refresher, and the landed `SuiteHttp` client as the token client.
- D12: three `Suite:Entra:*` settings, with the redirect URI built from `Suite:HostName`.
- D13: the fixed closing page with a hash CSP.
- D14: the named limits. Above all, no device binding is possible without an IPQFS.

## Q-QUESTIONS FOR TUESDAY (each with a default)
- **Q1 (STOP-CLASS): the prompt page's context. Default a:** settled as cited (spec :148; the 1.8.4.1 XML documentation agrees; the CHM is UNREAD). Alternative: NOT STARTABLE until a device run prints the page's first request.
- **Q2: scope. Default:** one seat, both halves.
- **Q3 (STOP-CLASS): the user's name and e-mail. Default a:** Graph `me` under `User.Read`. Alternative b: wait for N5. Alternative c: the object id as the user name.
- **Q4: the prompt page form. Default:** a redirect to Microsoft's page, as plan cell (b) says. The design's QR page (02:517) is not built.
- **Q5: the user name. Default:** the UPN as given, without HP's DOMAIN\username standardisation.
- **Q6: the start limit. Default:** 6 per caller per 60 s.
- **Q7: the idle timeout. Default:** 330 s (02:528).
- **Q8: the kit form. Default:** no prototype; the seat writes the code and the rows file, frozen before green. Alternative: a re-draft with a prototype.
- **Q9: device binding. Default:** a named limit. Alternative: STOP until the writer's lane adds an IPQFS carrying `$DEVICE_ID$` or a per-device server context id.
- **Q10: names and window. Default:** `b2259/x125-n1-signin-route`; READY at Step 0 + 360 minutes, push at Step 0 + 330; G1, round 1 of 2; Opus.

## CHAIN INPUTS (Drafter Rules, MEASURED LITERALS item 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit and the Stamp slots S2, S3, S4 and S8 | Tuesday's stamp |
| 1 | `<src>` (5 files and `heavy.py`); `<repo>`'s local values; the origin; BASE's push run; `<d>/count_cells.out` | the drafter's scratch (exists); `<repo>`; GitHub; BASE |
| 2 | the files at BASE; 02 and C1 (read only); plan B2258 | Step 1's clone; the project's folders; the briefs folder |
| 3 | the restored and built clone; THE CODE and THE NEW CELLS | Step 1; the kit |
| 4 | the green tree; `mutants_c3.py`; the rows file, written inside Step 4 before its run | Step 3; Step 1; Step 4 |
| 5 | the green tree with mutants undone | Step 4 |
| 6 | the staged tree; `words.py`; the seat's checks script and commit message | Step 5; Step 1; Step 6 |
| 7 | the commit; `origin/main`; `run_step.py` and `hosted3.py` | Step 7 (a); the fetch; Step 1 |

## UNMEASURED
- How an M577 frames the prompt page's request, follows a 302 off-origin inside the prompting browser, sends its callback credential, and answers a 401.
- How Microsoft Entra and Graph answer any call (the token answer, `me`'s shape, the `User.Read` need).
- The test executables' totals at BASE.
- The release guard's file counts after Identity.Entra joins the published server. DERIVED: one more file per leg.
- Whether the non-locked restore of Step 3 needs the network. DERIVED: no new package.
- What the 1.8.4.1 CHM says.
- Every PREDICTED colour in the kit.

## OUTSIDE THE FENCES (disclosure)
- **I ran one dotnet program:** `'<project>/.tools/dotnet/dotnet' --version`, a version read, before I noticed the commission's "no dotnet ... run by YOU". No build, test, restore or lock.
- **NAS library reads beyond single cited files.**
  - I ran `grep -r -l -i -F` over the 1.8.4.1 SDK package folder only: two searches, under 15 s, read only.
  - I ran `find ... -iname '*.chm'` over `SDK/`.
  - The project's CLAUDE.md says to open the path a report cites and never to search the whole library. These two searches were narrower than the whole library, but wider than one file.
  - `Source_Documents/` and `4_Credentials/` contents were not opened (only `GH_CONFIG_DIR` was pointed at).
- **My writes:** only the kit, its `.measured` sidecar, this report, and the scratch folder (including byte copies of five Tuesday-tree tools into `seat-tools/`). Nothing was written in the project folder, GitHub, Jira, Azure, cards or mail. No HTTP to any hosted host.
- **`hosted3.py` ran three times.** It reads job logs by `gh api -X GET` only, under the project login.
- **Kit text:** it names no person and holds no card id (an underscore-aware scan with its control fired; 0 card ids). It quotes the product owner only as "the product owner's".
- **Not read whole:** the template kit B2239 (read in sections: head, BLUF and authority, facts, work, tools, heavy, holds, stamp); `02_architecture.md` (lines 500 to 535 only); C1 (the cited ranges); every other Analysis file except the A1 grep; Oxpd1AuthenticationAgent.cs lines 300 to 554 (only grepped); `TokenBroker.cs` and `GraphClient.cs` (only grepped).
- **Read whole:** the commission; `DRAFTER_RULES.md`; plan B2258; OXPd `CLAUDE.md`; CLARIFICATIONS C-111 to C-116; `AgentHandlers.cs`; `AgentRoute.cs`; `ServerHost.cs`; `Oxpd1CheckedAgentEndpoint.cs`; the Callbacks README; the Server README; the Entra README; the auth spec lines 40 to 70 and 108 to 216.
