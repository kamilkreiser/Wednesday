# B2801 plan note: the OXPd phone sign-in after the 2026-12-08 printer test (drafter, read-only; Tue 2026-12-08 11:15 AEDT)

Sources read: the test record (`<OXPd>/1_Project_Definition/Briefs/2026-12-08_B2758B_X332_ANSWER-2.md` whole, `..._X332_STATUS.md` whole), the four screenshots in `0_Brain/reference/2026-12-08_oxpd-phone-test/` (IMG_6221 HEIC converted to JPEG in scratch, 6222-6224 PNG), OXPd main `edf85d1e` by GitHub GET (blob shas checked against the tree), CLARIFICATIONS C-336 (line 4064), seat records X238, X324, X327, and Microsoft's pages named below. Marks: MEASURED, DERIVED, RELAYED, UNMEASURED.

## 1. Flicker: BUILD NOW (kit X347)
- **Cause (MEASURED at edf85d1e).** `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs:67` `RefreshMeta` = `<meta http-equiv="refresh" content="5">`, added to every waiting page at `:85`; each reload redraws the page and refetches the QR (`no-store`). The dry run read `refresh 5 s x1` (STATUS line 42). The keep-alive script (`:56`) only resets the inactivity timer.
- **"The code did not change":** by design. Microsoft's device code lives 15 minutes (`expires_in` default, Microsoft page below), and the page shows the one code of the one start. Not a defect.
- **What the M577 browser can run (MEASURED, C-336, 2026-12-07 lab page):** ES5 yes, ES2015 no, no `fetch`, no `Promise`, cookies on, WebKit 534; a local script and a local image loaded. XMLHttpRequest was never measured, and every page's CSP is `default-src 'none'` with no `connect-src` (`PanelFrame.cs`), so XHR would also need a CSP change.
- **Design (in the kit):** no refresh while waiting. The page's script loads `GET /panel/hub/phone/state` as an image at once and then every 3 s, at most 400 times, and resets the inactivity timer each time. The route takes nothing. While the binder's entry waits it answers 404. Otherwise (no binder, no entry, Done, Declined, Expired, Refused) it answers 200 with a fixed 67-byte PNG. When the image loads, the script goes once to `/panel/hub/phone`, which does exactly what it does today: it opens the session or draws the end. At or after the code's end the page keeps one refresh line and no script. CSP is unchanged (`img-src 'self'`). The route reuses `PanelPhoneSignIn.QrAddress` (non-taking, `:162-168`). It tells a caller only what the QR route already tells (whether a binder's entry waits).
- **Cells that pin today's refresh (MEASURED):**
  - `PhoneSignInPageTests` P01 (`RefreshMeta` count 1, before `</head>`), P02 (the script literal, `:105`) and P03.
  - `PanelPhoneSignInCellTests` C05 `:162` (Contains the meta) and `SettledAsync` `:633`/`:639` (its "still waiting" test is the meta: it must change, or C05 and C06 break). C06 `:234` (an ended page has no `http-equiv`) stays.
  - Kit: 4 frozen `.cs` files plus the 2 test files and 2 READMEs. +5 cells. 3 mutants. Hosted total 5766 -> 5771 PREDICTED.
- **Drafter's checks:**
  - A node simulation of the script against a fake `Image`: a "done" mode navigates once after 3 probes; a "never" mode stops at 400 probes.
  - The PNG reads as 1x1 by `sips`; the control (a non-PNG) reads nil.
  - Nothing was compiled.
