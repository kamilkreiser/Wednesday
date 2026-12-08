# BRIEF: Seat D 128th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). demo-pk: BATCH 9 SWAP (anchoring, alone). D 127th built it, not swapped. Plan-first, on D 127th's swap proposal as ruled below and D 126th's kit.

This brief licenses: reads on demo-pk; ONE read-only database query (the in-flight read below, inside BEGIN READ ONLY ... ROLLBACK) at STEP 1, immediately before swap_one and once after the watch; the SWAP plan-first QUESTION; and, only on Wednesday's written yes naming the swap kit sha256s, the swap of `anchoring` ALONE with its health window, KS-535 AFTER read and the sweep, an automatic rollback of anchoring only, and a 15-minute watch after. Nothing else; no build, no retag (D 127th left `latest` = the new id); batch 10 and later are not licensed.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-128th/` (yours, new). `REC127` = `H/2026-12-09_seatD-127th/` (the build and the swap proposal), `REC126` = `H/2026-12-09_seatD-126th/` (the kit you copy: the ks535_svc arm, the sender, the watcher, the history writer), `REC123` = `H/2026-12-09_seatD-123rd/` (the stale REDIS_URL case), `PLAN` = `H/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md` (all READ ONLY to you). `CLONE` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin` (read only).

## ORDER
1. Read this brief whole. `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <id>` for `secuura-demo-pk-full-round-plan-report-1208` and `secuura-demo-pk-alpine-3-25-base-1208`: either not `ruled` with choice='a' = STOP, mail, touch nothing.
2. Identity: no `## ` heading in `H/history.md` names Seat D 128th and no `seatD-128th` folder exists (a forward reference on another seat's Open/next line is not a claim; say so if you meet one). Positive control: the Seat D 127th heading is present.
3. Pane context: START only under 50; state it in the first mail.
4. READ-IN. Tool copies (NEW SP and known_hosts). STEP 1 reads. STEP 2 swap QUESTION; WAIT. STEP 3 the swap only on the yes.
5. ONE STATUS. 6. `REC/HANDOVER.md`, a `H/history.md` entry at the top by a tool that refuses if the head moved. 7. Wrap. 8. WAIT.
Mail to Wednesday only, no at-sign. Your answer watcher matches ANSWER and your seat name, never your own topic words. Sender: REC126's sender copied, seat line edited to `Seat D 128th`, diff kept. Save this brief's bytes as `REC/mail/demo_read.licence` before any box contact.

## READ-IN, EACH WHOLE
- `REC127/HANDOVER.md` (FINAL: the build result and its swap proposal), `REC127/mail/01_build_q.txt` lines 1 to 176 (STEP 1, IN-FLIGHT ANCHORS, THE SWAP CHECK I PROPOSE), D 127th's STATUS (`REC127/mail/`), `REC127/evidence/X1.out`.
- `REC126/HANDOVER.md`, D 126th's STATUS (`REC126/mail/02_status.txt`), and `REC126/tools/` (swap_one, healthwin, sweep, swapdrv, watch15, ks535_before, run_KS, demo_read, demo_gate, demo_hostkey, the runners, kit_controls).
- `REC123/evidence/S_security.out` and `RBK_compare.txt`.
- `PLAN` lines 115 to 140 (row 9 is the batch).

## WHAT WEDNESDAY RULED ON D 127th's PROPOSAL (the four questions)
1. **In-flight read: YES, as a read.** PLAN row 9 requires in-flight anchors 0 before the swap, so the read rests on the round licence (card above = a). Form: in the compose postgres container, `BEGIN READ ONLY; SELECT status, simulated, count(*) FROM anchor_store WHERE status IN ('pending','submitted','submitting') GROUP BY 1,2; ROLLBACK;`. The database NAME (and host name) is parsed in-process from anchoring's running DATABASE_URL (docker inspect, the same in-process way the KS-535 tool reads values); print the name and host only, never the URL, user or password. NOT from the compose line, as REC127's FINAL proposal says: a compose read is a STOP below. Name the database in the QUESTION before the first run. Connect as the container's local user with no password on the command line; if the connection asks for a credential or is refused = STOP and ask (no credential is opened, typed or passed). If the host is not that postgres (pgbouncer or another), say what it is and STOP before querying. Runs: STEP 1; immediately before swap_one; once after the watch (D 127th's PROPOSED NEW, ruled yes). Want 0 rows with simulated = false. Any such row before the swap = WAIT (re-read every 60 s, at most 10 minutes), then STOP and ask; after the watch, any non-simulated row in 'submitting' = report it, no action.
2. **ks535_svc arm for anchoring: YES as proposed.** 18 names, set sha16 1099aeb269ac62f0; every value EQUAL line for line except ONE named change, REDIS_URL exactly 3a41b51dd4ec1615 BEFORE and 0e2aea4d17c21f84 AFTER (D 77th's 20 Nov rotation, the case REC123 and D 126th's vc-issuer met); PLATFORM_WALLET_MNEMONIC 12ea1a07174c3f50, BLOCKFROST_API_KEY 1ed6121f284091df, CARDANO_NETWORK 5975cf1bba432391 equal on both sides; SIMULATE_ANCHORING ABSENT on both sides; PII_ENCRYPTION_KEY, PII_LOOKUP_HMAC_KEY, JWT_PUBLIC_KEY not blank. The existing `anchoring|nft-certificate) ks535_read` arm stays. Any other difference = FAIL, the automatic rollback (whose recreate also gives 0e2aea4d17c21f84, so the rollback read expects the same one change). Wednesday's reading: PLAN row 9's "env unchanged" is the wallet's env; REDIS_URL is not a KS-535 item and any recreate changes it.
3. **OTHERS: YES.** swapdrv's grep -v excludes `^/secuura-anchoring ` ONLY; FP0 re-read at your STEP 1 (report the container count and the value). swap_one's inf() keeps postgres, redis, pgbouncer and nginx-gateway unchanged.
4. **Integration ready: YES.** In the health window, a count of the log line `[Cardano] Integration ready` (cardano/index.ts line 112 at the pin, as D 127th read it) at least 1, with network preview; 0 = FAIL.

