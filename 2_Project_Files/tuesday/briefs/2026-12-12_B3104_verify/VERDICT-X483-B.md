# VERDICT X483 Reader B (security), commission B3104 (shape B3098 -> B3075), G1 round 1

Reader B, model claude-opus-5-5. Window by `date`: Sat 12 Dec 2026 00:10:38 AEDT to 00:12:52 AEDT (last `date` before this file). Read verbs only: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (passed by path, no file opened); lane `.tools/b3088b-x483/` `gate/`, `scratch/`, `logs/` read, plus `git --no-optional-locks status/rev-parse` on the lane clone and `ls` of its test-results XML. No build, no test, nothing written under `!CODING`, no `4_Credentials/` or `3_Access_Keys/` file opened. Branch files fetched by contents API at the head into `/private/tmp/claude-501/s/470312779281/scratchpad/b3104b/src/` (non-ASCII 0 over all of them).

Read whole: commission B3104; B3098; B3075; kit B3088B (stamped, 63 lines, last line `READ-WHOLE-BY-TUESDAY: DONE`); its REBASE-RECEIPT (CHECK B3099: CORRECTIONS 10); B3095 GRADLE-STAGED; B3088 DRAFTER-REPORT; STATUS X483 (58 lines, last line `READY B3088B-X483: 13d84e50048966a9fa43e69923eed00ffad38ae4`); `OXPd_2/CLAUDE.md`; VERDICT-X482-A and -B.

## Subject, re-read by GET (00:10:46)
- main is now `d484f3beb07440cea0ec1a1463b8bb605ee74c21`. Branch `heads/b3088b/x483-oxpd-android-scaffold` = `13d84e50048966a9fa43e69923eed00ffad38ae4`.
- compare main...13d84e50: ahead 1, behind 1, status diverged, merge base `13932b520497dafbbefa115b69cb82ba9267233d`. The one commit main gained (13932b52...d484f3be, PR 315) touches 8 files, all under `src/` and `tests/`, none under `apps/`.
- 14 files at the head (13 added, 1 modified):
  - modified +1 -0 `apps/README.md`
  - added +5 `apps/android/DatasecBadge/.gitignore`
  - added +54 `apps/android/DatasecBadge/README.md`
  - added +19 `apps/android/DatasecBadge/badge-core/build.gradle.kts`
  - added +62 `.../badge-core/src/main/kotlin/au/com/datasec/badge/BadgeFlowModel.kt`
  - added +63 `.../BadgeRegistration.kt`
  - added +23 `.../BadgeSeams.kt`
  - added +53 `.../ProximityRule.kt`
  - added +104 `.../ScreenCopy.kt`
  - added +218 `.../badge-core/src/test/kotlin/au/com/datasec/badge/BadgeCoreTest.kt`
  - added +67 `.../Fakes.kt`
  - added +1 `apps/android/DatasecBadge/build.gradle.kts`
  - added +2 `apps/android/DatasecBadge/gradle.properties`
  - added +2 `apps/android/DatasecBadge/settings.gradle.kts`
  This list equals the kit's OWNED PATHS with corrections 6 (13 A, 1 M).
- Check-runs on 13d84e50: linux, secret-scan, windows and rules, each `completed success`.
- Commit: one, parent 13932b52, author `kamil.kreiser@datasec.com.au`. Subject is exactly the kit's Step 7 subject.
- Open PRs: 316 (`b3088a/x485-oxpd-flow2-ble-third-level`, head 5155bb28, not merged).

