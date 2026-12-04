# COMMISSION B2563 (Tuesday s373, 2026-12-04): G1 gate for OXPd X234 (the Server's read routes for the SharePoint, Teams and Mailflow panel pages; OXPD2-92 round 2; kit B2561A)

Read-only reviewer (Opus 5.5). No write in any project; git read verbs only in project folders (clone by SHA into your own scratch for any write verb); GitHub GETs only under OXPd's own `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`; no Jira, mail, board, device, Azure or browser; never delete; clocks from `date`. Do NOT take the OXPd heavy lock or run a whole local solution run. Targeted `dotnet test` runs of the Server test project in your own scratch clone are allowed, one at a time.

Use the form, fences and rules of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2537_G1-GATES-X215-X217_COMMISSION.md` (read it whole; ONE head here).

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2563_verify/` (create it; if it already holds anything, STOP and say so): `VERDICT.md` (LAST line exactly `GATE B2563-X234: <GO|GO WITH FINDINGS|NO GO> @ <first 7 hex>`) and `landing.txt` (TITLE line, then BODY: PR body facts printed from the seat's evidence; OXPd `--min-checks 8`).

## The head
- Branch `b2561a/x234-panel-app-read-routes` = `c4f0271c79c85879ff2e39e6ec3185592cac080b` (Tuesday read by GET: one commit over main `86a7a2f13df587f4852a81c0a2300ab05f8b4a54`, ahead 1, behind 0, 15 files). STATUS records `HOSTED c4f0271c...: PASS` and `MUTANTS: 13 of 13 MATCH, 13 of 13 undone equal`: re-read the hosted jobs yourself. **Re-read main:** OXPd PR 163 (X235, the sign-in hub: `src/Datasec.Suite.Panel/Hub/**` and its test project only, disjoint paths) is waiting on its checks and may land before or during your read; if it does, check this head still merges cleanly onto the new main and say what the merged total becomes.
- Seat's claims (READ ONLY): STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-04_B2561A_X234_STATUS.md`, lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2561a-x234/` (logs, `gate/mutants_x234.json`, hosted logs).
- Acceptance: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2561A_SEAT-X234_oxpd2-l11-app-read-routes.md` (read whole) and its answer `tuesday/briefs/2026-12-04_B2561A_ANSWER-1_X234_h12-list.md` (H12's reference list re-pinned; the 15th owned path). The kit's `## FOR TUESDAY` "THE G1 BRIEF" is your question list. Round 1 of 2.

## The ask (in addition to THE G1 BRIEF)
- ANSWER-1: is the H12 change exactly one line, the three names in ordinal order, and did the seat run the census of other reference-list pins and report every hit?
- The handles: can a request carry an id, a cursor or a query instead of a handle on any of the seven routes; can a handle of one kind, app, site, library or session reach another's item (read `PanelSessions.cs`'s new table and every `TryGetRef` call)?
- The switch-off: is an app switched off only on a 403 from its ROOT list, for that session only, with no further Graph call; does a 403 elsewhere leave it on?
- Read only: no POST route, no Graph write call, no change to the launcher's tiles or the sign-in's scopes.
- The mutants: read the json; is each OLD/NEW a real break of the behaviour its name says?
- Merge cleanliness; the 15 paths are exactly the kit's 14 plus `tests/Datasec.Suite.Server.Tests/HostCellTests.cs`.
- The PR's CodeQL has not run yet: list it under Not tested.

## Final message
The last line of VERDICT.md and each finding's one-line headline, under 200 words.
