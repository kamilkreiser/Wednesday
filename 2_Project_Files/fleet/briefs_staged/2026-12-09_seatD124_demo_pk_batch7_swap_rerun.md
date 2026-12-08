# BRIEF: Seat D 124th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). demo-pk: the RE-RUN of BATCH 7 (security, alone). D 123rd's swap failed KS-535 AFTER on REDIS_URL alone and rolled back; the cause is a stale env in the old container (below). Plan-first, D 123rd's kit re-keyed.

This brief licenses: reads on demo-pk; the SWAP plan-first QUESTION; and, only on Wednesday's written yes naming the swap kit sha256s, ONE `docker tag` of D 122nd's image id (full id in REC122/evidence/ids_after_build.txt, 0a1816d88d1e...) as `dev-security:latest` with a read-back, then the swap of `security` alone, with its health window and the sweep, an automatic rollback of it only, and a 15-minute watch after. Nothing else; no build; batch 8 and later are not licensed.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-124th/` (yours, new). `REC123` = `H/2026-12-09_seatD-123rd/` (the failed swap: the kit you copy), `REC122` = `H/2026-12-09_seatD-122nd/` (the build), `PLAN` = `H/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md` (all READ ONLY to you). `CLONE` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin` (read only).

## ORDER
1. Read this brief whole. `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <id>` for `secuura-demo-pk-full-round-plan-report-1208` and `secuura-demo-pk-alpine-3-25-base-1208`: either not `ruled` with choice='a' = STOP, mail, touch nothing.
2. Identity: no `## ` heading in `H/history.md` names Seat D 124th and no `seatD-124th` folder exists (a forward reference on another seat's Open/next line is not a claim; say so if you meet one). Positive control: the Seat D 123rd heading is present.
3. Pane context: START only under 50; state it in the first mail.
4. READ-IN. Tool copies (NEW SP and known_hosts). STEP 1 reads. STEP 2 swap QUESTION; WAIT. STEP 3 the swap only on the yes.
5. ONE STATUS. 6. `REC/HANDOVER.md`, a `H/history.md` entry at the top by a tool that refuses if the head moved. 7. Wrap. 8. WAIT.
Mail to Wednesday only, no at-sign. Your answer watcher matches ANSWER and your seat name, never your own topic words. Sender: REC123's `send_d123.py` copied, seat line edited to `Seat D 124th`, diff kept. Save this brief's bytes as `REC/mail/demo_read.licence` before any box contact.

## WHY THE RE-RUN (Wednesday's reading, from the sources)
D 77th rotated demo's Redis password on 2026-11-20 (H/history.md, its entry: the .env REDIS_PASSWORD line rewritten, six readers recreated, redis recreated with OLD WRONGPASS, NEW PONG, and "the 14 not-recreated containers' env" listed as dead copies of the OLD value). secuura-security started 2026-11-19 and was not recreated, so it held the old REDIS_URL; any recreate gives the current one. D 123rd's rollback to the OLD image read the same new sha16 (0e2aea4d17c21f84), so the new image did not cause it. The KS-535 sec check stays as built: BEFORE now reads the current value and AFTER must equal it.

## READ-IN, EACH WHOLE
- `REC123/HANDOVER.md` and D 123rd's STATUS (`REC123/mail/`), `REC123/evidence/S_security.out`, `RBK_compare.txt`, `PRB1.out`.
- `REC123/tools/` (the kit you copy: swap_one, healthwin, sweep, swapdrv, watch15, ks535_before, run_KS, demo_read, demo_gate, demo_hostkey and the runners), and `REC122/evidence/ids_after_build.txt`.
- `PLAN` lines 115 to 122.

## STEP 1: READS (no write)
security: state, health, restarts, running image (must be 53c0d65623ff), `latest` and `pre-20261208d17` (both must be 53c0d65623ff), and that D 122nd's full id still exists as an image (`docker image inspect <full id>`; absent = STOP, no rebuild); counts of FATAL, WRONGPASS, NOAUTH since start. The fifteen of batches 2 to 6 as D 123rd read them (15 of 15). The other-containers fingerprint (want D 123rd's 69616fe1ab85e5f3; if it moved, report and STOP). Env names compare as D 123rd ran it. The sweep once as a baseline.
REDIS CROSS-CHECK (names and sha16s only, by printenv inside each container, w35): REDIS_URL in secuura-security (want 0e2aea4d17c21f84), and in secuura-api-gateway and secuura-kyc (recreated by D 77th with the new value) and secuura-transfer (recreated by D 113th). All four equal = the current value is the box's one value; any unequal = STOP, report, no swap.
KS-535 sec BEFORE against the running security by the generated tool, as D 123rd ran it: want OK, REDIS_URL line 0e2aea4d17c21f84.

