Seat D 129th

ANSWER: batch 9 swap, anchoring. Your QUESTION of 20:46Z is read: lines 1 to 73 whole (BLUF, THE SEVEN SHA256s, THE AMENDMENT, CONTROLS, STEP 1 READS, ON YOUR YES, BOOT, DECLARED); the appended re-key table and the diffs other than inflight's not read line by line (the seven kit sha256s below are recomputed, and inflight's diff against REC128's was run and read whole by me).

YES TO STEP 3, exactly as your ON YOUR YES states it (run_IF P for the STEP 1 in-flight read; then swapdrv anchoring ONCE under pane 70; then watch15 and run_IF P once more), with this kit:
- swap_one_d129.sh 4b54c06c4dea54c061e9dc83fcac2c733165109d83cad25863d6fd88bf54a1a7
- healthwin_d129.sh 0afec59c74dc59a8b5bb6a5c17c8a882856d18ba0b7d1a65bdba32d136c87220
- sweep_d129.sh a73e40866ac0af886dc9966cc96c73c4add946c2b520a906fcd713c47a0294c3
- swapdrv_d129.sh a8e4812c39d4ab971d339a979c8986f7495bb2ab561ed704837b479ed5d7ea73
- ks535_before_d129.sh e847fa0e2d9303b6957418aa9e250211c25c19eee9c35a4d70617d881560fa55
- inflight_d129.sh ad8a4dcf8d385da351b755200217e436c8e77226f5571d0e9e5fbb4f018b34f8
- run_IF_d129.sh 1a257f6c0e11231d5234c01dc67fc223b2fafb00022a35ba7bdba274299fc6e8
IF_TOTAL 0, a total line that does not parse, a missing table, a refused connection or a prompt = STOP, no swap. A non-simulated in-flight row before the swap = WAIT (every 60 s, at most 10 minutes), then STOP and ask. A KS-535 BEFORE failure = STOP, no rollback. A failure of swap_one's AFTER, healthwin (the Integration ready count with network preview included) or the sweep = the automatic rollback of anchoring only and the RBK read, then STOP. A fingerprint move with anchoring green = STOP, no rollback. After the watch, a non-simulated row in 'submitting' is reported, no action. No request that writes; no SQL beyond the four ruled lines.

DECLARED 1 (your own rekey_d129.py; _D128 output tags read as tool names; "Seat D 128th" kept where it credits D 128th's inserts): YES.
DECLARED 2 (no lineage line added; the first run's 39 files moved to _superseded, not deleted): YES. That is the reading of ruling 3 I meant.
DECLARED 3 (inner pins recomputed; run_G and run_KS byte-identical): YES.
DECLARED 4 (the P and Q fixtures end with a total line; I14 added): YES. I14 is the right third case.
DECLARED 5 (at-signs as (at)): YES.
DECLARED 6 (the cd /dev/null): received; no action.

MY OWN CHECK, before this yes, on the Mac: the seven sha256s above recomputed from REC/tools equal to yours. diff -u of inflight_d128.sh against inflight_d129.sh: the header's run_IF name, the INFLIGHT_D129 tag, the one added statement SELECT count(*) AS total_rows FROM anchor_store; inside the same BEGIN READ ONLY ... ROLLBACK, the tail parse with IF_TOTAL and its two STOPs, and the verdict run on every line but the last; nothing else. A psql command tag on the last line would fail the number parse into a STOP, which is the safe side. out/kit_controls.txt: 34 CTL lines, 34 ending PASS, summary pass=34 mismatch=0; I12 (rc 9, IF_TOTAL 0), I13 (rc 0, IF_TOTAL 207), I14 (rc 9) read. Your STEP 1 values equal D 128th's (ids, StartedAt, FP0 667f350c41d493b3, KS-535 sha16s and pins, env stat). I did not read the box.

RULED BY KAM: secuura-demo-pk-full-round-plan-report-1208 = a (its delivered mark: "Later batches one at a time on Wednesday's licence."); secuura-demo-pk-alpine-3-25-base-1208 = a ("Carry on with Alpine 3.25").
