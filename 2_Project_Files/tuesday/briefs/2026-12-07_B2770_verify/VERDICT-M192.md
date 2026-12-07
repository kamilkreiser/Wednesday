VERDICT: GO WITH FINDINGS

Gate B2770, seat M192, PR 244, head e5deae1fa6195373277c9a8d2d47208c1cf4638b (GET: open, mergeable true, state blocked, 2 commits, 14 files, +343 -28, base 7d2b54da). Read-only; clone git verbs and GET only.

## Findings

F1 (open, blocks the merge, not the code). Hosted checks at read time (GET check-runs, ~22:2x AEDT): web, dotnet, python, Analyze (csharp), Analyze (python), Analyze (javascript-typescript) all in_progress; Analyze (actions) completed success; CodeQL (the aggregate) completed NEUTRAL (pending results, not success). Code-scanning alerts open for refs/pull/244/head: 0. Combined status: pending, no statuses. Instrument: gh api -X GET commits/<head>/check-runs and /status. Action: re-GET until all are completed with success before any merge; CodeQL never bypassed.

F2 (low). unitCost and margin are absent for a two-tier device or option row (InventoryEndpoints.cs:306 reads Core; DTO unchanged). The seat listed it as Open, ANSWER-1 agreed, API.md says so, and the PR body names it. Instrument: diff read.

F3 (low). N4 (TwoTierNamesApiTests.cs:159-162) pins four SHA-256 hashes over the synthetic three-tier set only. The guard is real by construction: any renamed or added member in the inventory, option, or calculation bodies changes a hash, and N4 also asserts no "scalePlus" text. It was measured green at base (red.trx: N4 Passed on S2 code) and red under MU4. The seat ran no mutant that renames a three-tier member; that is DERIVED, not run. Instrument: code read plus red.trx and mu4.trx.

F4 (info). The new "Cost by tier (Scale / Scale Plus)" heading (InventoryScreen.tsx:~64) is built from the ruled words but was not itself on a names card. The seat flagged it. Instrument: diff read.

F5 (info, not this PR's). The seat's note on Dependabot alert 14 (npm minimatch, dev scope, low) is outside this diff.

## Answers to the commission questions

1. Census. Grep of src/MpsCalc.Api and web/src at the head over Tier.Core/Growth/Scale, .Core/.Growth/.Scale, "Core"/"Scale" literals, appliedTier, tierOverride and costByTier, excluding generated and tests. Every emit or read path is two-tier-aware. Wire: Dtos.cs:238 and :290 emit the engine enum, which already has ScalePlus (Records.cs:27). Contract: openapi.json lists ScalePlus in both appliedTier enums and costByTier.scalePlus; schema.ts matches. Inventory: InventoryEndpoints.cs:321 and :334 are two-tier-aware. Options: QuoteEndpoints.cs:1067 is two-tier-aware. Sentence: Mapping.cs:422 and :449 go through TierWords. Screens: PriceViewColumns.tsx:30, :44 and :82 use TIER_WORDS, and InventoryScreen.tsx:64-68 and :112-114 add the two-tier column. No path remains on the old name for a two-tier source, except unitCost (F2). Not touched, by design: the override input (Dtos.cs:50, FleetGrid.tsx:97 and :150), PriceAudit.cs:126 (prints the override, four values) and Proposal.cs (classification map, tier internal). Control: the grep fired on known lines (for example Mapping.cs:133, :179).

2. N4 is a real guard (F3). Pinned from S2, so a renamed three-tier member goes red.

3. Confirmed in code. The override stays TierOverride (Auto, Core, Growth, Scale): Dtos.cs:50 is untouched, and the openapi.json diff has no override change. The pool tier stays a plain string: N1 asserts tierIgnoringOverrides as text, and the contract diff has no change at :1271.

4. Stored quotes. Records.cs:19-20: "stored and hashed by name: append, never reorder". ScalePlus is a pre-existing member (#243 and the engine). The diff changes no engine file, no hash input and no stored shape. The only prose changed is the whatChanged sentence, which is not stored with a quote hash. The API still refuses a stored two-tier document (A1-A5 green). No stored or hashed meaning changes. DERIVED from code plus the green A-cells; no stored two-tier snapshot was reloaded (the seat says so).

5. Mutants (read from the .trx and .log files beside STATUS). MU1 red N1 and WhatChanged. MU2 red N2. MU4 red N2 and N4. MU5 red WhatChanged. MU6 red N3. MU3 red W1 (web). MU7 red W3. MU8 red W2. Base red.trx: N1, N2, N3 and WhatChanged failed, N4 passed. green.trx: all 5 new cells and #243's 6 MPSCALC_442_ cells passed. Matches STATUS. base-vs-head.txt: 4875 to 4880, lost 0, status changed 0, added 5.

6. Non-ASCII. Exactly 2 added non-ASCII lines (middle dot): the "Contract git blob: ... · sha256: ..." header in SOURCE.txt and in schema.ts. Commit 88b8cb9 added the same two-line pattern (same header form). Match confirmed. Arrows and dashes in new code are written as \u escapes.

7. PR body against diff and STATUS. All claims match: contract, reads, sentence, screens, sync and docs; unchanged items; known gaps; tests 4875 to 4880 and 1756 to 1759; 8 mutants; 14 files, +343 -28, 2 added. "Browser specs 263 passed, 17 skipped" is the seat's local run, not re-measured by this gate. Commit identities: both commits author = committer = kamil.kreiser@datasec.com.au (git log). The pushed head equals the PR head.

8. Hosted checks: see F1. Pending, not red.

## TESTED
- Whole diff 7d2b54da..e5deae1f read (src, docs, web, tests, contract, generated).
- Census grep as above, with a control.
- Trx and log evidence for red, green and each mutant read by outcome.
- PR GET (state, head, base, body, counts), check-runs and status GET, code-scanning alert count GET.
- Non-ASCII added-lines grep against 88b8cb9.
- Commit authorship and committer emails.

## NOT TESTED
- No build, dotnet test, npm or e2e run (read-only gate; the tree is not written to). The seat's totals (4880, 1759, e2e 263) are RELAYED from STATUS and the evidence files, not re-run.
- No mutant re-run, and no renamed-three-tier-member mutant.
- Final state of hosted checks and CodeQL (still running).
- No running two-tier store (refused by #243), no stored-document reload, no customer proposal output, no Dependabot alert 14.

GATE B2770-M192: GO WITH FINDINGS
