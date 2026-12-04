# VERDICT B2608: G1 gate of X255 (OXPd release checks: owed 296 and 315; kit B2605C), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 03:42:02 AEDT, last GET 03:49:55 AEDT, written 03:50 AEDT 2026-12-05.
Head `d09dc8465f83b3cb94a05b236d16c0f87cb1cf27` on `b2605c/x255-release-checks-binding-and-zlib-pins` (pull request 178, open,
`mergeable` true, `mergeable_state` `unstable` at 03:47:21 and 03:47:59 while the PR run's windows leg ran, `clean` at 03:49:55); one parent
`e5faf6b545c7094df66a2e5995013003da4c9124` = `commits/main` at 03:47:21; `compare main...d09dc846`: ahead 1, behind 0, 3 files.
GH_CONFIG_DIR confirmed by `ls -d` only (no file in it read). Tarballs of head and of `e5faf6b5` unpacked under
`fleet/state/s394/d2608/{head,main}`; `diff -rq main head` lists exactly the three paths; `diff -ru` (`d2608/head.diff`, 287 lines)
is the diff read whole below. sha256 at head: `test_oxpd1_edition.py` `be7cb3ef...`, `test_release_followups.py` `42d29c2e...`,
`ci.yml` `2037b37c...` (= THE DECISIONS' PREDICTED); at `e5faf6b5`: `234b3e6e...`, `d6555d55...`, `d9a2b650...` (= BASE).
My own whole unittest (`python3 -I -B -m unittest discover`, Python 3.14.10): head `Ran 159 tests`, `OK`; main `Ran 154 tests`, `OK`.

## Answers

1. **Yes: a packaging or upload step in a job with a key outside the closed list IS read as guarded when that key is written
   after the job's `steps:` block** (Major M1). `plain_jobs` (`test_oxpd1_edition.py:121`-`:139`) collects the head only from the
   job key to the line `    steps:` and then sets `head = None` (`:139`); every later line of the job is never read. YAML key
   order is free, so `    continue-on-error: true`, `    if: false`, `    env:`, `    container:` or `    strategy: matrix:` written
   after the steps are job keys that `plain_jobs` never sees. MEASURED (`d2608/tools/probe_g1.py`, `d2608/probe_head.out`), each
   planted at the end of the real linux job: plain still `['linux', 'rules', 'secret-scan', 'windows']`, packaging `[]`, uploads
   (a bound release-mode upload added) `[]`, for all five keys, both with the edition guard as the last step and after a trailing
   harmless step. Control: the same `continue-on-error: true` before `steps:` gives plain without linux, packaging `[('linux', 7)]`,
   uploads `[('linux', 11)]`. Whole suite over a copy with the key planted after the linux steps (`d2608/ptree_a.out`, `ptree_b.out`):
   `FAILED (failures=1)`, the one red `test_the_whole_workflow_is_the_reviewed_text` (the REVIEWED_WORKFLOW pin); no K-cell and no
   E-cell fires. So today the hash pin is the only check that sees it; the D2 check the lane adds does not.
   - A later job whose own key line carries a comment, or whose key is quoted (`  "windows":`, `  'windows':`), folds into the job
     before it, and its own non-plain keys are never read: `windows: # c` plus `continue-on-error: true` and an image step after the
     windows guard gives packaging `[]` (MEASURED, same probe). This is item 8 (M2), widened to the quoted spellings.
   - A workflow-level `defaults:` (any column-0 key outside WORKFLOW_KEYS, anywhere in the file, a comment after it or a quoted
     key too) empties the plain set: K25's last row, mutant `mNoWorkflowKeys`, and my `"on":` probe (plain `[]`, finding
     `('linux', 7)`). Holds.
   - Before `steps:`: every key outside JOB_HEAD, a second defaults block, defaults with any extra line, a `steps:` line with a
     trailing comment or blank (never closes the head) all fail closed by source (`:129`-`:137`); the seat's MEASURED flow-style,
     anchor, alias, merge-key and value-comment shapes (`logs/probe_head.out`) agree.
2. **Yes, it holds for every trigger spelling I tried.** `JOB_KEY` (`:41`) reads `  push:`, `  pull_request:`, `  workflow_dispatch:`
   as keys; each opens a head that never meets `    steps:`, so none enters `plain`. MEASURED at head (plain stays the four real
   jobs, packaging `[]`): the one-line `on: [push, pull_request, workflow_dispatch]`; `schedule` with `    - cron:` and
   `workflow_call` with `    inputs:`; `push: {branches: [main]}`; `workflow_dispatch: # manual` (not read as a key at all);
   `pull_request_target` with `types`; the whole `on:` block moved after `jobs:`. A quoted `"on":` empties the set (fail closed).
   No GitHub trigger has a `steps` property (GENERAL KNOWLEDGE), and even a trigger in `plain` could not make a real job's step
   guarded: judgement is per job name and a trigger's only "steps" in `jobs()` are its `      - <branch>` list lines. Side effect,
   pre-existing (same at main): a branch named `docker` is read as a packaging step of a "job" `push`, `[('push', 1)]`: fail
   closed (I3).
3. **No.** `PACKAGE_RUN` (`:54`-`:55`) tag class `[A-Za-z0-9][A-Za-z0-9._/:-]*`, anchored by `option.end() != len(text)` (`:205`).
   MEASURED over every printable ASCII byte 0x21-0x7E (`d2608/tools/probe_g1b.py`): admitted inside a tag only
   `-./0-9:A-Z_a-z`; as first byte only the 62 alphanumerics; control `x$y` not read. None of `- . / : _` is a shell
   metacharacter, a leading `-` cannot occur, and `~` is not admitted. The `-f (\S+)` operand still takes any non-blank text,
   but it is opened as a literal path (`:208`): `$(...)` or `;` there fails the read and the step is unread (I2).
4. **No.** `packaged_folders` (`:211`-`:218`) checks `DOCKERFILE_DIRECTIVE` (`:60`, `^#\s*[A-Za-z][A-Za-z0-9_-]*\s*=`) on every
   stripped line while `keywords == 0`, before the comment skip. MEASURED: `#syntax=x`, leading blanks, a tab after `#`,
   `# escape=\``, a directive after a comment line, CRLF, a dash in the name: each `None`; plain control `['out/linux']`. A
   UTF-8 BOM before the directive (and even before a plain Dockerfile) reads `None` (the BOM is not stripped, so `﻿#` is an
   unknown keyword): fail closed. The pattern is a superset of BuildKit's `[a-zA-Z][a-zA-Z0-9]*` (GENERAL KNOWLEDGE).
5. **No swallow that ends clean is accepted, for a swallow that catches RuntimeError** (K23, `test_release_followups.py:485`-`:505`):
   each subtest asserts the code is not 0 (or the run raised) and no `GUARD: clean` line; the planted path must match for the
   raise to happen, so a wrong path would turn the cell red on correct code (self-controlled). Both mutants red
   (`mu-mSwallowWalk.log` both subtests, `mu-mSwallowMember.log` the member). **But a typed swallow survives:** MEASURED in my
   copy (`d2608/ptree_d`), `except (ValueError, OSError): continue` around `release_guard.py:369` gives `Ran 159 tests`, `OK`,
   because the planted error is a RuntimeError (Minor m3).
6. **Yes.** `build/release_guard.py` sha256 `a0cf1db23f460e51...0754` at head and at `e5faf6b5`; `diff -rq` does not list it.
7. **Yes.** Over head's `ci.yml`, the repository's own `test_pipeline_controls.workflow_sha256` = `d5706285ec19...9981` =
   `REVIEWED_WORKFLOW` (True); scan job and rules job fingerprints True; `floors` `[159]`, `planted_controls` 159 (5 new indented
   `def test_`, 154 + 5). The only `ci.yml` change is `:253` `FLOOR=154` -> `FLOOR=159`.
8. **Confirmed, pre-existing, not made worse in outcome, but it limits the new check** (Minor M2).
   MEASURED at head and at main with my own probe: `  windows: # c` plus an image step after the windows guard gives packaging `[]`
   at both; control (key plain) `[('windows', 7)]` at both. Quoted keys `"windows":`/`'windows':` give the same `[]` at both (new
   spellings, not in STATUS). At BASE every job was judged regardless of its keys, so the fold could hide no key check; at head it
   additionally hides the folded job's own non-plain keys (probe: comment + `continue-on-error` -> `[]`). Outcome is never worse
   than BASE. The whole-workflow pin catches it (`ptree_c.out`: 17 reds incl. `test_the_whole_workflow_is_the_reviewed_text`, the
   K-cells red only because my planted image step changed their counts). **Disposition:** the closure is two lines in the same
   function as M1, so fix it in the M1 round rather than ticket it.
9. **Hosted run 47377129829** (GET: event push, head `d09dc846`, attempt 1, `completed success`, branch `b2605c/x255-...`);
   `hosted3.out` last line `HOSTED d09dc8465f83b3cb94a05b236d16c0f87cb1cf27: PASS`; linux/windows `total: 4909` x2, failed 0,
   skipped 4/21, guards 48/49, edition lines 1 each; rules `Ran 159 tests`, `UNIT-TEST FLOOR: ran 159, floor 159`; CELL-WATCH 0 in
   all four saved job logs. PR checks: see CHECKS.

**Lane record.** RED FIRST (`red1.out`): `FAILED (failures=17)`, by method K24 6, K25 6, K26 4, floor 1, ERROR 0. Step edition 1
(the floor); green 159 OK (03:27:46), green2 OK, chain OK; base 154 OK. 17 mutant logs, each `Ran 159`, each red exactly its
expected cell(s) (mZlibNoTab K20+K22 as expected), `MUTANTS: 17 of 17 MATCH, 17 of 17 undone equal`; mutant file sha256
`0e0c76c3...` = the drafter's `<src>` copy. Log mtimes in step order 03:24:11 .. 03:40:08. `checks.out`
`CHECKS: 10 of 10 PASS, 10 of 10 controls FIRED`; gitleaks `no leaks found`.

**PR 178 title and body against the diff.** "the packaging read takes an image tag of a closed class only" true; "a Dockerfile
parser directive makes the Dockerfile unread" true (before the first keyword line, as the body says); "cells pin every zlib byte
outside the text set and a judge error" true (K22 158/98; K23 for RuntimeError); "no product code" true; files and +/- = `pulls/178`
171/11/3; "HOSTED ... PASS" true; "Known limit ... trailing comment ... present at the base" true. **"A guard judges only in a job,
and a workflow, whose keys are of a closed list" (title and body, and the commit subject) is not true** for keys after `steps:`
(M1) and for a job folded by a commented or quoted key (M2); same claim in `plain_jobs`' docstring (`:115`-`:117`) and the
followups module docstring (`:12`-`:14`).

## CHECKS

`commits/d09dc846.../check-runs` by GET at 03:49:55 AEDT: 12 rows, **all `completed success`**. Push run `47377129829` (suite 128120137639): linux, rules, secret-scan, windows. Pull request run `47378807060` (event `pull_request`, suite 128124562958): linux, rules, secret-scan, windows (windows was `in_progress` at 03:47:29, 03:47:59 and 03:49:09). PR dynamic CodeQL `47378797242` (suite 128124535551): Analyze (actions), (python), (csharp). `CodeQL` (github-advanced-security, suite 128124839771): success, "No new alerts in code changed by this pull request". Combined status: pending, 0 statuses (no legacy status contexts).
**CHECKS: 12 of 12 success at Sat 5 Dec 2026 03:49:55 AEDT.**

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| M1 | Major | `build/tests/test_oxpd1_edition.py:121`-`:139` (`plain_jobs`), claim at `:115`-`:117`, PR 178 title/body, commit subject | Head read stops at `    steps:` (`:139`); a job key written after the steps (continue-on-error, if:, env:, container, matrix) is never read. MEASURED `probe_head.out`: 5 keys x 2 positions, plain keeps linux, packaging `[]`, uploads `[]`; control before steps `[('linux', 7)]`/`[('linux', 11)]`. Whole suite with it planted: only the REVIEWED_WORKFLOW pin red. The lane's D2 property (owed 296 "job-level keys are never read") and the fail-closed rule (an unknown key FAILS closed) are not met for this spelling. | Fix round (below). |
| M2 | Minor | `test_oxpd1_edition.py:41` (`JOB_KEY`), `jobs()` `:93`-`:108`, `plain_jobs` `:123` | Seat's item confirmed at head and main; also `"windows":` and `'windows':`. Pre-existing; outcome never worse than BASE; hides the folded job's own keys from the new check. Named in PR body as a known limit (comment form only). | Close in the same round (two lines, same function); if Tuesday keeps it out, ticket it with the quoted spellings. |
| m3 | Minor | `test_release_followups.py:485`-`:505` (K23) | Plants a RuntimeError only. `except (ValueError, OSError): continue` around `release_guard.py:369` survives the whole suite (MEASURED `ptree_d.out`, `Ran 159`, `OK`). Owed 315's words are "a catch that swallows any exception"; a typed swallow is a narrower shape. | Record; optional in the round: plant also a ValueError and an OSError (one more loop value each, no new def). |
| I1 | Info | REVIEWED_WORKFLOW (`test_pipeline_controls.py:29`) | Every fail-open above is caught by the whole-workflow hash pin, so none can reach main without a reader changing that constant. That is why M1 is Major, not Blocker. | Recorded. |
| I2 | Info | `test_oxpd1_edition.py:54` `-f (\S+)` | The Dockerfile operand takes any non-blank text; a metacharacter there fails the literal open (`:208`-`:210`), so the step is unread (fail closed). Not named as such in the docstring. | No action. |
| I3 | Info | `jobs()` with `JOB_KEY` over the `on:` block | Trigger list lines become "steps" of a pseudo-job; a branch named `docker` is a packaging finding `('push', 1)` at head and main. Fail closed. | No action. |
| I4 | Info | `WORKFLOW_KEYS` `:61` | Workflow-level `env:` is admitted while job-level `env:` is refused; D2's docstring gives env as a reason a job is not plain. Today's workflow env holds three DOTNET telemetry values only; Q-C3 chose "exactly the members ci.yml uses". | Record for the next widening/narrowing round. |
| I5 | Info | STATUS DEVIATIONS | `cd /dev/null` no-ops and a zsh `:r` modifier failed push (no ref made); process only. | Recorded. |

Counts: Blocker 0, Major 1, Minor 2, Info 5.

## The fix round (round 2 of 2) must change, inside THE OWNED PATHS, FLOOR unchanged at 159

1. `plain_jobs`: after `    steps:`, keep reading the job's lines up to the next job key; any line matching `^    \S` (a
   4-space key) there takes the job out of `plain`.
