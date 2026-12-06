VERDICT: NO GO — head 8f2ead02c979ae54cb857a6789447be62bfbfbad

Third check of branch `services` (fix round 2 only), seat QA-SERVICES-R3 (95859e, Opus), 2026-12-06. R2 = `12018602e0baaca23c5dcc066088141f169616a1`, B = `6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d`, main = `71a85fcd20933f31bb8830557518423290e6cbf9`. STATUS: `!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_SERVICES_R3.md`. Evidence: `gate_services_r3_tests/` (MANIFEST.sha256). Q = `/private/tmp/qa-s3-95859e`.

## BLUF
- **NO GO, on three of the four reasons: R3-N1, R3-N3, R3-N4.** R-N2 (c15, c16 and the three between-action plants: 0 changes) is closed, and so are R3-N7 (tray seal: nothing sent to a stranger) and R3-N8 (Start session refused after FileRefused). There is no scope breach, and the round broke nothing it touched.
- **R-N1 (a6):** if a stranger takes the daemon's name while Start session is starting the relay, the earlier "running"-kind line (`SessionLeftOpen`) stays shown while the stranger answers. It lasts up to one watcher period (10 s), and nothing is sent to the stranger.
- **R-N3 (M-4b):** M-4 and M-4c are now RED on the stop count. M-4b (a doubled stop on 8h's last arm, `mod.rs:1101`) **survives the whole suite**.
- **R-N4 (rr):** the relay watcher's restart (`mod.rs:1207`) skips the folder check. With `relay/` a link, the relay is restarted and `relay.id` is written through it. The :518 replacement ("every action that starts a program re-runs it") and the README's new sentence are both false.

## Section 0 — facts (all hold)
`ls-remote`: services = `8f2ead02c979ae54cb857a6789447be62bfbfbad`, main = `71a85fcd…cf9` (not merged). R2 is an ancestor of H3, and there is no merge in B..H3. The lane STATUS ends `8f2ead02…` / `READY FOR QA SERVICES R3`. One commit; 17 files change R2..H3 (numstat in STATUS). LaunchAgents record 0 = record 1 = `44ff8f74…e590`.

## BLIND LIST R3
Finished `Sun 6 Dec 2026 22:23:04 AEDT` (`date`). AFTER-BLIND first opened at the same second. Lists (a) A1-A7 (+W-a1..W-a3), (b) B1-B12, (c) C1-C4, all in STATUS.
Comparisons (ruling 7: the lane's tables are claims):
- **(a)** The lane agrees on every setter of a running-kind line. **Its table lacks W-a1/A6:** between 8b's probe and the line, `start_relay` waits up to 10 s with no second probe (mod.rs:1044-1063). Row `a6` was run on this. W-a2 (held() trusts the pid a daemon reports) is a Note, READ only.
- **(b)** The lane agrees on B1-B9 and B11 and on the window. **Its table lacks B10, the relay watcher's restart** (`mod.rs:1207`), while claiming "every relay start (:1141)" is guarded. Row `rr` was run on this. The data folder was covered by row `dl`.
- **(c)** The lane agrees on the paths: 9 `stop_ours` calls (not "ten"; the tenth `grep` line is the definition, :910) + `logout_daemon`. **The count does not go through 8h's last arm (:1101).** Mutant M-4b was run on it.

## Item S — scope (R3-N6: none)
| Check | Result | Control |
|---|---|---|
| owned-list filter over R2..H3 (17 files) | 0 printed | 746f8d5..9f73196: 51 |
| protected `diff --quiet $B H3` (+17 P paths) | exit 0 | plugin/templates `746f8d5 $B`: exit 1 |
| `diff --quiet $R2 H3 -- ui capabilities client.rs` | exit 0 | — |
| `generate_handler!` R2 vs H3 | same 10 names, same order | — |
| BACKLOG R2 (398745 B) a byte prefix of H3 (402152 B) | True | flipped byte: False |
| names over 18 files, 139 needles | 0 owner/account/user/host/home/drive hits (58 generic folder words) | planted line + `\u` name: 2/2 found |
| card ids on added lines | 0 | — |

## The suite (R3-N5 from the suite: none)
`T.sh` at H3: exit 0 at every step (build, fmt, clippy `-D warnings`, test, list). 166.8 s. `Compiling coagent-app v0.0.1 (/private/tmp/qa-s3-95859e/h/apps/desktop/src-tauri)` ×3. **60 passed, 0 failed.** All 18 `sv_*` tests ran and passed (3 new). The 14 `red control fired` lines of R2 all print, and the 60 `red control` lines match R2's set. The test list shows 3 new tests and none gone. Longest socket is 101 B.

## Item 1 — R-N1: NOT closed (R3-N1)
| Row | Result |
|---|---|
| `n1r` (10.4 s) | line `RunningOutsideUnchecked` after the 8 s wait, Start session (`Err`), End, reload and Quit; flags=0; `planted_shutdown_lines=0`; planted daemon alive. **Holds** (R2: FLAG) |
| `m2` (2.4 s) | after reload `RunningOutsideUnchecked`; `foreign_shutdown_lines=0`; alive. **Holds** |
| **`a6`** (mine, 21.4 s) | s2 adopts (`SessionLeftOpen`). Start session runs in a thread, and at 1.21 s a front at the app's socket hands the name to an ungated stranger. Start session returns `Err("The meeting point did not start: see its log")` at 3.16 s; **the line is still `SessionLeftOpen` while the stranger (gate off) answers: `ROW a6 FLAG`, flags=1**. The watcher corrects it about 9 s after the swap. Nothing is sent to the stranger (shutdown 0, other 0). |
The brief says an added row is "graded the same", so a6 keeps R-N1 open. The relay failed here because the earlier run's relay held the port. My stand-in (`execv` of `Q/sb/coagent`) made `relay::reap` rightly leave that relay alone: a harness effect, not a finding. a6 therefore reached the failure arm; the 8c `SessionOn` arm (:1063, also without a second probe) is READ only. Effect: a window of at most one watcher period, nothing sent.

## Item 2 — R-N2 closed; R3-N7 closed; R3-N8 closed
| Row | `CHANGES under Q/out/<id>` | Line / answers |
|---|---|---|
| c15 | 0 | start `CouldNotStart`; Start session refused `FileRefused` (R2: written through) |
| c16 | 0 | the same; `write_on` `Err(Io)` (R2: written through) |
| cctl (control) | 2 (both) | — |
| c15b | 0 | Start session refused; End `Ok(false)`; reload `FileRefused` |
| c16b | 0 | second `write_on` `Err(Io)` |
| c14b | 0 | second Start session `Err("The meeting point's folder cannot be used")` |
| dl (ruling 4) | 0 | start `FileRefused`, as the lane's A2 table says |
| **rr** (B10) | **2: `r/relay.id` created (570 B, 0600) through the link** | the watcher restarted the relay in 0.44 s, line `SessionOn` |
| fls (R3-N7) | front: shutdown 0, other 0 | every `file_log` `Err(END_NOT_OURS)`. Front control (my own `audit_seal`): other=1 |
R3-N8: plants c1, c1b, c4, c7 and c9 were run once each. Start session `Err(FileRefused)`, and **no daemon or relay started** (wrapper starts `{}`). At R2 each answered `Ok` `SessionOn`.
In rr the write is made by the relay child (through `--identity-file`), not by an open of the app's. I grade it under R-N4 (a false sentence). By ruling 7 it also reaches R-N2's subject; that is for Friday to rule.

## Item 3 — R-N3: NOT closed (R3-N3)
The lane's count (READ): `StopFront` at the socket name. `sv_support/mod.rs:483` counts `cmd == "shutdown"`; `:526-531 one_request` asserts 1 and no `NO_USABLE_ANSWER`. Rows a-l cover 8 of the 9 `stop_ours` calls + logout; not 8h's last arm.
| Mutant | Run | Result |
|---|---|---|
| M-4 (`stop_ours`, mod.rs:949) | 4 tests, own copy, empty target, 42.4 s | **RED**: `sv_support/mod.rs:527:9 … a: Quit (started): stop requests sent by the app / left: 2 / right: 1` |
| **M-4b** (8h last arm, mod.rs:1101) | whole suite, 148.9 s | **exit 0: SURVIVES** |
| M-4c (`logout_daemon`, mod.rs:1469) | whole suite, 93.0 s | **RED**: `… c: logout: stop requests sent by the app / left: 2 / right: 1` |
Each log shows `Compiling coagent-app v0.0.1 (/private/tmp/qa-s3-95859e/m<n>/apps/desktop/src-tauri)`. My first launch of the runner failed with a bash syntax error in MY edit (0 s, nothing built); I corrected it once, as said in STATUS. The lane says 8h's last arm "cannot be made on demand". By READ it is reached whenever the probe after 8g is not "held, checked, audited" (e.g. the 8g daemon gone while a slow stand-in relay starts). That is unproven; the survivor decides.

## Item 4 — R-N4: NOT closed (R3-N4)
The :518 replacement ("…before EVERY open, write, rename and removal…, and every action that starts a program re-runs it") is **false**: the watcher's relay restart (rr). Sweep: 55 lane hits from :609 + 3 README hits (control: planted line found). False ones:
- lane :675, :699, :770 and the README's added sentence ("before it starts a program … the relay … folders …; nothing is written and nothing is started"): false (rr).
- lane :616/:766 and README "never shown as running": false at a6. "sent nothing" is true.
- :708 "ten `stop_ours` calls": a miscount (Note).
- :723 (8h unreachable): unproven (above).
All other hits were judged true or descriptive (table in STATUS).

## Item 5 — the round broke nothing it touched (R3-N5: none)
Map written before running. Re-ran 36 rows + 13 plants + M-13, M-14, the README block and the handler list. Compared with `<ev2>/logs` (and `<ev1>/rows` for s_*, l3), normalised:
- 27 rows identical.
- d13 and d14 differ only in how many digits a time prints.
- d8, n1a-n1e and n1L differ only by ONE more "left alone" line in app.log (8b now goes through `found()`, ordered).
- Plant differences are only the ordered C2 refusal and the widened FileRefused text.
- M-13 and M-14 RED as at R2.
- README block (byte-identical to R2's): exit 0, 180.9 s; 37 `test result: ok` (the lane says 37), 59 passed, 0 failed; 4 licenses ok.
d7, d15 and q4 first timed out in MY set-up (`silent.py` not copied; the app never ran). Copied unchanged and re-run once: identical to R2. n1p/n1pL (PC) flag, as at R2: READ only, not graded.

## Findings against the lane (closed fix list for the NO GO; it goes to the owner)
1. **[NO GO R3-N1] Start session leaves a running-kind line over a stranger.** `mod.rs:1059-1063` (relay start, then its failure arm or 8c `SessionOn`), with no probe after `start_relay`. Repro: `python3 -I /private/tmp/qa-s3-95859e/w/rows.py <bin> a6` → `ROW a6 FLAG`. Fix: after `start_relay` (both arms), probe again; if the answer is not `held()`, go through `found()` and refuse (line `RunningOutsideUnchecked`).
2. **[NO GO R3-N4] The relay watcher's restart skips the folder check.** `mod.rs:1207` calls `relay::start` directly. Repro: `QA_ROW=rr python3 -I /private/tmp/qa-s3-95859e/w/rows.py <bin> bplant` → `CHANGES under Q/out/rr: 2`. Fix: restart through `start_relay` (`guard()` + `ensure_dir` + `folders_ok(relay/, 1)`); on refusal stop and set a refusal line. Then correct STATUS :518, :675, :699 and :770 and the README sentence so they are true.
3. **[NO GO R3-N3] No count on 8h's last arm.** Repro: `MUTANTS=4b bash /private/tmp/qa-s3-95859e/w/run_mutants.sh` → exit 0. Fix: one `sv_one_stop_request` row that reaches the `_` arm at :1099-1104 under a `StopFront` (e.g. a slow stand-in relay, with the 8g daemon killed in that window), asserting `one_request`. Correct :723.
4. Note: lane STATUS :708 "ten `stop_ours` calls" → nine calls + the definition.
5. Note (W-a2): `held()` compares the pid the daemon REPORTS in `status`; a program that lies about its pid is not caught (READ).
6. Note (D-6): test comments `sv_lifecycle_against_real_daemons.rs:13, :114` still say "used as it is"; not graded.
7. Note: c15b, the running daemon keeps writing `coagentd.log` through its inherited descriptor into the real `service/` moved aside. That is not an open by path, and nothing goes through the link.
The R2 Notes not named by a ruling stand as recorded at R2.

## Findings against the coordinator
- Brief: "T.sh 3" counts lines, but the path occurs 6 times; corrected in STATUS. The socket-length prediction (98-99 B) was beaten by the lane's 5-character tag `f-c1b` (101 B, still under 103).
- `<ev2>/scripts` lacks `silent.py`, which the copied harness needs (it is in `<ev1>/scripts`). The brief's copy list should name it.
- Grading a6 "the same" as n1r is strict: the same watcher lag exists for any swap between probes (m2's 600 s probe). Friday may rule that a running-kind line left standing inside one action's window is a Major rather than R3-N1. Even then the verdict stays NO GO on R3-N3 and R3-N4.
- ADDENDUM-5/6: neither names the relay watcher's restart among "every action that starts a program". The lane's B10 gap follows that list.

## For the owner, in plain words
Most of this round worked. A planted link to an outside folder no longer gets written to, a program the app did not start is never sent a request, and Start session now refuses after a file problem. Three things are still wrong. If CoAgent's meeting point crashes, the app restarts it without first checking its folder, and my test showed it writing through a planted link. A stop request on one rare path is never counted by any test. And for a few seconds during Start session the app can show "session open" while a different program answers.

## NOT CHECKED
The app launched or clicked; any window or the tray itself (the tray's call to `file_log` is READ only); any home-network listen (all on 127.0.0.1); the real login item; a real logout; any PC run or type-check (n1p/n1pL READ only); 8c's `SessionOn` arm with a swap (READ); 8h's last arm reached by a row (READ); another user's folders (stand-ins only, as the lane); cells item 5 did not select (relay.rs rows r1-r8, session.rs mj2/e rows, a1-a4/vec_check, M-5, M-8, M-11, M-12); every closed set's limits (four added rows, three plants, three M-4 copies, one suite run).
