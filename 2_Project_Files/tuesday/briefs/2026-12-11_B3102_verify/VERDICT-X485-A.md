# VERDICT X485 Reader A (B3102A): GO (0 Blocker, 0 Major, 1 Minor, 9 Info)

Reader A, commission B3102 in the shape of B3075 (Reader A list), model Opus. Window: `date` Fri 11 Dec 2026 23:59:38 AEDT to Sat 12 Dec 2026 00:03:54 AEDT. Read verbs only. GitHub: `gh api -X GET` under the OXPd_2 project GH_CONFIG_DIR. Diff and head files read from a GET (compare diff, contents and tarball of 5155bb28) into my scratchpad, because the project checkout `2_Project_Files` does not hold 5155bb28 or 13932b52 (`git cat-file -t`: "could not get object info" for both). In the lane I read only `gate/`, `scratch/` (listed), `logs/`, `keep/` (listed). Nothing was built or run.

## Read whole
Commission B3102; commission B3075; kit B3088A (27714 bytes, Read tool, 62 lines, last line `READ-WHOLE-BY-TUESDAY: DONE`); `.REBASE-RECEIPT.md` (`CHECK B3089A: CORRECTIONS 3`); `2026-12-11_B3088_DRAFTER-REPORT.md` (`DRAFT B3088: DONE`); `2026-12-11_B3088A_X485_ANSWER-1.md`; STATUS `.../Briefs/2026-12-11_B3088A_X485_STATUS.md` (29 lines, last line `READY B3088A-X485: 5155bb289ec36aae5df336a060b9ee3359e572cb`); OXPd_2 `CLAUDE.md`.

