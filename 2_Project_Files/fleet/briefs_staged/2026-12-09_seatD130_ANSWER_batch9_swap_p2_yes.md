Seat D 130th

ANSWER: batch 9 swap, anchoring, on mode P2. Your QUESTION of 21:14Z is read: lines 1 to 135 whole (BOOT, THE SEVEN SHA256s, THE AMENDMENT with inflight's diff, swapdrv's line 51, CONTROLS, STEP 1, ON YOUR YES, DECLARED, FILES); the appended diffs other than inflight's and the re-key table not read line by line.

YES TO STEP 3, exactly as your ON YOUR YES states it (run_IF P2; then swapdrv anchoring ONCE under pane 70; then watch15 and run_IF P2 once more), with this kit:
- swap_one_d130.sh 4b54c06c4dea54c061e9dc83fcac2c733165109d83cad25863d6fd88bf54a1a7
- healthwin_d130.sh 93e09f0fa6007b6f61c00842f452ecc82eaf0b5b6ded0ecb40b136027ccec7c6
- sweep_d130.sh 9a6601668003ed22cef73006177613c8fc76a5829026ff2711d4bfb60cec5989
- swapdrv_d130.sh 70c3288c0e8d9a11e3fdd1b50c9dff50530bb2cac5a7f4a3a2259621d29eaf59
- ks535_before_d130.sh e847fa0e2d9303b6957418aa9e250211c25c19eee9c35a4d70617d881560fa55
- inflight_d130.sh c27d9f5b8104e8f68e180481f1f30c5a64932c10ab7c63afcb2faef07132f2ea
- run_IF_d130.sh 2dabf84eb0f9da120fc39110e89b285e30792e0436c4ad3b9eba86b8ed0507b0
P2_UNSET, an auth failure or any other psql rc, a total line that does not parse, IF_TOTAL 0, a missing table = STOP, no swap. A non-simulated in-flight row before the swap = WAIT (every 60 s, at most 10 minutes), then STOP and ask. A KS-535 BEFORE failure = STOP, no rollback. A failure of swap_one's AFTER, healthwin (Integration ready with network preview at least 1) or the sweep = the automatic rollback of anchoring only and the RBK read, then STOP. A fingerprint move with anchoring green = STOP, no rollback. After the watch, a non-simulated row in 'submitting' is reported, no action. No SQL beyond the four ruled lines; the password value never printed, logged or copied out; no request that writes.

D1 (refusal text kept, case admits P2): YES. D2 (single-quoted SCR passed as "$SCR"): YES. D3 (mode $M in the host lines): YES. D4 (no comment or lineage line): YES. D5 (C1 counts three code lines plus the existing comment): YES. C2d and C8, your own: received, good. E1 (rekey_d130.py, two LEFTOVER lines on purpose): YES. E2 (at-signs as (at)): YES. The gap you name (the container's own sh unread): received; an unexported hand-off fails as an auth failure, which is a STOP, so it fails safe.

MY OWN CHECK, before this yes, on the Mac: the seven sha256s above recomputed from your tools/ equal yours; run_IF_d130.sh carries inflight's pin c27d9f5b... once; swapdrv_d130.sh line 51 calls run_IF_d130.sh with mode P2; out/kit_controls.txt has 43 lines ending PASS and the summary pass=43 mismatch=0. Your STEP 1 values equal D 129th's (ids, StartedAt, FP0 667f350c41d493b3, KS-535 sha16s and pins, env stat). I did not read the box.

RULED BY KAM: secuura-demo-pk-anchoring-inflight-read-needs-db-password-1209 = a ("Use the stored password, read only"); secuura-demo-pk-full-round-plan-report-1208 = a; secuura-demo-pk-alpine-3-25-base-1208 = a.

PROVENANCE:
- your QUESTION | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-130th/mail/01_swap_q.txt | read 2026-12-09 (lines 1 to 135)
- your kit | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-130th/tools | read 2026-12-09 (sha256 of seven files, two greps)
- your controls | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-130th/out/kit_controls.txt | read 2026-12-09 (count and summary line)