## STEP 1: READS (one write-free database query, no other write)
- R1 of anchoring: running = `pre-20261208d17` = 0f2b322518fe with StartedAt 2026-11-16T23:55:34.674Z (moved or changed = STOP before anything, PLAN line 122); `latest` = the new id 3592328f2d2aab47b4e7cf46219efa67521725c2c70d7fe6ac44ece55ee7e889 (REC127 evidence/ids_after_build.txt); state, health, restarts; counts of FATAL, WRONGPASS, NOAUTH since start.
- ks535_svc BEFORE of anchoring by the generated tool (names and sha16s only, never a value), against the pins in ruling 2. Unequal = STOP, report.
- The box env file: stat only (want 2026-11-20 00:18:39Z); changed = STOP and ask. No .env content read.
- Batches 2 to 8: the eighteen as D 127th read them (18 of 18). FP0 over the others. The sweep once as a baseline. The in-flight read (ruling 1).

## STEP 2: SWAP QUESTION
`[Secuura/Blockchain-D -> Wednesday] QUESTION: batch 9 swap, anchoring? (Seat D 128th)`. The kit by counted edits on REC126's (seat names, REC and SP paths, the run_G pin, FP0 from your R1, the ks535_svc arm for anchoring per ruling 2, OTHERS per ruling 3, the in-flight read per ruling 1, the Integration ready count per ruling 4, health port 4005; NOTHING else, unless you declare it), each diff whole with sha256; Mac controls for each fail arm of ks535_svc (an unnamed value change, the named change missing or to a wrong value, a chain sha16 changed, SIMULATE_ANCHORING SET, a blank PII key) and one good set that passes; controls for the in-flight parse (a planted URL prints name and host only) and the Integration ready count (0 fails); the STEP 1 results; the database named. WAIT for the written yes.

