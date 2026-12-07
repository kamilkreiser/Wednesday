# BRIEF: Seat U 37th, Secuura/Blockchain. BUILD seat. KS-1148 items (a) and (b): the missing install and build steps in two GitHub Actions jobs. PLAN QUESTION FIRST, ONE commit, ONE PR into develop, READY FOR GATE, then WAIT.

READ THIS FIRST:
1. THE TOKEN RISK IS THE POINT OF THIS LANE. GitHub may refuse our agent's credential for a push or a PR that changes files under `.github/workflows`. If the push or the PR is refused for that reason: STOP at once, do NOT retry another way, use NO other credential, key or account, and mail the EXACT refusal text. The owner then acts. A refusal is a result, not a fault to work around.
2. You build NOTHING before the coordinator's answer to your plan QUESTION.

CONTEXT: Kam ruled the card below choice a. Two jobs run test code whose prerequisites the job never installs or builds, so they fail whatever the code does. You add the missing steps, nothing else, and prove on GitHub what a PR can. You do not merge: a tier 1 QA gate runs first and the merge may be the owner's. No deploy, nothing posted on Linear.

Marks: [R] read by the drafter 2026-12-08 on GitHub at develop's tip `45e0ad4bbd5d92b739b74ff514c898815a56052b` (saved files in PROVENANCE). [T] the ticket's or card's claim, not the drafter's read. [C] the coordinator's decision.

## CONTEXT RULES
- Read your pane statusline at boot, before each mail and before the push. 70 percent: HANDOVER.md written and current, and your next mail says so. 85 percent: STOP, mail, WAIT. Never start the push hook above 70 percent.
- NO `cd` (absolute paths); zsh rules (no shell word starting with an equals sign); never `rm` (use `mv -n`); never `--no-verify`, no force push, no `--admin`, never `git commit --amend`; keys only inside python; no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control; never pass a count through `head` or `cut`. Read `uptime` before heavy runs; wait while load1 is 24 or more.

## model: claude-opus-5-5
Routing row C3 (a build on a security surface). If your pane's model field does not read Opus 5.5, say so first.

## IDENTITY
Seat U 37th. Record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seat<name>/`. Mail Wednesday only: `[<your pane> -> Wednesday] <KIND> ... (Seat U 37th)`, body line 1 your seat name. Every launcher warning goes VERBATIM into your first mail.

## AUTHORITY
Grant row, `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 11 (card `secuura-grants-reask-after-stop-1206`). EXPIRES: "END OF SUNDAY 2026-12-13". Build-lane words: "build lanes on tickets with real work left, each behind its QA gate". Same row: "NOT RENEWED: the DEPLOY grant (given 2026-11-23) stays DEAD." NOT covered: any deploy; any message to a person; merge; any Linear state change or comment.

RULED BY KAM, NOT YET IN AN ARTEFACT: card `secuura-ks1148-github-checks-red-fix-or-switch-off-1207` = a, ruled 2026-12-08. Option a's detail, verbatim: "One build lane adds the missing install and build steps to the two jobs (KS-1148 items a and b), behind a QA gate. You merge it if the token is still refused on workflow files. The checks that then stay red are listed with their own tickets." Re-read the card at boot, to a file: `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-ks1148-github-checks-red-fix-or-switch-off-1207`; reading differently is a STOP and a mail. The card is a summary: where it differs from the ticket or files, they rule.

