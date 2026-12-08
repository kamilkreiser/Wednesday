# BRIEF: Seat D 113th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). demo-pk: the SWAPS of BATCH 2 (transfer, guardian, m365-integration), already built by D 112th. Plan-first, one service at a time.

This brief licenses: reads on demo-pk; the SWAP plan-first QUESTION; and, only on Wednesday's written yes naming the swap kit sha256s, the swap of `transfer`, `guardian`, `m365-integration`, one at a time, in that order, each with its health window and the sweep, an automatic rollback of a failed service only, and a 15-minute watch after the last. Nothing else (STOPS below); no build; batch 3 and later are not licensed.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-113th/` (yours, new). `REC112` = `H/2026-12-08_seatD-112th/`, `REC111` = `H/2026-12-08_seatD-111th/`, `REC104` = `H/2026-12-08_seatD-104th/`, `PLAN` = `H/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md` (all READ ONLY to you). `CLONE` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin` (read only). `PIN` = `2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3`.

## ORDER
1. Read this brief whole. `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show` for `secuura-demo-pk-full-round-plan-report-1208` and `secuura-demo-pk-alpine-3-25-base-1208`: either not `ruled` with choice='a' = STOP, mail, touch nothing.
2. Identity in `H/history.md`: `/usr/bin/grep -a -i -c 'seat d 113th'` = 0; no `seatD-113th` folder. Positive control: `/usr/bin/grep -a -n -i -E '^## .*seat d 112th'` prints one line (line 1 when drafted).
3. Pane context: START only under 50; state it in the first mail.
4. READ-IN. Tool copies (a NEW SP and known_hosts: D 112th's sat in its own scratchpad). STEP 1 reads. STEP 2 swap QUESTION; WAIT. STEP 3 swaps only on the yes.
5. ONE STATUS mail. 6. `REC/HANDOVER.md`, a `H/history.md` entry at the top by a tool that refuses if the head moved. 7. Wrap mail. 8. WAIT.
Mail to Wednesday only, no at-sign. Sender: REC112's `send_d112.py` copied, seat line edited to `Seat D 113th`, diff kept. Before any box contact, save this brief's bytes as `REC/mail/demo_read.licence`.

## READ-IN, EACH WHOLE
- `REC112/HANDOVER.md` (its section `STEP 5 PROPOSAL FOR D 113th` IS your starting plan), `REC112/DECLARED.md`, D 112th's STATUS (`REC112/mail/`).
- `PLAN` section 4 lines 115 to 122 (every batch carries; health after each swap; standing STOPs).
- `REC104/tools/swap_one_d104.sh`, `healthwin_d104.sh`, `sweep_d104.sh`, `swaplaunch_d104s.sh`, `swap_driver_d104.sh`.

## STEP 1: READS (no write)
Per service: state, health, restarts, running image id (must still be the rollback: transfer ec0226cc6ca6, guardian ac20bd136798, m365-integration 572ceed07a62), `dev-<svc>:latest` (must be D 112th's new id: transfer 06feaeca2729, guardian ac403cc4ed9a, m365-integration 0c3cfb56ba95), `pre-20261208d17` unchanged. Any other reading = STOP. Also D 112th's suggested read: each service's compose block at the pin against what the running container was created from (env names only, never values); a difference is reported in the QUESTION. R1 figures (load, memory, disk). The sweep once, read only, as a baseline.

## STEP 2: SWAP QUESTION
`[Secuura/Blockchain-D -> Wednesday] QUESTION: batch 2 swap, transfer guardian m365? (Seat D 113th)`. It carries: STEP 1 figures; the swap kit (swap_one copied with LINEAGE only; the health-window read; sweep re-keyed, temp file in the scratchpad; the Mac driver), each diff whole with sha256; the exact per-service sequence (pane under 70, gate load1 under 2, swap_one, health window about 120 s: running, healthy, restarts 0, image = new id, COUNTS of FATAL, WRONGPASS, NOAUTH since start = 0, never log text; then the sweep); the automatic rollback of the failed service only (tag the rollback back to latest, recreate that one service, a health read), then STOP; the 15-minute watch. WAIT for the written yes naming the swap kit sha256s.

## STEP 3: SWAPS, ONLY ON THAT YES
Order transfer, guardian, m365-integration; the next only after the previous is green. A failure: that service rolls back, the batch STOPS, the green ones stay. Then the 15-minute watch of the three by reads only (restarts 0, OOM 0).

## ONE STATUS MAIL
`[Secuura/Blockchain-D -> Wednesday] STATUS: demo-pk batch 2 swaps (Seat D 113th)`. Body line 1 `Seat D 113th`. Per service: swap time (UTC and AEDT), health, sweep, any rollback; the watch; every STOP met; files with full sha256; the pane at each step.

## STOPS
PLAN section 4's standing STOPs; anything not in this brief; any build or pull; a swap without the yes; any container other than the three (anchoring and security above all, KS-535); an infra container's StartedAt moved (postgres, redis, pgbouncer, nginx-gateway); migrations or tenant-provisioning; `docker rmi`, prune or a tag change beyond a licensed rollback; demo-service or demo-overlay; Kintsugi or any other host; a write in REC112, REC111, REC104 or CLONE; git push, PR, ticket or board write; opening a 4_Credentials or 3_Access_Keys file (keys by path only); a secret value printed; an authorization error.
**Messages to people:** none; telling Stuart's team is Kam's.

## CONTEXT LINE
Start only under 50. No swap starts at or past 70; a swap in progress finishes its own health and sweep, or its rollback, first. At 70: HANDOVER, the STATUS with what is done and not, wrap, WAIT.

RULED BY KAM (as `decision_queue.sh show` prints them, read 2026-12-08):
- `secuura-demo-pk-full-round-plan-report-1208` = a. Detail ends: "Later batches follow one at a time on my licence."
- `secuura-demo-pk-nod-for-the-full-round-1208` = a: "I have the nod: run the round".
- `secuura-demo-pk-alpine-3-25-base-1208` = a: "Carry on with Alpine 3.25" (the new images carry Alpine 3.25.0).

RULED BY KAM, NOT YET IN AN ARTEFACT
- none: the three cards above are delivered (the alpine card to the D 112th brief).

PROVENANCE:
- Batch 2 built, ids old and new, base row, no STOP, swap proposal, swapctl finding, known_hosts in the old scratchpad | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-112th/HANDOVER.md | read 2026-12-08 (lines 18 to 41)
- K.out stops=0, alpine 3.24.4 to 3.25.0 on three, node 24 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-112th/evidence/K.out | read 2026-12-08 (whole)
- D 112th entry at the head of history | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-08 (head)
- Health after each swap, sweep, standing STOPs | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md | read 2026-12-08 (lines 115 to 122)
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD112_demo_pk_batch2.md | read 2026-12-08

COORDINATOR'S STAMP. Wednesday wrote this brief herself from D 112th's STATUS (read whole), its HANDOVER STEP 5 section and K.out (read whole), with b2_run.out and W10.out hashes recomputed equal. Unread by Wednesday: the REC104 swap tools, the box. Model: Opus, routing row C6.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 21:39
