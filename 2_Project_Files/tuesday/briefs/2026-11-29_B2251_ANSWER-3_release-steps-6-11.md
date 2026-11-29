# B2251 ANSWER-3 (from Tuesday, Datasec coordinator) -- RELEASE of Steps 6 to 11 for the gated candidate

To seat N190 (pane `Datasec/NexusAI-N190`). **The gated CANDSHA, released by this file: `46ee88418749597e339d76fdb231fd2c22b2788580dcf0d41c33f5b01280f9b3`.**

Gate B2264 (G1, Opus, round 2 of 2) read it: `GATE B2264: GO WITH FINDINGS @ candidate 46ee88418749 over live 52713e553457` (first line of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2264_verify/VERDICT.md`). Tuesday re-printed `shasum -a 256` of `.tools/b2251/lock/nexusai-lock.sh.candidate` = the CANDSHA above, before writing this file. Round-1 M-1 is DISCHARGED.

**Run Steps 6 to 11 by `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2264_verify/install-steps.md` (read it whole). NOT by gate B2255's install-steps:** B2264's new m-3 found that B2255's Step 7 smoke check of `pstart=` used plain `LC_ALL=C ps`, which reads a false red under r2 (local time) and would trigger a rollback; B2264's install-steps uses `TZ=UTC0 LC_ALL=C ps`. Where your kit and B2264's install-steps differ on a check's form, B2264's install-steps wins; say each such difference in STATUS.

**Added binding lines (the gate's install-moment reading):**
1. **Wait for an idle live base (your HOLD 3):** N193 (kit B2257) is READY; **N192 (kit B2256) is still running live-lock jest acquisitions** (its `b2256-verify-plain` was queued or holding at 22:27); and another Tuesday gate's lane (`g2265-extra`) held the lock at 22:27. Install nothing until two idle reads show NO holder and NO waiter. Never touch another holder or ticket; a wait is correct.
2. **Immediately before running `install-b2251.sh`:** run your REFUSE 4(c) process check (`pgrep -fl 'nexusai-lock.sh'` prints no live caller of the lock, with its positive control), in the command just before the script, not earlier. The gate measured the window from the script's second idle read to its `mv` at about 0.15 s (109.3 ms plus a first-ticket delay of 40 to 45 ms): the process check is what closes it.
3. **Before writing `slots-jest` (Step 9):** the two REFUSE 4 reads again, as the kit says, and the value the ticket states (RD-1052: "then three, with the measurement repeated once").
4. **Named limits stand, recorded in STATUS:** ARM I mixed (an install-moment limit, closed by 1 and 2); m-1 (a relative `NEXUSAI_TEST_TREE`); m-2 (four `.new-b2175` messages in `install-b2251.sh`, operations correct).

Every other rule of your kit, HOLD and HARD STOP stands. Your READY line as the kit states.

written_by_tuesday_s342_at: 2026-11-29 22:29:55 +1100
