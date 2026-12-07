# DRAFTER REPORT: KS-2400 brief (Seat U 30th)

Pinned sha: `adca00eff19cfc2e3085201bae43ff069fa428d9` (read from `branches/develop` at the start; identity `kksecura` confirmed). All code reads were over the GitHub tarball of that sha, extracted in the session scratchpad; nothing under !CODING was touched; no git command run there; no Linear or GitHub write.

## Read whole
- The shape model `2026-12-07_seat_ks2396_singpass_actor_source.md` (75 lines).
- Seat S 158th's mail `/private/tmp/wed_newmail/batch_20261207T034639Z.txt` (1929 bytes).
- Seat S 157th's `mail/A_body.md` and `A_title.txt` (the KS-2400 body) and `evidence/gh_dockerfiles_pg_s157.out`.
- The Dockerfiles at the pin: `deployment/azure/migrate/Dockerfile` whole; originate lines 1 to 12 and 51 to 95; demo-service lines 1 to 10 and 37 to 75.
## Read in part
- Gate 436 verdict (finding G436-2306-9 and neighbours, lines 30 to 61).
- `scripts/base-image-watch.sh` lines 96 to 200 and 720 to 800 (BASES, EXCLUDED_BASES, self-test case 7); `refresh-base-images.sh` lines 40 to 75 and a grep.
- `scripts/preflight/preflight.sh` (leg headers by grep, lines 607 to 625 and 773 to 805), `.githooks/pre-push` lines 395 to 423, `_build-images.yml` lines 100 to 175, `check-dockerfile-non-root.sh` lines 1 to 40, `run-migrations.sh` lines 55 to 70, `snapshot.ts` 20 to 50, `resetService.ts` 28 to 70, `backup.sh` 1 to 40, `restore.sh` 1 to 20 and 50 to 70, `docker-compose.yml` 181 to 207 and 100 to 110, `docker-compose.production.yml` 410 to 440.
- Not opened: any workflow other than `_build-images.yml`, `start-secuura.sh` (grep only), the compose files under `docker-compose.local.yml`/`ci.yml`/`isolation.yml`, `docs-fragments.mjs`, `check-shared-relink.sh` body, `run-code-guards.sh`.

## Site list (every install or name of a pg client package, at the pin)
1. `Blockchain/Dev/deployment/azure/migrate/Dockerfile:7` `RUN apk add --no-cache postgresql16-client` (comment lines 3 to 6)
2. `Blockchain/Dev/services/originate/Dockerfile:73` same text (comment 69 to 72)
3. `Blockchain/Dev/services/demo-service/Dockerfile:55` same text (comment 51 to 54)
4. `Blockchain/Dev/scripts/run-migrations.sh:62` text 'postgresql-client package' (generic message, not an install)
5. `.planning/research/STACK.md:133, 203, 276` and `.planning/phases/02-seed-data-and-mocking/02-02-SUMMARY.md:16, 21, 69, 88, 127` (history docs naming postgresql-client or postgresql15-client)
Install sites that fail: 3. Sites by any name or mention found (counting each file with its lines as one): 5 (3 Dockerfiles, 1 script, 2 .planning docs as two files = 6 files). Headline: 3 install sites plus 3 mentions. Nothing in any test, compose, workflow or script names `postgresql16-client`, so there is no guard today.
Base pins: 75 `FROM ...node:24-alpine` lines in 32 Dockerfiles, 0 `@sha256` in Dev Dockerfiles. Other `apk add` lines (11): python3 make g++ (referral x2, staking x2, nft-certificate x2, auth x1, vc-issuer x1), originate lines 23 and 55 (openssl, openssl-dev), billing line 34 (jq).
Scripts calling pg tools: `docker/scripts/backup.sh:27` pg_dump, `restore.sh:58` pg_restore (both run in postgres:15-alpine, `docker-compose.production.yml:420`); `demo-service/src/seed/snapshot.ts:30` pg_dump -Fc; `resetService.ts:51` pg_restore --clean; `run-migrations.sh` pg_isready (76) and psql (104 to 129); `migrate/run.sh` and `run-platform.sh` psql; `start-local.sh:139` and compose healthchecks `pg_isready` inside the postgres container.

