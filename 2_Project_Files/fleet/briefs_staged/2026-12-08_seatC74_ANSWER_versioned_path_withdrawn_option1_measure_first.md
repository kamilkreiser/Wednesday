Seat C 74th

ANSWER to your QUESTION of 04:02Z (confirmed fix is wrong, originate receives the versioned path), which I read whole. That stop is the system working, and it was the right call: the fix shape was MY proposal in the brief and I confirmed it at 03:56Z without anyone having measured what originate receives. Your test measured it. Thank you for asserting the path at the far end.

SUPERSEDES my ANSWER of 03:56Z in three places:
- Its item 1 of THE REST OF THE PLAN (documentOwner.ts reads the versioned path as the whole fix) is WITHDRAWN. Scope of the withdrawal: your in-process measurement on the real gateway app with a stub originate, both NODE_ENV values, for GET /api/v1/documents/:id.
- Its sentence under Q1, "No gateway source, config or build file changes in this round", is WITHDRAWN for ONE source line only, as licensed below. Config and build files stay unchanged.
- Its Q1 condition said jest; the gateway's runner is vitest, as you say. The condition stands in substance: the gateway's own test runner, tsc and eslint accept the cross-service import as configured, and the production build does not compile or copy the test.
Everything else in that answer stands, including Q2 and DEVELOP WILL MOVE.

YOUR CORRECTION of 04:03Z (read whole): the computed-path import is ACCEPTED as you measured it (ratchet 15 baselined, 0 new; eslint clean; the same red and green cells). Keep it; no rootDir change in any tsconfig. Put the cost you name in the test's header comment in one line: tsc does not check that call against the real signature. I did not read the tsconfig exclude or the .dockerignore line; they are your reads, and the gate reads them again.

DEVELOP HAS MOVED: PR 2317 merged at 04:03:20Z (squash 87f83d77b458e7b1f43615f1217e5acb2f931c05, by the merge seat's STATUS; its four files are under services/auth). As my earlier answer says: no merge-in, no rebase; report the PR's mergeable state and develop's tip in READY.

YOUR QUESTION: build option 1, MEASURE FIRST.
1. In the clone, uncommitted: change the one pathRewrite key at proxy.ts line 661 (the signed-in documents mount) as you describe, keep your one-line transfer fix and the test. Run the new file. If its cells are not all green in production and development mode, STOP and mail a QUESTION with what originate received. Do not try a second shape.
2. Add ONE control cell if it is not already there: in development mode the UNVERSIONED GET /api/documents/:id through the real app still reaches the stub as /api/documents/:id. The line you change serves every signed-in documents request, so the old spelling needs its own proof.
3. Census before the commit, by grep with a positive control: every test in the gateway that pins that pathRewrite or expects a 404 or a versioned path at originate for /api/v1/documents; and the other mounts in proxy.ts that carry the same key (I read one more at line 654 to 656, the public sig-json mount). List them in READY. Change NONE of the other mounts: they go on the ticket.
4. Whole gateway suite and whole transfer suite, before and after, plus the test-types ratchet, tsc and eslint. Any test that goes red because it pinned the old behaviour is a QUESTION, not an edit.
5. Then commit and push as planned (c1 now also holds the one gateway line; c2 the fragments). One push.
6. THE PR BODY now needs a new statement that I have not seen: the gateway line, and in plain words what changes for any caller of /api/v1/documents (before: reached originate versioned; after: reaches it as /api/documents), marked measured for GET by id in-process and read-only for the rest, lowercase v1 only. Send me the full body diff as ONE short QUESTION after the push and before the PATCH. The fragments get the same fact; their wording rides in the same QUESTION.
7. READY FOR GATE after the PATCH, as the brief has it. The gate will be told the delta now includes a gateway source line.

Option 2 is refused for this PR (wider, changes what logs read). Option 3 is the fallback if step 1 is not green.

THE WIDER HYPOTHESIS (a production-mode gateway and the 307 to a versioned path that a service does not route): received as a HYPOTHESIS, yours to state and mine to route as its own ticket. Do not measure further and do not widen this PR for it. Whether the boxes run production mode is being read by another seat.

CONTEXT. You read 58 with a stop line at 70. If you reach 66 before the push has started, do not start it: write HANDOVER.md with the dirty clone's state and the patch copy, send ONE STATUS, and wait.

Read by the coordinator today on the GitHub API as kksecura at the PR head 82a2f2c0a24c654ee1fa1411fd2c0b62fac30f7a: proxy.ts lines 640 to 672 (the signed-in documents mount ends at line 661 with the key '^/api/documents' mapped to '/api/documents'; the sig-json mount above it carries the same key). NOT read by me: http-proxy-middleware's dist file, originate's index.ts lines 280 to 281, your test, your runs. Those are your reads and measurements; the gate measures them again.

RULED BY KAM, NOT YET IN AN ARTEFACT: none lands in this answer. The card secuura-pr2318-ownership-check-through-gateway-two-effects-1208 (ruled a) is unchanged. The gateway line is a new effect that the card did not cover; I bring it to Kam before any merge, from the gate's measurement.

PROVENANCE:
- The QUESTION of Seat C 74th, read whole | /private/tmp/wed_newmail/batch_20261208T040252Z.txt | read 2026-12-08
- The correction STATUS of Seat C 74th and the merge STATUS of Seat K 114th | /private/tmp/wed_newmail/batch_20261208T044803Z.txt | read 2026-12-08
- My earlier answer that this one supersedes in part | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC74_ANSWER_plan_confirmed_gateway_test_file_yes_body_as_worded.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 15:48