- **UNMEASURED:** whether the M577 asks the host again for an image address whose last load failed. If it serves the cached failure, the page stays still and the Continue link moves on by hand. That is kit Q1 (default: no query string, per the folder's no-query rule).

## 2. QR link: MEASURED as far as documents go; NOT built (evidence confounded)
- **Today (MEASURED):** the QR encodes Microsoft's own `verification_uri`, `https://login.microsoft.com/device` (dry-run P2). The page draws whatever Microsoft answers.
- **Microsoft's documents (read 2026-12-08 ~11:10 AEDT):**
  - "OAuth 2.0 device authorization grant", https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-device-code (updated_at 2026-12-05): `verification_uri` is "The URI the user should go to with the `user_code` in order to sign in". It names no address. It says "`verification_uri_complete` ... is not included or supported at this time", so a QR cannot carry the code.
  - "Using Device Code Flow in MSAL.NET", https://learn.microsoft.com/en-us/entra/msal/dotnet/acquiring-tokens/desktop-mobile/device-code-flow (updated_at 2026-11-02): "navigate to a URL (for instance, `https://microsoft.com/devicelogin`)".
  - Neither page names `login.microsoft.com/device`.
- **Field (RELAYED, the product owner's screenshots):**
  - Phone camera on the QR -> `login.microsoftonline.com` AADSTS165000 "The user session context is missing" (IMG_6222, 23:49:20Z).
  - `microsoft.com/devicelogin` typed in Safari -> the code was accepted and sign-in reached the access screen (IMG_6223).
- **Why not clear:** two things changed between the attempts: the address, and camera versus typed. A cross-site cookie loss between `login.microsoft.com` and `login.microsoftonline.com` would explain 165000 (DERIVED, UNMEASURED).
- **Proposal:** draw the QR (and show the text) as `https://microsoft.com/devicelogin` when Microsoft's answer is on the global host list (`login.microsoft.com`, `microsoft.com`). Leave the `.us` hosts unchanged. Small kit: one constant, one mapping, cells for both hosts and a lookalike.
- **Two-minute check that separates the causes** (phone only, no printer): (a) type `login.microsoft.com/device` in Safari; (b) scan a QR of `https://microsoft.com/devicelogin`.

## 3. Access refused: DIAGNOSIS, not a fix
- **The app (MEASURED in records):**
  - The phone route's client is the server's `Suite__Entra__ClientId` = `07ae7bd7-6179-46fa-9a69-b523a9e7b625` "OXPd Test Server", tenant `ec01829b-fdcb-4503-9834-eb2ffbd99169` (X237 STATUS:73; the phone uses `EntraOptions`, DeviceCode README "The user sign-in").
  - signInAudience AzureADMyOrg. Service principal `a9f973a1...`. Admin consent AllPrincipals 13 of 13 Graph scopes incl. openid, profile, offline_access (X238 STATUS:43-44, 64; 2026-12-05).
  - Public client flows null -> true on 2026-12-07 17:54 (X327).
  - `appRoleAssignmentRequired` and user assignment were NEVER read.
- **What he saw:** "Your sign-in was successful but you don't have permission to access this resource" (IMG_6223). Then AADSTS900561 (IMG_6224), which Microsoft's error table says comes from "users pressing the back button ... It can be ignored" (reference-error-codes, updated_at 2026-12-05).
- **Candidates (DERIVED; ranked):**
  1. User assignment required on the enterprise app, and the test account not assigned (AADSTS50105 "The signed in user isn't assigned to a role for the signed in app"). This fits the "permission" wording best.
  2. A Conditional Access policy blocking device code flow, e.g. a Microsoft-managed one (AADSTS53003). Microsoft "recommends blocking device code flow wherever possible" (concept-authentication-flows, updated_at 2026-03-25).
  3. Consent missing for a scope the phone asks beyond the 13. Unlikely: the scope text is the same Graph set.
  4. The account disabled, or not a member of the tenant (AADSTS50020). Unlikely: the screen names `@datasec-rd.com`.
- **Read-only commands** (each after `az account show` returns tenant `ec01829b`). The OXPd agent login CANNOT run them: X324 MEASURED "Insufficient privileges" on `az ad app show`. They need the product owner's stored datasec-rd sign-in, which needs a card.
  1. `az ad sp show --id 07ae7bd7-6179-46fa-9a69-b523a9e7b625 --query "{id:id,appRoleAssignmentRequired:appRoleAssignmentRequired,accountEnabled:accountEnabled}"`
  2. `az rest --method get --url "https://graph.microsoft.com/v1.0/servicePrincipals/<sp id>/appRoleAssignedTo?\$select=principalType,principalId,appRoleId"`
  3. `az rest --method get --url "https://graph.microsoft.com/v1.0/oauth2PermissionGrants?\$filter=clientId eq '<sp id>'"`
  4. `az ad user show --id <test account> --query "{id:id,accountEnabled:accountEnabled,userType:userType}"`
  5. **Decisive:** `az rest --method get --url "https://graph.microsoft.com/v1.0/auditLogs/signIns?\$filter=appId eq '07ae7bd7-6179-46fa-9a69-b523a9e7b625' and createdDateTime ge 2026-12-07T23:45:00Z and createdDateTime le 2026-12-08T00:00:00Z&\$select=createdDateTime,status,conditionalAccessStatus,authenticationProtocol,correlationId"`. Its `status.errorCode` is 50105, 53003 or 65001. This needs AuditLog.Read.All and an Entra P1 sign-in log; Business Premium includes P1.
  6. `az rest --method get --url "https://graph.microsoft.com/v1.0/identity/conditionalAccess/policies?\$select=displayName,state,conditions"`
  7. `az rest --method get --url "https://graph.microsoft.com/v1.0/policies/identitySecurityDefaultsEnforcementPolicy"`
- **Grant scope** (`0_Brain/tasks/EXPIRING-GRANTS.md`):
  - The top row is the SPENT 2026-12-07 public-client switch (line 9: "Not reusable for any other change").
  - The 2026-12-03 OXPd row (line 12) covers resources "by the OXPd project's OWN identity". That identity has no Graph rights (X324).
  - So neither the reads above nor a fix (assigning the test account, setting assignment-required off, consent, a CA exclusion) is inside a live grant. Each is his click, or a new narrow card on the 2026-12-07 pattern.

## 4. A 6-digit code: OPTIONS for a card, nothing built
- **Today (MEASURED in code):** the printer shows Microsoft's `user_code` from the `/devicecode` answer. The parser takes 1 to 64 printable characters (DeviceCode README).
- **What Microsoft documents:** only "A short string shown to the user". It gives no length or alphabet. The request has only `tenant`, `client_id` and `scope`, so **a client cannot choose the code** (MEASURED from the request table).
- **Length on this tenant:** UNMEASURED. No seat printed it. General knowledge: 8-9 upper-case letters and digits. The next dry run can print its length and character classes only.
- **Options:**
  - **(a) Keep Microsoft's code; draw it larger and grouped.**
    - Cost: one small kit.
    - Security: unchanged (Microsoft's).
    - Not 6 digits.
  - **(b) Our own pairing code.**
    - How it works: the printer shows a 6-digit code and a QR of our own phone address carrying a one-time 128-bit token. The phone opens our page (the QR, or a typed short address plus the 6 digits). Our server sends the phone to Microsoft by the authorization-code flow, which the server already has for the panel redirect sign-in (callback `/oxpd1/signin/callback`, secret in the vault, X238). The callback binds the grant to the printer's waiting entry, and this kit's state route moves the printer on.
    - Guessing space: 10^6. With at most 32 live entries (`MaxHeld`), one guess hits some live code with probability 3.2e-5. Bounded by a 5-minute life, 5 wrong tries per code and then it dies, and a per-source rate limit.
    - The residual risk is the device-code phishing shape: a victim types an attacker's code. The phone page shows the printer's name before sign-in.
    - Cost: 2-3 build kits plus a gate. **The phone must reach our server.** Today the test server is reached only through the relay at 192.168.20.220 (STATUS line 38), and a customer server may be internal: UNMEASURED and decisive.
    - It also removes the dependency on device code flow, which Microsoft recommends tenants block.
  - **(c) Both:** (a) now, (b) after a reachability check.
- **Recommendation:** (c).

## Cards for Kam (text, each with a default)
1. **QR address.**
   - (a) Point the QR and the text at `microsoft.com/devicelogin` for the global cloud. This is Microsoft's documented example and the address that worked for you. One small kit. **Default.**
   - (b) First do a two-minute phone check that separates the address from the camera.
2. **Access.**
   - (a) An agent uses your stored datasec-rd sign-in for 7 READ-ONLY calls (app assignment, consent, sign-in log, CA policies) and posts the cause; no change. **Default.**
   - (b) You open Entra > Enterprise applications > OXPd Test Server > Users and groups and add the test account yourself.
   - (c) Both.
3. **6-digit code.**
   - (a) Our own 6-digit pairing code. A bigger build, and the phone must reach our server.
   - (b) Keep Microsoft's code, larger.
   - (c) (b) now and (a) after a reachability check. **Default.**

## Never run
No build, compile or test. No az, no Graph, no printer, no relay, no deploy. No HTTP to the test server. The M577's handling of the new script and image is UNMEASURED until the next window.
