PR 2317: NO GO (at head 6170c1f2dd71baf0083fd887763f7f33d185a440; tier 1)

Gate 449 (tier 1, Opus), 2026-12-08. A short re-gate of the delta only. I fixed, pushed, posted, commented, mailed, merged, deployed and wrote to Linear or GitHub nothing. GitHub was read by GET only, as `kksecura`. Neither the head nor develop moved between my two reads, and both match the commission's pins. **Scope:** a GO here would mean gate 447's three findings are answered at this head, gate 447's other results stand, and nothing in the delta disturbs them. Gate 447's three findings ARE answered. Nothing in the delta disturbs the carried results. The NO GO rests on one new Major from R2, which is still in the tests and not in the code.

**Pins** (`date -u`): `Tue  8 Dec 2026 01:57:35 UTC` (before the first measurement) and `Tue  8 Dec 2026 02:09:14 UTC` (before this verdict). At both reads: open, not draft, not merged, mergeable true, `unstable`, 3 commits, 4 files, +529 -2, updated_at 01:49:46Z. Head 6170c1f2…, develop 2ce4a5aa…. Body 7904 bytes, f4bb10e5…, at both reads. Check rows: 22 at both reads, identical.

**BLUF.**
- Gate 447's three findings are closed. The delta is one test file, +26. Its (j) cells kill G2b (byte 27) and G2c (bytes 13 and 27), and each pins the refusal's reason. Body lines 28 and 57 are now true.
- Every figure reproduces on v24.23.0 and on v26.8.1: F1 30→34, the pair 84→88, and the auth suite 173 files, 2571→2575, rc 0. tsc and eslint are clean, and the 41-error set is identical. Nothing is red here that is not also red at the control head and on develop.
- **One Major (G449-2317-1).** Two further mutants of the `cip8.ts:184` comparison survive all 88 cells: a bit-1 mask, and a byte-XOR checksum (it survived 2 of 3 runs). The fix is tests only, and I have run it.

## GATE 447'S FINDINGS, ONE LINE EACH
- G447-2317-1 (Major, G2b/G2c survive): **closed.** G2b turns 1 of 88 red ((j) byte 27). G2c turns 2 of 88 red ((j) bytes 13 and 27). I ran this twice, using the PR's own two files only.
- G447-2317-2 (line 28): **closed.** Line 28 now reads "one inline condition, `cip8.ts` lines 179 to 181". At the head, lines 179 to 181 are exactly the mixed-case `if` and its return.
- G447-2317-3 (line 57): **closed.** Line 57 now names legs 3, 4 and 8, and "PREFLIGHT INCOMPLETE, 13 of 16".

## FOUND
**G449-2317-1 (Major: surviving, non-equivalent mutants of the comparison). MEASURED AT RUNTIME.** `cip8.ts:184` at the head; the cells are in F1 describe (j).
- **G2j** compares `b & 0xfd` per byte, so it ignores bit 1. It survived 88/88 in each of 3 runs.
- **G2k** compares the XOR of all 28 bytes. It survived 88/88 in 2 of 3 runs. In the third run a random-key cell killed it by chance, because about 1 in 256 random keys collide on that XOR.
- Why they survive: every (j) near miss flips bit 0 of ONE byte. A comparison that ignores another bit, or that is a linear checksum, still refuses those inputs.
- Both mutants are non-equivalent. G2k would accept an attacker's key after about 256 tries.
- **Smallest change (tests only):** add two things to (j):
  - one refusal per bit at byte 13, `nearMiss[13] ^= 1 << bit` for bit 0 to 7;
  - one refusal with bytes 0 and 13 each XOR 0x01, which leaves the byte-XOR unchanged.
- Proof: `_work/g449_tests/g449-nearmiss2.test.ts` (10 cells) is green at the head. It turns G2j red (the bit 1 cell), G2k red (the two-byte cell) and G2i red (2 cells) on every run (`_work/g449_extra.out`).
- **For the coordinator's ruling.** G2j and G2k are constructed against the XOR 0x01 inputs that gate 447 itself prescribed. G2m (compare one byte of a sha256 of each) also survived 88/88, and no finite deterministic set of cells can kill that lossy-digest class: random cells kill it only by chance. Every plausible-fault mutant I tried dies. The commission grades any non-equivalent survivor as Major, so I grade it Major. If you rule that constructed and lossy-digest mutants are out of the family, this verdict becomes GO WITH NOTES as it stands.

