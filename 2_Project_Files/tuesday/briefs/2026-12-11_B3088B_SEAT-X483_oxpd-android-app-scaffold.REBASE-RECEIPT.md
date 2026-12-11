# B3099 re-base receipt: kit B3088B (seat X483, OXPd Android app scaffold) against main 3192d246

Checker B3099, commission `2026-12-11_B3099_X483-REBASE-CHECKER_COMMISSION.md`, run Fri 2026-12-11 22:48:48 to 22:57:51 AEDT (both printed by `date`). Read-only; this receipt is the one file written. Kit `2026-12-11_B3088B_SEAT-X483_oxpd-android-app-scaffold.md` (63 lines) read whole with the Read tool. `gh auth status` (project GH_CONFIG_DIR): account kamilDatasec, active. Tree: tarball of 3192d24621bd9a7d5d2374b55628522080c082fb extracted in my scratchpad.

## 1. Frozen facts in the kit, against main 3192d246
FOUND / HOW: `gh api` commit, compare, trees, pulls; tarball files.
- Main: `branches/main` = 3192d24621bd9a7d5d2374b55628522080c082fb; one parent 4d170877da41d66be265dd9cec59d6dc1908be72; subject "Apps: iOS phone badge package, levels, set-up flow and screens over fakes (#313)"; 16 files, all `added`, all under `apps/` (apps/README.md + 15 under apps/ios/DatasecBadge/). compare d75190c1...3192d246: ahead 2, behind 0: PR 312 (4d170877, X480 branch b3069b, 8 files under src/tests Oxpd1/Server) and PR 313 (X482).
- Recursive tree at 3192d246: 1278 blobs, truncated=false; at d75190c1 (control, same instrument): 1256. `^apps/` 16, `^apps/android/` 0, `^src/` 682, `.kt|.kts|.gradle` 0 (control `.swift` 13).
- Open PRs: 0 (control: closed list prints 313, 312, 311, 310, 309 with merged_at).
- kit:1 "this Mac has no Gradle and no Kotlin compiler": FALSE now. Gradle 9.9.4 staged 22:05-22:15 by B3095 (section 8); `which gradle kotlinc`: both "not found" (PATH), so the binary exists only by absolute path. Correction 1.
- kit:3 "drafter B3088 at main d75190c1 ... 1256 blob paths": TRUE as dated history (re-measured 1256); BASE is now 3192d246 with 1278. Correction 2.
- kit:4 "`AA` = `apps/android/DatasecBadge` (all NEW)": TRUE (`apps/android` absent: `ls` "No such file or directory"; control `apps/ios` present).
- kit:6 "This Mac at 20:55:15 ... Absent: gradle, any Kotlin compiler, `~/.gradle`, `~/.m2`": TRUE as dated history. Now: `~/.m2` absent; `~/.gradle` EXISTS (created 11 Dec 22:10, holds only `.tmp`, `native`, `notifications`), inside B3095's run window although B3095 reports it absent (info only; no kit text depends on it).
- kit:7 `build/repo_rules.py:109` `R5_EXTENSIONS` holding `.jar`: TRUE at 3192d246 (line 109, `.jar` listed). Root `.gitignore` ignores `out/` (line 4) and no `build`, `.gradle`, `.kotlin` line (grep -i 0; control `out/` 1): TRUE.
- kit:16 "EXACTLY the texts of `X482K` SPEC 6 plus correction C7": the stamped X482K line 19 ALREADY contains C7's `.ready(.nfcOrPhoneOrBle)` entry; landed `apps/ios/DatasecBadge/Sources/BadgeCore/ScreenCopy.swift` holds the same texts (23 distinct quoted strings each side; the only diff is the landed BLE body split as `"... on this phone." + " With Bluetooth on, ..."`, the same text). Wording risk of a double entry: Correction 4.
- kit:18 SPEC 8 conditional on `apps/README.md` "ONLY if that file exists at BASE; else created": now resolved: it EXISTS (section 2). Correction 5.
- kit:25 "`apps/README.md` as SPEC 8 says (M or A). 14 files": 14 TRUE (5+1+5+2+1 by program, s8.py prints `x483 owned 14`); the letter is now `M`, so 13 `A` + 1 `M`. Correction 6.
- kit:26 PARTITION: "X482 `apps/ios/**` (and `apps/README.md` while X482 is live: then S8 rules)": FALSE, X482 LANDED (PR 313 merged 2026-12-11T11:44:34Z). "X480 ... their owned lists": X480 LANDED (PR 312, 10:40:24Z), not a live lane. X486 (kit B3097A, live: its STATUS last line "WORKING: Step 1 ... 22:49:15 AEDT") is NOT named; its paths sit inside the X479 fence. "0 hits except `apps/README.md` against X482": at 3192d246 0 hits against every live lane (section 7). Correction 7.
- kit:37 / kit:39 "S2's count + the added files", "`--rules` + added files": the add count is 13, not 14 (section 4). Correction 8.
- kit:39 "`--total` unchanged": TRUE in effect: ci.yml has 0 `gradle|kotlin|apps/` lines (control `dotnet` 17), so no hosted job builds the module.
- No frozen sentence says "X482 live / in flight / not landed" except kit:26 (above). Rules counts and totals: only kit:3 (1256) and the S2 slot (empty).

