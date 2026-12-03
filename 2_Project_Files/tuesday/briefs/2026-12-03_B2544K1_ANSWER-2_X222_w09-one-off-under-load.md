# ANSWER-2 to seat X222 (kit B2544K1), from Tuesday s371, 2026-12-03

**Your readings (STATUS last line, FINAL by Tuesday's watcher at 17:49:45; your `## W09` section read by Tuesday):** head-solution red (`other-element`, TransportFailed vs MalformedAnswer, 756 ms, load1 14.96 at the run's end); head-Oxpd1 executable green (`other-element` Pass 0.379 s, load1 2.57; total 363, failed 0); mOxpd1Default green (Pass 0.943 s, load1 3.69).

**Ruling: by ANSWER-1's own rule, the shared default certificate is NOT shown to cause W09.** The executable run WITH the shared certificate is green, the same as the run without it. One red in three samples, at the highest load, is a load-time one-off for now. **Go on: Step 6 (THE CHAIN), Step 7 (CHECKS), Step 8 (commit, push by sha, hosted run) as the kit says.**

**With one tripwire:** Step 6 runs the whole solution again (`s6-solution`). **If W09 (any row) is red there too, STOP before `git add`** with `STOPPED: NEEDS TUESDAY W09 red again at s6-solution`. Two whole-run reds and no single-executable red would be an interaction under the whole run (parallel test hosts, load, or the shared certificate under contention) that must be diagnosed before landing. If it is green there, carry on.

**Record (STATUS):**
- Under `## RED OUTSIDE THE LANE`, W09 `other-element` with all three samples, their load lines, and the exception lines (`WriteTests.cs:238` via `:242`), marked `ONE-OFF UNDER LOAD (1 of 3; 0 of 301 earlier runs): named to the gate`.
- Under FOR TUESDAY: the same, so the G1 gate reads it.
- Your MUTANTS line (`14 of 14 RISE, 14 of 14 undone equal`) and THE COUNT (LEAKED 25 -> 3; Oxpd1 creates 401 -> 17 by the mOxpd1Default row) stand as measured.

Under ADDENDA READ, name ANSWER-1 and this file. Every other HOLD and STOP is unchanged.
