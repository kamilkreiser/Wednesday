# B2232 PROPOSAL (a drafted change, NOT a kit to run now): the counting runner's stale-holder rule, runner v3

Drafted 2026-11-29 by the B2232 read-only drafter (Opus) for Tuesday s339; first `date` 13:01:16 AEDT. **Tuesday decides whether to adopt it.** Nothing here was run under `<project>` (`/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`); every run below used a scratch `HEAVY_LOCK_ROOT` under `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s339/d2232`. Marks as in the kits: MEASURED (printed by the instrument named), DERIVED (source reading), UNMEASURED.

## The problem (MEASURED 13:01 to 13:15)
- The counting runner B2172 (`fleet/state/s335/d2172/heavy.py`, sha256 `89223aca309c11b228f99460c5209167840b45483281eb3c05f7b7e94bca3e5d`) releases a slot only in its own `finally` (`shutil.move(held, dst)`, line 300). A runner killed so that `finally` never runs (SIGKILL, a killed shell) leaves its slot folder held forever. It has no test of the holder: `grep -n -i -E 'stale|os\.kill|alive|dead|ESRCH'` prints 5 lines (134, 140, 153, 156, 161), all the time-out kill path (`group_alive`, `os.killpg`).
- Live instance: `<project>/.tools/wave1-heavy.lock.d` held since 12:05:13 by gate B2224's runner pid 36769, which `os.kill(36769, 0)` reports gone (ProcessLookupError); `lsof +D` lists nothing.
- **Two costs, both in `g2224/logs/gate.log`:** (1) seven of the gate's jobs were refused `checkout busy` at 12:16:06, because the dead holder's `cwd` line names the gate's clone (`checkout_busy`, lines 102 to 120); (2) every later job runs on ONE slot and, because slot 1 counts as held, pays the slot-2 rule (two load reads 120 s apart, under 24) instead of the slot-1 rule: for example `mb-gD1SubmitCatchDropped` waited 12:16:26 to 12:23:26 (10 waits) for slot 2.
- Until v3 (or a seat like X118, kit B2232) acts, nobody frees it: Tuesday's path guard refuses a move inside `<project>`.

## The rule (v3)
On whenever `heavy-slots` >= 2 or `heavy-light-projects` exists (the absent-file path stays the canonical runner exactly, so no kit on the old behaviour changes). **When:** once before the `checkout busy` check (forced), and while waiting, at most once a minute, whenever any slot is held (`len(free) < SLOTS`), and in the light-project wait. **What:** every top-level folder of the lock root matching the runner's own held-name pattern (`wave1-heavy\.lock\.d(\.\d+)?|wave1-proj-.+\.lock\.d`). **The tests, in the runner's own process (the same three the commission names, plus one):**
1. the owner pid is dead: `os.kill(pid, 0)` raises ProcessLookupError; **or** it is alive but its start time (`ps -o lstart`, `LC_ALL=C`) is LATER than owner line 1's clock (a reused pid: the holder wrote that clock while alive, so any process started after it is not the holder); PermissionError counts as alive;
2. `/usr/sbin/lsof +D <folder>` lists nothing (rc 1, empty stdout and stderr; anything else is a doubt);
3. `owner.txt` is over 600 s old (st_mtime);
4. no process's command line holds the job's recorded program path (or its recorded arguments, 20 characters or more, for a bare `dotnet`/`codeql`): the job runs in its own session (`start_new_session=True`, line 284), so it can outlive its runner and still load the machine.

