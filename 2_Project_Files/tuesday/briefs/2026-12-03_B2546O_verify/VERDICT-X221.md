# G1 REVIEW, lane O head 1: the release guard's folder binding (read-only reviewer, Opus 5.5)

Reviewed 2026-12-03 from 15:58 AEDT (`date`). Head `f4f6291db79dbee51d6fd9b45cea12ea9cdbc798` on `b2534b/x221-release-binding`.
Acceptance: kit B2534B (read whole; its FOR TUESDAY "THE G1 BRIEF" is the question list), BASE re-pinned to `7618be4a` (S2).

## What was re-read by GET (OXPd_2's own GH_CONFIG_DIR, `gh api -X GET` only)
- `git/ref/heads/main` = `7618be4a72fc65490a870514d7034c66f4e7b256` (unchanged since the commission). Open pull requests: 0.
- `git/matching-refs/heads/b2534`: `b2534b/x221-release-binding` = `f4f6291d...`, `b2534a/x220-panel-docs-round2` = `3a8f77a0...`.
- `compare 7618be4a...f4f6291d`: status `ahead`, ahead_by 1, behind_by 0, 3 files.
- Run 47037247432: head_sha `f4f6291d...`, event push, run_attempt 1, completed `success`; jobs secret-scan, linux, windows,
  rules each `success` at attempt 1. Check runs at the head: 4, all success. STATUS `HOSTED f4f6291d...: PASS` is TRUE as far
  as conclusions go; the per-line numbers (total 4639 = 4639 + 0, rules 1081 = 1081 + 0, Ran 149, floor 149, guards 40/41,
  edition 38/39) are RELAYED from the seat's saved logs, not re-downloaded by this gate.

## The diff `7618be4a..f4f6291d`, read whole (git show/diff in the seat's clone, read verbs only)
`--stat`: 3 files, 137 insertions, 30 deletions; `M .github/workflows/ci.yml` (FLOOR 146 -> 149 only, `:253`),
`M build/tests/test_oxpd1_edition.py`, `M build/tests/test_release_followups.py`. No other path; `release_guard.py`,
`repo_rules.py`, `test_pipeline_controls.py`, deny-list, `packaging/**` untouched. `test_release_followups.py`: docstring
line replaced and K14 to K16 appended after K13 only.

### Frozen decisions against the code
- D1 `run_line` (`test_oxpd1_edition.py:124-133`): stripped non-blank lines; 2 lines with first `- name:` give the second;
  1 line gives itself; else None. `guarded_folder` (`:136-145`) matches `GUARD_RUN` on that line only, end-of-line and
  `--release` clauses kept. HOLDS. Old limit sentence replaced (`:204-205`). HOLDS.
- D2 `packaged_folders` (`:152-184`): blank and `#` lines skipped (`:171`); a line ending `\` or `` ` `` -> None (`:173`);
  first word upper-cased outside `DOCKERFILE_READ` (`:54-55`, the 12 keywords) or a RUN holding `--mount` -> None (`:175-177`);
  COPY/ADD read as at BASE. HOLDS.
- D3 `PACKAGE_RUN` (`:52`) on `run_line`, `end() == len` (`:160-163`); `CONTAINER_TOOL` (`:53`) on the whole step text
  lower-cased (`:226`); `DOCKERFILE_OPTION`, `raw_run_text` removed; `DOCKER_BUILD` kept for `uploaded_folders` (`:195`). HOLDS.
- `DOCKERFILE_READ` is not a widening: none of FROM, ARG, ENV, LABEL, WORKDIR, USER, EXPOSE, ENTRYPOINT, CMD, or RUN without a
  mount brings a file of the build context into the image; COPY and ADD stay judged by `COPY_SOURCE` (GENERAL KNOWLEDGE of the
  Dockerfile reference, not run). ONBUILD, SHELL, VOLUME, HEALTHCHECK, STOPSIGNAL, MAINTAINER are unread (fail closed).

### Today's `ci.yml` and Dockerfile still read (the "stops reading" attack)
Read `ci.yml` at the head whole (260 lines). The four guard steps (`:80-81`, `:86-87`, `:115-116`, `:119-120`) are each a
`- name:` line and a `run:` line; the line after each is a `      - ` step line or a blank line then a job key (`:88-89`,
`:121-122`), so no trailing line joins a guard step. The image step `:82-83` is plain and exactly `PACKAGE_RUN` to its end.
`docker|podman|buildah` occurs on `:83` only, so no other step becomes packaging. Every Dockerfile line (9) is a comment or a
read keyword (FROM, WORKDIR, COPY, USER, ENTRYPOINT); none ends in `\` or `` ` ``; read as `['out/linux']`. Job-level
`defaults.run.shell: bash` (`:28-30`, `:93-95`, `:126-128`, `:243-245`) sits before each job's first step, which `jobs()` drops,
so it does not reach any step. No legitimate shape of today's file is lost (DERIVED by reading; the seat's probe
`logs/s8-probe.out` and the hosted rules job with K05, K06, K11, E10 green agree, RELAYED).

