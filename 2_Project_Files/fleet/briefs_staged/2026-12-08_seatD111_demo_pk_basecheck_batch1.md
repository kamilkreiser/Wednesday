# BRIEF: Seat D 111th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). demo-pk: the R4 BASECHECK row first, then BATCH 1 of the round (migrations, built, not run) and nothing past it.

This brief licenses: reads on demo-pk; the BASECHECK and its QUESTION; the batch 1 plan-first QUESTION; and, only on Wednesday's written yes to it, ONE build of the compose service `migrations` with the post-build reads. Nothing else (STOPS below); batch 2 and later are not licensed. The plan's batch table, line 127: `| 1 | migrations (built, not run) | KS-2400 Dockerfile; schema read after; R2 decides whether 003 is a question | about 2 to 3 GB | nothing |`.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-111th/` (yours, new). `REC110` = `H/2026-12-08_seatD-110th/`, `REC109` = `H/2026-12-08_seatD-109th/`, `REC104` = `H/2026-12-08_seatD-104th/`, `PLAN` = `H/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md` (all READ ONLY to you). `CLONE` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin` (read only; no git write). `PIN` = `2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3`.

## ORDER
1. Read this brief whole. `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-demo-pk-full-round-plan-report-1208`: not `ruled` with choice='a' = STOP, mail, touch nothing.
2. Identity in `H/history.md`: `/usr/bin/grep -a -i -c 'seat d 111th'` = 0; no `seatD-111th` folder in H. Positive control: `/usr/bin/grep -a -n -i -E '^## .*seat d 110th'` prints one line (line 1 when drafted). A 111th hit = STOP, mail. A pane model unlike the header: say so first.
3. Pane context (your pane by `TMUX_PANE`): you START only under 50; read it and state it in the first mail. At 50 or over at boot: no box contact, mail, WAIT.
4. READ-IN. Tool copies. STEP 1 (BASECHECK) and its QUESTION; WAIT for the answer. STEP 2 (plan-first QUESTION); WAIT. STEP 3 (build) only on the written yes. STEP 4 (post-build reads).
5. ONE STATUS mail (end). 6. `REC/HANDOVER.md`. 7. WAIT.
Mail to Wednesday only, no at-sign. Sender: `REC110/tools/send_d110.py` copied, its lines 55 to 57 edited to `Seat D 111th`, diff kept. Before any box contact, save this brief's bytes as `REC/mail/demo_read.licence`.

## READ-IN, EACH WHOLE
- `PLAN` sections 3, 4 and 6.
- `REC110/HANDOVER.md` and `REC110/DECLARED.md`.
- `REC109/HANDOVER.md` FINAL and STATE; `REC109/evidence/R4.out`, `R5.out` (head), `R3.out`.
- `REC104/tools/batch_build_d104.sh`, `buildlaunch_d104.sh`, `basecheck_d104b.sh`.

## TOOL COPIES (into `REC/tools/`, LINEAGE line each, `.diff` beside, listed in `REC/DECLARED.md`; sources untouched)
- `demo_hostkey_d111.sh` from `REC110/tools/demo_hostkey_d110.sh` (REC, SP, suffixes; the fingerprint line NOT edited; exit 8 = STOP). `demo_gate_d111.sh`: byte copy of `demo_gate_d110.sh` plus LINEAGE (load1 under 2, 10 s, 180 s, lapse exit 72).
- One runner per remote script, from `REC110/tools/run_M_d110.sh`: REC, SP, KH, the case line's absolute path and text, the sha256 pin to that remote script. Every ssh, scp and rsync carries `-o ServerAliveInterval=30`.
- `demo_readB_d111.sh`, written whole, READ ONLY, no pull: for `node:24-alpine` and `nginx:1.30-alpine` each: `docker image inspect` (expect absent) and a registry read of the tag's digest and its linux/arm64 manifest digest (`docker buildx imagetools inspect`; if absent, say so); `df -m /`; `docker system df`; `free -m`; `/proc/loadavg`; `docker inspect` of `secuura-migrations` (state, image id); ids of `dev-migrations:latest` and `:pre-20261208d17`; sha256 of the box's `Dev/services/originate/Dockerfile` and `Dev/scripts/run-migrations.sh`.
- Build kit for Q2 (STEP 2): `batch_build_d111.sh` from `REC104/tools/batch_build_d104.sh` and `buildlaunch_d111.sh` from `buildlaunch_d104.sh` by counted edits, carrying PLAN section 4's kit changes 2 and 3 and its memory stop: seat dir (line 60) to `.rebuild-seatD111`; ONE service per line (line 74); the load wait (lines 100 to 104, `LOADGATE_LAPSED ... PROCEEDING ANYWAY`) replaced by the gate rule, a lapse building nothing; a memory watchdog beside the disk watchdog (lines 113 to 121) that SIGTERMs the build when available memory falls under 500 MiB; re-runs 0 (line 109 already `-lt 1`); the batch file exactly one line `migrations`. Kept: lines 59 (floor 12,000 MB), 85, 111 (`docker compose -p dev --profile phase2 --progress plain build`), 145.

