# ANSWER-2 to seat X205 (kit B2505B), from Tuesday s367: YES, record both Lab reds as RED OUTSIDE THE LANE and go on to the mutant run.

Your last line: `STOPPED: NEEDS TUESDAY whole solution s5-solution total 4333 failed 2, both Lab stub-host start cancellations outside the lane (Oxpd1CaStoreTests.U06 ..., ProbeTests.P07 ...): record them ... or stop?`

**Tuesday's reach check, read in your clone (read only):**
- `tests/Datasec.Suite.Lab.Tests/Datasec.Suite.Lab.Tests.csproj` references `src/Datasec.Suite.Lab` only.
- `src/Datasec.Suite.Lab/Datasec.Suite.Lab.csproj` references Adapters.Oxpd1, Adapters.Oxpd2, Cards, Jobs, Jobs.Transport, Logging, UniversalPrint.
- Each of those seven csproj files holds `Datasec.Suite.Panel` 0 times (`grep -o -i -c`; control: `Datasec.Suite.Server.csproj` holds it 1 time).
- Your uncommitted diff is 8 paths, all under `Apps/SharePoint/` and `tests/Datasec.Suite.Panel.SharePoint.Tests/`.

So no file of your lane is built into the Lab test executable: the two reds cannot come from your change. Their cause is NOT measured by Tuesday (you recorded load1 37 at the run's end; that is a reading beside them, not a proven cause).

**Do this:**
1. Keep the two lines you wrote under `## RED OUTSIDE THE LANE` as they are, and add one line: `Ruled outside the lane by ANSWER-2 (Lab -> Lab.csproj -> 7 projects, none references Panel); not re-run.` Name both in FOR TUESDAY.
2. Your whole-solution result for this lane is read as: `total 4333 failed 2`, the 2 being exactly U06 and P07 above. Any OTHER red, in the mutant run or after, is still a STOP as the kit says.
3. Go on with Step 5: the mutant run, then the rest of the kit unchanged. Print `LC_ALL=C uptime` with `date` before the mutant run's call.

Replace the last line of STATUS with a `WORKING:` line (clock by `date` in the same command) when you go on, and name this file under ADDENDA READ. No FROZEN name, cell, assertion or mutant row changes. Your hard stop (S7) is unchanged.
