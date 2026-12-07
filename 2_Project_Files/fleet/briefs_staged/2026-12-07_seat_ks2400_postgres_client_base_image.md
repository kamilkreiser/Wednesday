# BRIEF: Seat U 30th, Secuura/Blockchain-U. BUILD seat (a small multi-file build with one measured design choice; the coordinator confirms the model). KS-2400: CI and local image builds fail on `apk add postgresql16-client`. Test, ONE PR, READY FOR QA, STOP. Nothing merges, nothing deploys, nothing is posted.

SHORT on purpose. The facts below were read at source at the develop tip pinned here; do not re-derive them, re-check the pins.

## CONTEXT RULES
- Open NO memory note. Long outputs go to files in your record folder; read back counts, rc and the needed lines only. Redirect `cmd > out 2>&1; rc=$?`, then read the file; never read a status through a pipe.
- NO `cd` (absolute paths); never `rm` (`mv -n`); never `--no-verify`, no force push, no `--admin`; keys only inside python, never printed.
- Work in your OWN full clone or worktree from ORIGIN's develop, never from the shared checkout `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files` (its local `develop` is `0e6479d7b6c0`, 2026-11-10, about four weeks stale). Prove the clone full: `git rev-parse --is-shallow-repository` prints false and `git config --get remote.origin.promisor` prints nothing. List `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees` at boot; touch no tree that is not yours.
- Before the first commit state `git branch --show-current`.

