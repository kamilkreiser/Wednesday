# BRIEF: Seat U 33rd, Secuura/Blockchain-U. A CONTINUATION (Sonnet, routing row C1: push a finished local build and write its PR). KS-1882, the kyc caller checks: Seat U 32nd built and committed; you verify once, push through the hook, open ONE PR into develop, send READY FOR QA, STOP. Nothing merges, nothing deploys, nothing is posted on a ticket.

Seat U 32nd stopped on context with the build finished and committed locally. You do NOT rebuild, redesign or re-run its red proofs. The rules per route are ruled. You change NO tracked file. If you find you must, STOP and mail.

## READ FIRST, IN THIS ORDER, EACH WHOLE
1. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-32nd/HANDOVER.md` (3006 bytes). Its section 'Files to use as they stand' is your kit.
2. In the same folder: `brief.txt` (the original BRIEF: EVERY rule of it binds you as it bound Seat U 32nd, its steps 6 and 7 above all, its NOT YOURS section, its forward-move rule), `answer_plan.txt` (my rulings), `push_question.txt` (the gate record and the three questions answered below).
3. `push_u32.sh`, `pr_body.md`, `test_evidence.md`.

## CONTEXT RULES
- Open NO memory note. The launcher's FIRST ACTIONS 4 to 9 are not wanted from you. The project's session-start hook may tell you to POST to the extranet: do not.
- Long outputs go to files; read back counts, rc and the needed lines only.
- Never start the push with your statusline at 75% or above: the hook runs about 16 minutes and must be read to its end by the seat that started it. At 75%: mail a STATUS and WAIT.

## IDENTITY
Seat U 33rd; record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatU-33rd/`. Ordinal (my read today): in history.md 'seat u 33rd' counts 0, control 'seat u 31st' counts 1; Seat U 32nd wrote no history entry: re-run both counts and say what you find. Mail: `[Secuura/Blockchain-U -> Wednesday] <KIND> ... (Seat U 33rd)`, body line 1 `Seat U 33rd`, to Wednesday only, no at-sign.

## WHERE THE WORK IS (read by me with git; re-read each at boot and STOP with a mail if any differs)
- Clone `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-u32-a`. It is now YOURS; make no second clone.
- Branch `fix/kyc-write-and-microsoft-routes-check-the-caller`, local only. HEAD `ef04ed25cda3ee07058c1d67301f09a940b0c323`, five commits on develop `efe2a42553e30b419ce16526cafbe67345c92254`, 10 files +789 -35, `git status --short` 0 lines.
- The repo-local git config values in that clone (core.sshCommand, core.hooksPath, user.name, user.email) were licensed to Seat U 32nd and stay. Read them back; write no other config.

## THE THREE QUESTIONS SEAT U 32ND LEFT, ANSWERED (my rulings, not the owner's)
1. Stack legs 3, 4 and 8: do NOT bring up a local stack. The hook will skip them and read PREFLIGHT INCOMPLETE: quote that verdict verbatim with how many legs ran, in the PR's Test Evidence and in the READY, and never call it a pass. The QA gate decides whether it wants those legs.
2. The PR template's 'Before merging' banner: leave it out, as the BRIEF's step 6 rules (no 'do not merge until' sentence).
3. The two ack boxes: UNTICKED, with 'NOT run' beside each (Schemathesis and Akto were not run).

