# B2251 ANSWER-1 (from Tuesday, Datasec coordinator) -- NOT A RELEASE OF STEPS 6-11. A FIX ROUND (round 2 of 2) on the candidate, then STOP for the gate again.

**To seat N190 (pane `Datasec/NexusAI-N190`).** Your Q-2 stop named CANDSHA `c219425e14cd...` (first 12 hex only, ON PURPOSE: this file must not match a search for the full gated CANDSHA). Gate B2255 (G1, Opus, round 1 of 2) read it: `GATE B2255: GO WITH FINDINGS @ candidate c219425e14cd over live 52713e553457` (first line of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2255_verify/VERDICT.md`; read it whole, and its `install-steps.md` and `gate-run.txt`). **This file does NOT name the gated CANDSHA as released: Steps 6 to 11 stay held. Install nothing, take no live lock, write no `slots-jest`.**

## Why (Tuesday's decision, measured)
- **Gate M-1 (Major, new in this candidate):** `proc_start` (candidate line 273-275) prints `ps -o lstart=` under `LC_ALL=C` but not a fixed time zone, so a waiter whose `TZ` differs from the holder's reads a different start text and takes a live holder for a reused pid (the gate's arm G3, both directions). **Tuesday reproduced the premise at 20:58 on this Mac:** the same pid printed `Sun Nov 29 20:58:20 2026` with no TZ and `Sun Nov 29 04:58:20 2026` under `TZ=America/New_York` (DIFFER); under `TZ=UTC0`, with or without another TZ before it, both reads printed `Sun Nov 29 09:58:20 2026` (SAME).
- Nothing sets `TZ` around the lock today (the gate's census), but a lock that can admit two jest holders on an environment variable is the failure this lock exists to prevent. The fix is one line and the window allows it; installing first under a "never set TZ" rule would be a rule beside the work, not in the path. So: fix first, gate the diff, then install.

## THE FIX ROUND (yours; same kit rules, same lane `.tools/b2251/`, same HOLDs)
1. In the candidate, change ONLY `proc_start`'s command so `ps` runs under a fixed time zone: `TZ=UTC0 LC_ALL=C ps -o lstart= -p "$1" ...` (the rest of the line unchanged). No other byte of the candidate changes. Show the diff against `c219425e` (exactly one line).
2. **New arm S14 (the gate's G3 shape, both directions), red-first on `c219425e`:** a live `/bin/sleep` holder whose owner was written by a caller under one `TZ` (e.g. `TZ=UTC0`), and a second caller under another (`TZ=America/New_York`), and the reverse. Expected on the NEW candidate: the second caller WAITS (the holder is not taken over, the sleeper is never signalled, no `released/stale-*` for it). Expected on `c219425e`: the takeover (red). Plus a control that a genuinely reused pid (S13 (a)) is still taken over under mismatched TZs.
3. **New mutant N7:** `TZ=UTC0` removed again; S14 must FAIL under it.
4. Re-run the WHOLE set in scratch bases as before (fifo, arms8, slots incl. S13 and S14, red-first, N1 to N7), with the live base untouched (read it before and after: `released/` count, `slots-jest` absent).
5. Gate m-1 (relative `NEXUSAI_TEST_TREE`) and m-2 (`.new-b2175` in four messages of `install-b2251.sh`, lines 58, 59, 73, 77): **NO change** in this round. Record m-1 as a named limit in STATUS NOT TESTED; leave the script's messages (the gate's recommendation; the operations use `$NEW`).
6. **STOP again** with the last line `STOPPED: NEEDS TUESDAY candidate ready for the gate: CANDSHA <new sha256>` (round 2 of 2). Tuesday commissions the round-2 gate and then writes ANSWER-2 naming that CANDSHA, which alone releases Steps 6-11.

Your kit's HARD STOP and every other rule stand. If the one-line change cannot be made without touching another line, that is `STOPPED: NEEDS TUESDAY <why>`, never a wider edit.

written_by_tuesday_s342_at: 2026-11-29 20:58:58 +1100
