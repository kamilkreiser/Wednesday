VERDICT: NO GO — head 12018602e0baaca23c5dcc066088141f169616a1

**Seat:** QA-SERVICES-R2 (Opus 5.5), launched by Friday 2026-12-06. Brief: `briefs_drafts/2026-12-06_coagent_QA-SERVICES-R2_check_brief.md` (+ its AFTER-BLIND file). Head `H` = `12018602e0baaca23c5dcc066088141f169616a1`; old head `O` = `255e622c90cc886876d01ad4b195184914ad8aa3`; base `B` = `6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d`. Scratch `Q` = `/private/tmp/qa-s2-f3efdf`. Evidence: `<rev>/gate_services_r2_tests/` (`logs/`, `scripts/`, `MANIFEST.sha256`). Full working record: `<proj>/5_Project_History/STATUS_QA_SERVICES_R2.md`.

## BLUF
1. **An unprotected daemon and a stranger:** every planted daemon of the brief (no gate, no audit log, other gate folder, lying record, record naming another program, 103-byte home) was left alone: never shown as running, never sent a stop, Start session and End refused in plain words. **But one path still shows an ungated stranger as "running":** when the daemon the app adopted is replaced by another one, the watcher restarts, loses to the stranger and shows "CoAgent's program: running (started outside this app; it is used as it is …)" (row `n1r`; `reload` likewise keeps "running", row `m2`). Nothing is sent to it. **R-N1.**
2. **Links:** a link at any FILE name the app writes is refused (12 brief rows, 0 bytes changed). **A link at the `service/` or `CoAgent` FOLDER is not:** `start()` refuses it, but the owner's next Start session writes the app log, the daemon and relay logs and the records through it (`c15`), and the settings writer writes through a linked `CoAgent` folder (`c16`). **R-N2**, and the lane's sentence that "both folders are checked at every start" is false (**R-N4**).
3. **The stop count and the words:** M-12, M-13, M-14 and the three first-check mutants are caught; **M-4 (a doubled stop request) still survives** (the daemon logs one request, the app logs "the stop request got no usable answer" and then sends SIGTERM; no test looks: **R-N3**). The corrected sentences hold; the reconnection sentence for the owner holds (my three: 52-88 s, under its "about 1.5 minutes").
4. **The Major, the Minors, the address rule:** the Major is FIXED, tested on real daemons (a real seal made to fail; the next session's End filed and ended normally). The five Minors hold. The address rule refuses every public, 100.64, link-local, loopback, broadcast, multicast, IPv6, padded and malformed value (46/46) with one plain sentence, and nothing listened. Scope clean.

**NO GO: four reasons (R-N1, R-N2, R-N3, R-N4), one closed fix list below.** No carried cell regressed (R-N7 none); suite green (57 passed, 14 red controls).

## Section 0 facts
- `git ls-remote origin services main`: `services` = `12018602e0baaca23c5dcc066088141f169616a1`; `main` = `71a85fcd20933f31bb8830557518423290e6cbf9` (the brief's header says main moved, lane PACKAGING; judged against `B`). `git rev-parse services` = `H`. `merge-base --is-ancestor O H` exit 0; `log --merges B..H` empty; `O..H` = ONE commit, parent `O` (message in `logs/s0_commitmsg.txt`).
- Lane STATUS last two lines: `12018602e0baaca23c5dcc066088141f169616a1` / `READY FOR QA SERVICES R2`.
- `diff --numstat O H`: 23 files (BACKLOG +26/-0, README +3, `service/mod.rs` +310/-83, `relay.rs` +101/-38, `record.rs` +74, `daemon.rs` +56/-10, `state.rs` +18/-14, `login.rs` +18/-8, `session.rs` +6, `commands.rs` +5/-3, `tray.rs` +6/-4; tests: 5 new `sv_*` files, 7 changed). Full table in STATUS.
- LaunchAgents hash, record 0 = record 1 (end of this file).

## BLIND LIST R2 (finished Sun 6 Dec 2026 20:50 AEDT; AFTER-BLIND file first opened 20:50:34)
Written in STATUS before [V1], [A3], the lane's STATUS, its tests or the commit message were read; quoted there whole (tables a1-a16, b1-b14). Its three lines:
1. (a) paths that could show an unprotected daemon as running: **a5** (`mod.rs:667-671`, `:645-649` → `Line::RunningOutside`), reachable without a race through **a6** (`watch_adopted` → `died` → `start_daemon`); by a race through `reload`/Start session NotRunning; a3's `SessionLeftOpen` and 8h only by a race. No path adopts or stops a non-adoptable daemon outside a race; the tray seal (a16) sends `AuditSeal` to any daemon.
2. (b) names a link could still reach: none of the planted FILE names; an INTERMEDIATE link (`Application Support`, `C(home)` at `settings_file::write_on`, `S(home)`/`C(home)` after app start) and b1's chmod-by-name race.
3. Rows: a5/a6 tested by NONE of the brief's rows → added `n1r`; (b) folders → added `c14`, `c15`, `c16`.
**Both predictions were borne out by the runs (n1r, c15, c16).**
Literal corrected in the blind part: the brief's `git grep -E '…\b'` matches no `Line::` site (ERE has no `\b`); with `-P`: 39 lines (19 `Owner::Ours` + 20 `Line::`).

### Comparison 1 — my (a) against the lane's N1 case table (STATUS_SERVICES.md:503-511)
Rows 1-6 and "record pid differs": agree (decided by `adoptable`, `mod.rs:469-503`). **Disagreement:** the table has no row for a daemon that changes under an adopted one; there `start_daemon`'s `Foreign` arm sets `RunningOutside` without `adoptable` (`mod.rs:667-671`, `daemon.rs:134`) → added row `n1r`. a16 (tray seal to any daemon) and the two race-only probes: READ.
### Comparison 2 — my (b) against the lane's write list (STATUS_SERVICES.md:520-530)
Every FILE name agrees. **Missing from the lane's list:** b1 `ensure_dir` (the folders `C(home)`, `S(home)`, `C(home)/relay`: made and chmod-ed by name, checked only by `start()`), and `settings_file::write_on` not looking at `coagent_dir` → added rows `c14`, `c15`, `c16`. Added rows in all: 4 of 6.

## Item 7 — scope and the map (TESTED; R-N6 none)
| Check | Result | Control |
|---|---|---|
| owned-list filter over `diff --name-only O H` (23 files) | **0 lines** | `746f8d5..9f73196`: 51 lines |
| protected paths (+ 17 `P`) `git diff --quiet B H` | **exit 0** | `746f8d5 B -- plugin templates`: exit 1 |
| `ui`, `capabilities`, `client.rs` `O..H` | exit 0 | — |
| `generate_handler!` O vs H | the same ten names, same order | — |
| `BACKLOG.md` O a byte prefix of H | true (394321 / 398745 B) | one flipped byte: false |
| names scan (24 files: changed files whole, appended BACKLOG bytes, commit message; 124 needles on the command line) | **0 owner/account/host/home/drive hits**; 67 generic folder-word hits (`coagent`, `cli`, `debug`, …) | planted line + `\u`-escaped name: both found |
| card ids over added lines | 0 | — |
The map (in STATUS before any product run): `mod.rs`/`daemon.rs` → (D) D1-D7, D9-D15, (Q) Q1-Q5, (E) E1/E4/E5, (R) R1-R3/R6-R8, (A) A1-A4 + `vec_check`; `record.rs` → D5, D6; `session.rs` → (E); `state.rs` → state lines; `relay.rs` → (R); `login.rs` → l1, l2; `commands.rs`/`tray.rs` → (H) by program; README → (W) + README block. Not selected (files unchanged O..H): (S), (K), l3, (G7) P-1..P-8, the 40 kills, coverage paths. First-check mutants: M-5, M-8, M-11.

## The suite (T) at H (TESTED; R-N3 from (T): none) — 105.1 s
build 0, fmt 0, clippy `-D warnings` 0, test 0, list 0; `Compiling coagent-app v0.0.1 (/private/tmp/qa-s2-f3efdf/h/apps/desktop/src-tauri)`. **57 passed, 0 failed**; every `sv_*` test ran; one `NOT RUN` print (`pr_make_plugin_live`, PLUGIN-RENDER's opt-in, as at O). **14 red-control lines printed** (quoted in STATUS; new: `sv_adopt_only_protected` "comparing the RECORD's arguments … accepts a record that lies", `sv_login_item` "the first statement is not the plain refusal", `sv_relay_banner` "the old address rule accepts 8.8.8.8, 100.64.1.2, …"). Test list vs O: **new** `sv_adopt_only_protected`, `sv_login_item_command_refuses_every_call`, `sv_no_write_through_links`, `sv_quit_bound`, `sv_seal_mark_per_session`; none gone. Longest socket: **98 B** (`Q/it/sv/kp10/…`, `sv_no_write_through_links`); the other 8 real-daemon `sv_*` tests 97.

## Item 1 — N1 (TESTED; R-N1: one) — 21:01:46-21:02:16
"Running" set at H: `Running`, `SessionOn`, `SessionOnPc`, `Restarted`, `RestartedRelink`, `SessionLeftOpen`, `RunningOutside` (its text says "running"; listed before the first row).
| Row | Planted | status gate/audit | Line after start | Start session | End | `shutdown` to it | Alive | s |
|---|---|---|---|---|---|---|---|---|
| d8 | by hand, ungated; record V | off/no | `RunningOutsideUnchecked` | refused | refused (`END_NOT_OURS`) | 0 | yes | 1.8 |
| n1a | wrapper, V − `--audit` | on/no | Unchecked | refused | refused | 0 | yes | 2.3 |
| n1b | wrapper, `--audit` only | off/yes | Unchecked | refused | refused | 0 | yes | 1.8 |
| n1c | other `--gate-dir`, honest record | on/yes | Unchecked | refused | refused | 0 | yes | 1.8 |
| n1d | V − `--gate-dir Q/sb`, lying record | on/yes | Unchecked | refused | refused | 0 | yes | 1.9 |
| n1L | n1d at a 103-byte socket | on/yes | Unchecked | refused | refused | 0 | yes | 1.8 |
| n1e | ungated; record = `/bin/sleep`'s pid | off/no | Unchecked | refused | refused | 0; sleep untouched | yes | 1.8 |
| n1p (control) | exactly V | on/yes | **`Running`, adopted** | `Ok`, one stop + restart (8g) | `Ok(false)` | 1 (8g) | — | 2.8 |
| n1pL (control) | n1p at 103 B | on/yes | **adopted** | as n1p | as n1p | 1 | — | 2.4 |
| **n1r** (added) | V adopted (`adopted_probe` 1 s), then replaced by an UNGATED daemon | off/no | after 8 s: **`RunningOutside`** "CoAgent's program: running (started outside this app; it is used as it is and not stopped)" | refused | refused | 0 | yes | 9.5 |
| D3 (control) | app child SIGKILLed; new start | — | `Running`, adopted, one daemon | | | | | 0.9 |
| D4 (control) | gated foreign, no record | — | Unchecked | refused | refused | 0 | yes | 1.2 |
Every action (start, Start session, End, reload, Quit) recorded per row in `logs/item1_rows.txt`; reload and Quit sent nothing to any planted daemon. **n1r is R-N1** (a running line while an unprotected daemon answers; the ruled standard: "neither stopped nor shown as running"). The PC (READ): `adoptable` `mod.rs:496-501` compares the record with itself after (i); CANNOT JUDGE by a run.

## Item 2 — N7 (TESTED; R-N2: one) — 21:03:44-21:03:49
Must-fire control `cctl`: both changes reported (`a` 5→6 B; `b` 0644→0600).
| Row | Link | Answers | Changes under `Q/out/<id>/` |
|---|---|---|---|
| c1 / c1b | `S/app.log` (present / absent) | start `FileRefused`; Start session **Ok**; End Ok | 0 / 0 |
| c2 | `S/coagentd.log` | `FileRefused`; Start session refused | 0 |
| c3 / c6 | `S/relay.log` / `S/relay.out` | `FileRefused`; "The meeting point did not start: a file … is a link …" | 0 / 0 |
| c7 | `S/coagentd.log.1` | `FileRefused`; Start session Ok (`.1` never renamed onto) | 0 |
| c4 / c9 | `S/daemon.json` / `S/relay.json` | `FileRefused`; Start session Ok ("record could not be written") | 0 / 0 |
| c8 | 16 record temp links | `Running`, records not written | 0 |
| c10 | 8 settings temp links | 8 × `Err(Io)`, 9th Ok | 0 |
| c11a / c11b | plist / 8 plist temp links | `Err(Io)` / 8 × `Err(Io)`, 9th Ok | 0 / 0 |
| c12 | `.Trash` → folder | `uninstall::run` `Err(Trash)`, nothing moved (daemon already stopped) | 0 |
| c13 (recorded) | `Application Support` → folder | `NeedSettings`; `CoAgent/service/` made inside the target | 3 (rated Note) |
| c14 (added) | `C/relay` → folder | Start session refused "The meeting point's folder cannot be used" | 0 |
| **c15 (added)** | **`S(home)` → folder** | start `CouldNotStart`; **Start session Ok** | **app.log, coagentd.log, relay.log, relay.out created through the link** |
| **c16 (added)** | **`C(home)` → folder** | start `CouldNotStart`; Start session refused; `settings_file::write_on` **Ok** | **`relay/` made and `settings.json` replaced through the link** |
The PC (READ): `open_log`'s Windows branch (`FILE_FLAG_OPEN_REPARSE_POINT` 0x0020_0000, plain-file check after); records/settings `create_new` + rename; CANNOT JUDGE by a run.

## Item 6 — Minors and the address rule (TESTED/READ; none failing)
- m1 End to a foreign paired daemon: refused in plain words; session live; audit unchanged; 0 stops (3.0 s). m2 `reload` after a swap: 0 stops to the stranger (2.4 s) — the line stays `Running` (counted under R-N1). m3 `logout_stop`: exactly 1 `shutdown requested` (0.3 s); busy branch READ: one stop via `send_shutdown`, only to an adoptable daemon. m4 tray timer READ (`tray.rs:171-196`, `mod.rs:1355-1417`): never past a refusal or a live session, relay stopped first, nothing sent to the daemon. m5 `cmd_login_item`: refused as the first statement for every call (`commands.rs:130-133`).
- Address table (brief's list = **47** values: 46 graded + 1 recorded): **46/46 as the table**; `192.168.255.255` accepted (recorded; README says so). No public or 100.64 value accepted.
- The words through the service (`Listen::HomeNetwork`, nine refused values): one sentence each ("This Mac's home-network address could not be used: <why>."), no relay, `lsof -iTCP:7443 -sTCP:LISTEN` empty before and after.

## Item 5 — the Major (TESTED on real daemons; R-N5 none)
READ: the mark is `(Instant, FNV-1a(session_id))`, cleared at every Start session (`mod.rs:891`), skip only for the same non-zero session within 10 min (`:1114-1118`). The lane's test fakes the failed filing through a socket proxy. Way (2) as written (`D/audit/archive` 0500) did NOT fail the seal: the daemon files under `D/audit/<device id>/archive/`. Corrected once: that folder 0500 → **a real seal failed**: End refused ("…so the session was NOT ended. If you press End session again within 10 minutes …"), session live; the joiner ended it; a NEW session's End 1.6 s later **filed a new bundle (3029 B) and ended normally**, no "ending without filing". (`logs/item5_mj2.txt`, 4.0 s.)

## Item 3 — mutants (TESTED; R-N3: one)
| Mutant | Edit (each copy differs from `Q/h` by it alone) | Test | Result |
|---|---|---|---|
| **M-4** | raw `Shutdown` before `send_shutdown` (`mod.rs:830`) | lifecycle, session_order, adopt | **SURVIVED** (exit 0, 46.6 s); daemon logs 1 request; app.log "the stop request got no usable answer" ×6 → SIGTERM sent (`mod.rs:839-845`) |
| M-12 | `adoptable` always Ok | `sv_adopt_only_protected` | RED `:85` `left: Running` (21.9 s) |
| M-13 | app.log open without no-follow | `sv_no_write_through_links` | RED `:37` "6 (app.log): written through the link" (22.2 s) |
| M-14 | mark not cleared, key ignored | `sv_seal_mark_per_session` | RED `sv_support/mod.rs:325` (B ended unfiled) (25.1 s) |
| M-5 | `end` before the seal | session_order | RED (23.5 s) |
| M-8 | reap check skipped | `sv_relay_reaped` | RED `:104` (22.9 s) |
| M-11 | Quit runs the end sequence | session_order | RED `:72` `left: Exit` (22.0 s) |
Every run's log shows `Compiling coagent-app v0.0.1 (/private/tmp/qa-s2-f3efdf/m<n>/apps/desktop/src-tauri)`. Harness re-runs: `d8` on `Q/m12x` reports the fault (`Running`, Start session Ok, 1 stop); `c1` on `Q/m13x` reports it (target app.log 5 → 231 B). My rows are not blind.

## Item 4 — N12 and N14 (R-N4: one)
- The lane's five changed sentences: :77 (socket prints) true; :415/:553 (login item refuses every call) true; :368 (logout "ours") true; :554 (`quitting` set under the lock) true; :400 (9d "against a real daemon whose filing fails") **wider** (a proxy fakes it; disclosed in its parenthesis; my mj2 shows the behaviour holds) — Note.
- Sweep (each/every/all/only/never) over the lane STATUS from ADDENDUM-3: 42 hits (control 43). **:518 "Both folders are checked at every start … So only a program already running as the owner could use the window": FALSE by c15/c16** → R-N4. :534 (a second request to the same process is never received) true as stated, but see M-4.
- N14, three repeats (relay down 60.7-60.8 s; lane 61.2-62.4 s): M/d and M/j connected at the same moment after **77.6, 52.4, 87.8 s** (lane: 51.3, 91.1, 55.2, 77.1, 96.4). Least 52.4, most 87.8. Outcome row "other" as the lane says (a daemon-lane Note, BACKLOG entry present, append only). **The owner sentence ("may wait up to about 1.5 minutes (96 s measured) … It does connect without any action") is TRUE** against all eight runs.

## Carried cells (R-N7 none)
30 rows of the map, each once, all exit 0; 26 identical to [V1]'s rows (normalised); d5, d6 changed only as the ruled N1/m1 change (foreign daemon now `RunningOutsideUnchecked`, End refused); r1_r3 an `lsof` device id. (A) vectors: `vec_check` REAL MATCH ×5 (a1, a2 with exclusion, a3 with and without the relay pair, a4 `my ws é`), controls fired ×5. README block: `rd_run.py` (cwd `Q/h`, targets `Q/rd/app`, `Q/rd/root`, scratch `Q/rd/it`): **exit 0, 120.1 s**; build, fmt, clippy, root build, test (34 `test result: ok` lines, 56 passed, 0 failed), the four `cargo deny … check licenses` all `licenses ok`; no FAILED, NOT RUN or SKIPPED (`logs/RD.log`).

## Findings against the lane
**NO GO — CLOSED FIX LIST (hand to the build seat as it stands):**
1. **R-N1 — an unprotected stranger shown as "running" after the adopted daemon is replaced.** `service/mod.rs:765-772` (`watch_adopted` counts a probe `Up` with another pid as a miss) → `died` `:740-746` → `start_daemon` `:667-671` (`s.pid != child_pid` → `Owner::Foreign`, `Err(StartError::Foreign)`) → `daemon.rs:134` `StartError::Foreign => Line::RunningOutside` ("…running (started outside this app; it is used as it is…)"); also `:645-649` (2d) overwrites `classify`'s `RunningOutsideUnchecked` with it; `reload` `:1179-1216` keeps `Running` when the answering daemon is not the held one (row m2). Reproduce: `python3 -I Q/w/rows.py <qa_sv_run binary> n1r` (and `m2`). Fix in words: wherever a daemon answers that is not the one the app holds, set the line through the same `not_ours` path (`RunningOutsideUnchecked`, logged "left alone"), never `RunningOutside`; retire `Line::RunningOutside` (`state.rs:17-18`, `:75`) or keep it only for a daemon that passes `adoptable`; when the watcher sees ANOTHER pid answer, call `not_ours` rather than `died`/`start_daemon`; add the n1r and m2 scenarios to `sv_adopt_only_protected`.
2. **R-N2 — a link at the `service/` or `CoAgent` folder is written through on Start session.** `daemon.rs:232-256` (`ensure_dir`) runs only from `start()` (`mod.rs:376-380`); `session_start` (`mod.rs:880-987`), its 8g restart, `died`, `reload` and the End restart open `service/*` (`record.rs:142-184` `open_log`, `record::write`) without re-checking the folders; `settings_file::write_on` (`settings_file.rs:22-45`) never looks at `coagent_dir`. Reproduce: `QA_ROW=c15 python3 -I Q/w/rows.py <bin> cplant` (and `c16`). Fix in words: before ANY open or write under `C(home)`/`S(home)` (every action, not just app start), check with `symlink_metadata` that `C(home)`, `S(home)` (and `C/relay` where used) are real folders of the owner, not links, else refuse with `FileRefused`; make `write_on` refuse a `coagent_dir` that is a link; add c15/c16 rows to `sv_no_write_through_links`.
3. **R-N3 — M-4 survives: a doubled stop request is not caught.** The daemon logs one request; the app logs "the stop request got no usable answer" and sends SIGTERM (`mod.rs:839-845`). Reproduce: `MUTANTS=4 bash Q/w/run_mutants.sh` → exit 0. Fix in words: count the `shutdown` REQUESTS the app sends per stop at the socket (a front like `sv_seal_mark_per_session`'s `Front`) and assert exactly one, and/or assert app.log holds no "no usable answer" line after each clean stop; show M-4 red.
4. **R-N4 — STATUS_SERVICES.md:518 is false** ("Both folders are checked at every start … only a program already running as the owner could use the window"). Fix: correct it after fix 2 (state where the folders are checked).

**Minor**
- M1. After `start()` answers `FileRefused` ("CoAgent's program: not started…"), Start session still starts the daemon and relay (c1, c1b, c4, c7, c9): with `app.log` a link the app runs with no log at all; with `daemon.json` a link the daemon runs UNRECORDED and the next app start cannot adopt it. `mod.rs:880-987`. Reproduce: `QA_ROW=c4 … cplant`. Fix: Start session re-runs the `SERVICE_FILES` check and refuses while it fails.

**Notes**
- N1. c13: a link at `<home>/Library/Application Support` is followed: `CoAgent/` and `service/` are made inside the target (`daemon.rs` `ensure_dir`'s parent look uses `fs::metadata`). Recorded, not R-N2.
- N2. c12: uninstall's `.Trash` refusal comes after the daemon is stopped (`uninstall.rs:127-130`): the owner's program is stopped and nothing else happens.
- N3. `0.1.2.3` is refused with the "public internet address" words (0.0.0.0/8 is "this network"); wording only.
- N4. Lane line :400 says 9d ran "against a real daemon whose filing fails"; its test fakes the failure (disclosed); my mj2 ran it for real: true in substance.
- N5. Tray "File away the log" / `cmd_audit_seal` sends `AuditSeal` to whatever daemon answers, foreign included (`tray.rs:64-73`; READ; APP-SHELL code in lane files).
- N6. N14: reconnection after a one-minute relay outage is 52-96 s (daemon back-off; BACKLOG, daemon lane).
- N7. The checker's own `d5`/`d6` rows changed as ruled (not a finding).

## Findings against the coordinator
- C1. §1's `git grep -n -E '…\b'`: ERE has no `\b`; it prints only the 19 `Owner::Ours` lines. Corrected to `-P` (39 lines).
- C2. §0 "`main` = `B`": false (main = `71a85fcd…`); the RULED header already says so. Corrected by the header; not STOP Q1.
- C3. §0 asks to quote the commit message; §1 forbids reading it during the blind part. Deferred to after the blind list.
- C4. Item 6 "these 48 values": the list holds 47 (46 graded + 1 recorded).
- C5. Item 5 way (2) `D(home)/audit/archive/`: the daemon files under `D(home)/audit/<64-hex device id>/archive/` ([V1] E1's "archive/seg-…" is relative to that). Corrected once; it then worked.
- C6. §3's predicted 97-byte suite socket (`Q/it/sv9999/home`): the real folder shape is `Q/it/sv/<tag><n>/home`; longest 98 (under 103).
- C7. Item 3 "M-4 must be RED on the count's own assertion": a count of the DAEMON's `shutdown requested` lines cannot see a second request to the same process (the daemon does not log it; lane :534 is right on that). The mutant's real effect (app.log "no usable answer" + SIGTERM) is what a test must look at. Graded R-N3 by the letter; Friday may rule.
- C8. Grading of `RunningOutside` as a "running" line (n1r): written in STATUS before the first row; it is the line's own word "running". If Friday rules otherwise, R-N1 falls and the effect is a misleading tray line (Major).
- C9. The map's README block: the block is byte-identical at H (only two sentences added); I ran it because my map selected it.
- AFTER-BLIND rulings applied as ruled: point 6 (address NO GO only for public/100.64), point 13 (N1 standard), FOR FRIDAY 3 (pid-matched planted daemons graded by the lane's table), positive controls by effect, c13 recorded, the Major tested only if a real filing fails (it did, after C5), three step-5 repeats, three first-check mutants.

## For the owner, in plain words
The app now leaves alone every CoAgent program it did not start or cannot vouch for, and refuses to start a session on one (nine planted cases). One gap remains: if its own program is replaced by an unprotected one while the app runs, the menu says the program is "running … used as it is". Writing through a link is refused at every file name. It is not refused at the CoAgent and service folders, and the app writes its logs through such a link once you press Start session. A failed log filing now belongs only to its own session: I made a real filing fail, and the next session filed its log normally. After the meeting point has been down for about a minute, reconnecting took 52 to 88 seconds in my runs, as the lane says.

## What was NOT checked
- The app launched or clicked; any window; the tray menu by hand.
- Any home-network listen, the macOS incoming-connections dialog, a local-network question (only refused addresses went through the service; accepted ones only through the function).
- The real login item and its macOS notice; a real logout or log-off (only `logout_stop()` called).
- Anything on the PC: no run, no type-check (Windows branches READ only).
- The cells the map did not select: (S), (K), l3, (G7) P-1..P-8, the 40 kills, coverage paths, M-1, M-2, M-6, M-7, M-10.
- Races: the two probes without a pid check (`mod.rs:433-436`, `:971-972`), `ensure_dir`'s chmod-by-name window, the tray timer firing mid-stop: READ only.
- Every closed set's limits: nine item-1 rows + n1r, 17 plant rows + one control, 47 address values, nine words, three repeats of ≤300 s, seven mutants, two harness re-runs, one suite run, 30 carried rows.
- Process notes (mine): one `cd` inside a hashing command at set-up; a stray link `Q/tools/cargo_bin_link`; a harness edit that went bad before any run (undone exactly, STATUS); `Q/s/d8`, `Q/s/c1`, `Q/out/c1` moved to `*.run1` before the re-runs.

## End of check (21:27:48 AEDT)
- `pgrep -fl qa-s2-f3efdf`, `pgrep -fl coagentd`, `pgrep -fl 'coagent relay'`: nothing (exit 1 each). `lsof -nP -iTCP:7443`: nothing.
- LaunchAgents record 1 = `44ff8f74714df2fae8cfc80e1fa2b5b7bea507b62ec2ef744c6e4c4d5e28e590` = record 0.
- `du -sh Q`: 14G (nothing removed).
- Nothing written outside `Q`, this verdict, its evidence folder and the STATUS file; no branch edited, committed or pushed; no window, login item, dialog, model run or PC program.
