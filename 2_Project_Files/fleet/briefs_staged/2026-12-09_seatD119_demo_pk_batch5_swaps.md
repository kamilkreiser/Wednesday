# BRIEF: Seat D 119th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). demo-pk: the SWAPS of BATCH 5 (referral, governance, billing), built by D 118th. Plan-first, one service at a time, in D 117th's kit shape.

This brief licenses: reads on demo-pk; the SWAP plan-first QUESTION; and, only on Wednesday's written yes naming the swap kit sha256s, the swap of `referral`, `governance`, `billing`, one at a time, in that order, each with its health window and the sweep, an automatic rollback of a failed service only, and a 15-minute watch after the last. Nothing else; no build; batch 6 and later are not licensed.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-119th/` (yours, new). `REC118` = `H/2026-12-09_seatD-118th/` (the build), `REC117` = `H/2026-12-09_seatD-117th/` (batch 4's swaps: the kit you copy), `PLAN` = `H/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md` (all READ ONLY to you). `CLONE` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin` (read only).

## ORDER
1. Read this brief whole. `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <id>` for `secuura-demo-pk-full-round-plan-report-1208` and `secuura-demo-pk-alpine-3-25-base-1208`: either not `ruled` with choice='a' = STOP, mail, touch nothing.
2. Identity: no `## ` heading in `H/history.md` names Seat D 119th and no `seatD-119th` folder exists (a forward reference on another seat's Open/next line is not a claim; say so if you meet one). Positive control: the Seat D 118th heading is present.
3. Pane context: START only under 50; state it in the first mail.
4. READ-IN. Tool copies (NEW SP and known_hosts). STEP 1 reads. STEP 2 swap QUESTION; WAIT. STEP 3 swaps only on the yes.
5. ONE STATUS. 6. `REC/HANDOVER.md`, a `H/history.md` entry at the top by a tool that refuses if the head moved. 7. Wrap. 8. WAIT.
Mail to Wednesday only, no at-sign. Your answer watcher matches ANSWER and your seat name, never your own topic words. Sender: REC118's `send_d118.py` copied, seat line edited to `Seat D 119th`, diff kept. Save this brief's bytes as `REC/mail/demo_read.licence` before any box contact.

## READ-IN, EACH WHOLE
- `REC118/HANDOVER.md` (its swap proposal is your starting plan) and D 118th's STATUS (`REC118/mail/`).
- `REC117/HANDOVER.md`, `REC117/tools/` (swap_one, healthwin, sweep, swapdrv, watch15, demo_read, compare and the runners: the kit you copy).
- `PLAN` lines 115 to 122.

