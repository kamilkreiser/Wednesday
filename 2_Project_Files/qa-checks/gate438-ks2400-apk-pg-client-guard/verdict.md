PR 2308: NO GO (at head 61f82b55836bd02fb321a944234981f3a4fc561b; tier 1)

Gate 438 (tier 1, Opus), 2026-12-07. Findings only: nothing fixed, pushed, posted, commented, mailed, merged, deployed, or written to Linear or GitHub. GitHub by GET only, plus a full read-only clone into this lane; one GET to Docker Hub's tag API. The head did NOT move (61f82b55... at both reads), and neither did develop (43507b009dfc...), so Q1b does not apply.

Host: macOS 27.2.1 arm64. `/bin/bash` 3.2.57 is the only bash; the shebang `/usr/bin/env bash` and the suite's `bash` both resolve to it. Node v26.8.1, npm 11.19.0. `type -a find` gives a shell function, then `/usr/bin/find`; `grep` the same (`/usr/bin/grep`); `awk` is `/usr/bin/awk`.

Docker: `docker info` gave rc 1 at the start (first line `Client:`; "failed to connect to the docker API ... docker.sock ... no such file or directory"). After ADDENDUM-1 it gave rc 0 (server 29.7.2, aarch64), and rc 0 again at the end. So Docker measurements were made after all.

**Why NO GO, and the exact fix.** There is one Major, and it is wording only (G438-2308-1). Fix: edit one sentence of the PR body. No code change is needed. After that edit the PR stands at GO WITH NOTES on the measurements below, without a re-gate of the code; only the body is re-read.

**Pins** (gh as `kksecura`):
- `Mon  7 Dec 2026 05:29:12 UTC` (before the first measurement) and `Mon  7 Dec 2026 05:48:47 UTC` (before this verdict). PR 2308: open, not draft, not merged, mergeable true, state unstable. 1 commit, 11 files, +554 -17, updated_at 2026-12-07T05:23:23Z. Head ref `fix/apk-pg-client-base-u30` at 61f82b55...; base 43507b009dfc.... `pulls?head=...&state=open` lists only 2308. `branches/develop` was 43507b00... at both reads.
- Body: 5436 bytes, sha256 66afe329...6c9a, 0 at-signs. Read twice from the raw JSON `body`; `cmp` rc 0.
- Clone: full. `--is-shallow-repository` false. `remote.origin.promisor` is unset (rc 1; the local key list was printed and holds no promisor key). The fetched refs equal the pins. The head's only parent is 43507b00, which is also the merge-base; `rev-list --count` 1.

**BLUF.**
- **Route H is implemented exactly, and the central claim is now MEASURED.** I ran the exact `--clean --if-exists --no-owner --no-acl` restore against a `postgres:15-alpine` (15.20) server:
  - The built demo-service's `pg_restore` 16.16 exits 0 with empty stderr, twice, and the rows are intact.
  - `pg_restore` 17.12 and 18.7 each exit 1 with `ERROR: unrecognized configuration parameter "transaction_timeout"` and `errors ignored on restore: 1`.
