# VERDICT B2625: G1 gate of X262 (plain-jobs check, owed 325, cell K27, floor 160; kit B2620B), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 09:35:45 AEDT, last GET 09:40:38 AEDT (pull request and check-runs; job logs
read just after), written 09:44 AEDT 2026-12-05. Head `638b1acbf5d755fb9e53bee01ad31bf605a8953a` on
`b2620b/x262-plain-jobs-trigger-named-job-325` (pull request 185, open, not draft, `mergeable` true, `mergeable_state` `clean` at
09:40:38); one parent `4baca52d2e043945deb6aec6497f4882d9077dd0` = `commits/main` at 09:40:38. GH_CONFIG_DIR confirmed by `ls -d`
only (no file in it read). Tarballs of head and of `4baca52d` (by `gh api -X GET .../tarball/<sha>`) unpacked under
`fleet/state/s405/d2625/{head,base}`; `diff -rq base head` lists exactly **3 paths** (`.github/workflows/ci.yml`,
`build/tests/test_oxpd1_edition.py`, `build/tests/test_release_followups.py`), = `pulls/185/files` (3 rows, each `modified`,
1/1, 19/7, 41/2; PR additions 61, deletions 10). `diff -ru` saved as `d2625/head.diff` (148 lines) and read whole. sha256 of my
copies: head edition `c4ec39fb...`, follow-ups `bdc9d156...`, ci.yml `1c553d0a...` (each = the kit's PREDICTED); base edition
`fd8d0b3c...`, follow-ups `7e852452...`, ci.yml `2037b37c...` (each = the kit's BASE); `build/release_guard.py` `a0cf1db2...` in both.
Read whole: commission B2625; B2603's **Limits.**; kit B2620B with its Stamp (S1 to S8); STATUS; ANSWER-1; the diff; the lane's
`logs/mutants.out` and `logs/mut/*.log`; `mutants_x262.json` and `run_mut_b2581c.py` (read, copied to `d2625/tools/`, sha256
`7a7d554f...`, `691a1a68...` = THE TOOLS); BACKLOG item 325.

## Answers

1. **No upload or packaging step can be read as guarded through a line outside `jobs:` placed BEFORE `jobs:`; after `jobs:` the
   stated LIMIT holds (answer 5).** By code (`test_oxpd1_edition.py` at head): `jobs()` (`:96`-`:113`, code unchanged) gives every
   non-key line to the last `JOB_KEY` line above it, or drops it when none is above (`:107`-`:108`). `plain_jobs` now adds every
   `JOB_KEY` line read while `inside` is false to `outside` (`:141`-`:145`) and refuses when `outside & set(bodies)` (`:158`-`:159`).
   So a line outside `jobs:` that sits above `jobs:` lands either nowhere or in a `jobs()` entry whose name is in `outside`; that
   entry is judged only if it is in `plain`, which it cannot be: a job of that name refuses the whole workflow, and no job of that
   name means no body and not plain (`judged = set()`, `:293`, `:313`). Measured by `d2625/probe/probe_g1.py` (sha256 `3fa8ca70...`)
   over both copies, upload of `out/linux` planted after the image step:
   - K27 row 3 (job `push`, release filter first in `on.push.branches`): BASE `up [] pkg []` (the hole) -> head `up [push] pkg [push]`.
   - a top-level key's child: `env:` holding `  linux:` + a step-shaped release guard: BASE `up [linux]`, head plain `[]`, `up [linux] pkg [linux]`.
   - `concurrency:` child lines (step-shaped guard) which `jobs()` hands to the trigger `workflow_dispatch`, a job named `workflow_dispatch`: head plain `[]`, `up`/`pkg [workflow_dispatch]`.
   - lines before the first column-0 key: `  linux:` (and `  linux:  `) + guard -> head plain `[]`, both found; a guard line with no key above it -> dropped by `jobs()`, `up [linux]` at both.
   - `  linux:\t` as a trigger, and a block-scalar shape under `env:` holding `  linux:`: head refuses, both found.
2. **No spelling escapes `outside`.** Both readers use the one regex `JOB_KEY` (`:43`) and `outside` is filled on every line with
   `inside` false (`:141`-`:145`); a column-0 line can never match `JOB_KEY` (it needs two leading blanks) and a `#` line cannot.
   So the set of `jobs()` keys equals `outside` plus the bodies, by construction. Measured (job `push`, release filter): trigger
   written `  push: # c`, `"push":`, `'push':`, at indent 4 or 1, `push :`, `push: ~`, `on: [push]`: `jobs()` does not read it
   as a key either, the filter lines are dropped or go to another trigger, and `up [push]` at BASE and head (no hole to close).
   Trailing blanks, a trailing tab, a CR line end: `JOB_KEY` matches, collected, head refuses (`up`/`pkg [push]`; BASE `up []`).
   Case (`Push` job vs `push` trigger): separate `jobs()` keys, `up [Push]` at both. Each quoted, flow, tab and CR shape is also
   refused by R6 in CI (`repo_rules.py:36`-`:48`). Separator bytes Python's `splitlines` splits on and YAML 1.2 does not
   (`\x1c`, `\x0c`, `\x85`, ` `) forging `  linux:` inside a trigger value: head refuses (BASE open); see I2 for such bytes inside `jobs:`.
3. **The empty set never passes where the old code found a finding.** From the code: the diff in `plain_jobs` is (a) the old
   `if not inside or not line.strip(): continue` split into two branches that each still `continue` (the outside branch only
   adds to a set), and (b) one `return set()` before `plain = set()`. So `plain_head` is `plain_base` or `set()`; `jobs()` is
   byte-unchanged in code; in both consumers `judged` is then the same set or `set()` per job (`:293`, `:313`), and the finding test
   `folders is None or not set(folders) <= judged` (`:294`, `:314`) can only gain findings as `judged` shrinks. Measured over 43
   shapes at BASE vs head: **non-monotone 0** (every head finding list is a superset of BASE's; every head `plain` is BASE's or
   empty). One fixture each way: the real workflow with an unguarded upload: `up [linux]` at BASE and head; K27 row 3: BASE `[]`,
   head `[push]`. Red first reproduced on my copy (BASE tree + head's follow-ups file): `Ran 160`, `FAILED (failures=8)`: K27 7
   (6 subtests, rows 2 to 7, and the `:641` pin), the floor cell 1 (`d2625/probe/unit_redfirst.out`).
4. **Yes.** `cmp` base/head `build/release_guard.py`: equal (`a0cf1db2...`); `test_pipeline_controls.py` equal too. Imported from
   each copy: head `workflow_sha256 == REVIEWED_WORKFLOW` True (`d5706285...`, unchanged constant `:29`), rules job True, scan job
   True, `floors [160]`, planted 160; BASE the same with 159. Whole suite on my copies: BASE `Ran 159`, `OK`; head `Ran 160`, `OK`.
5. **The LIMIT is stated truly, pre-existing, not widened, and its re-entries fail closed at head; it is recorded only outside the
   repository and the backlog (m1), and the PR title overstates (m2).** Reproduced at BASE and head identically:
   `env:` (or `concurrency:`) appended after `jobs:` with a release guard + upload: plain keeps all four jobs, `up []`; upload
   alone there: `up [rules]`; any-mode guard + `docker build` there: `pkg []`, build alone: `pkg [rules]`. Bound: those lines are
   appended after every real step of the last job, so they never precede a real step: a real upload placed last in `rules` with a
   guard written after `jobs:` stays a finding (`up [rules]`, both); non-step lines appended to `rules`' last real step text only
   add folders (still `up [rules]`). Re-entries at head: second `jobs:` with `rules:` again -> plain `[]` (both); second `jobs:`
   with no key -> plain `[]` (both); `on:` after `jobs:` with a trigger `rules` -> **head plain `[]`, `up [rules]`; BASE open
   (`up []`)**: D1 closes this one (but no cell pins it, m3). A second `jobs:` with a NEW job `extra` holding guard + upload: plain
   at both, `up []`; there the guard precedes the upload in the same job, so it is not the limit's shape. Not widened: answer 3.
   Where recorded: STATUS FOR RECORDS (new owed item, ANSWER-1's words), ANSWER-1, and the PR 185 body ("Known limit, not changed
   here ... Owed to its own round"). Not in BACKLOG (`/usr/bin/grep -c -i` for "after jobs"/"last job" 0, control `job reader` 4),
   not in the code's Limits text (`uploads_without_release_guard` `:281`-`:286` and `jobs()`'s new docstring `:97`-`:99` do not
   name it; "last job|after jobs" 0, control `outside jobs` 2), not in records kit B2624A (0; control `325` 3).
6. **Yes.** The four rows are as the kit says (OLD/NEW read from the json). Re-run by me with the seat's runner over my head copy
   (`d2625/mutlogs/`): `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`, every row `Ran 160`, file sha256 `c4ec39fb...` after. Reasons,
   from the logs' FAIL lines: `mNoRefuse` and `mNoCollect` 7 FAIL lines, all K27 (rows 2 to 7 by label, plus the pin): the BASE
   behaviour, as the cell names. `mDropJobOnly` 1 FAIL, K27 `:641` `plain_jobs(push) == set()` ("Items in the first set ...
   'secret-scan' 'rules' 'windows'"): only the whole-workflow pin sees it, as the kit says. `mCollectInside` 23 FAIL lines over the 15
   expected cells (every guard cell reading the real workflow, K27's `:610` among them). The runner's MATCH compares method names, not
   subtest rows (I4); the lane's own logs agree line for line.
7. **Hosted and PR checks: all green.** `commits/638b1acb.../check-runs` at 09:40:38: 12 rows, all `completed success`: push run
   `47437967338` (linux, windows, rules, secret-scan), pull_request run `47439118020` (same four), dynamic CodeQL `47439115161`
   (Analyze actions, python, csharp), `CodeQL` (github-advanced-security) success. Job logs of both runs read by
   `gh api -X GET --allow-escape-sequences .../actions/jobs/<id>/logs`, ANSI stripped, counted by `grep -o | sort | uniq -c`: linux
   `total: 4952` x2, `skipped: 4`, `failed: 0`, `GUARD: clean (48 files)` 1, `GUARD: clean (46 files; edition oxpd1)` 1; windows
   `total: 4952` x2, `skipped: 21`, `failed: 0`, `GUARD: clean (49 files)` 1, `GUARD: clean (47 files; edition oxpd1)` 1; rules
   `Ran 160 tests`, `UNIT-TEST FLOOR: ran 160, floor 160`, `RULES: clean (1122 files)`, `test_k27` 1; `GUARD: G` 0 and
   `CELL-WATCH` 0 in all eight logs. = STATUS HOSTED RUN and S2 + 0. `xcode-cloud` suite `queued`, no check-run (also on main, I5).

**PR 185 title and body against the diff.** Title: "the plain-job check judges nothing when a job shares its name with a job key
outside the jobs block, such as a trigger under on:" (true, `:158`-`:159`), "so a trigger's lines are never read as a guard"
(overstated: m2), "(cell K27, floor 160)" (true). No item is said to be closed. Body: `jobs()` still reads every key (true, code
unchanged); fails closed on a shared name (true); 3 files, K27 "8 rows and 2 pins" (8 rows and 2 end pins true; it also asserts the
four plain jobs and four anchor counts, I1); FLOOR 159 -> 160 only, `REVIEWED_WORKFLOW` unchanged (true, answer 4);
`release_guard.py` unchanged (true); the known limit (true as stated, answer 5). Commit: one parent `4baca52d`, author and committer
`kamil.kreiser@datasec.com.au` (the repo identity), message = title + the Co-Authored-By line, ASCII; added lines 61: seat/brief/
session ids 0 (control `k27` 2), 40/64-hex 0 (control `"0" * 40` 1), sleep/subprocess/socket/urllib/requests 0 (control `push` 9),
token words 2 = the job name `secret-scan` only; no line over 120 characters, 0 non-ASCII bytes.

## CHECKS

**CHECKS: 12 of 12 success at Sat 5 Dec 2026 09:40:38 AEDT** (plus the `xcode-cloud` suite queued with no check-run).

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | `<project>/BACKLOG.md`; `build/tests/test_oxpd1_edition.py:281`-`:286`, `:97`-`:99` | The stated LIMIT (answer 5: a top-level key after `jobs:` whose step-shaped lines `jobs()` reads into the last job; guard + upload there read as guarded) is real, pre-existing and not widened, but is recorded only in STATUS FOR RECORDS, ANSWER-1 and the PR body. BACKLOG has no such item (0 hits, control 4); the code's Limits texts do not name it; records kit B2624A does not carry it. The squash keeps the title, not the body. | The next OXPd records pass files the new owed item (ANSWER-1's text) before or with 325's close. No change to this head. |
| m2 | Minor | PR 185 title and commit subject: "so a trigger's lines are never read as a guard" | `d2625/probe/probe_title.py` (`0f684b53...`): `on:` moved after `jobs:`, trigger written `  push: # c`, a release filter + upload in its lines: `jobs()["rules"]` 3 -> 5 steps, plain keeps `rules`, `up []`, at BASE and head. A trigger's lines are read as a guard there (of a not-run upload only; the body's limit covers it). K27's own name ("a trigger above it") is exact. | At the squash, qualify the subject: "a trigger above the jobs block". Wording only. |
| m3 | Minor | `test_oxpd1_edition.py:141`-`:145`; K27 | The re-entry "an `on:` after `jobs:` with a trigger named like a job fails closed" (STATUS THE READING, ANSWER-1) is true at head and was OPEN at BASE (`up []`), but no cell pins it. Mutant `mBeforeJobsOnly` (collect `outside` only before the first `jobs:`) on my copy: whole suite `Ran 160`, `OK` (`d2625/probe/unit_mBeforeJobsOnly.out`); that shape reads `up []` again. | A row in the owed limit round (m1's item): `on:` after `jobs:` with a trigger `rules` -> plain `set()`. No change to this head. |
| I1 | Info | PR 185 body "8 rows and 2 pins" | K27 also asserts `plain_jobs(workflow)` = the four jobs (`:610`) and four anchor counts (`:612`-`:613`). Undercount, text only. | No action. |
| I2 | Info | `jobs()` / `plain_jobs` use `str.splitlines` (`:101`, `:131`) | Separator bytes YAML 1.2 does not break on (`\x85`, ` `; also `\x1c`, `\x0c`) inside a run value INSIDE `jobs:` forge a release-guard step before an upload: `up []` at BASE and head (pre-existing, not this diff, outside `jobs:`'s complement asked here). Every such byte in a workflow is refused by R6's byte rule in the rules job (`repo_rules.py:45`-`:48`, printable ASCII and LF only). How GitHub's parser treats `\x85`/` `: UNMEASURED. | Record for the limit round; no action here. |
| I3 | Info | `test_release_followups.py:606`-`:607` | Two blank lines before K27 inside the class (0 such methods at BASE). Layout only; whether a linter runs on it: not checked. | No action. |
| I4 | Info | `run_mut_b2581c.py` | MATCH compares sets of failing method names, not subtest rows; the per-row reasons were read from the logs' FAIL lines (answer 6). | No action. |
| I5 | Info | check-suites | `xcode-cloud` suite `queued` with no check-run on head and on main `4baca52d`; not a job of `ci.yml`. | No action. |
| I6 | Info | this gate's process | My first Bash output (the kit's text) was too long and the harness saved it under `/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude/projects/.../tool-results/`; I read that saved copy once before seeing its path, then read the kit from its own path. Only the kit's text was in it; no credential file was opened. | Recorded against B2603 Limits bullet 2. |

Counts: Blocker 0, Major 0, Minor 3, Info 6.

## FOUND / TESTED / HOW

- **FOUND:** one commit, three `M` paths, each byte-equal to the kit's PREDICTED sha256; `release_guard.py` and
  `test_pipeline_controls.py` byte-equal to BASE; `REVIEWED_WORKFLOW` holds the committed file with FLOOR 160. D1 closes owed 325's
  hole (a trigger above `jobs:` named like a job) and fails closed; no spelling escapes `outside`; the findings only grow (43 shapes,
  0 non-monotone). The stated LIMIT is true, pre-existing, not widened, affects only not-run lines; one re-entry it relies on is
  closed by D1 but unpinned (m3), the limit is not yet in BACKLOG or the code (m1), and the title's "never" is too wide (m2).
  Mutants 4 of 4 MATCH on my re-run; hosted push and PR runs and CodeQL green.
- **TESTED:** whole unittest on BASE (`Ran 159`, `OK`), head (`Ran 160`, `OK`) and red first (`FAILED (failures=8)`) copies; the
  four mutants with the seat's runner on my copy; one extra mutant (`mBeforeJobsOnly`) on a second copy (`d2625/mutcopy`); the
  probes `probe_g1.py` (43 shapes) and `probe_title.py` at BASE and head; `test_pipeline_controls` constants imported from each copy;
  `pulls/185`, `pulls/185/files`, the commit, `commits/main`, check-runs, check-suites, actions runs by head_sha, and the eight job logs.
- **NOT TESTED:** no dotnet; no `repo_rules.py` run of my own (a tarball copy has no git; the hosted `RULES: clean (1122 files)` was
  read instead); the lane's `checks.out`, `words.out`, `gitleaks.out`, `red1.out` (STATUS and my own red-first and scans stand in);
  whether GitHub accepts a guard-shaped branch filter, a job id equal to a trigger, or a sequence under `env:` (UNMEASURED, as the item says).
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR; `diff -rq`/`diff -ru`, `sed -n`, `cat -n`, `/usr/bin/grep -i` with positive
  controls, `shasum -a 256`, `cmp`; `python3 -I -B` only over my copies under `fleet/state/s405/d2625/` with `TMPDIR` there. Nothing
  written in any project; the lane folder read only; nothing deleted.

GATE B2625-X262: GO WITH FINDINGS