2. `plain_jobs`: any line after the column-0 `jobs:` that starts with exactly two spaces and a non-blank, non-`-`, non-`#`
   character and that `JOB_KEY` does not read (a key with a comment, a quoted key) empties the plain set (fail closed). Scope it
   to lines after `jobs:` so the `on:`/`env:` blocks keep reading as today.
3. K25 gains rows (new tuples, no new `def test_`): a key after the linux steps (edition guard last; and after a trailing
   step), `windows: # c`, `"windows":`; each read by `packaging_without_guard` and `uploads_without_release_guard`. A mutant for
   each of 1 and 2 that turns those rows red.
4. Optional (m3): K23 also plants a ValueError and an OSError.
5. Commit subject and PR 178 title/body keep the closed-list sentence only once 1 and 2 land; the known-limit line then goes.
   `release_guard.py` stays byte-equal to BASE; REVIEWED_WORKFLOW unchanged.

## FOUND / TESTED / HOW

- **FOUND:** one 3-path `M`-only commit on `e5faf6b5`, files = PREDICTED, `release_guard.py` = BASE, REVIEWED_WORKFLOW holds with
  FLOOR 159; tag class, directive, zlib pin and the hosted run as claimed; one Major (keys after `steps:` read as plain), the
  seat's fold confirmed and widened to quoted keys, one Minor on K23's typed swallow.
