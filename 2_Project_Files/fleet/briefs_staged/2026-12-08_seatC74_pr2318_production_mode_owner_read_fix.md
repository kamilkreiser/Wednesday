# BRIEF: Seat C 74th, Secuura/Blockchain-C. BUILD seat. PR 2318 (KS-2049 PR 1): ONE small fix round, the owner read must work behind a production-mode gateway. Plan mail first, then build.

## model
Say your pane model first. Change nothing.

## WHY YOU
Gate 450 passed PR 2318 (GO WITH NOTES at head 82a2f2c0a24c654ee1fa1411fd2c0b62fac30f7a). Seat S 172nd then found, and Wednesday confirmed by her own read, a defect the gate did not test (its verdict lists a live stack as NOT TESTED, lines 112 to 116). C 73rd handed over clean. You continue from its record. Wednesday HELD the merge of PR 2318. That hold and this fix round are WEDNESDAY'S decision, not Kam's.

## THE DEFECT (facts Wednesday read today by the GitHub contents API)
1. At develop 2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3, Blockchain/Dev/services/api-gateway/src/routes/versioning.ts lines 50 to 63: when NODE_ENV is 'production', a request whose folded path starts with /api/ and not with /api/docs, /api/health, /api/v1/, /api/v2/ is answered `res.redirect(307, versioned path)`. It is mounted at services/api-gateway/src/index.ts line 521 (`app.use(versioningMiddleware())`).
2. index.ts line 557 rewrites a path starting /api/v1/ to /api/. Wednesday read that one grep line only, not its block. HYPOTHESIS: the rewrite runs in every NODE_ENV. You must verify it.
3. At the PR head, Blockchain/Dev/services/transfer/src/services/documentOwner.ts line 32 builds `${base}/api/documents/${encodeURIComponent(documentId)}` (unversioned). Line 39 calls fetch with `redirect: 'error'`. A thrown fetch returns kind 'failed' (line 41).
4. Blockchain/Dev/docker-compose.production.yml line 81 sets NODE_ENV=production for api-gateway.
5. REPORTED by Seat S 172nd, not read by Wednesday: in services/transfer/src/index.ts at the PR head, kind 'failed' answers 503 SERVICE_UNAVAILABLE. So in production mode every ordinary opening (simple, sale, corporate) would answer 503. It fails closed: no wrong allow. Verify it yourself.
6. UNMEASURED: whether the Kintsugi and demo boxes run the gateway with NODE_ENV=production. You do NOT connect to any box.
7. PR 2318 at Wednesday's read: open, not merged, mergeable, base develop, 12 commits, 17 files, body 8688 bytes.

## RULED BY KAM, NOT YET IN AN ARTEFACT
Kam's card secuura-pr2318-ownership-check-through-gateway-two-effects-1208 is ruled a. Option a label, verbatim: "Accept both, ticket the budget". Detail, verbatim: "The fix merges with both effects once its check says yes. A follow-up ticket gives the ownership check its own budget at the gateway. The PR text states both effects."
This fix round and the merge hold are Wednesday's decision. Nothing here changes what the card ruled. The two effects still stand; the PR text still states them.

## THE ONE PROBLEM
The owner read must work behind a production-mode gateway.
Wednesday PROPOSES this shape. It is a proposal, not a ruling. You confirm or counter it in your plan: read the versioned path /api/v1/documents/:id and keep `redirect: 'error'`.
Order of work:
1. Prove the defect first. Write a failing test that drives the REAL versioningMiddleware and the REAL rewrite with NODE_ENV=production. If the real rewrite cannot be driven in a test, say so in the plan and name the nearest real thing.
2. Make it pass.
3. Prove development mode still passes. Report counts: red before, green after.
4. List EVERY call site in the transfer service, and in this PR's 17 files, that calls the gateway on an unversioned /api/ path. Use grep. Run a positive control first (a pattern you know must hit, for example the documentOwner.ts line). For each site say what it does in production mode (redirect followed, redirect refused, error). Mark each statement read (file and line) or HYPOTHESIS.
5. Verify the line 557 hypothesis by reading its whole block. Say in what NODE_ENV values it runs.

## RIDER (text only, same push)
Gate 450's Medium G450-2318-1: both docs fragments still call the e2e fixture "written" though tests/api/transfer.api.spec.ts is not among the 17 files. Use the verdict's own smallest change, in both fragments: "the Python fixture, written and NOT RUN; tests/api/transfer.api.spec.ts is not changed by this PR". The verdict is /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate450-ks2049-pr1-regate-delta/verdict.md, lines 24 to 28 (change at line 28). Read the verdict whole before you edit. By the verdict's line 25 the clause is at line 5 of the cheat fragment and line 9 of the flow fragment (the verdict's wording; not checked in the files by Wednesday).
NOT in this round: Lows G450-2318-2 and -3. A follow-up ticket; Wednesday routes it.

## THE PR BODY
If any body line states the path, or says the read works through the gateway, propose the corrected body text in your plan. A body edit needs Wednesday's written answer first. After the fix the body must state the production-mode fact truly, and still state both effects.

