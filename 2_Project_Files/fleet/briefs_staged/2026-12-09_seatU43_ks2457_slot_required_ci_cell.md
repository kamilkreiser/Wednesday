# BRIEF: Seat U 43rd, Secuura/Blockchain. BUILD seat. KS-2457: the first no-slot refusal cell of the Playwright unit suite runs with the runner's CI variable still set, so it fails on CI. PLAN QUESTION FIRST, ONE commit, ONE PR into develop, READY FOR GATE, then WAIT.

READ THIS FIRST:
1. The change is TEST-ONLY: `systemTest/playwright/tests-unit/slot-required.test.ts`. Any other file is a STOP and a QUESTION, above all `systemTest/playwright/config/slotRequired.ts` (the guard itself: KS-1016's rule; you do not change what it lets through), any workflow under `.github/`, and `systemTest/performance/` (Seat C 79th's lane, KS-2456, running in parallel: file-disjoint by this rule).
2. You build NOTHING before the coordinator's answer to your plan QUESTION.

CONTEXT: Kam ruled the card below choice a. After PR 2325 the Playwright job reaches the unit suite and stops there, 4 of 455 failing. One of the four is this ticket's cell; the other three are KS-2211's (NOT YOURS). You fix this one cell's set-up and prove it locally and on the PR's run. You do not merge: a tier 1 QA gate runs first.

Marks: [T] the ticket's claim (Seat S 179th's read, filed as KS-2457; not re-read by the coordinator at the code). [H] hypothesis. [C] the coordinator's decision. You read every [T] line at the code before it enters your plan.

## CONTEXT RULES
- Read your pane statusline at boot, before each mail and before the push. 70 percent: HANDOVER.md written and current, and your next mail says so. 85 percent: STOP, mail, WAIT. Never start the push hook above 70 percent.
- NO `cd` (absolute paths); zsh rules (no shell word starting with an equals sign); never `rm` (use `mv -n`); never `--no-verify`, no force push, no `--admin`, never `git commit --amend`; keys only inside python; no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control; never pass a count through `head` or `cut`. Read `uptime` before heavy runs; wait while load1 is 24 or more.

## model: claude-sonnet-5-5
Routing row C2 (a build that fails the local predicate, not decision-shaped, not auth-design, not a destroying path: one test file). If your pane's model field does not read Sonnet 5.5, say so first.

## IDENTITY
Seat U 43rd. Record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatU-43rd/`. In `5_Project_History/history.md`: `/usr/bin/grep -a -i -c 'seat u 42nd'` non-zero is your control; `seat u 43rd` must count 0 and no `seatU-43rd` folder may exist: otherwise STOP and mail. Mail Wednesday only: `[<your pane> -> Wednesday] <KIND> ... (Seat U 43rd)`, body line 1 your seat name. Every launcher warning goes VERBATIM into your first mail.

## AUTHORITY
Grant row, `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 15 (card `secuura-grants-reask-after-stop-1206`). EXPIRES: "END OF SUNDAY 2026-12-13". Build-lane words: "build lanes on tickets with real work left, each behind its QA gate". NOT covered: any deploy; any message to a person; merge; any Linear state change or comment.

RULED BY KAM, NOT YET IN AN ARTEFACT: card `secuura-develop-four-red-ci-jobs-fix-1208` = a, label "File the tickets and fix". Re-read the card at boot, to a file: `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-develop-four-red-ci-jobs-fix-1208`; quote its ruling line and option a's detail in your first mail. [C] THIS BRIEF HOLDS THE MERGE BACK: you do not merge; the QA gate runs first and Wednesday gives the word. Reading the card differently is a STOP and a mail.

