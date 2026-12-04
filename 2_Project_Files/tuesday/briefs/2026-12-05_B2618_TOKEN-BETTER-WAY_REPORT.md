READY B2618: no candidate is clearly better at one lane with the same user experience; the design as written stands. Main stores nothing today that lets a repeat tap skip anything; the stored refresh token is the unbuilt No-MFA path, and its better form is already in the design (W2), which needs a joint release with Workpath.

# B2618 TOKEN BETTER-WAY REPORT (read-only analyst, Opus, for Tuesday s400)

Analyst's first `date`: `Sat  5 Dec 2026 07:33:46 AEDT`; before writing: `07:36:12 AEDT` (both printed by `date`).
OXPd_2 main read at **`589f8a12871e5c27be3de77cfe63af3d2067d8e4`** (`gh api -X GET repos/datasecau/OXPd_2/commits/main`, under OXPd's GH_CONFIG_DIR; it equals the sha Tuesday read; written to `fleet/state/s400/d2618/main_sha.txt`). Tarball extracted to `fleet/state/s400/d2618/base/`, excluding `*certificates*`, `*.key`, `*.pem`, `*/keys/*`. Every `file:line` below at that sha was printed by `grep -n` or `awk NR` in this session. Design records (`1_Project_Definition/`) were read live, not at a git ref.

## BLUF
1. **At main nothing is stored that lets a repeat tap skip sign-in.** The only persisted Microsoft tokens are per-session crash-recovery records (access + refresh, encrypted on disk, erased at sign-out or expiry). There is no card-to-token path, no stored refresh token in the directory, and the OXPd 1.x start sends no user hint. No custody code changed since B2574 (18 commits; none touch Entra sign-in, Sessions or Identity).
2. **The two levels of "skip" are different.** Kam's 12-04 13:38 words (no user name, just MFA) need NO token: a `login_hint` from the card lookup does it. His 12-05 note ("stores the refresh tokens [to] forgo sign in") is the design's No-MFA mode (F8/M5): a refresh token kept in plain text in the tenant's custom security attributes, carried as accepted risk W2, off by default (C-7). Not built.
3. **Four candidates checked** (customer-key store in place of the directory, narrower or shorter tokens, hint plus passwordless with no stored token, device identity). Each either changes what a user sees, breaks the Workpath mixed fleet ruled in C-25, or is not available on a printer.
4. **Verdict: the design as written stands.** The strongest candidate (A) is the design's own W2 fix, and it cannot be done by the OXPd server alone without changing what users see on Workpath printers.
5. **One question for Kam is offered (optional), default: no change.**

## 1. What is stored today, at main `589f8a12`
**Changed since B2574 (`1f21ed82`): nothing in custody.** Compare `1f21ed82...589f8a12`: ahead 18, behind 0. The only identity-adjacent files touched are `Server/Oxpd1/SignInRoutes.cs` (+37 -7: error and prompt pages; the token-relevant diff lines are doc comments only) and `UniversalPrint/Registration/CloudDeviceTokenHolder.cs` (a test seam; device token, not a user token).

| Item | What | Where | Key | Lifetime | Who reads it in clear | Attacker with a copy of the store gets |
|---|---|---|---|---|---|---|
| Session record | the user's access token and "the renewal state" (refresh token) in base64, plus user and handle hash (`src/Datasec.Suite.Sessions/README.md:66-69`) | secret store `sessions/<id>`, wired as the product store (`src/Datasec.Suite.Server/Composition/LibraryWiring.cs:49`) | AES-256-GCM under a 32-byte key file (`src/Datasec.Suite.Secrets/README.md:30-32`): the server's key, in the customer's deployment | written at sign-in, each refresh, at most once a minute on activity; erased at sign-out, expiry, new sign-in (`Sessions/README.md:73-76`); restored after a restart only within 10 minutes (`:85-87`); device idle 330 s (`Server/Oxpd1/AgentHandlers.cs:85`) | the server process; anyone with the data folder AND the key file | live users' refresh tokens (Microsoft: 90-day default lifetime outside SPAs [MS-RT]) for any resource the client is consented to: "Refresh tokens are bound to a combination of user and client, but aren't tied to a resource or tenant." [MS-RT] |
| Refresh token required | the sign-in refuses an answer without one (`src/Datasec.Suite.Identity.Entra/EntraSignIn.cs:175-179`); scopes `openid profile offline_access` (`EntraOptions.cs:15`) | as above | | | | |
| Card-to-token link | **none.** `ICardIdentityService.AcquireAsync` ("obtains that user's tokens") has no product implementation: only `tests/Datasec.Suite.SignIn.Tests/Fakes.cs` implements it. Identity README: "Not in this library yet: ... the stored refresh token" (`src/Datasec.Suite.Identity/README.md:66-67`); "The host does not use it yet" (`:7`) | | | | | |
| User-name skip | **not built:** the OXPd 1.x flow starts with no hint (`src/Datasec.Suite.Server/Oxpd1/SignInFlow.cs:121`, `signIn.Begin(null)`), although the sign-in can send one (`EntraSignIn.cs:112-115`); every sign-in sends `prompt=login` (`:111`) | | | | | |

**What the design (Kam's ruling c) plans for "forgo sign in" (RELAYED from records, read live):**
- F8: "Known card, No-MFA mode: redeem stored refresh token from CSA, no interaction" (`02_architecture.md:72`); M5 "Only with the same client id as Workpath (section 7.1)" (`:431`).
- 6.4: rotated token write-back only if spike S5 shows Workpath can still redeem it; "No-MFA itself is carried over as is, off by default (ruled, C-7)" (`:680`).
- W2: "User refresh tokens in plain text in CSA, readable by attribute readers"; rule: encrypt "with a tenant key that both products can obtain ... in a later joint release with Workpath; release 1 carries No-MFA as is, off by default, documented as an accepted risk (ruled, C-7)" (`:723`).
- C-7 (CLARIFICATIONS.md:44): "a — As is, off by default". C-25 (`:152`): "a — Reuse the existing one" (the Workpath registration).
- The fielded Workpath app stores it as 60-character plain chunks (`Analysis/A1_auth-manager-source.md:190`), readable "by anyone with the attribute-reader role and by every printer holding the secret" (`A1:555`); "In no-MFA mode a card number alone is a full credential" (`A1:559`).
- Who can read the directory copy: Microsoft's Attribute Assignment Reader role can "Read custom security attribute keys and values for users"; "By default, Global Administrator and other administrator roles do not have permissions to read ... custom security attributes." [MS-CSA]. The server's app-only identity holds the attribute roles (design `02:775`).

## 2. Candidate better ways (each against the floor)
Floor used: L1 = a known card is not asked for user name or email (Kam 12-04 13:38); L2 = in No-MFA mode, a known card forgoes sign-in (Kam 12-05 note, ruling c). Any change to what a user sees is a card, not a build.

### A. Stored refresh token held under the customer's key, in the server's store, not in the directory
- **Who reads a token:** the server process at the tap (unwrapped once, used, cleared). At rest: ciphertext only; a Key Vault key "never leaves" in the sense that wrap/unwrap is an operation of the vault (oct-HSM keys support `wrapKey` and `unwrapKey` [MS-KV]). Datasec never holds the key (customer subscription, W5). Attribute readers and Workpath printers no longer see it.
- **Printer:** no change; the tap is server-side.
- **Microsoft prerequisites:** a customer Key Vault (symmetric oct-HSM keys need Premium [MS-KV]; an RSA wrap key in Standard is general knowledge, UNMEASURED); the server's managed identity granted wrap/unwrap.
- **Landed code:** none to change (F8 not built); it changes how F8 is built: a Key Vault provider for C15 (designed as option (b), `02:378`, not built) plus a per-user record.
- **Size:** medium (the provider, the record, its tests), on top of F8 itself.
- **Risks / user-visible:** **yes, in a mixed fleet.** A Workpath printer reads only the plain CSA chunks (`02:806`, "same client id (Option A)"). A user enrolled in No-MFA on an OXPd printer would get an interactive sign-in at a Workpath printer, and the two would overwrite each other (`A1:475-476`). The design already names the real fix as a JOINT release with dual-read (`02:723`). OXPd-only tenants would see no change. **Card for Kam.**

### B. Narrower or shorter-lived token
- Scopes: no real narrowing. Refresh tokens are "not tied to a resource" [MS-RT]; the registration is shared with Workpath (C-25), and the apps need Files, Mail, Sites and Teams scopes.
- Lifetime: Conditional Access sign-in frequency ("how long a user can access a resource before being asked to sign in again"; default "a rolling window of 90 days" [MS-SIF]) would cap a stolen token's life. It is "a Microsoft Entra ID P1 or P2 capability that requires a premium license" [MS-SIF], is a tenant setting (not ours), and makes the user sign in again every N days. **User-visible + licence: card**, and it is customer policy, which they can already set without any build.
- CAE / revocation: already Microsoft's; nothing for us to build.

### C. Store only the user (UPN, object id) and let Microsoft skip the typing (login_hint + passwordless / FIDO / certificate)
- **Who reads a token:** nobody holds one between visits. Meets L1 with zero storage (hint pre-fills the name; MS1 in B2574 `login_hint` row, RELAYED).
- **Fails L2:** the user is prompted (Authenticator approval or passkey) on every tap. A Microsoft session cookie on the panel would skip it, but `prompt=login` (`EntraSignIn.cs:111`) deliberately negates SSO on a shared panel (B2574 §2, user-A-to-user-B risk, `02:423`).
- FIDO/passkey on the panel browser: no mention of WebAuthn in the design (`grep -c -i webauthn 02_architecture.md` -> 0; control `webkit` in C1 -> 8); M577 WebKit 534 era: UNMEASURED and unlikely. Certificate auth from the badge: no smart-card path on the printer: UNMEASURED.
- **Changes what a No-MFA user sees: card.** (It is the right build for MFA mode, L1, and is already owed: `SignInFlow.cs:121`.)

### D. Device identity or broker (token protection, primary refresh token)
- Token protection binds tokens to Windows, iOS/iPadOS or macOS devices; browser support is "limited to selected web apps ... that access Azure Resource Manager" [MS-TP]. A printer is none of these. **Not available.**

## 3. Verdict
**No candidate is clearly better; the design as written stands.**
- A holds less (no plain token in the directory) but changes what users see on Workpath printers in a mixed fleet and departs from C-25 and §7.4; the design already schedules it as W2's joint release. Not one lane, not invisible.
- B narrows nothing we control; shortening is a tenant licence setting that adds prompts.
- C removes all storage but drops L2.
- D does not exist for printers.
- At main there is no stored skip-token to improve: the better-way question bites only when F8 is built. Owed for L1 regardless (no token, no user-visible change beyond Kam's own 13:38 wish): wire the card lookup to `Begin(upn)` at `SignInFlow.cs:121`, with the `oid` binding check (`02:443`). That is an existing owed build, not a custody change.

## 4. Kam's question (optional; A changes what users see)
> "No-MFA cards: keep the refresh token where Workpath keeps it (plain, in the directory, as ruled), or, for OXPd printers, keep it encrypted under the customer's own Key Vault key so directory readers cannot see it, accepting that a No-MFA user who enrolled on an OXPd printer must sign in again on a Workpath printer until the joint release?"
> Options: **a** (default) as ruled, joint W2 release later; **b** OXPd-only encrypted store now.

## UNMEASURED
- Whether a refresh token issued to the Workpath public client redeems with the server's confidential credential (spike S5, `02:776`).
- Whether the panel browsers support WebAuthn/passkeys or a client certificate from the badge.
- Whether an RSA wrap key in a Standard vault suffices (only oct-HSM Premium was cited).
- The key file's place on the mock VM and any disk snapshots (as B2574).
- Whether `login_hint` plus passwordless yields "just MFA" in the test tenant (as B2574).

## Sources (read 2026-12-05 by WebFetch)
- [MS-RT] https://learn.microsoft.com/en-us/entra/identity-platform/refresh-tokens: "Refresh tokens are bound to a combination of user and client, but aren't tied to a resource or tenant."; "**90 days for** all other scenarios."; "Refresh tokens need to be stored safely like access tokens or application credentials."
- [MS-SIF] https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-session-lifetime: "Sign-in frequency specifies how long a user can access a resource before being asked to sign in again."; "The Microsoft Entra ID default configuration for user sign-in frequency is a rolling window of 90 days."; "Conditional Access is a Microsoft Entra ID P1 or P2 capability that requires a premium license."
- [MS-CSA] https://learn.microsoft.com/en-us/entra/fundamentals/custom-security-attributes-overview: Attribute Assignment Reader: "Read custom security attribute keys and values for users and service principals"; "By default, Global Administrator and other administrator roles do not have permissions to read, define, or assign custom security attributes."
- [MS-TP] https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-token-protection: "Browser-based application support is currently limited to selected web apps, browsers, and device configurations that access Azure Resource Manager."
- [MS-KV] https://learn.microsoft.com/en-us/azure/key-vault/keys/about-keys: oct-HSM "Supported operations: `encrypt`, `decrypt`, `wrapKey`, and `unwrapKey`."; "Symmetric keys in vaults are HSM-backed only and require a Premium vault."
- HP SDK: no SDK file opened; platform facts via project records only.

## Outside the fences (disclosure)
- Reads: the commission, DRAFTER_RULES, the B2574 commission and report; OXPd main by `gh api -X GET` (commits/main, tarball, compare) under OXPd's GH_CONFIG_DIR; OXPd `1_Project_Definition/` design 02, CLARIFICATIONS (C-7, C-25), Analysis A1 and C1 (grep and slices); five Microsoft Learn pages.
- One early `cat` of three files produced output the harness saved under the TUESDAY `4_Credentials/.claude/...` tool-results path; that file was NOT opened; the files were re-read with the Read tool.
- No az, Graph, tenant, device or server call; no write in any project; no B2617/X260 file touched; no `cd`.
- Writes: this report; scratch `fleet/state/s400/d2618/` (main_sha.txt, main.tgz, base/, compare.txt).

DONE B2618: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2618_TOKEN-BETTER-WAY_REPORT.md
