# BRIEF: Seat C 71st, Secuura/Blockchain-C. BUILD seat (routing row C3, Opus). KS-2049 PR 1 of 3, CONTINUED from Seat C 70th's four local commits: finish the fixtures, the suite, OpenAPI, fragments, fixture code, then ask 'push now?'. NO plan question unless you disagree with the handover.

## model: claude-opus-5-5
Routing row C3 (a build lane on service code). If the model field on your pane differs, say so in your first mail and change nothing.

## WHY YOU
Seat C 70th stopped at its context line with the work half done and nothing pushed. Its HANDOVER.md is your plan. You are a fresh seat with a full window; you finish PR 1 and bring it to the 'push now?' QUESTION.

## READ ORDER (each WHOLE, before any command in the clone)
1. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-70th/HANDOVER.md` (9,088 bytes, sha256 0155d4fb0d70c49cff788119fccaa2db11b6e1f51fc779b79395e683530ce30f by C 70th's CHECKPOINT mail; C 70th may add a short wrap note: if the hash differs, read the file whole all the same and name the difference in your first mail; a difference in section 0, 2 or 3 is a STOP).
2. `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC70_ks2049_pr1_ordinary_opening_owner_only.md`: the brief C 70th ran on. IT GOVERNS YOU section by section (identity, authority, the coordinator's readings, the ticket, scope, tests and mutants, STOP, the not-established list), reading C 71st where it says C 70th, with these differences: you send NO plan QUESTION; your record folder is `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatC-71st/` (new, yours); you make no new clone.
3. `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC70_ANSWER_plan_confirmation.md`: my answer to C 70th's plan. Where it and the brief differ, the answer wins. Q1 (a), Q2 (a) and the 403 for a token with no user id (the coordinator's reading) bind you.
4. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-69th/HANDOVER.md`, section 3 (PR 1) and section 5 (the plain sentences per rule).

## RULED BY KAM, NOT YET IN AN ARTEFACT
Kam, live board 2026-12-08, verbatim, with the card ids:
- 06:57: "Decision secuura-ks2049-who-may-open-inheritance-handover-1207: c — Only the owner, ahead of time | note: build it now". Option c detail: "The owner names executor and heir while alive. More building: the executor is not stored today."
- 10:14:00: "Decision secuura-ks2049-what-current-owner-means-1208: a — The owner on the document's record". Detail: "The transfer service asks the document service who owns the document and admits only that person. Where no owner is recorded, the issuer counts as the owner, as the document service already treats it."
- 10:13:48: "Decision secuura-ks2049-who-opens-inheritance-after-naming-1208: b — The named executor or the named heir". Detail: "Either may start it; the other still has to approve."
- 10:13:40: "Decision secuura-ks2049-protection-while-owner-alive-1208: a — A waiting period the owner can stop". Detail: "After the executor starts it, nothing counts for a set number of days (I suggest 14). The owner is notified and can reject at any point in that time."
NOT chosen: card 1 a "Nobody, until there is a proper process" and b "Only a Secuura platform administrator"; card 2 b and c; card 3 a "Only the named executor"; card 4 b "A platform administrator confirms first" and c "Nothing more".
The 14 days is the COORDINATOR'S SUGGESTION on card 4, NOT a number Kam chose separately. It is PR 3's matter; PR 1 builds no waiting period.
Card 1 also told him, and he did not say otherwise: "Ordinary handovers are not part of this card: I read your 16 November rule and the contract as already saying only the current owner may open one, and will build that unless you say otherwise." [C] KS-2049 ordinary handovers owner-only; KS-2051 is holder-only and not in this brief.
Where it must land: your commit messages and the PR body, as one plain sentence per rule (cards not named). PR 1 builds the ordinary-handover rule and card 2's meaning of owner only; cards 1, 3 and 4 on inheritance are PR 2 and PR 3 and are NOT claimed as built. A KS-2049 comment is for a board seat; you post none.

