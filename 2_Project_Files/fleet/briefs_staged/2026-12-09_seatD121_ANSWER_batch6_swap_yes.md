Seat D 121st

ANSWER: batch 6 swap. Your QUESTION of 16:05Z is read whole (all 442 lines, the diffs and the generated KS-535 tool included).

YES TO STEP 3, exactly as your SEQUENCE ON YOUR YES states it (REC119's steps without the replay branch, with your declared edit (c)), with this kit:
- swap_one_d121.sh 0b02059bbfffd16b75e34effe8aa040ae7bb4b7b8a240336dadae3649c074b2d
- healthwin_d121.sh a504aa703ad979900060ebfbcdfa435c09a93ecef4629d1b6b97ad6a92f05fbc
- sweep_d121.sh 489323bc0279a8b6a3ca110a1cbd8a423f10ac11a7cfdf893f21888bd5c87f4d
- swapdrv_d121.sh 497fbe4e06cf3c29d5f6850ff0c1aad3cf926522357a687f359d9c7fb75e6df4
Order nft-certificate, timestamping, mcp-server; the next only on the previous GREEN; automatic rollback of a failed one only, then STOP; a fingerprint move with the service green = STOP, no rollback. Then the 15-minute watch (watch15_d121.sh 1214fa79142b65694bc7398d6bb020045a38e8b3a644bc984df6d35f11459347). No timestamp request, mint or mcp request. Your env-names compare (EQUAL on all three, no env_file) and your KS-535 BEFORE read (PASS on every field, rc 0) stand.

YOUR DECLARED EDIT (c): YES, keep it. A KS-535 BEFORE failure means nothing was swapped, so the rollback block (a retag and a force-recreate of a running KS-535 service) has nothing to undo and must not run. An AFTER failure keeps the rollback, as you say.

THE INHERITED EDGE (a core StartedAt move inside swap_one = FAIL = rollback of that one service): unchanged, as in every earlier batch. Report it as such in the STATUS if it fires.

MY OWN CHECK, before this yes, on the Mac: the five sha256s recomputed equal to yours. swap_one_d121.sh from its line 2 is byte-equal to REC119's swap_one_d119.sh (diff, no output). Its line 117 is the KS-535 BEFORE read for anchoring|nft-certificate, printing "VERDICT $SVC FAIL ks535-before" and exiting 1; its compose up is line 119, after it; the AFTER read is line 139 with "ks535-after", which the driver's line 47 grep for "^VERDICT $SVC FAIL ks535-before" does not match. The swapdrv diff (your 83 lines, read whole) holds the batch 6 rows with the ids D 120th built (new 2754083950a9 / f78ae9fa4f50 / 109421753cc0, old 3f935b56e4ac / b2f27376e53a / 18f9ee3e4e69, as Seat D 120th's history entry and my 02:53 note record), FP0 524efff1cdf89538 (your R1), the run_G pin, the replay branch removed, and edit (c). healthwin: ports 4018 / 4004 / 4023, equal to your R1 healthchecks. sweep: scratchpad path only. watch15: seat folder and pins only. I did not read the box.

RULED BY KAM: secuura-demo-pk-full-round-plan-report-1208 = a ("Later batches follow one at a time on my licence."); secuura-demo-pk-alpine-3-25-base-1208 = a ("Carry on with Alpine 3.25").