- **TESTED:** the commission; B2603's Limits; the B2599 VERDICT for the form; kit B2605C whole (with the Stamp); STATUS whole; the
  diff whole; at head `test_oxpd1_edition.py:30`-`:290`, `test_release_followups.py:20`-`:110`, `:186`-`:196`, K22-K26,
  `test_pipeline_controls.py:1`-`:90`, `release_guard.py:326`-`:436`, `ci.yml` whole; lane logs: 17 `mut/` logs, `mutants.out`,
  `red1.out`, `step-edition.out`, `green*.out`, `chain_*.out`, `base_*.out`, `checks.out`, `apply_ci.out`, `gitleaks.out`,
  `probe_head.out`, `probe_base.out`, `hosted3.out`, marker counts of the four hosted job logs; the mutant JSON. My runs: whole
  unittest at head and main; `probe_g1.py`/`probe_g1b.py` at head and main; whole unittest over four planted copies
  (`ptree_a`-`ptree_d`). GETs `pulls/178`, `commits/main`, `compare`, `commits/d09dc846`, check-runs, `actions/runs?head_sha`,
  `actions/runs/47377129829`, combined status.
- **NOT TESTED:** no .NET, docker or Actions run; Docker's and GitHub's own parsing (BuildKit directive grammar, YAML key order
  semantics, trigger schemas) is GENERAL KNOWLEDGE; the PR run's job logs (conclusions only); CodeQL beyond its check-run.
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR; tarballs into `fleet/state/s394/d2608/`; `diff -rq`/`diff -ru`, `sed -n`,
  `cat -n`, `/usr/bin/grep` with controls, `shasum -a 256`; `python3 -I -B` only over my copies and my tools in `d2608/tools/`.
  Nothing written in any project; no credential file opened; no `cd`.

GATE B2608-X255: NO GO