**G449-2317-2 (Note; outside the delta, carried). MEASURED AT RUNTIME.**
- Mutants R3a and R3c give the comparison's refusal another reason string. That turned 16 F1 cells red and NO cell in F2.
- So the route cells R1 to R8 pin the status code but not the reason. F1 pins the reason for every refusal it makes.
- This does not block: the routes file is unchanged since gate 447, and F1 carries the reason.

**G449-2317-3 (Note). READ ONLY.** Line 28 still ends "and mutant M5 proves that step". "Step" now refers back to "one inline condition", and the claim is true (gate 447's G5 turns 4 cells red). The wording only.

**G449-2317-4 (Note). READ ONLY.** No PR-triggered workflow runs the auth vitest suite.
- `ci.yml:9-10` is `workflow_dispatch` only. It uses `lts/*` (`ci.yml:13`, `:32`) and `npm run test --workspaces` (`:51`).
- `pr-platform-suites.yml:290` `test:unit` is systemTest/playwright's, on `node-version: current` (`:269`).
- No check row at the head is an auth unit test. The only runs of these cells are local ones.

## THE DELTA
- `git diff --numstat 2430a17f 6170c1f2` gives one row: `26 0 …/wallet-key-belongs-to-address.cip8.test.ts`. It equals `compare/2430a17f...6170c1f2` (1 commit ahead, 0 behind); diff rc 0, and a perturbed copy rc 1.
- sha256 at both heads: `cip8.ts` a77abac2…, `wallet.ts` 13b18e7e…, routes test 7b6b01c5…, all equal. F1 is 7272f087… at the control and 978da0aa… at the head.
- Commit message: "Tests only … No source change". Closing word next to a ticket id: 0. Card ids: 0. A planted control is found 1 and 1. Its only at-sign is the Co-Authored-By trailer.
- **R3 (describe (j)), read whole and probed.** Each refusing cell asserts `valid` false AND `KEY_REFUSAL`. R3a, R3b and R3c (other reasons) turn all three cells red.
- The twin uses the same `pay` key and the same `verify`/`entOf` helpers, and asserts `error` undefined and `valid` true.
- The probe (`_work/g449_probe.out`) prints:
  - differs-at `0:1`, `13:1`, `27:1`, matching each cell's name;
  - header 0x60, network 0, kind Enterprise, prefix `addr_test1`;
  - the twin's credential equals the key hash.
  - The worktree was restored to 978da0aa… and is clean.

## THE MUTANTS (`_work/g449_mutants.py`; marker 1, one-file diff, PR's two files only, restored to a77abac2…, final status clean)
| Mutant | Red of 88 (cells) |
|---|---|
| G2b first 27 bytes (g447 text) | 1, (j) byte 27 |
| G2c first byte (g447 text) | 2, (j) bytes 13, 27 |
| G2e last 27 bytes | 1, (j) byte 0 |
| G2f bytes 0 and 27 only | 1, (j) byte 13 |
| G2g all except byte 13 | 1, (j) byte 13 |
| G2h first 14 bytes | 1, (j) byte 27 |
| G2i mask bit 0 | 3, (j) all three |
| **G2j mask bit 1** | **0, SURVIVES (3 runs)** |
| **G2k byte-XOR checksum** | **0, 0, 1: SURVIVES 2 of 3** |
| **G2m one sha256 byte** | **0, SURVIVES** |
| G2l `Buffer.equals` (equivalent control) | 0, as expected |
| R3a/R3c other reason string | 16, F1 only |
| R3b signature check always fails | 58 |

## CARRIED FROM GATE 447, NOT RE-TESTED
The source change, the census, the newly-refuses table, the error surface, the base figures, mutants G1 to G7d and Notes -4 to -9. The delta cannot disturb any of them:
- no source file changed (the sha256 values are equal);
- the suite grew by exactly the 4 (j) cells;
- the tsc set is identical to gate 447's (diff rc 0).

## THE MERGE RESULT
- `git merge-tree --write-tree origin/develop head`: rc 0, tree 52382105…. That equals the tree of `refs/pull/2317/merge` (cd44ff24…, parents 2ce4a5aa and 6170c1f2).
- Merge-base numstat equals `pulls/2317/files` (diff rc 0; a perturbed copy rc 1).
- Develop's move 4525dd21→2ce4a5aa touched 3 files: 0 under `services/auth`, 2 under `.github/workflows` (the positive control).

## THE HOOK
"PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED. Nothing failed." Legs 3, 4 and 8 were skipped. That is not a pass, and the body now says so (line 57).

## NOT RUN BY ANYONE
The four platform suites, hook legs 3, 4 and 8, the other services' suites, any box or database, and a real wallet extension.

## ANY RED CHECK
- At the head: 22 rows on one page (no Link header), all completed, the same at both of my reads. The seat read 17, with 6 running.
- Red: Akto suite (PR), Code Security Gates (`pr-security-gates.yml`), k6 and Playwright. Each is also red at 2430a17f (19 rows) and on develop's tip 2ce4a5aa (7 rows).
- Dependency Audit is now **success**; it was red at 2430a17f. No red here is green on either the control head or develop's tip, so I fetched no job log.

## TESTED / HOW (instrument; rc)
- R1: numstat, compare GET, sha256, full diff (rc 0).
- R2: the mutant script (rc 0). Proposed cells: `g449_extra.py` (rc 0).
- R3: the probe (rc 0).
- R4 counts, all rc 0:

| Run | v24.23.0 (control / head) | v26.8.1 (control / head) |
|---|---|---|
| F1 | 30 / 34 | 30 / 34 |
| The pair | 84 / 88 (run twice at each) | 84 / 88 |
| Auth suite | 173 files: 2571 / 2575, 0 failed | the same |

  - ks942 6 green. tsc on the source config rc 0 at both heads. tsc on the test config rc 2 at both heads: 41 errors, identical, and 0 in the touched files (the control file `issuerCert` is found).
  - eslint on F1 rc 0; the planted stdin control rc 1.
- R5: the raw body read twice, `cmp` rc 0: 7904 bytes, f4bb10e5…. The `--jq` copy is 7905 bytes, fc6c4717…. Both match the claims.
  - `diff` against `g447_body1.md`: only lines 28, 50, 51, 54 and 57 changed.
  - Line 50 (34/54), line 51 (173/2575) and line 54 (G2b 1 of 88 at byte 27; G2c 2 of 88 at bytes 13 and 27) all match my measurements.
  - Closing word next to a ticket id 0, card ids 0, at-signs 0; the planted controls find 1 each. There are 2 bare closing words, both inside Kam's quoted words (lines 5 and 8).
- R6: check-runs GET at the head (twice), at 2430a17f and at 2ce4a5aa (rc 0).

## NOT TESTED
- What `lts/*` resolves to on the runner. I could not resolve it offline. v26.8.1 (Homebrew, not copied) stood in for it, and no PR job runs the suite anyway (-4).
- The seat's record scripts (not run, as ordered). The platform suites.

## HARNESS FAULTS (first attempt)
1. `git -C $C worktree add` was refused by the no-cd hook, because the variable was not expanded. I re-ran it with literal paths.
2. My count grep printed nothing because of ANSI codes. I stripped them and re-read.
3. A `=====` separator was refused by the zsh hook. I used `----` instead.
4. In the first mutant run the cell names were cut at 240 characters, which hid the byte number. I re-ran and printed the name's tail.
5. My first proposed cell (XOR 0xff) did not kill G2j. I redesigned it as one cell per bit (`g449_extra_v1.out` kept).

## WRITES OUTSIDE THE LANE
- None that I made. node_modules came from gate 447's tree by `cp -c -R` (lock 0340591c… at both heads and in gate 447's tree), so the shared npm cache was not used. npm's cache was pointed into `_work`.
- Whatever `gh` itself writes under the Blockchain `.gh-config`: I did not inspect it.

## PROVENANCE
- PR state, head, body, develop | `_work/g449_pr1.json`, `g449_pr2.json`, `g449_prb1/2.json`, `g449_dev1/2.txt` | read Tue  8 Dec 2026 01:57:35 UTC and 02:09:14 UTC
- Clone, merge, numstat, delta | `_work/g449_fetch.out`, `g449_files_api.txt`, `g449_compare_api.txt`, `g449_delta.diff` | read 2026-12-08 02:05 UTC
- Counts, tsc, eslint | `_work/g449_f1_*`, `g449_pair_*`, `g449_suite_*`, `g449_n26_*`, `g449_tsc_*`, `g449_eslint_*` | read 2026-12-08 02:08 UTC
- Mutants, probe, proposed cells | `_work/g449_mutants*.out`, `g449_probe.out`, `g449_extra.out` | read 2026-12-08 02:08 UTC
- Check rows | `_work/g449_checks_{head1,head2,ctl1,dev1}.json` | read 2026-12-08 02:05 and 02:09 UTC
- Claims | READY mail `batch_20261208T015101Z.txt`, the seat's HANDOVER, the brief, gate 447's verdict and `_work` | read 2026-12-08