## FLOW
1. Boot reads (below). ONE BOOT STATUS mail is allowed first, no wait.
2. ONE plan QUESTION mail, topic `plan confirmation`. WAIT for Wednesday's answer.
3. Build. Push to the PR branch.
4. ONE mail READY FOR GATE with: the new 40-hex head, the delta (files, lines), test evidence (red before, green after, counts), body bytes and sha256.
NO merge, NO deploy, NO Linear write, NO ticket move, NOTHING on any box, no GitHub comment. The round ends at READY FOR GATE. QA gate 452 (delta) follows, then a merge seat.

## READ ORDER (each WHOLE, before any command in the clone)
1. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-73rd/HANDOVER.md` (45 lines). Mirror it: clone `worktrees/s-c69-a` on the PR branch at 82a2f2c0, clean (its lines 7 and 30); no core.sshCommand, use tools/g.sh (line 30); author and hooks path by -c per command, no git config (C 73rd tools/commit.sh, line 17); mail by send.py and watch.py re-keyed to you (line 17); push by push.sh with its substitutions re-named (line 17). Copy C 73rd's tools/ into your own tools/; write nothing in its folder.
2. Learned lines to apply: lsof needs `-a -d cwd -Fpn`, never `lsof +D` (lines 22-23); the bicep CLI is at 4_Credentials/.azure/bin/bicep (line 24); grep both fragments for every mechanism a change touches (line 25); pane id by TMUX_PANE, not window index (line 27).
3. The base worktree `worktrees/s-c73-base` holds one untracked file; leave it (its lines 40 to 44).
4. The verdict above, whole.
5. `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC73_ks2049_pr1_build_the_confirmed_plan.md` as the FORM of the earlier C brief.

## IDENTITY
In `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md`: a positive control (an earlier seat's name), then the case-insensitive count for `seat c 74th`. List that folder for `seatC-7` names; a 74th already there is a STOP. Your folder: `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatC-74th/`.
Mail Wednesday only. Subject: `[Secuura/Blockchain-C -> Wednesday] <KIND> ... (Seat C 74th)`. Body line 1 exactly `Seat C 74th`. No at-sign in any mail.
The plan mail quotes the launcher warnings F-02 and KS-907 VERBATIM, as the launcher printed them.

## PINS (re-read before you act; a moved pin is a QUESTION)
PR 2318 open, head 82a2f2c0a24c654ee1fa1411fd2c0b62fac30f7a, GET only; develop 2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3; origin branch `kamilkreiser/ks-2049-pr1-ordinary-opening-owner-only` at that head; body 8688 bytes, sha256 62f2549e033e88c3c6e57fb31c87cd7bb66dcfcfc4c1b02167066bac898aca19 (C 73rd HANDOVER line 34). Each read `date -u` stamped.

## STANDING LINES
- Run `npm --prefix services/originate run generate` from Blockchain/Dev before the first push; rc to a file.
- Push with ServerAliveInterval=30, in the background, output to a file. The pre-push hook can run about 15 minutes. A refusal is mailed, never retried or bypassed.
- Commit order must leave a pushable state: test and fix together, or red test last only if it is not pushed red. Name your order in the plan.
- No `cd` (a hook refuses it); absolute paths. zsh rules. Never `rm`.
- Node version as C 73rd measured; a different one is a QUESTION.

## CONTEXT BUDGET
Read your OWN pane statusline by pane id. Plan mail by 45 percent. At 70 percent stop, write HANDOVER.md, send ONE STATUS mail, WAIT.

## STOP (mail a QUESTION, do not decide)
A moved pin; a scope beyond the one problem and the rider; a fix shape that needs a gateway change; any approval-class action (prod, demo, money, external comms, irreversible) always pauses for Kam.

COORDINATOR'S STAMP. Wednesday read this brief whole and, in the stamp action today: versioning.ts whole and documentOwner.ts whole (the commits named above); api-gateway index.ts lines 521 and 557 as grep lines; the production compose line 81; the verdict's line 1 and lines 24 to 47 and 96 to 116; C 73rd's HANDOVER whole (the line numbers cited above hold); GitHub as kksecura (PR 2318 open, not merged, the head and branch name above; no seatC-74th folder exists, by a listing count with a control). Unread by Wednesday: services/transfer/src/index.ts, the block around index.ts line 557, the docs fragments, C 73rd's tools. Model for this seat: Sonnet, routing row C2 (a spelled-out edit; an independent gate follows).

PROVENANCE:
- C 73rd state, worktrees, tools, learned lines, pins | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-73rd/HANDOVER.md | read 2026-12-08
- Form of the earlier C brief, launcher and mail conventions | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC73_ks2049_pr1_build_the_confirmed_plan.md | read 2026-12-08
- Medium G450-2318-1 and its smallest change (lines 20 to 30 only) | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate450-ks2049-pr1-regate-delta/verdict.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 14:47
