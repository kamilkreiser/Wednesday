# B3090: corrections applied to kit B3080A (seat X482)

Applier B3090, Fri 2026-12-11. Kit `2026-12-11_B3080A_SEAT-X482_oxpd-native-app-scaffold.md`: backup `.pre-b3090` made with `cp -n`, `cmp` equal (25614 B, 73 lines). Written by program (`/private/tmp/claude-501/s/923467551019/scratchpad/b3090/apply.py`): each OLD fragment asserted to occur exactly once on its line, then a temp file and `os.replace`. Result: 75 lines, 28886 B, non-ASCII 0, last line `READ-WHOLE-BY-TUESDAY: ____`. All 9 slot lines (S1-S8, READ-WHOLE) are byte-identical to before and still end `____` (asserted in the program and re-checked with `grep -n -i`; they are now lines 66-73 and 75). New line numbers below are the kit after the edit (two lines were inserted, at new 4 and new 7).

## Applied (correction -> old kit line -> new kit line)
- C1 -> new line 4, inserted after the WHY header (old 3, kept as is): B3088's re-measure at d75190c1 (1256, `^apps/` 0, `^src/` 678, phone file types 0, `^(src|tests)/` 1134).
- C2 -> new line 7, a bullet inserted after old 5 (the BLE card, choice b, X485/B3088A, value name).
- C3 -> old 6 / new 8, the receipt's NARROWER form (STAMP CORRECTION 3, adopted): only "values `off` ..., `nfc-or-phone`, else refused" was replaced by C3's NEW sentence, and "(`BleRead` allowed under no rule)" became "(at BASE `BleRead` is allowed under no rule; kit B3088A adds rule `NfcOrPhoneOrBle`)". The `SB/PhoneBadgeContracts.cs` citation and the outcomes list are kept. One mechanical change: the final full stop of C3's NEW text was dropped, so it joins the kept "; `SB/PhoneBadgeContracts.cs` ..." clause.
- C4, C5, C6 -> old 13 / new 15 (enum gains `nfcOrPhoneOrBle`, parse line, allow table and the strongest-to-weakest sentence).
- C7 -> old 17 / new 19 (the `.ready(.nfcOrPhoneOrBle)` entry after `.ready(.nfcOrPhoneApproval)`).
- C8 + ROUND-2 T4 -> old 21 / new 23 (both C8 replacements). T4's sentence is in the `P/README.md` LIMITS that C8 rewrites, right after the BLE clause, given as `this sentence verbatim: "The Bluetooth level is the weakest: ... the server's README names these limits."`. Reading: the ruling says "C8's new `apps/` README limits". C8's LIMITS belong to `P/README.md` (`apps/ios/DatasecBadge/README.md`), not to `A/README.md` (`apps/README.md`), so I put the sentence in `P/README.md`. If Tuesday meant `A/README.md`, move it there.
- C9 -> old 27 / new 29 (`.ready(.nfcOrPhoneOrBle)` in the state list, 15, count asserted 15; NA17 "15 states"). The OLD fragment begins at `.ready(...)` inside a backtick span that opens at `.start`; I matched the text without the leading backtick, and the meaning is unchanged.
- C10 -> old 24 / new 26 (NA02, NA03, NA04).
- C11 -> old 28 / new 30 (50 cases; NA02 3, NA03 6).
- C12 -> old 47 / new 49 (sum = 50; two mutants appended).
- C13 -> old 30 and 31 / new 32 and 33, per receipt STAMP CORRECTION 1 (adopted). The header uses the receipt's wording. Line 31 now reads "control `src/` 678", and the branch refs carry "re-read 0 at 20:58".
- C14 + ROUND-2 + receipt correction 5 -> old 36 / new 38:
  - X481's fence is now "(kit B3079B)", and it gains `tests/Datasec.Suite.Server.Tests/AgentRouteCellTests.cs` (ROUND-2, K6a).
  - X485 (kit B3088A) and its 5 paths were added to the STOP list after X481. This also meets the brief's X485 instruction.
  - X484 (kit B3084A) "its 8 added paths" was added as C14 words it.
  - After "`SB/**` READ ONLY." I added the receipt's correction-5 sentence (X477 LANDED PR 311 and X478 LANDED PR 310 are read-only fences; X480 is LIVE and may land first) and C14's no-overlap measurement. The X477 and X478 path lists stay where they were, still on the STOP list.
- C15 -> old 37 / new 39 (R-POL / managed-config sentence appended).
- C16 -> old 61 / new 63 (Q2 RULED, Q4 RULED, closing sentence).

## NOT applied
- C17: it targets the S4 slot (receipt: kit:67 before the edit, now line 69). Slot lines are not mine to write. The text for Tuesday's S4 is in the next section.
- C18: it targets the sidecar `.measured` and a `stamp_check.py` re-run, not the kit. My brief says to edit no other file, so I did not run it. Tuesday owes it: the claim ids on every changed line are new, and two inserted lines shift every later line number.

## Targets a slot (for Tuesday's S4)
- C17's suggested text, with the receipt's note: "Q-A1 a, Q-A2 model the level now and decide the radio later, Q-A3 a, Q-A4 a, Q-A5 a (Tuesday s561, coordinator); BLE: the product owner's card `datasec-oxpd-phone-app-ble-proximity-1211` choice b; corrections file B3088 C1-C16 applied." Add the ROUND-2 rulings (T4 sentence; X481 fifth path), receipt corrections 1, 3 and 5, and C18's sidecar re-run if Tuesday does it.

## Left as is (flagged, not a correction)
- New line 38 still says "over these 41 fences ... 0 hits". That is B3080's measurement over the original list. The list now has more fences (X485's 5, X481's fifth, X484's 8), so the 41 no longer matches it. C14 gives only the X485 measurement, which is in the kit. S8 or a re-run should refresh the 41.
- Receipt FOUND 4: `apps/README.md` is shared with X483 (kit B3088B). T8 handles it (X483 launches after X482 lands), so it is not on X482's STOP list, because X482 owns that path.

APPLY B3090: DONE
