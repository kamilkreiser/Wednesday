# Tuesday s561 rulings on drafter B3088's FOR TUESDAY items (Fri 2026-12-11). These are Tuesday's rulings, not the product owner's word, except where his card is quoted.

Product owner's ruling these serve (card `datasec-oxpd-phone-app-ble-proximity-1211`, choice b, label verbatim): "Add BLE as a third admin level"; option detail verbatim: "a new lane makes a BLE read count when the admin picks it; weaker than a tap because BLE reaches beyond the printer"; his note verbatim: "the exisitng workpath app uses the phone app to use BLE as a proxy for card ID."

- T1 = a: the new rule value is `nfc-or-phone-or-ble`, byte-identical in X485, X482 and X483.
- T2 = a: the refusal text names the fourth value; the one existing test line PPT:36 is edited, and no other existing cell changes.
- T3 = a: a BLE read counts only with the registered id in its 32 lower-case hex form.
- T4 = a: replay of a captured id and relay of the signal are NAMED LIMITS in the kit and README now; a rolling id is a later lane. Tuesday puts the residual to the product owner as a risk card with default "accept as named, rolling id later"; the build does not wait on it (his 20:45 word: "dont hold back").
- T5: X485 and X482 are independent; either lands first.
- T6 = a: Tuesday stages a pinned Gradle outside the repo before X483 is stamped (not part of this check round).
- T7: the BLE screen wording in correction C7 stands as written; the product owner may correct it.
- T8: X483 launches only after X482 lands (shared `apps/README.md`).
- T9: `TUESDAY/4_Credentials/.gh-config` is EMPTY (measured by Tuesday s561: `gh auth status` rc 1, "not logged into any GitHub hosts"). Every read-only GitHub call uses `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (account kamilDatasec, `gh auth status` rc 0 at about 21:03).
- B3080's Q-A1..A5 rulings (Tuesday s561, already in the B3088 commission): Q-A1 a (`apps/` in OXPd_2); Q-A2 model the level now, radio later; Q-A3 a; Q-A4 a; Q-A5 a.

## ROUND-2 (Tuesday s561, after checker B3089B `CHECK B3089B: CORRECTIONS 5`): the two CONFLICT lines, ruled
- **T4 vs C8: T4's "named limits in the kit and README" binds X485's server README (`src/Datasec.Suite.SignIn/README.md`), where the decision is made. For X482, ADD to C8's new `apps/` README limits one sentence: "The Bluetooth level is the weakest: the app sends a fixed badge id, so a captured id can be replayed and a relayed signal cannot be told from a phone at the printer; the server's README names these limits." No other change to C8.** Why: the app is where the fixed id is sent, so a reader of the app README must see the same residual; the server stays the authority.
- **C14 vs the s559 ROUND-2 ruling: C14's X481 fence gains `tests/Datasec.Suite.Server.Tests/AgentRouteCellTests.cs` (X481's fifth owned path, K6a = YES). The s559 ruling wins; C14 is corrected at the stamp.**
- Checker B3089B's stamp corrections 1, 2, 3 and 5 are ADOPTED as the receipt words them (C13 applies to kit:30 and :31; C17 names kit:67; C3's narrower replacement keeps the `SB/PhoneBadgeContracts.cs` citation on kit:6; kit:36 reads X477 and X478 as LANDED read-only fences, PRs 311 and 310). Item 4 = the C14 ruling above.
- Step 7 hosted values per B3089B's S2: `--total 6472`, `--rules 1272` (re-measure if main moved before the stamp).
