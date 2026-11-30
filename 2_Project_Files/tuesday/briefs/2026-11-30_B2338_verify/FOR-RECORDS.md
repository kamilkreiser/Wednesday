# FOR RECORDS: gate B2338 (G2), the OXPd CI hang capture, and its one landing

For the records pass. Covers ONE commit landing as ONE squash: kit B2324, seat X139, gate B2338 (round 1 of 2 of this
class, a bounded CI test step that names a hang; no earlier round). Every number here was measured by gate B2338
(Opus, read-only, commissioned by Tuesday s349; scratch `fleet/state/s349/d2338/`) unless marked RELAYED. Verdict:
see `VERDICT.md` (first line).

## What lands (one squash, head-pinned to ae74ed19)

- Branch `b2324/x139-hang-capture` at `ae74ed1913ab7ac0f44edfb6e7458089ec976da8`, one commit on `cac36555`, tree
  `eef33439...` (900 files). Main moved under it to `0fd92a55` (PR 94, deploy/azure only); the expected merge tree is
  `c43dbee7ce853e63a669e140013646c46d682f81` (903 files), its `.github` and `build` subtrees equal to ae74ed19's.
- 2 files modified: `.github/workflows/ci.yml` (the linux job's `test` step: 1 line out, 31 in; sha256 `86efade3...`)
  and `build/tests/test_pipeline_controls.py` (the whole-workflow fingerprint line; sha256 `7768060e...`). Both equal
  to the frozen tool's AFTER values. The windows, secret-scan and rules jobs byte-equal; the two job fingerprints
  unchanged (recomputed by the file's own algorithm).

## FOR RECORDS (RELAYED from kit B2324, its words)

- CI capture after two silent hangs of the Server tests on hosted linux (main `338f49e8` and `fc6910ab`): the linux
  job's test step now runs under a 480 s bound inside the job's 15 minutes, with the test platform's long-running
  report (60 s) and its diagnostic files on; when the bound is reached the step prints the cells still running and the
  tails of the unfinished assemblies' files, then fails. Proved red in a Linux container against one planted hung cell
  (named) and green on the unplanted tree; green on its own branch run. The cause of the two hangs is still unknown;
  the next recurrence names itself.
- Nothing here ran against a device or a tenant, and no person was signed in.
- No owed item is closed by this commit: BACKLOG 137 and 164 (the macOS form of a Server-tests hang) stay open; 138
  stays ticked (RELAYED from the seat's PRIOR WORK table).

## NOTHING IS DEPLOYED

The merge changes the CI workflow's linux test step and one test constant. The workflow builds, tests, publishes into
the runner's folder, builds a local image, scans and runs the repository rules; 0 of its 252 lines name Azure, Bicep or
deploy (gate grep -i at the head; control `dotnet` 15). No secret, permission, trigger or `uses:` line is added.

## Named limits (the kit's L1 to L8, the seat's L9; gate items added)

- L1: the red path is measured on Linux arm64 in a container only; on the hosted amd64 runner it is UNMEASURED until a
  recurrence.
- L2: a cell awaiting forever, a hang outside any cell and a starved timer are covered by the diagnosis's runs or by
  reading, not by a run of this step.
- L3: the KILL path (rc 137) is not exercised by a real test run. The gate ran it on a shell stand-in (a stand-in
  ignoring TERM; macOS `timeout`, not GNU): rc 137 -> the report and exit 1.
- L4: a red test run and a green run with no diagnostic files are by reading in the seat; the gate ran both on
  stand-ins (rc 2 -> step rc 2; 0 files -> `diagnostic files 0`, step rc 0).
- L5: the diagnostic files stay on the runner (no artifact).
- L6: the diagnostic writes cost every green run (branch run test step 112 s; green range 69 s to 149 s over the last
  60 green linux jobs).
- L7: a cell is named only after about two minutes of running.
- L8: the report prints only after the `timeout ... | tee` pipeline ends. Gate stand-in: a child that left the
  process group and held the pipe made a bound-3 s step end at 15.3 s, when the child exited. On the hosted runner
  UNMEASURED.
- L9 (seat): container runs used `--cpus 4` arm64; hosted wall time from the branch run only.
- Gate m1: the printed tails can hold the platform's start lines (version, PID, runtime and test-module paths, the
  full command line) and text a cell sends with `TestContext.Current.SendDiagnosticMessage` (10 call sites in
  `tests/Datasec.Suite.Contracts.Tests`); theory display names carry argument values. All repository-derived; the
  workflow holds no secret.
- Gate n3: every test project must accept `--long-running` and `--xunit-diagnostics` (xunit v3 options); a project
  that does not would fail the step at once (DERIVED, UNMEASURED).

## Checked by the gate (see VERDICT.md for the commands and controls)

- The two files against THE CHANGE (AFTER sha256 by `git show | shasum`), name-status 2 M, nothing else.
- The step's 32 lines read one by one, and the cut step (sha256 `c2060cb6...`, equal to the kit's) run under
  `/bin/bash --noprofile --norc -e -o pipefail` on 21 dotnet stand-ins: every green shape stayed green, every red
  shape stayed red.
- 480 s against 60 green linux jobs: max test step 149 s, max pre-test 106 s, max job 271 s.
- The fingerprint recomputed at the head (`471607d4...` equal; scan and rules job fingerprints equal to main's and to
  their constants; control: one byte of the step changed -> not equal).
- New main `0fd92a55`'s push run: `HOSTED 0fd92a55...: PASS` at 3530 / 903 / 32 / 33 (control 3531 FAIL 4).
- The landing texts: words.py `WORDS: clean (4 files)` (control 13 of 13); B2nnn / X1nn / s3nn / dotted quad 0 each
  (controls 1 each); `build/squash_scan.py` with #95 `SQUASH-SCAN: clean` (control found 2, rc 1).
