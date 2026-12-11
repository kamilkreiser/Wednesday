# VERDICT X482 Reader B (security and product), commission B3098, G1 round 1

Reader B, model Opus. Started `date` Fri 11 Dec 2026 22:27:52 AEDT; written after `date` 22:30:01 AEDT. Read only. The only file written is this one. The branch files were fetched by `gh api -X GET .../contents/<f>?ref=82f82f3f` into my scratchpad `/private/tmp/claude-501/s/973913537823/scratchpad/b3098b/src/` and read there. No build or test was run. No `4_Credentials/` or `3_Access_Keys/` file was opened. Line numbers below are file:line at 82f82f3f.

## Subject, re-read by GET (22:27:58, GH_CONFIG_DIR = OXPd_2's)
- main `4d170877da41d66be265dd9cec59d6dc1908be72`. Branch ref `heads/b3080a/x482-oxpd-native-app-scaffold` = `82f82f3f8a5f700b62aff67c641912996c82c2be`.
- compare main...82f82f3f: ahead 1, behind 0, merge base 4d170877, 16 files, all `added`:
  `apps/README.md` +4, `apps/ios/DatasecBadge/.gitignore` +5, `Package.swift` +17, `README.md` +52, `Sources/BadgeCore/BadgeFlowModel.swift` +54, `BadgeRegistration.swift` +75, `BadgeSeams.swift` +32, `ProximityRule.swift` +60, `ScreenCopy.swift` +78, `Sources/BadgeFakes/Fakes.swift` +69, `Sources/BadgeScreens/BadgeScreens.swift` +80, `Palette.swift` +44, `Tests/BadgeTests/BadgeFlowTests.swift` +98, `BadgeRegistrationTests.swift` +44, `ProximityRuleTests.swift` +51, `ScreenTests.swift` +59. This is the kit's 16 OWNED paths exactly (kit:37). Nothing is outside `apps/`.
- Check-runs on 82f82f3f: rules, linux, secret-scan and windows each `completed success`.

## 1. Proximity levels (against the server, the kit and the BLE card)
- **Server at main 4d170877** (`src/Datasec.Suite.SignIn/PhoneBadge/PhoneBadgePolicy.cs`, GET): `:32` `IsNullOrEmpty || "off"` -> Off. `:37` `nfc` -> NfcOnly. `:42` `nfc-or-phone` -> NfcOrPhoneApproval. `:47` any other value throws. `:63` the comparison is Ordinal. `:55-60` Allows: NfcOnly takes NfcRead only, NfcOrPhoneApproval takes NfcRead or PhoneApproval, and `_ => false` covers Off, BleRead under every rule and undefined values. X485 (`nfc-or-phone-or-ble`) has NOT landed on main, as the kit says (kit:8).
- **Card** `datasec-oxpd-phone-app-ble-proximity-1211` (`decision_queue.sh show`): status ruled, `choice='b'` "Add BLE as a third admin level", detail "weaker than a tap because BLE reaches beyond the printer", ruled_ts 2026-12-11T20:41:34. The app makes BLE the weakest level, which matches the card.
- **App** `ProximityRule.swift`:
  - `:17-19`: nil -> `.off`.
  - `:20-22`: empty or the bytes `off` -> `.off`.
  - `:24-32`: `nfc`, `nfc-or-phone` and `nfc-or-phone-or-ble`, each by `utf8.elementsEqual`.
  - `:33`: anything else -> nil.
  - The comparison has no trim and no case folding. Case, white space, a near name such as `nfc-or-ble-or-phone`, a NUL byte, a non-ASCII look-alike or an over-long value can only reach `:33`, which returns nil.
  - A missing or empty value gives `.off`, which allows nothing. It never gives an allowing rule.
- **`allows` (`:38-48`)** is true only for the six pairs in SPEC 2. `default: return false` covers every other pair, including all of `.off`, and `.bleRead` is allowed only under `.nfcOrPhoneOrBle`.
- `ProximityRule` has no `Comparable` and no raw value. Nothing ranks levels by case order, so no input can make a weaker level pass as a stronger one.
- `NA04` (`ProximityRuleTests.swift:24-50`) pins the whole 4x3 table, asserts `.off` allows nothing and asserts that only `.nfcOrPhoneOrBle` allows `.bleRead`. `:44-49` checks that the levels nest from strongest to weakest.
- **The flow does not enforce.** `BadgeFlowModel.start` never calls `allows`. The rule only picks the screen and stops the flow at `.off` (`BadgeFlowModel.swift:38-42`), before the token is sent to `registerBadge`. The doc comment at `ProximityRule.swift:1-2` says the server decides.
- **No path found that treats a weaker level as a stronger one, and no default-allow.**

