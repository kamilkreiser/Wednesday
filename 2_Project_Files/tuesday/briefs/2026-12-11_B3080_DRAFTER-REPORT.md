STARTABLE: kit B3080A (seat X482) YES, after Tuesday's stamp | kit B3080B (seat X483) NO: NOT drafted, this Mac has no Android toolchain (no JDK, no Android SDK, no Gradle)

# B3080 drafter report: the native phone app for OXPd sign-in flow 2 (re-commission, Fri 2026-12-11)

Files written (only these): `2026-12-11_B3080_NATIVE-APP-ARCHITECTURE.md`, `2026-12-11_B3080A_SEAT-X482_oxpd-native-app-scaffold.md` (+ `.measured`, 47 lines, `stamp_check.py` rc 0 in stamp mode with `STAMP_CHECK_REPO` = the main tarball: READ-LIST 101565 B, cap 153600 B), this report. Drafting window: `date` Fri 11 Dec 2026 19:55:33 AEDT (commission read) to 20:14:16 AEDT (last stamp_check).

## BLUF
1. Recommended platform: native SwiftUI for iPhone, Kotlin/Compose for Android (default), code in a new top-level `apps/` folder of `OXPd_2` (default; analysis B3063 had proposed a new repository: Tuesday's choice, Q-A1).
2. This Mac has NO Xcode and NO simulator, only the command-line tools with Swift 6.4.2. So kit B3080A is a Swift PACKAGE (iOS 17 + macOS 14 targets), not an Xcode app: the levels, outcomes, badge id rule, set-up flow, screen copy and SwiftUI screens, over a fake server and fake sign-in, tested on macOS. A throw-away scratch prototype of its SPEC compiled with warnings-as-errors and passed 18 tests / 48 cases; all six mutants red exactly their predicted cells.
3. Found a toolchain flake and fixed it in the kit: without an explicit Testing plugin path, 2 of 6 builds failed ("plugin for module 'TestingMacros' not found"); with it, 6 of 6 built.
4. The BLE tension is the big product question (T1): the product owner's flow 2 is the BLE flow, but the landed server refuses `BleRead` under every rule until he rules.
5. iPhone NFC card emulation needs Apple's NFC & SE Platform entitlement with a binding agreement and "any applicable fees" (Australia listed). Android card emulation is open to any app.

## Facts re-measured (instrument, control)
- Main `49ed8c934ea5d5fbfaf7dcc4f2cdd104847a8445` (`gh api -X GET .../commits/main` after `date` 19:55:58); open PRs 0; tree 1249 blob paths = tarball 1249 files. PR 309: 15 files (`pulls/309/files`).
- Code scanning default setup: languages `actions, csharp, python` (`gh api -X GET .../code-scanning/default-setup`).
- `heads/b3080` 0 refs (control `heads/b3050a` 1).
- Tools (19:56:24): `xcodebuild` refuses (command-line tools only); `simctl` not found; no Xcode found by Spotlight; Swift 6.4.2; `Testing.framework` and `libTestingMacros.dylib` present; no `gradle`, `kotlinc`, `sdkmanager`, `adb`, `emulator`, no `ANDROID_HOME`, no `~/Library/Android/sdk`, `java_home` "Unable to locate a Java Runtime".
- `repo_rules.py` over a scratch git tree of the tarball: clean 1246 files (`git add -A` on this Mac drops 3 `*KeyStore*` files through the root `.gitignore` line `*keystore*`); plus the 16 prototype files: clean 1262; planted `icon.png` fired R7, planted `.jar` fired R5.
- Partition program (whole-segment match) over 41 fences (X477, X478, X480, X479 from kit B3079A, X481 as kit B3079A names it, PR 309's 15 files, records, root files) and the 16 owned paths: 0 hits; 3 planted paths fired (4 hits), the `Identity.Entra` near miss did not.
- Contrast of the approved palette re-computed (python, WCAG 2.x): 15.00 / 7.58 / 5.06 / 13.70 / 6.57, equal to DESIGN.md's table.
- Vendor pages, read by this drafter's web reader (quotes in the product-owner list below).

## D-lines
- D1 Package, not an Xcode app: the only toolchain here builds packages; every line the seat writes is compiled and run (no `#if os(iOS)`, which would leave code that nothing compiles).
- D2 No red-first under stubs: Swift Testing runs all cells in one process, so trapping stubs end the run. It is replaced by a planted failing cell (runner proof) and six measured mutants.
- D3 `BadgeFlowState` carries no id and no token, so the redaction holds by construction, and NA14 pins the descriptions.
- D4 The app mirrors the server's values exactly (`off`/`nfc`/`nfc-or-phone`, the seven outcome names, 32 lower-case hex) and cells pin them. The server stays authoritative.
- D5 Every Swift run goes through `heavy.py` with an absolute program path, as its header allows. The drafter did NOT run that combination (it holds no lock): a refusal is a STOP q.
- D6 `--total` stays unchanged on the hosted run (CI builds no Swift); `--rules` +16.
- D7 Model row for S5 (Tuesday's to set): `model-routing.md:92` C2 (multi-file build, no auth design decision: fakes only), Sonnet 1st, `claude-sonnet-5-5`. If Tuesday reads the token seam as an auth surface, `:93` C3 is Opus (`claude-opus-5-5`).
- D8 Chain inputs (rule 4): Step 2 needs Step 1's clone and `<lane>/swiftpm`; Step 3 needs Step 2's files; Step 4 needs Steps 2-3; Step 5 needs Step 4's green and S2's rules count; Step 7 needs Step 5 and S2's T and guards. Nothing comes from a later step.

## Q-questions (each with a default)
- Q-A1 Folder: (a) `apps/` in `OXPd_2`; (b) a new repository (B3063 F2-C).
- Q-A2 What "NFC" means on a phone: (a) the phone emulates a card to the reader (Android open; iPhone needs Apple's entitlement and agreement); (b) the phone reads a tag at the printer and approves over the network. Default for now: model the level, decide the radio later.
- Q-A3 Route R-POL (the app reads the site's rule) is in no lane: (a) add it to the wiring lane with R-REG.
- Q-A4 How the app finds the customer's server: (a) managed app configuration through Intune/MDM; (b) a QR enrolment.
- Q-A5 Dark mode: (a) light only, as approved.

## FOR TUESDAY
- T1 BLE: the product owner's 17:25 flow 2 uses BLE; the server refuses `BleRead` under every rule (B3065 Q2 default). A ruling is needed: (a) BLE counts with NFC; (b) a fourth rule value; (c) refused (today).
- T2 Code scanning: whether default setup adds Swift (macOS runner minutes on a private repository) once `.swift` files land is UNMEASURED. The organisation ruleset wants CodeQL results; check before landing X482.
- T3 No CI job builds or tests the Swift package. A macOS job is a workflow change and a cost: later.
- T4 R5 refuses the Gradle wrapper `.jar`: the Android half needs a ruling (pinned Gradle outside the repository, or a listed exception).
- T5 R7 refuses PNGs: the iOS app icon cannot be committed. The fix is a ruling (an `R7_LISTED` entry or an icon kept outside the repository).
- T6 Whether an agent identity may create a TEST Entra app registration in the emulated client environment: not read by this drafter; needs Tuesday's check of the grants.
- T7 Installing Xcode on this Mac (free, Mac App Store, an Apple ID sign-in) unblocks the simulator, the app target and MSAL for iOS. It is an install, so it is the product owner's or Tuesday's to do, never a seat's.

## Things only the product owner can create (cost as read on the vendor's own page by this drafter's web reader, 2026-12-11; else unmeasured)
1. **Apple Developer Program, organisation membership (Datasec)**, https://developer.apple.com/programs/enroll/: "The Apple Developer Program annual fee is 99 USD" (https://developer.apple.com/support/enrollment/). Needs a D-U-N-S Number: "Your organization (excluding government entities) must have a D-U-N-S Number", "free in most jurisdictions".
2. **Google Play Console developer account (Datasec)**, https://support.google.com/googleplay/android-developer/answer/6112435: "There is a US$25 one-time registration fee." Whether an organisation needs D-U-N-S: not stated on that page.
3. **Microsoft Entra app registration for the app** (public client, iOS and Android redirect URIs), https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-register-app: cost not stated on that page (unmeasured).
4. **Apple NFC & SE Platform entitlement and agreement** (only if Q-A2 = a on iPhone), https://developer.apple.com/support/nfc-se-platform/: "iOS 18.1 or later in Australia, Brazil, Canada, Japan, New Zealand, the United Kingdom, and the United States"; the agreement "includes commercial terms and any applicable fees": amount unmeasured.
5. **Test phones** (one iPhone, one Android) and a BLE-capable reader on a lab printer: cost unmeasured.
6. **Xcode sign-in** (an Apple ID on this Mac's App Store): free (Xcode's price not read on a vendor page: unmeasured).

## UNMEASURED
- Anything on an iPhone, an Android phone, a simulator or a reader; whether the RDR-30581BKU reads an emulated card; BLE GATT details of the readers.
- `heavy.py` running `/usr/bin/swift`; the swift run inside heavy's closed proxy (the package has no dependency, so no fetch is expected).
- Whether default setup CodeQL analyses Swift; the hosted T at the seat's BASE (S2).
- Kit B3079B (X481) was not written when drafted: X481's fences come from kit B3079A's partition line.

## Outside the fences (disclosure)
- Wrote only in this session's scratchpad besides the four files above: a toolchain probe package, the prototype, the main tarball, a scratch git tree (`git init`/`add` THERE only), logs.
- Swift runs updated `~/Library/Caches/org.swift.swiftpm/manifests/manifest.db` (the folder itself is dated 19:46, before this drafter's first run at 19:57); the kit passes `--cache-path`, `--config-path` and `--security-path` so the seat writes inside `<lane>`.
- Read-only GitHub API only (commits, pulls, trees, contents, tarball, matching-refs, default-setup). Web: five vendor pages through a web-reader sub-agent. No install, no account, no registration, no post, mail or pane. Nothing written in the OXPd_2 folder.
- Five hook refusals were met and none was worked around: an unquoted `=====` separator, a `cd`, a `$VAR/..` redirect, an `rm -rf $VAR` in scratch and a `git -C $VAR init` in scratch. Each call was re-issued in the allowed form: a quoted separator, absolute literal paths, new folder names instead of deleting.

DRAFT B3080: DONE
