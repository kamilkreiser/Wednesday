# BRIEF: Seat D 112th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). demo-pk: BATCH 2 of the round (transfer, guardian, m365-integration): build, then swap one service at a time, each step plan-first.

This brief licenses: reads on demo-pk; the batch 2 BUILD plan-first QUESTION and, only on Wednesday's written yes naming the kit sha256s, the builds of the three compose services `transfer`, `guardian`, `m365-integration`, ONE service per build line, in sequence, in ONE launch; the post-build reads with a base row; the SWAP plan-first QUESTION and, only on a SECOND written yes naming the swap kit sha256s, the swap of those three services one at a time with health and the sweep after each. Nothing else (STOPS below); batch 3 and later are not licensed. The plan's batch table, line 128: `| 2 | transfer, guardian, m365-integration | shared code only: prove the shared change and the build path with no visible change | about 2 GB | nothing |`.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-112th/` (yours, new). `REC111` = `H/2026-12-08_seatD-111th/`, `REC110` = `H/2026-12-08_seatD-110th/`, `REC109` = `H/2026-12-08_seatD-109th/`, `REC104` = `H/2026-12-08_seatD-104th/`, `PLAN` = `H/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md` (all READ ONLY to you). `CLONE` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin` (read only; no git write). `PIN` = `2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3`.