## 2. Secrets and identifiers
- No print, NSLog, os_log, Logger, `dump` or debugPrint appears in any of the 16 files (grep, 0 hits).
- **`AccessToken`** (`BadgeSeams.swift:9-15`): `description` and `debugDescription` are both `[token]`.
- **`BadgeRegistration`** (`BadgeRegistration.swift:68-74`): `description` and `debugDescription` are the outcome's case name only.
- **`BadgeFlowState`** (`BadgeFlowModel.swift:4-11`) holds no id and no token.
- **Screen copy** (`ScreenCopy.swift`) holds no id and no token, and every text is a literal.
- **Registration ids:** `BadgeRegistration` has a private init (`:51`), so a registration can only be built through `make` (`:58-66`). `make` keeps an id only for `.enrolled` with a valid 32-character lower-case hex id. So a server client cannot hand the keeper an id the rule refuses.
- **Tests:** the tests use only the kit's synthetic values, `a0a1a2a3a4a5a6a7a8a9aaabacadaeaf` and `synthetic-token-value-0001` (`BadgeFlowTests.swift:5-6`, `BadgeRegistrationTests.swift:4`). The token is never a test argument, so it never appears in Swift Testing's per-case argument lines.
- **Lane logs** (`.tools/b3080a-x482/logs/*.log`):
  - The only 32-character hex string in them is the synthetic id (19 lines).
  - No JWT-shaped `eyJ...` string appears in `logs/` or `scratch/`.
- **Hosted:** the secret-scan job ran on this head and returned success.

## 3. Seams
- **Targets in `Package.swift`:**
  - `:7-10`: the products are `BadgeCore` and `BadgeScreens` only.
  - `:12`: `BadgeCore` has no dependency.
  - `:13`: `BadgeScreens` depends on `BadgeCore` only.
  - `:14`: `BadgeFakes` depends on `BadgeCore` and is not a product.
  - `:15`: `BadgeTests` is the only target that depends on `BadgeFakes`.
- **Imports in the production sources:**
  - `BadgeScreens.swift:1-2`: `BadgeCore` and `SwiftUI`.
  - `Palette.swift:1`: `SwiftUI`.
  - `BadgeFlowModel.swift:1`: `Observation`.
  - No production source imports `BadgeFakes`.
- **The fakes:** all live in `Sources/BadgeFakes/Fakes.swift`. Its `tokensSeen` array (`:29`) exists only in that test-only target.

## 4. Palette and copy
| Name | App `Palette.swift` | DESIGN.md section 1 (`2026-12-08_B2823_redesign/DESIGN.md:14-24`) |
|---|---|---|
| ink | `:22` 0D293C | #0D293C headings/body, 15.00 on white |
| secondary | `:23` 475569 | #475569 secondary/eyebrow, 7.58 |
| accent | `:24` 0075AD | #0075AD button fill / outline, 5.06 |
| panel | `:25` F1F5F9 | #F1F5F9 note panel, 13.70 |
| alert | `:26` B42318 | #B42318 red mark, 6.57 |
| white | `:27` FFFFFF | #FFFFFF |

- **Colours:** all six are equal to the design table. NA16 (`ScreenTests.swift:34-45`) pins the five ratios. The design's tint #E5F3FA is not used, so no 4.47 pair exists.
- **Fonts:** only system text styles are used (`BadgeScreens.swift:21,29,34,47`: `.subheadline`, `.title2`, `.body`, `.headline`). There is no `.custom` font, no HP font and no web font.
- **Brand text:**
  - There is no other client's brand, no "Authenticator" (NA15 asserts this) and no logo or image file.
  - The one Microsoft product name in the copy is the button "Sign in with Microsoft" (`ScreenCopy.swift:24`). Both the kit (SPEC 6) and DESIGN.md P7 name it.
- **Layout:** the column, padding, button size and radius match DESIGN.md P1-P3 and kit SPEC 9 (`BadgeScreens.swift:49-61`).

## 5. Who decided
- grep over the 16 files for `kam|owner|ruled|decid|approv|chosen|card`: no comment, README line or test name names Kam or the product owner, or quotes a ruling.
- The README says `(chosen)` at `README.md:44,47,51` and "the server decides" at `:13`, without naming anyone. The seat explains the `(chosen)` wording in STATUS line 36: it was a words.py fix in place of the kit's `(ruled)`. That is a wording deviation for Reader A, and it is not a misattribution.
- No product-text attribution needed a `decision_queue.sh show` beside it. The one card my checks rely on is printed in section 1.

## 6. Can the hosted checks reach this change?
`.github/workflows/ci.yml` at 82f82f3f (GET, 260 lines) has no `paths` filter and four jobs:

