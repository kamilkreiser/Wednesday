GATE B2440: GO WITH FINDINGS @ 4180a03 on main d710591

# Gate B2440 (tier G1, round 1 of 2, read-only): NexusAI branch b2426/rd845-kept-link-target-filter

Head `4180a03cafd125d6b3fb3b4cc20e5f4d50149341`. Range read: `9fc6b39f..4180a03c`, which is lane NL2's head to K2. Main is `d7105916672b49431898e36657de0f01ed98350d`.

**Answer: gate B2425's F2 is CLOSED.** In the first-run window, `unverifiedTarget`, the carried text's `(the resolver named <target>, unverified)`, and the quoted earlier text's path before `); that link is no longer at this name` are each replaced whole, including a path that holds a space. Nothing that was withheld before has come back. The three findings below are all low or info. Each one is either fail-closed or a shape that was already open at BASE.

## What was read and how
All GitHub reads used `gh api -X GET` under the NexusAI `GH_CONFIG_DIR`, saved to the gate scratch `fleet/state/s359/g2440/`.

**Refs.**
- `heads/b2426/rd845-kept-link-target-filter` = `4180a03c`.
- `heads/b2419b/nl2-erasure-1072-1073` = `9fc6b39f`.
- main = `d7105916`.
- Open pull requests: 0.

**Compares.**
- `9fc6b39f...4180a03c`: ahead 2, behind 0. Commits `5400bb07` and `4180a03c`. Exactly three files:
  - `__tests__/rd845-a-...-whole.test.js` +296 (added);
  - `backend/server.js` +9 -1;
  - `scripts/verify-expected-counts.json` +3 -3.
- `d7105916...4180a03c`: ahead 4, behind 4, merge base `768b7c1c`. The four commits are `6d5f7fb0`, `9fc6b39f`, `5400bb07` and `4180a03c`.
- Main's four commits past `768b7c1c` touch only `HISTORY.md`, `package-lock.json`, `scripts/audit-prod.js` and `__tests__/audit-prod-dated-exception.test.js`. None of them is a path on this branch.

**Blobs** (`git hash-object` of the raw files):

| file | BASE | K2 | main |
|---|---|---|---|
| `server.js` | `54a6f7d0` | `8f88ac88` | `54a6f7d0` (same as BASE) |
| `dataErasure.js` | `73583ad4` | `73583ad4` (unchanged) | — |
| test file | absent | `336cd5a5` | — |
| counts file | `6769669d` | `d345cd7d` | — |

- The K2 test file is `cmp`-equal to the drafter's frozen copy in `s358/d2426/frozen/`.

**Read whole.**
- The `diff` of `server.js` BASE→K2: exactly E1 (line 19362 replaced by 2 lines) and E2 (7 lines after 19365), as in the kit's THE DESIGN.
- At BASE: `server.js` 19322-19405 and `dataErasure.js` 550-600, plus `_linkTargetOrNull` (55-125), which is the source of every kept-entry text.
- The STATUS whole (704 lines); the lane log; the four red jest JSONs; both verify logs; `cq/cq1/cq.out`; `mut2426.tsv`.
- `scripts/verify-suite.sh` at K2 (lines 87-92 and 343-356: the counts are an exact-equality gate).
- All six `.github/workflows/*.yml` at K2.

**Gate probe.** I ran plain node on copies; no jest, no server. The script `g2440/probe/probe.js` lifts `withholdOutsidePaths` from BASE and K2, and `_settleKeptLinks` from `dataErasure.js`, with DATA_DIR `/srv/data`.

## THE QUESTIONS, answered

**1. The property.**
- **Where the stated property holds:**

| probe | BASE | K2 |
|---|---|---|
| P1: a kept entry, `unverifiedTarget` `/Users/x/My Data/secret.json` | leaks `Data/` and `secret` | leaks nothing |
| P2: the carried entry `_settleKeptLinks` writes from it | leaks the tail in the text and the field | leaks nothing |
| P3: a carried `ELOOP_CHAIN` text whose path holds a space | leaks `Data/`, `chain end`, `secret` | leaks nothing, `withheld` 1 |

- **On the booted server.** The lane's red-first JSON reads R1 at BASE as status 200, `withheld` true, `canary` TRUE, `tail` TRUE. That is the leak measured on the real route. At K2, R1 is green in the lane's green run and in both whole-suite verifies.
- **The route and the window gate are untouched.** The diff lies wholly inside `withholdOutsidePaths`. `erasurePathsWithheldFor` and the route at 19381-19403 have the same bytes. So a signed-in admin, and open mode after setup, still get every path.
- **F2 is closed** for both shapes the B2425 finding named, plus the quoted ELOOP shape (E2).

