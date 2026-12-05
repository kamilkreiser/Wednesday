# VERDICT B2633: G1 gate of X268 (lane C: the job reader after the jobs key and outside the workflow text; kit B2631C), round 1 of 2, PR 188, NOT LANDED

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 11:42:23 AEDT, last GET 11:49:07 AEDT (`pulls/188`, `commits/main`, check-runs),
written 11:50 AEDT 2026-12-05. Head `76a383f976c72d6972febd4e2cf5bfa62ec63175` on `b2631c/x268-job-reader-after-jobs-and-workflow-text`
(PR 188 open, not draft, 1 commit, `mergeable` true; `mergeable_state` `blocked` at 11:46:24 while checks ran, `clean` at 11:49:07); one
parent `bc60ff078f99ef492ce609a035e939fbd4878b34` = `commits/main` at 11:49:07. GH_CONFIG_DIR confirmed by `ls -d` only (no file in it
read). Tarballs of head and base (`gh api -X GET .../tarball/<sha>`) unpacked under `fleet/state/s408/g2633/{head,base}`; `diff -rq`
lists exactly **3 paths** = `pulls/188/files` (3 rows `modified`: ci.yml 1/1, edition 14/6, follow-ups 41/0; PR +56 -7). `diff -ru`
saved (`evidence/head.diff`, 122 lines) and read whole. sha256 of my copies: head edition `6d31b4c0...`, follow-ups `a2c514a8...`,
ci.yml `d785c2d1...` (each = the kit's PREDICTED); base `c4ec39fb...`, `bdc9d156...`, `1c553d0a...` (each = the kit's BASE);
`build/release_guard.py` `a0cf1db2...` in both. Read whole: commission B2633; the B2625 commission and VERDICT (the form); B2603's
**Limits.**; kit B2631C with its Stamp (S1 to S8); STATUS; ANSWER-1 (B2631C); the diff; the lane's `logs/*.out`, `logs/mut/*.log`
(FAIL lines), `gate/run_mut_b2581c.py`, `mutants_x268.json`, `scratch/quote/probe_quote2.py` (copied to my scratch `tools/`, sha256
`691a1a68...`, `b03aea08...`, `3ba0e551...` = THE TOOLS / STATUS). Python 3.14, `python3 -I -B`, `TMPDIR` in my scratch.

## Answers: THE G1 BRIEF (kit FOR TUESDAY)

1. **No line `jobs()` reads into a job is let through by `plain_jobs` in the shapes the brief names.** Code (head `test_oxpd1_edition.py`):
   `:136`-`:137` refuses the text first; `:143`-`:147` every column-0 line that is not a comment must match `WORKFLOW_KEY` and, once
   any key whose text is `jobs` has been read, any later column-0 key returns `set()`. Measured at BASE and head
   (`evidence/probe_g2633.py`, `probe_{base,head}.out`; `class_g2633.py`): a key after the jobs in every spelling `WORKFLOW_KEY` matches
   (K28 rows 2 to 6 and the pin; `jobs: # c`, `jobs:  `, `jobs: {}`, `jobs:\t` followed by `env:`: head plain `[]`, findings up);
   `---` and `...` after the jobs: no colon, so refused (plain `[]`, `up [rules]` at both); a column-0 comment after the jobs then a
   guard + upload at step indent: those lines fall into `rules`, which the landed tail rule takes out (`up [rules]`, both); lines before
   the first column-0 key: plain `[]` at both. The one shape that passes is LIMIT-Q (question 1 below).
2. **`WORKFLOW_TEXT` is exactly printable ASCII and LF, anchored.** `[ -~\n]*\Z` with `re.match`: over every code point 0 to
   0x10FFFF, 0 disagree with "0x20 to 0x7E or 0x0A"; accepted 96; a mark at the end, at the start, CRLF all refused
   (`evidence/class_head.out`). The real `ci.yml`: 12966 characters, 0 outside the class; top-level keys `:1 name`, `:3 on`,
   `:11 permissions`, `:14 concurrency`, `:18 env`, `:23 jobs` (jobs last), so its four jobs stay plain.
3. **The empty set never passes where the old code found a finding.** The diff in `plain_jobs` adds two early `return set()` (`:136`,
   `:145` `or after_jobs`) and one flag; no other branch changes; `jobs()` and both consumers are byte-unchanged. So `plain_head` is
   `plain_base` or `set()`, and `judged` (`:301`, `:321`) only shrinks; the finding test (`:302`, `:322`) only gains. Measured: my 16
   shapes give equal lists at both trees; K28's 15 rows + pin are red at BASE (my red-first below) and green at head.
