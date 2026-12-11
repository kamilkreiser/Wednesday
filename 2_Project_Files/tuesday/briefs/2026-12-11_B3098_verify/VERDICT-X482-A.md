# VERDICT X482 Reader A (commission B3098, shape B3075 Reader A), OXPd_2 kit B3080A, branch b3080a/x482-oxpd-native-app-scaffold

Reader A, model claude-opus-5-5. Window by `date`: Fri 11 Dec 2026 22:27:44 AEDT to 22:30:00 AEDT. Read verbs only: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`; lane `gate/`, `scratch/` (listing), `logs/` read; no build, no test, no git verb in the lane, nothing written under `!CODING`. Scratch: `/private/tmp/claude-501/s/973913537823/scratchpad/b3098a/` (pr.diff, ci.yml, four source files at the head).

Read whole: commission B3098; commission B3075; the stamped kit B3080A (75 lines, READ-WHOLE-BY-TUESDAY: DONE); its REBASE-RECEIPT; rulings B3089 (with ROUND-2); corrections B3088 (as quoted verbatim in the kit's S4, plus its header, MEASURED and Not-changed sections); B3090; B3091; drafter report B3080; STATUS X482 (last line `READY B3080A-X482: 82f82f3f8a5f700b62aff67c641912996c82c2be`); `OXPd_2/CLAUDE.md`; the full diff main...82f82f3f (918 lines, 37571 B, non-ASCII 0, NUL 0).

## 1. Subject, re-read by GET (22:28:03 to 22:28:06, re-checked 22:29:55 to 22:30:00)
- main `4d170877da41d66be265dd9cec59d6dc1908be72` (one parent d75190c1, "#312" Adapters OXPd 1.9 ...). Branch head `82f82f3f8a5f700b62aff67c641912996c82c2be`. Open PRs 0. Unchanged at the re-check.
- compare main...82f82f3f: ahead 1, behind 0, merge base 4d170877, 16 files, all `added`:
  - added 4 apps/README.md
  - added 5 apps/ios/DatasecBadge/.gitignore
  - added 17 apps/ios/DatasecBadge/Package.swift
  - added 52 apps/ios/DatasecBadge/README.md
  - added 54 .../Sources/BadgeCore/BadgeFlowModel.swift
  - added 75 .../Sources/BadgeCore/BadgeRegistration.swift
  - added 32 .../Sources/BadgeCore/BadgeSeams.swift
  - added 60 .../Sources/BadgeCore/ProximityRule.swift
  - added 78 .../Sources/BadgeCore/ScreenCopy.swift
  - added 69 .../Sources/BadgeFakes/Fakes.swift
  - added 80 .../Sources/BadgeScreens/BadgeScreens.swift
  - added 44 .../Sources/BadgeScreens/Palette.swift
  - added 98 .../Tests/BadgeTests/BadgeFlowTests.swift
  - added 44 .../Tests/BadgeTests/BadgeRegistrationTests.swift
  - added 51 .../Tests/BadgeTests/ProximityRuleTests.swift
  - added 59 .../Tests/BadgeTests/ScreenTests.swift
  (sum 822 = STATUS's "822 insertions".) Equal to the kit's OWNED PATHS (kit:37, 16 files, `A` only) and to the lane's `gate/owned_x482.txt` (16 lines) and `gate/diff2.txt` (16 `A` rows). Nothing outside `apps/`.
- Check-runs on 82f82f3f: total 4: rules, linux, secret-scan, windows, each `completed success` (11:16:09Z to 11:25:08Z). No CodeQL / Analyze run on the branch push.
- Commit: one, parent 4d170877, author | committer `kamil.kreiser@datasec.com.au | kamil.kreiser@datasec.com.au` (the repo's identity, as STATUS says). Subject exactly the kit's Step 7 subject.

## 2. Diff against the kit, rulings and corrections (item 1)
Every SPEC 1-10 item and every cell NA01-NA18 is present and matches the stamped kit (with C1-C16, ROUND-2 T4 and stamp corrections). Checked line by line, including: Package.swift targets/products (BadgeFakes not a product; only BadgeTests depends on it); `parse` by `utf8.elementsEqual`, no trim, no fold, nil/empty -> `.off`, else nil (ProximityRule.swift:303-321); allow table exactly the six true pairs (:325-336); outcomes in server order and `fromServerName` byte-exact, else `.failed` (BadgeRegistration.swift:170-198, server order confirmed against `PhoneBadgeContracts.cs` at the head); `BadgeId.isValid` 32 bytes 0x30-0x39/0x61-0x66; `make` rules; `description`/`debugDescription` = outcome name / `[token]`; the flow model's single calls and states; all 15 screen texts byte-equal to SPEC 6 incl. C7; palette hex values; screens layout values; `.gitignore` five lines; no `static var`, no `#if`, no `canImport`, no UIKit/AppKit/CoreNFC/CoreBluetooth, no `#Preview`, no asset. The replay/relay sentence is verbatim (P/README.md:46 of the file, diff line 96).

