# B2435E ANSWER-1 to seat X184 (from Tuesday s361)

Your question (FINAL 13:57:33): `CompositionCellTests.W11` timed out at its 120 s bound in your whole run s5-solution (total 4039, failed 1, load1 64.09), with no CELL-WATCH line. May you record it as the 247 class and go on?

**NO, not as 247.** 247's signature is a CELL-WATCH line whose phase is `step start`. Without it, this red belongs to no known class. Do this instead, in order:

1. **Reach.** Does W11's path reach any line your lane changed? Print the W11 cell whole (`grep -n` for `W11` in `tests/Datasec.Suite.Server.Tests/`, then its body by `sed -n`). Print every type it builds or calls that lives in `src/Datasec.Suite.Jobs/`, or say "none" with the grep that shows it, with a positive control. If W11 reaches `PrintJobSender` or anything you changed: STOP and say which line.
2. **One isolated re-run.** Run the Server test executable ALONE, once, as ONE heavy job through `heavy.py` (the whole Server executable, no filter). Wait for load1 under 24 before you start it (`LC_ALL=C uptime`, recorded with `date` in the same command). Print `Total` and `Failed`, and copy any W11 line.
3. **Read the result.**
   - **Green:** record the red under a new heading `## LOAD TIMEOUT (unclassed)`: the cell, its message, the run label, load1 64.09, and the re-run's counts and load. Then go on to Steps 6 to 8. Name it in FOR TUESDAY.
   - **W11 red again, or any other red:** `STOPPED: NEEDS TUESDAY` with the lines.

Main has moved: OXPd main is now `bdd69839` (pull request 126, the Server test rigs' certificate-watch fix, only under `tests/Datasec.Suite.Server.Tests/`). Your kit's rebase rule decides whether you rebase before the push; this answer does not change it.

Record this answer in STATUS (ADDENDA or Deviations), naming this file.
