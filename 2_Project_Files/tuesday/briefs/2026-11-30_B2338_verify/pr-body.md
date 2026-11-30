## Why

The linux job's `test` step went silent twice inside `Datasec.Suite.Server.Tests` on a push of `main` and was
cancelled at the job's 15-minute bound with the test process alive and nothing printed. The cause is not known. This
change makes the next recurrence name itself: a red linux job about eight minutes into its test step that names the
hung cell, or the assembly whose diagnostic file never reached its `Finished:` line, instead of a silent cancel.

## What changed (2 files modified; one commit; CI only)

- `.github/workflows/ci.yml`, the linux job's `test` step only (head lines 44 to 77; it was lines 44 to 47). The one
  removed line is `dotnet test -c Release --no-build 2>&1 | tee "$RUNNER_TEMP/test.log"`. In its place:
  - line 49: `timeout -k 30 "$bound" dotnet test -c Release --no-build --long-running 60 --xunit-diagnostics on
    --diagnostic --diagnostic-verbosity Information --diagnostic-synchronous-write --diagnostic-output-directory
    "$diag" 2>&1 | tee "$RUNNER_TEMP/test.log"`, with `bound=480` (line 46) and `diag="$RUNNER_TEMP/diag"` (line 47),
    between `set +e` (line 48) and `set -e` (line 51); its rc is read from `PIPESTATUS[0]` (line 50). Every option is
    the test platform's or xunit's own; no package, tool or `uses:` line is added.
  - lines 52 to 62: the diagnostic files are counted (files, files holding a `  Finished: ` line, `[Long Running
    Test]` reports) and one line `TEST-STEP: dotnet test rc <rc>, bound 480 s; diagnostic files <F>, with a Finished
    line <N>; long-running reports <R>` is printed on every run (line 62).
  - lines 63 to 75: on rc 124 or 137 (the bound reached; 137 after the KILL 30 s later) the step prints `TEST-STEP: the
    bound of 480 s was reached. ...`, one `STILL RUNNING OR SLOW: '<cell>' elapsed <time>` line per cell the platform
    reported (or `none reported`), and for each diagnostic file without a `  Finished: ` line `NOT FINISHED: <file>,
    its last 15 lines:` and those lines, each cut at 400 characters, then exits 1.
  - lines 76 and 77: any other non-zero rc fails the step with that rc (line 76); on rc 0 the step keeps its last
    line, `grep -E -i 'total: +[1-9]' "$RUNNER_TEMP/test.log"` (line 77), so a green run must still print a total.
  - A green run is not judged by the new counts: a run with 0 diagnostic files still passes and prints `diagnostic
    files 0`.
- `build/tests/test_pipeline_controls.py` line 29: the whole-workflow fingerprint set to the new file's value
  (`471607d4...4590`, the file's own algorithm). Lines 26 and 27, the secret-scan and rules job fingerprints, are
  unchanged: neither job moved.

The windows job's `test` step (head lines 105 to 108), the secret-scan job (114 to 229) and the rules job (231 to
252) are byte-equal to `main`'s. The windows leg keeps today's step.

## What proves it

- Red first, in a Linux container of the SDK image, with the step cut from the changed file and run by
  `bash --noprofile --norc -e -o pipefail`: against one planted cell that blocks on an event nobody sets (never
  committed), `TEST-STEP: dotnet test rc 124, ... diagnostic files 30, with a Finished line 29; long-running reports
  6`, one `STILL RUNNING OR SLOW:` line naming exactly that cell at `00:07:00`, one `NOT FINISHED:` file (the server
  tests' assembly), the step rc 1 after 480 s and no process left. On the unplanted tree: `total: 3530`, `failed: 0`,
  `diagnostic files 30, with a Finished line 30; long-running reports 0`, the step rc 0.
- The branch's own push run: all four jobs green, `total: 3530` and `failed: 0` on both legs, the new line
  `TEST-STEP: dotnet test rc 0, bound 480 s; diagnostic files 30, with a Finished line 30; long-running reports 0`
  once on linux and the bound not reached; the linux test step took 112 s (green test steps of the last 60 green
  linux jobs: 69 s to 149 s).
- `python3 -I -m unittest discover -s build/tests`: 117 tests OK; the new workflow beside the old fingerprint fails
  exactly the whole-workflow case. The repository rules are clean; gitleaks: no leaks.

## Named limits

- The red path is proved on Linux arm64 in a container only; on the hosted amd64 runner it is proved only by a
  recurrence. The KILL path (rc 137) is not exercised by a real test run.
- A cell is named only after about two minutes of running (the first long-running report); one that starts hanging
  less than two minutes before the bound shows only as its assembly's `NOT FINISHED:` file.
- The report prints after the `timeout ... | tee` pipeline ends. A process that left `timeout`'s process group and
  still holds the pipe would keep the step silent until it exits.
- The diagnostic files stay on the runner (no uploaded artifact). The printed tails can hold the platform's own start
  lines (version, process id, paths, the command line) and text a cell sends as a diagnostic message.
- Every test project must accept the two xunit options; a project that does not would fail the step at once.

## The workflow

Nothing is deployed by merging. The repository's only workflow is `.github/workflows/ci.yml` (252 lines at the
head): it runs on `push` and `pull_request` and by hand (lines 3 to 9) with `contents: read` (lines 11 and 12); its
jobs build, test, publish into the runner's own folder and build a local container image (`linux`, lines 24 to 83),
do the same less the image on Windows (`windows`, 85 to 112), scan for secrets (`secret-scan`, 114 to 229) and run
the repository rules (`rules`, 231 to 252). This change alters only the linux job's test step; it adds no secret, no
permission, no trigger and no `uses:` line, and no line of the file names Azure, Bicep or a deployment.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