## STEP 1: BASECHECK (R4 row), READ ONLY, BEFORE ANY BUILD
Host key; then `demo_readB_d111.sh` through its runner, output WHOLE to `REC/evidence/B1.out`. Control: a Mac-side registry read of both tags (digests want equal). CLONE: `rev-parse HEAD` = PIN, porcelain empty; sha256 of the CLONE's `Blockchain/Dev/services/originate/Dockerfile` and `Blockchain/Dev/scripts/run-migrations.sh` against the box's (unequal = STOP: source not at the pin).
**THE BASECHECK QUESTION** (ONE mail): `[Secuura/Blockchain-D -> Wednesday] QUESTION: basecheck before batch 1 (Seat D 111th)`. Body line 1 exactly `Seat D 111th`. Then: pane figure; launcher warnings VERBATIM; per base image: absent or present locally, the tag's index digest and its linux/arm64 digest, where each was read (box, Mac); which batches build on it (node:24-alpine: batch 1 now; nginx:1.30-alpine: batches 12 to 15, re-checked before 12 per condition e); the disk headroom: free MiB, `docker system df` rows, free minus 12,000; available memory, swap used, load; the two file hashes, box and CLONE; `B1.out` path and full sha256. WAIT.

## STEP 2: BATCH 1 PLAN-FIRST QUESTION (before any box write beyond reads)
`[Secuura/Blockchain-D -> Wednesday] QUESTION: batch 1 plan, build migrations? (Seat D 111th)`. It carries: the exact commands in order (upload of the two kit files into `/home/secuura/secuura/Dev/.rebuild-seatD111` and how; gate; launch); each kit diff whole with edit counts and sha256; the gate figures (free at least 12,000 MiB plus about 2,900 MiB for this batch; available memory over 500 MiB; load1 under 2); how the build's resolved base is checked against STEP 1's digest (the plain-progress log's `node:24-alpine@sha256:` line); the post-build reads of STEP 4; what stays on the box; and these two facts, for a ruling:
- The compose service `migrations` builds from `services/originate/Dockerfile` (compose line 186), not from `deployment/azure/migrate/Dockerfile`, which PLAN section 3 names.
- `dev-migrations:latest` is `f5f80bfd71af`, not the exited container's `bb531f7339b0` (reported by D 109th). The build moves `latest`; `f5f80bfd71af` then carries no tag unless Wednesday rules a keep-tag. Rollback is `dev-migrations:pre-20261208d17` (= `bb531f7339b0`).
WAIT for Wednesday's written yes naming the kit's sha256s. No yes = no build.

## STEP 3: THE BUILD, ONCE, ONLY ON THAT YES
Gate (`run_G` with `demo_gate_d111.sh`; exit 72 = STOP), then the upload and the launch as the yes names them. One line, one service, no re-run. Watch by reads only, at most every 60 s. During the build nothing users see changes; demo pages may be slow.

## STEP 4: AFTER THE BUILD (reads only)
- `dev-migrations:latest` id: new, unequal to `bb531f7339b0` and to `f5f80bfd71af`; `pre-20261208d17` unchanged.
- The build log's resolved `node:24-alpine` digest = STEP 1's. Unequal = STOP finding (report; nothing runs the image).
- Base row in the k50 shape (`basecheck_d104b.sh` 35, 37, 40 to 42), only if Q2's yes licensed it: `docker run --rm --network none --entrypoint sh` on `:pre-20261208d17` and `:latest`, alpine and node versions; node major not 24, or alpine unequal to the rollback's = STOP finding.
- R2 again (platform tracker, by the copy of D 109th's runner): `003_platform_tenancy.sql` still applied, 1 row. `secuura-migrations`: still exited, image still `bb531f7339b0`, not started.
- `df -m /` and `docker system df` after; load. Load1 above 4 for 10 minutes after the build ended = STOP.

## NO SWAP IN BATCH 1
Batch 1 swaps nothing: the migrations container stays exited on its old image, not run (R2: 003 applied; PLAN section 3: main pending 0). Any swap, recreate or start of a container needs a SEPARATE written yes in a later licence. Rollback, on Wednesday's word only: `docker tag dev-migrations:pre-20261208d17 dev-migrations:latest` (pattern from R3.out line 15).

## ONE STATUS MAIL (the end)
`[Secuura/Blockchain-D -> Wednesday] STATUS: demo-pk basecheck and batch 1 (Seat D 111th)`. Body line 1 `Seat D 111th`. STEP 1 figures; the yes or its absence; the build result (rc, log start and end, free disk before and after, peak load, lowest available memory); STEP 4's results; every STOP met; each file with full sha256; the pane at each step. Then WAIT.

## STOPS
PLAN section 4's standing STOPs; anything not in this brief; a pull outside the licensed build; a second build; any swap, `up`, recreate, start or run of a container (migrations included); a migration run; `docker rmi`, prune or a tag change beyond the build's own `dev-migrations:latest`; demo-service or demo-overlay; Kintsugi or any other host; a write in REC110, REC109, REC104 or CLONE; git push, PR, ticket or board write; opening a 4_Credentials or 3_Access_Keys file (keys passed by path only); an authorization error.
**Messages to people:** you send nothing to anyone but Wednesday. Telling Stuart's team the build windows is Kam's (PLAN line 35).
**Batch 11 is gated** by card `secuura-demo-pk-ks1695-counts-before-originate-1208`, OPEN with Kam. It does not touch batch 1.

## CONTEXT LINE (your pane by `TMUX_PANE`)
Start only under 50. Nothing new at or past 70, no build launch even with a yes. At 70: write `REC/HANDOVER.md`, send the ONE STATUS with what is done and not, wrap, WAIT. A build already running at 70 is watched to its end by reads only.

RULED BY KAM (as `decision_queue.sh show` prints them, read 2026-12-08):
- Card `secuura-demo-pk-full-round-plan-report-1208`, status ruled, choice='a', ruled 2026-12-08. Label: "Start: the read-only step first". Detail: "A deploy seat runs the eight read-only reads on demo, tags every running service for rollback and sends the source. Nothing users see changes. I bring you the two counts before the document service batch. Later batches follow one at a time on my licence."
- Card `secuura-demo-pk-nod-for-the-full-round-1208`, status ruled, choice='a', ruled 2026-12-08. Label: "I have the nod: run the round". No note: whose nod is not recorded.
- Open, not ruled: `secuura-demo-pk-ks1695-counts-before-originate-1208` (gates batch 11 only).

RULED BY KAM, NOT YET IN AN ARTEFACT
- none: both ruled cards above carry a delivered mark (show prints `delivered_artefact` and `delivered_ts` for each).

The drafter read today each PROVENANCE file whole, except `R5.out` (head and summary rows), `docker-compose.yml` and the two Dockerfiles (by grep and lines 181 to 215 only), `buildlaunch_d104.sh` (body, lineage lines skipped; lines cited by grep). Unread: the box; the registry; `upload_d104.sh`, `wait_build_d104.sh`, `verify_build_d104.sh`, `demo_readP_d100.sh`; whether demo has buildx.

PROVENANCE:
- Batch 1 row (line 127); users see nothing in batches 0 to 7 (154); kit changes and memory stop (110 to 118); rollback (119); standing STOPs (122); condition e and f (172, 173); migrations built not run (102); migrate Dockerfile named (92, 102); Stuart's team build windows (35); demo ARM64 like the Mac (108) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md | read 2026-12-08
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD110_demo_pk_batch0_B05_B06.md | read 2026-12-08
- Batch 0 done; source at PIN sent once, 329 files; basecheck row not run; host REVISION head still d16 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-110th/HANDOVER.md | read 2026-12-08
- Tool lineage, sender, re-key | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-110th/DECLARED.md | read 2026-12-08
- 31 tags pre-20261208d17, none on demo-service or demo-overlay; R2 003 applied | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/HANDOVER.md | read 2026-12-08 (R2: reported by D 109th, unverified; R2.out unread)
- node:24-alpine and nginx:1.30-alpine: No such image, no node or nginx tag | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/evidence/R4.out | read 2026-12-08
- Images 48.25GB, build cache 68.95GB (62.34GB reclaimable) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/evidence/R5.out | read 2026-12-08 (head)
- Rollback command `-p dev --profile phase2` (line 15); d16 node images alpine 3.24.4, node v24.22.3 (line 21); nothing built for migrations in d16 (line 33) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/evidence/R3.out | read 2026-12-08
- dev-migrations running bb531f7339b0, latest f5f80bfd71af | /private/tmp/wed_newmail/batch_20261208T071657Z.txt | read 2026-12-08 (reported by D 109th, unverified)
- B0.6 one real send, mounts unchanged | /private/tmp/wed_newmail/batch_20261208T073816Z.txt | read 2026-12-08
- R1 free 131,938 MiB, available 1,906 MiB | /private/tmp/wed_newmail/batch_20261208T071017Z.txt | read 2026-12-08 (reported by D 109th, unverified)
- Kit lines 59, 60, 74, 85, 100 to 104, 109, 111, 113 to 121, 145 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-104th/tools/batch_build_d104.sh | read 2026-12-08
- Seat dir and batch file (line 44), k50 batch line (47), launch (49) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-104th/tools/buildlaunch_d104.sh | read 2026-12-08
- Base row shape (lines 35, 37, 40 to 42) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-104th/tools/basecheck_d104b.sh | read 2026-12-08
- Gate rule, exit 72 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-110th/tools/demo_gate_d110.sh | read 2026-12-08
- migrations builds from services/originate/Dockerfile (line 186), no profile | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin/Blockchain/Dev/docker-compose.yml | read 2026-12-08 (lines 181 to 215)
- FROM node:24-alpine, three stages; postgresql18-client (KS-2400) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin/Blockchain/Dev/services/originate/Dockerfile | read 2026-12-08 (by grep)
- Cards a and a, delivered marks; card 1695 counts open | /Volumes/DevMASTER/WEDNESDAY/0_Brain/dashboard/data/decisions.json (via decision_queue.sh show) | read 2026-12-08
- No 111th hit, no folder; the 110th heading at line 1 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-08 (by grep)

COORDINATOR'S STAMP. Wednesday read this brief whole in the stamp action today; the two ruled cards were read by show at 18:22 today and their labels and details are as quoted. Wednesday's reading: Kam's plan card a says later batches follow one at a time on Wednesday's licence; this brief licenses batch 1 only, as a build with no swap. Because a build may slow demo pages and telling Stuart's team is Kam's (PLAN line 35), Wednesday decides at the STEP 2 answer whether a card to Kam goes first; no build starts before that answer. Unread by Wednesday: the PLAN, REC104's kit, the compose file and the Dockerfiles, the box. Model: Opus, routing row C6 (deploy lane on a shared box).

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 18:45
