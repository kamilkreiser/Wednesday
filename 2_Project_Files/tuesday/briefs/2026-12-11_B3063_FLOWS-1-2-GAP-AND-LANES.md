# B3063 OXPd sign-in flows 1 and 2: gap map and build lanes (Datasec / OXPd_2)

Analyst B3063, read-only, Fri 2026-12-11, started 17:33:20 AEDT (`date`). Commission:
`2_Project_Files/tuesday/briefs/2026-12-11_B3063_OXPD-FLOWS-1-2-AND-PHONE-DRIVE-FEASIBILITY_COMMISSION.md`, read whole.
Source of the ask: `0_Brain/reference/2026-12-11_kam-oxpd-three-flows/kam_1725_verbatim.txt` (live board 17:25:56), read whole.

Marks: MEASURED (read in a file at a named commit, `path:line` printed by `git show`), RELAYED (from a record), DERIVED
(reasoned from what was read), UNMEASURED (not observed). Nothing was built, run, fetched or sent.

## 0. Which main was read (read this first)

- The commission names main `111a61569bf4e4625b97947ef26a22d304795754`. That object is in NO local clone:
  `git cat-file -e` failed in `<project>/2_Project_Files` ("bad object") and in the five newest lane clones; fetching is
  forbidden by the commission. So every `path:line` below was printed by
  `git -C <project>/.tools/b3050a-x466/clone show 894acec6c1e4a3126285234538f7c71b233f41e9:<path>` (that clone's
  `origin/main`, PR 305).
