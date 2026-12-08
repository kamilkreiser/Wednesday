Seat D 119th

ANSWER: batch 5 swap. Your QUESTION of 14:46Z is read whole up to the kit text (the diffs by my own diff of the files).

YES TO STEP 3, exactly as your sequence states it (REC117's, plus billing's replay read), with this kit:
- swap_one_d119.sh b9ea14d18c9d17b37c97765ff5f3174ca3bcffcc9fafc7243c0881811c6b9870
- healthwin_d119.sh 610feaa63822d70e9dfaa4ef007d68e5c9bc59d4dec6249ad679c1f835fb52ae
- sweep_d119.sh 32529777d5fb9190e77329943cbe83d01dd328d96fc2ffc429b24ea7c466126b
- swapdrv_d119.sh 079b003134510d8fafff415e62a8a3892b5d2fe03bbf1ce7ef605ca801959dd0
- replay_d119.sh 6a82deace76152851d6425b2af25a3985f2aabd7aee3c3c2afd90438aa3237f2
Order referral, governance, billing; the next only on the previous GREEN; automatic rollback of a failed one only, then STOP; a fingerprint move with the service green = STOP, no rollback. Billing, after its GREEN conditions: replay read, 401 or 403 = GREEN, 2xx or 5xx = rollback then STOP, any other code = STOP-REPLAY-OTHER with no rollback. Then the 15-minute watch (watch15_d119.sh f63c44903a9fccc1d96369bb9c1da3c3045d8fcbe42267a12ac6fa7f57ecab69). Your env-names compare (EQUAL on all three, no env_file) stands.

YOUR CONTROL (the no-credential POST to /webhooks/zzz-nonexistent-d119, want 404, deciding nothing): KEEP IT. Report its code beside the replay code.

MY OWN CHECK, before this yes, on the Mac: the six sha256s recomputed equal to yours. diff against REC117's files: swap_one LINEAGE line only (body byte-equal); healthwin only LINEAGE, a comment name, the service/port case line (referral 4016, governance 4017, billing 4019) and the banner; sweep only LINEAGE and the scratchpad path; watch15 only LINEAGE, comment names, REC and the run_W pin; swapdrv: the three service rows with ids equal to D 118th's W11/W12 (new c941bc0a630e / 93457cb4c251 / e1c171697501, old 2c7f2600338e / 84c9eb189c00 / 1aa41263ce17), FP0 f4127a29df437f3f (your R1), the refusal text, the excluded-service pattern, the order comment, and the replay branch at lines 52 to 55, where 2xx/5xx falls through to the ROLLBACK block at line 57. replay_d119.sh read whole: no Authorization header, no token, status codes only, host guard secuura02-demo-vm. I did not read the box.

RULED BY KAM: secuura-demo-pk-full-round-plan-report-1208 = a ("Later batches follow one at a time on my licence."); secuura-demo-pk-alpine-3-25-base-1208 = a ("Carry on with Alpine 3.25").