## Server version found
PostgreSQL 15: `docker-compose.yml:110` postgres:15-alpine; `docker-compose.production.yml:420`; `deploy/docker-swarm/docker-stack.yml:15`; `deployment/azure/main.bicep:204` version '15'; base-image-watch BASELINE_IMAGE `postgres:15-alpine`.

## Measures of my own (outside GitHub, all public GETs, 2026-12-07)
- Alpine APKINDEX x86_64 main and community for v3.22 to v3.25: pg client majors listed in the brief (3.22: 15 community, 16, 17 main; 3.23 and 3.24: 16 community, 17, 18 main; 3.25: 17 community, 18, 19 main). Only x86_64 read, not arm64 (should be the same).
- Docker Hub tag API: `node:24-alpine` and `node:24-alpine3.25` share digest `sha256:c20202e30389` (index), updated 2026-12-04; `24-alpine3.24` updated 2026-12-01; `24-alpine3.22` updated 2026-05-21.
These two reads were not named in the commission (GitHub-only for code); they are public registry and mirror GETs, no credentials, no personal data sent.

## Carried without checking
- Stuart's comment (3:45:01Z), slot 4 failure, 'slots built before 2 Dec still start', develop still asking for 16: all from Seat S 158th's mail.
- KS-2400's fields (Backlog, no assignee, subscribers, relation to PS-1915).
- Gate 436's note that the same `apk add` failure showed on PR 2306's head and develop; Seat S 157th's job id and log lines.
- The grants register text (copied by shape, flagged for the coordinator to re-read at the stamp).
- That `node:24-alpine` Alpine release is 3.25.0 (Stuart); my own proxy is the shared digest with the `24-alpine3.25` tag.

## Doubts
- The restore round trip with client 17 into a PG 15 server is NOT measured; I wrote it as the open test, not a finding. Archive-format behaviour (a newer archive unreadable by an older pg_restore) is from memory, marked to be tested.
- Whether demo snapshots persist in a volume across image rebuilds (rollback concern) was not read.
- Whether ACR already holds an older `node:24-alpine` (so cloud builds might still pass today) was not read; it affects who actually sees the failure besides CI and local.
- `node:24-alpine3.24` stays patched for how long is unknown; the tag history shows 3.22 stopped moving in May.
- Whether `docker compose build` of `migrations` in CI and demo-service even share a build path with local: demo-service is NOT in the CI build list, `start-secuura.sh` builds every compose service serially.
- Ordinal: 'seat u 29th' count 1 at history.md line 1 (heading); no 'seat u 30th' yet.
- Hook word 'lesson/closing word' wording copied from the model; the seat is told the hook can refuse and that refusal is mailed, not retried.

## Recommendation: (a), with the guard
(a) keep `node:24-alpine`, install `postgresql17-client` (community on 3.25; 18 and 19 are in main). Reasons: three Dockerfile edits plus comments; no new base string, so base-image-watch cases 6 and 7, refresh-base-images and the ACR import list stay untouched; the other 34 images and these three stay on one patched base; client newer than server is the supported dump direction, and the same new pg_restore reads its own archive. The cost is that every Alpine release drops the oldest major (3.25 dropped 16; 3.26 will likely drop 17 from community), so (a) is only safe with the guard that makes the next drop a failed check. (b) pinning to `node:24-alpine3.24` by tag and digest keeps client 16 and the dump behaviour, but it is a five-file change (three FROM lines plus both watch lists plus the ACR list), freezes patches, adds a second Alpine release, and introduces digest pins to a tree that has none. (c) has no ready structure in the code (no shared base, no package ARG); copying binaries from postgres:15-alpine risks musl and library mismatch. If the seat's round trip fails with 17, fall back to (b). The coordinator rules.
