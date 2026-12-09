PR 2326: GO WITH NOTES (at head 7ce0f850d96f3af1c29b08d45f784aad7002f366; tier 1)
PR 2327: GO WITH NOTES (at head 678a7b183328b3d2256c0b314a6e819f6e13c278; tier 1)

Gate 455 (claude-opus-5-5, G1): first and full gate on each PR, merge base 8442581e to each head, judged separately. **SCOPE.** GO on PR 2326 means the cell now passes under CI on the runner and still fails when the guard is broken, with no assertion weakened. GO on PR 2327 means the upload works, the chown stays inside the workspace, and the artifact carries no credential of a real environment. Neither covers a push to develop after merge, any deploy, or Linear. Each merge waits on Wednesday's word. The gate never merges, pushes, or writes to Linear, a board or GitHub; GitHub was read by GET only, as `kksecura`.

**Pins.** First read `Wed  9 Dec 2026 03:22:06 UTC`; before this verdict `Wed  9 Dec 2026 03:31:12 UTC`. Both reads, both PRs: open, not draft, not merged, mergeable true, unstable, base develop 8442581e69de45b1968aaf9a06cff3dfed122bd2 (develop did not move). Bodies: 2326 is 2865 bytes, sha256 9187f123…5c0c; 2327 is 3383 bytes, sha256 2f61a35a…6fb86. Each equals its pin (two reads `cmp` rc 0; second pin against first rc 0) and the seat's `pr_body.md` (`cmp` rc 0). No head moved.

**BLUF, PR 2326.**
- 14 added and 3 removed lines, test file only. The four variables are now cleared before each cell as well as after, and no assertion changed. The guard file is not in the diff.
- Node 24, my runs: 16/16 at head with CI unset, CI=true, and CI=true plus the job URL. At base with CI=true: 15/1, `Missing expected exception: slot 1`. Two planted guard breaks turn the ticket cell red at head in all three environments.
- Runner: the cell passes (L744); the suite is 455/452/3 against develop's 451/4, with the same three failing cells, and the four reds match develop's. One Medium (G455-2326-1, by rule): the body's local full-suite figures were not rerun. The runner figures are reproduced.

**BLUF, PR 2327.**
- 9 added lines: one step in `performance`, `if: always()`, no permission change. The path is a literal; the only link, the runtime `latest`, stays inside the workspace, and `chown -R` does not follow links by default.
- The k6 job and the upload are green. The artifact has 12 files and 151006 bytes, its digest equals the log's, and it expires in 14 days.
- Artifact: no bearer, JWT, mnemonic, PEM, hex or base64 secret; the 6 password-shape hits are all `***`; the 3 addresses are the committed example's (Note). Every shape has a control that counts 1.

**FOUND:** no Major. One Medium (G455-2326-1, by rule, non-blocking). Seven Notes.

## U1. The diff is the ask
Sorted `git diff --numstat 8442581e 7ce0f850` equals GET `pulls/2326/files` (`cmp` rc 0; a perturbed copy gives rc 1). One commit, parent 8442581e. The hunk: the import gains `beforeEach` (L16). The old `afterEach` body becomes `clearTargetEnv()` (L42-54), with the same key list (`SECUURA_STACK_SLOT`, `STACK_SLOT`, `CI`, `API_BASE_URL`). L56-57 register it with `beforeEach` and `afterEach`. No `assert` line changed. `git diff --stat` on `systemTest/playwright/config/` is empty (rc 0); on the test file it is not. The cells drive `assertSlotNamedForLocalTarget` (slotRequired.ts L82-101) and `assertSlotNamedForThisRun` (L117-124). The CI exemption is at L86.

