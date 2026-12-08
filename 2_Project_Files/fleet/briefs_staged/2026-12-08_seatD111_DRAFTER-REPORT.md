# DRAFTER REPORT: Seat D 111th brief (demo-pk basecheck + batch 1), drafted 2026-12-08

Draft: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD111_demo_pk_basecheck_batch1_DRAFT.md
Bytes: 14,998 (wc -c). sha256 (shasum -a 256): e519bc59817b2c26650bb21e1204d06f11c068f8df58e0253141e06901381a6f
No clock pattern (`[0-9]{1,2}:[0-9]{2}`) in the draft: grep count 0.

## What I read (bytes by wc -c)
- PLAN_demo_pk_full_round.md, 27,004, whole (sha256 f79b953f8a3c92f2...)
- 2026-12-08_seatD110_demo_pk_batch0_B05_B06.md, 14,790, whole
- REC110 HANDOVER.md 3,461, DECLARED.md 3,784, whole
- REC109 HANDOVER.md 5,394, whole
- /private/tmp/wed_newmail/batch_20261208T073816Z.txt 5,600; batch_20261208T071017Z.txt 25,596; batch_20261208T071657Z.txt 10,873; whole
- REC109 evidence: R4.out 344 whole; R3.out 8,799 whole (as cat prints it); R5.out 95,577 head 3,000 bytes and summary rows only; R4.runner.txt; tools/demo_readR4_d109.sh whole
- REC104 tools: batch_build_d104.sh 13,673 whole (sha256 c9d50919...); basecheck_d104b.sh 8,889 whole (sha256 5ccbab09...); buildlaunch_d104.sh 7,607 body without lineage lines, lines 43 to 49 by grep; nodebase_d104.sh 1,063 whole
- REC110 tools/demo_gate_d110.sh 833 whole (sha256 a85e48d7...)
- CLONE (read only): docker-compose.yml lines 181 to 215; services/originate/Dockerfile and deployment/azure/migrate/Dockerfile by grep (FROM, ARG, apk); HEAD = PIN; sha256 of run-migrations.sh 725040ac527b97f6... and originate Dockerfile 587608b1da6e70be...
- decision_queue.sh show for the three cards (read only); history.md by grep ('seat d 111th' 0; 110th heading line 1; no seatD-111th folder)

## Facts not verified at source
- dev-migrations: running (exited) image bb531f7339b0, :latest f5f80bfd71af: D 109th's STATUS mail only.
- R2 (003_platform_tenancy.sql applied, 1 row): D 109th's HANDOVER and mail; R2.out not read.
- R1 figures (free 131,938 MiB, available 1,906 MiB): D 109th's mail.
- Demo is ARM64: PLAN line 108's statement, not read on the box (R4's format would have printed Architecture, but the images were absent).
- Whether demo has `docker buildx imagetools`; whether BuildKit on demo re-resolves the tag at build time. The draft makes the build log's resolved digest the check either way.
- Whose nod (Stuart's or Peter's): still not on the record (nod card, no note).

## Departures from D 110th's form, and why
- Four STEPs and TWO QUESTIONs (basecheck, then plan-first) before any write, as asked; D 110th had one QUESTION.
- No CLONE CHECK section: the source is on the box already; the clone is used only to hash the two build-input files against the box's (folded into STEP 1).
- "RULED BY KAM, NOT YET IN AN ARTEFACT" holds "none": both ruled cards already carry a delivered mark per show (plan card delivered_ts 2026-12-08, artefact naming batch 0 done). The heading is kept for the send gate.
- The open card secuura-demo-pk-ks1695-counts-before-originate-1208 is listed under RULED BY KAM as "Open, not ruled", gating batch 11 only.
- COORDINATOR'S STAMP and SELF-CHECK are placeholders. No clock typed anywhere, per the instruction (D 110th's brief carried clocks).

## What batch 1 builds and swaps
- Builds ONE image: compose service `migrations` (PLAN line 127: "migrations (built, not run) ... about 2 to 3 GB ... nothing").
- Swaps nothing. The migrations container stays exited on its old image, is not run; no running container is recreated. Users see nothing; demo is slow during the build (PLAN line 154).

## Findings for Wednesday (in the draft's Q2 for a ruling)
1. PLAN section 3 (line 102) and line 92 tie the migrations image to `deployment/azure/migrate`'s Dockerfile. In the compose file at the pin, service `migrations` builds from `services/originate/Dockerfile` (line 186). So batch 1 builds originate's Dockerfile (three node:24-alpine stages, postgresql18-client, KS-2400) and pulls node:24-alpine; the plan's 2 to 3 GB estimate fits that. The plan's reason stands (KS-2400 changed that Dockerfile too), but its file reference is wrong for compose.
2. `dev-migrations:latest` (f5f80bfd71af, reported) is not the exited container's image. A build moves `latest`; f5f80bfd71af is then untagged (not deleted). Rollback is unaffected (pre-20261208d17 = bb531f7339b0). Wednesday may want a keep-tag ruled; I did not invent one.
3. The kit has no memory watchdog; PLAN line 117 requires a kill under 500 MiB. The draft makes it an edit shown in Q2.
4. The post-build base row runs short-lived containers (`docker run --rm --network none`); it is licensed only if Q2's yes names it.

## Needs Kam?
- Nothing in batch 1 changes what users see, so no card for the swap is needed (there is none).
- One item may need Kam before the first build: PLAN line 35 and 162, Stuart's team should know the build windows (demo slow). That is a message to people, Kam's. Wednesday's call whether a card or panel line goes out before STEP 3.
- Whose nod remains unrecorded (PLAN condition a); not a blocker by the ruled cards, but still open on the record.
