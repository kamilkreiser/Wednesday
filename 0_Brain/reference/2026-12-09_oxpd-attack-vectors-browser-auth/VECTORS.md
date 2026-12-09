# B2913 OXPd attack vectors, first tranche: browser compromise and auth flows (Datasec / OXPd_2)

Reader: one read-only security reader (Opus), Wed 2026-12-09, started 16:02:14 AEDT (`date`). Commission:
`2_Project_Files/tuesday/briefs/2026-12-09_B2913_OXPD-ATTACK-VECTORS-BROWSER-AUTH_COMMISSION.md`, read whole.

Shas read:
- **main** = `23369c110b648b4bf2f86bbfc705066863edc576` (GET `repos/datasecau/OXPd_2/commits/main` at 16:02).
- **PR 276 head** = `4fdae5bdee7bf0268a0284ab42f62b626d368615` (its one parent is main). Every file:line below is at
  `4fdae5b` unless marked. Files outside PR 276's six paths are byte-equal at main (the diff is six files; gate
  B2911 says the same).

Abbreviations: `SV` = `src/Datasec.Suite.Server`, `HB` = `src/Datasec.Suite.Panel/Hub`, `ENTRA` =
`src/Datasec.Suite.Identity.Entra`, `PPS` = `SV/Oxpd1/PanelPhoneSignIn.cs`, `PLR` = `SV/Oxpd1/PhoneLinkRoutes.cs`,
`PL` = `SV/Oxpd1/PhoneLink.cs`, `PSI` = `SV/Oxpd1/PanelSignIn.cs`, `README` = `SV/README.md`.

Grades: MEASURED = seen in the code at the named sha (static read; no test, build or device run by this reader).
DERIVED = reasoned from that code. UNMEASURED = depends on a device, browser, tenant or person not observed.
This tranche is NOT the full review (see OUT OF SCOPE).

---

## A. Browser compromise

### V01. Remote phishing of the phone link, then a blind 1-in-3 pick at the printer
- **Surface:** the link page and its Sign in, `PLR:56-116` (GET/POST `/p/{link}`); the number match,
  `PL:61` (`ChoiceCount = 3`), `PL:64-67` (10 to 99), `PL:276-297` (`Pick`, one try).
- **Attacker and what they control:** a person at the printer who presses the phone button (or, remotely, a holder
  of the device's static panel key, BACKLOG 390, who starts a phone entry from a laptop and reads the QR PNG). They
  send `https://<HostName>/p/<link>` to a victim within the link's 5 minutes (`PL:70`) by mail, Teams or SMS
  ("sign in to release your print").
- **What they get:** the victim opens a page on OUR genuine host that names the real printer and location
  (`PLR:66-70`), signs in at Microsoft (MFA passes, it is the victim), and the victim's phone shows the number. The
  attacker at the printer picks one of three: 1 in 3 blind, near-certain if the lure asks the victim to read the
  number back. A right pick hands over the code (`PL:288-293`), which becomes a panel session in the victim's name:
  OneDrive, SharePoint, Teams and Mailflow through the panel (read, print, scan-to, send).
- **Current defence:** 5-minute link, single spend (`PL:198-217`), the phone key binds the callback to the phone
  that spent (`PL:249-252`), one pick per link, the GET page's warning (`HB/HubStrings.cs:271`, "If someone sent you
  this link, close this page", RELAYED from kit B2901A). None of these stops a victim who follows the lure.
- **Severity:** High once the printer's pick lands (account takeover of any tenant user who can be phished, no
  credential theft needed). Today the chain stops: PR 276 ends a Matching link at the printer page
  (`PPS:535-546`, Matching drawn as Refused), so no session results yet.
- **Grade:** DERIVED (the pick is in `PL.cs` but not wired to a route at 4fdae5b; the warning text RELAYED).
- **Fix shape:** make the printer side need the number, not a choice: type the 2-digit number on the panel (1 in
  90) or show more choices, and lock the link after one miss (already so). On the number page say "tap this ONLY on
  the printer in front of you: <printer name>; if you did not just press it, close this page".
