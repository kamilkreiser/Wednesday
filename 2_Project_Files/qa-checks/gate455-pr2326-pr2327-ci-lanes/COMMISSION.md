# COMMISSION: QA GATE gate455-pr2326-pr2327-ci-lanes, TIER 1, PR 2326 (Refs KS-2457: slot-required test cell runs clean under CI) AND PR 2327 (Refs KS-2456: k6 reports readable before upload), FIRST AND FULL GATE ON EACH, Secuura Blockchain, 2026-12-09

You are an independent, adversarial QUALITY GATE, not a builder. FINDINGS ONLY: you fix, push, comment, review, merge and deploy nothing, write nothing to Linear or GitHub, open no ticket, touch no board, message no person. Model: `claude-opus-5-5`, tier 1 (QA gates on Opus; row `G1`, as gate 454). Why: one test-file change and one CI workflow change that adds a `sudo chown` and puts a new log file into an uploaded artifact. TWO PRs, judged INDEPENDENTLY: a finding on one never grades the other. Verdict shape: first 40 lines of `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate454-pr2324-pr2325-ci-lanes/verdict.md`.

## RULED BY KAM
- Live board 2026-12-09 07:53 (store stamp `ruled_ts` 2026-12-09T07:54:19+11:00), card `secuura-develop-four-red-ci-jobs-fix-1208` = a, "File the tickets and fix" (tickets filed, build lanes fix each behind its QA gate, merge under the standing grant). KS-2456 and KS-2457 are two of the follow-on tickets gate 454 named (the k6 EACCES and the slot-required CI-only failure).
- Standing: merges of gated PRs go under the TESTED merge row.

## HOLDS
Nothing merges on your verdict alone; Wednesday reads it whole and gives the word. No deploy, no container, no stack, no box. Dispatch, re-run, cancel NO workflow.