## STEP 2: SWAP QUESTION
`[Secuura/Blockchain-D -> Wednesday] QUESTION: batch 7 re-run, security? (Seat D 124th)`. The kit by counted edits on REC123's (seat names, REC and SP paths, the run_G pin; FP0 from your R1; NOTHING else, unless you declare it), each diff whole with sha256; the Mac controls as REC123 ran them; the retag step (one line, by full id, then a read-back of latest, then swapdrv's PRE as written); the STEP 1 results including the Redis cross-check; the sequence exactly as REC123's; the 15-minute watch of security plus the fifteen. WAIT for the written yes.

## STEP 3: THE RETAG AND THE SWAP, ONLY ON THAT YES
The retag, its read-back (latest = 0a1816d88d1e, pre = 53c0d65623ff, running = 53c0d65623ff), then swapdrv security once. A failure of health, sweep or KS-535 AFTER: the automatic rollback as built, then STOP. A fingerprint move with the service green: STOP, no rollback. Then the 15-minute watch by reads only.

## ONE STATUS MAIL
`[Secuura/Blockchain-D -> Wednesday] STATUS: demo-pk batch 7 re-run (Seat D 124th)`. The retag line, swap time (UTC and AEDT), health, sweep, any rollback; the KS-535 sec BEFORE and AFTER verdict lines (names, sha16s and verdicts only); the Redis cross-check; the watch; every STOP met; files with full sha256; the pane at each step.

## STOPS
PLAN section 4's standing STOPs; anything not in this brief; any build or pull; a tag change other than the one retag and a licensed rollback; a swap without the yes; any container other than security (anchoring above all, KS-535); an infra container's StartedAt moved; migrations or tenant-provisioning; `docker rmi`, prune; demo-service or demo-overlay; Kintsugi or any other host; a .env or compose read or write (names and sha16s from containers only); a write in REC123, REC122 or CLONE; git push, PR, ticket or board write; opening a 4_Credentials or 3_Access_Keys file; any secret value printed; any call carrying a credential; any request that writes; an authorization error.
**Messages to people:** none; telling Stuart's team is Kam's.

## CONTEXT LINE
Start only under 50. The swap does not start at or past 70; a swap in progress finishes its own health and sweep, or its rollback, first. At 70: HANDOVER, the STATUS with what is done and not, wrap, WAIT.

RULED BY KAM (as `decision_queue.sh show` prints them, read 2026-12-08):
- `secuura-demo-pk-full-round-plan-report-1208` = a. Detail ends: "Later batches follow one at a time on my licence."
- `secuura-demo-pk-nod-for-the-full-round-1208` = a: "I have the nod: run the round".
- `secuura-demo-pk-alpine-3-25-base-1208` = a: "Carry on with Alpine 3.25".

RULED BY KAM, NOT YET IN AN ARTEFACT
- none: all three are delivered.

PROVENANCE:
- Swap failed on REDIS_URL alone, rolled back, same new sha16 on the old image | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-123rd/evidence/S_security.out | read 2026-12-09 (by grep of VERDICT, DIFF and OK lines; with RBK_compare.txt and RB_security.out)
- D 77th Redis rotation, 14 containers left on the old value | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-09 (its 2026-11-20 entry, by search on not-recreated and dual accept)
- New image untagged, nothing removed | Seat D 123rd STATUS 17:24:07Z, wednesday-agent inbox | read 2026-12-09 (whole)
- Kit to copy | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-123rd/tools/swapdrv_d123.sh | read 2026-12-09 (its diff whole in D 123rd's QUESTION; sha256 recomputed)
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_seatD123_demo_pk_batch7_swap.md | read 2026-12-09 (written by me)

COORDINATOR'S STAMP. Wednesday wrote this brief herself from D 123rd's STATUS (whole), its QUESTION (read as the 04:21 note says), its evidence lines and the D 77th history entry. Unread by Wednesday: the box, the .env. Model: Opus, routing row C6.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 04:27
