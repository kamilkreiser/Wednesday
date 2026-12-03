# COMMISSION B2556 (Tuesday s372, 2026-12-03): G1 gate for OXPd X230 (server operator verbs secret-put + oxpd1-onboard-agent; kit B2552S)

Read-only reviewer (Opus 5.5). No write in any project; git read verbs only in project folders (clone by SHA into your own scratch for any write verb); GitHub GETs only under OXPd's own `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`; no Jira, mail, board, device, Azure, az or browser; never run either verb outside a test; never delete; clocks from `date`. No whole local solution run and no OXPd heavy lock; targeted `dotnet test --filter` runs in your own scratch clone are allowed, one at a time.

Use the form and rules of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2537_G1-GATES-X215-X217_COMMISSION.md` (read it whole; ONE head here).

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2556_verify/` (create it; STOP if it holds anything): `VERDICT.md` (LAST line exactly `GATE B2556-X230: <GO|GO WITH FINDINGS|NO GO> @ <first 7 hex>`) and `landing.txt` (TITLE line, then BODY from the seat's evidence; OXPd `--min-checks 8`).

## The head
- Branch `b2552s/x230-server-onboard-agent-verb` = `c3a5342e3d84c615096307574c59128009a73168` (one commit over main `0b61c05f39b5637c308fe3be595a8782257e22ce` after one rebase; re-read main yourself: X223's PR may land meanwhile, disjoint paths). STATUS records `HOSTED c3a5342e...: PASS` (run 47066572848; total 4688, rules 1083, guards 42/43 and 40/41 oxpd1): re-read the jobs yourself.
- Seat's claims (READ ONLY): STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-03_B2552S_X230_STATUS.md`; lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2552s-x230/` (`gate/mutants_x230.json` sha256 396a1d6a..., `logs/mt-*.log`, the guard file lists).
- Acceptance: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2552S_SEAT-X230_oxpd2-server-onboard-agent-verb.md` (read whole) AS AMENDED by Tuesday's `2026-12-03_B2552S_ANSWER-1_X230_test-lock-project-entry.md` and `..._ANSWER-2_X230_h12-reference-list.md` (same folder; read both). Its `## FOR TUESDAY` "THE G1 BRIEF" is your question list. Round 1 of 2. **The product code and the mutant rows were written by the seat, not frozen by the drafter: read the json and judge each mutant as real (does it break the behaviour its cell names, and would a weaker cell miss it?).**

## The ask (in addition to THE G1 BRIEF)
- The credential surface: can `oxpd1-onboard-agent` issue or store a credential on any path other than an executed run with no agent listed? Can any output line carry a hash, password, pin, serial or option text? Is the store opened exactly as the host opens it, and disposed?
- `secret-put`: the name prefix and the byte-shape rule; can a path or value leak in any line; is the read bounded before allocation (a huge file)?
- The release change: the published package now carries `Datasec.Suite.Onboarding.dll` and `.pdb` on every edition (guards +2, the seat's file-list diff). Is that intended by the kit, and does `release_guard.py`'s list or any packaging rule need to know?
- The seat's DEVIATIONS, including a shell line that held an `rm -rf` of a path that never existed (nothing removed; a standing-line breach to name).
- Merge cleanliness; exactly the 11 OWNED paths (2 A, 9 M).
- The PR's CodeQL has not run yet: list it under Not tested.

## Final message
The last line of VERDICT.md and each finding's one-line headline, under 200 words.
