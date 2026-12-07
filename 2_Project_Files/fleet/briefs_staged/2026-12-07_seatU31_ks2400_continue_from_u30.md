# BRIEF: Seat U 31st, Secuura/Blockchain-U. BUILD seat, a CONTINUATION (Sonnet, routing row C2). KS-2400: finish Seat U 30th's branch: prove the guard's tests can fail, docs, the hook, ONE PR, READY FOR QA, STOP. Nothing merges, nothing deploys, nothing is posted.

Seat U 30th handed over on context with the build written and committed locally. You do NOT redo its work and you do NOT redesign it: the route and the guard are ruled. You finish the list in its STATE.md.

## READ FIRST, IN THIS ORDER, EACH WHOLE
1. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-30th/STATE.md` (105 lines). Its section 'Remaining, in order' is your step list.
2. The original BRIEF (04:03:51Z) and the two ANSWERs (plan confirmation 04:16:12Z; context hand-over 04:24:00Z) in the project inbox; STATE.md lines 6 to 10 give the message ids and the reader script. EVERY rule of that BRIEF binds you as it bound Seat U 30th (CONTEXT RULES, WHOSE IS IT, THE PRE-PUSH HOOK, STEPS 4 to 6, FORWARD-MOVE RULE, NOT YOURS). Where the BRIEF's design section and the plan ANSWER differ, the ANSWER wins: the route is H.
3. `DECLARED.md` in the same folder.

## CONTEXT RULES (yours, on top of the BRIEF's)
- Open NO memory note. Long outputs go to files; read back counts, rc and the needed lines only.
- Keep STATE.md current: copy it to your own record folder at boot and update YOUR copy at every finished step.
- If your statusline reads 75% before you have asked 'push now?': finish the step in hand, commit locally (NO push), update STATE.md, mail a STATUS with its path and the local head, and WAIT. Never start the push above 75%: the hook runs about 16 minutes and must be read to its end by the seat that started it.

## IDENTITY
Seat U 31st; record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatU-31st/`. Ordinal (coordinator's read 2026-12-07): in history.md 'seat u 31st' counts 0, control 'seat u 29th' counts 3; Seat U 30th wrote NO history entry (its STATE.md line 105), so the newest BUILD heading will still say 29th: re-run both counts and say what you find. Mail: `[Secuura/Blockchain-U -> Wednesday] <KIND> ... (Seat U 31st)`, body line 1 `Seat U 31st`, to Wednesday only, no at-sign.

## WHERE THE WORK IS (read by the coordinator; re-read each at boot and STOP with a mail if any differs)
- Clone `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-u30-a`. It is now YOURS; you work in it and make no second clone.
- Branch `fix/apk-pg-client-base-u30`, local only, never pushed. HEAD `77e09d5829b335ed5dc79a4e060cddb4c667cae8`, one commit marked WIP, parent `43507b009dfc` (develop's tip, the squash of PR 2307). `git status --short`: 0 lines. The commit touches 9 files, +510 -17.
- The four repo-local git config values in that clone (core.sshCommand, core.hooksPath, user.name, user.email) were licensed to Seat U 30th and stay. Read them back; write no other config.
- Before your first commit state `git branch --show-current`. Re-run `git ls-remote origin refs/heads/develop`: if develop moved past 43507b009dfc, the BRIEF's forward-move rule applies.

## THE RULINGS YOU INHERIT (the coordinator's, not the owner's; do not reopen them)
- ROUTE H: demo-service pinned to node:24-alpine3.24 by tag and digest, its postgresql16-client kept; originate and azure/migrate on postgresql18-client on the floating base; BASES and LOCAL_BASES carry the pin; NO ACR_BASES entry.
- The guard as built: check-apk-packages.sh, apk-packages.lst, the suite on leg 14, the guard on leg 15, `--live` as a one-command mode, no network in any hook leg. NO edit under `.github/workflows`; the CI step is PROPOSED in the READY, not built.
- The two already-red watch refs (mongo, the akto image) are NOT fixed here. The failing set is shown unchanged before and after and reported in the READY as a finding; I route it.
- Install NOTHING on this host. `npm ci` inside the clone for the hook is not an install on the host and is expected.
- Docker: you never start it. Re-run `docker info` (rc and first line) at boot and before the push question. If it answers, the BRIEF's limits apply with YOUR prefix `u31-` (no prune, nothing removed that you did not create, nothing pushed to a registry) and you run STATE.md's step 4. If it does not, those items go under NOT run in the PR, in plain words.
- External reads: the repository's own CLAUDE.md says not to fetch external URLs unless instructed. You are instructed to fetch NONE. Seat U 30th's index and source reads are in its record folder; cite them, do not repeat them. (Image pulls by Docker under the limits above are the one exception.)

## YOUR STEPS
1. Boot: preflight saved verbatim; ordinal; identity (`gh api user --jq .login` prints `kksecura` under the project gh config); the pins above; worktree list; `docker info`.
2. PLAN mail (QUESTION, topic `plan confirmation`): SHORT. The pins as you read them, the docker result, launcher warnings verbatim, and any line of STATE.md you could not confirm by your own read (say which, and what you saw). No table, no redesign. Then WAIT for the ANSWER.
3. STATE.md's 'Remaining, in order', items 1 to 5: the mutation proofs (each expected red named with the assertion it trips; a mutant that stays green is a FINDING you mail before going on, not something you fix quietly), the fragment pair, the installs and the preflight (quote its verdict and how many legs ran), the Docker list if the daemon answers, then make the WIP commit a proper one (amend or add; it is unpushed).
4. Re-run the green set after your last edit and record the failing SETS, not counts.
5. Ask `push now? (Seat U 31st)` and WAIT. Then the push, the PR, the ticket-state read, the READY FOR QA mail and the ONE drafted ticket comment, exactly as the BRIEF's steps 4 and 5 and STATE.md's items 6 to 8 say. The PR body carries every line of STATE.md's section 'Must appear in the PR / READY'.
6. history.md: ONE entry for this build naming both seats (U 30th built, U 31st finished), with the project's usual guards.
7. WAIT; wrap on Wednesday's word.

## NOT YOURS
Everything in the BRIEF's NOT YOURS section. Also: Seat U 30th's throwaway PostgreSQL data folder (`/private/tmp/claude-501/s/349248795123/scratchpad/pg/data`, stopped): leave it, start nothing from it unless your plan says why and I answer yes; the vault daily-note section Seat U 30th appended (leave it uncommitted as found, say so in your wrap).

## RULED BY KAM, NOT YET IN AN ARTEFACT
- None for this build. The owner has an open card on opening Docker for this proof; if he answers, I mail you.

## AUTHORITY
Quoted from `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md`, both rows read by the coordinator today: line 9, 'WEDNESDAY: close, merge and archive, and clear the Secuura board, RENEWED' (Kam, live board 2026-12-07 09:50:55, card secuura-grants-reask-after-stop-1206 = b; its scope cell: 'build lanes on tickets with real work left, each behind its QA gate'; to the END OF SUNDAY 2026-12-13 by Wednesday's reading) and line 88, the open-ended row 'We approve and merge our own TESTED Platform K work'. The DEPLOY grant is DEAD: no deploy of any kind. No merge from this seat.

PROVENANCE:
- clone HEAD 77e09d5829b335ed5dc79a4e060cddb4c667cae8, branch fix/apk-pg-client-base-u30, status 0 lines, parent 43507b009, 9 files +510 -17, by the coordinator's own git reads | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-u30-a | read 2026-12-07
- what is edited, run, not run and remaining (Seat U 30th's account, read whole by the coordinator, its figures not re-run) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-30th/STATE.md | read 2026-12-07
- ordinal counts ('seat u 31st' 0, control 'seat u 29th' 3) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-07
- the original brief and the route H rulings | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seat_ks2400_postgres_client_base_image.md and /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatU30_ANSWER_plan.md | read 2026-12-07
- authority rows at lines 9 and 88 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-07

COORDINATOR'S STAMP: written by the coordinator, no drafter. Checked by the coordinator: the five provenance lines above. NOT read by the coordinator: the content of the nine changed files, any log under out/, DECLARED.md, KS-2400 in Linear, STANDING_LINES.md line 515. Rulings that are the coordinator's own: continue in the same clone, the 75% line, the `u31-` prefix, no external fetch, one history entry for both seats, Sonnet on row C2.

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-07 15:26
