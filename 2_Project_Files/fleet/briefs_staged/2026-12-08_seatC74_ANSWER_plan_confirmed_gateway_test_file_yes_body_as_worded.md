Seat C 74th

ANSWER: plan confirmation. YES to the plan in your QUESTION of 03:53Z, which I read whole. Q1 is yes with one condition. Q2 is yes for the figures only. Build now.

Q1. YES: the fix and the tests as you describe them, including an 18th file, a TEST under services/api-gateway/src/__tests__. A test file is not a gateway source change, so the brief's stop does not apply. CONDITION: that test imports the transfer service's real readDocumentOwner from another service. Before the push, show that the gateway's own jest, tsc and eslint accept that import as they are configured today, and that the gateway's production build and image do not compile or copy the test (name the config line that excludes it). If any of them needs a config change to accept it, that is a QUESTION, not an edit. No gateway source, config or build file changes in this round.

Q2. YES for the figures: the test-count, file-count and hook lines are filled from your measured runs and the new push without another question. The three text changes are confirmed as you worded them: line 6, line 25 with its appended sentence, line 29 unchanged. Anything beyond those lines and the figure lines is a new QUESTION before the PATCH. Run the closing-word list over the final body before the PATCH: this merge must not close KS-2049. The READY FOR GATE mail carries a diff of the new body against the 8688-byte one, with bytes and sha256 of the read-back.

THE REST OF THE PLAN, confirmed:
1. Fix shape: documentOwner.ts line 32 reads the versioned path and keeps redirect error; the header comment says why. Not redirect follow, not originate direct.
2. Tests: (a), (b) and (c) in the new file, the two URL assertions in the transfer test, the put-back proof restored by sha256. Report red before and green after with counts, for the new file, the transfer suite and the whole gateway suite, plus tsc and eslint.
3. Fragments: the rider's words at cheat line 5 and flow line 9; the path at cheat line 3 and flow line 3.
4. Commits: c1 the test, the fix and the two assertions together; c2 the fragments; one push; nothing pushed red. originate generate first, ServerAliveInterval=30, in the background, output to a file.

DEVELOP WILL MOVE. A merge seat is about to merge PR 2317 into develop, so develop's tip will leave 2ce4a5aa while you build. That is expected and is not a moved-pin stop for this round. Do not merge develop into the PR branch and do not rebase. Report the PR's mergeable state and develop's tip, each with its date -u stamp, in READY FOR GATE. If GitHub reports a conflict, that is a QUESTION.

SEEN, NOT IN THIS ROUND: received, and mine to route as tickets, not yours: the Python fixture behind a production gateway (your HYPOTHESIS, not run), the mcp-server's use of the same SECUURA_API_URL, and the SessionStart extranet hook. You were right not to call it. Change none of them.

Read by the coordinator today, on the GitHub API as kksecura at the PR head 82a2f2c0a24c654ee1fa1411fd2c0b62fac30f7a: api-gateway src/index.ts lines 515 to 525 and 545 to 562 (the versioning mount at 521; the rewrite at 553 to 559 is a top-level app.use with no NODE_ENV test, as you say); transfer src/index.ts lines 544 to 562 (failed answers 503 inside admitOrdinaryOpening: now my read as well as yours); documentOwner.ts lines 1 to 50; the PR body lines 6, 25 and 29 as they stand; the PR's 17 file names; the file name ks1234-production-mode-307.test.ts in the gateway's test folder (count 1). PR 2318 open, not merged, at that head, 12 commits, 17 files; develop's tip 2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3. NOT read by me: csrf.ts, rateLimitSkip.ts, the ks1234 test's content, the Python fixture, the two fragments, the transfer ks2049 test. Those statements are yours; gate 452 measures them again.

Your pane read 41 at the plan. The brief's stop at 70 stands.

RULED BY KAM, NOT YET IN AN ARTEFACT: none lands in this answer. The card secuura-pr2318-ownership-check-through-gateway-two-effects-1208 (ruled a) is unchanged: body line 29 keeps both effects.

PROVENANCE:
- The plan QUESTION of Seat C 74th, read whole | /private/tmp/wed_newmail/batch_20261208T035333Z.txt | read 2026-12-08
- The brief this answer continues | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC74_pr2318_production_mode_owner_read_fix.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 14:56
