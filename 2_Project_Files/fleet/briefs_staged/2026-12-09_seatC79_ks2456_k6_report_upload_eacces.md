# BRIEF: Seat C 79th, Secuura/Blockchain. BUILD seat. KS-2456: the k6 smoke job's report upload fails with EACCES on the k6 log file. MEASURE FIRST (the owner and mode are NOT TESTED), PLAN QUESTION, ONE commit, ONE PR into develop, READY FOR GATE, then WAIT.

READ THIS FIRST:
1. The change is CI-ONLY, inside the k6 job (`performance`) of `.github/workflows/pr-platform-suites.yml`, and, only if your plan shows it is the right place and the coordinator's answer allows it, `systemTest/performance/runner/k6_docker.ts`. Any other file is a STOP and a QUESTION, above all: `systemTest/playwright/` (Seat U 43rd's lane, KS-2457, running in parallel: file-disjoint by this rule), `.github/actions/`, any other job in the workflow (Schemathesis, Playwright, Akto, build), any `docker-compose*.yml`, Dockerfile, `deployment/`, `env.example`, `continue-on-error`.
2. If the push or the PR is refused for touching `.github/workflows`: STOP at once, retry nothing, use NO other credential, key or account, and mail the EXACT refusal text.
3. You build NOTHING before the coordinator's answer to your plan QUESTION.

CONTEXT: Kam ruled the card below choice a. After PR 2325 (Seat C 78th's KS-2451 work) k6 starts and its smoke run and "Enforce Performance result" pass, but step 11 "Upload performance reports" fails, so the job is red and keeps no report. You find WHY the runner cannot read the log, repair that in the k6 job, and prove it on the PR's run. You do not merge: a tier 1 QA gate runs first.

Marks: [T] the ticket's claim (Seat S 179th's read, filed as KS-2456; not re-read by the coordinator). [H] hypothesis. [C] the coordinator's decision. You read every [T] line at the source before it enters your plan.

## CONTEXT RULES
- Read your pane statusline at boot, before each mail and before the push. 70 percent: HANDOVER.md written and current, and your next mail says so. 85 percent: STOP, mail, WAIT. Never start the push hook above 70 percent.
- NO `cd` (absolute paths); zsh rules (no shell word starting with an equals sign); never `rm` (use `mv -n`); never `--no-verify`, no force push, no `--admin`, never `git commit --amend`; keys only inside python; no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control; never pass a count through `head` or `cut`. Read `uptime` before heavy runs; wait while load1 is 24 or more.