**The move:** inode and owner bytes re-read immediately before `os.rename(folder, <lane>/_quarantine/locks/<name>.stale-<pid>-<YYYYmmdd-HHMMSS>)` (the acting runner's OWN lane, as the commission asks; same filesystem when the lane is under `<project>/.tools`, DERIVED: a lane elsewhere makes `os.rename` fail with EXDEV, caught, nothing moved, the folder kept); a target that exists or any OSError: skip (another runner moved or took it first). After the move the moved `owner.txt` is compared with the bytes tested; a mismatch is renamed back and logged `STALE-RACE`. **Log line (gate.log), naming the dead pid:** `<time> <label> STALE <name>: dead pid <pid> (<ProcessLookupError | reused: ...>) moved to <dst>`, and the same `STALE ...` line on stdout. A folder kept for a doubt (not for a live holder) logs `<time> <label> SUSPECT <name>: <why>` once per reason. A live holder is never moved and never logged.

## The code (scratch, for review; never copied into a kit until Tuesday adopts it)
| File | sha256 (MEASURED by `shasum -a 256`) | Role |
|---|---|---|
| `<d>/runner-v3/heavy.py` | `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28` | v3, 427 lines |
| `<d>/runner-v3/heavy-v2-to-v3.diff` | `bd682d64b05b895daf9e346a38c41bda870389514c30fa8f062f75adef44e016` | `diff -u` v2 to v3: 115 changed lines, 1 removed (the docstring's first line); the rest added |
| `<d>/runner-v3/test_stale_v3.py` | `f84c879f666cbaed171e13461ffb0d7403a3c85bf3b4dec78fc783463b277360` | the stale-holder selftest arms |
New functions (`grep -n` over v3): `_alive` 187, `_started` 197, `_needle` 206, `stale_test` 217, `sweep` 253; calls at 298 (forced, before `checkout_busy`), 333 (counting loop), 367 (light-project loop). No other v2 line changed (the diff).

## The selftest arms (MEASURED, `<d>/gen/v3arms.out`, 13:09:20 to 13:10:10)
Each arm: scratch lock root, `heavy-slots` = 2, a load file reading 1.00, `HEAVY_TEST_GAP=1`, job `/bin/sleep 1`, planted `owner.txt` backdated by `os.utime`.
| Arm | Planted | v3 result | v2 `89223aca` (CONTROL) |
|---|---|---|---|
| live | both slots held by live runner-named processes, old owner | **no move**, still waiting at 8 s | same |
| dead | slot 1 dead pid, 700 s old; slot 2 live | **moved** to `lane/_quarantine/locks/wave1-heavy.lock.d.stale-<pid>-*`, `STALE ... dead pid <pid> (ProcessLookupError)` in gate.log, job rc 0, slot 2 untouched | waits (no release) |
| busy | slot 1 dead, its `cwd` = this job's checkout; slot 2 free | moved, job rc 0 | exit 96 `BLOCKED: checkout busy` |
| reused | slot 1 pid alive as `/bin/sleep` started AFTER the owner clock (clock 1 h earlier) | moved, `(reused: pid ... started 13:09:33, after the owner clock 12:09:33)` | waits |
| notrunner | slot 1 pid alive as `/bin/sleep` started BEFORE the owner clock | **kept** (the named limit below) | same |
| fresh | slot 1 dead, owner 300 s old | kept, `SUSPECT ... only 300 s old` | same |
| open | slot 1 dead, old, a file held open inside | kept, `SUSPECT ... lsof +D rc 1, 247 bytes listed` | same |
| orphan | slot 1 dead, old, its recorded program still running | kept, `SUSPECT ... still run '/bin/sleep'` | same |
Results: v3 `STALE V3 ARMS: 8 of 8 as required` (rc 0). **Controls that fire:** v2 against the v3 expectations prints `STALE V3 ARMS: FAILED dead busy reused` (rc 1, `<d>/gen/v2ctl-v3expect.out`); v2 against its own expectations (`--expect v2`) prints `8 of 8` (rc 0, `<d>/gen/v2ctl-v2expect.out`), so the arms tell the two runners apart on exactly the three rows the rule changes.

**Regression:** B2172's full harness (`test_heavy.py`, a copy whose only change is its scratch root `D`, `diff` 1 line) run against v3: see `<d>/runner-v3/regress/run.out` (REGRESSION line below, filled from that file).
REGRESSION: PASS. `test_heavy.py` (copy, runner under test `<d>/runner-v3/regress/heavy.py`, sha256 `df9add82...` = v3) ran 13:13:07 to 13:25:26 +1100 (738.8 s), last lines `ALL AS REQUIRED`, `rc=0`; every B2172 proof P1 to P8c passed against v3 (the harness's row label still reads "v2": it names its runner slot, not the file), and every control (today's runner, the slot-rule mutants derived from v3) FAILED as required; "processes left holding the run folder: none" (MEASURED, `<d>/runner-v3/regress/run.out`). So v3 keeps all of v2's proven behaviour; the absent-file path P6 is unchanged.

## What the runner can and cannot tell (named limits)
1. **A reused pid: CAN tell** when the reusing process started after owner line 1's clock (arm `reused`), which every true reuse does, because the holder wrote that clock while it lived (DERIVED). Resolution is one second on both clocks (DERIVED from the formats `%Y-%m-%d %H:%M:%S` and `lstart`); a reuse within the same second as the owner write is not told apart and is kept (safe side).
2. **A live process that is NOT a runner and started before the clock: CANNOT tell** whether it is the holder (arm `notrunner`): kept, no log line (it is treated as alive). Only a wrong owner clock or a foreign writer of `owner.txt` makes this shape; the canonical runner (`31adedc8`) writes the same `| pid N |` field and a clock as its last field (DERIVED, line 72 of `31adedc8`).
3. **An orphan versus a queued live job: CANNOT tell.** Test 4 matches command-line text; another live job (or another runner still waiting) that names the same program path also keeps the dead folder. Safe side: the slot stays held until that job ends; logged `SUSPECT` once.
4. **The race between two sweepers or a sweep and a fresh `mkdir`:** re-check before, compare after, rename back. A window of microseconds remains between the re-check and `os.rename` (DERIVED, not run under contention).
5. **The canonical path (`heavy-slots` absent) gets no rule**, by design: kits still carrying the canonical runner keep their exact behaviour. A dead holder there still needs a seat like X118.
6. **lsof's own reach:** `lsof +D` sees only this user's open files without root (DERIVED from lsof's documentation, UNMEASURED here); a holder under another user is already a PermissionError (alive) in test 1.
7. **Real load and real dotnet under the rule: UNMEASURED** (every arm uses `/bin/sleep`).

## Adoption (Tuesday's, if taken)
1. Re-hash v3 and re-run `test_stale_v3.py` (8 of 8) and its v2 control (FAILED dead busy reused) at the adoption.
2. Name v3's sha256 in the NEXT kits' THE TOOLS table in place of `89223aca`; kits already stamped keep v2 (a mixed fleet is safe: v2 never moves a folder, and v3 moves only a folder no live process holds).
3. Kits carrying v3 add one line to HEAVY: "a `STALE` line in gate.log is the runner releasing a dead holder's slot into your lane's `_quarantine/locks/`; it is not yours to undo."
4. Seat X118's kit (B2232) stays for the canonical path and for the live instance now.

## Questions for Tuesday (each with its default)
- **QP1: adopt v3 for the next kits?** Default: YES after the regression line reads PASS, for kits stamped from now on; no re-stamp of live kits.
- **QP2: the reused-pid move (test 1's second half).** Default ON (arm `reused`). Alternative: OFF, treat any live pid as a holder (what the micro-kit does).
- **QP3: the fourth test (no orphan).** Default ON. Alternative OFF, the commission's three tests only.
- **QP4: 600 s.** Default 600 s (the commission's 10 minutes; the runner writes `owner.txt` before the job starts, so a live job's `owner.txt` ages too, which is why test 1 and test 4 carry the weight, not the age).
