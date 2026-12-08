# DRAFTER REPORT: Seat D 110th brief (demo-pk batch 0, B0.5 and B0.6)

DRAFT: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD110_demo_pk_batch0_B05_B06_DRAFT.md
Bytes: 13856 (wc -c). sha256: 1d674659613936ac687e79d32a1d98308efad33790075b3bae0c951b5f79890e (shasum -a 256, after the last edit).

## READ (path, bytes)
Whole:
- /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD109_demo_pk_batch0_reads_tags_source_dry.md, 14827
- /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD109_ANSWER_B04_tag_set_31_then_wrap.md, 2644
- /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/HANDOVER.md, 5394
- /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-109th/DECLARED.md, 2693
- /private/tmp/wed_newmail/batch_20261208T071657Z.txt, 10873
- /private/tmp/wed_newmail/batch_20261208T071017Z.txt, 25596
- REC109/tools/rsync_d109.sh, 12354; run_G_d109.sh, 5046; demo_gate_d109.sh, 553; demo_readM_d109.sh, 724; demo_hostkey_d109.sh, 3740
- REC109/evidence/R3.out, 8799; REC109/evidence/R4.out, 344
Partial:
- REC109/tools/run_M_d109.sh, 5049 (lines 18 to 30 only)
- REC109/tools/send_d109.py, 6569 (grep for the seat lines: 1, 55, 56, 57)
- /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d109-pin/Blockchain/Dev/docker-compose.yml, 102221 (grep for `- ./` bind lines: 7 hits, lines 159, 160, 332, 553, 2109, 2218, 2298)
- /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md, 7986653 (grep: 'seat d 110th' count 0; '^## .*seat d 109th' at line 8)
- decision_queue.sh show for both cards and `list all` filtered to demo-pk (backing file /Volumes/DevMASTER/WEDNESDAY/0_Brain/dashboard/data/decisions.json, 6610394; not opened directly)
Read-only commands: `git -C worktrees/s-d109-pin` rev-parse HEAD (= 2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3), status --porcelain (0 lines), --is-shallow-repository (false), config remote.origin.promisor (unset, rc 1); shasum of REC109's tools; ls of REC109 and H for a seatD-110th folder (none).

## FACTS NOT VERIFIED AT SOURCE
- Develop moved to 87f83d77b458 (ls-remote not run by me; reported by D 109th, unverified). Marked so in the draft.
- "Full, single-branch develop" clone: I verified not shallow and no promisor; single-branch is DECLARED.md's word only.
- That the compose bind mounts are the ones the RUNNING containers use (only the pin's docker-compose.yml read, by grep; override files unread; the box not contacted). The draft makes the running containers decide.
- R4's meaning ("a basecheck row is owed before batch 1") is Wednesday's ANSWER and D 109th's STATUS; R4.out itself only shows the two images absent.
- The pane figure "about 72 at the wrap" is D 109th's own word.
- rekey_d109.py's code (not read); the draft asks D 110th for its own re-key script, so nothing rests on it.

## DEPARTURES FROM D 109th's FORM, AND WHY
1. No clocks anywhere (your instruction): the card rulings say "ruled 2026-12-08" instead of the verbatim `ruling:` line with ruled_ts; no mail times. D 109th's brief quoted the ruled_ts verbatim.
2. RULED BY KAM heading drops "NOT YET IN AN ARTEFACT" (both rulings are now in D 109th's brief and its ANSWER); adds the nod card's label, which D 109th's brief did not quote; adds Wednesday's B0.4 ruling as a third line (it is not a Kam card: it is labelled as Wednesday's).
3. New sections not in D 109th's brief: CLONE CHECK and TOOL COPIES (the seat reuses another seat's clone and tools; the edit lines are named so nothing in REC109 or the clone is written).
4. ORDER step 3 adds the pane-under-50 start rule (your instruction); CONTEXT LINE carries both 50 and 70.
5. B0.5 puts the MOUNT CHECK FIRST (your instruction), before the DRY; D 109th's had it after the DRY, before the QUESTION. Its STOPs add "verdict not OK" and "wrong-range control not firing" (both are rsync_d109.sh's own checks, lines 78 and 81).
6. B0.6 adds: the yes must name the DRY sha256 (your instruction); a second mount read (M2) just before the real send, any change from M1 = STOP; one run only, a failure is a STATUS. M2 and "one run only" are my additions, not in your list: strike them if unwanted.
7. The DRY QUESTION subject is yours (`QUESTION: B0.5 DRY, real send? (Seat D 110th)`), not D 109th's `QUESTION: demo-pk batch 0 source DRY (...)`. There is no separate boot QUESTION mail: boot facts (pane, launcher warnings, clone check) ride in the DRY QUESTION. Say if you want a boot mail first.
8. STATUS subject: `STATUS: demo-pk batch 0 B0.5 and B0.6 (Seat D 110th)`, D 109th's form with the step names.
9. STOPS add "a write in REC109 or in CLONE" and the batch-1 basecheck note.
10. COORDINATOR'S STAMP left as a placeholder; SELF-CHECK left as `SELF-CHECK: <to be pasted by Wednesday from date>`.
11. Provenance lines that were not whole reads carry "(by grep)" or "(lines 18 to 30)" after the date; the clone line cites a folder plus the read-only git commands, not a file.

## NOTES FOR WEDNESDAY (not in the draft)
- rsync_d109.sh line 66 pins known_hosts in D 109th's scratchpad (/private/tmp/claude-501/s/295204637849/scratchpad) and line 56 writes evidence into REC109; both MUST be re-keyed, or D 110th writes into D 109th's folder. The draft names both edits.
- The runners refuse without `REC/mail/demo_read.licence`; the draft has D 110th save its brief there.
- The exclude list leaves /docs/openapi/ unsent, so the gateway's bind-mounted secuura-api.yaml stays at its present bytes; R3 says d16's rsync changed it. Not a batch 0 matter, but a later batch may need it.
- An open card `secuura-demo-pk-ks1695-counts-before-originate-1208` exists, and its default says "the demo round carries on to batch 10". This brief does not license batch 1; check that the card's default text agrees with how batches are licensed.
- Slips: two of my Bash calls carried a `cd` and the hook refused both before they ran; nothing ran. No writes outside the two output files.
