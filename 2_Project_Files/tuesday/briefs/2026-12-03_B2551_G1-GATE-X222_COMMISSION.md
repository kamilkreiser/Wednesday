# COMMISSION B2551 (Tuesday s372, 2026-12-03): G1 gate for OXPd X222 (test keychains, lane K of B2544)

Read-only reviewer (Opus 5.5). No write in any project; git read verbs only in project folders (clone by SHA into your own scratch for any write verb); GitHub GETs only under OXPd's own `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`; no Jira, mail, board, device, Azure or browser; never delete; clocks from `date`. Do NOT take the OXPd heavy lock or run a whole local solution run (the machine's securityd is the class this lane fixes; a whole run of yours would be a second heavy job). Targeted `dotnet test --filter` runs in your own scratch clone are allowed if you need one, one at a time.

Use the form, fences and "For both lanes" rules of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2537_G1-GATES-X215-X217_COMMISSION.md` (read it whole; here there is ONE head, not two).

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2551_verify/`: `VERDICT.md` (LAST line exactly `GATE B2551-X222: <GO|GO WITH FINDINGS|NO GO> @ <first 7 hex>`) and `landing.txt` (the PR title and body facts printed from the seat's evidence; OXPd `--min-checks 8`).

## The head
- Branch `b2544k/x222-test-keychains` = `e28bce2d1d4e302dde6f549d4c5b00535e177d4c` (one commit over main `cea602910212f40bd93c6f7d2d6700dc8c94c92f`; main read by GET by Tuesday at boot as `cea60291`: re-read it yourself).
- Seat's claims (READ ONLY): STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-03_B2544K_X222_STATUS.md` and lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2544k-x222/` (its `gate/apply_kc_x222.py`, `logs/`). STATUS records local s6-solution `total: 4651, failed: 0` and `HOSTED e28bce2d...: PASS` (run 47053589127, attempt 1): re-read the hosted run's jobs yourself.
- Acceptance: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544K1_SEAT-X222_oxpd2-test-keychains.md` (69 KB; read it whole, in pages). Its `## FOR TUESDAY` "THE G1 BRIEF" (line ~204) is your question list. Round 1 of 2.
- Tuesday's two answers to the seat during the run (read both whole): `2026-12-03_B2544K1_ANSWER-1_X222_w09-red-discriminate.md` and `2026-12-03_B2544K1_ANSWER-2_X222_w09-one-off-under-load.md` (same folder as the kit).

## Tell-the-gate item (ANSWER-2): W09
Oxpd1 `WriteTests.W09` 'other-element' went red ONCE at the head under load in the seat's s5 whole run (TransportFailed where MalformedAnswer was expected; 0 of 301 earlier runs red). Readings: head-solution red, head-Oxpd1 executable green, mutant mOxpd1Default green; s6-solution whole run green (the tripwire did not fire). Tuesday ruled it a one-off under load, NOT caused by the shared default certificate. **Judge that ruling independently**: read W09 and the Oxpd1 stub's certificate/serve path at the head; can serving ONE certificate per test run (instead of one per start) make W09's transport fail under load or ordering (e.g. a shared certificate disposed, a TLS session cache, a handshake race)? Say 'cause unmeasured' if you cannot connect it either way; do not decide it from my wording.

## The ask (in addition to THE G1 BRIEF)
- Attack the 14 mutant rows: does each mutant's KC rise prove the change it pairs with, or could a row rise for another reason?
- Is any test's assertion, attribute or theory data changed (the seat's check (5) says counts equal; read the diff).
- Merge cleanliness onto the current main; files touched are only `tests/` `.cs` (14 `M`).
- The PR's CodeQL has not run yet (no PR): list it under Not tested.

## Final message
The last line of VERDICT.md and each finding's one-line headline, under 200 words.