## U2. Adversarial: does the cell test the guard?
Instrument: `_work/g455_u2.sh` runs `node --test` on node v24.23.0 (gate 453's copy; both sha256 894ae018…), with the four variables unset, then set as stated.
- **Head**, 16/16 rc 0 under each of: unset; CI=true; CI=true plus the job's `API_BASE_URL=http://localhost:6982/api` (wf L258); CI=false; all four variables set.
- **Base:** CI=true gives 15/1 rc 1, and so does CI=true plus the job URL. Cell 1 fails with `Missing expected exception: slot 1`. Unset gives 16/16.
- **Plants** (in copies of the head tree): P1, `if (slotNamed || true)` at L83, so nothing is refused. P2, the CI exemption always taken (L86).

Under each plant, in all three environments: rc 1, 10/6, and the ticket cell is `not ok 1`, `Missing expected exception: slot 1`. The cell can fail.

## U3. Order independence
- `--test-concurrency=1 --test-randomize`, seeds 1-8, under CI=true plus the job URL: 16/16 each. The order was shown to change (seed 1 runs the isLocalTargetUrl cell first).
- Each cell alone (`--test-name-pattern`) in five environments (clean, CI=true, `SECUURA_STACK_SLOT=2`, `STACK_SLOT=2`, CI=true plus URL), 80 runs: head 80/80. At base, 6 cells fail in at least one environment (cells 1-3, 9, 12, 13). The positive control is that base cell 1 alone under CI=true gives rc 1.

## U4. The fix works on the runner
- GET `actions/jobs/148009865209/logs` (rc 0, 1017 lines) is byte-equal to the seat's saved copy (`cmp` rc 0).
- L744 `✔ refuses every slot's gateway…`; L868-871: tests 455, pass 452, fail 3. The three are the two KS-983 cells (L489, L493) and the slot-independence cell (L863).
- Develop's 147952640920 (rc 0, 1026 lines): L732 `✖` on the same cell; 451/4; the same three plus this one.
- PR 2327's Playwright job (148012370535, without this fix) also gives 451/4.

## U5. Check rows
At head, two identical reads (`cmp` rc 0): 12 runs, 7 success, 1 skipped, 4 failure. Develop's tip has 3 success and the same 4 failures:
- **Playwright:** the unit step (KS-2211); report upload `No files were found`, also on develop.
- **Code Security Gates:** 133/2/1, ks1560 and package_format_gate (KS-2405); the same as develop L4571-4575.
- **Akto:** `scan failed (outcome=skipped)` (KS-2450).
- **k6:** EACCES at upload (KS-2456; develop L10130, this run L12800).

No new red.

## C1. The diff is the ask
Sorted numstat equals `pulls/2327/files` (`cmp` rc 0; perturbed copy rc 1). One commit, parent 8442581e.
- **The 9 lines** (wf L419-427): a two-line KS-2456 comment, then the step `Make the k6 reports readable to the runner`, `if: always()`, running `if [ -d systemTest/performance/reports ]; then ls -lnR …; sudo chown -R "$(id -u):$(id -g)" systemTest/performance/reports; fi`.
- **Placement:** after "Enforce Performance result" and before "Upload performance reports", in `performance` only.
- **Permissions:** wf L1-60 is unchanged (diff empty), including `permissions:` at L48-52. The token block in the log equals develop's (diff rc 0; the write scopes are pre-existing).

## C2. Adversarial: the sudo chown
- **What runs it.** The runner user, who already runs `sudo rm -rf …` in "Free runner disk" (wf L369).
- **The path.** A literal: no `${{ }}`, no input, no env. The owner comes from `id`.
- **Links.** At head, `git ls-tree -r systemTest/performance` finds 0 symlinks (positive control: 188 regular files); the repo has none, and `reports/` is untracked. The run's `ls -lnR` (log L6216-6232) shows one link, `latest`. `runner/run_dir.ts` (L120-131, L190) makes it at run time, pointing to its sibling run folder inside the workspace.
- **What it cannot reach.** `chown -R` without `-H` or `-L` defaults to `-P`: it changes a link itself and traverses nothing. This is documented, not observed: the image is Ubuntu 26.04, and whether its chown is GNU or uutils is NOT TESTED. k6 in its container has no symlink API, so a link under `reports/` can only come from runner-side PR code, which already holds the same sudo.

The step adds no reach. Not Major (G455-2327-2).

## C3. The upload works
- **The job.** 148012370536 is success at head, with 17 of 17 steps successful: step 11 is the new step, step 12 is the upload.
- **The log.** L6229 `-rw------- 12345 12345 126 … smoke-k6.log` (before the chown); L6257 `there will be 12 files uploaded`; L6267 `… 151006 bytes. Artifact ID is 16244522148`.
- **The artifact.** GET `runs/48217858095/artifacts`: performance-smoke-2327, 151006 bytes, created 03:13:07Z, expires 2026-12-23T03:13:06Z (14 days). The zip GET returns rc 0 and 151006 bytes; its sha256 dd5e8a9b…396c equals the log's digest.

## C4. Adversarial: what the artifact carries
`_work/g455_scan.py` (python -I) prints counts, names and line numbers, never values. 12 files: six per folder (`latest/` and the run folder), each pair byte-equal; smoke-k6.log is 126 bytes, 1 line.
- **Totals.** bearer 0, JWT 0, mnemonic12 0, mnemonic24 0, PEM 0, hex40+ 0. Password-assign 6: 3 per copy of smoke-run.log, all on line 18 (ADMIN_, ISSUER_ and VERIFIER_PASSWORD), each value exactly `***`. base64-shape 14: 10 runner paths (smoke-run.log L10-13 and L20, per copy), plus per copy of smoke-report.html one SVG data URI and one gzip blob. The blob (46344 bytes, decompressed to `_work/g455_artifact_blob/`) rescans 0 on every shape.
- **Controls.** One planted value per shape, in a copy: each counts 1, on the artifact and on the blob.
- **Example literals.** No password value of `secrets.example.yml`; its email values occur 3 times, on line 18 only. Line 18 has 26 `-e` names: the 3 secret-named ones are masked, and ADMIN_, ISSUER_ and VERIFIER_EMAIL are in clear (3 addresses, 2 distinct, both in the example).
- **Redaction probe.** `_work/g455_redact/` holds k6_docker.ts L60-214 verbatim plus a probe, on node 24: 10 planted secret-named settings in five spellings are masked 10/10, leak 0. Control: a name outside the pattern (`…_PW`) leaks 1. Job log: 3 of 3 `PASSWORD=` are `***`.
- **Env and log calls.** Job env (wf L347-363) carries the two seed flags; gate 454 C2 found they reach only the throwaway stack (re-read, not re-proved). `secrets.yml` is a copy of the committed example (wf L388). `git grep` for console calls naming password, email, token or `__ENV` (outside tests and docs) finds one: `helpers/auth.ts` L137 (`VU authenticated as <email>`), behind `config.verbose`. VERBOSE is false in this run, and smoke-k6.log has 0 addresses.

The seat's claim (12 files, 151006 bytes, 6 = 3 per copy on L18, 0 for the other shapes) is reproduced. Graded Note (G455-2327-1): committed example accounts.

## C5. Check rows
Two reads, identical (`cmp` rc 0): 19 runs, 12 success, 4 skipped, 3 failure. Each failure is the same step as on develop:
- Code Security Gates: 133/2/1 (KS-2405).
- Playwright: 451/4 (KS-2457, KS-2211).
- Akto (KS-2450).

k6 goes from red on develop to green. The extra Security Scanning rows run because `.github/` changed; all are success or skipped. No new red.

## B1. The body, live
Both bodies are byte-equal to the pin and to the seat's file (see Pins); 2327's seat readback gives `cmp` rc 0.
- **2326.** Reproduced: L19-20 (U2), L21 (U3, 6 cells at base), L36 (U5). Not rerun: L22-25, the local full suite (450/5; 449/6 to 450/5), quality:static rc 0 and the two Node-floor cells. The gate has no install and no registry. The seat's `unit_*.log` read the same totals, but that is its record, not a reproduction: G455-2326-1.
- **2327.** Reproduced: L5 (run, job and log L10129-10130 exactly), L8 (mode and owner in the run's `ls`), L23, L25, L35 (by diff), L46-49. NOT TESTED: L36-37, the local container run (no container allowed). Its substance is reproduced on the runner: refused before (develop L10130), readable after (upload green, the file in the zip). G455-2327-4.

## B2. Closing words
`_work/g455_b2.py` matches the stems fix, close, resolve and complete (all tenses, plus -ing) followed by an id: adjacent (strict), or within 40 characters (loose).
- **Results:** strict 0 and loose 0 in each PR's body, title and single commit message. Planted control in a copy of each body (`fixes KS-9999 and closes #1`): 2 each.
- **At-signs:** 0 in bodies and titles. Each commit message has 1, its `Co-Authored-By` trailer. The repo squash default (COMMIT_OR_PR_TITLE, COMMIT_MESSAGES) uses that message for a single commit.
- **Squash text:**
  - 2326: `Refs KS-2457: clear the slot and CI variables before each slot-required cell` + `Refs KS-2457`.
  - 2327: `Refs KS-2456: let the runner read the k6 log before the report upload` + `Refs KS-2456`.

## B3. The two together
`git merge-tree --write-tree` gives tree ca826818… in both orders (rc 0 each, no conflict). Combined against develop, the change is exactly the two files. The files and jobs are disjoint, so merge order changes neither effect.

## Findings
- **G455-2326-1, Medium** (the commission's rule: an unreproduced figure). The local figures in body L22-25 were not rerun. Does not block: the body names the CI run as the proof on a supported Node, and that run is reproduced (U4: 451/4 to 452/3, the same three names). Smallest change: none needed to merge; optionally label L22-25 as seat-measured. Evidence: seat record, read.
- **G455-2326-2, Note** (both PRs). Each commit carries a `Co-Authored-By` address that the default squash text would keep. Does not block: the squash text named in B2 replaces it. Evidence: GET `pulls/<n>/commits`.
- **G455-2327-1, Note.** smoke-run.log L18 (two copies) prints the three account addresses in clear. They equal committed `secrets.example.yml` values, which the example also lists under `local`, `dev` and `demo`. No password reaches the artifact. Does not block: committed example accounts. Optional change: add `EMAIL` to `SECRET_ENV_NAME` (k6_docker.ts L70).
- **G455-2327-2, Note.** That `chown -R` does not follow links rests on its documented `-P` default; the runner's behaviour was not observed. Does not block: the only link points inside the workspace, and PR code that could plant one already has sudo. Optional hardening: `sudo chown -R -P`.
- **G455-2327-3, Note.** Redaction works by name pattern, so a `…_PW` name leaks (probe control). This is pre-existing and documented at k6_docker.ts L176; this PR adds no setting.
- **G455-2327-4, Note.** Body L36-37 rests on a local container run this gate could not repeat. The runner shows the same before-and-after.
- **G455-2327-5, Note.** The upload follows `latest`, so every file is stored twice (12 = 6 × 2). Harmless at 151006 bytes.
- **G455-2327-6, Note.** `auth.ts` L137 would write the same example addresses into smoke-k6.log under VERBOSE. It is off in CI.

## NOT TESTED
- The local full suite and quality:static.
- 2327's local container run.
- Whether the runner's `chown` is GNU or uutils, and how it treats links in practice.
- The 2327 step when the smoke run FAILS (only the passing path ran).
- A push to develop after merge.
- The Playwright API tests (skipped on both runs).

## NOT IN SCOPE
- Fixing anything.
- KS-2211.
- KS-2405 (package_format_gate, ks1560).
- KS-2450 Akto.
- `feature_log_check.ts` L53-57 (C 79th's finding: a new ticket, Note only).
- The Mac's Node below the floor.
- PR body edits.
- Linear state.

## PROVENANCE
- Pins, bodies, files, commits | GET pulls/<n>, …/files, …/commits, git/ref/heads/develop | read Wed  9 Dec 2026 03:22:06 UTC and 03:31:12 UTC
- Clone, numstat, merge-tree | `_work/g455-clone` (copy of gate 454's; shallow false; no alternates) | read Wed  9 Dec 2026 03:22:28 UTC
- Node runs | `_work/g455_run_*.out`, `_work/g455_matrix.txt` | read Wed  9 Dec 2026 03:23:26 UTC to 03:30:32 UTC
- Job logs (12) and job steps | GET actions/jobs/<id>/logs, actions/jobs/<id> | read Wed  9 Dec 2026 03:25:08 UTC to 03:29:05 UTC
- Check runs | GET commits/<sha>/check-runs, actions/runs?head_sha | read Wed  9 Dec 2026 03:24:20 UTC and 03:31:16 UTC
- Artifact list and zip | GET actions/runs/48217858095/artifacts, actions/artifacts/16244522148/zip | read Wed  9 Dec 2026 03:26:49 UTC
- Squash default | GET repos/Secuura/Distributed_Secuura | read Wed  9 Dec 2026 03:29:15 UTC

## First-attempt harness faults
1. `git -C $C fetch` was refused by the no-cd hook (the variable hid the path). Rerun with the literal path.
2. The logs GET refused terminal escapes (rc 1, 0 lines). Rerun with `--allow-escape-sequences`.
3. A separator word starting with an equals sign was refused. Replaced.
4. zsh read `$H:path` as a modifier. Rerun with the literal sha.
5. The first 2327 numstat perturbation was a no-op (rc 0). Redone, rc 1.
6. zsh has no `PIPESTATUS`, so the extraction rc was empty. Verified by listing.

## Writes outside the lane
None. Everything is under `_work/` plus `verdict.md` and `STATUS.md`.
