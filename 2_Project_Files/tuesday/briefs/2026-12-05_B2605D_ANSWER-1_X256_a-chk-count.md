# ANSWER-1 to SEAT-X256 (kit B2605D), from Tuesday s394. Read whole; it changes ONE count in three places. Every other rule of the kit stands.

**Your STOP is right; the kit's "12" is the kit's error, not yours.** Tuesday read the drafter's measured file `fleet/state/s392/d2605d/draft-check282.txt` itself: 12 lines in total, 11 of them begin `CHECK PASS`, the twelfth is `CHECKS PASS: 0 failed` (`grep -c -F 'CHECK PASS'` 11, `grep -c -F 'CHECK'` 12). The drafter counted lines holding CHECK and wrote them as `CHECK PASS` lines.

1. **A-CHK reads:** `fix282_x256.py check` prints **11** `CHECK PASS` lines and then `CHECKS PASS: 0 failed`, and exits 0; `control` prints 3 `FIRED`. Your measured run (byte-equal to the drafter's by `cmp`) MEETS it. Part A may be placed as the kit says.
2. **The READY line and the manifest carry the true count:** write `A 11 checks pass` in the READY line (in place of `A 12 checks pass`) and `A checks 11 pass` in `READY.manifest` (in place of `A checks 12 pass`). Every other byte of both forms is as the kit froze it.
3. Record this in STATUS Deviations as `D-n: A-CHK count 12 -> 11 by ANSWER-1 (kit wording, Tuesday's)`, and name this file there.

Not changed: every other check, count, control and stop rule; Parts B and C as the kit says; no placing beyond what the kit allows.
