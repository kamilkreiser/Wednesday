# Datasec OXPd Suite Server

## Security Architecture and Reference Design

Server-hosted sign-in and Microsoft 365 apps for HP OXPd printers | Deployed in the customer's own Azure and tenant | Every statement marked Built, Designed or Open

| DOCUMENT ID | VERSION / DATE | STATUS |
|---|---|---|
| DS-OXPD-SEC-ARCH-01 (proposed) | 0.2, 3 December 2026 | SECOND DRAFT FOR INTERNAL REVIEW |

Datasec | Version 0.2 | Engineering and security review edition

| DOCUMENT-USE NOTE: This is a reference design and a record of what is built. It is not a product compatibility statement, a certification or an approval of any customer tenant. Nothing in it has run against a printer, a customer tenant or a Microsoft service unless the line says so. |
|---|

### Document control

| Version | Date | Change | Author |
|---|---|---|---|
| 0.1 | 2026-12-03 | First draft, written from the design documents, the code on main and the review records of 2026-12-03 | Datasec engineering (drafting agent) |
| 0.2 | 2026-12-03 | Adds the port 443 network stance, the Universal Print release flow (designed, not built), the measurements of print-by-reference and push on the test printer, the printer-side hardening points, and the open question of which certificate store the printer's fetch trusts | Datasec engineering (drafting agent) |

### How to read this document

Every statement carries one of three marks.

| Mark | Meaning | Citation form |
|---|---|---|
| **Built** | In the code on the `main` branch of the product repository at commit `a0b323bf` (2026-12-02 22:26 UTC, pull request 147), read for this draft. Built means written and unit-tested. It does not mean run on a printer or a tenant: no part of the server has yet run against a real printer or a customer tenant (Server README:11-13) | `main file:line` |
| **Designed** | Written in the architecture or plan, or ruled by the product owner, and not built yet | `doc:line` (02 = architecture, 03 = plan, 05 = readiness, CL = clarifications register) |
| **Open** | A question with an owner, listed again in section 16 | owner named |
| **Measured** (new in 0.2) | Run on the test printer (an HP M577) on 2026-12-03 by a test tool on a lab computer, not by the product's code. It describes that printer on its firmware `2510156_069175` only | `PT:line` or `DN` with its clock |
| **Relayed** (new in 0.2) | Another party's statement passed on to us, not checked by us | who relayed it, and when |

Code paths are given relative to the repository root. `PERM` is the Microsoft 365 permissions review of 2026-12-03, approved by the product owner on 2026-12-03; `UPA` is the Universal Print analysis of 2026-12-03; `GV-1` to `GV-5` are the independent gate reviews of 2026-12-03; all are listed in SOURCES.md. New in 0.2: `PT` is the record of the test printer's print-by-reference and push tests of 2026-12-03 (10:17 to 10:23 AEDT); `UPP` is the Universal Print release build plan of 2026-12-03; `DN` is the engineering coordinator's log of 2026-12-03, which holds two port measurements of the test printer; `PO` is the product owner's written messages of 2026-12-03, quoted with their clock (AEDT); all are listed in CHANGES.md. The Built marks of 0.1 still cite main `a0b323bf`; main has since moved to `7e2c053c` (pull request 148, the Mailflow pages), and 0.2 re-reads only the lines it cites at `7e2c053c`, saying so on each. UNMEASURED marks a statement no one has tested.

# Executive design position (BLUF)

