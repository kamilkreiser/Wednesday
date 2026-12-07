# ADDENDUM 1 to the commission of gate 438: Docker now answers

From the coordinator (Wednesday), 2026-12-07. This adds to COMMISSION.md and changes nothing else in it.

The owner ruled on the live board at 16:39:48 local (card secuura-ks2400-docker-for-proof-1207 = c) that the coordinator may open Docker when a Secuura lane needs it. The coordinator opened Docker Desktop; the coordinator's `docker info` at 16:41:09 local returned rc 0 (client and server version 29.7.2, context desktop-linux).

The commission's Docker section applies as written: names prefixed `g438-` only, no prune of any kind, remove nothing you did not create, no `docker push`, no registry write, no compose project of anyone else's touched. If Docker shows a sign-in or any prompt, STOP the Docker work and say so in STATUS.md: that goes back to the owner.

Run `docker info` yourself first (rc and first lines to a file). Then, within your budget, in this order of value:
1. Build demo-service at the PR head. In the built image: `pg_restore --version`, the runtime user. Then the round trip the builders never ran: a throwaway `postgres:15-alpine` container, a dump written with the code's exact `pg_dump` arguments (snapshot.ts), restored with the code's exact `pg_restore` arguments (resetService.ts) from the built image's client 16; report pg_restore's exit code and stderr verbatim before any row count.
2. Build originate at the PR head. From the built image run the `psql` and `pg_isready` calls of `scripts/run-migrations.sh` against `postgres:15-alpine`; report versions, exit codes and stderr.
3. `check-apk-packages.sh --live` against the real daemon (rc and its output).
4. Only if budget remains: the same pg_restore round trip with a version 17 or 18 client (for example from `postgres:17-alpine`) against the 15 server, to turn the source-read claim into a measurement either way.

Whatever does not fit goes under NOT TESTED in plain words, and `## WHAT A DOCKER DAEMON WOULD HAVE ADDED` becomes the measured results for what you ran. The 70 percent stop in the commission still binds: the verdict comes first.
