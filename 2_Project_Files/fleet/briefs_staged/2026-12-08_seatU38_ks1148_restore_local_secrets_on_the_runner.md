# BRIEF: Seat U 38th, Secuura/Blockchain. BUILD seat. ONE problem: make restore_local_secrets.test.sh pass on the Linux runner with the workspace install present, as a SECOND commit on PR 2316's branch, WITHOUT weakening the suite and without removing the new CI steps. PLAN QUESTION FIRST, the fix, READY FOR GATE, then WAIT.

READ THIS FIRST:
1. You change NOTHING before the coordinator's answer to your plan QUESTION. Cause-finding before it is read-only.
2. A refusal of any kind (hook, origin, GitHub, the token) is a STOP and a QUESTION. No retry, no other credential or route.

CONTEXT: PR 2316 (into develop) holds ONE commit b13df8c34903400614032a941aec9f8becce892f on branch feature/ks-1148-ci-runner-environment-gaps-one-class-two (parent and base 45e0ad4bbd5d92b739b74ff514c898815a56052b; 2 workflow files, +17 -0). Dependency Audit went green. Code Security Gates still fails four shell suites. Three are owned elsewhere: ks2366 (KS-1148 as ruled, no generate step), ks1560 and package_format_gate (KS-2405). THE FOURTH IS NEW AND CAUSED BY THIS CHANGE: Blockchain/Dev/scripts/__tests__/restore_local_secrets.test.sh, "Results: 417 passed, 4 failed" on the runner. Four cells want exit 3 and get 127 (docker absent, and compose's reader absent, each with its message cell). The block prints six "ln: failed to create symbolic link '.../Blockchain/Dev/node_modules/node_modules': Already exists". It was not FAILED on develop's tip (no node_modules there). Wednesday ruled: in scope, fixed BEFORE any gate, by you. Cause NOT established.

## model: `claude-opus-5-5`

## CONTEXT RULES
- Read your pane statusline (never a token counter) at boot, at the plan, before each mail and before the push. Put a STATUS line in the plan. Do NOT start the push at 70 or more. At 82 or more: HANDOVER.md, one STATUS mail, stop.
- NO `cd` (absolute paths); zsh rules (no shell word starting with an equals sign); never `rm` (use `mv -n`); never `--no-verify`, no force push, no `--admin`, never `git commit --amend`; keys only inside python; no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control; never pass a count through `head` or `cut`.

## IDENTITY
Seat U 38th, lane Secuura/Blockchain-U. Record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatU-38th/`. Mail Wednesday only. `[Secuura/Blockchain-U -> Wednesday] <KIND> ... (Seat U 38th)`, body line 1 `Seat U 38th`. Launcher warnings go VERBATIM into your first mail.

## AUTHORITY
Grant row, `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 11 (card `secuura-grants-reask-after-stop-1206`). EXPIRES: "END OF SUNDAY 2026-12-13". Build-lane words: "build lanes on tickets with real work left, each behind its QA gate". NOT renewed: the DEPLOY grant stays DEAD. NOT covered: any deploy; any message to a person; merge; any Linear state change or comment.

RULED BY KAM, NOT YET IN AN ARTEFACT: card `secuura-ks1148-github-checks-red-fix-or-switch-off-1207` = a, "Fix the job set-up", is already in U 37th's brief and covers the second commit; none other lands here. Re-read the card at boot to a file: `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-ks1148-github-checks-red-fix-or-switch-off-1207`. Reading differently is a STOP.

## READ ORDER
1. U 37th's HANDOVER, WHOLE: `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-37th/HANDOVER.md`. Its last section is for you.
2. In that folder: `evidence/gates_restore_local_secrets_block.txt`, then by search the job log `evidence/joblog_pr-security-gates_147008148017.txt`.
3. The suite (850 lines) and the script (560 lines) in your clone: `Blockchain/Dev/scripts/__tests__/restore_local_secrets.test.sh`, `Blockchain/Dev/scripts/restore-local-secrets.sh`.
4. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/CLAUDE.md`, PR-flow section.
5. KS-1977 (Backlog, restore-local-secrets.sh hides the PATH refusal): read it ONLY if your launcher gives you a board read path; otherwise say you did not.
KIT: copy send.py, inbox.py, await_answer.py from U 37th's `tools/` to your own `tools/` and re-key to Seat U 38th. Counted edits, kept diff, never edit U 37th's copies. Make your OWN copy of its c65_push.py the same way: re-key its record path, clone, branch and the fixed HEAD to your new commit; keep `ServerAliveInterval=30`.

## A. FIRST ACTS (read-only)
1. Pane model; card re-read; HANDOVER read whole.
2. CLONE: continue in `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-u37-a` ONLY if you prove read-only that `git status --short` is empty and `git rev-parse HEAD` is b13df8c34903 (the HANDOVER does not say clean for the final state). If not, make a fresh full clone by U 37th's method (your own worktree under `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/`, from origin's branch head). Say which and why.
3. `git ls-remote origin` for the branch and for develop, to a file. The branch must read b13df8c34903. A different head or a moved develop is a QUESTION first.

## B. CAUSE-FINDING, THEN THE PLAN QUESTION
Read-only, then ONE mail: `[Secuura/Blockchain-U -> Wednesday] QUESTION: plan, restore_local_secrets on the runner (Seat U 38th)`. Then WAIT (inbox every 3 minutes). The plan holds:
1. REPRODUCTION of the four cells on your Mac. The state that matters: node_modules present in Blockchain/Dev before the suite, plus whatever else differs on the runner (Linux layout, GNU tools, where docker sits on PATH). Say what you changed to get the red. If you cannot get it locally, say so and give the job-log evidence instead.
2. CAUSE, with the line (suite or script) and the measured fact (a printed PATH, an exit code, a command not found).
3. THE SMALLEST FIX, and WHERE it sits (fixture, script under test, or workflow), and why there.
4. REAL FAULT OR NOT: does the script under test have a fault a user would meet (127 where it should refuse with 3), or is only the fixture wrong? If the script is at fault, say so plainly: KS-1977 may be the same fault.
5. THE ln LINES: which call makes a second link into a directory that holds the first; symptom, cause or noise; whether any link was written INSIDE the real Blockchain/Dev/node_modules (read-only look).
6. Your proof plan (D); clone HEAD and status; develop's tip; statusline; launcher warnings; KS-1977 read or not.

THE DRAFTER'S READ IS NOT FACT. Hypotheses to test [H], none was run:
- Suite 373 to 378: `path_without` drops EVERY PATH directory holding the program; lines 379, 384 and 649 use it for docker. On Linux docker may sit in /usr/bin, dropping /usr/bin (and /bin if linked).
- Suite 109: `run` starts the script as `env -i ... PATH="$PATH" ... bash`. With no bash on that PATH, `env` exits 127 before the script starts: that fits 127 with .env unchanged and the message cells "no".
- Suite 50 to 53: the suite exits 0 with SKIP when dotenv is not installed. That would explain develop's run: the suite never ran its cells there.
- Script 256 to 262: after the node check it uses `head` and `tr`, then tests for docker. With those missing the message could differ from "docker is not on PATH" even once bash is found.
- Suite 95: `ln -s` with no `-n`; GNU ln follows an existing link to a directory, BSD ln differs.

## C. SCOPE AND NOT COVERED
IN: one fix, fewest lines, so the suite passes on the runner with node_modules present AND absent. BEFORE changing any file, list every call site and every consumer of it (who sources the fixture helper or runs the script; positive control from the same search; keep the list as a file).
Each is a STOP and a QUESTION: any other suite; anything that turns a red suite green by skipping it, loosening an assertion or adding a SKIP path; any workflow change (the new steps stay); a generate step in the workflow (ruled out for the first commit); a change to what the script refuses; any other file under `.github/`; branch protection, rulesets or settings; any deploy; any message to a person; merge; any Linear write; rebase, amend or force push; any change to the clone beyond your one commit.
NOT YOURS: ks2366, ks1560, package_format_gate.

## D. THE FIX AND THE PROOF
After the ANSWER only. ONE commit on top of b13df8c34903. Subject begins `Refs KS-1148:`. NO closing keyword (fix, fixes, fixed, close, closes, closed, resolve, resolves, resolved, their forms followed by a ticket id) in the subject, body or PR text: show it by a count over the message and the PR body file, with a positive control. Author and `core.hooksPath=.githooks` per command as U 37th did; nothing written to git config beyond what the push tool declares.
Proof, each to a file, node and bash versions named in every count:
1. RED BEFORE: the four cells (B1).
2. GREEN AFTER in BOTH states: node_modules PRESENT and node_modules ABSENT (develop's push run has none). Make it absent with `mv -n` and move it back; show both.
3. NO WEAKENING, by program: extract the suite's assertion lines before and after; none removed or loosened; a count with a control, and the diff.
4. The WHOLE shell-suite run locally (`bash scripts/run-shell-suites.sh` in Blockchain/Dev, about eight minutes) with its `shell suites:` line and FAILED list. Any FAILED line other than ks2366 is reported, not fixed.
5. After the push: the PR's OWN run of pr-security-gates.yml, job id code-security-gates, quoted: the `shell suites:` line, the FAILED lines, the restore_local_secrets `Results:` line. Poll read-only about every 3 minutes as the project's gh identity (`export GH_CONFIG_DIR='/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/.gh-config'`, `env -u GH_TOKEN gh api ...`; `gh auth status` first). Expected red and NOT yours: ks2366, ks1560, package_format_gate. Any OTHER change in the FAILED list is reported, not fixed.

## E. BEFORE THE PUSH, PUSH NOW?, THE PUSH
1. From your clone's `Blockchain/Dev`: `npm --prefix services/originate run generate` (a missing Prisma client fails a hook leg); rc to a file. Run `uptime` first; wait while load1 is 24 or more.
2. A change under Blockchain/Dev makes the pre-push hook run its FULL preflight (about 15 minutes or more). Statusline under 70 first. Quote the hook's verdict lines VERBATIM. "PREFLIGHT INCOMPLETE ... SKIPPED" is quoted as such and is NOT a pass.
3. Mail QUESTION `push now? (Seat U 38th)`: commit (40 hex), branch, stat, origin's branch head (must equal b13df8c34903) and develop's tip read now, proof D1 to D4, generate rc, statusline. WAIT.
4. Push only on a YES, with your own push tool. `git ls-remote origin` for branch and develop before the push and after the hook: moved at either read is a QUESTION, never a rebase. `git ls-remote origin <branch>` in the same action before saying it landed.
5. A refusal: STOP, no retry, no change of remote, key or account. QUESTION `push refused (Seat U 38th)` with the exact text (secrets absent). WAIT.

## F. THE PR BODY, THEN READY FOR GATE
1. UPDATE PR 2316's body after the push as kksecura, by the same means U 37th used (read its `tools/` and its `pr_body.md` first). Write `pr_body_v2.md` in YOUR record folder first. Changes: a restore_local_secrets row in the table of checks; suite counts corrected to the PR's new run (U 37th read 130 passed, 4 failed, 1 skipped of 135 at the first head); one short section on what the second commit changes and why; no closing keyword. Read the live body back and compare. No comment, no review, no merge, no ticket write. Report any move of KS-1148's state.
2. Mail `[Secuura/Blockchain-U -> Wednesday] READY FOR GATE: KS-1148 CI job set-up, both commits (Seat U 38th)`: PR number; head sha (40 hex) AND develop's tip, both read from origin in the same action; the two jobs' conclusions with run URLs; checks still red with owner or "no ticket found"; proof D1 to D5; hook verdict verbatim; what was NOT proven. NOT ESTABLISHED: whether the same holds on a push to develop after a merge. Then HANDOVER.md and WAIT. You do NOT merge: a tier 1 QA gate runs first.

## STOP
Anything marked STOP above; develop or the branch head moved at a read; a card reading differently; the script at fault in a way that changes what it refuses; a fix needing more than the fewest lines in the file you named; any deploy. 

STAMPED BY WEDNESDAY: the DRAFT and the drafter's report read whole by me. U 37th has wrapped and its pane is closed; its HANDOVER.md by my own hash is sha256 79f1544eed5a168a5b1df3d659313d1e71c3f1931a6555e9f5592cb3234aaa08, 9844 bytes: a different hash at your read is said in your first mail. U 37th's board_search.py failed its control: do not use it. The hypotheses under B are the drafter's and U 37th's, unread by me at the code.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 09:27

PROVENANCE:
- U 37th READY FOR GATE, four cells, ln lines, job links | /private/tmp/wed_newmail/batch_20261207T222242Z.txt | read 2026-12-08
- Wednesday's ruling, second commit by a fresh seat | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatU37_ANSWER_no_gate_yet_wrap.md | read 2026-12-08
- HANDOVER with the section for this seat | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-37th/HANDOVER.md | read 2026-12-08
- Form, shell rules, scope lists | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatU37_ks1148_ci_job_setup_fix.md | read 2026-12-08
- Ruling for the first commit | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatU37_ANSWER_plan_confirmed.md | read 2026-12-08
- Push ruling and READY contents | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatU37_ANSWER_push_now.md | read 2026-12-08
- The suite's block from the runner log | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-37th/evidence/gates_restore_local_secrets_block.txt | read 2026-12-08
- The suite, hypothesis lines | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-u37-a/Blockchain/Dev/scripts/__tests__/restore_local_secrets.test.sh | read 2026-12-08
- The script under test, hypothesis lines | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-u37-a/Blockchain/Dev/scripts/restore-local-secrets.sh | read 2026-12-08
- Push tool as re-keyed by U 37th | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-37th/tools/c65_push.py | read 2026-12-08
