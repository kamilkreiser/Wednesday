# COMMISSION B2554 (Tuesday s372, 2026-12-03): G1 gate for OXPd X223 (device-code sign-in minors, lane F kit F1 of B2544)

Read-only reviewer (Opus 5.5). No write in any project; git read verbs only in project folders (clone by SHA into your own scratch for any write verb); GitHub GETs only under OXPd's own `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`; no Jira, mail, board, device, Azure or browser; never delete; clocks from `date`. Do NOT take the OXPd heavy lock or run a whole local solution run (a build seat shares the machine). Targeted `dotnet test --filter` runs in your own scratch clone are allowed, one at a time.

Use the form, fences and rules of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2537_G1-GATES-X215-X217_COMMISSION.md` (read it whole; ONE head here).

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2554_verify/` (create it; if it already holds anything, STOP and say so): `VERDICT.md` (LAST line exactly `GATE B2554-X223: <GO|GO WITH FINDINGS|NO GO> @ <first 7 hex>`) and `landing.txt` (TITLE line, then BODY: PR body facts printed from the seat's evidence; OXPd `--min-checks 8`).

## The head
- Branch `b2544f1/x223-devicecode-minors` = `6246b77fc163a484f955375e56db42d66d304705` (one commit over main `b7757fefec99a78423ee62bb3ff69f1870e3676a` after one rebase; re-read main yourself: OXPd PR 160 (X224, Universal Print, disjoint paths) may land meanwhile; if it does, check this head still merges cleanly). STATUS records `HOSTED 6246b77f...: PASS` (run 47060784241, attempt 1, 4655 both legs): re-read the jobs yourself.
- Seat's claims (READ ONLY): STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-03_B2544F1_X223_STATUS.md`, lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2544f1-x223/` (`logs/s4-red-proof.log`, `logs/mt-*.log`, `logs/s5-mutants.out`, `logs/hosted/`).
- Acceptance: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544F1_SEAT-X223_oxpd2-devicecode-minors.md` (read whole). Its `## FOR TUESDAY` "THE G1 BRIEF" is your question list. Round 1 of 2.
- The seat's DEVIATIONS (D-1 to D-5; D-4: Step 6's chain and Step 7's checks ran on the pre-rebase tree) and its FOR TUESDAY note on `DeviceCodePrompt.cs:7-8` (a summary that still says the device code never leaves the module): judge each that bears on a claim.

## The ask (in addition to THE G1 BRIEF)
- The cancel path: with D1's new catch, does every cancel source (the caller's token, the request time-out, a cancel below the code) still leave with the same exception and reason as at BASE, and is the buffer cleared on each before the exception leaves? DC16 covers only the below-the-code source by design: judge the other two by reading.
- M2 across ALL source summaries and the README (not only the lines the kit changed): any sentence still claiming more than the byte copy is cleared.
- Merge cleanliness; files touched are exactly the kit's 4 OWNED paths.
- The PR's CodeQL has not run yet: list it under Not tested.

## Final message
The last line of VERDICT.md and each finding's one-line headline, under 200 words.