- 111a6156 is 894acec6 plus ONE commit, PR 306 ("UP tile and rail link", 16 files): RELAYED from
  `briefs/2026-12-11_B3056_UP-SIZING.md:4,87`. B3056 cites `ServerHost.cs:143` and `:241-247` at 111a6156; the same
  lines at 894acec6 print the same content (`PanelHeldJobSource.Read` at :143; the seven Universal Print routes at
  :241-247), so ServerHost's line numbering is unchanged by PR 306 (DERIVED). Whether PR 306 touched any other file
  cited here is UNMEASURED; the files cited are sign-in, card, identity and hub files, and PR 306 is a UP tile change.
  A seat re-prints every pointer at its own BASE before use (the kits' rule).
- The tree at 894acec6 has 1229 files (`ls-tree -r | wc -l`), the same count kit B3057D's check printed for 111a6156
  (`..._B3057D_..._CHECK-RECEIPT.md:42`).

## 1. Kam's two flows, in his words, and what they mean to the server

**Flow 1 (card tap).** "a user uses a proximity card, NFC, potentially Bluetooth, to tap on. During registration ...
because the card has not been registered, there is a registration flow instigated. But once a card has been registered,
the user's unique details typically include their email. Once we know their email, we can shortcut the registration
flow and simplify the authentication flow by skipping multiple steps and getting them to do MFA straight away."

**Flow 2 (our phone app, BLE).** "a user uses a smartphone app, our smartphone app, to register a BLE card and register
this card with Microsoft authentication, same way as WorkPath does it, so that card acts as a proxy to identify the
user ... That app uses the BLE flow to identify the user. The same short-cutted method is presented."

**"Build these whenever you're ready."** Flow 3 (QR on the phone) is the phone sign-in by link already on main
(prior work, section 6).

What Workpath does, which "same way as WorkPath" points at (RELAYED from the project's analysis reports):
- Every method collapses to one call, `acceptInput(cardId, email?)`; card, BLE badge and QR deliver a string
  (`Analysis/A1_auth-manager-source.md:24`).
- Known card, MFA mode: Microsoft's page with the user's name as `login_hint` (A1 section 4.3, cited at
  `02_architecture.md:429`, M3 row "Workpath still runs an interactive step after the QR (`login_hint`)"). Unknown card:
  "the Microsoft page is shown with no login hint (phase `MICROSOFT_SSO_SIGN_IN`, title "Registration") ... The identity
  is then taken from the returned access token's claims" (`A1:136`).
- BLE badge: "No Bluetooth code exists in the app. The reader does the BLE exchange and emits the credential as
  keyboard input" (`A1:147`). The phone app (HP Secure Authentication, Flutter) "writes 20 bytes to the reader: one byte
  0x80, then the 16 bytes" of the badge id; readers "Elatec TWN4" and "RFIdeas pcProx BLE /Mobile"
  (`Analysis/A12_phone-app-and-legacy-keycloak-api-source.md:74-75`). The same 16 bytes are the QR message's `secret`
  (`A12:102`). First use: "Please wait while we register your new Card/BLE/QRCode ID", then a second Microsoft number
  match "so that it can register your QRcode Badge ID" (`Analysis/D1_current-solution-operation-second-review.md:401-405`).

So, to the server, **flow 2 is flow 1 with a different credential source**: the BLE badge arrives as a card read from
a BLE-capable reader, and its first use is the unknown-card registration (DERIVED from A1:147, A12:74, D1:141, and the
design's own row F11, `02_architecture.md:75`: "BLE badge: reader performs BLE and emits keyboard input ... Same as
card"). What is extra in flow 2 is the phone app, the BLE reader's set-up and the BLE-specific risks.

**The shortcut is Workpath's `login_hint`.** "Skipping multiple steps and getting them to do MFA straight away" is
the sign-in started with the card user's sign-in name pre-filled (Microsoft: `login_hint` "pre-fill[s] the username and
email address field of the sign-in page", https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-auth-code-flow,
read by this analysis's web reader). Whether the user then sees only MFA depends on the tenant's methods: with
`prompt=login` (sent on every start, `src/Datasec.Suite.Identity.Entra/EntraSignIn.cs:111`) and a password user, the
password page still shows (DERIVED; UNMEASURED on the lab tenant). A passwordless Authenticator or passkey user goes
from the hint to the approval step (UNMEASURED).

## 2. Flow 1: steps, design sections, what main has, what is missing

Design headings (quoted): `02_architecture.md` "### 3.2 Functional requirements: sign-in hub (HP Authentication
Manager)" (rows F2, F3, F4, F5, F6, F7, F9, F11, F15), "### 5.5 Sign-in flows: what is possible where", "#### 5.5.1
Sequence: card sign-in on OXPd 2", "#### 5.5.2 Sequence: card sign-in on OXPd 1.x", "### 6.4 Token custody",
"### 6.7 Weaknesses in the existing code that the new build must NOT carry over ...", "## 12. OXPd 1.9 Action and
Security services, as on main 3ab03792" and "### 12.6 The OXPd 1.x owned-reader card path, as on main 3ab03792";
`03_plan-of-attack-and-build.md` "### Phase 1 (OXPd 2 slice)" (WP1.3 decoders, WP1.4 state machine + identity),
"### Phase 3 (sign-in completeness and apps)" (WP3.3 enrolment completeness).

Ruling that governs where the tap is built: C-375 (2026-12-09 16:21:38), "Build the 1.9 way only": on OXPd 1.x the
card tap is built ONLY through the OXPd 1.9 Action service; the server-opens-the-reader path is NOT built
(`CLARIFICATIONS.md:4354-4360`). The only lab printer is the M577 (FutureSmart 5, OXPd 1.x; OXPd 2 needs FutureSmart 6,
`0_Brain/reference/2026-12-09_oxpd-firmware-compatibility/FIRMWARE.md`). Microsoft's page cannot be drawn on the M577
panel (C-337, `CLARIFICATIONS.md:4072-4082`), so on the M577 any Microsoft step is on the phone.

| # | Step (Kam's flow) | Design section | Main has (894acec6, MEASURED) | Missing |
|---|---|---|---|---|
| 1.1 | Card reader present and readable on the printer | F5 (`02:69`); 12.6 | Reader table, 6 USB id pairs, 4 on, 2 conditional: `src/Datasec.Suite.Cards/ReaderCatalogue.cs:12-17` (row :12 is RF IDeas 0C27:3BFA = 3111/15354, the BLE-capable family). OXPd 1.x `HidOpen`/`HidStartReading` client calls, dry run unless asked: `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Context.cs:147,152,269,133` (RELAYED from `02:1539`, path present in tree). | The OXPd 1.9 registration of the action agent and the owned reader on a device: "A client of the device's OXPd 1.9 Action or Security service, the one that would register the action agent on a device" is absent (`02:1496`); no `RegisterOwnedAccessory` call (`02:1539`). A reader on the M577 is UNMEASURED (OXPD2-64; plan read `0_Brain/reference/2026-12-09_oxpd-19-focus/PLAN-READ.md:33`). |
| 1.2 | Tap: the printer tells the server (1.9 way) | 12.1-12.4; C-375 | Action route behind the callback credential, mapped: `src/Datasec.Suite.Server/ServerHost.cs:206`, `src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs:25`. HP's trigger names incl. `OwnedAccessoryEventTrigger`, `HidReportEventTrigger`: `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionNames.cs:60-61`. Security core (HMAC verify, reply signing) as a library: `.../Agents/Security/README.md:3-9` "Nothing in the suite calls it yet". | Every trigger gets 0 operations: "The shipped dispatch: no entry, the fallback answers 0 operations" `ActionRoute.cs:32-33`. Signature seam is off `ActionRoute.cs:35-36`; a handler that returns `ReserveAuthenticationContext` "belongs only behind the seam on" (`02:1513`). No card trigger handler; no seam-on host store; BACKLOG 455's open half and 480/481 owed to "the lane that registers the first Action handler" (`BACKLOG.md:3648`). |
| 1.3 | Decode the card string as Workpath does | F4 (`02:68`); WP1.3 | Cards library and assembler (`src/Datasec.Suite.Cards/CardReadAssembler.cs`, routines per reader); OXPd 1.x decoder per reader of a device `.../Agents/Accessories/Oxpd1CardDecoder.cs:17`; handler to a host sink `.../Accessories/Oxpd1CardReportHandler.cs:18,25`. | Wiring from a 1.9 `HidReportEventTrigger` payload into the decoder (the accessories endpoint is the non-1.9 path and is not mapped: no accessories route in `ServerHost.cs:200-219`). Golden reports from the lab readers (S3) UNMEASURED. |
| 1.4 | Look the card up; known vs unknown | F6 (`02:70`) | CSA store: `FindUserByCardAsync` `src/Datasec.Suite.Identity/CsaStore.cs:62` (Found / NotFound / AssociationInvalid / Ambiguous, `CardLookup.cs:4-17`); blob maker interface `src/Datasec.Suite.Identity/ICardBlobCodec.cs:10-16`. | NO implementation of `ICardBlobCodec` in `src` (`git grep ICardBlobCodec -- src`: the interface and its two uses in `CsaStore.cs:28,38` only). The Workpath blob needs the Workpath key (`A1:189`, OQ-8 open, `03:538`). The host never uses the store: "The host does not use it yet" (`src/Datasec.Suite.Identity/README.md:7`); Server csproj references neither `Datasec.Suite.Identity` nor `Datasec.Suite.SignIn` (`src/Datasec.Suite.Server/Datasec.Suite.Server.csproj:3-18`). Live Graph shapes UNMEASURED (`Identity/README.md:53-55`). |
| 1.5 | Per-printer ordering, second tap signs out, another user switches | F3 (`02:67`); WP1.4 | `SignInActor`: one actor per printer, 14 outcomes incl. `UnknownCard`, second-tap `SignedOut`, switch, stale-tap guard, binding rule: `src/Datasec.Suite.SignIn/README.md:13-37`; ctor `SignInActor.cs:49`; lookup `:277`. | "QR and phone sign-in, device-code enrolment, the panel button ... are not in this library. The host does not use this library yet." (`SignIn/README.md:104-106`). The actor's `AcquireAsync` is one bounded step (30 s, `README.md:46-51`): it fits a silent (No-MFA) grant, NOT an interactive MFA step (DERIVED). No branch for "known card, MFA: start Microsoft with the hint" or "unknown card: start registration". |
| 1.6 | **Shortcut**: known card, user's email known, straight to MFA | F7 (`02:71`); 5.5 binding rule (`02:443`) | `EntraSignIn.Begin(loginHint)` adds `login_hint` when given: `src/Datasec.Suite.Identity.Entra/EntraSignIn.cs:59,64,112-114`; `prompt=login` always `:111`. Panel and phone completions sign the broker in under the token's object id (`src/Datasec.Suite.Server/Oxpd1/PanelSignIn.cs:391`). | Every caller passes NO hint: `PanelSignIn.cs:100`, `SignInFlow.cs:121`, `PhoneLinkRoutes.cs:111` each `Begin(null)`. No oid-equals-card-user check on these completions (the binding rule lives only in the unused actor, `SignIn/README.md:28-32`). On the M577 the MFA step must be the phone (C-337), i.e. the phone link of flow 3 started with the hint. |
| 1.7 | **Registration** of an unknown card | F9 (`02:73`); WP3.3 | `EnrolCardAsync`: schema check, no other holder, one write, 15-card and 50-value limits, phones share the 15: `src/Datasec.Suite.Identity/README.md:21-26`, `CsaStore.cs:107`; outcomes `CardLookup.cs:39-55`. Page H4 "Link your badge" renderer (steps only): `src/Datasec.Suite.Panel/Hub/LinkBadgePage.cs:5-13`; texts `Hub/HubStrings.cs:234-240`. | No route serves H4 (`Hub/README.md:68-70`: it "does not draw ... the completion of a linking or its refusals"). Nothing starts a registration sign-in after an unknown tap, nor binds the signed-in user's card. Two concurrent enrolments can lose one card (`Identity/README.md:59`). |
| 1.8 | The printer shows who signed in; apps open | F15, F16 (`02:79-80`) | Display-name forms in the actor (`SignIn/README.md:70-75`); the OXPd 1.x post-prompt answers Succeeded from the sign-in flow (`src/Datasec.Suite.Server/Oxpd1/AgentHandlers.cs:68-76`); panel session and launcher on main (phone path PRs 283, 292). | The pre-prompt answers Continued for every context (`AgentHandlers.cs:70`): a known-card No-MFA Succeeded is not possible today (and C-282 keeps "tap with no sign-in" for later, `CLARIFICATIONS.md:3526-3540`). The Reserve-then-prompt hand-off from a tap to the prompt page is not built. |
| 1.9 | Sign-in prompt offers the badge | H1 (`Hub/README.md:17-23`) | `SignInPromptView(badge, digitalBadge, microsoft)` `Hub/HubViews.cs:33`; texts "Hold your employee badge near the reader beside the panel." `Hub/HubStrings.cs:213`. | "the host (not served yet)" `Hub/README.md:76`. |
| 1.10 | OXPd 2 card path (not the lab) | 5.5.1 | `Oxpd2CallbackHandler` takes UsbAccessories `operationCallback` with the stale-read guard on `hidRead` (`src/Datasec.Suite.Adapters.Oxpd2/Callbacks/Oxpd2CallbackHandler.cs:332-337`; `Adapters.Oxpd2/README.md:48-50,70`). | "The host has not wired any part yet." (`Adapters.Oxpd2/README.md:5`). No OXPd 2 printer in the lab; owned-reader ids must be in HP's signed manifest (F5, `02:69`). |

## 3. Flow 2: steps, design sections, what main has, what is missing

Design headings (quoted): `02_architecture.md` "### 3.2 ..." row F11 (`02:75`) and row F10 (`02:74`); "## 2.
Prior-work check" row P12 (`02:46`, the phone apps "KEPT; may be changed ... the OXPd design needs no phone-app change");
"### 7.4 The existing Workpath fleet: what is shared" (`02:805`: "Card / BLE / QR enrolments | CSA attribute set ...
same key and algorithm"); `03` plan question Q3 (`03:467`, "Full sharing", C-28) and Q8 (`03:472`, the six readers,
C-23).

| # | Step | Main has (MEASURED) | Missing |
|---|---|---|---|
| 2.1 | The phone app holds a badge id bound to the user's Microsoft account | Nothing in the repository (the app is the shipped HP Secure Authentication app; its source was read in report A12, not built here). | If "our smartphone app" means a NEW app: everything (section 5 Q6). If it means the existing app: nothing on the server; the app is unchanged (P12, C-27; C-340 "Lets not change the existing app at the moment", `CLARIFICATIONS.md:4108-4118`, said of the panel app, read here as the same caution, DERIVED). |
| 2.2 | BLE tap: the app writes 0x80 + 16 bytes to the reader; the reader types it | Reader row RF IDeas 0C27:3BFA with routines `LegacyRfideas`/`Keyboard`, Elatec TWN4 09D8:0410 `ReaderCatalogue.cs:12,14`. The lab holds "RF IDeas, model RDR-30581BKU ... with a Bluetooth LE module" (C-191, `CLARIFICATIONS.md:2516`). | No golden report of a BLE badge read through either reader; whether the reader types 32 lower-case hex characters that pass the card rule (1-32 chars, no upper case, `SignIn/README.md:18-19`) is UNMEASURED. Reader programming per `A6:194` is an administrator step off the printer. |
| 2.3 | First BLE use: registration with Microsoft | As 1.7 (H4 renderer, `EnrolCardAsync`). Phones count in the same 15 (`Identity/README.md:25-26`). | As 1.7. Workpath's registration shows "Card/BLE/QRCode ID" wording; our H4 text says "badge" (`HubStrings.cs:234-236`). |
| 2.4 | Later BLE taps: same shortcut as flow 1 | As 1.4-1.6 | As 1.4-1.6 (no BLE-specific server step, DERIVED). |
| 2.5 | Prompt offers the digital badge | `DigitalBadge` card "Hold your phone with your digital badge near the reader." `Hub/HubStrings.cs:214-216`, `SignInPromptPage.cs:30-33`; confirming step "Digital badge read" `HubStrings.cs:229`. | Not served (as 1.9); no per-site switch saying which methods a site offers. |
| 2.6 | BLE range: a far signal signs in or out at a neighbouring printer | Stale-tap guard only (5 s, `SignIn/README.md:38-41`). | A server cannot tell a BLE read from a card read: four products share 0C27:3BFA (`A6:192`). Range is the app's slider (default ~200 mm, far up to 10 m, `A6:224`). Mitigation is the reader/app setting and a confirm-on-switch rule (Q9). |

## 4. Proposed build lanes (partitioned by directory)

Partition sources: the four B3057 kits' owned and STOP lists (`2026-12-11_B3057A..D_SEAT-*.md`; lane D's STOP list
`B3057D_SEAT-X471...md:33` is the union) and PH X455 (kit B3035A): `src/Datasec.Suite.Panel/Hub/**` (lane C's STOP list
names `Hub/**`, `B3057C...md:28`), `src/Datasec.Suite.Panel/{PanelAssets,PanelStyle}.cs`, the Panel and Server READMEs,
`src/Datasec.Suite.Server/Oxpd1/{PanelPhoneSignIn,PhoneLink,PhoneLinkRoutes}.cs` and their tests. Lane A holds
`src/Datasec.Suite.Identity.Entra/**`; lane B holds `src/Datasec.Suite.Server/Datasec.Suite.Server.csproj` and
`src/Datasec.Suite.Server/packages*.lock.json`; lane C holds `src/Datasec.Suite.Server/Oxpd1/PanelSignIn.cs` and
`Panel/{PanelRoutes,PanelSessions,...}.cs`; C and D share `ServerHost.cs`.

None of lanes F1-A to F1-E and F2-A touches any of those paths. **Unavoidable shared files**, all in the last lane
(F1-F), which therefore starts after B3057 B and C and PH X455 have landed: `src/Datasec.Suite.Server/ServerHost.cs`
(registrations and routes), `src/Datasec.Suite.Server/Datasec.Suite.Server.csproj` and its lock file (two project
references: `Datasec.Suite.SignIn`, `Datasec.Suite.Identity`), `src/Datasec.Suite.Server/Oxpd1/PhoneLinkRoutes.cs:111`
and `PanelPhoneSignIn.cs` (the hint on the phone start), `src/Datasec.Suite.Server/Oxpd1/PanelSignIn.cs:100`, and the
Server README rows. Entra needs NO change (`Begin(loginHint)` exists).

Every lane: OFF by default (the default build serves exactly what main serves), fakes only, no socket, no printer, no
tenant; masks on every text (no card, blob, UPN, mail, token); sizes on B2154's scale (S ~1 builder-day, M 2-3, L 4+),
ESTIMATE.

### Flow 1 lanes

| Lane | Goal | Owns (directories / files) | Tests it adds | Size | Depends on |
|---|---|---|---|---|---|
| **F1-A Card blob codec** | A Workpath-compatible `ICardBlobCodec` (A1:189: 62-char base64url of HMAC-derived 6-byte nonce + AES-GCM of the card zero-padded to 32 + 8-byte tag, then 2 chars from the user's mail) taking its key from an injected key source; no key in code | `src/Datasec.Suite.Identity/` new `WorkpathCardBlobCodec.cs`, `ICardKeySource.cs`; README rows | `tests/Datasec.Suite.Identity.Tests/` new `CardBlobCodecTests.cs`: determinism of the prefix, mail-dependent tail, form checks the store makes, key never printed; golden vectors from a TEST key, plus (only if Kam supplies them) vectors from a Workpath-enrolled test card | S-M | Kam: key custody (OQ-8) for real interop; none for the test-key build |
| **F1-B Interactive branches of the card actor** | The actor's tap ends, for a known card in MFA mode, in `PromptRequired` carrying the card user (object id + sign-in name for the hint) and, for an unknown card, `RegistrationRequired`, instead of calling a 30-second `AcquireAsync`; a later `CompleteAsync(grant)` applies the existing binding rule (token oid == card user) or, for registration, binds the card to the token's user through an `ICardEnrolment` port; a pending prompt has a lifetime and is dropped by a newer tap | `src/Datasec.Suite.SignIn/**` | `tests/Datasec.Suite.SignIn.Tests/` new cells: known-MFA gives the hint and calls no acquire; completion with another oid is `BindingRefused` and audited; unknown gives registration; registration binds to the TOKEN's user, never a typed name; second tap during a pending prompt cancels it; expiry; masks | M | none (pure library) |
| **F1-C 1.9 card trigger handler, seam on** | An `IOxpd1ActionHandler` for `HidReportEventTrigger` (and `OwnedAccessoryEventTrigger`) that decodes through the cards library and hands the read to a sink, answering `ReserveAuthenticationContextAction` only behind the signature seam ON with the client bound to the credential's device; closes BACKLOG 480/481's "first Action handler" items | `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/` new `Oxpd1CardTriggerHandler.cs`; `.../Agents/Security/` host-store adapter files; READMEs of both | `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/` new `CardTriggerHandlerTests.cs`: seam off answers 0 operations; seam on and a good read gives exactly one Reserve; a forged or unsigned trigger gives none; payload values never logged; decoder errors are a Receiver fault | M-L | HP's 1.9 trigger payload for HID reads is read from the committed contract files only; a device frame is UNMEASURED |
| **F1-D 1.9 device registration** | The client that registers the action agent and the owned reader (and the Security client id/key) on an OXPd 1.x device, with an operator verb that is a dry run unless asked and writes an undo line | `src/Datasec.Suite.Adapters.Oxpd1/` new `Oxpd1Action.cs`, `Oxpd1Security.cs`; `src/Datasec.Suite.Server/Oxpd1/` new `Oxpd1RegisterCardReaderVerb.cs` (a new file; the verb list file, if one exists, is named in the kit as shared) | `tests/Datasec.Suite.Adapters.Oxpd1.Tests/` contract cells against HP's 1.9 WSDL/XSD names; `tests/Datasec.Suite.Server.Tests/` new `Oxpd1RegisterCardReaderVerbTests.cs` (dry run sends nothing; undo line written first) | M | the device run is Kam's (section 5 item 3) |
| **F1-E Card pages** | The panel pages the card flow needs beyond H1/H2/H4: "Approve on your phone" for a known card on an older printer (QR + "signing in as <masked name>"), registration done, and the refusals (card held by another user, 15-card limit, association invalid, ambiguous) | new folder `src/Datasec.Suite.Panel/CardSignIn/` (renderers in the hub frame; NOT `Hub/**`, which is PH X455's) | new `tests/Datasec.Suite.Panel.CardSignIn.Tests/` or cells in `tests/Datasec.Suite.Panel.Tests/` new files: each page at three profiles, encoding, no value in text, 480x272 fit | S-M | PH X455's frame API as landed (read only) |
| **F1-F Host wiring (last)** | Compose it: an `ICardIdentityService` over `CsaStore` + codec + Graph app token; one actor per printer; the 1.9 trigger sink to the actor; `PromptRequired` starts the phone link (M577) or the panel page (OXPd 2) with `Begin(upn)`; the completion checks oid == card user; `RegistrationRequired` starts the same sign-in with no hint, then `EnrolCardAsync` and H4; second tap and switch through `EndUserSession`; the prompt shows the badge methods by site setting; every switch OFF by default | new `src/Datasec.Suite.Server/Oxpd1/Card*.cs`; SHARED: `ServerHost.cs`, Server csproj + lock, `Oxpd1/PhoneLinkRoutes.cs:111`, `Oxpd1/PanelPhoneSignIn.cs`, `Oxpd1/PanelSignIn.cs:100`, `Oxpd1/AgentHandlers.cs` (pre-prompt), Server README | `tests/Datasec.Suite.Server.Tests/` new `PanelCardSignInCellTests.cs` through `CompositionRig`: OFF serves main's endpoints; known card starts the phone link with the hint (captured authorize URL holds `login_hint`); completion with another user's oid refused and audited; unknown card enrols once and shows H4 done; held-by-another refused; second tap signs out; a stale or superseded tap does nothing | L | F1-A..E landed; B3057 B, C, D and PH X455 landed (shared files) |

**OXPd 2 card path (flow 1 on newer printers):** not a lane by default. It is the sink of `Oxpd2CallbackHandler` to the
same actor plus F5's (`02:69`) signed-manifest reader ids, and it has no printer to prove on (Q1).

### Flow 2 lanes

| Lane | Goal | Owns | Tests | Size | Depends on |
|---|---|---|---|---|---|
| **F2-A BLE badge reads** | Golden cells for the badge id as the two BLE readers type it (0x80 + 16 bytes, A12:74), through `LegacyRfideas`/`Keyboard` and `LegacyElatec`, proving the result passes the card rule; a refusal cell for an over-long or upper-case read | `src/Datasec.Suite.Cards/` (only if a routine needs a fix), `tests/Datasec.Suite.Cards.Tests/` new `BleBadgeTests.cs` | synthetic reports first; captured reports from the lab RDR-30581BKU after the device run | S | a captured read from Kam's session to turn synthetic into golden |
| **F2-B Digital badge in the flow** | Site switches for which methods the prompt offers (badge, digital badge, Microsoft); the registration wording for a phone badge; a confirm-before-switch rule (a BLE read that would sign out ANOTHER signed-in user asks on the panel first, the BLEFAR risk, `D1:177`) | part of F1-F's new `Server/Oxpd1/Card*.cs` files plus new strings in `src/Datasec.Suite.Panel/CardSignIn/` (F1-E's folder) | cells in F1-F's and F1-E's new test files | S | F1-E, F1-F |
| **F2-C Our own phone app (conditional)** | Only if Kam wants OUR app now (Q6): a phone app that signs in with Microsoft (MSAL with the Authenticator broker) and emits the badge over BLE to the two readers as the shipped app does | a NEW repository, not `datasecau/OXPd_2` (no directory of this tree) | its own | L | Kam: Apple and Google developer accounts, an Entra registration for the app, store or MDM distribution (section 5) |

Totals: flow 1, 6 lanes (F1-A to F1-F); flow 2, 3 lanes (F2-A, F2-B, F2-C conditional). Parallel at once: F1-A,
F1-B, F1-C, F1-D, F1-E, F2-A (six directories, no overlap with each other or with B3057 A-D and PH X455). F1-F and F2-B
follow.

## 5. What needs Kam or the device (each with a recommended default)

1. **A card reader on the M577 and test credentials** (OXPD2-64, the three readers of C-191; the RDR-30581BKU for BLE)
   plus one test card and his phone with the HP Secure Authentication app's Bluetooth on. Default: plugged in for his
   next session (Sun 13 Dec 1pm is booked for Universal Print, C-395); the card part runs once F1-C and F1-D land.
2. **The card key (OQ-8)**: Workpath-compatible blobs need the fielded key (A1:189, A1:544 "one 256-bit AES/HMAC key
   hardcoded"). Default: Kam places it in the host's secret store by a one-off verb through a secure channel; the build
   and its cells use a test key; nothing from the library is copied into the repository (CLAUDE.md, Source_Documents
   rule).
3. **Printer runs on the M577**: registering the action agent, the Security client and the owned reader (F1-D), then
   tap, second tap, switch and registration. Default: Kam present, each device write with its undo line, as for the
   panel key (C-334).
4. **Lab tenant schema**: the attribute set `HPAuthenticationSuite` with `cardId` (the store checks, never creates,
   `Identity/README.md:56`). Default: Kam (or a role he grants) creates it exactly as Workpath's guide names it.
5. **Entra app registration change (test registration only)**: Graph permission to read and write custom security
   attributes for the server's app identity, admin consent. Default: on the test registration "OXPd Test Server" only;
   no customer registration touched.
6. **HP-facing**: none for OXPd 1.x. For OXPd 2 an owned-reader id set in HP's signed manifest (F5, `02:69`). Default: not now.
7. **Azure spend**: none (no new resource).
8. **The phone app for flow 2**: existing app unchanged (default) or ours (F2-C: Apple/Google developer accounts,
   Intune/MDM, an Entra registration). Default: existing app.
9. **Conditional Access / methods on the lab tenant** so the shortcut really lands on MFA (security defaults stay on,
   C-367): which method the test user uses decides whether a password page still shows. Default: test with the
   Authenticator number match as configured; record what shows.

## 6. Questions (one per line, each with a default)

Q1 Build flow 1 on the M577 first (OXPd 1.9 Action way, C-375) and leave the OXPd 2 card path for when an OXPd 2 printer exists? Default: yes.
Q2 On the M577, after a known card tap, is the MFA step the phone (the printer shows the QR, the phone opens Microsoft with the user's email filled in, the printer matches the number)? Default: yes (C-337, C-361).
Q3 An unknown card on the M577 registers through the same phone sign-in, then the card is linked to whoever signed in, with a "Link this badge to <name>?" confirm on the panel? Default: yes, as Workpath binds to the signed-in user (A1:136).
Q4 Keep `prompt=login` on the card shortcut (every tap is a fresh Microsoft check) rather than reuse a recent sign-in? Default: keep (security; V03 notes the habituation cost).
Q5 Reuse Workpath's card format and key so cards and phone badges enrolled on Workpath printers work on OXPd printers and the reverse? Default: yes (C-28 "Full sharing"), key via the secret store.
Q6 Flow 2 "our smartphone app": the existing HP Secure Authentication app unchanged for now? Default: yes; our own app only with the phone-drive work (separate feasibility note).
Q7 Self-registration on by default at a site, with a site switch to turn it off? Default: on (Workpath parity, C-16).
Q8 A second tap of the same card or badge signs out (F3)? Default: yes.
Q9 A BLE read that would sign out a DIFFERENT signed-in user asks on the panel first? Default: yes (BLE range risk, D1:177).
Q10 Pull-print release at the tap (F17, before MFA) comes after the card tap lands, as a follow-on to B3057C? Default: yes (B3057C OUT: "card-tap sign-in not built, so no Pull at a tap").
Q11 Keep "tap with no sign-in" (stored refresh token, No-MFA) parked as C-282 ruled? Default: yes, parked.

## 7. PRIOR WORK (what existed before, and why)

- **Design and plan.** The card paths were the design's first slice from 2026-11-18 (`03` Phase 1: WP1.3 decoders,
  WP1.4 state machine + identity; Phase 3 WP3.3 enrolment). BLE was always "same as card (reader is USB HID)" (F11)
  and the phone apps were kept unchanged (P12, C-27). Card interop with Workpath ruled "Full sharing" (C-28); the six
  readers (C-23); the three lab readers named for the initial build (C-191).
- **Built as libraries, never wired:** the cards library (decoders; BACKLOG 41), the CSA store (BACKLOG 72), the
  sign-in actor (WP1.4 card paths, `SignIn/README.md:3`), the OXPd 1.x accessories slices (PRs 80, 113, 120; BACKLOG
  207, 255, 265), the OXPd 2 callback handler with the hidRead guard, the hub pages H1, H2, H4 with badge and digital
  badge texts. Why unwired: the host first carried the Microsoft sign-in (C-325: opening an app signs in, "same happens
  when you tap on with your card"), then the M577 could not draw Microsoft's page (C-321, C-337), so the phone sign-in
  by link (flow 3) was built: PRs 242-244, 274, 276, 277, 283, 286, 292 (number match C-361, Cancel greyed C-389).
- **Why the tap goes the 1.9 way:** C-375 (2026-12-09): only the Action service; the owned-reader slices stay on main
  unwired (`02:1539-1541`, owed item 451). The Action route (PR 279), the Security core (PR 280) and their hardening (PRs 287,
  288, 290, 295, 302) landed with no handler; BACKLOG 480/481 wait for the first handler.
- **Earlier lane plan:** the 1.9 focus read of 2026-12-09 planned "L7 Card tap sign-in wiring (WC-1)", size L, a
  stretch to Wed 23 Dec, rebasing on ServerHost after L1 (`0_Brain/reference/2026-12-09_oxpd-19-focus/PLAN-READ.md:108,118`).
  This document splits L7 into F1-A..F by directory.
- **Security notes that bind these lanes:** V01 (phished phone link and blind pick; now a 2-digit match, C-361),
  V03 (lookalike host / QR sticker), V05 (kiosk residue), V10 (shared pending table), V12 (static panel key)
  (`0_Brain/reference/2026-12-09_oxpd-attack-vectors-browser-auth/VECTORS.md`). A card tap that starts a phone sign-in
  must not widen V10: its starts need their own pending budget (F1-F).

## 8. How this was read

- Read whole: the commission; Kam's 17:25 words; `CLARIFICATIONS.md` entries C-23 to C-29, C-60 (heading), C-143
  (heading), C-191 (reader lines), C-282, C-325, C-337, C-340, C-360, C-375, C-378, C-380 and the one-line heads of C-325
  to C-395. NOT read whole: the rest of `CLARIFICATIONS.md` (923,534 bytes, 4,486 lines); it was searched
  case-insensitively, per entry, for bluetooth, badge, proximity, nfc, enrol, unknown/known card, card tap, phone, qr,
  login_hint (positive control: `bluetooth` 1 hit at :2516; `card` 384 hits).
- `02_architecture.md` sections 3.2, 5.5, 5.5.1, 5.5.2, 12 whole; `03` Phases 1-3 work-package tables and Q3/Q8 rows;
  BLE lines by `grep -i` for `bluetooth` and the word `BLE`: in `03` the hits read were lines 181, 467, 472; in `02` lines 46, 75, 190, 805.
- Analysis reports A1, A6, A12, D1, C2: the BLE/badge lines only (grep `-i -w ble|bluetooth|badge`).
- `BACKLOG.md` (1,389,007 bytes): open items naming card, sign-in, enrol, badge, action; items 451, 455 read.
- Code: `git show 894acec6:<path>` of the files cited; `git grep -n -i` for each type name, positive control the
  defining file each time.
- The B3057 kits: owned and STOP lists only (A:17, B:18-28, C:27-28, D:25,33, D check receipt K15a).
- Web: section 1's Microsoft page, via this analysis's web reader (its URLs in the companion feasibility note).

ANALYSIS B3063: DONE
