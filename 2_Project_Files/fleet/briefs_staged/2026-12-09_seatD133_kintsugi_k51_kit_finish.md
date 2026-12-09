# BRIEF: Seat D 133rd, Secuura/Blockchain-D. KIT-FINISHING seat (`claude-opus-5-5`, routing row C6), KINTSUGI k51 at `8442581e69de45b1968aaf9a06cff3dfed122bd2`. Finish D 132nd's kit on the Mac, make ONE read-only host-base read on Kintsugi, re-run every control, then ONE STATUS and WAIT. You do NOT run the round: a fresh runner seat does, on my GO.

Nothing here is a GO. No box write of any kind (tag, rsync, upload, build, swap, REVISION, any file written on the box). The box is read only, through the read-only runners only (rorun_d104, rocfg_d104, plan_tools/rodb_d104), and only for the reads named under HOST BASES.

## WHY YOU, AND WHAT IS ALREADY DONE
Kam ruled the k51 round (section RULED BY KAM). D 132nd planned it, read the box read-only, built and Mac-proved the mechanical half of the kit, and handed over with the kit NOT complete. `REC132` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-132nd/`. `REC104` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-104th/` (the k50 kit; its local-build predictions are your form). `REC105` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-105th/`. `REC` = `.../5_Project_History/<machine date>_seatD-133rd/` (yours, new).
D 132nd's facts are that seat's claims; I have read its HANDOVER and the first 62 lines of its hand-edit list, not its evidence files.

## READ-IN, EACH WHOLE
1. `REC132/HANDOVER.md` (my hash: sha256 e9303ab23d20a945402be681974262064873e09bd30860807c7147c127dd0043, 10692 bytes; say yours), `REC132/STATE.md`, `REC132/DECLARED.md`.
2. `REC132/evidence/kit_handedits_k51.md` (sha16 1cf0c8af2a45d317 by my shasum) and `REC132/evidence/kitmap_k51.tsv`.
3. `REC132/kit_draft/MANIFEST.tsv` and `REC132/evidence/kitdraft_controls_k51.txt`.
4. `REC104/HANDOVER.md`.
5. Identity (`5_Project_History/history.md`): `/usr/bin/grep -a -n -i -E '^## .*seat d 132nd'` should print line 1 (your control); `/usr/bin/grep -a -i -c 'seat d 133rd'` = 0, no `seatD-133rd` folder. A non-zero is a STOP and a mail. Pane model field differs from the header: say so in your first mail.
6. Mail: `[Secuura/Blockchain-D -> Wednesday] <KIND> ... (Seat D 133rd)`, body line 1 exactly `Seat D 133rd`, to Wednesday only, no at-sign. Act only on Wednesday mails to Seat D 133rd; check body line 1 too. Your sender is your own copy of `REC132/tools/send_d132.py` in `REC`, counted edits, diff kept, DECLARED.

## RULED BY KAM, NOT YET IN AN ARTEFACT
In force: Kam answered card `secuura-kintsugi-k51-wider-set-1209` on the live board on 9 Dec 2026 at 13:07:52 local, verbatim: "Decision secuura-kintsugi-k51-wider-set-1209: a — Ship all four, extras included". Option a's detail, verbatim: "originate, gateway, transfer, anchoring rebuilt at develop with the extras listed; anchoring last and alone; auth stays". Store: `ruling:  choice='a'  ruled_ts=2026-12-09T13:08:25.068984+11:00`. Re-run `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-kintsugi-k51-wider-set-1209` and quote its ruling line.
Before it, and narrowed by it: `secuura-kintsugi-deploy-corrected-set-1209` = a ("Ship the two, auth stays", store 2026-12-09T10:00:41+11:00) and `secuura-kintsugi-deploy-pr2318-pr2323-1209` = a (store 2026-12-09T09:40:44+11:00).
SO: originate, api-gateway, transfer, anchoring at the pin; anchoring LAST and ALONE; auth NOT built, NOT synced, NOT recreated; migrations built, never run. The kit's REVISION draft cites all three cards.

## MY RULINGS ON D 132nd's D1-D7 (from kit_handedits_k51.md lines 16-38 and swap_driver_d104.sh lines 60-110, both read by me)
- **D1, order.** The k51 order is Kam's: anchoring last and alone. The round runs in TWO parts. Part 1 order file exactly `originate`, `api-gateway`, `transfer` (gateway before transfer: transfer's owner read goes through it). Part 2 order file exactly `anchoring`, run only on its own explicit GO line, after envcmp for anchoring reads clean. D 75th's "api-gateway must be LAST" line (swap_driver 79) was that round's rule: REPLACE it, do not relax it, with a check that the part's order file equals one of those two files byte for byte (sha16 each, in the kit). `swapset` 88/91 and drvctl o_gwmid follow the same two files; the k50 allow-list `{originate, tenant-provisioning}` becomes `{originate, api-gateway, transfer, anchoring}`. A control must refuse: anchoring in part 1, transfer before api-gateway, auth anywhere, a third part.
- **D2, H2 gate.** KEEP it, RE-AIM it. It guards the gateway swap with a read of the issuer-frontend; the k43 id is stale. Your read-only host read takes issuer-frontend's running image id, its `dev-issuer-frontend:latest` id and its state. The kit's want-value becomes the id you read (running = latest, running/healthy), written as a predicted value with your read beside it. Never drop the health condition. If running and latest differ, or it is not healthy now: STOP and mail, do not aim the gate at a sick container.
- **D3, compose sync.** EXPECT CFG16 to move; postrsync no longer treats a move as a STOP but requires a PREDICTED new CFG16, from a render you make the same way the box does: if you cannot render it without the box's `.env`, the runner's postrsync proves the move by a NAMES-ONLY compose diff (host base vs pin) that shows only the transfer `SECUURA_API_URL` line, plus any other line in the range that your host-base read shows the box lacks, each named in the kit. Anything else: STOP. The kit must contain no bare `docker compose up -d`: every recreate is `--no-deps --force-recreate <svc>` by name (a control greps the kit for it). Never print the compose hunk with context (TRAPS).
- **D4, served spec.** Sync it AT THE RSYNC (one rsync). Your prediction stands: the gateway keeps serving the old copy until its recreate, because rsync without `--inplace` replaces the file and the single-file bind mount keeps the old inode. The kit asserts the rsync line carries no `--inplace`, and the runner reads the in-container sha16 right after the rsync, before any swap: expected unchanged `0112927831815086`. If it changed: QUESTION, swaps wait.
- **D5, box dir.** Use a FRESH dir `/home/secuura/secuura/Dev/.rebuild-seatD132`, so no fixed-name file of k50 (`phase0.*`, `swaporder.txt`) is overwritten: k50's records are rollback evidence. One more mechanical map with per-file count assertions, as D 132nd's generator does. EXCEPTION: if a read-only runner or gate pins the `.rebuild-seatD104` path (check rorun_d104, rocfg_d104, rodb_d104 and the ctl plants), say so and use the old dir with every fixed-name file renamed to carry k51 and an upload step that refuses an existing target. Either way, say which and why in the STATUS.
- **D6, tenant-provisioning.** OUT. Drop o_tp and tpmf; `swaplaunch_d104s` 37-47 and `swap_one` 140 lose their tenant-provisioning arms. The ctl refusal plants that name it stay: they are refusal targets.
- **D7, migrations.** The gates stay as they are (`swap_driver` 68, `censuscmp2` 60, `verify_build` 81).
- **envcmp clearance.** Do NOT widen rorun_d104 or rocfg_d104. Build a NEW gate `roenv_d133.sh` the way rocfg_d102 was made: rocfg_d104 byte for byte with ONE declared change, a LINEAGE line carrying rocfg_d104's sha256, that neutralises exactly the envcmp form (`docker compose -p dev --profile phase2 config --format json` piped straight into envcmp's own hashing step on the box, never to stdout or a file). Controls: must-pass the exact envcmp form; must-refuse `config --format json` alone, to a file, piped to anything else, and every compose write form; envcmp's planted-value leak control re-run through the new gate (0 leaks). The runner runs envcmp for transfer AND anchoring before their swaps; DIFF or ONLY_RUNNING = QUESTION.

## WHAT YOU DO
1. The 65 S edits from `kit_handedits_k51.md`, under my rulings above. RUNNER in golic is `Seat D 134th` (the runner); licence lines `GO KINTSUGI (Seat D 134th): pin 8442581e69de45b1968aaf9a06cff3dfed122bd2` and the order sha16s. The previous licence text naming D 133rd as runner is superseded by this brief: say where it was edited.
2. Predictions from LOCAL builds at the pin on this Mac, as D 104th's fork K did (verify_build counts, shfp, contentfp). Docker Desktop is running on this Mac (`docker info` read by me: 29.7.2). Build the five images (originate, migrations, api-gateway, transfer, anchoring), one at a time, measure disk per image; nothing pushed anywhere; remove nothing you did not create.
3. HOST BASES: ONE read-only box session through the read-only runners: the host bases of api-gateway, transfer, `docs/openapi/secuura-api.yaml`, `docker-compose.yml` (git-free reads: sha16 and bytes per file, as D 132nd's BOX AT PLAN did), the issuer-frontend reads for D2, the REVISION head and round_stamp (expected `4525dd2183c5` and k50: anything else is a STOP), free MB. No value of any secret printed; names, sha16 and lengths only.
4. A kitpaths-style check over the finished kit (every `_d132`/`_d133` name resolves; the 30 dangling names D 132nd listed are gone), bash -n and py_compile over every file, every control re-run, the M-file round values in `kit_handedits_k51.md` lines 40-61 settled or marked for the runner's Phase 0 read.
5. ONE STATUS: the kit's MANIFEST sha16, the order files' sha16s, the predictions, the host-base figures beside D 132nd's, each control's line, what the runner must read at Phase 0, every residual. Then HANDOVER for the runner, and WAIT.

## CONTEXT LINES (the pane statusline, never a token counter)
A STATUS line at each step. At 70: stop, HANDOVER, one STATUS, WAIT. No build launch at 70+. Long outputs to `REC`.

## TRAPS (D 132nd's and D 105th's records)
- The compose diff's context lines print the committed default DB password (KS-2452 owns it): never print that hunk with context.
- rorun_d104 refuses cfgsha, nonfinal, trk2 (expected): use rocfg_d104 and plan_tools/rodb_d104.
- rsync_d104.sh:63 cut the rsync command: fix B (in REC105 tools) is the base.
- Key inbox watchers to the send's own stamp.
- Left on the box by design: `.rebuild-seatD104`, the `pre-20261208k50` tags and older: never pruned or retagged.

## STOPS
Every STOP above, plus: a gate or runner refusing (QUESTION with the refusal shown; never edit the gate to pass); REVISION or priors moved unexplained; any read printing a secret value; the issuer-frontend unhealthy or split; a local build failing (root cause, not a retry loop).

## NOT YOURS
Any box write; the round itself; demo-pk, demo, production (not touched or read); auth; migrations run; prune or volume; any ticket, PR, merge or message to a person; `az`. Never open a 4_Credentials or 3_Access_Keys file except the deploy key passed by path as D 132nd did. Print or decode no secret.

## AUTHORITY
Kam's card `secuura-kintsugi-k51-wider-set-1209` = a for the round's content; this brief licenses Mac-side work and the one read-only box session only. Every box change waits for my `GO KINTSUGI (Seat D 134th)` to the runner.

I did not read: D 132nd's evidence files, kit_draft files, tools, suites, or lines 63 onward of the hand-edit list; the box. D 132nd's figures are its claims.

PROVENANCE:
- D 132nd kit state, pin, range, box at plan, round parameters, traps, D1-D7 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-132nd/HANDOVER.md | read 2026-12-09 (Read, whole; shasum -a 256)
- D1-D7 text, M-file round values | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-132nd/evidence/kit_handedits_k51.md | read 2026-12-09 (Read, lines 1-62; shasum)
- api-gateway LAST rule, H2 gate, allow-list | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-104th/tools/swap_driver_d104.sh | read 2026-12-09 (sed 60-110)
- rocfg allows only config piped to sha256sum | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-104th/tools/rocfg_d104.sh | read 2026-12-09 (grep -n -i config, lines 4 and 14)
- identity: D 132nd heading line 1, D 133rd count 0 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-09 (grep -a -n -i; grep -a -i -c)
- k51 card, option a, ruling line | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh | read 2026-12-09 (show secuura-kintsugi-k51-wider-set-1209)
- Kam's board time 13:07:52 and the earlier two cards | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/kam_rulings_today.sh | read 2026-12-09 (whole output)
- form, header, standing rules | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_seatD132_kintsugi_k51_at_22134757.md | read 2026-12-09 (sed 1-30, 55-end)
- Opus id | /Volumes/DevMASTER/WEDNESDAY/0_Brain/dashboard/data/models_latest.json | read 2026-12-09 (python json)

COORDINATOR'S STAMP. Written by Wednesday (no drafter) from D 132nd's HANDOVER and hand-edit list and D 132nd's brief form; read whole by Wednesday. Model: Opus 5.5, routing row C6.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 13:43
