# READ: gate_PC_UNINSTALL_GUARD_2_verdict.md (head 93b23375, base fcfe303f), read whole 2026-12-07

## 1. VERDICT LINE
`GO WITH NOTES` / `head 93b23375a3caf5f1dfd6ff3c638e39472ae8ef63` (lines 1-2). No single reason paragraph; its BLUF item 3 is the nearest: "Survivors are only those AFTER-BLIND predicted (N3, N5, MR2), plus my blind PB1, PB3 and PB5. All are Notes against the coordinator (arm b). The lane has four Minors (arm c): STATUS claims with no log behind them (fmt, the root clippy run, heavy_runs/df, exit codes). The head is right on each. Nothing ran NSIS, `makensis`, Windows or the PC."

## 2. FINDINGS BY GRADE
Major: 0.
Minor (arm c), 4, all against the LANE:
- L-1: STATUS says fmt first pass rc 1 then rc 0 x2; no fmt log exists. Head right (check's fmt rc 0 x2).
- L-2: STATUS says root clippy rc 0 with only the `rand_core` warning; both kept clippy logs are of the desktop manifest, no root clippy log, warning not in any clippy log. Head right.
- L-3: STATUS says "heavy_runs.sh printed 1 every time" and gives df as ranges; no output kept. (The check's own runs printed 0; the verdict does not say "head right" on this one in its finding line, but BLUF says the head is right on each.)
- L-4: no lane log holds an exit code; every rc in STATUS is unrecorded, though consistent with the `test result` lines.
Note, 10 ids:
- L-5 (LANE): STATUS names `pk:550`, which is `pk:584` at H; `<wt>` passed as `$0`/`$1`; no effect seen.
- CF-2 (COORDINATOR, arm b; N3 survives): G5b's `readenvstr` row has no control.
- CF-3 (COORDINATOR, arm b; N5 survives): G7's "any case" has no control.
- CF-7 (COORDINATOR, arm b; MR2 survives): a guard dropped at once sends D-1 to its root-skip branch as uid 501 and the suite stays green.
- B-PB3 (COORDINATOR, arm b; NSIS UNVERIFIED): the recursive-removal rule checks only first-token `rmdir`; a mid-line `${IfThen} ... RMDir /r ...` is green.
- B-PB1 (= CF-6) (COORDINATOR, arm b; NSIS UNVERIFIED): `ExpandEnvStrings $CoAgentHome "%USERPROFILE%"` after hk:47 is green and would move the data folder.
- B-PB5 (COORDINATOR, arm b): the guard's Drop mode is unpinned; `0o400` is green.
- CF-4, CF-5 (COORDINATOR, arm b; not tested, NSIS UNVERIFIED): `'`/backtick-quoted `/r`; macro parameters and `!searchreplace`/`!searchparse` (and `!tempfile` etc.) as ways to build `$${X}`.
- CF-1 (COORDINATOR, "outside the arms"): the order's base checks 1 and 2 compared BASE with itself.
Also listed, not graded: "Note (P-6 case)": none arose. "Open (not the lane's)": two BACKLOG entries for the same `rand_core` warning (lines 191, 2110).
Counts: Major 0, Minor 4, Note 10 (CF-4 and CF-5 counted separately; 9 bullets).

## 3. WHAT THE CHECK RAN / DID NOT RUN
Ran (on this Mac, rustc 1.100.0, uid 501): scope diff and control; hk unchanged-line `cmp`; marks grep 5 -> 0; pin test P (ok, 28 fired, controls 1-24 byte-identical to R2); RC suite (15 passed, 0 SKIPPED); fmt x2 and clippy x2 (rc 0); red-first RF25/27/28; mutants N1-N9, K25-K28, MR1-MR4; blind edits PB1, PB3, PB5; BACKLOG diff; read of the lane's logs.
Did not run / could not prove, in its words:
- "Anything NSIS does with any form (no `makensis`, no Windows build, no PC step)."
- "Nothing ran NSIS, `makensis`, Windows or the PC."
- "PB2 and PB4 (not run; limit of three blind edits)."
- "The whole daemon suite, `build.sh`, the app and installer, the earlier checks' `Q` folders."
- "`learn_pin` (W7; the order said no work)."
- CF-4, CF-5: "not tested, NSIS UNVERIFIED".

## 4. MUTANTS
Caught (red): N1, N2, N4, N6, N7, N8, N9; K25, K26, K27, K28; MR1 (fails at new assert rc:380:5, 11 passed 4 failed); MR3 is red and leaves no folder without u=rwx, with MR4 as its control (folder left unreadable). RF25/27/28 red on their own controls.
SURVIVED (green): N3, N5, MR2 (predicted by AFTER-BLIND); PB1, PB3, PB5 (the check's blind edits, predicted to slip). PB2, PB4 not run.
What a survivor means, per the verdict: each is a test gap the brief did not ask to close, so a Note against the coordinator (arm b) for a later round; MR2 means "Its absence or early drop ... is not caught"; PB1/PB3 "If NSIS/LogicLib runs it" would be a real wrong edit passing (NSIS UNVERIFIED).

## 5. MISMATCHES
Compared: BLUF counts against the findings list (4 Minors = L-1..L-4; survivors N3, N5, MR2, PB1, PB3, PB5 = the N table, MR2 line and B section); MR1's "4 failed" against its named failures (D-1, row11, row12, outside_the_profile = 4); blind list (5 predictions, 3 run) against B section; P fired count (28) against the brief's Runs list; the lane brief's W2/W5 scope against the arm b gradings of CF-2 and B-PB3.
Found:
- L-3's finding line lacks the "Head right" clause the other three Minors carry; the check's own heavy_runs output (0) contradicts the lane's claim (1), which makes it a false sentence, not only an unsupported one. Grade is still arm c, which covers both (reader's inference).
- B-PB1 says "= CF-6", but no CF-6 is defined anywhere else in the verdict (presumably an AFTER-BLIND id; reader's inference).
- CF-1 is filed "outside the arms": the rating rule has no grade for it; it is listed as a Note.
- Gradings look right to me: the lane brief's W2 asked a control only for the strcpy form and W5 asked only the double-quoted `/r`, so CF-2 and B-PB3 sit under arm b, not arm a (reader's inference, from brief lines 46-61).
No self-contradiction or count error otherwise found.

## 6. FOR KAM, PLAIN
This round took the "awaiting the owner" marks off your two uninstall messages; the words of the messages did not change. It also added four more tripwires to the uninstaller's test and a safety fix to one daemon test. The independent check re-ran the work on the Mac and passed it with notes: each tripwire the order asked for caught its deliberately broken edit, and the lane's four small faults are status claims it did not keep logs for. Six odd spellings and edits still get past the tests and are queued for a later round. No one built the Windows installer, ran makensis, or tried anything on the PC, so whether NSIS would accept those odd spellings is unknown.

## 7. NEXT-ROUND LIST
- CF-2: control 29, mid-line lower-case `readenvstr` asserting `G5b:`.
- CF-3: G7 "any case" control (e.g. `!DEFINE`).
- CF-7: D-1 skip branch checks the uid, so a non-biting chmod is red.
- B-PB3: recursive-removal rule finds `rmdir` anywhere in the line, control with PB3's text.
- B-PB1 (= CF-6): pin every code line naming `$coagenthome`.
- B-PB5: panic-path test that checks the mode of `sub` (optional, "Fix if wanted").
- CF-4: `'` and backtick around `/r` (NSIS UNVERIFIED).
- CF-5: macro parameters, `!searchreplace`/`!searchparse`, `!tempfile`/`!getdllversion`/`!gettlbversion` building `$${X}`.
- CF-1: base checks 1 and 2 should compare BASE with something that can differ.
- L-1..L-4 (lane habit): keep a log per run with its rc; keep heavy_runs/df output.
- PB2, PB4: untested blind forms. Open: merge the two `rand_core` BACKLOG entries.
