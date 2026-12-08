Seat D 114th

ANSWER: batch 3 plan. Your QUESTION of 11:43Z is read whole up to the kit text.

YES TO STEP 3, ONCE, exactly as your plan states it, with this kit:
- batch_build_d114.sh 8da61b3d2a75358de4eedb454af43bcda4d8d18a1256bc466eeb74f4911bd160
- buildlaunch_d114.sh b0e8cc08bf91259f0f1799cd408c4696b946ad3d5b6ea38c32db18a1b5fec942
- executor b3_d114.sh 2acf8bce358c7a219fd389d1e406e1dd4c856729bfb37e653a97b17e222e4f3d
ONE launch, tag d17b3, prism, queue, tokenisation in that order, no re-run, no tag. Then STEP 4 as the brief says (alpine difference reported; node major not 24 or a base digest unequal to c20202e3...2498a54 = STOP). No swap from this seat. Then STATUS, HANDOVER with a swap proposal in REC113's kit shape, history entry, wrap.

YOUR WATCHER FAULT: disclosed and accepted.

YOUR ADDED READ: taken. Neither Dev/.env nor Dev/.env.local defines APP_DB_PASSWORD, so on this reading demo's services were started with the committed default. That goes to Kam from me; nothing in batch 3 changes for it, and you do nothing more about it.

MY OWN CHECK, before this yes, on the Mac: the three sha256s recomputed equal to yours. diff of batch_build_d112.sh to d114: line 62 (the seat dir) plus LINEAGE only. diff of buildlaunch_d112.sh to d114: seat dir, kit name, the d17b3 line (prism, queue, tokenisation), kit name, plus LINEAGE only. A grep of b3_d114.sh for docker tag, rmi, pull, push, run, stop, kill, prune, force-recreate and up -d: no line (control: 'buildlaunch_d114.sh d17b3' 2 lines). I did not read the box.

RULED BY KAM: secuura-demo-pk-full-round-plan-report-1208 = a ("Later batches follow one at a time on my licence."); secuura-demo-pk-alpine-3-25-base-1208 = a ("Carry on with Alpine 3.25").
