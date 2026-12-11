STARTABLE: YES (kit B3065A, seat X474; LIGHT; disjoint from B3057 A-D and PH X455). Second kit B3065B: NOT drafted (reason in D2).

# B3065 drafter report: OXPd sign-in flow 2, the second phone app (our OXPd path)

Drafter B3065, Fri 2026-12-11, `date` at writing 17:57:40 AEDT. Commission read whole. Main read with
`gh api -X GET repos/datasecau/OXPd_2/commits/main` (project GH_CONFIG_DIR): `111a61569bf4e4625b97947ef26a22d304795754`
(PR 306), the sha the B3057 kits use; open PRs 0. Source read from a `gh api -X GET .../tarball/<sha>` into the drafter's
scratchpad (1229 files). No git verb in any project checkout; nothing written outside the three output files below.

Outputs:
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3065A_SEAT-X474_oxpd-flow2-phone-badge-core.md`
  (17789 B, ASCII, last line `READ-WHOLE-BY-TUESDAY: ____`)
- its `.measured` sidecar (24 claims, 24 measured): `stamp_check.py <kit>` rc 0; in STAMP mode with
  `STAMP_CHECK_REPO` = the drafter's tarball tree at 111a6156: rc 0, read list 66811 B (cap 153600).
- this report.

## BLUF
1. Kam's 17:49 words ask for OUR phone app with proximity levels the ADMIN sets ("NFC is absolute, authentication is
   not bad alternative. Admin chooses whether to enforce one or the other"). Tuesday's reading is named in the kit as
   the coordinator's, his to correct; every open choice is a Question with a default.
2. No phone-app code base that is ours exists anywhere in the project folder. The only phone-app source held is HP Secure
   Authentication (`Source_Documents/2026-11-20_from-product-owner/CypherKey-cypherkey/`, Flutter, the FIRST app, per
   report A12 BLUF 1), a supplied copy the project rule forbids copying into the repository. So the native app is a
   Question (default: hold), as the commission said.
3. Kit B3065A builds the server half's CORE as a pure part of the existing, unwired `Datasec.Suite.SignIn` library:
   the administrator's proximity setting (`off` default / `nfc` / `nfc-or-phone`, BLE refused until ruled) and the
   registration a phone app will call (verify a Microsoft token through a seam, mint a 16-byte badge id as 32 lower-case
   hex that passes the card rule, enrol through a store seam, bounded calls, masks). 23 new cases (BG01-BG11), 4 mutants,
   no csproj, lock or solution change.
4. The HTTP route a phone calls cannot be built disjointly now: the Server csproj references no SignIn library
   (`grep -c -i` 0, control `ProjectReference` 16) and that csproj + lock files are lane A X468's, `ServerHost.cs` is
   lane C X470's. So the route is a later wiring lane (Q4).

## PRIOR WORK (what existed, and why)
- **Phone sign-in by link (flow 3), on main:** `src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs` (state machine; number
  match `ChoiceCount = 3` at `:61`), `PhoneLinkRoutes.cs` (`Begin(null)` at `:111`: no login hint), `PanelPhoneSignIn.cs`
  (entry `/panel/entry/phone` at `:508`). Built because the M577 cannot draw Microsoft's page (C-337) and as a separate
  entry (C-340, PR 223); number match C-361; Cancel greyed C-389. These are PH X455's files: kit B3065A touches none.
- **Card libraries, unwired:** `Datasec.Suite.SignIn` (card actor; `README.md:104-106` "QR and phone sign-in ... are not
  in this library." / "The host does not use this library yet."), `Datasec.Suite.Identity` CSA store
  (`CsaStore.cs:107` `EnrolCardAsync`; phones share the 15 card entries, `Identity/README.md:26`; host does not use it,
  `:7`), Cards decoders, Hub pages with "digital badge" texts (B3063 section 3).
- **Design:** P12 (`02_architecture.md:46`) "HP Secure Authentication phone apps ... KEPT; may be changed (ruled,
  C-27)", "the OXPd design needs no phone-app change"; F11 (`02:75`) BLE badge = reader emits keyboard input, "Same as
  card". C-27 (`CLARIFICATIONS.md:160-164`) "May change". Kam's 17:49 "build the second phone app" is the first word
  asking for OUR app (B3063 Q6 had defaulted to the existing app).
- **Analysis B3063** (today): flow 2 = 3 lanes (F2-A BLE badge reads in Cards, F2-B digital badge in the flow, F2-C our
  own app, conditional). Its line refs were at 894acec6; the ones this kit uses were RE-MEASURED at 111a6156.
- **CLARIFICATIONS searched** (`/usr/bin/grep -c -i`, 4486 lines): `nfc` 0, `proximity` 1 (a reader model, :2514),
  `bluetooth` 1 (:2516, the RF IDeas RDR-30581BKU with BLE module), `phone app` 1, `cypherkey` 2 (:448, :488 "there are
  2 apps called cypherkey"); control `card` many (B3063: 384). No ruling exists on NFC, proximity levels or our own app
  before today's 17:49 words. Read whole: C-26..C-28, C-340, C-361, C-375, C-389..C-395.

## D-decisions (drafter's, for Tuesday to overrule)
- D1 Home: a new subfolder `src/Datasec.Suite.SignIn/PhoneBadge/` + two new test files in the existing
  `tests/Datasec.Suite.SignIn.Tests/`. Reasons: SignIn is unwired, in no live lane, has the card rule and the bounded-call
  and mask conventions, and its guard L02 (`LimitTests.cs:44-62`) already bans network, identity, logging, Cards and Graph
  references and writable statics, which keeps this core honest. A new project would cost slnx, CI and lock edits.
- D2 One kit, not two. The only other disjoint flow-2 lane is B3063 F2-A (Cards: BLE badge golden reads). Held because
  (a) what a reader types for a phone is UNMEASURED (B3063 2.2) and the Cards golden file carries an honesty test
  (`tests/Datasec.Suite.Cards.Tests/GoldenFileHonestyTests.cs`), so synthetic "golden" cases risk a false claim, and
  (b) for OUR app the emitted format is open (Q3). The route lane is not disjoint (BLUF 4). Splitting the core into two
  kits would share one folder and `SR`.
- D3 Cell prefix `BG` (`PB` is taken by `PlaybookStyleTests.cs`, PH-adjacent; `BG` 0 files, control `C` 17).
- D4 Proximity is not judged at registration; `Allows` serves the later sign-in wiring.
- D5 Server-minted random badge id (16 bytes), not the HP app's SHA-256(device id, sub) secret (A12 BLUF 5): no device id
  reaches the server and nothing is derivable from public values. Q8.

## PARTITION (both sides)
B3065A owns `M src/Datasec.Suite.SignIn/README.md`; `A` three files in `src/Datasec.Suite.SignIn/PhoneBadge/` and
`tests/Datasec.Suite.SignIn.Tests/{PhoneBadgePolicyTests,PhoneBadgeRegistryTests}.cs`. Census: kits B3057A, B, C, D and
B3035A (PH X455) name `Suite.SignIn`, `SignIn.Tests` or `PhoneBadge` 0 times each (`/usr/bin/grep -o -i -c`; controls
`PanelSignIn` 1/1/5/2 in A-D, `PhoneLink` 6 in PH). The kit's STOP list copies each lane's owned/STOP paths. The only
overlap risk is B3063's proposed F1-B (`src/Datasec.Suite.SignIn/**`), not commissioned at drafting: if Tuesday launches it,
`src/Datasec.Suite.SignIn/README.md` is shared (kit says STOP q). Heavy: LIGHT (one test project; the whole run queues on
`heavy.py`).

## Chain inputs (rule 4: every input exists at BASE or comes from an earlier step)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, `<briefs>` | Tuesday's stamp; project folder |
| 1 | `<src>` tools, main sha | S6, S2 |
| 2 | Step 1 clone | Step 1 |
| 3 | Step 2 cells, stubs | Step 2 |
| 4 | Step 2 product + cells | Step 2 |
| 5 | Step 4 tree | Step 4 |
| 6-7 | Step 5 commit text, S2 values | Steps 5, S2 |

## Questions for Tuesday (each with a default; Q1-Q7 are also in the kit)
- Q1 Setting default: (a) `off`.
- Q2 BLE read: (a) refused under every rule until Kam rules (he named NFC and authentication only); (b) counts with NFC.
- Q3 NFC vs BLE, both arrive as typed keys: (a) the wiring lane maps by the reader the site names; (b) the app emits one
  id per channel. Undecided here.
- Q4 The route a phone calls + host reading `Suite:PhoneBadge:Proximity`: (a) a later wiring lane after lanes A and C land.
- Q5 Token check: (a) seam now; real audience check in the wiring lane, test registration only (Entra app registration
  change is Kam's, B3063 item 5).
- Q6 Native app (iOS/Android): (a) HOLD; server half + a test client first. Building it needs Kam: Apple and Google
  developer accounts, an Entra registration for the app, distribution (store or MDM), and whether it starts from the HP
  app's source (supplied, not ours to copy) or new.
- Q7 Unpredicted red: (a) STOP q.
- Q8 (report only) Badge id scheme: (a) server-minted random (D5); (b) the HP app's derived secret for Workpath interop
  (C-28 "Full sharing" would point here; then the CSA blob codec, B3063 F1-A, is the store's path).
- Q9 (report only) "Same way as WorkPath": Workpath registers a new badge at the PRINTER on first use (A12 / D1:401-405).
  (a) both paths: the app's server registration (this kit) now, the at-printer first-use registration with flow 1's F1-F;
  (b) at-printer only (then this kit's registry is not needed). Default (a).
- Q10 (report only) Reading of "authentication is not bad alternative": (a) phone approval = the app approves a sign-in
  started at the printer with a number match (the C-361 proof of presence); (b) something else. The enum names
  `PhoneApproval`; the meaning is the wiring lane's.

## NOT MEASURED / UNMEASURED
- Nothing compiled or run by the drafter (no lock held): the 23-case total, the stub red set and the mutant reds are
  PREDICTED. `Convert.ToHexStringLower` existing on .NET 10 is from knowledge, not compiled (the seat's Step 2 compiles
  first; a failure there is the seat's own code to fix).
- Hosted Total, guards, skipped, unit/floor, rules count: Tuesday's S2.
- What any reader types for a phone NFC or BLE credential; whether iOS lets our app emit NFC to these readers; BLE range.
- The SignIn.Tests Total at BASE (counted `[Fact]`+`[InlineData]` lines: 62; column-1 0; Theory rows by MemberData not
  counted).
- `.tools/` liveness of other lanes: only `b3057c-x470` exists at drafting (`ls`); panes not read.

## Outside-the-fences disclosure
- One `find` over the whole project folder by FILE NAME for app markers (`*.swift`, `*.kt`, `*.dart`, `pubspec.yaml`,
  `*.xcodeproj`, `AndroidManifest.xml`, `Info.plist`, `*.gradle`, `Podfile`, `app.json`), pruning `certificates`, `keys`,
  `dotnet`, `.git`, `node_modules`, `3_Access_Keys`, `4_Credentials`. Hits only under `Source_Documents/` (supplied
  copies) and four lane render/gate Swift helpers under `.tools/`. Inside `CypherKey-cypherkey/` the drafter listed the
  folder and read `pubspec.yaml` lines 1-60 and `PROVENANCE.md`'s cypherkey lines; no keystore, key file, `cert/` or
  build file was opened.
- Read: report A12 lines 1-30 and grep hits; `02_architecture.md` lines 46, 74, 75. No Jira, no decision card, no mail,
  no device, no tenant, no network beyond `gh api -X GET` on the project repo.

DRAFT B3065: DONE