4. **Landed inputs.** Whole suite green on my head copy. The only landed workflow row with a tab, K25 `:571`-`:572` ("a tab before a
   key after the steps", expects 1 finding), still reads 1, now refused first by D2 (I1). The quoted rows (K25 `:576`-`:577`, a job
   key in double / single quotes) are refused under `jobs:` as before (`:164`-`:165`); no landed row places a key after the jobs key.
5. **`release_guard.py` byte-equal to BASE: yes** (`a0cf1db2...` both). **`REVIEWED_WORKFLOW` holds the committed file with FLOOR 161:
   yes** by CI (`test_pipeline_controls` green in both hosted `rules` jobs: `Ran 161 tests`, `UNIT-TEST FLOOR: ran 161, floor 161`) and
   locally (`Ran 161`, `OK`). Census: 4+12+7+28+43+54+13 = 161.
6. **Mutants.** The 5 rows re-run by me with the seat's runner over a copy of the head: `MUTANTS: 5 of 5 MATCH, 5 of 5 undone equal`,
   every row `Ran 161`, file sha256 `6d31b4c0...` after (`evidence/mutants.out`). Row labels from the seat's logs (FAIL lines):
   `mNoAfterJobs` 5 (rows 2, 3, 4, 6 + pin; row 5 green), `mNoAfterJobsBeforeJobsOnly` 6 (rows 2 to 6 + pin), `mTextNotRefused` and
   `mTextUnanchored` 11 (CR to the letter), `mTextCROnly` 10 (no CR): each as the kit says. Three of my own
   (`evidence/mutants_g2633.out`): `gClassTab` (tab into the class) red on the tab row only (killed); `gExactJobsLine`
   (`after_jobs` only for the exact `jobs:` line) `OK`, EQUIVALENT: any other jobs spelling leaves `inside` false, no bodies, plain
   `set()` (the SPELL lines above); `gClassDEL` (0x7F into the class) `OK`, survives (I2).
7. **Hosted run and checks:** see CHECKS.

## Answers: the commission's questions

1. **LIMIT-Q is reproduced and not widened, but it is stated wrongly on its defence (m1) and too narrowly (m2).** Re-run of the seat's
   `probe_quote2.py` on my base and head copies: forged `uploads []`, controls `['linux']` and `[]`, identical at both
   (`evidence/quote2_{base,head}.out`). Ruby 2.6.10 Psych over each forged file (`ruby_g2633.rb`, `ruby_head.out`): guard step `nil`,
   upload at 9 (the guard is inside the string), controls: upload alone 11 steps no guard, a real guard at 8 before the upload at 9.
   **R6 DOES refuse it.** `repo_rules.py:48`-`:50` (docstring) and `check_spellings` (`:299`, `left_open`): "a line outside a block
   scalar that leaves a quoted scalar open at its end (a quoted value spread over lines) is a finding". Measured with the tree's own
   `check_plain` + `check_spellings` (`r6_g2633.py`, `r6_head.out`): the seat's own `forge2_run1.yml` and my copy: spelling findings at
   lines **85** (`        run: "echo a`) and **87** (`      - "`); the real `ci.yml` 0 findings (control). `judge()` runs
   `check_spellings` for every file under `.github/workflows/` (`:413`-`:419`) and the `rules` job runs `repo_rules.py .` (`ci.yml:260`).
   So a workflow carrying LIMIT-Q fails CI, as the I2 bytes do. **Other shapes:** the same cut is reached by a single-quoted run value,
   a quoted `name:` value, a quoted `with:` value, a quoted sequence entry, and a quoted value inside a flow mapping (`s01`-`s05`,
   `s13`): each `uploads []` at BASE and head, each read by Ruby as guard-in-string, each refused by R6 (findings on the open and close
   lines; the flow mapping also on `{`). Negative controls: a block scalar `run: |` and a plain scalar before a 6-space guard line
   (`s06`, `s07`): Ruby reads the guard as a real step before the upload (13 steps, guard 9, upload 10), so jobs() agrees with YAML
   there; R6 0 findings. No shape found that passes both the new `plain_jobs` and R6. None widened by this diff (answer 3).
