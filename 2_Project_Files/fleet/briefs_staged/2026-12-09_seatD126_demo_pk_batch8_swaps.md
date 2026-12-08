# BRIEF: Seat D 126th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). demo-pk: BATCH 8 SWAPS (vc-issuer, then kyc). D 125th built both, not swapped. Plan-first, on D 125th's accepted swap proposal and D 124th's kit.

This brief licenses: reads on demo-pk; the SWAP plan-first QUESTION; and, only on Wednesday's written yes naming the swap kit sha256s, the swap of `vc-issuer` and then `kyc`, ONE service per part, each with its health window, KS-535 AFTER read and the sweep, an automatic rollback of that service only, and a 15-minute watch after both. Nothing else; no build, no retag (D 125th left `latest` = the new ids); batch 9 and later are not licensed.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-126th/` (yours, new). `REC125` = `H/2026-12-09_seatD-125th/` (the build and the swap proposal), `REC124` = `H/2026-12-09_seatD-124th/` (the kit you copy), `REC123` = `H/2026-12-09_seatD-123rd/` (the failed swap: why the one named change exists), `PLAN` = `H/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md` (all READ ONLY to you). `CLONE` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin` (read only).

## ORDER
1. Read this brief whole. `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <id>` for `secuura-demo-pk-full-round-plan-report-1208` and `secuura-demo-pk-alpine-3-25-base-1208`: either not `ruled` with choice='a' = STOP, mail, touch nothing.
2. Identity: no `## ` heading in `H/history.md` names Seat D 126th and no `seatD-126th` folder exists (a forward reference on another seat's Open/next line is not a claim; say so if you meet one). Positive control: the Seat D 125th heading is present.
3. Pane context: START only under 50; state it in the first mail.
4. READ-IN. Tool copies (NEW SP and known_hosts). STEP 1 reads. STEP 2 swap QUESTION; WAIT. STEP 3 the swaps only on the yes.
5. ONE STATUS. 6. `REC/HANDOVER.md`, a `H/history.md` entry at the top by a tool that refuses if the head moved. 7. Wrap. 8. WAIT.
Mail to Wednesday only, no at-sign. Your answer watcher matches ANSWER and your seat name, never your own topic words. Sender: REC124's sender copied, seat line edited to `Seat D 126th`, diff kept. Save this brief's bytes as `REC/mail/demo_read.licence` before any box contact.

## READ-IN, EACH WHOLE
- `REC125/HANDOVER.md` (its SWAP PROPOSAL section is the design you build to; Wednesday accepted it), `REC125/evidence/ids_after_build.txt`, `REC125/evidence/X1.out`.
- `REC124/HANDOVER.md`, D 124th's STATUS (`REC124/mail/`), and `REC124/tools/` (the kit you copy: swap_one, healthwin, sweep, swapdrv, watch15, ks535_before, ks535_sec, run_KS, demo_read, demo_gate, demo_hostkey and the runners).
- `REC123/evidence/S_security.out` and `RBK_compare.txt` (the stale REDIS_URL case).
- `PLAN` lines 115 to 122.

## THE ONE NAMED CHANGE (Wednesday's reading, from the sources)
D 77th rotated demo's Redis password on 2026-11-20 and left the containers it did not recreate holding the OLD REDIS_URL. vc-issuer started 2026-11-19 and holds the old value 3a41b51dd4ec1615 (REC125 X1); any recreate gives it the current 0e2aea4d17c21f84, and so would a rollback recreate (D 123rd). kyc was recreated by D 77th and holds the current value. So: vc-issuer has exactly ONE expected KS-535 difference, REDIS_URL 3a41b51dd4ec1615 BEFORE to 0e2aea4d17c21f84 AFTER; kyc has NONE. Any other difference on either = FAIL.

## STEP 1: READS (no write)
- R1 of both: running = `pre-20261208d17` (vc-issuer ad838baad0b6, kyc 38924c8b38af); `latest` = the new ids (vc-issuer 26fc96e264a0, kyc 76840cb9c7f9), full ids from REC125's ids_after_build.txt; state, health, restarts; counts of FATAL, WRONGPASS, NOAUTH since start.
- ks535_svc BEFORE of both by the generated tool (names by template split, values as sha16, never a value): vc-issuer 14 names, set sha16 a3fd172a7054a6cd, chain names all ABSENT; kyc 74 names, set sha16 3b69b2152fc377c8, CARDANO_NETWORK SET, MNEMONIC and BLOCKFROST ABSENT; PII_ENCRYPTION_KEY, PII_LOOKUP_HMAC_KEY, JWT_PUBLIC_KEY not blank. A set count or sha16 unequal to REC125's = STOP, report.
- kyc's env_file `.env.local`: stat only (mtime). Changed after 2026-11-20T00:18:54Z = STOP before any swap and ask. The box env file: stat only (want 2026-11-20 00:18:39Z); changed = STOP and ask. No .env content read.
- Batches 2 to 7: the sixteen as D 125th read them (16 of 16). The other-containers fingerprint (read it; report the value you use as FP0). The sweep once as a baseline.

## STEP 2: SWAP QUESTION
`[Secuura/Blockchain-D -> Wednesday] QUESTION: batch 8 swaps, vc-issuer and kyc? (Seat D 126th)`. The kit by counted edits on REC124's (seat names, REC and SP paths, the run_G pin, FP0 from your R1, the ks535_svc arms for vc-issuer and kyc in ks535_sec's shape with the one named change, health ports vc-issuer 4014 and kyc 4011; NOTHING else, unless you declare it), each diff whole with sha256; Mac controls for each fail arm of ks535_svc (an unnamed value change, the named change missing or to a wrong value, a blank PII key, a chain name SET) and one good set that passes; the STEP 1 results; the sequence: vc-issuer part, then kyc part; the 15-minute watch. WAIT for the written yes.

