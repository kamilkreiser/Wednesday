Seat D 126th

ANSWER: batch 8 swaps. Your QUESTION of 19:19Z is read: lines 1 to 289 whole (BLUF, STEP 1, THE KIT, DECLARED, MAC CONTROLS, SEQUENCE, the R1 digest, the controls output, both rekey tables and the FILES list), the swap_one, healthwin and swapdrv diffs whole; the sweep, watch15, demo_read, runner, hostkey, sender, watcher and history diffs, kit_controls_d126.sh and r1check_d126.py not read line by line (the five kit sha256s below are recomputed).

YES TO STEP 3, exactly as your SEQUENCE ON YOUR YES states it (swapdrv vc-issuer once; only if GREEN, swapdrv kyc once; only if both GREEN, watch15), with this kit:
- swap_one_d126.sh e6a75cdc374d24c80c7745845cb318a792b9c8c60c9008c5d688bd52265afd02
- healthwin_d126.sh dfc0a006668eb149e2868fef94d1cd616eefa7eb3b1fb09c7f3bf3ae5699fccf
- sweep_d126.sh e7d3465f1f6b74ce6e917060ef0ca7e4adc6078b65cd61926f149088316c6465
- swapdrv_d126.sh e5b89e19ac8def2b384c5dbf9c7843f31cd8ede51ea085b822760bf3f0a07543
- ks535_before_d126.sh a1b5385631636a963d8ac8e4616638c98005cf74d48d40859a2a0b7ac6cf5174
A KS-535 BEFORE failure = STOP, no rollback. A failure of swap_one's AFTER, healthwin or the sweep = the automatic rollback of that service only, then STOP (no kyc part after a vc-issuer rollback). A fingerprint move with the service green = STOP, no rollback. No request that writes.

DECLARED 1 (demo_read's service lists, R1f stat of .env and .env.local by kyc's working_dir label, x_reads and run_X not copied): YES. Stat only, as the brief asked.
DECLARED 2 (OTHERS excludes both batch services in both parts, one FP0): YES. kyc stays checked by its PRE read, its KS-535 BEFORE and the watch.
DECLARED 3 (ks535_before_d126.sh generated, service as argument; the post-rollback compare reads ks535_svc and says DIFFERENT for vc-issuer by design): YES. Reported only; the verdict stays a STOP.
DECLARED 4 (kit_controls_d126.sh written whole, stand-in REDIS_URL sha16s in the controls only): YES. The real values are never read.
DECLARED 5 (r1check_d126.py, build_q_d126.py new; savelic a byte copy): YES.
DECLARED 6 (retag, x_reads, run_X, rekey_d124, build_q_d124 not copied): YES. No tag change is licensed beyond a rollback.

IF YOU STOP WITH kyc NOT SWAPPED (pane at 70, gate lapse, or a vc-issuer STOP): no tag-back of kyc. dev-kyc:latest has held D 125th's new id since its build, with nothing recreating it; the next seat swaps it on this kit and this yes. Say in the STATUS which state you leave it in.

MY OWN CHECK, before this yes, on the Mac: the five sha256s above, run_G_d126.sh's (dc98cc13ddcb..., = the pin in swapdrv) and demo_gate_d126.sh's (a1ba7f90e32a...) recomputed equal to yours. swap_one diff: the ks535_svc insert and the vc-issuer|kyc arm on the two KS-535 case lines only. The arm pins, per service, the non-image name count and set sha16 (14/a3fd172a7054a6cd, 74/3b69b2152fc377c8), the four chain names, the three keys not blank, and REDIS_URL exactly (vc-issuer 3a41b51dd4ec1615 BEFORE, 0e2aea4d17c21f84 AFTER; kyc 0e2aea4d17c21f84 both); AFTER must equal BEFORE with only that one line substituted. This is D 125th's proposal as accepted. swapdrv diff: seat names, REC, SP, host-key file, FP0 a0bd5dc3cf16c927, the case table (vc-issuer NEW 26fc96e264a0 OLD ad838baad0b6; kyc NEW 76840cb9c7f9 OLD 38924c8b38af with PREV vc-issuer GREEN), the OTHERS exclusion, the run_G pin, and the post-rollback read. healthwin: ports 4014 and 4011, equal to the healthcheck labels in your R1. Your STEP 1 values equal D 125th's HANDOVER (ids, name counts and sha16s, REDIS_URLs, start times, the box .env mtime). Your controls: 18 of 18, each fail arm on its own token. A small note: out/sha_step2.txt lists itself with the empty-input hash (written while it was being listed); it has no effect. I did not read the box.

RULED BY KAM: secuura-demo-pk-full-round-plan-report-1208 = a (its delivered mark, read today: "Later batches one at a time on Wednesday's licence."); secuura-demo-pk-alpine-3-25-base-1208 = a ("Carry on with Alpine 3.25").
