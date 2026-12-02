# VERDICT B2444: G1 review of MPS seat M181 (MPSCALC-360, the UsageOnly quantity rule)

Reviewer: independent, read-only G1 gate for Tuesday (Opus). Clock (`date`): 11:51:31 to 11:58 AEDT 2026-12-02.
Head `2ce031e580dd9e1d29de96786a86d35eff27da54` (branch `b2435a/m181-mps-360-usage-only`). Parent `10b7bbdcec0f0da1b9cb5754902a5f0f90ca0596` = origin main at 11:51 (unchanged). Compare: ahead 1, behind 0.
Scratch: `2026-12-02_B2444_verify/scratch/` (tarballs of head and main by `gh api -X GET .../tarball/<sha>`, logs under `scratch/logs/`).

## BLUF
The head equals the kit's frozen edit text **byte for byte across the whole tree**. Every count reproduces: Engine 755/0 failed, `X47_` 12/12, red run 8 failed and 4 passed with exactly the kit's names, and mutants mU1 to mU7 each turn red exactly the kit's set. **Asked by name:** the off-group fee reading is consistent with the on-group case, and the number it gives is the one X-38 gives through its operative term "its device quantity", which X-47 redefines. **No Major.** One Minor: the X-38 register row's own parenthetical, read alone, defines the device set in the words X-25 uses, and under those words a usage-only line counts. The X-38 row was not amended. Hosted CI has not run on the head, since no PR exists.

## What I did (step by step)
1. **Diff against the frozen text.** I extracted the three code blocks from the kit by program. sha256 equal to the kit's: apply `1829c623…`, mutate `352aeeb1…`, scans `24e45ec9…`. I copied the main tarball, ran `apply_edits_m181.py T` and then `S,D`, then `diff -r frozen head`: **no output (identical whole tree)**. `diff -rq main head` lists exactly the five lane paths. Blobs before and after equal the kit's table for all five. API compare: the same five files with +/- 2/1, 30/7, 4/1, 3/2, 116/1. Negative control: one planted byte in a copy of ENGINE.md was detected by `cmp`.
2. **Build and test** with the project toolchain (`dotnet --version` 10.0.404, offline restore `--source "$HOME/.nuget/packages"`, rc 0 for all 9 trees):
   - Head `X47_` filter: `Passed!  - Failed:     0, Passed:    12, Skipped:     0, Total:    12`.
   - Head whole Engine test project (HEAVY): slot `.heavy-lock-1` taken at 11:55:55 after load1 read 29.48 and then 27.50 (waited), then 14.67. Holder written, ONE job, holder moved to `scratch/logs/heavy-holder.txt`, dir removed at 11:55:57. Result: `Passed!  - Failed:     0, Passed:   755, Skipped:     0, Total:   755`. Afterwards no `.heavy-lock*` remains.
   - Red run (head's test file on main's source, i.e. `T` alone on main): `Failed!  - Failed:     8, Passed:     4, Total: 12`. The failed names are exactly the kit's eight.
   - Mutants (all seven, not only mU2, mU3 and mU6), each planted in its own copy of the head:

     | Mutant | Failed / Passed | Red set |
     |---|---|---|
     | mU1 | 1 / 11 | tier pool |
     | mU2 | 4 / 8 | off-group, off-group fee, on-group, tier pool |
     | mU3 | 6 / 6 | credit row, reconciler, off-group, off-group fee, on-group, tier pool |
     | mU4 | 2 / 10 | reconciler, on-group |
     | mU5 | 1 / 11 | reconciler |
     | mU6 | 4 / 8 | the four non-device rows |
     | mU7 | 1 / 11 | reconciler |

     Each equals the kit's red table. Logs: `scratch/logs/x47-*.log`.
   - My own probes (scratch copy `probe/`, 5 cells plus 1 negative control; never pushed): `Failed: 1, Passed: 5`. The 1 is the deliberate control (it expects off-group DeviceQuantity 5 and reads 2). What the probes pass:
     - A no-markup section with only a usage-only line prices, with no `MARKUP NOT SET` or `NO PRICE`, total 0, device count 0 and usage devices 3.
     - Off a group with only a usage-only line, the fee is 0.
     - On a group of 4 with only a usage-only line, the fee is 8 and 12 with device count 0.
     - The class subtotal for Hardware is 240, and a sell override of 50 on the usage-only line is not read (LineSell 0, UnitSell null).
     - An included usage-only line counts 0.
