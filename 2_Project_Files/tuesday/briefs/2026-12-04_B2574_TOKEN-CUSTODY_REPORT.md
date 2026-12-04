READY B2574: main's server receives, holds and stores users' Microsoft tokens by design, so it does not meet the 14:35 words; "never see a token" is not reachable on the M577, but "never stored, never held beyond the visit, never on Datasec's machines" is reachable with a small build. X238 can go ahead as drafted, because it does not decide custody.

# B2574 TOKEN CUSTODY REPORT (read-only analyst, Opus, for Tuesday s377)

Analyst's first `date`: `Fri  4 Dec 2026 14:36:46 AEDT`. Report written after `14:41:01 AEDT` (both clocks printed by `date`).
OXPd main read at **`1f21ed82abcc179ed5009cf50c1edea5c938d76f`** (`gh api -X GET repos/datasecau/OXPd_2/git/ref/heads/main`, under OXPd's GH_CONFIG_DIR, sha written to `fleet/state/s377/d2574/main_sha.txt`). The tarball was extracted to `fleet/state/s377/d2574/base/`, excluding `*certificates*`, `*.key`, `*.pem` and `*/keys/*`. Every `file:line` below at that sha was printed by `grep -n` in this session, not recalled. Design records were read live in `OXPd_2/1_Project_Definition/` (not a git ref).

## BLUF
1. **What main does today:** a confidential client on our server swaps the sign-in code for the user's access token, refresh token and ID token (`EntraSignIn.cs:163-187`). It requires the refresh token (`:176`). The token broker keeps both tokens and writes them to disk, encrypted, in the server's secret store as `sessions/<id>` (`Sessions/README.md:61-69`). The server then calls Graph with them for every app. The device and its browser never see a token.
2. **The design asks for this.** It says "Microsoft tokens are obtained, held, refreshed and used only by the server" (`02_architecture.md:676`). It also plans No-MFA card sign-in with the user's refresh token stored in Entra custom attributes (`:72`, `:431`). Kam's own words of 11-20 in the same document read "we cannot interfere with the login flow or the token management done by microsoft" (`:423`). The records already contradict themselves.
3. **Linking a card to a user needs no token.** The card store maps a card to the user's object id and UPN. The server passes the UPN as `login_hint`, and Microsoft pre-fills the name. Main can send a hint (`EntraSignIn.cs:112-115`), but the OXPd 1.x flow sends none (`SignInFlow.cs:121`). The design's No-MFA path is the one place where the link itself holds a token.
4. **Zero server sight is not reachable on the M577.** Its panel is an old WebKit browser with ES5 only, a 10-second script limit and about 2-3 MB of memory (`02:257`). Every app page, scan upload and print download runs on our server (`PanelRoutes.cs:202`, `ScanRoutes.cs:188`, `MailflowRoutes.cs:200`, `SharePointRoutes.cs:294`, `TeamsRoutes.cs:183`).
5. **Recommendation, option A ("minimum custody"):** tokens held in memory only, for the visit only, with no refresh token stored anywhere and the No-MFA stored token dropped. The server runs in the customer's own subscription with the customer's key, so Datasec never holds or reaches a token. The size is one small build lane.
6. **Kam's one decision:** is A enough, or does he want B (a browser-held public client with zero server sight, OXPd 2 panels only, a large rewrite)? The default is A, with B kept as a measured experiment on an OXPd 2 panel.
7. **X238: go ahead as drafted.** Every option needs a server credential, because the card lookup uses the app's own token (`AppTokenSource.cs:7`). The redirect address is needed for A and for the M577 panel test, and both changes can be undone. The button cannot go live with main's code anyway (B2572 report, item 5), so nothing in X238 commits the custody design.

## 1. Today's custody map (main `1f21ed82`)

### 1a. The user sign-in (the OXPd 1.x route, the only user sign-in on main)
| Item | Received | Held (where, how long, under whose key) | Used | Sent | Who can read it in clear |
|---|---|---|---|---|---|
| **Authorization code** | In the query of the panel browser's redirect to `https://<host>/oxpd1/signin/callback` (`LibraryWiring.cs:162`; `SignInRoutes.cs:30`, `:176`). It arrives over TLS through azbridge, which carries the TCP stream to the server's HTTPS port, so TLS ends on the server and not at the Relay (`deploy/azure/site/azbridge/README.md:7`). | In memory for one request. The bytes are cleared after the form is built (`EntraSignIn.cs:166-168`). It lives about 1 minute (Microsoft: "Authorization codes are short lived. Typically, they expire after about 1 minute." [MS1]). | Swapped once, together with the PKCE verifier and the client secret (`EntraSignIn.cs:163-171`; `SecretClientCredential.cs:61`) | To `login.microsoftonline.com` | The panel browser (its address bar and history: UNMEASURED); the server process. **Logs: suppressed.** The framework's request lines carry the query, so that category is turned off (`ServerHost.cs:66-73`; cell S16). The Relay sees ciphertext only. |
| **PKCE verifier, state, nonce** | Made by the server (`EntraSignIn.cs:95-98`) | In server memory only, for at most 10 minutes; lost on restart (`EntraSignIn.cs:12`; `EntraOptions.cs:74`) | The verifier at the swap; the nonce in the ID token check | The challenge (not the verifier) goes into the 302 to Microsoft (`SignInRoutes.cs:110`) | The server process |
| **Access token** (Graph `.default` plus `openid profile offline_access`, `EntraOptions.cs:15`, `LibraryWiring.cs:163`) | In the token response, at the server | (1) In the sign-in flow's table in memory for up to 10 minutes, until the device's post-prompt call takes it (`SignInFlow.cs:169`, `:66-69`). (2) In the token broker's memory for the session. (3) **On disk:** the broker writes a session record, "the access token and the renewal state in base64", into the secret store under `sessions/<id>` at sign-in, at each refresh and at most once a minute on activity (`Sessions/README.md:61-75`). The store encrypts with AES-256-GCM under a 32-byte key file on Linux (`Secrets/README.md:30`), which is owner-only and not sealed (`02:378`). Records survive a restart and are restored for up to 10 minutes after the last activity (`Sessions/README.md:85-87`). | Every Graph call: the user read at the callback (`SignInRoutes.cs:48`, `:216`), then each app page through `SessionGraphTokens` (`PanelRoutes.cs:202`, `:475`; `MailflowRoutes.cs:200`; `SharePointRoutes.cs:294`; `TeamsRoutes.cs:183`; `ScanRoutes.cs:188`) | Graph only. It is **never** sent to the device: the device gets the user's names plus the session handle as HP's opaque token (`AgentHandlers.cs:149`) | The server process. **Anyone holding both the data folder and the key file can decrypt the session records.** On the VM the data folder is `/var/lib/datasec-suite/server` on the data disk (`compose.json:13`). The key file's place on the VM is UNMEASURED: compose sets no `Secrets__*` (`compose.json:15-21`; the deploy README says the copy into the local store "is not built", `:112`). Turning a token into a string leaves "a copy nobody can clear" (`SessionGraphTokens.cs:11`). |
| **Refresh token** | In the token response. The server **refuses** an answer without one (`EntraSignIn.cs:176-179`). | The same as the access token: memory and the encrypted session record on disk (`Sessions/README.md:67`) | Refresh before expiry and after a 401 (`EntraTokenRefresher.cs:45`) | `login.microsoftonline.com` only | The same as the access token. **This is the high-value item:** a web app's refresh token has no fixed lifetime ("Refresh tokens for web apps and native apps don't have specified lifetimes. Typically, the lifetimes of refresh tokens are relatively long." [MS1]) |
| **ID token** | In the token response | Read once for aud, tid, iss, nonce and oid, then dropped. The signature is NOT checked; the code relies on its own TLS call (`IdTokenReader.cs:10`). | Gives the user's object id, which becomes the session subject | Nowhere | The server process |
| **Session handle** (ours, not Microsoft's) | Made by the broker | The broker keeps only its SHA-256 (`Sessions/README.md:17-19`) | It maps a panel request to its session | **Sent to the device** as HP's opaque authentication token (`AgentHandlers.cs:149`) and posted back by the panel | The device, the panel browser, the server. It is not a Microsoft token, but while the session lives it is a bearer for that session's server-side token. The device session lasts 330 s idle (`AgentHandlers.cs:85`). |
| **Client secret** (X238 makes it) | Read from the server's own store as `entra/client-secret` at each token request (`SecretClientCredential.cs:13`, `:45-61`) | Encrypted local store; its read copy is cleared at once | Every user token request and refresh | `login.microsoftonline.com` | The server process; the store plus the key file; the vault (its readers per X238's role rows) |

### 1b. The app's own and other tokens
- **App-only Graph token** (client credentials, for the card store): kept in memory until 5 minutes before expiry. A refresh token or ID token in the answer is cleared (`AppTokenSource.cs:7-10`). It is not wired into the host yet (`Identity/README.md:7`, "The host does not use it yet").
- **Device-code sign-in:** admin only, as a public client (`DeviceCode/DeviceCodeSignIn.cs:10`). The server polls and receives the token.
- **Universal Print:** the cloud device token is "in memory only" (`CloudDeviceTokenHolder.cs:4`) and is not user-bound. The admin registration token is "passed into each call and never kept here" (`PrintRegistrationClient.cs:17`). Neither is wired into the host. The private keys go to the secret store by design (`02:378`).
- **OXPd 2:** main has no user sign-in route. The OXPd 2 adapter holds per-device solution tokens (`Adapters.Oxpd2/Device/DeviceTokenHolder.cs`), which are device tokens and not Microsoft tokens.
- **Backups:** the nightly backup is `pg_dumpall` of the database only (`backup.sh:4`). The session records sit on the data disk, not in the database, so they are not in the blob backups. Disk snapshots, if any, are UNMEASURED.
- **Mock server VM:** it runs this same code (`compose.json`). Once X238 plus the follow-on build lane and VM step land, real test-user tokens will sit in that VM's memory and in its session records on the data disk.

### 1c. App paths
| App | Main | Who holds the token |
|---|---|---|
| OneDrive (My Drive, Shared libraries) | Server-side browse, upload and download (`LibraryWiring.cs:40-46`; `PanelRoutes.cs:202`, `:475`) | Server |
| SharePoint | Server-side (`SharePointRoutes.cs:294`) | Server |
| Teams | Server-side (`TeamsRoutes.cs:183`) | Server |
| Mailflow | Server-side, made per request (`MailflowRoutes.cs:200`) | Server |
| Scan to any of these | The device POSTs the file to the server, and the server uploads through Graph (`ScanRoutes.cs:188`; design `02:537-539`) | Server |
| Print from these | The server downloads and sends by IPP (design `02:541`) | Server |
| Universal Print | Library only; device token in memory; not user-bound | Server (not a user token) |

### 1d. Design intent beside main, with gaps
| Design says | Main does | Gap |
|---|---|---|
| "Microsoft tokens are obtained, held, refreshed and used only by the server" (`02:676`); "never sent to a device or browser" (`02:659`) | Same | **GAP-1 (records against Kam):** both contradict his 11-20 words in the same file, "we cannot interfere with ... the token management done by microsoft" (`02:423`), and his 14:35 words |
| User tokens "persisted encrypted only for crash recovery during the session" (`02:659`); C6 "persisted only encrypted and only while the session lives" (`02:369`) | Records are written and erased as described; restored within 10 minutes (`Sessions/README.md:71-87`) | Matches the design. Against 14:35 it is **a store**, so it fails "not store" |
| The local store key is "a sealed key file on Linux" (`02:378`) | The key file is owner-only and NOT sealed; there is no TPM and no Key Vault provider (`02:378`, B2019 note) | **GAP-2**: the design records this itself |
| No-MFA known card: "redeem stored refresh token from CSA" (`02:72`, M5 `02:431`); the rotated token is written back to the attributes after spike S5 (`02:680`); plain-text attribute tokens carried as accepted risk W2 (`02:723`, ruled C-7, off by default) | Not built: "Not in this library yet: ... the stored refresh token" (`Identity/README.md:66-67`); `ICardIdentityService.AcquireAsync` ("obtains that user's tokens", `ICardIdentityService.cs:4-13`) has no implementation | **GAP-3**: the design's worst custody item (a long-lived refresh token stored in the directory, readable by anyone who can read those attributes) is planned but not built. It is the cheapest place to act. |
| Binding rule: the known card's user must equal the token's `oid` (`02:443`) | The broker checks subject = session user. No card path is wired to the Microsoft sign-in, and the OXPd 1.x start sends no hint (`SignInFlow.cs:121`) | **GAP-4**: the card-to-hint step of his 13:38 words is not built |
| Microsoft's page on the panel is the design. The M577 panel test (C-76) "has not run" (`02:441`). C1 says Microsoft's pages "cannot be expected to work on it" (`Analysis/C1_oxpd1-platform-specs-sdk.md:12`), and a partner's attempt failed (`Analysis/C2_oxpd1-field-experience-js-general.md:9`) | Route built (`SignInRoutes.cs`) | UNMEASURED: the panel's ability to show the page at all |
| `Sessions/README.md:122` "The host does not use the broker yet" | The host does use it (`LibraryWiring.cs:58-63`, `AgentHandlers.cs:137`) | **GAP-5**: the README is stale (records) |

## 2. The card link (his 13:38 words)
- **What must be stored: an identifier, not a token.** The card store already keeps a per-card blob in the user's custom attributes (`HPAuthenticationSuite.cardId`) and answers a card lookup with the user (`Identity/README.md:3-17`). The server needs the user's **UPN** (or mail) as `login_hint`, and optionally the tenant as `domain_hint`. Microsoft: "You can use this parameter to pre-fill the username and email address field of the sign-in page for the user." [MS1, `login_hint` row]. The object id is kept for the binding check (`02:443`).
- **Is any part a token?**
  - The card blob is not; it is a keyed hash or encryption under the card key, not a Microsoft token.
  - The lookup itself uses the **app's own** Graph token (client credentials). That is a Microsoft token held by the server, but it is not the user's, and it carries no user data access beyond the directory attributes the app is granted (`AppTokenSource.cs:7`).
  - **Only the design's No-MFA mode puts a user token into the link** (a stored refresh token, `02:72`, `02:431`). That is the part to drop under the 14:35 words.
- **"Just prompted for MFA" (UNMEASURED, tenant prerequisite):**
  - Main sends `prompt=login` on every sign-in (`EntraSignIn.cs:111`). Microsoft: "`prompt=login` forces the user to enter their credentials on that request, negating single-sign on." [MS1]
  - With the hint pre-filled, the user sees no name field but still meets the tenant's first factor. Only a tenant with passwordless sign-in for those users (Authenticator phone sign-in or a passkey) gives "just the MFA prompt". That is general knowledge, not cited in this pass.
  - Keeping `prompt=login` is right on a shared panel: it stops user B from inheriting user A's Microsoft session (`02:423`, Chromium cookie risk).
- **The build owed:** wire card lookup to `Begin(upn)` (`SignInFlow.cs:121` passes `null` today), plus the binding check. That is small, and it is the same in every option below.

## 3. Options that meet "not store or be able to intercept"
The platform facts behind every row:
- **OXPd 1.x (M577):** AppleWebKit 534+ (FS4/FS5), a "10-second JavaScript limit", "about 2-3 MB of device memory for the whole solution", cookies unreliable on FS5; the design answer is "server-rendered pages ... ES5 for 1.x" (`02:257`; `Analysis/C1:12`, `:200`, `:305`; `Analysis/C2:219`).
- **OXPd 2 panel:** "Chromium 87 (QtWebEngine 5.15); no pop-ups ...; cookies, cache and hooks 'under development'" (`02:257`, citing B1 §4.8).
- Microsoft's interactive pages "cannot render in an iframe" (`02:17`, FB:103).
- **UNMEASURED for both panels:** whether Microsoft's sign-in page renders and completes at all; storage (sessionStorage, IndexedDB); Web Crypto (needed for PKCE in the browser); whether `fetch` with CORS to `login.microsoftonline.com` and `graph.microsoft.com` works from the panel origin; whether storage is cleared between users.

### A. Minimum custody (confidential client, memory only, customer-held) — RECOMMENDED
- **Who can see a token:** the server process, for the life of one panel visit (330 s idle on OXPd 1.x, `AgentHandlers.cs:85`). Nobody else.
  - Nothing is written to disk: no session record, no stored refresh token.
  - In production the server runs in the **customer's** subscription and tenant (D1, `02:959`; 5.7 `02:573`), under the customer's key and Key Vault. Datasec staff and Datasec machines cannot reach it.
- **What it does not do:** the server can still technically read a token while it uses it. "Not able to intercept" holds for Datasec as an organisation, not for the running server.
- **Platform:** no new demand. It is today's redirect flow (OXPd 1.x route built; OXPd 2 the same).
- **Microsoft prerequisites:** none new. A Web redirect URI and a client credential (prefer a certificate; MS1: "For best security, we recommend using certificate credentials.").
- **Changes:**
  1. Replace `SecretStoreSessionRecordStore` (`LibraryWiring.cs:49`) with an in-memory record store, so no restart restore. A restart signs users out; that is the design's own "restart beyond 10 minutes" rule, `02:679`, tightened to "any restart".
  2. Choose one: (a) drop `offline_access` and stop requiring a refresh token (`EntraOptions.cs:15`, `EntraSignIn.cs:176`), so the server only ever has a ~60-90 minute access token that dies with the visit and refresh is never needed inside a 330 s idle session; or (b) keep refresh, in memory only.
  3. Formally drop No-MFA stored tokens (F8, M5, W2) from release 1, or keep them blocked; they are only "off by default" today (C-7).
  4. Erase on sign-out: the broker already does this.
- **X238:** unchanged. A needs the secret or a certificate and the Web redirect.
- **Size:** one small build lane (about 3 files plus tests), plus a records pass to amend `02:659`, `:369`, `:676`, `:680`.
- **Risks:**
  - Option (a) needs a re-sign-in for any visit longer than the access token's life (rare at a printer).
  - A server memory dump still exposes the live session's token.
  - Datasec's code still runs in the customer's environment: supply-chain trust remains.

### B. Browser-held tokens (SPA public client, MSAL.js on the panel) — zero server sight
- **Who can see a token:** the panel browser's page only.
  - Microsoft requires the `spa` redirect type for CORS token redemption [MS1, "Redirect URIs for single-page apps"]. It "prevents the use of client credentials in all flows in the presence of an `Origin` header" [MS1].
  - SPA refresh tokens expire after 24 hours ("For refresh tokens sent to a redirect URI registered as `spa`, the refresh token expires after 24 hours." [MS1]).
- **Scan and print without the server's token:** the page creates a Graph upload session and hands the server only the pre-authenticated upload URL. Microsoft: "When a session is created and generates preauthenticated upload URLs, the upload URL can be used to complete the upload within a time window" and "Don't include [the Authorization header] when issuing the PUT call." [MS2]. The server then pushes the scan bytes with no token. For print, a pre-authenticated download URL is the analogue (general knowledge, NOT cited in this pass).
  - Those URLs are narrow capabilities that the server does see: one file each, for a short time.
- **Platform:** **not credible on the M577** (ES5, 10 s script limit, 2-3 MB; an MSAL.js bundle plus Graph calls do not fit, and that is inferred: UNMEASURED). It is possible on an OXPd 2 Chromium 87 panel only if the UNMEASURED items above pass.
  - There is a conflict: a browser-held session that survives navigation between apps relies on browser storage or cookies, which is exactly the user-A-to-user-B leak the design fears (`02:423`).
- **Microsoft prerequisites:** a `spa` redirect URI on the registration; user consent or admin consent for the delegated scopes (already granted, 13 of them); tenants with Conditional Access must allow the panel as a client.
- **Changes:**
  - X238's secret is still needed for the app-only card lookup, so X238 is not wasted. X238's Web redirect would be joined by a `spa` one.
  - The landed server-rendered app pages (`PanelRoutes`, `MailflowRoutes`, `SharePointRoutes`, `TeamsRoutes`, `ScanRoutes`) and the token broker become unused for user data. **This is a rewrite of the panel layer.**
- **Size:** large, many lanes, and OXPd 2 only.
- **Risks:** an XSS on our panel pages exposes the token; there is no No-MFA path; OXPd 1.x is excluded.

### C. On-behalf-of — does NOT meet the bar (listed because the commission names it)
In OBO the server is the middle tier, and Microsoft "issues the access token for API B (token B) to API A" [MS3, step 3]. The server still holds the Graph token, so OBO only adds a hop. Rejected.

### D. Customer-held keys over today's store (Key Vault or HSM wrapping of session records)
- **Who can see a token:** the server process, plus anyone who can call the customer's key. It still **stores** tokens (encrypted), so it fails "not store".
- **Use:** it answers GAP-2 if Kam keeps persistence. It is weaker than A against his words. Medium size (a Key Vault provider for C15, already designed as option (b) at `02:378`).

Also noted (risk, UNMEASURED): main asks for `openid profile offline_access` plus Graph `/.default` in one request (`EntraOptions.cs:15`, `LibraryWiring.cs:163`). Microsoft's OBO page warns, for combined consent: "you must **not** combine `.default` with other delegated scopes like `User.Read`, `Mail.Read`, `profile` ... This will result in `AADSTS70011` errors" [MS3]. Main's own comment marks this combination UNMEASURED (`LibraryWiring.cs:127-129`). The first live sign-in will show whether it works. Option A(a), which drops `offline_access`, shortens the list but keeps `profile`.

## 4. Recommendation
**Option A.** Reasons:
1. It meets the 14:35 words in substance: nothing is stored, the token is held only while the visit lives, and it sits in the customer's environment, never Datasec's.
2. It keeps every landed app path and the OXPd 1.x route that the M577 needs.
3. It costs one small lane.
4. It removes the worst planned item, the stored No-MFA refresh token in the directory (GAP-3), before it is ever built.

Option B is the only true "we never see a token" design. It is OXPd 2 only, a rewrite, and blocked on unmeasured browser facts. Keep it as a measured experiment on an OXPd 2 panel, not a plan.

**The one question that is Kam's** (it changes product scope and an earlier ruling, C-7 No-MFA "carried as is"):
> "Microsoft tokens: is it enough that the server holds a user's token only in memory, only during the printer visit, inside the customer's own Azure (never stored, never on Datasec systems), and that the No-MFA 'tap with no sign-in' mode is dropped? Or must even the server never see a token, which means OXPd 2 panels only and a rebuild of the app pages?"
> Options: **a** (default) memory-only, customer-held, No-MFA dropped; **b** zero server sight, OXPd 2 only, rebuild; **c** keep the design as written (stored, encrypted session records, No-MFA later).

Tuesday's call, not Kam's (inside A): drop `offline_access` (A(a)) or keep refresh in memory (A(b)). Default A(a), subject to a measurement that the session never outlives the access token.

## 5. What this means for X238 now
**Go ahead as drafted.** Reasons:
1. Its three changes are needed in options A, B and D. The client credential is needed for the app-only card lookup in every option (`AppTokenSource.cs:7`) and for the code swap in A and D. The Web redirect is needed for A and D and for the M577 panel test (C-76).
2. It moves no token. Per the B2572 report item 5, the button cannot go live until a build lane lets `secret-put` import `entra/client-secret` and a VM step stages it.
3. Both changes can be undone: the credential is removed by key id, and the redirect by the UNDO line.

**Hold the follow-on instead:** the Q8 build lane and the VM step that make the button live should not land before Kam answers §4. If they do, the first Saturday sign-in writes a real test user's refresh token into the mock VM's session records on disk, against his 14:35 words. If the button must be live for Saturday, put option A's in-memory record store in that same build lane, so the first live sign-in stores nothing. One wording point for the secret's board line: say it is the server's own credential (for card lookup and sign-in), not a token store.

## Sources (Microsoft, read 2026-12-04 by WebFetch)
- [MS1] https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-auth-code-flow: the `login_hint` row; `prompt=login` "forces the user to enter their credentials on that request, negating single-sign on"; "Authorization codes are short lived. Typically, they expire after about 1 minute."; "Public clients, which include native applications and single page apps, must not use secrets or certificates when redeeming an authorization code."; "For best security, we recommend using certificate credentials."; "Refresh tokens for web apps and native apps don't have specified lifetimes."; "For refresh tokens sent to a redirect URI registered as `spa`, the refresh token expires after 24 hours."; "the Microsoft identity platform also prevents the use of client credentials in all flows in the presence of an `Origin` header".
- [MS2] https://learn.microsoft.com/en-us/graph/api/driveitem-createuploadsession?view=graph-rest-1.0: "When a session is created and generates preauthenticated upload URLs, the upload URL can be used to complete the upload within a time window sufficient for large files."; "Only include the `Authorization` header and bearer token when issuing the POST request during the first step. Don't include it when issuing the PUT call."
- [MS3] https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-on-behalf-of-flow: step 3 "issues the access token for API B (token B) to API A"; "you must **not** combine `.default` with other delegated scopes like `User.Read`, `Mail.Read`, `profile`, or `User.ReadWrite.All` in the same request. This will result in `AADSTS70011` errors".
- HP SDK: no HP library file was opened in this pass. Platform facts are cited through the project's analysis reports (`02:257`, `Analysis/C1`, `Analysis/C2`), which cite the SDK by location.

## UNMEASURED
- Whether Microsoft's sign-in page renders and completes on the M577 panel (C-76, `02:441`) or on an OXPd 2 Chromium 87 panel (spike S4). Both are needed for A; B needs more.
- On either panel: sessionStorage or IndexedDB, Web Crypto, CORS `fetch` to Microsoft hosts, script size and memory headroom for MSAL.js, whether storage or cookies clear between users, and whether the redirect URL (with the code) stays in the panel's history.
- Where the local secret store's key file lives on the mock VM, and whether disk snapshots exist (compose sets no `Secrets__*`; `deploy/azure/README.md:112`).
- Whether `.default` combined with `openid profile offline_access` is accepted by Entra for this registration (main marks it UNMEASURED; MS3 warns against `profile` with `.default`).
- Whether "just MFA" after `login_hint` is achievable in the test tenant (it depends on passwordless being enabled for the user).
- A pre-authenticated download URL for print (general knowledge, not cited).
- Access-token lifetime in the test tenant (assumed ~60-90 min, general knowledge).

## Outside the fences (disclosure)
- **Reads:** the commission; DRAFTER_RULES; the B2572 drafter report and the X238 kit (grep only); OXPd main at `1f21ed82` by `gh api -X GET` (ref, tarball) under OXPd's GH_CONFIG_DIR, extracted to scratch excluding certificate and key paths; OXPd `1_Project_Definition/Design/02_architecture.md` (grep and slices), `Analysis/C1`, `Analysis/C2` (grep), and history, BACKLOG and CLARIFICATIONS (grep counts and slices); three Microsoft Learn pages by WebFetch.
- **Not read:** anything under any `4_Credentials/` or `3_Access_Keys/`. One early `cat` produced output the harness saved under the TUESDAY `4_Credentials/.claude/...` tool-results path; that file was NOT opened. The output was regenerated into scratch instead.
- **Not touched:** no az, Graph, tenant, device, VM or Relay call; no write in any project; none of the B2572T or secret-put drafters' files.
- **Writes:** this report, plus scratch `fleet/state/s377/d2574/` (main_sha.txt, main.tgz, base/, entra.txt).

DONE B2574: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2574_TOKEN-CUSTODY_REPORT.md
