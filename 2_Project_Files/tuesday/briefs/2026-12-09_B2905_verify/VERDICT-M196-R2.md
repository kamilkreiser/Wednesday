# VERDICT B2905-M196-R2 (G2, round 2 of 2) - HEAD 3fefc26555c50ed1f9dea48d261cf673cf26ea32

Main by GET: 8f954f4adbac2f51b4d750dd2fe933cdb05ace32 (equals the commission; unmoved). Remote branch `b2868c/m196-contract-manual-line-refusal-r2` by GET = 3fefc265 = clone HEAD (rev-parse). Four commits over main (84c0d9b, d5b896a, db4342c, 3fefc26).

## FOUND

1. **MINOR - the sentence "Leaving the section out of the draft counts as a change." is wider than the code (openapi.json:1696 and :1702, and the three copies).** Instrument: PricingPolicy.cs at 8f954f4a read by range: `GroupOfManualLineChanged` (doc :288-:294, body :296-:313), `GroupMembers` (:321-:325: a side with no section of that id reads as `[(null, null)]`), `CountedByGroup` (:317). A left-out section is a change only when the stored section had a non-null fleetQuantity or sites (then `n` = (null,null) differs from `o`). A section storing neither, left out, compares equal: no refusal.
   Classification: silent-on-a-no-op-corner, not false for a request the code refuses or allows differently in the dangerous direction. A caller reading the words expects a 403 where the code allows; it over-warns, never under-warns. No caller is misled into an outcome that is refused when they thought it allowed. Also, a section holding a manual line is hit by the other manual-line steps first, so the corner is narrow. docs/API.md:292 says it exactly ("a section the draft leaves out reads as neither set").
   Follow-up words (only if Kam wants them; his ruled words are not the seat's error): `Leaving out a section that stores a fleetQuantity or sites counts as a change.` (plain ASCII; both members; then two commits again).
2. **MINOR - docs/API.md:247 contradiction still present** ("any caller who may edit the quote may set it, and it is not audited" for fleetQuantity), against API.md:285/:292 and the new contract words. Not owned by the lane (stamp F4). Follow-up card needed; MPSCALC-434 clause 4 may read NOT MET in a docs-vs-contract reading until it moves. Instrument: git show HEAD:docs/API.md sed -n 247p.
3. **NOTE - the seat's "Open for Tuesday" claim confirmed as stated** (finding 1). No other finding.

## TESTED (by me, read-only; no build, no test, no fetch)

- (1) By program (python over `git show`): the ruled sentence read out of ANSWER-1 (307 chars, ASCII) occurs exactly once on :1696 (with "changes it") and once on :1702 (with "changes them"). Lines that differ HEAD vs d7af833b: [1696, 1702] only; HEAD vs main: [1696, 1702] only; each line's prefix before the added sentence equals d7af833b's byte for byte; the round-1 "A caller without" is on 0 lines. 2500 lines in all three; JSON parses. MANUAL_ITEM_FORBIDDEN lines 6 (main) -> 8.
- (2) Generated copies, as far as read-only allows: snapshot bytes == contract bytes at HEAD; SOURCE.txt and both schema.ts header lines name commit db4342ca, blob 7bdcef29..., sha256 e924c65f..., and I recomputed the sha256 from `db4342c:docs/api/openapi.json` = same; the contract's two new descriptions appear in schema.ts as `/** @description <text> */`, once each. schema.ts changes 4 lines (2 headers, 2 descriptions). Equivalence to a generator run is NOT proven (see below).
- (3) Code vs words: "lacks the Seller role or the internal-metrics permission (the right needs both)" is ACCURATE: `MaySetQuotePrices` = `caller.Is(Roles.Seller) && caller.SeesInternalMetrics` (:22-:26); `Apply` returns early only when it is true (:46); `Manual = "MANUAL_ITEM_FORBIDDEN"` (:52); trigger rule unset/PerDevice/PerSite matches `CountedByGroup` (single `is null or PerDevice or PerSite` pattern); "naming the field" matches the two returned messages. Omission sentence: finding 1.
- (4) docs/API.md:247 present (finding 2); :285 and :292 read.
- (5) Added chars above 126 in the diff: 2 lines, both generator header lines (middle dot U+00B7) in SOURCE.txt and schema.ts; 0 elsewhere. `git diff --check` clean.
- (6) Added text: no secret, B-number, seat id or person name (the only hits of my pattern were hex digits in `db4342ca`). Commits: author = committer = kamil.kreiser@datasec.com.au on all four; subjects ASCII, C = 87 chars, D = 69 (matches), all end `(MPSCALC-434, MPSCALC-438)`, none name a brief, seat or person; bodies are the model's Co-Authored-By trailer only (workspace attribution rule, not a finding). No diff in docs/API.md, src or tests.
- (7) `git range-diff 8f954f4a d7af833b 3fefc265`: 1 = 2 = (unchanged), commits 3 and 4 new. The rebase introduced nothing.

## NOT TESTED

- Running `sync-contract.mjs` (build step; refused). Generator equivalence of schema.ts judged by diff shape, header recompute and description match only.
- Red-first at C, base/head totals (Api 3912, Engine 767, Import 209, web 1759 in 151 files), lint, trx name comparison, MANUAL_ITEM_FORBIDDEN count in schema.ts: STATUS claims. Hosted CI and CodeQL not read. The 268-branch/PR GETs not re-run. openapi.json:218 ("without both") not re-read this round.

## HOW

Commission, ANSWER-1, kit, STATUS and the B2902 verdict read whole; GETs for main and the branch ref; read-only git verbs (`rev-parse`, `log`, `diff`, `range-diff`, `show`) in the seat's clone; two scratch python programs (`-I -B`) comparing `git show` blobs.

GATE B2905-M196-R2: GO WITH FINDINGS
