PR 2317: NO GO (at head 2ca0c055b972b5753df17790b4ddb666fc3a5d23; tier 1)

Gate 451 (tier 1, Opus), 2026-12-08, the third short check. **Scope:** a GO would mean two things at this head: the one test gap of gate 449 is closed by cells that fail when the comparison is broken, and nothing but that test file changed. On a GO the PR may merge to develop under the tested-merge rule, on the coordinator's word. The gate never merges, pushes, or writes to Linear or GitHub, and any deploy is a separate card with Kam. **Both GO conditions are met.** The NO GO rests on one Medium: the commission's own test for the G2m ruling came out positive (G451-2317-1). If you rule that gate 449's sentence is judged as a claim about the class, this verdict becomes GO WITH NOTES as it stands: the sentence is true as a class claim, and I measured that too.

**Pins** (`date -u`): `Tue  8 Dec 2026 03:20:18 UTC` (before the first measurement) and `Tue  8 Dec 2026 03:27:24 UTC` (before this verdict). Both reads, as kksecura: open, not merged, not draft, mergeable true, `unstable`, head 2ca0c055…, 4 commits, 4 files, +550 -2, updated_at 02:36:25Z, develop 2ce4a5aa…. Body 8459 bytes, 9ce7b844…. Check rows 22 at both reads, identical (cmp rc 0). All of it equals the commission's pins.

**BLUF.**
- G449-2317-1 is closed. The delta is one test file, +21, and `cip8.ts` is a77abac2… at both heads. G2j turns 1 of 97 red (the bit 1 cell) and G2k turns 1 of 97 red (the two-byte cell), on each of 3 runs.
- Every figure reproduces on v24.23.0: F1 43, the pair 97 (run twice), and the auth suite 173 files, 2584 tests, rc 0. Body lines 50, 51 and 54 match my measurements. No red check is new.
- **Medium G451-2317-1.** One deterministic cell kills G2m 3 of 3, and the equivalent control stays green. That falsifies gate 449's sentence as the commission framed the test. The cell does not kill a sibling digest, so the claim about the class still stands.

## GATE 449'S FINDING, ONE LINE
G449-2317-1 (G2j and G2k survive 88): **closed.** G2j is red on the bit 1 cell and G2k is red on the two-byte cell, 3 of 3 runs each, using the PR's two files only.

## FOUND
**G451-2317-1 (Medium; MEASURED AT RUNTIME).** Gate 449 verdict line 27 reads: "G2m (compare one byte of a sha256 of each) also survived 88/88, and no finite deterministic set of cells can kill that lossy-digest class: random cells kill it only by chance." Table line 65 reads: "| **G2m one sha256 byte** | **0, SURVIVES** |".
- The cell is `_work/g451_tests/g451-g2m.test.ts`. It uses a fixed key (`from_normal_bytes(Buffer.alloc(32, 7))`). It picks the first near miss (byte 0 XOR u, byte 13 XOR v) whose sha256 byte 0 equals the key hash's, then asserts `valid` false and `KEY_REFUSAL`.
- Results (`_work/g451_g2m.out`): green at the head (2 of 2); G2m red on 3 of 3 runs; G2l green.
- A sibling, sha256 byte 1, survives the same cell (`_work/g451_g2m_sibling.out`). So the sentence is false for G2m itself and true for the class.
- Smallest change (tests only): add this cell to F1 (j), and give line 54 its figure. Or rule the class reading (see paragraph two).
- G2m against the 97 cells was red 1, 0, 0 times in 3 runs. The one red was a random-key cell, (d) reward mainnet.

**G451-2317-2 (Low; READ ONLY).** The wording around the new cells is now stale:
- F1:206, the twin's title, still says "the twin of the three refusals below". There are now 12.
- F1:201 (the describe title, "one byte flipped") and F1:199-200 ("in ONE byte") do not fit the two-byte cell at F1:234.
- Change: say "every refusal below" and "one byte, or two".
- Why it does not block: these are titles only. Each cell's own name matches its behaviour (the probe below).

**G451-2317-3 (Note; PROBED).** The bit 0 cell's input is byte for byte the (j) byte 13 input: both are `ccd5…ea8632…`. The cell is redundant but not vacuous, so this does not block.

## THE DELTA
- `git diff --numstat 6170c1f2 2ca0c055` gives one row: `21 0 …/wallet-key-belongs-to-address.cip8.test.ts` (M). It equals `compare/6170c1f2...2ca0c055` (ahead 1, behind 0; cmp rc 0, and a perturbed copy rc 1).
- sha256 equal at both heads: `cip8.ts` a77abac2…, `wallet.ts` 13b18e7e…, the routes test 7b6b01c5…, the locks 0340591c… and 7b8cfcd4….
- F1 at 2ca0c055 is 060bf3ce…. That equals the claim and the seat's r2 measured file. The delta's 21 + lines equal the record's `r2_cells.diff` (cmp rc 0), so the file the seat measured is the file it pushed.
- Commit message: closing word next to a ticket id 0, card ids 0. Its one at-sign is the Co-Authored-By trailer. The planted controls were found 1 each.
- merge-tree rc 0. fsck rc 0. Shallow false, no promisor, no alternates.

## THE NEW CELLS
- Read whole, F1:222-242. Each cell asserts `valid` false AND `KEY_REFUSAL`, and the bit cells also check `!equals`.
- The probe (`_work/g451_probe.out`, rc 0, restored to 060bf3ce…) prints differs-at `13:0x1` through `13:0x80` for bits 0 to 7. The two-byte cell prints `0:0x1,13:0x1`, with xorAll-equal true.
- Each credential round-trips (cred-equals-input true; header 0x60).
- None of the cells is vacuous. Under G451AM (the comparison always matches), all 9 new cells go red (36 of 97 in all), on 3 of 3 runs.

