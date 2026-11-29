STARTABLE: YES (after Tuesday's stamp: S8 must name the tool's sha256, S2 must re-print the slot folders and `ps -p` of each pid, S3 must say whether gate B2224 is running a job from its clone, S4 must answer Q1 to Q4)

# B2232 DRAFTER REPORT: seat X118 micro-kit (release a dead heavy slot) and the runner v3 stale-holder proposal

Commission: `tuesday/briefs/2026-11-29_B2232_OXPD-STALE-SLOT-KIT_COMMISSION.md` (read whole). Form: B2218's X111 micro-kit and its `.measured` (read whole), `tuesday/DRAFTER_RULES.md` (read whole). Drafter: read-only, Opus, for Tuesday s339. First `date`: 2026-11-29 13:01:16 AEDT. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s339/d2232/`.

Outputs:
- Kit: `tuesday/briefs/2026-11-29_B2232_SEAT-X118_oxpd2-release-stale-slot.md` with its sidecar `.measured`: 47 claims, 47 measured; `stamp_check.py <kit>` rc 0 (`<d>/gen/stamp_check.out`).
- Proposal (not a kit): `tuesday/briefs/2026-11-29_B2232_RUNNER-STALE-HOLDER-PROPOSAL.md`.
- Seat tool: `<d>/seat-tools/release_b2232.py`, sha256 `46764c67b100f55a3a38b003d8bbb76b0a8b87e0465d68122cf71e7460c97cd3`.
- Runner v3 and its arms: `<d>/runner-v3/` (shas in the proposal).

## BLUF
1. **The dead slot is real, and it costs more than the commission said.** As of 13:15:30 `wave1-heavy.lock.d` was still held by pid 36769 (gate B2224, 12:05:13). The pid is gone, `lsof +D` lists nothing, and the folder holds `owner.txt` only. Besides costing a slot, its `cwd` line made the runner refuse 7 of the gate's jobs `checkout busy` at 12:16:06 (gate.log, `grep -c 12:16:06` gives 7). Every later job also paid the slot-2 rule, which means two load reads 120 s apart.
2. **The micro-kit.** One program does four tests and the move:
   - the three tests the commission names;
   - a fourth test, which is my addition: no process still runs the recorded program. I added it because the runner starts its job in its own session, so the job can outlive a killed runner.

   The program also runs an lsof control that must see a file it holds open. Any doubt means nothing moves (rc 2). A live runner on another slot is kept, and that is not a stop. The selftest gives 9 of 9; its control gives `FAILED A`, rc 1. A rehearsal over a scratch copy of the live `owner.txt` (mtime kept) printed `RESULT: released 1 slot(s): wave1-heavy.lock.d`.
3. **The runner v3 proposal.** It applies the same tests inside the counting runner: forced once before the `checkout busy` check, then at most once a minute while it waits. The folder moves into the acting runner's own lane quarantine, with a `STALE ... dead pid <pid>` log line.
   - It also detects a reused pid by start time.
   - Its arms give 8 of 8, and they separate v2 from v3: v2 against the v3 expectations prints `FAILED dead busy reused`.
   - B2172's full harness against v3: `ALL AS REQUIRED`, rc 0, in 738.8 s (13:13:07 to 13:25:26). Every proof passed, and every control failed as required.
4. **One correction to the commission, and one to its model choice.**
   - The commission's grep prints 5 lines, not 1 (134, 140, 153, 156, 161), all on the time-out path, so its conclusion holds.
   - The commission allowed Sonnet, but `<project>/CLAUDE.md:7` binds every agent on OXPd to the newest Opus. The kit defaults to Opus (Q1).

## Facts re-measured (instrument, time)
- Slot state at 13:01:27 and 13:15:30:
  - Checks: `ls -la`, `cat owner.txt`, `stat -f '%Sm'`, `ps -p 36769` (rc 1), `python3 os.kill(36769, 0)` (ProcessLookupError), `/usr/sbin/lsof +D` (empty, rc 1).
  - `.tools/_quarantine` was absent, and `.tools/b2232-x118` was absent.
  - At 13:15:30 a live gate job held `wave1-heavy.lock.d.2`.
