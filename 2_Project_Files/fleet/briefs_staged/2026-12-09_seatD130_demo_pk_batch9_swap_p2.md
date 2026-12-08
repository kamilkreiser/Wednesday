# BRIEF: Seat D 130th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). demo-pk: BATCH 9 SWAP (anchoring, alone) on in-flight MODE P2, the fresh seat on D 129th's kit. Plan-first: a re-key plus ONE amendment (mode P2), a short QUESTION, then the swap on the yes.

This brief licenses: reads on demo-pk; the re-key of D 129th's kit into your REC and SP with the ONE amendment below; the read-only in-flight query in MODE P2 (inside BEGIN READ ONLY ... ROLLBACK), at STEP 3 immediately before swap_one and once after the watch; a short QUESTION; and, only on Wednesday's written yes naming the new kit sha256s, the swap of `anchoring` ALONE with its health window, KS-535 AFTER, the sweep, an automatic rollback of anchoring only, and the 15-minute watch. Nothing else; no build, no retag; batch 10 and later are not licensed.

**Kam's licence for the credential (the ONE call carrying one):** card `secuura-demo-pk-anchoring-inflight-read-needs-db-password-1209` = a, "Use the stored password, read only"; detail: "One seat runs the count inside the postgres container using that container's own stored password, in a read-only transaction; the value never leaves the container; then the swap as planned". It covers mode P2 below and nothing else: no other use of any credential.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-130th/` (yours, new). `REC129` = `H/2026-12-09_seatD-129th/` (the kit, its QUESTION, STATUS and HANDOVER), `REC128` = `H/2026-12-09_seatD-128th/`, `REC127` = `H/2026-12-09_seatD-127th/` (the build), `PLAN` = `H/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md` (all READ ONLY to you).

## ORDER
1. Read this brief whole. `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <id>` for `secuura-demo-pk-full-round-plan-report-1208`, `secuura-demo-pk-alpine-3-25-base-1208` and `secuura-demo-pk-anchoring-inflight-read-needs-db-password-1209`: any not `ruled` with choice='a' = STOP, mail, touch nothing.
2. Identity: no `## ` heading in `H/history.md` names Seat D 130th and no `seatD-130th` folder exists. Positive control: the Seat D 129th heading is present.
3. Pane context: START only under 50; state it in the first mail. Keep the read-in to the list below; yours is a re-key.
4. READ-IN. Re-key + amendment, controls, STEP 1 reads. STEP 2 QUESTION; WAIT. STEP 3 the swap only on the yes.
5. ONE STATUS. 6. `REC/HANDOVER.md`, a `H/history.md` entry at the top by a tool that refuses if the head moved. 7. Wrap. 8. WAIT.
Mail to Wednesday only, no at-sign. Your answer watcher matches ANSWER and your seat name, never your own topic words. Sender: REC129's sender copied, seat line edited to `Seat D 130th`, diff kept. Save this brief's bytes as `REC/mail/demo_read.licence` before any box contact.

## READ-IN, EACH WHOLE
- `REC129/HANDOVER.md`, `REC129/mail/02_status.txt`, `REC129/mail/01_answer.txt`, `REC129/evidence/IF1_step1.out`.
- `REC129/tools/`: inflight_d129.sh, run_IF_d129.sh, swapdrv_d129.sh, rekey_d129.py whole; the rest as their REC129 .diff files (proved by 34 controls, `REC129/out/kit_controls.txt`).
- `PLAN` lines 115 to 140 (row 9 is the batch).

