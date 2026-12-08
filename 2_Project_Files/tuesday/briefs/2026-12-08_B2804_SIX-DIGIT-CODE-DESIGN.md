# B2804 design note: the OXPd phone sign-in with the sign-in information IN the QR (primary), our own 6-digit code (fallback)

Drafter, read-only, for Tuesday s482, Tue 2026-12-08 (drafting 11:28 to about 11:50 AEDT, clocks by `date`). Datasec / OXPd_2 only.
Marks: MEASURED (printed by the drafter this session), DERIVED (read from source text), RELAYED (read in a record), PREDICTED, UNMEASURED.
Pinned source: OXPd main `94f0dd296b3d345c5eec9912abca731b22c05ce7` (GitHub GET 11:28:50; the squash of PR 238). Every file below was fetched by `contents?ref=` that sha and its `git hash-object` equals the tree's blob sha (MEASURED). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2804/`.

**Direction.** The commission was written after the product owner's 11:26 card ruling ("Our own 6-digit code now"). At 11:30 he wrote (email relayed by Tuesday, verbatim): "Rather than any code, could we have the info in the QR code. And then follow the Microsoft path". This note therefore leads with ROUTE Q (the QR carries the sign-in information, the sign-in stays on Microsoft's device-code path the server already runs) and keeps ROUTE F (our own pairing code and Microsoft's normal sign-in) as the fallback.

## 0. What Microsoft documents (read 2026-12-08 about 11:32 AEDT)
1. **No link that carries the code.** "OAuth 2.0 device authorization grant", https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-device-code (page `updated_at` 2026-12-05T08:34Z). The response table holds `device_code`, `user_code`, `verification_uri`, `expires_in`, `interval`, `message`. Its Note, verbatim: "The `verification_uri_complete` response field is not included or supported at this time." MEASURED (page read by fetch).
2. **No documented way to pre-fill the code.** The same page names one query parameter only, `?mkt=xx-XX` on the request, which localises `message`. "Using Device Code Flow in MSAL.NET", https://learn.microsoft.com/en-us/entra/msal/dotnet/acquiring-tokens/desktop-mobile/device-code-flow (`updated_at` 2026-11-02): the user goes "to a URL (for instance, `https://microsoft.com/devicelogin`), where the user will be prompted to enter the code". Nothing about a pre-filled code. Microsoft Q&A 2150552 (https://learn.microsoft.com/en-us/answers/questions/2150552/query-string-for-user-code-in-verification-uri-for, answer of 2025-01-23 by a Microsoft employee and moderator): "embedding the `user_code` directly into the `verification_uri` (e.g., as a query string) is not supported. User interaction is required, and the user must manually enter the code". MEASURED (pages read).
3. **Plainly:** neither (1) nor (2) is documented. Any undocumented query parameter on Microsoft's page was NOT tried (no HTTP to Microsoft's sign-in, no device code started) and must not be relied on.
4. **Consequence (DERIVED):** with Microsoft's path, the code always reaches Microsoft's page by the user's hand (type or paste). "The info in the QR" can only be had by a QR that points at OUR address, and every such design needs the phone to reach our server (section 4).

## 1. Route Q (PRIMARY): a QR of our own short link; the phone page hands the code to Microsoft's page

### Flow end to end
1. Printer: the user presses **Datasec phone**. `POST /panel/entry/phone` is unchanged: only a device in the table that proves its panel key starts anything (`PanelPhoneSignIn.cs:405-444` at the pin). The server makes ONE device-code start (unchanged) and the entry, which now also holds a **link** of 16 random bytes (CSPRNG, base64url, 22 characters) beside the existing binder (32 bytes, `:94`).
2. Printer page: the QR is drawn for `https://<HostName>/p/<link>` (our address), not for Microsoft's. The code and `microsoft.com/devicelogin` stay on the screen as the typed fallback (section 5).
3. Phone: the camera opens `GET /p/<link>`. While that link's entry waits, the page shows the printer's name, "Only continue if you are standing at this printer", the code in large type and ONE button, **Copy code and open Microsoft**: in the tap it copies the code (the browser's clipboard call needs that tap) and goes to `https://microsoft.com/devicelogin`. The user pastes and signs in on Microsoft's own pages. Otherwise (no entry, not waiting, link expired) a fixed "This code has ended; start again at the printer" page, the same for every case.
4. Microsoft: the device-code sign-in as today. The server's existing wait (`PanelPhoneSignIn.cs:215-245`) receives the grant for THAT entry's device code.
5. Printer: X347's state route (`/panel/hub/phone/state`) sees the entry leave Waiting; the page goes once to `/panel/hub/phone`, which opens the panel session exactly as today (`:548-586`).

### Who can call each route with values they choose
| Route | Caller | Chosen values | What it can learn or do |
|---|---|---|---|
| `POST /panel/entry/phone` | a device that proves its panel key | none useful | unchanged |
| `GET /panel/hub/phone`, `/qr`, `/state` | anyone, any cookie | the binder cookie | only its own binder's entry (unchanged, X347) |
| `GET /p/<link>` (NEW) | anyone who reaches the host | the link | the code of a WAITING entry whose 128-bit link it names; nothing is taken, no cookie set |
| Microsoft's pages | the user | the code | Microsoft binds the sign-in to that device code |

**Binding (DERIVED):** the printer is bound to the sign-in by Microsoft's own device code, as today; the link only displays that code. A link names one entry (fixed-time compare against every entry, the binder's `Find` form at `:248-266`). Guessing a link: 2^-128 per try. The route still carries a per-source and a global request limit, for load only.

