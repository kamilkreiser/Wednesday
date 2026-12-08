# DRAFTER REPORT: Seat D 109th brief (demo-pk batch 0), 2026-12-08

Brief: `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD109_demo_pk_batch0_reads_tags_source_dry.md`, 13,496 bytes (over the ~12 KB target: the 19-line PROVENANCE block is ~4.5 KB; I did not cut provenance to make the size), sha256 3ebc1b0181a9098e... SELF-CHECK 2026-12-08 16:39 from `date`. Not sent, not committed.

## What I read
- Card `secuura-demo-pk-full-round-plan-report-1208` by `decision_queue.sh show`: ruled, choice a, label "Start: the read-only step first". **ruled_ts on the card is 2026-12-08T15:56:28.102549+11:00, not the 15:46:23 in my task.** The brief carries the card's line verbatim.
- Nod card `secuura-demo-pk-nod-for-the-full-round-1208`: a, 14:16:02; no note. Whose nod is still not recorded.
- PLAN `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md`: 27,004 bytes, sha256 **f79b953f8a3c92f2e1bd3931a7e34ea412d8653e7df17fb95e2493429e496050** (matches f79b953f8a3c). Read whole.
- D 108th HANDOVER.md, same folder: 8,242 bytes, read whole. Also `mail/03_answer.txt` (2,429 bytes, Wednesday's ANSWER; item 4 makes the R6/R7 check a first step).
- D 108th brief (form), 11,146 bytes, whole. send_brief.sh (42,818 bytes): header and lines 165-204, 305-464, 560-639.
- Code: migrations 018 (9,724 B), 041 (4,175 B), 055 (13,044 B) whole; 001 (38,402 B) lines 94-115 plus grep; 002 (41,247 B) lines 550-571 plus grep; 039 by grep only. `documents.ts` (217,527 B, s-d104-pin) lines 1160-1294 and grep; `documentRepo.ts` (77,151 B) lines 165-190; `provenance.ts` (15,544 B) lines 305-334; gateway `auth.ts` by grep. REC104 HANDOVER by grep; rsync_d105.sh lines 40-71.
- Pin equality: every migration and code file I cited has a blob id equal to the pin 2ce4a5aaac96's (from `git ls-tree` in s-d108-pin with lazy fetch off; no network). Migrations read in the 2_Project_Files checkout (HEAD 0e6479d7b6c0, 10 Nov), whose blobs for 001/002/018/041/055 equal the pin's. Code read in `worktrees/s-d104-pin` (HEAD 4525dd2183c5 = k50); documents.ts, provenance.ts, converters.ts, auth.ts and jwt.ts blobs equal the pin's.

## R6 and R7 check
Positive control: the same grep found `CREATE TABLE IF NOT EXISTS documents` at 001:94 and `did_documents` at 001:246, so it does find known tables.
- **R6 SOUND.** `svc_api_keys` 002:553; `is_active` 002:564 (and 018:77); `expires_at` 002:565; `connector_id` 018:79 (ADD COLUMN). Meaning matches the code: security `converters.ts:180` maps connector_id to connectorId, and gateway `auth.ts:633` / auth `jwt.ts:289` build `connector:${connectorId || 'api-key'}`, so NULL or '' is "no own connector id". Caveat: it counts `svc_api_keys` only (018 says the legacy `api_keys` table was migrated by 019; not checked).
- **R7 WRONG as drafted, three faults:**
  1. `ap.document_id = d.id`: `action_provenance.document_id` is VARCHAR(255) (041:36) holding the external id (041:33 comment; 055:139 joins on `p.external_id`); `documents.id` is UUID (001:95). In Postgres varchar = uuid has no operator and errors (from memory of Postgres; not run). Even cast, it would match nothing. The code's id is `row.external_id || row.id` (documentRepo `fromDbRow`), hence `coalesce(d.external_id, d.id::text)`.
  2. "No recorded owner" in KS-1695 is `owner_user_id` AND `issuer_user_id` both NULL (documents.ts:1268 comment; check at 1276 `!document.owner?.id`; owner.id = `owner_user_id || issuer_user_id || ''`). PLAN's R7 uses owner_user_id alone, so it would overcount.
  3. A creation record is `action IN ('create','create:connector')` (provenance.ts:326; 055:154). PLAN uses `create:connector` only, so it would undercount.
  Corrected R7 is in the brief. Columns: `owner_user_id` 001:107, `issuer_user_id` 001:106, `external_id` 001:96, `action` 041:39.
- **RLS:** documents, svc_api_keys and action_provenance are FORCE row security, fail-closed (039 list lines 88-92 by grep; 041:61-80; 055:113-116 says a non-bypass role sees zero rows). A non-superuser read counts 0 → the brief requires a bypass assertion and `docs > 0`.
- **Comparability:** the October figures (207 / 105 / 57 / 48) were measured under some definition I did not see. If it was owner_user_id-only, the corrected count is not like for like. Kam's number may move for that reason alone.

## Where the plan or HANDOVER is in tension with "batch 0 only"
- No build, pull, swap or compose up is in batch 0 in the PLAN (row 0 = reads, tags, source). Nothing to flag there.
- **Batch 0 needs new tools.** R2 needs a new runner; R3, R4 and R6/R7 have no tool ("a new read script for a runner's allow-list"); host-key, R1 runner, phase0 and rsync all need re-keying for demo. The D 108th brief banned tool copies; this brief licenses copies by counted edit, diff kept. That is my judgement, not the card's words.
- **The source send needs a demo rsync kit.** The PLAN puts the three kit changes "for the kit seat", but change 1 (re-key rsync for demo with an include list) is needed to send source in batch 0. The brief has the seat propose the include list in the DRY QUESTION. The include list for "the whole round" is not in the PLAN.
- **A clone with a working tree is needed.** `worktrees/s-d108-pin` is blobless with NO working tree (only `.git`). The brief tells the seat to make its own full clone `s-d109-pin` (a GitHub read). Wednesday told D 108th to leave s-d108-pin in place, maybe for reuse. Your call.
- **The real send writes the box's source tree** `/home/secuura/secuura/Dev/` with no `--delete`, before any batch that builds from it. Users see nothing unless a running service bind-mounts a changed path. I did not check compose for bind mounts; the brief asks the seat to answer it in the DRY QUESTION.
- **Order.** k50 ran Phase 0 AFTER rsync real (REC104 item 5). PLAN row 0 lists tags before source; the brief follows the PLAN.
- **HANDOVER line 11** says each of reads, tags and source "is a separate licensed step". The card's option a covers all three. The brief licenses reads and tags directly and gates only the real send on a written yes. If you want a stop between reads and tags, add it.
- **Stamp date:** `pre-<YYYYMMDD>d17` binds later batches to batch 0's UTC day. Later kit files must carry the literal stamp (k50 lesson, REC104 item 4).
- Identity control: **D 108th wrote NO history.md entry** ('seat d 108th' count 0). So the requested positive control on 108th would print nothing. The brief uses the 107th heading (line 28) plus the REC108 folder's existence.

## Sentences in the brief I am not sure of
1. "Postgres refuses the comparison" (cut to "compares VARCHAR ... with a UUID" in the final text). The type mismatch is read; the error is from my knowledge, not run.
2. "R6 found sound": the columns and meaning check out; whether "active" should also need `revoked`/status columns (018 mentions a `status` column from CORE_MIGRATIONS) I did not check.
3. "running containers are not 33 = STOP" and "33 tags": from the PLAN and REC107 as the plan cites; not re-read in REC107.
4. "D 106th's stop-at-4 guard tripped at 4.22": from the D 108th brief and plan; REC106 HANDOVER unread by me.
5. "`--checksum` reads every file on the box": rsync behaviour from my knowledge, which is why the load gate goes before the DRY.
6. "readP's shape, `docker exec` into postgres": from D 108th's HANDOVER; readP's code unread by me. Whether its session role bypasses RLS is unknown, so the brief demands an assertion.
7. The ServerAliveInterval=30 rule and load1 < 2: from my task (the coordinator) and the PLAN's load rule; not from a file for the 30.
8. The tag-tool name `phase0_d104.sh` is from `ls` of REC104/tools; its code is unread. Whether it tags from running container image ids as the brief requires is unverified.