## Subject by GET (23:59:44)
- `compare/main...5155bb289ec36aae5df336a060b9ee3359e572cb`: status ahead, ahead_by 1, behind_by 0, merge base `13932b520497dafbbefa115b69cb82ba9267233d`; `commits/main` = `13932b520497dafbbefa115b69cb82ba9267233d` (main has not moved since the seat's last read).
- Branch `b3088a/x485-oxpd-flow2-ble-third-level` head = `5155bb289ec36aae5df336a060b9ee3359e572cb`; one parent `13932b52...`; author and committer email `kamil.kreiser@datasec.com.au` both.
- Files (5), = kit OWNED PATHS and = `gate/owned_x485.txt`:
  - modified `src/Datasec.Suite.SignIn/PhoneBadge/PhoneBadgeContracts.cs` +36 -0
  - modified `src/Datasec.Suite.SignIn/PhoneBadge/PhoneBadgePolicy.cs` +67 -8
  - modified `src/Datasec.Suite.SignIn/README.md` +19 -7
  - modified `tests/Datasec.Suite.SignIn.Tests/PhoneBadgePolicyTests.cs` +1 -1
  - added `tests/Datasec.Suite.SignIn.Tests/PhoneProximityLevelTests.cs` +156 -0
- Check-runs on 5155bb28: windows completed success; rules completed success; secret-scan completed success; linux completed success. No CodeQL on a branch push (as the commission says).
- Open PRs: 1, #315 `b3084a/x484-oxpd-flow1-accessory-registration` 18b27713 (another lane; X484's fence in the kit's PARTITION holds no SignIn path; no overlap with these 5 files).

## 1. Diff against the kit, the rulings (S4) and ANSWER-1
Every hunk maps to SPEC 1-3 or CELLS:
- PBC: `NfcOrPhoneOrBle` appended after `NfcOrPhoneApproval` with no explicit number (so 4; the old 1-3 untouched; BG14 pins 1,2,3,4); doc as SPEC 1. `PhoneProximityVerdict { Taken = 1, NotAllowed, NotAPhoneBadge }` public. `public sealed record PhoneProximityDecision(Rule, Evidence, Verdict)`; `ToString()` = `Verdict + " " + (Enum.IsDefined(Evidence) ? Evidence.ToString() : "Unknown") + " under " + PhoneBadgePolicy.NameOf(Rule)` = SPEC 1; holds no badge id (three enum members only).
- PBP: `Refused` = exactly the SPEC 2 text; new `Parse` branch after `nfc-or-phone`, `Is(value, "nfc-or-phone-or-ble")` (ordinal, no trim), default `off` and every old branch unchanged (context lines); `Allows` gains one arm; the `NfcOnly` and `NfcOrPhoneApproval` arms are diff context, unchanged byte for byte; `Decide` = SPEC 2 order (`!Allows` -> NotAllowed; BleRead and not 32 chars of `0-9a-f` (null included) -> NotAPhoneBadge; else Taken), no throw path, id not stored; `NameOf` a switch with `unknown` default; private `IsPhoneBadgeId` implements the id form. Class and `Allows` docs updated to four names and the new arm (SPEC 2).
- SR: setting bullet gains the fourth name; proximity bullet gains the arm, `Decide` and `NameOf`; limits bullet `SR:145` replaced by the SPEC 3 sentence verbatim; the replay / relay / stale-tap / revocation / rolling-id limits added in plain words (SPEC 3).
- PPT: only line 36 (the BG03 literal) changed (T2 = a). BG04 (`PPT:46/49/52` BleRead = false) and L02 unedited.
- PLT: BG14-BG21 as CELLS: BG15 6 rows, BG17 7 rows, BG18 7 rows, 5 Facts = 25; synthetic id `a0a1...aeaf`; fakes and `TestClock` used unedited.
- Not named by the kit, Info only: (a) the `Parse` doc comment "three names" -> "four names" and the `Refused` summary "three" -> "four" (needed to stay true; SPEC 2 names only the class and `Allows` docs); (b) README adds "(an undefined evidence value prints `Unknown`)" and "(`unknown` for an undefined value)", both true of the code. No change outside SPEC in behaviour.

## 2. Comments, README and the commit message TRUE at the head
- PBC:16-20 (new rule doc), :37-67 (verdict, record, ToString docs): true of the code.
- PBP:3-10 class doc, :16-17 Refused, :27-30 Parse doc, :55-61 Allows doc, :70-76 Decide doc, :92 NameOf doc, the IsPhoneBadgeId doc: true of the code.
- SR:115-131 and SR:151-158: true. "The 5-second stale-tap guard" = `SignInOptions.MaxTapAge` default `TimeSpan.FromSeconds(5)` (SignInOptions.cs:18; SR:39). "registration ... unchanged": `PhoneBadgeRegistry.cs:65` checks only `Off`, so the new value enrols (BG20). SR:110-113 "The host does not use this part yet, and nothing reads `Suite:PhoneBadge:Proximity` yet": at the head no file outside `src/Datasec.Suite.SignIn/` and its tests names `PhoneBadgePolicy`, `Suite:PhoneBadge` or `PhoneProximity` except `apps/ios/DatasecBadge` (a mirror, its own README) (grep over the tarball; control: the SignIn files themselves listed).
- Commit message (equal to `gate/commit-message-x485.txt`, `diff` empty): each claim checked against the code: the new value and number 4; three old values and numbers unchanged; off the default; registration unchanged; refusal names four; Decide/NameOf as described; the README limits; "Telling a BLE read from an NFC read stays with the reader wiring" (SR:158); cells BG14-BG21, 25 cases; one BG03 line; "Nothing has run against a phone, an app, a reader or a tenant." All true.
- Attribution (KNOWN RECORD DEFECT check). Printed `decision_queue.sh show datasec-oxpd-phone-app-ble-proximity-1211`: status ruled, `choice='b'` "Add BLE as a third admin level", detail "a new lane makes a BLE read count when the admin picks it; weaker than a tap because BLE reaches beyond the printer", `ruled_ts=2026-12-11T20:41:34`. His note is not in the card record; `kam_rulings_today.sh 2026-12-11` (live board) prints at 20:40: "Decision datasec-oxpd-phone-app-ble-proximity-1211: b — Add BLE as a third admin level | note: the exisitng workpath app uses the phone app to use BLE as a proxy for card ID." The commit body says "The level was chosen by the project's owner on the live board; the value and verdict names were picked in planning and are open to the owner's correction." OXPd_2 `CLAUDE.md:3` names the owner as the product owner. TRUE: he chose option b (the level); the names `nfc-or-phone-or-ble`, `Taken/NotAllowed/NotAPhoneBadge` are the coordinator's (rulings T1) and the drafter's, which the body does not attribute to him. No README line, comment or test name attributes anything to him (python `re` over the 279 added lines for owner/board/ruling/coordinator/kam/kreiser/seat names: 0). Not a misattribution.
- Levels against option b and the note: the code makes BLE a third admin-chosen proximity level (fourth setting value beside `off`), taken only when the admin sets it, ordered weakest (option detail "weaker than a tap"); a BLE read must carry the 32-hex phone badge id the registry issues, i.e. BLE as a carrier of a card-like id (his note). The "weakest of the three" ordering beyond "weaker than a tap" (i.e. also weaker than phone approval) is the kit's design, stated in SR without attribution: consistent with his 17:49 words ("NFC is absolute, authentication is not bad alternative").
- ASCII and ids: non-ASCII in added lines 0, in the message 0; `X4nn` regex 0 / 0; `B3nnn` regex 0 / 0 (controls: `_X485_` and `b3088a/x485` fire X; `B3088A` fires B; `0x401` fires neither). No person name, no seat id, no B-number in the diff or message (`BG14`-`BG21` are cell ids).

## 3. Gates, RELAYED from STATUS (not re-run by this reader) against the kit and ANSWER-1
- Red-first (stub): failed 30 = BG03 5, BG14 1, BG15 6, BG16 1, BG17 7, BG18 7, BG19 1, BG20 1, BG21 1; BG04 green. = kit Step 3. (`logs/stub-test.log`: total 36, failed 30.)
- Green: SignIn.Tests 93 -> 118 (+25), failed 0, 0 warnings; BG04 and L02 unedited, green. = kit Step 4. (`logs/green3-test.log`: total 118 failed 0.)
- Mutants (`logs/mutants.out`, round 3 at 13932b52; per-mutant RED counts printed: mBleUnderNfc 4, mBleUnderNfcOrPhone 3, mNewDropsPhone 2, mNewAsNfcOrPhone 11, mOldMessage 11, mDecideSkipsRule 5, mBleNoShapeCheck 8, mUpperHexBle 1, mEvidenceHidden 1; each "undone: files equal keep/real True | git diff --quiet rc 0"): 8 of 9 = kit exactly; mBleUnderNfcOrPhone = {BG04, BG16, BG17 nfc-or-phone row}, = ANSWER-1's accepted measured set (kit's BG21 a drafting error; ANSWER-1's reason checked: BG21 compares `Decide` with the same policy's `Allows`, so an `Allows`-only mutant cannot red it).
- Whole run at BASE 13932b52: total 6524 = 6499 + 25, failed 0, skipped 4 (`logs/whole3-test.log`: total 6524 failed 0 succeeded 6520); RULES clean 1282 = 1281 + 1.
- Hosted 5155bb28: `logs/h3/hosted.out` last line `HOSTED 5155bb289ec36aae5df336a060b9ee3359e572cb: PASS` (run 48785604519; --total 6524 --rules 1282, skipped 4/21, guards 50/51, unit 168 floor 168, hardened scan). Check-runs re-read by GET: four success.
- The kit's Step 7 values (6497/1257) were for d75190c1; main moved twice (PR 312, PRs 313/314), and the seat re-derived T and rules from each new main's own push run as the kit's "Main moved" rule says. Consistent.