3. **Asked by name: the off-group fee** (see F1 and the paragraph below).
4. **Every changed line read** (PurchaseCalculator.cs at head 181, 188-189, 207, 213-219, 584-597, 658-663, 767-768; PurchaseRecomputation.cs 49, 56-57, 63), with the consumers checked:
   - Totals, rebate, class subtotal and hardware profit: `SectionOf` sums `LineSell`, `LineMargin` and `LineCost` (all 0 on the line) and `UnitCost`, `UnitMarkup` and `UnitSell` (null). The rebate is `totalSell * %`, Profit is margin minus rebate, and `ClassSubtotalsOf` reads `LineSell`. All 0.
   - Tier pool: filtered out (:189).
   - Device count: `DeviceCount` sums the section `DeviceQuantity` (:768, excluded).
   - Deal usage X-25 to X-28: `DealUsageOf` (:938) has no exclusion, so the line is counted, extended on a group.
   - The reconciler's `RecomputedUsage` (:220-226) counts it through `QuantityOf`, and the upfront loop skips it (:63).
   - X-16 per-section supplies (`ClicksOf`) reads the input's own supplies device quantity, not lines, so it is unaffected.
   - Nothing that the ruling says counts 0 still counts, and nothing that should count is missed.

   **`CheckUsageOnlyItem` cannot fire on an existing quote:**
   - `PurchaseMapping.Engine` (`PurchaseMapping.cs:103-110`) maps only null, PerDevice, FixedPerGroup and Manual, and throws otherwise.
   - `QuantityRuleDto` (`Dtos.cs:706-711`) has three names.
   - `PurchaseQuoteInput` is named in `src/MpsCalc.Api` only by `PurchaseMapping.cs`.
   - At main, `usageOnly` occurs (case-insensitive) only in the Api refusal test, the Engine test file and ENGINE.md.
   - At base, integer 4 is refused earlier by `Enum.IsDefined` with the same code, text, target and ref (`Block` ref "B17 purchase BOM", :316). The four non-device rows pass at base, which pins this.
5. **Hosted CI.** `commits/2ce031e…/check-runs` total_count 0, combined status `pending` with 0 statuses, and `actions/runs?head_sha=` total_count 0. **Nothing ran on the branch push** (`ci.yml:11-14`: push on main only, plus pull_request and workflow_dispatch). The control, main `10b7bbdc`, has 12 check runs, all success. `ci.yml` at the head is the only workflow: it has no deploy job (`:1-3`), the dotnet job is `:42-43`, and the package artifact is kept on main only (`:142-149`). These lines are in landing.txt.

## The named question: `X47_off_a_group_the_fee_counts_only_the_devices_that_carry_money`
- Code: `PurchaseCalculator.cs:768` `int deviceQuantity = main.Where(l => l.ItemClass == ItemClass.Device && !l.Credit && l.QuantityRule != ComponentQuantityRule.UsageOnly).Sum(l => l.Quantity);` and `:771` `int feeDevices = s.FleetQuantity ?? deviceQuantity;`. With per-device q 2 and usage-only q 3 off a group, the fee reads 2: cost 4 and sell 6 a month, 144 and 216 over 36 months. Measured green at head. Mutant mU2 (no exclusion) reads `(5, 10, 15)`.
- **Consistent with the on-group case: yes.** On a group the fee reads N (`:771`). In the on-group cell the usage-only line adds 4 devices to X-25 (deal devices 8) and **nothing** to the fee (4). So in both cases the usage-only devices are outside the fee's devices, and the off-group reading gives the same treatment.
- **Consistent with X-38's words: yes by its operative term, no by its parenthetical, read alone.** X-38 (`docs/ENGINE.md:165`) says the devices are "its device quantity (the non-optional, non-credit device lines) on a section that is not a group".
  - "Its device quantity" is `PurchaseSectionResult.DeviceQuantity`. X-47 (`docs/ENGINE.md:174`) takes the usage-only line out of it and says in so many words "so **off a group X-38's fee does not count it**". The ruling (B2432D line 7) says the same.
  - The parenthetical, though, uses the words X-25 uses (`:152`, "the **non-optional, non-credit device lines**"), and X-25 does count the usage-only line. Read alone, that parenthetical would give 5 devices, which is 10 and 15 a month.
  - My judgement: the code's number is the one the register promises **as a whole**, and the defect is a stale clause, not a different number. So it is a Minor (F1), not a Major. If Tuesday reads X-38's parenthetical as the binding promise, this becomes the Major the commission names, and the line that shows it is `docs/ENGINE.md:165` against `PurchaseCalculator.cs:768`.

