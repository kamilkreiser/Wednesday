# B3080: the native phone app for OXPd sign-in flow 2: architecture note (drafter B3080, Fri 2026-12-11)

Written by drafter B3080 (re-commission, Tuesday s559) for Tuesday. Design only: nothing installed, no account or registration made, nothing written in the OXPd_2 folder. Every fact below carries how it was read. Clocks are `date` output.

- Main read: `gh api -X GET repos/datasecau/OXPd_2/commits/main` after `date` = Fri 11 Dec 2026 19:55:58 AEDT: `49ed8c934ea5d5fbfaf7dcc4f2cdd104847a8445` ("Panel: Universal Print releases a user's held jobs at sign-in (#309)"), tree 1249 blob files (recursive tree GET, and the tarball unpacked to 1249 files). Open PRs 0.
- Product owner's words served (quoted in the commission, not re-read on the board by this drafter): card `datasec-oxpd-phone-app-native-hold-1211`, choice b, "Start the native app now"; 17:49 "please build the second phone app (our oxpd path) proximity works. It has multiple levels. NFC is absolute, authentication is not bad alternative. Admin chooses whether to enforce one or the other."; 17:25 (read whole by this drafter in `0_Brain/reference/2026-12-11_kam-oxpd-three-flows/kam_1725_verbatim.txt`): flow 2 = "our smartphone app, to register a BLE card and register this card with Microsoft authentication, same way as WorkPath does it ... That app uses the BLE flow to identify the user", and "We should follow iOS and smartphone design UX best practice".
- Everything marked **(Tuesday's reading)** or **default** is the coordinator's or this drafter's, his to correct.

## 1. Platform: native SwiftUI (iOS) and Kotlin with Jetpack Compose (Android). Default: (a).

| | (a) Native per platform (DEFAULT) | (b) One .NET MAUI code base | (c) Flutter or React Native |
|---|---|---|---|
| NFC to the reader (the "absolute" level) | Direct: iOS `CoreNFC` card session under Apple's NFC & SE Platform entitlement; Android host-based card emulation (`HostApduService`) | Still platform code per side (bindings) | Still platform code per side (plugins) |
| BLE to the reader | `CoreBluetooth` / Android BLE APIs directly | Bindings | Plugins (the shipped HP app is Flutter, `B3063_FLOWS-1-2-GAP-AND-LANES.md:48`) |
| Microsoft sign-in with the Authenticator broker and Intune | MSAL for iOS and MSAL for Android, first-party | MSAL.NET supports both | Community wrappers |
| "iOS and smartphone design UX best practice" | Native controls, Dynamic Type, VoiceOver, system type, by default | Near-native | Custom-drawn (Flutter) or bridged |
| Shares code with the server (C#) | No | Yes: the badge id rule, the proximity table | No |
| This Mac today | iOS core: YES, by Swift 6.4.2 command-line tools (measured, section 7); Android: NO | NO (no MAUI workload, no Xcode, no Android SDK) | NO |

Reasons for (a): the two levels the product owner named (NFC and phone authentication) and the BLE flow of his 17:25 message are each platform-specific radio and credential work, so a shared layer saves little; the first-party MSAL libraries carry the broker and Intune app-protection support a managed fleet expects; and his UX instruction is met most cheaply by native controls. Cost of (a): two code bases, and the server's rules mirrored twice (the scaffold kit pins them with cells against the server's own values). (b) is the real alternative because the team writes C#; it is NOT measured here and needs an installed workload this Mac lacks.

## 2. Where the code lives: a new top-level folder `apps/` of `datasecau/OXPd_2` (default), `apps/ios/` and later `apps/android/`

Checked against the repository's rules (`build/repo_rules.py` at main 49ed8c93, read whole for R1-R8) and the project `CLAUDE.md`:
- R2 judges project and lock files under `src/` or at the root only (`repo_rules.py:382-384`): a Swift `Package.swift` or a Gradle file under `apps/` is outside it.
- **R5 refuses any tracked `.jar`** (`repo_rules.py:109`): the Gradle wrapper's `gradle/wrapper/gradle-wrapper.jar` cannot be committed, so the Android half needs a pinned Gradle outside the repository or an R5 ruling (FOR TUESDAY, report item T4).
- **R7 refuses any tracked file holding a NUL byte** (`repo_rules.py` R7, `R7_LISTED = ()`): every PNG holds NUL bytes, so the iOS app icon (a 1024-pixel PNG in an asset catalogue) cannot be committed as things stand; Android adaptive icons can be vector XML. The scaffold kit commits no image (report item T5).
- R5 refuses `.keystore`, `.jks`, `.p12`, `.pem`, `.key` and the root `.gitignore` ignores `*keystore*`: signing keys never enter the repository (correct; they live with the product owner's accounts).
- The root `.gitignore` (read whole, 29 lines) does not ignore Swift's `.build/` or Xcode's `xcuserdata/`: the kit adds `apps/ios/DatasecBadge/.gitignore` and builds with `--scratch-path` OUTSIDE the clone.
- The CI workflow (`.github/workflows/ci.yml`, read) runs dotnet on linux and windows, a secret scan and the rules job: nothing builds Swift or Kotlin. A macOS job is a workflow change (R3, R4, R6 apply) and costs macOS runner minutes: NOT in the first kit (report item T3).
- Code scanning default setup reads `{"state":"configured","languages":["actions","csharp","python"]}` (`gh api -X GET repos/datasecau/OXPd_2/code-scanning/default-setup`); whether it adds Swift or Kotlin by itself once such files land, and on what runner, is UNMEASURED (report item T2). The organisation ruleset wants CodeQL results before a merge (project `CLAUDE.md:54-56`).
- The tree has no `apps/`, `mobile/`, `phone/` or `client/` folder and 0 `.swift`, `.kt`, `.kts`, `.gradle` or `.pbxproj` files (grep over the recursive tree list of 1249 paths; control `src/`+`tests/` = 1127).
- Analysis B3063 (`2026-12-11_B3063_FLOWS-1-2-GAP-AND-LANES.md:154`) proposed a NEW repository instead. Trade: a new repository needs its own deploy key, ruleset and CI (product owner or Tuesday actions) but escapes R5/R7 and the C#-only CodeQL set; inside `OXPd_2` the app sits beside the server whose rules it mirrors and is covered by the existing secret scan and rules job at once. Default (inside, `apps/`) per this commission; the choice is Tuesday's (report Q-A1).

## 3. How the app talks to the server half

What LANDED (PR 307, read at main 49ed8c93): `src/Datasec.Suite.SignIn/PhoneBadge/` - `PhoneBadgePolicy` with key `Suite:PhoneBadge:Proximity`, values exactly `off` (also null or empty; the default), `nfc`, `nfc-or-phone`, anything else refused (`PhoneBadgePolicy.cs:13,16,32-47`); `PhoneProximityRule { Off, NfcOnly, NfcOrPhoneApproval }`, `PhoneProximityEvidence { NfcRead, BleRead, PhoneApproval }`, `PhoneBadgeOutcome { Enrolled, Disabled, NotVerified, LimitReached, HeldByAnother, Failed, TimedOut }` (`PhoneBadgeContracts.cs`); `PhoneBadgeRegistry.RegisterAsync(token)` verifies the token through the `IPhoneTokenVerifier` SEAM, draws a 16-byte id rendered as 32 lower-case hex, enrols it through the `IPhoneBadgeStore` SEAM. `BleRead` is allowed under NO rule (B3065 Q2 default).

What is NOT built (the wiring lane, B3065 drafter report Q4/Q5, still unbuilt at main 49ed8c93: `/usr/bin/grep -r -l -i PhoneBadge` over `src/` and `tests/` of the tarball names only the three `PhoneBadge/*.cs` files, the SignIn `README.md` and the two `PhoneBadge*Tests.cs` files; the Server csproj references no SignIn library per B3065 WHY):
1. **R-REG** `POST` a registration with the Microsoft access token (bearer), answered with the outcome and, on `Enrolled`, the badge id. Route path and JSON shape: the wiring lane's (proposed name only: `/api/phone-badge/registrations`).
2. **R-POL** a read of the site's proximity rule so the app shows only what the administrator allows. In NO lane yet (new; report Q-A3).
3. **R-APP** the phone-approval level's own exchange (the printer asks, the phone approves). In NO lane yet; the existing QR phone link (`src/Datasec.Suite.Server/Oxpd1/PhoneLinkRoutes.cs`) is the web flow 3, not this.
4. The real token check (audience = the server's API registration) replaces the seam, on a test registration only (B3065 Q5).
5. How the app finds the customer's server: managed app configuration (Intune / MDM), a QR enrolment, or typed. Open (report Q-A4).

The scaffold kit codes the app against a `BadgeServerClient` interface with a FAKE; the HTTP client is a later kit after R-REG and R-POL exist.

## 4. The levels and the administrator's enforce setting

The server's three rules are the administrator's setting; the app mirrors them and the server stays authoritative (a phone can lie):

| Administrator's rule (`Suite:PhoneBadge:Proximity`) | NFC read | BLE read | Phone approval |
|---|---|---|---|
| `off` (default) | no | no | no |
| `nfc` ("NFC is absolute") | yes | no | no |
| `nfc-or-phone` ("authentication is not bad alternative") | yes | no | yes |

- **The BLE tension (FOR TUESDAY, report T1):** his 17:25 flow 2 is "That app uses the BLE flow to identify the user", the shipped HP app writes "0x80, then the 16 bytes" of the badge id to the reader over BLE (B3063:48, from A12:74), yet the landed server refuses `BleRead` under every rule (B3065 Q2 default, "until he rules"). Until he rules, the app's BLE path cannot sign anyone in. Options: (a) BLE counts with NFC under `nfc`; (b) a fourth rule value `nfc-or-ble-or-phone`; (c) BLE refused (today).
- **What "NFC" means on a phone (report Q-A2):** (N-a) the phone EMULATES a card to the printer's reader. Android: host-based card emulation, "any Android application" (developer.android.com, `/develop/connectivity/nfc/hce`, read by this drafter's web reader). iPhone: only under Apple's NFC & SE Platform entitlement, "iOS 18.1 or later in Australia, Brazil, Canada, Japan, New Zealand, the United Kingdom, and the United States", with "a binding agreement" that "includes commercial terms and any applicable fees" (developer.apple.com `/support/nfc-se-platform/`, read; the fee amount is not stated there); whether the printer's reader (RF IDeas RDR-30581BKU, C-191) reads an emulated card is UNMEASURED. (N-b) the phone READS a tag fixed to the printer as proof of presence and approves over the network: needs a tag per printer and route R-APP; no card-emulation agreement. The scaffold models the level, not the radio.
- A server cannot tell an NFC read from a BLE read when both arrive as typed keys from the reader (B3065 Q3, B3063 row 2.6): the evidence kind must come from the reader the site names or from the app (open, wiring lane).

## 5. What needs the product owner's accounts, and exactly when the build blocks on each

| Account / item | Blocks | Does NOT block |
|---|---|---|
| **Xcode on this Mac** (free; Mac App Store, signed in with an Apple ID; an install, so not done here) | Any iOS simulator run, an Xcode app target, MSAL for iOS, `CoreNFC` / `CoreBluetooth` code compiled for iOS (kit B3080A's NOT RUN list) | Kit B3080A: the Swift package core and screens build and test on macOS with the command-line tools present |
| **Apple Developer Program, organisation** (Datasec; needs a D-U-N-S number) | Installing on any iPhone with the NFC capability and distributing (TestFlight, App Store, Apple Business Manager custom app); the NFC & SE Platform entitlement request (organisation enrolment required); push | Simulator work after Xcode; kit B3080A |
| **NFC & SE Platform entitlement + Apple agreement** (only for reading N-a on iPhone) | Card emulation on iPhone | Android HCE; reading N-b |
| **Google Play Console** (Datasec) | Play distribution (internal testing track and later) | Emulator and USB-debug installs |
| **Android toolchain on this Mac** (JDK, Android SDK, Gradle or Android Studio; installs, not done here) | Every Android build (kit B3080B not drafted, section 7) | iOS work |
| **Entra app registration for the app** (public client; redirect URIs `msauth.<bundle id>://auth` for iOS and the signing-certificate hash for Android) | Any real Microsoft sign-in from the app; the server's real audience check | Everything behind the fake sign-in |
| **Test phones** (one iPhone, one Android, B3063 feasibility item 3) and a BLE-capable reader on a lab printer | Any radio test | Unit work |

The agent-controllable grant: a TEST Entra registration in the emulated client environment might be creatable by an agent identity there; this drafter did not read the grants register and does not assume it. **Needs Tuesday's check** (report T6).

## 6. Screens (iOS first), from the approved phone design

Source: `2026-12-08_B2823_redesign/DESIGN.md` (the product owner's 19:51 instruction: "model the design after the microsoft authenticator look and feel. Centre what needs centred. Space things more"). Carried over: palette `#0D293C` ink, `#475569` secondary, `#0075AD` accent, `#F1F5F9` panel, `#B42318` alert, white; centred column at most 480 wide, 24 side padding; one primary action per screen, full width, 52 high, radius 10; eyebrow "Datasec printer sign-in"; no Microsoft logo or product name but the "Sign in with Microsoft" button text the approved web page uses. Contrast re-computed by this drafter (python, WCAG 2.x): 15.00, 7.58, 5.06, 13.70, 6.57 = the design's table. App screens: set up (sign in), working, ready (per level), switched off, refused (per outcome), failed. Native additions: system type (Dynamic Type), VoiceOver labels, 44-point minimum targets. Dark mode: the approved palette is light only (report Q-A5).

## 7. This Mac's tools (read only, Fri 11 Dec 2026 19:56:24 AEDT)

- `xcodebuild -version`: "xcode-select: error: tool 'xcodebuild' requires Xcode, but active developer directory '/Library/Developer/CommandLineTools' is a command line tools instance". `xcrun simctl list runtimes`: "unable to find utility "simctl"". Spotlight for `com.apple.dt.Xcode`: none. **No Xcode, no simulator.**
- `swift --version`: Apple Swift version 6.4.2, target arm64-apple-macosx27.2.0; SDKs MacOSX27.2 present; `Testing.framework` present in the tools; `SwiftUI`, `CoreBluetooth`, `AuthenticationServices` in the macOS SDK; NO `CoreNFC` (iOS only).
- Probe (scratch only, a throw-away package): SwiftUI view + Swift Testing build and pass on macOS; `ImageRenderer` renders a 390x844 view inside `swift test`; a planted failing cell gives rc 1 and "failed". **Measured flake:** without an explicit plugin path, 2 of 6 builds failed with "external macro implementation type 'TestingMacros...' could not be found ... plugin for module 'TestingMacros' not found"; with `-Xswiftc -plugin-path -Xswiftc /Library/Developer/CommandLineTools/usr/lib/swift/host/plugins/testing`, 6 of 6 built (4 cold, 2 incremental). The kit uses the explicit path.
- Android: `gradle`, `kotlinc`, `sdkmanager`, `adb`, `emulator` not found; `ANDROID_HOME` unset; `~/Library/Android/sdk` absent; `/usr/libexec/java_home`: "Unable to locate a Java Runtime"; Spotlight for Android Studio: none. **No Android toolchain at all.**

## 8. Kits

- **B3080A / X482** (drafted): the iOS app's Swift package: proximity model, registration outcomes, badge id rule, flow model, screen copy and SwiftUI screens, a fake server and fake sign-in, 18 tests / 48 cases, on this Mac with no account.
- **B3080B / X483** (NOT drafted): Android. Missing: a JDK, the Android SDK, Gradle (and R5 for its wrapper jar).
- Later, in order: the iOS app target (needs Xcode), the HTTP client (needs R-REG/R-POL), MSAL (needs the Entra registration), BLE and NFC transports (need Apple membership, test phones and a reader).
