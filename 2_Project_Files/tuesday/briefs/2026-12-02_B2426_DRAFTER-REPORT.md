STARTABLE: YES

# B2426 DRAFTER REPORT: seat N213, NexusAI, RD-845 for the RD-1073 fields (gate B2425 F2)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2426_SEAT-N213_nexusai-rd845-kept-link-target-filter.md` (186 lines, 0 non-ASCII bytes, 5 four-underscore lines: the 4 slots and the last line). Sidecar `.measured`: `stamp_check.py <kit>` exits 0 (124 claims, 124 measured). Frozen folder: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s358/d2426/frozen/` (12 files; sha256 table in the kit).

## BLUF
- **BASE: lane NL2's pushed head `9fc6b39fb2ca7c07d771083f548cbca01b4c56e4`, as a new branch `b2426/rd845-kept-link-target-filter` from it. Landing: ONE pull request from this branch carries NL2's two commits and this kit's two (A2, K2).** Tuesday lands that pull request instead of a separate NL2 pull request. Why not main:
  - The cells lift the product's own `_keptLinkEntry` and `_settleKeptLinks` out of `backend/dataErasure.js`, and those exist only on NL2's head.
  - Measured: at main's erasure file every H cell fails both before and after the fix (`const KEPT_LINK_MARK = is not declared exactly once`). So a red-then-green can only be shown on a base that holds NL2.
  - Alternative rejected (Q-2): from main, with planted entries only. That gives no product-written shapes and no real-record route cell.
- **The fix: 2 frozen edits inside `withholdOutsidePaths`** (`backend/server.js`, lines 19362 and 19365 at BASE; numstat 9/1; `apply2426.py`).
  - E1 adds `copy.unverifiedTarget` to the known whole paths. This is the gate's HOW.
  - E2 adds one rule. A carried kept link quotes the earlier text before `); that link is no longer at this name`, and the path that quoted text names after its own last `: ` is also withheld whole.
  - E2 closes a second leak of the same class that the gate did not name: a carried `ELOOP_CHAIN` keep (`... so the link is kept: <path>`). Q-3.
- **NL2's new fields** (its whole `dataErasure.js` diff read):
  - `keptLink`, a `<dev>:<ino>` text. NOT a path; the filter leaves it, and H1 asserts that.
  - `unverifiedTarget`, an absolute path.
  - The carried error text, which names the target and quotes the earlier text.
  - No other new field. The RD-1072 texts carry no path.
- **Cells: one frozen test file, 6 cells.**
  - H1 to H4 use the lifted product functions on real links (H4 is a control).
  - R1 and R2 use the rd839 W boot over a record the product's own purge wrote. Run 1 keeps the link with EACCES injected, then run 2 carries it. R2 is a control.
  - Red-first `H1,H2,H3,R1`. Mutants: M1 `H1,H2,R1`, M2 `H3`, M3 `H3`.
  - The H readings were MEASURED with a plain-node prototype; the R readings are PREDICTED.
- **Ticket: RD-845** (To Do). It is the space case of its "future failure-entry shape" warning. Its other blind spots stay open.

## Facts re-measured (instrument, control)
- **Heads (07:50).** All read with `gh api -X GET` under the NexusAI GH_CONFIG_DIR.
  - main `26ade811`. `heads/b2419b` = `9fc6b39f` only; it was re-read at 08:06:42 by `git/ref` and is the same.
  - compare main...9fc6b39f: ahead 2, behind 2. Main's extra commits touch `HISTORY.md` only.
  - `heads/b2426` 0 (control `heads/records` 63). Open PRs: none.
- **server.js** is blob `54a6f7d0` at both main and 9fc6b39f (hash-object = contents sha). The filter is at lines 19349-19379 (awk).
- **dataErasure.js** is `73583ad4` at head and `a65e0aec` at main. `unverifiedTarget` counts 4 at head and 0 at main (control `const KEPT_LINK_MARK = ` 1/0).
- **Frozen writer on copies:**
  - BASE 2/0, apply to `8f88ac88`. A second apply is REFUSED (rc 1). APPLIED 0/2.
  - `node --check` 0. Revert restores the original (`cmp` equal).
  - M1, M2 and M3 each run do, node-check 0, undo.
  - N211's `apply2420e.py` still applies on top, and `apply2426` still reads APPLIED: the two compose.
- **Prototype (`gen/shim2426.js`, NOT jest):**
  - base: `FAILED H1,H2,H3`. Applied: `-`. M1: `H1,H2`. M2: `H3`. M3: `H3`.
  - main's erasure file: H1 to H4 fail at both base and applied.
- **static2426.py (stand-in repo):**
  - A-A: 14 OK and PASS. A planted bad message gives 3 FAIL and FAIL.
  - A-K: 8 OK and PASS. `names2252 count 4`.
  - `fillk` prints `RD-845: suite counts 6897 tests in 445 suites, ...`.