## 1. Build supply chain
- **Plugin version:** `badge-core/build.gradle.kts:2` pins `id("org.jetbrains.kotlin.jvm") version "2.5.0"`, which is S9's version.
- **Dependencies:** the only declared dependency is `testImplementation(kotlin("test"))` (`:14`). Its version comes from the 2.5.0 plugin, so it is fixed. `kotlin-stdlib` is added by the plugin at the same version. The JUnit 5 artifacts arrive through kotlin-test's own metadata, so they are pinned only transitively.
- **Version strings:** none is dynamic. There is no `+`, `latest.`, `SNAPSHOT` or range anywhere under `apps/android` (grep 0).
- **Repositories:** the only declared repository is `mavenCentral()` (`:5-7`), as Tuesday's s563 ruling and receipt correction 3 require. `settings.gradle.kts` has no `pluginManagement` block, so the plugin resolves from Gradle's default Plugin Portal (B3095:13: "The plugin itself resolved, from the Gradle Plugin Portal"). There is no `google()`, `jcenter()`, `mavenLocal()`, `maven { url }` or `flatDir`.
- **Wrapper:** none. There is no `gradlew`, no `gradle/wrapper/` and no `.jar`. `build/repo_rules.py:109` `R5_EXTENSIONS` refuses `.jar`, `.jks`, `.keystore`, `.p12`, `.pfx`, `.key` and `.pem`.
- **Local paths and scripts:** none is committed. grep for `/Users`, `/Volumes`, `/opt/`, `/private`, `~/`, `C:\`, `init.d`, `initscript` and `file:` under the 14 files gives 0. The README's build command uses placeholders (`<a JDK 17>`, `<gradle 9.9.4>`, `<a Gradle home outside the repository>`).
- **gradle.properties:** two lines, `org.gradle.caching=false` and `kotlin.code.style=official`. It sets no jvmargs, no path and no credential.
- **Toolchain:** `jvmToolchain(17)` has no toolchain resolver plugin, such as foojay, in settings. So Gradle cannot auto-download a JDK, and the build fails rather than fetch one.
- **The seat's builds were offline:** in the lane logs the only `https://` lines are Gradle's own doc hints. 0 lines contain "Download".
- **The staged home's init script** (`TUESDAY/2_Project_Files/tools/gradle-home-x483/init.d/repositories.gradle.kts`, outside the repository) adds a second `mavenCentral()` and nothing else. Its comment, "The kit's build files declare no repository", is stale now that SPEC 1 declares one. The stamp's S9 note already says so.

## 2. Secrets and identifiers
- **Test values:** only the kit's synthetic values appear: `SYNTHETIC_ID = "a0a1a2a3a4a5a6a7a8a9aaabacadaeaf"` and `SYNTHETIC_TOKEN = "synthetic-token-value-0001"` (`BadgeCoreTest.kt:10-11`).
- **Source:** no tenant id, client id, account, key or URL is in source, `.kts`, `gradle.properties` or either README. The seat's cred regex found 0 over 612 added `.kt`/`.kts` lines, with a firing control (relayed). gitleaks `secret-scan` passed on this head.
- **Lane logs:** `synthetic-token-value-0001` appears 0 times in any log under `logs/`. No JWT-shaped `eyJ...` string is in `logs/`, `scratch/` or `gate/`. The 32-hex strings in `scratch/` are repository fixtures and hashes from the `base-nb` worktree (for example `0123456789abcdef...`), not values from this lane.
- **.gitignore coverage:**
  - The module's `.gitignore` covers `build/`, `.gradle/`, `.kotlin/`, `local.properties` and `*.iml`.
  - It does not cover keystores. The kit did not ask it to, and the root `.gitignore` covers them at lines 14-20 (`*.pfx`, `*.p12`, `*.key`, `*.jks`, `*.keystore`, `*keystore*`). R5 refuses the same extensions as tracked files.
  - The seat measured `status --ignored`: only `build/` was ignored and nothing was staged (relayed).
  - The lane clone's tree is clean at 13d84e50 (`status --porcelain` empty).

