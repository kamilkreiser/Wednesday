# B2264 install steps: kit B2251 Steps 6 to 11 (seat N190), for Tuesday's ANSWER-3

Who: seat N190 (`Datasec/NexusAI-N190`) on kit B2251, released ONLY by a Tuesday ANSWER that names the CANDSHA below. Tuesday manages and writes nothing in NexusAI's `session-tools/`.
What: candidate r2 replaces the live lock by ONE atomic rename at an idle base (Step 6). Then the smoke (7), the three-at-once measurement (8), `slots-jest` written as 3 (9, only on `MEASURE2251 PASS`), the live proof (10) and the last look (11). Every step is the kit's text. The ANSWER adds only what is below. This file replaces gate B2255's `install-steps.md` (round 1, CANDSHA `c219425e...`, which is NOT to be installed).

## The gated values (gate B2264, `shasum -a 256`, read at 21:58:56 AEDT and again at the close: see VERDICT.md)
- **CANDSHA (gated, round 2)** `46ee88418749597e339d76fdb231fd2c22b2788580dcf0d41c33f5b01280f9b3`: `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/.tools/b2251/lock/nexusai-lock.sh.candidate`, 572 lines. It is `c219425e` plus ONE line (274, `TZ=UTC0` before `LC_ALL=C ps -o lstart=`).
- **LIVE before** `52713e55345726abc769c4601cc52daf5b5496eab96b346ebacaada300356260`: `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/session-tools/nexusai-lock.sh`, 498 lines, `-rwxr-xr-x 501 20`.
- **Install script** `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/.tools/b2251/install-b2251.sh`, sha256 `b4ece7a1b7e8b1e3fa2e6b2c68e18d156503598f52476249c431339e69060c13` (unchanged since round 1). Read whole by the gate; not run (a scratch copy with only ST and B moved, and two clock lines added, was run in the gate's scratch to time it).
- **LB** `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/session-tools/locks-laptop-1017`. `slots-jest` absent at every gate read.

**If any of these values differs when the seat reads it, the seat STOPs.** A candidate edited after this gate is gated again (the kit's Q-2 stamp). Round 2 was the last round: a further change is Tuesday's call.

## Before Step 6: N192 and N193 finished (Tuesday ANSWER-2's condition)
- **N192 (kit B2256) and N193 (kit B2257) must have finished their live-lock runs.** Read each STATUS last line: `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-11-29_B2256_STATUS.md` and `..._B2257_STATUS.md`. At the gate's close read (22:27:32) B2256 said `WORKING: B2256 step 1` and B2257 said `READY B2257: 741b24b4...`. A `WORKING` line means not finished: HOLD 3 (wait), never take or touch their tickets.
- Their wrappers (`.tools/b2256/run-b2256-*.sh`, `.tools/b2257/run-b2257-*.sh`) each start a NEW `bash <live path>` per call, so a call that starts after the rename runs r2. The gate's census (by open file descriptor, VERDICT section 3) found no process reading any lock copy other than the live path.
- Why it matters for r2 in particular: r2 writes and reads ticket start times in UTC; 52713e55 writes and reads them in local time. A 52713e55 waiter and an r2 waiter that are live at the same moment read each other's live tickets as dead and swap places (arms8 ARM I mixed: the named install-moment limit). No two holders (with `slots-jest` absent both copies test holders by `kill -0` only), but FIFO order is lost while they overlap.

## Steps (the kit's Steps 6-11; the gate's additions are in bold)
6. **Install.** `date`. REFUSE 4 (all three parts, including (c)'s `pgrep`; HOLD 3 on a hit) and `[ ! -e '<LB>/slots-jest' ]`. Then ONE
   `CANDSHA=46ee88418749597e339d76fdb231fd2c22b2788580dcf0d41c33f5b01280f9b3 bash '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/.tools/b2251/install-b2251.sh'`
   not piped, `rc=$?` on the next line. Required lines and read-back: the kit's.
   - **Run REFUSE 4 immediately before the script** (same shell, no other step between). The script's own two idle reads see lock directories and `^[0-9]` tickets only, not processes; REFUSE 4 (c) is the only process check. The gate measured the script's gap from idle read 2 to the `mv` at 109 ms, and a 52713e55 caller files its first ticket about 40 to 45 ms after it starts. So the residue is a caller that starts in a window of about 0.15 s; STATUS's "about one second" overstates it.
   - The four red-path messages that say `.new-b2175` (lines 58, 59, 73, 77) mean `nexusai-lock.sh.new-b2251`. Leave the script as it is (m-2 of round 1, unchanged).
   - A re-run after `STOP: not idle` truncates `logs/install-real.txt` (`: > "$OUT"`). Copy the first attempt's log into STATUS first.
   - The rollback line (HOLD 4) is printed and NOT run on the green path:
     `cp -p '<pre-copy from logs/pre-copy-name.txt>' '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/session-tools/nexusai-lock.sh.new-b2251' && mv -f '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/session-tools/nexusai-lock.sh.new-b2251' '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/session-tools/nexusai-lock.sh'`
     After it, the live sha256 must read `52713e55345726abc769c4601cc52daf5b5496eab96b346ebacaada300356260`. A rollback is itself an install moment in reverse (r2 tickets read by 52713e55): run it only after two idle reads and REFUSE 4, never while a holder or waiter is live (HOLD 4 already says so).
7. **Smoke.** As the kit gives it. Expect `slot=1`, `wslot=unknown`, `tree=/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI` and a `pstart=` line.
   - **CHANGED from round 1: the `pstart=` value is UTC text.** If the seat compares it with `ps`, the instrument is `TZ=UTC0 LC_ALL=C ps -o lstart= -p <pid>` with spaces squeezed. Plain `LC_ALL=C ps` prints local time (AEDT is UTC+11) and will differ by design: that is not a red. If the smoke is too short to read, `pstart=` must at least be non-empty and end in the year.
8. **Measure.** As the kit gives it. Every inner call sets `NEXUSAI_TEST_TREE` to the ABSOLUTE tree path (round-1 m-1, a named limit). The `TZ` rule of round 1 is RETIRED: r2 pins the zone, and S17 proves a holder and head in different zones wait correctly. The seat still sets no `TZ` (nothing needs it).
9. **`slots-jest`.** As the kit gives it, only after `MEASURE2251 PASS`, with REFUSE 4 twice 10 s apart (its (c) `pgrep` included). This is what proves no 52713e55 process survived the install: an old copy records a known `wslot` for a pre-RD-1051 tree and reads r2 tickets as dead, and with three slots it could run beside others.
10. **Live proof.** As the kit gives it.
11. **Last look.** As the kit gives it.

## What the install changes for a seat (with `slots-jest` still absent)
- Who runs when does not change: one jest holder, the same FIFO, `--after`, `--replace`, MERGE-FIRST, stale and ownerless takeover (re-proved by this gate: fifo 7/7, arms8, slots 17/17; VERDICT section 2).
- The owner file gains `tree=` and `pstart=` (UTC text). A holder whose pid answers but whose start text differs is moved aside as stale and never signalled. The caller's `TZ` no longer matters (S17).
- Ticket files now carry `pstart=` in UTC (`Sun Nov 29 11:04:43 2026`, not `22:04:43`). `since=` was already UTC. No reader outside the lock copies parses that field (VERDICT section 4).
- A caller in a pre-RD-1051 tree, or naming a missing folder or a disagreeing number, records `wslot=unknown` with one stderr line; with one slot that changes nothing in who runs when.

## FOR THE FLEET (the READY line's text, plus the gate's)
- The live jest lock's sha256 becomes `46ee88418749597e339d76fdb231fd2c22b2788580dcf0d41c33f5b01280f9b3`. Kits that pin `52713e55...` must change it.
- A jest wrapper exports `NEXUSAI_TEST_TREE=<the ABSOLUTE path of the tree it runs>`; else it runs alone. A bare `NEXUSAI_WORKTREE_SLOT` with no tree is trusted as declared (round-1 I-1): B2256's three wrappers declare 14, 2, 2 that way today (2 matches its verify tree's computed slot).
- A test harness that PLANTS a "live" ticket or owner must write its `pstart=` with `TZ=UTC0 LC_ALL=C ps -o lstart=`. The older harnesses (`session-tools/nexusai-lock-fifo-arms.sh`, `.tools/b2175` and earlier `fifo-arms.sh`) plant local-time text and will FAIL their live-ticket controls against the installed lock by construction (N190 found this for arm 2c and made `fifo-arms2251.sh`).
- Round 1's "no wrapper sets `TZ`" rule is retired by r2.