## WEDNESDAY'S RULINGS ON D 129th's STATUS
1. **Route (a), MODE P2: YES, on Kam's card above.** Add a mode `P2` to inflight (modes N, Q and P stay byte for byte). P2 = P's host check (the URL's host must be secuura-pgbouncer, else exit 8, no query), then the SAME four SQL lines (BEGIN READ ONLY; ruling 1's SELECT; the IF_TOTAL count; ROLLBACK), the same parse and verdicts, in secuura-postgres on the database the URL names, with this one difference in the exec: `docker exec -i -e DBN="$DBN" -e PGPASSFILE=/dev/null secuura-postgres sh -c '<script>'`, where `<script>` (in single quotes, so nothing expands on the box shell or the Mac) is: if `POSTGRES_PASSWORD` is empty or unset, print `P2_UNSET` and exit 7; else `PGPASSWORD="$POSTGRES_PASSWORD" exec psql -w -X -q -U "$POSTGRES_USER" -d "$DBN" -tA -F "|" -v ON_ERROR_STOP=1`. Exit 7 / P2_UNSET = `INFLIGHT_VERDICT STOP P2 the container holds no POSTGRES_PASSWORD` (exit 9). Any psql rc other than 0 (an auth failure included) = STOP (exit 9), message masked as today. IF_TOTAL 0 = STOP as now.
2. **The value never leaves the container.** It is never printed, echoed, logged, put in an argument, a `-e` flag, a file, a Mac or box command line, or a mail. NO `docker inspect` of secuura-postgres's environment, no `docker exec ... env`/`printenv`, no `set -x` around the exec. Only the variable's NAME appears in your files.
3. **swapdrv: one counted edit**, the in-flight call's mode `P` to `P2` (its line 51 in REC129's), plus the re-key edits and the recomputed pins. run_IF unchanged but for the re-key and its pin.
4. **Mac controls, added to REC129's 34 (all re-run):** (C1) a static check that the only lines in inflight naming POSTGRES_PASSWORD or PGPASSWORD are the P2 script's (and P/Q's `unset PGPASSWORD`), and that no `-e PGPASSWORD` or `-e POSTGRES_PASSWORD` exists; (C2) a stub `docker` on PATH that records its full argv to a file: a P2 run's recorded argv holds the variable NAME only, and a grep for a planted fake value (set in the stub's container env, never in yours) over the argv file, the tool's stdout and stderr returns 0 lines, with a positive control that the same grep finds the value in the stub's own env file; (C3) stub with no POSTGRES_PASSWORD = the P2 STOP verdict; (C4) stub psql rc 2 = STOP; (C5) total 0 = STOP; (C6) total non-zero, no in-flight rows = ZERO, rc 0; (C7) a non-simulated in-flight row = NONZERO, rc 3. Counts and fails in the QUESTION.
5. **Re-key: YES** as D 129th did it (rekey_d129.py's form, engine pointed at REC129): seat name, REC and SP, `_d129` to `_d130`, output tags, the host-key file re-pinned into your SP (the pin must equal SHA256:sOfwW4/Ea6eTH0htaK+tOPWUd78pm2F1UQaF7a9Xp/E, else STOP), plus the amendment. Every other byte as REC129's. Each diff against REC129's file kept whole with its sha256.

## STEP 1: READS (no write; no in-flight query yet)
- R1 of anchoring: running = `pre-20261208d17` = 0f2b322518fe with StartedAt 2026-11-16T23:55:34.67427735Z (moved or changed = STOP before anything, PLAN line 122); `latest` = 3592328f2d2aab47b4e7cf46219efa67521725c2c70d7fe6ac44ece55ee7e889; health, restarts, FATAL/WRONGPASS/NOAUTH counts.
- KS-535 BEFORE by the kit's arm: 18 names, set sha16 1099aeb269ac62f0, REDIS_URL 3a41b51dd4ec1615, the three chain pins. Unequal = STOP.
- Env file stat (want 2026-11-20 00:18:39Z, size 12,444). The eighteen (18 of 18). FP0 re-read (D 129th's was 667f350c41d493b3 over 35; a different value is reported, and yours is used). Sweep baseline.
- The in-flight read: mode N (name and host) only in STEP 1. P2 runs first at STEP 3.

## STEP 2: QUESTION
`[Secuura/Blockchain-D -> Wednesday] QUESTION: batch 9 swap kit re-keyed with mode P2, anchoring? (Seat D 130th)`. Short: the new kit sha256s (the seven, as REC129's seven); each diff against REC129's whole with sha256; the inflight P2 diff and the swapdrv P-to-P2 line whole; the Mac controls (34 plus C1 to C7), counts and fails; the STEP 1 results. WAIT for the written yes.

## STEP 3: ONLY ON THAT YES, D 129th's NEXT in order with your names
1. run_IF P2: P2_UNSET, an auth failure or IF_TOTAL 0 = STOP; a non-simulated in-flight row = WAIT (every 60 s, at most 10 minutes), then STOP and ask.
2. swapdrv anchoring ONCE, under pane 70: gate (load1 under 2, every 10 s, at most 180 s), pre-read, OTHERS = FP0, the in-flight read (P2), swap_one, healthwin 120 s (own /health on 4005; running, healthy, restarts 0, image = the new id; FATAL, WRONGPASS, NOAUTH 0; Integration ready with network preview at least 1), KS-535 AFTER (the one named change REDIS_URL 3a41b51dd4ec1615 to 0e2aea4d17c21f84, nothing else), the sweep, OTHERS after. A failure = the automatic rollback of anchoring only and the RBK read, then STOP. A fingerprint move with anchoring green: STOP, no rollback.
3. watch15, then run_IF P2 once more (a non-simulated row stuck in 'submitting' is reported, no action).

## ONE STATUS MAIL
`[Secuura/Blockchain-D -> Wednesday] STATUS: demo-pk batch 9 swap (Seat D 130th)`. Swap time (UTC and AEDT), health, the log counts, the Integration ready count, KS-535 BEFORE and AFTER verdict lines, the sweep, any rollback; the in-flight results with IF_TOTAL; the watch; every STOP met; files with full sha256; the pane at each step. What a user can now see (Singpass accepted as an actor source, KS-2396): from REC127 unless you read the code. Note: anchoring was built at 3592328f2d2a WITHOUT the read-confirm verb (KS-2425, Stuart, today); that verb rides a later round, so say nothing about it as shipped.

## STOPS
PLAN section 4's standing STOPs; anything not in this brief; any build or pull; any tag change other than the automatic rollback; a swap without the yes; any container other than anchoring; an infra container's StartedAt moved; any SQL other than ruling 1's SELECT and the one control count, or either outside BEGIN READ ONLY ... ROLLBACK; migrations or tenant-provisioning; `docker rmi`, prune; demo-service or demo-overlay; Kintsugi or any other host; a .env, compose or pgbouncer config read or write (names and sha16s from containers only; stat of the env file only); a write in REC129, REC128, REC127 or the CLONE; git push, PR, ticket or board write; opening a 4_Credentials or 3_Access_Keys file (the SSH key path by name in run_IF, as today, excepted); any secret value printed (the database URL, user and password included); any credential use other than mode P2's, exactly as ruled; any request that writes; an authorization error.
**Messages to people:** none; telling Stuart's team is Kam's.

## CONTEXT LINE
Start only under 50. The swap does not start at or past 70; a swap in progress finishes its own health, KS-535 AFTER and sweep, or its rollback, first. At 70: HANDOVER, the STATUS with what is done and not, wrap, WAIT.

RULED BY KAM (as `decision_queue.sh show` prints them, read 2026-12-09):
- `secuura-demo-pk-anchoring-inflight-read-needs-db-password-1209` = a: "Use the stored password, read only". Delivered by this brief.
- `secuura-demo-pk-full-round-plan-report-1208` = a. Delivered mark ends: "Later batches one at a time on Wednesday's licence."
- `secuura-demo-pk-nod-for-the-full-round-1208` = a: "I have the nod: run the round".
- `secuura-demo-pk-alpine-3-25-base-1208` = a: "Carry on with Alpine 3.25".

RULED BY KAM, NOT YET IN AN ARTEFACT
- none for this round: the first lands in this brief, the other three are delivered.

PROVENANCE:
- The STOP, the three routes, STEP 1 results | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-129th/mail/02_status.txt | read 2026-12-09 (lines 1 to 40)
- The kit, rollback none due, values to expect | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-129th/HANDOVER.md | read 2026-12-09 (whole)
- The P exec line, the four SQL lines, the verdicts | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-129th/tools/inflight_d129.sh | read 2026-12-09 (whole)
- The run_IF pin and write-token guard | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-129th/tools/run_IF_d129.sh | read 2026-12-09 (whole)
- swapdrv's mode P call at line 51 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-129th/tools/swapdrv_d129.sh | read 2026-12-09 (a grep of in-flight lines)
- Kam's card a and its detail | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh | read 2026-12-09 (show of the card)
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_seatD129_demo_pk_batch9_swap.md | read 2026-12-09 (whole)

COORDINATOR'S STAMP. Wednesday wrote this brief herself from D 129th's STATUS (lines 1 to 40), HANDOVER (whole), inflight_d129.sh and run_IF_d129.sh (whole) and a grep of swapdrv_d129.sh. Unread by Wednesday: swapdrv whole, the other kit files, rekey_d129.py, the box, pgbouncer's and postgres's config. Whether POSTGRES_PASSWORD is set in secuura-postgres and is still the role's password is reported, not read (the card says so too); either failing is a STOP back to me. Model: Opus, routing row C6.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 07:58