**2. What was kept.**
- **H4 is green at BASE and at K2.** It covers the `ELOOP_CHAIN` keep, a spaced `survivingTarget`, and an inside `unverifiedTarget` with `keptLink` `3:4` returned equal.
- **RD-839's 9 cells** (`rd839-erasure-status-window-paths.test.js`, the same blob `ad0d44da` at BASE and K2) are among the 92 green judges and were green in both verifies.
- **`keptLink` kept:** H1, H2 and R2.
- **Inside path kept:** P4 and P5 read unchanged at K2.
- **Stored record unchanged:**
  - by reading: `copy = { ...entry }`, and the strings are immutable;
  - P-mutation check: the input is not mutated (true);
  - R2 compares the stored record byte for byte and is green.

**3. Can E2 withhold what it should not? Checked:**
- An inside path in the quoted position (P5): unchanged.
- A non-path text holding the phrase (P6, `note: some words); that link is no longer at this name`): unchanged, `withheld` 0.
- A relative path before the phrase (P7): unchanged.
- The kept-link mark holds no `": "`, so `lastIndexOf(': ', j)` cannot reach before the quote's `(`.
- `said` is quoted only when it does NOT already hold the mark (dataErasure 594), so a product text holds the phrase once and `indexOf` finds the right one.
- The guard is load-bearing. A mutant with E2's `isOutside` removed changes P5, P6 and P7, and H2 kills it: H2's exact text equality fails when `injected, realpath native` is withheld.
- A narrower mutant (`isOutside` → `path.isAbsolute`) survives every cell (F2 below).

**4. Are the cells real?**
- **Lane log, read whole:**
  - `a1-redfirst`: `JUDGE red PASS`, want = got `H1,H2,H3,R1`.
  - M1 got `H1,H2,R1`; M2 got `H3`; M3 got `H3`. Each is `JUDGE red PASS` on exactly its `mut2426.tsv` row.
  - 92 `JUDGE green PASS` lines (counted).
  - `a3-green`: 1664 tests, 92 suites, 0 failed, 0 pending.
  - `a4` restored `54a6f7d0`; porcelain 0; `lock-wrapper rc=0`.
- **Every red is an assertion failure, not a crash** (`expect(received).toEqual`, read from the JSON).
- **The mutants are real behaviour changes:**
  - M1 is the BASE known list;
  - M2's first `": "` lands in `could not resolve symlink: `, so the slice is not absolute;
  - M3's wrong phrase makes `j` = -1.
- **R1 and R2 boot the real server.** They call `bootServer` from `helpers/rd395-server-harness` over a record that `requestErasure`/`purgeNow` wrote in-process, and fetch `/api/admin/erasure-status`.
- **No correction (HOLD 70).** The committed test blob `336cd5a5` equals the frozen file, the lane's `a0 test blob` line, and STATUS Corrections "None".

