# REBASE RECEIPT B3089B for 2026-12-11_B3080A_SEAT-X482_oxpd-native-app-scaffold.md (kit B3080A, seat X482, with corrections B3088)
CHECKER: B3089 lane B (in-session Agent; commission `2026-12-11_B3089_KITS-B3088A-B3080A-CHECK_COMMISSION.md`, method of `2026-12-11_B3087_KITS-B3079AB-REBASE-AND-SLOTS_COMMISSION.md` Do 1-10) | MODEL: claude-opus-5-5
KIT sha256 c7ab3d2be5a65c19 at start (`shasum -a 256`, 21:05:38) and at end (21:09:33): unchanged, 73 lines, 25614 B (`wc -l -c`; the corrections file names the same 73 lines and 25614 B). The kit was not edited.
MEASUREMENTS AT MAIN: d75190c1e7227afe111e1ea7c033b2b7e3a359ed (`gh api -X GET repos/datasecau/OXPd_2/commits/main`, read at 21:04:35 and again at 21:09:33 AEDT, the same both times). Open PRs: 0 at 21:05:21 and at 21:09:33.
SLOTS DRAFT: `2026-12-11_B3080A_SEAT-X482_oxpd-native-app-scaffold.slots.draft.json` (sha256 fa1bd25f3844b625). No earlier draft existed (`ls | grep -i 'B3080A.*slots'` printed nothing), so no `cp -n` backup was made. S1, S5, S7 and READ-WHOLE are left as `TUESDAY`.
GH: every call used `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (ruling T9), with read-only GETs only.

## FOUND
1. **Do 1: PRs landed since the kit's base 49ed8c93.**
   - `compare/49ed8c93...main` gives ahead 2, behind 0, files 9. The two commits are 87793291 (#310) and d75190c1 (#311).
   - `pulls?state=all` lists 311 (merged 09:44:48Z, head b3068a/x477) and 310 (merged 09:25:46Z, head b3068b/x478) after 309. No other PR landed.
   - PR 310 changed 5 files: `A src/Datasec.Suite.Panel/CardSignIn/{CardSignInPage.cs,CardSignInStrings.cs,README.md}`, `M src/Datasec.Suite.Panel/States/README.md`, `A tests/Datasec.Suite.Panel.Tests/CardSignInPageTests.cs`.
   - PR 311 changed 4 files: `A src/Datasec.Suite.Identity/{ICardKeySource.cs,WorkpathCardBlobCodec.cs}`, `M src/Datasec.Suite.Identity/README.md`, `A tests/Datasec.Suite.Identity.Tests/CardBlobCodecTests.cs`.
   - Neither PR touches a path or anchor the kit cites (WHY, SPEC, CELLS, READ LIST, PARTITION, sidecar). The blobs are equal at 49ed8c93 and d75190c1 (contents GET `.sha`): `SB/PhoneBadgePolicy.cs` 2cf3ec29cc, `SB/PhoneBadgeContracts.cs` 437060f2f3, `build/repo_rules.py` 99229ead43, `.gitignore` 6fcdaf60f3, and `src/Datasec.Suite.SignIn/README.md` e911e1ad2b.
   - The kit's PhoneBadgePolicy anchors, printed at d75190c1 from the tarball: `:13` is the key, `:32-47` is the parse (off, nfc, nfc-or-phone, else `throw`), and `:50-60` is `Allows`, which takes BLE under no rule. All of these hold.
   - So no old-vs-new print is owed. The only kit text the PRs affect is state words (item 3).
2. **Census re-run at d75190c1.**
   - The tree (recursive, truncated false) has 1256 blob paths, and the tarball has 1256 files.
   - `^apps/` 0; `^src/` 678; `^(src|tests)/` 1134; `.swift|.kt|.kts|.gradle|.pbxproj` 0.
   - `DatasecBadge` is in 0 files (control `PhoneBadge` 6). `NA[0-9]+_` is in 0 files under `tests/` (control `BG[0-9]+_` 2).
   - `heads/b3080` has 0 refs, and so do `b3088`, `b3079a`, `b3079b` and `b3084` (control `heads/b3050a` 1). Open PRs: 0.
   - Root `.gitignore` lines 19-20 are `*.keystore` and `*keystore*`. The tree holds the same 3 `*KeyStore*` files as at 49ed8c93.
   - These equal corrections C1 and C13 exactly.
3. **State words** (`/usr/bin/grep -n -i -o -E` with the commission's words plus X479, X481, X483-X485, B3079, B3084A, B3088, `PR 31x`, `landed`, `not yet written`). The positive control is `grep -c X482` = 5.
   - kit:3 `49ed8c93` and kit:30 `49ed8c93`: corrected by C1 and C13, but C13's anchor is wrong (STAMP CORRECTION 1).
   - kit:31 "Open PRs 0": still true at 21:05 and 21:09, now at d75190c1.
   - kit:5 "live board": refers to the board, not a lane. Still true.
   - kit:6 "server half landed": PR 307 landed it. Still true.
   - kit:44 "open PR": an instruction. Still true.
   - kit:36 has two stale state words:
     - X477 and X478 have LANDED (PRs 311 and 310), so they are read-only fences, not live lanes (STAMP CORRECTION 5).
     - "B3079B not yet written at drafting" is corrected by C14.
   - kit:36 X480 is LIVE ("WORKING: Step 7 second push and hosted", 21:07:08; pane %2300; branch pushed).
   - X479 is LIVE ("WORKING: Step 2", pane %2306) and X481 is LIVE ("WORKING: Step 4 green", pane %2303). Neither has a branch.
4. **Partition (S8).** `python3 -I .../b3089b/tools/part.py` (sha256 11322a0ebc120f4d) checked X482's 16 owned paths against 8 lists: the 5+4 landed files of PRs 310 and 311, X480's kit (8) and its branch (8, the same), X479 (9), X481 (5, with K6a), X484 (8), X485 (5) and X483 (14). It also checked X482's own fences against its owned paths.
   - "RESULT partition: hits 1": `apps/README.md` <-> X483 (kit B3088B:25 owns it, M or A). This is the future conflict that ruling T8 already decides: X483 launches only after X482 lands.
   - Planted control: 4 planted paths gave "hits 6" (FIRED).
   - Near-miss control: 2 near misses gave 0.
5. **S2 hosted values** at d75190c1, from push run 48757001183, attempt 1, with all 7 check runs success.
   - Run 1 with T 6458 gave FAIL 4 and printed `every total line: ['total: 6472', 'total: 6472']`.
   - Run 2 with T 6472 gave `HOSTED d75190c1...: PASS`, rc 0, at 21:07:12.
   - Values: skipped 4/21, guard 50/51, unit/floor 168/168, RULES clean (1256 files).
   - So Step 7 uses `--total 6472` and `--rules 1272`.
6. **Lane B extra: correction OLD lines.** `python3 -I .../b3089b/tools/oldlines.py <kit>` checks 28 fragments across C1-C17.
   - Result: "26 found, 2 not found at the named line". The absent-fragment control stayed quiet.
   - The 2 misses are C13 and C17 (STAMP CORRECTIONS 1 and 2). Each is printed below, with its OLD text and the kit line.
   - C18 concerns the sidecar, not a kit line: launch-mode `stamp_check.py` now reads 47 claims, 47 measured. Its ids must be re-run after C1-C16 are applied, as C18 says.
7. **Lane B extra: T2, CodeQL for Swift.**
   - `gh api -X GET repos/datasecau/OXPd_2/code-scanning/default-setup` (21:08:18) returned `{"state":"configured","languages":["actions","csharp","python"],"query_suite":"extended","threat_model":"remote","updated_at":"2026-11-20T11:08:48Z","schedule":"weekly","runner_type":"standard","runner_label":""}`.
   - Swift is not in the list today. Main's push run carried exactly 3 Analyze runs (actions, csharp, python).
   - Whether default setup adds Swift once `.swift` files land is UNMEASURED beyond this read.
8. **T1 byte identity.**
   - `nfc-or-phone-or-ble` count: corrections file 9, kit B3088A 15 (plus 1 upper-case), kit B3088B 1.
   - The other variants are `nfc-or-ble-or-phone` (corrections 1, B3088A 2, B3088B 1) and `nfc-or-ble` (B3088A 1). By context they are negative-cell arguments (C10 NA03 in this lane). Lane A owns B3088A.
9. **stamp_check.py** (sha256 e96747ed7f451195). Both modes give rc 0 and the same claims line, `stamp_check: 47 claims, 47 measured, 0 not measured`.
   - Launch mode: READ-LIST 72305 B, 3 repo paths UNRESOLVED (advisory, expected).
   - Stamp mode (`STAMP_CHECK_REPO` = the d75190c1 tarball): READ-LIST 101565 B, cap 153600 B.
   - No unfilled-slot line was printed.
10. **S4** was assembled by program (`tools/build_slots.py`): the rulings file whole (12 non-blank lines, with line numbers), then C1-C18 verbatim with corrections-file line numbers 15-32. It carries **2 CONFLICT lines** (item 11).
11. **CONFLICTS for Tuesday (not resolved):**
   - CONFLICT: rulings:8 T4 says replay and relay are "NAMED LIMITS in the kit and README now". The corrections file and kit B3080A hold 0 lines naming replay or relay (control: kit B3088A 4). C8's new README LIMITS does not name them. Does T4 reach X482's README?
   - CONFLICT: corrections:28 C14 keeps X481's fence at "(its four paths are as listed)". Tuesday s559's ROUND-2 "B K6a = YES" (in kit B3079B's stamped S4) adds `tests/Datasec.Suite.Server.Tests/AgentRouteCellTests.cs` as X481's fifth owned path. There is no overlap with X482.

## TESTED / NOT TESTED
- TESTED (read or measured):
  - main and the compare; PR files; blobs at both shas; tree and tarball census; refs and branches; open PRs;
  - lane STATUS last lines; tmux panes; loadavg; swift version; xcode-select; the plugin dylib; `<lane>` absent;
  - hosted3 over main's push run; tool shas;
  - partition, old-lines and T1 counts; stamp_check in both modes; code-scanning default setup.
- NOT TESTED:
  - no Swift build or test (no prototype exists in this lane; the corrections' 18 tests / 50 cases are B3088's measurement, not re-run here);
  - the five untouched mutants;
  - heavy.py with swift;
  - anything on a phone or simulator;
  - whether CodeQL adds Swift.

## HOW
- Commands as printed in FOUND, with `date` in the same call.
- Controls that fired: `heads/b3050a` 1; `^src/` 678; `PhoneBadge` 6; `BG` 2; `x480` 3 in Briefs; the partition plants (6 hits); the absent-fragment control in oldlines.py; `grep -c X482` 5; the hosted3 first run with a wrong T printed DIFF.
- Scratch: `/private/tmp/claude-501/s/923467551019/scratchpad/b3089b/` (tree, tarball, hosted logs, tools part.py, oldlines.py, build_slots.py, inputs.json).
- Writes: only this receipt and the slots draft.

## STAMP CORRECTIONS
1. **C13 OLD not at kit:31.** C13 says OLD `at main 49ed8c93` is on line 31. It is not there (oldlines: found only on line [3]).
   - kit:30 reads: `## CENSUS (drafter, main 49ed8c93, recursive tree list of 1249 paths and the tarball)`
   - kit:31 begins: "`apps/` 0 paths (control `src/` 673); ..."
   - Proposed Stamp wording: apply C13 to kit:30 AND kit:31. kit:30 becomes "## CENSUS (drafter B3080 at 49ed8c93; re-measured by B3088 and by checker B3089B at main d75190c1: recursive tree list of 1256 paths and the tarball)". kit:31 becomes "control `src/` 678", with the rest as is ("Open PRs 0" still true at 21:09).