- **CI's `build / Build + push platform images (fresh)` SUCCEEDED on this head.** In that log, migrations' `postgresql18-client` installs 18.7-r1. On develop at the base the same job failed on `postgresql16-client (no such package)`.
- **Every builder figure reproduces.** Guard rc 0 (14 / 34 / 37). Red at the pin: the 3 lines. Suite 18/0 and 17/1 (R1). Gates: 35, 25 of 25, 22, 135, 109, 17/0. Watch self-test rc 12 on the same 2 refs at base and head. `--live` on the real daemon: rc 0 at head, rc 1 at base.
- **Findings:** 1 Major (a body sentence my measurement contradicts), 3 Medium (gaps in the suite's cells; latent false-pass forms; a path-keyed restore rule), 2 Low, and Notes.

## FOUND

**G438-2308-1 (Major; a body claim my measurement contradicts).**
- **The claim.** The body's "Not covered" bullet 3 says: "Moving that digest ... must also update `apk-packages.lst`, `BASES` and `LOCAL_BASES`, or the guard fails."
- **What I did.** In the scratch tree I changed the digest in demo-service's three FROM lines and in the list, and left `BASES` and `LOCAL_BASES` alone.
- **Result.** `check-apk-packages.sh` gave rc 0. The guard reads only the Dockerfiles, `docker-compose.yml` and its list (lines 41 to 43).
- **The only check that noticed.** `base-image-watch.sh --self-test` case 7 named the stale ref (rc 12, as a third ref). No hook, suite or workflow runs that self-test (`git grep base-image-watch` finds only comments in a retired workflow), and it is already red.
- Restored by copy; `git status` is clean. Evidence: MEASURED AT RUNTIME.
- **Smallest change, body only:** "...must also update `apk-packages.lst` (the guard fails without it), and `BASES` and `LOCAL_BASES` (only `base-image-watch.sh --self-test` case 7 notices those; no hook runs it, and it is already red)."
- The flow fragment says "means updating ... too", which is true. The READY mail and STATE.md lines 91 to 92 carry the same overclaim.

**G438-2308-2 (Medium; the suite misses real mutants).** I made 16 mutants of my own (`probes/mutants.py`) and ran each through `APK_GUARD=<copy>`; each copy was restored and its sha256 checked. Six survive all 18 cells:

| Mutant | What it breaks |
|---|---|
| G1 | The client threshold changed `-ge 17` to `-ge 18`. No cell uses a 17 client; C8 uses 18. |
| G2 | The server bound changed `-lt 17` to `-lt 16`. |
| G7 | `grep -qxF` changed to `-qF`, so the list matches substrings. |
| G8 | The line-129 "could not be parsed" fallback removed. |
| G9 | The `--repository` refusal after `add` removed. |
| G16 | A `docker run` exit other than 0, 1 or 97 is reported as resolving. |

- At head the code itself is right where I probed: a 17 client is refused (probe R1), and a 16 server with an 18 client is refused (R2c).
- G4 (the `$` refusal removed) survives too, but it is equivalent: the name regex at line 89 refuses the same names.
- The builders' "all 18 cells seen red" is true as worded: 17 cells were red by mutants and R1 was red at the pin.
- Evidence: PROBED.
- Smallest change: add cells for each of the six (client 17; server 16; `--repository=` after `add`; the `--mount=...apk` form; a substring-only list line; `docker run` rc 125).

**G438-2308-3 (Medium; latent false passes, none in the tree today).** I ran 53 planted fixtures, each with controls (`probes/probe.sh`). These pass when they should fail:
- **Option arguments before `add`** (P21 to P23): `apk --root /x add pkg`, `apk --cache-dir /tmp/c add pkg`, `apk -p /x add pkg`.
- **Files outside the `find` at lines 151 and 152** (F3 to F6): `Dockerfile-dev`, `Containerfile`, `dockerfile`, `dev.dockerfile`.

Neither shape exists in the tree. All 37 Dockerfiles are named `Dockerfile`, and all 14 `apk add` lines are `RUN apk add --no-cache ...`.

These are handled correctly:
- **`apk add` forms:** `--no-cache add`; `-t`; `--virtual` (spaced and with `=`); `--update`; `pkg=1.2-r0`; `-X` and `--repository=` (refused).
- **Line shapes:** backslash and `&&` chains; a `RUN <<SH` heredoc; `sh -c "..."`; the exec form; `if ...; fi`; `/sbin/apk`; tab; CRLF; `ONBUILD`.
- **Unreadable input, refused:** `$VAR`, `$(...)` and `xargs` names; the `--mount` form; `FROM ${BASE}`.
- **File names:** `*.Dockerfile` and `Dockerfile.*`.
- **The list:** a wildcard line (`* *`, `.*`), blank lines, a missing or empty list, and a 3-field line.
- **An empty tree:** refused.

One wrong refusal (a false fail, not a pass): a heredoc line `from os import path` is taken as a FROM. Evidence: PROBED.

Smallest change: let `-p`, `--root`, `--cache-dir`, `--arch`, `--keys-dir` and `--repositories-file` before `add` consume the next word, and widen the find to `-iname '*dockerfile*' -o -name Containerfile`.

**G438-2308-4 (Medium; the restore rule is keyed to a path).**
- **How it works.** `RESTORE_DOCKERFILE` is a literal (line 42). The server major is the lowest `image: postgres:N` in `docker-compose.yml` (line 166; compose line 110 is `postgres:15-alpine`). It is compared with the number inside `postgresqlNN-client`.
- **It binds to the right image today.** Outside tests, `pg_restore` is called only in `resetService.ts` (line 50) and `pg_dump` only in `seed/snapshot.ts` (line 30).
- **Probes:**
  - (i) The reset moved to another service that installs client 18: the guard passes, rc 0 (R4).
  - (ii) demo-service on client 17: refused (R1).
  - (iii) Compose on `postgres:17-alpine`: the rule relaxes, rc 0 (R2). A quoted image line is refused as unreadable (R3).
  - (iv) The list falsely saying the floating base carries the 16 client: passes offline (R5). Only `--live` can see that, and on the real daemon it does.
  - Adding the server package `postgresql17` beside the 16 client: passes (R6).
- The rule reads only the local compose file. Production compose line 420, swarm line 15 and bicep line 204 are all 15.
- Evidence: PROBED.
- Smallest change: fail if any source other than demo-service calls `pg_restore`.

**G438-2308-5 (Low; `--live` passes on an empty rc-0 answer).**
- A stub docker that returns rc 0 for `run` and prints nothing makes the guard print `OK`, rc 0.
- With rc 1 and nothing printed, the guard gives NOT RUN, rc 3, which is correct.
- This is latent, because real Docker returns the probe's own exit code. Evidence: PROBED.
- Smallest change: the probe prints `RESOLVED`, and the guard requires that line.

**G438-2308-6 (Low; "may not read" understates).**
- The body and the flow fragment say a 17+ host `pg_dump` writes an archive that `pg_restore` 16 "may not read".
- Measured: an 18.7 `pg_dump -Fc --no-owner --no-acl` wrote archive version 1.16. The built image's `pg_restore` 16.16 refused it: rc 1, `pg_restore: error: unsupported version (1.16) in file header`. It will not read it.
- The host claim is accurate:
  - `npm run seed` runs `tsx src/seed/index.ts` (package.json line 11).
  - `createSnapshot` runs `pg_dump` from the PATH (`snapshot.ts` line 30).
  - The output is `docker/seed/demo-snapshot.dump` (seed/index.ts line 197), mounted read-only at `/seed`.
  - The runtime image has no `tsx` and no `src`.
- Evidence: MEASURED AT RUNTIME. Smallest change: "may not read" → "cannot read (archive 1.16)".

**G438-2308-7 (Note; the central claim, thing 1).** The builders read it from source, and I re-read their copies:
- `_doSetFixedOutputState` sends `SET transaction_timeout = 0` unconditionally (17.12 line 3311, 18.7 line 3442).
- It is called from `RestoreArchive` (line 489).
- When restoring to a database, the write path is `ahwrite` → `ExecuteSqlCommandBuf` → `ExecuteSqlCommand` → `warn_or_exit_horribly`, which adds to `n_errors`.
- `pg_restore.c` then sets `exit_code = n_errors ? 1 : 0`.

The SET comes from the restoring client, whatever `pg_dump` wrote the archive. My run confirms it: exit 1 with exactly that stderr. The error is "ignored" in pg_restore's sense, and the data restores (500, 2000, 500 and `f()` = 1 after the 17 and 18 runs). Only `resetService.ts` turns the exit 1 into a failed reset: `execFile` rejects on a non-zero exit (line 50 onward). So the comments in the Dockerfile and the guard are now measured-true. Tolerating this one error is a design alternative, not a defect.

**G438-2308-8 (Note; the pin).**
- The FROM digest `sha256:da569d43...` equals Docker Hub's `digest` for `24-alpine3.24` (`media_type` `application/vnd.oci.image.index.v1+json`, `last_updated` 2026-12-01T02:39:13.836158Z). That is the index (manifest-list) digest; the arm64 image digest is `sha256:19923885...` and the amd64 one `sha256:a9de004a...`.
- Every demo-service FROM (lines 13, 21, 40) carries it, spelled identically. No stage floats. The one `apk add` (line 64) sits on the pinned runtime stage.
- The built image reports Alpine 3.24.4, `postgresql16-client` 16.16-r0, and user `nodejs` (uid 1001).
- With a tag and a digest together, the digest wins and the tag is not checked. The name can therefore drift: the `24-alpine3.24` tag moves with Node patches while the pin does not, and editing only the tag text would still build this digest.
- The guard keys on the whole string, so the list must change along with it.

**G438-2308-9 (Note; CI and the hook).**
- **Head checks:**
  - The build job succeeded (05:23:23 to 05:44:30Z).
  - Code Security Gates failed. Head is 125/6/4 of 135 shell suites; develop is 123/7/4 of 134. Head's failing six are a subset of develop's seven (develop also has `ks1560_private_path_suites_link_jq`). The new suite ran 18/0 on the Linux runner.
  - Dependency Audit failed: `Cannot find package 'semver'` (`audit-locks.mjs`). This is a PR-only job; gate 437 saw the same.
  - Playwright failed at its static gate: "systemTest/oxlint is not installed". That is harness setup, nothing under the eleven paths, and develop skipped it because its build failed.
  - Akto, Schemathesis and k6 were in progress at my second read.
- **CI does not build** demo-service or `deployment/azure/migrate` (`_build-images.yml`, SERVICES). I built both locally (below).
- **Required checks:** none. The develop rules are deletion, non_fast_forward and pull_request; branch protection returns 404.
- **Hook verdict, verbatim:** `PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED. Nothing failed.` (`out/push.txt` line 4454; 3 SKIP lines).
  - Legs 3, 4 and 8 need a stack, and none reads these paths.
  - The legs that can catch a defect here are 10, 12, 13, 14 and 15, and all ran.
  - Run 1 failed leg 14 on `ks2366_legacy_cert_anchor_repair` (`preflight_run1_failed.txt` 4202 to 4203).

**G438-2308-10 (Note; body, ticket, small items).**
- **Title and body wording:** no closing word in the title or body (control: a planted `Closes KS-2400` is caught); no 'do not merge' (control: a planted line is caught); no GitHub links; 0 at-signs; no person named.
- **Pre-merge boxes:** the body drops the template's banner (template lines 1 to 5), and both boxes are unticked with the reason stated. The ack checks pass only because `ENFORCE:` is empty ("passes until ENFORCE_PREMERGE_ACK=true"). The body does not hold itself against merge.
- **Comments:** one `linear[bot]` linkback (05:23:22Z), no reviews. KS-2400's state is NOT TESTED from GitHub.
- **The commission's `services/originate/scripts/run-migrations.sh` does not exist.** The build context is `Blockchain/Dev`, so it is `Blockchain/Dev/scripts/run-migrations.sh` (compose line 190).
- **Stale list lines go unnoticed** (L6): there is no reverse check.
- **KS-2400 as it happened:** the OFFLINE mode could not have caught it, because the list said "carried". `--live` does: on the base's Dockerfiles it gives rc 1 on the three 16-client lines. A person must run `--live` by hand.

## TESTED (instrument, rc)
- **Q1.** `diff --name-only` gives the eleven paths. Numstat equals `pulls/2308/files` (`cmp` rc 0; a perturbed copy differs, rc 1). `--stat` reads "11 files changed, 554 insertions(+), 17 deletions(-)".
  - The three Dockerfile diffs touch FROM lines, the package name and comments only.
  - Lock, package.json, migration, workflow, hook, compose and `packages/shared`: `git diff --stat` is empty. Control: `**/Dockerfile` with the same command gives 3 files.
  - The `ACR_BASES` block `cmp` rc 0; control: `LOCAL_BASES` differs, rc 1. FROM lines: 97 at both base and head.
- **Q2.** Docker Hub GET, HTTP 200, at `Mon  7 Dec 2026 05:34:57 UTC`.
- **Q3.**
  - READ ONLY: `pg_isready -h -p -q` (`run-migrations.sh` line 76); `psql URL -v ON_ERROR_STOP=1 -q -c/-f` and `-tAc` (lines 104, 118, 128, 129); migrate `run.sh` 16 and 26, `run-platform.sh` 25 to 204 (`-v ON_ERROR_STOP=0 -c/-f`). No `PGOPTIONS`, `sslmode`, dump, restore, createdb or dropdb (rc 1). No psql meta-command line in the migrations or `init.sql` (rc 1; control: CREATE appears in 44 files).
  - MEASURED: the built originate image has psql and pg_isready 18.7. Against 15.20, `pg_isready` gives rc 0 (`-q` rc 0; an unknown host gives rc 2), and `psql -tAc` gives rc 0.
  - The full `run-migrations.sh` gave rc 3: applied 55, failed 5, each "relation does not exist" because my bare database lacks the compose init schema. The same script under psql 15 on a fresh database gives byte-identical summary and error lines (`diff` rc 0). The client version changes nothing.
  - The migrate image (Alpine 3.25.0, psql 18.7, user `migrate`) ran `SELECT 1` against 15.20 with rc 0.
- **Q4 and Q6.** `probes/probe.sh` (53 cases); `probes/mutants.py` (16 mutants, all restored).
  - Guard at head: rc 0, 14 / 34 / 37.
  - Head guard on base's Dockerfiles: rc 1 on migrate line 7, demo-service line 55 and originate line 73.
  - Independent count: `git grep` finds 14 `apk add` lines and 34 package words across 37 files named `Dockerfile`.
- **Q5.** `BASES` equals `LOCAL_BASES` (7 entries; control: a perturbed copy differs). The pin is spelled the same in watch (1), refresh (1), the list (1), the demo-service Dockerfile (3) and the suite (1).
  - demo-service has no `REGISTRY_PREFIX` ARG, and no deploy script or workflow builds it, so `ACR_BASES` is not involved. The body says so.
  - Watch self-test: rc 12 at base and at head. The same two refs fail (`diff` rc 0). Case 6 gives 6 entries at base and 7 at head, and the pin is accepted. The self-test runs no Docker.
- **Q7.**
  - `--live` with the daemon down: rc 3, "NOT RUN - the docker daemon does not answer".
  - My stubs: run rc 1 with nothing printed gives rc 3; a MISSING line gives rc 1; usage gives rc 2.
  - `--live` on the live daemon: rc 0 at head ("resolves on node:24-alpine: g++ jq make openssl openssl-dev postgresql18-client python3"; the pin resolves postgresql16-client; the floating base is Alpine 3.25.0). On base's Dockerfiles it gives rc 1.
  - `--live` appears in neither `.githooks/pre-push`, `preflight.sh`, `run-code-guards.sh` nor `run-shell-suites.sh` (rc 1; control: the suite has it at lines 5, 110 and 129). Leg 15 runs `run-code-guards.sh --check-unreached` and then a run with no arguments (preflight lines 799 and 802). `WIRED` line 81.
  - `--check-unreached` rc 0 (22). Control: removing the `WIRED` entry gives rc 1, "check-apk-packages.sh" unaccounted for.
- **Q8.** At head: non-root rc 0 (35); shared relink rc 0 (25 of 25); `run-shell-suites --check-unreached` rc 0 (135); portability rc 0 (109 scripts; 108 at base); `run_code_guards.test.sh` rc 0 (17/0); full `run-code-guards.sh` rc 0 (14 guards); `docs-fragments.mjs check` rc 0 ("OK", 2 ADVISORY). A planted unclosed `<div>` gives rc 1, naming the KS-2400 fragment; restored by sha.
  - Portability: the new scripts use process substitution, indexed arrays and POSIX awk. No `mapfile`, associative array, `sed -i` or `grep -P`. They run under bash 3.2 here and on the Linux runner (18/0).
- **Q9.** The refresh diff is the `LOCAL_BASES` list only, so the no-flag ACR path is unchanged. The local leg's two lines on the pinned ref, run alone: `docker pull --quiet` rc 0 and `docker image inspect ... '{{index .RepoDigests 0}}'` rc 0 (the repo digest `node` plus `sha256:da569d43...`). The script itself was not run (it would re-pull every base and run trivy). No other Dockerfile or FROM is touched.
- **Q12.** Fragments and comments match the code. Versions, the pin, the modes, leg 15, "no hook runs it" and the support-end date are carried, not checked (the Alpine date is NOT TESTED). The migrate comment ("psql only") holds: its scripts call no `pg_isready`.

## NOT TESTED
- Node 24: everything here ran on Node 26.8.1. It does not matter: the guard and suite are bash and awk, and `docs-fragments.mjs` imports only `node:` builtins (lines 63 to 68).
- The Alpine 3.24 community support end of 2026-11-01: an off-host fact, not licensed.
- `refresh-base-images.sh` run whole, and its trivy scan leg.
- An originate build on Alpine 3.25 locally. My originate build used a cached `node:24-alpine` (Alpine 3.24.3); CI's successful build is the 3.25 evidence.
- The demo reset through the HTTP route; Schemathesis, Akto, k6 (in CI, unfinished at my read); hook legs 3, 4 and 8.

## WHAT A DOCKER DAEMON WOULD HAVE ADDED (measured, after ADDENDUM-1)
1. **demo-service build** at head: rc 0. Alpine 3.24.4, `pg_restore` and `pg_dump` 16.16, node v24.23.0, user `nodejs` (uid 1001, Config.User `nodejs`).
2. **Round trip on `postgres:15-alpine` (15.20)**, seeded with 500 users, 2000 docs, a view and a function. Dump with the code's exact arguments from the image: rc 0, archive 1.15. Restore with the code's exact arguments:
   - 16.16: rc 0, empty stderr, run twice.
   - 17.12 and 18.7: rc 1, with this stderr, verbatim:
     `pg_restore: error: could not execute query: ERROR:  unrecognized configuration parameter "transaction_timeout"`
     `Command was: SET transaction_timeout = 0;`
     `pg_restore: warning: errors ignored on restore: 1`
   - Row counts afterwards: 500 | 2000 | 500 | 1.
   - An 18.7 dump read by 16.16: rc 1, "unsupported version (1.16) in file header".
3. **originate** (build rc 0) and **migrate** (build rc 0), as in Q3.
4. **`--live`**, as in Q7.

## RULED BY OWNER, NOT YET IN AN ARTEFACT
- Docker opened on the owner's card `secuura-ks2400-docker-for-proof-1207` = c (per ADDENDUM-1; I did not read the card).

## FIRST-ATTEMPT HARNESS FAULTS
1. A zsh loop passed "cmd args" as a single word, giving rc 127 on two gates; re-run with the arguments split.
2. The hook refused `git -C $W/mut checkout` (a variable path); I restored by `cp` and checked sha256.
3. The hook refused an `======` separator.
4. `gh` job logs needed `--allow-escape-sequences`.
5. A meta-command grep was piped, so its rc was the pipe's; re-run alone.
6. A FROM count using `\s` matched nothing; re-run with `[[:space:]]`.

## WRITES OUTSIDE THE LANE
- Docker's own store holds images I created: `g438-demo:head`, `g438-originate:head`, `g438-migrate:head`. They are kept for re-checking; nothing else was removed.
- My container `g438-pg15` and network `g438-net` were created and then removed.
- Pulled: `postgres:15-alpine`, `17-alpine`, `18-alpine`, the pinned node ref, and `node:24-alpine`. The `--live` pull moved the local `node:24-alpine` tag from a cached 3.24.3 image to 3.25.0, which changes Docker's shared cache for other users of this host.
- The builds ran `npm ci` and `apk add`, which reached the npm and Alpine registries. That goes beyond "base pulls", and it was instructed by ADDENDUM-1.
- `mktemp` directories under `/tmp`, made by the guard and the suite.

## PROVENANCE
- PR 2308 pins, body, files | api.github.com repos/Secuura/Distributed_Secuura/pulls/2308 (+/files) as kksecura | read Mon  7 Dec 2026 05:29:12 UTC and Mon  7 Dec 2026 05:48:47 UTC
- Check runs, job logs (build 146419091316, gates 146419090897, audit 146419090610, playwright 146427333444; develop 146392907875 and 146392906911) | api.github.com | read Mon  7 Dec 2026 05:48:47 UTC
- Tag digest | hub.docker.com/v2/repositories/library/node/tags/24-alpine3.24 | read Mon  7 Dec 2026 05:34:57 UTC
- Builders' source copies, probe log, mutants summary, hook output | 5_Project_History/2026-12-07_seatU-30th/out and seatU-31st/out (cat only) | read Mon  7 Dec 2026 05:48:47 UTC
- Docker measurements | `_work/rt/`, `_work/build_*.txt`, `_work/live_daemon*.txt` | read Mon  7 Dec 2026 05:48:47 UTC
- Gate 436 build finding | qa-checks/gate436-ks2393-503-while-db-expected/verdict.md line 32 | read Mon  7 Dec 2026 05:48:47 UTC