| Job | Lines | What it runs | Reaches the Swift package? |
|---|---|---|---|
| `linux` | `:24-26`, `:43`, `:49` | ubuntu-latest, `dotnet build`, `dotnet test` | No: it does not compile or test Swift |
| `windows` | `:89-91`, `:108`, `:111` | windows-latest, `dotnet build`, `dotnet test` | No: it does not compile or test Swift |
| `secret-scan` | `:122-160` | gitleaks over the git history and the tree | Yes, as text |
| `rules` | `:239-260` | `python3 -I build/repo_rules.py .` | Yes, as text (STATUS: RULES clean 1278) |

- **No job builds or tests the Swift package.** No `swift`, `xcode` or `macos` word appears in the workflow.
- **So the Swift tests ran only locally, in the seat's lane** (`logs/green2.log`: "Test run with 18 tests in 4 suites passed"). The toolchain was `/usr/bin/swift` 6.4.2 (swiftlang-6.4.2.1.9) under `/Library/Developer/CommandLineTools` (STATUS line 32).
- The kit did not require hosted Swift coverage: kit:39 puts the macOS CI job OUT, and `apps/README.md:4` says "Nothing here is built by CI". So this is not a NO GO. The PR body must say it.

## 7. Seat figures (relayed from STATUS and the lane logs, NOT re-run)
| Gate | Kit's prediction | Relayed result | Source |
|---|---|---|---|
| Step 4 green | 18 tests, 4 suites, 50 cases | 18 / 4 / 50: per-test case counts 3+3+6+8+5+6+3+5+2 = 41, plus 9 single tests = 50 | `green2.log` |
| Selector `--filter ProximityRuleCells` | 4 tests in 1 suite | "4 tests in 1 suite passed" | `selector2.log` |
| Mutants | the sets in kit:49 | each reds exactly its predicted set (list below) | `mut2-*.log` |
| Rules | BASE + 16 | 1278 = 1262 + 16 | STATUS line 30 |

Mutant reds from `mut2-*.log`, each matching kit:49:
- mBleAllowed: NA04
- mUpperHex: NA07, NA08
- mOffIgnored: NA10
- mTokenShown: NA14
- mTrustServerId: NA08
- mTrimParse: NA03
- mBleUnderNfcOrPhone: NA04
- mNewNameDropped: NA02

Stamp correction 5 named five mutants as not re-run after the BLE corrections. The seat ran all five on its own text, both before and after the rebase.

## Findings
- **Blocker:** none.
- **Major:** none.
- **Minor M1 (secrets, reflection):**
  - The redaction covers `description` and `debugDescription` only.
  - `AccessToken.value` (`BadgeSeams.swift:3`) and `BadgeRegistration.badgeId` (`BadgeRegistration.swift:49`) are public stored properties. So `dump(_:)`, `Mirror(reflecting:)` or any reflection-based logger would print the token and the id.
  - No code here does that, and the kit's SPEC asks only for the two descriptions, so this is not a defect at this head.
  - For the wiring lane that adds MSAL and a logger: consider `CustomReflectable` with no children, or a cell over `dump`.
- **Info I1 (seam contract):**
  - `BadgeServerClient.proximityRule()` returns a non-optional `ProximityRule` (`BadgeSeams.swift:25`), while `ProximityRule.parse` returns nil for an unknown value.
  - The future HTTP client must turn nil into a throw, which leads to `.failed`. Mapping it to `.off` would also be safe; mapping it to a level would not be.
  - No doc comment states this. Nothing is unsafe today, because the app enforces nothing (section 1).
- **Info I2 (product, for the product owner):**
  - `.disabled` and `.refused(.disabled)` have no primary action (`ScreenCopy.swift:30-34`, as SPEC 6 says). If the admin later switches badges on, nothing on screen lets the user retry.
  - The `.ready(.nfcOnly)` copy "Hold your phone near the reader" depends on Q-A2. On an iPhone, card emulation needs Apple's NFC & SE entitlement (architecture note line 59), so this copy may promise something an iPhone cannot yet do.
  - The wording is the drafter's, his to correct (kit Q3).
- **Info I3 (named limit carried correctly):** the BLE replay and relay sentence is in `apps/ios/DatasecBadge/README.md:46`, verbatim from kit SPEC 10. The `.ready(.nfcOrPhoneOrBle)` copy (`ScreenCopy.swift:45-50`) tells the user plainly about BLE's longer reach.
- **Info I4 (mirror lag):** the app accepts `nfc-or-phone-or-ble` while the server at main 4d170877 still throws on it (`PhoneBadgePolicy.cs:47`), because X485 has not landed. Nothing here talks to a server, and the README says the server half is a separate change (`README.md:44-45`). The PR body should keep this lag visible.

VERDICT B3098B: GO
