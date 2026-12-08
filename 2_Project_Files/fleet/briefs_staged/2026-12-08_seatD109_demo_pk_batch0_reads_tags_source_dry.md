# BRIEF: Seat D 109th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). demo-pk BATCH 0 ONLY: reads R1 to R8, Phase 0 tags, source DRY then real.

This brief licenses batch 0 and nothing past it: no build, pull, swap, compose up, migration run or recreate on demo-pk. Every later batch is licensed only by Wednesday's written answer to a later mail. The real source send waits for her written yes to your DRY QUESTION.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-109th/` (yours, new). `REC108` = `H/2026-12-08_seatD-108th/`; `REC99` to `REC107` as in the plan's abbreviations line. `PLAN` = `REC108/PLAN_demo_pk_full_round.md` (27,004 bytes; sha256 must begin f79b953f8a3c: check it).

## ORDER
1. Read this brief whole. Run `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-demo-pk-full-round-plan-report-1208`: not `ruled` with choice='a' = STOP, mail, touch nothing.
2. Identity in `H/history.md`: `/usr/bin/grep -a -i -c 'seat d 109th'` = 0; `/usr/bin/grep -a -n -i -E '^## .*seat d 109th'` = 0; no `seatD-109th` folder in H. Positive control: the heading form for `seat d 107th` prints one line (line 28 when drafted). D 108th wrote NO history entry (count 0), so it cannot be the control; `REC108` existing is the second control. A 109th hit = STOP and mail. A pane model unlike the header: say so first.
3. READ-IN (below), each whole.
4. Batch 0 steps B0.1 to B0.6 in order. After B0.2, ONE first mail: `[Secuura/Blockchain-D -> Wednesday] QUESTION: batch 0 seat boot, demo-pk (Seat D 109th)`. Body line 1 exactly `Seat D 109th`. The pane statusline figure; launcher warnings VERBATIM; R1's figures; your R6 and R7 SQL as you will run them, each table and column with its defining file and line. Then go on to B0.3; it does not wait for an answer.
5. ONE STATUS mail (end). 6. `REC/HANDOVER.md`. 7. WAIT.
Mail to Wednesday only, no at-sign. Sender: a copy of `REC108/tools/send_d108.py` by counted edits to `Seat D 109th`, diff kept.

## READ-IN, EACH WHOLE
- PLAN, all of it; batch 0 is its section 4 table row 0, its conditions are section 6, its reads section 8.
- `REC108/HANDOVER.md` (FINAL, written for you): the R1 to R8 tools, paths and re-key lines are THERE; this brief does not copy them.
- `REC107/HANDOVER.md` and `REC107/DECLARED.md` (the host-key tool, the runner, the slow-runner load rule).
- `REC104/HANDOVER.md` items 4 and 5; `REC104/tools/phase0_d104.sh` (the tag tool); `REC105/tools/rsync_d105.sh` (line 63 fixed; `-rlpt --checksum --itemize-changes`, no `--delete`).

