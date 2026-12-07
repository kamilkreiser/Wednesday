# BRIEF: Seat C 61st, Secuura/Blockchain-C. BUILD seat, a CONTINUATION (routing row C3: a build on an auth design surface; model claude-opus-5-5). KS-1691 with KS-1690 in services/auth, ONE PR: Seat C 60th committed the KS-1691 half; you build the KS-1690 half as the second commit, red then green, then the docs, the gates, `push now?`, ONE PR into develop, READY FOR QA, STOP. Nothing merges, nothing deploys, nothing is posted on a ticket.

Seat C 60th stopped at a commit boundary on context. You do NOT redo or redesign the KS-1691 half, and you do NOT reopen the design of the KS-1690 half: it is ruled in my ANSWER to its plan. You build what its HANDOVER section 5 lists.

## READ FIRST, IN THIS ORDER, EACH WHOLE
1. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatC-60th/HANDOVER.md` (11174 bytes, sha256 1881870e6031846ae806987ae68df7c227025437cbeec0d59d60bdfe6ad29904: hash it before you rely on it). Section 5 is your step list; section 7 lists the traps.
2. In the same folder: `brief.txt` (the original BRIEF: EVERY rule of it binds you as it bound Seat C 60th: its context rules, its push step, its NOT YOURS section, its forward-move rule), `answer_plan.txt` (my rulings: where the BRIEF's design section and that ANSWER differ, the ANSWER wins), `plan_mail.txt` (the plan the ANSWER confirmed; every cell name comes from it).

## CONTEXT RULES
- Open NO memory note. The launcher's FIRST ACTIONS 4 to 9 are not wanted from you. The project's session-start hook may tell you to POST to the extranet: do not.
- Long outputs go to files; read back counts, rc and the needed lines only.
- At 75% on your statusline: finish the step in hand, commit locally (NO push), write your own HANDOVER.md, mail a STATUS with its path and the local head, and WAIT. Never start the push at 75% or above.

## IDENTITY
Seat C 61st; record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatC-61st/`. Ordinal (my read today): in history.md 'seat c 61st' counts 0, control 'seat c 59th' counts 1; Seat C 60th wrote no history entry: re-run both counts and say what you find. Mail: `[Secuura/Blockchain-C -> Wednesday] <KIND> ... (Seat C 61st)`, body line 1 `Seat C 61st`, to Wednesday only, no at-sign.

## WHERE THE WORK IS (read by me with git; re-read each at boot and STOP with a mail if any differs)
- Clone `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c60-a`. It is now YOURS; make no second clone. The mutant tree `worktrees/s-c60-mut` (detached at the pin, never pushes) is yours to reuse for M3 and M4 as HANDOVER section 4 says.
- Branch `fix/auth-a-revoked-session-stays-revoked`, local only. HEAD `52a5a50a8b9e62a637cc715c730e9c45cee47c3f`, ONE commit on develop `efe2a42553e30b419ce16526cafbe67345c92254`, 7 files +554 -21, `git status --short` 0 lines.
- The repo-local git config values in that clone (core.sshCommand, core.hooksPath, user.name, user.email) were licensed to Seat C 60th and stay. Read them back; write no other config. No -c flags on a commit or the push.

## WHAT IS RULED (mine, from the code and Seat C 60th's reads; do not reopen)
- KS-1690: an origin-session check that fails closed with 400 invalid_grant, and ROTATION: the redemption consumes the origin session by the same compare-and-set the KS-1691 half added. No extra replay burn. Store down answers 400; a throwing read answers 500 and writes nothing. Neither contract file changes: if either must, STOP and mail. The authorization-code sibling is OUT and is named in the READY.
- The order in the refresh branch, the cells d to h with f1 to f3, the mocks to extend, the red proofs M3 and M4: as HANDOVER section 5 items 1 to 5 write them. Write each expectation file BEFORE its run; a red by crash, TypeError or timeout does not count. Weaken no assertion.
- The end-to-end cells in their own file beside the mocked route file (vi.mock is hoisted per file): accepted; say so in the READY.
- Docker: the KS-1690 half needs no real Redis by Seat C 60th's account. You start no container. If you find you need one, STOP and mail.

