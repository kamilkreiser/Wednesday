# BRIEF: Seat D 115th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). demo-pk: the SWAPS of BATCH 3 (prism, queue, tokenisation), built by D 114th. Plan-first, one service at a time, in D 113th's kit shape.

This brief licenses: reads on demo-pk; the SWAP plan-first QUESTION; and, only on Wednesday's written yes naming the swap kit sha256s, the swap of `prism`, `queue`, `tokenisation`, one at a time, in that order, each with its health window and the sweep, an automatic rollback of a failed service only, and a 15-minute watch after the last. Nothing else; no build; batch 4 and later are not licensed.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-115th/` (yours, new). `REC114` = `H/2026-12-08_seatD-114th/` (the build), `REC113` = `H/2026-12-08_seatD-113th/` (batch 2's swaps: the kit you copy), `PLAN` = `H/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md` (all READ ONLY to you). `CLONE` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin` (read only).

## ORDER
1. Read this brief whole. `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <id>` for `secuura-demo-pk-full-round-plan-report-1208` and `secuura-demo-pk-alpine-3-25-base-1208`: either not `ruled` with choice='a' = STOP, mail, touch nothing.
2. Identity: no `## ` heading in `H/history.md` names Seat D 115th and no `seatD-115th` folder exists (a forward reference on another seat's Open/next line is not a claim). Positive control: the Seat D 114th heading is present.
3. Pane context: START only under 50; state it in the first mail.
4. READ-IN. Tool copies (NEW SP and known_hosts). STEP 1 reads. STEP 2 swap QUESTION; WAIT. STEP 3 swaps only on the yes.
5. ONE STATUS. 6. `REC/HANDOVER.md`, a `H/history.md` entry at the top by a tool that refuses if the head moved. 7. Wrap. 8. WAIT.
Mail to Wednesday only, no at-sign. Your answer watcher matches ANSWER and your seat name, never your own topic words (D 114th lost 14 minutes that way). Sender: REC114's `send_d114.py` copied, seat line edited, diff kept. Save this brief's bytes as `REC/mail/demo_read.licence` before any box contact.

## READ-IN, EACH WHOLE
- `REC114/HANDOVER.md` (its swap proposal is your starting plan) and D 114th's STATUS (`REC114/mail/`).
- `REC113/HANDOVER.md`, `REC113/DECLARED.md`, `REC113/tools/` (swap_one_d113.sh, healthwin_d113.sh, sweep_d113.sh, swapdrv_d113.sh, demo_read_d113.sh, the runners).
- `PLAN` lines 115 to 122.

## STEP 1: READS (no write)
Per service: state, health, restarts, running image (must be the rollback: prism 63b51595e813, queue cd8a2f967e3d, tokenisation 608c5911b231), `latest` (must be D 114th's: prism b3afce6b0cf4, queue 8a0df06c35c1, tokenisation ea6a37af6140), rollback tag unchanged, healthcheck; counts of FATAL, WRONGPASS, NOAUTH since start. Batches 2's three still on their new images and healthy. The other-containers StartedAt fingerprint. Each service's compose block at the pin against the running container's env NAMES (names only); if a block has an env_file, compare that file's NAMES with the container's (names only, never values; a name added or missing = no swap of that service, report). R1 figures. The sweep once as a baseline.

## STEP 2: SWAP QUESTION
`[Secuura/Blockchain-D -> Wednesday] QUESTION: batch 3 swap, prism queue tokenisation? (Seat D 115th)`. The kit by counted edits on REC113's (service list, ids, ports, seat names), each diff whole with sha256; Mac controls as REC113 ran them; the per-service sequence exactly as REC113's (pane under 70, gate, pre-read, swap_one, 120 s health window, sweep, fingerprint), the automatic rollback of the failed one, the 15-minute watch. WAIT for the written yes.

## STEP 3: SWAPS, ONLY ON THAT YES
Order prism, queue, tokenisation; the next only on the previous GREEN. A failure: that service rolls back, the batch STOPS, the green ones stay. A fingerprint move with the service green: STOP, no rollback, report. Then the 15-minute watch by reads only.

## ONE STATUS MAIL
`[Secuura/Blockchain-D -> Wednesday] STATUS: demo-pk batch 3 swaps (Seat D 115th)`. Per service: swap time (UTC and AEDT), health, sweep, any rollback; the watch; every STOP met; files with full sha256; the pane at each step.

## STOPS
PLAN section 4's standing STOPs; anything not in this brief; any build or pull; a swap without the yes; any container other than the three (anchoring and security above all, KS-535); an infra container's StartedAt moved; migrations or tenant-provisioning; `docker rmi`, prune, or a tag change beyond a licensed rollback; demo-service or demo-overlay; Kintsugi or any other host; a write in REC114, REC113 or CLONE; git push, PR, ticket or board write; opening a 4_Credentials or 3_Access_Keys file; any secret value printed (compose environment lines included: names and counts only); an authorization error.
**Messages to people:** none.

## CONTEXT LINE
Start only under 50. No swap starts at or past 70; a swap in progress finishes its own health and sweep, or its rollback, first. At 70: HANDOVER, the STATUS with what is done and not, wrap, WAIT.

RULED BY KAM (as `decision_queue.sh show` prints them, read 2026-12-08):
- `secuura-demo-pk-full-round-plan-report-1208` = a. Detail ends: "Later batches follow one at a time on my licence."
- `secuura-demo-pk-nod-for-the-full-round-1208` = a: "I have the nod: run the round".
- `secuura-demo-pk-alpine-3-25-base-1208` = a: "Carry on with Alpine 3.25".

RULED BY KAM, NOT YET IN AN ARTEFACT
- none: all three are delivered.

PROVENANCE:
- Batch 3 built, ids old and new, base equal, no STOP, swap proposal in HANDOVER | Seat D 114th STATUS 12:01Z, wednesday-agent inbox | read 2026-12-08
- Base row stops=0, alpine 3.24.4 to 3.25.0 on three, node 24 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-114th/evidence/K.out | read 2026-12-08 (whole)
- Batch 2 swap kit and sequence, GREEN on three | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD113_ANSWER_batch2_swap_yes.md | read 2026-12-08
- Health after each swap, sweep, standing STOPs | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md | read 2026-12-08 (lines 115 to 122)
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD113_demo_pk_batch2_swaps.md | read 2026-12-08

COORDINATOR'S STAMP. Wednesday wrote this brief herself from D 114th's STATUS (read to its swap proposal) and K.out (whole). Unread by Wednesday: REC114 HANDOVER, the box. Model: Opus, routing row C6.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 23:03
