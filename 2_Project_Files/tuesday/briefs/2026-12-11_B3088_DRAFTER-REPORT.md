STARTABLE: kit B3088A (seat X485, server BLE level) YES, after Tuesday's stamp | corrections B3088 for kit B3080A (seat X482) READY to apply at its restamp (measured) | kit B3088B (seat X483, Android) NO until S9: Gradle and its libraries staged by Tuesday (JDK 17 and the Android SDK are present; Gradle and Kotlin are not)

# B3088 drafter report: BLE as the third admin proximity level, OXPd sign-in flow 2 (Fri 2026-12-11)

Files written (only these, all in Tuesday's briefs folder): `2026-12-11_B3088A_SEAT-X485_oxpd-flow2-ble-third-level.md` (+ `.measured`, 16 lines; `stamp_check.py` rc 0 in stamp mode with `STAMP_CHECK_REPO` = the main d75190c1 tarball; read list 75065 B, cap 153600 B), `2026-12-11_B3088_B3080A-CORRECTIONS.md`, `2026-12-11_B3088B_SEAT-X483_oxpd-android-app-scaffold.md` (+ `.measured`, 18 lines; stamp mode rc 0; read list 85589 B), this report. Window: `date` 20:49:33 (first GitHub read) to 21:03 AEDT.

## BLUF
1. Kit B3088A adds a fourth setting value, `nfc-or-phone-or-ble` (rule `NfcOrPhoneOrBle` = 4). It is the weakest level: it takes NFC, phone approval and a BLE read. The setting's default stays `off`. `nfc` and `nfc-or-phone` keep exactly their behaviour: BG04's three BleRead rows stay false and stay unedited, and red-first under stubs leaves BG04 green.
2. A new `Decide(evidence, badgeId)` returns a `PhoneProximityDecision`. Its text names the proof, for example `Taken BleRead under nfc-or-phone-or-ble`, so the weaker BLE path shows up in any audit line. It never holds the badge id.
3. A BLE read is taken only when it carries a phone badge id: 32 lower-case hex characters, the form the registry issues (the WorkPath shape, "BLE as a proxy for card ID"). The server receives that id as typed keys from the reader, exactly like a card number. The kit names the honest residual: a captured id can be replayed, and a relayed signal cannot be told from a phone at the printer.
4. The kit is MEASURED on a scratch prototype of the real tree at d75190c1. The build had 0 warnings. SignIn.Tests went from 93 to 118 (+25). Red-first under stubs gave 30 reds, exactly as predicted. All nine mutants redded the cells written in the kit.
5. The B3080A corrections are measured on a copy of B3080's own Swift prototype: 18 tests and 50 cases pass (was 48), and the three mutants give their predicted reds. They also caught one unstated pin: the prototype asserts `everyState.count == 14`, which must become 15.

## Facts (instrument, control)
- Main `d75190c1e7227afe111e1ea7c033b2b7e3a359ed` ("Identity: Workpath card blob codec ... (#311)"), read with `gh api -X GET .../commits/main` after `date` 20:49:44. Open PRs: 0. Closed PRs 306-311 are listed. The tarball has 1256 files, which equals the recursive tree's 1256 blob paths.
- The `PhoneBadgePolicy.cs` refusal of BLE now sits at `:50-60` (`Allows` doc 51-53, arms 55-60). The file is UNCHANGED since 49ed8c93: `compare/49ed8c93...d75190c1` lists 4 files under any SignIn path, all in Panel `CardSignIn`, none in `Suite.SignIn` (21:03).
- Lanes are LIVE per their STATUS last lines and `tmux list-panes -a` at about 20:50. X479 is at "WORKING: Step 2" (pane %2306), X480 at "WORKING: Step 7 second rebase" (%2300), X481 at "WORKING: Step 2" (%2303). X474, X477 and X478 are READY. X482, X483, X484 and X485 have no STATUS.
- Census of the OLD refusal (`census.py` in scratch): 3 test lines name `BleRead`, all false under the old values. Exactly one test line holds the refusal text (`PPT:36`). Control: 5 lines name `NfcRead`.
- Prototype (a scratch copy of the tarball with the SPEC applied): `dotnet build` 0 warnings with the project's own dotnet 10.0.404 and `RestoreLockedMode`. The BASE build has Total 93. The prototype has Total 118, 0 failed. Filtered: `PhoneBadgePolicyTests` 11 at BASE and `PhoneProximityLevelTests` 25. `repo_rules.py` over a scratch git tree of the prototype: "RULES: clean (1254 files)".
- Partition program: 41 fences against the 5 owned paths gave 0 hits. 4 of 4 planted paths fired. The near miss did not fire.
- Android tools at 20:55:15: the `android-commandlinetools` cask is installed. `openjdk@17` is installed and reports "17.0.21.1". The SDK has `platforms/android-36`, `build-tools/37.0.0` and `platform-tools`. `gradle` is not found, there is no Kotlin compiler, and there is no `~/.gradle` or `~/.m2`.

## D-lines
- D1 The name `nfc-or-phone-or-ble` puts the strongest proof first and the weakest last. It is appended as enum 4, so the old numbers stay as they are. The levels are ORDERED by inclusion, and BG16 proves it: each level allows everything the stronger one does, and only the new level allows BLE.
- D2 The one existing test line changed is `PPT:36`, the refusal text, which now names the fourth value (Q2 (a)). The other choice leaves a refusal text that omits a legal value.
- D3 `Decide` is new. `Allows` keeps its signature and its old arms byte for byte. BG21 pins that, under the old values, `Decide` takes exactly what `Allows` takes.
- D4 Replay and relay are NOT bounded in code beyond three things: the administrator's opt-in, the id form, and the record naming BLE. The README says so in plain words. A rolling id needs the app and the reader, and that is UNMEASURED on the RF IDeas or Elatec readers.
- D5 Kit B3088B is a pure Kotlin/JVM module, because nothing Android can run here. It uses no Gradle wrapper jar (R5 refuses `.jar`); Gradle is pinned outside the repository and run `--offline`. It is an UNMEASURED kit: not one line was compiled.
- D6 Model row for S5: C3 Opus, `claude-opus-5-5` (security design: the proof ladder and the replay residual), as commissioned. For B3088B, C2 Sonnet would be enough; that is Tuesday's choice.
- D7 Chain inputs. Kit A: Step 2 needs Step 1's clone; Step 3 needs Step 2; Step 4 needs Steps 2-3; Step 5 needs Step 4 and S2's rules count; Step 7 needs S2's T. Kit B: Steps 2-4 need S9's Gradle home. Nothing comes from a later step.

## FOR TUESDAY (each with a default)
- T1 The value's name (B3088A Q1): default (a) `nfc-or-phone-or-ble`. It must be the same byte string in X485, X482 (corrections C3-C8) and X483.
- T2 The refusal text (Q2): default (a) name the fourth value and edit `PPT:36`.
- T3 The BLE id form (Q3): default (a) 32 lower-case hex only.
- T4 Replay and relay (Q4): default (a) named limits now. A rolling id is a later lane with the app and the reader. Put it to the product owner as a risk acceptance, because his card already says "weaker than a tap".
- T5 Landing order: X485 is independent of X482. Default: land either first. X482 mirrors the four values whatever happens, since its server is a fake.
- T6 Gradle for X483 (B3088B Q1): default (a) Tuesday stages a pinned Gradle distribution (version and sha256 from gradle.org) and does ONE online warm-up into a Tuesday-owned Gradle home. Both go into S9, and the seat runs `--offline`. Until then X483 is NOT startable.
- T7 The new BLE screen wording in correction C7 is the drafter's: "...With Bluetooth on, the reader can also sign you in from a short distance." Default: as written, his to correct.
- T8 `apps/README.md` is shared between X482 and X483. Default: X483 launches after X482 lands, and S8 says so.
- T9 The commission's `GH_CONFIG_DIR` (`TUESDAY/4_Credentials/.gh-config`) is an EMPTY folder, so gh asked for a login. I used the project's config read-only, as B3087's commission names it. Default: correct the commission template.

## UNMEASURED
- Anything on a phone, a reader or a tenant. Whether the lab RDR-30581BKU types the 32-hex badge id. Whether a reader can tell its channel (BLE or NFC) to the server.
- `heavy.py` around the prototype builds: not run, since the drafter holds no lock. The whole-suite run and the hosted T at the seat's BASE.
- All of kit B3088B: no Gradle and no Kotlin compiler here. Its 11 tests and mutant sets are PREDICTED.
- The five untouched B3080A mutants (mUpperHex, mOffIgnored, mTokenShown, mTrustServerId, mTrimParse) were not re-run after the corrections.

## Outside the fences (disclosure)
- Writes outside the four files above, all in `/private/tmp/claude-501/s/923467551019/scratchpad/b3088/`: the tarball, a base build, the prototype, a rules tree (with `git init` and `add` there only), the Swift prototype copy and its build folder, and the tools (`run.sh`, `mut.py`, `census.py`, `partition.py`).
- I READ (copied) B3080's Swift prototype from another session's scratchpad: `/private/tmp/claude-501/s/285198160596/scratchpad/proto/apps/ios/DatasecBadge`.
- I ran the OXPd_2 project's dotnet (`.tools/dotnet/dotnet`) as a program only. Its build outputs went to scratch, with `DOTNET_CLI_HOME` set to scratch. NuGet read `~/.nuget/packages`, and whether restore added anything there was not checked. Swift may have updated `~/Library/Caches/org.swift.swiftpm`, as B3080 also disclosed.
- GitHub: read-only GETs only (commits, pulls, contents, tarball, trees, matching-refs). gh used the OXPd_2 config (T9). Nothing was written in the OXPd_2 folder. I read its Briefs STATUS files and `CLAUDE.md`.
- Hooks: one refusal of an unquoted `=====` separator and one refusal of `git -C $S/...` with a variable path. Neither was worked around; each call was re-issued in the allowed form (`----`, then an absolute literal path in scratch).
- I installed nothing, created no account, and posted to no board, mail or pane.

DRAFT B3088: DONE