- **Already filed?** No (the 1-of-3 bound is named as a LIMIT in kit B2901A's SECURITY, not as a vector).

### V02. Another site's page auto-submits the Sign in POST, skipping the link page's warning
- **Surface:** `PLR:78-116` (POST reads no Origin or Sec-Fetch-Site).
- **Attacker / gets / defence / fix:** as recorded in lane X399 (kit B2901A) and gate B2911 F3 (README silent on the
  gap until X399 lands). Not re-ticketed here.
- **Severity:** Medium (removes the one human check before V01). **Grade:** MEASURED by kit B2901A, RELAYED.
- **Already filed?** Lane X399 (kit `2026-12-09_B2901A_SEAT-X399_oxpd2-phone-link-xsite-post.md`) and B2911 F3; no
  BACKLOG number yet.

### V03. Lookalike host or QR sticker: adversary-in-the-middle proxy of Microsoft's sign-in
- **Surface:** the QR on the printer (`PPS:551-567`) and the phone's Microsoft sign-in (`ENTRA/EntraSignIn.cs:64-118`);
  the phone user has no way to tell our host from a lookalike.
- **Attacker and what they control:** anyone who can stick a QR over the printer's screen area or send a link to a
  lookalike host (for example `print-suite-<org>.com/p/...`) that reverse-proxies Microsoft's real sign-in
  (Evilginx-class kit).
- **What they get:** the victim's Microsoft session cookie and tokens directly from Microsoft, MFA included. This
  bypasses our server entirely, so the number match does not help.
- **Current defence:** none in our code. `prompt=login` (`ENTRA/EntraSignIn.cs:111`) makes users type a password on
  every print, which habituates them to the step the proxy needs.
- **Severity:** Medium (needs a lure or physical access; the impact is tenant account takeover, but the weakness is
  Microsoft sign-in in general, which we make routine).
- **Grade:** DERIVED; tenant Conditional Access in a customer UNMEASURED.
- **Fix shape:** recommend in the install guide a Conditional Access authentication strength (phishing-resistant:
  passkey or Windows Hello) for the OXPd app; print the host name in large text beside the QR; reconsider
  `prompt=login` against `max_age`.
- **Already filed?** No.

### V04. A bystander spends the link first: the printer user's session becomes the attacker's (login swap)
- **Surface:** `PPS:181-208` (first POST wins), `PL:276-297` (pick).
- **Attacker and what they control:** someone near the printer photographs the QR and posts the link before the
  user's phone does; signs in as THEMSELF.
- **What they get:** the user's phone sees the ended page; the printer shows three numbers the user does not have.
  If the user taps one anyway (1 in 3), the panel session is the attacker's account: the user's scans go to the
  attacker's OneDrive or Teams, mail is sent from the attacker's mailbox with the user's documents attached.
- **Current defence:** single spend; one pick. Nothing tells the user to cancel rather than guess.
- **Severity:** Low (physical proximity, a guess by the victim, and the victim sees a wrong identity on the launcher
  only if it shows one).
- **Grade:** DERIVED (pick not wired at 4fdae5b).
- **Fix shape:** the printer's match page says "If your phone shows no number, press Cancel" and offers Cancel as
  the first control; the launcher shows the signed-in user's name before any scan or send.
- **Already filed?** No.

### V05. Kiosk residue: the next person at the printer inherits the last user's session or pending sign-in
- **Surface:** `SV/Panel/PanelSessions.cs:30` (idle 330 s, sliding at `:99`, no absolute lifetime) and the
  host-only session cookie with no Max-Age (`SV/Panel/PanelRoutes.cs:56`, `PSI:222`); the phone entry's binder
  (`PPS:408`, 22 minutes) and `Resumes` (`PPS:102-110`, `:485-489`): a second press of the phone button in that
  browser takes over the earlier entry.
- **Attacker and what they control:** the next person at a shared printer, using the panel browser's Back/history or
  pressing the Datasec phone button again.
- **What they get:** within 330 s of the last request, the previous user's launcher and apps; or the previous user's
  pending phone sign-in page (whose later pick then lands in the new person's hands).
- **Current defence:** idle-out 330 s; explicit sign-out asks the device to end its session (`SV/Panel/PanelSessionEnder.cs`);
  nothing ends a panel session when the printer's UI resets or the user walks away. README `:864` names "a copy of the
  panel cookie works until ... 330 s".
- **Severity:** Medium (no skill needed; shared devices are the product's setting).
- **Grade:** DERIVED; whether the printer's browser keeps cookies and history across its UI reset is UNMEASURED.
- **Fix shape:** an absolute panel lifetime (for example 5 minutes), end the panel session on the device's own
  sign-out/reset notification, `Cache-Control: no-store` is already set, so add a binder check that the page's
  `OXPd.UIContextId` matches the one the session was opened under.
- **Already filed?** No BACKLOG item; it is design requirement SEC-01 (`02_architecture.md` section 6.8, proof owned
  by Jira OXPD2-75, "next-user browser cache and native Home/Back: not yet designed").

### V06. The printer's embedded browser is defended against XSS and framing by CSP alone
- **Surface:** `src/Datasec.Suite.Panel/PanelFrame.cs:39` (CSP with `frame-ancestors 'none'`, `script-src 'self'`);
  output encoding `src/Datasec.Suite.Panel/PanelHtml.cs:29-66` (sound: every unit above `~`, every control and the
  five markup characters encoded). No `X-Frame-Options` and no `Strict-Transport-Security` anywhere in `src`
  (`git grep -i -c`: 0 each; control `frame-ancestors`: 1).
- **Attacker and what they control:** any value that reaches a panel page (printer names from the device table, file
  and folder names from OneDrive/SharePoint/Teams, mail subjects and bodies) or a page that frames ours.
- **What they get:** today nothing found (encoding holds on the pages read). Risk is a future raw insertion, or an
  older FutureSmart WebKit that ignores CSP Level 2 `frame-ancestors`.
- **Severity:** Low. **Grade:** encoding and headers MEASURED; the printer browser's CSP support UNMEASURED.
- **Fix shape:** add `X-Frame-Options: DENY` beside the CSP in `PanelRoutes.RenderAsync` (`SV/Panel/PanelRoutes.cs:849-886`)
  and the phone pages; HSTS on the host; a repo rule that refuses string concatenation into page HTML without
  `PanelHtml.Text`.
- **Already filed?** No.

### V07. Our agent-driven test browser follows a hostile link or page and types oxpd.test2's password and TOTP into it
- **Surface:** the self-test Kam ruled on 2026-12-09 (card `datasec-oxpd-qr-selftest-browser-1209` = b; setup card
  `datasec-oxpd-test2-agent-code-time-1209`): an agent reads the printer's QR from a screenshot, opens it in this
  Mac's browser and signs in as `oxpd.test2` (lab tenant `kamildatasecrd`) with an agent-held TOTP.
- **Attacker and what they control:** text the agent reads: the QR's target, page text, printer display names, a
  mail or document in the test user's OneDrive, any web page the agent visits. Prompt injection into an AI browser is
  the subject of the video Kam named ("Invisible Hands: Hijacking AI Browsers", DEF CON; only its title was read).
- **What they get:** the agent navigates where the text says and enters the password and a valid TOTP on a lookalike
  page, or performs actions in the signed-in session (send mail, share files) on injected instructions.
- **Current defence:** none designed yet (the first agent sign-in is booked for 09:00 Thu 10 Dec).
- **Severity:** Medium (lab tenant only, but the user is licensed Business Premium: mailbox and OneDrive).
- **Grade:** UNMEASURED (not built).
- **Fix shape:** a host allow-list the agent checks before typing anything (our `Suite:HostName` and
  `login.microsoftonline.com` only); never follow a QR whose host is not ours; treat all page text as data in the
  agent's brief; record every navigation.
- **Already filed?** No.

### V08. The test browser shares Kam's real browser profile and its sign-ins
- **Surface:** the same self-test; "this Mac's browser" is not pinned to an isolated profile in the cards read.
  Claude in Chrome acts in the person's real Chrome with their own sign-ins.
- **Attacker and what they control:** as V07 (any injected text).
- **What they get:** actions in Kam's other live sessions in that profile (Datasec corporate mail and SharePoint,
  Azure portal, GitHub, the dashboard), far beyond the lab tenant.
- **Current defence:** none recorded.
- **Severity:** High (cross-tenant blast radius, the Datasec corporate tenant included).
- **Grade:** UNMEASURED (which browser and profile the agent will use).
- **Fix shape:** run the self-test only in a dedicated browser profile or the built-in browser pane with NO other
  sign-ins, cleared after each run; deny the agent other tabs.
- **Already filed?** No.

### V09. The agent-held TOTP sits beside the password, and transcripts can capture both
- **Surface:** the setup card says the TOTP secret lives "only in TUESDAY 4_Credentials/.env", where the password
  `OXPD_TEST2_PASSWORD` already is (card `datasec-oxpd-test-user-2-authenticator-1208`). Agent tool calls that type
  the password or a code are stored in the session transcript (this reader saw its own large tool outputs persisted
  under `TUESDAY/4_Credentials/.claude/projects/...`; it did not open them).
- **Attacker and what they control:** anyone or anything that reads that `.env` or a transcript (a stray agent, a
  backup, a sync copy to the T9 or NAS).
- **What they get:** both factors of oxpd.test2 from one file: MFA collapses to one secret.
- **Current defence:** gitignored folder.
- **Severity:** Medium (lab tenant; but the secret store is shared with other Tuesday secrets).
- **Grade:** DERIVED from the cards; the transcript content UNMEASURED (not opened, as ruled).
- **Fix shape:** keep the TOTP seed in the macOS keychain (not `.env`); Conditional Access for oxpd.test2 limited to
  this Mac's network location; no directory roles; alert on any oxpd.test2 sign-in outside a booked self-test; mask
  typed secrets in agent tool calls.
- **Already filed?** No.

---

## B. Auth flows

### V10. Unauthenticated agent sign-in starts fill Entra's shared pending table: site-wide sign-in denial
- **Surface:** `SV/Oxpd1/SignInRoutes.cs:106-151` (GET `/oxpd1/signin`: one header of HP's nonce form, no
  credential), bound per connection address (`:124`, 6 a minute, `:48`); the flow holds 64 contexts
  (`SV/Oxpd1/SignInFlow.cs:66`), each holding an Entra pending sign-in (`:121`); Entra's table is 64 for the whole
  host (`ENTRA/EntraOptions.cs:97`, 10 minutes `:94`) and is shared by the panel start (`PSI:100`) and the phone spend
  (`PLR:93`).
- **Attacker and what they control:** any HTTPS client that reaches the host (through the site connector every
  request arrives from `127.0.0.1`, README `:829-833`) sending one made-up `OXPd.AuthenticationContextId`.
- **What they get:** from two addresses (or through the connector, where every printer shares the attacker's
  6-a-minute budget), 64 agent contexts = 64 Entra pending sign-ins: every panel start and phone spend then answers
  503 (`TooManyPending`), and every printer's agent start 429/503, for as long as the attacker keeps going.
- **Current defence:** per-address bound; README Limits (d) `:817-818` names the flow's 64 filling, and `:834-836`
  says the panel's 32 and the phone's 16 leave the AGENT room; neither says the agent's 64 starve the panel and
  phone.
- **Severity:** Medium (denial of service on every printer of a site, no credential).
- **Grade:** MEASURED (the bounds and the shared table); the effect DERIVED; the connector's reachability from
  outside the site UNMEASURED.
- **Fix shape:** give each start kind its own Entra pending budget (or cap the agent's contexts at, say, 32), and
  key the agent start by something the device proves (as the panel starts are, BACKLOG 391), not the address.
- **Already filed?** Partly named in README Limits (d); no BACKLOG item. BACKLOG 391 closed this for the panel
  starts only. Gate B2911 F2 (Begin before the checks) is the same class for `/p/`.

### V11. The agent sign-in's start and callback are bound to no device and no browser
- **Surface:** `SV/Oxpd1/SignInRoutes.cs:106-151` and `:211-260` (state only; no binder cookie, unlike `PSI:357` and
  `PL:249`).
- **Attacker / gets:** as README Limits (a) to (c) `:810-824`: a start from any HTTPS client replaces a held sign-in
  of the same context; a completed context is answered to ANY device whose credential checks. Each needs the device's
  context nonce.
- **Severity:** Low (needs the nonce). **Grade:** MEASURED in the README, RELAYED.
- **Already filed?** Yes: accepted limit, CodeQL alerts 4 and 5 closed won't fix on Kam's tap (C-137); text item
  BACKLOG 224 (closed). Listed, not re-ticketed.

### V12. The panel key is static: whoever holds it starts sign-ins for that printer from anywhere
- **Surface:** `PSI:286-320` (`ProvesDevice`), `PPS:462`, README `:825-833`.
- **Attacker / gets:** a holder of the printer's button record (its admin password reads it) starts panel and phone
  sign-ins for that device from any host, ends the device's live broker session (one per device), and, with V01,
  phishes remotely without standing at the printer.
- **Severity:** Medium alone; it raises V01 to remote. **Grade:** MEASURED, RELAYED from the README.
- **Already filed?** Yes: BACKLOG 390 (open).

### V13. Two callbacks racing on one state can both be shown the number
- **Surface:** `PLR:136-139` with `PL:244-246`.
- **Already filed?** Yes: gate B2911 F1 (Minor), carried to lane S4. Listed, not re-ticketed.

### V14. A regression that called Entra's Begin before the link checks would let anyone fill Entra's table by POSTing junk links
- **Surface:** `PPS:181-208` (correct today: Ended and Full return before `begin()` at `:199`), no cell pins it.
- **Already filed?** Yes: gate B2911 F2 (Minor). Listed, not re-ticketed.

### V15. The panel entry's token path: a (handle, serial) pair is a bearer credential, and the entry has no cross-site check
- **Surface:** `SV/Panel/PanelRoutes.cs:66-133` (`EntryAsync`): any client posting a `token` the broker accepts and a
  `device` gets a panel session (`:115-126`); no Origin or Sec-Fetch-Site check, no panel key on this path.
- **Attacker and what they control:** (a) anyone who reads a printer's posted form (the opaque authentication token
  HP's macro expands into the button POST): opens a panel session as that user from any client; (b) a page shown in
  the printer's browser (a mail opened in Mailflow, if a link ever escapes) auto-posting the attacker's own pair:
  login CSRF into the attacker's account (scans go to the attacker).
- **Current defence:** the broker check `:117-124`; HTTPS; README `:862` names (a) as derived from HP's text.
- **Severity:** Low (needs the token from the device's own traffic, or a navigation inside the kiosk).
- **Grade:** DERIVED; how a device exposes the expanded token UNMEASURED.
- **Fix shape:** apply X399's `FromOtherSite` to `/panel/entry` and `/panel/entry/phone`; bind the token path to the
  panel key as the no-token path is.
- **Already filed?** No BACKLOG item (README Limits `:862` names (a) only).

### V16. Public client flows are still on for the test app, so anyone can run device-code phishing under our app's name
- **Surface:** C-342 (CLARIFICATIONS): `isFallbackPublicClient` set null to true on the test registration
  "OXPd Test Server" on 2026-12-07 for the device-code button; PR 274 (on main) took device code off the button's
  path (`git grep -i -E 'device.?code' 23369c1 -- src/Datasec.Suite.Server`: 0 lines; control `EntraSignIn` in the
  same tree: 5 files). No later entry records the switch turned back off (`isFallbackPublicClient`: C-342 only).
- **Attacker and what they control:** anyone who reads the app's client id (it is in every authorize address our
  302s send, `ENTRA/EntraSignIn.cs:102`).
- **What they get:** a device-code prompt branded with our app for a lab-tenant user, the "Minor-3" risk of PR 223's
  review (C-341), now with no product need.
- **Current defence:** the risk was accepted for the test environment (C-340/C-341) while device code was in use.
- **Severity:** Medium for the lab tenant; High if the same switch is ever set on a customer registration.
- **Grade:** the code MEASURED; the live registration state UNMEASURED (no Azure read, as ruled).
- **Fix shape:** turn the switch back off (C-342's own undo, a new grant), and add an install-guide line plus a
  Conditional Access policy blocking the device code flow for the app.
- **Already filed?** No.

---

## C. The rest (touching auth, read briefly)

No further vector found in the pieces read: the OXPd 1.x agent route's callback credential
(`src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/Oxpd1CallbackCredentials.cs:94-103`: 32-byte secret, SHA-256,
constant-time, one comparison on every path) and the OXPd 2 notification and callback routes (`SV/Oxpd2/NotificationEndpoint.cs:18-39`,
`SV/Oxpd2/CallbackEndpoint.cs:13-39`: HTTPS first, credential before the body). PKCE S256, nonce and id token checks
in `ENTRA/EntraSignIn.cs:95-111` and `:140-198` are sound. The panel sign-in's callback is bound to the starting
browser by its binder (`PSI:357`), so a phished authorize address fails there.

---

## TESTED / NOT TESTED / HOW

**TESTED (static read, file:line above):**
- Whole: `PLR`, `PL`, `PPS`, `PSI`, `SV/Oxpd1/SignInRoutes.cs` (start and callback), `SV/Oxpd1/AgentRoute.cs`,
  `Oxpd1CallbackCredentials.cs`, `Oxpd1CheckedAgentEndpoint.cs`, `ENTRA/EntraSignIn.cs`, `HB/PhoneLinkPage.cs`,
  `PanelHtml.Text`, `SV/Oxpd2/CallbackEndpoint.cs`; in part: `PanelSessions.cs`, `PanelRoutes.cs` (entry, render),
  `SignInFlow.cs`, `EntraOptions.cs`, `ServerHost.cs` route map (`:197-249`), `README` Limits `:806-875`.
- Header and value census over `src` by `git grep` at 4fdae5b with a positive control each (above).
- Prior work: BACKLOG.md (1.1 MB; 430 items; control `oxpd` 781 lines) for phish, qr, phone link, number match,
  device code, clickjack, xss, open redirect, prompt injection, panel key, callback credential, idle, kiosk, login
  csrf, session fixation, TooManyPending, MaxPending, refresh token, cross-site, decoy, 1 of 3, guess, Sec-Fetch,
  AiTM, lookalike, HSTS, X-Frame, opaqueAuthenticationToken (case-insensitive, `/usr/bin/grep -i -c`); hits read:
  items 224, 390, 391, 397, 430. CLARIFICATIONS C-137, C-340 to C-342; `02_architecture.md` sections 6.1, 6.2, 6.8;
  gate B2911 VERDICT-X398 and kit B2901A whole. No THREAT register exists under `1_Project_Definition/` (find by name:
  only `Review/R3_security-and-integration.md`, title read, body not read).

**NOT TESTED:**
- No build, test, exploit or request of any kind; no printer, Azure, Entra or live host touched.
- The printer's pick route (not in 4fdae5b); the device's browser (cookies, history, CSP support); Microsoft's real
  answers; the site connector's exposure; the test registration's live public-client state.
- Every panel app page's encoding (OneDrive, SharePoint, Teams, Mailflow, Universal Print) beyond the frame and the
  phone pages; mail HTML rendering.
- The OXPd 2 adapters (`src/Datasec.Suite.Adapters.Oxpd2/DeviceAuth`, `Device/`) beyond the two routes above.
- The video's content (title only); the R3 review's body.

**HOW:** `gh api -X GET` (main sha) with the project's GH_CONFIG_DIR; `git --no-optional-locks show/grep/ls-tree/diff`
in `<P>/.tools/b2891a-x398/clone` into this session's scratchpad; `grep`/`sed` on BACKLOG.md, CLARIFICATIONS.md and
`02_architecture.md`; a Python read (`-I`) of the dashboard's chat and decisions JSON for the 2026-12-09 rulings.
Nothing written outside this file and the scratchpad.

## OUT OF SCOPE (for the January full review)
Supply chain (NuGet, CI, the HP SPU), the secret store and its key, the session record store's encryption, token
refresh and revocation, Graph permission scopes and least privilege (SEC-03), the admin console, the OXPd 2 install
and device-token path, Universal Print keys and IPP, the card path (HID, CSA key OQ-8), scan and print spool data
(SEC-05), logs and telemetry (SEC-07), the site connector and Azure Relay, network attackers on the LAN (B2,
printer impersonation), the printer's own admin and firmware, denial of service beyond V10, and a threat model
document (none exists).

B2913 DONE: 16 vectors, 12 new
