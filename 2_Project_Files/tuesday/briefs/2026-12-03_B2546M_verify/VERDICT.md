# VERDICT B2546 lane M: G1 gate, MPS seat M186 (zero-priced Care Pack, unreadable feedback file), round 1 of 2

Reviewer: independent, read-only (Opus). Clock 15:58:18 to about 16:02 AEDT 2026-12-03 (date). Instruments: gh api -X GET under the project GH_CONFIG_DIR (account matches datasec: 1); git read verbs (show, diff, log, grep, rev-parse) in the seat's clone; python3 -I over copies of the seat's trx and Vitest JSON reports (read only). No build or test was run by me. No write in the project.

## Head and base, re-read by GET (15:58)
- main = c8f27f9e9095af19a1efd09133ae10dbd66d3fb0 (= kit S2; MPS #237).
- git/matching-refs/heads/b2535a1: one ref, refs/heads/b2535a1/m186-carepack-zero-unreadable-file = 2ed853b216358ac74c1f78aac61e98ffa94bd729.
- compare main...2ed853b2: ahead 2, behind 0, merge base c8f27f9e. 7 files: docs/IMPORTER.md +1 -1, PriceBookImporter.cs +7 -2, CarePackImportTests.cs +56 -0, web/e2e/feedback-unreadable-file.spec.ts +63 (added), FeedbackDialog.unreadable.test.tsx +12 -3, attachments.ts +4 -4, words.ts +1 -0. Behind 0, so the head merges cleanly onto main as it stands now. FeedbackDialog.tsx is not in the list.
- Commits: b5f39caf (parent c8f27f9e, MPSCALC-440: 3 paths) and 2ed853b2 (parent b5f39caf, MPSCALC-121: 4 paths). The author and committer of each are the configured repo identity. Neither message names a B-number, a seat or a ruling. Each ends with a Co-Authored-By trailer for Claude Sonnet 5.5.
- Open PRs: 0. actions/runs?head_sha=2ed853b2: total_count 0. That is expected: CI runs only on a push to main and on pull requests.

## The diff against the kit's frozen text
- E1 to E4 are byte for byte the kit's NEW text (git diff c8f27f9e 2ed853b2, read whole). SERVER_REFUSALS is unchanged. The importer's warning line (:623 at head) is a context line in the diff: "Care pack {sku} has no numeric price; it is listed as unavailable." is byte-equal to the text at base.
- The cells match THE CELLS: Z1 to Z4 as tabled, U1 renamed and expecting the sentence, U2 untouched, U3 added, and E1 one test( with no .only, .skip or sleep.
- The approved sentence appears exactly once in each of CLARIFICATIONS.md (C-201's "What it settles" line, :3765), words.ts, the e2e spec and the Vitest file (grep -c -F of the full sentence: 1, 1, 1, 1).

## Ask 1: is an agreed-zero Care Pack now unquotable at a free price on every path that reads the book? YES, for every path that reads a store imported after landing (DERIVED, plus the Z1 to Z4 cells)
- The book is read only by PriceBookImporter.ImportCarePacks. `new CarePackRecord` appears once in src and web/src (:635). When all numeric cells agree on zero (with or without text cells beside them), the code takes the else branch at :615. It points at the first zero cell, sets cost to SourcePrice.Blank (:619-622) and adds the warning (:623). If a zero sits beside any non-zero numeric cell, the disagree block fires first (:604-607): Z4 checks this. -0m != 0m is false, so negative zero is also treated as missing.
- Blank survives the store round trip: SourcePriceJsonConverter maps Blank to Blank (ReferenceStore.cs:140). Neither ParityProof nor ReferenceDocumentValidator reads care packs (grep: 0 hits each).
- Later readers of the cost:
  - The catalogue: PurchaseCatalogue.cs:149 sets Cost = c.Cost, and CostFor returns Cost for an untiered row. Z1 asserts CostFor(Tier.Scale) is not numeric.
  - The calculator: PurchaseCalculator.cs:666 turns a non-numeric cost into null. With no override, :715-726 gives unitSell null, status NO PRICE (Review), and the line is left out of every total. At base, cost 0 gave unitSell 0 with status Ok, which was the free quote.
  - The inventory API: InventoryEndpoints.cs:306 and :332-339 show unitCost null and availability Unavailable.
  - The web: it computes no sell price from the catalogue cost (grep of web/src).
  - The tools: tools/replica and tools/demo do not read imported care-pack costs.
- With a sell override or an overlay catalogue sell, the line sells at that price with a Review "NO COST" (:728-731). That is an explicit human price, not a free one, and it is better than base, which counted a full margin against a zero cost.

## Ask 2: is the warning text byte for byte the existing one? YES (see the diff section above). Z1 and Z2 assert the code, the Warning severity and the location. Z1 also asserts that the message names the SKU.

## Ask 3: does the approved sentence appear exactly? YES (see the grep counts above). E1 asserts the alert with toHaveText(SENTENCE).

## Ask 4: can any other read failure still show the type sentence? NO
- attachments.ts:69-75 is the only place that reads the bytes. readBytes covers both arrayBuffer and the FileReader fallback; its reject (:50) lands in the same catch, which now pushes 'unreadable'.
- 'type' is now pushed only at :76, when detect() finds no PNG, JPEG or PDF signature in bytes that were read, and through SERVER_REFUSALS FEEDBACK_ATTACHMENT_TYPE (:25). FeedbackDialog.tsx maps only REFUSAL_WORDS and SERVER_REFUSALS (:8, :90, :262-263). Its other catch (:134) is the send path.
- A failure after the read, in crypto.subtle.digest at :77, is not a read failure. It shows no refusal at all and is out of scope (F-5).

## The seat's Open note, PurchaseCalculator.cs:673-677: pre-existing and out of scope. This change does not make it reachable.
- For an Included line, unitSell is 0 and `cost ??= 0m`, so the line carries 0 cost and 0 sell and raises no issue.
- At base, a zero-priced Care Pack on an Included line already produced exactly that: cost 0 (numeric), sell 0, no issue. A no-number Care Pack did the same.
- So the Included result is identical at base and head for both shapes. The change only alters the non-Included path, where Ok at 0 becomes NO PRICE.
- Included is the seller's explicit choice of a zero sell price, so this is not a free price the import creates. The residual defect is that the cost is understated with no issue raised, which overstates margin. It applies to every item class with no cost and is owed as a BACKLOG row (F-2), not to this lane.

## Re-judged from the seat's evidence (copies of out/, python3 -I)
- dotnet Import: base trx 198 passed, head trx 202 passed. Names lost 0, added 4 (Z1 to Z4), status changed 0.
- Filtered trx files (16 tests each):
  - red: Z1 and Z2 failed.
  - green: 16 of 16 passed.
  - MC1: Z1 and Z2 failed.
  - MC2 as first worded: Z1, Z2 and Z3 failed (the kit's wording error, resolved by ANSWER-1).
  - DIAG-MC2-FOUR-LINES: Z1 and Z2 failed (the MC2 that ANSWER-1 adopted).
- Vitest JSON: base 1755 passed, success true; head 1756 passed, 0 failed, success true. Lost 1 (U1's old title), added 2 (U1 under its new title, and U3), status changed 0. Control: one status flipped by hand reads changed 1.
- Playwright: 261 to 262 passed, 17 skipped, 0 failed. MW1 and MW2: U1 and E1 failed. These are RELAYED from STATUS and logs, which I did not re-run.
- The seat corrected two of its own steps and disclosed both: the entra-build wrapper (rc 127, nothing ran, run once more with rc 0) and the Step 7 unchanged-file check, which first failed to run because zsh read ":w" after $S2 as a modifier. It was re-run with rc 0 and the blob 40edbd45 is equal at S2 and at the head. Both kit wording holds were released by ANSWER-1 and ANSWER-2. The seat changed no product byte and no cell.

## Findings
- Blocker: none.
- Major: none.
- F-1 Minor (landing evidence): the seat's pr-title.txt and squash-subject.txt are 121 characters (wc -c), over the 120 cap of the landing form. With " (#NNN)" added the squash subject is longer still. landing.txt here gives a 102-character title.
- F-2 Note (records, owed): the Open note at PurchaseCalculator.cs:673-677 is pre-existing and not made reachable by this change (see above). It needs a BACKLOG question: "an Included line on an item with no numeric cost raises no issue and carries cost 0".
- F-3 Note (deploy): the guard runs at import only. A reference store written before landing that already holds a numeric 0 care-pack cost keeps quoting it free until the book is imported again, because the store load adds no guard. The deploy card should name a re-import of the active book. This is not measured: no store or book was read.
- F-4 Note (evidence): no cell runs the calculator on a zero Care Pack line from end to end. The NO PRICE outcome is DERIVED from :666 and :715-726, the engine is unchanged, and Z1 pins CostFor as non-numeric.
- F-5 Note (outside the frame, as the kit names it): a dropped folder that the browser reports with size 0 is refused as "This file is empty." before any read. A digest failure after a successful read shows no refusal. Both are pre-existing and not touched here.
- F-6 Note: squash-body.txt keeps the Claude Sonnet 5.5 Co-Authored-By trailer, and pr-body.txt ends with an ASCII attribution line. The lander chooses.

## NOT addressed by the change
The Q4_26 clause (no price book read), a negative agreed price, a real folder drop or mode-000 file, the Playwright api-off mode, hosted CI and CodeQL (no run exists for the head yet). Nothing deployed. No PR was opened, commented on or merged by this gate.

GATE B2546-M186: GO WITH FINDINGS @ 2ed853b