## STEP 3: THE SWAPS, ONLY ON THAT YES
Per service, vc-issuer first: pane under 70; GATE (load1 under 2, every 10 s, at most 180 s); swap_one <svc> pre-20261208d17; health window about 120 s (own /health by docker exec; running, healthy, restarts 0, image = the new id; FATAL, WRONGPASS, NOAUTH counts 0); KS-535 AFTER; the sweep; the others' fingerprint unchanged. A failure of health, sweep or KS-535 AFTER: the automatic rollback of that service as built, then STOP (no kyc part after a vc-issuer rollback). A fingerprint move with the service green: STOP, no rollback. After both: the 15-minute watch by reads only of vc-issuer, kyc and the sixteen (restarts 0, OOM false).

## ONE STATUS MAIL
`[Secuura/Blockchain-D -> Wednesday] STATUS: demo-pk batch 8 swaps (Seat D 126th)`. Per service: swap time (UTC and AEDT), health, the log counts, KS-535 BEFORE and AFTER verdict lines (names, sha16s and verdicts only), the sweep, any rollback; the watch; every STOP met; files with full sha256; the pane at each step. Name what a user can now see (kyc KS-1882's refusals as REC125 lists them) as read in the code, or say it is from REC125 only.

## STOPS
PLAN section 4's standing STOPs; anything not in this brief; any build or pull; any tag change other than a licensed rollback; a swap without the yes; any container other than vc-issuer and kyc (anchoring above all, KS-535); an infra container's StartedAt moved; migrations or tenant-provisioning; `docker rmi`, prune; demo-service or demo-overlay; Kintsugi or any other host; a .env or compose read or write (names and sha16s from containers only; stat of the two env files only); a write in REC125, REC124, REC123 or CLONE; git push, PR, ticket or board write; opening a 4_Credentials or 3_Access_Keys file; any secret value printed; any call carrying a credential; any request that writes; an authorization error.
**Messages to people:** none; telling Stuart's team is Kam's.

## CONTEXT LINE
Start only under 50. A swap does not start at or past 70; a swap in progress finishes its own health, KS-535 AFTER and sweep, or its rollback, first. At 70: HANDOVER, the STATUS with what is done and not, wrap, WAIT. If kyc's part cannot start under 70, it goes to a fresh seat on this kit and the yes.

RULED BY KAM (as `decision_queue.sh show` prints them, read 2026-12-09):
- `secuura-demo-pk-full-round-plan-report-1208` = a. Delivered mark ends: "Later batches one at a time on Wednesday's licence."
- `secuura-demo-pk-nod-for-the-full-round-1208` = a: "I have the nod: run the round".
- `secuura-demo-pk-alpine-3-25-base-1208` = a: "Carry on with Alpine 3.25".

RULED BY KAM, NOT YET IN AN ARTEFACT
- none for this round: all three above are delivered.

PROVENANCE:
- Swap proposal, ids, name sets and sha16s | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-125th/HANDOVER.md | read 2026-12-09 (whole)
- Batch 8 built, history top entry | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-09 (top headings)
- Round cards ruled a and delivered | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh | read 2026-12-09 (show, each card)
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_seatD124_demo_pk_batch7_swap_rerun.md | read 2026-12-09 (whole)

COORDINATOR'S STAMP. Wednesday wrote this brief herself from D 125th's HANDOVER (whole) and D 124th's brief (whole). Unread by Wednesday: REC123's evidence (the 04:28 seat read it), the box, the .env, REC124's tools and REC125's evidence files. Model: Opus, routing row C6.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 06:06