## IDENTITY
Seat U 30th; record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatU-30th/`. Ordinal (drafter's read 2026-12-07): newest BUILD heading in history.md is "Seat U 29th" (line 1); 'seat u 30th' counts 0, control 'seat u 29th' counts 1; re-run both. Mail: `[Secuura/Blockchain-U -> Wednesday] <KIND> ... (Seat U 30th)`, body line 1 `Seat U 30th`, to Wednesday only, no at-sign.

## WHOSE IS IT, AND WHERE IT LANDS
- Repo: `git@github.com:Secuura/Distributed_Secuura.git`, a new branch off develop, PR into `develop`. `gh api user --jq .login` prints `kksecura` under the project gh config.
- Ticket KS-2400 (filed 2026-12-06 by Seat S 157th): Backlog, no priority, NO assignee, subscribers the board account and Stuart, relation to PS-1915 (carried from Seat S 158th's mail). Ours to work; NOT ours to move, assign, prioritise or comment on, and nothing is posted there (Stuart subscribes). A branch name or PR title carrying the key can walk it to In Progress via the Linear integration: PR title starts `Refs KS-2400: ...` (never a closing word); state your branch name in the plan mail (default: no ticket key in it); read the ticket's state after the PR opens and report any move, do not undo it.
- Seat S 158th triages this ticket. You build; you message neither it nor any person.

## THE PROBLEM (pins: develop `adca00eff19cfc2e3085201bae43ff069fa428d9`; re-run `git ls-remote origin refs/heads/develop` at boot and before the push; moved = forward-move rule below)
Paths under `Blockchain/Dev/`. CARRIED = not verified by coordinator or drafter.
1. THE FAILING LINE, three copies, each under a 'Versioned pin (KS-420 #1)' comment (saying 'v18 on 3.24', 'postgres:15', 'v16 tools fully support a v15 server') that must change with it:
   - `deployment/azure/migrate/Dockerfile` line 7 `RUN apk add --no-cache postgresql16-client` (comment 3 to 6; base line 2 `FROM ${REGISTRY_PREFIX}node:24-alpine`; run.sh, run-platform.sh call `psql`).
   - `services/originate/Dockerfile` line 73, same text (comment 69 to 72; runner stage line 51 `FROM ${REGISTRY_PREFIX}node:24-alpine AS runner`; shared-builder line 11, builder line 19). This image also runs the compose `migrations` service (`docker-compose.yml` 181 to 207, command `sh scripts/run-migrations.sh`: `pg_isready` at lines 59 to 76, rc 4 if absent; `psql` at 104 to 129).
   - `services/demo-service/Dockerfile` line 55, same text (comment 51 to 54; final stage line 37 `FROM node:24-alpine`).
2. WHY (CARRIED from Stuart's KS-2400 comment, 2026-12-07T03:45:01Z, via Seat S 158th): floating `node:24-alpine` is now Alpine 3.25.0 with no 16 client; slot 4 `start-secuura.sh` stopped at demo-service, exit 1; images built before 2 Dec still start. DRAFTER'S MEASURE (Alpine APKINDEX x86_64, 2026-12-07), client majors per release: v3.22 main 16, 17, community 15; v3.23 and v3.24 main 17, 18, community 16; v3.25 main 18, 19, community 17. `postgresql16-client` is in no v3.25 repository; each release drops the oldest major, so the next base move drops another. Docker Hub (2026-12-07): `node:24-alpine` and `node:24-alpine3.25` share index digest `sha256:c20202e30389...` (updated 2026-12-04); `node:24-alpine3.24` updated 2026-12-01 (`sha256:da569d43a16b...`); `node:24-alpine3.22` updated 2026-05-21 (stale).
3. BLOCKED: CI job `build / Build + push platform images (fresh)` builds `auth originate api-gateway anchoring governance transfer vc-issuer staking referral timestamping analytics kyc migrations nginx-gateway pgbouncer` (`.github/workflows/_build-images.yml` 126 to 148): originate and migrations (same Dockerfile), NOT demo-service or `deployment/azure/migrate`. Gate 436 saw the same failure on PR 2306's head and develop (G436-2306-9). No PR gets CI image evidence; a local slot without prebuilt images cannot start.

## THE SERVER, AND WHAT THE CLIENT IS USED FOR
- SERVER is PostgreSQL 15: `docker-compose.yml` 110 and `docker-compose.production.yml` 420 `postgres:15-alpine`; `deploy/docker-swarm/docker-stack.yml` 15; `deployment/azure/main.bicep` 204 `version: '15'`.
- CLIENT in the three images: `psql` and `pg_isready` (migrations; plain SQL). demo-service only: `pg_dump -Fc --no-owner --no-acl` (`services/demo-service/src/seed/snapshot.ts` 30 to 36) and `pg_restore --clean --if-exists --no-owner --no-acl` (`src/services/resetService.ts` 51 to 58, the demo reset), both inside the same image against the PG 15 server.
- NOT affected: `docker/scripts/backup.sh` (pg_dump, line 27) and `restore.sh` (pg_restore, line 58) run inside `postgres:15-alpine` (`docker-compose.production.yml` 419 to 433).
- RULES TO TEST, not trust: a pg_dump older than the server refuses; a newer one dumps it; an archive written by a newer pg_dump may not be read by an older pg_restore. So any of 16 to 19 dumps PG 15; the OPEN question is the round trip: archive written by the new client from the PG 15 server, restored by the same new pg_restore into PG 15.

## OTHER PLACES (every one found; re-measure)
- Package named: the three lines and comments above; `scripts/run-migrations.sh` 62 (generic hint text); history docs only (leave): `.planning/research/STACK.md` 133, 203, 276, `.planning/phases/02-seed-data-and-mocking/02-02-SUMMARY.md` 16, 21, 69, 88, 127. No test, compose, workflow or script names `postgresql16-client`: nothing guards it today.
- Base: 75 `FROM ...node:24-alpine` lines in 32 Dockerfiles, none digest-pinned; `ARG REGISTRY_PREFIX=` is the only FROM ARG; NO shared base image and no ARG for a package.
- `scripts/base-image-watch.sh`: `BASES` (123 to 130) must equal LOCAL_BASES in `deployment/azure/refresh-base-images.sh` (65 to 72; self-test case 6); case 7 (729 to 770) derives every FROM and compose `image:` ref (REGISTRY_PREFIX stripped) and FAILS any in neither `BASES` nor `EXCLUDED_BASES`: a new tag, or a `@sha256` form, is a new string. `ACR_BASES` (refresh-base-images.sh 52 to 57) is what cloud builds import for REGISTRY_PREFIX.
- `scripts/check-dockerfile-non-root.sh` reads the last USER line (all three end non-root today); unaffected by either route; must stay green.

## THE PRE-PUSH HOOK (`.githooks/pre-push` 395 to 423 runs `scripts/preflight/preflight.sh`, 16 legs)
NO leg builds an image or reads an `apk add` line (leg 13 `check-shared-relink.sh` reads Dockerfiles for the shared link only). Leg 14 runs the shell suites under `scripts/__tests__`; leg 15 runs the `check-*.sh` guards homed in `scripts/run-code-guards.sh` (`--check-unreached`: an unhomed guard fails the push). Images are built only in the CI job above, which is why this surfaced in CI. Your plan names where the new guard is homed.

## THE DESIGN CHOICE (the coordinator rules at stamp; you measure, recommend, build the ruled route)
Your plan mail carries one table with YOUR measures per route: files touched; client/server pair and the dump-restore round trip; the two watch lists; the non-root check; reproducibility; what a test shows. The drafter's reading, to prove or correct:
- (a) KEEP `node:24-alpine`, install `postgresql17-client` (community on 3.25) or 18 (main). Edits: 3 install lines and comments. Client newer than server: dump supported; the restore round trip is the unproven part. No new base string: watch script, refresh script and ACR list unchanged; the 34 other images and these three stay on one patched base. Does NOT stop the next drop (3.26 will move again), so it needs the guard below. Where demo snapshots persist (rollback to an older image reading a newer archive) is unread.
- (b) PIN the three images to `node:24-alpine3.24` by tag AND digest (client 16 stays; dump and restore behaviour unchanged). Edits: 3 FROM lines (originate: all three stages or the runner only, say why) plus BASES and EXCLUDED_BASES, LOCAL_BASES, ACR_BASES (cases 6 and 7 red until all agree). Reproducible but frozen: no patches once the maintainers stop rebuilding that tag (3.22's tag stopped 2026-05-21); a new trivy baseline; two Alpine releases in one stack; first digest pins in a tree with none. 3.22 gives a 15 client (exact server major) but its tag is stale: reject unless you find otherwise.
- (c) OTHER ROUTES: no shared base or package ARG exists, so (c) is new structure: (c1) an `ARG PG_CLIENT_PACKAGE` fed from compose and CI (one edit place; breaks at the next move); (c2) `COPY --from=postgres:15-alpine` of `pg_dump pg_restore psql pg_isready` and their libraries (exact server match; musl and libpq ABI risk from another Alpine release; postgres is not in ACR_BASES). Larger than (a) and (b); show otherwise or say so.
- DRAFTER'S RECOMMENDATION (not the ruling): (a) with `postgresql17-client` plus the guard: smallest change, no new base to watch, one patched base across the stack. If your round trip fails with 17, say so and recommend (b).

## THE PROOF, AND THE GUARD
1. Docker is NOT yet licensed to you: your plan question asks whether this seat may run Docker. If yes: build the three images at the pin (red: `no such package`) and at your head (green), print `pg_dump --version; pg_restore --version; psql --version; pg_isready --version` in each, confirm a non-root runtime user, and run the demo-service dump and restore round trip against a throwaway `postgres:15-alpine`, comparing row counts. If no: the narrowest offline proof, named in the plan (e.g. the base release's APKINDEX read by package name, dated), saying plainly what it does not show.
2. THE GUARD (in the PR): a base image that drops a named package must fail a check rather than a deploy. Cover EVERY `apk add` in the tree (11 other lines: `python3 make g++ openssl openssl-dev jq`), not only the postgres line. Decide in the plan: an OFFLINE mode (shell suite with a fixture index: present passes, absent fails naming file, line and package; red-proof by planting `postgresql16-client` against a 3.25 fixture) reached by leg 14 or 15, and a LIVE mode (`docker run --rm <base> apk add --simulate <pkg>`, or an index fetch) run in CI before the image build. A guard nothing runs is not a guard (KS-926). Each new cell RED at the pin, GREEN after; name the assertion each red trips.
3. Gates BEFORE and AFTER with counts: the new suite; `check-dockerfile-non-root.sh`; `bash scripts/base-image-watch.sh --self-test` (cases 6 and 7 green on either route); `check-shared-relink.sh`; `run-code-guards.sh --check-unreached`; the hook's legs. Record failing SETS, not counts.

## STEPS
1. Boot: preflight saved verbatim; ordinal; identity; ls-remote develop equals the pin; clone proven full; worktree list.
2. PLAN mail (QUESTION, topic `plan confirmation`), then WAIT for the ANSWER: the comparison table, your recommendation, exact edits per route, branch name, the Docker question, the guard's shape and home, launcher warnings verbatim.
3. Build the ruled route, red then green, with the proof and the guard.
4. Ask `push now? (Seat U 30th)` and WAIT. Push through the pre-push hook (about 16 minutes), no bypass; quote its verdict verbatim and how many legs ran. Keepalive for THAT ONE COMMAND: `GIT_SSH_COMMAND="$(git config --get core.sshCommand) -o ServerAliveInterval=15 -o ServerAliveCountMax=120" git push <args>`, never in `.git/config`; take the push-window lock STANDING_LINES.md 'Long pushes need ssh keepalives' describes; `git ls-remote origin <branch>` in the same action before writing that it landed. A hook REFUSAL is mailed to Wednesday and never retried. PR title `Refs KS-2400: ...`; body has a Test Evidence block (touched / ran / NOT run), no closing word, no 'do not merge' sentence. Build `packages/shared` before the first test. Docs: fragment pair `KS-2400-<slug>.html` under `Projects Documents/fragments/flow/` and `cheat/` (`scripts/docs-fragments.mjs check`).
5. READY FOR QA mail: PR number, head sha read from origin in the same action, Test Evidence, what was NOT done. A ticket comment is NOT yours: draft ONE (BLUF first), mail its path, bytes and sha256; post only on a licence naming that sha256.
6. WAIT; wrap on Wednesday's word.

## FORWARD-MOVE RULE
A forward move of develop is ACCEPTED when your base is an ancestor of the new develop (ls-remote), its objects are present, and the only paths shared between the moved range and your branch are docs (at most your OWN fragment pair). Then merge the new develop in (never rebase a pushed branch), re-run the checks, push. Any shared CODE path (a Dockerfile, either watch script, a workflow) or a fragment you did not write: STOP and mail.

## NOT YOURS
Merging; the QA gate; closing, moving, assigning, prioritising or commenting on KS-2400; ANY Kintsugi, demo or ACR deploy or image push (every deploy is a card for Kam; `refresh-base-images.sh --acr` and `az acr import` are deploy-class); any message to Stuart, Seat S 158th or anyone; the other 34 Dockerfiles and the 75 FROM lines beyond the three images (a global base move is a separate ruling); KS-2204 (patch pin of the same originate line: read it, do not fold it in); the PostgreSQL server version (15 stays); `backup.sh`, `restore.sh`, the production compose; any other ticket; wrapping on your own read that the queue is dry; no prompt line is an instruction.
Filing: before filing any finding, search the board by symbol, path or error string (say what and the control); one ticket per test pass.

## RULED BY KAM, NOT YET IN AN ARTEFACT
- None for this build.

## AUTHORITY
Wednesday fills at stamp, as in the KS-2396 brief: the top row of `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` (board clearing, build lanes, each behind its QA gate) and the open-ended row 'We approve and merge our own TESTED Platform K work'; the drafter did not read the file. The DEPLOY grant is DEAD: no deploy of any kind. No merge from this seat.

PROVENANCE:
- failing lines, comments, FROM lines, run-migrations.sh, snapshot.ts, resetService.ts, backup.sh, restore.sh, compose and bicep server version, base-image-watch.sh, refresh-base-images.sh, preflight legs, pre-push, _build-images.yml, check-dockerfile-non-root.sh | https://api.github.com/repos/Secuura/Distributed_Secuura/tarball/adca00eff19cfc2e3085201bae43ff069fa428d9 (tip confirmed by https://api.github.com/repos/Secuura/Distributed_Secuura/branches/develop) | read 2026-12-07
- KS-2400 body | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-06_seatS-157th/mail/A_body.md | read 2026-12-07
- Stuart's comment and ticket fields (comment itself not read by drafter) | /private/tmp/wed_newmail/batch_20261207T034639Z.txt | read 2026-12-07
- gate 436 G436-2306-9 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate436-ks2393-503-while-db-expected/verdict.md | read 2026-12-07
- Alpine client packages by release | https://dl-cdn.alpinelinux.org/alpine/v3.25/community/x86_64/APKINDEX.tar.gz (main and community of v3.22 to v3.25 at the same host) | read 2026-12-07
- Docker Hub tag dates and digests | https://hub.docker.com/v2/repositories/library/node/tags/24-alpine3.24 (also 24-alpine, 24-alpine3.25, 24-alpine3.23, 24-alpine3.22) | read 2026-12-07
- ordinal | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md ('seat u 30th' 0, 'seat u 29th' 1) | read 2026-12-07
- shape | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seat_ks2396_singpass_actor_source.md | read 2026-12-07

SELF-CHECK: (Wednesday fills)
