# VERDICT X485 Reader B (commission B3102 on the B3075 shape; adversarial security). Written after `date` Sat 12 Dec 2026 00:00:54 AEDT

Inputs read whole: B3102, B3075, kit B3088A (stamped, READ-WHOLE-BY-TUESDAY: DONE), its REBASE-RECEIPT (CHECK B3089A: CORRECTIONS 3), the B3088 DRAFTER-REPORT, ANSWER-1 (s563), the seat STATUS (last line `READY B3088A-X485: 5155bb289ec36aae5df336a060b9ee3359e572cb`). The project CLAUDE.md rules were taken as given in the commission. Repo reads: git read verbs (diff, show, log, grep) only, in the lane clone at 5155bb28. GitHub: `gh api -X GET` only, under the project GH_CONFIG_DIR. No build and no test was run. Every figure below marked RELAYED comes from STATUS and was not re-run.

## Subject (GET, after `date` Fri 11 Dec 2026 23:59:47 AEDT)
- compare main...5155bb28: status ahead, ahead_by 1, behind_by 0, merge base 13932b520497dafbbefa115b69cb82ba9267233d; main = 13932b52 (same).
- Files (5, all equal to the kit's OWNED list):
  - modified src/Datasec.Suite.SignIn/PhoneBadge/PhoneBadgeContracts.cs +36 -0
  - modified src/Datasec.Suite.SignIn/PhoneBadge/PhoneBadgePolicy.cs +67 -8
  - modified src/Datasec.Suite.SignIn/README.md +19 -7
  - modified tests/Datasec.Suite.SignIn.Tests/PhoneBadgePolicyTests.cs +1 -1
  - added tests/Datasec.Suite.SignIn.Tests/PhoneProximityLevelTests.cs +156 -0
- Branch b3088a/x485-oxpd-flow2-ble-third-level = 5155bb289ec36aae5df336a060b9ee3359e572cb. Commit parent 13932b52; author and committer kamil.kreiser@datasec.com.au.
- Check-runs on 5155bb28: windows completed success; rules completed success; secret-scan completed success; linux completed success. There is no CodeQL on a branch push, as the commission says.
- Open PRs: 1, #315 b3084a/x484 (X484's lane, not this one).

## Decision card (printed by decision_queue.sh show)
- `datasec-oxpd-phone-app-ble-proximity-1211`: status ruled, choice 'b' "Add BLE as a third admin level", detail "a new lane makes a BLE read count when the admin picks it; weaker than a tap because BLE reaches beyond the printer", ruled_ts 2026-12-11T20:41:34+11:00. The card output holds no note text; the kit quotes the note as "the exisitng workpath app uses the phone app to use BLE as a proxy for card ID".
- `datasec-oxpd-ble-replay-relay-risk-1211`: status **open**, choice None (default a, "Accept as named, rolling id later").
- Commit body against the card: "The level was chosen by the project's owner on the live board; the value and verdict names were picked in planning and are open to the owner's correction." This is TRUE to the card (choice b is ruled). It quotes no one, and it attributes the names to planning, which is right: T1 is Tuesday's ruling. None of the added product text (comments, README, test names) quotes or attributes a ruling to the owner. I checked with grep over the diff for `owner|kam|ruled|ruling|accept|solved|closes|mitigat|prevent` on added lines: 0 hits (control `weakest`: 4 hits). **No misattribution.**
- The levels against option b: PBC's new doc reads "the weakest level, since a Bluetooth signal reaches beyond the printer", which matches the option detail. The BLE read carries the badge id, typed like a card number (README), which matches "BLE as a proxy for card ID". The diff and the card agree.

## Reader B first jobs (B3102)
1. **Level ordering and enforcement** (PhoneBadgePolicy.cs at 5155bb28):
   - The `Allows` arms are `NfcOnly => evidence == NfcRead`; `NfcOrPhoneApproval => NfcRead or PhoneApproval`; `NfcOrPhoneOrBle => NfcRead or PhoneApproval or BleRead`; `_ => false` (Off, and any undefined rule). The two old arms are unchanged byte for byte (the diff only adds lines).
   - `Decide` (new) first runs `if (!Allows(evidence)) -> NotAllowed`. A BleRead under `nfc` or `nfc-or-phone` is therefore NotAllowed. Under off, every evidence is NotAllowed, and so are undefined evidence values (0, 99).
   - Pinned by BG04 (unedited: three BleRead rows false), BG16 (only `nfc-or-phone-or-ble` allows BleRead; the ladder only grows) and the BG17 rows for nfc-or-phone, nfc and off with BleRead.
   - mBleUnderNfcOrPhone reds BG04, BG16 and BG17 (nfc-or-phone row). mBleUnderNfc reds BG04, BG16, BG17 (nfc row) and BG19. Both are RELAYED from logs/mutants.out, which I read.
   - **Within this library, a weaker proof cannot satisfy nfc or nfc-or-phone.** The limit is that the evidence KIND is the caller's word; see Minor M2.
2. **Defaults and parsing**:
   - `Parse` (PBP:31-54): null or empty gives Off (the feature serves nothing, and Allows refuses everything). Exact ordinal `off`, `nfc`, `nfc-or-phone` and `nfc-or-phone-or-ble` map to their rules. Anything else throws `ArgumentException(Refused)`: mis-cased, padded, unknown or out-of-range values are refused, never mapped to a level.
   - So the missing-value default is Off, which is closed (no phone proof is taken at all). It does not fall back to a looser level, and nothing silently selects the BLE level.
   - BG03 (5 rows) and BG15 (6 rows: upper-case, leading space, trailing space, `nfc-or-ble-or-phone`, `nfc-or-ble`, `ble`) pin this.
   - Enum order: `NfcOrPhoneOrBle` is appended as 4, and 1-3 are unchanged (BG14 pins 1,2,3,4). I searched `src/` and `apps/` at 5155bb28 for PhoneProximityRule, PhoneProximityEvidence, PhoneBadgePolicy and Decide outside the two contract files. The only use is `PhoneBadgeRegistry.cs:65` (`Rule == Off`). No number is persisted anywhere, and the setting is a string. **The numeric order carries no load.**
   - The constructor is private, so no policy can hold an undefined rule.
3. **BLE as a card-ID proxy**:
   - From a BLE read, `Decide` takes only the evidence kind (from the caller) and the badge id string. The id is shape-checked by `IsPhoneBadgeId` (exactly 32 characters, each 0-9 or a-f; null is refused) and then dropped.
   - It takes no RSSI, no timestamp and no phone id, and it does not look the id up in the store. "Taken" means the form and the level are acceptable. It does not mean the badge is registered or unrevoked.
   - Replay and relay are not addressed in code. They are carried as named LIMITS in README (new limits bullet, around lines 151-157): "a captured id can be replayed by any device that can make a reader type it, and a relayed signal ... cannot be told from a phone at the printer. This part bounds both only by the administrator choosing the level, by the id form, and by naming Bluetooth Low Energy in every decision ... a changing (rolling) id ... is not built."
   - The commit body says the same. **Nothing claims the risk is solved, and nothing claims it is accepted.** The risk card is OPEN, so Reader A's PR BODY must say so: it should list the card as open and must not say the risk is accepted.
4. **Leaks**:
   - `PhoneProximityDecision` holds Rule, Evidence and Verdict only. `ToString` is verdict + evidence name (or `Unknown`) + `NameOf(rule)`, with no id (BG19 asserts no id, case-insensitive).
   - `Refused` names the key, never the value. `Decide` never throws and logs nothing.
   - `IsPhoneBadgeId` keeps nothing.
   - Test output shows only the synthetic id `a0a1...aeaf` and `card-a-0001` in theory display names, which are synthetic.
   - **No badge id, phone id or token reaches a log, exception or ToString.**

## B3075 Reader B items applied to this lane
- B3075-1: covered by items 1 and 2 above (off and nfc cannot be satisfied by phone or BLE, by malformed or mis-cased values, by white space or by a default).
- B3075-2: the new inputs are `Decide(evidence, badgeId)` (any caller value): an undefined evidence gives NotAllowed, and a null or malformed id gives NotAPhoneBadge, with no throw. `NameOf(rule)` gives `unknown` for an undefined rule. Nothing is stored. There are no secrets.
- B3075-3: every new cell reds under at least one mutant (RELAYED): BG14, BG15, BG16, BG17 (all 7 rows across the mutants), BG18 (7), BG19, BG21 (mDecideSkipsRule). BG20 reds only under red-first stubs (RELAYED: red-first 30). Gap: see M1.
- B3075-4: the check-runs by GET are listed above: four success.

## Gates RELAYED from STATUS (not re-run), against the kit and ANSWER-1
- Red-first: 30 failed (BG03 5, BG14 1, BG15 6, BG16 1, BG17 7, BG18 7, BG19 1, BG20 1, BG21 1), BG04 green. This equals the kit.
- Green: SignIn.Tests 93 -> 118 (+25), 0 warnings. This equals the kit.
- Mutants: 8 of 9 equal the kit. For mBleUnderNfcOrPhone the measured set is {BG04, BG16, BG17 nfc-or-phone row}, which equals ANSWER-1 (the kit's BG21 was a drafting error). The same sets held in all three rounds.
- Whole run at 13932b52: 6524 = 6499 + 25, failed 0, skipped 4. Rules clean 1282 = 1281 + 1. Hosted 5155bb28 PASS (run 48785604519).

## Findings
### Blocker
None.
### Major
None.
### Minor
- **M1 (test strength):** BG18 pins the hex check only at character 0 (`g0a1...`) and through the all-upper-case row. A mutant `IsPhoneBadgeId` that checks length plus the FIRST character only (for example accepting `a0a1...aez` or `a0a1-a2...` at length 32) passes every cell. Of the nine mutants, none tests a non-hex character past position 0. The impact is small, because the form check is not authentication. Suggested follow-up cell: a 32-character id with one non-hex character in the middle and one at the end.
- **M2 (trust boundary, pre-existing, now load-bearing):** the evidence kind is the caller's assertion. Under `nfc` (the "absolute" level), a BLE-typed 32-hex id that the wiring labels `NfcRead` is `Taken` (`Decide` checks the shape only for BleRead). README already says that a keyboard-wedge reader cannot tell NFC from BLE and that "telling them apart is the wiring's". With BLE now a selectable weaker level, a wiring default that labels unknown-channel reads as NfcRead would quietly let BLE satisfy NFC-only. Not this lane's code. FOR RECORDS for the route/wiring lane: an unknown channel must never be classed as NfcRead, and the PR body should carry this beside the replay/relay limit.
### Info
- I1: `Taken` = level and form only. It is not registered, not revoked and not verified. The route must still look the id up in the store, and for PhoneApproval it must verify the approval: under the new level `Decide(PhoneApproval, null)` is Taken (BG17). The README calls it a decision, not an authentication. The PR body should say that `Decide` alone is not a sign-in check.
- I2: `PhoneProximityDecision` is a public record with a public constructor, so any code can build a "Taken" value. It is a record of a decision, not a capability; downstream must never accept one from an untrusted input.
- I3: README "The 5-second stale-tap guard" describes `SignInOptions.MaxTapAge`, which defaults to 5 s and can be set by configuration. Strictly that is "the stale-tap guard (default 5 seconds)". This is true of the default.
- I4: record time: the kit's WHY gives the board ruling as 20:40:28; the card's ruled_ts is 20:41:34. Neither appears in product text, so this is not a product defect.
- I5: the risk card `datasec-oxpd-ble-replay-relay-risk-1211` is OPEN. Landing is consistent with ruling T4 (the build does not wait on the card), but the PR body must name it as open.

## VERDICT
No Blocker or Major. The level ordering holds: BLE is refused under nfc and nfc-or-phone by the unchanged arms plus the first check in `Decide`. Parsing is closed (a missing value gives off, and anything else throws). The appended enum number carries no load. There are no leaks. Replay and relay are named as limits, not as solved, and the product text attributes nothing to the owner. The two Minors (M1 test strength, M2 the wiring trust boundary) and the Infos go to the PR body and FOR RECORDS.

VERDICT B3102B: GO
