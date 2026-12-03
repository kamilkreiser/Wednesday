STARTABLE: YES

# B2561C DRAFTER REPORT: lane C, ML1 MPS quote contract, seat M187

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2561C_SEAT-M187_mps-v4-quote-contract.md` (163 lines, ASCII, 6 stamp slots left as four underscores). Sidecar: `...md.measured` (79 claims, 79 measured; `stamp_check.py <kit>` exit 0). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s373/d2561C/` (tickets `t434.txt` to `t439.txt`, `card_names.txt`, `src/` raw files by GET, `tar/` the main tarball, `refs.txt`, `claims.txt`, `old_sidecar_1.measured` (the first skeleton, moved aside after a line shift)). Clock reads by `date`: 09:14:50 first, 09:22:53 before writing the kit.

## BLUF
- One lane, one branch, six commits (434, 435, 436, 437, 438, then the contract sync), Opus builder C3, G1 gate, base main `56be6107`. All five tickets are open at source: every approved name reads 0 times in `src/MpsCalc.Api`, the Api tests and `web/src`.
- **The names match (sweep question 3).** The card reads ruled, choice a. The names are listed at `CLARIFICATIONS.md:3833` (C-209) and in Tuesday's card draft `2026-12-02_B2495_MPS-NAMES-CARD-DRAFT.md` (V1 to V5). Every ticket's proposed name is on that list (table below). Step 0 of the kit repeats the match and STOPS on any other name. **No name is missing. The kit therefore forbids any new response member, schema component or problem code, because none of them was on the card.**
- **MPSCALC-439 is not in this lane.** Its four files (engine `Records.cs`, `WorkbookRules.cs`, import `SynnexBook.cs`, `PriceBookImporter.cs`) share no file with 434 to 438.
- **Three design points the tickets left open are the kit's Questions, each with a default:** the fleet-quantity bound (Q-2), an overflow guard (Q-3) and the sites bounds (Q-4).
  - Q-3 is the sharpest. The engine's group extension and its int sums throw past 2^31 (FACT 6). Two lines of 1,000,000 in a group of 2,000 would turn a save into a 500 at calculate, so the kit makes the Api refuse such a draft. That refusal needs one new 400 sentence, which goes to the word pack (HOLD 72); the merge is not held for it.

## Names match (ticket -> proposed name -> approved list)
| ticket | ticket's "Proposed for that card" | C-209 `:3833` / draft row | match |
|---|---|---|---|
| MPSCALC-434 | fleetQuantity | `fleetQuantity` on a purchase section / V1 | yes |
| MPSCALC-435 | volumeBasis; "the spelling of its two values goes on the same card" | `volumeBasis` with `PerDevice` (default) and `FleetTotal` / V2 | yes |
| MPSCALC-436 | managedServiceCostPerDeviceMonth and managedServiceSellPerDeviceMonth | the same two, internal / V3 | yes |
| MPSCALC-437 | pricingMethod on the section, with the line's two existing values | `pricingMethod` with `markupOnCost`, `marginOnPrice` / V4 | yes |
| MPSCALC-438 | sites, site and devices; the new rule value follows MPSCALC-358 | `sites`, each `site` and `devices`; `PerSite` (which "settles the spelling question open on MPSCALC-358") / V5 | yes |
Card: `decision_queue.sh show datasec-mps-names-card-1202` printed `status:  ruled`, `choice='a'`, ruled_ts 2026-12-03T08:29:35. The option detail is quoted in the kit's Authority. Option a's detail does not list the names themselves, which is why the match rests on C-209 and the draft.

## Facts re-measured (instrument; control)
1. Main `56be6107b81c597a2e44070c2fe4b62a69e68f22` (gh GET `git/ref/heads/main`, 09:16:07). Open PRs: 0. `heads/b2561`: 0 rows (control: `heads/b2535a1` 1 row). The tree has 826 entries and is not truncated.
2. Tickets 434 to 438 (Jira GET): each Backlog with 0 comments. MPSCALC-358 is Backlog with 3 comments; MPSCALC-264 and -268 are Backlog. 439 was read whole.
3. `Dtos.cs` and `openapi.json` blobs moved since the tickets' `52121bed` (`92305e92`, `1422be0a`), while `Mapping.cs` and `PurchaseMapping.cs` are unchanged. Every pointer in the kit was re-printed at `56be6107` by grep or awk over the tarball.
4. Name census: 0 hits in the Api, the Api tests and `web/src` for each of fleetQuantity, volumeBasis, both fee names, SiteAllocation and FleetTotal. Control: `markupPercent` has 51 hits in the Api. `PerSite` has 1 hit, the lower-case refused row (`grep -c -F perSite` gives 1; the `usageOnly` control gives 1).
5. `PurchaseMapping.cs:113` `Dto()` has a throwing default arm at `:119`. Without a `PerSite` arm, a PerSite result line would be a 500. This is cell G1 and mutant MS1.
6. The python CI job reads `Dtos.cs` (`test_deploy_pre1.py:37`, `_forms.py:36`, `test_deploy_rollforward.py:37`), so the kit has the seat run that loop at base and head (DRAFTER_RULES rule 8).
7. Toolchains: dotnet 10.0.404 and node v24.22.2 by path. Chrome is 158.0.8127.107.
8. Ports: nothing listens on 5180 to 5199 (`lsof`). Port 5194 is named in 0 SEAT kits of 12-03 and 12-04, and 5193 in 1 (M186). There is no MPS pane, no heavy or git lock, and no `b2561*` name in `<P>/.tools`.
9. Output words come from the saved logs of M186's real runs (`.tools/b2535a1-m186/logs/`):
   - Vitest: ` Test Files  150 passed (150)`, `      Tests  1755 passed (1755)`.
   - dotnet: `Passed!  - Failed:     0, Passed:  3749, ... Total:  3749, Duration: 5 m 55 s - MpsCalc.Api.Tests.dll`. The whole Api test project takes about 6 minutes, so it is heavy.
   - Playwright stub: 261 passed, 17 skipped.