Changes none of them names (each disclosed by the seat in STATUS):
- F1 (Minor) P/README.md says "(chosen)" twice and "is chosen and mirrored" where SPEC 10 (kit:23) says "(ruled)" / "is ruled and mirrored"; doc comments say "the design's palette" / "a draft, open to correction". Cause: the kit's own Step 6 `words.py` check flagged "ruled"/"approved" (STATUS:36: 8 hits). Behaviour-neutral; the words stay true (no attribution). A kit-text vs kit-check conflict for the drafter template, not a seat fault.
- F2 (Info) Access widened beyond SPEC text: `AccessToken` has `public let value` and `public init(value:)` (BadgeSeams.swift:252-256); `ScreenCopy` and `RGB` have public inits. Needed so BadgeFakes and tests (other modules) can build values (STATUS:52). `public value` is not needed by anything in this diff; a future client in another module will need it. Reader B's to weigh; redaction of texts holds (NA14).
- F3 (Info) NA04 carries extra assertions beyond the kit's list (allCases counts 4/3; the strongest-to-weakest inclusion loop, ProximityRuleTests.swift:835-851). They pin SPEC 2's own sentence; they change no count.
- F4 (Info) Compile-first used `--build-tests` in addition (STATUS:34): stricter than the kit; 2 extra toolchain `ld: warning` lines recorded.

## 3. Every comment, README line and the commit message true at the head (item 2)
ASCII only (non-ASCII 0, NUL 0 over the whole diff). No seat id or B-number: `/usr/bin/grep -i -E 'X4[0-9]{2}|B3[0-9]{3}'` over the diff 0 hits; no person name (`kam` 0; control: `server` 49 hits).
- F5 (Minor) **P/README.md "the server's README names these limits" is FALSE at the head.** At 82f82f3f, `src/Datasec.Suite.SignIn/README.md` holds 0 lines with `replay|relay` (`/usr/bin/grep -c -i`; control `nfc-or-phone` 1), and it still says (line 145) "A Bluetooth Low Energy read is refused under every rule; whether it may count beside NFC is an open question." The sentence is Tuesday's ROUND-2 text, mandated verbatim (rulings B3089 ROUND-2; kit:23), and it becomes true only when X485 (kit B3088A) lands; X485's STATUS last line is `STOPPED: NEEDS TUESDAY ...` (mutant mBleUnderNfcOrPhone did not red predicted BG21). T5 lets either land first. Not the seat's error. For Tuesday: land X485 first, or land X482 with the PR body saying the pointer goes live with X485 (draft below says so). Not a Major because the limit itself is stated in full in this README; only the cross-reference is ahead of main.
- Checked true: "CI builds no Swift" (commit body) and apps/README.md "Nothing here is built by CI" (section 4 below); "the repository's rules job refuses a file holding a NUL byte" (`build/repo_rules.py:56` R7, `:376-377`; `R7_LISTED = ()` at `:129`, so an exception list exists but is empty: Info); "18 tests in 4 suites, 50 cases" (lane logs, section 5); "the server's seven registration outcomes ... in the server's order" (PhoneBadgeContracts.cs Enrolled..TimedOut); `ProximityEvidence` doc lines equal the server's evidence summaries; "The values are off ... nfc-or-phone-or-ble" with "its server half is a separate change" (true: server `PhoneBadgePolicy.cs` at the head parses three names and refuses others, its `Refused` text names three); ProximityRule doc "a phone's own reading never signs anyone in": true at the head (nothing signs in); BadgeFlowModel "A start while one is working returns at once and calls nothing": true (:137-139). "The plugin path is needed ... some builds fail" = drafter's 2 of 6 measurement.

