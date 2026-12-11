# VERDICT X483 Reader A (commission B3104, shape B3098 and B3075 Reader A), OXPd_2 kit B3088B, branch b3088b/x483-oxpd-android-scaffold

Reader A, model claude-opus-5-5. Window by `date`: Sat 12 Dec 2026 00:10:30 AEDT to after 00:12:08 AEDT. Read verbs only: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (passed by path; no file under `4_Credentials/` or `3_Access_Keys/` opened); lane `gate/`, `scratch/` (listing and the saved test XMLs), `logs/` read; no build, no test, no git verb in the lane, nothing written under `!CODING`. Scratch: `/private/tmp/claude-501/s/470312779281/scratchpad/b3104a/` (pr.diff 760 lines / 30890 B, non-ASCII 0; ci.yml; landed iOS ProximityRule/ScreenCopy/BadgeFlowModel at main; PhoneBadgePolicy.cs at main and at PR 316's head; PhoneBadgeContracts.cs at PR 316's head).

Read whole: commission B3104; B3098; B3075; the stamped kit B3088B (63 lines, last line `READ-WHOLE-BY-TUESDAY: DONE`); its REBASE-RECEIPT (checker B3099, `CHECK B3099: CORRECTIONS 10`); B3095 GRADLE-STAGED (`STAGE B3095: DONE`); B3088 drafter report; STATUS X483 (58 lines, last line `READY B3088B-X483: 13d84e50048966a9fa43e69923eed00ffad38ae4`); `OXPd_2/CLAUDE.md`; VERDICT-X482-A and VERDICT-X482-B.

