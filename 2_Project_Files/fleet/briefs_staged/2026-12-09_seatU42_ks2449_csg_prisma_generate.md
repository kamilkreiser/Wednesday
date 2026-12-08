# BRIEF: Seat U 42nd, Secuura/Blockchain. BUILD seat. KS-2449: add ONE step to the Code Security Gates job so the ks2366 suite can run. PLAN QUESTION FIRST, ONE commit, ONE PR into develop, READY FOR GATE, then WAIT.

READ THIS FIRST:
1. You change ONE file, `.github/workflows/pr-security-gates.yml`, and add ONE step. If the push or the PR is refused for touching `.github/workflows`: STOP at once, do NOT retry another way, use NO other credential, key or account, and mail the EXACT refusal text. A refusal is a result, not a fault to work around. (U 37th's push of a workflow change and PR 2316 went through on 7 Dec [R]; no promise for today.)
2. You build NOTHING before the coordinator's answer to your plan QUESTION.

CONTEXT: Kam ruled the card below choice a. The job `code-security-gates` runs the repo's shell suites, and the suite `ks2366_legacy_cert_anchor_repair.test.sh` refuses to start because originate's Prisma client was never generated. The ticket's fix is one command. You add that step and prove on GitHub what a PR can. You do not merge: a tier 1 QA gate runs first. No deploy, nothing posted on Linear.

Marks: [R] read by the drafter 2026-12-09 on GitHub at develop's tip `22134757e9233fba802a531337a2f93b86106732` (PR 2323; saved files in PROVENANCE). [T] the ticket's or a handover's claim, not the drafter's read. [H] hypothesis. [C] the coordinator's decision. Line numbers are counted at that tip, not at the ticket's `84fb5513b6fa`.

## CONTEXT RULES
- Read your pane statusline at boot, before each mail and before the push. 70 percent: HANDOVER.md written and current, and your next mail says so. 85 percent: STOP, mail, WAIT. Never start the push hook above 70 percent.
- NO `cd` (absolute paths); zsh rules (no shell word starting with an equals sign); never `rm` (use `mv -n`); never `--no-verify`, no force push, no `--admin`, never `git commit --amend`; keys only inside python; no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control; never pass a count through `head` or `cut`. Read `uptime` before heavy runs; wait while load1 is 24 or more.

## model: claude-opus-5-5
Routing row C3 (a build on a security surface: this job exists to check for vulnerabilities, and a step added to it runs code from the repo's dependencies). If your pane's model field does not read Opus 5.5, say so first.

## IDENTITY
Seat U 42nd. Record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatU-42nd/`. Mail Wednesday only: `[<your pane> -> Wednesday] <KIND> ... (Seat U 42nd)`, body line 1 your seat name. Every launcher warning goes VERBATIM into your first mail.

## AUTHORITY
Grant row, `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 15 (card `secuura-grants-reask-after-stop-1206`). EXPIRES: "END OF SUNDAY 2026-12-13". Build-lane words: "build lanes on tickets with real work left, each behind its QA gate". Same row: "NOT RENEWED: the DEPLOY grant (given 2026-11-23) stays DEAD." NOT covered: any deploy; any message to a person; merge; any Linear state change or comment.

RULED BY KAM, NOT YET IN AN ARTEFACT: card `secuura-develop-four-red-ci-jobs-fix-1208` = a, ruled 2026-12-09 07:54:19. Option a's label: "File the tickets and fix". Detail verbatim: "A board seat files three tickets (the two gate suites; Akto pin; k6 and Playwright wiring) plus one for the ks1560 flake. Build lanes fix each behind its QA gate, and they merge under the standing grant." [R: the card shows it as delivered to the board seat's brief, so this section is the build lane's copy.] The card says the lanes merge under the standing grant. [C] THIS BRIEF HOLDS THE MERGE BACK: you do not merge. The QA gate runs first and Wednesday gives the word. Re-read the card at boot, to a file: `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-develop-four-red-ci-jobs-fix-1208`; reading differently is a STOP and a mail. The card is a summary: where it differs from the ticket or files, they rule.

## READ ORDER
1. The ticket, WHOLE with all comments, to files: `python3 -I /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-65th/tools/ticket.py KS-2449 <your evidence folder>` (read-only). Report any difference from the drafter's saved copy in PROVENANCE.
2. THE JOB below, then the workflow file at the tip in your own worktree.
3. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/CLAUDE.md`, the PR-flow section (Test Evidence block, QA gate, who merges).
4. Seat U 41st's diagnosis, `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-41st/HANDOVER.md` finding 1 (ks2366) and its logs `evidence/repro_ks2366_before.log`, `evidence/repro_ks2366_generate.log`, `evidence/repro_ks2366_after_generate.log`.
KIT (copy, edit your copies only): send.py, inbox.py, await_answer.py from `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-37th/tools/` (U 37th's keyed copies; re-key to Seat U 42nd), poll_jobs.py from the same folder (it cannot download logs: use `gh api --allow-escape-sequences` for a job log); the push tool `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/tools/c65_push.py`, re-keyed to your clone, branch and commit, ServerAliveInterval=30.

## THE JOB [R]
`.github/workflows/pr-security-gates.yml`, workflow `PR Security Gates (KS-168)`, job id `code-security-gates`, job name `Code Security Gates`, lines 42 to 110, `working-directory: Blockchain/Dev` (lines 45 to 47). Triggers (lines 34 to 39): `pull_request` into develop or main, `push` to develop, `workflow_dispatch`. No `permissions:` key in the file (a count of `^permissions` is 0; positive control: the same count in `security-scan.yml` finds it at line 52), so the job runs on the repository's default token rights.

WHAT IS ALREADY THERE (do not duplicate): U 37th's KS-1148 PR 2316 merged on 8 Dec as `2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3` and added to this file, +8 -0, these steps [R]:
- lines 97 to 98: `Pin tsx for the shell suites (KS-1078 ...)`, `npm install --global --no-audit --no-fund tsx@4.23.12` (older, kept);
- lines 103 to 104: `Install the workspace (KS-1148)`, `npm ci --ignore-scripts --no-audit --no-fund`;
- lines 105 to 106: `Build packages/shared (KS-1148)`, `npm run build -w packages/shared`;
- lines 107 to 108: `All shell test suites (KS-666 / KS-731 - globbed, not listed)`, `bash scripts/run-shell-suites.sh`;
- lines 109 to 110: `No port crossover ...`, `node scripts/check-port-crossover.mjs`.
A search of the file for `generate` and `prisma` finds nothing [R: count 0; positive control: `npm ci` is found in the same file]. So the KS-2449 step is NOT on develop at the tip.

THE FAILURE at the tip [R]: run 48177563634, job 147871545481 (`Code Security Gates`, conclusion failure, failing step 14 `All shell test suites`). Log line 1746: `FAIL - originate's Prisma client is not generated - run: npm --prefix services/originate run generate`; line 1747: `0 passed, 1 failed (of 212 cells) - aborted`. The suite refuses at `Blockchain/Dev/scripts/__tests__/ks2366_legacy_cert_anchor_repair.test.sh` line 107 (a FAIL by design; it tests for `services/originate/node_modules/.prisma/client/default.js`). The summary at log line 4339: `shell suites: 133 passed, 2 failed, 1 skipped (of 136)`, with `FAILED:` lines for `ks2366_legacy_cert_anchor_repair.test.sh` and `systemTest/__tests__/package_format_gate.test.sh`.

THE COMMAND [R]: `services/originate/package.json` line 13 has `"generate": "node ../../scripts/prisma-generate.cjs"`. `Blockchain/Dev/package.json` lists `services/*` as workspaces (lines 6 to 10), and `Blockchain/Dev/.npmrc` sets `ignore-scripts=true` and `engine-strict=true`, so the install never generates the client. The script `Blockchain/Dev/scripts/prisma-generate.cjs` copies the schema into originate's `node_modules`, runs originate's own `prisma generate` on it, then checks the client is there (its header). Run from the job's `Blockchain/Dev` directory, the ticket's command is `npm --prefix services/originate run generate`.

PROOF: only [T] U 41st's local run (before the command the suite aborts, after it 212 passed, 0 failed). NOT run by anyone: the step on a Linux runner. The ticket's "Not run: PostgreSQL 18" does not hold for CI: the runner's log shows `postgres (PostgreSQL) 18.7 ... /usr/lib/postgresql/18/bin` at line 1745 [R], so the suite gets past its SKIP check.

THE TWIN [R]: `.github/workflows/security-scan.yml`, job id `code-security-gates`, same name, lines 454 to 506, `if: github.event_name != 'pull_request'` (459): dispatch or schedule only. It runs the shell suites (504) with NO install, build or generate step; its comment (450 to 453) says to keep the two lists in sync, and PR 2316 did not mirror its steps there. NAME TRAP: say workflow file AND job id every time.

## A. FIRST ACTS (read-only) AND THE PLAN QUESTION [C]
1. Pane model; card re-read; the ticket read WHOLE to files.
2. `git ls-remote origin refs/heads/develop` to a file. The drafter read `22134757e9233fba802a531337a2f93b86106732`; a different tip is no fault: branch from the tip you read and say both. If a newer develop already holds a `generate` step, STOP and mail: the ticket is then done.
3. A FRESH worktree of your own from that tip under `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/`. The Blockchain `2_Project_Files` checkout is not yours. Record HEAD by `git rev-parse` and `git status --short`.
4. ONE SHORT QUESTION, topic `plan confirmation`: the job (workflow file, job id, line numbers in YOUR checkout); the EXACT step you will add (name, command, working directory) and where; why that place; whether `prisma generate` fetches anything from the network on a runner with `ignore-scripts` in force and what it could reach (the job runs on the default token rights and no `permissions:` key, and its purpose is checking for vulnerabilities: say what the step runs and from where) [H, not read by the drafter]; EVERY check that will STAY red after the change with its owner ticket or "no ticket found" (board search with an exact-match tool and a control; U 37th's `board_exact.py` passed its control, its `board_search.py` is fuzzy and failed it); your clone HEAD; develop's tip; your statusline; launcher warnings VERBATIM.
5. While the ANSWER is out do read-only work only. Re-check the inbox every 3 minutes. NO workflow edit, commit, push or PR before the coordinator's word.

## B. SCOPE [C]
ONE step in ONE job of ONE file. Each of these is a STOP and a QUESTION: a second step or file; mirroring the step into `security-scan.yml` (the twin above; the PR changes exactly `pr-security-gates.yml`); any change to what a job tests, to any test, script or product file; `continue-on-error`; removing or moving the `Pin tsx` step; the node version; any change to branch protection, rulesets or repository settings; any other file under `.github/`.

## C. THE CHANGE, LOCAL CHECKS, THE COMMIT [C]
After the ANSWER: ONE commit on ONE new branch from the tip you read; message `Refs KS-2449: ...`; author and `core.hooksPath=.githooks` per command as earlier seats did; never an amend. Local checks on your Mac (name node and bash versions): in `Blockchain/Dev` `npm ci`, `npm run build -w packages/shared`, `npm --prefix services/originate run generate` (rc to a file), then `bash Blockchain/Dev/scripts/__tests__/ks2366_legacy_cert_anchor_repair.test.sh` with its cell count; a YAML parse of the edited file (name the parser); `git diff --stat` showing ONE file. These show only that the commands run on macOS: they CANNOT show the Linux runner's result.

## D. PUSH [C]
1. From `<your worktree>/Blockchain/Dev`: `npm --prefix services/originate run generate`, rc to a file (the pre-push hook fails without the client). The hook fires only when a push changes `Blockchain/Dev` [R: U 37th's brief]; a workflow-only push may skip it (U 37th's printed no hook line): quote what it prints.
2. Mail QUESTION `push now? (Seat U 42nd)`: commit (40-hex) and branch; develop's tip read now and whether it equals your base; branch not on origin; the stat; local results and what they do not prove; generate rc; statusline. WAIT for YES. Push with `ServerAliveInterval=30`, statusline under 70; `git ls-remote origin refs/heads/develop` before the push and after the hook: moved is a QUESTION, never a rebase. `git ls-remote origin <branch>` in the same action before saying it landed.
3. IF REFUSED (workflow file or any reason): STOP. No retry; no change of remote, key or account; no `--no-verify`. Mail QUESTION `push refused (Seat U 42nd)` with the exact text. WAIT.

## E. THE PR [C]
ONE PR into develop. Title begins `Refs KS-2449`. NO closing keyword in title or body (fix, fixes, fixed, close, closes, closed, resolve, resolves, resolved), and do NOT paste the card's option label: write "card id, choice a, the file-and-repair option". Body to a file in your record folder first: Test Evidence block (touched / ran / NOT run / migrations+config); the job by file and job id; the exact step; the card id and choice a; checks expected to stay red with owners (expected until the runs say otherwise); the twin job named as not changed. After it opens read KS-2449's state (the `Refs` title may move it, as it did KS-1148 on U 37th's PR): report any move, do not undo it.

## F. EVIDENCE AND READY FOR GATE [C]
A pull_request run uses the PR's own copy of the workflow [T: PR 2316's runs did, per U 37th's HANDOVER]. Poll about every 3 minutes with read-only GETs as the project's gh identity (`export GH_CONFIG_DIR='/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/.gh-config'`, `env -u GH_TOKEN gh api ...`; `gh auth status` first; a job log needs `--allow-escape-sequences`). For `pr-security-gates.yml` / `code-security-gates` report: conclusion, run URL, the ks2366 suite's own line (`N passed, M failed (of 212 cells)`), the `shell suites:` line with its FAILED list, and whether the `generate` step printed any download or network line. [H] The job stays red on `package_format_gate` (U 41st: a real gate defect on Linux; U 37th's handover lists it under KS-2405 [T]) and may show flaky `ks1560` (9 of 15 readable runs [T]): expected. A NEW failure is reported with its log line: you fix nothing and push no second commit without the coordinator's word.
Then mail `[<your pane> -> Wednesday] READY FOR GATE: KS-2449 Prisma generate step (Seat U 42nd)`: PR number; head sha (40 hex, read from origin in the same action); the job's conclusion and run URL; the ks2366 line; checks still red with owner or "no ticket found"; local results; what was NOT proven; the hook verdict verbatim. NOT ESTABLISHED: the result on a push to develop after a merge. Then HANDOVER.md in your record folder and WAIT. You do NOT merge. Wrap on Wednesday's word.

## STOP (mail a QUESTION, do not decide)
Any item in B; the token or credential refusal (D4, E); develop moved at a push read; a card reading differently; any test, script or product file that would need to change for the suite to pass; a step needing more than the one command; a network fetch by the step that you cannot name; any deploy. A HOLD mail stops you at the next step.

## NOT YOURS
`package_format_gate` and `ks1560` and their tickets; KS-2405; KS-2422 (the same missing client in the pre-push hook, not CI [T: ticket]); the twin job in `security-scan.yml`; the "Actions retired" wording in job comments (the runs contradict it [R]); any Linear write.

PROVENANCE:
- Develop tip 22134757e9233fba802a531337a2f93b86106732, PR 2323 | GET repos/Secuura/Distributed_Secuura/commits/develop | read 2026-12-09
- pr-security-gates.yml at the tip (job 42 to 110; no generate or prisma) | /private/tmp/claude-501/s/201108108546/scratchpad/wf2/pr-security-gates.yml | read 2026-12-09
- PR 2316 merged as 2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3; files and additions | GET repos/Secuura/Distributed_Secuura/pulls/2316 and pulls/2316/files | read 2026-12-09
- U 37th: push without refusal, KS-1148 moved on PR link, red suites list, kit tools | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-37th/HANDOVER.md | read 2026-12-09
- Twin job security-scan.yml lines 450 to 506 | /private/tmp/claude-501/s/201108108546/scratchpad/wf3/security-scan.yml | read 2026-12-09
- Failing job log (Prisma line 1746, postgres 1745, 0 of 212, shell suites 133 of 136) | /private/tmp/claude-501/s/201108108546/scratchpad/wf3/log_csg.txt (job 147871545481, run 48177563634) | read 2026-12-09
- ks2366 suite precondition line 107 | /private/tmp/claude-501/s/201108108546/scratchpad/wf3/ks2366.sh | read 2026-12-09
- Workspaces and .npmrc, originate generate script | /private/tmp/claude-501/s/201108108546/scratchpad/wf3/dev_pkg.json | read 2026-12-09
- KS-2449 (read at 84fb5513b6fa), KS-2450, KS-2451 | /private/tmp/claude-501/s/201108108546/scratchpad/ks/out.json | read 2026-12-09
- U 41st diagnosis, finding 1 (local 212 of 212) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-41st/HANDOVER.md | read 2026-12-09
- Card ruling choice a | bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-develop-four-red-ci-jobs-fix-1208 | read 2026-12-09
- Grant row line 15 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-09
- Form of the model brief | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatU37_ks1148_ci_job_setup_fix.md | read 2026-12-09
- Ticket reader and push tool | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-65th/tools/ticket.py and /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/tools/c65_push.py | read 2026-12-09
- PR flow, Test Evidence, QA gate | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/CLAUDE.md | read 2026-12-09

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 10:15
