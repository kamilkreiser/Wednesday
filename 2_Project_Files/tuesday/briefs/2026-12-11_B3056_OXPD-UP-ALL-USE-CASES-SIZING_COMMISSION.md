# COMMISSION B3056 (Tuesday s553, Fri 2026-12-11): size "Universal Print for all use cases" for the product owner. Datasec/OXPd_2. READ ONLY except your output file.

The product owner asked on the board at 16:59, verbatim: "how long will it take to build out universal print for all use cases?"

Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3056_UP-SIZING.md`. Last line exactly `SIZING B3056: DONE`. Write a first line early. Reply to Tuesday in under 60 words.

## Read whole
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3055_probes/P2-UP-SETUP-GUIDE-VS-BUILT.md` (the guide-vs-built table, 8 flags A-H, 12 ordered next-lane steps) and `.../P1-PULL-RELEASE-AT-SIGNIN.md`.
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-27_B2156_OXPD-ALL-APPS-BY-CHRISTMAS.md` (our earlier per-app sizing: grep its Universal Print rows and its lock-day method).
- `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` Universal Print rows; `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/CLARIFICATIONS.md` entries on Universal Print, release modes, C-282, C-329, C-342.
- Calibration from history: the Universal Print PRs merged on datasecau/OXPd_2 (`gh pr list -R datasecau/OXPd_2 --state merged --search "Universal Print" --limit 50 --json number,title,createdAt,mergedAt` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`; state the predicate and whether the result hit the limit). Measure how long one lane took from kit to merge, so the estimate rests on our measured pace, not a guess. Main now is 111a6156 (the tile/rail link landed).

## Produce
1. "All use cases" as a list: Secure (pick and release, preview, per-job options), Pull (auto-release at sign-in, countdown, Cancel/Remain), Direct (no sign-in), registration of three printers per device, real Microsoft job source, the admin console steps, device runs on the M577. Each row: what is built (file:line or PR number), what remains, the lanes it needs, their order and which can run in parallel (disjoint directories), and the inputs from the product owner or his tenant (licences, Printer Administrator, share; the separate test registration in datasec-rd he chose on 2026-11-27, card datasec-oxpd-universal-print-d4-1127 = a).
2. The estimate: working days for the agents, as a RANGE (best / likely), with the critical path named, and separately the days that depend on his inputs or on a device run he must attend. Every number shows its basis (measured pace from the PR history, or B2156's figure, named). If a step's shape is UNMEASURED (the Microsoft service's real answers), say it widens the range and by how much.
3. A 5-line BLUF a non-developer can read, starting with the likely date if work starts Monday 2026-12-14, given the Christmas goal.

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine). Never `cd`. Never type a clock (print `date`). No GitHub, Jira or mail writes. No writes anywhere under `!CODING`.
