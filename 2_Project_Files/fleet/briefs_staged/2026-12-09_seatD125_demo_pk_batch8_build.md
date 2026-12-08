# BRIEF: Seat D 125th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). demo-pk: BATCH 8 BUILD (vc-issuer, kyc), built, NOT swapped. Plan-first.

This brief licenses: reads on demo-pk; the batch 8 BUILD plan-first QUESTION and, only on Wednesday's written yes naming the kit sha256s, ONE launch building `vc-issuer` and `kyc`, one line each, tag `d17b8`, no re-run, no tag of any kind; the post-build reads with a base row. NO swap: the swap goes to the next seat on a new brief (the batch 2 to 7 split). The plan's batch table, line 134: `| 8 | vc-issuer, kyc | moderate; kyc's KS-1882 caller checks | about 1.5 GB | KYC pages refuse a caller who is not the subject |`.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-125th/` (yours, new). `REC124` = `H/2026-12-09_seatD-124th/`, `REC122` = `H/2026-12-09_seatD-122nd/`, `REC120` = `H/2026-12-09_seatD-120th/`, `PLAN` = `H/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md` (all READ ONLY to you). `CLONE` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin` (read only). `PIN` = `2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3`.

## ORDER
1. Read this brief whole. `decision_queue.sh show` (`bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <id>`) for `secuura-demo-pk-full-round-plan-report-1208` and `secuura-demo-pk-alpine-3-25-base-1208`: either not `ruled` with choice='a' = STOP, mail, touch nothing.
2. Identity: no `## ` heading in `H/history.md` names Seat D 125th and no `seatD-125th` folder exists (a forward reference on another seat's Open/next line is not a claim; say so if you meet one). Positive control: the heading for Seat D 124th is present.
3. Pane context: START only under 50; state it in the first mail.
4. READ-IN. Tool copies (a NEW SP and known_hosts). STEP 1 reads. STEP 2 build QUESTION; WAIT. STEP 3 build only on the yes. STEP 4 post-build reads.
5. ONE STATUS. 6. `REC/HANDOVER.md` (with a swap proposal for the next seat in REC124's kit shape, carrying the REDIS_URL and KS-535 reads below), a `H/history.md` entry at the top by a tool that refuses if the head moved. 7. Wrap. 8. WAIT.
Mail to Wednesday only, no at-sign. Your answer watcher matches ANSWER and your seat name, never your own topic words. Sender: REC124's sender copied (REC122's if REC124 has none), seat line edited to `Seat D 125th`, diff kept. Before any box contact, save this brief's bytes as `REC/mail/demo_read.licence`.

## READ-IN, EACH WHOLE
- `REC122/HANDOVER.md` and `REC122/tools/` (batch_build_d122.sh, buildlaunch_d122.sh, b7_d122.sh, basecheck_d122.sh, demo_read_d122.sh, r1check_d122.py, the runners and the watch): the build kit you copy. It is one-service; batch 8 is two. Where a check must cover two services, take the shape from `REC120/tools/` (REC120 built three), and say in the QUESTION which lines came from which.
- `REC124/HANDOVER.md` (batch 7 swap re-run, GREEN; its kit is the form the next swap seat copies) and `H/2026-12-09_seatD-123rd/HANDOVER.md` (why the first batch 7 swap rolled back).
- `PLAN` section 4 lines 104 to 122, the batch 8 row (line 134), section 5's batch 8 line (155), section 6.
- **REDIS_URL (read this before anything else on the box).** Seat D 77th rotated demo's Redis password on 2026-11-20 and recreated only kyc, m365-integration, wallet-connector, originate, auth and api-gateway (its `H/history.md` entry). Containers started before that and not recreated since still hold the OLD REDIS_URL, and ANY recreate gives them the current value from the box's .env: that is what failed D 123rd's KS-535 AFTER check on security. vc-issuer was deployed with d16 on 2026-11-19. Read, by NAME and sha16 only (never a value): whether `vc-issuer` and `kyc` hold REDIS_URL at all; each one's StartedAt; each one's running REDIS_URL sha16 against the value compose resolves today (D 124th read kyc, security, api-gateway and transfer at 0e2aea4d17c21f84). Expect vc-issuer to change on recreate if it holds REDIS_URL and started before 2026-11-20. The swap check you propose must EXPECT that change for that one name, and must not be a whole-env equality check that would fail a healthy swap.
- KS-535: read, at PIN in CLONE and on the box by NAME only, which secret or key names `vc-issuer` and `kyc` hold (env names in demo's compose, and what each source reads at start), and whether any is a wallet mnemonic, Blockfrost key or Cardano key, or a key Kintsugi also holds. The PLAN gives batch 8 no KS-535 step; if you find one of those names, that is a STOP and a mail.

## STEP 1: READS (no write)
R1 (load, memory, disk, container states). For each of `vc-issuer` and `kyc` (read the real container names; if they differ, name them): state, health, restarts, running image id, `latest`, `pre-20261208d17` (must equal the running image; unequal or absent = STOP), healthcheck. Batches 2 to 7 still running their new images (transfer 06feaeca2729, guardian ac403cc4ed9a, m365-integration 0c3cfb56ba95, prism b3afce6b0cf4, queue 8a0df06c35c1, tokenisation ea6a37af6140, wallet-connector 6fdb255dd7bf, staking e8b9206f0780, analytics 5774ab479896, referral c941bc0a630e, governance 93457cb4c251, billing e1c171697501, nft-certificate 2754083950a9, timestamping f78ae9fa4f50, mcp-server 109421753cc0, security 0a1816d88d1e), healthy, restarts 0: anything else = STOP and report. Box compose and both Dockerfiles against CLONE (sha256); every FROM line. CLONE: HEAD = PIN, porcelain empty. PLAN line 73 says vc-issuer has 10 own-tree files and 4 commits from d16; line 83 says kyc has 7 files and 1 commit from d15 (KS-1882). Name each service's own changed files at PIN against its running build's source, from a git read in CLONE, with the commits and their ticket keys; a package.json change is named with its lines. For kyc, name which routes KS-1882's check now guards and what a refused caller receives (status code and body shape, from the source), so the visible change is stated from the code, not from the plan.

## STEP 2: BUILD QUESTION
`[Secuura/Blockchain-D -> Wednesday] QUESTION: batch 8 plan, build vc-issuer and kyc? (Seat D 125th)`. The kit by counted edits on REC122's: seat dir `.rebuild-seatD125`; the declared batch line for tag `d17b8` writes exactly `vc-issuer` then `kyc`, one line each, any other tag refused; the executor's pre-read checks, per service, latest = rollback = running = STEP 1's id; no tag line. Each diff whole with sha256; Mac controls as REC122 ran them. Gate figures: free at least 12,700 MiB; available over 500 MiB; load1 under 2 before each line. Base check after the build: every FROM line's resolved `node:24-alpine` digest = `c20202e30389495313c0525dea9595a486ff2b09dda6bdf40bf95706e2498a54`; if a Dockerfile uses another base, name it and its digest. The REDIS_URL and KS-535 reads from the READ-IN go in this QUESTION, with the swap check you propose for each service. WAIT for the written yes.

## STEP 3: THE BUILD, ONCE, ONLY ON THAT YES
One launch, two lines in the declared order, no re-run; a failed line stops the driver. Watch by reads only. Record each line's start and end (UTC and AEDT).

## STEP 4: AFTER THE BUILD (reads only)
Per service: new `latest`, unequal to its rollback; rollback tag unchanged; the container still on its old image; resolved base as above. Base row (`--rm --network none --pull never`): alpine difference REPORTED (Kam's ruling), node major not 24 or an unexpected base digest = STOP. Disk and `docker system df` after (batch 7 used 1,049 MiB for one service; PLAN estimate 1.5 GB); load until it settles (load1 above 4 for 10 minutes after = STOP). If a new image id equals the old one: say so (no swap needed for it, PLAN U3).

## STOPS
PLAN section 4's standing STOPs; anything not in this brief; any swap, up, recreate, start or run of a service container (a recreate changes REDIS_URL on a stale container: see the READ-IN); a second build; any tag change; `docker rmi` or prune; anchoring, migrations, tenant-provisioning, demo-service, demo-overlay; Kintsugi or any other host; a write in REC124, REC123, REC122, REC120 or CLONE; git push, PR, ticket or board write; opening a 4_Credentials or 3_Access_Keys file; a secret value printed (compose env lines included: names and sha16 only); an authorization error.
**Messages to people:** none; telling Stuart's team is Kam's.

## CONTEXT LINE
Start only under 50. No launch at or past 70. At 70: HANDOVER, the STATUS with what is done and not, wrap, WAIT. A build running at 70 is watched to its end by reads only.

RULED BY KAM (as `decision_queue.sh show` prints them, read 2026-12-09):
- `secuura-demo-pk-full-round-plan-report-1208` = a. Detail ends: "Later batches follow one at a time on my licence."
- `secuura-demo-pk-nod-for-the-full-round-1208` = a: "I have the nod: run the round".
- `secuura-demo-pk-alpine-3-25-base-1208` = a: "Carry on with Alpine 3.25".

RULED BY KAM, NOT YET IN AN ARTEFACT
- none: all three are delivered.

PROVENANCE:
- Batch 8 row (line 134); section 5 batch 8 line (155); vc-issuer and kyc rows (lines 73 and 83) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md | read 2026-12-09 (lines 125 to 150 and a grep for KS-1882, kyc and vc-issuer)
- Batch 7 built, swapped and watched GREEN; security 0a1816d88d1e; REDIS cross-check of kyc, security, api-gateway, transfer | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-09 (lines 1 to 36, the D 122nd to D 124th entries)
- Redis rotation of 2026-11-20 and the six services it recreated | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-09 (the Seat D 77th entry, line 2586)
- D 124th result and box state | Seat D 124th wrap 17:59Z, wednesday-agent inbox | read 2026-12-09 (whole)
- Build kit file list | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-122nd/tools | read 2026-12-09 (listing only)
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_seatD122_demo_pk_batch7_build.md | read 2026-12-09 (whole)

COORDINATOR'S STAMP. Wednesday wrote this brief herself from D 122nd's batch 7 build brief (whole), the history entries of D 122nd to D 124th and D 77th, D 124th's wrap mail (whole), and PLAN lines 125 to 150 with a grep of its kyc and vc-issuer lines. Unread by Wednesday: REC122's tools and HANDOVER (listing only), REC124's and REC123's HANDOVER, the box, both Dockerfiles and sources, their env names. Model: Opus, routing row C6.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 05:02
