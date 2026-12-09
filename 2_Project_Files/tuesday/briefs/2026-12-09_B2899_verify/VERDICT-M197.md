# VERDICT B2899 | G1 gate round 1 on SEAT-M197 (kit B2868D), Wed 2026-12-09, written 14:31-14:36 AEDT

Target: datasecau/MPS-Commercial-Calculator, branch `b2868d/m197-v4-absent-calculates-as-before`, HEAD `9d21bf8ca47857ce1546b2df46268c799d2725d8`, main `9ccb7bf49db976e1e409806a0321f9c48594cb44`. Read only. No build, no test run, no cd, no push, no comment, no message. Line numbers below are head-file lines of `tests/MpsCalc.Api.Tests/QuoteApiTests.V4Contract.cs` (982 lines at head; the appended block is 672-981).

## FOUND

No Blocker. No Major. No Minor.

- **I-1 (Info, V4Contract.cs:946-947 and :979-980; instrument: reading the diff).** The in-cell control `Assert.NotEqual(V4Raised(...), actual)` runs only after `Assert.Equal(expected, actual)` has passed, so it proves that a 0.01 change shows in the normalised string form, not that the cell can go red on a changed calculation. The real can-fail proof is MU1/MU2 (below), which the logs confirm. The kit asked for exactly this control; no change needed.
- **I-2 (Info, :680 `V4Plain` and :906 `V4FiguresAt`).** Both sides are normalised through `decimal` and `0.####...` (28 places), so trailing zeros are stripped (`"34444.0158300"` compares as `34444.01583`). A change in how many decimal places a figure is shown with, at the same value, is not pinned. That fits the kit ("figures"), and decimal formatting does not depend on the platform.
- **I-3 (Info; instrument: chk.py over the evidence bodies).** Members that 56be6107 left out are not pinned. These include `purchase.lines[2..3].appliedPercent` (sellOverride), `purchase.lines[4]` lineSellExTax/lineCost/lineMargin (an optional line), `purchase.lines[6]` money (NO PRICE), and `clicks[0]` ink and `clicks[1]` click members. A figure added later at those paths would not turn a cell red. STATUS ("Open, the pin's limits") already says so.
- **I-4 (Info, stamp F8 against how the seat ran it).** F8 said the scratch at 56be6107 would re-create the V4 helpers. The seat instead posted the request bytes printed at S2 (`scratch.sh`, `ZzScratchCalc.cs`) to both builds. That is the same body or stricter. The request files are equal across DevStub and Entra (cmp), and the rental request holds no `volumeBasis`. STATUS line 48 declares the change. Accepted.
- **I-5 (Info, process).** The seat reports that its first boot command used `cd` (read-only, STATUS :7 and :49). Self-declared, with no effect on the branch.

## TESTED

1. **(Q1) Append-only.** The compare GET gives ahead 1, behind 0, one file `modified` +310 -0. A local `git diff -U0` shows 0 removed lines. The hunk starts after the old last method (:669-671), and the new block ends with the class's closing `}` (:982), so the code sits inside the class. What was added: the comment header, `V4Plain`, the two literal arrays, and the helpers `V4AssertStatesNoNewMember`, `V4At`, `V4FiguresAt` and `V4Raised` (local to the cells; the first is a declared addition, STATUS :46). It also reuses the existing `V4Dec`/`V4Count`/`V4Calc`/`V4CreateRental` and `CreatePurchase`/`PurchaseDraft`. There are exactly 2 `[Fact]`s (P1 :920, P2 :950). Bytes above 126: a `grep -P '[^\x00-\x7e]'` count over the diff gives 0, and gen.py asserts ASCII.
2. **(Q2) Literals.** They were written BY PROGRAM. `gen.py` reads `logs/compared-*.tsv`, which `analyze.py` builds from the `before/QuoteApiTests` body. The tsv files are cmp-equal to the evidence `compared-paths-*.tsv`, and `bodies/*.before.*` are cmp-equal to the evidence bodies. The `before/` clone's HEAD is `56be6107...` with push `DISABLED`; `ats2/` is at `9ccb7bf4`. I compared **every** literal, not a sample: 115/115 purchase and 69/69 rental, against all four bodies (before and S2, DevStub and Entra), using Decimal equality by JSON path. Differences 0 and missing paths 0. Compared set: every numeric or decimal-string leaf of the 56be6107 body, minus only `revision` (116 figures less 1 = 115; 70 less 1 = 69). Ids, inputHash, clocks and quoteRef are non-figure strings and are not compared. **No money-bearing figure is excluded.** The inputHash is equal before and at S2 (`f9b3a28e...`, the same as `V4BaseInputHash` at :20).
3. **(Q3) Can fail.**
   - MU1 (`PurchaseCalculator.cs:231` `+ 0.01m`): `logs/MU1.log` shows build 0/0, 10 red of 1953 filtered and 13 red of 3912 whole, restored with cmp and an empty src diff. The red lists include P1 in both classes and do not include P2.
   - MU2 (`QuoteCalculator.cs:603` `+ 0.01m`): `logs/MU2.log` shows 4 red filtered and 5 whole. The lists include P2 in both classes and not P1.
   - The other reds (A2, B80 x3, Inventory, OverlayRestart, V2, TwoTierNames N4) are existing money pins, as stamp F6 expects.
   - All of this matches STATUS :31-32.
