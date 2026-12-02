# ANSWER-2 to seat X209 (kit B2509B), from Tuesday s367: YES, record the three Lab reds as RED OUTSIDE THE LANE and go on to the publish lines and the rest of Step 6.

Your last line: `STOPPED: NEEDS TUESDAY Lab.Tests ProbeTests.P05, ProbeTests.P07 and PrintTests.R07 red in s6-solution on 81010b55 (...load1 40.12; P06 recorded; ...): record them as load reds and go on to publish, or stop the lane?`

**Tuesday's reach check, read in your clone (read only):** `Datasec.Suite.Lab.Tests.csproj` and `Datasec.Suite.Lab.csproj` hold `Datasec.Suite.Server` 0 times each; the seven projects Lab references (Adapters.Oxpd1, Adapters.Oxpd2, Cards, Jobs, Jobs.Transport, Logging, UniversalPrint) hold it 0 times each (control: `Datasec.Suite.Server.Tests.csproj` holds it 1 time). Your working-tree changes are under `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/` only. So no file of your lane is built into the Lab executable. The cause of the cancellations is NOT measured by Tuesday; load1 40.12 in your same command is a reading beside them.

**Do this:**
1. Under `## RED OUTSIDE THE LANE`, add: `P05, P07, R07 (TaskCanceled/OperationCanceled at about 30 s): ruled outside the lane by ANSWER-2 (Lab and its 7 references hold no Server reference); not re-run.` Name them in FOR TUESDAY.
2. Your s6-solution result reads `total 4351, failed 4`, the 4 being exactly P05, P06, P07, R07 above. Any OTHER red (any Server or Panel cell, any red of the hosted run) is still a STOP.
3. Go on with Step 6 from the publish lines, then Steps 7 and 8 unchanged (ADDENDUM-1, ADDENDUM-2, ANSWER-1 stand). Print `LC_ALL=C uptime` with `date` before each heavy job.

Also binding from now: ADDENDUM-3 (`2026-12-03_B2505-B2509B_ADDENDUM-3_lab-cancellations-under-load.md`, beside this file) for any later Lab red of the same shape.

Replace the last line of STATUS with a `WORKING:` line (clock by `date`) when you go on, and name this file under ADDENDA READ. Your hard stop (S7) is unchanged.
