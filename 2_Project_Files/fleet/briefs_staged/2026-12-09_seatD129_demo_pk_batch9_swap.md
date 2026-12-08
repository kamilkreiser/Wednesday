# BRIEF: Seat D 129th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). demo-pk: BATCH 9 SWAP (anchoring, alone), the fresh seat on D 128th's kit. Plan-first: a re-key plus ONE amendment, a short QUESTION, then the swap on the yes.

This brief licenses: reads on demo-pk; the re-key of D 128th's kit into your REC and SP with the ONE amendment below; the read-only in-flight query (mode P as amended, inside BEGIN READ ONLY ... ROLLBACK) at STEP 1, immediately before swap_one and once after the watch; a short QUESTION; and, only on Wednesday's written yes naming the new kit sha256s, the swap of `anchoring` ALONE with its health window, KS-535 AFTER, the sweep, an automatic rollback of anchoring only, and the 15-minute watch. Nothing else; no build, no retag; batch 10 and later are not licensed.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-129th/` (yours, new). `REC128` = `H/2026-12-09_seatD-128th/` (the kit, its QUESTION and HANDOVER), `REC127` = `H/2026-12-09_seatD-127th/` (the build), `PLAN` = `H/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md` (all READ ONLY to you).

## ORDER
1. Read this brief whole. `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <id>` for `secuura-demo-pk-full-round-plan-report-1208` and `secuura-demo-pk-alpine-3-25-base-1208`: either not `ruled` with choice='a' = STOP, mail, touch nothing.
2. Identity: no `## ` heading in `H/history.md` names Seat D 129th and no `seatD-129th` folder exists. Positive control: the Seat D 128th heading is present.
3. Pane context: START only under 50; state it in the first mail. Keep the read-in to the list below; D 128th reached 65 building the kit from scratch, and yours is a re-key.
4. READ-IN. Re-key + amendment, controls, STEP 1 reads. STEP 2 QUESTION; WAIT. STEP 3 the swap only on the yes.
5. ONE STATUS. 6. `REC/HANDOVER.md`, a `H/history.md` entry at the top by a tool that refuses if the head moved. 7. Wrap. 8. WAIT.
Mail to Wednesday only, no at-sign. Your answer watcher matches ANSWER and your seat name, never your own topic words. Sender: REC128's sender copied, seat line edited to `Seat D 129th`, diff kept. Save this brief's bytes as `REC/mail/demo_read.licence` before any box contact.