### The cells, the mutants, red first
- K14 (11 shapes + the continued-guard packaging row), K15 (8 rows), K16 (control + 12 rows) read whole: each row is the shape
  its label names; the controls are present.
- RED FIRST (`logs/s4-redfirst.log`, RELAYED): `Ran 149`, `FAILED (failures=29)` = 10 + 6 + 12 + the floor cell, the kit's set.
- Mutants: the 11 `logs/mu-*.log` exist; FAIL lines counted by this gate per log = 10, 7, 1, 1, 7, 2, 3, 2, 1, 1, 1 (each
  `Ran 149`), equal to the kit's row column sizes. No mutant's only red row is decided by another clause (each row isolates its
  clause; N1's backslash and backtick rows are caught twice by design, said in the kit).
- No evidence rests on the 11:28-12:43 security-service stall: every seat run is 15:34 or later.

## Findings
- **Minor M1 (fail-closed gap in new code): a command substitution inside the tag is read as the one plain build.**
  `build/tests/test_oxpd1_edition.py:52` `-t \S+` takes any token. `run: docker build -f packaging/linux/Dockerfile -t
  x:ci$(cp${IFS}-r${IFS}out/secret/.${IFS}out/linux) .` (and the backtick form) matches `PACKAGE_RUN` to its end (instrument:
  `python3 -I` over the committed pattern text only, 7 shapes, regex alone, no project code run), so `packaged_folders` reads
  it and `packaging_without_guard` is `[]` while a second command changes `out/linux` after the guard judged it. D3 and FOR
  RECORDS say a second command is a finding. Not introduced (BASE read any text with a `-f`), so not a NO GO; ci.yml is also
  pinned by `REVIEWED_WORKFLOW`. HOW: a closed tag class (for example `[A-Za-z0-9._/:-]+`) and a K16 row.
- **Minor M2 (limit not named): job- and workflow-level keys are never read.** `jobs()` (`:84-99`) drops every line before a
  job's first step, so a job `continue-on-error: true`, `defaults.run.working-directory`, a custom `defaults.run.shell`
  template, or a workflow-level `defaults:` leave a plain guard step judging. The replaced sentence (`:204-205`) names step keys
  only, and FOR RECORDS says kit X210's `if:`/`continue-on-error:`/`working-directory:` limit is closed: true for the step,
  not the job. Today's file needs `defaults.run.shell: bash`, so failing closed means an allow-list. HOW: name the limit in
  the docstring, or a later lane reads job keys against a closed list.
- **Minor M3 (fail-closed gap in new code): a Dockerfile parser directive is skipped as a comment.** `:171` skips every `#`
  line, so `# syntax=<image>` (a BuildKit frontend image that reads the whole file its own way) leaves the file read as
  `['out/linux']` (GENERAL KNOWLEDGE, not run). Gate B2519 N1 already asked to unread a directive file (`# escape=`); the
  backtick rule covers escape, not syntax. HOW: a `#` line of the shape `# <word>=` before the first instruction makes the
  Dockerfile unread (today's comments don't have that shape).
- **Info I1 (landed blindness, from PR 147; named in part): `CONTAINER_TOOL` sees a tool only by its name in the step text.**
  Docker run through a variable, quoting (`dock''er`), a script (`bash x.sh`, `make image`), a local composite action or
  reusable workflow (STATUS (vi), UNMEASURED), and the .NET SDK's own image build (`dotnet publish -t:PublishContainer`, the
  likeliest one for this repo) are not packaging. The docstring's limit lists nerdctl, kaniko and buildctl only. HOW: name them.
- **Info I2: "a step between the guard and the packaging may change the folder"** is named for uploads (`:203-204`), not in
  `packaging_without_guard`'s docstring (`:219-222`). Pre-existing.
- **Info I3 CodeQL:** no pull request exists; the head has 4 check runs and no CodeQL result. Read the PR's before landing.

## Merge and landing
Main is `7618be4a`, behind_by 0: merges cleanly. Paths `{.github/workflows/ci.yml, build/tests/test_oxpd1_edition.py,
build/tests/test_release_followups.py}` share no path with X220's three `src/Datasec.Suite.Panel/` paths; no cell of this head
reads those files. Landing order: any. If X220 lands first, the floor here stays 149 (X220 adds no cell).

## Verdict
G1 questions: a continued run value, a `run:` under `with:`/`env:`, and `shell:`/`if:`/`continue-on-error:`/
`working-directory:` at step level judge nothing (HOLDS); continued Dockerfile lines, RUN mounts and unread keywords are unread
(HOLDS, but see M3); every step naming docker/podman/buildah is packaging, read in the one plain shape (HOLDS, but see M1);
today's guards and Dockerfile still read (HOLDS); `REVIEWED_WORKFLOW` unchanged with FLOOR 149 (RELAYED CHECK 4 and the
green rules job); no new list widens. No Blocker or Major. M1 and M3 are fail-closed gaps in the new reader but it is still
narrower than BASE, so they don't block it.

GATE B2546-X221: GO WITH FINDINGS @ f4f6291