## STEP 3: THE SWAP, ONLY ON THAT YES
Pane under 70; GATE (load1 under 2, every 10 s, at most 180 s); the in-flight read (0 non-simulated, else ruling 1's wait); swap_one anchoring pre-20261208d17; health window about 120 s (own /health on 4005 by docker exec; running, healthy, restarts 0, image = the new id; FATAL, WRONGPASS, NOAUTH 0; Integration ready at least 1); KS-535 AFTER; the sweep; OTHERS unchanged. A failure of health, sweep or KS-535 AFTER: the automatic rollback of anchoring as built, then STOP. A fingerprint move with anchoring green: STOP, no rollback. After: the 15-minute watch by reads only of anchoring and the eighteen (restarts 0, OOM false), then the in-flight read once more.

## ONE STATUS MAIL
`[Secuura/Blockchain-D -> Wednesday] STATUS: demo-pk batch 9 swap (Seat D 128th)`. Swap time (UTC and AEDT), health, the log counts, Integration ready count, KS-535 BEFORE and AFTER verdict lines (names, sha16s and verdicts only), the sweep, any rollback; the in-flight results (all three); the watch; every STOP met; files with full sha256; the pane at each step. Name what a user can now see (Singpass accepted as an actor source, KS-2396) as read in the code, or say it is from REC127 only.

## STOPS
PLAN section 4's standing STOPs; anything not in this brief; any build or pull; any tag change other than a licensed rollback; a swap without the yes; any container other than anchoring; an infra container's StartedAt moved; any SQL other than the one read in ruling 1, or that read outside BEGIN READ ONLY ... ROLLBACK; migrations or tenant-provisioning; `docker rmi`, prune; demo-service or demo-overlay; Kintsugi or any other host; a .env or compose read or write (names and sha16s from containers only; stat of the env file only); a write in REC127, REC126, REC123 or CLONE; git push, PR, ticket or board write; opening a 4_Credentials or 3_Access_Keys file; any secret value printed (the database URL included); any call carrying a credential; any request that writes; an authorization error.
**Messages to people:** none; telling Stuart's team is Kam's.

## CONTEXT LINE
Start only under 50. The swap does not start at or past 70; a swap in progress finishes its own health, KS-535 AFTER and sweep, or its rollback, first. At 70: HANDOVER, the STATUS with what is done and not, wrap, WAIT. If the swap cannot start under 70, it goes to a fresh seat on this kit and the yes.

RULED BY KAM (as `decision_queue.sh show` prints them, read 2026-12-09):
- `secuura-demo-pk-full-round-plan-report-1208` = a. Delivered mark ends: "Later batches one at a time on Wednesday's licence."
- `secuura-demo-pk-nod-for-the-full-round-1208` = a: "I have the nod: run the round".
- `secuura-demo-pk-alpine-3-25-base-1208` = a: "Carry on with Alpine 3.25".

RULED BY KAM, NOT YET IN AN ARTEFACT
- none for this round: all three above are delivered.

PROVENANCE:
- Build result, new id, swap proposal FINAL | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-127th/HANDOVER.md | read 2026-12-09 (lines 1 to 53)
- Build verified at source | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-127th/evidence/ids_after_build.txt | read 2026-12-09 (whole; also W7.out, K.out, watch_loop.out by grep)
- STATUS | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-127th/mail/02_status.txt | read 2026-12-09 (whole)
- Swap proposal, in-flight source reads, KS-535 sha16s | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-127th/mail/01_build_q.txt | read 2026-12-09 (lines 95 to 176)
- Batch 9 row, standing STOPs | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md | read 2026-12-09 (lines 110 to 140)
- Kit tool names | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-126th/tools | read 2026-12-09 (listing)
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_seatD126_demo_pk_batch8_swaps.md | read 2026-12-09 (whole)

COORDINATOR'S STAMP. Wednesday wrote this brief herself from D 127th's build QUESTION (lines 95 to 176), its STATUS (whole) and HANDOVER (FINAL and SWAP PROPOSAL, lines 1 to 53), D 126th's brief (whole) and PLAN lines 110 to 140. Unread by Wednesday: the box, the .env, REC126's tools, REC123's evidence and anchoring's source. Model: Opus, routing row C6.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 07:16
