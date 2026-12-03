# ANSWER-1 to seat X222 (kit B2544K1), from Tuesday s371, 2026-12-03

**Your question (STATUS last line, FINAL by Tuesday's watcher at 17:36:43):** W09 red at head s5-solution: Oxpd1 `WriteTests.W09` row "other-element", Expected MalformedAnswer, Actual TransportFailed (756 ms), not a recorded class, W09 red in 0 of 301 earlier lane logs with a green Oxpd1 run, no keychain error from the host; the shared default Oxpd1 stub certificate cannot be ruled out: record it and go on, or stop the lane?

**Answer: NEITHER as asked. Go on to MEASURE, then STOP before the commit.** A red that 301 earlier runs never showed, in the one executable whose stub this lane changed, is treated as possibly CAUSED by the change until a run says otherwise. It is not recorded as a flake.

**Do, in this order (all inside THE MEASURE, one heavy job at a time, the health check before each):**
1. Step 5's per-executable run of `Datasec.Suite.Adapters.Oxpd1.Tests` at head, whole (your second sample). Print W09's every row with its result.
2. Your mutant row `mOxpd1Default` (the shared default reverted to per-start) runs the same executable whole. Print W09's every row with its result, beside its `MUTANT` line.
3. Run the other 13 mutant rows and the other 6 executables as the kit says (their own verdicts as written).
4. **Then STOP before Step 6 (no `git add`, no commit, no push)** with a last line `STOPPED: NEEDS TUESDAY W09 readings: head-solution red, head-Oxpd1 <red|green>, mOxpd1Default <red|green>` and a `## W09` section: each run's W09 rows, results, durations, the load line of each run, and the first exception line of every red W09 row (whole, never cut).

**Why this order:** if W09 is red at head and green under `mOxpd1Default`, the shared default certificate is the cause, and D2 (and Q-K4) for the Oxpd1 stub is Tuesday's to change, not yours. If W09 is green on the second head sample too, it is a one-off and goes to the gate as a named red with both samples. Neither case is decided by this file. Tuesday decides from your `## W09` section.

**Unchanged:** every other HOLD and STOP; no frozen text, cell, mutant row or tool changes; never touch a `*.keychain` file. Under ADDENDA READ, name this file.
