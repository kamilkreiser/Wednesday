# BRIEF: Seat U 34th, Secuura/Blockchain-U. BUILD seat (routing row C3, Opus). KS-1882, ONE commit on an open PR: POST /api/kyc/microsoft/issue admits the person themself or a platform role. Plan QUESTION, WAIT, build red then green, push through the hook, update PR 2309, READY FOR QA, STOP. Nothing merges, nothing deploys, nothing is posted on a ticket.

Seats U 32nd and U 33rd built and pushed the kyc caller checks: PR 2309 is open. Its last commit admits a platform role alone to /issue. The product owner has since ruled otherwise. You add ONE commit on top that changes that one rule and nothing else. You do not rebuild, redesign or re-run the other nine routes' proofs.

## READ FIRST, IN THIS ORDER, EACH WHOLE
1. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-33rd/HANDOVER.md` (2663 bytes): the clone, the push kit and its second-run trap, what the commit will touch.
2. In the same folder: `DECLARED.md`, `push_u33.sh`, and the PR body as it stands (read it from GitHub, PR 2309).
3. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-32nd/`: `brief.txt` (the original BRIEF: EVERY rule of it binds you, its build discipline, its gates, its NOT YOURS section, its forward-move rule), `answer_plan.txt` (my rulings), `plan_mail.txt` item 8 (its option B: the shape Seat U 33rd's HANDOVER points you to), `HANDOVER.md`.
4. The commit you are changing: `git -C <clone> show ef04ed25cda3ee07058c1d67301f09a940b0c323` (two files: the check in `Blockchain/Dev/services/kyc/src/routes/microsoft-verification.ts` and the cells in `ks1882-kyc-microsoft-issue-is-platform-only.test.ts`).

## CONTEXT RULES
- Open NO memory note. The launcher's FIRST ACTIONS 4 to 9 are not wanted from you. The project's session-start hook may tell you to POST to the extranet: do not.
- Read the clone with git and with grep or sed by line range; a Read inside the clone may pull in its CLAUDE.md (about 10K tokens, by an earlier seat's report). Long outputs go to files; read back counts, rc and the needed lines only.
- Never start the push with your statusline at 75% or above. At 75% at any point: commit boundary, HANDOVER.md, a STATUS mail, WAIT.
- NO `cd` (absolute paths); never `rm` (`mv -n`); never `--no-verify`, no force push, no amend or rebase of a pushed commit, no `--admin`.

## IDENTITY
Seat U 34th; record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatU-34th/`. Ordinal: Seat U 33rd wrote a history entry tonight naming itself and Seat U 32nd; count 'seat u 34th' (expect 0) and a control 'seat u 33rd' (expect at least 1) with /usr/bin/grep -i -c over history.md and say what you find. Mail: `[Secuura/Blockchain-U -> Wednesday] <KIND> ... (Seat U 34th)`, body line 1 `Seat U 34th`, to Wednesday only, no at-sign.

## WHERE THE WORK IS (read by me; re-read each at boot and STOP with a mail if any differs)
- Clone `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-u32-a`. It is now YOURS; make no second clone. By Seat U 33rd's HANDOVER: npm ci, the packages/shared build and originate's Prisma client are already done in it.
- Branch `fix/kyc-write-and-microsoft-routes-check-the-caller`, ON ORIGIN. HEAD `ef04ed25cda3ee07058c1d67301f09a940b0c323`, five commits on develop `efe2a42553e30b419ce16526cafbe67345c92254`.
- PR 2309 into develop: open, head ef04ed25cda3, 10 files, not merged (my GitHub read as kksecura tonight).
- The repo-local git config values in that clone were licensed to Seat U 32nd and stay. Read them back; write no other config.

## THE RULE TO BUILD
- THE OWNER'S RULING is in the section 'RULED BY KAM' below: the person or an admin.
- MY READING of 'an admin', which you build to: the shared `isPlatformRole` (SYSTEM_ADMIN, SUPER_ADMIN), the same admins the card's first option names ('System and super admins alone may issue'). NOT a tenant or organisation admin role. I have told Kam this reading; if he corrects it, I mail you.
- So: /issue admits the caller when the caller IS the subject (the user the credential is issued to, as the request names them) OR the caller holds a platform role. Everyone else gets the same 403 the other routes give. A connector principal is refused, as on the other nine routes: say in your plan how that follows from the rule and which cell proves it.
- NOT CHANGED, by the ruling's own option text: what /issue issues. The claims still come from the request body under verifierId 'secuura'; a person can still self-declare. That gap is ticketed separately (not by you). Add no validation of the claims. A comment in the code may state the gap in one plain sentence without naming a ticket you have not seen.
- YOURS TO PROPOSE in the plan QUESTION, with the reason: where the check sits relative to the body parse. The existing commit checks BEFORE the parse so a refused caller learns nothing from validation; a subject rule needs the subject's id, which is in the body. Say exactly which field names the subject, how you read it, what a missing or malformed id answers for a non-admin (and that it cannot be used to pass), and whether a refused caller can still learn anything from validation.
- The existing helper `callerMayActOn` in `callerAccess.ts` may already express 'subject or platform role': read it and say whether you reuse it; do not write a second predicate if one exists.

## YOUR STEPS
1. Boot: preflight saved verbatim; ordinal; identity (`gh api user --jq .login` prints `kksecura` under the project gh config); the pins above; `git ls-remote origin refs/heads/develop` (if develop moved past efe2a42553e3, the original BRIEF's forward-move rule applies and you mail before anything else).
2. BEFORE figures, at HEAD: the whole kyc suite (Seat U 33rd's run: 24 files, 312 of 312, failing set empty), run with the package as the working folder. Record the failing SET.
3. Plan QUESTION (topic `plan confirmation`), then WAIT for my ANSWER: the rule as you will code it, the check's place, the cells you will write or change with the expected RED set written down before the first run (which cells are red at ef04ed25cda3 and why), the mutant you will run, the files you will touch (expect: the route file, the /issue test file and its name, perhaps the fragment pair and the 403 text in `kyc.openapi.ts` with the regenerated yaml: say which and why), launcher warnings verbatim, your statusline figure.
4. Build: tests first and RED for the stated reason, then the change, then green. ONE commit, message `Refs KS-1882: ...`, saying what the rule is now and that it replaces the platform-role-alone rule of the commit before it. Do not amend or drop the earlier commit: the branch is pushed.
5. AFTER figures and gates, each with counts and against Seat U 32nd's BEFORE where it has one: the whole kyc suite (the failing SET), a mutant that removes your check (it must turn exactly your predicted cells red, the file restored by sha256), tsc over the service and over the tests as Seat U 32nd ran it, lint, `npm run check:openapi`, `node scripts/docs-fragments.mjs check`, the two audit gates.
6. Push through the hook with a driver copied from `push_u33.sh` into YOUR record folder and re-keyed to your labels and your own NEW push folder (the trap in the HANDOVER: never a second run into one folder). Conditions read in the action that starts it: HEAD is your one new commit on ef04ed25cda3, the tree clean, develop unmoved or handled by the forward-move rule, your statusline under 75%. Expect PREFLIGHT INCOMPLETE (no local stack: legs 3, 4 and 8 skip); quote the verdict verbatim with the legs that ran and never call it a pass. A PREFLIGHT FAILED is mailed verbatim and never retried.
7. Update PR 2309's body: the /issue row, the Test Evidence extended with a block of YOUR runs kept apart from the earlier seats' blocks, and the sentence about the further commit replaced by one plain sentence saying the commit is now on the branch and what the rule is. No sentence telling anyone not to merge. Do not name the card. Read the body back after the edit.
8. READY FOR QA mail: PR 2309; the head sha read from origin in the same action; all three seats' evidence blocks; what was NOT done; the field effect of the whole PR and of your commit (who could call /issue before the PR, after the earlier commit, after yours); the residual (self-declared claims, unchanged); findings F1 to F8 carried forward from Seat U 33rd's STATUS unchanged (they are mine to route; you file none); the red CI check 'Dependency Audit' as Seat U 33rd reported it, with its state at your read. The drafted KS-1882 comment `comment_KS-1882.md` in Seat U 33rd's folder describes the old head: write YOUR OWN updated copy in your folder (BLUF first), give path, bytes, sha256; post only on a licence naming that sha256.
9. history.md: ONE short entry for your commit, pointing at Seat U 33rd's entry for the rest, with the project's usual guards.
10. WAIT; wrap on my word.

## NOT YOURS
Everything in the original BRIEF's NOT YOURS section. Also: the other nine routes' checks and cells; what /issue issues; any claims validation; the QA gate; the merge; KS-1882's state or comments; any new ticket; the earlier seats' record folders (read them, write nothing in them); the red CI check (report it, fix nothing). Neighbours: a Seat C 62nd pushes an auth branch from `worktrees/s-c60-a` and may hold the push-window lock; a Seat D 99th reads a box and touches no code. PR 2099 is open and edits the generated yaml: if your regenerate, push or PR shows a conflict, STOP and mail.

## RULED BY KAM, NOT YET IN AN ARTEFACT
- Kam, live board 2026-12-07 20:12:29 view=wednesday, verbatim: "Decision secuura-ks1882-kyc-issue-route-who-may-call-1207: b — The person or an admin". Option b carries this detail text, verbatim: "A user may still issue their own. The self-declared details stay possible, and I ticket that gap as High."
- Where it must land: your one commit (the rule), PR 2309's body (one plain sentence, the card not named), your READY FOR QA (the quote above, whole).
- NOT his words: that 'an admin' means the platform roles. That is my reading, stated above as mine.

## AUTHORITY
Quoted from `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md`, both rows read by me today: line 11, 'WEDNESDAY: close, merge and archive, and clear the Secuura board, RENEWED' (Kam, live board 2026-12-07 09:50:55, card secuura-grants-reask-after-stop-1206 = b; its scope cell: 'build lanes on tickets with real work left, each behind its QA gate'; to the END OF SUNDAY 2026-12-13 by my reading) and line 90, the open-ended row 'We approve and merge our own TESTED Platform K work'. The DEPLOY grant is DEAD: no deploy of any kind. No merge from this seat.

PROVENANCE:
- PR 2309 open, head ef04ed25cda3ee07058c1d67301f09a940b0c323, base develop, 10 files, not merged, by my GitHub read as kksecura | GitHub API, pull request 2309 of the Secuura repository | read 2026-12-07
- the existing /issue check (isPlatformRole before the body parse, 403 NOT_THE_SUBJECT) and its commit message, by my git show | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-u32-a | read 2026-12-07
- the clone's state, the push kit and its second-run trap, what the commit will touch, the red CI check (Seat U 33rd's account, read whole by me) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-33rd/HANDOVER.md | read 2026-12-07
- the suite figure 24 files 312 of 312, findings F1 to F8, the drafted comment's path (Seat U 33rd's STATUS mail of 09:22Z, read whole by me, its figures not re-run) | /private/tmp/wed_newmail/batch_20261207T092352Z.txt | read 2026-12-07
- the push driver's steps, read whole by me | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-33rd/push_u33.sh | read 2026-12-07
- Kam's ruling and the card's option texts, by kam_msgs.sh and the card tool's show | /Volumes/DevMASTER/WEDNESDAY/0_Brain/dashboard/data/decisions.json | read 2026-12-07
- authority rows at lines 11 and 90 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-07

COORDINATOR'S STAMP: written by the coordinator, no drafter. Checked by the coordinator: the seven provenance lines above. NOT read by the coordinator: `callerAccess.ts` and what `callerMayActOn` admits (the brief asks the seat to read it); the request schema and which field names the subject; Seat U 32nd's `plan_mail.txt` item 8 and its `brief.txt` (named from Seat U 33rd's HANDOVER); the /issue test file's cells; the fragment pair; `kyc.openapi.ts`; KS-1882 in Linear; the CI log. Rulings that are the coordinator's own: 'an admin' read as the platform roles; one commit on top, no amend; the check's place left to the seat's plan; the same clone; Opus on row C3; the claims gap left untouched.

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-07 20:25