## READ ORDER
1. The ticket, WHOLE with all comments, to files: `python3 -I /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-65th/tools/ticket.py KS-2457 <your evidence folder>` (read-only).
2. At develop's tip in your own worktree: `systemTest/playwright/tests-unit/slot-required.test.ts` whole; `systemTest/playwright/config/slotRequired.ts` around `assertSlotNamedForLocalTarget`; `systemTest/playwright/tests-unit/helpers/child-env.ts`.
3. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/CLAUDE.md`, the PR-flow section.
KIT (copy, edit your copies only): send.py, inbox.py, await_answer.py, poll_jobs.py from `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-37th/tools/` (re-key to Seat U 43rd; a job log needs `gh api --allow-escape-sequences`); the push tool `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/tools/c65_push.py`, re-keyed to your clone, branch and commit, ServerAliveInterval=30.

## THE CELL [T]
Develop `8442581e69de45b1968aaf9a06cff3dfed122bd2`, run 48200168017, job 147952640920 "Playwright suite", step 8 (unit suite): 455 tests, 4 fail. This ticket's cell: "refuses every slot's gateway when no slot is named, naming both forms of the slot command"; log line 913 `Missing expected exception: slot 1`, at `slot-required.test.ts` line 51. Cause as read by gate 454 from the code, NOT reproduced: an `afterEach` (line 42) deletes `CI` and the slot variables, the file has no `beforeEach`, and the guard (`slotRequired.ts` lines 86-87) returns without throwing when CI is set; GitHub runners set `CI=true` [H: GitHub default, the log does not print it]. Gate 454's proposal, not run: a `beforeEach` that clears the same variables as the `afterEach`.

## A. FIRST ACTS (read-only) AND THE PLAN QUESTION [C]
1. Pane model; card re-read; the ticket read WHOLE to files.
2. `git ls-remote origin refs/heads/develop` to a file. I read `8442581e69de45b1968aaf9a06cff3dfed122bd2` from Seat K 118th's merge and GitHub; a different tip is no fault: branch from the tip you read and say both. If a newer develop already clears CI before this cell, STOP and mail.
3. A FRESH worktree of your own from that tip under `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/`. Record HEAD by `git rev-parse` and `git status --short`.
4. REPRODUCE FIRST, locally: run the unit suite file with `CI=true` set in the environment, and again without it; both rc and the failing cell names to files. If `CI=true` does NOT make slot 1 fail locally, the ticket's cause is not established: STOP and mail with both outputs.
5. ONE SHORT QUESTION, topic `plan confirmation`: the reproduction (both runs, rc, cell names); the EXACT lines you add and where; which other cells in the file rely on `CI` or the slot variables coming from outside (read every cell), and what your change does to each; how restoring the environment after the file is handled; clone HEAD; develop's tip; statusline; launcher warnings VERBATIM.
6. While the ANSWER is out do read-only work only. Re-check the inbox every 3 minutes.

## B. THE CHANGE, LOCAL CHECKS, THE COMMIT [C]
After the ANSWER: ONE commit on ONE new branch from the tip you read; message `Refs KS-2457: ...`; author and `core.hooksPath=.githooks` per command as earlier seats did; never an amend. Local: the same two runs (with and without `CI=true`), the cell passing in both, the full unit suite file count before and after (name node version). The three KS-2211 cells will still fail: say so with their names.

## C. PUSH [C]
1. Mail QUESTION `push now? (Seat U 43rd)`: commit (40-hex) and branch; develop's tip read now and whether it equals your base; the stat; local results and what they do not prove; statusline. WAIT for YES. Push with `ServerAliveInterval=30`, statusline under 70; `git ls-remote origin refs/heads/develop` before the push and after the hook: moved is a QUESTION, never a rebase. `git ls-remote origin <branch>` in the same action before saying it landed. If the pre-push hook needs originate's Prisma client, run `npm --prefix services/originate run generate` from `<your worktree>/Blockchain/Dev` first, rc to a file.
2. IF REFUSED: STOP. No retry; no change of remote, key or account; no `--no-verify`. Mail the exact text. WAIT.

## D. THE PR AND READY FOR GATE [C]
ONE PR into develop. Title begins `Refs KS-2457`. NO closing keyword in title or body (fix, fixes, fixed, close, closes, closed, resolve, resolves, resolved); do not paste the card's option label: write "card id, choice a, the file-and-repair option". Body to a file first: Test Evidence block (touched / ran / NOT run / migrations+config); the reproduction; the exact lines; checks expected to stay red with owners (KS-2211 cells, KS-2405, KS-2450, KS-2456). After it opens read KS-2457's state: report any move, do not undo it.
Poll about every 3 minutes with read-only GETs as the project's gh identity (`export GH_CONFIG_DIR='/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/.gh-config'`, `env -u GH_TOKEN gh api ...`; `gh auth status` first). Playwright job: this cell's name absent from the failures (log line), the unit count, and whether steps 9-11 still skip. A NEW failure is reported with its log line: fix nothing, push no second commit without the coordinator's word.
Then mail `[<your pane> -> Wednesday] READY FOR GATE: KS-2457 slot-required CI cell (Seat U 43rd)`: PR number; head sha (40 hex, read from origin in the same action); the job's conclusion and run URL; checks still red with owner; local results; what was NOT proven. NOT ESTABLISHED: the result on a push to develop after a merge. Then HANDOVER.md in your record folder and WAIT. You do NOT merge.

## STOP (mail a QUESTION, do not decide)
Any item in READ THIS FIRST; the reproduction failing to reproduce; develop moved at a push read; a card reading differently; a change needing a second file. A HOLD mail stops you at the next step.

## NOT YOURS
KS-2211 (the limiter cells and the slot-independence cell); KS-2456 (Seat C 79th); KS-2405; KS-2450; the guard's behaviour; any Linear write; any deploy.

I did not read: the test file, the guard, child-env.ts, the job log or the ticket on the board. Every [T] line is S 179th's filed draft, which cites gate 454.

PROVENANCE:
- The cell, log lines, cause, gate 454 proposal | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatS-179th/drafts/T2_body.md | read 2026-12-09 (cat, whole)
- KS-2457 filed from that draft | /Volumes/DevMASTER/WEDNESDAY/0_Brain/daily/2026-12-09.md | read 2026-12-09 (the 12:27 entry)
- develop = S2 8442581e69de | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/STATE-wednesday.md | read 2026-12-09 (wake pack part c)
- Grant row line 15 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-09 (grep -n)
- Kit tool paths | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-37th/tools/send.py | read 2026-12-09 (ls)
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_seatC78_ks2451_k6_seed_and_playwright_oxlint.md | read 2026-12-09 (cat, whole)

COORDINATOR'S STAMP. Written by Wednesday (no drafter) from S 179th's filed draft and C 78th's form; read whole by Wednesday. Model: Sonnet 5.5, routing row C2.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 13:46
