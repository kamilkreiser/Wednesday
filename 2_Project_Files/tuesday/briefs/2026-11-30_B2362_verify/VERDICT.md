GATE B2362: GO WITH FINDINGS @ 7929773 on main b09ab9e

# Gate B2362 (G2, Opus, read-only): the OXPd Server test cell bound (kit B2355, seat X151, head 79297736), landing texts for ONE squash

Commissioned by Tuesday s351. Reads 21:03:01 to 21:09:52 AEDT 2026-11-30 (`date`). gh under the OXPd GH_CONFIG_DIR, GET
only (refs, compare, commits, tarballs of b09ab9ef and 79297736, check runs, runs, jobs, 8 job logs, code-scanning
analyses and alerts, branch rules, pulls). No clone: the two tarballs, extracted under scratch `fleet/state/s351/d2362/tar/`.
No PR, comment, merge or re-run; no az, Jira, mail or board. The lane `.tools/b2355-x151` was read only. Prints under
`d2362/ev/`. No `3_Access_Keys/` or `4_Credentials/` content read (the gh config dir used as an environment value only).

## Inputs, as read
The commission (14 lines by wc -l); kit B2355 whole (136 lines, with its stamp); X151's STATUS whole (139 lines by wc -l; DEVIATIONS
first); the lane's `logs/` and `runs/`; gate B2357's folder (the model). Origin at 21:03:34 (`ev/origin_reads.txt`):
private true; main `b09ab9ef`; `b2355` refs 1 (`79297736`); open pull requests 0; newest number 96; head ONE parent
b09ab9ef, tree e14371fb; author and committer email the datasec.com.au address (not a person's name in the message).

## Ask 1: the seat's DEVIATIONS, judged

1. **AFTER pin of `CellBoundTests.cs`: the seat is right; kit-text fault only.** `b41a31e0ef61` occurs in 0 files of
   the drafter's `ev/`, and in the kit (1) and `.pre-stamp` (1) only, not in `.measured` (0). It is the sha256 of the
   drafter's EARLIER draft, still in `d2355/_quarantine/ptree_v1`, `ptree_v2` and `rtree_v1` (30 lines; `diff` to the
   current: line 27 `Assert.Empty(...)` became the two-line `unbounded` list + `Assert.True(... "of" ... "cells without
   the cell bound")`, the form whose message every run prints). Every live drafter tree (`xtree ytree ztree rtree
   ptree`) holds `515758429396` (31 lines, = the kit's own numstat 31/0), and `ev/apply.txt` prints it. **The landed
   file is exactly the tool's output:** the gate ran the frozen `apply2355.py` (sha256 2ae24806 = S8) on main's tarball:
   dry run `DRY-RUN OK (7 files would be written)` rc 0, run `APPLY B2355: OK (7 files)` rc 0, AFTER lines identical
   to `ev/apply.txt`; `diff -r -q` of that whole tree against the head tarball: rc 0 (no difference, 905 files).
2. **S8 heavy-runner command: every container went through heavy.py v3, the lock was held and released cleanly; the
   kit text is at fault.** `gate/heavy.py` sha256 df9add82 (= S8). heavy.py line 56 refuses a program that is not
   dotnet, codeql or an absolute path (S8 writes `bash`), and line 399 sets HOME to the lane's dotnet-home, so
   `/bin/bash` and `DOCKER_HOST=` as the runner's K=V were needed, as the seat says. Records: `logs/gate.log` 10 lines,
   5 `lock taken after 0 waits (slot 1)`, one per tag (r0-redbase, r1-after, r2-plant, m1, r5-whole); 5 `owner.txt`
   in `_quarantine/locks/`, each `X151 | ... /bin/bash .../gate/ctr2355.sh ... | slot 1` (released by MOVE); 5
   `*.runner.txt` each `rc 0 ... lock waits 0` and `heavy rc 0`. **No lock folder now:** `find .tools -maxdepth 1 -name
   'wave1*' | wc -l` 0 (and `ls -d '.tools/wave1*'`: no matches, rc 1). `docker ps` names 0 `x151` containers now.
   Deviations 3 to 7 (X148's clone.py, a branch-head waiter since `pr_checks_wait.sh` needs a PR, the usual
   Co-Authored-By trailer, no runner timeouts, `git add -N`): accepted; none touches the change.

## Ask 2: the change, adversarially (`ev/attrcheck.txt`, `ev/change.txt`, `ev/sigcheck.txt`)
- compare main...79297736: ahead 1, behind 0, 7 files, numstat 10/10, 31/0, 11/11, 4/0, 19/19, 9/0, 24/24, all under
  `tests/Datasec.Suite.Server.Tests/`; `diff -r -q` base vs head tarball: exactly those 7 entries. No product code,
  workflow, build file or other test project (ci.yml `cmp` to main's rc 0).
- `attrcheck.py` (line-by-line over the four cell files, same line counts before and after): changed lines 10, 11, 19,
  24 = **64**, every one `    [Fact]` -> `    [Fact(Timeout = HostRig.CellTimeoutMilliseconds)]` or the `Theory` form
  (Fact 46, Theory 18), **bad 0**, bare `[Fact]`/`[Theory]` after 0; attribute lines in the head project 65, bound 65,
  other 0. Control (one line planted `Timeout = 5`): `other 19`, rc 1.
- Constant: `internal const int CellTimeoutMilliseconds = 120_000;` (HostRig.cs:73); `120_000`/`120000` in the project
  1 line (that one); 68 `.cs` lines name it (65 attributes, the definition, CellBoundTests lines 7 and 27). No other bound.
- B01 (CellBoundTests.cs:16 to 28): all binding flags + DeclaredOnly over `Assembly.GetTypes()`,
  `GetCustomAttribute<FactAttribute>(inherit: true)`, so `Theory` and any FactAttribute subclass count; control: finds
  itself and more than 1 cell. Measured: r0 named **64 distinct** cells, all `Timeout=0` (24 SignIn, 19 Host, 11
  Composition, 10 AgentRoute), the theories S12 and S22 among them.
- `NoWarn`: one line in the repository, csproj:8, `$(NoWarn);xUnit1069` only; `xUnit1069` appears only there and in
  its comment.

## Ask 3: the proof (lane `runs/`, hosted logs by the gate)
| Claim | Log line (read by the gate) |
|---|---|
| r0 red on BASE | `B01 ... [FAIL]`, `64 of 65 cells without the cell bound`, `Total: 1, Errors: 0, Failed: 1`, `RUN rc 1` |
| r1 green | `Total: 1, Errors: 0, Failed: 0`, `RUN rc 0` |
| r2 plant | P01 and P02 `[FAIL]` at 09:52:47.656/.658 (Starting 09:50:47.590), each `Test execution timed out after 120000 milliseconds`; `Total: 4, Errors: 0, Failed: 2 ... Time: 120.066s`; `RUN rc 1 after 120 s` |
| m1 | `1 of 65 cells without the cell bound: HostCellTests.H01_... Timeout=0`, `RUN rc 1` |
| r5 whole | `Total: 115, Errors: 0, Failed: 0 ... Time: 37.170s`, `0 Warning(s)`, `0 Error(s)`, `RUN rc 0 after 37 s`, PROCS LEFT empty |
| hosted linux 141766849276 (69561 bytes) | `total: 3531` x2, `succeeded: 3527`, `skipped: 4`, `failed: 0`, `TEST-STEP: dotnet test rc 0, bound 480 s; ... long-running reports 0`, Server.Tests `passed (42s 450ms)` |
| hosted windows 141766849507 (65911 bytes) | `total: 3531` x2, `succeeded: 3510`, `skipped: 21`, `failed: 0`, Server.Tests `passed (52s 137ms)` |
| main b09ab9ef push run 46391679790 | linux and windows `total: 3530` x2, skipped 4 / 21, `failed: 0`; rules `RULES: clean (904 files)`, `Ran 121 tests` |
| rules 141766848900 (38632 bytes) | `RULES: clean (905 files)`, `Ran 121 tests in 4.697s`, `UNIT-TEST FLOOR: ran 121, floor 121` |
| local checks `logs/6-checks.txt` | `RULES: clean (905 files)`, `Ran 121 tests in 11.329s`, `OK`; 121 `ok` lines in `6-unittest.log` |

`timed out after 120000`, `[FAIL]`, `failed Datasec.`, NU1004, `##[error]` 0 in all four hosted logs (the 3 linux
`still running or slow` hits are the runner's echo of the step script, lines 321 to 323). hosted3.py on 79297736
(`--total 3531 --rules 905 ...`): `PASS` rc 0; control `--total 3530`: `FAIL 4` rc 1; proof2324.py `PASS`. The lane's
seven files equal the head tarball's (`cmp` 7 of 7) and the plant in `plantafter` equals `gate/PlantedHangTests.cs`.

## Findings
No blocker, no major.
- **F1 (minor, kit text):** the AFTER pin of Ask 1.1 (the drafter's superseded draft). The seat was right to follow the source.
- **F2 (minor, kit text):** S8's heavy command form (Ask 1.2); and `pr_checks_wait.sh` cannot serve a lane that opens
  no PR (seat deviation 4). Both are Tuesday's to correct in later kits.
- **F3 (minor, untested shape):** three cells are synchronous `void` (HostCellTests H06 line 114, H10 line 205, H12
  line 255) and carry the bound; every plant was async, so whether xunit ends a SYNCHRONOUS cell at its Timeout is
  UNMEASURED. They pass under it (r5 Failed 0; hosted failed 0) and start no rig. Named in pr-body.md's limits.
- **n1 (STATUS figures the logs do not hold):** r2 "P03 and B01 pass" is not printed by any log (DERIVED from
  `Total: 4 ... Failed: 2` with P01, P02 the two FAIL lines); "no `x151-*` container after (`docker ps` 0)" is in no lane
  log (`docker ps` 0 hits in `logs/` and `runs/`; control `docker rc` 5); the gate's own `docker ps` now: 0.
- **n2 (wording):** HostRig.cs's summary says the bound sits "above the longest bounded path a cell can take (a start,
  a raw call and a stop: 60 s, 30 s and 60 s) less one step"; the reason (a failed start throws before any stop, so
  at most 90 s) lives only in the kit's D2. Not a defect.
- **n3 (landing):** no CodeQL has run on this head (a branch push starts none: 0 analyses on the branch ref); this is
  the first C# change since PR 93 to reach a PR; landing step 2 reads the csharp analysis.

## Ask 4: the landing texts (this folder)
`landing.txt` (re-read main first; open the PR, expected #97, with pr-title.txt and pr-body.md; merge-tree check
e14371fb; `pr_checks_wait.sh ... --min-checks 8`; the 120 s timeout as a STOP signal; ci.yml at the head with line
numbers, 0 deploy lines; code scanning, any open alert a STOP; `gh pr merge N --squash --match-head-commit
792977360960e0f496c2179923a6ee333ccadc01`; main's push run by hosted3.py at `--total 3531 --rules 905`).
`pr-title.txt` (104 bytes), `pr-body.md` (66 lines; says it bounds the hang's shape and does not fix its cause; its
workflow and deploy sentences read at the head: ci.yml 252 lines, triggers 3 to 9, contents read 11 to 12, jobs 24,
85, 114, 231). `squash-subject.txt` (110 bytes, `(#97)`), `squash-body.txt` (1604 bytes, 29 lines, max 70 columns).
`FOR-RECORDS.md` (items 137/164 evidence, the four hangs, no new item).
Scans: `build/squash_scan.py` from the head tree: `SQUASH-SCAN: clean` rc 0 (control rc 1, found 2). words.py over
subject, body, pr-body, title: every class 0 but 4 non-ASCII bytes in pr-body.md = the attribution emoji
(`f0 9f a4 96`); control `CONTROL FIRED: 13 of 13`. scan.py: name 0, card 0 in all four (body email 1 = the noreply;
controls name 1, card 2).
