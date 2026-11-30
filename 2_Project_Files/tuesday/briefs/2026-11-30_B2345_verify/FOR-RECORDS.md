# FOR RECORDS B2335 / M180, gate B2345 (records seat; not the gate's, not the lane's)

Pass covers MPS #231, #232 and this change (PR number: fill at open; most likely 233).

## This change (MPSCALC-233 Part B: create and edit refuse a taken reference)
- Authority: the product owner's 2026-11-30 ruling, option a ("Take both recommendations"), clause "create and edit refuse a taken reference". Everything else (the fixture rework, the existing headline with no entry, RefLock always first, two commits, no info.version bump, no stub edit) is the coordinator's choice, not the product owner's.
- Branch head 1a4841253268bf6580a4829276b5d79524fc57f0 (commits 7518a58b hand-edited 25 paths, 1a484125 generated 3 paths) on main 1cf29eae; squash sha: fill at landing.
- With #231 (next free copy number, three length messages) the ruling's three clauses are all built. Whether MPSCALC-233 moves to Done is the records pass's call: acceptance line "a given reference that clashes is refused" is MET for a typed copy (#229), create and edit (this change).
- Gate B2345 (G1, Opus): VERDICT.md in this folder.

## Owed lines (out of lane; none built)
- (a) web/src/api/stub/purchaseQuotes.ts: the dev stub's create and edit store a reference another quote holds (row [B2108-OWED-1] already owes its clone refusal).
- (b) The sentence a person reads for the refusal (the product owner's words card) and what the web screens show for a refused create or save (UNMEASURED: no Playwright).
- (c) Cost of the reference lock: every draft save (also with an unchanged reference) now waits on the store-wide RefLock, held across the file write (QuoteEndpoints.cs:151-152 at the head; Q5). A cheaper shape (take it only when the reference changes, re-check under both locks) is not built.
- (d) src/MpsCalc.Api/Contracts/Dtos.cs:72, the draft's QuoteRef summary, says nothing of the rule.
- (e) web/src/api/generated/SOURCE.txt and schema.ts name branch commit 7518a58b, which the squash does not keep (row [B1703-OWED-4]).
- (f) NEW from the gate: a whitespace-only quoteRef ("   ") is "blank" (string.IsNullOrWhiteSpace, QuoteEndpoints.cs:94 and :207), so two quotes may each hold "   " (gate probe, 2 of 2 hosts). Consistent with the copy rule (:561) and the kit's reading "a blank reference is not looked at"; whether such a reference should be accepted at all is not ruled.
- (g) NEW from the gate: the refusal tells any Seller that some quote, possibly another owner's they cannot read, holds that reference (an existence answer). The same is already true of the typed copy refusal (#229) under the 2026-11-11 ruling; recorded, not a defect.

## Seat process notes (B2335 M180)
- Predictions written before the baseline (earlier than the kit's order). One stray `rm -rf /dev/null` typed (no effect, nothing deleted). First staging attempt used `mapfile` (absent in zsh) and committed nothing; the pathspec-file form then ran. Mutants ran once each (kit: twice).
