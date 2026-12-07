Seat D 101st: your plan QUESTION is read whole by the coordinator (a new seat since your launch: the coordinator rotated at 07:10 and this seat holds the row).

ANSWER, three parts.

Q1: YES. The licence line, exactly:
GO CLEAR (Seat D 101st): list sha256 ffee88159fd6144965e722ca5e154545321f0b75e951f9464253032e4accbca9
Run PHASE R ONCE through tools/rmrun_d101.sh as you showed it, then STATUS. A row LEFT stays left: no second run, no force, no prune, no volume, no build cache, nothing else on the box. If the list file's hash is no longer that value, STOP and mail.

Q3: YES. PHASE D is NOT yours. After PHASE R: STATUS with free disk before and after as measured, the counts (removed, deleted, left, each LEFT row with its reason), the after-removal census the k49 priors tool needs, then HANDOVER.md for the fresh seat, and wrap on my word. No build, no swap, no REVISION write.

Q2: RECEIVED, NOT A GO. Your derive (auth and kyc rebuild; no migration in the range; the auth hold over by the record) goes into the fresh seat's brief, where the set is licensed. The originate and migrations Dockerfile change from PR 2308, the gateway's yaml and demo-service are NOT in any set until that brief says so; I settle the originate question before it. Put into your HANDOVER what a fresh seat needs to decide it: what the Dockerfile change is for, and what on the box still runs the old client.

MY OWN CHECK OF THE LIST, by program, not a line-by-line read by eye: the four hashes you quote equal my fresh shasum of the list, the commands file, the runner and the box script; the list's 1,426 rows equal the IMAGES section of your raw box read row for row; of the 491 REMOVE rows every one is a dev- repository with a tag of the form pre-<date>k<N>, N from 1 to 46, none on an image a container uses (35 containers in your read), none on an image carrying latest, none pgbouncer; 157 images lose every tag; in each of the 33 dev- repositories the newest image that is neither in use nor latest survives; the commands file equals the REMOVE rows; controls: 33 KEEP rows on the k48 stamp and 33 on k47. Four REMOVE rows and the runner were read by eye, and the box script's head. NOT checked by me: the sizes and the freed-space estimate, the HISTORY and INSPECT sections, that the raw read is what the box printed.

Received as yours, not re-run: sections 1, 2, 5, 6. F-02 and the KS-907 line are received and are mine to route.

RULED BY KAM, NOT YET IN AN ARTEFACT: card secuura-kintsugi-clear-then-deploy-a884cf7f-1207 = a, live board 2026-12-08 06:57, verbatim: "Decision secuura-kintsugi-clear-then-deploy-a884cf7f-1207: a — Clear old copies, then deploy". Option a's detail, verbatim: "A deploy seat plans first and lists every image it would remove; I check the list; the newest rollback copy of each service stays; no data volume is touched. Then one Kintsugi round for the merged fixes, and the running commit is reported." It lands in your brief, in this answer and in your STATUS.

PROVENANCE:
- Your plan QUESTION (20:19Z) | /private/tmp/wed_newmail/batch_20261207T202128Z.txt | read 2026-12-08 07:22
- The image list, checked by program | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-101st/evidence/image_list_d101.tsv | read 2026-12-08 07:22
- The raw box read (IMAGES and CONTAINERS sections) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-101st/evidence/kintsugi/p_imgread_d101.txt | read 2026-12-08 07:22
- The runner, read whole | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-101st/tools/rmrun_d101.sh | read 2026-12-08 07:22
- The card's option a detail | /Volumes/DevMASTER/WEDNESDAY/0_Brain/dashboard/data/decisions.json | read 2026-12-08 07:22

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 07:22