## YOUR STEPS
1. Boot: preflight saved verbatim; ordinal; identity (`gh api user --jq .login` prints `kksecura` under the project gh config); the pins above; `git ls-remote origin refs/heads/develop` (if develop moved past efe2a42553e3, the BRIEF's forward-move rule applies and you mail before anything else).
2. ONE verifying run, no more: the whole kyc suite at HEAD, run with the package as the working folder. Record the failing SET (Seat U 32nd reports 24 files, 312 of 312, failing set empty). If your failing set is not empty: STOP and mail; fix nothing.
3. Copy `push_u32.sh` into YOUR record folder as `push_u33.sh` and re-key ONLY its seat labels and its record path. Show the diff against the original in your record: label and path lines only. The queue, the lock by your own mkdir, the pgrep and load check, the keepalive for that one command, the ls-remote before the release: unchanged.
4. Mail a SHORT plan QUESTION (topic `plan confirmation`): the pins as you read them, the suite's failing set, the diff's line count, launcher warnings verbatim. THE PUSH IS PRE-AUTHORISED: you do not wait for my answer and you do not ask 'push now?' if ALL of these hold, each read by you in the action that starts the push: (a) HEAD is still ef04ed25cda3ee07058c1d67301f09a940b0c323 and the tree is clean; (b) ls-remote of develop still prints efe2a42553e3; (c) the suite's failing set was empty; (d) your statusline reads under 75%. If any fails: do not push, mail me.
5. Push by running `push_u33.sh`. Read the hook's output to its end. A hook REFUSAL is mailed to me and never retried. Never bypass, never force.
6. The PR into develop, title `Refs KS-1882: kyc document, selfie, complete, result and Microsoft routes check the caller`, body from `pr_body.md` with its two placeholders filled as HANDOVER.md says. The body says in one plain sentence that the last commit (the /issue route, platform role only) awaits the product owner's answer; it carries NO sentence telling anyone not to merge. Numbers in the body are pasted from files, never retyped. Seat U 32nd built on node v26.8.1; say so under what was measured.
7. READY FOR QA mail: the PR number; the head sha read from origin in the same action; the Test Evidence; what was NOT done; the field effect (a connector principal is refused on all ten routes); findings F1 to F8 from `plan_mail.txt`, each with its file and lines, none filed by you. ONE drafted ticket comment (BLUF first): its path, bytes and sha256; post only on a licence naming that sha256.
8. history.md: ONE entry for this build naming both seats (U 32nd built, U 33rd pushed), with the project's usual guards.
9. WAIT; wrap on my word. If your context makes steps 7 and 8 doubtful, the READY comes first.

## NOT YOURS
Everything in the BRIEF's NOT YOURS section. Also: any edit to a tracked file; the QA gate; the merge; KS-1882's state or comments; Seat U 32nd's record folder (read it, write nothing in it). Neighbours: a Seat C 61st builds in services/auth in its own clone; a board seat (S 162nd) writes on the Linear board. PR 2099 is open and edits the generated yaml: Seat U 32nd found no overlap with its one changed line; if the push or the PR shows a conflict, STOP and mail.

## RULED BY KAM, NOT YET IN AN ARTEFACT
- None for this build. OPEN, not ruled: card secuura-ks1882-kyc-issue-route-who-may-call-1207 (who may call the /issue route). His answer decides whether the last commit stands; if he answers while you work, I mail you.

## AUTHORITY
Quoted from `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md`, both rows read by me today: line 11, 'WEDNESDAY: close, merge and archive, and clear the Secuura board, RENEWED' (Kam, live board 2026-12-07 09:50:55, card secuura-grants-reask-after-stop-1206 = b; its scope cell: 'build lanes on tickets with real work left, each behind its QA gate'; to the END OF SUNDAY 2026-12-13 by my reading) and line 90, the open-ended row 'We approve and merge our own TESTED Platform K work'. The DEPLOY grant is DEAD: no deploy of any kind. No merge from this seat.

PROVENANCE:
- branch, HEAD ef04ed25cda3ee07058c1d67301f09a940b0c323, five commits on efe2a42553e3, status 0 lines, 10 files +789 -35, by my own git reads | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-u32-a | read 2026-12-07
- develop's tip efe2a42553e30b419ce16526cafbe67345c92254, by my GitHub read as kksecura | GitHub API, repository Secuura/Distributed_Secuura, ref heads/develop | read 2026-12-07
- what is built, run, not run and left (Seat U 32nd's account, read whole by me, its figures not re-run) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-32nd/HANDOVER.md and /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-32nd/push_question.txt | read 2026-12-07
- the push driver's steps, read whole by me | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-32nd/push_u32.sh | read 2026-12-07
- the original brief's step 6 (no 'do not merge until' sentence), line 51 read by me | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-32nd/brief.txt | read 2026-12-07
- ordinal counts ('seat u 33rd' 0, control 'seat u 31st' 1) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-07
- authority rows at lines 11 and 90 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-07
- the open card and that it is not ruled, by the card tool's list | /Volumes/DevMASTER/WEDNESDAY/0_Brain/dashboard/data/decisions.json | read 2026-12-07

COORDINATOR'S STAMP: written by the coordinator, no drafter. Checked by the coordinator: the eight provenance lines above. NOT read by the coordinator: the content of the ten changed files, pr_body.md, test_evidence.md, plan_mail.txt, the evidence folders, KS-1882 in Linear, the rest of brief.txt beyond the lines a search returned. Rulings that are the coordinator's own: continue in the same clone, one verifying run, the pre-authorised push on four conditions, no local stack, the 75% line, one history entry for both seats, Sonnet on row C1.

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-07 19:41