### Token custody (the 2026-12-05 ruling, option c "Keep the design as written": "Encrypted session records stay")
Unchanged from the landed phone sign-in: the server's wait holds the user's grant in memory in the entry until the printer page takes it or the entry ends (`Lifetime` = 15 + 5 minutes, `:35`); then the token broker takes it as the redirect sign-in's grant is taken ("no new store", `Identity.Entra/DeviceCode/README.md:81`). The phone never receives a token; the new route holds and shows only the code. DERIVED.

### The security trade-off (the QR now holds a live link)
- **Who can use it:** whoever sees the printer screen, or a photo of it, while the entry waits. The same people can read the code that is already printed in plain text on that screen today, so Route Q adds reach (a photo opened away from the printer), not a new audience. DERIVED.
- **How long:** bound the link shorter than the code: proposed 5 minutes from the start (Microsoft's code lives 15 minutes, "the user has 15 minutes to sign in", page above). After 5 minutes the QR is dead and the typed fallback stays. PREDICTED design value, Q2.
- **What an intruder gains:** with the code, an intruder signs in with THEIR OWN work account (the app is single-tenant, so a member of the client's tenant) and the printer opens a session as them. The person at the printer would then scan into the intruder's OneDrive. This risk exists today with the printed code. Mitigation: the launcher shows who is signed in (UNMEASURED that it does on the M577), and the link page shows the printer's name.
- **Phishing shape:** an attacker sends a victim the link (or the code) from a printer the attacker stands at. If the victim signs in, the attacker's printer gets the victim's session. This is the device-code phishing shape, and it exists today. Mitigation on our page: the printer's name and location and the warning line before the button. Microsoft's page also names the app (UNMEASURED on this tenant).
- **New exposure:** one new route that anyone can call, on a name the phone can reach. It answers only for a 128-bit link and takes nothing.
- **Tenant risk:** a tenant that blocks device-code flow by Conditional Access breaks Route Q and today's route alike. Microsoft recommends blocking it (plan B2801 section 3, RELAYED). Route F does not depend on device code.

## 2. The 6-digit code (Route F only; not needed by Route Q)
If Route F is built: 6 digits by `RandomNumberGenerator.GetInt32(1_000_000)` (CSPRNG), redrawn while equal to a live entry's code (at most 32 live, `MaxHeld`, `:32`); life 5 minutes; non-taking lookup.
- **Tries:** a wrong guess names no entry, so "5 wrong tries" can only count per source plus a GLOBAL ceiling.
- **Attacker's best rate (DERIVED):** P(hit) <= G x L / 10^6, where G is the wrong guesses allowed globally and L <= 32 live entries. With G = 60 an hour and L = 32 all day: 1440 x 32 / 10^6 = 0.046 a day, the worst case (one hit in about 22 days of continuous attack). At a realistic L near 1: 0.0014 a day.
- **The ceiling:** when it trips, the typed-code form closes for the rest of the hour and the QR path keeps working. Per source: 5 wrong in 5 minutes.
- **Caveat (DERIVED):** the host refuses forwarded headers (`ServerHost.cs:118`) and uses the TCP peer as the caller (`SignInRoutes.cs:124`). Behind the lab relay or an Azure front end, every phone may share one source, so the global ceiling carries the bound, not the per-source limit.
- **Phishing:** as Route Q; the page shows the printer's name before sign-in. The table holds no name today: `PanelDevice(Serial, Host, SoapPort, CertificateSha256, PrinterUri, AdminPasswordSecret)` (`PanelDevices.cs:16`), so lane L3 adds an optional display name.

## 3. Route F (FALLBACK, only if Route Q cannot work): our link, Microsoft's normal authorization-code sign-in
Use Route F if a tenant blocks device code, or if the product owner wants no paste step. The QR (or the typed short address plus 6 digits) opens our page. The page shows the printer's name, then a **Sign in** POST: the server calls `EntraSignIn.Begin(null)` (PKCE, `prompt=login`, `EntraSignIn.cs:104-111`) and keeps state -> entry. It sets a host-only phone cookie that binds the callback to the phone that pressed Sign in, then answers 302 to Microsoft.
- **Callback:** `/oxpd1/signin/callback` (`ServerHost.cs:204`) dispatches by state today: the panel's table first (`PanelSignIn.cs:335`), else the agent's. Route F adds a third table there. Because the redirect URI is the one the app already has, no app-registration change is needed (DERIVED).
- **Grant:** redeemed once (`EntraSignIn.CompleteAsync`) and held in THAT entry until the printer page takes it. Same custody as the panel redirect sign-in (`PanelSignIn.cs:382`).
- **Binding:** state -> entry, phone cookie -> state, printer binder -> entry.
- **Cost:** 2 to 3 lanes; it touches `PanelSignIn.cs` (not X347's) and X347's four files. It needs the phone to reach the server for both the page AND the callback, so it has no typed fallback when the phone cannot reach the server. It removes the device-code dependency. The device-code route then stays as the fallback on the printer screen.

## 4. Reachability (UNMEASURED today; decisive for both routes)
- **Phase 1** (the 2026-11-27 ruling, option a: "server in the client's Azure for Phase 1"): the phone must reach a name of that server, from the internet or the client's Wi-Fi. The name must have a certificate the phone trusts. UNMEASURED; it is the client's network design.
- **Lab today (RELAYED, X332 STATUS dry run):** the printer's name `printsuite.mock.datasec-rd.com` resolved to `192.168.20.220`, the Mac running the relay listener (S1). TLS was verified against `<project>/.tools/ca-ceremony-20261201/public/root.crt`, a Datasec private root (X332 kit PLACES). A phone does not hold that root, so Safari would warn or refuse (DERIVED). The phone's own DNS answer for that name is UNMEASURED.
- **Route Q degrades:** if the phone cannot reach the link, the printed code at `microsoft.com/devicelogin` still works (today's path). **Route F does not degrade:** it needs the server.
- **First measurement (a window with the product owner's phone, relay up, no build):** on the lab Wi-Fi, Safari opens `https://printsuite.mock.datasec-rd.com/health` (route at `ServerHost.cs:197`, answers `ok`). Record: (a) the name resolves or not; (b) a certificate warning or not; (c) `ok` shown. Then the same on mobile data. This is a Tuesday kit plus his phone; it sends no request to any hosted host from an agent.

## 5. Screen changes (the 2026-12-08 v2 approval covers the current screen only; these need his approval again)
- **Printer, Route Q:**
  - Step 1 becomes "Scan with your phone camera". The QR is now OUR link; its version grows from 3 to 4 or 5. For `https://printsuite.mock.datasec-rd.com/p/` plus 22 characters (63 bytes) it is version 5 (37 modules, against 29). With a 16-character link (96 bits, 57 bytes) it is version 4 (DERIVED from the ISO level-M byte capacities 42/62/84; not run through `QrCode.cs`). So the v2 per-panel module sizes change; on 480 x 272 at 4 px the symbol grows from 148 to 180 px with the quiet zone.
  - Step 2 becomes the fallback line: "No camera? Open microsoft.com/devicelogin and enter:" plus the code.
  - The Microsoft address under step 1 goes.
- **Phone page (NEW, never approved):** the printer's name and location, the warning line, the code large, one button "Copy code and open Microsoft", and the ended page.
- **Route F instead:** the printer shows the QR plus 6 digits and the short address; the phone page shows the printer's name and "Sign in with Microsoft".

## 6. Lanes (Route Q)
X347 (LIVE, Step 4 at 11:30, its STATUS) owns `Hub/PhoneSignInPage.cs`, `Hub/HubPaths.cs`, `Server/Oxpd1/PanelPhoneSignIn.cs`, `Server/ServerHost.cs`, `PhoneSignInPageTests.cs`, `PanelPhoneSignInCellTests.cs`, `Hub/README.md` and `Server/README.md`.
| Lane | Owned paths | Size | Gate | Order |
|---|---|---|---|---|
| L0 reachability window | none (measure only; his phone) | small | none (no code) | FIRST, any time the relay is up |
| L1 link + phone page | `PanelPhoneSignIn.cs` (link, `/p/` route), `HubPaths.cs`, `ServerHost.cs`, NEW `Hub/PhoneLinkPage.cs`, `HubStrings.cs`, two test files plus a new `PhoneLinkPageTests.cs`, both READMEs | medium, about 10 cells | G1 | after X347 lands |
| L2 printer page | `PhoneSignInPage.cs` (QR to our link, fallback line, per-profile QR scale) and its tests; merges with the approved v2 restyle lane | small-medium | G1 | after L1 and his screen approval |
| L3 printer name | `Server/Panel/PanelDevices.cs`, `PanelDeviceCellTests.cs` (optional `DisplayName`) | small | G1 | DISJOINT from X347 (startable now if Tuesday reorders it first) |
- **Microsoft device code:** stays the path in Route Q. In Route F it stays as the printer's typed fallback.
- **Before any route is tested end to end:** the "you don't have permission" refusal of 2026-12-08 must be diagnosed and cleared (plan B2801 section 3).

## Never run
No build, compile or test. No HTTP to the test server, the relay, Microsoft's sign-in or any hosted host. No az, no printer, no device code started. The QR versions are computed from the standard's capacity table, not the project's encoder. Nothing written outside `tuesday/briefs/` and the scratch folder.

## Stamp
- (S1) STAMP: ____
- (S2) BASE: ____
- (S3) ROUTE CHOSEN BY THE PRODUCT OWNER: ____

READ-WHOLE-BY-TUESDAY: ____
