# VERDICT B2895 on X389 (kit B2867D), head 10692685a53ef8c1551f69ded300f72bf7e350ab

## FOUND
- F1 (Info, not blocking): commit message ends with a `Co-Authored-By: Claude Opus 5.5` trailer. Item 6 asks for no names in repository text; the trailer is the workspace attribution convention, not a person or seat id. Instrument: `git log -1 --format=%B`.
- F2 (Info): STATUS "R12 red: 0 (grep of the four job logs)" is true, but `gh run view --allow-escape-sequences` is an unknown flag here; the flag works on `gh api`. Tooling note only.
- F3 (Info, theoretical): `_stopping.Dispose()` (PrintStub.cs, DisposeAsync, after StopAsync) cannot race a handler in practice. The token is cancelled first, so any later Task.Delay sees a cancelled token and returns at once, and StopAsync drains in-flight handlers before the dispose. Only a StopAsync timeout could leave a handler running, and the cancelled token still short-circuits it.
- No Blocker, no Major, no Minor.

## TESTED
- (1) Diff GET and local `git diff 326ff883..10692685`: 1 file, +19 -6, ahead 1, behind 0. Each hunk is Rule 2 a-f: field, constructor parameter and assignment, doc line, `var stopping`, `app.Run` call, `return new`, `Answer` parameter, 9-line try/catch, CancelAsync before StopAsync, `_stopping.Dispose()`. The 19 added lines count out as 1+1+1+1+1+1+1+1+9+1+1. Nothing else changed.
- (2) Order is CancelAsync, StopAsync, DisposeAsync, `_recorded.Dispose`, `_stopping.Dispose`. The token is passed to Task.Delay. The catch wraps only that delay and returns without recording. A cancelled handler records nothing, but cancellation happens only in DisposeAsync. R12 (PrintTests.cs:194-201) waits for its record via SeenAfterAsync before its `await using` ends. It is the only cell using `plantedRecordDelay` (grep of PrintTests.cs). The other SeenAfterAsync use (line 131) has no delay, so the guard is skipped and nothing changes for it.
- (3) STATUS timings, quiet re-time at load1 3.28 / 3.26: R98 9 ms and R99 2020 ms before; R98 11 ms and R99 1 ms after. The first timing at load1 5.6 was not accepted, per the kit. The method is sound: the scratch cells end in Assert.Fail with the figure, PT was restored with `cmp`, and the figures match the predicted shape (12 s delay minus the 10 s command bound is about 2 s). In the commit, grep for `R9[89]_`, `SCRATCH R9`, B-numbers and X389 in PrintStub.cs gives 0. The diff touches PrintStub.cs only.
- (4) PrintTests.cs is not in the diff, so R01-R12 are unchanged. The delay path is guarded by `plantedRecordDelay > 0`, so only R12 reaches the changed code. R07 does not use the delay.
- (5) Hosted by GET: check runs linux, windows, rules and secret-scan all success. Job logs: linux and windows `total: 5958` (twice each) and `failed: 0`; rules `RULES: clean (1173 files)`. "R12" appears 0 times in the three logs, so no R12 red.
- (6) Non-ASCII bytes added: 0. Author and committer are the configured identity (kamil.kreiser@datasec.com.au). No secrets seen in the diff.
- (7) PRIOR WORK is true: main is still 326ff883, open PRs 0, and the three earlier PrintStub branches are merged per STATUS. Not re-fetched in full, but consistent with GET.
- Kit Stamp: S1-S7 filled, internally consistent; S2 totals 5958/1173 match hosted.

## NOT TESTED
- No build or test run (forbidden).
- Local timings not reproduced.
- Skipped counts (4/21) and guard counts (48/49) were not re-read; only totals, failed, rules and R12 were checked in the logs.
- gitleaks and CodeQL not re-run; the secret-scan check run is green.

## HOW
Read-only: the kit, STATUS, `git diff` and `git grep` in the seat clone, `gh api -X GET` for compare, check-runs, refs, pulls and job logs. Log copies went to the session scratchpad. No cd, no writes elsewhere.

GATE B2895-X389: GO
