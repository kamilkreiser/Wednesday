GATE B2338: GO WITH FINDINGS @ ae74ed1 on main 0fd92a5

# Gate B2338 (G2, Opus, read-only): the OXPd CI hang capture, kit B2324, seat X139, round 1 of 2

Commissioned by Tuesday s349. Reads 16:46:23 to about 17:05 AEDT 2026-11-30 (`date`). gh under the OXPd
GH_CONFIG_DIR, GET only. No PR, comment, merge, re-run, alert change, Jira, az, docker, dotnet, device, tenant or host.
The project was read with git read verbs and file reads only; scratch `fleet/state/s349/d2338/` (a `--no-hardlinks`
clone of the seat's clone, plus edcf9e33 fetched into it from the X141 clone, the cut step, stand-in probes).

**MAIN MOVED DURING THE GATE:** PR 94 landed at 05:46:29Z; main = `0fd92a55` (tree bc65e275, one parent cac36555,
deploy/azure only). The landing texts are written against 0fd92a55 (MAIN MOVES already applied, landing.txt).

## Inputs, as read

- head `ae74ed19` (one ref), parent cac36555, tree eef33439 (= stamp S2); compare main...ae74ed19 ahead 1, behind 1,
  2 files modified. Open PRs 0; newest number 94; open alerts 0; main csharp 2 (dismissed #4, #5), python 0, actions 0.
- Read whole: the commission; kit B2324 (191 lines); the STATUS (227 lines); c4-red.log, c2-control.log and both
  runner lines; gate B2336's folder (all seven files); the diff; `test_pipeline_controls.py` lines 1-110; ci.yml at
  the head (the linux job, the windows test step, jobs' bounds); proof2324.py whole; hosted3.py header;
  squash_scan.py header; the seat's checks6.py check 7 and its output; one red diag file whole.

## Findings by severity

No blocker, no major.

**m1 (minor, ask 3): the report can print more than test names and the platform's log lines.** A `NOT FINISHED:`
tail is the file's last 15 lines; a hang early in an assembly reaches the file's head: `Version`, `PID`, `Runtime
location` and `Test module` paths, and `Command line arguments` (MEASURED in the red diag file, lines 1-10). With
`--xunit-diagnostics on` the files also carry text cells send by `TestContext.Current.SendDiagnosticMessage`
(`git grep`: 10 call sites in `tests/Datasec.Suite.Contracts.Tests`; `TolerantReadingTests.cs:554` sends a scanned
source line; MEASURED in c2's files: `GENERATED: 85 files`, `K6b: ...`), and `[SKIP]` WARNING lines. Theory display
names carry argument values. All repository-derived; the workflow holds no secret (`contents: read`, 0 `${{` in the
31 added lines). The kit's "the cells' synthetic values only" is incomplete. Named in pr-body.md.

**m2 (minor, process, ask 5): the seat amended check 7 instead of stopping.** The kit's NEVER RUN clause says a FAIL
traceable to the kit's own wording is `STOPPED: NEEDS TUESDAY`; check 7 as worded (the kept grep line 0 times in
windows) would FAIL on the source (head line 108). The seat's reading IS the source's (the windows step keeps its
grep line; D5, Q1 a), it kept check 7's purpose (the three NEW texts once in linux, 0 in windows; the kept line once
in linux and at its BASE count in windows), and check 3 already holds the windows job byte-equal. The drafting
defect is the kit's. Check 7's control is a presence count in windows, not a plant that makes ok7 fail (weak; check
3's control covers the case).

**m3 (minor, L8 confirmed on a stand-in).** A child that leaves `timeout`'s process group and holds the pipe keeps
the step silent until it exits: bound 3 s, step ended 15.3 s, report after (`probe-l8.txt`). The kit names L8; the
hosted shape is UNMEASURED.

**n1:** an unreadable diag file (unreachable in practice: the platform writes its own files): on bash 3.2 the
arithmetic error aborts the counting loop without `-e` (green stays green, counts short); on a red run `awk | sort`
fails under pipefail, so the step exits 2 before the `NOT FINISHED:` tails (still red). bash 5.2 UNMEASURED.
**n2:** on the bound path with 0 files no `STILL RUNNING OR SLOW: none reported` line prints (only when files > 0);
the kit's BLUF implies one. Cosmetic.
**n3:** every test project must accept `--long-running` / `--xunit-diagnostics`; a non-xunit project would fail the
step loudly (DERIVED, UNMEASURED).
**n4:** no CodeQL analysis has read the changed workflow yet (the branch push run had none): the PR's `Analyze
(actions)` is the first; landing.txt makes any new alert a STOP.
**n5:** my probes ran macOS bash 3.2 and BSD `/usr/bin/timeout` (its man page: 124 on the bound; KILL "reported as
137"), not GNU; the container red run (Ubuntu, GNU timeout 9.4) and the hosted green run cover the real shells.

## The asks

**Ask 1: yes.** `git diff --name-status cac36555 ae74ed19`: 2 M. `git show ae74ed19:<f> | shasum -a 256`: ci.yml
`86efade3...2ff4`, test file `7768060e...bcce` = AFTER; at cac36555 both = BEFORE. Tree `eef33439...` = S2.

**Ask 2: no branch turns a green test run red, none lets a red one pass.** Read line by line: `set +e` covers only the
pipeline and `rc=${PIPESTATUS[0]}` (timeout's rc; tee's ignored); `set -e` again before any count; the glob without a
match is skipped by `[ -f ]`; `grep -q` sits in `if` conditions; `awk ... END { print n + 0 }` always prints a
number; no `set -u`; every exit of the bound path is `exit 1` or a non-zero failure. Run (cut step sha256 `c2060cb6`,
= the kit's) under `/bin/bash --noprofile --norc -e -o pipefail` on 21 stand-ins (`probe.txt`): green 3 files, 0
files (no folder), empty folder, a slow cell, a space in a name, a directory named `.diag`, non-text bytes: rc 0
each; rc 0 with no total or `total: 0`: rc 1 (today's); rc 1, 2, 255, 143: that rc; the test command itself exiting
124: rc 1; hang past bound 3: rc 1, the cell named, the file's tail; TERM ignored: rc 137 -> rc 1; hang with 0
files: rc 1; a total printed before the hang: rc 1.

**Ask 3: 480 s fits.** 60 green linux jobs in the last 100 completed runs (`durations.txt`): test step 69-149 s,
pre-test 106 s max, job 271 s max; only non-green: the fc6910ab hang (cancelled, test step 837 s). Branch run 112 s.
106 + 480 + 30 + the report is about 620 s < 900. Report contents: m1.

**Ask 4: yes.** The file's own `workflow_sha256` over the head's ci.yml = `471607d4...4590` = the constant; at
cac36555 `d8a8e812...` = the old constant; `job_sha256` secret-scan `b465fd86...` and rules `41d8ac89...` at both
= their constants. Control: `bound=481` -> not equal.

**Ask 5:** see m2: the reading is the source's, and the purpose was checked.

**Ask 6: landing texts written** for ONE squash onto 0fd92a55 (MAIN MOVES met): compare cac36555...0fd92a55 = 5
deploy/azure files, nothing under .github, build, global.json, Directory.*.props; `HOSTED 0fd92a55...: PASS` at
3530 / 903 / 32 / 33 rc 0 (control 3531 FAIL 4); merge tree `c43dbee7...` (rc 0, 903 files, .github and build
subtrees = ae74ed19's, deploy = main's); PR numbers 3530 / 903 / 32 / 33 plus proof2324.py PASS on the PR's linux
log (the gate's control: proof2324.py on 0fd92a55's logs FAIL 2; on the branch logs PASS). Branch rules: required
checks empty, strict false (behind 1 is mergeable); code_scanning rule present. words.py over subject (#95), body,
title, PR body less attribution: `WORDS: clean (4 files)` (control 13 of 13; a first PR body draft hit `x64` as a
seat id and was changed to `amd64`); B2nnn / X1nn / s3nn / dotted quad 0 (controls 1 each); host-like 1 (the
attribution line); `squash_scan.py` (clone at ae74ed19) with #95: control rc 1 found 2, message rc 0 found 0,
`SQUASH-SCAN: clean`.

## Not run

dotnet, docker, any container; bash 5.2 or GNU timeout locally; CodeQL; any re-run.