## 3. Seams (BadgeSeams / BadgeRegistration)
- **Token text:** `AccessToken` (`BadgeSeams.kt:4-6`) is a plain class, not a `data class`, and its `toString()` is `"[token]"`. Its `equals` is identity, so a failed `assertSame` prints `[token]`.
- **Registration text:** `BadgeRegistration` (`BadgeRegistration.kt:40-63`) has a private constructor, so it can only be built through `make`. Its `toString()` is `outcome.name`. `make` keeps an id only for ENROLLED with `BadgeId.isValid`, which is exactly 32 characters of `0-9a-f` (`:33`). `BadgeId.isValid` uses `Char` ranges, so a non-ASCII digit cannot pass.
- **Flow states:** `BadgeFlowState`'s `data class`es `Ready(rule)` and `Refused(outcome)` hold no id and no token (`BadgeFlowModel.kt:6-18`). `ScreenCopy` is a data class of literals only.
- **Logging:** none. 0 hits under `apps/android` for `println`, `print(`, `Log.`, `logger`, `System.out`, `System.err` or `printStackTrace`.
- **Storage:** nothing stores anything. `BadgeKeeper` is an interface (`BadgeSeams.kt:21-23`), and the only implementation is `FakeKeeper` in the test source set, which keeps ids in a list in memory. No production source references `Fake*`; the test source set is separate, so main cannot depend on it.
- **AN10** (`BadgeCoreTest.kt:180-190`) pins `[token]`, `ENROLLED` and the `Ready` text. The seat's mTokenShown mutant redded AN10 (log read).
- **The X482 reflection Minor has the same shape here: see M1.** `AccessToken.value` (`BadgeSeams.kt:4`) and `BadgeRegistration.badgeId` (`BadgeRegistration.kt:42`) are public `val`s. Kotlin has no `dump`, but any reflection-based printer or serializer (Gson or Jackson on the object, `ToStringBuilder.reflectionToString`, a crash reporter that walks fields) would emit the token and the id.

## 4. Fail closed
- **Unknown level:** `ProximityRule.parse` (`ProximityRule.kt:21-32`) maps null or empty to OFF, maps exactly the four names (Kotlin `String` `==`/`when` is exact: no trim and no case folding), and maps anything else to `null`. No input reaches an allowing level by default. AN03 covers `NFC`, ` nfc`, `nfc `, `on`, `ble` and `nfc-or-ble-or-phone`, and the mTrimParse mutant redded AN03 (log).
- **Allow table:** `allows` (`:44-53`) is an exhaustive `when` over the enum with no `else`, so adding a level later fails to compile until it is handled. OFF gives false, and BLE_READ is true only under NFC_OR_PHONE_OR_BLE. AN04 pins the full 4x3 table and the BLE-only-in-weakest set. Mutants mBleUnderNfc and mBleUnderNfcOrPhone each redded AN04.
- **Unknown level through the seam:** `BadgeServerClient.proximityRule()` returns a non-null `ProximityRule` (`BadgeSeams.kt:15`), while `parse` returns null on an unknown value. The future HTTP client has to turn that null into a throw, which gives `Failed` (safe), or into OFF (safe). Mapping it to a level would be unsafe. This is the same as X482's I1; see I1.
- **Refusals:** in `runFlow` (`BadgeFlowModel.kt:48-61`), a non-ENROLLED outcome or a null id gives `Refused(outcome)` and the keeper is never called (AN09, six outcomes, kept empty). A throw at the rule, register or keep step gives `Failed` (AN09). `Ready` is reached only after `keeper.keep` returns. There is no path to `Ready` without a kept, valid id, and no path to a "registered but Ready-less" state on the phone.
- **Two edges that stay closed but stick: see M2.**
  - A `CancellationException` is rethrown at `:41-42` and leaves `state == Working`. A later `start()` then returns at once (`:34-36`), so the flow cannot restart, and the Working copy has no action.
  - `kotlin.coroutines.cancellation.CancellationException` is a typealias of `java.util.concurrent.CancellationException`. So a server client that surfaces a JVM `Future` cancellation, rather than a coroutine cancellation, also sticks the flow in Working instead of `Failed`.
  - An `Error` (not an `Exception`) does the same.
  - None of these can reach `Ready`, so the flow still fails closed. The seat flagged the cancellation case for the next kit (STATUS:50).
- **Keep failure after the server enrolled:** this shows `Failed` on the phone, while the server holds an enrolled badge. A retry registers again and can, in time, reach LIMIT_REACHED. iOS behaves the same way. This is a server-side and wiring concern; see I3.

## 5. Parity with X482 and the server (X485, PR 316, open)
- **Level names and parse strings:**
  - Kotlin `OFF, NFC_ONLY, NFC_OR_PHONE_APPROVAL, NFC_OR_PHONE_OR_BLE` parses `off`, `nfc`, `nfc-or-phone` and `nfc-or-phone-or-ble`.
  - Landed iOS `ProximityRule.swift:5-12,16-33`: the same four cases in the same order, from the same four strings.
  - PR 316 head 5155bb28 `PhoneBadgePolicy.cs:33-50`: the same four strings with Ordinal comparison (`:103`). `NameOf` (`:93-99`) maps back to the same four. `PhoneBadgeContracts.cs:6-21`: `Off = 1, NfcOnly, NfcOrPhoneApproval, NfcOrPhoneOrBle`.
