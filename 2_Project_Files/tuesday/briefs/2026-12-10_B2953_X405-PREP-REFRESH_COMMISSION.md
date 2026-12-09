# B2953 COMMISSION: refresh the X405 stamp prep (B2935) against OXPd main da93e8ed. Datasec / OXPd_2 only

From Tuesday (seat s523). You are an in-session drafter. READ-ONLY everywhere except the ONE report file named below.

## Job
Prep B2935 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2935_X405-STAMP-PREP.md`, read it WHOLE) measured kit B2927A (`.../tuesday/briefs/2026-12-09_B2927A_SEAT-X405_oxpd1-19-new-contracts.md`, read it WHOLE) against BASE 3ab03792. Since then PR 280 (merge 6ba8db43, X403 Security core) and PR 281 (merge da93e8ed, panel session timeout) landed on main. Re-measure everything in B2935 that a landing can falsify, against main as it is when you run (GET commits/main and print it; expected da93e8ed, if different say so and use the live one):
1. Main sha, open PRs, main's latest push ci run: job-log totals (linux, windows, skipped) and RULES file count, check runs n of n.
2. The five kit-cited blobs (inputs.sha256, CR, contracts/oxpd1/.gitattributes, ContractTests.cs, SD) and the contracts/oxpd1/hp/ blob set at the new main vs 3ab03792 (git/trees?recursive=1).
3. Overlap by program of X405's 15 owned paths against PR 280's and PR 281's file lists (pulls/<n>/files GET) and against any kit pending in tuesday/briefs dated 2026-12-09/10 that is not yet landed (X406 B2928A, X407 B2930A, X409 B2936A, X413 B2951A, X414 B2952A): 0 or name each hit.
4. Checklist item 16 / rule 9 of `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md` (read it WHOLE): grep every frozen text of kit B2927A for state words a landing falsifies (not landed, in build, in flight, branch, pending, X403, 3ab03792, counts like 6077 or 1186) and list each hit with the corrected wording for the Stamp.
5. The byte SUM of every READ / READ WHOLE path the kit hands the seat (repo paths by GET at the new main, local paths by wc -c), printed per path and total; say whether it is over 150 KB (ledger rows s477/s487/s519: a heavy kit's read list is sized at the stamp).
6. Any predicted count in the kit (tests, rules files) re-derived from the new main plus the kit's own A paths.

## Tools and fences
GitHub: `gh api -X GET` ONLY, with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`, repo named explicitly `repos/datasecau/OXPd_2/...` (never :owner/:repo). No git write verbs, no dotnet, no launch, no stamp, no card, no post, no mail, no file under 4_Credentials or 3_Access_Keys opened. Never cd; absolute paths; stderr never to /dev/null. Every clock you write comes from `date` printed in that command. Marks: MEASURED (name the instrument) / DERIVED / RELAYED / UNMEASURED. A zero needs a positive control.

## Output
ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2953_X405-PREP-REFRESH_REPORT.md`. First line `STARTABLE: YES|NO (<why>)`. Sections 1-6 above, then `STAMP TEXT` (proposed S-slot corrections, Tuesday decides), then `UNMEASURED`, then `Outside the fences` (what you ran). Last line exactly `DRAFTER B2953: DONE`.