2. **C17 names line 66; the S4 slot is kit:67.** kit:66 is `- (S3) PANES AND SLOT: ____` and kit:67 is `- (S4) Q-ANSWERS: ____`. Proposed: apply C17's suggested text at kit:67 (the S4 slot). The suggested text says "C1-C16 applied"; add C18's sidecar re-run if Tuesday applies it.
3. **C3's span would delete a citation if applied literally.** C3's OLD runs from "values" ... to "allowed under no rule)" (kit:6). That span contains "`SB/PhoneBadgeContracts.cs` rules `Off, NfcOnly, NfcOrPhoneApproval`, evidence `NfcRead, BleRead, PhoneApproval` (", and C3's NEW text does not carry it.
   - Proposed: replace only "values `off` (also null or empty), `nfc`, `nfc-or-phone`, else refused" with C3's NEW sentence.
   - Replace only "(`BleRead` allowed under no rule)" with "(at BASE `BleRead` is allowed under no rule; kit B3088A adds rule `NfcOrPhoneOrBle`)".
   - Keep the PhoneBadgeContracts citation and the outcomes list.
4. **C14 lists X481 as four paths.** Per Tuesday s559's ROUND-2 K6a, kit:36's X481 fence should also name `tests/Datasec.Suite.Server.Tests/AgentRouteCellTests.cs`. This is CONFLICT 2, for Tuesday; there is no overlap either way.
5. **kit:36 shows landed lanes as live.** `**X477** src/Datasec.Suite.Identity/**, tests/Datasec.Suite.Identity.Tests/**; **X478** src/Datasec.Suite.Panel/CardSignIn/**, ...` are now LANDED: X477 is PR 311 (d75190c1) and X478 is PR 310 (87793291).
   - Proposed Stamp wording: "**X477** (LANDED PR 311) and **X478** (LANDED PR 310): their paths stay READ-ONLY fences, not live lanes. **X480** (kit B3069B) is LIVE (Step 7, branch pushed) and may land first: the Main moved rule applies."

CHECK B3089B: CORRECTIONS 5
