# B2255 install steps: kit B2251 Steps 6 to 11 (seat N190), for Tuesday's ANSWER-1

Who: seat N190 (`Datasec/NexusAI-N190`) on kit B2251, released by Tuesday's `2026-11-(29|30)_B2251_ANSWER-1_*.md`. Tuesday manages and writes nothing in NexusAI's `session-tools/`.
What: the gated candidate replaces the live lock by ONE atomic rename at an idle base (Step 6). Then come the smoke run (7), the three-at-once measurement (8), `slots-jest` written as 3 (9, only on `MEASURE2251 PASS`), the live proof (10) and the last look (11). Every step is exactly the kit's text. The ANSWER adds only what is below.

## The gated values (gate read by `shasum -a 256`, 20:35:40 AEDT, and again at the close: see VERDICT.md)
- **CANDSHA (gated)** `c219425e14cdc370349a98115d37930d3d5d1cf0ad15db928f4c804b19abc864`: `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/.tools/b2251/lock/nexusai-lock.sh.candidate`, 572 lines.
- **LIVE before** `52713e55345726abc769c4601cc52daf5b5496eab96b346ebacaada300356260`: `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/session-tools/nexusai-lock.sh`, 498 lines, `-rwxr-xr-x 501 20`, inode 40452808.
- **Install script** `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/.tools/b2251/install-b2251.sh`, sha256 `b4ece7a1b7e8b1e3fa2e6b2c68e18d156503598f52476249c431339e69060c13`. Its `diff` against `install-b2202.sh` (`2f17ca56...`) is the seat's printed diff: the header comment and `B`, `NEW`, `CAND`, `OLDSHA` and the `PRE` prefix. The gate read it whole and did not run it.
- **LB** `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/session-tools/locks-laptop-1017`. At the gate's reads it held `queue-docker queue-jest released`: no lock directory, 0 tickets in each queue, `released/` 5591 names, `slots-jest` absent.

**If any of these values differs when the seat reads it, the seat STOPs.** A candidate edited after this gate is gated again (the kit's Q-2 stamp).

## Steps (the kit's Steps 6-11; the gate's additions are in bold)
6. **Install.** Run `date`. Then REFUSE 4, with HOLD 3 on a hit, and `[ ! -e '<LB>/slots-jest' ]`. Run ONE `CANDSHA=c219425e14cdc370349a98115d37930d3d5d1cf0ad15db928f4c804b19abc864 bash '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/.tools/b2251/install-b2251.sh'`, not piped, with `rc=$?` on the next line. The required log lines and the read-back are the kit's.
   - **The script's four red-path messages still say `.new-b2175`.** They sit at lines 58, 59, 73 and 77: `STOP: cp to .new-b2175 failed`, `STOP: .new-b2175 sha wrong`, `RED: .new-b2175 still exists` and `ROLLBACK: cp -p pre-copy to .new-b2175 ...`. STATUS says three; `grep -c` counts 4. Every operation uses `$NEW`, which is `.new-b2251`. Leave the script as it is: it ran for real as B2202. If such a message prints, the file it means is `nexusai-lock.sh.new-b2251`.
   - **A re-run after `STOP: not idle` truncates `logs/install-real.txt`** (`: > "$OUT"`, line 20). Copy the first attempt's log into STATUS before the re-run that HOLD 3 allows.
   - The rollback line (HOLD 4) is printed and NOT run on the green path:
     `cp -p '<pre-copy from logs/pre-copy-name.txt>' '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/session-tools/nexusai-lock.sh.new-b2251' && mv -f '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/session-tools/nexusai-lock.sh.new-b2251' '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/session-tools/nexusai-lock.sh'`
     After it, the live sha256 must read `52713e55345726abc769c4601cc52daf5b5496eab96b346ebacaada300356260`.
7. **Smoke.** Run as the kit gives it. Expect `wslot=unknown` and `tree=/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI`: the gate read that the project root has no `__tests__`. Also expect `slot=1` and a `pstart=` line.
   - **Also require** that the `pstart=` value equals `LC_ALL=C ps -o lstart= -p <the smoke's pid>` with the spaces squeezed, read while it holds. This is what S14 proves. If the smoke is too short to read that, its `pstart=` must at least be non-empty.
8. **Measure.** Run as the kit gives it. **Every inner call sets `NEXUSAI_TEST_TREE` to the ABSOLUTE tree path.** A relative path is accepted, but with a bare name the node `require` cannot resolve it, so the caller silently reads `unknown` and runs alone (gate arm G1). **Every inner call runs with the same `TZ` as the measure script.** The seat sets no `TZ` anywhere (VERDICT M-1).
9. **`slots-jest`.** Run as the kit gives it, only after `MEASURE2251 PASS`, with REFUSE 4 twice 10 s apart. The double idle read is what keeps an old-copy (52713e55) holder from sitting beside a slotted base: an old copy records a known `wslot` for a pre-RD-1051 tree (gate arm G4, third part).
10. **Live proof.** Run as the kit gives it.
11. **Last look.** Run as the kit gives it.

## What the install changes for a seat (with `slots-jest` still absent)
- Who runs when does not change: one jest holder, the same FIFO, `--after`, `--replace`, MERGE-FIRST and ownerless takeover. All re-proved by the gate (VERDICT.md section 2).
- The owner file gains `tree=` and `pstart=`. A holder whose pid answers but whose start text differs is moved aside as stale and never signalled.
- A caller in a pre-RD-1051 tree, or one naming a missing folder or a disagreeing number, records `wslot=unknown` with one stderr line. With one slot, that changes nothing in who runs when.
- **The install moment (gate arm G4).** A seat holding under 52713e55 keeps its old inode and its owner line (`slot=`, `wslot=`, no `tree=`, no `pstart=`). New heads test that line by `kill -0` alone and wait for it. A seat waiting under 52713e55 keeps its ticket, and so its FIFO place: the name shape and the fields are unchanged. When it acquires, it writes a pstart-less owner, tested the same way. The kit installs only after two idle reads, so neither case should arise. The residue is a caller that starts between idle read 2 and the `mv` (about one second), which is the same kind of old copy.

## FOR THE FLEET (the READY line's text, plus the gate's)
- The live jest lock's sha256 becomes `c219425e14cdc370349a98115d37930d3d5d1cf0ad15db928f4c804b19abc864`. Kits that pin `52713e55...` must change it.
- A jest wrapper exports `NEXUSAI_TEST_TREE=<the ABSOLUTE path of the tree it runs>`; else it runs alone.
- **No wrapper sets `TZ` (or runs the lock from a shell whose `TZ` differs from the machine's) until M-1 is fixed.** A head whose `TZ` differs from a holder's reads that LIVE holder as a reused pid and takes its slot (gate arm G3).