## 1. Subject, re-read by GET (00:10:46)
- main is now `d484f3beb07440cea0ec1a1463b8bb605ee74c21`. Branch ref `heads/b3088b/x483-oxpd-android-scaffold` = `13d84e50048966a9fa43e69923eed00ffad38ae4`. Open PRs: 1, #316 (b3088a/x485, the server BLE level).
- compare main...13d84e50: **ahead 1, behind 1** (main moved since Tuesday's 00:09:37 read), merge base `13932b520497dafbbefa115b69cb82ba9267233d`, 14 files:
  - modified +1 -0 apps/README.md
  - added +5 apps/android/DatasecBadge/.gitignore
  - added +54 apps/android/DatasecBadge/README.md
  - added +19 apps/android/DatasecBadge/badge-core/build.gradle.kts
  - added +62 .../badge-core/src/main/kotlin/au/com/datasec/badge/BadgeFlowModel.kt
  - added +63 .../BadgeRegistration.kt
  - added +23 .../BadgeSeams.kt
  - added +53 .../ProximityRule.kt
  - added +104 .../ScreenCopy.kt
  - added +218 .../badge-core/src/test/kotlin/au/com/datasec/badge/BadgeCoreTest.kt
  - added +67 .../Fakes.kt
  - added +1 apps/android/DatasecBadge/build.gradle.kts
  - added +2 apps/android/DatasecBadge/gradle.properties
  - added +2 apps/android/DatasecBadge/settings.gradle.kts
  (sum 674 = STATUS's 674 insertions.) Equal to the kit's OWNED PATHS as corrected (receipt corrections 5/6: 13 `A` + 1 `M`) and to lane `gate/owned_x483.txt` (14 rows). Nothing outside `apps/`.
- The commit main gained (13932b52...d484f3be, ahead 1, PR 315, X484): 8 added files, all under `src/Datasec.Suite.Adapters.Oxpd1/`, `src/Datasec.Suite.Server/Oxpd1/`, `tests/...`; none under `apps/`. No overlap; the squash lands on d484f3be without conflict on any path here (no shared path).
- Check-runs on 13d84e50: total 4: rules (12:58:20Z), secret-scan (12:59:18Z), linux (13:03:50Z), windows (13:07:25Z), each `completed success`. No Analyze run on the branch push.
- Commit: one, parent 13932b52, author | committer `kamil.kreiser@datasec.com.au | kamil.kreiser@datasec.com.au` (the repo's identity). Subject exactly the kit's Step 7 subject; body names the module, the four levels, the JVM-only run (Gradle 9.9.4 offline, JDK 17) and cells AN01-AN11, as Step 7 requires.

## 2. Diff against the kit, the stamp corrections and the rulings
Every SPEC 1-8 item and cell AN01-AN11 is present and matches the stamped kit with receipt corrections 1-10 and Tuesday s563's ruling:
- SPEC 1: `settings.gradle.kts` `rootProject.name = "DatasecBadge"`, `include(":badge-core")`; root `build.gradle.kts` one comment line; `badge-core/build.gradle.kts` plugin `org.jetbrains.kotlin.jvm` version `2.5.0` (= S9/S4 Q2), **`repositories { mavenCentral() }`** (diff:91-93, the s563 ruling / correction 3), `kotlin { jvmToolchain(17) }`, `testImplementation(kotlin("test"))`, `tasks.test { useJUnitPlatform() }`; `gradle.properties` the two lines exactly. No other dependency, no wrapper, no `.jar`.
- SPEC 2: enum order OFF, NFC_ONLY, NFC_OR_PHONE_APPROVAL, NFC_OR_PHONE_OR_BLE; `parse`: `isNullOrEmpty` -> OFF, `when (value)` exact on the four names, else null (ProximityRule.kt:21-32 of the file); `allows` true only on the six pairs (exhaustive `when`, OFF -> false); KDoc "mirrors the server's setting ...; the server decides".
- SPEC 3: outcomes in the server's order, `fromServerName` exact else FAILED; `BadgeId.isValid` length 32 and `0-9`/`a-f`; private constructor, `make` rules, `equals`/`hashCode` on both fields, `toString()` = `outcome.name`.
- SPEC 4: `AccessToken.toString()` = `[token]`; the three seams with `suspend`, `fun interface` where the kit says.
- SPEC 5: states as `data object`/`data class`, no id or token; `var state ... private set`; re-entry while Working returns; null sign-in -> Start; OFF -> Disabled before register; ENROLLED with an id -> one keep then `Ready(rule)`; else `Refused(outcome)`; `CancellationException` rethrown, `Exception` -> Failed.
- SPEC 6: `EYEBROW` exact; all 15 states' texts byte-equal to the landed `apps/ios/DatasecBadge/Sources/BadgeCore/ScreenCopy.swift` at main (my read, section 6). C7's BLE copy once.
- SPEC 7: fakes in `src/test` only, plain classes, counters `var` with private set; `runSuspend` on `startCoroutine` + `EmptyCoroutineContext`, `fail("the block suspended")` if not completed.
- SPEC 8: `.gitignore` the five lines exactly; README holds what/build command/no server-sign-in-radio/limits (no app module, no Compose, no wrapper jar, JVM only); `apps/README.md` +1 -0 after line 4 (correction 5).
- No `android.*` import; no `object` holding a `var` (`ScreenText` holds `const`/`private val`; `BadgeId` a `const`).

Changes none of them names (each harmless):
- F1 (Info) AN02 also checks `"off"` -> OFF; AN08 also asserts `tokensSeen` holds the same token once; AN04 also asserts the entry counts 4/3. Extra assertions beyond the cell list; no count changes (11 tests). AN02's extra is disclosed in STATUS:50.
- F2 (Info) `Fakes.kt` adds `class FakeFailure : Exception("planted")` (STATUS:50); test source only.

## 3. Every comment, README line and the commit message TRUE at the head
ASCII only (pr.diff non-ASCII 0). `grep -i -E 'kam|owner|ruled|ruling|decid|approv|chosen|choice|coordinator|tuesday|X4[0-9]{2}|B3[0-9]{3}'` over the diff: hits are only "the server decides" (README:43 of diff, ProximityRule KDoc x2) and the identifiers/copy holding APPROVAL/approve. No seat id, no B-number, no person name.
- F3 (Minor) **"mirrors the server's four levels ... nfc-or-phone-or-ble" is ahead of main.** Commit body ("ProximityRule mirrors the server's four levels: off ..., nfc-or-phone-or-ble") and `apps/android/DatasecBadge/README.md` (diff:39-41, "mirrored from the server's setting `Suite:PhoneBadge:Proximity`. The values are `off` ..., `nfc-or-phone-or-ble`"): at main d484f3be `PhoneBadgePolicy.cs:16` still reads `Refused = "... is not one of off, nfc, nfc-or-phone."` and parses three names; `nfc-or-phone-or-ble` arrives with PR 316 (X485, open). Same lag as X482's F5 / Reader B I4, which landed with the PR body saying so. Not the seat's error (kit SPEC 2 mandates the mirror; drafter T5 lets either land first). Squash replaces the commit message; the PR body below states the lag. Becomes true when PR 316 lands.
- F4 (Minor) **README build command carries `-Pkotlin.compiler.allWarningsAsErrors=true`, which enforces nothing.** The seat measured it (STATUS:48; lane `logs/warnctl3.log`, `warnctl4.log`: a planted deprecated call printed `w: ... 'fun plantedOld(): Unit' is deprecated. planted.` and `BUILD SUCCESSFUL`). A reader of README:62-67 may take it that warnings fail the build. Kit-mandated ("the build command (Step 2's)", kit:18), so not a seat fault. The real gate (`compilerOptions { allWarningsAsErrors.set(true) }` in `badge-core/build.gradle.kts`) is a SPEC 1 change for Tuesday: a follow-up or the next kit. The code itself compiled with 0 `w:` lines in every real log (`compile.log`, `green*.log`: 0).
- F5 (Info) README:69 "Gradle writes `badge-core/build/` and `.kotlin/` inside this folder": STATUS:44 reports the ignored entries as `badge-core/build/` and root `build/` (the problems report, `warnctl3.log`), and "no .gradle/ or .kotlin/ in the tree". So root `build/` is unnamed and `.kotlin/` was not observed. Both are covered by the module `.gitignore`; the sentence's purpose (kept out of the repository) holds. Wording only.
- Checked true: `apps/README.md` line 4 "Nothing here is built by CI" (section 4); README "no dependency but the Kotlin standard library (and kotlin-test with JUnit 5 ...)" (build file); "the server's seven registration outcomes" in order (`PhoneBadgeContracts.cs` Enrolled=1 ... TimedOut, read at PR 316 head; X482 Reader A read the same order at main); "There is no Gradle wrapper jar: the repository refuses a `.jar`" (receipt: `build/repo_rules.py:109` R5_EXTENSIONS); "A start while one is working returns at once and calls nothing" (BadgeFlowModel.kt `if (state == Working) return`); "Its text is the outcome's name, never the id"; "A token's text is always `[token]`"; "text for text" with iOS (section 6); commit "Gradle 9.9.4 offline, JDK 17" (S9, STATUS:34).

## 4. CAN THE HOSTED CHECKS REACH THIS CHANGE?
`.github/workflows/` at 13d84e50 holds ONE file, `ci.yml` (260 lines, sha `43e943747aed12f474b32583b2e30545af4f5ccc`, the same sha at main d484f3be). `grep -n -i -E 'gradle|kotlin|java|apps|android|paths'` over it: **0 lines** (control `grep -c dotnet`: 15). Jobs (as read by X482 Reader A/B on the same sha): `linux` and `windows` run dotnet build/test; `secret-scan` gitleaks; `rules` repo_rules.py and its unit tests. **No CI job compiles or tests this Kotlin.** The hosted jobs reach the 14 files only as text: `rules` (`RULES: clean (1294 files)`) and `secret-scan` (whole tree, PLANTED-CONTROL fired, "no leaks found"), lane `logs/hosted3-2.out`. Hosted .NET total 6499 on both legs = main 13932b52's own 6499: the change added no hosted test. **The 11 Kotlin tests ran only in the seat's lane** (macOS, JDK 17.0.21.1, Gradle 9.9.4 offline). The kit did not require hosted Kotlin coverage (kit:8 JVM-only, receipt section 1 "no hosted job builds the module"), so not a NO GO.
- F6 (Info) CodeQL: `code-scanning/default-setup` = `configured`, languages `["actions","csharp","python","swift"]`: no `java-kotlin`. So no CodeQL analysis covers these `.kt` files, on the branch (no Analyze run on the push) or on main. Whether the ruleset's code-scanning requirement treats unanalysed Kotlin as met is UNMEASURED; Tuesday watches the PR's check list before merging (CLAUDE.md:54-57, :81). At 00:10 main d484f3be's own run was still in progress (Analyze csharp/swift, linux, windows: conclusion null): not this branch's, info only.

## 5. Gates relayed from STATUS and the lane logs against the kit (RELAYED, not re-run)
| Gate | Kit's prediction | Seat's measured figure | Source I read |
|---|---|---|---|
| Step 2 compile `-Pkotlin.compiler.allWarningsAsErrors=true` | rc 0 | rc 0, 0 `w:` lines, BUILD SUCCESSFUL offline; but the flag is NOT honoured (F4) | `logs/compile.log`; `warnctl3/4.log` |
| Step 3 runner proof | rc not 0, report names it failed | rc 1, `BadgeCoreTest > plantedControl() FAILED`, "12 tests completed, 1 failed"; removed, cmp-equal | `logs/planted.log`; STATUS:38 |
| Step 4 green | tests 11, failures 0 | tests 11, failures 0, errors 0, skipped 0, at 3192d246 and again after the rebase (`--rerun-tasks`) | `logs/green*.log` (BUILD SUCCESSFUL); STATUS:40; scratch XML `testcase` count 11 |
| Mutants | mBleUnderNfc AN04; mBleUnderNfcOrPhone AN04; mNewNameDropped AN02; mUpperHex AN06+AN07; mOffIgnored AN08; mTokenShown AN10; mTrimParse AN03 | 7 of 7 MATCH, each restored cmp-equal; run twice (pre- and post-rebase) | `logs/mutants-driver.log`; post-rebase `m*.log` (23:56-23:57) each "11 tests completed, 1 failed" (mUpperHex 2: an07, an06) on exactly the predicted test |
| Rules | S2 + 13 = 1291 | 1291 at 3192d246; main moved -> 1294 = 1281 + 13 at 13932b52 | STATUS:44; hosted `RULES: clean (1294 files)` |
| Hosted | `--total` unchanged | `HOSTED 13d84e50...: PASS`, run 48787361309, total 6499 both legs (main's own at 13932b52; S2's 6493 stale after the move), skipped 4/21, GUARD 50/51, unit 168 floor 168 | `logs/hosted3-2.out` |
- F7 (Info) Process: first push e7e0254d on 3192d246 passed hosted; main moved (PR 314), seat rebased (apps/ diff 0 lines), re-ran Steps 1, 4, 5, force-pushed with a lease, branch only (STATUS:26). Main has since moved again to d484f3be (PR 315, no apps/ path); the branch is behind 1.

## 6. Parity with X482 (landed iOS) and the server's levels (PR 316)
- Names: Kotlin parse strings `off`, `nfc`, `nfc-or-phone`, `nfc-or-phone-or-ble` = iOS `ProximityRule.swift:21-31` at main = PR 316 head `PhoneBadgePolicy.cs:33-51` (`Is(value, ...)`, ordinal). Refusal: Kotlin null, iOS nil, server throws `Refused`.
- Ordering: Kotlin OFF, NFC_ONLY, NFC_OR_PHONE_APPROVAL, NFC_OR_PHONE_OR_BLE = iOS off, nfcOnly, nfcOrPhoneApproval, nfcOrPhoneOrBle = server `PhoneProximityRule` Off=1, NfcOnly, NfcOrPhoneApproval, NfcOrPhoneOrBle (contracts lines 9-21). Evidence: NFC_READ, BLE_READ, PHONE_APPROVAL = iOS nfcRead, bleRead, phoneApproval = server NfcRead=1, BleRead, PhoneApproval. Allow tables identical (six pairs) on all three.
- Outcomes: Kotlin seven in the server's order = server `PhoneBadgeOutcome` Enrolled=1 ... TimedOut.
- Screen copy: all 15 states map to the same texts as the iOS `ScreenText.screen(for:)` (start, working, disabled/ready(off)/refused(disabled) -> switched off, three ready texts incl. the BLE sentence split identically, four refusal screens, refused(enrolled)/refused(failed)/failed -> went wrong). Eyebrow equal. Seat's own count: 23 literals each side, 0 differ (STATUS:40); my read agrees.
- **No mismatch in names or ordering: no Major.**
- F8 (Minor, behaviour parity for the wiring lane) **On cancellation the Kotlin flow stays `Working` forever; iOS goes to `.failed`.** BadgeFlowModel.kt rethrows `CancellationException` without resetting `state`, so a later `start()` hits `if (state == Working) return` and does nothing: a stuck screen with no action. iOS (`BadgeFlowModel.swift:50-52`) catches every error, cancellation included, into `.failed` ("Try again"). Kit SPEC 5 mandates the rethrow and names no state; the seat disclosed it (STATUS:50, "Open (for Tuesday)"). Fail-closed (nothing kept, no Ready), so not a Major; the app-module kit should rule (e.g. reset to Start in a `finally`/catch before rethrow). Related Info: `catch (e: Exception)` lets an `Error` escape with state `Working` too.

## 7. Who decided
No comment, README line, test name or commit line quotes or attributes a ruling to Kam or the product owner (section 3 grep). The only "decides" is "the server decides" (unattributed, true). For the record, the BLE level the module mirrors rests on `decision_queue.sh show datasec-oxpd-phone-app-ble-proximity-1211` (printed 00:12:08): `status: ruled`, `ruling: choice='b' ruled_ts=2026-12-11T20:41:34`, option b "Add BLE as a third admin level", detail "weaker than a tap because BLE reaches beyond the printer" - matching the README's "the weakest". Package name and app-module deferral are Tuesday's S4 Q3/Q4, not attributed to anyone in product text. No misattribution: no Major.

## Findings summary
Blocker 0. Major 0. Minor 3: F3 (commit/README "mirrors the server's four levels" ahead of main until PR 316 lands), F4 (README's build flag `-Pkotlin.compiler.allWarningsAsErrors=true` enforces nothing, kit-mandated), F8 (cancellation leaves the flow stuck in Working; iOS goes to failed). Info 5: F1, F2, F5, F6 (no CodeQL for Kotlin), F7.

## PR BODY
**Apps: Android phone badge core module, levels, set-up flow and copy over fakes**

What changed (14 files, 674 lines, all under `apps/`; nothing else in the repository changes):
- `apps/README.md`: one line added naming `android/DatasecBadge`, the Android part.
- `apps/android/DatasecBadge`: a Gradle build (`settings.gradle.kts`, an empty root build file, `gradle.properties`, `.gitignore`, `README.md`) with one pure Kotlin/JVM module, `badge-core`, package `au.com.datasec.badge`. Plugin `org.jetbrains.kotlin.jvm` 2.5.0, `repositories { mavenCentral() }`, JVM toolchain 17; no dependency but the Kotlin standard library, plus `kotlin-test` with JUnit 5 for the tests. No Android import, no wrapper jar (the rules job refuses `.jar`; Gradle is pinned outside the repository).
  - `ProximityRule` / `ProximityEvidence`: the administrator's levels `off` (also absent or empty), `nfc`, `nfc-or-phone`, `nfc-or-phone-or-ble`, compared exactly (no trim, no case folding), anything else refused; a Bluetooth read counts only under `nfc-or-phone-or-ble`, the weakest. Same names, order and allow table as the iOS package and the server change in PR 316.
  - `BadgeOutcome`, `BadgeId`, `BadgeRegistration`: the server's seven outcomes in its order (unknown name -> Failed), the 32 lower-case hex id rule, and a registration that keeps an id only when enrolled with a valid one; its text is the outcome name.
  - `AccessToken` (text always `[token]`), `SignInProvider`, `BadgeServerClient`, `BadgeKeeper`: the seams.
  - `BadgeFlowModel` / `BadgeFlowState`: the set-up flow; states hold no id or token.
  - `ScreenCopy` / `ScreenText`: every screen's words, text for text the same as the iOS package; a draft, open to correction.
  - Tests: fakes (`Fakes.kt`) and cells AN01-AN11 (`BadgeCoreTest.kt`), test source only.

Tests (measured by the seat in its lane, relayed, not re-run): Gradle 9.9.4 `--offline` against a pre-staged Gradle home, JDK 17.0.21.1, on macOS: compile rc 0 with 0 compiler warnings; `test` rc 0, 11 tests, 0 failures, before and after a rebase; a planted failing test made the run fail (12 tests, 1 failed); seven mutants each failed exactly their predicted cell (BLE under nfc AN04, BLE under nfc-or-phone AN04, BLE name dropped AN02, upper-case hex AN06+AN07, off ignored AN08, token shown AN10, trimmed parse AN03). Note: the `-Pkotlin.compiler.allWarningsAsErrors=true` property in the README's command is NOT honoured by the plugin (a planted deprecation warning still built); the 0-warning figure comes from reading the logs, not from the flag.

Hosted checks: rules, linux, secret-scan, windows all success on 13d84e50 (rules: clean, 1294 files; .NET total 6499 on both legs, equal to main's). **No CI job builds or tests Kotlin or runs Gradle** (`.github/workflows/ci.yml` runs .NET, gitleaks and the repository rules only): the hosted jobs see these files only as text, and the Kotlin tests ran only in the seat's local lane. CodeQL default setup covers actions, csharp, python and swift, not Kotlin: no code scanning analyses these files.

Limits:
- Tested on the JVM only, never on a phone or an emulator. No Android app module, no Compose screens, no wrapper jar.
- The `nfc-or-phone-or-ble` level is mirrored ahead of the server: on main the server still accepts only `off`, `nfc`, `nfc-or-phone` and refuses the BLE value; its server half is PR 316 (open). The commit and the module README's "mirrors the server's four levels" become true when PR 316 lands.
- A cancelled `start()` leaves the flow in Working (a later `start()` does nothing), where the iOS package goes to failed; the app module kit decides the state after a cancellation.
- The build command needs a Gradle home already holding the Kotlin plugin and libraries (`--offline`).

What is NOT built or NOT run: nothing talks to a server, signs anyone in or uses a radio. Not built: the Android app module and Compose screens, the server routes the app calls (registration, the site's rule), an HTTP client, the Microsoft sign-in library, NFC and Bluetooth code, managed app configuration, any CI job for Gradle/Kotlin, CodeQL for Kotlin. Not run: emulator, phone, any build without `--offline`. Not deployed; not wired.

## VERDICT
Blocker 0, Major 0, Minor 3 (F3, F4, F8), Info 5. Levels, ordering and copy match the landed iOS twin and PR 316; no misattribution.

VERDICT B3104A: GO