- **Neighbours: 91.** These are the 90 tests that read server.js as text (equal to that class in N211's list; `comm` 0) plus rd839, the only file naming erasure-status (control: nonsense 0). All are present at 9fc6b39f, and no test pins a filter line.
- **Counts at BASE:** 6891/444 (blob `6769669d`). K2 = +6/+1 = 6897/445 (DERIVED).
- **Lock, slots and ports (07:59):**
  - Lock sha `46ee8841...`. `slots-jest` = `2\n`, held by N212 (`b2424-verify-plain`); queue 0.
  - Slots: lane 8 and suite 7. The controls (6, 12, 10, 15, 1, 16) match their kits; live N212 uses 5 and 9.
  - 0 listeners in 24480-25759.
  - Band-edge hits in SEAT kits are from finished seats only (N204 to N208).
- **Names:** an underscore-aware scan of the kit plus the 12 frozen files reads 0 hits (control `_by_<name>_` fires).
- **Jira (GET, `project = RD AND ( ... )`):**
  - `unverifiedTarget`: 0. `withholdOutsidePaths`: RD-845 only.
  - `erasure-status` (open): 28. Control: key-in query 3.

## D-decisions (the drafter's)
- D1. The BASE is the fixed sha `9fc6b39f`, not origin/main. REFUSE 4 stops the seat if NL2's ref moves.
- D2. The cells lift product functions rather than copying their texts, so wording drift in dataErasure.js shows up as a lift failure, not a silent pass.
- D3. E2 is keyed on NL2's literal `); that link is no longer at this name`. Q-3. H3 guards it, and so do M2 and M3.
- D4. R1 checks the canary word and the outside folder's words after its space. A leak of the tail contains both.
- D5. Tree names `lane` and `suite` were chosen to avoid slot 10, which NL2 uses for `run`, `verify` and `check`.

## Q-questions for Tuesday (each with a default)
- **Q-1.** Opus builder (C3, line 93, as with B2420E's frozen security edit) and G1 gate round 1 of 2 for `9fc6b39f..K2`? **Default yes.** Alternative: Sonnet C2, because the edit is fully frozen.
- **Q-2.** BASE NL2's head, and one PR from `b2426/rd845-kept-link-target-filter` carrying both lanes, with no separate NL2 PR? **Default yes.**
- **Q-3.** Also withhold the path in the quoted earlier text (E2), beyond the gate's HOW? **Default yes.**
- **Q-4.** RD-845 named in committed text (RD-1073 and RD-839 allowed), no Jira write, RD-845 left open? **Default yes.**
- **Q-5.** A drafter-frozen test file with booted R cells (PREDICTED; one correction allowed for R only)? **Default yes.**
- **Q-6.** Landing order: N212 first. If anything that changes suite size lands first, counts are regenerated on the merged tree by an N206/N208-form follow-on. N211 is re-measured after this lands, because its REFUSE 5 pins blob `54a6f7d0`. **Default yes.**
- **Q-7.** Three mutants? **Default yes.**
- **Q-8.** 91 neighbours? **Default yes.**
- **Q-9.** HOLD 72: one recorded rerun for the rd798 and rd523 live classes in whole-suite runs? **Default yes.**

## Chain inputs (each made by an earlier step or present at drafting)
| step | inputs |
|---|---|
| 0 | kit, frozen folder, this report, VERDICT B2425, kits B2419B, B2420E, B2354C ADDENDUM-1 (exist) |
| 1 | project checkout, origin main and the b2419b ref (exist) |
| 2 WT | clone with BASE fetched (1) |
| trees | BASE (1), node_modules (1) |
| 1b, 1c | LN (trees), frozen (0), BASE (1) |
| A0 | WT (2), frozen test file and apply2426.py (0) |
| 5 lane | A0 files, LN, reds.tsv (A0), frozen (0) |
| 6 A2 | lane green, static2426.py, names2252.py (0), msg-A (6) |
| 7 | A2, VF, v2133.sh |
| 8 K2 | step 7 counts, fillk2252.py, msg-2426-K.txt |
| 9 cq | K2, BASE |
| 10 | origin |
| push | 8, 9, 10 |

## UNMEASURED
- Every jest run: R1 and R2, the lane, the 91 neighbours. Also `npm ci`, both verifies, CodeQL (no local run; NEW 0 is PREDICTED), gitleaks, and the push.
- Real Linux and musl.
- Whether rd839-form purges inside `jest.isolateModules` see the `fs.realpathSync.native` spy. rd1073-a uses the same spy under `resetModules`, but this pairing was not run.

## Outside-the-fences disclosure
- **Written:**
  - my kit, its sidecar and this report;
  - scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s358/d2426/`: copies, proto, frozen, gen, logs, jira, and a stand-in git repo `standin/` with a repo-local identity `standin@example.invalid`;
  - a `__pycache__` folder that py_compile made in frozen, moved to `_quarantine/` and not deleted.
- **Read-only toward NexusAI:**
  - `gh api -X GET`;
  - read git verbs on `2_Project_Files` (cat-file, grep, ls-tree, rev-parse at 768b7c1c);
  - Jira GET through the sweep's `jq.py` (token in-process, never printed; 5 searches plus 2 issue reads);
  - reads of the lock folder, CLAUDE.md line 273 and CLARIFICATIONS line 2067;
  - `node_modules/expect` from `.tools/b2384a/clone` (read-only).
- **Not done:** no jest, no lock, no server, no request to any running app. No recursive search under a project folder; the greps were git grep at a commit or over my scratch. I never opened `Source_Documents/`, `3_Access_Keys/`, or `4_Credentials/` beyond `.gh-config` and `.env` in-process.
- **Hook advisories:** a zsh `====` separator was refused, and a `find` without maxdepth over fleet/state was refused. Both were redone in scoped form.

Drafter's last date: Wed  2 Dec 2026 08:07:01 AEDT (printed by `date` before this file was written; load1 31.57 at that read)