4. **(Q4) Flake.**
   - Order: `QuoteApiTests : IDisposable` builds a new `ApiHost` for each test (QuoteApiTests.cs:17-27), so cells share no state.
   - Time: the clock is fixed (`calculatedAt` 2026-09-30T23:30Z and `calculationDate` 2026-10-01 in every body), and clocks are not compared anyway.
   - Culture: `CultureInfo.InvariantCulture` is used for every parse and format (:892, :906, :914-915).
   - Unique ref: `UniqueRef` changes only `quoteRef`, which is not compared.
   - Arithmetic is `decimal` only, so Linux CI should read the same digits (DERIVED, not run).
   - No flake path found.
5. **(Q5) Totals.**
   - `logs/base.log`: Api 3908 / Engine 767 / Import 209. `logs/head.log`: 3912 / 767 / 209, all passed. The difference is +4 = 2 cells x 2 classes.
   - `logs/compare-base-head.txt`: 4884 -> 4888, lost 0, status changed 0, new 4 (exactly P1 and P2 in both classes).
   - Hosted: a GET of `commits/9d21bf8c/check-runs` gives total_count 0, and combined status is pending with 0 statuses. This is because `ci.yml` (`on: push: branches: [main]`, `pull_request`, `workflow_dispatch`) does not run on a branch push. **No hosted proof exists yet; none is claimed.**
6. **(Q6) Repository text and identity.**
   - A grep over the diff for B-numbers, seat ids, person names, brief and secret words found 0 hits; a positive control (`MPSCALC`) found 6. The commit message names no brief, seat or person.
   - The subject is ASCII, 95 characters, and ends `(MPSCALC-434)`.
   - Identity line: `9d21bf8 kamil.kreiser@datasec.com.au | kamil.kreiser@datasec.com.au`. That equals the clone's `user.email` and the project checkout's.
   - gitleaks: the canary fired (exit 1) and the staged scan was clean (exit 0), per `evidence/step6-7-checks.txt`.
7. **(Q7) PRIOR WORK.**
   - GET branches: 269 now (268 + this branch). The `b2868|calc-pin|before-239` pattern hits only this branch. Control `b2821d`: 1.
   - PRs naming MPSCALC-434..438: #239 and #240 only.
   - At main, `git grep` for `56be6107|MPSCALC_434_P` under tests/ finds 0 files. Control `MPSCALC_434_F3`: 1 file.
   - The section is true.
8. **Kit and stamp.**
   - F7 is right: `V4BaseInputHash` is at :20 and F3 is at :173-174.
   - F6 is right: the existing money pins do go red under the mutants.
   - F9 is applied: the P1 comment at :922-923 says the fixture holds stored manual lines.
   - F8: see I-4.
   - The kit's own "red P1 only" wording would have been false (MU1 turned 13 tests red), so the F6 withdrawal was needed and was applied.
9. **Ref and main.** A GET gives the branch ref = HEAD and main = `9ccb7bf4` (unmoved). Open PRs: 0.

## NOT TESTED

- No build or test run by me (barred). Pass counts and mutant red sets are taken from the seat's logs, which I checked for internal consistency and against the trx-derived red lists only.
- Hosted CI and CodeQL: none has run on this sha (0 check-runs). The first hosted proof will come only from the PR, which Tuesday opens.
- Whether the 56be6107 build compiled with exactly the same SDK was not re-run. The scratch log shows 0 warnings / 0 errors and passing runs on both clones.

## HOW

Read the commission, the kit (Stamp F6-F9) and STATUS whole, and the diff whole (saved to the scratchpad from the seat's clone with read-only git verbs). I used `gh api -X GET` under the Datasec GH_CONFIG_DIR for the compare, ref, check-runs, status, branches, PRs and main. I wrote one Python checker (`python3 -I`, in my scratchpad) that extracted both literal arrays from the head file and compared each against the four evidence bodies, and listed every numeric leaf that was not compared. I used cmp to check the provenance of the bodies, tsv files and request bytes. I read gen.py, analyze.py, scratch.sh, mutant.sh, the MU*/head/base/scratch logs and the red lists. Nothing was written except this file.

GATE B2899-M197: GO
