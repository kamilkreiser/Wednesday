STARTABLE: YES (kit `2026-11-30_B2286_SEAT-X134_oxpd2-test-bounds.md`, after Tuesday's stamp: S2 BASE `338f49e8` and the form of `main`, S3 panes (no N7, no lane on `.github/**` or `build/**`), S4 the answer to STOP-CLASS Q2 in words, S8 `heavy.py` placed into `fleet/state/s344/d2286/seat-tools/`.)

# B2286 DRAFTER REPORT: the BOUNDS kit (seat X134), Datasec / OXPd_2

Drafter: Opus (claude-opus-5-5), in session, read-only toward the project, for Tuesday s344. First `date` `Mon 30 Nov 2026 06:23:17 AEDT`; last `date` before the outputs: `Mon 30 Nov 2026 06:54:33 AEDT`. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s344/d2286/`.

## BLUF
- The kit freezes the change in a drafter's edit tool (`<d>/seat-tools/apply2286.py`, stages `tests` 4, `code` 3, `ci` 7 replacements over 6 files), kit B2280 r2's form, with a measured prototype on a clone of `338f49e8`. The seat writes no code: it applies, builds, runs the red first, runs three frozen mutants (`mutants_x134.json`), the chain, commits once on `b2286/x134-test-bounds` cut FROM `338f49e8` (history: `main` `ca735b72`, round 1 `cb5c60e8`, round 2 `338f49e8`, this commit), pushes by sha, reads the hosted run.
- **The bound:** new `RawBound.RunAsync` in `HostRig.cs` (30 s, a token linked to the caller's, a `WhenAny` with a delay on the same token so a step that ignores the token cannot hold the call; a call still running at the bound is `TimeoutException("<helper> had no answer within 30 s in cell <display name>")`). `RawHttp.SendAsync` and `HostRig.RawPostAsync` (through a new address seam `RawPostToAsync`) both route through it; their landed bodies are unchanged under a new private name. No retry, no skip, no test-framework time-out. Landed cells: lines added only (0 removed in either cell file).
- **Red first that can fail (MEASURED):** a planted `SilentServer` (accepts, never answers; `tls: false` holds the handshake, `tls: true` completes it, reads the request, writes nothing). At `338f49e8` plus stage `tests`, the Server executable whole under the runner's `TIMEOUT=180` ended `rc 124 (181s, ...)`, no `Total:` line, and its `-longRunning 20` report named exactly S24 and H19 (14 lines, no other cell); no process left (`pgrep` rc 1). After stage `code`: `Total: 114, Errors: 0, Failed: 0` (66.211 s; BASE `Total: 112`, 43.535 s).
- **Mutants (MEASURED, final rows):** `MUTANTS: 3 of 3 MATCH, 3 of 3 undone equal` (`<d>/lane/logs/mutants2-run.out`: mLateAwaited Failed 2 H19 S24; mNoCellName Failed 2 H19 S24; mWrongHelper Failed 1 H19; `--list` `LIST: 3 mutants, 1 suites, 64 cells`). A first row (`mCancelNotLate`) read DIFFER (no red) and was replaced: it showed which branch of `RunAsync` fires at the bound on this machine (D-note below).
- **CI:** `timeout-minutes` linux 15, windows 25, secret-scan 5, rules 5 from the measured durations below; the three reviewed fingerprints of `build/tests/test_pipeline_controls.py` set in the same commit (that file's own rule, lines 8 to 11), computed by the file's own functions; `Ran 117 tests` `OK`; `RULES: clean (889 files)`; the new workflow with the OLD fingerprints is red (control).
- **Predicted hosted:** `--total 3474 --rules 889 --guard-linux 32 --guard-windows 33`; linux `succeeded: 3470`, windows `succeeded: 3453` (BASE 3472 RELAYED from gate B2284 + 2 cells).

## The measured CI job durations (commission item 2; `gh api -X GET repos/datasecau/OXPd_2/actions/runs/<id>/jobs`, read 06:26 AEDT, saved `<d>/gh/jobs-<id>.json`, computed by `<d>/durations.py` into `<d>/durations.txt`)
Runs: the last five `ci` push runs on `main` with conclusion `success` (`actions/runs?branch=main&event=push&status=success`, first five rows of the `ci` workflow): 46272547452 (`ca735b72`), 46270958426 (`21bf8ff8`), 46260926081 (`07afc5fc`), 46255634200 (`db0892d4`), 46252179813 (`fb0c1b00`).
| Job | durations (s) | min | max | mean | test step (s) | limit set |
|---|---|---|---|---|---|---|
| linux | 214, 194, 244, 242, 213 | 194 | 244 | 221 | 109, 96, 123, 121, 110 | 15 min |
| windows | 375, 221, 358, 230, 312 | 221 | 375 | 299 | 175, 111, 179, 119, 168 | 25 min |
| secret-scan | 29, 40, 39, 33, 32 | 29 | 40 | 35 | n/a | 5 min |
| rules | 5, 8, 8, 9, 9 | 5 | 9 | 8 | n/a | 5 min |
Rule (DERIVED): 3 x (max + 30 s for the two new cells on the test jobs), rounded up to 5 minutes, at least 5: linux 3 x 274 = 822 s -> 15; windows 3 x 405 = 1215 s -> 25; secret-scan 3 x 40 = 120 s -> 5; rules -> 5.

## Facts re-measured (instrument; control)
- Origin (`gh api -X GET`, 06:26:39): `main` `ca735b72b52112065bf39007f09b6273991de23e`; open pull requests 1 (89, `b2280/x131-n1-round2`, head `338f49e8d18a92d421480a3c52edc824fa0750db`, `open`, `merged false`, `mergeable_state blocked`); `matching-refs/heads/b2286` 0 (control `heads/b22` listed rows, `b2280/x131-n1-round2 338f49e8` among them); `338f49e8`'s parent `cb5c60e8`.
- Scratch clone `<d>/clone` from diagnosis B2285's clone: HEAD `338f49e8...`, tree `6e4f5e93c333360b5e128fe55f950a62e3d83944`, 889 files, 0 porcelain lines before the edits.
- BASE: `ci.yml` `timeout-minutes` 0 lines (`git grep -c -i` rc 1; control `runs-on` 4 lines at 26, 56, 84, 200); `FLOOR=117` at line 211; the three fingerprints at `test_pipeline_controls.py` 26, 27, 29 equal the BASE workflow's own `job_sha256` / `workflow_sha256` (True 3 of 3).
- Raw helper callers at BASE (`git grep -n -E 'RawHttp\.SendAsync|RawPostAsync\('`): 24 lines (definition `HostRig.cs:163`; `SignInCellTests.cs:80`, `:389`; 21 lines of `HostCellTests.cs` `:294` to `:374`).
- Cell counts (program, indented): `SignInCellTests.cs` `[Fact` 14 -> 15, `[Theory` 9, `[InlineData` 37; `HostCellTests.cs` `[Fact` 18 -> 19; column-1 0. Diff of the six files: +233 -9.
- Words: `words.py --control` `CONTROL FIRED: 13 of 13`; over all 233 added lines `review 3` (the three landed constant names `REVIEWED_*` in the fingerprint lines, every hit one of them); over the other 230 added lines and the 252-byte message `WORDS: clean (2 files)`. The kit tells the seat to scan without the three fingerprint lines and to judge those by check 8.
- `repo_rules.py` (no `--source-documents`) on `<d>/clone` after all stages: `RULES-NOTE: R5 hash half NOT RUN (no supplied-source folder here)`, `RULES: clean (889 files)`, rc 0. `unittest discover -s build/tests`: `Ran 117 tests`, `OK`.
- Fingerprint control: `<d>/fpctl` (new `ci.yml`, BASE `test_pipeline_controls.py`) `FAILED (failures=11)`; `<d>/fpctl2` (new both) `FAILED (failures=1)`, the floor case only (the copy holds one of the four `test_*.py` files).
- Tool refusals (`<d>/applycheck2`): `code` before `tests` rc 3 (`REFUSED (1 OLD texts not once; nothing written)`); each stage run twice rc 3.
- Seat id: X134 in 1 file of the briefs of 11-29 and 11-30 (the commission) and 0 file names of the project's `Briefs/`; `.tools` holds no `x134`/`b2286` entry (underscore-aware scan, planted `a_X134_b` fired).
- Machine: `heavy-slots` = `2\n`; no slot folder at 06:26; no OXPd pane (`tmux list-panes -a`, case-blind filter, rc 1); load1 up to 18.21 at 06:41 (the runner waited under its rule).

## D-decisions (Tuesday's defaults; each a Q in the kit)
- D1 one 30 s bound per helper CALL (`HeldAnswers.Bound`'s value, `BoundedAsync`'s shape). D2 the seam `RawPostToAsync` (no behaviour change). D3 the cells compile at the base and hang there (red by a wall from outside), two shapes each, run at once. D4 `timeout-minutes` on all four jobs, fingerprints set in the same commit. D5 the message names the helper and the cell (`TestContext.Current.Test?.TestDisplayName`). D6 nothing else (no `src/` file; guard counts unchanged).
- **Note on `RunAsync`'s two branches (MEASURED):** the first rows file's `mCancelNotLate` (negating the SECOND branch's `bound.IsCancellationRequested`) read `Total 114 Failed 0 | red NONE ... DIFFER`: at the bound the wait ends on the delay while the call is still running, so the FIRST branch (`!running.IsCompleted`) is the one that fires on macOS; its mutant `mLateAwaited` (await the call instead of failing as the bound) turns S24 and H19 red with `Expected: typeof(System.TimeoutException)`, `Actual: typeof(System.OperationCanceledException)` (so every step of both helpers honoured the token on this machine). The second branch is kept as the race guard, with no cell (kit L3). The superseded rows file is kept at `<d>/superseded/mutants_x134.v1.json`; its run at `<d>/lane/logs/mutants-run.out` (`MUTANTS: 2 of 3 MATCH, 3 of 3 undone equal`).

## Q-questions for Tuesday (each with its default; STOP-CLASS marked)
- **Q1 (landing form): default A**, on top of `338f49e8`: Tuesday closes PR 89 and opens ONE PR of rounds 1, 2 and this commit (one head-pinned squash, after the code-scanning hold on alerts #4/#5 is ruled, card `datasec-oxpd-n1-codeql-bypass-alerts-1130`). B: PR 89 lands first; the kit's MAIN MOVES Form B rebases only this commit (`rebase --onto origin/main 338f49e8`). The kit supports both.
- **Q2 (STOP-CLASS): CI limits on all four jobs AND the reviewed jobs' fingerprints set in this commit. Default a.** The owning rule is the repository's own `build/tests/test_pipeline_controls.py` lines 8 to 11 ("reviewed first, then the fingerprint ... set to the new value in the same commit"; the whole-file fingerprint "after a reader has read the change"): the kit MAY write `ci.yml`, and the gate is the reader. The `.github/**` fence of earlier kits was each kit's own scope line, not a project rule. b: linux and windows only (only `REVIEWED_WORKFLOW` changes); c: helpers only.
- Q3 bound 30 s (alt 10 s). Q4 two shapes per cell, at once (alt one shape). Q5 no live per-cell report in CI in this kit (the diagnosis's Q3; UNMEASURED under the solution-wide Microsoft.Testing.Platform mode). Q6 names/window/gate: X134, `.tools/b2286-x134`, `b2286/x134-test-bounds`, READY Step 0 + 150, ONE G2 gate on Opus (`model-routing.md:109`; OXPd `CLAUDE.md:7`), round 1 of 2 of a new class.

## Chain inputs (every step's inputs exist at BASE or come from an earlier step)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, Stamp S2/S3/S4/S8 | Tuesday's stamp |
| 1 | `<src>` 8 files (exist) + `heavy.py` (Tuesday); `<repo>` local values; origin `b2280/x131-n1-round2` at `338f49e8`; its push run | drafter scratch; `<repo>`; GitHub |
| 2 | six files at BASE, `ci.yml`, `test_pipeline_controls.py` | Step 1 clone |
| 3 | `apply2286.py`; the clone restored and built | Steps 1, 2 |
| 4 | green tree; `mutants_c3.py`, `mutants_x134.json` | Steps 1, 3 |
| 5 | tree with mutants undone; `run_step.py` | Steps 1, 4 |
| 6 | staged tree; `words.py`; seat's check script; `commit-message.txt` | Steps 1, 5, 6 |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Step 7a; MAIN MOVES; Step 1 |

## UNMEASURED
- S24 and H19 on Linux x64 and Windows (the PKCS#12 load of the planted certificate, the cancel of a TLS handshake and of a read there): only the hosted run measures them (kit L5). The prototype ran macOS arm64 only.
- The whole solution with the change (the drafter did not run it; PREDICTED `total: 3474` locally when BASE's is 3472).
- The publish legs and the release guard on the change (PREDICTED 32 / 33: no `src/` or project change, DERIVED).
- CodeQL on the new test code (not runnable here, kit B2280 FACTS 5).
- How GitHub ends a job at `timeout-minutes`, and its default limit.
- Whether either helper is what hung on PR 89 (the diagnosis's own UNMEASURED); the kit names, it does not fix.

## Stop-severity checks of the kit run on the prototype (DRAFTER_RULES 2026-11-20)
- Red first (no `Total:`, exactly S24 and H19 named): RUN, PASS (control: the green run after `code` has a `Total:` line and names only S24 at 25 s).
- AFTER hashes 6 of 6: RUN on `<d>/applycheck2` and on `<d>/clone` after the mutants: `cmp` equal 6 of 6.
- Fingerprint check 8: RUN (the file's own functions; control: BASE workflow gives BASE values, True 3 of 3).
- The seat's Step-6 check script (checks 1 to 7, 9 to 11): NEVER RUN (the seat writes it; a FAIL traced to the kit's wording is `STOPPED: NEEDS TUESDAY`).
- `stamp_check.py`: `166 claims, 166 measured, 0 not measured`, rc 0 (103 found in the evidence corpus by `grep -c -F`; 63 marked NOT A MATCHED OUTPUT: commands, paths, `<...>` forms the seat fills).

## Outside-the-fences disclosure
- Writes: only the three output files in `tuesday/briefs/` and scratch under `<d>`. Inside `<d>`: a scratch clone, two apply-check copies, two fingerprint-control copies, the lane folder of the runner (logs, `_quarantine/locks`, `dotnet-home`), the tool folder, a `superseded/` folder (the first rows file, moved, not deleted). The scratch clone's `build/tests/__pycache__` was written by a Python run there (ignored by git: 0 untracked rows).
- Heavy jobs: through runner v3 (`<d>/lane/gate/heavy.py`, sha256 `df9add82...`), slot 1, one at a time, on `<d>/clone` only: restore 1, builds 3, executable runs 3 (BASE, red first under a 180 s wall, green), two mutant runs (6 builds, 6 runs). No OXPd slot folder held at 06:53 (`ls -d .tools/wave1-heavy.lock.d*` matched nothing); no process of the drafter left (the one `Datasec.Suite` process `pgrep` showed belongs to another gate under `/private/tmp/b1839-gate`, not touched).
- Reads: the project checkout's `CLAUDE.md`, the project `Briefs/` file NAMES (no contents), the `.tools` folder NAMES; no `4_Credentials/` content (its `.gh-config` path passed as `GH_CONFIG_DIR` only); no `Source_Documents/`; no sibling project. `gh api -X GET` only (pull requests, refs, two commits, one runs list, five job lists). No az, no docker, no ssh, no mail, no card, no PR verb, nothing deleted. One persisted tool output of the drafter's own `ls` landed under the harness's results folder (not read).
