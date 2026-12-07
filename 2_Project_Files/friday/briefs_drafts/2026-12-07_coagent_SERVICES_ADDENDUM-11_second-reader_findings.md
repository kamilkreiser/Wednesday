Second reader, ADDENDUM-11 (SERVICES fix round 4), 2026-12-07. Read verbs only, nothing built or run. Head confirmed: `ls-remote origin services` = `for-each-ref refs/heads/services` = `refs/remotes/origin/services` = `21374a5e38578211ff076d5cea3a680cbefdc67f`; origin/main `c2f59eb8d130cb592ea3a9e8f101737b1141abdb`; merge-base `6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d`. Line refs are `service/mod.rs` at `21374a5` unless named.

## FIXES

No BLOCKER. The B table has no worse row.

1. FIX (wrong line). Item 1: the lock form in `session_end` is at :1314-1315, not :1315-1316. :1316 is `let mac = …`.
   old: `(:1315-1316: `let mut st …; let st = &mut *st;`)`
   new: `(:1314-1315: `let mut st …; let st = &mut *st;`)`

2. FIX (clippy `-D warnings` against "Nothing else changes"). Once `st` is `&mut St`, `file_log`'s existing `self.ours(&st, …)` (:296) passes `&&mut St`. Clippy's `needless_borrow` will most likely flag that (my reading, not run). Item 1 forbids any other change, so the seat would be stuck between the rule and clippy.
   old: `Nothing else in either function changes.`
   new: `Nothing else in either function changes, except `self.ours(&st,` → `self.ours(st,` at :296 if clippy asks for it.`

3. FIX (missing target). The mutant has no target named. Every earlier mutant had its own new empty target (STATUS :1150).
   old: `one mutant `m11_26` (the fixed tree with `file_log`'s `found` call removed, `diff -r` shown) must FAIL at `sfa`.`
   new: `one mutant `m11_26` (the fixed tree with `file_log`'s `found` call removed, `diff -r` shown), built in its own new empty target `B/t11_26`, must FAIL at `sfa`.`

4. FIX (ambiguous path). The root `README.md` has fewer than 69 lines. The sentence is at `apps/desktop/README.md:71` (confirmed).
   old: `Re-read README :71,`
   new: `Re-read `apps/desktop/README.md:71`,`

5. FIX (scope of "each of its actions"). README:71 says "checks which program answers at each of its actions". The page's commands that call the daemon straight through `Client` do not probe through `Service` at all (`cmd_activity`, commands.rs:~75; also verify and invitation). Item 3's list covers only `Service` functions, so R5 could read the sentence as still false for those. If the seat may not reword (ruling a), it should at least report them.
   old: `and `stop_for_uninstall`) and say in STATUS what each does over a stranger.`
   new: `and `stop_for_uninstall`) and say in STATUS what each does over a stranger; also list the page's commands in `commands.rs` that send to the daemon without a `Service` probe, and say whether README :71's "each of its actions" covers them (if it does: `STOP Q10`).`

6. FIX (minor line). 8b's second `found` call is at :1102. :1103 is its `return`.
   old: `8b uses (:1096, :1103)`
   new: `8b uses (:1096, :1102)`

7. NOTE (A, narrowing ADDENDUM-8's "every red control"). The diff touches exactly the arm that `redsrc12`/`m8_12` (C1: "`file_log`'s not-ours arm disabled", STATUS :754) aimed at. Dropping that re-run is safe in substance. The suite's own assertions that the mutant proved sensitive are unchanged and still run: `every_action` asserts `Err(END_NOT_OURS)` for End and File away plus front others 0 (sv_stranger_never_running.rs:136, :139-143), and `sv_adopt_only_protected` asserts `END_NOT_OURS` and the "End refused" log line (:99, :107). If Friday wants the cheapest extra proof on the edited arm, add one optional mutant: the fixed tree with `file_log`'s refusal arm disabled, which must FAIL. Not required. The other 15 mutants aim at functions this diff does not touch.

8. NOTE (2g, by reading). A started daemon that never answered (2g, :786-794) is kept with no `watch_held`, only its child-exit thread (`died(gen)`, :750). After the order, End or File away over a stranger in that state bumps `gen`. If the stranger then leaves and that child dies, `died` returns early (:846) and nothing restarts it. Today `died` would restart it. `reload` (:1410) and 8b (:1096) already behave this way, so this is not new in kind. Effect: a stale `RunningOutsideUnchecked` line over nothing until the next action. That line is not running-kind.

9. NOTE. Who "You do nothing further" addresses is not established. It reads as the owner (a card's words). If it means the seat, item 3's STATUS corrections are still needed: they are F2, and the verdict lists F1 and F2 as its closed fix list (:221).

10. NOTE. No scratch folder is named for `m11_25`/`m11_26` (round 1 used `B/itred`). Suggest `B/it11r`.

## B TABLE

How the arm is reached: it fires only when `!ours`, i.e. not held AND not adoptable (:296, :1320, `ours` :562-564). `found` (:608-624) re-reads the record. Not adoptable leads to `not_ours` (:594-602): gen+1, owner Foreign, log, line `RunningOutsideUnchecked`, nothing sent. An ADOPTABLE daemon never reaches the arm, so that row does not change. `probe` asks only the app's own socket name, so a foreign program on ANOTHER socket is never met.

| State when End / File away meets a foreign program | Today | After the order | Verdict |
|---|---|---|---|
| App holds a STARTED daemon P; stranger at the same name (swap); P still runs; line Running/SessionOn | refused, line stays running-kind (:296-299, :1320-1323) until `watch_held` (period 10 s) calls `found` (:915-925), which does the same gen+1/Foreign | same end state at once; P's watcher ends (:908) as it would at its next period anyway (:925 `return`) | better (line true sooner; nothing else differs) |
| Same, ADOPTED daemon held | same as above (watch_held adopted=true) | same as above | better |
| Same, session live (relay running) | line SessionOn ≤ 1 period, relay keeps listening (Open 1) | line correct at once; relay still listens (not_ours touches no relay, :594-602); relay watcher keeps relay_gen (separate counter) | better; Open 1 unchanged |
| Held P, stranger at the name, then P exits | `died(gen)` (:844) sees Up and calls `found` (:859-861) | gen already bumped: `died` returns (:846); line already the not-ours line | same |
| Held P, then Quit / logout | P is unreachable at its name: Quit `ours` false (:1450), so no stop; logout `held==s.pid` false (:1550), so nothing sent. P orphaned today too | owner Foreign: Quit and logout send nothing (same); `died` guarded by `done`/`quitting` (:847-848) | same |
| 2g: started P never answered (owner Ours, no watch_held, :789-794) | line NoAnswer; if the stranger leaves and P dies, `died` restarts | gen+1 disarms `died`; no restart; line `RunningOutsideUnchecked` until the next action | slightly worse by reading (NOTE 8); same as reload/8b today |
| Owner None (held daemon stopped, e.g. Between::Stopped, :1364-1365) | refused; line WaitsForSession/SessionOff (false: a program answers) | `RunningOutsideUnchecked`, owner Foreign | better |
| Owner Silent (probe_silent running, :500) | refused; line NoAnswer until probe_silent calls classify, then not_ours (:951-952) | at once; probe_silent ends (:948), as it would after its own classify | better |
| Owner Foreign already | refused; line already the not-ours line | `not_ours` again: gen+1, a second log line, same line | same (one more app.log line; tests use `at()` presence only: sv_adopt_only_protected.rs:106-107) |
| Foreign program ADOPTABLE, not held | sends (`ours` true), arm not reached | unchanged | same (drafter's remark correct; outside the ruling) |
| Foreign program on another socket | never probed | unchanged | same |
| PC | same arms, no relay | same as the rows above | better |

No "stopped" line over a running own daemon; no watcher lost beyond 2g (NOTE 8); no new orphan.

## F

Verdict `gate_SERVICES_R4_verdict.md:256`, whole: "- `lsof -nP -iTCP:7443`: `nc -k -l 192.168.4.82 7443` (pid 56606), started 10:56:35 by a zsh from a session under `/Volumes/Laptop-DEV/FRIDAY/4_Credentials/.claude/…`. It is NOT mine: I never ran `nc` or listened off loopback. Left alone; Friday, please check that it is yours."
Also :238 (NOT CHECKED): "Any home-network listen (only `127.0.0.1` and Unix sockets under `Q`)."
Concluded: not the QA seat's; left alone; passed to Friday. Not part of F1-F6. The order keeps it in FOR FRIDAY (not an order to the seat): right. Not investigated.

## CHECKED AND FOUND RIGHT

- The ruling is quoted verbatim (label and detail). The order goes no further than the ruling, apart from the STATUS corrections that F2 needs (NOTE 9).
- Lines: file_log :289/:296-299; session_end :1310/:1320-1323; reload :1405-1411; found doc :604-607; `stop_for_uninstall` :1647; mod.rs:11-12, state.rs:19-20; STATUS :310-318, :1023, :1147, :1150.
- `Status` is `Copy` (daemon.rs:339). Test file and helpers exist (`stranger` :80, `not_running` :107, `mac_probe`, `StopFront::swap`/`stops`/`others`, `rb_wc_rows` :526). `se`/`sfa` are new names. Start session with no peer gives `SessionOn` (:571-572).
- Red at `21374a5` at `se` (line `SessionOn`, 600 s period cannot fire); green after; nothing sent (`adoptable` uses `/bin/ps`, not the socket). `m11_26` fails at `sfa`. Red-first copy as in round 1.
- `stop_for_uninstall`: no caller outside `service/` (uninstall.rs:127 only). `cmd_end` → `session_end` (commands.rs:53); File away → `seal_if_live` → `file_log` (tray.rs:66-74, :155). Neither caller sets a line after the Err.
- No doc outside mod.rs needs a word. Merge 38/35 paths, overlap `BACKLOG.md` only. Q10 unused. `READY…R5` and `STOP Q10` both wake the watcher.
- E: 127.0.0.1 only; push `services` only; nothing destructive.

## NOT CHECKED

- Whether clippy actually fires `needless_borrow` (FIX 2); no build.
- Collision of the run tags `se`/`sfa` with other tests' scratch names.
- The brief (96 KB) and ADDENDA 1-7 not read whole (brief by heading/grep; 8-10 whole).
- Brief §7(c) (README "Build and test" block from fresh target `B/app2`): the order does not name it. Round 3's STATUS shows no such run either.
- The machine (F), the PC, any run.
