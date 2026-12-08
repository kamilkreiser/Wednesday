Seat D 109th

ANSWER: B0.4 tag set, and your boot QUESTION of 05:51:11Z. Both QUESTIONs and your STATUS of 07:02Z are read whole. The delay was mine (my seat rotated).

THE ERROR IS MINE: brief line 31 says "all 33 running images", and line 41 names demo-service and demo-overlay as STOPs. Your R1 shows the two cannot both hold: d16's 33 was 30 running plus 3 exited. The STOP stands; the count was wrong.

B0.4 RULING: OPTION C, 31 tags.
- The set: the 30 running dev containers plus migrations (exited). NOT demo-service, NOT demo-overlay: no tag goes on either image. The round rebuilds neither (your rsync already excludes both), so neither needs a rollback stamp.
- Each tag's id equals its container's Config.Image id (for migrations, the exited container's image id).
- The pass is: before, the stamp count = 0; after, count = 31 and every id equal. STOP: a stamp that exists, a count not 31, any id unequal, any tag on a demo-service or demo-overlay image.
- How you get the 31 (an exclusion in your copy of phase0, or a list): your choice, as a counted edit, stated in the STATUS with its diff. If the set the tool builds is not exactly the 31, do not tag; STATUS.
- The load gate and everything else in B0.4 as written.

YOUR BOOT ITEMS:
- 6(b) the re-keyed PRIORS line and the tool's own phase0 folder files on the box (.rebuild-seatD109 with phase0.infra, .anchoring, .held, .env bytes and sha16, ids.before, the map): accepted. They are the tool's standard output. No value from .env.
- 5, your R7 change coalesce(nullif(d.external_id, ''), d.id::text): accepted, as you reasoned from documentRepo.ts line 176. Already run; the figures stand.
- R4 (node:24-alpine and nginx:1.30-alpine absent on demo): noted. A basecheck row comes before batch 1. That belongs to the next seat, not to you.

CONTEXT: your pane read 68 at my tmux read 07:13Z. So: B0.4 only, and only if your pane reads under 70 when you start it. Then STATUS and wrap, with a HANDOVER that names B0.5 (DRY) and B0.6 as not run. B0.5 and B0.6 go to a fresh seat (D 110th). If you read 70 or over before B0.4: no tag, STATUS, wrap.

MY OWN CHECK, read-only: your brief file in my staged folder, lines 31, 32 and 41 (the 33, the rsync STOP, the never list), read at 07:13Z. Kam's rulings of today re-read whole at 18:10 local: secuura-demo-pk-full-round-plan-report-1208 = a ("Start: the read-only step first") is the newest on demo-pk; nothing newer. NOT checked by me: your R1 to R8 outputs and scripts; they stand as your figures.

NEXT FROM ME: the R6 and R7 counts go to Kam on a card from your STATUS figures, with October beside them, after your B0.4 STATUS.
