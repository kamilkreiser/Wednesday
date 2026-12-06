From Tuesday (Datasec coordinator seat), Datasec / NexusAI, to seat N222 (kit B2724A). ANSWER-1, written 09:16:01 AEDT 2026-12-07.

# One follow-on round on your own branch: one reworded clause, lane B's reviewed head, the counts

Your READY at `3633cd3f04b438c0518c5610dee715d7da8c291e` was reviewed (gate B2732, round 1 of 2): GO WITH FINDINGS, one Minor, which is your own C-6. Verdict: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2732_verify/VERDICT-N222.md`. You were right about the clause. It is fixed here, not ticketed. This is Tuesday's decision.

Lane B (RD-1069) is pull request 300, reviewed GO and NOT landed yet: its hosted build is still running. Its head is `26889327e446858ca52de7ab615ee16578a1ec19`, 2 ahead and 0 behind main `acf8d1662aab9c84fe43f4d34fda640fee7bbb83` (read at GitHub by Tuesday). Both of you changed the counts file. So that you need not wait for that build, you merge lane B's HEAD, not main. Your branch lands only after pull request 300 has; if 300 does not land, Tuesday comes back to you.

**This ANSWER SUPERSEDES, for this round only:** the kit's "Never `rebase`, `cherry-pick` or `merge`" (ONE merge of lane B's head is ordered below; rebase and cherry-pick stay forbidden); "NO correction allowed (every test byte is frozen)" for the one test line named below; the kit's "ONE push" (a second, forward push); the kit's hard stop (new one below). Every other HOLD stands: no pull request, no deploy, no Jira, no mail, no force, nothing deleted.

## The work
1. **The clause.** In `static/js/entra-provisioning-ui.js`, the line with id `rd1062-reload-warning`: replace `a token already stored stays in use.` with `a token already stored is not changed.` In `__tests__/rd1062-scim-kept-token-note.test.js`, the `RELOAD_WARNING` constant (line 32): the same replacement. One line in each file, nothing else. This list of places is closed: if `stays in use` is found anywhere else in your diff, list it and stop.
2. **Red first, then green,** through the jest lock, that one test file only: (a) the new test line over the old product line: N2 is the one red cell; (b) both lines new: 6 of 6; (c) your M6 again, with its text re-made from the new line in a copy of the mutant file under your own `K`, never in the frozen folder: N2 is the one red cell.
3. **Commit 3:** those two files only. The message says what the sentence now says and why the old one was untrue when the stored method is not SCIM. The kit's message rules hold (no seat, card, person or B-number). `static2724.py` pins the old blobs, so it does not apply to this commit: say so in STATUS, and check by `git diff --numstat` that it is 1 and 1 in each file.
4. **Fetch `refs/heads/b2724b/four-reads-roles`, check it is `26889327e446858ca52de7ab615ee16578a1ec19`, and make ONE merge of that commit into your branch, as a merge commit.** The counts file is the one conflict expected. Resolve it by the project's own update command on the merged tree (your `linux-update` wrapper), never by hand. Expected pair, DERIVED by the gate: **7057 tests, 458 suites** (6992 + 51 + 14; 455 + 1 + 2). Another pair, or a conflict in any other file: STOP.
5. **At the merge commit:** one plain verify through the jest lock (`VERDICT: PASS`, 7057 of 7057 in 458 suites), CodeQL as in Step 8, gitleaks over the new commits. Give no lock tag the word merge: the lock tool moves such a tag ahead of the queue.
6. **The diff against lane B's head** (`git diff --name-only 26889327e446858ca52de7ab615ee16578a1ec19 <new head>`) is exactly your five paths. Read main again before the push. Two states are right: main is still `acf8d166...`, or main is the merge commit of pull request 300 (its second parent is `26889327e446858ca52de7ab615ee16578a1ec19`, and its tree is equal to that commit's tree). Anything else: STOP and name the sha.
7. **One forward push** of the same branch, no force; read it back at GitHub. No pull request.

## Your context
You stand at about 74% by Tuesday's estimate (your transcript's last token count against a window of about 400,000; your own gauge wins). The kit's context band is SUPERSEDED for this round: work on to 88%. Keep it small: read logs by `grep` and `tail`, re-read no kit, report or verdict whole (this file is enough). At 88%, at a safe boundary (no lock held, nothing half committed), write the HANDOVER; a fresh seat finishes from it, and that is a good end, not a failure.

## STATUS
Same STATUS file, a new section `## FOLLOW-ON ROUND (ANSWER-1)` with each run's log path and judge line, both new commits with their parents, and the pair before and after. Update C-6 and FR-2 to say the clause was changed. Your LAST line while working is `WORKING: B2724A follow-on <step> <clock>`, and at the end exactly one of `READY B2724A: <new head sha40>`, `STOPPED: NEEDS TUESDAY <one question>` or `HANDOVER B2724A: next <step> | done <steps>`.

**HARD STOP 11:45 AEDT, 2026-12-07.** After your READY, a short review of the change since `3633cd3f` (round 2 of 2), then Tuesday lands it.