## 4. CAN THE HOSTED CHECKS REACH THIS CHANGE?
`.github/workflows/` at 82f82f3f holds ONE file, `ci.yml` (sha 43e94374). Jobs: `linux` (ci.yml:24, ubuntu-latest; `dotnet restore/build/test/publish`, :41-87), `windows` (:89, windows-latest; dotnet, :106-120), `secret-scan` (:122, gitleaks over history, working tree and objects, :136-160+), `rules` (:239, `python3 -I -m unittest discover -s build/tests` :252-258 and `python3 -I build/repo_rules.py .` :260). `/usr/bin/grep -n -i -E 'swift|xcode|apps'` over ci.yml: 0 lines (control `dotnet` 17). **No job builds or tests the Swift package.** The hosted jobs reach the 16 files only as text: `rules` (RULES clean 1278 files, lane `logs/hosted/job-rules.log`) and `secret-scan` (whole-tree gitleaks). Hosted .NET total 6493 on both legs = main 4d170877's own 6493: the change added no hosted test. `swift` 0 in all three job logs.
So the Swift cells ran ONLY locally in the seat's lane on macOS: `logs/green2.log` (post-rebase, 21:48) "Test run with 18 tests in 4 suites passed after 0.498 seconds", 18 `Test NA..` pass lines, 0 failure marks (control: `mut2-mBleAllowed.log` 6); per-test cases NA01 3, NA02 3, NA03 6, NA05 8, NA07 5, NA12 6, NA13 3, NA16 5, NA17 2. Toolchain: the logs carry the `/Library/Developer/CommandLineTools` path but no `swift --version` line (0 files with "Apple Swift version" under logs/gate/scratch); the version is the seat's STATUS:32 print, "6.4.2 (swiftlang-6.4.2.1.9)", relayed. The kit did not require hosted Swift coverage (kit:39 "a macOS CI job" is OUT; drafter T3), so this is not a NO GO; the PR body says so.
- F6 (Info) CodeQL: no Analyze run on the branch push; default setup lists actions/csharp/python (receipt FOUND 7). Whether the PR or main adds a Swift analysis (and whether the ruleset's code-scanning requirement is met for `.swift` files) is UNMEASURED; Tuesday watches the PR's check list before merging (CLAUDE.md:54-57, :81).

## 5. Gates from STATUS against the kit (item 3): RELAYED, not re-run
- Green 18 tests / 4 suites / 50 cases: kit:30 predicts exactly this. Confirmed in the lane log (section 4).
- Selector `--filter ProximityRuleCells` 4 tests / 1 suite: kit:49 predicts this; `logs/selector2.log` "Test run with 4 tests in 1 suite passed".
- 8 mutants match: kit:49 predictions vs the failing test names in `logs/mut2-*.log` (my read): mBleAllowed NA04; mUpperHex NA07, NA08; mOffIgnored NA10; mTokenShown NA14; mTrustServerId NA08; mTrimParse NA03; mBleUnderNfcOrPhone NA04; mNewNameDropped NA02; each "18 tests in 4 suites failed". All equal the predictions, including the five pre-BLE mutants of stamp correction 5.
- Rules 1278 = 1262 + 16: kit S2 predicted 1272 = 1256 + 16 at d75190c1; main moved to 4d170877 (PR 312, 6 files more) and the Main moved rule (kit:52) applies; STATUS:30 1262 at 4d170877, hosted RULES clean 1278.
- Hosted: `HOSTED 82f82f3f...: PASS` (lane `logs/hosted/hosted3.out`), --total 6493 (main's own run re-read, S2's 6472 stale after main moved), other values as S2.
- Runner proof: STATUS:38 rc 1, `planted_control` failed, 19 tests; relayed.
- F7 (Info) Process: the seat's first push 15c19fa1 was on d75190c1 before it read the moved main; it rebased (no conflict), re-ran Steps 1, 4, 5 and force-pushed the branch with a lease (STATUS:24). Branch only; disclosed.

## 6. Who decided
No comment, README line, test name or commit line attributes a ruling to Kam or the product owner: `/usr/bin/grep -i -E 'kam|owner|ruled|ruling|approved|decid|chosen|choice|coordinator|tuesday'` over the diff gives 5 lines, all unattributed ("the server decides" x2, "(chosen)" x2, "is chosen and mirrored"). For the record, the BLE level's backing: `decision_queue.sh show datasec-oxpd-phone-app-ble-proximity-1211` prints `status: ruled`, `ruling: choice='b' ruled_ts=2026-12-11T20:41:34`, option b "Add BLE as a third admin level". Managed configuration and light only are Tuesday's Q-A4/Q-A5 (rulings B3089:14), which "(chosen)" does not misattribute. No misattribution: no Major.

## Findings summary
Blocker 0. Major 0. Minor 2 (F1 README wording "(chosen)" vs kit "(ruled)", caused by the kit's own words check; F5 the server-README pointer is false until X485 lands). Info 5 (F2, F3, F4, F6, F7).

## PR BODY
**Apps: iOS phone badge package, levels, set-up flow and screens over fakes**

What changed (16 added files, all under `apps/`, 822 lines; nothing else in the repository changes):
- `apps/README.md`: `apps/` holds the phone apps of sign-in flow 2; `ios/DatasecBadge` is the first part.
- `apps/ios/DatasecBadge`, a Swift package (tools 6.0, Swift 6 language mode, iOS 17 and macOS 14, no package dependency):
  - `BadgeCore`: the proximity levels mirrored from the server setting `Suite:PhoneBadge:Proximity` (`off` (also absent or empty), `nfc`, `nfc-or-phone`, `nfc-or-phone-or-ble`, byte for byte; anything else refused), strongest to weakest, and the evidence each allows (BLE only under `nfc-or-phone-or-ble`); the server's seven registration outcomes; the badge id rule (32 lower-case hex); a registration that keeps an id only when enrolled with a valid one; the sign-in, server and keeper seams; the set-up flow model; the copy of every screen. Token text is always `[token]`; registration text is the outcome name only.
  - `BadgeScreens`: the light palette with WCAG contrast ratios and the SwiftUI screens (centred column at most 480, one full-width primary action, system text styles).
  - `BadgeFakes` (not a product): fake sign-in, server and keeper, used by the tests only.

Tests (measured by the seat, relayed): Swift Testing cells NA01-NA18, `swift test` on this Mac's command-line tools (Swift 6.4.2, no Xcode): "Test run with 18 tests in 4 suites passed", 50 cases; `--filter ProximityRuleCells` 4 tests in 1 suite; a planted failing cell made the run fail (runner proof); eight mutants each failed exactly their predicted cells (mBleAllowed NA04, mUpperHex NA07+NA08, mOffIgnored NA10, mTokenShown NA14, mTrustServerId NA08, mTrimParse NA03, mBleUnderNfcOrPhone NA04, mNewNameDropped NA02). Build with warnings as errors: 0 warnings from any `.swift` file.

Hosted checks: rules, linux, secret-scan, windows all success on 82f82f3f. **No CI job builds or tests Swift** (`.github/workflows/ci.yml` runs .NET, gitleaks and the repository rules only): the hosted jobs see these files only as text (rules: clean, 1278 files; secret-scan: clean). The Swift tests ran only locally on macOS. The hosted .NET total is unchanged (6493, equal to main's). No CodeQL analysis ran on the branch push; whether one appears for Swift is not measured.

Limits:
- Tested on macOS only, NOT on an iPhone or an iOS simulator. No Xcode app target, no icon (the rules job refuses files holding a NUL byte), light only.
- The Bluetooth level is the weakest: the app sends a fixed badge id, so a captured id can be replayed and a relayed signal cannot be told from a phone at the printer. The app README points at the server's README for these limits; that server text arrives with the separate server change for `nfc-or-phone-or-ble`, which is not on main yet. Until it lands, the server on main refuses `nfc-or-phone-or-ble` and the server README still says a BLE read is refused under every rule.
- The screen wording is a draft, open to correction.

What is NOT wired: nothing talks to a server, signs anyone in, or uses a radio. Not built: the server route the app calls (registration) and the route that reads the site's rule; the HTTP client; the Microsoft sign-in library; NFC and Bluetooth transports; managed app configuration (how the app finds its server); a macOS CI job; CodeQL for Swift. Not run: iOS simulator, iPhone, VoiceOver, Dynamic Type sizes other than the default. Not deployed; not wired.

VERDICT B3098A: GO
