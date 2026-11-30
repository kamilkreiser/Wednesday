# B2381 GATE COMMISSION (tier G1, in-session, Opus, READ-ONLY) -- Datasec / OXPd_2: seat X157 (kit B2374A, W1 round 2: the scrub of overlapping secret values), head e36b01d1

Commissioned by Tuesday s353 (after the 03:03 note line). Seat X157 ended `READY B2374-X157: e36b01d1f264a5d54cfde00525af421b0890fe98`. Tuesday verified at GitHub in the command printed 03:03:38 (gh api under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`): `refs/heads/b2374/x157-w1-scrub-order` = e36b01d1; compare `dc916df6...e36b01d1` ahead 1, behind 0, 5 files: `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1NetworkCredential.cs` +5 -4, `Oxpd1Soap.cs` +38 -4, `Oxpd1Writer.cs` +7 -5, `README.md` +6 -2, added `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ScrubOrderTests.cs` +142; check runs windows, rules, secret-scan, linux success. STATUS holds `HOSTED e36b01d1...: PASS` and `MUTANTS: 5 of 5 MATCH, 5 of 5 undone equal`. Note: main has since moved to 2fa9e207 (PR 103: three panel test files only, disjoint).

## READ WHOLE
1. The kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2374A_SEAT-X157_oxpd2-w1-scrub-order.md` (stamped), above all FOR TUESDAY's THE G1 BRIEF, D1 to D6, THE NEW CELLS, THE MUTANTS, OUTSIDE THE FRAME.
2. The STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-01_B2374_X157_STATUS.md` whole; the lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2374-x157/` (logs, red-first, mutants) read-only.
3. The diff `dc916df6..e36b01d1` whole; the frozen patches `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2374A/seat-tools/x157-code.patch` and `x157-cells.patch`: the five committed files must equal BASE plus those patches (the kit's Step-3 sha256 values, by program).
4. Gate B2372's VERDICT (`.../2026-12-01_B2372_verify/VERDICT.md`), F1 to F5: the findings this round closes.

## THE QUESTIONS (THE G1 BRIEF)
- Can any character of any occurrence of any value survive `Scrub` (P1)? Include three values with chained overlaps and a value at the text's last character.
- For non-overlapping values, is the output byte-for-byte BASE's (P2) for every caller (the record, the fault codes of all five callers, the mask's joined runs)?
- Can `IndexOf(v, at + 1)` loop or throw at the end of the text?
- Does a cell assert a device behaviour as fact? Does any doc text still state how a device presents the credential?
- The red-first list (PREDICTED `Failed: 5`), and the hosted run on both legs (read the job logs; head total = BASE 3640 + 13).
- A probe of your own on a scratch copy is welcome (a small C# or Python model of the frozen method); no build in the project.

## FENCES
READ-ONLY: no write in the OXPd project, its lanes or GitHub; a scratch model only inside your output folder's `scratch/`: leave it and say its size; no Jira, board or mail; never read `3_Access_Keys/` or `4_Credentials/` contents; never cd (absolute single-quoted paths; the path holds '!'); never delete; never print a password (the synthetic ones in the cells included). Output folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2381_verify/`: `VERDICT.md` whose FIRST line is exactly `GATE B2381: GO @ e36b01d on main dc916df`, `GATE B2381: GO WITH FINDINGS @ e36b01d on main dc916df` or `GATE B2381: NO GO @ e36b01d on main dc916df`, findings ranked (FOUND, TESTED, HOW), a FOR-RECORDS paragraph (no person, card or seat names); `landing.txt` with the PR title and body draft (every workflow sentence citing its `.github/workflows/ci.yml` line at the head) and `gh pr merge <n> --squash --match-head-commit e36b01d1f264a5d54cfde00525af421b0890fe98`. Final message under 1200 characters, first line the verdict line.