- **What it is.** One server product, the Datasec Suite Server, gives OXPd printers (HP FutureSmart printers that cannot run Workpath apps) the HP Authentication Suite: sign-in, the OneDrive, SharePoint, Teams and Mailflow apps, and Universal Print. The printer shows pages served by our server and sends card taps, scans and sign-in events to it; the server does everything else (02:13). **Designed.**
- **Where it runs.** In the customer's own Azure subscription and tenant, one server per site, in Phase 1 (02:14). The customer's tenant secret, the users' Microsoft tokens and the printer credentials live once, encrypted, on that server, never on a printer (02:18; 02:591). **Designed**; the encrypted store and the rule that no secret goes to a device are **Built** in part (section 8).
- **What is built today.** The OXPd 1.x path from end to end in code: the printer's sign-in agent route behind a per-device credential, the Microsoft sign-in started from the printer panel (authorization code with PKCE, `prompt=login`), the token broker, and the OneDrive pages (browse, scan to My Drive, print a PDF) with sign-out (main `src/Datasec.Suite.Server/README.md:3-13`). The OXPd 2 callback routes are built behind a per-device bearer credential. SharePoint, Teams and Mailflow pages are built as libraries but are not served by the host (Server README:216, 380-381). Universal Print registration material and the registration call are built; nothing calls Microsoft yet (section 6). No admin console is built (Server README:10).
- **Microsoft 365 permissions.** All delegated, so the server acts as the signed-in user and can reach only what that user can reach. The approved set mirrors HP's own setup guide for the current suite: `openid profile offline_access email`, `User.Read`, `Files.ReadWrite.All`, `Sites.ReadWrite.All`, `Team.ReadBasic.All`, `Channel.ReadBasic.All`, `ChannelMessage.Send`, `Mail.ReadWrite`, `Mail.Send`, with `People.Read` on the registration list only (PERM:69-83). **Designed** (approved by the product owner 2026-12-03). The code on main still asks for `User.Read Files.ReadWrite` by name (main `src/Datasec.Suite.Server/Composition/LibraryWiring.cs:154`); the change to request `https://graph.microsoft.com/.default` is owed (PERM:85).
- **Server hardening that is built and reviewed.** HTTPS-only checks on every printer and panel route; the build refuses the framework's forwarded-headers switch; no-store on every panel answer; a path guard against dot segments and encoded separators; logging categories that would carry codes, states or header values are switched off (section 10). Each landed with named limits, listed in section 16.
- **Release chain.** Every push runs build, tests, a release guard over the published files (no HP OXPd 2 library, no HP development CA, no OXPd 2 code in the OXPd 1.x edition), a secret scan with planted controls and a unit-test floor, on pinned actions (section 14). Round 2 of the release-guard change landed as pull request 147 (squash, 2026-12-02 22:26 UTC), with four limits named by its gate review (section 14; L-12).
- **Port 443 on the customer network (new in 0.2).** The product owner's preference, in his words: "port 443 is almost always open on most networks so lets that would be a preference. Asking for new ports to be opened changes the sales process significantly" (PO 09:52:55). The coordinator's design reading of it: every Universal Print leg and every IPP call from the server to a printer uses 443, and no new port is asked of customers. The OXPd 1.x services port 7627, already needed by OXPd 1.x sign-in, stays (section 9.1). **Designed** (the coordinator's reading, not a ruling of the product owner). On the test printer, IPP over TLS answered on 443 (DN 09:53:16) and every test request of 2026-12-03 went to 443 (PT:23). **Measured.**
- **Universal Print release (new in 0.2).** Held Pull jobs are sent to the printer when the user signs in there, and Secure jobs are picked by the user on a page our server serves, both delivered by our server pushing over IPP on 443 (section 6.4). **Designed, not built.**
- **What the test printer showed (new in 0.2).** The printer fetches a print-by-reference link over `https` and checks the server's certificate: a certificate signed by a CA in its store printed; a self-signed certificate and an unknown CA were refused in the TLS handshake before any request (PT:19-20). A one-use link was refused on its second use (PT:21). A pushed job over IPP on 443 printed with no credential (PT:22). **Measured.** The last is a hardening point, with the printer's advertisement of `none` security on its 443 address (section 10.4).
- **Biggest open items.** Whether Microsoft lets a third-party server register printers it does not run on for Universal Print (UPA:12-13); the network path from the server in Azure to the printers (N-5, 05:221); a context id of the OXPd 1.x sign-in that is not yet bound to its device (Server README:391-405); which certificate store the printer's https fetch trusts when our onboarding places the CA through OXPd itself (Q-13, new in 0.2); the first tenant tests and the first test of the product's own code on a printer, which have not run.

# 0A. Customer-tenant deployment and data-location baseline

The server is deployed into the customer's Azure subscription and signs in against the customer's Entra tenant: one customer tenant per installation (02:573). **Designed.** The test environment template already has this shape: a virtual network whose server subnet denies every inbound flow, a key vault, a Log Analytics workspace, a storage account without shared-key access, and an Ubuntu VM with a managed identity and Trusted Launch (main `deploy/azure/README.md:5-31`). **Built** as a template checked with what-if only; nothing is deployed from that folder (deploy README:81).

## Figure 0A. Component execution, persistent data and operator matrix

| Component | Runs where | Persistent data and its boundary | Status |
|---|---|---|---|
| OXPd printer and panel browser | The customer's printer, on the site network | No tenant secret and no Microsoft token is sent to the printer; the printer holds only the per-device callback credential and our server address in its solution context or agent record (02:591; 02:659) | Designed |
| Datasec Suite Server | A VM (or Windows service) in the customer's Azure subscription | Encrypted secret store on the server's disk; scan spool wiped per job (section 8) | Built in part |
| Microsoft Entra ID and Custom Security Attributes | Microsoft-operated, the customer's tenant | Users, card-to-user records (shared with the Workpath fleet), sign-in logs (02:805) | Microsoft service |
| Microsoft Graph and Microsoft 365 | Microsoft-operated, the customer's tenant | The user's files, sites, channels and mail; the server keeps none of it (02:373) | Microsoft service |
| Universal Print | Microsoft-operated, the customer's tenant | Print queues and jobs; the server keeps per-printer keys and certificates (section 6) | Microsoft service |
| Customer gateway (SignalR and Function App), if used | The customer's Azure | Phone-app sign-in messages; reused from the Workpath deployment (02:16) | Existing customer component |
| Log Analytics | The customer's workspace | Job statistics and supply records, same tables as Workpath (02:377) | Designed |
| Licence service | Datasec-hosted, or the Marketplace licence server in the customer's Azure (02:16) | Licence state per printer serial; no user data (02:638) | Designed |

## Which side starts each connection

| From | To | Port and protocol | Purpose | Status |
|---|---|---|---|---|
| Printer (OXPd 2) | Server | HTTPS, the server's port | Callbacks `/oxpd2/devices/{serial}/...` and notifications | Built (Server README:20-21) |
| Printer (OXPd 1.x) | Server | HTTPS | Sign-in agent `/oxpd1/agents/authentication` | Built (Server README:22, 98-125) |
| Printer panel browser | Server | HTTPS | Panel pages under `/panel/`, the sign-in start `/oxpd1/signin` | Built (Server README:23-35) |
| Printer (scan job) | Server | HTTPS | Scan upload to `/jobs/scan/{scan}/{secret}` | Built (Server README:37) |
| Server | Printer | TCP 443 | OXPd 2 REST; OXPd 1.x discovery tree | Designed (02:843); OXPd 1.x reads built, lab only (02:887) |
| Server | Printer | TCP 7627 | OXPd 1.x SOAP services | Built (Server README:337) |
| Server | Printer | IPP over TLS on 443 (0.2; was "631 or 443 by model") | Print, and Universal Print delivery | Built for panel print (Server README:261-263); 443 is the design reading of the product owner's preference (section 9.1); on the test printer a push over 443 printed (PT:22), **Measured**; other models Open (Q-04) |
| Printer | Server | HTTPS 443 (designed) | Fetch of a one-use print-by-reference link, only if that branch ships (section 6.4) | Designed, not built; the printer's https fetch measured on the test printer (PT:19) |
| Server | Microsoft Entra, Graph, Universal Print, Log Analytics | HTTPS 443, outbound | Sign-in, Graph calls, print registration, reporting | Designed (02:843); Entra and Graph calls built |
| Server | Licence service, customer gateway | HTTPS 443, outbound | Licence checks; phone sign-in messages | Designed (02:843) |
| User's phone | Microsoft Entra | Internet | Authenticator number match | Microsoft flow (02:17) |

No printer talks to another printer, and the printer never talks to Microsoft 365 for our apps: every Microsoft call is made by the server (02:676). **Designed.**

# 1. Requirements and scope

## 1.1 In-scope outcomes

- A user signs in at an OXPd printer with Microsoft's own sign-in page, with a card, or with the HP Secure Authentication phone app (02:425-439). **Designed**; the panel sign-in on OXPd 1.x is **Built** (Server README:127-169).
- Scan to and print from OneDrive, SharePoint and Teams; scan to mail and print mail with Mailflow; Universal Print Direct, Secure and Pull (02:551-569). **Designed**; OneDrive on OXPd 1.x is **Built** (Server README:171-281).
- One server per site in the customer's Azure, run by the customer, with the release scope split: the 20 December delivery is OXPd 1.x only and carries no OXPd 2 adapter, proven by a build switch and a release check; OXPd 2 follows for 12 January (02:23). The switch and the check are **Built** (Server README:81-94; section 14).

## 1.2 Explicit exclusions and constraints

- Nothing of ours sits inside Microsoft's sign-in or token handling: Microsoft's page runs as a full page of the printer's browser, never in a frame (02:17). **Designed** (ruled).
- No claim that a printer is a compliant or Intune-managed device, and no claim that a card tap or the phone app is Microsoft MFA (02:429). **Designed.**
- One sign-in stack per printer: Workpath or OXPd, never both, and no other vendor's sign-in solution beside ours (02:24; 02:812). **Designed** (ruled).
- No offline function is advertised (02:543). **Designed.**
- Two weaknesses of the existing product are carried by ruling, documented as accepted risks: the No-MFA refresh token stored in the directory, and one shared card and QR key (02:18; 02:723-724). **Designed** (ruled).

## 1.3 Design principles

| Principle | What it means here | Source |
|---|---|---|
| Secrets live once, on the server | No tenant secret, token or Universal Print key on a printer | 02:18, 02:591, 02:722 |
| A source address is never an identity | Every printer call presents its own per-device credential | 02:642 |
| Delegated access only for user data | The server acts as the signed-in user and reaches nothing that user cannot | PERM:1 |
| Mirror the customer's consent, do not narrow | The permission set matches what HP's guide already has customers grant | PERM:67-83 |
| Fail closed | A lookup or refresh that fails is an error, never "unknown card" or a stale token | 02:731; Entra README:54-58 |
| Say what is not proven | Every limit is named in the module README beside the code | e.g. Server README:378-482 |

# 2. Logical architecture

## 2.1 Component catalogue

| # | Component | Function and boundary | Status on main |
|---|---|---|---|
| C2 | OXPd 2 adapter | Receives the printer's callbacks; checks the per-device bearer credential before reading the body (02:365) | Built: routes and credential check (Server README:20-79); callback sink not wired (Server README:294-295) |
| C3 | OXPd 1.x adapter | SOAP client to the printer on 7627; agent endpoints for the printer's calls (02:366) | Built: client written from HP's service descriptions, lab use; agent route built (Server README:96-125) |
| C5 | Sign-in state machine | One actor per printer; card paths; binding of card user to token user | Built as a library (main `src/Datasec.Suite.SignIn/README.md:1-30`); not wired into the host |
| C6 | Session and token broker | Holds each session's tokens; refreshes; checks token subject equals session user | Built (main `src/Datasec.Suite.Sessions/README.md:5-40`) |
| C7 | Identity service (Entra) | Authorization code with PKCE as a confidential client; refresh; app-only token | Built (main `src/Datasec.Suite.Identity.Entra/README.md:8-20`) |
| C9 | Panel web front end | Server-rendered pages, no third-party scripts, state on the server | Built for OneDrive on OXPd 1.x (Server README:171-281) |
| C10 | App modules | OneDrive, SharePoint, Teams, Mailflow Graph calls | OneDrive served; others built, not served (Server README:380-381) |
| C11 | Job service | Scan receiver, spool, IPP sender | Built for scan to My Drive and PDF print (Server README:237-265) |
| C12 | Universal Print connector | Registration, device tokens, job polling and delivery | Registration material and calls built; loop not built (section 6) |
| C15 | Secret store | Encrypted local store; Key Vault provider designed | Built, local provider only (main `src/Datasec.Suite.Secrets/README.md:1-42, 153-160`) |
| C16 | Admin console and API | Entra sign-in for administrators, roles, Universal Print registration | Not built (Server README:10) |
| C19 | OXPd 2 solution bundle | HP-signed manifest; all hosts and credentials bound to the solution context | Designed (02:382) |

## 2.2 Trust boundaries

| Boundary | What crosses it | Rule | Status |
|---|---|---|---|
| B1 Printer and panel | HID bytes, callbacks, page requests: untrusted input | Every call presents the per-device credential; the server never trusts a source address | Designed (02:632, 642); built for OXPd 2 callbacks and the OXPd 1.x agent route |
| B2 Customer LAN or relay path | Any host may imitate a printer; OXPd 2 has no device client certificate | Per-device credential plus TLS; certificate pinning toward the printer | Designed (02:633-635) |
| B3 The server | Holds every high-value secret of the site | Encrypted store; outbound-only to Microsoft | Designed (02:636); store built |
| B4 Microsoft cloud and customer Azure | Tokens, Graph data, print jobs | Verified public TLS, no trust-all anywhere | Designed (02:637, 672) |
| B5 Licence service | Licence answers only | Receives no user data | Designed (02:638) |

Text diagram (who starts each connection; arrows point from the caller):

```
 [User's phone] --internet--> [Microsoft Entra ID]
                                      ^
                                      | outbound HTTPS 443 (sign-in, token, Graph, Universal Print)
 [OXPd printer]                       |
   callbacks, agent calls --HTTPS--> [Datasec Suite Server, customer Azure] --HTTPS--> [Graph, Universal Print,
   panel browser pages    --HTTPS-->   - secret store (encrypted)                         Log Analytics, licence]
   scan upload            --HTTPS-->   - token broker, sign-in, panel
                          <--443 (REST, IPPS) / 7627 (OXPd 1.x), pinned device certificate--
 B1 printer | B2 site network or relay | B3 server | B4 Microsoft and customer Azure | B5 licence
```

# 3. Identity and card sign-in

## 3.1 Card-to-user records

A card is mapped to a user through the Entra Custom Security Attribute set `HPAuthenticationSuite`, with the same key and algorithm the Workpath fleet uses, so a card enrolled at a Workpath printer works at an OXPd printer and the reverse (02:805; 02:16). **Designed.** The server holds no card numbers at rest (02:370). **Designed.** The key that derives the stored card value is one shared key today, carried by ruling and to be versioned for a later per-tenant key (02:653; 02:724). **Designed** (ruled). Whether the key in the source library is the live key is **Open** (OQ-8, 02:653; owner: Datasec engineering).

## 3.2 Privileged attribute writes

Reading and writing card records needs app-only Graph permissions and two directory roles (Attribute Assignment Administrator and Attribute Definition Administrator) on the application's service principal; the exact permission names are inferred, not read from code: `User.Read.All`, `CustomSecAttributeAssignment.ReadWrite.All`, `CustomSecAttributeDefinition.ReadWrite.All` (02:789). **Designed.** These were outside the permissions review of 2026-12-03 (PERM:89) and are **Open** (owner: Datasec engineering). The app-only token source is **Built** (Entra README:16, 31, 59-61), with the client secret read from the secret store under `entra/client-secret` at every request (Entra README:75-78).

What changes from the existing product: today the tenant-wide client secret sits on every printer (02:722, weakness W1). In this design it is only on the server, and a certificate credential is preferred (02:652). Certificate client credentials are **Built** (Entra README:79-83).

## 3.3 Card sign-in

**Built as a library, not wired into the host.** The sign-in actor runs one event at a time per printer. The same card again signs the user out; another user's card signs the first user out, then signs the second in; a failed lookup changes nothing and is never treated as an unknown card (SignIn README:12-30). A user is signed in only when the object id of the token equals the object id of the card's user (SignIn README:28-30), which is the design's binding rule (02:443).

**Designed, not built:** decoding the card reader's HID reports, the directory lookup, the printer side of the tap on OXPd 2 (`hidRead` callback) and OXPd 1.x (`HidReportEvent`), rate limits and lockout on card lookups (02:371, 445-533, 685). In No-MFA mode a stored refresh token is redeemed with no user step; this is carried as is, off by default (02:680; 02:723). The swim lane is WF-02 in section 15.

**What the customer's administrator does:** nothing new for card records if Workpath is already deployed; the server uses the same attribute set and the same app registration (02:775, 780-781). **Designed.**

# 4. Phone-app sign-in (HP Secure Authentication)

The phone app signs itself in and publishes a message through the customer's SignalR gateway; the server treats the message's `secret` as a card id (02:429). **Designed.** The gateway does not bind the published message to its caller, and every message reaches every listener of the hub (02:685; 02:726, weakness W5). Whether a tenant user could replay another user's message in No-MFA mode is **Open** (OQ-10, 02:685; owner: the product owner). In MFA mode the phone-app step alone never completes a sign-in (02:429, 685). **Designed** (ruled). Nothing of the phone path is built.

# 5. Authentication, Conditional Access and tokens

## 5.1 The panel sign-in

**Designed:** the user starts sign-in at the printer; Microsoft's page opens as a full page of the panel browser; the number is shown on the panel and entered in Authenticator; nothing of ours sits in Microsoft's flow (02:17; 02:423).

**Built (OXPd 1.x route):**

- The prompt page `GET /oxpd1/signin` takes the printer's authentication context id from exactly one `OXPd.AuthenticationContextId` header line (32 to 128 letters or digits), never from the address or a body, and answers `302` to Microsoft's page with `Cache-Control: no-store` (Server README:137-143).
- A caller address starts at most 6 sign-ins a minute; at most 64 sign-ins are held, each for 10 minutes (Server README:139-147).
- The sign-in is authorization code with PKCE by a confidential client: state and nonce 16 random bytes each, verifier 64 random bytes, `S256` challenge, `prompt=login` on every sign-in so two users of one printer never share a Microsoft session, every address under the tenant, never a shared alias (Entra README:10, 28-35, 40-43).
- The callback takes the state first, so a second callback of the same state is refused; the code is redeemed once; the id token must name our client, our tenant, the nonce sent and a GUID object id (Server README:150-153; Entra README:45-51).
- The user is read by one Graph call, `GET me?$select=displayName,mail,userPrincipalName` (Server README:153-155).
- The ending page carries a Content Security Policy of `default-src 'none'` and allows its one script, `window.close();`, by hash (Server README:158-160).

**Limits (built, named):** the id token's signature is not checked; the TLS connection to the token address is the trust (Entra README:107-109). Started sign-ins live in memory: a restart drops them and two server processes do not share them (Server README:406-407). The context id is not bound to its device yet (section 16, L-01).

## 5.2 Conditional Access

Token redemption and refresh come from the server's address in the customer's Azure, while the interactive sign-in comes from the printer's panel browser (02:778). **Designed.** How a Conditional Access policy keyed on device platform sees the OXPd panel browser is **UNMEASURED** and is a first-test item (02:778; owner: Datasec engineering with the customer). The design does not claim device compliance and does not bypass Conditional Access (02:758, SEC-03). Claims challenges are not yet designed (02:758).

**What the customer's administrator does:** review the sign-in log entries of the first pilot sign-ins for the client id, resource and policy result, and adjust Conditional Access under normal governance. **Designed** (this draft's recommendation, drawn from 02:778).