- **Evidence:** Kotlin `NFC_READ, BLE_READ, PHONE_APPROVAL`, iOS `nfcRead, bleRead, phoneApproval`, server `NfcRead = 1, BleRead, PhoneApproval`. Same names, same order.
- **Allow table:** the server's `Allows` (`PhoneBadgePolicy.cs:62-67`) has the same six true pairs and `_ => false`.
- **Outcomes:** Kotlin `ENROLLED ... TIMED_OUT`, mapped from `Enrolled, Disabled, NotVerified, LimitReached, HeldByAnother, Failed, TimedOut`, equals the server's `PhoneBadgeOutcome` order (`PhoneBadgeContracts.cs:71-89`).
- **Badge id rule:** the server's BLE id check is `Length != 32` -> false (`PhoneBadgePolicy.cs:106-110`), which agrees with `BadgeId`.
- **Screen copy:** `ScreenCopy.kt` against the landed `ScreenCopy.swift`, read side by side: all 15 states give the same title, body and action strings, including the split BLE body (`:69-70` vs `:48-49`) and `ENROLLED`/`FAILED` -> "Something went wrong". The seat measured 23 literals each side, 0 differing (relayed).
- **No mismatch in names or ordering. No Major.**

## 6. Who decided
grep over the 14 files for `kam|owner|ruled|ruling|approv|decid|chosen|choice|card|tuesday|coordinator` (case-insensitive) hits only identifiers (`*_APPROVAL`), the copy "approve the sign-in", and "the server decides" (`ProximityRule.kt:5,43`, `README.md:17`). None names Kam or the product owner, and none quotes a ruling. No `decision_queue.sh show` was needed. The commit message names no one.

## 7. Can a hosted job reach this Kotlin?
- `.github/workflows/` at 13d84e50 holds only `ci.yml`. It has four jobs: `linux` (:24), `windows` (:89), `secret-scan` (:122) and `rules` (:239).
- grep for `gradle|kotlin|java|apps|swift|paths` in `ci.yml` gives 0 lines (control: `dotnet` 17).
- **No CI job compiles or tests this Kotlin.** The hosted jobs see these files only as text: rules found them clean (1294 files, relayed) and gitleaks passed.
- **The 11 tests ran only in the seat's lane.** The PR body must say so.
- Whether CodeQL adds a java-kotlin analysis on the PR is UNMEASURED; the seat saw none on the branch push. Tuesday should watch the PR's check list before merging.

## 8. Seat figures against the kit (RELAYED from STATUS, spot-checked in the lane logs, NOT re-run)
| Gate | Kit predicted | Relayed / seen |
|---|---|---|
| Compile with `-Pkotlin.compiler.allWarningsAsErrors=true` | rc 0 | rc 0, 0 `w:` lines (`logs/compile.log`: BUILD SUCCESSFUL). **The flag is NOT honoured** (`logs/warnctl3.log:11` and `warnctl4.log:11`: a `w: ... 'fun plantedOld(): Unit' is deprecated` line, then `BUILD SUCCESSFUL`). So "warnings as errors" is unproven; what holds is 0 warnings by inspection of the logs. |
| Runner proof | planted failing test reds the run | `BadgeCoreTest > plantedControl() FAILED`, 12 tests, 1 failed (STATUS:38) |
| Green | tests 11, failures 0 | 11/0/0/0 at 3192d246 and after the rebase. Lane copy `scratch/TEST-...xml.before-mBleUnderNfc` (23:56:38): `tests="11" skipped="0" failures="0" errors="0"`. The clone's current XML shows 1 failure, but it is the last mutant's (mTrimParse, 23:57:14), not the green. |
| Mutants | mBleUnderNfc AN04; mBleUnderNfcOrPhone AN04; mNewNameDropped AN02; mUpperHex AN06+AN07; mOffIgnored AN08; mTokenShown AN10; mTrimParse AN03 | The post-rebase `logs/m*.log` show exactly these, each "11 tests completed" with 1 failed (2 for mUpperHex). 7 of 7 match. |
| Rules | S2 + 13 | 1291 at 3192d246, 1294 = 1281 + 13 at 13932b52 (relayed) |
| Hosted | PASS, total unchanged | `HOSTED 13d84e50...: PASS`, run 48787361309, total 6499 = main 13932b52's own (relayed) |

