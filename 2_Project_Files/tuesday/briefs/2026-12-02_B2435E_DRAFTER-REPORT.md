STARTABLE: YES

# B2435E drafter report: kit X184, OXPd OL12 C1 (Jobs, print reconcile)

Kit: `tuesday/briefs/2026-12-02_B2435E_SEAT-X184_oxpd2-ol12-c1-print-reconcile.md` (228 lines), sidecar `.measured` beside it (`stamp_check.py` 166 claims, 166 measured, rc 0). Drafter clocks by `date`: first `09:40:04 AEDT`, last before this report `09:50:58 AEDT` (2026-12-02). Scratch `fleet/state/s359/d2435E/`.

## BLUF
- **The lane, as built to the plan's C1 row and Tuesday's accepted Q1/Q2:** two public methods on `PrintJobSender`. `FindJobAsync` sends Get-Jobs for the user with `which-jobs` `not-completed` and then `completed`, and matches the EXACT job name. `SendReconciledAsync` gives each send its own name, `<JobName> #<12 hex>`. After `ResponseTimedOut` or `TransportFailed` it looks for that name before sending again. If the job is found, that job is the result. On a sure "not found" it makes one more send under a new name. Anything less than sure throws the original reason and nothing is sent again. At most two sends. It is library-only: `Panel/**` and the Lab's caller are not touched.
- **Size:** 3 paths (`S/PrintJobSender.cs` M, `S/README.md` M, `T/PrintReconcileTests.cs` A). 9 cells (PR01 to PR09) and 18 cases, so the Jobs executable goes from 152 to 170 (PREDICTED). 11 frozen mutants. Hosted head: total 4000, rules 976 (DERIVED from main's green run). One G2 gate on Opus 5.5.
- **A design constraint found at source:** the landed `RulesTests.L01` (`RulesTests.cs:164`) pins the full `JobServiceError` set. Adding a reason would turn a landed cell red, so the kit adds NO reason. An unsure reconcile throws the original reason (Q-E5).
- **Partition:** 0 overlap with X181, PR 123, X182, X183, X185 and X186, measured by a program over the 975-file tree of `82f12898`. Controls fired.

## FACTS RE-MEASURED (instrument; control)
- `main` = `82f1289864dd6cf5bccae89dfb3901462134e17e` (PR 122): `gh api -X GET commits/main` at 09:40:20. Open PRs: 123 only (head `fc124b09`, 5 Agents files).
- Main's push run `ci` 46761158901 is green on attempt 1 on all four jobs. Read from the job logs by GET `--allow-escape-sequences`, each sized in the same command: 70030, 66344 and 38393 bytes.
  - linux: total 3982, succeeded 3978, skipped 4, GUARD 40.
  - windows: total 3982, succeeded 3961, skipped 21, GUARD 41.
  - rules: RULES 975, UNIT-TEST FLOOR ran 121 / floor 121.
- Jobs folders: 33 tracked paths. Test census, using the indented pattern (the column-1 count is 0): `[Fact` 66, `[Theory` 20, `[InlineData(` 86, so 152 cases. The hosted log prints no per-assembly count, so BASE `Total: 152` is PREDICTED.
- The new tokens are absent at BASE (`grep -r -l -F` over the tarball, 0 files each; control `J01_` 1).
- The `git grep -c` output form the PRIOR-WORK CHECK quotes was measured on a write-tree of BASE's files in the drafter's own scratch rig (`d2435E/rig`, `git init` + `add` + `write-tree`; NOT a project repo). It printed `<tree>:tests/Datasec.Suite.Jobs.Tests/SenderTests.cs:1` with rc 0, and rc 1 for the absent tokens.
- Tools: the five `seat-tools` programs were copied with `cp -n` from `s358/d2422A`; sha256 equal to kit X181's list. `heavy-slots` reads `2\n`. dotnet `10.0.404` by path. `.private`/`.permissions.push` read `true true`. `matching-refs/heads/b2435` 0 (control `heads/b2` 85).
- Model: `models_latest.json:17` `claude-opus-5-5`. Project `CLAUDE.md:7` says newest Opus. Routing rows C2 `:92` and G2 `:109`.

## D-DECISIONS (Tuesday's defaults; all in the kit's THE DECISIONS)
D1 the per-attempt name and its 255-octet bound · D2 `FindJobAsync` (two reads, exact match, whole-answer refusal) · D3 `SendReconciledAsync` (two unknown reasons, at most two sends, original reason when the find is unsure, no find after a refusal) · D4 no landed line of `SendAsync`/`TrackAsync`/`Accept`/`ExchangeAsync`/`RunAsync` changes · D5 README · D6 a file-local `HoldingPrinter` fake.

## Q-QUESTIONS FOR TUESDAY (each with a default; in the kit)
- Q-E1 correlation: the job-name token (default), or `job-uuid`.
- Q-E2 unknown reasons: `ResponseTimedOut` and `TransportFailed` (default), or also `ResponseRefused`.
- **Q-E3: the fake lives in the NEW test file (default). This differs from the plan's row ("extend `FakeTransport`").** The gain is that no landed test file changes.
- Q-E4 methods on `PrintJobSender` (default), or a new type.
- Q-E5 no new reason (default; L01 pins the set).
- Q-E6 at most two sends (default).
- Q5 Opus, G2, round 1 of 2.
- Q6 the names and the window.

## CHAIN INPUTS (each input produced earlier or present at BASE)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | kit, Stamp S1-S8 | Tuesday's stamp |
| 1 | `<src>` + `heavy.py`; origin; S2 numbers | drafter scratch; Tuesday S8; GitHub |
| 2 | files at BASE | Step 1 clone |
| 4 | restored, built BASE; THE DECISIONS; empty `keep-compile` | Step 1; kit |
| 5 | compiled tree; `mutants_x184.json`; `keep` made in Step 5 | Step 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree; `words.py`; message file | Steps 6, 1 |
| 8 | commit; origin/main; `hosted3.py` | Steps 7, 1 |

## UNMEASURED / NOT RUN
- How HP's devices answer Get-Jobs, `which-jobs`, `my-jobs` and `requested-attributes`. Whether they keep, shorten or rewrite `job-name`. How long they keep completed jobs, and whether a job is listed at once. These are the lane's real-world risks and are named in the README Limits and OUTSIDE THE FRAME.
- The OXPD2-76 Done-when text is RELAYED through plan B2432C; Jira was not re-read.
- X183's owned set comes from the B2432 commission's words; its kit did not exist at drafting.
- Nothing was compiled, built or tested; no mutant was applied. `mutants_c3.py --list` was not invoked on a json, so `LIST: 11 mutants, 1 suites, 9 cells` is NEVER RUN.
- The kit cites RFC 8011 sections 4.2.6 and 5.1.3 for the Get-Jobs keywords and the 255-octet name bound. They were cited from the drafter's knowledge of the RFC, not fetched today.

## OUTSIDE-THE-FENCES DISCLOSURE
- Reads only, with two kinds of action:
  - `gh api -X GET` under OXPd's `GH_CONFIG_DIR`: commits, pulls, tree, tarball, actions runs/jobs/logs, PR 123 files, matching-refs and the repo.
  - Reads of `<project>/.tools/` (`ls` and `od -c heavy-slots`), plus `dotnet --version` by path.
- The tarball was unpacked into scratch with `Source_Documents/` and `certificates/` excluded at unpack.
- Recursive greps ran only over scratch copies.
- Nothing under `3_Access_Keys/` or `4_Credentials/` was read beyond the `.gh-config` path. No card, no Jira, no mail.
- The only writes are:
  - the kit, its sidecar and this report;
  - scratch files under `d2435E/`: tarball, logs, `disjoint*.py`, `fill_measured.py`, `overrides.py`, the rig git repo, and `_quarantine/` holding three superseded sidecars, which were moved, not deleted.
