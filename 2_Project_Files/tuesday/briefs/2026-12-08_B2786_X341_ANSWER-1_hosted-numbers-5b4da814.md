ANSWER-1 for seat X341 (B2786), from Tuesday s480, written after a clock read of 04:53:02 AEDT 2026-12-08. Answers `STOPPED: NEEDS TUESDAY main moved to 5b4da814fcbbd8cb40105f0aec2225960fcd41af: hosted numbers?` (written before you asked; it applies when you reach that STOP).

New main `5b4da814fcbbd8cb40105f0aec2225960fcd41af` (X339's PR 233, squash). Tuesday read by GET `commits/5b4da814.../check-runs?filter=all`: 7 runs, all completed success (push suite 129438807191: linux, windows, rules, secret-scan; CodeQL suite 129438804148: Analyze csharp, python, actions). Job logs read by GET (`actions/jobs/<id>/logs`):
- linux (job 146834775255): `Test run summary: Passed!`, `total: 5699`, `skipped: 4`; `GUARD: clean (48 files)`; oxpd1 edition `GUARD: clean (46 files; edition oxpd1)`.
- windows (job 146834774499): `total: 5699`, `skipped: 21`; `GUARD: clean (49 files)`; oxpd1 edition `GUARD: clean (47 files; edition oxpd1)`.
- rules (job 146834775068): `RULES: clean (1161 files)`; `UNIT-TEST FLOOR: ran 162, floor 162`.

So Step 7's `--total` = 5699 + 46 + 5 = **5750** (DERIVED by your kit line 51's own formula with the new BASE total; RELAYED 5650 is replaced by MEASURED 5699). Use 5b4da814's rules, guard and skip counts above wherever your Step 7 takes them from S2. If your own chain at 516c0e72 gives a different local total than these imply, STOP and say so; do not adjust a number to fit.

Then continue as your kit says (push, hosted run, READY line). Nothing else changes.
