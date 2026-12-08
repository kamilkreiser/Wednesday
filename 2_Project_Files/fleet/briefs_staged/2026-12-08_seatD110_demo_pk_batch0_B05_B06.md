# BRIEF: Seat D 110th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). demo-pk BATCH 0 REMAINDER ONLY: B0.5 (gate, mount check, source DRY, DRY QUESTION) and B0.6 (source real, on Wednesday's written yes).

This brief licenses B0.5 and B0.6 and nothing past them: no build, pull, swap, compose up, recreate, restart, migration run, `docker rmi` or prune on demo-pk; nothing on demo-service or demo-overlay; nothing on Kintsugi. Batch 1 and every later batch are NOT licensed here. The real source send waits for Wednesday's written yes to your DRY QUESTION, naming the DRY output's sha256.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-110th/` (yours, new). `REC109` = `H/2026-12-08_seatD-109th/` (READ ONLY to you: write nothing in it). `CLONE` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin` (D 109th's; you reuse it and do not modify it). `PIN` = `2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3`.

## ORDER
1. Read this brief whole. Run `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-demo-pk-full-round-plan-report-1208`: not `ruled` with choice='a' = STOP, mail, touch nothing.
2. Identity in `H/history.md`: `/usr/bin/grep -a -i -c 'seat d 110th'` = 0; `/usr/bin/grep -a -n -i -E '^## .*seat d 110th'` = 0; no `seatD-110th` folder in H. Positive control: the heading form for `seat d 109th` prints one line (line 8 when drafted). A 110th hit = STOP and mail. A pane model unlike the header: say so first.
3. Pane context (your pane by `TMUX_PANE`): B0.5 STARTS ONLY UNDER 50. Read it and state it in the first mail. At 50 or over at boot: do nothing on the box, mail, WAIT.
4. READ-IN (below), each whole. Then the CLONE check, the tool copies, B0.5, the DRY QUESTION, WAIT, B0.6 only on the yes.
5. ONE STATUS mail (end). 6. `REC/HANDOVER.md`. 7. WAIT.
Mail to Wednesday only, no at-sign. Sender: a copy of `REC109/tools/send_d109.py` by counted edits to `Seat D 110th` (its lines 55 to 57 name the seat), diff kept. Before any box contact, save this brief's bytes as `REC/mail/demo_read.licence` (the runners refuse without it, as D 109th did).

## READ-IN, EACH WHOLE
- `REC109/HANDOVER.md`, the FINAL section first: B0.5 and B0.6 tools and how to re-key them for a new session (fresh key scan; the runners' SP and KH lines).
- `REC109/DECLARED.md` (every tool's lineage and edit count).
- `REC109/tools/rsync_d109.sh`, `run_G_d109.sh`, `run_M_d109.sh`, `demo_gate_d109.sh`, `demo_readM_d109.sh`, `demo_hostkey_d109.sh`.
- `REC109/evidence/R3.out` (the host's REVISION head and bases).
- D 109th's brief (`/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD109_demo_pk_batch0_reads_tags_source_dry.md`) lines 22, 23, 32 to 35, 40 to 45: the rules this brief carries on.

## CLONE CHECK (read only; before any copy)
`git -C CLONE rev-parse HEAD` = PIN; `git -C CLONE status --porcelain` empty; `git -C CLONE rev-parse --is-shallow-repository` = false; no `remote.origin.promisor` (full, not blobless). `git ls-remote` of develop: read and state the tip; develop was reported moved to `87f83d77b458` by D 109th: a moved tip is reported, not followed. Any check failing = STOP, mail. No git write of any kind in CLONE (no fetch, checkout, config, worktree command).

## TOOL COPIES (into `REC/tools/`, each with a LINEAGE line; sources untouched)
Copy by COUNTED, ASSERTED edits (a re-key script of your own, `.diff` beside each, listed in `REC/DECLARED.md`):
- `demo_hostkey_d110.sh` from `demo_hostkey_d109.sh`: REC, SP (YOUR scratchpad), file suffixes. The fingerprint line is NOT edited. A mismatch exits 8 = STOP.
- `demo_gate_d110.sh` and `demo_readM_d110.sh`: byte copies plus the LINEAGE line only (their bodies unchanged).
- `run_G_d110.sh`, `run_M_d110.sh` from `run_G_d109.sh`, `run_M_d109.sh`: REC, SP, KH (lines 19 to 22), the case line's ABSOLUTE path and text, the sha256 pin and its text (line 26 and 27) to your copied remote script.
- `rsync_d110.sh` from `rsync_d109.sh`: the evidence path `E` (line 56) to `REC/evidence/$BOX`; the `UserKnownHostsFile` path (line 66) to your KH. NOT edited: `C` (CLONE), PIN, the bases and WRONG (line 57), host and key (line 58), the flags and the exclude list (lines 64, 65), the delta and control lines (72, 73).
Every ssh, scp and rsync `-e` carries `-o ServerAliveInterval=30` (the D 109th copies already do; assert it in yours).

## B0.5, IN ORDER
**Load gate (demo has 2 cores):** before every box step that is not a read, `run_G_d110.sh` with `demo_gate_d110.sh`: start only when load1 is under 2, checked every 10 s, at most 180 s; a lapse (exit 72) = STOP, never "proceed anyway".
1. **Host key**: `demo_hostkey_d110.sh`. Exit 8 = STOP.
2. **MOUNT CHECK FIRST** (Wednesday's addition to D 109th's B0.5; Kam's option a rests on "Nothing users see changes"): `run_M_d110.sh` with `demo_readM_d110.sh` (inspect only: every RUNNING container's mounts, name, type, source, destination, rw). Output WHOLE to `REC/evidence/M1.out`.
3. **Gate, then rsync DRY**: `run_G_d110.sh ... REC/evidence/G1.out && /bin/bash REC/tools/rsync_d110.sh demo dry`. The itemised output goes WHOLE to its file (the tool writes `REC/evidence/demo/rsync_dry_<ts>.txt`; never through head).
4. **Compare**: every `bind` source in M1.out that lies under `/home/secuura/secuura/Dev/` against the DRY's `<f` sends (`REC/evidence/demo/rsync_sends_dry.txt`). ANY running container bind-mounting a path the real send would change = NO REAL SEND: say which in the DRY QUESTION and do not ask for the real send. The compose file at the pin is context only; the running containers decide.
**B0.5 STOP if:** any deletion line (`*deleting`); any path outside `/home/secuura/secuura/Dev/`; any `demo-service` or `.env` path in the sends; rsync rc not 0; the tool's verdict not `RSYNC_dry VERDICT OK`; the wrong-range control not firing.

**THE DRY QUESTION** (ONE mail): `[Secuura/Blockchain-D -> Wednesday] QUESTION: B0.5 DRY, real send? (Seat D 110th)`. Body line 1 exactly `Seat D 110th`. Then: pane context figure; launcher warnings VERBATIM; the CLONE check results and the develop tip; the exact rsync command; the exclude list; the DRY output's path, line count and FULL sha256 (by `shasum -a 256`); the count of `<f` sends; the comm result against `git diff --name-only d4ffc8308249..PIN` under Dev (want 0/0/N) and the wrong-range figure; the deletion count; the MOUNT CHECK result (every bind source under Dev, and whether any is in the sends); load1 at the gate. Then WAIT: re-check the inbox every ~3 minutes; no yes = no real send.

## B0.6, ONCE, ONLY ON WEDNESDAY'S WRITTEN YES
The yes must name the DRY output's sha256; a yes naming another sha256, or no sha256, is not a yes: mail and WAIT. Then, once: `run_M_d110.sh` again to `REC/evidence/M2.out` (any bind source differing from M1 = STOP); gate; `/bin/bash REC/tools/rsync_d110.sh demo real`. Same STOPs as B0.5. The real sends must equal the DRY sends (`comm` of `rsync_sends_real.txt` and `rsync_sends_dry.txt` = 0/0/N). No second run, whatever its result: a failure is a STATUS. Nothing is built and nothing restarted after it.

## ONE STATUS MAIL (the end)
`[Secuura/Blockchain-D -> Wednesday] STATUS: demo-pk batch 0 B0.5 and B0.6 (Seat D 110th)`. Body line 1 `Seat D 110th`. The DRY result and (if run) the real result, each output with its file and full sha256; M1 and M2 with sha256; every STOP met; load1 at each gate; the pane figure at each step. Then WAIT for the next licence.

## STOPS
Anything not in B0.5 and B0.6; a build, pull, swap, compose up, recreate, restart, migration run, `docker rmi` or prune; demo-service or demo-overlay; Kintsugi or any other host; a write in REC109 or in CLONE; git push, PR, ticket or board write; production; opening a 4_Credentials or 3_Access_Keys file (the key is passed by path only); an authorization error.
**Messages to people:** this brief says nothing to Stuart or Peter and you send nothing to anyone but Wednesday. Whose nod it is is not on the record; any message to a person is Kam's.
**Batch 1 is not yours:** R4 found node:24-alpine and nginx:1.30-alpine absent on demo, so a basecheck row is owed before batch 1. Report nothing on it beyond your STATUS; do not run it.

## CONTEXT LINE (your pane by `TMUX_PANE`)
B0.5 starts only under 50. No real send at or past 70, even with a yes in hand. At 70: start no new step, write `REC/HANDOVER.md`, send the ONE STATUS with what is done and what is not, wrap, WAIT.

RULED BY KAM (as `decision_queue.sh show` prints them, read 2026-12-08):
- Card `secuura-demo-pk-full-round-plan-report-1208`, status ruled, choice='a', ruled 2026-12-08. Label: "Start: the read-only step first". Detail: "A deploy seat runs the eight read-only reads on demo, tags every running service for rollback and sends the source. Nothing users see changes. I bring you the two counts before the document service batch. Later batches follow one at a time on my licence."
- Card `secuura-demo-pk-nod-for-the-full-round-1208`, status ruled, choice='a', ruled 2026-12-08. Label: "I have the nod: run the round". No note: whose nod is not recorded.
- Wednesday's ruling to D 109th: B0.4 done as 31 tags (option C: 30 running dev containers plus migrations; none on demo-service or demo-overlay); B0.5 and B0.6 to a fresh seat (D 110th).

RULED BY KAM, NOT YET IN AN ARTEFACT
- secuura-demo-pk-full-round-plan-report-1208: "a — Start: the read-only step first" -> must land in your STATUS mail (the source sent, or why not); its delivered mark is Wednesday's after that STATUS.

The drafter read today each PROVENANCE file whole, except send_d109.py, docker-compose.yml and history.md (by grep only, as marked) and run_M_d109.sh (lines 18 to 30 only). The drafter ran read-only checks on CLONE (HEAD, status, shallow, promisor) and hashed REC109's tools. Unread by the drafter: `git ls-remote` of develop (not run); the box itself; `rekey_d109.py`'s code; the compose override files.

PROVENANCE:
- Plan card a, label, detail, ruled 2026-12-08 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/dashboard/data/decisions.json (via decision_queue.sh show) | read 2026-12-08
- Nod card a, label, no note | /Volumes/DevMASTER/WEDNESDAY/0_Brain/dashboard/data/decisions.json (via decision_queue.sh show) | read 2026-12-08
- Form, B0.5 STOPs and MOUNT CHECK (line 32, 33), B0.6 (line 35), load gate (line 23), context line (line 45), STOPS (line 41) | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD109_demo_pk_batch0_reads_tags_source_dry.md | read 2026-12-08
- B0.4 option C, 31 tags; B0.5 and B0.6 to D 110th; R4 basecheck before batch 1 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD109_ANSWER_B04_tag_set_31_then_wrap.md | read 2026-12-08
- B0.5 and B0.6 not run; tools named; new session needs key scan and SP, KH re-key; compose binds at the pin all under excluded paths | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/HANDOVER.md | read 2026-12-08
- Tool lineage and edit counts; clone full, single-branch, detached at the pin; licence file is the brief's bytes | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/DECLARED.md | read 2026-12-08
- rsync flags, excludes (line 65), clone and evidence path (56), PIN and bases d4ffc8308249 (57), KH path in D 109th's scratchpad (66), verdict (81); sha256 b10c96dc96e1313d | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/tools/rsync_d109.sh | read 2026-12-08
- Runner REC, SP, KH (19 to 22), case and pin (26, 27), licence check (23) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/tools/run_G_d109.sh | read 2026-12-08
- Same lines, pin ebb28192 for readM | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/tools/run_M_d109.sh | read 2026-12-08 (lines 18 to 30)
- Gate: load1 under 2, 10 s, 180 s, exit 72 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/tools/demo_gate_d109.sh | read 2026-12-08
- Mount read: running containers, name, type, source, destination, rw | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/tools/demo_readM_d109.sh | read 2026-12-08
- Host key tool, SP and suffix lines, exit 8 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/tools/demo_hostkey_d109.sh | read 2026-12-08
- Sender seat lines 55 to 57 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/tools/send_d109.py | read 2026-12-08 (by grep)
- Host REVISION head d4ffc8308249 (d16), bases_now, d16 rsync 88 files 0 deletes, gateway yaml bind changed in d16's rsync window | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/evidence/R3.out | read 2026-12-08
- node:24-alpine and nginx:1.30-alpine absent | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/evidence/R4.out | read 2026-12-08
- CLONE HEAD = PIN, tree clean, not shallow, no promisor | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin (git rev-parse, status, config; read only) | read 2026-12-08
- Seven compose bind sources, all under docker/ or docs/openapi/ | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin/Blockchain/Dev/docker-compose.yml | read 2026-12-08 (by grep)
- No 110th hit, no folder; the 109th heading at line 8 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-08 (by grep)
- Develop moved to 87f83d77b458 | /private/tmp/wed_newmail/batch_20261208T071017Z.txt | read 2026-12-08 (reported by D 109th, unverified)
- D 109th's wrap: clone left in place for D 110th; pane about 72 at the wrap | /private/tmp/wed_newmail/batch_20261208T071657Z.txt | read 2026-12-08

COORDINATOR'S STAMP. Wednesday read this brief whole and, in the stamp action today: the plan card and the nod card by show (each a; label and detail as quoted above, equal by my read); the drafter's report summary (unverified items: the develop tip, single-branch, the running binds, rekey_d109.py's code). Wednesday's reading: option a's 'sends the source' covers B0.5 and B0.6 under its premise that nothing users see changes, hence the MOUNT CHECK before the DRY and again before the real send. The two drafter additions (M2 re-read; one real run only) are Wednesday's own and kept. Unread by Wednesday: REC109's tools and evidence, the compose file, the box. Model: Opus, routing row C6 (deploy lane on a shared box).

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 18:22
