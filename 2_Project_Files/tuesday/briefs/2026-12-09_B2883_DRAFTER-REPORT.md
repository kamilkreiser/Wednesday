# B2883 drafter report: kits X395 (B2883A) and X396 (B2883B)

Drafter: in-session agent for Tuesday s507, 2026-12-09, Datasec / OXPd_2 only. Model claude-opus-5-5. Nothing was compiled, run, pushed or launched; no file written outside the three named outputs and the scratch dir (`/private/tmp/claude-501/s/070793710568/scratchpad/b2883/`, empty). Code read from B2881's extract of e1fca7a8 (read only) and by `gh api` GET.

## BLUF
- **Kit A (X395, Server dir):** the phone entry makes a `PhoneLink`, the QR is `https://<HostName>/p/<link>` via `LinkQrPng`, and every `DeviceCode` reference leaves `PanelPhoneSignIn.cs` and `ServerHost.cs`. **S1+S6 are NOT coherent alone** (the QR's link is 404 until S2; nothing completes until S4). The smallest coherent kit is S1-S4 together; too big for one seat kit. Kit A therefore names **INT-1** (main shows a QR to a 404; no lab redeploy until S4) for the gate to accept (Q1, default accept). The device-code path it removes is already refused live (530035), so no working path is lost.
- **Kit B (X396, Hub dir):** a one-line script change. Past its last poll (5:15 after load) the page goes to `HubPaths.Phone` instead of `HubPaths.Prompt`. The host then draws the waiting page again (a fresh count) for a spent link, or the end, which returns to the start after 10 s. **This keeps Kam's ruled behaviour (DERIVED, Q1):** an unspent QR still ends at the host's 5:00. The cap was Tuesday's B2827A ruling 2, not Kam's.
- **Coupling (disjoint dirs, one runtime contract):** Kit B re-arms only if the Server draws a spent (Away) link's page with the script. Kit A Rule 3 does this (`end` = start + LinkLife + AwayLife), and C25 plus mutant mAwayAtLinkLife pin it. Either kit can land first. Neither edits the other's directory, and Kit B changes no public Hub member.
- **Main moved during drafting:** e1fca7a8 -> **bc33a0fb** (PR 269, X391, merged 2026-12-08T23:41:06Z). Its two files are only `src/Datasec.Suite.Identity.Entra/IdTokenReader.cs` and its tests. No owned path of either kit changed, so every WHY line holds.
- Sizes: Kit A 11719 B, Kit B 10733 B. Both are over the 6-10 KB band (deviation D6). Non-ASCII bytes are 0 in both.

## Lines re-measured
MEASURED (at e1fca7a8, extract, or GET this session):
- `SV/Oxpd1/PanelPhoneSignIn.cs`: `:90-91` `_signIn()` then `signIn.StartAsync`. `:95` waitEnd = now + `PhoneSignInPage.WaitLife`. `:96` entry with `PhoneSignInView`. `:118` `Task.Run(WaitAsync)`. `:35` `Lifetime = DeviceCodeUserSignIn.MaxWait + 5 min`. `:164-170` QrAddress (verification URI). `:402` `Max-Age=900`. `:497` `catch (DeviceCodeException)`. `:526` RenderWaiting. `:547` `QrPng(address)`. 738 lines.
- `SV/ServerHost.cs`: `:8` using DeviceCode. `:107` factory. `:207`, `:211-214` the phone routes. `/usr/bin/grep -c -i devicecode` reads 2 in ServerHost.cs, 11 in PanelPhoneSignIn.cs, and 1 in `SV/README.md` (the Rule 6 control).
- `SV/Oxpd1/PhoneLink.cs`: `:70` LinkLife 5, `:73` AwayLife 10, `:76` MatchLife 2, `:105` ExpiresAt, `:163` Create, `:173` Find, `:198` TrySpend, `:239` TryHold, `:301` End. `PhoneLink` is used in Server src by its own file only (grep -l -w).
- `HB/PhoneSignInPage.cs`: `:55` PhoneLinkWaitView ctor, `:137` WaitLife 5 min, `:140` PollInterval 3 s, `:143` PollMargin 15 s, `:149` MaxPolls 105, `:167` cap load `HubPaths.Prompt`, `:175` onload `HubPaths.Phone`, `:195` ReturnLine to Prompt, `:224` RenderEnded, `:247` RenderLinkWaiting, `:295` LinkQrAllowed, `:313` LinkQrPng.
- `HB/README.md:31` is the cap sentence (X365's `:30` has moved by one). The "not served yet" lines are `:39` and `:51`. `SV/README.md:307` is the script sentence. The phone block is `:287-317`, with table rows `:33-37`.
- `SV/Panel/PanelRoutes.cs:384` reads `SuiteHostOptions.HostName`. The rig's host name is `printsuite.example.test` (`ST/CompositionRig.cs:20`).
- `ST/PanelPhoneSignInCellTests.cs`: 26 `Fact|Theory` lines (C01-C22, PD01-PD04), 1355 lines. It is the only test file naming `PanelPhoneSignIn` or the phone entry (grep -rl). `PhoneEntra.Starts` and `.Polls` are at `:1096`, `:1098`.
- `HT/PhoneSignInPageTests.cs`: P02 `:96` (exact script at `:120-143`, the cap line `:126`), T01 `:172`, T02 `:191`, T03 `:211`, T04 `:238`. `T05_` count 0. The only script pins naming `/panel/hub/sign-in` are in this file (grep over src and tests).
- `LinkOf` already exists as a private helper in `ST/CellWatch.cs:289,445,460,513`. Kit A's prior-work check therefore uses `FindLink` (0 in src and tests). The control is `TrySpend` in 2 files.
- GET: open PRs at 10:48 none (269 merged). `matching-refs/heads/` b2883, b2883a and b2883b read 0. Control b2836 reads 4. Branch names matching phone, link or qr: 13, all of landed or closed lanes (x319 to x384). PR 242 was merged 2026-12-08T12:48:42Z (e23abb9d, renderers only). The tools in `<src>` (s487/d2830/kit-tools-a) hash the same as X391's S6 (shasum this session).
- `.editorconfig` has no `dotnet_diagnostic` lines, and the build props set no `EnforceCodeStyleInBuild`. So an unused private `OpenAsync` should not warn (DERIVED). Kit A still makes a warning a STOP question.

DERIVED:
- After Kit A the page re-arm works: Away keeps `end` > now, so `RenderLinkWaiting` draws the script, not the 5 s refresh.
- Each mutant's red set (below).
- B's no-conflict reading of the 5-minute rule.
- INT-1 harmlessness (no route reads a link by text).

RELAYED:
- Kam's 19:10:56 words, the "No flicker" card and the back-to-start card (Tuesday's B2820 and B2827 commissions). Not yet in CLARIFICATIONS: X358 STATUS line 14 says so, and grep of CLARIFICATIONS for "QR" near minutes after line 4200 found no such entry.
- Hosted total 5941 and rules 1172 at e1fca7a8 (X391 kit S2).

PREDICTED:
- Hosted at bc33a0fb: 5941 + 4 (E26, E27, E28 x2) = **5945**, rules 1172.
- Kit B hosted 5946.
- Kit A: the hosted total moves by the Server Total change. Removals C05, C18, C19 (3 tests). New C23-C26 (4). Theory row changes in C06 (7 -> 4 rows) and C07 (3 -> 2 rows). Net PREDICTED: -3 + 4 - 3 - 1 = **-3**, so **5942** if Kit A lands alone on bc33a0fb. The seat measures it.

## D-decisions (drafter's, for Tuesday's stamp)
- D1 Kit A keeps S1+S6 scope with INT-1 named, rather than widening to S1-S4 (Q1 b offered).
- D2 Kit A adds two internal seams: `LinkOf` (independent truth for the QR mutant; a QR test that derives its expectation from the QR path cannot catch a wrong link) and `FindLink` (needed by S2 anyway).
- D3 Away's page `end` = start + LinkLife + AwayLife (an upper bound; the host's Tick ends the link at the true spend + AwayLife).
- D4 Matching and Matched map to the Refused end with `End()` until S4 (fail closed; C26).
- D5 Binder cookie Max-Age 900 -> 1320 (the 17-minute link path outlives 900 s; Q2).
- D6 Kits run over 10 KB: the 26-cell census, INT-1 and the standalone chain could not be cut further without dropping a STOP.
- D7 Kit B fixes the cap's target, not the cap's length. A longer script or a per-page cap would need a new route (Server dir) or an attribute read on an untested ES5 browser.
- D8 Kit A's README Rule 8 makes `SV/README.md:307` count-free, so it stays true whichever kit lands first.
- D9 Both kits reuse X391's tools dir (same sha256 as its S6).

