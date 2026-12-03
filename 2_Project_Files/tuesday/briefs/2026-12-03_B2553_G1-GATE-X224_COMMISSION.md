# COMMISSION B2553 (Tuesday s372, 2026-12-03): G1 gate for OXPd X224 (Universal Print minors, lane F kit F2 of B2544)

Read-only reviewer (Opus 5.5). No write in any project; git read verbs only in project folders (clone by SHA into your own scratch for any write verb); GitHub GETs only under OXPd's own `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`; no Jira, mail, board, device, Azure or browser; never delete; clocks from `date`. Do NOT take the OXPd heavy lock or run a whole local solution run (two build seats share the machine). Targeted `dotnet test --filter` runs in your own scratch clone are allowed, one at a time.

Use the form, fences and rules of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2537_G1-GATES-X215-X217_COMMISSION.md` (read it whole; here there is ONE head).

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2553_verify/` (it does not exist yet; create it): `VERDICT.md` (LAST line exactly `GATE B2553-X224: <GO|GO WITH FINDINGS|NO GO> @ <first 7 hex>`) and `landing.txt` (TITLE line, then BODY: the PR body facts printed from the seat's evidence; OXPd `--min-checks 8`). If the folder already holds anything, STOP and say so in your final message.

## The head
- Branch `b2544f2/x224-up-minors` = `b718c0e6c435506aaf15f039b515f50d5a230d92` (one commit over main `b7757fefec99a78423ee62bb3ff69f1870e3676a` after one rebase; re-read main yourself). STATUS records local whole solution `total: 4668, failed: 0` and `HOSTED b718c0e6...: PASS` (run 47059141670, attempt 1): re-read the hosted run's jobs yourself.
- Seat's claims (READ ONLY): STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-03_B2544F2_X224_STATUS.md` and lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2544f2-x224/` (its `gate/`, `logs/`, `logs/mt-*.log`).
- Acceptance: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544F2_SEAT-X224_oxpd2-up-minors.md` (read it whole, in pages). Its `## FOR TUESDAY` "THE G1 BRIEF" is your question list. Round 1 of 2.
- The seat's DEVIATIONS D-1 to D-7 and its FOR TUESDAY note on the header's Sign out link: judge each that bears on a claim.

## The ask (in addition to THE G1 BRIEF)
- The leave sentence "No print job is released from this page." (Tuesday's choice at the stamp): is it true on the rendered state page whatever the person does, including the shell's header links (Sign out) and any script the shell carries? Read the page's whole render path, not only `StatePage.cs`.
- F2's refusal: does any landed fixture, cell or production caller of `PrintUri` pass an address with a space or control character (grep every caller)?
- Merge cleanliness onto the current main; files touched are exactly the kit's 8 OWNED paths.
- The PR's CodeQL has not run yet (no PR): list it under Not tested.

## Final message
The last line of VERDICT.md and each finding's one-line headline, under 200 words.