## FINDINGS
### Blocker
None.
### Major
None.
### Minor
- M1 `tests/Datasec.Suite.SignIn.Tests/PhoneBadgePolicyTests.cs:5` (unchanged line, in an owned file): class doc "The phone badge proximity setting: its three names, its refusal and what each rule takes as proximity." At the head the setting has four names. The kit's closed CELLS allowed only `PPT:36` to change, so the seat was right not to touch it; it is a drafting gap. Read as "the three names these cells cover" it is defensible; as written it now under-counts. Follow-up: a one-word fix in a later lane. Not blocking.
### Info
- I1 Commit wording deviates from kit Step 7 ("product owner", "coordinator") because `words.py` (Step 6, exit 0 required) counts both words; the seat used "the project's owner" and "picked in planning". Checked against the card: true (section 2).
- I2 Kit WHY gives the ruling as "20:40:28"; the card's `ruled_ts` is 20:41:34 and the board row with his note is at 20:40. Record time-stamps only; no product text carries either.
- I3 STATUS records NfcRead control lines 6 measured vs kit's 5 (the receipt's advisory explains: the drafter's census counted only lines matching its own pattern). No count depends on it.
- I4 STATUS records a MISS: the first commit df4c25d9 was pushed on 4d170877 while PR 313 had already landed; caught after the first hosted run, rebased to 13932b52 (no conflict), Steps 1, 4, 5 and hosted repeated; second push after push-by 23:30, READY before READY-by 00:30. Owned content of df4c25d9 and 5155bb28 identical per STATUS (not re-checked by this reader).
- I5 `Parse` doc and `Refused` summary wording changed (three -> four names) without a SPEC line naming them; required for truth (section 1).
- I6 `apps/ios/DatasecBadge/README.md:44` (not this lane's) says the Bluetooth level's "server half is a separate change": true before and after this lands; a later apps lane may point it at the landed server half.
- I7 Under the new level an `NfcRead` or `PhoneApproval` is Taken with any id (no id-shape check), per SPEC 2 (the shape check is BLE only). And per SR:158 the server cannot tell a BLE read from an NFC read through a keyboard-wedge reader: the protection that BLE never satisfies `nfc` or `nfc-or-phone` rests on the wiring labelling the evidence kind (named OUT in the kit and in SR). For Reader B.
- I8 Card `datasec-oxpd-ble-replay-relay-risk-1211` is OPEN (printed: `choice=None`, default a "Accept as named, rolling id later"). SR:153-157 and the commit body name replay and relay as limits bounded only by the admin's choice, the id form and the record; nothing claims them solved.
- I9 `hosted3.py` reads a repeated CodeQL `Analyze (...)` check name as "a job name twice" (seen on main 13932b52); a tool point for Tuesday, recorded in STATUS.

## PR BODY

**SignIn: BLE as the weakest phone badge proximity level, with a decision that names the proof**

What changed (library only, `Datasec.Suite.SignIn.PhoneBadge`; one commit `5155bb28` on main `13932b52`; 5 files):
- `PhoneProximityRule.NfcOrPhoneOrBle` (number 4), setting value exactly `nfc-or-phone-or-ble` under `Suite:PhoneBadge:Proximity`: the weakest level, taking an NFC read, an approval on the phone or a Bluetooth Low Energy read. `off` (also absent or empty, the default), `nfc` and `nfc-or-phone` and their numbers 1-3 are unchanged; their `Allows` arms are byte for byte as before. The refusal text now names the four values.
- `PhoneBadgePolicy.Decide(evidence, badgeId)` returns a `PhoneProximityDecision` (rule, evidence, verdict `Taken` / `NotAllowed` / `NotAPhoneBadge`) and never throws. A BLE read is taken only under the new level and only when its id is a phone badge id (exactly 32 lower-case hex characters). The record holds no badge id and prints as, for example, `Taken BleRead under nfc-or-phone-or-ble`. `PhoneBadgePolicy.NameOf(rule)` gives a rule's setting name.
- README (`src/Datasec.Suite.SignIn/README.md`): the new level, `Decide`, `NameOf`, and the limits below.
- Why: the owner chose on the live board (card option b, "Add BLE as a third admin level"; option detail "weaker than a tap because BLE reaches beyond the printer"; his note "the exisitng workpath app uses the phone app to use BLE as a proxy for card ID."). The value and verdict names are the coordinator's, open to his correction.

Cells: new `PhoneProximityLevelTests` BG14-BG21, 25 cases (BG15 6, BG17 7, BG18 7, five Facts), against the existing fakes and test clock; in `PhoneBadgePolicyTests` one line changed, the BG03 refusal literal. BG04 and L02 unedited.

Measured (seat's runs, relayed by the gate reader, not re-run by it):
- Red-first against stubs: 30 failed, exactly as predicted; BG04 green.
- Green: SignIn.Tests 93 -> 118, failed 0, 0 warnings.
- Mutants: 9, each reds a named set; 8 equal the prediction; `mBleUnderNfcOrPhone` reds {BG04, BG16, BG17 nfc-or-phone row}, the prediction's BG21 ruled a drafting error (BG21 compares `Decide` with the same `Allows`).
- Whole solution at main 13932b52: 6524 = 6499 + 25, failed 0, skipped 4; repo rules clean, 1282 files.
- Hosted on 5155bb28: linux, windows, rules, secret-scan success; totals 6524 per leg, skipped 4 / 21, guards clean, unit floor 168, hardened secret scan clean. CodeQL does not run on a branch push.

Limits (named, not solved):
- The BLE badge id is a fixed bearer value: a captured id can be replayed by any device that can make a reader type it, and a relayed signal cannot be told from a phone at the printer. Bounded only by the administrator choosing the level, by the id form, and by every decision naming BLE. The 5-second stale-tap guard bounds delay, not replay; revocation is the store's; a rolling id needs the app and the reader and is not built. The residual is on an open risk card with the owner (default: accept as named, rolling id later).
- Through a keyboard-wedge reader a BLE read and an NFC read both arrive as typed keys: which evidence kind a read is comes from the reader wiring, not from this code.
- Under the new level an NFC read or a phone approval is taken with any id (the id-form check is for BLE only).

NOT wired, NOT run: no route calls `Decide`; nothing reads the setting; no audit store writes the decision; no app, phone, reader, NFC, BLE radio or tenant has run against this. Telling a BLE read from an NFC read at the reader, the audit write, a rolling BLE id, the reader's range setting and the app's mirror are later lanes. Not deployed; not wired.

## VERDICT
GO: diff = kit SPEC 1-3, CELLS, rulings T1-T4 and ANSWER-1; five owned files only; every added comment, README line and the commit message true at 5155bb28; the owner attribution in the commit body matches the card (option b) and his note; four check-runs success by GET; relayed gates equal the kit with ANSWER-1. One Minor (PPT:5 "three names", outside the kit's allowed edit), nine Info.
VERDICT B3102A: GO
