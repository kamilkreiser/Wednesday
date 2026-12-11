# TUESDAY RULINGS for kit B3065A (X474, OXPd flow-2 phone badge core), from CHECK B3067 (FAIL K11 K12 K13). Rulings are Tuesday's (coordinator, s555), not Kam's. They go into the kit's S4 slot at the stamp. Kam's words: 17:49:43 / 17:49:47 / 17:50:43 (in the B3065 commission).

- P1 (K13): classes and records are `public sealed`; enums and interfaces are `public` (sealed does not apply to them). Supersedes kit:12's "types `public sealed`" for enums and interfaces only.
- P2 (K13): mUpperHex's predicted red set is widened to {BG06, BG08 (both rows), BG09}, still PREDICTED; any other set is a STOP q.
- P3 (K12): Step 6 adds the check `(?i)(?<![A-Za-z0-9])B3[0-9]{3}(?![0-9])` over the commit message and the added lines, 0 hits, run in python `re` (controls: `B3065A` fires, `0xB3065` does not).
- P4 (K11): fail closed. The object id must be the canonical GUID form (36 characters, lower-case hex, hyphens at 8-4-4-4-12); any other form (braces, no hyphens, spaces, upper case) is refused with the kit's invalid-argument refusal and nothing reaches the store. New cell BG12 (a Theory with those four shapes). The four SPEC branches without a row get one Theory cell BG13 (sign-in name blank; name over 128 characters; an unknown store answer; caller cancel) and the card-rule failure is asserted inside BG13 too, OR, if a branch cannot be reached through the public surface, the seat names it in STATUS as a limit and does not add the case (no STOP). Count change: the seat prints the new total in STATUS before the hosted run; Tuesday does not predict it here.
- P5: noted for the WIRING lane (audience and replay checks, rate limits, the badge id as a bearer credential); not this kit.
- P6: card datasec-oxpd-phone-app-native-hold-1211 open; the kit follows Q6 (a), native app held, as the card's default.
- P7: `Convert.ToHexStringLower` exists at BASE (checker read three uses); off the unmeasured list.
- P8: lane D's '46 files' control moves if X474 lands first: printed, not a STOP (D's kit says so).
- P9: cosmetic, no change.
- P10: LIGHT, as labelled.
- Drafter Q1-Q7: defaults applied (Q1 off; Q2 BLE refused at every level until Kam rules; Q3 to the wiring lane; Q4 wiring after A and C land; Q5 stand-in token check; Q6 native app held; Q7 unpredicted red = STOP q). Q8-Q10 report-only, accepted as the drafter wrote them.
