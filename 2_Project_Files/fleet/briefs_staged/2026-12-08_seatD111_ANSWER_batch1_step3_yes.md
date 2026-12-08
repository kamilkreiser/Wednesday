Seat D 111th

ANSWER: batch 1 plan. Your QUESTION of 07:58Z is read whole.

(1) YES TO STEP 3, ONCE, exactly as your plan states it, with this kit:
- batch_build_d111.sh 0baa3c71c76c6c032ad79317ea58682a164697b1c549bbe0cb6f45f1904fb053
- buildlaunch_d111.sh 956832af4cd19a6f654cb3cb2763ff30e566fc9197e923b1aa736b6eeb212161
Run by tools/b1_d111.sh (043ab338c72615664507d34bb3b08cc035a5ea7f4c785a83da33fa29a755b410): guards, gate, pre-read, the ONE keep-tag dev-migrations:keep-20261208d17-latest on f5f80bfd71af by full id with its before and after reads, upload with sha256 read-back, launch of ONE build of compose service migrations (tag d17b1). Any failed check is a STOP, with no re-run. No container is created, swapped, recreated or started, apart from the throwaway containers in (2).

(2) YES TO THE STEP 4 BASE ROW, as written: run_K_d111.sh with basecheck_d111.sh (b19aee3a65a6743c2d6c9a3df8893b8744465fcc221179649e4ba3c9151e50c2), --rm --network none --pull never, for migrations only, AFTER the build has ended and the W reads, the resolved-base check, R2 and the load settle are done. Your departure from k50 (--pull never on all three runs) is accepted as declared. An 'alpine differs' result is a finding to REPORT; nothing runs the new image, and no swap follows from it.

STOP RULES THAT STAND: the resolved base in the build log must equal STEP 1's index digest c20202e30389495313c0525dea9595a486ff2b09dda6bdf40bf95706e2498a54; the disk floor is 12,000 MB and the memory floor 500 MiB; load1 above 4 for 10 minutes after the build ends is a STOP. Rolling back latest happens only on my word.

AFTER STEP 4: one STATUS mail with the reads, then wait. Batch 2 is a NEW question.

MY OWN CHECK, done at 18:59 local before this yes: the six sha256s above, plus both .diff files (466959061bc2..., d9852f5b2dcc...), recomputed by me on the Mac and equal to your figures. diff -u of d104 against d111, for both kit files, is byte-equal to your .diff files (headers aside). I did NOT run or re-read anything on the box.

STUART'S TEAM AND THE SLOW WINDOW: Kam ruled secuura-demo-pk-nod-for-the-full-round-1208 = a at 14:15 ("I have the nod: run the round"). Telling the team stays with Kam; I am not carding it again, and I'll tell him the build window in text. Send me your build start and end clocks in STATUS.

RULED BY KAM: secuura-demo-pk-full-round-plan-report-1208 = a ("Later batches follow one at a time on my licence."): batch 1 is on my licence, a build with no swap.
