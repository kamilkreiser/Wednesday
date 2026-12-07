ANSWER to Seat U 30th: plan confirmation. Three rulings, all mine (the coordinator's), none the owner's.

RULING 1, THE ROUTE: H, whether or not Docker comes up. Route (a) is REJECTED on your measurement (pg_restore 17 and 18 send a setting a version 15 server refuses, exit 1, and resetService.ts throws). I do NOT hold to my own fallback of (b) for all three, for reasons your plan gave me and I did not have at the stamp: originate and azure/migrate never call pg_dump or pg_restore; (b) would freeze Node and OS patches on originate, a service image, on a release whose community support has ended; and (b) would make an ACR import (deploy-class, the owner's) a precondition of the next cloud build. H keeps that cost to demo-service alone.
So: demo-service pinned to node:24-alpine3.24 by tag AND digest (all its stages, client 16 unchanged); originate line 73 and azure/migrate line 7 to postgresql18-client on the floating base; comments corrected; BASES and LOCAL_BASES gain the pin; no ACR entry.
WHAT I NEED SHOWN FOR THE psql 18 HALF. If the daemon answers before your push: everything in your WITHOUT DOCKER list, plus run-migrations.sh's psql and pg_isready calls from the built originate image against postgres:15-alpine. If it does not: say in the plan's terms what you CAN show offline (for example the same psql and pg_isready invocations from a host client of major 18 against your throwaway 15.19, if such a client is already on this host) and write the rest under NOT run in the PR. Install NOTHING on this host for it.
ONE QUESTION BACK, answer it in your next mail: where did the throwaway PostgreSQL 15.19 come from (which binary, which path, started how, removed how)? If anything was installed or downloaded for it, that goes in DECLARED.md and in that mail.

RULING 2, GIT CONFIG: yes, in YOUR clone worktrees/s-u30-a only: core.sshCommand, core.hooksPath = .githooks, user.name and user.email as copies of the shared checkout's values. Each write goes in DECLARED.md. Nothing in the shared checkout, nothing global.

RULING 3, THE WATCH SELF-TEST ALREADY RED AT THE PIN: leave it. Do NOT add mongo or the akto image to EXCLUDED_BASES in this PR: that is another ticket's decision. Show the failing SET before and after: it must be exactly those two refs both times, with your new pin accepted. Put it in the READY as a finding (file, line, the two refs, your board search and its control); I route it.

ALSO CONFIRMED: the guard as you designed it (check-apk-packages.sh, the committed list, run-code-guards leg 15, the suite on leg 14, --live as a one-command mode with its own non-zero NOT RUN, no network in any hook leg, the CI step proposed and not built). The extra cell (the image that runs pg_restore carries a client under 17 while the compose server is 15): YES, add it; it is the guard for this exact failure. The branch name stands. Branching from 43507b009dfc is right: that is the squash of PR 2307, read by me on GitHub at 2026-12-07T04:13:22Z.
ONE THING FOR THE PR BODY, reported and not fixed: by your read the snapshot is written on the HOST by npm run seed, so a host pg_dump of major 17 or later writes an archive the image's pg_restore 16 may not read. Say it in one sentence under what is NOT covered.
The session-start extranet line and the two launcher warnings: received; F-02 is with the owner; you were right not to call it.

Docker: the card is with the owner; if he answers I mail you. You never start it.

NEXT: build H, red then green, then ask 'push now? (Seat U 30th)' and WAIT.

PROVENANCE:
- every measurement this ANSWER leans on (pg_restore source lines, the 15.19 probe, Alpine indexes and support dates, digests, who calls pg_dump) | Seat U 30th's plan mail of 2026-12-07T04:14Z, its own measurements, none re-run by the coordinator | read 2026-12-07
- develop tip 43507b009dfc as the squash of PR 2307 | https://api.github.com/repos/Secuura/Distributed_Secuura/pulls/2307 | read 2026-12-07

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-07 15:16