2. **The seat's runs are its own, on this head.** Clocks (`stat` mtimes): ANSWER-1 11:30; `red1.out` 11:30:42; `step-edition.out`
   11:31:00; `green.out` 11:31:11; mutant logs 11:31:29, :40, :50, 11:32:01, :12; `green2` 11:32:28; `chain` 11:32:46; `checks` 11:32:52;
   `gitleaks`/`words` 11:32:58; `push.out` 11:33:12; hosted push run started 00:33:16Z = 11:33:16 AEDT. Durations 10.3 to 12.3 s
   per whole suite, about nine suites in 2.5 minutes: the four minutes are accounted for. The drafter's prototype logs
   (`s406/d2631c/runs/`) are dated 11:02 to 11:03 and differ from the seat's by `cmp` (red1 at line 6): the seat's logs hold its clone
   path (`b2631c-x268/clone`: red1 17, mutant logs 5 to 11 lines) and 0 of the drafter's `d2631c/run1`; times differ (red1 12.321 s
   vs 9.769 s). Normalising paths and times, red1 equals the drafter's (deterministic, as expected). `checks.out` counts 56 added lines
   (the drafter's 55: the seat's DEVIATION, explained by one blank). My own red-first (BASE tree + head follow-ups): `Ran 161`,
   `FAILED (failures=17)`: K28 16, floor 1; BASE `Ran 160 OK`; head `Ran 161 OK` (`evidence/unit_*.out`). Not copied.
3. **The 227-character subject fits the repository's convention.** Main's last 40 subjects (`commits?sha=main&per_page=40`): min
   86, median 265, max 345; 34 over 120, 28 over 227; two earlier subjects start `OXPd release checks:` (250, 345). The project
   `CLAUDE.md` names no subject length (`grep -i subject|commit message|squash`: only `:82`, the squash rule). The subject is ASCII,
   names no seat, B-number or person, and is true: after a top-level key following the jobs key, or with a character outside the
   class, `plain_jobs` is `set()` and no guard judges. PR 188's title (92 characters) drops the `OXPd release checks:` prefix (I4).

**PR 188 body against the diff.** "3 files, +56 -7" true; the edition file "refuses any top-level key after the `jobs:` key", "printable
ASCII plus line feed (a closed class)", "`jobs()` is unchanged" true; K28 true; FLOOR 160 -> 161 true; red first 17 / green, rules 1125,
5 of 5 mutants, hosted push run success with total 4985 and `ran 161, floor 161`, `release_guard.py` byte-equal: each true (read above
and in the job logs). "Limit" paragraph: "The rules job's byte rule does not refuse it" is literally true of R6's byte half and leaves
out that R6's spelling half of the same rule does refuse it (m1). "DEPLOYS NOTHING" true (3 test/workflow lines).

## CHECKS

**CHECKS: 12 of 12 success at Sat 5 Dec 2026 11:48:58 AEDT** (`commits/76a383f9.../check-runs`): push run `47455201762` (linux, windows,
rules, secret-scan), pull_request run `47456233586` (same four), dynamic CodeQL `47456229862` (Analyze actions, python, csharp),
`CodeQL` (github-advanced-security) success. At 11:46:32 `CodeQL` read `neutral` ("1 configuration not found", `/language:csharp`)
while Analyze (csharp) was still running; it turned success when that finished. Job logs (`gh api -X GET --allow-escape-sequences
.../actions/jobs/<id>/logs`, ANSI stripped, `grep -o | sort | uniq -c`): linux `total: 4985` x2, `skipped: 4`, `failed: 0`, `GUARD: clean
(48 files)`, `GUARD: clean (46 files; edition oxpd1)` (push and PR); windows `total: 4985` x2, `skipped: 21`, `failed: 0`, `GUARD: clean
(49 files)`, `(47 files; edition oxpd1)` (push and PR); rules `Ran 161 tests`, `UNIT-TEST FLOOR: ran 161, floor 161`, `RULES: clean
(1125 files)`, K28 `ok` (push and PR). `GUARD: G` 0 and `CELL-WATCH` 0 in all six read logs (control `GUARD` 4 per .NET log).
`xcode-cloud` suite `queued`, no check-run (as on main, B2625 I5).

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | STATUS DEVIATIONS / FOR RECORDS / FOR TUESDAY; ANSWER-1 point 2; PR 188 body "Limit" | LIMIT-Q says "R6 does not refuse it (every byte printable ASCII)"; the PR body says "The rules job's byte rule does not refuse it". R6's spelling half refuses every quoted value spread over lines (`repo_rules.py:48`-`:50`, `check_spellings` `:299`, run by `judge` `:418`, by CI `ci.yml:260`): on the seat's own `forge2_run1.yml` findings at lines 85 and 87; `ci.yml` 0 (control). The seat measured the byte half only. The limit is real in the job reader and pre-existing, but CI already fails such a workflow, so the record overstates the exposure and the later round's owed item would start from a wrong premise. | Before or at landing: correct the PR body's Limit paragraph ("R6's spelling rule refuses a quoted value spread over lines, so the rules job fails such a workflow; the job reader alone does not"). The owed item Tuesday files carries the same correction. No change to this head. |
| m2 | Minor | LIMIT-Q's name and text ("a double-quoted run value") | The same cut is reached by a single-quoted run value, a quoted `name:` or `with:` value, a quoted sequence entry and a quoted value inside a flow mapping (`evidence/probe_*.out` shapes Q1, Q3 to Q6, F1: `uploads []` at BASE and head; `ruby_head.out` guard in string; `r6_head.out` each refused). Not widened by this diff. | Name the owed item by its mechanism: "a quoted scalar (either quote, any key, flow or block context) continued onto a step-shaped line". Records text only. |
| I1 | Info | K25 `test_release_followups.py:572`-`:573` (head) | "a tab before a key after the steps" now reads its 1 finding through D2 (`:136`) before the tail-indent rule (`:174`) it was written to pin; the tail rule stays pinned by K25's other rows (the less-indented comment, the 4-space keys). | No action. |
| I2 | Info | `WORKFLOW_TEXT` `:69`; K28 | The class's upper edge is unpinned: mutant `gClassDEL` (0x7F admitted) `Ran 161`, `OK`. DEL is no line break to `splitlines`, so it forges no step; R6's byte half refuses it in CI. | A DEL row in a later round if wanted. |
| I3 | Info | `:147` `top.group(1) == "jobs"` | Mutant `gExactJobsLine` is equivalent (any jobs spelling but the exact `jobs:` leaves `inside` false and plain `set()`; SPELL lines in `class_head.out`). | No action. |
| I4 | Info | PR 188 title vs commit subject | The title (92 chars) lacks the `OXPd release checks:` prefix the commit subject and main's log use; which one the squash keeps is Tuesday's choice at landing. | Pick the commit subject at the squash. |
| I5 | Info | upload detection; anchors and aliases | Kit Q-C4's LIMIT (a separator byte can hide an upload from `is_upload`) stands; R6's byte half refuses those bytes in CI. Anchors, aliases and tags are not judged by any line reader (repo_rules Limits `:69`-`:71`); not probed here. GitHub's own parser on every shape above: UNMEASURED. | Records only. |
| I6 | Info | this gate's process | My first Bash output (the kit's text, 59.8 KB) was saved by the harness under `/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude/projects/.../tool-results/`; I did NOT open that saved file and read the kit in pages from its own path. No credential file opened. | Recorded against B2603 Limits bullet 2. |