## ORDER
1. Read this brief whole. `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-demo-pk-alpine-3-25-base-1208`: not `ruled` with choice='a' = STOP, mail, touch nothing. Same for `secuura-demo-pk-full-round-plan-report-1208`.
2. Identity in `H/history.md`: `/usr/bin/grep -a -i -c 'seat d 112th'` = 0; no `seatD-112th` folder in H. Positive control: `/usr/bin/grep -a -n -i -E '^## .*seat d 111th'` prints one line (line 1 when drafted). A 112th hit = STOP, mail. A pane model unlike the header: say so first.
3. Pane context (your pane by `TMUX_PANE`): you START only under 50; state it in the first mail. At 50 or over at boot: no box contact, mail, WAIT.
4. READ-IN. Tool copies (a NEW SP and known_hosts: D 111th's pinned known_hosts sat in its own scratchpad, REC111 wrap). STEP 1 reads. STEP 2 build QUESTION; WAIT. STEP 3 build only on the yes. STEP 4 post-build reads. STEP 5 swap QUESTION; WAIT. STEP 6 swaps only on the second yes.
5. ONE STATUS mail (end). 6. `REC/HANDOVER.md` and a `H/history.md` entry prepended at the top by a tool that refuses if the head moved (REC111's `history_d111.py` shape). 7. Session wrap mail. 8. WAIT.
Mail to Wednesday only, no at-sign. Sender: REC111's sender copied, its seat line edited to `Seat D 112th`, diff kept. Before any box contact, save this brief's bytes as `REC/mail/demo_read.licence`.

## READ-IN, EACH WHOLE
- `PLAN` sections 4, 5 and 6.
- `REC111/HANDOVER.md`, `REC111/DECLARED.md`, `REC111/mail/03_status.txt`.
- `REC111/tools/batch_build_d111.sh`, `buildlaunch_d111.sh`, `b1_d111.sh`, `basecheck_d111.sh`, the watch and gate runners.
- `REC104/tools/swap_one_d104.sh`, `swapctl_d104.sh`, `healthwin_d104.sh`, `sweep_d104.sh`, `preswap_d104.sh`, `postswap_d104.sh` (the k50 swap kit; `swap_one` orients on the box's own hostname and holds BOTH boxes' KS-535 values: keep that structure, change nothing in it but the re-key).

## STEP 1: READS (no write)
R1 day-of (disk, memory, load, container states) and, for each of `secuura-transfer`, `secuura-guardian`, `secuura-m365-integration`: state, health, restarts, running image id, `dev-<svc>:latest` id, `dev-<svc>:pre-20261208d17` id (must equal the running image; unequal or absent = STOP), and the compose project and profile the swap will use (PLAN line 119: from demo's d16 REVISION entry, `-p dev --profile phase2`, R3.out line 15). CLONE: `rev-parse HEAD` = PIN, porcelain empty. Output whole to `REC/evidence/`.

## STEP 2: BATCH 2 BUILD QUESTION
`[Secuura/Blockchain-D -> Wednesday] QUESTION: batch 2 plan, build transfer guardian m365? (Seat D 112th)`. It carries: the STEP 1 figures; the kit (`batch_build_d112.sh`, `buildlaunch_d112.sh`, the executor) by counted edits on REC111's, each diff whole with sha256: seat dir `.rebuild-seatD112`; the batch file exactly three lines, one service each, `transfer`, `guardian`, `m365-integration`, in that order; tag `d17b2`; gate, memory and disk watchdogs, re-runs 0, all unchanged from REC111. The gate figures (free at least 12,000 MiB plus about 2,000 MiB; available over 500 MiB; load1 under 2 before EACH line). The base check: every FROM line's resolved `node:24-alpine` digest equal to D 111th's STEP 1 index digest `c20202e30389495313c0525dea9595a486ff2b09dda6bdf40bf95706e2498a54`; a different digest = STOP finding. WAIT for the written yes naming the kit sha256s.

## STEP 3: THE BUILD, ONCE, ONLY ON THAT YES
One launch, three lines in sequence, no re-run. Any failed line stops the driver; lines after it do not build. Watch by reads only, at most every 60 s. Record each service's build start and end (U13: build time per service on demo is the plan's open measurement).

## STEP 4: AFTER THE BUILD (reads only)
- Per service: new `latest` id, unequal to its `pre-20261208d17`; rollback tag unchanged; resolved base equal to the digest above.
- Base row, `--rm --network none --pull never`, per service on `:pre-20261208d17` and `:latest`: alpine and node versions. **Kam ruled 2026-12-08 (card secuura-demo-pk-alpine-3-25-base-1208 = a): Alpine 3.25 is accepted for this round.** So in this row an alpine difference is REPORTED, not a STOP; node major not 24, or an unexpected base digest, IS a STOP.
- Disk and `docker system df` after; load until it settles. Load1 above 4 for 10 minutes after the build ended = STOP.
- If a service's new image is byte-identical to its old one (same id), say so: it needs no swap (PLAN U3), and the swap question names it as skipped.

## STEP 5: SWAP QUESTION (before any container change)
`[Secuura/Blockchain-D -> Wednesday] QUESTION: batch 2 swap, transfer guardian m365? (Seat D 112th)`. It carries: STEP 3 and 4 results; the swap kit re-keyed from REC104 (diffs whole, sha256); the exact per-service sequence: load gate (load1 under 2), `up -d --no-deps --force-recreate <svc>` with demo's project and profile flags, the health window (running and healthy, restarts 0, image id the new one, no FATAL, WRONGPASS or NOAUTH in its log since start), then the sweep (HTTPS `/`, `/verify/`, `/admin/`, `/health`, `/health/deep` up, a 404 control), PLAN line 120. The rollback per service (tag `pre-20261208d17` back to `latest`, recreate that one service), run AUTOMATICALLY only for the service whose health or sweep failed, then STOP. Order: transfer, guardian, m365-integration; the next service starts only after the previous one is green. WAIT for the second written yes naming the swap kit sha256s.

## STEP 6: SWAPS, ONLY ON THE SECOND YES
As the yes names them. A health or sweep failure = that service rolls back, the batch STOPS, the services already green stay. After the last swap, a 15-minute watch of the three (restarts 0, OOM 0) by reads only.

## ONE STATUS MAIL (the end)
`[Secuura/Blockchain-D -> Wednesday] STATUS: demo-pk batch 2 (Seat D 112th)`. Body line 1 `Seat D 112th`. Every step's figures; build start and end per service (UTC and AEDT, for Kam); each swap's time, health and sweep; every STOP met; each file with full sha256; the pane at each step. Then HANDOVER, history.md entry, wrap.

## STOPS
PLAN section 4's standing STOPs; anything not in this brief; a pull outside the licensed builds; a second build of any line; a swap without the second yes; any container other than the three; anchoring or security touched (KS-535); migrations or tenant-provisioning touched; a migration run; `docker rmi`, prune or a tag change beyond the builds' own `latest` and a licensed rollback; demo-service or demo-overlay; Kintsugi or any other host; a write in REC111, REC110, REC109, REC104 or CLONE; git push, PR, ticket or board write; opening a 4_Credentials or 3_Access_Keys file (keys passed by path only); an authorization error.
**Messages to people:** you send nothing to anyone but Wednesday. Telling Stuart's team is Kam's.
**Batch 11 is gated** by card `secuura-demo-pk-ks1695-counts-before-originate-1208`, OPEN with Kam. It does not touch batch 2.

## CONTEXT LINE (your pane by `TMUX_PANE`)
Start only under 50. Nothing new at or past 70: no build launch and no swap start, even with a yes. At 70: write `REC/HANDOVER.md`, send the ONE STATUS with what is done and not, wrap, WAIT. A build running at 70 is watched to its end by reads only; a swap in progress finishes its own health and sweep (or its rollback) first.

RULED BY KAM (as `decision_queue.sh show` prints them, read 2026-12-08):
- Card `secuura-demo-pk-full-round-plan-report-1208`, ruled, choice='a'. Label: "Start: the read-only step first". Detail ends: "Later batches follow one at a time on my licence."
- Card `secuura-demo-pk-nod-for-the-full-round-1208`, ruled, choice='a'. Label: "I have the nod: run the round".
- Open, not ruled: `secuura-demo-pk-ks1695-counts-before-originate-1208` (gates batch 11 only).

RULED BY KAM, NOT YET IN AN ARTEFACT
- Card `secuura-demo-pk-alpine-3-25-base-1208`, ruled choice='a', 2026-12-08 (Kam in Wednesday's terminal, verbatim: "yes carry on with alpine."). Label: "Carry on with Alpine 3.25". Detail: "Batches go on one at a time on my licence; each batch's base check reports the versions but stops only on a Node major change or an unexpected base digest." This brief is its artefact (STEP 4's base row).

PROVENANCE:
- Batch 2 row (line 128); how every batch runs, one service swapped per part (106); one service per build line (112); gate rule (113); every batch carries: disk, memory, load, rollback, health, sweep, stop part way, standing STOPs (115 to 122); U3 identical output (190); U13 build time (200); users see nothing in batches 0 to 7 (154) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md | read 2026-12-08
- Form, stops, context line | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD111_demo_pk_basecheck_batch1.md | read 2026-12-08
- Batch 1 done, resolved base c20202e3...2498a54, alpine 3.24.3 to 3.25.0, known_hosts in the old scratchpad, history entry tool | Seat D 111th STATUS 08:17:28Z and wrap 08:22:55Z, wednesday-agent inbox | read 2026-12-08
- Batch 1 history entry at the head | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-08 (head, 12 lines)
- Kit sha256s 0baa3c71..., 956832af..., 043ab338..., b19aee3a... | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-111th/tools/ | read 2026-12-08 (sha256 by Wednesday)
- swap_one orients on the box's hostname, both boxes' KS-535 values | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-104th/tools/swap_one_d104.sh | read 2026-12-08 (header and lines to the first constants only)
- Alpine card ruled a | /Volumes/DevMASTER/WEDNESDAY/0_Brain/dashboard/data/decisions.json (via decision_queue.sh rule) | read 2026-12-08

COORDINATOR'S STAMP. Wednesday wrote this brief herself today, from the PLAN sections 3 to 8 read whole, D 111th's brief, STATUS and wrap read whole, and the k50 swap tool's header. Unread by Wednesday: the rest of the REC104 swap kit (swapctl, healthwin, sweep, preswap, postswap), the box, the compose file's entries for the three services. Wednesday's reading: Kam's plan card a puts later batches on Wednesday's licence; this brief licenses batch 2 only, build then swap, each behind its own written yes. Model: Opus, routing row C6 (deploy lane on a shared box).

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 21:06
