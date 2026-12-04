# COMMISSION B2565 (Tuesday s373, 2026-12-04): G1 gate for MPS M187 (the V4 quote contract: MPSCALC-434 to 438; kit B2561C)

Read-only reviewer (Opus 5.5). Use the form, fences and rules of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2546_GATES-X220-X221-M186_COMMISSION.md` (read it whole; its MPS lane is your form; ONE head here). No write in any project; git read verbs only in project folders (clone by SHA into your own scratch for any write verb); GitHub GETs only under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/4_Credentials/.gh-config'`; no Jira, mail, board, browser or hosted site; no price book, no `.local/`; never delete; clocks from `date`. Do NOT take the MPS heavy slots or run a whole suite (machine shared); targeted `dotnet test --filter` runs in your own scratch clone are allowed, one at a time.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2565_verify/` (create it; if it already holds anything, STOP and say so): `VERDICT.md` (LAST line exactly `GATE B2565-M187: <GO|GO WITH FINDINGS|NO GO> @ <first 7 hex>`) and `landing.txt` (TITLE line at most 110 characters, then BODY from the seat's evidence `pr-title.txt` / `pr-body.txt` / `records-note.txt` checked against source; MPS `--min-checks`: the distinct check names of the last merged MPS PR, #238, read by you; the landing line: squash pinned to the head).

## The head
- Branch `b2561c/m187-mps-v4-quote-contract` = `ade3662c3feb3110f24f5c590f7ff3ff127286d5` (Tuesday read by GET: compare main `56be6107b81c597a2e44070c2fe4b62a69e68f22`...head ahead 6, behind 0, 15 files; MPS main unmoved). A branch push starts no hosted run in this repo: **there is NO hosted run yet**; the PR's run is the first. So read the seat's local base and head totals with extra care.
- Seat's claims (READ ONLY): STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/1_Project_Definition/Briefs/2026-12-04_B2561C_M187_STATUS.md`, evidence `.../1_Project_Definition/Briefs/2026-12-04_B2561C_evidence/`, lane `.../.tools/b2561c-m187/`.
- Acceptance: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2561C_SEAT-M187_mps-v4-quote-contract.md` (read whole) and its answer `tuesday/briefs/2026-12-04_B2561C_ANSWER-1_M187_perSite-cell-and-mq1.md` (the contract cell re-pinned to four names; MQ1's red set accepted). The names are the product owner's (C-209 at the project's `1_Project_Definition/CLARIFICATIONS.md`); every Q answer is Tuesday's (the kit's Stamp). Round 1 of 2.

## The ask
- **THE NAMES:** every JSON property name and enum string added to `docs/api/openapi.json` (base vs head, by program) is in the kit's THE NAMES table; no response member, no `components/schemas` entry, no problem code added.
- **THE PROPERTY (a) to (g):** for each, the cell(s) that decide it and whether they would fail on a broken product (read the cells; the mutant table in STATUS). Above all (b) an unset draft is stored and hashed byte for byte as at base (F3's literal), (c) the two internal inputs behave as `markupPercent` on every FACT 7 surface (refused, never returned, kept on edit, copied by Duplicate, audited with a reason, class I), (e) no accepted request makes the engine throw (the overflow refusal and its bound).
- **ANSWER-1:** exactly two lines changed in `QuoteApiTests.QuantityRule.cs` (method name and array, PerSite last); the census of other pins run and reported; the one rename the only lost/added name in the head-vs-base comparison.
- **The new 400 sentence(s):** list each verbatim (for the product owner's word pack; the merge is not held for it).
- **The roll-forward read** (Step 6: what the base build does with a stored quote holding the new values): judge it as a deploy-card fact.
- Merge cleanliness; 15 paths = the kit's YOURS list plus `QuoteApiTests.QuantityRule.cs`; six commits, each its own ticket, identity lines equal.
- Not tested: the PR's hosted CI and CodeQL (no run exists yet).

## Final message
The last line of VERDICT.md and each finding's one-line headline, under 200 words.