## THE MUTANTS
The text is gate 449's `g449_mutants.py` lines 18 to 21. A `diff` of the two scripts shows only paths and the marker changed. Each mutant had marker 1 and a one-file diff (rc 0), ran on the PR's two files, and was restored to a77abac2…. The final porcelain was 0 lines.

| Mutant | Red of 97, runs 1 / 2 / 3 |
|---|---|
| G2i mask bit 0 (control; gate 449: 3 of 88) | 5 / 5 / 5: (j) bytes 0, 13, 27, bit 0, two-byte |
| **G2j mask bit 1** | **1 / 1 / 1: the bit 1 cell** |
| **G2k byte-XOR** | **1 / 1 / 1: the two-byte cell** |
| G2m one sha256 byte | 1 / 0 / 0 (random (d) cell) |
| G451AM always match | 36 / 36 / 36 |
| G2l `Buffer.equals` (equivalent) | 0 / 0 / 0 |

## CARRIED FROM GATES 447 AND 449, NOT RE-TESTED
A tests-only delta cannot disturb the carried results. Every non-test file in the PR, and both locks, are sha256-equal at 6170c1f2 and 2ca0c055. The suite grew by exactly the 9 cells: 2575→2584, the same 173 files.

## NOT RUN BY ANYONE
Does each gap matter for a GO?
- Platform suites (Schemathesis, Akto, Playwright, k6): no. They run the deployed platform, and this delta changes no code they execute. Their reds match 6170c1f2 and develop.
- Other services' suites: no. Nothing outside auth's tests changed.
- Box or database: no. F1 mocks only the logger and uses no database.
- Real wallet extension: no. The cells sign real CIP-8 data with real libraries. This belongs to the deploy card.
- Hook legs 3, 4 and 8: no, for the same reason as the platform suites.
- G2m against the 97: I ran it (above).

## ANY RED CHECK
At the head: 22 rows on one page, no Link header (control: a content-type line was found), all completed. 4 are red: Akto suite (PR), Code Security Gates, Performance suite (k6 smoke) and Playwright suite. All four are red at 6170c1f2 (22 rows) and on develop 2ce4a5aa (7 rows). None of them is green on both, so I fetched no job log.

## THE HOOKSPATH NOTE
This does not touch the PR's content.
- `sed` of the seat clone's config shows `[core] hooksPath = .githooks`. Local config is in no commit.
- `.githooks/` is tracked (1 entry in the head tree) and is not among the PR's 4 files.
- What I gated are origin's commit objects.

## TESTED / HOW (instrument; rc)
- T1: numstat, compare GET, sha256, ls-tree (rc 0).
- T2: probe (rc 0); G451AM.
- T3: mutants ×3 (rc 0); the G2m cell and the sibling (rc 0).
- T4 (node v24.23.0): F1 43 rc 0; the pair 97 rc 0 twice; the suite 173/2584 rc 0. Each figure is +9 on gate 449's 34/88/2575, and the cause is the 9 cells.
- T5: raw body ×2, cmp rc 0, 8459 bytes, 9ce7b844…; the `--jq` copy is 8460, c22091ca… (it equals the seat's). The `diff` against `g449_body_raw1.md` shows only lines 50, 51 and 54. The scans found 0 / 0 / 0, with 2 bare closing words inside Kam's quotes (lines 5 and 8); each planted control was found 1.
- T6: check-runs GET for the head (×2), the control and develop (rc 0).

## NOT TESTED
- tsc and eslint at the head (the builder's claim: 41 baselined errors, eslint clean).
- `lts/*` on the runner. The seat's record scripts (not run, as ordered).

## HARNESS FAULTS (first attempt)
1. Parking the copied clone's worktree metadata with `$L` in a `git -C` was refused by the no-cd hook. I re-ran it with literal paths.
2. The first runs of the pair and the suite failed: the `secuura/shared/zod3-compat` package (scoped) could not be found, because `packages/shared/dist` (gitignored) was missing.
   - I copied it from gate 449's tree; `packages/shared` is unchanged across the delta (diff rc 0).
   - The failed outputs are kept as `g451_FIRSTFAULT_nodist_*`.
3. A pipe-rc advisory on the helpers extraction. I checked its content by head and tail.

## WRITES OUTSIDE THE LANE
None of my own. node_modules and dist came from gate 449's tree by `cp -c -R`, so the shared npm cache was not used. I did not inspect what `gh` itself writes under the Blockchain `.gh-config`.

## PROVENANCE
- PR state, head, body, develop, rows | `_work/g451_pr1/2.json`, `g451_prb1/2.json`, `g451_dev1/2.txt`, `g451_checks_*` | read Tue  8 Dec 2026 03:20:18 UTC and 03:27:24 UTC
- Delta, sha256, merge | `_work/g451_fetch.out`, `g451_compare_api.txt`, `g451_delta.diff` | read 2026-12-08 03:20 UTC
- Counts, mutants, probe, G2m cell | `_work/g451_f1_head.out`, `g451_pair_head_1/2.out`, `g451_suite_head.out`, `g451_mutants_run1-3.out`, `g451_probe.out`, `g451_g2m*.out` | read 2026-12-08 03:22 to 03:27 UTC
- Claims | the READY and wrap mails, the record's r2 evidence, gate 449's verdict and `_work` | read 2026-12-08
