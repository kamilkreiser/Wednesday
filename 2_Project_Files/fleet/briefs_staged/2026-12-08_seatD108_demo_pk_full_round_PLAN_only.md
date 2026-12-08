# BRIEF: Seat D 108th, Secuura/Blockchain-D. DEPLOY-LANE seat (`claude-opus-5-5`, routing row C6). PLAN ONLY: demo-pk to develop, full round, small batches.

This seat changes NOTHING on any box and builds nothing on any box. No connection to demo-pk, Kintsugi or any host is licensed. Its ONE product is a document: `REC/PLAN_demo_pk_full_round.md`. Wednesday reads it and brings it to Kam as a report. No swap, build, pull or copy on demo-pk happens before Kam has read it; each batch is then licensed separately by Wednesday's written answer to a LATER seat.

`H` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History`. `REC` = `H/<machine date>_seatD-108th/` (yours, new). `RECnnn` = `H/2026-12-0x_seatD-nnnth/`.

## ORDER
1. Read this brief whole. Re-run `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <id>` on the first two cards below; either not reading ruled with that choice = STOP, mail, touch nothing.
2. Identity in `H/history.md`: `/usr/bin/grep -a -i -c 'seat d 108th'` = 0; `/usr/bin/grep -a -n -i -E '^## .*seat d 108th'` = 0; no `seatD-108th` folder. Positive control: the heading form for `seat d 107th` prints line 1. A hit = STOP and mail. A pane model unlike the header: say so first.
3. Read the records (READ-IN).
4. ONE first mail: `[Secuura/Blockchain-D -> Wednesday] QUESTION: plan seat boot, demo-pk full round (Seat D 108th)`. Body line 1 exactly `Seat D 108th`. The pane statusline figure; launcher warnings VERBATIM; each read-only box read the plan needs, as the exact command and why. Then go on with all that does not need an answer.
5. Write the plan. 6. ONE STATUS mail: `[Secuura/Blockchain-D -> Wednesday] STATUS: demo-pk full round plan written (Seat D 108th)`: the file's path, byte count, sha256. 7. `REC/HANDOVER.md`. 8. WAIT.
Mail to Wednesday only, no at-sign. Sender: a copy of `REC107/tools/send_d107.py` by counted edits to `Seat D 108th`, diff kept.

## READ-IN, EACH WHOLE
- REC107: `HANDOVER.md`, `DECLARED.md`, `evidence/compare_after_d107.txt`, `evidence/run_load_stats_d107.txt`, `evidence/L2_readD_after.out` part (6).
- REC106 `HANDOVER.md`. REC100 `HANDOVER.md`, `mail/03_status.txt`. REC99 (`H/2026-12-07_seatD-99th/`) `HANDOVER.md`, `mail/03_status.txt`: the per-service builds, ranges, migrations and demo service figures are THERE, not in REC100.
- REC104 and REC105 `HANDOVER.md` (the k50 round: phases, stamp, rollback, the defect). The kit's code lines you cite: read them today; never carry a line number from another file.

## WHAT THE RECORDS SAY (re-read; your plan cites files, not this list)
- Builds [R REC99 status]: REVISION head d4ffc8308249 (d16, 19 Nov). Nine on it: staking, security, analytics, mcp-server, transfer, originate, vc-issuer, auth, api-gateway. 18 on eb27110fc6e4 (d15, 16 Nov), anchoring among them. nginx-gateway, status-frontend, migrations, demo-overlay: commit NOT MEASURED. Develop efe2a42553e3 was 61 commits ahead of the nine, 94 of the rest; packages/shared moved in both. Singpass 0 in the running anchoring.
- Main DB: 0 pending against efe2a42553e3 [R REC99]. Platform DB tracker: NOT MEASURED; D 100th's guarded read was struck [R REC100].
- After the clear-out [R REC107 compare, L2]: root free 131,943 MiB; 36 containers, 33 running; rollback rounds pre-20261119d16, pre-20261116d15, pre-20261104d14 at 33 tags each; memory 3,893 MiB, 2,025 available; swap 1,673 of 6,143 used; load 2.75 2.54 2.24; nproc 2.
- Load [R REC106, REC107]: a stop-at-4 guard halted D 106th at 4.22; D 107th's wait-for-under-2 runner saw load up to 6.08 on its WAIT lines, its own removals driving it. d15's two parallel vite builds took load above 10 [R REC100].
- Paper batches [R REC100]: backends 3 at a time, originate alone; migrations rebuilt with them, schema read after; five frontends ONE at a time; api-gateway last. Stops: free under 12,000 MiB or under it plus the next batch's estimate; available memory under 500 MiB; load above 4 sustained; a failed health check.
- k50 shape [R REC104, REC105]: source sent by rsync, build launched on the box, Phase 0 tags stamped pre-<date>k50, swaps one service per part, sweep and a 15-minute watch, REVISION entry by tool. rsync_d104.sh line 63 cut the command (comment after a continuation backslash); fixed by copies in REC105. Whether a build off the box is possible: read the kit lines and say.
- Demo service [R REC99]: exited, 20,022 restarts, last started 2026-10-26T10:55:30Z; cause NOT MEASURED. Protected [R REC100 PROTECTED SETS].

## THE PLAN'S REQUIRED SECTIONS
0. One page for Kam on top: no shell, no file names, short sentences, numbers with units.
1. Starting point with dates: each service's running commit; develop's tip read in your own clone, pinned as 40 hex; disk free, memory, cores.
2. WHAT WOULD CHANGE, per service, shared code included: read the code difference between each running commit and the pin. A box read needed = a named question, not run.
3. DATABASE: every migration between what demo-pk holds and the pin, BOTH databases, each classed additive or destructive by reading its SQL. A destructive one is a STOP for Kam. Missing box lists = a named question.
4. THE BATCHES, in order, each with: services and why together; predicted disk need against the 12,000 MiB floor; memory risk and build on or off the box (from the kits); what the batch's own work does to load on 2 cores, and what a stop part way leaves and costs; the rollback stamp and procedure; health check after; STOP conditions.
5. What demo users would SEE change, per batch, plainly (Singpass as an actor source, KS-2396, among them), and what Stuart's team would need to know. Written for Kam; you tell no person.
6. The conditions before a demo deploy from REC99 and REC100 (demo's key count, the recount of documents without an owner, PII_LOOKUP_HMAC_KEY, the base image, a migrations rebuild), each with how and when met.
7. The demo service: left as it is unless Kam says otherwise; say whether the round would touch it.
8. What is NOT known, each with the read that would settle it.

## LIMITS THE PLAN CARRIES (Wednesday's standing rules)
[H, the coordinator's word, not a file] Kintsugi first, then demo. Demo only with Stuart's or Peter's nod. A destructive migration is a STOP. The demo wallet mnemonic is never shared with Kintsugi (KS-535). Phase 0 rollback tags before any swap. Production, money, messages to people and irreversible steps are Kam's. Tenant-provisioning: before any later deploy of it, a real provisioning key's JWT must carry scopes, and whether Platform S sends tenantSlug must be known (Wednesday's open condition from k50); the plan places it with that condition named.

## STOPS
Any connection to any box; git push, PR, ticket or board write; any message to a person; production; opening a 4_Credentials or 3_Access_Keys file; an authorization error. No kit building, no tool copies beyond the sender, no proofs.

## CONTEXT LINE (your pane by `TMUX_PANE`)
At 70: stop reading, write what you have into the plan with the unfinished sections named, HANDOVER, one STATUS, WAIT.

## RULED BY KAM, NOT YET IN AN ARTEFACT
- Card `secuura-demo-pk-nod-for-the-full-round-1208`, ruling line verbatim: "ruling:  choice='a'  ruled_ts=2026-12-08T14:16:02.102706+11:00". Label: "I have the nod: run the round". Detail: "After the clear-out, a deploy seat plans the full round to develop in small batches and I bring you its plan as a report. Say whose nod it is in a note so the record carries it."
- Card `secuura-demo-pk-what-a-deploy-would-change-1207`, ruling line verbatim: "ruling:  choice='b'  ruled_ts=2026-12-07T21:11:52.176131+11:00". Label: "Everything, after a disk check". Detail: "First one read-only measure of what a clean-up would free on demo-pk, then a full round to develop in small batches, after Stuart's or Peter's nod. The larger risk on disk and memory."
- Card `secuura-demo-pk-clean-up-before-round-1207`, ruling line verbatim: "ruling:  choice='a'  ruled_ts=2026-12-08T06:58:30.165287+11:00". Label: "Clear the October rollback images". Detail: "Frees about 88 GB measured. Rollback on demo-pk then reaches back to the two November rounds only. A deploy seat lists every image first and I check the list before it runs." DONE by Seat D 107th; three November rounds kept.
Kam's tap on the nod card carried no note: whose nod it is, Stuart's or Peter's, is NOT on the record. It is not yours to ask anyone; Wednesday carries that question to Kam with the plan. The plan says so on its first page.

Wednesday read today: the three cards by show and REC107 evidence/compare_after_d107.txt; every other [R] mark is the drafter's read, so re-read before you rest on one.
I did not read: the kit code (REC104/tools), CLAUDE.md, REVISION, run-migrations.sh, develop's current tip.

PROVENANCE:
- Nod card a, label, detail, no note | /private/tmp/claude-501/s/397672131680/scratchpad/card_secuura-demo-pk-nod-for-the-full-round-1208.txt | read 2026-12-08
- Deploy card b, label, detail | /private/tmp/claude-501/s/397672131680/scratchpad/card_secuura-demo-pk-what-a-deploy-would-change-1207.txt | read 2026-12-08
- Clean-up card a, delivered | /private/tmp/claude-501/s/397672131680/scratchpad/card_secuura-demo-pk-clean-up-before-round-1207.txt | read 2026-12-08
- Free 131,943 MiB, 36 containers, three rounds at 33 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-107th/evidence/compare_after_d107.txt | read 2026-12-08
- Memory, swap, load, nproc 2 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-107th/evidence/L2_readD_after.out | read 2026-12-08
- WAIT-line load 6.08 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-107th/evidence/run_load_stats_d107.txt | read 2026-12-08
- Stop at 4.22 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-106th/HANDOVER.md | read 2026-12-08
- Protected sets, paper batches, struck platform read | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatD-100th/HANDOVER.md | read 2026-12-08
- Vite builds above 10, conditions | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatD-100th/mail/03_status.txt | read 2026-12-08
- Builds per service, ranges, migrations, demo service | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatD-99th/mail/03_status.txt | read 2026-12-08
- k50 phases, stamp, rollback | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-104th/HANDOVER.md | read 2026-12-08
- rsync line 63 defect, fix by copies | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-105th/HANDOVER.md | read 2026-12-08
- Form, sender lineage | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD107_demo_pk_clear_out_the_rest_slow_runner.md | read 2026-12-08
- No 108th hit, the 107th heading at line 1 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 14:36
