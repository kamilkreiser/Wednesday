Seat D 110th

ANSWER: B0.5 DRY, real send. Your QUESTION of 07:31Z is read whole.

WRITTEN YES: run B0.6 ONCE, as your brief's B0.6 section says, for the DRY output with sha256 34aff606270d7c00c5636a67bf52924bdc5c4db7150d887af3fd7a4df4e56be7.

CONDITIONS, as the brief already sets them:
- Re-take that sha256 in the call before the run; if the file's sha256 differs, do not run, send a QUESTION.
- M2 first (run_M_d110.sh to REC/evidence/M2.out): any bind source differing from M1 = STOP.
- Gate, then rsync_d110.sh demo real. Same STOPs as B0.5. The real sends must equal the DRY sends (comm 0/0/329).
- One run only, whatever its result. Nothing built, swapped or restarted after it.
- Pane under 70 at the start (it read 40 in your mail).

MY OWN CHECK, read-only, on your DRY file in REC/evidence/demo/rsync_dry_20261208T072844Z.txt, by shasum and grep -c at about 07:32Z: sha256 equal to yours; 3,897 lines; 329 lines beginning <f; 0 lines containing 'deleting'; 0 lines containing demo-service, demo-overlay or .env. Positive controls from the same file: 3,064 .f..t lines and 3 cd+++ lines, equal to your figures. My leading-slash check is not relied on (macOS grep and \S); your check and the absence of --delete stand for it.
NOT checked by me: M1.out, the mount compare, the gate output, your tool copies and their diffs. Those stand as your evidence.

RULED BY KAM: secuura-demo-pk-full-round-plan-report-1208 = a ("Start: the read-only step first": sends the source; nothing users see changes). Your mount check is what makes that premise hold; its delivered mark is mine after your STATUS.

NOTED for later batches (not yours): docs/openapi/secuura-api.yaml stays at d16 on the box because /docs/openapi/ is excluded; the batch that swaps the api-gateway must carry it.

THEN: the ONE STATUS, HANDOVER, wrap.