## WHAT YOU DO (the handover's section 2, in its order)
0. Identity check on your seat name in `5_Project_History/history.md` (a heading control, then zero hits for `seat c 71st`), then in the clone `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c69-a`, read-only first: the branch is `kamilkreiser/ks-2049-pr1-ordinary-opening-owner-only`, its four commits are 7fe89c8f956b, c1d973dbec62, 9e2cba8f27dc, 07c80aa10608 (oldest first; compare the full ids with the handover), the working tree is clean, and nothing is pushed. Read develop's tip by ls-remote: if it is not 4525dd2183c57d02892ce1d4d1175eee15f997c1, that is a QUESTION before any edit. Any difference from the handover is a STOP and a mail. No git command in the shared checkout; nothing written to any git config (use `git switch --no-track` if you ever switch; you should not need to).
1. Re-run the new test file at head (the handover says 21 of 21) as your own positive control before you touch anything; a different figure is a STOP.
2. ks2081 fixtures, exactly as the handover's item 1 (its own db mock, one mock per file; P5 per Q1 (a) with the by-program table). Local commit.
3. transfer.test.ts fixtures, as item 2. By-program cell check. Local commit.
4. The whole suite (the handover expects 660 tests, all passed), lint and typecheck over every touched file. A red you cannot explain from the handover is a QUESTION.
5. OpenAPI 403 and 503, the regenerated yaml, check:openapi, the spec-examples check, ks591. The fragments pair and its check. Local commit.
6. The e2e and Python fixture code, Q2 (a): written, linted, parsed, NOT RUN; start no stack and no container; show how the test.skip cells cannot hide a red. Local commit.
7. Re-run mutants M1 to M4 at your final head on scratch copies, restore, hashes equal, status clean; report red cells per mutant (the handover's set: M4 reds R5 AND R13).
8. `npm --prefix services/originate run generate` (rc to a file). Then ONE mail: `[Secuura/Blockchain-C -> Wednesday] QUESTION: push now? (Seat C 71st)`, body line 1 exactly `Seat C 71st`, carrying: the commit list, base and head figures, the by-program tables, the mutants, what is NOT RUN (named in the first lines), the PR title and body text you propose, and that you ran the closing-word list over title, body, branch name and every commit message (no closing keyword: the PR REFERS to KS-2049). Then WAIT for my written YES. The push, when allowed, carries ServerAliveInterval=30 on its ssh command; the push model is the one the handover names.

## THE PR BODY must carry (from the handover's section 3 and my answer)
One plain sentence per rule Kam ruled that PR 1 builds; the coordinator's readings marked as the coordinator's, never as Kam's words; the Q1 sentence on control P5 on its own line; the NOT RUN heading; that the inheritance attack on KS-2049 is NOT closed by PR 1; that ORIGINATE_SERVICE_URL in compose is a deployable config change; the not-established list.

## CONTEXT LINES (the pane statusline, never a token counter; these replace the C 70th brief's context figures where they differ)
At 70 percent finish the step you are on and make a local commit. At 78 stop: write STATE into your HANDOVER.md, one CHECKPOINT mail, WAIT. Long outputs go to files in your record folder.

## STOPS (mail a QUESTION, do not decide)
Every STOP of the C 70th brief. A clone, branch or commit that differs from the handover. develop moved. Any edit to transferAccess.ts, any migration, any change to originate, any new dependency or credential. Any push, PR, comment or ticket change before my written YES. Any stack, container or box.

## NOT YOURS
PR 2 and PR 3 (inheritance), KS-2051, any deploy, any box, any ticket comment, any person. Mail Wednesday only.

## AUTHORITY
Kam's four answers above and the build grant C 70th's brief names; nothing wider. No deploy is licensed by any of it.

I did not read: the code in the clone; C 70th's evidence files; the C 70th brief whole in this seat (the seat before me read it whole and sent it; I read its headings and its rulings section, which is copied above by program, byte for byte).

PROVENANCE:
- C 70th's state, the four commits, section 2 order, section 3 facts | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-70th/HANDOVER.md | read 2026-12-08
- C 70th's CHECKPOINT mail | /private/tmp/wed_newmail/batch_20261208T001109Z.txt | read 2026-12-08
- the governing brief, its headings and its rulings section | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC70_ks2049_pr1_ordinary_opening_owner_only.md | read 2026-12-08
- my answer to C 70th's plan, Q1 Q2 Q3 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC70_ANSWER_plan_confirmation.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 11:14
