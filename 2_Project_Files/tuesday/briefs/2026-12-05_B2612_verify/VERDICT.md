# VERDICT B2612: G1 gate of X257 (OXPd release checks, lanes X255 + X257, PR 178; kits B2605C and B2610), round 2 of 2, THE LAST

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 04:35:25 AEDT, last GET 04:46:11 AEDT, written 04:48 AEDT 2026-12-05.
Head `39eae5220c8a017a35db7d064eb08fec5cbc0d84` on `b2605c/x255-release-checks-binding-and-zlib-pins` (PR 178 open, `mergeable` true,
`mergeable_state` `unstable` at 04:42:15, 2 commits); its one parent is FIRST `d09dc8465f83b3cb94a05b236d16c0f87cb1cf27` (GET `commits/39eae522`).
`commits/main` = `1bc553cb181ce8e73836e8a4ba8f791477f2596b` (moved twice since BASE; `compare e5faf6b5...1bc553cb`: 15 files, 0 under
`build/` or `.github/`, 0 under any `Datasec.Suite.Server` path). GH_CONFIG_DIR confirmed by `ls -d` only. Tarballs of head, FIRST and BASE
`e5faf6b545c7094df66a2e5995013003da4c9124` unpacked under `fleet/state/s395/d2612/{head,first,base}`. `diff -rq first head`: exactly the two
`build/tests/` files; `diff -rq base head`: exactly the three files of the PR. sha256 at head: `test_oxpd1_edition.py` `fd8d0b3c...9d87`,
`test_release_followups.py` `7e852452...ffde` (both = the kit's PREDICTED); `ci.yml` `2037b37c...5ca6` and `release_guard.py` `a0cf1db2...0754`
(= FIRST; `release_guard.py` = BASE too). My whole unittest (`python3 -I -B -m unittest discover`, Python 3.14.10): head `Ran 159`, `OK`;
FIRST `Ran 159`, `OK`; BASE `Ran 154`, `OK`.

## Answers

1. **No: in every position I tried, a job key leaves the job out of the plain set.** MEASURED (`d2612/tools/probe.py`, `probe.out`), each
   key planted after the linux edition guard (the job's last step): continue-on-error, if:, env:, container, strategy/matrix, services,
   permissions, environment, outputs, concurrency, needs, uses, a second runs-on, an explicit key `? continue-on-error`, a merge key
   `<<: {...}`. Each one gives FIRST plain with linux and no finding; head plain without linux, packaging `[('linux', 7)]`, uploads
   `[('linux', 9)]`. A key between two steps (among the steps) and a key before `steps:` give the same result. The source (`:149`-`:155`):
   after a job's `    steps:` line, every line must start with six spaces (`JOB_STEP_INDENT`). A YAML job key sits at the job mapping's
   indent, which `    steps:` fixes at 4, so no job key passes. A 6-space non-dash line after a step is a YAML parse error (Ruby
   2.6.10 Psych, MEASURED: "did not find expected '-' indicator"). **YAML oracle** (fuzz, below): of the 3854 fuzzed workflows that
   Psych parses and where the head's plain set is non-empty, every plain job's parsed keys are a subset of {name, runs-on,
   timeout-minutes, defaults(run.shell bash), steps}. The only 5 exceptions are a duplicated top-level `jobs:` line, which Psych reads
   last-wins (I1).
2. **No line under `jobs:` that `jobs()` would fold leaves the set non-empty.** MEASURED, head; each probe gives plain `[]` and
   packaging `[('linux', 7)]`: `  windows: # c`, `  "windows":`, `  'windows':`, `  windows :`, `  windows: &w`; a line of 1, 2 or 3
   spaces after the steps; a tab at column 0 (both under `jobs:` and after the linux steps); an NBSP-indented key; a flow-style job
   `  x: {}` and `  x: {a: 1}`; a job named twice; `    x: 1` before the first job key; `---` before `jobs:` and after the linux
   steps; `...`; `jobs: # c`. A line of 4 or 5 spaces, a 4-space comment and a column-0 comment after the steps take linux out.
   Quiet controls stay plain: the real file, a comment before the first job key, a 6-space comment after the steps, `  windows:`
   with trailing blanks or a tab, CRLF line endings, and the `on:` block moved after `jobs:`. Round 1's exact M2 shape (`windows: # c`
   and an image step after the windows edition guard, with and without `continue-on-error`) gives FIRST `[]` and head
   `[('linux', 7), ('linux', 19)]` (`m2_exact.out`). **The scoping is still incomplete outside `jobs:` (Minor m1 below).** `jobs()`
   still reads every `JOB_KEY` line of the file, so a key of `on:` (a trigger) whose name equals a job's name merges its list lines
   into that job's steps. A branch filter written `- run:python3 -I build/release_guard.py out/linux --release` is a YAML string
   (Psych: `on.push.branches[0]`) that `jobs()` reads as a release-mode guard step of a job named `push`. That job's upload and image
   build are then not findings, at BASE, FIRST and head alike (`collide.out`).
3. **Yes.** At every new branch (`:131`-`:147`, `:150`-`:155`) the set either comes back empty or the job is left out. A job the head
   calls plain has, before its `    steps:` line, the same non-blank lines that FIRST collected (both skip blank lines, both stop at
   the first exact `    steps:`), so FIRST called it plain too. MEASURED by my own fuzz (seed 2612; 20000 workflows, each 1 to 4
   random inserts from a 47-line palette of hostile shapes, deletes or duplicates over the real `ci.yml` with a bound upload in
   place): `plain(new) not subset of plain(old) 0`, `a finding of FIRST lost 0` (packaging and uploads). This agrees with the
   drafter's 6000 (RELAYED).
4. **No.** On today's `ci.yml` the plain set is `['linux', 'rules', 'secret-scan', 'windows']` and the findings are `[]`, at FIRST
   and at head alike. K06, E10 and K23 to K26 are `ok` in my verbose run at head.
5. **No, for any handler that catches RuntimeError, ValueError or OSError, or a base class of them, and lets the run end clean.**
   The asserts (`test_release_followups.py:504`-`:510`) are: code not 0 (or the run raised that kind), and no `GUARD: clean` line.
   MEASURED in my own copies (`k23_probe.out`):
   - `except Exception: pass` around `guard.walk` in `main`: red, 6 subtests.
   - `except (RuntimeError, ValueError, OSError): continue` at `:369`: red, 6 subtests.
   - A catch of everything inside `judge`'s own body: red, 3 subtests (the ZIP member ones). For a top-level file the mock replaces
     `judge`, so a catch inside its body is never reached (I2).
   - A swallow typed to subclasses (`UnicodeDecodeError`, `FileNotFoundError`, `zipfile.BadZipFile`): `Ran 159`, `OK`. This is
     the kit's named limit ("a swallow typed to another class survives"), widened to subclasses of the three planted kinds (I3).
6. **Yes, Yes, Yes.**
   - `ci.yml` and `release_guard.py` are byte-equal to FIRST (sha256 above). `ci.yml`'s only change against BASE is `:253`
     `FLOOR=154` -> `FLOOR=159`, in the `rules` job.
   - At head, `test_pipeline_controls.workflow_sha256(ci.yml) == REVIEWED_WORKFLOW` (`d5706285ec19...`) is True; `floors` is
     `[159]` and `planted_controls` is 159.
   - The indented `def test_` count per file is equal at FIRST and head (edition 12, followups 26; 159 in all). 0 new.
7. **Confirmed: the push-run red is unrelated to this PR.**
   - The push run `47386969565` windows log (`gh run view --log-failed`, `push_failed.log`) shows `total: 4909`, `failed: 1`,
     `succeeded: 4887`, `skipped: 21`. The one red is `PanelRouteCellTests.R08...(raw: "/PANEL/../health", refused: True)`, an
     `IOException` / `SocketException` "forcibly closed by the remote host" at `RawHttp.SendOnceAsync`. That is a transport reset,
     not an assertion.
   - R08 lives in `tests/Datasec.Suite.Server.Tests/PanelRouteCellTests.cs`. The PR's files are two Python files under
     `build/tests/` and `ci.yml:253` (the `rules` job). No file under `tests/Datasec.Suite.Server.Tests` or `src/` names
     `build/tests`, either test module or `ci.yml` (grep -l: none; control `PanelRouteCellTests` found).
   - FIRST's push run, on the same .NET bytes, was green (RELAYED, round 1).
   - The PR run `47386981121` windows job `145229814513` shows `failed: 0` and `GUARD: clean (49 files)`, plus the edition line
     `(47 files; edition oxpd1)`. **One nuance:** that run checked out `e80cfe5 Merge 39eae522... into 1bc553cb...` and ran
     `total: 4941`, so it is not "the same tree" (ANSWER-1 line 6). main's 15 extra paths touch no Server or Server-test file, so
     the conclusion holds (I4).
   - CodeQL is `success`, "No new alerts in code changed by this pull request". The dynamic Analyze runs for actions, csharp and
     python are all success.
8. **M1, M2 and m3 are closed.**
   - **M1:** the answer to item 1. Mutant `mTailUnread` turns 7 K25 rows red.
   - **M2:** the answer to item 2, including the quoted spellings and round 1's exact shape. Mutants `mFoldedKeyRead`,
     `mFoldAndTailUnread`, `mDuplicateJobRead`, `mColumnZeroRead` and `mCommentSkipped` each turn their rows red.
   - **m3:** K23 now plants three kinds. `mSwallowTypedWalk` (4 subtests) and `mSwallowTypedMember` (2) are red.
   - **My own re-run of the 8 new mutant rows** (`mut8.out`, a copy of head, whole suite each) gives fail counts 7/1/1/1/1/11/4/2,
     all in the expected method, each `Ran 159`, undone equal. My red-first (FIRST plus head's followups) gives
     `FAILED (failures=13)`, all K25, ERROR 0 (= the kit's PREDICTED).
   - Round 1's fix list items 1 to 5 are met. The known-limit line has gone from the PR body.

**Lane record.**
- RED FIRST `red1.out`: `FAILED (failures=13)`, 13 FAIL all K25, ERROR 0.
- Greens: `green`, `green2`, `chain_unittest` each `Ran 159`, `OK`.
- `mutants.out`: `MUTANTS: 25 of 25 MATCH, 25 of 25 undone equal`. 25 `mu-*.log` files, mtimes 04:20 to 04:24 in row order.
  `mutants_x257.json` sha256 `280804e6...` = the drafter's `mutants_b2610.json`.
- `checks.out`: `CHECKS: 11 of 11 PASS, 11 of 11 controls FIRED`.
- STATUS: the windows red is recorded per ANSWER-1, with no re-run.

**PR 178 title and body against the diff** (GET 04:42:15, rewritten by Tuesday).
- True: "build/tests and one line of the CI workflow; no product code". The file counts +1/-1, +82/-10, +139/-0 match
  `pulls/178/files` and my local diff. The closed-list sentence holds for job and workflow keys, with no job key after the steps.
  "A commented or quoted job key, a job named twice, or any other unread line leaves no job plain" holds under `jobs:`. The K23
  sentence holds. The checks paragraph holds.
- Title "under a jobs block it reads whole": true of `plain_jobs`. But the guard steps themselves come from `jobs()`, which also
  reads `on:` (m1). The commit subject is true as worded.

## CHECKS

GET `commits/39eae522.../check-runs` at 04:46:06 AEDT: 12 rows.
- PR run `47386981121` (suite 128146546516): linux, rules, secret-scan and windows all `success`.
- Push run `47386969565` (suite 128146515512): linux, rules and secret-scan `success`; **windows `failure`** (R08 transport reset,
  item 7).
- Dynamic CodeQL `47386969953`: Analyze actions, csharp and python all `success`.
- `CodeQL` (github-advanced-security): `success`.
- Combined status: pending, 0 statuses (no legacy status contexts).

**CHECKS: 11 of 12 success, 1 failure (push-run windows, PanelRouteCellTests.R08 connection reset, unrelated) at Sat 5 Dec 2026 04:46:06 AEDT.**

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | `test_oxpd1_edition.py:95`-`:110` (`jobs()`), the consumers at `:275`-`:276` and `:295`-`:296`; claim at `:119` and in the PR title | `plain_jobs` now reads only under `jobs:`, but `jobs()` still reads every `JOB_KEY` line in the file. So a trigger key of `on:` with the same name as a job (`push`, `pull_request`, `workflow_dispatch`) merges its list lines into that job's steps, ahead of the real steps. MEASURED (`tools/collide.py`, `collide.out`): with job `push` (plain, an upload of `out/linux` and an image build, no guard), the control gives uploads `[('push', 3)]` and packaging `[('push', 4)]`. With the branch filter `- run:python3 -I build/release_guard.py out/linux --release` first in `on.push.branches` (a YAML string per Psych), uploads and packaging are `[]` at BASE, FIRST and head. When the filter is the last item instead, the job's head lines join it and it is unread (fail closed, `probe.out` COLLIDE). This was present at BASE and is not made worse. It needs a job named after a trigger plus a guard-shaped branch filter. Whether GitHub accepts that filter is UNMEASURED. The REVIEWED_WORKFLOW pin catches any such edit. It widens round 1's I3, which held for the fail-closed side only. | Not a release blocker (pinned). Ticket for the records pass. The fix is one more empty-set rule in `plain_jobs`: a job under `jobs:` whose name is also a `JOB_KEY` line outside `jobs:`. Or have `jobs()` read under `jobs:` only. Add a K25 row: job `push` plus the guard-shaped branch filter, expecting 1. |
| I1 | Info | `plain_jobs` `:131`-`:135` | A second column-0 `jobs:` reopens the read; a second `env:` or `on:` ends it, while `jobs()` reads on. Psych reads duplicate keys last-wins: these were the 5 oracle exceptions and part of the 24 step-count differences. GitHub refuses a duplicate key (GENERAL KNOWLEDGE, UNMEASURED here). The other step-count differences were trigger-name collisions (m1) and a 6-space non-dash line before the first step, which turns `steps` into a mapping. GitHub refuses that shape too (GENERAL KNOWLEDGE). | Record. |
| I2 | Info | K23 `:500`-`:503` | The mock replaces `judge`, so a catch inside `judge`'s own body is exercised only for the ZIP member (MEASURED p3: 3 subtests red, not 6). | Record. |
| I3 | Info | K23 named limit | Swallows typed to subclasses of the planted kinds (`UnicodeDecodeError`, `FileNotFoundError`) or to `zipfile.BadZipFile` survive (MEASURED p4: `OK`). Same class as the kit's named limit (`KeyError`, `TypeError`). | Add the subclass wording to owed 315's named limit at the records pass. |
| I4 | Info | ANSWER-1 line 6 | "green on the other run of the same tree": the PR run tested merge `e80cfe5` (head into `1bc553cb`, `total: 4941`), not the head's own tree. The conclusion still holds: main's delta touches no Server path. | Wording only. |
| I5 | Info | Round 1 I2 to I4 | These carry over unchanged (the `-f` operand fails closed; trigger pseudo-jobs, now see m1; workflow-level `env:` admitted). | Records pass. |

Counts: Blocker 0, Major 0, Minor 1, Info 5.

No Major: every fail-open I found is present at BASE, does not get worse at this head, and is caught by the REVIEWED_WORKFLOW pin.
Round 1's Majors and Minors are closed with mutants that I ran myself.

## FOUND / TESTED / HOW

- **FOUND:** one 2-path `M` commit on FIRST, and the 3 PR paths against BASE. `ci.yml` and `release_guard.py` are byte-equal to
  FIRST; REVIEWED_WORKFLOW holds; FLOOR is 159 with 0 new `def test_`. M1, M2 and m3 are closed. The new plain set is a subset of
  FIRST's (fuzz 20000). Today's four jobs stay plain. K23 refuses every swallow of the three kinds that ends clean. One Minor:
  `jobs()`'s reading of `on:` (present at BASE). The push-run windows red is an unrelated transport reset.
- **TESTED:** the commission, B2603's Limits, round 1's verdict (whole), and kit B2610 (whole, with the Stamp). Also ANSWER-1,
  STATUS (whole), the diffs `d09dc846..39eae522` and `e5faf6b5..39eae522` (whole), head `test_oxpd1_edition.py:30`-`:330`, K22
  to K26, and `release_guard.py:241`-`:436`.
  - Lane logs: `red1`, `green*`, `chain_unittest`, `first_unittest`, `mutants.out` and the `mut/` listing, `checks.out`, and the
    mutant JSON's 8 new rows.
  - My runs: whole unittest at head, FIRST and BASE; `probe.py` (named probes, fuzz, Psych oracle); `collide.py`; `m2_exact`;
    `k23_probe.py` (4 planted guards); `mut8.py` (8 rows); red-first.
  - GETs: `pulls/178`, `pulls/178/files`, `commits/39eae522`, `commits/main`, `compare` x2, check-runs, `actions/runs?head_sha`,
    `actions/runs/47386981121/jobs`, combined status, `run view --log-failed` of `47386969565`, and the PR-run windows job log.
- **NOT TESTED:** no .NET, docker or Actions run. GitHub's own workflow schema (acceptance of duplicate keys, of a
  guard-shaped branch filter, of a job id equal to a trigger name) is GENERAL KNOWLEDGE / UNMEASURED; Psych stands in for YAML
  only. The 17 round-1 mutant rows were not re-run by me (their lines and logs were read). CodeQL beyond its check-run was not
  read.
- **HOW:** `gh api -X GET` and `gh run view` under OXPd's GH_CONFIG_DIR. Tarballs go into `fleet/state/s395/d2612/`; my tools are
  in `d2612/tools/`; `python3 -I -B` runs only over my copies; `/usr/bin/ruby -ryaml` is the oracle. Nothing was written in any
  project, no credential file was opened, nothing was deleted, and no `cd` was used.

GATE B2612-X257: GO WITH FINDINGS
