# Drafter report: Seat D 100th brief (demo-pk disk measure, read only)

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatD100_demo_pk_disk_measure_read_only.md (20,170 bytes; D 99th brief is 20,177). No at-sign; one em-dash, inside Kam's verbatim quote.

## Read whole
D 99th brief; its two ANSWER files; D 99th HANDOVER.md and STATE.md; the two decision cards (store JSON). Only listed/grepped/part-read: L1_readA.out (lines 1-30, 127-135, 167-176, 859-864, greps), history.md, EXPIRING-GRANTS.md line 11, mail/03_status.txt (greps). D 99th kit scripts NOT read. No DECLARED.md and no STATUS file exist in D 99th folder (ls: evidence, mail, tools, HANDOVER.md, STATE.md, _quarantine).

## Identity checks
- grep -i -c 'seat d 100th' history.md = 0; 'seat d 99th' = 1; folder 2026-12-07_seatD-100th does not exist (ls error). Neither output file existed beforehand.

## Figures carried (file:line)
- Free 47,107 MB of 252,864, used 205,742, 82 pct: D99 evidence/L1_readA.out 859-860.
- Memory 3,893 total / 1,620 avail, swap 1,596 of 6,143, load 1.75: same file 862-864.
- Largest earlier round, 34 GB vs free 50,003: history.md line 2676 (D 99th brief cited 2628; the file has shifted, grep: "Predicted d15 idfp ... Free 50,003 MB, against a worst measured cost of 34 GB").
- Floor 12,000 MB: L1_readA.out line 18 (REVISION d16 text); history.md 2001, 14470.
- d16 cost: free 48,038 -> 47,845 MB, no prune: L1_readA.out line 18.
- Build dates: d16 nine on 2026-11-19, 18 others on d15 2026-11-16: HANDOVER line 7; L1_readA.out 127-160.
- 689 dev-* image tags: drafter's count of lines starting dev- from L1_readA.out line 167.
- Four open items: HANDOVER lines 7, 12; L1_readA.out line 98 (20,022 restarts); mail/03_status.txt lines 57, 18.
- 'not found by the drafter': any figure for what a prune would free.
- Grants: EXPIRING-GRANTS.md line 11 holds the RENEWED row: "NOT RENEWED: the DEPLOY grant (given 2026-11-23) stays DEAD."

## Contradictions and unsure points
1. The commission asks for `docker system df` and `-v`. D 99th brief line 39 says the runner's unchanged refusal line refuses the words "docker system" (demo_run_d90.sh line 24); I did not read that line myself. The brief tells the seat to keep the line and raise a narrow-runner or alternative-verbs item in its plan QUESTION. Coordinator should decide.
2. The commission says list EVERY id with one line each: the queue prints 199 ids (the "--undelivered" filter did not narrow it; header line "199 decision(s) [ruled, undelivered, prefix=secuura]"). 199 lines are about 8.8 KB, which forced the brief to drop D 99th's provenance table to stay at or under D 99th's length. Report cannot hold 199 raw lines under 60 lines; the full list is in the brief.
3. Standing card secuura-standing-build-cache-prune-1007 was ruled b (Kintsugi once only); history.md line 7826 says "card 1007 was ruled b, kintsugi only". Brief cites it: no prune licence for demo-pk found. Cards secuura-demo-vm-prune and secuura-demo-disk-retire-old-rollback-sets-1007 appear only as overridden names in a card's prior_rulings list; not read.
4. Item 7 (NOT MEASURED four): D 99th record shows no read-only way without new access (HANDOVER 16-20); brief defaults to NOT MEASURED.
5. D 99th's own status said platform DB was outside its licence; whether a read exists was not checked.
6. Docker data root and `docker builder du` existence not established.

## Raw decision_queue output (first, last, relevant)
Command: bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh list ruled --undelivered secuura
Count line: 199 decision(s) [ruled, undelivered, prefix=secuura]
First: [ruled] secuura-agent-github-identity ... => identity @ 2026-08-26T17:12
Standing: [ruled] secuura-standing-build-cache-prune-1007 ... => b @ 2026-10-08T09:19
Last: [ruled] secuura-demo-pk-what-a-deploy-would-change-1207  Secuura/Blockchain — demo-pk is measured: deploy Singpass there, everything, or nothing yet?  => b @ 2026-12-07T21:11
Preceding two: secuura-ks1882-kyc-issue-route-who-may-call-1207 => b @ 20:14; secuura-ks1690-oauth-refresh-needs-live-session-1207 => a @ 20:14
Full 199 ids: in the brief under RULED BY KAM.