## WHAT THIS GATE IS FOR, AND WHAT YOU DO NOT JUDGE
Two FIRST, FULL gates, merge base to head, one file each. Seat U 43rd built PR 2326; Seat C 79th built PR 2327; each pushed, opened its PR, sent READY.
- **NOT IN SCOPE, name each:** fixing anything; KS-2211 (limiter catalogue cells and slot-independence cell); KS-2405 (package_format_gate, the ks1560 flake); KS-2450 Akto; `feature_log_check.ts` 53-57 swallowing the read error (C 79th's finding: a new ticket, Note only); the Mac's Node below the repo floor (U 43rd); PR body edits; Linear state.

## WHERE YOU WRITE
Only inside `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate455-pr2326-pr2327-ci-lanes/` (if `_work/` is missing, write nothing and say so): `verdict.md`, `STATUS.md`, files under `_work/`. **Nothing else at the top of the lane.** Prefix scratch names with g455. `_work/u43_READY_FOR_GATE_mail.txt` and `_work/c79_READY_FOR_GATE_mail.txt` are read-only. Never write under `/Volumes/DevMASTER/!CODING/` (read verbs only). NO git command inside `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees`. NO script or binary run in a seat's record folder. Gate 454's `_work/` is READ-ONLY (`cp -c -R` from it, or read in place). Shell rules (hooks enforce them): no `cd`; never `rm` (`mv -n`); no shell word starting with an equals sign; never discard stderr (`cmd > out 2>&1; rc=$?`, print `$rc`); a grep that finds zero needs a positive control from the same tree; never pipe a grep through `cut` to read an absence; every time from `date -u`, pasted. Open no file under any `4_Credentials` or `3_Access_Keys` folder (the GitHub line excepted). No `az`, no Linear, no deploy, no mail, no at-sign character in anything you write.
GitHub is READ-ONLY (GET): `export GH_CONFIG_DIR='/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/.gh-config'`, then `env -u GH_TOKEN gh api user --jq .login` must print `kksecura`; else STOP and say so. Only `env -u GH_TOKEN gh api <GET path>`. Repository `Secuura/Distributed_Secuura`. Never print a token. Job logs: GET `actions/jobs/<id>/logs`; artifacts: GET `actions/runs/<id>/artifacts` and the zip by its `archive_download_url` (a GET; refused is NOT TESTED). Never print an artifact's content: counts and names only.
**Machine.** To run the test file: gate 453's node 24 copy (`cp -c -R` its `_work/g453-node24` to `_work/g455-node24`, sha256 of both `bin/node`, the copy first on PATH, `node --version` with every count). Anything heavier than a read: `uptime` first; wait while load1 is 24 or more; one at a time. No network fetch except the GitHub GETs above (no registry).

## THE SUBJECT (pins: re-read before the first measurement and before the verdict; paste both `date -u` lines)
Develop `8442581e69de45b1968aaf9a06cff3dfed122bd2`; both heads, both open, not draft, mergeable true, one file each: Wednesday's own GET at 2026-12-09T03:13:02Z.
- **PR 2326** into `develop`, head `7ce0f850d96f3af1c29b08d45f784aad7002f366`, one file `systemTest/playwright/tests-unit/slot-required.test.ts` +14 -3. Seat's `pr_body.md` 2865 bytes, sha256 `9187f1236cff37e2389acc8c02c6d43f4c47c2a663cc9fbb8690727a42ab5c0c`.
- **PR 2327** into `develop`, head `678a7b183328b3d2256c0b314a6e819f6e13c278`, branch `feature/ks-2456-ci-k6-report-upload-eacces`, one file (the platform-suites workflow, job `performance`) +9 -0. Seat's `pr_body.md` 3383 bytes, sha256 `2f61a35af77f1b6171cf48b289b6c30286fcee21e1ee28902c524d19dc56fb86` (read back byte-equal by the seat).
- **YOUR FIRST ACT, THE RE-PIN RULE.** GET both PRs and `git/ref/heads/develop`: heads, develop's tip, state, draft, mergeable, body bytes and sha256. A HEAD differs: STOP on THAT PR only, write its state in `STATUS.md`, measure nothing further on it; the other PR proceeds. Develop may move: record it. A head moves AFTER your first act: finish at the pinned head, say so. Each numstat, merge base to head, must equal `pulls/<n>/files`.

## THE RECORD (claims under test, never facts)
- READY mails in `_work/`.
- U 43rd (READ-ONLY) `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatU-43rd/`: `HANDOVER.md`, `pr_body.md`, `commit_msg.txt`, `evidence/`, `logs/`.
- C 79th (READ-ONLY) `.../2026-12-09_seatC-79th/`: `HANDOVER.md`, `pr_body.md`, `pr_body_readback.md`, `commit_msg.txt`, `push.out`, `evidence/`, `logs/`.

## CLONE (only if a check needs a tree)
`cp -c -R` gate 454's `_work/g454-clone` to `_work/g455-clone` if it exists, else gate 453's `_work/g453-clone` (`mv -n` its `.git/worktrees` metadata to `_work/g455_trash/`); fetch `refs/pull/2326/head`, `/merge`, the same for 2327, `refs/heads/develop`; `rev-parse` against the pins. Shallow `false`; no `objects/info/alternates`. Not full: STOP. Read with `git show <sha>:<path>`; no install.

## THE CHECKS, PR 2326 (each answered with instrument and rc; a hole is a finding; unreachable is NOT TESTED)
**U1. The diff is the ask, nothing more.** Numstat against `pulls/2326/files` (`cmp`). Quote the hunk. Test file only; the guard under test unchanged (show the guard's file is not in the diff and quote the lines the test drives). Fails: a line the ask does not explain; a weakened assertion (an expected exception, count or message loosened).
**U2. ADVERSARIAL: does the cell now test the guard, or just pass?** With `CI` set and unset, and with `CI=true` plus the job's `API_BASE_URL`, at head: the file 16/16 on node 24 (your run). At base with `CI=true`: the cell fails (`Missing expected exception`). Then plant one break in a COPY of the guard (make it let a slot-less run through) and show the cell goes red at head: a test that cannot fail is a finding. Fails: no red under the plant.
**U3. Order independence.** Run the file with `--test-concurrency=1` and the cells shuffled or one alone (your choice of instrument, say it): no cell depends on another's environment. Fails: an order that turns one red.
**U4. The fix works on the runner.** Job log GET for the Playwright job of this PR's run (U 43rd's READY names job 148009865209): the cell's PASS line, the unit totals 455 / 452 / 3 and the names of the 3; develop tip's run beside it (451 / 4). Fails: an unreproduced figure; a cell red on the PR that is green on develop.
**U5. Check rows.** GET `commits/<head>/check-runs?per_page=100` (next page or not) and `actions/runs?head_sha=<head>`, at start and before the verdict: count by conclusion; compare with develop's tip; each red named with its owner ticket. Fails: a new red this diff can cause.

## THE CHECKS, PR 2327
**C1. The diff is the ask, nothing more.** Numstat against `pulls/2327/files`. Quote the 9 lines. The step sits after "Enforce Performance result" and before "Upload performance reports", in job `performance` only; `if: always()`; `permissions:` unchanged. Fails: a line the ask does not explain; a widened permission.
**C2. ADVERSARIAL: the sudo chown.** What runs it (runner user; the job already uses sudo in "Free runner disk": show that line); the path is fixed and inside the workspace (no variable a PR author or input controls; no symlink in `systemTest/performance/reports` that points out of the workspace: read the tree at head and the run's `ls -lnR` output in the log); what it cannot reach. Fails (Major): a chown that can follow a link out of the workspace or take an input.
**C3. The upload works.** This PR's run: the k6 job's steps and conclusions (the new step, "Upload performance reports" green or red, with log lines); the artifact list (name, size, expiry 14 days). Fails: the upload still red with the cause unexplained.
**C4. ADVERSARIAL: what the new log puts in the artifact.** `smoke-k6.log` is uploaded for the first time. GET the artifact zip, list its files, and count, never print, shapes of: bearer and JWT tokens, `password=`/`PASSWORD` values, a 12 or 24 word mnemonic, PEM private keys, long hex or base64 secrets. Each count needs a planted positive control of the same shape in a copy (show it counts 1). Then: the k6 job's `env:` and the test logins it uses (gate 454's C2 found the seed flags reach only CI's throwaway stack: re-read, not re-proved); are any of them printed into the k6 log by the scripts (read the k6 scripts' log calls). Grade: a real credential of any environment in an artifact is Major; a throwaway CI seed value is Medium with the smallest change (mask or drop the file). SEAT'S CLAIM to test (its READY 03:19Z): artifact `performance-smoke-2327` id 16244522148, run 48217858095, 151006 bytes, 12 files; 6 password-shape matches = 3 per copy of `smoke-run.log`, all on its line 18 (the printed docker command), each `PASSWORD=` followed by the redaction marker `formatDockerArgsForLog` in `k6_docker.ts` writes (its line 190); token, bearer, mnemonic, private key 0. Also on that line: 3 account email addresses in clear, which the seat says all appear in the committed `config/secrets.example.yml`. Check the redaction code covers every secret-named `-e` setting (a planted extra secret-named setting in a copy is redacted), and grade the email addresses (committed example accounts: Note; anything else: Medium).
**C5. Check rows.** As U5.

## BOTH PRs
**B1. The body, live.** Raw `body` twice per PR, `cmp`; bytes and sha256 against the pin; `diff` against the seat's `pr_body.md`. Each claim against the checks above; one you cannot reproduce is NAMED with its line (Medium unless contradicted).
**B2. Closing words.** With a planted positive control each: closing keywords (fix, fixes, fixed, close, closes, closed, resolve, resolves, resolved, complete, completes, completed) next to any ticket id in body, title, commit messages (GET `pulls/<n>/commits`) and the default squash text; at-signs. Name the squash message to use per PR (title plus `Refs KS-2457` / `Refs KS-2456`).
**B3. The two together.** Merge-tree of both onto develop (rc, conflicts); does merge order change either effect?

## HOW FINDINGS ARE GRADED
Major: a credential of a real environment in an artifact; a chown that can leave the workspace; a widened token permission; a weakened assertion; a new red the change causes; a change outside the ask; a closing keyword. Medium: an unreproduced figure; a body claim beyond its evidence; a throwaway seed value in an artifact; a test that cannot fail. Low: a stale figure or line number. Note: anything else. Each finding gives its grade's reason. NO GO names the exact fix; GO WITH NOTES says per note why it does not block.

## BUDGET
Draft `verdict.md` as you go. At about 70 percent of context stop and write it, the rest under NOT TESTED. Cap: about 14 KB.

## VERDICT FORMAT
`verdict.md` line 1 EXACTLY: `PR 2326: <GO | GO WITH NOTES | NO GO> (at head <full 40-hex head measured, copied from origin>; tier 1)`; line 2 EXACTLY: `PR 2327: <GO | GO WITH NOTES | NO GO> (at head <full 40-hex>; tier 1)`. Paragraph two, SCOPE: GO on PR 2326 means the cell now passes under CI on the runner and still fails when the guard is broken, with no assertion weakened; GO on PR 2327 means the upload works, the chown stays inside the workspace, and the artifact carries no credential of a real environment; neither covers a push to develop after merge, any deploy, or Linear; each merge waits on Wednesday's word; the gate never merges, pushes, or writes to Linear, a board or GitHub. Then: pins before and after (pasted `date -u`), BLUF in three lines per PR, FOUND, TESTED, HOW (instrument and rc per check), NOT TESTED, findings `G455-2326-N` and `G455-2327-N` (severity, reason, file and line, smallest change, evidence class). One heading per check (U1 to U5, C1 to C5, B1 to B3), then NOT IN SCOPE; PROVENANCE (`<fact> | <source> | read <date from date -u>`); every first-attempt harness fault; every write outside your lane (expected none).
`STATUS.md`: one line, `VERDICT WRITTEN ` followed by your verdict's lines 1 and 2 joined by ` / `. End your turn; the idle-pane wake brings the coordinator. Return a 10-line summary.

COORDINATOR'S STAMP. Written by Wednesday (no drafter) from gate 454's commission form, both seats' PR bodies, U 43rd's READY mail, C 79th's STATUS and READY mails, and Wednesday's own GitHub GET. Unread by Wednesday: the seats' evidence and log files, the test file, the guard, the workflow, the k6 scripts, the CI logs and the artifact. Model claude-opus-5-5 from models_latest.json, row G1. No mail: the idle-pane wake brings Wednesday.

PROVENANCE:
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_gate454_COMMISSION_DRAFT.md | read 2026-12-09 (Read, whole)
- PR 2327 READY claims, k6 job, artifact, classification | wednesday-agent@ inbox, C 79th READY 2026-12-09T03:19Z | read 2026-12-09 (whole)
- PR 2326 READY claims, job id, unit totals | wednesday-agent@ inbox, U 43rd READY 2026-12-09T03:10:50Z | read 2026-12-09 (whole)
- PR bodies, bytes, sha256 | the two seats' pr_body.md | read 2026-12-09 (wc, shasum, sed 1-30)
- Heads, develop tip, state, mergeable, file counts | GitHub GET pulls/2326, pulls/2327, git/ref/heads/develop | read 2026-12-09 (03:13:02Z)
- Kam's card a, ruled_ts | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_gate454_COMMISSION_DRAFT.md | read 2026-12-09 (line 6)

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 14:21