**5. The counts commit.**
- `_updated`, `tests` and `suites` changed: 6891/444 → 6897/445 (+6 tests, +1 suite).
- It was written by `verify linux-update` (the project's `--update-counts`).
- Both verify logs read `VERDICT: PASS — 6897/6897 tests passed across 445 suites (jest exit 0)`, with EADDRINUSE 0 in each (`grep -i -c`; control: VERDICT 2 in each).
- **Arithmetic:**

| step | tests | suites | source |
|---|---|---|---|
| merge base / main `d7105916` | 6876 | 442 | counts file at main |
| + NL2's two files | +15 | +2 | gate B2425 |
| = BASE | 6891 | 444 | counts blob `6769669d` |
| + this file | +6 | +1 | `numTotalTests` 6 |
| = K2 | 6897 | 445 | |

- Main's 6876 is exact, not a floor. `build.yml` line 93 runs `npm run verify -- --maxWorkers=2`, `verify-suite.sh` fails on any count other than the committed one (lines 91-92), and main's `build` check run on `d7105916` reads `success`.
- N212's test edit therefore kept the count. The merged tree reads 6876 + 15 + 6 = 6897 and 442 + 2 + 1 = 445.
- The commission's "+21" is +15 for NL2's cells plus +6 for these.

**6. Landing.**
- Main's counts file was not changed past the merge base, so a merge takes K2's counts cleanly. No path is shared with main's four commits.
- **The dependency lane N214** (`b2430/audit-tar8` at `79ed6e8f`) owns only `package.json` and `package-lock.json`, and its kit refuses any counts change. If it lands first, the merged pair stays 6897/445 (DERIVED).
- **Lane N209** (`b2419a/nl3-rd1071-summary-counts` at `1bb07421`) adds a test file. If it lands first, the counts here go stale and a follow-on regenerates them on the merged tree.
- **Re-run on the merged tree** (the PR's merge ref): the hosted `Build` verify gate (`build.yml` 3-9, 92-93), `npm-audit` (`npm-audit.yml` 8-12, 19-20), `Gitleaks Scan` (`gitleaks.yml` 31-35) and CodeQL.
- **Branch audit is red now, as expected.** `audit-production-deps` on `4180a03c` reads `failure`, the same tar advisory that is red on main. It can turn green only after N214 lands.
- **Merge form:** `gh pr merge <n> --merge --match-head-commit 4180a03cafd125d6b3fb3b4cc20e5f4d50149341`.
- **After landing,** lane N211's REFUSE 5 (server blob `54a6f7d0`) fires: re-measure it.

## Findings (ranked)

**F1 (low; not new: same at BASE, RD-845 class).** A path holding `": "` leaks its tail, both uncarried and carried.
- FOUND: the last-`": "` rule (line 19365) and E2 both cut at the LAST `": "`. An `ELOOP_CHAIN` end path such as `/Users/x/My: Data/secret.json` is cut inside the path. The slice `Data/secret.json` is not absolute, so it is not known. The backstop then withholds only `/Users/x/My:`.
- TESTED: probe P8 (a carried ELOOP text, planted) leaks `Data/` and `secret` at BASE AND at K2. `unverifiedTarget` with `": "` is safe, because E1 takes it whole.
- HOW: record it on RD-845 beside its other blind spots. It is not this lane's to fix, and the kit's shape (ii) covers the "not at its last `: `" family. The real chain walk to such a path is UNMEASURED.

**F2 (low; test gap, fail-closed direction).** E2's inside-path guard has no cell.
- FOUND: H4's inside case is an uncarried `unverifiedTarget`. No cell carries a quoted text whose path is INSIDE DATA_DIR.
- TESTED: in the gate probe, the mutant `isOutside(slice)` → `path.isAbsolute(slice)` withholds P5's inside path (`withheld` 1) and leaves P2, P3 and P6 as K2 reads them. By reading the six cells, none of them distinguishes it: H2's slice is not absolute, H3's is outside, and R2 compares labels and keys, not text. So it survives (UNMEASURED under jest).
- Effect, if it ever regressed: the anonymous window would lose an inside path. That is over-withholding, not a leak.
- HOW: a follow-on cell, a carried ELOOP text with an inside spaced end read equal, plus that mutant.

**F3 (info).** The field-and-text pairing is a product invariant, and no new leak was found.
- A carried text that names a target while the entry lacks `unverifiedTarget` leaks its tail at K2 (probe P11). The product always writes both together (`dataErasure.js` 591-596), so this needs a hand-edited record. It is the kit's out-of-scope shape class.
- I checked whether a JavaScript-resolver error could name a TARGET component in a kept text (`could not resolve symlink: ${e.message}`). On this machine, a target behind a `chmod 000` folder gives `EACCES: permission denied, stat '<link>'` (JS) and `realpath '<link>'` (native). Both name the LINK, not the target. No new carrier found.

**Process notes (not product).**
- STATUS discloses one HOLD breach: a shell variable before `:` in a read-only `rev-parse`. It was corrected, and the blob was re-read literally (`d345cd7d`, equal to my read at K2).
- STATUS also observed another session's whole-suite run outside the lock at Step 1, which did not touch these runs (EADDRINUSE 0).

## RELAYED, not re-measured by this gate
- Local CodeQL. The `cq.out` I read says `NEW total 0`, `GONE total 0`, `KEPT total 0`, `RESULT rc 0 PASS`, with 29 results at both base and head.
- Gitleaks prints and the static-check prints (from STATUS).
- No jest, no npm, no server, no lock by this gate.

## NOT TESTED
- Real Linux and musl: the hosted build of the PR is the first real Linux run.
- A real 300-link chain to a path holding `": "` (F1 is a planted text).
- RD-845's other blind spots: nested values, Windows paths, non-normalised paths, other leads, the reason field.
- Gate B2425's F1 (a kept link replaced inside a run) and F3 (no cell for the same-link clear) are NOT addressed by this range. They stay open for lane NL2's follow-on.

## FOR-RECORDS
The first-run filter on the erasure status route now withholds whole the two outside-path carriers that the kept-link change introduced:
- the `unverifiedTarget` field, and the carried text's `(the resolver named <target>, unverified)`;
- the path a carried entry's quoted earlier text names after its own last `": "`.

A target path holding a space no longer leaks its tail to an anonymous caller while setup is unfinished. The change is 9 added and 1 removed lines inside one function. Nothing else changed:
- `keptLink` (a device:inode) is left as it is;
- inside paths are kept;
- every shape the filter held before reads the same;
- the stored record is not changed;
- a signed-in admin and open mode after setup are untouched.

Six cells hold this, four red before the change, and three mutants are each caught on exactly their cells. The whole suite reads 6897 tests in 445 suites. The free-text backstop's other blind spots remain open: a path holding `": "`, a nested value, a Windows path, a non-normalised path, other leading characters, and the reason field. One fail-closed guard has no cell: an inside path in the quoted position.
