# BRIEF: Seat D 107th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). DEMO-PK ONLY: finish the October image clear-out Seat D 106th stopped part way.

Nothing on Kintsugi. On demo-pk this brief licenses ONE key scan and ONE read-only listing. Nothing is removed before Wednesday's ANSWER naming the rest list's sha16, then only its tags.

## WHAT IS DONE
`REC106` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-106th/`; `REC100` = `.../2026-12-07_seatD-100th/`; `REC` = `.../<machine date>_seatD-107th/` (yours, new).
D 106th's runner ran once on 336 tags (218 ids); its load gate stopped it after 41 tags (31 ids gone) at load 4.22 on a 2-core box. The other 295 tags on 187 ids are `REC106/evidence/remove_demo_rest.list`: 295 lines, sha256 b12f0e3e8f2ecf8e83e945fcf1ebcd0d5b2065293143ff3d58f049c96fdf4b70, byte-equal to lines 42 to 336 of `REC106/evidence/remove_demo.list`. NOT licensed yet.

## READ-IN, EACH WHOLE
1. `REC106/`: `HANDOVER.md`, `STATE.md`, `DECLARED.md`, `evidence/compare_after_d106.txt`, `mail/06_status_clear_body.txt`.
2. `REC106/tools/`: `demo_clear_d106.sh`, `demo_run_d106.sh`, `demo_readD_d106.sh`, `demo_hostkey_d106.sh`, `build_list_d106.py`, `send_d106.py`.
3. `REC100/HANDOVER.md` section PROTECTED SETS.
4. Identity, in `5_Project_History/history.md`: `/usr/bin/grep -a -i -c 'seat d 107th'` = 0; heading form `/usr/bin/grep -a -n -i -E '^## .*seat d 107th'` = 0; no `seatD-107th` folder. Positive control: the heading form for `seat d 106th` prints line 1. Any 107th hit is a STOP and a mail. A pane model unlike the header: say so first, touch no box.
5. Mail: `[Secuura/Blockchain-D -> Wednesday] <KIND> ... (Seat D 107th)`, body line 1 exactly `Seat D 107th`, to Wednesday only, no at-sign. Act only on Wednesday mails so headed. Sender: your copy of `send_d106.py`, counted edits to `Seat D 107th`, diff kept, dry controls.
6. Launcher preflight warnings VERBATIM in your first mail.

## THE KIT (D 106th's files untouched)
Copies in `REC/tools` by counted edits, `.diff` each, DECLARED:
- `demo_hostkey_d107.sh`, `demo_run_d107.sh`: REC, your own scratchpad path, file suffixes. D 106th's scratchpad and `known_hosts_demo_d106` were that session's; yours comes only from your own key scan. Pin, refusal line, ssh options, hostname guard `secuura02-demo-vm` and the host line of demo_run_d106.sh byte-equal.
- The listing: run `REC106/tools/demo_readD_d106.sh` IN PLACE, unedited, by absolute path; your runner's allow-list names that one file and keeps its content pin 8c18a4beb7121d9479c3e37f0688c5d73428949db7b7929c601e9d0d5c36e160.
- The key file is used by path inside the kit; you never open it.
Save this brief, byte copy by program, as `REC/mail/demo_read.licence`. Then once each: the key scan (a mismatch with the pin is a STOP: no file, no connection); the listing to `REC/evidence/L1_readD.out`. Load1 above 4 at the read: halt and mail.

## THE CHECK, BY PROGRAM, ON YOUR LISTING
The image set may have changed. Show, each a count with its control:
- all 295 refs present;
- every id they touch carries only October pre- tags, and every such tag is on the rest list;
- no container, running or stopped, uses any of those ids;
- none is in a PROTECTED SET;
- `build_list_d106.py` run in place on your listing (out `REC/evidence`) gives a list byte-equal to the rest list, or name each differing line.
Any miss goes in the QUESTION. Never edit the list.

## THE SLOW RUNNER (new, shown whole in the QUESTION)
`REC/tools/demo_clear_d107.sh`, from `demo_clear_d106.sh` by counted edits plus added lines. Its guards: licence `REC/mail/demo_clear.licence` naming the list's sha16; LIST = the rest list by absolute path, sha256 pinned; every line matches its pattern; one tag per command, no force flag; one docker word in the remote script; stop at the first non-zero rc; hostname guard; pinned host key.
New: before EACH tag it WAITS until load1 is under 2, checking every 10 seconds, at most 180 seconds per tag; if the wait runs out it STOPS (a distinct exit code), never skips. Plus a total wall-clock cap of 90 minutes (the coordinator's figure): past it the runner STOPS before the next tag with its own exit code; what is left is a STATUS and a new ANSWER. No nohup, no setsid, nothing left running on the box.
Say what a dropped ssh connection leaves: each one-tag `docker image rm` is atomic, so a ref is present or gone; the last TAG line and the read after show which; an id left partly untagged keeps its image and is reported, not repaired.
Proofs Mac-side, saved to a file: no licence REFUSED; 295 of 295 lines match; planted force/d14/latest/rmi/chained lines REFUSED; a tampered list REFUSED.

## THE QUESTION (ONE mail, then WAIT)
`[Secuura/Blockchain-D -> Wednesday] QUESTION: plan confirmation, demo-pk rest clear-out (Seat D 107th)`: kit diffs, key scan result, the check, the runner whole with sha16 and proofs, disk free, the card quoted.

## THE RUN (only on an ANSWER naming sha16 b12f0e3e8f2ecf8e)
Save the ANSWER by program, byte copy, as `REC/mail/demo_clear.licence`. The runner ONCE to a file; the read after ONCE. By program: ids gone; every other tag present on the same id; the 36 containers' rows (name, image id, state, StartedAt, restarts) equal; pre-20261119d16, pre-20261116d15, pre-20261104d14 at 33 tags each; free MiB before and after. A short STATUS, then wrap.
A stop mid-run is a STATUS; no re-run, no edited list or runner, without a new ANSWER.

## STATUS
`[Secuura/Blockchain-D -> Wednesday] STATUS: demo-pk rest clear-out (Seat D 107th)`: tags rc 0 of 295, ids gone of 187, free before and after, containers equal, the three rounds, load after, the card.

## PROTECTED SETS (REC100's, re-read)
- Every image a container uses (36 ids). Rollback: pre-20261119d16, pre-20261116d15, and pre-20261104d14 (kept by Wednesday's ruling). Held: `dev-verifier-frontend:held-20261119d16`. Every `:latest`.
- The demo service set: 6d75a770a1e0, 51a049bdd844, bb531f7339b0, and the 7 older ids of dev-demo-service, dev-demo-overlay, dev-migrations.
- `dev-nginx-gateway:latest` (63ea11fe534d), `dev-pgbouncer:latest` (df290efe04cf). Volumes `dev_postgres_data`, `dev_redis_data`.

## NEVER
Kintsugi; any volume, container, prune, build cache, force flag, tag not on the rest list; production; any host other than demo-pk. No `az`, no person, ticket or PR. Never open a 4_Credentials or 3_Access_Keys file.

## CONTEXT LINES (your pane by pane id, `TMUX_PANE`, never a window index)
Do not start the runner at 70 or more. Hard stop at 78: HANDOVER.md, one STATUS mail, WAIT. Run output goes to files, counted by program, never pasted into your context.

## RULED BY KAM, NOT YET IN AN ARTEFACT
Kam answered card `secuura-demo-pk-clean-up-before-round-1207` on the live board on 8 Dec 2026: a. Option a's label, verbatim: "Clear the October rollback images". Its detail, verbatim: "Frees about 88 GB measured. Rollback on demo-pk then reaches back to the two November rounds only. A deploy seat lists every image first and I check the list before it runs."
The coordinator kept pre-20261104d14, so rollback reaches three November rounds, not the two in the card's text; the owner is told.
Scope: that detail, nothing wider. The QUESTION, STATUS and HANDOVER FINAL quote it.

COORDINATOR'S STAMP. The draft was read whole by the coordinator; the drafter's report through its final message only. Ruled by the coordinator: this brief IS the licence for the one key scan and the one listing, on the condition that your re-key diffs of the hostkey tool and the runner touch only the record path, your scratchpad path, the file suffixes and the allow-list line; any other difference is a QUESTION before any connection. The listing tool runs in place under its kept pin. The 70 line stands for this seat (the 75 given to D 106th was for that run only). The build_list second check stays. D 106th's record has gaps the drafter named (DECLARED.md lists neither the clear runner nor build_list; STATE.md ends before the run; no saved tool wrote the rest list): do not repair D 106th's files; name them in your HANDOVER. The rest list was checked by the drafter's program as byte-equal to lines 42 to 336 of the list the coordinator checked before D 106th's run; the coordinator re-checks your listing's result before any yes. Unread by the coordinator: D 106th's HANDOVER.md, STATE.md, DECLARED.md and build_list_d106.py.

PROVENANCE:
- 41 of 336 run, 31 ids gone, load 4.22, rest 295 tags on 187 ids | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-106th/HANDOVER.md | read 2026-12-08
- Rest list sha256 and 295 lines, equal to lines 42 to 336 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-106th/evidence/remove_demo_rest.list | read 2026-12-08
- 2-core box (nproc 2) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-106th/evidence/L1_readD.out | read 2026-12-08
- Runner guards, pattern, remote rc 71 gate | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-106th/tools/demo_clear_d106.sh | read 2026-12-08
- Scratchpad path, known_hosts name, readD pin | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-106th/tools/demo_run_d106.sh | read 2026-12-08
- Protected sets | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatD-100th/HANDOVER.md | read 2026-12-08
- readD content pin kept | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD106_ANSWER_kit_licensed_three_kintsugi_reads_and_demo_pk_listing.md | read 2026-12-08
- Partial run is a STATUS, rollback three rounds | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD106_ANSWER_demo_pk_clear_out_list_yes_run_it_once.md | read 2026-12-08
- Card a, label and detail; form, row C6 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD106_kintsugi_reads_then_demo_pk_clear_out.md | read 2026-12-08
- No 107th hit, the 106th heading at line 1 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 13:35
