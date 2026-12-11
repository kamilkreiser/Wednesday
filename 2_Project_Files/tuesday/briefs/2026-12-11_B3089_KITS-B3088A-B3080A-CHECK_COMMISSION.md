# CHECK COMMISSION B3089 (Tuesday s561, Fri 2026-12-11 evening): stamp-prep check + slot drafts for kit B3088A (X485, BLE third level, server) and kit B3080A with corrections B3088 applied (X482, native app scaffold). Write only your receipt and your slots draft.

You are ONE of two in-session checkers. Your lane letter (A or B) is in the prompt that launched you.

## Method: identical to commission B3087
Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3087_KITS-B3079AB-REBASE-AND-SLOTS_COMMISSION.md` WHOLE and follow its Do 1-10, Never and STOP sections exactly, with these substitutions:
- The kits' drafting base is main `d75190c1e7227afe111e1ea7c033b2b7e3a359ed` (B3088A) and `49ed8c934ea5d5fbfaf7dcc4f2cdd104847a8445` (B3080A). Main at 21:03 was `d75190c1` (MAIN GREEN 7 of 7, Tuesday's main_checks_wait). Do 1 lists every PR landed between the kit's base and the current main (for B3080A: PRs 310 and 311 at least; read them, never assume).
- Live lanes for the partition (Do 3): X480 (`2026-12-11_B3069B_SEAT-X480_oxpd-flow1-device-registration.md`), X481 (`2026-12-11_B3079B_SEAT-X481_oxpd-flow1-card-report-callback.md`), X479 (`2026-12-11_B3079A_SEAT-X479_oxpd-flow1-card-trigger-handler.md`), plus their pushed branches if any (`gh api -X GET repos/datasecau/OXPd_2/branches`); drafted-not-launched: X484 (`2026-12-11_B3084A_...`), X483 (`2026-12-11_B3088B_...`) and the OTHER kit of this round. Planted control must fire.
- S4 = the rulings file `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3089_KITS-B3088A-B3080A-TUESDAY-RULINGS.md` VERBATIM, then (lane B only) every correction C1-C18 from `2026-12-11_B3088_B3080A-CORRECTIONS.md` quoted VERBATIM with its line number. Mark `CONFLICT:` where a correction, the kit or the drafter report disagrees with a ruling; never resolve it yourself.
- Lane B extra: confirm each correction's old-line text is present at the kit line it names (print both); a correction whose old line is not found is a STAMP CORRECTION item.
- Lane B extra: the B3080 drafter's T2 (does code scanning default setup add Swift once .swift files land) — re-read `code-scanning/default-setup` and say what it reports; UNMEASURED beyond that.
- Receipt last line: `CHECK B3089<lane>: PASS` | `CHECK B3089<lane>: CORRECTIONS <n>` | `CHECK B3089<lane>: STOPPED <reason>`.

| Lane | KIT (abs path) |
|---|---|
| A | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3088A_SEAT-X485_oxpd-flow2-ble-third-level.md |
| B | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3080A_SEAT-X482_oxpd-native-app-scaffold.md |

Your context at 70%: write what you have, last line `CHECK B3089<lane>: STOPPED context`.