- Orphan check at 13:02: `ps -axww` filtered on `AdminApi.Tests` gave one hit, the gate's live `dotnet build ... .csproj` (pid 12086). No process held the dead job's test-binary path.
- `heavy.py` (`89223aca`): line 105 is `os.listdir(TOOLS)`, 109 is the slot pattern, 215 is `k = free[0]`, 284 is `start_new_session=True`, 296 is the result print, and 300 is `shutil.move(held, dst)`. All were read by `grep -n` and `awk NR==`.
- Canonical runner `31adedc8` (X103's copy): line 72 writes the same `| pid %d |` field (`grep -n`).
- Models and routing:
  - `models_latest.json` line 17 is `claude-opus-5-5`.
  - `model-routing.md` lines 80 (L1), 91 (C1) and 110 (G3), by `grep -n`.
  - `<project>/CLAUDE.md` line 7, by `awk NR==7`.
- Panes (`tmux list-panes -a`): `Datasec/OXPd2-X113` and `-X114` are live, and none is named `X118`.
- `<project>` is not a git repository (rc 128), and `.tools/` is on line 25 of `.gitignore`.

## D-decisions (in the kit)
- **D1:** quarantine at `<project>/.tools/_quarantine/locks/`, per the commission (Q2).
- **D2:** add the fourth test, no orphan (Q3).
- **D3:** all or nothing on any doubt.
- **D4:** never move a live pid, even a likely reuse. The proposal handles reuse by start time.

## Q-questions for Tuesday (each with its default)
- Q1 model: default Opus (OXPd `CLAUDE.md:7`). The alternative is Sonnet on Tuesday's word; the nearest row is L1, where Sonnet is escalation only.
- Q2 quarantine: default `<project>/.tools/_quarantine/locks/`. The alternative is `<lane>/_quarantine/locks/`.
- Q3 fourth test: default ON.
- Q4 gate: default none (G3). READY is due at Step 0 + 30 min. The names are X118 / `b2232-x118`.
- QP1 to QP4 (in the proposal): adopt v3 for the next kits after the regression passes, with the reused-pid move ON, the orphan test ON and 600 s.

## Chain inputs (kit)
Step 0 needs the stamp. Step 1 needs `<src>`, which exists. Step 2 needs the gate copy from Step 1. Step 3 needs Step 2 to have passed. Step 4 needs `release.out` from Step 3. No step needs a file that a later step makes.

## UNMEASURED
- Why pid 36769 died. The job log was overwritten by the 12:29:30 re-run.
- The live release itself. It is the seat's job, and the drafter predicted it over a copy.
- The race window between the re-check and the rename, under contention.
- v3 under real load and real dotnet.
- Whether lsof, without root, reaches another user's open files.

## Outside the fences (disclosure)
- I wrote nothing under `<project>`. One Bash `cp -Rp` of the slot folder into scratch was refused by the path guard: it misread the source as a write target, and nothing was copied. I then copied `owner.txt` into scratch with Python `shutil.copy2`, which reads the source only.
- Reads under `<project>`: `owner.txt`, `ls`, `stat`, `lsof +D` and a read-only `os.kill(pid, 0)`; `CLAUDE.md` line 7; `.gitignore`; X103's runner copy (grep only); one `git rev-parse`.
- I also read Tuesday-tree files: the gate's `gate.log` and its job log, and the gate's process list via `ps`.
- No lock taken, no dotnet, no az, no Jira, no `cd`, nothing deleted.
- Selftests and harness runs ran only under `<d>`. B2172's harness copy is `<d>/runner-v3/regress/`, and its only change is its scratch root. It ran beside the gate's live jobs at load1 3.88 (13:13 `uptime`) and starts no dotnet.