## BATCH 0, IN ORDER (the PLAN's row 0: "R1 to R8 read-only; Phase 0 tags (33); source sent DRY then real")
Every ssh, scp and rsync `-e` you run carries `-o ServerAliveInterval=30`; tools you copy get it by counted edit. Host key first each session: `REC107/tools/demo_hostkey_d107.sh` re-keyed (REC108 HANDOVER section 0); a mismatch exits 8 = STOP.
**Load gate (demo-pk has 2 cores; D 106th's stop-at-4 guard tripped at 4.22 part way):** before every step that is not an R read, read load1; start only when it is under 2, checked every 10 s, at most 180 s; a lapse = STOP, never "proceed anyway".

- **B0.1 R1, day-of state** (disk, memory, load, containers, tags, REVISION rollback lines). Tool as REC108 HANDOVER R1. STOP if: running containers are not 33; any running image id differs from REC107's L2 part (2); free under 12,000 MiB; available memory under 500 MiB.
- **B0.2 R6 and R7: check the SQL BEFORE either runs** (Wednesday's item 4 to D 108th). The drafter's check at the pin finds PLAN's R7 WRONG three ways: (i) `ap.document_id = d.id` compares VARCHAR(255) holding the external id (041 line 36) with a UUID (001 line 95); (ii) KS-1695's "no recorded owner" is `owner_user_id` AND `issuer_user_id` both NULL (`documents.ts` line 1268; `documentRepo.ts` owner.id), not `owner_user_id` alone; (iii) a creation record is `create` OR `create:connector` (`provenance.ts` line 326). Re-read those lines yourself at the pin, then use or correct:
  R7: `SELECT count(*) AS docs, count(*) FILTER (WHERE d.owner_user_id IS NULL AND d.issuer_user_id IS NULL) AS no_owner, count(*) FILTER (WHERE d.owner_user_id IS NULL AND d.issuer_user_id IS NULL AND EXISTS (SELECT 1 FROM action_provenance ap WHERE ap.document_id = coalesce(d.external_id, d.id::text) AND ap.action IN ('create','create:connector'))) AS no_owner_with_creation_record FROM documents d;`
  R6 (PLAN's draft, found sound: `svc_api_keys` 002 line 553, `is_active` 564, `expires_at` 565, `connector_id` 018 line 79; a key with no connector id acts as the shared `connector:api-key`, gateway `auth.ts` line 633): `SELECT count(*) AS active_keys, count(*) FILTER (WHERE connector_id IS NULL OR connector_id = '') AS no_own_connector FROM svc_api_keys WHERE is_active IS TRUE AND (expires_at IS NULL OR expires_at > now());`
  Both tables sit under fail-closed row security (migration 039): a role that does not bypass it counts 0. In the guarded shape, assert before the SELECTs that the session role is a superuser or bypasses row security, and keep `docs` > 0 as the control (207 in October). A 0 with no control = not a result.
- **B0.3 R2 to R8** as REC108 HANDOVER lists them, each through a runner whose case line names that one script by ABSOLUTE path, pinned by its sha256. R2, R6, R7: SELECT only, session forced read-only and asserted first (readP's shape, `docker exec` into postgres, not pgbouncer). R3, R4, R8: inspect only (REVISION cut at 400; `docker image inspect`, NO pull; env NAMES only, never a value). New scripts are copies by counted edit, diff kept, listed in `REC/DECLARED.md`. STOP: an R exits non-zero; any write; an authorization error.
- **B0.4 Phase 0 tags.** `REC104/tools/phase0_d104.sh` re-keyed for demo, stamp `pre-<YYYYMMDD>d17` (box UTC date at the run), on all 33 running images, each from its container's RUNNING image id (PLAN section 4, "Rollback stamp"). Before: load gate; a `docker image ls` count of the stamp = 0. After: count = 33 and each tag's id equals its container's running id. STOP: a stamp that already exists; a count not 33; any id unequal. No `docker rmi`, no prune, no untag.
- **B0.5 Source DRY.** Your own clone `worktrees/s-d109-pin` (full, not blobless), HEAD = `2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3`, tree clean, `git ls-remote` of develop read and stated (a moved tip is reported, not followed). D 108th's `s-d108-pin` has no working tree; leave it untouched. Rsync is `REC105/tools/rsync_d105.sh` re-keyed for demo (host, key path, known_hosts, the include list you propose for the whole round, the BASE lines from R3), DRY only. Before: load gate (`--checksum` reads every file on the box). The itemised output goes WHOLE to a file. STOP: any deletion line; any path outside `/home/secuura/secuura/Dev/`; any `demo-service` or `.env` path; rc not 0.
  **MOUNT CHECK (Wednesday's addition; Kam's option a rests on "Nothing users see changes"):** before the DRY QUESTION, list every RUNNING container's mounts on the box (`docker inspect --format` on Mounts: Source, Destination, Type; inspect only) and compare the bind-mount sources with the paths the DRY would send. ANY running container that bind-mounts a path the real send would change = STOP: say which in the QUESTION and do not ask for the real send. Read `docker-compose.yml` at the pin too, but the running containers decide.
  Then ONE mail: `[Secuura/Blockchain-D -> Wednesday] QUESTION: demo-pk batch 0 source DRY (Seat D 109th)`: the clone HEAD, the exact rsync command, the include list, the file path, line count and sha256 of the DRY output, the count of `<f` sends, and the comparison with `git diff --name-only <R3 base> <pin>`. WAIT for Wednesday's written yes; re-check the inbox every ~3 minutes; no yes = no real send.
- **B0.6 Source real**, only on that yes, same command with `real`, same load gate and STOPs; the real sends must equal the DRY sends (comm 0/0/N). Nothing is built and nothing restarted after it.

## ONE STATUS MAIL (the end of batch 0)
`[Secuura/Blockchain-D -> Wednesday] STATUS: demo-pk batch 0 done (Seat D 109th)`. Body line 1 `Seat D 109th`. R1 to R8 results, each with its file and sha256 (R6 and R7 as numbers; the SQL as run); the stamp, its 33 tags and their ids; the DRY result and the real result; every STOP met; load1 at each gate. Then WAIT for the next licence.

## STOPS
Anything not in B0.1 to B0.6; a build, pull, swap, compose up, recreate, restart, migration run, `docker rmi` or prune; demo-service or demo-overlay; Kintsugi or any other host; git push, PR, ticket or board write; production; opening a 4_Credentials or 3_Access_Keys file; an authorization error.
**Messages to people:** this brief says nothing to Stuart or Peter and you send nothing to anyone but Wednesday. Whose nod it is (Stuart's or Peter's) is not on the record; any message to a person is Kam's.

## CONTEXT LINE (your pane by `TMUX_PANE`)
At 70: start no new step (no real send past 70, even with a yes in hand), write `REC/HANDOVER.md`, send the ONE STATUS with what is done and what is not, WAIT.

RULED BY KAM, NOT YET IN AN ARTEFACT:
- Card `secuura-demo-pk-full-round-plan-report-1208`, ruling line verbatim: "ruling:  choice='a'  ruled_ts=2026-12-08T15:56:28.102549+11:00". Label: "Start: the read-only step first". Detail: "A deploy seat runs the eight read-only reads on demo, tags every running service for rollback and sends the source. Nothing users see changes. I bring you the two counts before the document service batch. Later batches follow one at a time on my licence." It lands in this brief.
- Card `secuura-demo-pk-nod-for-the-full-round-1208`, ruling line verbatim: "ruling:  choice='a'  ruled_ts=2026-12-08T14:16:02.102706+11:00". No note: whose nod is not recorded.

The drafter read today each PROVENANCE file: PLAN, REC108 HANDOVER, 03_answer, 018, 041, 055 whole; the code files, 001, 002, 039 and rsync_d105 at the lines named; REC104 HANDOVER by grep (items 4, 5, 8, 9). Unread by the drafter: D 106th's own HANDOVER (the 4.22 stop is as the D 108th brief cites it; the coordinator reported a guard at 4); REC107's tools and HANDOVER; `phase0_d104.sh`'s code; the compose file (whether a running service bind-mounts a source path the real send would change: read `docker-compose.yml` in your clone at the pin, Mac-side, and answer it in the DRY QUESTION).

PROVENANCE:
- Plan card a, label, detail, ruled_ts 15:56:28 | /private/tmp/claude-501/s/478026292838/scratchpad/card_demopk_1208.txt | read 2026-12-08
- Nod card a, no note | /private/tmp/claude-501/s/478026292838/scratchpad/card_demopk_nod_1208.txt | read 2026-12-08
- Batch 0 row, tag stamp, stops, R6 and R7 drafts, sha256 f79b953f8a3c | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-108th/PLAN_demo_pk_full_round.md | read 2026-12-08
- R1 to R8 tools and re-key lines, clone left in place | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-108th/HANDOVER.md | read 2026-12-08
- Wednesday's item 4, R6 and R7 checked first | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-108th/mail/03_answer.txt | read 2026-12-08
- documents.id UUID, owner_user_id, issuer_user_id, external_id | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/migrations/001_initial-schema.sql | read 2026-12-08
- svc_api_keys is_active, expires_at | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/migrations/002_verification-tiers.sql | read 2026-12-08
- svc_api_keys connector_id | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/migrations/018_svc_api_keys_reconcile.sql | read 2026-12-08
- action_provenance document_id VARCHAR, action, fail-closed policy | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/migrations/041_action_provenance.sql | read 2026-12-08
- documents and action_provenance FORCE row security, a non-bypass role sees 0 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/migrations/055_ks1557_backfill_connector_create_for_versioned_documents.sql | read 2026-12-08
- svc_api_keys and documents in the fail-closed list (lines 88 to 92, by grep only) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/migrations/039_rls_fail_closed.sql | read 2026-12-08
- KS-1695 ownerless rule at line 1268 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d104-pin/Blockchain/Dev/services/originate/src/routes/documents.ts | read 2026-12-08
- owner.id and document id mapping | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d104-pin/Blockchain/Dev/services/originate/src/repositories/documentRepo.ts | read 2026-12-08
- connector:api-key for a key with no connector id, line 633 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d104-pin/Blockchain/Dev/services/api-gateway/src/middleware/auth.ts | read 2026-12-08
- create or create:connector at line 326 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d104-pin/Blockchain/Dev/services/originate/src/services/provenance.ts | read 2026-12-08
- Phase 0 after rsync in k50, tag tool name | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-104th/HANDOVER.md | read 2026-12-08
- rsync flags, no delete, line 63 fixed | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-105th/tools/rsync_d105.sh | read 2026-12-08
- No 109th or 108th hit, the 107th heading at line 28 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-08
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD108_demo_pk_full_round_PLAN_only.md | read 2026-12-08

COORDINATOR'S STAMP. Wednesday read this brief whole and, in the stamp action today: the plan card by show (a, ruled 15:56:28, label and detail as quoted above) and the nod card by show (a, no note); the drafter's summary of its report (R7 wrong three ways, R6 sound, batch 0 needs copied tools and a full clone, the real send writes demo's source tree). Wednesday's reading: option a's 'sends the source' covers the DRY and the real send, under its own premise that nothing users see changes, hence the MOUNT CHECK stop added to B0.5. Unread by Wednesday: the PLAN on this read (read whole by the 14:57 seat, sha256 beginning f79b953f8a3c), REC108 HANDOVER, the migrations and code lines cited, the corrected R7 (the seat re-reads them at the pin and sends its SQL in its first QUESTION; Wednesday checks it before the counts go to Kam). Model: Opus, routing row C6 (deploy lane on a shared box).

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 16:40