Counts: Blocker 0, Major 0, Minor 2, Info 6.

## FOUND / TESTED / HOW

- **FOUND:** one commit, three `M` paths, each byte-equal to the kit's PREDICTED sha256; `release_guard.py` byte-equal to BASE;
  `WORKFLOW_TEXT` exactly printable ASCII + LF, anchored; D1 and D2 are two early `return set()`, so findings only grow; K28 red at
  BASE (16) and green at head; 5 of 5 mutants MATCH on my re-run; the seat's runs are its own (clocks, paths, durations); all 12
  checks and CodeQL success. Gate B2625 m1, m3 and I2 are closed in the code as the kit says. LIMIT-Q is real in the job reader,
  pre-existing and not widened, but R6's spelling rule refuses it in CI (m1) and it is wider than its name (m2).
- **TESTED:** whole unittest on BASE (`Ran 160`, `OK`), head (`Ran 161`, `OK`) and red-first (`FAILED (failures=17)`) copies; the
  5 kit mutants + 3 of mine on a copy; `probe_quote2.py` and my 16-shape probe at BASE and head; Ruby Psych over every forged file;
  R6's two functions over every forged file and the real workflow; the class over every code point; `pulls/188`, `pulls/188/files`,
  the commit, `commits/main`, 40 main subjects, check-runs (twice), check-suites, actions runs, six job logs.
- **NOT TESTED:** no dotnet; no full `repo_rules.py` run of my own (a tarball has no git; its two R6 functions were imported instead,
  and the hosted `RULES: clean (1125 files)` read); GitHub's parser on any shape; anchors, aliases and tags; gitleaks and `words.py`
  (the seat's logs read; my own added-line scan: 56 lines, max 118 chars, 0 non-ASCII bytes, ids 0 (control `k28` 2), sleep/
  subprocess/socket/urllib/requests 0 (control `workflow` 24)).
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR; `diff -rq`/`diff -ru`, `sed -n`, `cat -n`, `/usr/bin/grep` with positive controls,
  `shasum -a 256`, `cmp`, `stat`; `python3 -I -B` only over my copies under `fleet/state/s408/g2633/` with `TMPDIR` there; `/usr/bin/ruby`
  over files in my scratch. The lane folder read only; nothing written in any project; no GitHub, Jira, mail or board write;
  nothing deleted. Evidence in `evidence/` with `SHA256SUMS`.

GATE B2633-X268: GO WITH FINDINGS @ 76a383f
