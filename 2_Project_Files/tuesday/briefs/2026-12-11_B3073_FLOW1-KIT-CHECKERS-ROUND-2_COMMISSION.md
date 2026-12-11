# CHECK COMMISSION B3073 (Tuesday s557, Fri 2026-12-11 evening): ROUND 2 of the four flow-1 KIT CHECKERS, after fix round B3071 and Tuesday's rulings B3072. Write only your receipt and slots draft.

You are ONE of four in-session checkers. Your lane letter (A, B, C or D) is in the prompt that launched you.

## The shape is B3070's
Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3070_FLOW1-KIT-CHECKERS_COMMISSION.md` WHOLE and follow it exactly (inputs, read-whole list, Phase 0 note, Do, Never, STOP, Reply), with ONLY these changes:
1. The kit table below replaces B3070's (new sha256 after fix round B3071; BASE unchanged at `111a61569bf4e4625b97947ef26a22d304795754`, read by Tuesday at 18:58:15 AEDT with `gh api -X GET repos/datasecau/OXPd_2/commits/main`).
2. Before writing, move the round-1 receipt aside: `cp -n <kit stem>.CHECK-RECEIPT.md <kit stem>.CHECK-RECEIPT.r1.md` and `cmp` them (this copy is your only extra write). Then write the round-2 receipt at `<kit stem>.CHECK-RECEIPT.md`.
3. Extra inputs, read whole: your lane's fix report `2026-12-11_B3071<lane>_FIX-REPORT.md`, and Tuesday's rulings `2026-12-11_B3072_FLOW1-TUESDAY-RULINGS.md` (your lane's section is what Stamp slot S4 will carry verbatim). Check every K-item against the kit AS IT WILL BE STAMPED, i.e. with your section of B3072 as S4: a finding that S4's text answers is PASS with a note "answered by B3072 S4"; a finding that S4 would CONTRADICT (a frozen kit line that the ruling makes false) is a FAIL with both lines printed.
4. Also check each round-1 FAIL item of your lane's round-1 receipt (`.r1.md`) by name: FIXED (print the kit line that fixes it) or STILL OPEN.
5. Sidecars: lanes A and D have remapped sidecars placed beside the kit; lane C's sidecar gained one line from Tuesday s557 (`3ea8034e`). Run `stamp_check.py` in launch mode on your kit and paste its claims line.
6. Last line exactly: `CHECK B3073<lane>: PASS` | `CHECK B3073<lane>: FAIL <items>` | `CHECK B3073<lane>: STOPPED <reason>`.

| Lane | KIT (abs path) | sha256 at commission | lines |
|---|---|---|---|
| A | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3068A_SEAT-X477_oxpd-flow1-card-blob-codec.md | 3536beedcb771f53a72412b1e2acd5293048d4de3d6eb119723e8b4844a2f3eb | 75 |
| B | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3068B_SEAT-X478_oxpd-flow1-card-pages.md | 8a3818fdafc9fd5b1c356a2c1825c2ae2fd1b01c99abc77e678858242f476e62 | 73 |
| C | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3069A_SEAT-X479_oxpd-flow1-card-trigger-handler.md | 27c7f247673baa62e4570f8a5638d7db47e461afbd587706c08e1b5528ef10c7 | 66 |
| D | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3069B_SEAT-X480_oxpd-flow1-device-registration.md | 89267bbb30d675b4845df5b55ef15e09a8339e20c27f1d1cdba49fa370af8c00 | 64 |

Your context at 70%: write what you have, last line `CHECK B3073<lane>: STOPPED context`.
