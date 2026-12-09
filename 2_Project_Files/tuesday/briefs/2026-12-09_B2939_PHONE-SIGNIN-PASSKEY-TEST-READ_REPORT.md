# B2939 REPORT: can Kam test a PASSKEY through OXPd's phone sign-in by link?

Read-only agent for Tuesday s519, 2026-12-09. Datasec / OXPd_2 only.
Source: datasecau/OXPd_2 main **3ab03792a5910d6c2497f4a7fd18379ebf4e8b90** (GET `commits/main`: PR 279, 2026-12-09T08:15:49Z; same sha as Tuesday's last read). Files read by GET `contents/<path>?ref=3ab03792...` piped to `cat -n`. Every file:line below is at that sha.
Marks: MEASURED (read here), RELAYED (from a seat record, cited), DERIVED, UNMEASURED.

## 1. VERDICT

**PARTLY.** On main, the phone half runs as live routes as far as Microsoft's passkey sign-in and the callback: the phone ends on a page with a number to tap. The hop after that is missing: the printer's number pick, the redeem of the code and the opening of the session (`/panel/hub/phone/match` has no route). So no phone sign-in can finish on main. Two things also stop a test **today** that the code cannot fix:
- The lab server still runs image `datasec-suite-server:a6245b774fd7` (PR 239), from before the link routes. Its redeploy kit X408 is HELD.
- The test account's passkey has to be enabled and registered in tenant ec01829b. Whether it is: UNMEASURED.

Plainly: once main is deployed and a passkey is on the test account, Kam can prove the passkey sign-in on his phone. The printer will then show a "not finished" end and will not open the apps.

## 2. Route map (main 3ab03792)

| # | Hop | file:line | State |
|---|---|---|---|
| 1 | Printer's second home-screen button POSTs to `/panel/entry/phone` (device + panel key, no token) | map `src/Datasec.Suite.Server/ServerHost.cs:207`; `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs:435-474` (EntryAsync), `:477-512` (StartAsync: needs `Suite:HostName` `:479`, per-device bound `:493`, `phone.Start` makes the one-time link `:502`, binder cookie `__Host-dsphone` `:511`, 303 to the page) | LIVE route (PR 274) |
| 2 | Printer page `/panel/hub/phone` shows the link-waiting screen and QR | map `ServerHost.cs:211`; `PanelPhoneSignIn.cs:515-548` (Linked/Away draws `RenderLinkWaiting` `:532-534`); QR `/panel/hub/phone/qr` `ServerHost.cs:212`, `PanelPhoneSignIn.cs:551-567` (PNG of `https://<Suite:HostName>/p/<link>` `:555`); script `ServerHost.cs:213`, `:592-599`; state image `ServerHost.cs:214`, `:570-589` | LIVE routes |
| 3 | Phone opens `GET /p/{link}` (printer name, warning, one "Sign in with Microsoft" POST form, no action) | map `ServerHost.cs:215`; `src/Datasec.Suite.Server/Oxpd1/PhoneLinkRoutes.cs:66-85`; renderer `src/Datasec.Suite.Panel/Hub/PhoneLinkPage.cs:80` (PathPrefix `/p/`), `:111` (RenderLink) | LIVE (PR 276) |
| 4 | Phone taps Sign in: `POST /p/{link}` refuses a cross-site post (`PhoneLinkRoutes.cs:97-101`, `:172-182`, PR 277); spends the link once and starts the Entra sign-in (`:109`, `EntraSignIn.Begin(null)`, so no login_hint); 302 to Microsoft + cookie `__Host-dsphonekey` (Max-Age 600) | map `ServerHost.cs:216`; `PhoneLinkRoutes.cs:88-132` (302 at `:119-124`); 503 "not finished" at Entra's pending bound or a refused setting `:111-114` | LIVE |
| 5 | Microsoft authorize request: `{authority}{tenant}/oauth2/v2.0/authorize` with `client_id`, `response_type=code`, `redirect_uri`, `response_mode=query`, `scope`, `state`, `nonce`, PKCE S256, **`prompt=login`**, `login_hint` only when given (never on this path) | `src/Datasec.Suite.Identity.Entra/EntraSignIn.cs:56-117` (prompt `:111`, login_hint `:112-115`); authorize address `src/Datasec.Suite.Identity.Entra/EntraOptions.cs:54`. Client id from `Suite:Entra:ClientId` (`src/Datasec.Suite.Server/README.md:607`; `Composition/LibraryWiring.cs:135`). Redirect `https://<Suite:HostName>/oxpd1/signin/callback` (`LibraryWiring.cs:162`; README:613). Confidential client: secret from the store `entra/client-secret` (`LibraryWiring.cs:54`; README:619) | LIVE (the same code the on-panel sign-in uses). Microsoft's side is UNMEASURED here |
| 6 | **Passkey ceremony** at login.microsoftonline.com in the phone's own browser | Microsoft's page, not the repo | Not in repo. The tenant must allow it (section 3) |
| 7 | Callback `GET /oxpd1/signin/callback`: the panel table first, then a state that a spent link awaits goes to the phone branch | map `ServerHost.cs:205`; dispatch `src/Datasec.Suite.Server/Oxpd1/PanelSignIn.cs:328-351` (phone branch `:344-347`) | LIVE |
| 8 | Phone branch: `TryHold` (phone key cookie + exactly one `code`); key cookie cleared; Matching gives **200 with the number to tap on the printer**; anything else cancels and gives 403 "not finished". **The code is held UNREDEEMED** | `PhoneLinkRoutes.cs:138-164` (summary `:33-39`); renderer `PhoneLinkPage.RenderNumber` | LIVE |
| 9 | Printer page sees the change: the state image answers 200 once the link is no longer Linked/Away (`PanelPhoneSignIn.cs:579-588`, `LinkOf` `:141-147`); the script goes to the page; **Matching is drawn as the Refused end and the link is ended** | `PanelPhoneSignIn.cs:535-545` (comment `:536` "Refused, Matching and Matched: the look ended the link; the Refused end is drawn") | LIVE, but by design it ENDS the sign-in here |
| 10 | Printer number match `POST /panel/hub/phone/match` (field `pick`), then `PhoneLink.Pick`, then `EntraSignIn.CompleteAsync` (redeem + id-token check), then `OpenAsync` (broker, panel session, 303 `/panel/apps`); Cancel `POST /panel/hub/phone/cancel` | paths only: `src/Datasec.Suite.Panel/Hub/HubPaths.cs:41,44,47`; its summary `:5-9` "has no route ... for the three phone posts yet"; `ServerHost.cs` maps none of them (count of PhoneMatch/PhoneCancel/PhoneCode = 0, control `HubPaths.Phone` = 4); `Pick` exists at `src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs:276` but is not called in `PanelPhoneSignIn.cs` (count 0); `OpenAsync` `PanelPhoneSignIn.cs:608-646` is defined and never called (count of `OpenAsync(` = 1, its definition); `src/Datasec.Suite.Server/README.md:333-334` "The printer's pick of the number is not served yet: until it is, no phone sign-in completes, and the printer's page ends a link that holds a code." | **MISSING** (renderer `RenderMatch` only, PR 242, held for screen approval) |

Lifetimes (`PhoneLink.cs:70,73,76`): link 5 min, callback wait 10 min, match 2 min. Entra keeps a started sign-in 10 min (`PendingLifetime`, `EntraOptions.cs:94`, RELAYED B2881 S5). 10 + 2 is more than 10, so a late pick could fail at the redeem. This matters only after hop 10 is built.

PRs on the phone sign-in path (GET `pulls?state=all`, title filter phone/link/sign-in; each is closed with `merged_at` set):

| PR | Title | Merge sha |
|---|---|---|
| 242 | four screens as renderers | e23abb9d |
| 243 | link, in memory | 082de15a |
| 244 | QR page five-minute end | 36cfa7e3 |
| 254 | wrong panel keys spend none | af87ff32 |
| 256 | badge, ended pages | 0439e2ad |
| 258 | start bound, five wrong-key shapes | 610dc377 |
| 265 | short key | 73d3dd68 |
| 268 | sign-in cells | e1fca7a8 |
| 271 | past last poll, ask again | 586ff295 |
| 274 | **entry makes the one-time link + QR; device code off the button's path** | b17d6619 |
| 276 | **phone's link page, Sign in, callback holds the code, shows the number** | 898bfb32 |
| 277 | **link page refuses a cross-site Sign in** | 4249bea3 |

No later phone PR. 278 and 279 are contracts and the Action agent.

### Where it can run today
- **Hosted lab server:** Azure VM `oxpd2-mock-vm-server` in `oxpd2-dev-rg`, tenant ec01829b, subscription a6b8fe11. Host name `printsuite.mock.datasec-rd.com`. It has **no inbound path**: "no rule allows an inbound flow" (`deploy/azure/README.md:26,36`). The printer reaches it only through the Azure Relay. azbridge runs on the lab Mac and listens on 443 (`deploy/azure/site/azbridge/README.md:6-10`, `lab.azbridge.yml:5-8`). Sources, RELAYED: X408 kit `tuesday/briefs/2026-12-09_B2931A_SEAT-X408_oxpd1-lab-redeploy-19.md` "WHY"; X238 kit line 16.
- **Image deployed:** `a6245b774fd7`, before PRs 274/276/277 (RELAYED, X349 READY quoted in the X408 kit). The redeploy to main (X408) is **HELD**: `0_Brain/tasks/NEXT-PICKUP-TUESDAY.md:104` "X408 (behind S4; INT-1 hold NOT lifted)". So today the deployed server serves no `/p/` route (DERIVED).
- **M577 192.168.8.157:** it reaches the Mac 192.168.20.220:443, which the public A record for the host name points to (RELAYED, `1_Project_Definition/Briefs/2026-12-08_B2809_X351_BRIEF.md:12`).
- **Phone reach (S9):** the phone must open `https://printsuite.mock.datasec-rd.com/p/...` and the callback on that same name. The name is a private address, so mobile data FAILS (predicted). Lab Wi-Fi works only if the Wi-Fi routes to 192.168.20.0/24. The certificate chains to the Datasec private root, so Safari warns "This Connection Is Not Private" (X351 brief :16-18). The live test ended NO SHOW: "wifi none | mobile none" (`Briefs/2026-12-08_B2809_X351_STATUS.md:71,76`). So phone reach is **UNMEASURED**.
- Whether Safari keeps the `__Host-` Secure cookie on a host whose certificate warning was tapped through: UNMEASURED. If it does not, step 8 answers 403 "not finished". Installing the private root on the phone as a trusted profile avoids the question.

## 3. Smallest build, and what Kam must provide

**A. To test the passkey only (hops 1-9): no code change.**
1. Redeploy main 3ab03792 to the lab VM. This is kit X408, already drafted, plus prep B2932. It needs Tuesday to lift the INT-1 hold, and X408 is gated "behind S4": a Tuesday ruling is needed to let it run before S4. Size: one kit window, about 1-2 h.
2. A forwarder window on the lab Mac (the X351 recipe). The phone joins the lab Wi-Fi. Either Kam taps through the certificate warning or the private root is installed on his phone (Kam's choice).
3. Tenant ec01829b: **Passkey (FIDO2) enabled in the Authentication methods policy** for the test user (or all users), with "Allow self-service set up = Yes". Pick the passkey type: device-bound (Microsoft Authenticator) or Synced (iCloud Keychain). If passkey profiles are on, Synced must be ticked. Then **register a passkey on `oxpd.test2@kamildatasecrd.onmicrosoft.com`** at https://mysignins.microsoft.com/security-info. That needs an MFA within the past 5 minutes, which its Authenticator gives (RELAYED B2825). This is Kam's click or a new grant: a tenant policy change. The current state of the policy: UNMEASURED.

**B. For a full sign-in to the apps (hop 10): build S4 (+ S5).**
- Files: `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs` (match + cancel routes; Matching draws `RenderMatch` in place of Refused; `Pick` then `EntraSignIn.CompleteAsync` then the existing `OpenAsync`), `ServerHost.cs` (2 MapPost lines), `PhoneLink.cs` or `EntraOptions` (AwayLife against PendingLifetime), `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs`, `src/Datasec.Suite.Server/README.md`.
- Size: about 150-350 lines of product code and 300-700 lines of cells (DERIVED from the size of PRs 274/276). One seat, G1 gate, merge. Then the X408 redeploy.
- `RenderMatch` is "held for screen approval" (PR 242 title). Kam's approval of that screen is owed before it ships.

**Signature-class:**
- Production: no, it is the lab mock tenant and VM.
- Money: no new resource. The redeploy reuses the VM and the storage account, so the extra cost is about A$0; the blob storage cost is not measured.
- HP-facing: no.
- Azure: writes to the existing lab VM in oxpd2-dev-rg, under grant rows 16 and 25 (RELAYED, NEXT-PICKUP:121).
- Tenant: the passkey policy is a tenant setting change in ec01829b. It is Kam's click or a NEW ruling.

## 4. Draft TEST STEPS for Kam (for build A; the agent never holds a passkey)

0. **Before:** Tuesday confirms the server reports main 3ab03792 (X408 READY) and the lab forwarder is up (the agent watches `L conn` in the forwarder log). Kam confirms the test user has a passkey under Security info.
1. **Phone:** join the lab Wi-Fi (the printer's network), mobile data OFF. *Agent:* nothing yet.
2. **Printer (M577):** press the phone sign-in button on the home screen (the second button). **See:** a screen with a QR code and the printer's name. *Agent:* server log shows the entry POST 303 then `/panel/hub/phone` 200 and the QR 200.
3. **Phone:** scan the QR with the camera and open the link. **See:** an OXPd page with the printer's name, a warning and "Sign in with Microsoft". If Safari says the connection is not private, tap through (or the private root is installed). *Agent:* `GET /p/...` 200, one new `L conn`.
4. **Phone:** tap "Sign in with Microsoft". **See:** Microsoft's sign-in page. *Agent:* POST 302 to login.microsoftonline.com.
5. **Phone:** on Microsoft's page choose "Sign-in options", then "Sign in with a passkey" (or type the test user's name, then "Use your passkey"). Approve with Face ID / Authenticator. Do NOT use the password. **See:** Microsoft may ask "Stay signed in?"; answer either way. *Agent:* nothing on our side until the callback.
6. **Phone:** **See:** an OXPd page with a two-digit number to tap on the printer. This page is the PASS for the passkey hop. Tell Tuesday the number appeared, or the exact text and AADSTS code if Microsoft refused. *Agent:* callback 200 on the phone branch.
7. **Printer:** **See:** the printer leaves the QR screen and shows a "sign-in not finished" end. This is EXPECTED on main (hop 10 not built). Do not retry. *Agent:* `/panel/hub/phone/state` 200, then the page with the Refused end.
8. **Optional proof (Kam's eyes):** Entra admin centre, Sign-in logs, the row for app "OXPd Test Server" at that minute, Authentication Details tab: the method should read Passkey.

Close: the agent stops the forwarder and 443 closes (X351 DOWN recipe).

## 5. FOUND / TESTED / NOT TESTED / HOW

**FOUND (MEASURED unless marked)**
- The phone link path is live on main to the callback (hops 1-9, section 2). The callback holds the code unredeemed.
- The number pick, redeem and session open are not served: README:333-334, HubPaths:5-9, no MapPost for match/cancel, OpenAsync unused.
- The authorize request carries `prompt=login`, no `login_hint`, PKCE S256, `response_mode=query`: EntraSignIn.cs:102-115.
- The lab VM runs a6245b77, which predates the link routes. Its redeploy X408 is held (RELAYED).
- Phone reach to the lab name is untested: private IP, private CA (RELAYED X351).
- The device-code refusals were AADSTS 530035 on `deviceCodeFlow` under security defaults (RELAYED X392). Microsoft documents "After security defaults are enabled in your tenant, authentication requests that use device code flow are blocked" (https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults). The link path uses the authorization-code flow, so that block does not apply to it (DERIVED).
- The 12-08 18:41 "passkey on phone" attempt (X353 STATUS:63,76) ran through device code with the ANSWER-2 account, which is not a user of ec01829b (X348). It says nothing about a passkey on the test user.
- Microsoft (https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-enable-passkey-fido2, canonical `.../how-to-authentication-passkeys-fido2`, updated 2026-12-01):
  - Entra supports "synced passkeys" and "device-bound passkeys stored on FIDO2 security keys and in Microsoft Authenticator".
  - "Passkeys (FIDO2) are available in all Microsoft Entra ID editions, including Microsoft Entra ID Free. No extra licenses are required."
  - "Allow self-service set up ... If set to No, users can't register a passkey".
  - "Users must complete multifactor authentication (MFA) within the past five minutes before they can register a passkey".
  - Apple iCloud Keychain synced passkeys: iOS 16+.
  - "If you haven't opted in to passkey profiles yet and you have attestation enforcement off, synced passkeys are already enabled."

**TESTED**
- Nothing executed: no build, run, deploy, HTTP to the lab, az, Graph, printer or phone.

**NOT TESTED (UNMEASURED)**
- Tenant ec01829b's Passkey (FIDO2) policy state, and whether oxpd.test2 has a passkey.
- Whether passkey sign-in on this app with `prompt=login` passes security defaults' MFA check. Expected yes, since a passkey is a phishing-resistant MFA method (from memory, not from a page opened here).
- The phone's DNS, routing and certificate trust on the lab Wi-Fi.
- Safari keeping the `__Host-dsphonekey` cookie across a tapped-through certificate warning and Microsoft's redirect (`PhoneLinkRoutes.cs:41-42` itself marks how a phone keeps the cookie as UNMEASURED).
- Whether the app registration still holds the web redirect and the secret (RELAYED X238 only).
- Whether the M577 renders the link-waiting page and runs its script.

**HOW**
- `gh api -X GET` with the OXPd_2 GH_CONFIG_DIR, repo named: `commits/main`, `pulls?state=all` (2 pages, filtered by title), `git/trees/<sha>?recursive=1`, `contents/<path>?ref=<sha>` (raw).
- `grep -c` with the control `HubPaths.Phone` = 4 in ServerHost.cs, and `sed -n` ranges.
- Local read-only: X348, X351, X353, X392 STATUS/BRIEF in `!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/`; Tuesday's B2881 report, X408 kit and B2825 commission; NEXT-PICKUP-TUESDAY.md by grep. CLARIFICATIONS.md by grep only (too large).
- WebFetch of the two Microsoft pages above.
- No file under 4_Credentials or 3_Access_Keys opened. One tool result was saved by the harness under this seat's `4_Credentials/.claude/.../tool-results/`; it was not opened. The local OXPd_2 clone is stale (HEAD 6e2629bc) and was not used for code facts.

B2939: DONE
