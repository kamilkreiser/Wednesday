# B2968: does the phone sign-in register the printer? (OXPd main dd17b4cf)

Read-only. Tree taken with `git archive dd17b4cfde656f1f877d55996573fdb374fb3844` from the local clone `.tools/b2963a-x420/clone` into the session scratchpad. Nothing was built, run, or sent. All `src/...` lines are at dd17b4cf. Doc lines are the working copy in `1_Project_Definition/`.

## 1. Plain-English answer (for the product owner)

**Not quite.** The printer is set up once by an administrator, who puts a secret key into its Datasec button. The server only starts a sign-in when that key arrives. The phone sign-in adds no further trust to the printer.

What the number match creates is a sign-in for **one person on one printer**. The printer's browser gets a random cookie that points to a record kept only in the server's memory. The Microsoft tokens never leave the server.

**How long:** it ends after **3 minutes with no tap**, on Sign out, when someone else signs in at that printer, or when the server restarts. While it is in use there is **no maximum length**.

**Reuse if stolen:** the QR link and the number each work only once. The session cookie does not. It is **not tied to the printer's address or a certificate**, so anyone who copied it could use it from another machine that can reach the server until it expires.

## 2. Evidence table

| # | Claim | Evidence | Status |
|---|---|---|---|
| E1 | The printer is pre-registered by an operator command that runs on the server, not by the sign-in. It makes a random panel key, stores only its SHA-256 in the host's secret store, and writes the key into the printer's home-screen button. | `src/Datasec.Suite.Server/Oxpd1/Oxpd1EnrolPanelKeyVerb.cs:12-19` | MEASURED |
| E2 | A printer must be in the configured device table (serial, address, the pin of its certificate for the server's outbound calls, optional panel-key hash). | `src/Datasec.Suite.Server/Panel/PanelDevices.cs:10-27`, `:53` (most devices 1024) | MEASURED |
| E3 | The phone entry starts only for a table device whose posted `panelkey` hashes to the stored value, compared in fixed time against every slot. Two slots allow rotation. | `Oxpd1/PanelPhoneSignIn.cs:540-579`; `Oxpd1/PanelSignIn.cs:286-320` | MEASURED |
| E4 | No client certificate and no IP binding on panel or phone routes. The only use of `RemoteIpAddress` in `src` is the agent sign-in's rate-limit key. | grep over `src`: `Oxpd1/SignInRoutes.cs:124` is the only hit | MEASURED (grep) |
| E5 | QR link: 16 random bytes, live 5 min, spent once. Callback wait is 10 min, guarded by a 32-byte phone key cookie. The match is 2 min with ONE pick from 3 choices (10-99). The whole entry is dropped at 22 min. | `Oxpd1/PhoneLink.cs:35-76`, `:322-336`; `Oxpd1/PanelPhoneSignIn.cs:44-45`, `:159-189` | MEASURED |
| E6 | The phone keeps nothing of ours. Its phone-key cookie is cleared at the callback whatever the outcome, and the code is held unredeemed until the printer's pick. | `Oxpd1/PhoneLinkRoutes.cs:152-153`, `:37-38` | MEASURED |
| E7 | After a correct pick, the server redeems the code with Microsoft and signs the user into the token broker under `(device serial, Oxpd1, "panel-"+32 random bytes)` with idle time `PanelSessions.IdleTimeout`. It then opens a panel session and answers 303 `/panel/apps` with `Set-Cookie: __Host-dspanel=<id>; Path=/; Secure; HttpOnly; SameSite=Strict` (no Max-Age, so it is a browser-session cookie). | `Oxpd1/PanelPhoneSignIn.cs:699-711`, `:788-826`; `:519` | MEASURED |
| E8 | What the printer gets is only that cookie: an opaque 43-character id. No Microsoft token, no OXPd credential, and no HP opaque authentication token go to the printer in this flow. (The agent path is different and does hand HP an opaque token: README:223-226.) The sign-in does not sign the printer's own HP user in. | `Panel/PanelSessions.cs:13-19`, `:71-79`; `Oxpd1/PanelSignIn.cs:198-199` (same design, panel branch) | MEASURED (flow); the printer's own behaviour UNMEASURED |
| E9 | Microsoft tokens are held by the broker only: in memory, plus a record encrypted by the record store, kept while the session lives. The broker never reads a token. | `src/Datasec.Suite.Sessions/TokenBroker.cs:8-13` | MEASURED |
| E10 | Panel sessions are memory only, capped at 64. **Idle timeout is 3 minutes**, and each lookup resets the clock. There is **no absolute lifetime** field or check. | `Panel/PanelSessions.cs:24`, `:30`, `:84-101`, `:129-138` | MEASURED |
| E11 | The broker also uses idle-only expiry. It refreshes tokens near expiry through `ITokenRefresher`. A grep of `src` for an absolute or maximum session life found none. The real ceiling is therefore Entra's refresh-token or Conditional Access policy. | `TokenBroker.cs:300-335`, `:654-656`; `SessionRules.cs:12-13` (idle allowed 1 s to 24 h) | MEASURED (code); Entra ceiling UNMEASURED |
| E12 | Every page re-checks the cookie and also asks the broker for the token of `(handle, session.Device)`. A broker refusal ends the panel session. The device is the one stored server-side at sign-in, not anything in the request. | `Panel/PanelRoutes.cs:29-33` (summary), `:652-675`, `:684-703`; `TokenBroker.cs:619-634` | MEASURED |
| E13 | The broker holds ONE session per device. A new sign-in at the same printer ends the previous user's session, and the previous cookie then fails its next broker check. | `ITokenBroker.cs:11-12`; `TokenBroker.cs:101-108`; `Oxpd1/PanelSignIn.cs:198-200` | MEASURED |
| E14 | Sign out (POST with the session's form key) ends the broker session, drops the panel session, wipes scans and spool, clears the cookie, and, when the request carries an HP UI context id, asks the device to end its user session. | `Panel/PanelRoutes.cs:583-617` | MEASURED |
| E15 | Restart: panel sessions are in-memory, so every cookie dies. Broker records may be restored within a 10-minute restart window, but no cookie can reach them. | `Panel/PanelSessions.cs:14`; `TokenBrokerOptions.cs:15`; `TokenBroker.cs:785` | MEASURED (restore orphaning DERIVED) |
| E16 | Replay: a copied `__Host-dspanel` value is accepted from any client that reaches the host over HTTPS while the session lives. The form key that POSTs need is rendered into pages a GET returns, so the cookie alone is enough. | E4 + E12; form key rendered at `Panel/SharePointRoutes.cs:323`, `Panel/UniversalPrintRoutes.cs:128` | DERIVED |
| E17 | No post-sign-in keep-alive was found: the only page timers are on the sign-in hub pages. An unattended session therefore ends at 3 min unless something keeps requesting. | grep `setTimeout`/refresh over `src/Datasec.Suite.Panel`: hits only in `Panel/Hub/PhoneSignInPage.cs:181,198,200` | DERIVED (grep) |

### Docs vs code

| Doc says | Code says | Where |
|---|---|---|
| Panel sessions are dropped after **330 s** idle, "the broker session's own idle time" | **180 s** (`IdleTimeout = 3 min`), used for both the panel session and the panel broker session | `src/Datasec.Suite.Server/README.md:363-364` vs `Panel/PanelSessions.cs:30`, `Oxpd1/PanelPhoneSignIn.cs:797`. The product owner chose 3 minutes (CLARIFICATIONS.md:3958, :3962), so the code matches his ruling and the README is stale. |
| Panel front end: "state carried in URL/POST + server session, **not cookies**" | A cookie carries the session id | `1_Project_Definition/Design/02_architecture.md:372` vs E7 |
| "A session is bound to (device serial, platform session id) ... protects only together with the per-device page credential" (R23: "a panel page request is not bound to a device") | Still true. The device lives server-side and no per-request device credential is checked on pages. | `02_architecture.md:677`, `:1024`; E12/E16 |
| SEC-02: "device/session-bound, short-lived and single-use QR transactions; reject replay ... not yet designed" | The QR/link transaction is single-use and short-lived (E5). The resulting session is not device-bound (E16). | `02_architecture.md:757` |
| Phone-side sign-in "not built; comes back only if the M577 full-page test fails" | Built and being tested | `02_architecture.md:1321` vs CLARIFICATIONS.md:4272, :4374-4376 (the owner's test-only reading). The design doc has not caught up. |
| "No device client certificate" (device to server) | Consistent | `02_architecture.md:251`, `:633` |

## 3. Gaps / risks worth a ticket

1. **Session cookie is a bearer token with no device binding** (E16). Copied from the printer, logs, or a proxy, it works from anywhere that can reach the server, for up to 3 idle minutes after the last use, and indefinitely while it keeps being used. Possible fixes: bind it to the source address the sign-in came from, require the panel key or a per-device credential on page requests (R23), or keep the host unreachable except from printer networks. Whether the deployed host is reachable from outside the printer network is UNMEASURED.
2. **No absolute session cap** (E10, E11). A session kept active never expires on our side, and broker token refresh continues until Entra stops it. Add a hard maximum, for example 15-30 min or one job.
3. **Walk-away at the printer.** The phone flow signs in only our panel, not the printer's HP user (E8). The printer's own inactivity timeout (60 s on the lab M577, being set to 180 s, CLARIFICATIONS.md:4392) does not tell our server. Within the 3-minute window, the next person at the printer could land in the previous user's session if the panel browser reopens `/panel/apps` with the cookie. UNMEASURED on a device and worth a test row in the Thu 17 / Tue 22 session.
4. **Number match is one in three** (E5). Someone with the panel key, or a cloned screen, who phishes a victim into scanning their QR has a 33% blind-guess chance on the single pick. A 1-in-3 risk may be acceptable alongside the printer name and location shown on the phone (`PhoneLinkRoutes.cs:76-80`), but it should be a decision, not a default.
5. **The panel key is a static secret on the printer** (E1, E3). It sits in the button's post string, readable by anyone with printer admin. Exposure lets someone start sign-ins "as" that printer, limited to 6 per 60 s (README:295). Rotation exists (`--rotate`, two slots). Write down a rotation and revocation runbook.
6. **Docs drift.** The Server README says 330 s; the architecture doc says "not cookies", says the phone path is "not built", and still lists SEC-02's device-bound session as undesigned. Update these.
7. Minor: the link's Sign-in POST is not refused when the request carries neither `Origin` nor `Sec-Fetch-Site` (`PhoneLinkRoutes.cs:23-25`, `:172-182`). Broker records restored after a restart are orphaned until their idle time lapses (E15).

B2968: DONE
