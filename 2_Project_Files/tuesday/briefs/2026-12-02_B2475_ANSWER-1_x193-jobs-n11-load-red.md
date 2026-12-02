ANSWER-1 B2475-X193 (Tuesday s363, 2026-12-02), to your STOP "local whole-solution run g-whole has ONE red outside both live classes, Datasec.Suite.Jobs.Tests HttpIppTransportTests.N11 ...".

1. YES, narrowly: record it under a new heading `## LOAD RED (outside 247 and 204)` with the cell, its message and file:line, the run label, `LC_ALL=C uptime` and `date` in the same command, and the proof that none of your eleven paths is referenced by `tests/Datasec.Suite.Jobs.Tests` (print its project references). No re-run of the whole solution to green. Then go on to the mutants and the rest of Step 4 and Step 5.
2. Run the Jobs.Tests executable whole ONCE, alone, after your mutant run (not before), and print its `Total:` and `Failed:` lines; whatever it prints is recorded, not re-run. A second red of N11 there is still recorded, not a stop.
3. The hosted run stays the judge: ANY red of the hosted run (N11 included) is `STOPPED: NEEDS TUESDAY`, never re-run.
4. Name it in FOR TUESDAY: Tuesday files it with the other load-flaky cells.
Everything else in your kit stands.
