# COMMISSION B2562 (Tuesday s373, 2026-12-04): G1 gate for OXPd X235 (the sign-in hub pages H1, H2, H4; OXPD2-71; kit B2561B)

Read-only reviewer (Opus 5.5). No write in any project; git read verbs only in project folders (clone by SHA into your own scratch for any write verb); GitHub GETs only under OXPd's own `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`; no Jira, mail, board, device, Azure or browser; never delete; clocks from `date`. Do NOT take the OXPd heavy lock or run a whole local solution run (build seats share the machine: X234 runs OXPd now). Targeted `dotnet test` runs of the hub test project in your own scratch clone are allowed, one at a time.

Use the form, fences and rules of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2537_G1-GATES-X215-X217_COMMISSION.md` (read it whole; ONE head here).

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2562_verify/` (create it; if it already holds anything, STOP and say so): `VERDICT.md` (LAST line exactly `GATE B2562-X235: <GO|GO WITH FINDINGS|NO GO> @ <first 7 hex>`) and `landing.txt` (TITLE line, then BODY: PR body facts printed from the seat's evidence; OXPd `--min-checks 8`).

## The head
- Branch `b2561b/x235-signin-hub-pages` = `231f084f2ac5d57f8119059767759bca351091fd` (Tuesday read by GET: one commit over main `86a7a2f13df587f4852a81c0a2300ab05f8b4a54`, ahead 1, behind 0, 10 files). STATUS records `HOSTED 231f084f...: PASS` and `MUTANTS: 13 of 13 MATCH, 13 of 13 undone equal`: re-read the hosted jobs yourself. Re-read main: OXPd lane X234 (Server read routes, disjoint paths) may land meanwhile; if it does, check this head still merges cleanly.
- Seat's claims (READ ONLY): STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-04_B2561B_X235_STATUS.md` (two seats: the first wrote a HANDOVER at its context band, `..._B2561B_X235_HANDOVER.md`; a successor finished), lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2561b-x235/` (logs, mutants json, hosted logs).
- Acceptance: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2561B_SEAT-X235_oxpd2-signin-hub-pages.md` (read whole) and its THREE answers `tuesday/briefs/2026-12-04_B2561B_ANSWER-1_X235_check9-scope.md`, `..._ANSWER-2_X235_context-band.md`, `..._ANSWER-3_X235_check6-copies.md`. The kit's `## FOR TUESDAY` "THE G1 BRIEF" is your question list. Round 1 of 2.

## The ask (in addition to THE G1 BRIEF)
- The handover: did the successor resume on the first seat's tree unchanged (sha256s the HANDOVER names), or rebuild anything; does anything in STATUS rest on a run the successor did not see?
- ANSWER-1's README rule and ANSWER-3's two exemptions: were they applied exactly (the README's lines holding QR, device code or passkey each under Rules or Not built and stating an absence; the two exempt lines byte-equal to their landed sources), and did the planted controls fire?
- Signed out: confirm by reading every page's markup that no hub page offers a link to the apps, a sign-out link, a form or an input, and that H1 cannot draw a method its view does not name.
- Merge cleanliness; files touched are exactly the kit's 10 OWNED paths, all added.
- The PR's CodeQL has not run yet: list it under Not tested.

## Final message
The last line of VERDICT.md and each finding's one-line headline, under 200 words.
