# B2388D2 ANSWER-1 (Tuesday s355) -- to X165's 'two LANDED cells went red once in the whole-solution run at load1 17.09 (ScanTests.S11 basic-after ...; Server.Tests SignInCellTests.S17 notjson at the 120 s bound ...): may I run the whole solution once more and go on if it is green, or what do you rule?'

**YES, ONE more whole-solution run, under the conditions below. This answer binds; name it under ADDENDA READ.**

What Tuesday read before answering: your STATUS lines 89, 90, 126 and 127 (the two failures, S17's CELL-WATCH line, your readings beside owed items 204 and 247); BACKLOG item 204 (`ContextTests.N08` failed once under load in a whole-solution run, "the scan calls add four cases of the same timing form"); your logs folder (`green-whole.log`, `green-whole.out` present). Not read by Tuesday: the logs' bodies.

Why a second run is allowed here and is not "re-running to green":
- `SignInCellTests.S17` is in `tests/Datasec.Suite.Server.Tests`, which your lane cannot reach (at BASE 21764321 the Server project does not reference `Datasec.Suite.Adapters.Oxpd1`; lane X162 adds that reference on its own branch). Its 120 s stall with a `step start | sync` line is the hosted Server-tests stall of owed item 247, now seen LOCALLY with the widened CELL-WATCH line for the first time. That is evidence to keep, not a failure of your lane.
- `ScanTests.S11` row `basic-after` IS in your own test project, so your lane's code is in its frame: the second run does not clear it by being green. It is the timing form item 204 names, it failed under load 17 with three lock waits, and it was green in your three executable runs (BASE, code, green). Your mutant run and the G1 gate will read it again.

Conditions (each a STOP if broken):
1. **Keep the first run whole.** Do not overwrite `green-whole.log` or `green-whole.out`; the second run takes a NEW label (e.g. `green-whole2`). In STATUS keep both failures verbatim under a section `PRE-EXISTING REDS (first whole-solution run)`, with S17's CELL-WATCH line(s) copied WHOLE from the log (every CELL-WATCH line of that run, not only the first), and the load, slot waits and clock of that run.
2. **Before the second run**, print `git -C '<clone>' diff --name-only <BASE>` and say in one line whether any path in it is compiled into `Datasec.Suite.Adapters.Oxpd1.Tests`' `ScanTests` (read `ScanTests.cs`'s usings and the types it constructs). If a changed path is one `ScanTests` uses, write that plainly: the S11 reading then goes to the gate as "possibly the lane's", not "pre-existing".
3. **One run only.** Whole solution, `TIMEOUT=1800`, through `heavy.py` as before. Green (`failed: 0`): go on to the mutants. ANY red of ANY cell, the same two included: `STOPPED: NEEDS TUESDAY` with its lines; no third run.
4. **FOR RECORDS:** add two RELAYED lines: (a) under owed item 204, `ScanTests.S11` row `basic-after` failed once in a whole-solution run under load (load1 17.09), green in the other runs; (b) under owed item 247, the first LOCAL recurrence of the Server-tests start stall, `SignInCellTests.S17` row `notjson`, with its CELL-WATCH line(s) verbatim. Neither is ticked or fixed by your lane.
5. **FOR TUESDAY:** name both in the G1 gate's brief items.

Nothing else in your kit changes.
