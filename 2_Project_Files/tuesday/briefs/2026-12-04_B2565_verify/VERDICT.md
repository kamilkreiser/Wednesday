# VERDICT B2565: G1 gate, MPS seat M187 (V4 quote contract, MPSCALC-434 to 438), round 1 of 2

Reviewer: independent, read-only (Opus 5.5). Clock 11:02:56 to about 11:08 AEDT 2026-12-04 (date). Form: commission B2546 lane M (gate B2538's form), one head. Instruments: gh api -X GET under the project GH_CONFIG_DIR (account matches datasec: 1); git read verbs (show, diff, log, grep, rev-parse, status) in the seat's clone; python3 -I over copies of the head and base contract files, the seat's trx and Vitest JSON (copies in my session scratch). No build, test, PR, comment or write in the project. No dotnet test was run by me.

## Head and base, re-read by GET (11:03:19)
- main = 56be6107b81c597a2e44070c2fe4b62a69e68f22 (= kit S2, the squash of MPS #238). Unmoved.
- git/matching-refs/heads/b2561c: one ref, refs/heads/b2561c/m187-mps-v4-quote-contract = ade3662c3feb3110f24f5c590f7ff3ff127286d5. The seat's clone HEAD is the same sha; its tree is clean.
- compare main...ade3662c: ahead 6, behind 0, merge base 56be6107. Behind 0, so the head merges cleanly onto main as it stands.
- 15 files = the kit's YOURS list (13 product, doc and generated paths plus the new QuoteApiTests.V4Contract.cs) plus QuoteApiTests.QuantityRule.cs (ANSWER-1). No lockfile, manifest, engine, scripts or workflow path.
- Six commits in a straight chain from 56be6107: 434, 435, 436, 437, 438, then the sync. Each subject ends with its ticket. Author and committer of each = kamil.kreiser@datasec.com.au (the repo's configured identity). The word count of B25, seat, Tuesday, ruling, card, Kam or M187 in each message is 0. Each message ends with a Claude Opus 5.5 Co-Authored-By trailer. Per commit, the added src and contract lines name only their own ticket, apart from comment lines such as "MPSCALC-434 on".
- Open PRs 0. actions/runs?head_sha=ade3662c: total_count 0, as expected. No hosted run exists: the PR's run will be the first.

## THE NAMES: PASS
A program over the parsed docs/api/openapi.json at base and at head collected every properties key and every enum string.
- Added: fleetQuantity, managedServiceCostPerDeviceMonth, managedServiceSellPerDeviceMonth, sites, volumeBasis (properties); FleetTotal, PerSite (enum strings).
- Removed: none. Outside THE NAMES: none. The control (fleetQty planted in a copy) was reported.
- site, devices, pricingMethod, PerDevice, markupOnCost and marginOnPrice already existed at base and are reused.
- components/schemas: 117 = 117, with the same keys. components/responses are equal.
- Schemas that changed: FleetLineInput (+volumeBasis), PurchaseSectionInput (+5 members), PurchaseBomLineInput (+volumeBasis; PerSite appended to quantityRule), PurchaseLineResult (PerSite appended to the existing quantityRule enum, which is an enum value and not a new member), UpdateDraftRequest (the reason's description text only). Each changed input stays additionalProperties false. The sites item schema is inline with required [site, devices].
- No response member and no problem code were added. The 403 uses the existing INTERNAL_INPUT_FORBIDDEN code.
- web/src/api/generated/openapi.snapshot.json is cmp-equal to the head contract. SOURCE.txt names commit 4bb8f8c1 and blob 647fb4c2.

## THE PROPERTY (a) to (g)
- **(a) State, store, read.** PurchaseMapping.cs:32-37 passes each section member by name into the engine's PurchaseSection, and :41 passes the line's VolumeBasis. Mapping.cs:40 passes the rental basis.
  - Cells: F1 (3 x 2 reads 6, and the non-group control stays 5), V1 (503 against the control 6036), V2 (X-34 deal usage), M1 (40/60 a month), S1 (100 against the control 96), G1 (quantity 2, rule PerSite, result valid against the contract), G2, G3 (the engine's note read from the engine source by regex).
  - Each cell reads its value back from GET as well. Each would fail on a broken product: MQ1, MV1 and MS1 red F1, V1 and G1 respectively. A dropped section PricingMethod or fee map would red S1 or M1.
- **(b) Unset draft as base: PASS.** Every new DTO member is JsonIgnore WhenWritingNull (Dtos.cs). The engine side leaves each of them out of the input hash at null or default (PurchaseInput.cs: the section members WhenWritingNull, the line's VolumeBasis and QuantityRule WhenWritingDefault; QuoteInput.cs FleetLine.VolumeBasis WhenWritingDefault). So Mapping's explicit PerDevice for an unset rental basis hashes as base.
  - F3 asserts the base literal f9b3a28e...5f92, which the seat printed at base in both hosts by a throwaway cell (now quarantined). F3 also asserts 0 of the five names in the stored draft, with a markupPercent control.
  - V4 asserts that stating PerDevice keeps the purchase and rental hash, with a FleetTotal control.
  - F3 reads the stored draft through GET, not the store's file bytes. Byte-equality of the file is DERIVED from WhenWritingNull.
- **(c) The two fees and the section pricingMethod behave as markupPercent: PASS on every FACT 7 surface.**
  - Refused: PricingPolicy.cs:62-74, inside the same !copy step-1 block as markupPercent. The detail is "sections[<id>].<name> is an internal input; setting it needs ...". Cells M2 and S2 cover create and edit, with a control.
  - Never returned: Redact :375-377 (GET, and the snapshot through RedactDraft). The restricted snapshot drops PriceAudit (QuoteEndpoints.cs:813, :1145). The projection is internal-only (PurchaseMapping.cs:280, :358). Cells M3 and S3 cover GET, snapshot and version-diff, with controls.
  - Kept on edit: step 4 :208-213, by section id. Cells M4 and S4.
  - Audited: PriceAudit.cs:56-59, which renders the enum with ToString as the line's audit already does at :70. Cells M6 and S5 (PRICE_REASON_REQUIRED, one entry per field).
  - Class I: Proposal.cs:233-234.
  - Technical limit: 0 to MaxMoney in Group(). Cell M5.
  - Copied by Duplicate: DERIVED only, and confirmed by my reading. QuoteEndpoints.cs:565-577 copies source.Current.Draft whole, and Apply(copy: true) skips step 1 and returns the copy as copied (:193-194). No cell measures it (F-4).
  - V1, V2 and V5 are class N and not audited, per Q-5.
- **(d) Refusals: PASS.** Each is a 400 naming the path, in a FACT 8 form or the reader's sentence (F2, V3 x16, S6, G4 x8, G5). The one new form is the overflow sentence (HOLD 72, below).
- **(e) No accepted request makes the engine throw: PASS (DERIVED, plus F4 at the bound).**
  - Group() refuses at save any group whose counted quantity exceeds 1,000,000. The count is N x typed for a per-device line, S x typed for a PerSite line, and typed otherwise; optional and credit lines are counted too (the safe side). It runs in PurchaseValidation.Errors, which create, edit and duplicate all call before storing.
  - Engine products: checked(n x q) is at most 2000 x 1,000,000 = 2.0e9, under 2,147,483,647. A PerSite product is refused at save before it could exceed that. A PerSite line or a sites list on a non-group section is Blocked by the structure check (PurchaseCalculator.cs:342-344, :401-403) before the extension at :181-184.
  - Int sums: :191 (the tier pool, quote-wide), :768 (a section) and :956 (deal usage). Each group counts at most 1e6, and there are at most 500 lines (MaxBomLines) of at most 1e6 each. So the worst quote-wide sum is about 5.2e8, inside int.
  - F4 shows 2000 x (1e6 + 1e6), 2000 x (500 + 1) and a PerSite 2 x 1e6 refused 400 with nothing stored, and 2000 x 500 stored and calculated (200, quantity 1,000,000). MQ2 reds F4.
- **(f) Copies equal; ENGINE.md: PASS.** contract.sync.test.ts passes (RELAYED: the head Vitest JSON holds it passing). ENGINE.md changes only the named clauses: lines 40, 162, 164, 165, 166, 167, 170, 172 (8 in, 8 out).
- **(g) Suites, re-judged from the seat's reports (copies; python3 -I):**
  - Engine 755/755 to 755/755 and Import 202/202 to 202/202: names lost 0, added 0, changed 0.
  - Api 3749/3749 to 3863/3863 (trx Counters): lost 2, added 116, changed 0, added-not-passed 0. The only names lost or added outside MPSCALC_43 are the three_names to four_names rename, x2.
  - Vitest 1756 to 1756, success true at both: lost 0, added 0, changed 0.
  - RELAYED from STATUS, not re-run: Playwright 262 passed and 17 skipped at both, lint, audit, the Entra build, and the python loop (test_infra rc 1 at both, no bicep).
  - The head trx used is the 10:41 run. The 10:35 run is the overlapped one (C-5), whose 77 failures were files deleted under it.

## ANSWER-1: PASS
- git diff -U0 base..head of QuoteApiTests.QuantityRule.cs: 2 lines out and 2 lines in (the method name, and the :193 array with PerSite last). They are in the 438 commit.
- Census re-run by me at 56be6107: '"FixedPerGroup", "Manual"' has 3 hits, the cell (:193) and openapi.snapshot.json :1715 and :1927 (generated, rewritten by the sync).
- The FixedPerGroup files under tests, web/src, web/e2e, scripts and tools are the 9 the seat listed. The other six each assert single values or iterate the names one by one; none pins the list.
- The rename is the only name lost or added outside the cells (see (g)).
- MQ1's red set (F1, F4, M1, G1, G2, G3, each x2) MATCHES ANSWER-1, as RELAYED from STATUS and the mutants2 run.

## The new 400 sentences (verbatim; [i] = section position, [j] = site position)
NEW WORDS (for the word pack; the merge is not held):
- `sections[i].fleetQuantity takes the section's counted quantity beyond 1000000.` It is always at the .fleetQuantity path, even when PerSite lines cause it.

Existing forms with new paths:
- `sections[i].fleetQuantity is from 0 to 2000.`
- `sections[i].managedServiceCostPerDeviceMonth is from 0 to 1000000.`
- `sections[i].managedServiceSellPerDeviceMonth is from 0 to 1000000.`
- `sections[i].sites holds at most 50 entries.`
- `sections[i].sites[j].site is 1 to 100 characters.`
- `sections[i].sites[j].site contains a control character.`
- `sections[i].sites[j].site is required.` (JSON null for site; DERIVED; missing from records-note, see F-5)
- `sections[i].sites[j].devices is from 0 to 2000.`
- `sections[i].sites[j] must not be null.`

The reader's existing sentences apply at the new paths: "is not exactly one of the names the contract lists.", "has a value of the wrong type.", "is required."

The new 403 detail form, under the existing code: `sections[<id>].<managedServiceCostPerDeviceMonth|managedServiceSellPerDeviceMonth|pricingMethod> is an internal input; setting it needs the Seller role and the internal-metrics permission (I-2).`

## The roll-forward read, judged as a deploy-card fact
The seat measured it on the local file store, with the base build's dlls (cmp-equal to out/base-build). The base build refuses a head-written quote file that holds the new members ("it is not a quote document"). The quote is not loaded and the file is untouched. The control loads.

The project's own guard does not cover this. scripts/deploy-package.py holds ROLLFORWARD_FLOOR 0217044e, and newtype-count counts only the carePack and staging itemClass. So after this head is deployed and any quote states a V4 member, deploying an older package is NOT refused, and the older package hides those quotes. See F-1. Snapshot files were not measured.

## Q-6 judged (shape v)
A caller without the right may change fleetQuantity or sites. Step 2 compares a manual line only as typed (SameLine), so the change alters the counted quantity, cost and sell of a stored manual PerDevice or PerSite line on that group. At base, that caller cannot change a manual line's quantity. DERIVED by reading; no cell.

No internal value leaks, so it is not a merge-blocker under Tuesday's Q-6 default. But it widens step 2's reach and is not said in the PR body (F-2).

## Findings
- Blocker: none.
- Major: none.
- F-1 Minor (deploy, outside the lane): the roll-forward floor guard does not know the V4 members. After deploy, an older package can be deployed over V4 quotes and hides them. The deploy card must state roll-forward-only past the squash, and a follow-up must extend newtype-count and the floor in scripts/** (not YOURS).
- F-2 Minor (Q-6, owed question): a caller without pricing rights can change the counted quantity of a stored manual line through the group's fleetQuantity or sites. Allowed by the Q-6 default; needs a BACKLOG question for the product owner and a line in the PR body.
- F-3 Note (evidence): commits 434 to 437 each leave F4 red x2 (C-3, disclosed). Only the squashed head lands, and every cell is green there.
- F-4 Note (evidence): "copied by Duplicate" and MPSCALC-437's "a line with its own method keeps it" are DERIVED, not cell-measured. Both were disclosed, and the first was confirmed by my reading.
- F-5 Note (records): records-note's sentence list omits the reachable `sections[i].sites[j].site is required.` (an existing Text form).
- F-6 Note (evidence): STATUS says the push's `rc=$?` printed empty "because zsh has no PIPESTATUS". $? does not depend on PIPESTATUS, so that reason does not explain the blank. The push is proven by the GET read-back (mine at 11:03 agrees).
- F-7 Note: Group() walks every BOM line for each group section, inside a sections loop that is not capped at MaxSections (the existing walk pattern). The cost is bounded by the request body. Not a defect of this round.

## NOT tested
The PR's hosted CI and CodeQL (no run exists). Playwright, lint, the build and the python loop are RELAYED. The hosted store, and snapshot files under the base build, were not read. Nothing was deployed. No PR was opened, commented on or merged by this gate.

GATE B2565-M187: GO WITH FINDINGS @ ade3662