## D-decisions (the drafter's; each reversible at the stamp)
- D-1: Builder Opus (C3). The project `CLAUDE.md` has no model line (82 lines, 0 hits for `model`), so the commission's rule gives Opus, and the unfrozen design suits it.
- D-2: No frozen product text. The kit holds a property, a per-ticket work list and closed cell and mutant lists, as a design kit.
- D-3: One new partial test file `QuoteApiTests.V4Contract.cs`. Every cell runs in DevStub and again under Entra through `QuoteApiTestsUnderEntra`. Filters use the method token `MPSCALC_43`, because a partial file is not in a test's full name.
- D-4: The `sites` item schema is inline, so no new `components/schemas` name reaches the contract or `schema.ts`.
- D-5: `QuoteEndpoints.cs` is READ-ONLY. A need to edit it is a STOP, which is also why Q-3's alternative is not the default.
- D-6: `docs/ENGINE.md` is in YOURS for the 8 named clauses only (Q-7).
- D-7: PR title at most 110 characters (gate B2546 F-1).

## Q-questions for Tuesday (each default already assumed in the kit)
- Q-1: one lane, six commits (default) or five stacked branches.
- Q-2: fleetQuantity 0 to 2,000 (default) or 0 to 100,000.
- Q-3: the Api refuses a section whose counted quantity exceeds 1,000,000, with a new sentence for the word pack (default), or catch the overflow at calculate (outside YOURS).
- Q-4: sites at most 50 entries, a name 1 to 100 characters, devices 0 to Q-2's bound; blank and repeated names are left to the engine (default).
- Q-5: the fee and the section method are class I, internal and audited; the others are class N and not audited (default).
- Q-6: a caller without the right may change N or the sites on a group holding a manual line (default allowed; flagged to the gate).
- Q-7: edit the 8 ENGINE.md clauses (default).
- Q-8: opus, C3, G1 (default).
- Not in the kit, for Tuesday: the port. 5194 is free by `lsof` and the kit scan, and goes in S7.

## UNMEASURED
- Base test totals at `56be6107`, and the fixture `inputHash` (the seat prints both at Step 2).
- Whether the web stub (`web/src/api/stub/**`) or any existing Vitest cell reads the generated `schema.ts` in a way the new optional members break (`tsc -b` at Step 3 decides it).
- Whether an existing Api cell pins the three-value quantity-rule enum or the five-member section in a way `PerSite` or the new members turn red. Only `QuoteApiTests.QuantityRule.cs` was read. A red there is HOLD 70, never the seat's edit.
- The roll-forward behaviour of a base build reading a head-written store file. `QuoteFileStore` reads with `ReferenceStore.JsonOptions`, not the strict Api reader, so what base does with an unknown enum value is unread. Step 6 records it.
- Every cell's expected figure is PREDICTED from the ENGINE.md rows; none was run.
- The PRs that landed the engine halves: #140 and #155 are relayed from MPSCALC-438's text, and the fee's PR number was not read (branch `b1015/...` named instead).

## Fences and disclosures
- Read-only throughout.
- Written: this report, the kit, its sidecar, and files in my scratch only. One skeleton sidecar was moved (not deleted) to scratch when a one-line insert in the kit shifted the claim ids.
- Network: GitHub `gh api -X GET` only, under the MPS project's `GH_CONFIG_DIR` (refs, compare, search, contents, one tarball); Jira GET only (issue and comment counts; the token was read in-process by the sweep's `jq.py`, never printed).
- Decision store: one card read by `decision_queue.sh show` with the exact id into scratch; no `list`.
- Read inside the MPS project:
  - `CLAUDE.md`, and `CLARIFICATIONS.md` lines 654-690, 3725-3740 and 3825-3845, plus grep hits.
  - M186's saved logs under `.tools/b2535a1-m186/logs` (read only).
  - `find -maxdepth 1` on `.tools`.
- Not read: `Source_Documents/`, `3_Access_Keys/`, `4_Credentials/` beyond the `.env` read in-process by `jq.py` and the `.gh-config`, `.local/`, any price book, HPSM or HPSM-POC.
- No dotnet, npm, test, browser, az, ssh or docker; no lock taken; no host touched.
- Tuesday's own tree: Tuesday's card draft B2495 (read whole, because it holds the name list C-209 relays) and the M186 kit, answers and gate verdict.
- The underscore-aware name scan of the kit found 0 (control `x_by_kam_y` gives 1); non-ASCII characters in the kit: 0.
