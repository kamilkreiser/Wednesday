# B2579 G1 gate of MPS seat M188 (kit B2575), round 1 of 2

Read-only reviewer (Opus 5.5). Clocks by `date`: start 15:26:16, last read 15:31:26 AEDT, 2026-12-04.

## Subject
- Branch `b2575/m188-mps-group-size-manual-line-refusal`. GitHub GET at 15:26:38 and again at 15:31:26: `3fb8e262cc222e3344df8317f96bfe3f46a04214` = STATUS READY sha.
- One commit on BASE `88b8cb937512a4d876934cbe2878df22ae40824d` (parent printed by `git log --format='%H %P'`).
- **Origin main has NOT moved:** `88b8cb937512a4d876934cbe2878df22ae40824d` at both reads. Open PRs: 0.
- Read in a fresh clone of my own: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2579/clone`. It was cloned from the seat's clone, which was read only and not written, and checked out at the sha40.
- Read whole: the kit (173 lines), STATUS (125 lines), the evidence folder, `PricingPolicy.cs` at head (334 lines), the new test file (241 lines), and the `docs/API.md` diff.
- Also read: the lane's logs, `out/mutant-red-sets.txt`, all 8 mutant sources diffed against head, and every trx.
- Line numbers below are at head 3fb8e262 unless marked.

## 1. Correctness against (a) to (f)
- **Gate.** The early return for a caller with the rights is unchanged: `PricingPolicy.cs:46-49` uses `MaySetQuotePrices` (`:22-26`, Seller AND `SeesInternalMetrics`).
  - DevStub and Entra both resolve to the same `Caller`. In Entra, the PricingAnalyst app role becomes internal-metrics (`src/MpsCalc.Api/Infrastructure/CallerResolver.cs:19-35`, `DevStubAuth.cs:19-21`).
  - Act-as can only narrow (`CallerResolver.cs:136-141`).
  - Each cell runs in `QuoteApiTests` and again in `QuoteApiTestsUnderEntra` (`QuoteApiTestsUnderEntra.cs:10-15`).
  - A caller with the rights is still allowed: R3 measured, 200 and revision +1 in both modes.
- **(a)** K is taken from STORED lines only: `:300`.
  - `CountedByGroup` (`:317-318`) = manual item set AND rule null/PerDevice/PerSite. The pattern binds as `is (null or PerDevice or PerSite)`, so precedence is correct.
  - `QuantityRuleDto` has only PerDevice, FixedPerGroup, Manual and PerSite (`Contracts/Dtos.cs:726-732`), so no UsageOnly gap.
  - Every request pair must equal every stored pair: `:304`, `:308`.
- **(b)**
  - `FleetQuantity` is compared with `int? ==`: `:304`.
  - `SameSites` (`:328-333`): null only equals null, an empty list is not null, entries are compared in order with an ordinal site and the same devices, and null entries are handled.
- **(c)**
  - The code is `MANUAL_ITEM_FORBIDDEN` (`:131-134`, `Manual` const `:52`).
  - The first K in stored line order wins: `Distinct` keeps order (`:300`).
  - The fleet quantity is checked before the sites (`:304` then `:308`).
  - The step sits after step 2 (`:109-127`) and before step 3 (`:136`), as the kit asks.
- **(d)**
  - Repeated ids are judged on every entry, because the lookups `:298-299` feed into the all/all comparison.
  - A missing side reads as (null, null): `GroupMembers` `:321-325`.
  - Measured by R7, R8 (a) and R8 (b).
- **(e)**
  - Create and Duplicate pass `stored: null` (`QuoteEndpoints.cs:81`, `:577`), so the loop at `:300` is empty.
  - A group with FixedPerGroup or Manual lines: R6. A group with no manual line: R4. Both measured 200.
- **(f)** The unchanged resubmit is a no-op: R5 measured, same revision. The single exception is F-1.
- **Engine agreement.**
  - Ordinal section ids: `PurchaseCalculator.cs:175`, `:318`.
  - An unset rule is PerDevice: `PurchaseMapping.cs:108-110`.
  - PerDevice is multiplied by `FleetQuantity`: `:181`.
  - PerSite is multiplied by sites holding devices: `:184`, `:599`.
  - So the members guarded are exactly the ones that move a counted manual line.
- **Redaction.** It does not strip either member (`PurchaseMapping.cs:368-383`). A restricted GET-then-PATCH therefore carries them back, and R5 is green.

## 2. Bypass routes (every route that writes a quote draft; route table `QuoteEndpoints.cs:46-63`)
The only assignments are `QuoteStore.cs:121` (Add) and `QuoteEndpoints.cs:229` (`v.Draft = next`). The grep printed every `Versions.Add`, `Draft =` and `store.Add*`.

| route | writes sections? | covered | evidence |
|---|---|---|---|
| POST /quotes (create) | yes, new quote | yes (n/a) | `stored: null` (`QE:81`). A restricted caller cannot create a manual line or item (`PP:97-100`, `:121-126`), so no K can exist for them on their own create. |
| PATCH /quotes/{id}/draft | yes | **yes** | `QE:175` -> `PP:131`. R1, R2, R7 and R8 are red at base (all "answered 200") and green at head. My probe is in section 3. |
| POST /duplicate | yes, new quote, verbatim copy | yes | The body carries only `quoteRef` (`QE:574`). A restricted copy of a quote that holds manual items is refused at `PP:97` (manualItems sent). A caller with the rights is unchanged. |
| POST /new-version | copies `v.Draft` verbatim (`QE:509-516`) | n/a | No request draft, so no value can change. |
| calculate, submit, approve, reject, outcome, correction | no | n/a | None assigns a draft (the grep above). |
| templates | no | n/a | `Templates/TemplateEndpoints.cs:12-13`: "nothing in this folder reads or writes a quote". |
| inventory, sources, import, feedback | no | n/a | `QuoteDraftDto` appears in no file outside `Contracts/Dtos.cs` and `Quotes/*` (grep listing). |
| file-store load | no new values | n/a | `QuoteFileStore.cs:415-422` (`FleetLineIds.WorkedOut` only). |
| version restore / import of a quote | no such route | n/a | Route table `QE:46-63`. |
| web dev stub | client-side only | outside (OWED-1) | Not a server write. |

There are also no indirect routes:
- Moving a manual line to another section, or changing its rule (for example to FixedPerGroup), is refused by step 2 (`SameLine` `:284-287` compares SectionId and QuantityRule).
- Renaming a section by case is judged as (null, null) and refused, and the engine is ordinal too.
- **No route is left open.**

## 3. The seat's open corner (measured)
I ran a probe cell (never committed) in my own clone: `tests/MpsCalc.Api.Tests/QuoteApiTests.GateProbe.cs`.
- Run: `dotnet test --filter "FullyQualifiedName~GATEPROBE|FullyQualifiedName~MPSCALC_434_R"`. Total 32, Failed 0. Its output files are `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2579/probe-QuoteApiTests.txt` and `probe-QuoteApiTestsUnderEntra.txt`.
- The build took heavy slot `.heavy-lock-1` from 15:30:16 to 15:30:23. The holder file was moved to `d2579/logs/` and the directory removed. Load1 was 1.90 and 1.35.

Results, the same in DevStub and Entra:
- A caller with the rights CAN store a draft with `office` (3) and a second `office` (4) over unset-rule manual lines: 201.
- At calculate: 200 with the Blocking issue `DUPLICATE SECTION` (`PurchaseCalculator.cs:318-324`, checked before pricing at `:167-171`). The draft can exist, but it can never price or submit.
- The restricted caller gets 403 `MANUAL_ITEM_FORBIDDEN` on every save of that quote, while the corner lasts:
  - the unchanged resubmit (the fleetQuantity sentence, which says "changing it" although nothing changed);
  - a catalogue-only change;
  - either repair (dropping the 3 copy or the 4 copy).
- After the analyst repairs it: 200, and the restricted catalogue edit then saves (200).
- With equal repeated values (`office` 3 twice), the restricted unchanged resubmit is 200 (no lockout).

**Reading.** The lock-out is safe. Only a caller with the rights can create the shape, and the shape already cannot price. While it lasts, a restricted user cannot repair or touch that quote. The answer is a 403 rather than a 400, and its words say a change was made when none was. **Recommend: leave it now (no exemption). Record a follow-up row.** If a restricted user ever meets it, a "sequence-equal on both sides" exemption is a small follow-up. It would only turn the unchanged resubmit into the no-op; it would not let that user repair the draft.

## 4. Mutants
All 8 are real.
- I diffed every `scratch/PricingPolicy.MR<n>.cs` against `scratch/PricingPolicy.head.cs`, and `cmp` shows that head file equals the committed file. Each changes product behaviour exactly as named:
  - MR1 removes `:304-307`.
  - MR2 removes `:308-311`.
  - MR3 moves the call before `:46`.
  - MR4 guards every section id once any counted line exists.
  - MR5 uses `ReferenceEquals`.
  - MR6 uses `Take(1)`.
  - MR7 counts every manual line.
  - MR8 skips K when either side lacks the section.
- The red sets in `out/mutant-red-sets.txt` match the STATUS table exactly, with 0 outside `MPSCALC_434_R`.
- The extra reds are explained by the source:
  - MR1 also fails R7 and R8, which are fleetQuantity refusals.
  - MR4 also fails R6, because line 8 on `lfp` has an unset rule.
- Each mutant was undone: head equals the commit by `cmp`, and my clone at 3fb8e262 passes 30 of 30.
- Red-first, from `out/redfirst/redfirst.trx` parsed per cell:
  - R1 8, R2 10, R7 2 and R8 2 Failed, each message "answered 200".
  - R3, R4, R5 and R6 Passed, 2 each.
  - Counters: total 30, failed 22, passed 8. This matches the claim.

## 5. Totals
- **There are no 30 "not counted as passed".**
  - Base Api trx Counters: total 3863, passed 3863, notExecuted 0. Skipped 0 on the log line.
  - Head: total 3893, passed 3893, notExecuted 0, Skipped 0.
  - 3893 = 3863 + the 30 new results, all `MPSCALC_434_R` and all Passed.
- No trait-based skip applies. Engine 755/755 and Import 202/202 are unchanged.
- The only count quirk is unique names: 3859 at base and 3889 at head, because 4 results share a display name.
  - The duplicated names are `TemplateApiTests.A_body_the_contract_cannot_read_is_400...` (x4) and `...A_price_shaped_member_is_refused...` (x2): truncated Theory arguments.
  - This was there before the change and does not touch it.

## 6. The commit
- One commit on BASE (`rev-list --count` 1).
- Paths are exactly `docs/API.md`, `src/MpsCalc.Api/Quotes/PricingPolicy.cs` and `tests/MpsCalc.Api.Tests/QuoteApiTests.GroupSizeManualLine.cs`, which matches the kit's YOURS list.
- Subject is the kit's, 91 characters.
- Message: 0 non-ASCII. The grep for `B25nn|M188|seat|card|product owner|ruling|Kam|Tuesday|Wednesday|brief` reads 0, with the control `MPSCALC` reading 12.
- Identity: author name and committer email equal the `2_Project_Files` `--local` values. I compared them by program and do not quote them here.
- The diff grep for `.local/`, price book, password, secret, api key and private key reads 0 (control `manual line` 18).
- Added non-ASCII 1 = removed 1 (the kept arrow at `:285`).
- The `docs/API.md` sentences match the frozen text, with backticks on the member names.
- `openapi.json` and the generated copies are untouched.

## 7. The two 403 sentences (STATUS `## READY`)
- They match `PricingPolicy.cs:306` and `:310` filled for `office`, and the test constants `QuoteApiTests.GroupSizeManualLine.cs:19-21`.
- They are accurate to the code wherever the code refuses, with one exception: the F-1 corner, where "changing it" is shown for an unchanged save.
- No new internal names. The `(I-2)` tag sits in the pre-existing `need` phrase (`:53`), which every I-2 refusal already carries, and the kit froze it (F-3).

## Findings
- **F-1 Minor.** `PricingPolicy.cs:304`, `:308`. A stored draft with a repeated section id holding differing fleetQuantity or sites over a counted manual line locks a restricted caller out of every save of that quote, including the unchanged resubmit. That is a 403 instead of (f)'s no-op, with "changing it" in its words. Measured by the probe (section 3). It is safe, since the draft cannot price (`DUPLICATE SECTION`) and only a caller with the rights can create it. The PR body's "Saving the draft back unchanged is still a no-op" (`evidence/pr-body.txt`) is overbroad by this corner. Recommend: leave the code; add one row in the records pass; optionally qualify the PR body sentence.
- **F-2 Info.** `PurchaseCalculator.cs:771`: `feeDevices = s.FleetQuantity ?? deviceQuantity`. On a group with NO counted manual line, a restricted caller may still change fleetQuantity (as ruled), and that moves the group's managed-service fee cost and sell, which are hidden inputs set by the rights holder. This is outside this ruling and outside the Stamp S1 frame. It is not a finding against this diff, but it may be worth a question if the managed-service fee counts as "priced".
- **F-3 Info.** The `(I-2)` tag in both sentences is an internal reference label. It is pre-existing in every I-2 refusal and was frozen by the kit.
- **F-4 Info.** No cell uses a plain Seller token without PricingAnalyst. All restricted cells use the act-as-narrowed analyst (`QuoteApiTests.V4Contract.cs:24`). The same `MaySetQuotePrices` gate applies to both, so this is a coverage note only.
- **F-5 Info.** The commit ends with a `Co-Authored-By: Claude Opus 5.5` tool trailer. It is the repo's convention per STATUS, and it names no person, seat or ruling.

Counts: Blocker 0, Major 0, Minor 1, Info 4.

## FOUND / TESTED / HOW
- **FOUND:**
  - The change meets (a) to (e) at source.
  - (f) holds except in the F-1 corner.
  - No route that writes a draft is left open.
  - The mutants are real and their red sets match.
  - Red-first is real.
  - The totals are explained (no skips).
  - The commit is clean.
  - Main has not moved.
- **TESTED:**
  - Build of `tests/MpsCalc.Api.Tests` at head in my clone: rc 0, 0 warnings.
  - The filtered 30 cells plus my probe, in both modes: 32 of 32.
- **NOT TESTED:**
  - The whole suites. I relied on the seat's trx, parsed by me.
  - The mutants. I re-read their sources and red sets but did not re-run them.
  - CI.
  - Any hosted path.
- **HOW:**
  - GitHub GETs for main, the branch ref and the open PRs.
  - Git read verbs.
  - grep and sed over the head tree.
  - python parsing of the trx files.
  - `diff` and `cmp` of the mutant files.
  - One heavy build under `.heavy-lock-1`, then light filtered runs.
  - Nothing written in any project except the lock directory I took and then released (holder moved, directory removed).

GATE B2579-M188: GO WITH FINDINGS