## READ ORDER
1. The ticket, WHOLE with all 7 comments, to files: `python3 -I /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-65th/tools/ticket.py KS-1148 <your evidence folder>` (read-only). Report any difference from the drafter's saved copy named in PROVENANCE.
2. THE TWO JOBS below, then the two workflow files at the tip in your own worktree.
3. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/CLAUDE.md`, the PR-flow section (Test Evidence block, QA gate, who merges).
KIT (copy, edit your copies only): send.py, inbox.py, await_answer.py from `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-67th/tools/`; the push tool `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/tools/c65_push.py`, re-keyed to your clone, branch and commit, ServerAliveInterval=30.

## THE TWO JOBS (verify each in your own checkout) [R]
The card names the workflows "pr" and "PR Security Gates" as the two that run on each push to develop. Both do run on a push [R], but KS-1148's two jobs are NOT in those two workflows. They are:

JOB 1 (item a): `.github/workflows/security-scan.yml`, workflow `Security Scanning`, job id `dependency-audit`, job name `Dependency Audit`, lines 65 to 189. Failing step `Audit-contract suites (the gates' own validator)`, lines 150 to 189, running `npm run audit:contract` at line 178, no `continue-on-error`. The job has NO install of any kind (lines 78 to 80 say `npm ci` is not needed for `npm audit`: true for that step, false for this one). Missing: an install of `semver` for `scripts/audit/audit-locks.mjs`; `Blockchain/Dev/scripts/audit/` is a standalone member with its own `package.json` (semver ^7.8.0) and `package-lock.json`. Failing line (run 47909541726, job 146942952994, step 7): `Error [ERR_MODULE_NOT_FOUND]: Cannot find package 'semver' imported from /home/runner/work/Distributed_Secuura/Distributed_Secuura/Blockchain/Dev/scripts/audit/audit-locks.mjs`, then `audit-contract suites are red`; summary `tests 75`, `pass 68`, `fail 7` (the ticket said 59).
TRIGGER: `pull_request` and `workflow_dispatch` only; it does NOT run on a push to develop. A workflow-only PR is not path-ignored, so it runs on your PR.

JOB 2 (item b): `.github/workflows/pr-security-gates.yml`, workflow `PR Security Gates (KS-168)`, job id `code-security-gates`, job name `Code Security Gates`, lines 42 to 102, `working-directory: Blockchain/Dev`. Steps: checkout and setup-node (49 to 54), the lints, `Pin tsx` (97 to 98, a global install), `All shell test suites` (99 to 100, `bash scripts/run-shell-suites.sh`). Missing before line 99: a root `npm ci` in `Blockchain/Dev` and `npm run build -w packages/shared`. Triggers: `pull_request`, `push` to develop, dispatch. Newest push run at the tip: run 47909504439, job 146942819254, step 12 failed. Failing lines: `FAIL — packages/shared is not built (.../Blockchain/Dev/packages/shared/dist/index.js missing) — run: npm run build -w packages/shared` (suite ks949_main_seed_idempotence) and `shell suites: 124 passed, 7 failed, 4 skipped (of 135)`.
NAME TRAP: a job also named `Code Security Gates` sits in `security-scan.yml` (it was `skipped` in the run read). Name every job by workflow file AND job id. The workflow named `pr` is `pr-platform-suites.yml`: NOT one of the two jobs; KS-1154 [T] is not yours.

BEYOND THE TICKET [R]: of the 7 failed suites the ticket names only ks949 (others: blockchain_testing_target_base_follows_the_slot, ks1231, ks1560, package_format_gate, ks1401, ks2366). ks1401 and ks2366 also print `tsx not installed at .../node_modules/.bin/tsx — run: npm ci`: the same missing-install class, so they may go green with the same step. That is a prediction: report what the PR's runs show.
The Dependency Audit log printed `Node.js v26.13.1` (setup-node `lts/*`); you do not change the node version. Do NOT run `npm run build --workspaces` on the runner: the ticket records that the root lock holds only the macOS rollup binary, so two frontend builds fail on Linux (KS-1154) [T]. Build `packages/shared` only.

## A. FIRST ACTS (read-only) AND THE PLAN QUESTION [C]
1. Pane model; card re-read; the ticket read WHOLE to files.
2. `git ls-remote origin refs/heads/develop` to a file. The drafter read `45e0ad4bbd5d`; a different tip is no fault: branch from the tip you read and say both.
3. A FRESH worktree of your own from that tip under `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/` (NOT `s-c67-a`, which another seat uses). The Blockchain `2_Project_Files` checkout is not yours (dirty tree, stale develop ref when read). Record HEAD by `git rev-parse` and `git status --short`.
4. ONE SHORT QUESTION, topic `plan confirmation`: the two jobs (workflow file, job id, line numbers in YOUR checkout); the EXACT steps you will add and where (name, command, working directory, after which step); whether `npm ci` runs with `--ignore-scripts` and why (`security-scan.yml` grants `security-events: write` and `pull-requests: write`, lines 52 to 55: say what an install script could reach); EVERY other check that will STAY red after the change with its owner ticket or "no ticket found" (board search, with your control); your clone HEAD; develop's tip; your statusline; launcher warnings VERBATIM.
5. While the ANSWER is out do read-only work only (board search for owners of the other red suites; newer runs). Re-check the inbox every 3 minutes. NO workflow edit, commit, push or PR before the coordinator's word.

## B. SCOPE [C]
KS-1148 items (a) and (b) ONLY: the missing install and build steps in those two jobs. Each of these is a STOP and a QUESTION: any other workflow change; a change to what the jobs test, to any test or script, or to product code; switching any job or step off or to `continue-on-error`; removing the `Pin tsx` step; any change to branch protection, rulesets or repository settings; any other file under `.github/`. The PR changes exactly the two workflow files.

## C. THE CHANGE, LOCAL CHECKS, THE COMMIT [C]
After the ANSWER: ONE commit on ONE new branch from the tip you read, in your worktree; message `Refs KS-1148: ...`; author and `core.hooksPath=.githooks` per command as earlier seats did; never an amend.
Local checks, on your Mac (name its node and bash versions in every count): in `Blockchain/Dev`: `npm ci`, `npm run build -w packages/shared`, `bash scripts/run-shell-suites.sh` (about eight minutes on the runner); in `Blockchain/Dev/scripts/audit`: `npm ci`, `npm run audit:contract`. Also a YAML parse of both edited files (name the parser) and `git diff --stat` showing two files. These show only that the commands exist and run on macOS: they CANNOT show the Linux runner's result, because a workflow runs only on GitHub. Say in your READY what was and was not proven before the PR existed.

## D. BEFORE THE PUSH, PUSH NOW?, THE PUSH [C]
1. From `<your worktree>/Blockchain/Dev`: `npm --prefix services/originate run generate` (a fresh clone lacks originate's Prisma client; the hook fails without it); rc to a file. The hook's header says it fires only when a push changes `Blockchain/Dev` [R]; this push may skip it: run generate anyway and quote what the hook prints.
2. Mail QUESTION `push now? (Seat U 37th)`: the commit (40-hex) and branch; develop's tip read now and whether it equals your base; that the branch is not on origin (`git ls-remote origin <branch>`); the stat (two files); local results and what they do not prove; the generate rc; your statusline. WAIT.
3. Push only on the coordinator's YES, `ServerAliveInterval=30` on the ssh command, statusline under 70. `git ls-remote origin refs/heads/develop` before the push and after the hook: moved at either read is a QUESTION, never a rebase. Quote the hook verdict verbatim.
4. IF THE PUSH IS REFUSED (for the workflow files or any reason): STOP. No retry; no change of remote, key or account; no `--no-verify`; no splitting the change. Mail QUESTION `push refused (Seat U 37th)` with the exact refusal text and the command (secrets absent). WAIT. A second push uses the same commit, on the coordinator's word only.
5. `git ls-remote origin <branch>` in the same action before saying it landed.

## E. THE PR [C]
ONE PR into develop. Title begins `Refs KS-1148`. NO closing keyword in title or body: none of fix, fixes, fixed, close, closes, closed, resolve, resolves, resolved, and do NOT paste the card's option label (it contains one): write "card id, choice a, the job set-up option". The ticket stays open because other reds stay. Body to a file in your record folder first: a Test Evidence block (touched / ran / NOT run / migrations+config, honest NOT run lines); the two jobs by workflow file and job id; the exact steps added; the card id and choice a; the checks expected to stay red with owners, marked expected until the PR's runs say otherwise. A refusal of the PR for the token: STOP as in D4. After it opens read KS-1148's state (the `Refs` title may move it): report any move, do not undo it.

## F. EVIDENCE ON GITHUB, AND READY FOR GATE [C]
A pull_request run uses the PR's own copy of the workflow, so the edited jobs should run on your PR [T: general GitHub behaviour, untested by the drafter; report what you see]. Poll about every 3 minutes with read-only GET calls as the project's gh identity (`export GH_CONFIG_DIR='/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/.gh-config'`, `env -u GH_TOKEN gh api ...`; check `gh auth status` first). For EACH of the two jobs, named by workflow and job id, report its conclusion and run URL, plus the `tests N / pass / fail` count (audit) and the `shell suites:` line with its FAILED list (gates). A job that now fails for a NEW reason is reported as such with its failing log line: you do NOT fix it here and push no second commit without the coordinator's word.
Then mail `[<your pane> -> Wednesday] READY FOR GATE: KS-1148 CI job set-up (Seat U 37th)`: the PR number; the head sha in 40 hex read from origin in the same action; the two jobs' conclusions with run URLs; the checks still red, each with its owner ticket or "no ticket found"; local results; what was NOT proven; the hook verdict verbatim. NOT ESTABLISHED: whether the same result holds on a push to develop after a merge (the audit workflow does not run on pushes). Then HANDOVER.md in your record folder (PR number, head, evidence paths) and WAIT. You do NOT merge: a tier 1 QA gate runs first and the merge may be the owner's. Wrap on Wednesday's word.

## STOP (mail a QUESTION, do not decide)
Any item in B; the token or credential refusal (D4, E); develop moved at a push read; a card reading differently; any test, script or product file that would need to change for a job to pass; a job needing more than an install and a `packages/shared` build; any deploy. A HOLD mail stops you at the next step.

## NOT YOURS
The other red suites and their tickets; KS-1154; the "Actions retired" wording in the repo's docs and job comments (the runs contradict it [R]); any Linear write.

PROVENANCE:
- Job 2 lines, steps, triggers, name trap | /private/tmp/claude-501/s/360736949180/scratchpad/wf/pr-security-gates.yml | read 2026-12-08
- Job 1 lines, step, triggers, permissions | /private/tmp/claude-501/s/360736949180/scratchpad/wf/security-scan.yml | read 2026-12-08
- Workflow named pr is this file | /private/tmp/claude-501/s/360736949180/scratchpad/wf/pr-platform-suites.yml | read 2026-12-08
- Newest runs and conclusions | /private/tmp/claude-501/s/360736949180/scratchpad/runs_list.txt | read 2026-12-08
- Job ids and failing step numbers | /private/tmp/claude-501/s/360736949180/scratchpad/jobs_list.txt | read 2026-12-08
- Gates log, FAILED list, tsx and shared lines | /private/tmp/claude-501/s/360736949180/scratchpad/log_gates.txt | read 2026-12-08
- Audit log, semver line, counts, node v26.13.1 | /private/tmp/claude-501/s/360736949180/scratchpad/log_audit.txt | read 2026-12-08
- KS-1148 description, items a and b | /private/tmp/claude-501/s/360736949180/scratchpad/ks1148/KS-1148_live_description.md | read 2026-12-08
- KS-1148 seven comments, KS-1154 rollup note | /private/tmp/claude-501/s/360736949180/scratchpad/ks1148/KS-1148_live_comments.md | read 2026-12-08
- KS-1148 state Backlog, priority 2 | /private/tmp/claude-501/s/360736949180/scratchpad/ks1148/KS-1148_live.json | read 2026-12-08
- Audit package.json, semver | /private/tmp/claude-501/s/360736949180/scratchpad/audit_package.json | read 2026-12-08
- Card text, option a verbatim | /private/tmp/claude-501/s/360736949180/scratchpad/card_ks1148.txt | read 2026-12-08
- Read-only ticket reader, run by the drafter | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-65th/tools/ticket.py | read 2026-12-08
- Pre-push hook header, Blockchain/Dev trigger | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c67-a/.githooks/pre-push | read 2026-12-08
- Grant row line 11 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-08
- Form of the model brief | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC68_ks1831_pr1_table_probe_push_and_raise.md | read 2026-12-08
- PR flow, Test Evidence, QA gate | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/CLAUDE.md | read 2026-12-08
- Push tool c65_push.py listed | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/tools | read 2026-12-08
- Kit tools listed | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-67th/tools | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 08:21
