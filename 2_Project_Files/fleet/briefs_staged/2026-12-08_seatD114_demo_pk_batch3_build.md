# BRIEF: Seat D 114th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). demo-pk: BATCH 3 BUILD (prism, queue, tokenisation), built, NOT swapped. Plan-first.

This brief licenses: reads on demo-pk; the batch 3 BUILD plan-first QUESTION and, only on Wednesday's written yes naming the kit sha256s, ONE launch building `prism`, `queue`, `tokenisation`, one service per line, in that order, tag `d17b3`, no re-run, no tag of any kind; the post-build reads with a base row. NO swap: the swaps go to the next seat on a new brief (batch 2's split: D 112th built, D 113th swapped). The plan's batch table, line 129: `| 3 | prism, queue, tokenisation | shared only | about 2 GB | nothing |`.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-114th/` (yours, new). `REC113` = `H/2026-12-08_seatD-113th/`, `REC112` = `H/2026-12-08_seatD-112th/`, `PLAN` = `H/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md` (all READ ONLY to you). `CLONE` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin` (read only). `PIN` = `2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3`.

## ORDER
1. Read this brief whole. `decision_queue.sh show` (`bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <id>`) for `secuura-demo-pk-full-round-plan-report-1208` and `secuura-demo-pk-alpine-3-25-base-1208`: either not `ruled` with choice='a' = STOP, mail, touch nothing.
2. Identity: no `## ` heading in `H/history.md` names Seat D 114th and no `seatD-114th` folder exists (a forward reference on another seat's Open/next line is not a claim; say so if you meet one). Positive control: the heading for Seat D 113th is present.
3. Pane context: START only under 50; state it in the first mail.
4. READ-IN. Tool copies (a NEW SP and known_hosts). STEP 1 reads. STEP 2 build QUESTION; WAIT. STEP 3 build only on the yes. STEP 4 post-build reads.
5. ONE STATUS. 6. `REC/HANDOVER.md` (with a swap proposal for the next seat in REC113's kit shape), a `H/history.md` entry at the top by a tool that refuses if the head moved. 7. Wrap. 8. WAIT.
Mail to Wednesday only, no at-sign. Sender: REC113's `send_d113.py` copied, seat line edited to `Seat D 114th`, diff kept. Before any box contact, save this brief's bytes as `REC/mail/demo_read.licence`.

## READ-IN, EACH WHOLE
- `REC112/HANDOVER.md`, `REC112/DECLARED.md`, `REC112/tools/` (batch_build_d112.sh, buildlaunch_d112.sh, b2_d112.sh, basecheck_d112.sh, demo_read_d112.sh, the runners and the watch).
- `REC113/HANDOVER.md` (batch 2 swapped GREEN; the swap kit for the next seat).
- `PLAN` section 4 lines 106 to 122.

## STEP 1: READS (no write)
R1 (load, memory, disk, container states). For each of `secuura-prism`, `secuura-queue`, `secuura-tokenisation`: state, health, restarts, running image id, `dev-<svc>:latest`, `dev-<svc>:pre-20261208d17` (must equal the running image; unequal or absent = STOP), healthcheck. Batch 2's three still running their new images (transfer 06feaeca2729, guardian ac403cc4ed9a, m365-integration 0c3cfb56ba95), healthy, restarts 0: anything else = STOP and report. Box compose and the three Dockerfiles against CLONE (sha256); every FROM line in them. CLONE: HEAD = PIN, porcelain empty.

## STEP 2: BUILD QUESTION
`[Secuura/Blockchain-D -> Wednesday] QUESTION: batch 3 plan, build prism queue tokenisation? (Seat D 114th)`. The kit by counted edits on REC112's: seat dir `.rebuild-seatD114`; the declared batch line for tag `d17b3` writes exactly `prism`, `queue`, `tokenisation`, one per line, in that order, any other tag refused; the executor's pre-read checks each service's latest = rollback = running = STEP 1's id; no tag line. Each diff whole with sha256; Mac controls as REC112 ran them. Gate figures: free at least 14,000 MiB; available over 500 MiB; load1 under 2 before EACH line. Base check after the build: every FROM line's resolved `node:24-alpine` digest = `c20202e30389495313c0525dea9595a486ff2b09dda6bdf40bf95706e2498a54`; if a Dockerfile uses another base, name it and its digest. WAIT for the written yes.

## STEP 3: THE BUILD, ONCE, ONLY ON THAT YES
One launch, three lines in sequence, no re-run; a failed line stops the driver. Watch by reads only. Record each service's build start and end (UTC and AEDT).

## STEP 4: AFTER THE BUILD (reads only)
Per service: new `latest`, unequal to its rollback; rollback tag unchanged; containers still on their old images; resolved base as above. Base row (`--rm --network none --pull never`): alpine difference REPORTED (Kam's ruling), node major not 24 or an unexpected base digest = STOP. Disk and `docker system df` after; load until it settles (load1 above 4 for 10 minutes after = STOP). A service whose new image id equals its old one: say so (no swap needed, PLAN U3).

## STOPS
PLAN section 4's standing STOPs; anything not in this brief; any swap, up, recreate, start or run of a service container; a second build of any line; any tag change; `docker rmi` or prune; anchoring, security, migrations, tenant-provisioning, demo-service, demo-overlay; Kintsugi or any other host; a write in REC113, REC112 or CLONE; git push, PR, ticket or board write; opening a 4_Credentials or 3_Access_Keys file; a secret value printed; an authorization error.
**Messages to people:** none; telling Stuart's team is Kam's.

## CONTEXT LINE
Start only under 50. No launch at or past 70. At 70: HANDOVER, the STATUS with what is done and not, wrap, WAIT. A build running at 70 is watched to its end by reads only.

RULED BY KAM (as `decision_queue.sh show` prints them, read 2026-12-08):
- `secuura-demo-pk-full-round-plan-report-1208` = a. Detail ends: "Later batches follow one at a time on my licence."
- `secuura-demo-pk-nod-for-the-full-round-1208` = a: "I have the nod: run the round".
- `secuura-demo-pk-alpine-3-25-base-1208` = a: "Carry on with Alpine 3.25".

RULED BY KAM, NOT YET IN AN ARTEFACT
- none: all three are delivered.

PROVENANCE:
- Batch 3 row (line 129); how every batch runs (106 to 122) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md | read 2026-12-08
- Batch 2 swapped GREEN, new ids, watch clean, rollback tags intact | Seat D 113th STATUS 11:18:25Z, wednesday-agent inbox | read 2026-12-08
- m365 verdict OK, HWVERDICT GREEN, sweep 6/0, fingerprint unchanged | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-113th/evidence/D_m365-integration.out | read 2026-12-08 (by grep; sha256 recomputed equal)
- Batch 2 build kit and figures | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-112th/HANDOVER.md | read 2026-12-08
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD112_demo_pk_batch2.md | read 2026-12-08

COORDINATOR'S STAMP. Wednesday wrote this brief herself from D 113th's STATUS (read whole) and the batch 2 record. Unread by Wednesday: the box, the three Dockerfiles. Model: Opus, routing row C6.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 22:21
