AFTER-BLIND FILE for the QA-SERVICES-R5 check (DRAFT for Friday, 2026-12-07; her rulings go in the last section). Do NOT read before your BLIND LIST R5 is in your STATUS. Write in STATUS the clock time you first opened this file.

Everything below is a reading or a question, none a finding until your check shows it. Line numbers are `mod.rs` = `apps/desktop/src-tauri/src/service/mod.rs` at `H4` = `21374a5e38578211ff076d5cea3a680cbefdc67f` unless named; re-read each at `<HEAD5>`. Nothing here was built or run by its writers.

## 1. The order you are checking against
`/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_SERVICES_ADDENDUM-11_end-and-file-away-status.md` (read it whole, section 2 of your brief). **Findings against this order are asked for by name**, under "Findings against the coordinator": its items 1 to 4, its FILES list and its STILL BINDING line, each laid against the owner's ruling and against the code at `H4` and `<HEAD5>`. Where its line numbers or words do not fit the code, say so.

## 2. The second reader's B TABLE (theirs, BY READING, not run; quoted whole)
A second reader read the order before it was sent (read verbs only). Their table of states, today (`H4`) against after the order, follows verbatim. Lay it against your blind (b): every row where you differ, with the lines that decide it.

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

## 3. To attack
- **A1. State 2g (the reader's NOTE 8, by reading).** A daemon the app STARTED that never answered (around `mod.rs:786-794`) is kept with no periodic watcher, only its child-exit thread (`died(gen)`, `:750`). After the change, End or File away over a stranger in that state bumps `gen`. If the stranger then leaves and that child dies, `died` returns early (`:846`) and nothing restarts it; at `H4` `died` would restart it. `reload` (`:1410`) and Start session 8b (`:1096`) already behave this way, so the reader calls it not new in kind; effect: a stale `RunningOutsideUnchecked` line over nothing until the next action, not a running-kind line. **Attack it:** is the reading right at `<HEAD5>`, is the effect as small as said, and does it touch the ruling's sentence?
- **A2. The drafter's warning (new for End).** End over a stranger now goes through `found` → `not_ours` (`:594-602`): `gen` + 1, owner `Foreign`, and so the held daemon's periodic watcher ends (it checks `gen`), as `reload` does today. That is new for End and File away. **Attack it:** which states of your (b) lose a watcher or a restart they had at `H4`, and is any of them reachable by the owner with a line that is then false?
- **A3. Adoptable but not held (from the order's draft, "against the order").** `ours` (`:562-564`) is held OR adoptable, so End and File away still SEND to an adoptable daemon the app does not hold, without adopting it, and never reach the changed arm. Untouched by the order and outside the ruling's sentence as the drafter read it. Judge whether the README sentence covers it.
- **A4. An optional second mutant (the reader's NOTE 7).** The fixed tree with `file_log`'s refusal arm disabled (the arm not taken, so File away goes on past a stranger) must FAIL. Your brief allows at most one more mutant, only if the ruling below names it.

## 4. The narrowing you are asked to judge
ADDENDUM-8 (an earlier order) required, for every fix round, "the whole suite with every red control" (the lane's sixteen mutant copies). ADDENDUM-11 item 4 narrows that, for this round only, to the suite, this round's red-first copy and one mutant (`m11_26`), with this reason (verbatim): "That order protected the earlier fixes, and the suite's own rows still cover them. Every line you change is one of the two arms, and both have their own red control here." The second reader adds (NOTE 7, by reading): the arm changed is the one an earlier mutant (`m8_12`, "`file_log`'s not-ours arm disabled") aimed at, and the suite's assertions that mutant proved sensitive still run (`sv_stranger_never_running.rs:136`, `:139-143`; `sv_adopt_only_protected.rs:99`, `:107`, at `H4`). **Judge:** is the reason true at `<HEAD5>`, and is the arm in `session_end` covered by a red control of its own, as the order says?

## 5. Not established (the order's draft and the reader's NOT CHECKED, verbatim in substance)
- Whether `Status` is `Copy` (the reader: yes, `daemon.rs:339`).
- Whether any existing test counts app.log "did not start or cannot vouch" lines: `every_action` now logs a second `not_ours` line per End and File away; the suite will show it.
- Whom "You do nothing further" addresses (the drafter and the reader both read: the owner; if the seat, the STATUS corrections are still needed as the fourth verdict's F2).
- Whether clippy fires `needless_borrow` on `self.ours(&st, …)` in `file_log` once `st` is `&mut St` (the order allows `&st` → `st` for it).
- Collision of the run tags `se`, `sfa` with other tests' scratch names.
- The lane's brief (96 KB) and ADDENDA 1-7 not read whole by the reader.
- The brief's section 7(c) (the README "Build and test" block run from a fresh target) is not named by the order.
- The machine, the PC, any run.

## RULED BY THE COORDINATOR
(Friday fills this before the check starts.)