## STEP 1: READS (no write)
Per service: state, health, restarts, running image (must be the rollback: referral 2c7f2600338e, governance 84c9eb189c00, billing 1aa41263ce17), `latest` (must be D 118th's: referral c941bc0a630e, governance 93457cb4c251, billing e1c171697501), rollback tag `pre-20261208d17` unchanged, healthcheck ports; counts of FATAL, WRONGPASS, NOAUTH since start. Batches 2, 3 and 4's nine still on their new images and healthy (transfer 06feaeca2729, guardian ac403cc4ed9a, m365-integration 0c3cfb56ba95, prism b3afce6b0cf4, queue 8a0df06c35c1, tokenisation ea6a37af6140, wallet-connector 6fdb255dd7bf, staking e8b9206f0780, analytics 5774ab479896). The other-containers StartedAt fingerprint. Each service's compose block at the pin against the running container's env NAMES (names only); if a block has an env_file, compare that file's NAMES with the container's (names only, never values; a name added or missing = no swap of that service, report). Health ports (D 118th's read of the running healthchecks, R1.out): referral 4016, governance 4017, billing 4019, all `wget /health`; read them yourself. Governance carries one package.json line (an override moving transitive glob 7.x to ^14.0.6, KS-2399): its health window and log counts are the check that it loads. R1 figures. The sweep once as a baseline.

BILLING'S REPLAY ROUTE (KS-1701, the one behaviour change in this batch). D 118th names it `POST /webhooks/replay` on billing's port 4019; `services/billing/src/index.ts` line 54 mounts `/webhooks`, and by its read the route runs `authenticate()` then `requirePlatformRole()`. Before billing's swap, read both in CLONE at the pin and say them in the QUESTION. The role leg is read in the code only: it is NOT exercised on the box (it would need a platform-admin credential, which this brief does not license). After billing's swap, read the route on the box WITHOUT credentials (no token, no secret): the expected answer is a refusal (401 or 403), never a 2xx and never a 5xx. A 2xx or 5xx = billing rolls back, STOP, report. Any other code (a 404 among them) = STOP with billing left as it is, no rollback, report. No call with any credential; no replay is triggered.

## STEP 2: SWAP QUESTION
`[Secuura/Blockchain-D -> Wednesday] QUESTION: batch 5 swap, referral governance billing? (Seat D 119th)`. The kit by counted edits on REC117's (service list, ids, ports, seat names), each diff whole with sha256; Mac controls as REC117 ran them; the per-service sequence exactly as REC117's (pane under 70, gate, pre-read, swap_one, 120 s health window, sweep, fingerprint), the replay-route read after billing, the automatic rollback of the failed one, the 15-minute watch. WAIT for the written yes.

## STEP 3: SWAPS, ONLY ON THAT YES
Order referral, governance, billing; the next only on the previous GREEN. A failure: that service rolls back, the batch STOPS, the green ones stay. A fingerprint move with the service green: STOP, no rollback, report. Then the 15-minute watch by reads only.

## ONE STATUS MAIL
`[Secuura/Blockchain-D -> Wednesday] STATUS: demo-pk batch 5 swaps (Seat D 119th)`. Per service: swap time (UTC and AEDT), health, sweep, any rollback; billing's replay-route answer code; the watch; every STOP met; files with full sha256; the pane at each step.

## STOPS
PLAN section 4's standing STOPs; anything not in this brief; any build or pull; a swap without the yes; any container other than the three (anchoring and security above all, KS-535); an infra container's StartedAt moved; migrations or tenant-provisioning; `docker rmi`, prune, or a tag change beyond a licensed rollback; demo-service or demo-overlay; Kintsugi or any other host; a write in REC118, REC117 or CLONE; git push, PR, ticket or board write; opening a 4_Credentials or 3_Access_Keys file; any secret value printed (compose environment lines included: names and counts only); any call carrying a credential; an authorization error.
**Messages to people:** none; telling Stuart's team is Kam's.

## CONTEXT LINE
Start only under 50. No swap starts at or past 70; a swap in progress finishes its own health and sweep, or its rollback, first. At 70: HANDOVER, the STATUS with what is done and not, wrap, WAIT.

RULED BY KAM (as `decision_queue.sh show` prints them, read 2026-12-08):
- `secuura-demo-pk-full-round-plan-report-1208` = a. Detail ends: "Later batches follow one at a time on my licence."
- `secuura-demo-pk-nod-for-the-full-round-1208` = a: "I have the nod: run the round".
- `secuura-demo-pk-alpine-3-25-base-1208` = a: "Carry on with Alpine 3.25".

RULED BY KAM, NOT YET IN AN ARTEFACT
- none: all three are delivered.

PROVENANCE:
- Batch 5 built, new latest ids, rollbacks unchanged, base equal, stops 0 | Seat D 118th STATUS 14:34:18Z, wednesday-agent inbox | read 2026-12-09 (whole)
- BATCH_RUN_END failed=[] | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-118th/evidence/b5_run.out | read 2026-12-09 (by grep)
- stops=0, alpine_differs line | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-118th/evidence/K.out | read 2026-12-09 (by grep)
- New ids once, rollback ids twice | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-118th/evidence/W12.out | read 2026-12-09 (by grep, with W11.out)
- Batch 4 swaps GREEN, kit and sequence | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-117th/evidence/D_wallet-connector.out | read 2026-12-09
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_seatD117_demo_pk_batch4_swaps.md | read 2026-12-09

COORDINATOR'S STAMP. Wednesday wrote this brief herself from D 118th's STATUS (read whole), its wrap mail, its HANDOVER swap proposal (lines 24 to 45, read whole), b5_run.out, K.out, W11.out and W12.out (by grep), and the three approved build-kit sha256s recomputed equal. Unread by Wednesday: REC117 tools, the box, the billing route code at the pin (D 118th's read). Model: Opus, routing row C6.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 01:37
