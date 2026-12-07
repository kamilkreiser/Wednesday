GO WITH NOTES
head 4251016467f0450fba3331be6d929be202536e69

# QA-SERVICES-R6: verdict on branch `services` at `4251016467f0450fba3331be6d929be202536e69` (fix round 6: ADDENDUM-13 as corrected by ADDENDUM-14 and ADDENDUM-15)
Seat QA-SERVICES-R6 (`Q` = `/private/tmp/qa-s6-71d272`), 2026-12-07, 20:16 to about 20:35 AEDT (the machine's `date`). STATUS: `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_SERVICES_R6.md`. Evidence: `gate_services_r6_tests/` next to this file (`MANIFEST.sha256` last). Diff base `HEAD5` = `b7182a39f572eaa80a2a6360bb192b9b0497ef25`; `A13` = `4a64674e23c20348d7d5c287f5ea3fc0701e4d5c`; `A14` = `f2c74c06a79b027ea6180d8626cdb569d8ce2c7f`. Line numbers are at H6 unless named.

## BLUF
**GO WITH NOTES.** No section-5 reason was found:
- **R6-C: none.** On every path round 6 changed, a program the app does not hold (one that answers, or a silent holder) is sent only the status request.
  - No daemon is started while the probe gives no usable answer, outside the two paths the AFTER-BLIND RULED list carries (8g after `held_now` → `Nothing`; the starts right after `stop_ours` → `Ok`). I walked all six `start_daemon(` calls and `probe_silent`: there is no third route.
  - A page check that refuses a program that answers and is not held now leaves the not-ours line (`pl`).
  - The tray's Start session and app start keep that line where the order says (READ for the tray; B5 by `m6a`).
  - All seven mutants are red at their named rows and nowhere else.
- **R6-W: none.** Every graded sentence is true at H6 as worded (the owner's sentence at README:73, `mod.rs:7-18`, `state.rs:17-20`, both FOR THE OWNER sentences, every doc, comment and README line round 6 changed, and the BACKLOG entry), with the status-request exception.
- **R6-S: none.** Item S passes; the suite passes once (64 passed, 0 failed, the list +3 names exactly).

**Notes:** one Minor against the lane (M1: a stale `README.md:72` citation in lane STATUS :1575, fix written in place) and seven Notes (N1-N7). Against the coordinator, report only:
- README "never sent anything" left standing;
- `state.rs:99-100` false on the five carried paths, so a running line CAN stand over a program that does not answer;
- 2b's sentence (`mod.rs:869-870`) false when the stop is refused.

**Not run:** the README "Build and test" block as written, `m6g`, the window, the tray, a real Tauri command and the PC.

## Section 0 facts (20:16, read verbs): ALL MATCH, no STOP Q1
- `ls-remote origin services main`: services `4251016467f0450fba3331be6d929be202536e69` (H6), main `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` (M).
- `HEAD5` → `A13` → `A14` → `H6` each an ancestor (exit 0, 0, 0; control H6→HEAD5 exit 1). `rev-list --count HEAD5..H6` = 3. `merge-base H6 M` = `6358137e…` (B). No merges in `B..H6`.
- Lane STATUS last two lines (only these read before the blind list): `4251016467f0450fba3331be6d929be202536e69` / `READY FOR QA SERVICES R6`.
- LaunchAgents record 0: `44ff8f74714df2fae8cfc80e1fa2b5b7bea507b62ec2ef744c6e4c4d5e28e590`.
- (My first ancestry call was a zsh word-splitting slip on my side, exit 129. I redid it at once with a control. Both are in `facts.txt`.)

### Process notes (my own slips, each redone with a control)
- My first ancestry call failed on a zsh word-splitting slip (exit 129, usage). I redid it with a control.
- My first `strip6.py` run matched two `fn start(` and wrote empty outputs; the empty-output `cmp` "equal" was invalid. I caught it at once, made the script refuse an empty result and take `name:N`, and redid the check. Both runs are in `scope/strip.txt`.
- The diff noise "Directory loop detected" in the mutants' `diff -r` comes from symlinks in the tree (`crates/coagent-daemon/tests/gate/common`, `gate_hostile`). They are the same in `Q/h6` and every copy, so not a change.

## BLIND LIST R6 (written 20:20:11; AFTER-BLIND opened 20:20, after it)
The full list is in STATUS under "BLIND LIST R6". In short:
- **(a)** `git grep 'daemon::probe(\|\.call(\|\.ask('` in `src`: H6 26 hits, HEAD5 26 (control). The diff adds no request and removes none. `died` and `stop_ours` turn the SAME probe into a `match`.
  - Over a program that answers and is not held: `page_ask`'s repeat now sets the line. Each other changed function sends 1 status and goes through `found`/`not_ours` as before.
  - Over a holder with no usable answer: `stop_ours`, `died` and End now send only that one status. Each sets `NoAnswer`. `died` makes the owner `Silent` and starts `probe_silent`. At HEAD5: a stop request plus SIGTERM, a start, and a second status or `end`.
- **(b)** The callers, by grep:
  - `page_ask`: 7 (six commands plus `live`).
  - `start`: 1 (`service::start`).
  - `died`: 2 (the child's thread, `watch_held`).
  - `stop_ours`: 9.
  - `session_end`: 1 (`cmd_end`).
  - The tray's `session_start` arm: one place.
- **(c)** `start_daemon(`: 6 calls plus the definition; the only spawn is `:785`; control HEAD5 the same. **One start can follow a probe with no usable answer: 8g, when the app holds no daemon and `held_now` after the relay's start meets `NoAnswer`.** That is the carried path RULED 7 (ii)(a). Beyond that, no start probes first (races). `died`'s `_ => {}` lets `NoDataDir` through to a restart (no holder).
- **(d)** Of the six setters added or guarded, two are better than HEAD5 for a foreign program: the repeat set (`:348`) and the guards (`:507`, `tray.rs:171`). For the holder with no usable answer:
  - `died :933`: better (no start).
  - `stop_ours :1062`: better on what is sent. The line is the same as 4b's (it goes stale once the held daemon answers again).
  - End `:1415`: true when set, and stale after the same way.
  - In each case, the tray's Start session then puts `SessionNotStarted` over `NoAnswer`.
- **(e)** Attacks X1-X8, each run below.

## Section 2: my (a)-(d) against the lane's tables, with the deciding lines
- **Table A** (A1-A10): matches my (a) for `page_ask`. A10 (`:346-350`) is the only change. A3 holds: `:335` `Err(e)` → `Ok(Err(e))` and `:338` give no line and send nothing more.
- **Table B:** B1/B2 match the tray arm at `tray.rs:168-173`. B4/B5 match `:504-510`. The words-key leaves no false keep: I walked every `Err(self.line().text())` return of `session_start` (`:1171`, `:1209`, `:1227`, `:1240`, `:1253`). Each carries the not-ours words only when `found`/`not_ours` has just set that line. The one exception, by reading, is `:1189-1191`: a second 8b probe that meets ANOTHER pid which `found` ADOPTS still returns the not-ours words. That needs the record to name that other pid, which `adoptable` ties to the held one. It is pre-existing and was not reached by any run. Note N5.
- **Table C/C9:** matches. C3's "the pending `died` disarmed (an adopted daemon's renewed watcher can reach `died` after three misses: C9)" is true at `:1061` (gen bump) and `:1063` (renewed watcher), and in `watch_held` `:1002-1008`.
- **The lane's carried list** (STATUS :1755) = my (d)'s stale lines plus RULED 7 (i).
- **One thing the lane's tables do not say:** after `stop_ours`'s new arm, a STARTED daemon's later death is never noticed. `asked` is set (`:1057-1059`), so the child's thread skips `died`, and the renewed `watch_held(…, false)` counts no miss (`:1003`). It is the same as 4b's tail at HEAD5, and it falls inside the coordinator's known cost (RULED 2). See section 3 (a).

## Item S: scope (TESTED, 20:22): PASSES
- **`diff --name-only`:**
  - HEAD5..A13: README, `mod.rs`, `tray.rs`, `sv_one_stop_request.rs`, `sv_stranger_never_running.rs`.
  - A13..A14: `mod.rs`, `sv_stranger_never_running.rs`.
  - A14..H6: `BACKLOG.md`, `mod.rs`.
- **Hunk map** (STATUS item S lists every `-U0` hunk). Each hunk maps to an order item and to its FILES line as superseded:
  - ADDENDUM-13 items 1, 2, 4(a)-(c), 5 and 6 (README:49-50, `stop_ours`'s doc).
  - ADDENDUM-14 items 2, 3, 4 and 5 (the two `const`s included, by FIX 5's FILES).
  - ADDENDUM-15 items 2 and 3.
- **Changed lines no order gave word for word,** all inside ordered arms. Each is graded under W:
  - `died`'s comment `:928`: "Something holds the name without answering: never a start over it (T1 1d)."
  - `stop_ours`'s comment `:1054-1055`.
  - `tray.rs:170`: "The "not ours" refusal: its own line stands, said by the check that met it."
  - `died`'s existing R-N1 comment, moved into its `Up` arm.

  No other changed line lies outside an ordered item.
- **Unnamed functions byte-equal.** In `mod.rs`, I stripped `page_ask`, `start` (the method), `found`, `died`, `watch_held`, `stop_ours`, `session_end` and the `//!` header. HEAD5 and H6 then compare equal, 56916 B each. `tray.rs` with `build` stripped: equal.
  - Controls: `died` left unstripped → differ. `tray.rs` with `live` stripped instead of `build` → differ.
  - `strip_named.py` does not handle indented methods (AFTER-BLIND §7), so I adapted it as `Q/w/strip6.py` (indent-aware; `name:N`; refuses an empty result).
  - My first try matched two `fn start(` and compared two empty outputs "equal". The assert caught it, and I redid the check; both runs are in `scope/strip.txt`.
- **Files that must not change:** `session.rs`, `state.rs`, `daemon.rs`, `client.rs`, `lib.rs`, `commands.rs` and `ui/` all give `diff --quiet` HEAD5 H6 = 0 (control: `mod.rs` = 1).
- **BACKLOG:**
  - HEAD5 A14 `--quiet` 0.
  - A14..H6: 5 insertions, 0 deletions.
  - A14's file is a byte prefix of H6's (True; the reversed control gives False), and so is B's (True).
- **A14..H6 `mod.rs`:** one hunk, `@@ -13 +13,6 @@`, the six lines exactly as ADDENDUM-15 item 2 gives them.
- **Builds:** no Cargo, lock, manifest, `crates/` or json change.
- **RULED 10 counts at H6 (HEAD5 in brackets):** all as ruled.
  - `start_daemon(` 7 (7)
  - `set_line(` 43 (39)
  - `self.stop_ours(st)` 9 (9)
  - `fn stop_ours` 1
  - `Probe::NoAnswer => {` 4 (1)
  - `self.set_line(Line::NoAnswer);` 6 (3)
  - `if self.line() != Line::RunningOutsideUnchecked {` 2 (0)
- **A5's grep:** `reload` has no caller in `src` (its definition at `:1486` is the control). `stop_for_uninstall`'s one caller is `uninstall.rs:127`, in `uninstall::run`, which has no caller in `src`.

## Item R: rows (TESTED by the suite; READ for "empty" and timing)
Quoted from the run:
```
pl: the page's request status met a stranger: refused, RunningOutsideUnchecked at its return; nothing sent
pe: End over a holder with no usable answer: refused ("CoAgent's program: does not answer"); line NoAnswer; nothing sent
pep: End over a holder with no usable answer: refused ("CoAgent's program: does not answer"); line NoAnswer; nothing sent
hs: the app's child died, a holder gives no usable answer: nothing started; line NoAnswer; nothing sent
ha: an adopted daemon's name held without an answer: nothing started; line NoAnswer; nothing sent; it still ran
m: 8h's last arm: Start session -> Err("CoAgent's program: could not start: see its log"); line CouldNotStart; stop requests the app sent at the socket name: 0
```
- **`pl`** (stranger test `:748-765`) asserts that the other line stands first (`SessionNotStarted`), so it cannot pass emptily. Then `Err(ROU text)`, line ROU, app.log byte-equal, front `(0, 0)`.
  - No timing: the owner is Foreign, its watcher ended at `not_ours`' gen bump, and the periodic probe is 600 s.
  - A repeat that has become adoptable (A8) has no row: UNTESTED, as the lane says.
- **`pe`/`pep`** (`:903-938`): End's words, line `NoAnswer`, front `(0, 0)`.
  - No timing: `pe` probes every 600 s; `pep`'s 500 ms watcher is a started daemon's, which sets nothing on a miss (`:1003`).
  - The front does not count `status` (`sv_support/mod.rs:480-482`), so `pe` sees the old Mac path only by its WORDS (AFTER-BLIND A6). Confirmed by reading.
- **`hs`/`ha`** (`:945-1021`): `until` panics on time-out (`sv_support/mod.rs:268-275`), so neither passes emptily.
  - The assert order (no `RESTARTING`, `SILENT_AFTER_DEATH` once, `daemon_pid() == None` before the line, then the line, then the front) closes the log/line race. `daemon_pid` waits for the lock `died` holds until after `set_line` (`:908`, `:933`).
  - `probe_silent` at 500 ms meets the same silent front, so it sets nothing. Quit sets `done` before `f.close()`.
  - `ha`'s three misses take about 1.5-2 s, well inside `T` (20 s).
  - That the front gives `NoAnswer` to `probe` is confirmed by the run: four rows print `NoAnswer`, and row `m` logs the arm's literal.
- **Row `m`** (stop test `:291-325`): count 0, plus the arm's literal exactly once. `log` is read after `h.join()`, so the line is written before it is read. The assert is positive.
  - No timing: the KILLed child's `died(gen)` waits on the lock that Start session holds, and the arm's gen bump (`:1061`) disarms it before it can run.
- **The lane's red-first copies** (`m13_1`, `m14_1`) and its RE-RUN / NOT RE-RUN lists are CLAIMS, judged under A8 below.

## Item M: mutants (TESTED, each once, cwd the copy, each its own new empty target `Q/t<name>` and scratch `Q/i<x>`; `COAGENT_TEST_BIN_DIR=Q/tr/debug`; `Q/logs/mchain.log`)
Anchors were taken from H6 and written to STATUS before the copies. `Q/w/mutate6.py` asserts each anchor once; `diff -r` gives one hunk per copy (`mutants/<name>.diff`). Each log shows `Compiling coagent-app v0.0.1 (/private/tmp/qa-s6-71d272/<name>/apps/desktop/src-tauri)`.
All seven are **RED as ruled**, each at its named row and nowhere else in its binary. Leftovers were SIGTERMed, and `pgrep` was empty after each (`mchain.log`).

| mutant | change (one hunk) | time | red at (quoted) | other tests of the binary |
|---|---|---|---|---|
| `m6r` | `page_ask`'s repeat set: `if self.line() != … {` at `:347` → never sets | 62.6 s | `sv_stranger_never_running.rs:147:5` "pl" left `SessionNotStarted`, right `RunningOutsideUnchecked` | 4 passed |
| `m6s` | `stop_ours`'s arm `Probe::NoAnswer => {` → `Probe::NoAnswer if false => {` | 73.9 s | `sv_one_stop_request.rs:316:5` "m: stop requests sent by the app at 8h's last arm" left `1`, right `0` | (one test) |
| `m6e` | `session_end`'s `NoAnswer` arm removed | 64.9 s | `:919:9` "pe: End" left `Err("The log could not be filed away (CoAgent's program does not answer), so the session was NOT ended.")`, right `Err("CoAgent's program: does not answer")` | 4 passed |
| `m6pc` | the arm guarded `if mac` | 64.9 s | `pe` PASSED (printed); `:919:9` "pep: End" left `Err("CoAgent's program answered nothing readable")`, right the same | 4 passed |
| `m6el` | `self.set_line(Line::NoAnswer);` removed from End's arm | 65.5 s | `:924:9` "pe: the line" left `Running`, right `NoAnswer` | 4 passed |
| `m6d` | `died`'s `NoAnswer` arm and its comment removed (`_ => {}` kept) | 65.5 s | `:964:5` "hs: a start over the holder: … the daemon stopped by itself; starting it again" AND `:1003:5` "ha: a start over the holder: … adopted … the daemon stopped by itself; starting it again" | 3 passed, 2 failed (`hs`, `ha` only) |
| `m6a` | app start's guard `:507` → `if false {` (the log line kept) | 25.0 s | `sv_relay_reaped.rs:62:5` left `Running`, right `LeftoverRelayStopped` | (one test) |

- Leftovers SIGTERMed: `m6r` 67258 67259, `m6e` 71098 72317, `m6pc` 74081 75346, `m6el` 76802 78401, `m6d` 79796 81147 (the daemons its restart started over the holder, as predicted), `m6a` 83264.
- **`m6a` (B5):** the guard still lets `LeftoverRelayStopped` through when the line is not the not-ours line. The not-ours branch (B4) has no row.
- `m6g`: NOT run, as ruled.

## Item W: the words (READ against the code at H6)
### The graded owner sentences (RULED 5)
- **README:73** (README:72 at HEAD5): **TRUE at H6** as worded, apart from the one status request (RULED 3, reported below). The sentence: "A CoAgent program that this app did not start or cannot vouch for (…) is left alone: it is never stopped and never sent anything, and Start session is refused until it is gone. … when another one answers, the line says so, so a "running" line shown before stays only until that check."
  - "Never stopped": `stop_ours` refuses `Up` of another pid (`:1046-1053`), and now also a silent holder (`:1056-1065`).
  - "Start session is refused": 8b (`:1184-1185`).
  - "When another one answers, the line says so": each action's probe goes through `found`→`not_ours`, and the page's repeat now sets the line (`:347-349`).
  - Quit's probe (`:1542`) and `quit_timed_out`'s (`:1670`) set no line, but the app then exits. `stop_for_uninstall` is unreachable from `src`.
- **`mod.rs:7-18`** (`mod.rs:11-13` at HEAD5): **TRUE at H6** as worded (RULED 3 aside). The new last clause, checked clause by clause:
  - "No daemon started over it here (`classify`)": `:556-562`.
  - "At the held daemon's death or an adopted one's third missed probe (`died`)": `:929-936`, reached at `:813` and `:1007`.
  - "After a refused stop (`stop_ours`)": no caller starts after its `Err` (`:646`, `:876`, `:1238-1240`, `:1257`, `:1458`, `:1465`, `:1511`, `:1569`, `:1751`). The renewed watcher reaches only `died` or `found`.
  - "Recorded … Start session (8g) starts one when the app holds none even if the probe after the relay's start got no usable answer": `:1225` refuses `Held::Stranger` only; `held_now` `:704-713` → `Nothing`; 8g `:1236-1242`.
  - "No start probes first …": `start_daemon` `:768-785`.

  A walk of every `start_daemon(` caller (6) and of `probe_silent` → `classify` finds **no start over a holder with no usable answer that the sentence does not name.** `died`'s `NoDataDir` start is not over a holder. So F1 finds no route that is not carried.
- **`state.rs:17-20`**: **TRUE at H6** (RULED 3 aside). "This line, not a running one, from the probe that meets it" now holds on the page's repeat too. "Start session refused until it is gone": 8b.
- **FOR THE OWNER, STATUS :1542:** "the app's own CoAgent program that has stopped answering is now left running by the app (it is sent no stop and no signal), and End over it is refused until it answers again." **TRUE.**
  - Every `stop_ours` caller meets the arm (`:1056-1065`). Quit's `ours` is false on `NoAnswer`. Logout sends only on `Up`. Uninstall gives `LeftRunning`. End is refused at `:1414-1417`.
- **FOR THE OWNER, STATUS :1757:** "If a CoAgent program the app found already running stops answering, or CoAgent's program dies while something else holds its connection, the app no longer starts a second program over it: the line says CoAgent's program does not answer, End says the same, and the app looks again a few times in the next quarter minute, then at your next action." **TRUE as worded.**
  - Its two events are exactly `died`'s two entries, and there nothing starts.
  - While the holder stays silent, every later action refuses at its own first probe (8b `:1197`, End `:1414`, `classify` `:556`).
  - Paths (a) and (b) need the name FREE at a probe, then taken.
  - `probe_silent` makes 3 probes at 5 s (`:162`, `:1018`).
  - Precision: the "does not answer" line is set by `died` about three adopted periods (~30 s) after the program goes silent. A later tray Start session replaces it with `SessionNotStarted` (`tray.rs:172`). Note N3.

### Doc, comment and README lines round 6 changes; doc comments of the changed functions; sentences the orders name
- **README:49-50**, "(a program this app does not hold is refused, with the line)": **TRUE as worded in its sentence.** It qualifies "when another daemon answers (a new start value …) … then the new daemon's lines from its first".
  - A program that answers and is not held is refused through `page_ask`, and the line says so (`:347-349`, or `found`→`not_ours`). An adoptable one is adopted first, and so is held when its request is sent.
  - A holder with no usable answer is not "another daemon [that] answers". The window shows the error and keeps asking (README:51-52).
  - Note N1: the smallest edit to rule out the wider reading is "(a program that answers and that this app does not hold is refused, with the line)".
- **`page_ask`'s doc (`:317-325`): TRUE,** with one imprecision (Note N2). The repeat arm keys on the OWNER being `Foreign` (`:341`), not on the same program.
  - So a SECOND stranger that takes the name after the first left also gets the quiet refusal, with no app.log line. That stranger is "a program already not ours" only in the owner's sense.
  - The refusal and the line are the same either way; only app.log misses one line.
  - The words are F2's, verbatim, from the fifth check (ADDENDUM-13 item 2).
- **`found`'s doc (`:665-670`): TRUE.**
  - "Start" read as `start_daemon`'s ready check (`:859-866` → `found`) and "a start that lost the lock" (`:834-840`) are true.
  - App start's `classify` (`:518-525`) and `probe_silent` decide by the same rule without calling `found`. The outcome is equal: `(Ok, None)` cannot occur there, because `adoptable` needs the record.
  - "Never sent anything" is said of the path: `not_ours` sends nothing; the status went before.
- **`stop_ours`'s doc (`:1036-1037`)** and its comments `:1044`, `:1054-1055`: **TRUE.**
  - The "nothing is sent" of `:1054` follows the probe.
  - "Still held and probed": the owner stays `Ours`, and `watch_held` is renewed at `:1063`.
- **`died`'s doc (`:906`, "T3: our daemon stopped without being asked"): TRUE as T3's name.** Under 3d, three missed probes ARE its death (`watch_held`'s doc `:969-970`). Unchanged since HEAD5.
- **`died`'s new comment (`:928`)** and the moved R-N1 comment (`:922`): **TRUE** in `died`.
- **`watch_held`'s doc (`:966-971`)** and the 3d comment (`:1006`): **TRUE.** The doc does not claim that `died` runs on every child exit; after a refused stop, `asked` suppresses it (the known cost).
- **`session_end`'s doc (`:1397`): TRUE** for when End goes on.
- **`tray.rs:170`: TRUE**, except for Note N5's case, which no run reached.
- **`mod.rs:869-870`** (2b; named while the lane was told NOT to edit it; RULED 5 makes it report only): **FALSE when the stop is refused**, as at HEAD5. "Never left running without its check or its log" and the log's "; stopped" do not hold when `stop_ours` gives `Err` (4b, and now `NoAnswer`). The unchecked child stays held. This is a finding against the coordinator (C-3).
- **BACKLOG entry** (ADDENDUM-15 item 3): **TRUE** against the code.
  - Every line cite checks: `:768`, `:785`, `:694`, `:712`, `:1225`, `:1238-1242`, `:1465-1466`, `:1511-1512`.
  - "`stop_ours` returns `Ok` with no probe when the app holds no daemon": `:1042`.
- **Sweep:** `grep -n -i -w -E 'each|every|all|only|never|always|none|any|exactly'`. A planted line gives 1 (control). The added doc and README lines give 12 hits, the lane's section 97 (`words/sweep_*.txt`). Every hit on an added line is judged above. The lane's hits are judged below; none is false except the one Minor.

### The lane's STATUS (ADDENDUM-13, `### ADDENDUM-14`, `### ADDENDUM-15`)
- **READY:** `grep -c 'READY FOR QA SERVICES R6'` = 1 (control `READY … R5` = 1). The line I judge is :1891, under `4251016467f0450fba3331be6d929be202536e69` (:1890).
- **The "Corrected in fix round 6" marks** (`grep -n 'Corrected in fix round 6'` in the lane STATUS gives 7 lines; :1531 and :1857 only introduce them). Each mark is true at H6 by reading:
  - :1384 (ADDENDUM-13, the `ps` repeat proves the refusal, app.log and the line's value, not "not set again").
  - :1439 (ADDENDUM-13, README:72 "true" was false at `b7182a3` for a repeat; "since this round the repeat sets the line again…, the tray keeps…, app start does not set `LeftoverRelayStopped` over it": true at H6, `:347-349`, `tray.rs:171`, `:507`).
  - :1440 (ADDENDUM-13, `mod.rs:11-12`/`state.rs:19-20`: same case, same fix).
  - :1461 (ADDENDUM-13, the `session.rs:94, :124` row: "since this round a probe with no usable answer is refused before `end_sequence`": true, `:1414-1417`).
  - :1538 (ADDENDUM-14, "untrue at `4a64674` for an adopted daemon; true after item 2": true, since `died`'s arm `:929-936` now meets the renewed watcher's third miss).
  - :1576 (two marks in order, ADDENDUM-14 then ADDENDUM-15; nothing removed).
  - :1703 (ADDENDUM-15, "false as worded at `f2c74c0`").
- **The lane's claim at :1703** ("true now on every path"): FALSE at A14 because of path (a). It is marked as such, as ADDENDUM-15 orders.
- **Case tables A, B, C and C9:** true (section 2).
- **The lane's R-N4 sweeps** (:1585-1591, :1789-1796): true.
- **Minor M1:** STATUS :1575 cites the sentence as "`README.md:72`" at `4a64674`. At `A13` and H6 it is `:73`, because round 6 added a line at :50; at `4a64674` :72 is the sentence before it. The words quoted identify the sentence. Fix in place: "`README.md:73` (`:72` at `b7182a3`)".

## The suite (TESTED once, 20:21:17-20:24:49, 212.2 s, cwd `Q/h6`, `Q/logs/T.log`): PASSES
- **Exits:** build 0, fmt 0, clippy 0, test 0, list 0, and 0 for each of the four `deny … check licenses` targets (aarch64/x86_64 apple-darwin, x86_64/aarch64 pc-windows-msvc).
- **The run counts:** its log shows `Compiling coagent-app v0.0.1 (/private/tmp/qa-s6-71d272/h6/apps/desktop/src-tauri)`.
- **Results:** 38 binaries "test result: ok"; 64 passed, 0 failed. The lane says 64 too (STATUS :1764).
  - 66 "red control … fired" lines, identical to R5's `T_red_controls.txt` numbers aside.
  - One NOT RUN: `pr_make_plugin_live`, which is opt-in.
- **The list against `<ev5>/logs/list5.txt`** (60 → 63) differs only by `+ sv_end_silent_holder`, `+ sv_silent_holder_adopted` and `+ sv_silent_holder_after_death`, as A9 predicts.
- **Scripts:** `T.sh` and `runin.py` were copied after their sha256 was taken. The only changes are `qa-s5-184b8b` → `qa-s6-71d272` and `/h5/` → `/h6/` (diff in STATUS).

## Coordinator's points (AFTER-BLIND section 3)
### (a) The known cost, accepted (RULED 2): weighed
When `stop_ours`'s probe gives no usable answer, the app's own daemon is left running and held (`:1056-1065`). The owner meets that arm through the nine callers, and each leaves a different line:
- **Start session 8g** (`:1238-1240`): the page gets "CoAgent's program: does not answer" and the line `NoAnswer`. The tray instead puts `SessionNotStarted` over it (`tray.rs:172`).
- **8h's last arm** (`:1257-1259`): `CouldNotStart`.
- **End's restart** (`:1465`): no restart, then `SessionOff` (`:1472-1476`).
- **End under `Between::Stopped`** (`:1458`) and **adoption under `Between::Stopped`** (`:646`): `WaitsForSession` (tests-only arm).
- **2b** (`:876`): the caller sets `CouldNotStart`.
- **reload**: `NoAnswer` stays (`reload` has no caller in `src`).
- **Quit** (`:1569`): the app exits and leaves the daemon running.
- **Uninstall** (`:1751`): `LeftRunning` (unreachable from `src`).

What happens next depends on how the app holds the daemon:
- **An ADOPTED daemon:** the renewed watcher reaches `died` after three misses, and `died` takes its new arm (owner `Silent`, `NoAnswer`, nothing started).
- **A STARTED daemon:** `asked` is set, so its later exit never reaches `died`, and its watcher counts no misses. It stays held under "does not answer" until an action probes again. If it then answers, nothing puts `Running` back until such an action sets a line.

End over it is refused (`:1414-1417`) until it answers. Both FOR THE OWNER sentences say this plainly and truly (Item W). By itself it is not a section-5 reason.

### (b) README's "never sent anything" (RULED 3)
- **Round 6 did not change the sentence.** Its words at H6, README:73: "A CoAgent program that this app did not start or cannot vouch for (its pid is not the one the app recorded, its gate or its audit log is off, or it does not run exactly the arguments the app would give it now) is left alone: it is never stopped and never sent anything, and Start session is refused until it is gone."
- **What the code sends:** one status request per check (each action's probe, `daemon.rs:415-416`; `page_ask`'s `:333`; every 10 s while the app holds a daemon of its own). Nothing else.
- **The lane did not STOP Q12 on it.** It kept round 5's note: STATUS :1575 ("'never sent anything' keeps round 5's note (the status read)"). The orders left the sentence standing (ADDENDUM-13 item 6 allowed README:47-49 only). That is a finding against the coordinator: C-1.

### (c) The lane brief's section 7(c)
**I did not run the README "Build and test" block as written.** My suite (`T.sh` from an empty `Q/th`) differs from it in at least these ways: the `RUSTUP_TOOLCHAIN` export and the fixed environment of `runin.py`; `--nocapture`; the `--list` step; my own target and scratch names (`Q/th`, `Q/tr`, `Q/it`); and the separate `Q/tr` build of the daemon and CLI. So it is not counted as that block.

### (d) The carried paths and the sentences over them (RULED 7)
- **(i) The five places** where a probe with no usable answer leaves the line as it was are still there at H6:
  - 8b `:1189-1197`;
  - `page_ask` `:333-339`;
  - `watch_held` `:1003`;
  - reload `:1523`;
  - File away `:313`.

  They make **`state.rs:99-100` FALSE at H6** (report only): "may stand only while a fresh probe finds the daemon this app holds". A running line stands over a STARTED daemon that hangs (its watcher sets no line), and after a page check, a page Start session (8b returns without `set_line`), a reload or a File away that met no usable answer. None of these sentences is in the graded set as worded: `mod.rs:7-18`, README:73 and `state.rs:17-20` speak of a program that answers, and of starts.
- **(ii) The two narrow start paths:** (a) 8g after `held_now` → `Nothing`; (b) the starts right after `stop_ours` returned `Ok` (8g, End's restart, reload). **Both are named** in `mod.rs:15-18` and in the BACKLOG entry. I walked all six `start_daemon(` calls and `probe_silent`, and **found no third route over a holder with no usable answer.** Every other start follows a `NotRunning` probe, which is the race the sentence names ("no start probes first"). `died`'s `NoDataDir` restart has no holder.
- **The lane's claim at STATUS :1703** ("true now on every path"): false at A14 because of path (a), and marked so by ADDENDUM-15 item 4. :1576 carries both marks in order (ADDENDUM-14, then ADDENDUM-15); nothing was removed.
- **Grading:** `mod.rs:7-18` at H6, both FOR THE OWNER sentences and the BACKLOG entry are TRUE AS WORDED at H6 (Item W). No carried path makes a graded sentence false.

## Attacks (AFTER-BLIND section 4)
- **F1. Can anything still start a daemon while the probe gives no usable answer?** READ.
  - Both of `died`'s routes end in its arm `:929-936`: (a) adopted, misses `:1002` → `:1005-1008`; (b) started, the child's thread `:808-815`, when not `asked`.
  - All six `start_daemon(` calls, each with its probe before it:
    - `classify` `:537`: only after `NotRunning` `:526`.
    - `died` `:956`: `NotRunning` or `NoDataDir`, through `_ => {}` `:937`.
    - 8g `:1242`: carried (ii)(a).
    - End's restart `:1466` and reload `:1512`: carried (ii)(b).
    - reload `:1519`: after `NotRunning`.
  - `probe_silent` (`:1014-1032`) hands only a probe that is not `NoAnswer` to `classify`, which probes again.
  - **No third route.** The sentence and the BACKLOG entry name every route that is not closed. Not R6-C.
- **F2. Is the end state after `died`'s new arm coherent?** REASONED.
  - The state: owner `Silent`, gen+1 (held watchers end at `:983`), record kept, restarts not counted (the arm is before `:954`), relay untouched, line `NoAnswer`, `probe_silent`.
  - Each action over `Silent`:
    - Quit: `ours` false on `NoAnswer`, nothing sent, the relay stopped, exit. On `Up` adoptable: the late hold `:1558-1567`.
    - End: refused with `NoAnswer` (`:1414-1417`).
    - 8b: refused (`:1197`).
    - A page check: an error, no line. On `Up` → `found`.
    - reload: `_ => {}`.
    - Uninstall: `LeftRunning`.
  - **With a session live, the relay keeps listening on port 7443 with no daemon held.** End is refused (it stops the relay only after `end_sequence`). Start session is refused at 8b. Only Quit (`:1557`) or logout stops it. If the holder goes within `probe_silent`'s 15 s, `classify` starts the daemon again with the record's relay flags and the line says `Running` while the old relay still listens. A later Start session keeps that relay (8d is skipped when `st.relay` is `Some`). After the three probes nothing watches the name (ADDENDUM-14 second reader, NOTE 5).
  - **Judged:** coherent and true to the owner (the line and End both say "does not answer"). The owner cannot end the meeting point except by Quit. Note N4.
- **F3. `hs`/`ha`, free of timing luck:** confirmed (Item R). The assert order at H6 is: no `RESTARTING` `:963-967`, `SILENT_AFTER_DEATH` once `:968`, `daemon_pid` `:970`, the line `:971`, the front `:972`. Neither row can pass emptily (`until` panics). The front gives `NoAnswer` (confirmed by the run). `ha`'s three misses (~1.5-2 s) are well inside `T`.
- **F4. Does a line other than `NoAnswer` stand after End's refusal?** REASONED.
  - The arm sets the line and changes no owner and no gen. Next:
    - A started watcher: nothing on a miss.
    - An adopted watcher: three misses → `died` → `NoAnswer`.
    - A page check over the holder: no line.
    - The relay watcher: `RelayStoppedItself` if the relay exits twice.
    - The tray's Start session: `SessionNotStarted` (`tray.rs:172`).
  - The other way: once the holder goes and the held daemon answers again, "does not answer" stands over a daemon that answers until an action sets a line (Start session's `SessionOn`, End's `SessionOff`). Pages and watchers set none over the held daemon.
  - **Judged:** stale, not harmful. It never shows a running line over a silent name, and the next action corrects it. Note N3.
- **A1. The repeat arm's new set** (`:346-350`) runs under the service lock (`:331`) and stays quiet in app.log (row `pl`).
  - A repeat that has become adoptable still adopts: `:351` → `found` → `adopt`, by reading. No row drives it.
  - The lines it replaces while the owner stays Foreign include `FileRefused` (Start session's guard `:1157`), `RelayStoppedItself` (`:1371`/`:1387`), `QuitRefused*`/`NoAnswer`/`FileRefused` from `quit_timed_out` (`:1679-1701`), `SessionNotStarted` and `LeftoverRelayStopped` (now guarded).
  - **`FileRefused` is the only one that is the sole notice of something the owner must act on** (a link or a bad folder in CoAgent's own folders). The next page check (screen 6, the Activity poll, a tray hover) replaces it with the not-ours line. The refusal's words still reach the window that asked, and app.log holds the reason.
  - `RelayStoppedItself` CAN stand under a Foreign owner: End, File away and a page check over a stranger leave a session's relay running (R5's F4, out of scope), and that relay may then stop twice. The next page check replaces it, but the owner can do nothing about the meeting point anyway (Start session is refused while the stranger answers), so it is not the only notice of something to act on.
  - **Judged:** Minor N6 (owner-visible, small). F1 ordered it.
- **A2. The tray guard on WORDS.** No `self.line()` return carries the not-ours words unless `found`/`not_ours` has just set that line (section 2). The exception is Note N5's `:1191` adopt case, unreached.
  - After `stop_ours`'s new arm, `:1240` returns the `NoAnswer` words, and the tray puts `SessionNotStarted` over the `NoAnswer` line. That is a non-running line after a probe with no usable answer, and the order (ADDENDUM-13 item 1, the B2 row) keeps it. **Judged:** not false (the window and app.log say why), a Note.
  - The compare and the set run outside the service lock (`tray.rs:168-173`). Only the `Err(_)` arm sets anything, as at HEAD5 (B2's race, pre-existing). The new arm sets nothing, so it opens no window.
- **A3. App start's guard** (`:503-510`): the reap is decided before `classify`, and the guard keys on the line `classify` left. Only a not-ours line is kept, and the log line is kept (`:506`). B5 still holds (`sv_relay_reaped` green in the suite). `m6a` is reported under Item M.
- **A4. `stop_ours`'s new arm** (`:1056-1065`) returns before `send_shutdown` (`:1090`) and before `daemon::signal` (`:1107`). It writes one fixed line (`:1060`), marks `asked`, bumps the gen (`:1061`), sets `NoAnswer` (`:1062`) and renews the watcher (`:1063`). Owner and record are unchanged.
  - `Probe::NoDataDir` still falls to `send_shutdown`: the client fails with no wire write, then 4b's SIGTERM goes to the HELD pid.
  - The ruling's words ("a holder of the socket name that gives no usable answer") do not reach it: there is no name, so there is no holder. C4's "same" holds.
- **A5. Each caller after the new arm:** see section 3 (a) and BLIND LIST (b). Grep with control: `self.stop_ours(st)` 9, `fn stop_ours` 1; reload 0 callers; `stop_for_uninstall` 1 (unreachable from `src`).
- **A6. The rows' reach:** Item R.
  - The tray guard and the app-start guard have no row (UNTESTED, as the lane says).
  - `pe` sees the old Mac path only by its words.
  - Row `m`'s new assert is positive and free of timing.
- **A7. The docs and comments:** Item W. All TRUE at H6. `mod.rs:869-870` (2b) is FALSE when the stop is refused: report only, finding C-3.
- **A8. The earlier copies (CLAIMS, laid against the functions).**
  - ADDENDUM-13's rule (`stop_ours`, `session_end`, `page_ask`, `start`, plus `mse`): the lane re-ran `m13_m4`, `m13_m5`, `m13_m15` (`stop_ours`), `m13_m17`, `m13_m18` (`session_end`), `m13_m12_2` (`page_ask`) and `m13_mse`, and says no copy mutates `Service::start`.
  - ADDENDUM-14's rule (`died`, `session_end`): it re-ran `m14_m17`, `m14_m18` and `m14_mse`, and says no copy mutates `died`.
  - Every NOT RE-RUN copy the lane lists names a function that no commit of round 6 changes. That includes `found`'s body: round 6 changed its doc only, which my byte-equal strip confirms, since `found`'s body is the same at HEAD5 and H6.
  - `m8_24` (8h's last arm, in `session_start`): `session_start` is unchanged by round 6, so the order's rule did not require it. `m13_1`/`m14_1` show row `m` counting 1 on the old code. **Judged:** acceptable.
  - I did not open the lane's folder B (another seat's) to see the copies. The list is taken as the lane's claim, checked only against the function names.
- **A9. The suite list:** exactly the three new names (Suite).

## Findings against the lane
No Major. No section-5 reason (R6-C, R6-W, R6-S): see the BLUF.
- **Minor M1** (lane STATUS :1575). The sentence is cited as "`README.md:72`" at `4a64674`, but at `A13` and H6 it is README:73; :72 is the sentence before it, because round 6 added a line at :50. Reproduce: `git show 4a64674:apps/desktop/README.md | sed -n 72,73p`. Fix in place: "`README.md:73` (`:72` at `b7182a3`)". The quoted words identify the sentence, so the effect is a wrong pointer only.
- **Note N1** (README:50). True as worded inside its sentence, which speaks of another daemon that ANSWERS. A reader who takes "a program this app does not hold" to include a holder with no usable answer would expect a refusal with the line; the window shows the client's error instead, and the line is not set (README:51-52; carried RULED 7 (i)). Smallest edit to rule that reading out: "(a program that answers and that this app does not hold is refused, with the line)".
- **Note N2** (`page_ask`, `:341` and its doc `:323-325`). The repeat arm keys on the OWNER being `Foreign`, not on the same program. A second stranger that takes the name after the first has gone gets the same refusal and line, but no app.log line ("a request of the page was refused …"). Reproduce by reading: owner `Foreign` from stranger A; A exits; stranger B (not adoptable) answers; page check → `:346-351` → refused quietly. Fix, if wanted: keep the Foreign pid and send a different pid through `found`. The behaviour is from round 5, and the doc words are F2's verbatim.
- **Note N3** (stale lines after the new arms: `:1062`, `:1415`, and `:933` until `probe_silent` ends). "CoAgent's program: does not answer" stays after the held daemon answers again, until an action sets a line; pages and watchers set none over the held daemon. Separately, a tray Start session over the holder puts `SessionNotStarted` over `NoAnswer` (`tray.rs:172`; B2 as ordered). Neither shows a running line over a silent name.
- **Note N4** (`died :929-936` with a session live). The relay stays listening on 7443 with no daemon held. End is refused (`:1414`) and Start session is refused at 8b, so only Quit or logout stops it. If the holder goes within 15 s, `classify` restarts the daemon with the record's relay flags while the old relay still runs. Not false to the owner; worth a line under "For the owner".
- **Note N5** (`:1189-1191`, pre-existing, unreached). If the second 8b probe meets another pid that `found` ADOPTS, Start session still returns the not-ours words, and the tray guard (`tray.rs:171`) then keeps adopt's line (`Running`). `adoptable` needs the record's pid, which is the held one's, so I see no way to reach it. Fix if wanted: return `Err` only when `found` gives `false`.
- **Note N6** (A1). The repeat's set replaces any other line on the next page check while the owner stays Foreign. That includes `FileRefused` from Start session's guard (`:1157`; the window got its words, app.log has the reason) and `quit_timed_out`'s `FileRefused`/`NoAnswer` (`:1690`, `:1701`). It works as ordered (F1). See C-4.
- **Note N7** (known cost, RULED 2). After `stop_ours`'s new arm, a STARTED daemon's later exit is never noticed: `asked` is set (`:1057-1059`), and its renewed watcher counts no misses (`:1003`). The app holds a dead pid under "does not answer" until an action, which then recovers (`stop_ours` → `NotRunning` → `send_shutdown` → `NotRunning` → stopped). The same is true of 4b's tail at HEAD5.

## Findings against the coordinator (ADDENDUM-13, ADDENDUM-14, ADDENDUM-15, each item by name)
- **C-1 (RULED 3; ADDENDUM-13 item 6; ADDENDUM-14 and ADDENDUM-15 STILL BINDING).** README:73's "never sent anything" (with `mod.rs:11` "never stopped or sent anything" and `state.rs:19` "sent nothing") is still false as to the one status request per check. Item 6 allowed README:47-49 only and made any other false sentence a STOP Q12; the lane kept round 5's note instead of stopping (STATUS :1575). The orders left the sentence standing. Smallest true wording: "it is never stopped and never sent anything but the one status request each check makes".
- **C-2 (ADDENDUM-14, "WHAT THIS RESTS ON" (2) and the carried list; RULED 7 (i)).** `state.rs:99-100` ("may stand only while a fresh probe finds the daemon this app holds") is false at H6 on five carried paths: 8b over the page's Start session (`:1197`, no `set_line`), the page's error arms (`:333-339`), a started daemon's periodic probe (`:1003`), reload (`:1523`) and File away (`:313`). A running line can therefore stand over a program that does not answer. The order applied (2) to End only, by its own words.
- **C-3 (ADDENDUM-13 item 6, the 2b listing).** `mod.rs:869-870`, "never left running without its check or its log" and the log's "…; stopped", are false when `stop_ours` returns `Err`: 4b at HEAD5, and now `NoAnswer`. The unchecked child stays held (owner `Ours`). The order told the lane to list it, not edit it, so it stands false at H6 (report only, RULED 5).
- **C-4 (ADDENDUM-13 item 1, F1).** "Then every page check and the tray's hover check make the line say so" did not weigh which lines must outlive a repeat: `FileRefused` (Start session's guard, `quit_timed_out`) and `NoAnswer` from `quit_timed_out` are replaced at the next poll (Note N6). The effect is small, because the window answers and app.log keep the reason.
- **C-5 (ADDENDUM-13 item 1's tray clause, words-key; table B).** Sound. My walk of every `Err(self.line().text())` return found no false keep beyond Note N5's unreached case. The second reader's BLOCKER 1 fix holds.
- **C-6 (ADDENDUM-13 item 4 (a)-(c); table C, C3, C4).** Sound and buildable as corrected by ADDENDUM-14. C4's `NoDataDir` "same" is right: there is no holder, and 4b's SIGTERM goes to the held pid.
- **C-7 (ADDENDUM-13 item 5, ADDENDUM-14 item 5).** The rows are sound and timing-free (Item R). Two gaps remain: no row drives the tray guard, the app-start guard (except `sv_relay_reaped`'s B5) or an adoptable repeat (A8); and no mutant proves `pep`'s line (Friday's ruling, AFTER-BLIND §6).
- **C-8 (ADDENDUM-13 item 7, ADDENDUM-14 item 7).** The re-run rule by function is coherent. The lane's lists match the functions each commit changes. ADDENDUM-15 item 5 rightly skipped the suite, since this check ran it.
- **C-9 (ADDENDUM-14 items 1-4, table C with C9).** Sound. DEFECT 1's two routes are closed at `died` (`m6d`), and DEFECT 2's line is set (`m6el`). Its first "WHAT THIS RESTS ON" sentence ("governs every path") was false, as ADDENDUM-15 says.
- **C-10 (ADDENDUM-15 items 1-5, SUPERSEDES, FILES, STILL BINDING).** Sound.
  - The six pinned lines are true clause by clause at H6.
  - The BACKLOG entry is true, every line checked.
  - The SUPERSEDES words ("governs the refusals this round changes …: after those, nothing is started over the holder; the start paths ADDENDUM-15 records in BACKLOG are not closed") are true at H6.
  - FILES as superseded matches the A14..H6 diff exactly.
- **C-11 (both FOR THE OWNER sentences).** True as worded (Item W). The ADDENDUM-14 sentence's "the line says CoAgent's program does not answer" holds from `died` on (~30 s after an adopted program goes silent) until a tray Start session puts `SessionNotStarted` over it. A plainer owner line would say so (Note N3).
- **C-12 (line numbers).** The orders' citations match the code after the shifts each one names. I found no citation that does not fit. ADDENDUM-14 cited `:982` for the 3d comment at HEAD5; it was `:982` at HEAD5 and is `:1006` at H6.

## For the owner
In plain words:
- **What round 6 fixed.** When a CoAgent program that this app did not start is running, the app's line now says so every time the window checks, even after another message was shown. The tray's Start session no longer covers that line, and app start no longer covers it with the meeting-point message.
- **A program that holds CoAgent's connection but does not answer** is now treated as not the app's:
  - The app sends it no stop request and no signal.
  - End is refused with "CoAgent's program: does not answer".
  - If the app's own program dies while such a holder is there, the app does not start a second program over it.
- **What the app sends a program it does not hold:** one status request each time it checks, and nothing else. The README's "never sent anything" is not literally true for that one request; the round left that sentence as it was.
- **The cost you accepted** (RULED 2). If the app's own program hangs, the app now leaves it running: it is sent no stop and no signal, and End is refused until the program answers again. If the app started that program itself, the app will not notice if it later dies, until your next Start session or similar action.
- **A "running" line over a program that does not answer.** Yes, this can still happen at H6, by the carried paths:
  - A program the app started that hangs (its periodic check never changes the line).
  - A page check, Start session from the window, or File away that meets a silent holder; none of them changes the line.
  The tray's own Start session replaces the line with "Session: could not start".
- **A second program started over a silent holder.** This can still happen in two narrow races, now written down in the code and in BACKLOG, not fixed:
  - Something takes CoAgent's connection during Start session's meeting-point start while the app holds no program.
  - Something takes it in the moment between the app's last check and a start.
- **If your program dies during a session while a silent holder is there,** the meeting point keeps listening on your home network until you Quit. End is refused, and the line says CoAgent's program does not answer.
- **"Does not answer" can stay on screen** after the program answers again, until your next action changes the line.

## NOT CHECKED
- **Not run here:** the window, the tray menu (the guard at `tray.rs:171` is READ only), a real Tauri command, the PC (`pep` runs the PC rules on this Mac), real `ipconfig`, Start at login, and any model or Claude session.
- **Untested by any row:** an adoptable repeat (A8); the app-start guard's not-ours branch (B4: `m6a` only shows B5 still guarded); A5/A6.
- **No mutant proves `pep`'s line**, and none was added (Friday's ruling, AFTER-BLIND §6).
- **`m6g`** (`stop_ours`'s arm without `st.gen += 1`) was NOT run, as ruled: row `m` would then race the KILLed child's `died`, so a red or a pass would prove nothing.
- **Not established:**
  - What a second `coagentd` does when started at a name a holder already has (ADDENDUM-14 drafter U1). It bears only on `m6d`'s leftovers.
  - The lane's folder B: I did not open it (another seat's), so the red-first copies and the earlier-copy lists are taken as the lane's claims, checked only against the functions named.
- **README "Build and test":** I did NOT run the README "Build and test" block as written. My suite differs: the `RUSTUP_TOOLCHAIN` export and the fixed environment of `runin.py`, `--nocapture`, the `--list` step, my own target and scratch names, and the separate `Q/tr` build.

## End checks (20:35:09)
- `pgrep -fl qa-s6-71d272`: nothing.
- `lsof -nP -iTCP:7443`: nothing.
- LaunchAgents record 1 = `44ff8f74714df2fae8cfc80e1fa2b5b7bea507b62ec2ef744c6e4c4d5e28e590` = record 0.
- Nothing deleted. The repo was touched with read verbs only. No `cd`; no `coagent-app`, Claude session or model started; every listener was on 127.0.0.1 inside Q.
- `Q` is left in place for Friday (not deleted).
- `MANIFEST.sha256` is written last in `gate_services_r6_tests/`.
