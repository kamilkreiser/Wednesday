DONE: pr_checks_wait.sh v2 drafted; 19 of 19 replay arms PASS (arms.out); live tools untouched (sha256 equal before and after)

# B2383 lane G: pr_checks_wait.sh false-green fix (drafter report)

Output folder: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2383G/`
- `draft/pr_checks_wait.sh` (v2, sha256 185bc5b1...), `draft/pr_checks_newest.py` (v2, sha256 1fa626bc...)
- `baseline_v1/` copies of the live v1 pair (used only to replay the bug)
- `saved/` the GET reads (OXPd PRs 100/103/104/105; NexusAI PRs 220/281): pulls, check-runs filter=all and filter=latest, check-suites, actions/runs?head_sha
- `inspect.py`, `make_fixtures.py`, `fixtures/<arm>/`, `stub/gh` (replay stub, no network), `arms.sh`, `arms.out`

Live tools: `tuesday/tools/pr_checks_wait.sh` 7fd2a52d..., `pr_checks_newest.py` 72461b23... (MEASURED, shasum before the draft and after the arms: unchanged).

## What the API shows (MEASURED, saved/)
1. One OXPd head carries a `ci` PUSH suite and a `ci` PULL_REQUEST suite with the same job names (linux, rules, secret-scan, windows), plus a CodeQL default-setup run (event `dynamic`, head_branch `refs/pull/<n>/head`) and a `github-advanced-security` suite (check `CodeQL`, no Actions run). The only field that tells push from PR is the Actions run's `event`, joined by `check_suite_id` (GET `actions/runs?head_sha=`).
2. `pull_requests` on check-runs, suites and runs reads EMPTY on all six heads read: not usable.
3. Default `filter=latest` hides superseded runs: PR 104 filter=all 16 runs, latest 12; the PR suite's failed linux 141987881589 is absent from latest. v1 reads latest, so its --mixed guard could never see that failure.
4. A job re-run stays in the SAME suite (125660499846, run_attempt 2), gets a new larger check-run id (141993244152 > 141987881589) and copies the attempt's other jobs with their original started_at (rules 141993324325 and 141987881355 both 16:08:56Z): started_at ties, ids do not.
5. NexusAI #220: three pull_request suites per workflow (re-triggers), older npm-audit failures.

## Root cause of the s353 false green (DERIVED)
v1 picks newest per NAME across all suites by `started_at or ""`. A queued re-run (started_at null) sorts below every started run, and latest has already dropped the PR suite's failure, so linux = the push suite's success. Arm A1 replays exactly that and v1 prints `ALL GREEN ... (8 checks)` rc 0. Whether the real re-run had a null started_at or had not been created yet is UNMEASURED; A1 (queued, null) and A1b (not yet created) both give v1 rc 0.

## v2 rules (draft)
- check-runs read with `filter=all`, then actions/runs read (in that order: an Actions suite with no run in the runs read is a race, rc 7 internally, re-read, never a verdict). Either read paged (total_count above the page) gives REFUSED.
- Gated suites only: PR-class (event pull_request/pull_request_target, or dynamic with `refs/pull/<pr>/head`) and APP-class (non-Actions app). Push suites are never gated; they print as `INFO not-gated` lines.
- Per workflow: the newest PR-class suite only. Per name in it: the largest check-run id. A name seen in an older suite of that workflow but absent from the newest prints `missing` (pending), never filled from the older suite.
- Guard: one name in two gated suites, or one workflow from two suites, gives `NOT GREEN (MIXED SUITES)` rc 6.
- Every row prints `suite=<id> src=<workflow>/<event> id=<check-run id>`; the first three columns are v1's.
- MIXED (rc 5) now looks only at older runs in PR-class suites of the same workflow.
- NEW `--superseding <check-run id>` (repeatable): after a job re-run, name the replaced run. Its name stays pending until a larger id exists in the same suite, and that one failure is not counted as MIXED. An id not on a gated suite gives REFUSED rc 2. This puts the ledger rule into the tool: gate on the re-run's own check-run id.
- `EXPECTED_datasecau_OXPd_2=8` added (MEASURED from the #103/#105 PR tables).
- Exit codes 0/1/2/3/4/5 keep their meaning; 6 is new.

## Arms (`bash .../d2383G/arms.sh`, run 2026-12-01 04:49 AEDT; output `arms.out`; all replay, interval 1 s, max 0 min)
| arm | tool | expect | rc |
|---|---|---|---|
| A1 PR104 re-run queued (push green, PR fail superseded, re-run queued) | v1 | 0 (the bug, reproduced) | 0 |
| A1 | v2 | 4 (linux queued, pending) | 4 |
| A1b PR104 re-run not yet created | v1 | 0 (bug) | 0 |
| A1b | v2 | 1 (PR-suite failure gates) | 1 |
| A1b `--superseding 141987881589` | v2 | 4 (awaiting re-run) | 4 |
| A2 PR105 final (PR green, push linux red) | v1 | 5 (v1 reads the push red as MIXED) | 5 |
| A2 | v2 | 0, push red as INFO | 0 |
| A3 PR104 final | v2 | 5 MIXED (same-suite earlier failure) | 5 |
| A3 `--superseding 141987881589` | v2 | 0 | 0 |
| A3 `--accept-superseded` | v2 | 0 | 0 |
| A4 OXPd PR103 plain | v2 | 0 | 0 |
| A4n NexusAI PR281 plain (default min 7) | v2 / v1 | 0 / 0 | 0 / 0 |
| A5 NexusAI PR220 re-triggered | v2 | 5 | 5 |
| A5 `--accept-superseded` | v2 | 0 | 0 |
| A6 PR103 reopen race (synthetic newer PR suite holding only queued rules) | v2 | 4 (3 missing + 1 queued) | 4 |
| A6 | v1 | 0 (contrast) | 0 |
| A7 PR103 name collision (synthetic 2nd workflow with a 'linux' job) | v2 | 6 | 6 |
| A4 `--superseding 999` | v2 | 2 | 2 |

Fixtures A1, A1b, A6 and A7 are built from the real reads by `make_fixtures.py` (DERIVED states). A2-A5 are the real reads unchanged.

## NEVER RUN
- v2 against the live API on an open PR (0 OXPd PRs open at 04:43). The first live use is the next PR. Read its table and INFO lines once by hand against `gh api -X GET .../actions/runs?head_sha=`.
- `pull_request_target`, fork PRs, and a page over 100 runs (refused by design; not seen).
- The rules_card.py advisory line (unchanged; no card path in scratch).

## Install steps (Tuesday)
```
T=/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools; D=/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2383G/draft
pgrep -fl 'pr_checks_wait.sh|pr_checks_newest.py'        # must print nothing; otherwise wait for it to finish
shasum -a 256 "$T/pr_checks_wait.sh" "$T/pr_checks_newest.py"   # expect 7fd2a52d... / 72461b23...; otherwise re-draft
cp -p "$T/pr_checks_wait.sh" "$T/pr_checks_wait.sh.pre-1201-suite"; cp -p "$T/pr_checks_newest.py" "$T/pr_checks_newest.py.pre-1201-suite"
cp "$D/pr_checks_newest.py" "$T/pr_checks_newest.py"; cp "$D/pr_checks_wait.sh" "$T/pr_checks_wait.sh"; chmod 755 "$T/pr_checks_wait.sh"
shasum -a 256 "$T/pr_checks_wait.sh" "$T/pr_checks_newest.py"   # expect 185bc5b1... / 1fa626bc...
```
Copy the newest.py first: v2 wait.sh calls it with `--pr` and a combined JSON, which v1's newest.py would misread.
After install: replay against the installed pair by running `arms.sh` with `V2=$T` (edit that one line in a copy). Expect 19 PASS.
The only caller of `pr_checks_newest.py` in `tuesday/tools/` is `pr_checks_wait.sh` (MEASURED by grep). The wider grep of `2_Project_Files` did not finish inside the time budget (UNMEASURED); a stray direct caller would get REFUSED (no `--pr`) and never a green.
Usage after a job re-run: POST the re-run, wait for it to return, THEN arm `pr_checks_wait.sh <repo> <pr> <sha> --superseding <replaced check-run id>` in a later message.
