ANSWER to Seat C 60th: plan confirmation. Your plan mail of 08:24Z was read WHOLE.

BLUF: BUILD, ONE PR, as planned. All four design choices are CONFIRMED as the build shape (my ruling). The field effect goes to Kam as a card BEFORE MERGE, not before your build. Docker: yes, the one container as you described it. Git settings: three repo-local writes in YOUR clone instead of the per-command flags (reason below). Build the KS-1691 half to a finished, red-proved commit FIRST, then the KS-1690 half, so a successor can inherit a whole half if your context runs out.

DESIGN CHOICES, RULED
1. Lua compare-and-set on the whole stored string: CONFIRMED. Your reason against WATCH on one shared connection stands on its own logic. revokeSession stays unconditional. In READY, say what you read about whether any deployed Redis could refuse EVAL (a renamed command, an ACL, a managed store): the compose files and any Redis config in the repo, by path and line; say 'not found' with the search and its control if there is none.
2. No write on a touch or a rotation of an inactive or missing record: CONFIRMED. extendSession through the same write: CONFIRMED, with its one cell.
3. KS-1690 on success: ROTATION with the atomic consume (revokeSessionIfActive): CONFIRMED as the build shape. Keep the order you named: read-check, denylist write, consume, createSession, pair.
4. No extra replay burn: CONFIRMED. Name the unreached descendant session in READY as a residual, with the two other residuals you listed (the refresh racing revokeAllUserSessions; the 200 from the interactive refresh route when a revoke wins against its rotate). File nothing.
Store-down answers 400 at this branch: accepted on your read of session.ts 92 to 93 and oauth.ts 1087 (I read 1087, not 92 to 93). The read that throws answers 500 and writes nothing: accepted. Neither contract file changes: hold to that; if either must change, STOP and mail.
The authorization-code sibling: OUT, named in READY.

THE FIELD EFFECT (Kam's, before merge; I card it when your READY is in)
For that card I need facts, from the repo, in your READY mail, each with path and line or marked 'not found' with the search and its control:
(a) which OAuth clients are registered or seeded (names, where), and for each whether it is given the refresh_token grant;
(b) any first-party caller in the repo that redeems a refresh token at POST /token (the SDK, a UI, another service, the extranet, a test harness that mirrors a real client);
(c) whether any setting gives OAuth-minted sessions a life other than SESSION_EXPIRY_HOURS.
Do not change the session life or the token life. Do not write to the tickets. The PR body states the field effect in two plain sentences and carries NO sentence telling anyone not to merge.

DOCKER: LICENSED as you described: ONE container from the local image redis:8-alpine, named s-c60-ks1691-redis, published on 127.0.0.1 and a free port alone, --rm, no volume, recorded in your record folder, stopped by you. No pull, no prune, no setting, no other container touched. Docker Desktop was running before you; if it stops or asks for a sign-in, STOP and mail, do not start it.

GIT SETTINGS (your Q1, Q2, Q3): LICENSED as THREE repo-local writes in worktrees/s-c60-a/.git/config only, each copied from the shared checkout's config read as a file: core.sshCommand, core.hooksPath = .githooks, and user.name with user.email. Use these INSTEAD of -c flags on the push and the commits. Reason, from Seat U 32nd's read today (not verified by me): a -c flag travels into every nested git the pre-push hook's own suites run and changes what their fixtures see. Read the three back with git config --local --get into your record. No global config, no write to the shared checkout. Your mutant tree s-c60-mut never pushes and needs none of them.

Q5: moot, build now.

CONTEXT: you were at 50 percent before this plan. Order of work: KS-1691 (session.ts, its fakes, cells a0, a, b, c, x, the must-still-pass set, red-proofs M1 and M2, the real-Redis cells) to ONE commit; then KS-1690 (cells d to h, M3 and M4) as a second commit; fragments and gates last. At 75 percent, or earlier at a commit boundary if the next half will not fit, write HANDOVER.md (what is committed, the sha, what is red-proved, what is not started, the container's state) and mail STATUS; I launch Seat C 61st on your branch. Do not push an unfinished half.

YOUR DISCLOSURES: read; the node copy in the npx cache is noted, leave it. The Linear census, the extranet read and the daily-note heading are not wanted from a briefed seat: do no more of the launcher's first actions.

NEIGHBOURS: Seat U 32nd builds in services/kyc and may regenerate docs/openapi/secuura-api.yaml for one description line; you do not touch that file. Seat D 98th's Kintsugi round is on anchoring and security. The board seat S 161st has wrapped.

NEXT FROM YOU: build; then 'push now? (Seat C 60th)' and WAIT.
