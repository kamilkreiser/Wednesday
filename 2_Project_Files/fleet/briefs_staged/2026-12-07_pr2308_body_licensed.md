## Linear

https://linear.app/secuura/issue/KS-2400

## Summary

The floating `node:24-alpine` tag moved to Alpine 3.25, which has no `postgresql16-client`, so the originate (and migrations), Azure migrate and demo-service images stop at their `apk add`.

- `services/originate/Dockerfile` and `deployment/azure/migrate/Dockerfile` (they use `psql` and `pg_isready` only): `postgresql18-client` on the same floating base.
- `services/demo-service/Dockerfile` (its demo reset runs `pg_restore`): client 16 kept, all three stages pinned to `node:24-alpine3.24` by tag and digest (`sha256:da569d43a16b`...).
  Why not a newer client here: `pg_restore` 17 and 18 send `SET transaction_timeout = 0`, a PostgreSQL 15 server refuses it, and the reset treats a non-zero exit as failure. That comes from the PostgreSQL 17.12 and 18.7 sources plus a local 15.19 server refusing the statement. **No `pg_restore` 17 or 18 was run.**
- New `scripts/check-apk-packages.sh`: every `apk add` in every Dockerfile must be recorded for its base image in `scripts/apk-packages.lst`, and the restore image's client stays below 17 while the compose server does. It runs offline before a push (guard on leg 15, suite on leg 14). `--live` asks the base images and is run by hand.
- `BASES` and `LOCAL_BASES` gain the pin. No `ACR_BASES` entry: that image is not built through `REGISTRY_PREFIX`.

## Test Evidence

Host: Apple Silicon (arm64) Mac, macOS 27.2.1, 2026-12-07 (AEDT), `/bin/bash` 3.2.57, Node 26.8.1 (the only Node installed there; the repo rule names 24 as the LTS line).

**Touched** (11 files): the three Dockerfiles, `scripts/base-image-watch.sh`, `deployment/azure/refresh-base-images.sh`, `scripts/run-code-guards.sh`; new `scripts/check-apk-packages.sh`, `scripts/apk-packages.lst`, `scripts/__tests__/check_apk_packages.test.sh`; two doc fragments.

**Ran**
- `check_apk_packages.test.sh`: 18 passed, 0 failed. The guard: exit 0, 14 `apk add` commands, 34 installs, 37 Dockerfiles.
- Red: the Dockerfiles of develop `43507b009dfc` with the guard and list copied in: guard exit 1 naming the three `postgresql16-client` lines, suite 17 passed, 1 failed (R1).
- 15 mutants of the guard: each turned red exactly the cells declared for it; all 18 cells have been seen red. The `--live` cells use a stub `docker`.
- Non-root runtime (35), shared re-link (25 of 25), guards reached (22), suites reached (135), script portability (109), `run_code_guards.test.sh` (17 passed): all exit 0.
- `docs-fragments.mjs check`: OK. Its two ADVISORY lines about the committed pages are the same with and without these fragments.
- Preflight: run on head `61f82b55836b`: `PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED. Nothing failed.` The three skipped legs (3, 4 and 8) need a local stack. A first run FAILED leg 14 on one suite, `ks2366_legacy_cert_anchor_repair.test.sh`, because originate's Prisma client had not been generated in the build clone; after `npm run generate` there that suite passed 212 of 212 and the whole preflight was run again.

**NOT run**
- No image was built and nothing ran under Docker (the daemon was not running): no version printouts, the runtime user was not read from a built image, no `psql` 18 or `pg_isready` against a 15 server, no demo dump and restore round trip.
- `--live` against a real Docker daemon.
- The four platform suites, any live stack, any deploy.
- The `refresh-base-images.sh` local leg runs `docker image inspect` on the tag-and-digest ref with no fallback: untested.

**Migrations and config:** no database migration, no environment variable, no compose change. The two base watch lists gain one image.

**Not covered, and worth knowing**
- The demo snapshot is written on the host by `npm run seed`, so a host `pg_dump` of major 17 or later writes an archive the image's `pg_restore` 16 may not read.
- The demo-service 16 client comes from Alpine 3.24's community repository, whose support ended 2026-11-01, and a digest pin takes no base patches until someone moves it.
- Moving that digest (`renovate.json` is on `config:recommended`; whether Renovate runs was not checked) must also update `apk-packages.lst` (the guard fails without it), and `BASES` and `LOCAL_BASES` (only `base-image-watch.sh --self-test` case 7 notices those; no hook runs it, and it is already red).
- Already red and not changed here: `base-image-watch.sh --self-test` exits 12 before and after on `aktosecurity/akto-puppeteer-replay:1.51.3_latest` (`systemTest/akto/docker-compose.yml:364`) and `mongo:7.0.48` (same file, line 272). Its list-parity case passes with the new pin.
- Proposed, not built: a CI step that runs `check-apk-packages.sh --live`. This PR edits nothing under `.github/workflows`.
- From the first build session and not re-checked by the second: the board search about the two red refs, the PostgreSQL source reading and 15.19 probe, the Alpine support date, and its statement that it ran no git command in the shared checkout.

## Pre-merge acknowledgment (author)

Neither suite was run (no local stack), so neither box is ticked.

- [ ] <!--ack:schemathesis--> **Schemathesis** pre-merge sweep run and **passing** (`python3 scripts/run.py pre-merge`)
- [ ] <!--ack:akto--> **Akto** pre-merge scan run and **passing** (`npm run test:pre-merge`)

## PII review

Not applicable: build files, check scripts and testing docs only. No published spec, example, fixture, seed data, log or customer-facing message changes, and no credential is added.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
