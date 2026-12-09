# VERDICT B2902-M196 (G2, round 1 of 2) - HEAD d7af833b96c93a60830487cfb59e3ef9a7555d67

Main by GET: 9ccb7bf49db976e1e409806a0321f9c48594cb44 (unmoved). Clone HEAD read by rev-parse = d7af833b. Two commits over main.

## FOUND

1. **MAJOR - the new sentence misstates who is refused.** docs/api/openapi.json:1696 and :1702 (and the three generated copies), "A caller without the Seller role and the internal-metrics permission who changes it ...".
   Code at main: PricingPolicy.cs `MaySetQuotePrices` (:8-12 of the printed range, i.e. `caller.Is(Roles.Seller) && caller.SeesInternalMetrics`); `Apply` returns early only when it is true, so every caller who lacks EITHER the Seller role OR the internal-metrics permission goes on to `GroupOfManualLineChanged` (called in step 2b) and is refused `Manual = "MANUAL_ITEM_FORBIDDEN"`. docs/API.md:285 and :292 say "Seller and internal-metrics" is the right needed. The natural reading of the new words is "lacks both", which would let a Seller without internal-metrics, or a metrics holder who is not a Seller, through: the opposite of the code. The kit's own FACT-4 gate reading and the seat's "Open (1)" say the same. The contract's :218 ("without both Seller and internal-metrics") carries the same ambiguity, so the landing would copy an unclear phrase, not fix one.
   Instrument: git show 9ccb7bf4:src/MpsCalc.Api/Quotes/PricingPolicy.cs read by range; diff read whole.
   Proposed replacement for the sentence in BOTH members (fleetQuantity: "changes it"; sites: "changes them"):
   `A caller who lacks the Seller role or the internal-metrics permission (the right needs both) and who changes it on a section holding a stored manual line whose rule is unset, PerDevice or PerSite is refused 403 MANUAL_ITEM_FORBIDDEN naming the field.`
   Plain ASCII, no new member. Kam's card 1209 holds these words, so the choice is his or Tuesday's, not the seat's.

2. **MINOR (words incomplete, not wrong) - what counts as a change.** Trigger list is accurate: `CountedByGroup` is `ManualItemId is not null && QuantityRule is null or PerDevice or PerSite` (a pattern combinator, so unset/PerDevice/PerSite as worded). But `GroupOfManualLineChanged` (doc comment: leaving the group out, or adding it over a stored line whose section was missing, "is a change"; a side with no section reads as neither member set) counts OMITTING the section from the draft as a change. The new words say only "changes it". docs/API.md:292 states the omission; the contract does not. Suggest appending: ` Leaving the section out of the draft counts as a change.` Also: step 2 (a changed manual line) fires first with its own wording; not a contract issue.

3. **MINOR to MAJOR follow-up (not the diff's fault) - docs/API.md:247 contradiction stays.** It still reads "any caller who may edit the quote may set it, and it is not audited" for fleetQuantity, against :292 and the new contract words. Docs/API.md is not owned by the lane (stamp F4); after landing the repo contradicts itself in one file. Severity Minor for this gate (follow-up card required), but MPSCALC-434 clause 4 may still read NOT MET until :247 moves. Instrument: git show HEAD:docs/API.md | grep, hit at line 247.

## TESTED (by me, read-only)

- (1) Changed paths over main: exactly the four, all M, no renames (git diff --name-status --no-renames). Snapshot blob = openapi.json blob = 2326107a4504 at HEAD (rev-parse); SOURCE.txt and schema.ts header name commit 0b6acf02 (A) and sha256 bb0f984e..., which I recomputed from HEAD:docs/api/openapi.json = same. Diff hunks in the snapshot are byte-identical to openapi.json's two lines. schema.ts's two description hunks equal the contract's new text. Changed lines in openapi.json: 1696 and 1702 only (-U0).
- (4) Added bytes above 126: 0 in the added lines outside the generator header lines (LC_ALL=C grep -P over added lines, count 0). Headers (middle dot, em dash) are the generator's, as at base.
- (5) Added text: no secret, B-number, seat id or person name (my pattern hits were only hex digits). Commit identities: both author and committer `kamil.kreiser@datasec.com.au`; subjects ASCII, 98 and 66 chars, end `(MPSCALC-434, MPSCALC-438)`, name no brief, seat or person. Bodies are the Co-Authored-By trailer for the model only (workspace attribution rule; not a finding).
- (6) PRIOR WORK: the kit's and STATUS's claims were read; I did not re-run the 268-branch or 247-PR GETs.

## NOT TESTED

- The generator equivalence for schema.ts (running sync-contract.mjs is a build step; refused by the commission). Judged by diff shape and the seat's logs only.
- Red-first claim, base and head test totals (Api 3908, Engine 767, Import 209, web 1759 in 151 files), lint, trx name comparison: STATUS claims, not re-run. Hosted CI and CodeQL not read.
- The 6 -> 8 MANUAL_ITEM_FORBIDDEN line count in openapi.json (not counted by me).

## HOW

Read the commission, kit and STATUS whole; read-only git verbs in the seat's clone; one GitHub GET for main (equals the commission's SHA); PricingPolicy.cs, docs/API.md and openapi.json:218 read from main by `git show`.

## REQUIRED BEFORE ROUND 2

Replace the who-is-refused wording in both members (proposed text in finding 1), optionally add finding 2's sentence, re-sync the three generated copies (two commits as before), and record docs/API.md:247 as a follow-up card.

GATE B2902-M196: NO GO
