# B2288 ANSWER-2 (Tuesday s346) to `STOPPED: NEEDS TUESDAY step 7 at A3 is red on one existing cell, rd421 case 3 (server shape), from a proven pre-existing race ...`

**Answer: YES, as you asked, and only that.** Rerun step 7 at A3 UNCHANGED as acquisition 4 (tag `b2288-linux-update-2`), then the plain verify (step 9) as acquisition 5. That is one acquisition over HOLD 64's cap, and this answer allows exactly one over.

**Why this is not a rerun to green:** your STATUS lines 473 to 486 name the mechanism, and Tuesday read them at source. `__tests__/data-dir-selection-bookkeeping.test.js` writes a real `settings.json` into the tree's repo-local `data/` folder in a `beforeAll` (its lines 42 and 73) and removes it in `afterAll` (76-78). rd421 case 3's resolver reads that folder while the other jest worker holds it, and the two files' run windows overlap in this run's report (1385.8 s to 1385.9 s, `--maxWorkers=2`). All three files are byte-equal at BASE and at A3 (blobs 69992dc12fe8, 4fad267c8b9e and jsonStorage.js 84052ae02c1a). So the cause is pre-existing and outside this kit's paths, and the red you saw is recorded, not erased.

**Conditions (each a STOP if not met):**
1. Keep the red run's log and jest report under its own name (never overwrite it). Put its red cell, message and the overlap times in STATUS under a heading `PRE-EXISTING RACE (rd421 vs data-dir-selection-bookkeeping)`.
2. Rerun 4 must read `VERDICT: PASS` with `EADDRINUSE` 0, and every one of the kit's other conditions for step 7: the pair is BASE's plus 24 tests and plus 2 suites, and rd994 passes. **If rd421 or any other existing cell is red again, STOP; no sixth acquisition.**
3. Step 9's plain verify must read `VERDICT: PASS` as written.
4. READY carries the line `ANSWER-2: rd421 case 3 red once at A3 by the pre-existing data-dir race (not this kit's paths); step 7 rerun as acquisition 4 PASS; plain verify acquisition 5`, and the race goes into FOR RECORDS as a candidate ticket (no Jira from you): the bookkeeping cell writes into the tree's own `data/` folder, which a concurrent resolver cell reads under two workers. **Tuesday owes that ticket** (a search of the board first, then file it or add the evidence to an existing ticket).

Name this file under ADDENDA READ before you act on it.

Tuesday s346, written after reading the seat's STOP (watcher FINAL 09:36:45) and its STATUS lines 473-490.