## READ-IN, EACH WHOLE
- `REC128/HANDOVER.md`, `REC128/mail/01_swap_q.txt` lines 1 to 114 (and the appended diffs as you need them), `REC128/mail/02_status.txt`.
- `REC128/tools/`: inflight_d128.sh, run_IF_d128.sh, swapdrv_d128.sh whole; the rest as diffs against their REC126 sources (REC128's .diff files), which D 128th already proved by 31 controls.
- `PLAN` lines 115 to 140 (row 9 is the batch).

## WEDNESDAY'S RULINGS ON D 128th's QUESTION
1. **MODE P: YES, with ONE amendment (a positive control).** The query runs in secuura-postgres on database `secuura` directly, as the container's own POSTGRES_USER expanded inside the container and never printed (that IS my reading of "the container's local user"), local socket, psql -w, PGPASSWORD unset, PGPASSFILE=/dev/null, BEGIN READ ONLY ... ROLLBACK, ON_ERROR_STOP; a refused connection or a prompt = STOP. NULL simulated counts as not simulated: yes. **The amendment:** D 128th named the assumption that pgbouncer's `secuura` is postgres's `secuura` and left it unread (a config read is a STOP, rightly). A zero from the wrong database would read as "nothing in flight", so the zero needs a control. Inside the SAME read-only transaction, after ruling 1's SELECT, add exactly one statement: `SELECT count(*) AS total_rows FROM anchor_store;`, printed as one line `IF_TOTAL <n>`. Verdict: `IF_TOTAL` 0 = STOP (the database is not the one anchoring writes; Wednesday's reading is that the live table holds rows; see the stamp), a missing table = STOP (as now). Print no row content, only the counts. One more control in your Mac set: a stub run whose total is 0 gives the STOP verdict, and one whose total is non-zero with no in-flight rows gives 0.
2. **SVC_PINS, the StartedAt pre-read, the rollback compare that expects the named change, R1g, the engine, the (at) rule: YES** as D 128th declared them (its DECLARED 2 to 6).
3. **Re-key: YES**, by counted edits: the seat name, REC and SP paths, the tool names `_d128` to `_d129`, the host-key file re-pinned into your SP (the pin must equal SHA256:sOfwW4/Ea6eTH0htaK+tOPWUd78pm2F1UQaF7a9Xp/E, else STOP), plus the amendment above in inflight (and nothing else in it). Every other byte as REC128's. Each diff against REC128's file kept whole with its sha256.
4. Its faults (the two `cd` commands, the superseded files moved): received; no action.

## STEP 1: READS (the in-flight query as amended, no other write)
- R1 of anchoring: running = `pre-20261208d17` = 0f2b322518fe with StartedAt 2026-11-16T23:55:34.67427735Z (moved or changed = STOP before anything, PLAN line 122); `latest` = 3592328f2d2aab47b4e7cf46219efa67521725c2c70d7fe6ac44ece55ee7e889; health, restarts, FATAL/WRONGPASS/NOAUTH counts.
- KS-535 BEFORE by the kit's arm: 18 names, set sha16 1099aeb269ac62f0, REDIS_URL 3a41b51dd4ec1615, the three chain pins. Unequal = STOP.
- Env file stat (want 2026-11-20 00:18:39Z, size 12,444). The eighteen (18 of 18). FP0 re-read (D 128th's was 667f350c41d493b3 over 35; a different value is reported, and yours is used). Sweep baseline.
- The in-flight read, mode P as amended, ONLY AFTER the yes (it is the first step of STEP 3, as D 128th's NEXT 1). STEP 1 reads it by name and host only.

## STEP 2: QUESTION
`[Secuura/Blockchain-D -> Wednesday] QUESTION: batch 9 swap kit re-keyed, anchoring? (Seat D 129th)`. Short: the new kit sha256s (seven, as REC128's seven); each diff against REC128's whole with sha256; the amendment's diff whole; the Mac controls (REC128's set re-run plus the two new ones), counts and fails; the STEP 1 results. WAIT for the written yes.

## STEP 3: ONLY ON THAT YES, D 128th's NEXT in order with your names
1. run_IF P (the STEP 1 in-flight read): IF_TOTAL 0 = STOP; a non-simulated in-flight row = WAIT (every 60 s, at most 10 minutes), then STOP and ask.
2. swapdrv anchoring ONCE, under pane 70: gate (load1 under 2, every 10 s, at most 180 s), pre-read, OTHERS = FP0, the in-flight read, swap_one, healthwin 120 s (own /health on 4005; running, healthy, restarts 0, image = the new id; FATAL, WRONGPASS, NOAUTH 0; Integration ready with network preview at least 1), KS-535 AFTER (the one named change REDIS_URL 3a41b51dd4ec1615 to 0e2aea4d17c21f84, nothing else), the sweep, OTHERS after. A failure = the automatic rollback of anchoring only and the RBK read, then STOP. A fingerprint move with anchoring green: STOP, no rollback.
3. watch15, then run_IF P once more (a non-simulated row stuck in 'submitting' is reported, no action).

## ONE STATUS MAIL
`[Secuura/Blockchain-D -> Wednesday] STATUS: demo-pk batch 9 swap (Seat D 129th)`. Swap time (UTC and AEDT), health, the log counts, the Integration ready count, KS-535 BEFORE and AFTER verdict lines, the sweep, any rollback; the three in-flight results with IF_TOTAL; the watch; every STOP met; files with full sha256; the pane at each step. What a user can now see (Singpass accepted as an actor source, KS-2396): from REC127 unless you read the code.

## STOPS
PLAN section 4's standing STOPs; anything not in this brief; any build or pull; any tag change other than the automatic rollback; a swap without the yes; any container other than anchoring; an infra container's StartedAt moved; any SQL other than ruling 1's SELECT and the one control count, or either outside BEGIN READ ONLY ... ROLLBACK; migrations or tenant-provisioning; `docker rmi`, prune; demo-service or demo-overlay; Kintsugi or any other host; a .env, compose or pgbouncer config read or write (names and sha16s from containers only; stat of the env file only); a write in REC128, REC127 or the CLONE; git push, PR, ticket or board write; opening a 4_Credentials or 3_Access_Keys file; any secret value printed (the database URL and user included); any call carrying a credential; any request that writes; an authorization error.
**Messages to people:** none; telling Stuart's team is Kam's.

## CONTEXT LINE
Start only under 50. The swap does not start at or past 70; a swap in progress finishes its own health, KS-535 AFTER and sweep, or its rollback, first. At 70: HANDOVER, the STATUS with what is done and not, wrap, WAIT.

RULED BY KAM (as `decision_queue.sh show` prints them, read 2026-12-09):
- `secuura-demo-pk-full-round-plan-report-1208` = a. Delivered mark ends: "Later batches one at a time on Wednesday's licence."
- `secuura-demo-pk-nod-for-the-full-round-1208` = a: "I have the nod: run the round".
- `secuura-demo-pk-alpine-3-25-base-1208` = a: "Carry on with Alpine 3.25".

RULED BY KAM, NOT YET IN AN ARTEFACT
- none for this round: all three above are delivered.

PROVENANCE:
- MODE P, the kit, its seven sha256s, DECLARED | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-128th/mail/01_swap_q.txt | read 2026-12-09 (lines 1 to 114)
- The STOP and STEP 1 results | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-128th/mail/02_status.txt | read 2026-12-09 (whole)
- NEXT, rollback | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-128th/HANDOVER.md | read 2026-12-09 (lines 18 to 35)
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_seatD128_demo_pk_batch9_swap.md | read 2026-12-09 (whole, written by me)

COORDINATOR'S STAMP. Wednesday wrote this brief herself from D 128th's QUESTION (lines 1 to 114), STATUS (whole) and HANDOVER (lines 18 to 35). Unread by Wednesday: the appended diffs and the kit files themselves, the box, pgbouncer's config, REC128's evidence files. The IF_TOTAL control rests on Wednesday's reading that demo's anchor_store holds rows (an anchor row anchor_c3d42601 on demo is named in the grants register's 25 Nov row, from KS-772; reported, not read by me in the table): if IF_TOTAL is 0 on the right database, the STOP comes to me and I decide. Model: Opus, routing row C6.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 07:38