## model: claude-sonnet-5-5
Routing row C2 (a build that fails the local predicate, not decision-shaped, not auth-design, not a destroying path: one job's file permissions). If your pane's model field does not read Sonnet 5.5, say so first.

## IDENTITY
Seat C 79th. Record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatC-79th/`. In `5_Project_History/history.md`: `/usr/bin/grep -a -i -c 'seat c 78th'` non-zero is your control; `seat c 79th` must count 0 and no `seatC-79th` folder may exist: otherwise STOP and mail. Mail Wednesday only: `[<your pane> -> Wednesday] <KIND> ... (Seat C 79th)`, body line 1 your seat name. Every launcher warning goes VERBATIM into your first mail.

## AUTHORITY
Grant row, `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 15 (card `secuura-grants-reask-after-stop-1206`). EXPIRES: "END OF SUNDAY 2026-12-13". Build-lane words: "build lanes on tickets with real work left, each behind its QA gate". NOT covered: any deploy; any message to a person; merge; any Linear state change or comment.

RULED BY KAM, NOT YET IN AN ARTEFACT: card `secuura-develop-four-red-ci-jobs-fix-1208` = a, label "File the tickets and fix". Re-read the card at boot, to a file: `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-develop-four-red-ci-jobs-fix-1208`; quote its ruling line and option a's detail in your first mail. [C] THIS BRIEF HOLDS THE MERGE BACK: you do not merge; the QA gate runs first and Wednesday gives the word.

## READ ORDER
1. The ticket, WHOLE with all comments, to files: `python3 -I /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-65th/tools/ticket.py KS-2456 <your evidence folder>` (read-only).
2. Seat C 78th's record `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatC-78th/` (HANDOVER.md; its k6 half is the job you change).
3. At develop's tip in your own worktree: the `performance` job of `.github/workflows/pr-platform-suites.yml` whole; `systemTest/performance/runner/k6_docker.ts` (log path, mount, `--log-output`); `systemTest/performance/runner/run_dir.ts`.
4. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/CLAUDE.md`, the PR-flow section.
KIT (copy, edit your copies only): send.py, inbox.py, await_answer.py, poll_jobs.py from `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-37th/tools/` (re-key to Seat C 79th; a job log needs `gh api --allow-escape-sequences`); the push tool `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/tools/c65_push.py`, re-keyed, ServerAliveInterval=30.

## THE FAILURE [T]
Develop `8442581e69de45b1968aaf9a06cff3dfed122bd2`, run 48200168017, job 147952640933 "Performance suite (k6 smoke)": step 11 the only failed step; log line 10130 `EACCES: permission denied, open '.../systemTest/performance/reports/performance-reports/latest/smoke-k6.log'`, line 10129 the zip error. k6 writes its log from inside its container into the bind-mounted reports folder (`k6_docker.ts` lines 260, 362, 388; job log line 9802); `latest` is a symlink to the run's folder; the workflow comment (lines 395-401) says the container runs as uid 12345 and a step does `chmod -R 0777 reports` BEFORE k6 creates any file. [H] the log is left with an owner and mode the runner user cannot read. NOT TESTED: the file's owner and mode; whether other report files share it.

## A. FIRST ACTS (read-only) AND THE PLAN QUESTION [C]
1. Pane model; card re-read; the ticket read WHOLE to files.
2. `git ls-remote origin refs/heads/develop` to a file. I read `8442581e69de45b1968aaf9a06cff3dfed122bd2`; a different tip is no fault: branch from the tip you read and say both. If a newer develop already changes this, STOP and mail.
3. A FRESH worktree from that tip under `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/`. Record HEAD by `git rev-parse` and `git status --short`.
4. MEASURE before choosing: the k6 image's user (the image tag from the workflow or runner file; `docker image inspect` and a `docker run --rm --entrypoint id` read on this Mac if Docker is running, never a registry push), the mode k6 gives a file it creates with `--log-output=file=` (a local run against no target is enough if it writes the file; to a scratch folder in your record folder), and what in the job could read it back. Write the measurement to files. If you cannot measure it locally, say what would, and plan the PR's first run as the measurement (a read-only `ls -ln` step before the upload is allowed in the plan for that purpose).
5. ONE SHORT QUESTION, topic `plan confirmation`: the measurement; the cause it supports; the EXACT lines you change and where (the k6 job of the workflow, or the runner file, and why that place); what else each line could reach (other report files, other jobs: none allowed); every check that will STAY red with its owner (KS-2405, KS-2450, KS-2457, KS-2211); clone HEAD; develop's tip; statusline; launcher warnings VERBATIM.
6. While the ANSWER is out do read-only work only. Re-check the inbox every 3 minutes.

## B. THE CHANGE, LOCAL CHECKS, THE COMMIT [C]
After the ANSWER: ONE commit on ONE new branch; message `Refs KS-2456: ...`; author and `core.hooksPath=.githooks` per command as earlier seats did; never an amend. Local: a YAML parse of the workflow (name the parser); if the runner file changes, its tests and `tsc` for that package (name node version); `git diff --stat`. Do not start a stack: the upload can be proven only on the PR's run, and you say so.

## C. PUSH [C]
Mail QUESTION `push now? (Seat C 79th)`: commit (40-hex) and branch; develop's tip read now and whether it equals your base; the stat; local results and what they do not prove; statusline. WAIT for YES. Push with `ServerAliveInterval=30`, statusline under 70; if the hook needs originate's Prisma client, run `npm --prefix services/originate run generate` from `<your worktree>/Blockchain/Dev` first, rc to a file. `git ls-remote origin refs/heads/develop` before the push and after the hook: moved is a QUESTION, never a rebase. `git ls-remote origin <branch>` in the same action before saying it landed. IF REFUSED: STOP, no retry, no other credential, mail the exact text, WAIT.

## D. THE PR AND READY FOR GATE [C]
ONE PR into develop. Title begins `Refs KS-2456`. NO closing keyword in title or body (fix, fixes, fixed, close, closes, closed, resolve, resolves, resolved); do not paste the card's option label: write "card id, choice a, the file-and-repair option". Body to a file first: Test Evidence block; the measurement; the exact lines; checks expected to stay red with owners. After it opens read KS-2456's state: report any move, do not undo it.
Poll about every 3 minutes with read-only GETs as the project's gh identity (`export GH_CONFIG_DIR='/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/.gh-config'`, `env -u GH_TOKEN gh api ...`; `gh auth status` first). The k6 job: step 11's conclusion, the run's artifact list (the performance report present), and the log line proving it. A NEW failure is reported with its log line: fix nothing, push no second commit without the coordinator's word.
Then mail `[<your pane> -> Wednesday] READY FOR GATE: KS-2456 k6 report upload (Seat C 79th)`: PR number; head sha (40 hex, read from origin in the same action); the job's conclusion, run URL and artifact list; checks still red with owner; what was NOT proven. NOT ESTABLISHED: the result on a push to develop after a merge. Then HANDOVER.md in your record folder and WAIT. You do NOT merge.

## STOP (mail a QUESTION, do not decide)
Any item in READ THIS FIRST; the token or credential refusal; develop moved at a push read; a card reading differently; a repair that widens permissions beyond the reports folder of this job (for example running the job or a container as root); a change in a second job. A HOLD mail stops you at the next step.

## NOT YOURS
KS-2457 (Seat U 43rd); KS-2450 (Akto: it edits the same workflow file and FOLLOWS after this lane); KS-2405; KS-2211; `BOOTSTRAP_ADMIN_PASSWORD` (the DEGRADED line); any Linear write; any deploy.

I did not read: the workflow, the runner files, the job log, the ticket on the board, or C 78th's record. Every [T] line is S 179th's filed draft.

PROVENANCE:
- The failure, log lines, runner lines, workflow comment, NOT TESTED list | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatS-179th/drafts/T1_body.md | read 2026-12-09 (cat, whole)
- KS-2456 filed from that draft | /Volumes/DevMASTER/WEDNESDAY/0_Brain/daily/2026-12-09.md | read 2026-12-09 (the 12:27 entry)
- develop = S2 8442581e69de | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/STATE-wednesday.md | read 2026-12-09 (wake pack part c)
- Grant row line 15 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-09 (grep -n)
- Routing row C2 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/specs/model-routing.md | read 2026-12-09 (grep, line 92)
- C 78th record folder exists | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatC-78th | read 2026-12-09 (ls -d)
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_seatC78_ks2451_k6_seed_and_playwright_oxlint.md | read 2026-12-09 (cat, whole)

COORDINATOR'S STAMP. Written by Wednesday (no drafter) from S 179th's filed draft and C 78th's form; read whole by Wednesday. Model: Sonnet 5.5, routing row C2.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 13:47