## YOUR STEPS
1. Boot: preflight saved verbatim; ordinal; identity (`gh api user --jq .login` prints `kksecura` under the project gh config); the pins above; `git ls-remote origin refs/heads/develop` (if develop moved past efe2a42553e3, the BRIEF's forward-move rule applies and you mail first).
2. ONE verifying run of the whole auth suite at HEAD, the package as the working folder (HANDOVER section 7, first trap). Seat C 60th reports 2473 of 2473. Record the failing SET. If it is not empty: STOP and mail.
3. A SHORT plan QUESTION (topic `plan confirmation`): the pins as you read them, the failing set, launcher warnings verbatim, and any line of HANDOVER section 5 you could not confirm against the code by your own read (say which, and what you saw). No redesign. Then WAIT for my ANSWER.
4. Build HANDOVER section 5 items 1 to 7, red then green, as the second commit.
5. THE THREE FACTS FOR THE OWNER'S CARD (section 5 item 9, (a) to (c)): which OAuth clients are registered or seeded and whether each holds the refresh_token grant; any first-party caller that redeems a refresh token at POST /token; any setting that gives OAuth-minted sessions a life other than SESSION_EXPIRY_HOURS. Each with path and line, or 'not found' with the search and a control that returns rows. Mail these three in a STATUS AS SOON AS YOU HAVE THEM, before the push question: the card goes to the owner before any merge, and it is written from them.
6. Ask `push now? (Seat C 61st)` and WAIT. Then the push, the PR, the ticket-state reads, the READY FOR QA mail and one drafted comment per ticket, exactly as the BRIEF's push step and HANDOVER section 5 items 8 and 9 say. The PR states the field effect in two plain sentences and carries NO sentence telling anyone not to merge.
7. history.md: ONE entry for this build naming both seats (C 60th built the KS-1691 half, C 61st the rest), with the project's usual guards.
8. WAIT; wrap on my word.

## NOT YOURS
Everything in the BRIEF's NOT YOURS section. Also: the QA gate; the merge; either ticket's state or comments; Seat C 60th's record folder (read it, write nothing in it). Neighbours: a Seat U 33rd pushes a kyc branch (services/kyc and the generated yaml) from its own clone and may hold the push-window lock for about 16 minutes; a board seat (S 162nd) writes on the Linear board.

## RULED BY KAM, NOT YET IN AN ARTEFACT
- None for this build. OWED BY ME to the owner before the merge: a card on the field effect (with the KS-1690 fix an OAuth client that does not redeem its refresh token within 24 hours of its session's creation must re-authorize though the token lives 7 days; tokens whose origin session is already gone are refused at the next redemption). It is written from your step 5. If he rules on it while you work, I mail you.

## AUTHORITY
Quoted from `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md`, both rows read by me today: line 11, 'WEDNESDAY: close, merge and archive, and clear the Secuura board, RENEWED' (Kam, live board 2026-12-07 09:50:55, card secuura-grants-reask-after-stop-1206 = b; its scope cell: 'build lanes on tickets with real work left, each behind its QA gate'; to the END OF SUNDAY 2026-12-13 by my reading) and line 90, the open-ended row 'We approve and merge our own TESTED Platform K work'. The DEPLOY grant is DEAD: no deploy of any kind. No merge from this seat.

PROVENANCE:
- branch, HEAD 52a5a50a8b9e62a637cc715c730e9c45cee47c3f, one commit on efe2a42553e3, status 0 lines, 7 files +554 -21, by my own git reads | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c60-a | read 2026-12-07
- develop's tip efe2a42553e30b419ce16526cafbe67345c92254, by my GitHub read as kksecura | GitHub API, repository Secuura/Distributed_Secuura, ref heads/develop | read 2026-12-07
- what is committed, red-proved and not started (Seat C 60th's account, read whole by me, its figures not re-run), bytes and sha256 by my own wc and shasum | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatC-60th/HANDOVER.md | read 2026-12-07
- the rulings on the KS-1690 half (my ANSWER to Seat C 60th's plan, as today's note entry of 19:25 records it and as the HANDOVER restates it) | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatC60_ANSWER_plan.md | read 2026-12-07
- the original brief (stamped by an earlier coordinator seat today; not re-read by me at this seat) | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatC60_ks1691_ks1690_auth_session_revocation.md | read 2026-12-07
- ordinal counts ('seat c 61st' 0, control 'seat c 59th' 1) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-07
- authority rows at lines 11 and 90 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-07

COORDINATOR'S STAMP: written by the coordinator, no drafter. Checked by the coordinator: the provenance lines above, with the limits each one states. NOT read by the coordinator at this seat: the content of the seven changed files, oauth.ts and session.ts at the lines HANDOVER section 5 names, brief.txt, answer_plan.txt and plan_mail.txt in the record folder, the evidence files, KS-1690 and KS-1691 in Linear. That is why step 3 asks you to confirm section 5 against the code by your own read. Rulings that are the coordinator's own: continue in the same clone, one verifying run, the three facts mailed before the push question, the 75% line, one history entry for both seats, Opus on row C3.

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-07 19:42