## Findings

**F1 (Minor): the X-38 register row is not amended for X-47.** At `docs/ENGINE.md:165`, X-38 still defines the off-group devices as "(the non-optional, non-credit device lines)". This is the X-25 phrase (`:152`), and under it a usage-only line counts. Only X-47 (`:174`) says the fee leaves it out.
- FOUND: by reading `:152`, `:165` and `:174` with `awk NR==n`. Counts at head (`/usr/bin/grep -o -F … | wc -l`): the X-38 phrase 1, the X-47 sentence "so **off a group X-38" 1, the X-25 phrase 1.
- TESTED: the code's number is pinned by the named cell and mU2, and my probe for an off-group section with only a usage-only line reads fee 0. NOT tested: any reader of ENGINE.md (no test reads it).
- HOW: grep counts as above. Positive control: the X-25 phrase is found (1). Negative control: mU2 reads (5, 10, 15) against the head's (2, 4, 6).
- The frozen text (D1, D2) did not touch X-38. That is a kit gap, not a seat deviation: the seat followed the kit and flagged it itself (STATUS FOR TUESDAY (e)). Fix: a one-clause docs edit adding "except usage-only lines (X-47)" in a later lane or the records pass.

**F2 (Info): a group whose only line is usage-only still charges the fee on N, while the same line off a group charges 0.**
- FOUND: by reading `:771`, then the probe. A group of 4 with only a usage-only line gives fee 8 and 12, device count 0. Off a group the same line gives fee 0.
- This is X-38's existing rule ("a group with no lines = fee x N") and R1 (a) ("on a group the fee still reads N"), so it is not a defect of this change. It is the coordinator's reading, not the product owner's, and it is worth the product owner's eye together with alternative (b) of kit Q1.
- TESTED: the probe cells above. NOT tested: any Api path, since the Api cannot state the rule.
- HOW: `dotnet test probe/... --filter FullyQualifiedName~G1P_`. The negative control fails as designed.

**F3 (Info): hosted CI has not run on the head.**
- FOUND: `gh api -X GET …/commits/2ce031e…/check-runs` gives 0 (control: main gives 12, all success). `actions/runs?head_sha` gives 0.
- NOT run: the Linux build, web, python, package and CodeQL jobs. My runs were Debug on macOS (Engine project only). I did not run the Release build, the Import project or the Api project; those rely on the seat's run (755, 198 and 3713, Release 0 warnings).
- HOW: as above. Landing must wait for the PR's checks and CodeQL.

**F4 (Info): an owed line the seat did not list.**
- `src/MpsCalc.Api/Quotes/QuoteEndpoints.cs:1647-1649` `NoCountedDevice` treats any non-optional, non-credit device line as a counted device. A deal-usage quote whose only device lines are usage-only would pass that check. That matches X-25, which counts them, so it is probably right, but it belongs to MPSCALC-358's list next to `PurchaseMapping.cs:119`.
- Unreachable today, since the Api cannot state the rule. FOUND by grep for `ItemClass.Device` across `src/` (outside PurchaseCalculator.cs). NOT tested.

**F5 (Info): seat deviations from the kit, all named by the seat and none touching the result.**
- It ran three HEAVY jobs in one slot hold. The kit says ONE job per slot, and the seat names this in its STATUS difference (2).
- It ran an offline restore in each mutant copy, which the kit does not name.
- I found **nothing the seat did that the kit did not allow beyond these**:
  - The diff is exactly the frozen text.
  - It is one commit with the kit's message. The author is the repo email and the attribution line is present.
  - There is no PR, no other ref (`git/ref/heads/b2435a/...` gives one sha), and no file outside the five paths.
- **Nothing the kit asked for is missing on the branch.** The acceptance line "the reading is confirmed in writing" is the records seat's job by design.

## Not run (by me)
Release build; solution test (Import, Api); Linux; the CI python and web jobs; gitleaks and the scans script (the seat's numbers stand, and the byte-identity to the frozen text makes the scan result the drafter's). No Jira read was needed. I opened no `.local/`, `Source_Documents/`, price book, `3_Access_Keys/` or `4_Credentials/` file. I made no write on GitHub or Jira and none in the project folder (apart from the heavy lock dir, taken and released).

GATE B2444: GO WITH FINDINGS @ 2ce031e