## Findings
- **Blocker:** none.
- **Major:** none.
- **Minor M1 (secrets, reflection; the same shape as X482's M1):**
  - `AccessToken.value` and `BadgeRegistration.badgeId` are public `val`s. Their redaction covers `toString()` only.
  - A reflection-based logger, serializer or crash reporter in the coming app module would print the token and the id.
  - Not a defect at this head: nothing reflects, and SPEC 4 requires `val value`.
  - For the wiring lane: keep these objects out of any serializer, mark them `@Transient` or wrap them, and add a cell over the serialized form once a serializer exists.
- **Minor M2 (fail closed, but stuck):**
  - A rethrown `CancellationException`, including a JVM `Future` cancellation through the typealias, or any `Error`, leaves the state at `Working` permanently (`BadgeFlowModel.kt:34-45`).
  - Every later `start()` then returns at once, and the Working screen has no action.
  - It never reaches `Ready`, so the flow is safe, but the user cannot recover. The seat raised this.
  - The next kit, where a scope can cancel, should reset to `Start` (or `Failed`) in a `finally` when the state is still `Working`, and should pin that with a cell.
- **Minor M3 (a gate the build does not give):**
  - The module README's build command (`README.md:40`) and the kit's Step 2 carry `-Pkotlin.compiler.allWarningsAsErrors=true`.
  - The seat measured the flag as inert: a planted deprecation printed `w:` and the build passed.
  - A reader of the README will believe warnings fail the build. They do not.
  - Fix in SPEC 1 for the next kit: `kotlin { compilerOptions { allWarningsAsErrors.set(true) } }`. Until then, drop the flag from the README or say it is informational. This is Tuesday's to route; Reader A may count it under README truth.
- **Info I1 (seam contract):**
  - `BadgeServerClient.proximityRule()` is non-null while `parse` can return null.
  - The HTTP client must map an unknown value to a throw (giving Failed) or to OFF, never to a level.
  - No KDoc states this. The same applies to iOS.
- **Info I2 (supply-chain hardening, not required by the kit):**
  - The plugin resolves from the implicit Gradle Plugin Portal. A `pluginManagement { repositories { mavenCentral() } }` would limit resolution to Maven Central; that it would resolve the marker there is UNMEASURED.
  - There is no `gradle/verification-metadata.xml` and no lockfile, so the JUnit transitive versions are pinned only through kotlin-test 2.5.0's metadata, and nothing checks artifact checksums.
  - Harmless today: builds run offline against Tuesday's staged home, and no CI job builds Gradle. Worth adding before a hosted Gradle job exists.
- **Info I3 (half-registration on the server):**
  - If `keeper.keep` throws after the server answered ENROLLED, the phone shows Failed while the server holds an enrolled badge, and a retry registers another.
  - The keeper's storage choice (Android Keystore or encrypted storage, not plain SharedPreferences) and this orphan case belong to the app-module kit and the server route.
  - iOS has the same shape.
- **Info I4 (staging record):** the staged home's init script comment, "The kit's build files declare no repository", is stale now. The script is harmless as a second `mavenCentral()` (S9 note). It is outside the repository.
- **Info I5 (mirror lag):** the app accepts `nfc-or-phone-or-ble` while the server on main d484f3be still lacks it, until PR 316 (X485) lands. Nothing here talks to a server. The PR body should keep the lag visible, as X482's did.
- **Info I6 (main moved):** the branch is now behind main by 1 (d484f3be, PR 315: 8 files under `src/`/`tests/`, 0 under `apps/`). A squash onto d484f3be touches no file of this change. Tuesday re-reads the head and the checks at landing.

VERDICT B3104B: GO
