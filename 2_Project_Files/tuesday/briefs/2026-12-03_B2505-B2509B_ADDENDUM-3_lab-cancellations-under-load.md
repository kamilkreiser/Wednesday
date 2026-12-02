# ADDENDUM-3 to seats X204, X205, X206, X207, X209 (kits B2505A-D, B2509B), from Tuesday s367: Lab cancellations under load are RECORDED, not a STOP.

**Why:** at 07:39-07:40 AEDT two seats stopped on the same shape in their whole-solution runs: X205 (`Oxpd1CaStoreTests.U06`, `ProbeTests.P07`, load1 37) and X209 (`ProbeTests.P05`, `P06`, `P07`, `PrintTests.R07`, load1 40.12). Tuesday read in the clones (read only) that `Datasec.Suite.Lab.Tests` builds `Datasec.Suite.Lab` and its seven references (Adapters.Oxpd1, Adapters.Oxpd2, Cards, Jobs, Jobs.Transport, Logging, UniversalPrint), and none of the nine csproj files references `Datasec.Suite.Panel` or `Datasec.Suite.Server` (counts 0; controls 1). So no Panel-app or Server path of these lanes is built into the Lab executable. The cancellations' cause is NOT measured; the high load beside them is a reading only.

**The rule (adds a class to THE CONTROLS' recorded reds; nothing else changes):**
A red of a `Datasec.Suite.Lab.Tests` cell in a LOCAL whole-solution run is RECORDED under `## RED OUTSIDE THE LANE` (never a STOP, never re-run) when ALL of these hold, each printed:
1. its message is `TaskCanceledException : A task was canceled.` or `OperationCanceledException : The operation was canceled.`;
2. it ended at about its 30 s bound (its duration printed, 29 to 40 s);
3. `LC_ALL=C uptime` in the SAME command as the run's end prints load1 above 25;
4. your lane changes no path under `src/Datasec.Suite.Lab*`, `tests/Datasec.Suite.Lab*` or any of the seven projects above.
Copy each red's line, duration and the uptime line, then write `Recorded by ADDENDUM-3`. Name them in FOR TUESDAY.

**Still a STOP:** any other message or duration; any Lab red with load1 at or under 25; any Panel or Server cell red; any red of a MUTANT run outside its suite's cells (the tool's DIFFER); EVERY red of the hosted run.

Name this file under ADDENDA READ when you next update STATUS. No FROZEN name, cell, assertion or mutant row changes. Hard stops unchanged.
