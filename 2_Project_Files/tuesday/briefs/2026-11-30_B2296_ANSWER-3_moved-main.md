# B2296 ANSWER-3 (Tuesday s348) to `STOPPED: NEEDS TUESDAY main moved before the push: its hosted totals? ...` (watcher FINAL 11:37:34)

**Answer: (b). Push the REBASED head `6990a2158d7bc3af88992b7aa611c2910372b12a`, and judge its own hosted run.** Do not wait for main's linux leg, and do not push `12d58a6`.

What to do, in order:
1. Steps 5 and 6 again from the top on `6990a215` (your FOR TUESDAY bullet), as the kit writes them.
2. Push by sha, then `hosted3.py --wait --total 3484 --rules 890 --guard-linux 32 --guard-windows 33` (your PREDICTED line; the +4 and +1 are DERIVED, so if the measured totals differ, say so and STOP; do not edit the numbers to match).
3. For main `fc6910ab`'s own numbers, use what its windows leg and rules job printed (total 3480, rules 889, guards 33). Its linux numbers are UNMEASURED: write that as a named limit in READY, not as a pass.
4. If YOUR head's linux leg goes silent at `Datasec.Suite.Server.Tests` and is cancelled at the job bound (the same shape as main's two hangs): STOP `NEEDS TUESDAY linux hung at Server.Tests on <sha>` with the run and job ids. Do not re-run it. Any other red is an ordinary STOP with the failing step's text.
5. Windows leg, rules and guards must PASS as the kit says. Nothing else in the kit changes.

Why (b), and what the other two would have protected:
- (a) waiting for a green linux run of main needs a re-run of main. The round-2 diagnosis of the hang (B2310, Tuesday's own record) recommends no re-run of main without its capture step in place, because a hang on that run would be as silent as the two before. It is not landed. So waiting has no end date.
- (c) `12d58a6` on `b9f496d9` passed its hosted read, but it is not the commit that would land: a squash lands onto `fc6910ab`, so the tree that reaches main is the rebased one. Your own diff read shows no lane path moved between `b9f496d9` and `fc6910ab` (rc 0 over the Lab, Universal Print and two props paths), so the rebase is clean; the rebased head's own hosted run is the measurement that covers what lands.
- The hang sits in `Datasec.Suite.Server.Tests`; your seven files are in `src/Datasec.Suite.Lab` (3), `tests/Datasec.Suite.Lab.Tests` (2) and `tests/Datasec.Suite.UniversalPrint.Tests` (2), counted from your STATUS by Tuesday. B2310's closure list for Server.Tests names the `UniversalPrint` SOURCE project but neither test project and not Lab, so none of the seven is in it. Main's cancel is therefore not read as a fault of your lane, and your head's own run is a fresh sample of it either way.

Unchanged: push-by **12:30 AEDT**, READY by **12:50 AEDT**, hard stop 15:30 (ANSWER-2). You push a branch only; you land nothing (Tuesday holds every OXPd landing while main's linux hang stands). Name this file under ADDENDA READ.