## 5.3 Token custody

| Item | Where it lives | Rule | Status |
|---|---|---|---|
| User access and refresh tokens | Server memory; persisted encrypted only for the session | Never sent to a printer or browser; erased at sign-out and expiry | Designed (02:659); broker built (Sessions README:5-40) |
| OXPd 1.x session handle | Given to the printer as its opaque token | 32 random bytes; the broker keeps only its SHA-256; a lookup also needs the right device serial | Built (Sessions README:15-18) |
| OXPd 2 session | No handle on the printer | Found by (device id from the authenticated callback, platform session id) | Designed (02:676); broker built (Sessions README:18) |
| Every token handed out | Broker | Token subject compared with session user before the bytes leave; a difference ends the session | Built (Sessions README:38-39) |
| Refresh | Broker calls the Entra refresher | Refresh at most 5 minutes before expiry; an id token naming another user fails closed | Built (Sessions README:20-22; Entra README:52-58) |
| App-only token | Entra module memory | Kept until 5 minutes before expiry | Built (Entra README:59-61) |

## 5.4 Session end and sign-out

**Built:**

- Panel session: 32 random bytes, cookie `__Host-dspanel` with `Secure; HttpOnly; SameSite=Strict`; dropped after 330 seconds idle (the printer's 300 seconds plus 30) (Server README:192-197).
- Every page asks the broker again for the session's token; any refusal ends the panel session, forgets its open scan and wipes its spool jobs (Server README:198-201).
- Every POST carries a per-session form key compared in fixed time (Server README:202-203).
- Sign-out order: the broker's session ends first, then the panel session, its scan and its spool; only after everything on the server has ended does the server ask the printer to end its user session (`EndUserSession`), and the answer is the same whatever the printer does (Server README:266-276). The gate review pinned this order with a test and found no path that writes the printer's UI context id to a log (GV-1, (e)).
- The printer's sign-out notification ends the broker's session for that context (Server README:119-122).

**Limits (built, named):** a copy of the panel cookie works until the broker session ends, the session idles out or sign-out (Server README:434). Whether the printer honours `EndUserSession` is UNMEASURED (Server README:423-426). Local sign-out does not revoke tokens Microsoft has already issued; the server simply forgets them (02:659).

## 5.5 Admin console sign-in

**Designed, not built:** Entra sign-in for administrators with roles Site Admin, Operator and Auditor; no anonymous first run (a bootstrap code printed at install); lockout and rate limits; an audit log (02:379; 02:646; 02:846).

# 6. Universal Print

The server stands in for the printer as a Universal Print connector: it registers each printer, asks Microsoft for jobs over outbound HTTPS and delivers each job to the printer's secure print port (UPA:7). **Designed**, recommended by the analysis of 2026-12-03 (UPA:9).

## 6.1 Registration

**Designed:** a Printer Administrator signs in once in the admin console; the token is used for a batch of registrations and nothing is stored (02:561). Three cloud printers per device, `_Direct`, `_Secure` and `_Pull`, by ruling (02:561; CL:82-86).

**Built:**

- Per registration, an RSA-2048 key pair made in process, kept only through the secret store under `uprint/<random id>`; no public member returns private-key bytes (main `src/Datasec.Suite.UniversalPrint/Registration/README.md:12-13, 33-50`).
- The issued certificate is attached once, after checks: byte-exact DER, public key equal to the stored key, inside its validity window, chaining to a configured issuer with downloads off; with no issuer configured every certificate is refused (Registration README:52-83).
- The registration submit and poll calls, built and reading their answers under strict rules; no answer text, id or certificate byte reaches a message (main `src/Datasec.Suite.AdminApi/UniversalPrint/README.md:13-68`).

**Not built:** the admin sign-in, the wait loop, sending the device-token request, the job loops, the send to the printer (UPA:48; AdminApi UP README:5-9).

## 6.2 Device tokens and keys per printer

**Built:** the device-token messages are built and read but never sent (AdminApi UP README:27-40). The token holder renews at 90% of the stated lifetime on a monotonic clock, one renewal per registration at a time, bounded at 30 seconds (Registration README:96-123).

**Designed:** up to three private keys per printer make the Universal Print store "the single most valuable store in the product" (02:567). With the Key Vault provider the keys are non-exportable; with the local provider they are wrapped under an escrowed key, an accepted risk (02:658). **Built today:** local provider only; no Key Vault, HSM or TPM provider (Registration README:130; Secrets README:158-160).

**Limits:** the device certificate's real issuer is not yet known, so every real certificate is refused until it is configured (Registration README:131-132); the device token is in memory and lost at restart (Registration README:153); no certificate renewal without re-registering is known (UPA:73, question M7).

## 6.3 Job path

**Designed:** Direct jobs are polled per printer, fetched with resume, and pushed by IPP over TLS with the printer's certificate pinned, passing any PIN (02:562, 565). The architecture names 631 or 443 by model (02:562); version 0.2 takes 443 as the design reading of the product owner's port preference (section 9.1), and the build plan lists 631 as not used (UPP:60). Pull jobs are released only after a verified panel sign-in on that printer, because the device token can fetch any user's jobs; the user match is exact, never a substring (02:563; 02:681). Secure jobs are listed on a page for the signed-in user (02:564).

**Open:** whether Microsoft accepts a third-party server registering printers it does not run on, which route and which client id (UPA:12, 66-69; OQ-9, 02:783; owner: Datasec with Microsoft). Whether a card sign-in can be the integrated release method on a printer registered through a connector (UPA:39, 70). The Workpath-era reference design records that connector-registered printers sit outside Microsoft's badge-release integration; this draft has not read Microsoft's page on it (UNMEASURED; owner: Datasec with Microsoft). Two server nodes on one registration would clash like cloned connectors, so a pair polls from one node only (UPA:49; question M6).

**What the customer's administrator does (designed):** a Printer Administrator signs in in the console to register; shares the printers in the Universal Print portal from the server's registration report; deletes cloud printers in the portal from the server's orphan report when a printer is removed (02:561, 799).

## 6.4 Release flow: Pull at sign-in, Secure on a pick page (new in 0.2)

**Status: Designed, not built.** This section is the build plan of 2026-12-03 (UPP). The build target in it is the coordinator's reading of the product owner's words "fantastic. Once ready, proceed to the build" (PO 10:08:03) and of his port preference (PO 09:52:55); the plan says itself that it does not treat that reading as his ruling (UPP:7). Nothing in this section has run.

**The shape** (UPP:15): our server is the Universal Print connector for the printers; each printer is up to three cloud printers, `_Direct`, `_Pull` and `_Secure`; the server talks to Microsoft outbound only and delivers to the printer by IPP over TLS on 443; nothing of ours runs on the printer.

**Always running, nobody at the printer** (UPP:23-26): one background worker per server polls Universal Print over HTTPS 443 with each registration's device token. `_Direct` jobs are fetched (with resume) and pushed at once. `_Pull` and `_Secure` jobs are **listed only, never fetched**: they stay held in Universal Print until a release. Only one server node polls a given registration.

**Per sign-in** (UPP:28-31):

1. The printer reports the sign-in to our server (on OXPd 1.x, the authentication agent call, which is built). The server takes that **verified sign-in event**, device serial and user, as the only key that may release jobs, because the device token is not bound to a user (02:681).
2. `_Pull`: the server counts that user's held jobs, matching the job's originating user against the user's UPN and mail as whole values (the exact rule waits on a test, UNMEASURED), shows the release dialog or releases at once by setting, then for each job fetches it from Universal Print, delivers it to that printer and reports its state back.
3. `_Secure`: the user opens our Universal Print tile; the Secure pick page, served by our server like every other panel page, lists the user's held jobs; the user ticks one or more and releases them, and the server releases them as in step 2.

**Delivery to the printer** (UPP:33-39): three branches were planned before the printer tests ran. **Push** (server to printer, IPP Print-Job on 443, pinned TLS; nothing from the printer to the server) is the plan's recommended default; its sender is built for OneDrive printing (Server README:261-263) and the test printer printed a push on 443 (PT:22). **Print-by-reference over https** (server to printer on 443 for the request, printer to server on 443 for the fetch of a one-use link) is not built: no source file at main `7e2c053c` names the operation (a search for `Print-URI` or `PrintUri` in `src/**/*.cs` found 0 files; control `Print-Job` or `PrintJob`, 10 files). The test printer fetched over https and checked the server (PT:19-20), so this branch is possible on that printer; it is **Open** which certificate store onboarding must write (Q-13). **Print-by-reference over plain http** sends the document across the customer network in clear; the plan does not recommend it and would build it only on the product owner's word (UPP:38). The coordinator's reading for 0.2: push stays the default.

**Where state lives** (UPP:41-49): keys and certificates per printer and flavour in the secret store (built as a library); the device token in memory; held jobs **in Universal Print**, not on our server and not on the printer; a release in progress, the job map and one-use links in server memory, bounded and lost at restart (not built); Direct job bytes in the encrypted spool, wiped after delivery (built).

**How HP's own product does it (Relayed).** The product owner passed on HP's answers on 2026-12-03. First: "all of our Universal Print Services are IPP Calls" (PO 09:51:40). Second: "as soon as a Sign-in takes place our HPAM application that runs in the background is responsible for communicating with Azure universal Print and checking its Registered Printers and if any Pull jobs are ready and then it begins to deliver the pull job, as far as using our Console app, the user selects which job is ready and can select the job(s) for Secure Print, and then our HPAM app running in the background will grab the IPP job from the Portal an start printing" (PO 09:55:44). **Relayed**, not checked by us. The coordinator's reading: our server takes the role HP's background application has (check Universal Print for the user's Pull jobs at sign-in, deliver them) and our pick page takes the role of HP's console for Secure jobs. Which port HP's application delivers on, whether it pushes or fetches by reference, and how it identifies the user are UNMEASURED (UPP:176).

**Open for this flow:** whether a held job stays fetchable for the hold period; whether Microsoft's newer cloud release calls work with a connector-registered printer; whether the printer's 443 accepts a PIN job (UPP:167-176). The swim lane is WF-09 in section 15.

# 7. Microsoft 365 apps and permissions

## 7.1 What the pages call

| App | Graph calls (code) | Least privileged delegated permission | Served by the host |
|---|---|---|---|
| OneDrive | `GET me/drive/...children`, upload session, download | `Files.Read` / `Files.ReadWrite` | Yes (Server README:27-31) |
| SharePoint | site search, drives, lists, columns, upload session, `PATCH .../items/{i}/fields` | `Sites.Read.All`; the column write has no lower option than `Sites.ReadWrite.All` | No (Server README:216) |
| Teams | `me/joinedTeams`, channels, `filesFolder`, upload into the channel drive, `POST .../messages` | `Team.ReadBasic.All`, `Channel.ReadBasic.All`, `Files.ReadWrite.All`, `ChannelMessage.Send` | No |
| Mailflow | list and read messages, draft, delete, send | `Mail.ReadBasic` / `Mail.Read` for reads; `Mail.ReadWrite` for drafts; `Mail.Send` | No |

Source: PERM:23-46, read against Microsoft's per-call permission tables on 2026-12-03.

The Teams pages are built and not served. Since pull request 146 (2026-12-02 22:19 UTC) the channels page writes its back link to the joined teams, labelled My teams, in the page's context before the team's name, and keeps More alone in the footer (main `src/Datasec.Suite.Panel/Apps/Teams/README.md:11-18`). **Built.**

## 7.2 The approved set

Approved by the product owner on 2026-12-03: mirror the permissions customers already grant; do not narrow unless customers do (PERM:67-83). **Designed** (ruled). All are delegated Microsoft Graph permissions.

| # | Permission | Why | Microsoft reference |
|---|---|---|---|
| 1 | `openid`, `profile`, `offline_access` | Sign-in; `offline_access` gives the refresh token. Already sent (main `src/Datasec.Suite.Identity.Entra/EntraOptions.cs:15`) | learn.microsoft.com/en-us/entra/identity-platform/scopes-oidc |
| 2 | `email` | In HP's guide as mandatory, so already granted where the suite runs | same |
| 3 | `User.Read` | The `/me` read; least privileged | learn.microsoft.com/en-us/graph/permissions-overview |
| 4 | `Files.ReadWrite.All` (in place of `Files.ReadWrite`) | HP's guide grants `.All` (for Teams) and never `Files.ReadWrite`; also needed for upload into a channel's drive | learn.microsoft.com/en-us/graph/permissions-reference |
| 5 | `Sites.ReadWrite.All` | The only permission for the SharePoint column write; covers site search and uploads | learn.microsoft.com/en-us/graph/api/listitem-update |
| 6 | `Team.ReadBasic.All` | Least for `me/joinedTeams` | learn.microsoft.com/en-us/graph/api/user-list-joinedteams |
| 7 | `Channel.ReadBasic.All` | Least for listing channels | learn.microsoft.com/en-us/graph/api/channel-list |
| 8 | `ChannelMessage.Send` | The only way to post as the user | learn.microsoft.com/en-us/graph/api/chatmessage-post |
| 9 | `Mail.ReadWrite` | Drafts and deletes have no narrower option | learn.microsoft.com/en-us/graph/api/user-post-messages |
| 10 | `Mail.Send` | Send; no alternative. Also used by SharePoint and OneDrive "Send to e-mail" (02:792) | learn.microsoft.com/en-us/graph/api/message-send |
| 11 | `People.Read` | On the registration list only, to match HP's Mailflow list; no call needs it today | learn.microsoft.com/en-us/graph/permissions-reference |

Because every permission is delegated, "the application can't access anything the signed-in user couldn't access" (Microsoft, permissions overview, as quoted at PERM:50). Not offered unless a customer narrows: `Sites.Selected` (it cannot search sites and does not serve the column write), Teams resource-specific consent, `Group.ReadWrite.All`, `Mail.Send.Shared` (PERM:87).

## 7.3 The `.default` request

**Built today:** the sign-in names its scopes: `openid profile offline_access` plus `User.Read` and `Files.ReadWrite` (EntraOptions.cs:15; LibraryWiring.cs:154; Server README:319-323). **Designed:** the sign-in asks for `https://graph.microsoft.com/.default`, so the token carries exactly what that customer's administrator granted (PERM:85). Reason: under Microsoft's default consent policy for new tenants, users cannot consent to `Files.ReadWrite.All`, `Sites.ReadWrite.All`, `Mail.ReadWrite` or `People.Read`; naming them stops every user at sign-in in a tenant that granted only some apps (PERM:1, 85). Whether `openid profile offline_access` combine with `.default` in one request is general knowledge, UNMEASURED (PERM:85). **Open** as a build item (owner: Datasec engineering).

## 7.4 Pages that switch off when a permission is missing

**Designed:** each page checks the token's granted scopes and switches itself off when its permissions are missing; the first-run check compares granted scopes with the enabled apps, and a tenant that consented to a subset is never asked for the full union (PERM:85; 02:795). Not built. Today the launcher shows OneDrive and marks the other apps "not available" regardless of consent (Server README:216).

## 7.5 Admin consent: what the customer's administrator does

1. **A customer already running HP's suite with SharePoint, Teams and Mailflow, reusing its "HP Authentication Manager" registration (the ruled option, 02:781):** no new permission and no new consent. Add the server's Web redirect URI (`https://<server name>/oxpd1/signin/callback`, Server README:319) and a credential for the server (PERM:94; 02:775).
2. **A customer with only some HP apps:** in Entra ID, App registrations, the registration, API permissions, add the missing permissions of section 7.2, then select Grant admin consent. Grant the whole list in one action: Microsoft notes that granting tenant-wide consent may revoke permissions already granted for that application (PERM:95; learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent).
3. **Who can grant:** for delegated Graph permissions, a Cloud Application Administrator or Application Administrator; Privileged Role Administrator is needed only for application permissions (PERM:93).
4. **Where user consent is restricted:** either turn on the admin consent workflow so users can request it, or pre-grant (PERM:96; learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-admin-consent-workflow).
5. **Application permissions for card records** need Privileged Role Administrator or Global Administrator consent (PERM:89); the list is Open (section 3.2).

The swim lane is WF-07 in section 15.

# 8. Data handled and where it rests

| Data | Where it rests | Protection | Status |
|---|---|---|---|
| Entra client secret | Secret store, `entra/client-secret` | Read at each token request; never on a printer | Built (Entra README:75-78) |
| OXPd 2 per-device callback credential | Only its SHA-256, under `oxpd2/callback-hash/<hash of serial>` | 32 random bytes, shown once to onboarding; compared in fixed time | Built (main `src/Datasec.Suite.Adapters.Oxpd2/README.md:38-45, 111-112`) |
| OXPd 2 solution refresh token | Secret store, `oxpd2/solution-refresh/<hash of serial>` | Encrypted | Built (Oxpd2 README:111) |
| OXPd 1.x callback credential | Only its hash, under `oxpd1/callback-hashes/` | Checked before any body byte is read | Built (Server README:111-114) |
| OXPd 1.x printer admin password | Secret store, by a name in the device table | Read per call; never in configuration | Built (Server README:340, 343-346) |
| OXPd 2 printer admin password | Not stored; held for the install job and discarded | By ruling; a stored copy is Open (OQ-2) | Designed (02:655) |
| Server TLS certificate and key | Secret store, two named secrets | Key text never becomes a string; buffers zeroed | Built (Server README:348-359) |
| Universal Print keys and certificates | Secret store, `uprint/<id>` | RSA-2048, per (printer, flavour) | Built (Registration README:43-50) |
| User tokens | Server memory; session records through the secret store | Section 5.3 | Built (Server README:298) |
| Scanned documents | Spool on the server, per job | Wiped at upload, sign-out, broker refusal or the 30-minute scan window | Built (Server README:200-211, 249-252) |
| Printed documents | Memory, for one print | Bytes zeroed when the printer returns | Built (Server README:264) |
| Card numbers | Not stored | Lookup only | Designed (02:370) |
| User files, mail and sites | In Microsoft 365, never copied to the server beyond one job | Delegated access | Designed (02:373) |

**The secret store (Built):** each value encrypted and authenticated by ASP.NET Core Data Protection, bound to its partition, name and version; the key ring protected by DPAPI-NG on Windows, and elsewhere by a 256-bit key file with AES-256-GCM; files owner-only on Unix (Secrets README:17-35, 57-60). **Limits:** the Linux key file is owner-only and not sealed to the machine; no TPM, no Key Vault provider, no escrow tool for a server pair or a restore (Secrets README:155-160). The design wants a key both nodes of a pair can open and an escrowed key for the 15-minute restore (02:578; 02:847).

**Log hygiene (Built):** the host's own code writes no log line (Server README:463). Framework categories that would carry the sign-in callback's code and state, the scan receiver's secret path, or a malformed header's value are switched off (main `src/Datasec.Suite.Server/ServerHost.cs:64-66`). A logging deny-list library exists (main `src/Datasec.Suite.Logging/DenyList.cs:5-11`) and is not yet referenced by the host (no `Datasec.Suite.Logging` reference in `ServerHost.cs`). **Designed:** structured logs with a field deny-list (tokens, session handles, card strings, mail content, file names, passwords) and a correlation id per device session (02:585).

# 9. Network and deployment

## 9.1 What must reach what

The table in section 0A lists every connection. In short (02:843):

- **Inbound to the server:** printers on the server's HTTPS port.
- **Outbound from the server to printers:** TCP 443 (OXPd 2 REST and OXPd 1.x discovery), TCP 7627 (OXPd 1.x services), and the IPP-over-TLS port of the model (631 on Workpath-era firmware, 443 by HP's specifications). IPP must be enabled on the printer (02:843). Version 0.2 narrows the IPP port to 443 (below).
- **Outbound from the server to the internet:** HTTPS 443 to the Microsoft endpoints of the tenant's cloud, the customer's gateway, Log Analytics and the licence service, through the customer's proxy where one is required; NTP.
- **DNS:** an FQDN in the customer's DNS that printers can resolve; the server certificate is issued for that name, never an IP address, because OXPd 1.x printers require an exact name match (02:844; 02:667).

**Open:** how the printers of a site reach a server in the customer's Azure and how the server reaches them (N-5, 05:221; owner: the product owner, with the customer's network team). OXPd 1.x forbids address translation between printer and server (02:906).

### The port 443 stance (new in 0.2)

**The product owner's words** (PO 09:52:55): "port 443 is almost always open on most networks so lets that would be a preference. Asking for new ports to be opened changes the sales process significantly".

**The coordinator's design reading** (not a ruling of the product owner; written in the coordinator's log at 09:53, DN): Universal Print Direct pushes and any IPP from the server use port 443 only, and no new port is asked of customers. Applied to every leg on the customer network:

| Leg | Direction | Port | Status |
|---|---|---|---|
| Panel pages, OXPd callbacks, sign-in agent calls, scan upload | Printer to server | 443 (the server's HTTPS listener; the deployed port is a host setting) | Designed (UPP:55); the lab already listens on 443 for the printer (section 9.3) |
| OXPd 2 REST, OXPd 1.x discovery | Server to printer | 443 | Designed (02:843) |
| IPP Print-Job push, and the print-by-reference request if that branch ships | Server to printer | 443 | Designed (UPP:56); **Measured** on the test printer (PT:22-23) |
| Fetch of a one-use print-by-reference link, only if that branch ships | Printer to server | 443 | Designed (UPP:57); the https fetch **Measured** on test ports, not on 443 (PT:180) |
| OXPd 1.x SOAP services (sign-in agent registration, UI configuration) | Server to printer | 7627 | Built (Server README:337); already needed by OXPd 1.x sign-in, not added by Universal Print (UPP:58) |
| Universal Print, Entra, Graph, Log Analytics, licence | Server to Microsoft and the internet | 443 outbound | Designed (02:843) |

Ports 631, 80, 9100 and 515 are not used by the design (UPP:60).

**Measured on the test printer** (an HP M577 at the lab, from a lab computer, read-only):

- At 09:22:55 a TCP connection test found 443, 80, 631, 9100, 515, 7627 and 3910 open, and 8080 and 8443 refused as controls; a TLS handshake completed on 631 (DN 09:22:55). Whether these are the printer's factory defaults or our earlier set-up is UNMEASURED (DN 09:22:55).
- At 09:53:16 an IPP printer-attributes request to `ipps://<printer>:443/ipp/print` succeeded over TLS (DN 09:53:16).
- From 10:17 to 10:23 every IPP request of the printer tests went to port 443; none failed at the transport, so 631 was never tried (PT:23).

**What the customer's administrator does (designed, 0.2):** nothing for ports beyond keeping 443 open between printers and the server in both directions, and, for OXPd 1.x printers, 7627 from the server to the printers. Whether 7627 is open by default on every OXPd 1.x model is UNMEASURED.

## 9.2 The customer's Azure

**Built as a template, checked by what-if only:** the server subnet's security group denies every inbound flow; outbound is 443 to the private endpoint subnet, to the Entra, Key Vault and Storage service tags, then 443 to the internet, then deny all; no rule allows port 80 (deploy README:5-8, 33-36). The VM signs in by SSH key only, has a managed identity and Trusted Launch; the storage account has no shared-key and no anonymous access, TLS 1.2 minimum (deploy README:19-31). **Named differences** (deploy README:83-121): the outbound rule to the internet is wider than the service tags because no service tag names Microsoft Graph; the key vault has public network access and no purge protection; the Relay namespace keeps Azure's default shared access rule; the copy of staged secrets into the server's encrypted store is not built; role assignments are not in the template.

**What the customer's administrator does (designed):** provide the subscription and resource group, the DNS name, a server certificate from the customer's CA, and the outbound allow-list above (02:843-846).

## 9.3 The test set-up (HP M577)

The one printer in hand is an HP M577, an OXPd 1.x (FutureSmart 5) printer; its first test is Microsoft's sign-in on its panel (02:25). In the lab, the printer reaches the server in Azure through Microsoft's Azure Relay Bridge: one end on the lab host listens on port 443 where the server name resolves on the lab network, the other on the server VM passes each stream to the server's HTTPS port on loopback; each end signs in with its own Entra identity and the files hold no key or connection string (main `deploy/azure/site/azbridge/README.md:3-17`). Only the printer-to-server direction is configured (azbridge README:3-4). The Relay's public endpoint admits one address, the lab connector's (deploy README:9-12, 87-90). No secret value appears in this document; the values live in a parameters file kept with the deployment (deploy README:71-75).

## 9.4 Print-by-reference and push on the test printer (new in 0.2)

**Measured** on 2026-12-03, 10:17 to 10:23 AEDT, on the HP M577 on firmware `2510156_069175`, from a lab computer with the standard IPP test tool, every request to `ipps://<printer>:443/ipp/print`, with no credential (PT:179). The document servers ran on the lab computer on test ports, each for at most 300 seconds, serving a one-page PDF behind a one-use link. This was a test tool, not the product's code. Three pages were printed in all (PT:145).

| Case | What the printer was given | Result | Source |
|---|---|---|---|
| Ha | Print-by-reference, `https` link, self-signed server certificate | The printer opened a TLS connection, sent the alert `unknown_ca`, made no HTTP request; job `aborted`, `document-access-error`, 0 pages | PT:73, 79-82 |
| Hb | `https` link, server certificate from a CA the printer has never seen | Same: `unknown_ca`, no request, `aborted`, 0 pages | PT:85, 91-92 |
| Hc | `https` link, server certificate signed by a lab CA placed earlier in the printer's CA store through its certificate page | TLS 1.3 (`TLS_AES_256_GCM_SHA384`), one `GET` answered `200`, job `completed`, 1 page | PT:97, 105-106, 110 |
| T2a | `http` link, same one-use server | One `GET` `200`, job `completed`, 1 page | PT:118, 126 |
| T2b | The same `http` link again | The server answered `410`; job `aborted`, `document-access-error`, 0 pages: the link is single use | PT:120, 128 |
| T1 | A pushed job (IPP Print-Job) over TLS on 443 | Job `completed`, 1 page, with no credential: only a user name was sent | PT:22, 135; the request file sends only `requesting-user-name` |

**What the printer advertises on 443** (PT:62-64): `reference-uri-schemes-supported` = `http` only, although it fetched over `https` (Hc); `printer-uri-supported` = `ipp://<printer>:443/ipp/print` and `ipps://<printer>:631/ipp/print`; `uri-security-supported` = `none, tls`, one to one, so `none` for the 443 address although that address answered over TLS; `uri-authentication-supported` = `requesting-user-name` for both. The attributes read the same before and after the tests (6 of 6 equal, PT:139). Nothing on the printer was changed by the tests except six finished jobs in its history (PT:187).

**What it shows** (the test record's own reading, PT:151-155): the printer fetches over `https` and checks the server's certificate chain; an untrusted chain is refused before any request. With a CA in the store the certificate page writes, print-by-reference over `https` works with no new port and no other setting. A one-use link can be enforced by our server alone. The push on 443 needs no credential.

**Not measured** (PT:180): a CA placed through OXPd's own certificate import (Q-13); whether the fetch checks the certificate's name against the link, its expiry or its revocation (every certificate here was valid and named for the lab computer's address); whether a public CA would be trusted; the printer's fetch to port 443 of a server; HP's own print-by-reference extension attributes; other models and firmware; a fetch across the lab's relay connection. Whether the printed pages were legible was not looked at (PT:186).

# 10. Shared-device controls, server hardening and certificates

## 10.1 Shared-device session termination

See section 5.4 (built) and WF-08. Next-user browser caching and the native Home and Back cases are not yet designed (02:756, SEC-01). Every panel answer carries `Cache-Control: no-store` (section 10.2), which is the server's part of it.

## 10.2 Server hardening (landed 2026-12-02, pull requests 143 to 145)

| Control | What it does | Status and named limit |
|---|---|---|
| HTTPS-only checks | Every OXPd 2 route, the OXPd 1.x agent route, every panel route and the scan receiver answer `403` to a request that did not come over HTTPS, before anything else is read (Server README:43-45, 101, 184, 237) | Built |
| Forwarded-headers refusal | Any value of `ForwardedHeaders_Enabled` (or `ASPNETCORE_FORWARDEDHEADERS_ENABLED`), even `false`, refuses the build by its key, because forwarded headers would let a plain request pass as HTTPS (ServerHost.cs:94-101; Server README:317) | Built. **Limit:** the IIS out-of-process integration, turned on by its `PORT` and `TOKEN` host settings, also puts the forwarded-headers middleware in front; it takes headers only from loopback and needs a pairing token, and the build does not refuse it (GV-1 finding M1; pull request 143 body, Limits) |
| Bad-request log category | Kestrel's `BadRequests` category, which writes a malformed header line's value, is off (ServerHost.cs:62-66; Server README:463-470) | Built. **Limits:** a logging rule scoped to one provider below `None` writes it again (Server README:467-468); only one malformed shape on HTTP/1.1 is measured; HTTP/2 and HTTP/3 log in their own categories (GV-1 finding I2) |
| `Cache-Control: no-store` on `/panel` | Every answer the pipeline writes to a `/panel` path carries `no-store`, the framework's own `404` and `405` included (main `src/Datasec.Suite.Server/Panel/PanelPathGuard.cs:5-11, 61-74`; Server README:185-186) | Built. **Limits:** an unhandled exception's `500`, and requests Kestrel rejects before the pipeline, carry no `Cache-Control`; none of them has a body (GV-1 finding M2) |
| Panel path guard | A `/panel` request whose raw target is not in origin form, holds a backslash, an encoded dot, slash or backslash (`%2e`, `%2f`, `%5c`, any case), an empty segment or a `.` or `..` segment is `404` before any route; the query is not judged (PanelPathGuard.cs:21-43; Server README:36) | Built. Path parameters (`;`) and overlong UTF-8 are not refused by the guard, but every panel route is an exact literal, so they match no route (GV-1 (d)) |
| Page-link rule | Every link a panel page may write is a path under `/panel/` of lower-case segments, no dot or empty segment, no final slash, no backslash or `%` escape, with only handle values in the query (main `src/Datasec.Suite.Panel/States/StateAction.cs:15-23`); the test scanners of all five panel test projects read links by this same rule, and planted bad links in the OneDrive and SharePoint pages are refused (GV-2 answers 2-6; GV-3 answers 5-6) | Built |
| Page headers | Every page: its own Content Security Policy, `no-store`, `X-Content-Type-Options: nosniff`; no third-party scripts or CDN (Server README:277-279; 02:372) | Built |
| Item ids never exposed | A Graph item id is never rendered or read from a request; pages use per-session random handles (Server README:212-215) | Built |
| Request bounds | Form bodies over 8192 bytes refused; agent bodies over 65536; notification bodies over 1048576; scan bodies to the spool's per-job cap (Server README:76-77, 187, 238-246, 456-457) | Built |

## 10.3 Certificates and trust

| Item | Rule | Status |
|---|---|---|
| Server certificate | Issued for the server's FQDN, never an IP; the host refuses to start unless the certificate is valid now, allows server authentication and names the host exactly, with no wildcard (Server README:360-374) | Built |
| Server certificate renewal | Read once at start; a renewed certificate is served after a restart; no renewal alert yet (Server README:474-477). The design alerts 30 days before expiry (02:660) | Built / Designed |
| Printer certificate pinning | The server trusts a printer by the SHA-256 of its certificate and nothing else; any other certificate ends the handshake before a request is sent (Oxpd2 README:86-88; device table `CertificateSha256`, Server README:338) | Built |
| Pin limits | A printer that renews its certificate is refused until the pin changes (Oxpd2 README:175-176); pinning exists in four copies that share no code and no device record stores a fingerprint, so "recorded, admin-confirmed" and the change alert are not built (02:645) | Built with limits / Designed |
| The customer's CA on the printer | Onboarding pushes the customer CA into each printer's store so the printer trusts our server: OXPd 1.x `ImportCertificate`; OXPd 2 into the solution's own store before the install code is exchanged (02:668; 02:858-859; 02:879) | Designed; the OXPd 1.x import and its undo are built for the lab (Oxpd1 README:25-27) |
| Our CA and the printer's print-by-reference fetch (new in 0.2) | The printer trusts an `https` document server only when its chain ends at a CA in the printer's store: a CA placed through the printer's certificate page was trusted, a self-signed certificate and an unknown CA were refused (section 9.4) | **Measured** (PT:19-20). Whether a CA placed by OXPd's own CA import, the route onboarding takes, is trusted by the same fetch is **Open** (Q-13; owner: Datasec engineering; a test is being prepared) |
| The customer's CA and the deployment tool | Ruled by the product owner on 2026-12-03: the customer's CA is kept out of the first change to the AuthSuite Manager deployment tool; recorded as a named scope line | Designed (ruled); the records line is owed |
| HP's SDK development CA | Never trusted outside the lab; its private key ships in every SDK copy (02:671). The release guard refuses any file carrying its name or, once the deny-list holds its fingerprint, the certificate itself (release_guard.py:12-26). Release mode exits 2 while the deny-list is empty (Server README:92-93); the fingerprint card is open (CL:2934) | Built; the fingerprint is Open |
| Universal Print device certificate | Attached once after strict checks; refused until the real issuer is configured (section 6.1) | Built with limit |
| Microsoft and licence endpoints | Normal public-CA validation; no trust-all anywhere (02:672) | Designed |
| TLS protocol | TLS 1.2 minimum; 1.3 only where the printer's firmware clears it (FS 5.5 to 5.7 fault) (02:669) | Designed |

## 10.4 Printer-side hardening points from the test printer (new in 0.2)

The printer tests of 2026-12-03 (section 9.4) found four points that bear on security. Each is **Measured** on the test printer; the mitigation beside it is the coordinator's design reading, marked **Designed** where the design takes it and **Open** where it does not yet. No ruling of the product owner is stated here.

| # | Point (measured) | Why it matters | Mitigation and status |
|---|---|---|---|
| H-1 | The printer's `https` fetch checks the server's chain against its CA store and refuses an untrusted chain before any request (PT:19-20, 82) | Print-by-reference over `https` is encrypted and server-authenticated; it works only if our CA is in the store the fetch reads | **Designed:** a print-by-reference link, if that branch ships, is `https` only, served by our server with a certificate under the CA onboarding places on the printer (UPP:37; section 10.3). **Open:** which store that is when onboarding uses OXPd's import (Q-13); whether the fetch checks the certificate's name, expiry or revocation (Q-14) |
| H-2 | A one-use link was refused on its second use (`410`), and the printer's job ended `aborted` (PT:21, 120) | A link that leaks after use cannot fetch the document again | **Designed:** one-use links of 32 random hexadecimal characters, one `GET` then refused, short life, kept in server memory (UPP:48, 72). Not built. **Designed:** the plain-`http` link is not the default; the plan builds it only on the product owner's word, because the document would cross the network in clear (UPP:38) |
| H-3 | A pushed job over IPP on 443 printed with no credential; only a user name was sent; the printer advertises `requesting-user-name` as its only client authentication (PT:22, 64) | Anyone who can reach a printer's 443 can print to it. This is the printer's own exposure, not one our server adds, but the design now relies on that port | **Designed:** our server pushes only over TLS with the printer's certificate pinned (Server README:261-262, the same text at `a0b323bf` and `7e2c053c`) and to an `ipps` or `https` address with a port (main `7e2c053c` `src/Datasec.Suite.Server/Panel/PanelDevices.cs:73-79`), so the server's side of the leg is authenticated and encrypted. **Designed:** held Pull and Secure jobs are released only for a verified sign-in on that printer (section 6.4). **Open:** whether the printer can require a credential for IPP that our server could present, and what the customer's administrator should restrict on the printer without stopping our push (Q-15; owner: Datasec engineering with HP) |
| H-4 | The printer advertises `uri-security-supported` = `none` for its 443 address although that address answered over TLS; it also advertises `reference-uri-schemes-supported` = `http` only although it fetched over `https` (PT:62, 64, 70, 19) | A client that trusts the advertisement could fall back to plain IPP, or conclude that `https` fetch is impossible; a customer's scanner may report the port as unencrypted | **Designed:** the server never reads the advertisement to choose security: the device table holds only `ipps` or `https` addresses and pins the printer's certificate (PanelDevices.cs:73-79, as in H-3). **Open:** a line for the deployment guide explaining the advertisement (owner: Datasec engineering) |

# 11. Logging, analytics and governance evidence

- Microsoft Entra's sign-in logs are the authority for sign-in and Conditional Access outcomes; the server's own logs are not (02:778, design inference). **Designed.**
- The server writes no log line today; the framework categories that could leak codes, states, scan paths or header values are off (section 8). **Built.**
- **Designed:** reporting of job statistics and supplies to the customer's Log Analytics through the Logs Ingestion API with an app-only token, the same tables as Workpath, with OXPd 2 `customAttributes` dropped before forwarding (02:377); the support bundle is redacted (02:585); the feedback's logging requirement (safe support ids, no tokens, passwords or document content, names and recipients excluded by default) is partly designed (02:762, SEC-07).
- **Designed:** an admin audit log in the console (02:379) and the server's own audit of QR sign-ins, since the gateway keeps none (02:685).

# 12. Resilience and responsibility split

**Designed:** HA is one name in front of an active and passive pair on a moving virtual IP, a shared database and a key both nodes can open; per-printer actors run on the active node only (02:577-579). When the server is down, users cannot use the suite but the printer's own functions keep working (02:581). A card tap delivered after an outage is discarded if it is stale (02:581). **Built today:** sessions, panel sessions, open scans and started sign-ins live in memory; a restart drops them, and two processes do not share them (Server README:406-407, 432-433).

## 12.1 Responsibility split

| Area | Customer | Datasec |
|---|---|---|
| Entra app registration, consent, Conditional Access | Grants consent (section 7.5); owns policies | States the permission set and redirect URI |
| Azure subscription and network path | Provides subscription, DNS, certificate, network path to printers | Template, packaging, sizing |
| Printers | Admin passwords, IPP enabled, firmware; port 443 reachable from the server (0.2) | Onboarding, pinning, repair |
| Universal Print | Printer Administrator sign-in; shares printers | Registration, delivery |
| Release and support | Applies updates | Signed release, guard and scans (section 14) |

# 13. National clouds

**Built:** the Entra authority presets are Commercial and GCC `login.microsoftonline.com` and GCC High `login.microsoftonline.us`; DoD has no preset and must be configured (Entra README:70-71); the Graph cloud is a setting (`Commercial`, `Gcc`, `GccHigh`, `DoD`, `Custom`) (Server README:311-312). **Designed:** sovereign clouds need the customer's own Universal Print registration and tenant id (02:567; 02:783). Nothing has been tested in any government cloud (UNMEASURED).

# 14. Release, supply chain and validations

All of section 14 is **Built** on main unless marked.

| Control | What it does | Source |
|---|---|---|
| Least-privilege workflow | The pipeline token is read-only (`permissions: contents: read`); checkouts keep no credentials | main `.github/workflows/ci.yml:11-12, 33-35` |
| Pinned actions | `actions/checkout` and `actions/setup-dotnet` pinned by full commit; the secret scanner is downloaded at a fixed version and checked by SHA-256 before use | ci.yml:33, 37, 98, 102, 136-141 |
| Locked restore | `dotnet restore --locked-mode` on both legs | ci.yml:41, 106 |
| Release guard on every publish | G1: no HP OXPd2Lib file or build against it; G2: no deny-listed certificate and no file named for the HP development CA; G3: a file or archive the guard cannot read is a finding, never a skip; G4: with `--edition oxpd1`, no OXPd 2 adapter file, name or `/oxpd2` route text, ASCII or UTF-16LE, ZIP members included | main `build/release_guard.py:1-87`; ci.yml:80-81, 86-87, 115-116, 119-120 |
| Pipeline folder binding | The rules check that a guarded folder is the one uploaded or packaged. Since round 2 (pull request 147): a folder is kept as written, case included, and a folder named by an expression or variable is never bound; a Dockerfile `ADD` line or a `COPY` that is not a plain copy is a finding; more `docker build` forms count as packaging; a guard line must be the guard alone; G3 reads more archive variants | Gate reviews GV-4 (c), GV-5 (a)-(d), (f) |
| Two editions | The OXPd 1.x edition leaves out the OXPd 2 adapter at build; the pipeline publishes and guards both editions on Linux and Windows | Server README:81-94 |
| Secret scanning | Gitleaks over the full history, the working tree, and every stored object under a neutral name, each run with planted controls that must be found | ci.yml:122-237 |
| Unit-test floor | The rules job fails if fewer than 146 unit tests ran (raised from 140 by pull request 147) | ci.yml:251-258 (`FLOOR=146` at 253) |
| Repository rules | `build/repo_rules.py` over the whole repository | ci.yml:259-260 |
| CodeQL | Runs on pull requests and on main (C#, Python, Actions); not in the push run of a branch | GV-2 F3; GV-1 conditions |
| Nothing deployed | The container image is built and not pushed; release mode (`--release`) is not used in the pipeline yet | ci.yml:82-83; GV-4 (f) |

**Named limits (built):** G4 does not see a route assembled at run time from parts, nor a route written without its leading slash or with an encoded or fullwidth slash; an ISO 9660 image and an archive appended after other bytes are not seen (release_guard.py:64-73). Round 2 of the release-guard change **landed as pull request 147** (squash, 2026-12-02 22:26 UTC). It closes the first round's findings F1 to F5 as fixed or as limits named in the code (GV-5 N6), and its gate review (GO WITH FINDINGS) names four limits that none of today's `ci.yml` or Dockerfile reaches (GV-5 N1-N4):

- N1: a Dockerfile `COPY` continued onto the next line by a backslash or backtick hides its later sources.
- N2: a guard line is matched per physical line of the step, not as the step's YAML `run` value (a continued `run` value, or a `run:` under `with:` or `env:`, passes).
- N3: `docker buildx b` and `docker buildx bake` are not seen as packaging (nor `docker --debug build`, `docker compose build` or `podman build`).
- N4: the build context argument, `RUN --mount` and `ONBUILD` are not read.

## 14.1 Validations owed before production

| Id | Validation | Owner |
|---|---|---|
| V-01 | First printer test: Microsoft's sign-in on the M577 panel, memory and certificate trust; then success, cancel, MFA and Conditional Access denial (02:421; 02:441) | Datasec engineering |
| V-02 | Per-device credential sent by each printer browser on first and sub-requests (02:643, R23) | Datasec engineering |
| V-03 | Tenant test of the approved permission set, the `.default` request, Teams upload and `Mail.ReadWrite` reads (PERM report) | Datasec engineering with a test tenant |
| V-04 | Network path printer to server and back (N-5) | The product owner with the customer |
| V-05 | Universal Print registration by a third-party server (OQ-9) | Datasec with Microsoft |
| V-06 | Print-by-reference over `https` with a CA placed by OXPd's own import, then the CA removed (Q-13) (new in 0.2) | Datasec engineering |
| V-07 | The release flow on the test printer after the build lands: one Direct, one Pull and one Secure job, at most four pages (UPP:87-95) (new in 0.2) | Datasec engineering, with the product owner's consent for the test tenant and the printer window |

# 15. Detailed end-to-end workflow swim lanes

Each lane is a party; arrows run from the caller. The mark under each diagram says what of it is built.

## WF-01. Panel sign-in on an OXPd 1.x printer

Built on main (Server README:127-169), except the agent record that tells the printer where to call, which the landed writer does not yet fill (Server README:388-390). Not run on a printer. Drawn in two parts so each prints legibly; the step numbers run on from part 1 to part 2.

### WF-01a. Sign-in start (steps 1 to 9)

```mermaid
sequenceDiagram
  autonumber
  participant U as User
  participant P as Printer panel (OXPd 1.x)
  participant H as HP device services
  participant S as Datasec server
  participant E as Entra ID
  U->>P: Choose sign in
  H->>S: Pre-prompt call with callback credential
  S-->>H: Continued, prompt needed
  P->>S: GET /oxpd1/signin with context id header
  S->>S: Rate limit, start sign-in with state, nonce, PKCE
  S-->>P: 302 to Microsoft sign-in page, no-store
  P->>E: Microsoft sign-in page, prompt=login
  U->>E: Number match in Authenticator
  E-->>P: Redirect with code and state
```

### WF-01b. Sign-in finish (steps 10 to 19)

```mermaid
sequenceDiagram
  autonumber 10
  participant P as Printer panel (OXPd 1.x)
  participant H as HP device services
  participant S as Datasec server
  participant E as Entra ID
  participant G as Microsoft Graph
  P->>S: GET /oxpd1/signin/callback
  S->>E: Redeem code once<br/>with verifier and client credential
  E-->>S: Access, refresh and id token
  S->>S: Check id token<br/>audience, tenant, nonce, object id
  S->>G: GET me<br/>displayName, mail, UPN
  G-->>S: User record
  S-->>P: Fixed page that closes the window
  H->>S: Post-prompt call
  S->>S: Open broker session, idle 330 s
  S-->>H: Succeeded with user and opaque session handle
```

## WF-02. Card sign-in

Designed (02:445-533). The sign-in actor and binding rule are built as a library, not wired (SignIn README:12-30).

```mermaid
sequenceDiagram
  autonumber
  participant U as User
  participant P as Printer and card reader
  participant S as Datasec server
  participant E as Entra ID and attributes
  participant G as Microsoft Graph
  U->>P: Tap card
  P->>S: Reader reports with per-device credential
  S->>S: Check credential, drop stale reads, decode card
  S->>E: App-only lookup of card attribute
  E-->>S: User object id or none
  alt Same user signed in
    S-->>P: Sign out
  else Known card, MFA mode, or new card
    S-->>P: Continue to prompt page
    P->>E: Microsoft sign-in on the panel
    E-->>S: Tokens after code redemption
    S->>S: Token object id must equal card user
  else Known card, No-MFA mode
    S->>E: Redeem stored refresh token
    E-->>S: Tokens
  end
  S-->>P: Signed in, user attributes only, no token
  S->>G: Later page calls with the user's token
```

## WF-03. OneDrive page calls (scan and print)

Built on main for OXPd 1.x (Server README:184-265). Not run on a printer.

```mermaid
sequenceDiagram
  autonumber
  participant U as User
  participant P as Printer panel
  participant H as HP device services
  participant S as Datasec server
  participant G as Microsoft Graph
  P->>S: POST /panel/entry with token and device
  S->>S: Broker must hold the session on that device
  S-->>P: 303 to apps, host-only secure cookie
  U->>P: Open a folder
  P->>S: GET browse with folder handle
  S->>G: List My Drive folder with user token
  G-->>S: Items
  S-->>P: Page with handles, never item ids
  U->>P: Scan to this folder
  P->>S: POST scan with form key and UI context id
  S->>H: Start scan to one-time address with secret, pinned TLS
  H->>S: POST /jobs/scan/id/secret
  S->>G: Upload each file into the folder
  S->>S: Wipe the spool job
  U->>P: Print a PDF
  P->>S: POST print with form key and file handle
  S->>G: Download the document
  S->>H: IPP Print-Job over TLS, pinned certificate
  S->>S: Zero the document bytes
```

## WF-04. SharePoint, Teams and Mailflow page calls

Designed for the host; the app libraries are built and not served (Server README:380-381). Permissions per section 7.

```mermaid
sequenceDiagram
  autonumber
  participant U as User
  participant P as Printer panel
  participant S as Datasec server
  participant G as Microsoft Graph
  U->>P: Open SharePoint, Teams or Mailflow
  P->>S: Page request with panel session
  S->>S: Check granted scopes, switch page off if missing
  alt SharePoint scan
    S->>G: Search sites, list libraries and columns
    S->>G: Upload session into the library
    S->>G: PATCH list item fields
  else Teams scan
    S->>G: Joined teams, channels, filesFolder
    S->>G: Upload into the channel drive
    S->>G: Post channel message as the user
  else Mailflow scan to mail
    S->>G: Create draft with attachments
    S->>G: Send draft, delete draft on failure
  end
  G-->>S: Results under the user's own rights
  S-->>P: Result page, no-store
```

## WF-05. Universal Print registration

Partly built: key and request material, the submit and poll calls, the certificate checks (section 6.1). The admin sign-in and console are designed.

```mermaid
sequenceDiagram
  autonumber
  participant A as Printer Administrator
  participant S as Datasec server console
  participant E as Entra ID
  participant R as Universal Print registration
  A->>S: Start batch registration
  S->>E: Interactive admin sign-in for print resource
  E-->>S: Delegated admin token, not stored
  loop Each printer and flavour Direct, Secure, Pull
    S->>S: Make RSA-2048 key and signing request in secret store
    S->>R: Submit registration
    R-->>S: Registration id and interval
    S->>R: Poll until complete
    R-->>S: Cloud device id, certificate, endpoints
    S->>S: Check and attach certificate once
  end
  S-->>A: Registration report to share printers in the portal
```

## WF-06. Universal Print job path

Designed (02:562-565). The device-token messages are built, not sent (AdminApi UP README:27-40). Version 0.2 names port 443 for the push (section 9.1); the release of held jobs is drawn in WF-09.

```mermaid
sequenceDiagram
  autonumber
  participant U as User
  participant P as Printer
  participant S as Datasec server
  participant T as Universal Print device token
  participant Q as Universal Print service
  S->>T: Challenge, then signed assertion
  T-->>S: Device token
  loop Poll each Direct printer
    S->>Q: Get jobs
    Q-->>S: Job list
  end
  S->>Q: Fetch document with resume
  S->>P: IPP Print-Job over TLS on 443,<br/>pinned certificate, PIN passed
  S->>Q: Report job state
  Note over U,Q: Pull release only after a verified panel sign-in on that printer
  U->>P: Sign in at printer
  P->>S: Verified sign-in event
  S->>Q: List the user's jobs, exact user match
  S->>P: Release the user's jobs
```

## WF-07. Admin consent

Microsoft's flow, performed by the customer's administrator (PERM:91-97).

```mermaid
sequenceDiagram
  autonumber
  participant A as Customer administrator
  participant E as Entra ID admin center
  participant S as Datasec server
  participant U as User at printer
  A->>E: Open the app registration, API permissions
  A->>E: Add missing delegated permissions in one action
  A->>E: Grant admin consent for the tenant
  A->>E: Add the server Web redirect URI and credential
  U->>S: Sign in at the printer
  S->>E: Request .default scope
  E-->>S: Token with exactly the granted scopes
  S->>S: Pages without their permission switch off
```

## WF-08. Shared-device sign-out

Built (Server README:266-276).

```mermaid
sequenceDiagram
  autonumber
  participant U as User
  participant P as Printer panel
  participant H as HP device services
  participant S as Datasec server
  U->>P: Sign out
  P->>S: POST /panel/sign-out with form key
  S->>S: End broker session, forget tokens
  S->>S: End panel session, close scan, wipe spool
  S-->>P: Signed-out page, cookie cleared
  S->>H: EndUserSession as guest, pinned TLS, 10 s bound
  H-->>S: Answer not read
  Note over S,H: The printer is called only after the server has ended everything
```

## WF-09. Universal Print release: Pull at sign-in, Secure on the pick page (new in 0.2)

Designed, not built (section 6.4; UPP:23-39). Delivery by push over 443, the plan's default branch. Every leg on the customer network is port 443.

```mermaid
sequenceDiagram
  autonumber
  participant U as User
  participant P as Printer and panel
  participant S as Datasec server
  participant Q as Universal Print service
  loop Background, one node per registration
    S->>Q: Get jobs per cloud printer, outbound 443
    Q-->>S: Pull and Secure jobs listed, held, not fetched
  end
  U->>P: Sign in at the printer
  P->>S: Verified sign-in event, device and user
  S->>S: Release key = this sign-in on this device only
  alt Pull jobs
    S->>Q: Count the user's held jobs, whole-value user match
    S-->>P: Release dialog, or release at once by setting
  else Secure jobs
    U->>P: Open the Universal Print tile
    P->>S: Pick page request on 443
    S-->>P: The user's held jobs with tick boxes
    U->>P: Tick jobs, Release
    P->>S: Release the picked jobs
  end
  loop Each released job
    S->>Q: Fetch the job and document
    S->>P: IPP Print-Job over TLS on 443, pinned certificate
    S->>Q: Report the job state
  end
```

# 16. Named limits and open questions

| # | Limit or question | Why accepted or open | Owner | Where tracked |
|---|---|---|---|---|
| L-01 | OXPd 1.x sign-in context id is not bound to its device: a client that learns a device's context id could start or answer a sign-in for it | Binding waits on the agent record carrying a server context id; CodeQL's two alerts closed as won't fix meanwhile | Datasec engineering | Server README:391-405 |
| L-02 | OXPd 1.x agent record carries no callback credential and sign-out notification is off, so a real printer is answered `401` | Writer not finished | Datasec engineering | Server README:388-390 |
| L-03 | Forwarded headers via IIS integration (`PORT` and `TOKEN`) not refused | Loopback only and pairing token required; not the deployment form | Datasec engineering | GV-1 M1; pull request 143 Limits |
| L-04 | No-store absent on an unhandled exception's 500 and on Kestrel's own rejections | No body in any of them | Datasec engineering | GV-1 M2; pull request 143 Limits |
| L-05 | Provider-scoped logging rule can re-enable categories that carry codes, states and header values | No settings file is shipped; deployment must not add such a rule | Datasec engineering, deployment guide | Server README:414-422 |
| L-06 | Id token signature not checked | Token comes straight from the token endpoint over TLS | Datasec engineering | Entra README:107-109 |
| L-07 | Linux secret-store key file not sealed; no Key Vault, TPM or escrow | Not built yet | Datasec engineering | Secrets README:155-160 |
| L-08 | Panel cookie copy valid until session end or 330 s idle | Cookie is host-only, Secure, HttpOnly, SameSite=Strict | Datasec engineering | Server README:434 |
| L-09 | Sessions and sign-ins in memory; one server process only | HA pair not built | Datasec engineering | Server README:406-407, 432-433 |
| L-10 | Printer certificate pins: four copies, no stored fingerprint, no change alert | Design not yet built | Datasec engineering | 02:645 |
| L-11 | Server certificate: no renewal alert, read once at start | Not built | Datasec engineering | Server README:474-477 |
| L-12 | Release-guard packaging check after round 2 (pull request 147): N1 a Dockerfile `COPY` continued by backslash or backtick hides later sources; N2 a guard line is matched per line, not as the YAML `run` value; N3 `docker buildx b` and `bake` not seen; N4 build context, `RUN --mount` and `ONBUILD` not read | None is reached by today's `ci.yml` or Dockerfile; the image is not pushed; carried as follow-up | Datasec engineering | GV-5 N1-N4 |
| L-13 | HP development CA fingerprint not yet in the deny-list | Card open; release mode refuses to run until it is | The product owner | CL:2934 |
| L-14 | No-MFA refresh token in the directory and one shared card and QR key | Carried by ruling as accepted risks | The product owner | 02:723-724 |
| L-15 | The test printer prints a job pushed over IPP on 443 with no credential (new in 0.2) | The printer's own exposure; our push is pinned TLS and held jobs are released only for a verified sign-in; a printer-side restriction is Q-15 | Datasec engineering with HP | Section 10.4 H-3; PT:22 |
| L-16 | The test printer advertises `none` security for its 443 address and `http` as its only fetch scheme, both contrary to what it does (new in 0.2) | The server never reads the advertisement to choose security | Datasec engineering, deployment guide | Section 10.4 H-4; PT:62-64 |
| Q-01 | Can a third-party server register printers for Universal Print, by which route and client id? | Blocks the Universal Print loop | Datasec with Microsoft | OQ-9 (02:783); UPA:66-69 |
| Q-02 | Can card sign-in be the integrated release method for connector-registered printers? | Decides whether users release once | Datasec with Microsoft | UPA:70 |
| Q-03 | Network path between site printers and the server in Azure | Needed for every printer call | The product owner with the customer | N-5 (05:221) |
| Q-04 | Is IPP over TLS on 443 open on each model and does it take a PIN job from a server? (0.2: on the test printer 443 answered and a push printed; other models and PIN jobs not measured) | Needed for print and Universal Print | Datasec with HP | UPA:78 (H2); 02:562; PT:22-23; UPP:174 |
| Q-05 | Sign-in requests `.default`; pages switch off on missing scopes | Approved, not built | Datasec engineering | PERM:85 |
| Q-06 | App-only permissions for card records | Not reviewed | Datasec engineering | PERM:89; 02:789 |
| Q-07 | How Conditional Access sees the panel browser | First test | Datasec engineering with the customer | 02:778 |
| Q-08 | Is the card and QR key in the source library the live key? | Affects key handling | Datasec engineering | OQ-8 (02:653) |
| Q-09 | Phone-app message replay in No-MFA mode | Gateway does not bind sender | The product owner | OQ-10 (02:685) |
| Q-10 | Stored OXPd 2 admin password for unattended repair | Depends on whether the solution token survives a reboot | The product owner | OQ-2 (02:655) |
| Q-11 | Next-user browser cache and Home and Back cases on the panel | Not designed | Datasec engineering | SEC-01 (02:756) |
| Q-12 | Universal Print certificate renewal without re-registering | Unknown | Datasec with Microsoft | UPA:73 (M7) |
| Q-13 | Does the printer's `https` fetch trust a CA placed by OXPd's own CA import (the onboarding route), as it trusts one placed through the certificate page? (new in 0.2) | Decides which store onboarding writes before print-by-reference over `https` can ship | Datasec engineering (a test is being prepared) | PT:184; section 10.3 |
| Q-14 | Does the printer's fetch check the certificate's name against the link, its expiry and its revocation? (new in 0.2) | Every certificate in the tests was valid and named for the lab address | Datasec engineering | PT:180 |
| Q-15 | Can the printer require a credential for IPP on 443 that our server could present, and what may a customer restrict without stopping our push? (new in 0.2) | Closes L-15 | Datasec engineering with HP | Section 10.4 H-3 |
| Q-16 | How HP's own application delivers released jobs (port, push or fetch, user match) (new in 0.2) | Relayed answer only; not checked | Datasec engineering with HP | UPP:176; PO 09:55:44 |

# References and provenance

Microsoft pages, read 2026-12-03 for the permissions review and the Universal Print analysis (full list in SOURCES.md):

- Graph permissions reference: https://learn.microsoft.com/en-us/graph/permissions-reference
- Overview of Graph permissions: https://learn.microsoft.com/en-us/graph/permissions-overview
- Manage app consent policies: https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/manage-app-consent-policies
- Grant tenant-wide admin consent: https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent
- Admin consent workflow: https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-admin-consent-workflow
- Scopes and the `.default` scope: https://learn.microsoft.com/en-us/entra/identity-platform/scopes-oidc
- Selected permissions in OneDrive and SharePoint: https://learn.microsoft.com/en-us/graph/permissions-selected-overview
- Universal Print connector overview: https://learn.microsoft.com/en-us/universal-print/fundamentals/universal-print-connector-overview
- Printer create (Graph): https://learn.microsoft.com/en-us/graph/api/printer-create

Project sources: the product repository at main `a0b323bf`, the architecture (02), plan (03), readiness (05) and clarifications register (CL) of the OXPd project, the permissions review and Universal Print analysis of 2026-12-03, and five gate reviews of 2026-12-03. Each is listed in SOURCES.md with the claims it supports. Version 0.2 adds the test printer record (`PT`), the Universal Print release build plan (`UPP`), the coordinator's log of 2026-12-03 (`DN`) and the product owner's messages of 2026-12-03 (`PO`), with one code read at main `7e2c053c`; each new claim and its source is listed in CHANGES.md.