## Q-questions (each with a default; the kits carry them)
- A-Q1 INT-1: (a) accept with the deploy hold / (b) widen to S1-S4.
- A-Q2 cookie: (a) 1320 / (b) 900.
- A-Q3 QR while Away: (a) drawn / (b) 404.
- A-Q4 mutant compile error: (a) STOP question.
- B-Q1 the 5-minute rule: (a) it bounds the unused QR, and a spent link waits up to AwayLife / (b) 5 min absolute, so kit B is not needed.
- B-Q2 no entry at the cap gives 403 SignInAgain with no return line: (a) accept (the printer's own inactivity time-out; RELAYED 60 s, CLARIFICATIONS line 4060) / (b) STOP.
- B-Q3 mutant compile error: (a) STOP question.
- **For Tuesday, not in a kit:** S5(a) (12 vs 10 minutes) still needs a value ruling before S4.

## Census tables
**Kit A, `ST/PanelPhoneSignInCellTests.cs` (26 cells at BASE; verdicts PREDICTED)**

| Cell | What pins device code today | Verdict |
|---|---|---|
| C02 C03 C13 PD04 | nothing (C02 and C13 already assert 0 starts) | KEEP |
| C01 | `Entra.Starts` 1, device-code scope, Max-Age=900 | AMEND |
| C04 | Starts 1; the right binder's page holds the user code | AMEND |
| C09 C12 C14 C20 C21 C22 PD01 PD02 PD03 | `Entra.Starts` counts | AMEND to 0 |
| C17 | `AssertWaitingAsync` pins the user code; `SourcesAsync` | AMEND (5:00 timing holds: LinkLife 5, Tick `>=`) |
| C06 | 7 rows driven by device-code polls | REWRITE (4 link rows) |
| C07 | QR of Microsoft's address, off-list row | REWRITE (link, no-binder) |
| C08 | "starts no second code", grant tail | REWRITE (resume keeps the link) |
| C10 | device code, tokens, grant | REWRITE (link text in no log, header or body) |
| C11 | linked sources | REWRITE (a replaced link is Refused) |
| C15 C16 | grant and decline through device code | REWRITE (spent: 404 and waits; declined end) |
| C05 C18 C19 | grant to session; code shorter than 5 min; late grant | REMOVE (device code only; S4 owes successors) |
| new C23-C26 | no Microsoft call; QR = issued link; Away keeps script; Matching fails closed | ADD |

**Kit B, cells naming the cap or the start page**

| Cell | Verdict |
|---|---|
| HT P02 (exact script) | AMEND `:126` |
| HT T04 (cap to start) | REWRITE (cap to phone page, 2 loads) |
| HT T01 T02 T03 | KEEP |
| HT T05 | ADD |
| ST C07 (served script equals `PhoneSignInPage.Script`) | KEEP (by reference) |

**Mutants (PREDICTED reds):**
- A: mDeviceCodeStart reds {C23, C01, and every Starts-0 cell}. mQrOtherLink reds {C24, C07}. mAwayAtLinkLife reds {C25}. mReplacedLive reds {C11}.
- B: mCapToStart reds {T04, T05, P02}. mCapStays reds {T04, P02}. mImageToStart reds {T05, P02, T04}.

## Security paragraph (Kit A, stamp rule 8)
**Create:** a link is made only by `POST /panel/entry/phone` over HTTPS, for a device the table holds and whose panel key it proved. The limits are 6 per device per window, 32 held, one per device; a new link ends the old one. **Read:** the link leaves the server only as the QR PNG, served to the holder of that entry's binder cookie (`__Host-`, Secure, HttpOnly, SameSite=Lax). It never appears as page text, a header, a log line or an exception text. Anyone who can see the printer screen can scan it. That exposure is the design's; from S2 on it is guarded by the phone key cookie and the printer's number match. **Reuse:** a link is spent once by `TrySpend`. In Kit A no route reads or spends a link by its text, so INT-1's link reaches a 404 only. **Lifetime:** Linked 5 min, Away 10, Match 2, entry 22, cookie 1320 s; in memory only, so a restart drops it. Every compare is fixed-time (`PhoneLink.Find`, the binder `Find`). **Kit B** adds no route, value or input. It changes one client-side navigation target to a route that already needs the binder cookie.

## Sidecar lines (`stamp_check.py`, run per kit this session: Kit A 15 claims, Kit B 16, 0 measured before these)
Kit A (`2026-12-09_B2883A_SEAT-X395_...md.measured`):
```
ee13e0f4 | sed -n 90,91p SV/Oxpd1/PanelPhoneSignIn.cs @e1fca7a8 -> "DeviceCodeUserSignIn signIn = _signIn();" / "DeviceCodePrompt prompt = await signIn.StartAsync(...)"
8b39f7f3 | sed -n 163p SV/Oxpd1/PhoneLink.cs -> "internal static PhoneLink Create(TimeProvider time)" (design literal; the seat's code)
9c9981de | sed -n 384p SV/Panel/PanelRoutes.cs -> "string? host = services.GetRequiredService<SuiteHostOptions>().HostName;"
1349b05e | sed -n 247p;55p HB/PhoneSignInPage.cs -> RenderLinkWaiting(PhoneLinkWaitView view, PanelProfile profile, DateTimeOffset now); PhoneLinkWaitView(DateTimeOffset expiresAt, bool codeFallback)
fe5a3906 | design name of Rule 3's local value; nothing printed (no instrument applies before the seat writes it)
b1ce32ca | sed -n 105p SV/Oxpd1/PhoneLink.cs -> "internal DateTimeOffset ExpiresAt { get; }"
0caa8ca7 | grep -n 'internal int Starts' ST/PanelPhoneSignInCellTests.cs -> 1096
5d2e6fb8 | grep -n 'internal int Polls' ST/PanelPhoneSignInCellTests.cs -> 1098
fc69ad3f | ls -d <project>/.tools/b2883a-x395 -> "No such file or directory" (10:4x)
32dc0774 | instruction to the seat (re-print by grep -n); WHY lines re-printed by the drafter with sed -n at e1fca7a8 (this report, Lines re-measured)
55b9b320 | grep -rn -w -c FindLink src tests @e1fca7a8 -> 0 everywhere; control grep -rl -w TrySpend -> PhoneLink.cs, PhoneLinkCellTests.cs
8d632351 | template wording from X391 Step 7 (identity rule); no literal output; X391 kit line read whole
e76ff688 | as 8d632351
77095d55 | as 8d632351
9801d689 | sed -n 198p SV/Oxpd1/PhoneLink.cs -> "internal bool TrySpend(string signInState, out string? phoneKey)"
```
Kit B (`2026-12-09_B2883B_SEAT-X396_...md.measured`):
```
5c7060c4 | sed -n 167p HB/PhoneSignInPage.cs -> "window.location.href = '" + HubPaths.Prompt + "';\n" +
ab601c84 | grep -n 'Prompt' HB/HubPaths.cs -> 14: public const string Prompt = "/panel/hub/sign-in";
55af7e4c | grep -F datasec-oxpd-qr-ended-return-to-start-1208 tuesday/briefs/2026-12-08_B2827_KIT-X365-QR-TIMEOUT-FIX-ROUND_COMMISSION.md -> line 10 (card = a "Yes, back to start after 10 seconds")
2b09bbdd | sed -n 195p HB/PhoneSignInPage.cs -> internal const string ReturnLine = "<meta http-equiv=\"refresh\" content=\"10;url=" + HubPaths.Prompt + "\">\n";
c73e96e1 | as 2b09bbdd
84704b4d | sed -n 175p HB/PhoneSignInPage.cs -> "window.location.href = '" + HubPaths.Phone + "';\n" +; HubPaths.cs:29 Phone = "/panel/hub/phone"
7fe9f33a | sed -n 35,48p HB/PhoneSignInPage.cs: 4 members (Declined, Expired, Refused, Mismatch)
9635f922 | sed -n 224p,236p HB/PhoneSignInPage.cs -> RenderEnded ... return Returning(...) (adds ReturnLine once; HT T03 pins it at BASE)
1e6b9f37 | as 9635f922
2afc675a | design: owned list of 3 paths under HB/ and HT/ (no instrument before the seat's diff)
91af4fe1 | as 2afc675a
0aca84ce | ls -d <project>/.tools/b2883b-x396 -> "No such file or directory"
cc5100a6 | as Kit A 32dc0774
0dfd4b5b | as Kit A 8d632351
50bed31e | as Kit A 8d632351
ba9719ee | as Kit A 8d632351
```
Tuesday writes the sidecars at the stamp (this drafter writes only the three named files). Every stamp_check id was recomputed after the last kit edit.

## UNMEASURED
- Every compile, cell, mutant red and Total in both kits (nothing was built).
- Whether the M577 follows a 5:15 load to `/panel/hub/phone` and redraws without a visible flicker.
- How the printer shows the 403 page.
- Whether a phone resolves and trusts the host (S9).
- That the authorization-code grant passes security defaults live (S11).
- Hosted totals at bc33a0fb (PREDICTED only).
- Whether `OpenAsync` left uncalled warns under the CI build.
- The pane and slot state (S3) and Kam's B-Q1 reading.

## Deviations
- D6 (size).
- One command used `cut -c` on a grep listing (CLARIFICATIONS scan). The advisory fired. No absence was concluded from it: the ruling's absence rests on X358 STATUS line 14 plus a line-number grep.
- One sed invocation failed on BSD syntax and was re-run with `cat -n | awk`. No stderr was discarded.

DRAFTER B2883: DONE
