# VERDICT B2632: G1 gate, MPS PR 242 (seat M190, kit B2620E, MPSCALC-439 two-tier model), round 1 of 2

Reviewer: independent, read-only (Opus 5.5). Clock 11:32:05 to 11:40 AEDT 2026-12-05 (`date`). Form: gate B2565 (commission B2565, VERDICT B2565).

Instruments:
- `gh api -X GET` under the project GH_CONFIG_DIR. The account check `| grep -c -i datasec` printed 1.
- git read verbs on the seat's clone.
- A clone of the seat's clone at 0d1d103, its origin removed, in `fleet/state/s408/g2632/clone`. Inside it, two worktrees: `base` at 604358b and `mut` at 0d1d103.
- dotnet 10.0.404 (the project's `.tools/dotnet-10.0.404`, CLI home in my scratch). Builds and filtered `dotnet test` runs were done in my scratch only. I took no heavy slot and made no whole-suite run.
- python3 -I over copies.

Nothing was written in the project, on GitHub or in Jira. No mail was sent and nothing was posted to the board. I read no price book, no real workbook and no `.local/`.

Evidence is beside this file:
- `probes/`: my own test files, scratch only and never committed.
- `logs/`: the filtered result lines of every run.
- `i5-sha256.txt`
- `checks.txt`

## Head, base, PR (GET, 11:32:14 and 11:39:45)
- PR 242: open, not merged, not a draft. Head `b2620e/m190-mps-439-two-tier-engine-importer` = 0d1d10389d367449918bc7235529fb94e53772c2. Base main = 604358bcadfd24e2c464ed835c6375a0afe9eb95, unmoved at both reads. Mergeable true; mergeable_state was `blocked` at 11:32 and `unstable` at 11:39 (checks running). Reviews 0, comments 0.
- compare base...head: ahead 1, behind 0, merge base 604358b. 15 files, +822/-70.
- One commit. Author and committer are both kamil.kreiser@datasec.com.au.
- **Checks at 11:39:45** (8 check-runs; workflow runs `ci` #47454950966 in_progress and `PR #242` dynamic success):

| check | state |
|---|---|
| CodeQL | success (it read `neutral` at 11:32:24) |
| Analyze (actions) | success |
| Analyze (csharp) | success |
| Analyze (javascript-typescript) | success |
| Analyze (python) | success |
| python | success |
| **dotnet (build Release, 0 warnings; test)** | **in_progress** |
| **web (npm ci, lint, test, production build)** | **in_progress** |

  The hosted dotnet and web results are NOT TESTED by this gate.
- PR body = the seat's `pr-body.txt` (cmp identical).

## Q1 The rule: PASS
Code read:
- **Rental.** `QuoteCalculator.cs:74-76` counts the pool quantity per `TierPool` (SUMIF, unchanged) and passes `reference.TierModel` into `AppliedTier`, then into `TierForPool`. `TierForPool` (:262-274) does this:
  - ThreeTier: byte-for-byte base logic.
  - TwoTier: Standalone is Scale; `>= ScalePlusThreshold (40)` is ScalePlus; otherwise Scale.
  - Any other model throws.
- **Portfolio pools.** :629 passes the model.
- **Purchase.** `PurchaseCalculator.cs:187-191`: the pool is unchanged (catalogue device lines that are not optional, not credit and not usage-only, grouped by TierPool). `TierOf` (:196-206) passes the model, and a line with no pool takes `BaseTier(model)`.
- **Callers.** `git grep` finds 4 calls to `TierForPool`/`AppliedTier` in src. All pass the model.

My own probes at head (`probes/GateHeadEngineProbe.cs`; `logs/head-probe-engine.txt`):

| probe | result |
|---|---|
| rental 39 | Scale 500 |
| rental 40 | ScalePlus 450 |
| rental 20+19 in one pool | Scale |
| rental 20+20 in one pool | ScalePlus on both lines |
| rental two pools of 30 | Scale 500 and Scale 700 (never 60) |
| rental 39.5 | Scale |
| rental Standalone at 45 | Scale |
| purchase 39 | 500 |
| purchase 40 | 450 |
| purchase 20+20 | 450 |
| purchase pools 30 and 30 | 500 and 700 |
| purchase 39 plus 1 optional device line | 500 (the optional line is not counted) |
| purchase Standalone at 45 | 300 |

## Q2 No silent price: PASS, with F-1 and F-2 (Minor)
- **Records.cs.** `DeviceRecord.PriceFor` names Core, Growth, Scale and ScalePlus. ScalePlus is `ScalePlusPrice ?? throw`, and `_` throws. `DeviceOptionRecord.PriceFor` returns ScalePlus, or Blank when there is none, and `_` throws. In the probe, a three-tier record's `PriceFor(ScalePlus)` throws InvalidOperationException, and an unknown tier or model throws ArgumentOutOfRangeException. C3 is confirmed: no `_` arm returns a price.
- **PurchaseCatalogue.CostFor.** It names all four tiers, and `_` throws.
  - A two-tier row reads Core blank, Growth blank, Scale 500, Plus 450.
  - A three-tier row reads Plus blank.
  - The API inventory's `t.Core.Value` therefore reads null (unavailable), not 0.
- **ReferenceData** refuses mixed device and option models, and refuses a two-tier device whose Scale Plus is null (E10).
- **Core and Growth stored as 0 (C4).**
  - Reached only through `PriceFor(Core/Growth)`. Under two tiers, only an override can produce those tiers, and the override is blocked before pricing.
  - No other src reader of `CorePrice`/`GrowthPrice` prices a quote. `ParityProof` and the validator do not price anything.
  - Under MU6 the guard is gone, and a rental Core override prices the hardware at **0 with no issue** (`logs/mu6-probe.txt`). One check stands between the stored 0 and a total (F-2).
- **Options.** A two-tier option with no Scale Plus cell, at a pool of 40, is `NO PRICE` with a **Review** issue and 0 capital (rental). On purchase the line is `NO PRICE` and left out of every total. ENGINE.md X-48 states this, and it is base's FR-HW-008 treatment of any blank tier cell (F-1).

## Q3 Three-tier byte for byte: PASS
- **E9's pinned value.** At base, my own probe printed the three-tier hash `559ddd5585cfe588a4db1606583905e8fa9881323a0e67bd748a16b6d20a7e4b` (= E9's pin), purchase hash `047711e7...7bfb`, tiers `Core:1000, Growth:901, Scale:802, Scale:803`, and versions `0.1.0-lane1 0.2.0-b17-purchase`. Head prints the same four values.
- **I5 bytes.** At base, my own probe wrote the three-tier synthetic document: 34,601 bytes, sha256 7c67faea...f76a. It is cmp-identical to the seat's `out/i5-base.json`, and cmp-identical to the document head writes for the same book (`i5-sha256.txt`).
- **I6 load.** The base document loads at head: model ThreeTier, device records equal, option records equal, version equal. Lineage codes are `SYNNEX-TIERS, CPP-RULE, CARE-PACKS, GOVERNED-FIELDS | OPTION-LOOKUP, PANEL-BLOCK`.
- **Pins at head, all Passed:** E8, E9, I5 (with `MPSCALC_439_I5_BASE` = the seat's file; "byte-identical"), I6, and the 5 input-hash pins:
  - DealUsageTests `A_quote_without_deal_usage...`
  - VolumeBasisTests R29 and X34
  - ComponentQuantityRuleTests `The_input_hash..._sites...`
  - QuoteApiTests and QuoteApiTestsUnderEntra `MPSCALC_434_F3_absent_is_base`

  The ANSWER-1 guards also pass: RentalPartsCorpus R28_v and B105_162 (the whole filtered set, 23/23).
- **The pin literals** at the 7 FACT 4 lines are unchanged: the diff touches no existing test file. Numstat shows tests 229/0, 47/0 and 209/0 (the new files and SyntheticBooks.cs, all additions).
- **Default omission.**
  - `[property: JsonIgnore(WhenWritingDefault)]` is on `SourceVersion.TierModel` (default ThreeTier), on `DeviceRecord.ScalePlusPrice` (decimal?, null) and on `DeviceOptionRecord.ScalePlus` (SourcePrice?, null).
  - E9 asserts that "TierModel" and "ScalePlus" are absent from the three-tier JSON. I5 asserts that `tierModel` and `scalePlus` are absent from the stored document.
  - MU5 (below) proves the hash sees the model.

## Q4 The importer: PASS, with F-3 (Minor)
- Neither shape gives TIER COLUMNS NOT RECOGNISED (I3, and my probe of a three-tier book with an added `Scale Plus 40+` header). Mixed shapes give TIER COLUMNS MIXED (I4 x2). Scale Plus is read from its own column in either order (I1 and I2; my controls in both orders give the same 4 price pairs).
- **The MU4 class, at the code.** The Price List Scale rule is `StartsWith("Scale") && !StartsWith("Scale Plus")` (ordinal), and Scale Plus is `StartsWith("Scale Plus")`. Cell text is whitespace-normalised (`Cell.Normalise`).
- Probe of 8 Scale Plus header variants, each in both blocks and in the A4 block only:
  - Refused (TIER COLUMNS MIXED, nothing imported): `Scale plus 40+`, `SCALE PLUS 40+`, `ScalePlus 40+`, `Scale+ 40+`, `Scale 40+`, and `Scale plus 40+` placed left of Scale.
  - Imported correctly: `Scale Plus\n40+`, `  Scale   Plus 40+ `, `Scale Plus`.
  - No variant was misread as Scale.
- **Model sheets.** Exact `Scale` / `Scale Plus` only. `Scale Plus 40+` and `Scale plus` on a sheet are refused MIXED.
- **Price cells.** A blank Scale Plus cell is refused INVALID TIER PRICE. A cell holding 0 imports as 0 (F-6).
- **Residual (F-3).** Col() takes the LEFTMOST header that starts "Scale" and is not "Scale Plus". A stray `Scale note` header left of the real Scale column was taken as Scale. My probe caught it only because that column's cells were text (INVALID TIER PRICE). A numeric stray column would be read silently. This first-match rule is base's for all three tiers.

## Q5 Cells and mutants: PASS
- **At head.** Engine `MPSCALC_439_` Total 12, passed 12 (11 attributes; the E7 Theory has 2 rows). Import Total 7, passed 7 (7 attributes).
- **At base**, with the head cell files and the head SyntheticBooks.cs copied into my base worktree:
  - `dotnet build` rc 1. The errors are only in TwoTierModelTests.cs (42 lines, 10 distinct messages) and TwoTierImportTests.cs (58 lines, 8 distinct).
  - The kit accepts compile red as red-first for E1-E7, E9 (two-tier half), E10, I1, I2, I4 and I3's head half.
  - The guards were green at base by my independent probes: E9's value and E8's tiers (above), I5/I6 (above). I3's base half printed 6 Blocking `PRICE COLUMN NOT FOUND`, matching the seat's record.
- **Mutants**, applied in my `mut` worktree one at a time. Each was built with 0 warnings and 0 errors, run filtered, then restored from a before-copy, with `cmp` OK and `git diff --quiet` OK:

| id | mutant | red at my run | seat's table |
|---|---|---|---|
| MU2 | `Tier.ScalePlus => ScalePrice` (DeviceRecord.PriceFor) | E1, E3; I1 | E1, E3; I1: match |
| MU6 | `OverrideFitsModel` returns true | E7(Core), E7(Growth) | match |
| MU4 | Price List Scale rule = base `StartsWith("Scale")` | I2 | match |
| MU5 | JsonIgnore removed from `SourceVersion.TierModel` | E9; I5; Engine pins DealUsage, R29, X34, ComponentQuantityRule (4) | match (the Api F3 x2 half was not re-run by me) |

  MU1 and MU3 were not re-run and are RELAYED from STATUS.

## Q6 Override block (Q-4): PASS
- **Placement.** `CheckTierOverrides` (rental, every fleet line with a device SKU) and `CheckTierOverride` (purchase quote-level X-36) both run before the "any Blocking, return" early exit (QuoteCalculator.cs:48, PurchaseCalculator.cs:168).
- **Probe results:**
  - Growth override on line 2 only, with line 1 at 40: NOT PRICED, `TIER NOT IN SOURCE@fleet[2].tierOverride`. The whole calculation is blocked and no line is returned.
  - Rental Core override: blocked.
  - Purchase Core and Growth overrides: NOT PRICED, `quote.tierOverride`, `Purchase.Lines` null.
  - Scale override at 40: Scale 500 on both rental and purchase. Auto at 40: 450 (E7).

## Q7 Scope and words: PASS, with F-5 (Info)
- **Paths.** The 15 paths are exactly the kit's YOURS list (by program, with a control that fires).
- **Nothing outside YOURS.** `git diff --quiet 604358b HEAD` over `src/MpsCalc.Api docs/api docs/API.md web src/MpsCalc.Engine/Input src/MpsCalc.Engine/Results src/MpsCalc.Import/Parity src/MpsCalc.Import/Workbook tools scripts infra .github *.csproj Directory.Build.props global.json` gives rc 0.
- **ASCII.** 822 added lines, 0 non-ASCII (control 1).
- **Commit message word counts** (`grep -o -i -F`; control MPSCALC 1): B26, B2620, M190, seat, Tuesday, Wednesday, Kam, ruling, ruled, card, "product owner", C-205 and C-198 are each 0.
- **PR body:** the same words are each 0 except `card` 1. The first line names the names card id `datasec-mps-two-tier-names-1205` (F-5).
- **Comments citing the ruling, both allowed by the kit (THE CHANGE).** WorkbookRules.cs cites "CLARIFICATIONS C-205". The ENGINE.md X-48 row quotes C-205's rule text.
- **Claims graded against the diff and STATUS.** Every PR body claim I checked holds: the rule, the counts basis, Standalone, the overrides, the error codes, the three-tier guarantees, the cell table and the mutant table (MU2, MU4, MU5, MU6 re-run by me). The base and head totals (755/202/3893 -> 767/209/3893) are RELAYED from STATUS; I did not re-run whole suites.

## Findings
- **Blocker: none.**
- **Major: none.**
- **F-1 Minor (Q2, options).** A two-tier option whose Scale Plus cell is blank (or whose record has no Scale Plus) gets NO PRICE at a pool of 40 or more:
  - Rental: a Review issue and 0 capital.
  - Purchase: a Review issue, and the line is left out of every total.
  - The importer reads option tiers with `numericRequired: false`, and `ReferenceData` checks only devices for a Scale Plus price.
  - Not graded Blocker: the issue names the line, it is the record's own (blank) cell and not another tier's price, ENGINE.md X-48 states it, and it is base's FR-HW-008 handling of any blank tier cell.
  - TESTED: probe `Ropt40` / `P40+optNoPlus`. NOT TESTED: a real two-tier book.
  - For the import ticket: decide whether a numeric Scale with a blank Scale Plus is refused at import.
- **F-2 Minor (Q2, defence in depth).** A two-tier device stores Core and Growth as 0 (C4). The only guard keeping them out of a total is `OverrideFitsModel`. With it removed (MU6), a Core override prices the hardware at 0 with no issue.
  - E7 keeps the guard red-tested, so this is not a defect at head.
  - `DeviceRecord.PriceFor(Core/Growth)` cannot know the record is two-tier. Nullable Core and Growth, or a model-aware read, would fail closed on its own. Suggested for the API follow-up.
- **F-3 Minor (Q4, the MU4 class).** The Price List tier roles take the leftmost matching header. A numeric column headed `Scale...` (not `Scale Plus`) left of the real Scale column would be read as Scale silently.
  - Probe: a text stray was caught only by INVALID TIER PRICE.
  - Base has the same rule. The Q1 27 headers are UNMEASURED (Q-6).
  - For the import ticket: require exactly one header per tier role in a block, or check against the measured header row texts.
- **F-4 Minor (deploy and process).** "No two-tier book is imported until the API half lands" is enforced by process only.
  - The API loads any stored document (`ActiveSources.cs:210`) and has no TierModel refusal.
  - A staged two-tier store would emit `ScalePlus` in `appliedTier` and `tierIgnoringOverrides`, outside the contract enum, and show two-tier inventory rows Unavailable with costByTier Scale only.
  - Import runs only through the laptop CLI. The deploy card or runbook must say it, or the API follow-up adds a refusal.
- **F-5 Info (words).** The PR body's first line names the names card id. It names no person or ruling, and the commit message names nothing of the kind (0 of each). Strip it from the squash body if the landing wants no card ids. The squash body is the seat's `squash-body.txt`; I did not grade it separately.
- **F-6 Info (data).** A Scale Plus cell holding 0 imports and prices 0 (the validator refuses only negatives), as Core, Growth and Scale do at base. It belongs with the separate zero-guard ticket.
- **F-7 Info (three-tier, fail-closed changes).**
  - A three-tier book already blocked for a missing tier column now says TIER COLUMNS NOT RECOGNISED once, where base said PRICE COLUMN NOT FOUND per device.
  - A three-tier book whose mapped block gains any `Scale Plus...` header (for example a comment column) is now refused where base imported it.
  - DERIVED, not tested: the colour-panel tier array (SynnexBook.cs:312) now includes `layout.ScalePlus`. On a three-tier sheet holding an exact `Scale Plus` cell in rows 1-12, this would change where the panel section ends.
  - None of these touches the synthetic three-tier bytes (I5 is identical).
- **F-8 Info (latent).** `AppliedTier` and `TierForPool` default `model = ThreeTier`. All 4 src callers pass the model, but a future caller that omits it silently gets three-tier.

## NOT tested
- PR 242's hosted dotnet and web jobs: in_progress at 11:39:45.
- MU1 and MU3, and MU5's Api half.
- Whole-suite totals and lost-name comparisons (RELAYED from STATUS).
- A real or Q1 27 workbook, the API with a two-tier store, deploy.

The merge stays HELD on the names card. This verdict does not weigh the names.

GATE B2632-M190: GO WITH FINDINGS @ 0d1d103