## 2. Owned paths vs main 3192d246
FOUND: of the 14 owned paths only `apps/README.md` exists at main; the 13 under `apps/android/DatasecBadge/` do not (`apps/android` absent). `apps/README.md` at main (blob 629049c8aec726589bffbf65450c202f0999a4b1 by contents API and `git hash-object`, 214 bytes, 4 lines):
```
     1	# Phone apps
     2	
     3	`apps/` holds the phone apps of sign-in flow 2. `ios/DatasecBadge` is the first part: the iOS app's Swift package.
     4	Nothing here is built by CI or shipped, and signing keys never enter the repository.
```
It is X482K SPEC 10's "one short section" (`# Phone apps`). The seat must MODIFY it: one line added after line 4, naming `android/DatasecBadge`, no existing line changed (diff `M`, +1 -0). Line 4 stays true for the Android module (CI builds no Gradle). Correction 5/6. The kit's PARTITION names X482's paths as a live lane; they are a LANDED read-only fence now (`apps/ios/**`, 15 files, plus `apps/README.md` lines 1-4). Correction 7.
NOT TESTED: what line text the seat will write.

## 3. REFUSE AT ONCE / Step 0 read on a correct stamp at 3192d246
- `<lane>` exists: absent (`ls` "No such file or directory"; control `.tools` lists b3097a-x486 etc.). Does not fire. TRUE.
- `matching-refs/heads/b3088b` not 0: 0 (control `heads/b3050a` 1). Does not fire.
- `apps/android/` present at BASE: absent. Does not fire.
- `java -version` / offline resolution: not measured here (no Gradle run, per commission).
- "S9's Gradle folder, version or sha256 not as S9 states": the sha256 is of the downloaded ZIP, which lives only in B3095's session scratchpad (`/private/tmp/claude-501/s/973913537823/scratchpad/dl/gradle-9.9.4-bin.zip`, present at 22:52:30, 135071037 bytes; a scratchpad may be cleared). The seat cannot re-measure it from the unzipped folder, so a correct state can trip this bullet. Correction 9.
- Step 1 "PRIOR WORK as kit B3080A Step 1" = "an open PR or branch on an owned path: STOP" (B3080A:46). FIRES on a correct state: branch `b3080a/x482-oxpd-native-app-scaffold` still exists (head 82f82f3f, the merged PR 313's branch); compare 3192d246...branch: diverged, ahead 1 behind 1, 16 files including `apps/README.md`. Correction 10.
NOT TESTED: the seat's `java -version` under JAVA_HOME.

## 4. S2 BASE values
Run `gh api -X GET repos/datasecau/OXPd_2/actions/runs?head_sha=3192d246...&event=push`: total_count 1, run 48775900605 `ci`, created 11:44:37Z; `in_progress` at 22:49:17, `completed success` at 22:57:51 (printed by `date`). Job logs (`gh api --allow-escape-sequences .../actions/jobs/<id>/logs`; `gh run view --log` refused while in progress):
- linux (149951577566, success 11:53:21Z): `total: 6493` (twice), `failed: 0`, `skipped: 4`; GUARD clean (50 files) and (48 files; edition oxpd1).
- windows (149951578095, success): `total: 6493` (twice), `failed: 0`, `skipped: 21`; GUARD clean (51 files) and (49 files; edition oxpd1).
- rules (149951578030, success 11:44:52Z): `UNIT-TEST FLOOR: ran 168, floor 168`; `RULES: clean (1278 files)`.
- secret-scan (149951577986): success.
- Control: main 4d170877's push run 48765884654 (same instrument): linux 6493/skipped 4/GUARD 50, 48; windows 6493/skipped 21/GUARD 51, 49; ran 168 floor 168; RULES clean 1262. Equal to VERDICT-X482-A section 4/5 (6493; RULES 1278 = 1262 + 16).
Predicted Step 7: total 6493 + 0 = 6493 (no CI job builds Kotlin). Rules 1278 + 13 = 1291 (the 13 `A` files; `apps/README.md` is `M`, adds 0; 1262 + 16 = 1278 confirms the rules count is the tracked-file count). Kit's own "+ the added files" read as 14 would give 1292: wrong.

## 5. S3 PANES AND SLOT (22:49:46 and 22:49:54 AEDT)
- `tmux list-panes -a | wc -l`: 15.
- Pane titles naming x483 or b3088b: 0. Control x486: ALSO 0 (control did NOT fire): pane titles hold task names, not seat ids (`Tuesday seat boot and brain load`, `OXPd_2 flow1 card trigger fix`, `OXPd_2 flow1 accessory registration`, `OXPd_2 flow2 BLE third level`, `OXPd flow1 card report callback`, 10 x `KamilsMacStudio`). Working substitute: titles naming `android` 0, control `oxpd` 4. So: no Android lane pane.
- `sysctl -n vm.loadavg`: `{ 8.12 15.89 15.99 }`.
- `matching-refs/heads/b3088b`: 0; control `heads/b3050a`: 1.
- `<project>/.tools/b3088b-x483`: absent; control `.tools` x486 entries 1 (b3097a-x486).
- x483 names in `<project>/1_Project_Definition/Briefs`: 0; control x486: 2.

## 6. S6 TOOLS-SHA (22:49:54)
`shasum -a 256 | cut -c1-16` in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a`: clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421. All four equal the expected values; no finding.

## 7. S8 SHARED FILES
`apps/README.md` at main: EXISTS, 4 lines, 214 bytes, blob 629049c8aec726589bffbf65450c202f0999a4b1. X482: LANDED (PR 313), not live.
Program `/private/tmp/claude-501/s/947379967295/scratchpad/s8.py` (exact path or folder-prefix overlap) over X483's 14 owned paths against the live lanes' OWNED lines, abbreviations expanded from each kit: X481 B3079B:23 (4 paths), X484 B3084A:36 (8), X485 B3088A:23 (5), X486 B3097A:25 plus the X479 nine it keeps (B3079A:30; 9 distinct). Result `TOTAL HITS 0`. Planted run (an extra lane owning `apps/README.md`): `PLANT ... hits 1`, `TOTAL HITS 1` (fired). Live state of the lanes by their STATUS last lines: X481, X484, X485, X486 WORKING; X479 READY 638ec6f1 (not merged; branch b3079a present); X480 and X482 landed.

## 8. S9
B3095 report read whole (last line `STAGE B3095: DONE`). Its S9 TEXT, verbatim:
(S9) GRADLE: folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/gradle/gradle-9.9.4` (binary `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/gradle/gradle-9.9.4/bin/gradle`), version 9.9.4 (the current stable on gradle.org, released Dec 10, 2026); sha256 of `gradle-9.9.4-bin.zip` as gradle.org states it `b2e9488498a2495d12f499d55c9a16fc48b1961ef051d384e13276e333de9f9b`, measured `b2e9488498a2495d12f499d55c9a16fc48b1961ef051d384e13276e333de9f9b` (equal); Gradle home `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/gradle-home-x483`, which also holds `init.d/repositories.gradle.kts` supplying `mavenCentral()` to every build run with this home, because SPEC 1's build files declare no repository and SPEC 1 stays exactly as written; Kotlin plugin `org.jetbrains.kotlin.jvm` version `2.5.0`; `JAVA_HOME=/opt/homebrew/opt/openjdk@17`. Offline proof: `JAVA_HOME=/opt/homebrew/opt/openjdk@17 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/gradle/gradle-9.9.4/bin/gradle -p <scratch warm-up of SPEC 1> --gradle-user-home /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/gradle-home-x483 --project-cache-dir <fresh scratch dir> --offline --no-daemon test` -> rc 0, `BUILD SUCCESSFUL in 4s`, test results `tests="1" skipped="0" failures="0" errors="0"`. A clean copy running the seat's Step 2 command (`compileKotlin compileTestKotlin -Pkotlin.compiler.allWarningsAsErrors=true test`, offline, another fresh project cache) also gave `BUILD SUCCESSFUL in 4s` with tests 1, failures 0.
`ls` (22:49:54): `tools/gradle/` holds `gradle-9.9.4` (bin: gradle, gradle.bat; lib: 122 entries naming 9.9.4; init.d, LICENSE, NOTICE, README), 147M. `tools/gradle-home-x483/` holds .tmp, caches, daemon, init.d, kotlin-profile, native, notifications, workers, 222M; `init.d/repositories.gradle.kts` 358 bytes; `caches/modules-2/files-2.1` lists org.jetbrains.kotlin, org.jetbrains.kotlin.jvm, org.junit.jupiter, org.junit.platform among others. Both exist and are non-empty. Gradle NOT run.
Conflict: the S9 clause "because SPEC 1's build files declare no repository and SPEC 1 stays exactly as written" contradicts Tuesday s563's S1 ruling (SPEC 1 adds `repositories { mavenCentral() }`). OPEN QUESTION Q1.
NOT TESTED: `-Pkotlin.compiler.allWarningsAsErrors=true` actually being honoured by the Kotlin plugin (B3095's run printed no warnings, so it neither proves nor disproves it).

## 9. Frozen rules against each other (checklist 13/14 read whole)
HOW: every backticked and quoted literal in kit:10-21 plus the X482K SPEC 6 screen strings and the Step 7 subject, 131 lines, in `/private/tmp/claude-501/s/947379967295/scratchpad/spec_literals.txt`.
- `words.py --control`: `CONTROL FIRED: 13 of 13`. `words.py` over the literals: `WORDS: clean (1 files)`, every class 0, non-ASCII 0. (KDoc "the server decides": not matched by `decided`; README limits need no banned word.)
- X4nn regex: 5 hits, all the kit's own alias `X482K` (kit-side text, never repository text; `grep -i -c x482k` 4 lines + 1 cross-quote fragment holding it). B3nnn 0. Client-id/tenant/secret regex 0. Controls: `_X483_` and `b3088b/x483` fire X4nn; `B3088B` and `b3088b/x483` fire B3nnn; `let clientId = "x"` fires cred; `0x41`, `0x401` fire none.
- No person names in SPEC literals (words.py ban list 0).
- No file outside OWNED: SPEC needs none; Gradle's `build/`, `.kotlin/` fall under SPEC 8's `AA/.gitignore`, `.gradle/` is redirected to `<lane>/gradle-project`.
- `object` holding a `var`: SPEC 3 `object BadgeId` and SPEC 6 `object ScreenText` hold none; SPEC 7 counters are in classes. No clash.
- Mutant set vs frozen cells: each mutant maps to a cell in AN01-AN11 (mUpperHex -> AN06, AN07 mirrors X482's measured NA07, NA08). No clash.
- SPEC 1 vs S1 ruling: SPEC 1 as frozen declares no repository; Tuesday ruled it adds one. Correction 3.
- Note (not a SPEC need): a Kotlin escape `\x20`-style literal would hit the words.py seat-id class; SPEC does not require one.
Result: no SPEC line needs a banned shape.

## PROPOSED SLOT VALUES
- (S2) BASE: main 3192d24621bd9a7d5d2374b55628522080c082fb (parent 4d170877, PR 313); its push run 48775900605 completed success 22:57:51: hosted total 6493 on linux and windows, skipped linux 4 / windows 21, unit ran 168 floor 168, GUARD linux 50 + 48 (oxpd1), windows 51 + 49 (oxpd1), RULES clean (1278 files). Instrument: `actions/runs?head_sha=...&event=push` and the four job logs.
- (S3) PANES AND SLOT: 15 panes (22:49:46); 0 titles naming x483/b3088b/android (titles carry task names, not seat ids: control x486 0, control `oxpd` 4); loadavg { 8.12 15.89 15.99 }; heads/b3088b 0 (control heads/b3050a 1); `<lane>` absent; x483 in Briefs 0 (control x486 2). Instrument: tmux, sysctl, gh matching-refs, ls.
- (S6) TOOLS-SHA: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a`; clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421. Instrument: shasum -a 256.
- (S8) SHARED FILES: `apps/README.md` EXISTS at BASE (4 lines, 214 bytes, blob 629049c8); X482 LANDED (PR 313), not live; the seat adds one line after line 4 (`M`, +1 -0). Live lanes X481, X484, X485, X486 (+X479's nine) vs OWNED: 0 hits, planted control fired. Instrument: contents API, s8.py.
- (S9) GRADLE: the B3095 S9 TEXT verbatim (section 8), with Q1's clause.

## CORRECTIONS
1. kit:1 OLD "the drafter could not compile a line of it (this Mac has no Gradle and no Kotlin compiler; see WHY)". NEW "the drafter could not compile a line of it (this Mac had no Gradle at drafting; S9's staged Gradle 9.9.4 compiled only a one-test warm-up of SPEC 1, never SPEC 2-8)". Source: B3095 report line 7; `which gradle` "gradle not found" (PATH only).
2. kit:3 WHY header: keep, and add "Re-measured at main 3192d246 (PRs 312, 313 landed since): recursive tree 1278 blob paths; `^apps/` 16; `^apps/android/` 0." Source: section 1 tree counts.
3. kit:11 SPEC 1 `AA/badge-core/build.gradle.kts`: add "`repositories { mavenCentral() }`" after the plugin line (Tuesday s563's S1 ruling, recorded in the B3099 commission lines 17-19; B3095:13 and TESTED 5 proved this form offline against the same home).
4. kit:16 OLD "EXACTLY the texts of `X482K` SPEC 6 plus correction C7 (the `Ready(NFC_OR_PHONE_OR_BLE)` copy)". NEW "EXACTLY the texts of `X482K` SPEC 6, which already holds C7's `Ready(NFC_OR_PHONE_OR_BLE)` entry (once; the landed `apps/ios/DatasecBadge/Sources/BadgeCore/ScreenCopy.swift` at BASE carries the same texts)". Source: X482K line 19; landed ScreenCopy.swift:47-49.
5. kit:18 SPEC 8 OLD "one line added under the section kit X482's SPEC 10 writes, naming `android/DatasecBadge`, ONLY if that file exists at BASE; else created with the X482 text plus that line (S8 says which)". NEW "it exists at BASE (4 lines, `# Phone apps`): add ONE line after its line 4 naming `android/DatasecBadge`; change no existing line (diff +1 -0)". Source: section 2 cat -n.
6. kit:25 OLD "and `apps/README.md` as SPEC 8 says (M or A). 14 files." NEW "and `M` `apps/README.md` (SPEC 8). 14 files: 13 `A`, 1 `M`." Source: section 2; s8.py count 14.
7. kit:26 PARTITION OLD "**X482** `apps/ios/**` (and `apps/README.md` while X482 is live: then S8 rules)" NEW "**X482 LANDED** (PR 313, BASE): `apps/ios/**` and `apps/README.md` lines 1-4 read-only". Add "**X480 LANDED** (PR 312): its paths read-only at BASE" in place of X480 as a lane, and "**X486** (kit B3097A, live) its OWNED as B3097A:25 prints them, inside the X479 fence". OLD "0 hits except `apps/README.md` against X482, named here" NEW "0 hits against the live lanes X481, X484, X485, X486 (+X479's nine) at 3192d246 (checker B3099, planted control fired)". Source: PRs 312/313 merged_at; STATUS last lines; section 7.
8. kit:37 OLD "clean at S2's count + the added files" and kit:39 OLD "`--rules` + added files". NEW "clean at S2's count + 13 (the `A` files; `apps/README.md` is `M`)" and "`--rules` S2's count + 13" (= 1278 + 13 = 1291 at S2 as measured). Source: section 4 (1262 + 16 = 1278 on the X482 landing).
9. kit:29 REFUSE OLD "S9's Gradle folder, version or sha256 not as S9 states". NEW "S9's Gradle folder or version not as S9 states (the sha256 is the staging's record of the zip, not re-measured by the seat)". Source: section 3 (zip only in B3095's session scratchpad).
10. kit:33 Step 1 OLD "PRIOR WORK as kit B3080A Step 1." NEW "PRIOR WORK as kit B3080A Step 1, except that branch `b3080a/x482-oxpd-native-app-scaffold` (head 82f82f3f, PR 313 merged) is landed work, not prior work, and does not STOP." Source: compare 3192d246...b3080a branch: 16 files incl. `apps/README.md`; B3080A:46 "an open PR or branch on an owned path: STOP".

## OPEN QUESTIONS
- Q1 (S9 text vs S1): the S9 TEXT's clause "because SPEC 1's build files declare no repository and SPEC 1 stays exactly as written" is false once Correction 3 applies. Default: stamp S9 verbatim and append "(S1 supersedes this clause: SPEC 1 declares `mavenCentral()`; the init script stays as a second source)".
- Q2 (S3 pane check): pane titles carry task names, not seat ids, so the x483/b3088b title count has no firing control. Default: S3 records the `android` title count (0, control `oxpd` 4) beside it.
- Q3 (`~/.gradle` created 22:10 during staging although B3095 reports it absent): default: info for Tuesday, no kit change (the seat passes `--gradle-user-home`).

CHECK B3099: CORRECTIONS 10
