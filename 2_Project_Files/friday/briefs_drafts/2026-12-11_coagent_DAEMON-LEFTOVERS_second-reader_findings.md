# DAEMON-LEFTOVERS draft: second reader's findings (2026-12-11)

Text under read: `B/2026-12-11_coagent_DAEMON-LEFTOVERS_brief_DRAFT.md` (61 032 bytes, 283 lines). Base: `git ls-remote origin main` read `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (RAN, 2026-12-11). Every `path:line` below is at that SHA, read with `git show` / `git grep` only. Tags: READ (opened at the line), REASONED (followed by reading, not run), [DR-2] (the second reader's reading of what code will do, unverified by run).

## Answers on the conditional rulings

- **R6 (cap 10 s) STANDS.** The relay refuses per address only by token buckets and connection caps, with no ban or lasting penalty: accepts 5/s burst 40, connections 16, control operations (`chan.open`, `chan.create`, `chan.slots`, mailbox open/join) 2/s burst 30 (`crates/coagent-relay/src/limits.rs:46`, `:60-64`); an empty bucket refuses that one connection (`meter.rs:118-120`) or answers `rate_limited` and cuts that one connection (`server.rs:594-606`); the per-address entry holds buckets and a connection count only (`meter.rs:25-65`). `git grep -i -E 'strike|penal|\bban|banned|blocklist|cooldown'` over `crates/coagent-relay/src`: 0 hits; control `RateIp` in the same search: 6 hits. A reconnect attempt costs 1 accept and 1 operation (joiner) or up to 4 (convener: open, create, slots, open: `link.rs:318-357`). Two facts make the cap irrelevant to the relay: the daemon's own attachment bucket (5, one more per 12 s, `recovery.rs:95-96`, `:2107-2128`) bounds the steady pace to about one attempt per 12 s per session whatever the cap, and the early 1 s, 2 s, 4 s steps exist today. About five conveners behind one address failing in step would reach the sustained operation rate; the burst covers the start. While the relay is down nothing reaches it; a restarted relay's per-address table is new (in memory, `meter.rs:84-97`). No lower cap is needed for the relay's sake.
- **R8 (re-send `chan.open` up to 4 times, 250 ms apart) STANDS at the relay, with one correction.** A `chan.open` is accepted only in `Mode::Fresh` (`server.rs:710-718`); a refused one is answered with an error frame and the connection stays `Fresh` and open (`server.rs:738`; `NotFound` at `state.rs:608-611`); each costs one operation token (`server.rs:719`). Five per attempt are inside the burst of 30, also with both daemons on one address. Correction: the convener creates the channel and registers the slots in TWO operations (`link.rs:327-352`); between them a joiner's open is answered `Unauthorized` "slot not registered or bad token" (`state.rs:612-619`), which the draft's loop treats as final. The loop must also retry an `Unauthorized` that follows a `NotFound` (REPLACE 15). And R8 collides with an existing test (finding 2).

## Findings, in order of weight

1. **NO GO as drafted: R9 makes an existing test time out.** `crates/coagent-daemon/tests/dn_cert.rs:86-90` waits up to 120 s until the guest's log holds the per-attempt line `session link down (relay identity changed (pin mismatch)); reconnecting` (`:17-18`) at least 3 times. Item 9 makes it appear once per change, so the wait never ends. That test runs in the final clean run and in the red rows `pin_mismatch_dropped` and `identity_field_never_set` (`scripts/red-controls-daemon.sh:262-263`). The draft's Item 9 says "`tests/dn_cert.rs` reads the per-attempt line [CF]" but only plans a STOP for a changed assertion value, not for a wait. Fix (REPLACE 16, keeping R9 as ruled): one named edit of that wait, counting attempts by `status.session.reconnects` (each failed attach is one `LinkDown`, `recovery.rs:977-983`, counted at `:1174`), with `DOWN_CHANGED` kept in use (it would otherwise be dead code under `clippy -D warnings`). Both red rows still fail at the earlier wait `:77-81` [DR-2]. **Needs your ruling** (an existing-test edit); if refused, Item 9 becomes record-only.
2. **NO GO as drafted: R8 breaks an existing assertion.** `tests/dn_g28.rs:74` asserts `(not_found lines, reconnects) == (1, 1)` for a 700 ms hold on the convener's `chan.create` (`:72`). The new 1 s window heals that hold: (0, 0). The draft even names this test as the model for its `dl_` test. `dn_g28.rs:1-3` calls itself "a FINDING, not a test of a fix". Fix (REPLACE 15): one named edit, the hold `700` to `2000` and its doc figure (`:5-6`), no assertion changed. Why 2000 [DR-2]: the first window ends before the create; the joiner's next attempt (back-off 1 s, ±25 %) either finds the channel or heals inside its own window, giving one line and one reconnect; any hold from about 1.3 s to 2.7 s gives (1, 1). **Needs your ruling** (an existing-test edit). The control half (`:77-81`, no hold) accepts (0, 0).
3. **STOP-class, R8 loop: `Unauthorized` between create and slots** (see R8 answer). Without it, the `dl_` test's "no session link down line" can fail now and then, and the real race heals only part of the time.
4. **Item 6's test cannot go red reliably, and its bound is too tight (would have caused a NO GO or a spurious `STOP Q3`).** (a) Red: under `backoff_cap_ignored` (60 s cap) the time from the relay's return to `connected` depends on where the attempt schedule lands: waits are 45-75 s once at the cap (`recovery.rs:868-873` jitter ±25 %, `:1175-1176`); an attempt can land a few seconds after the return, and the 30 s assertion then passes under the variant. A deterministic red: count attempts during a 90 s outage. With 10 s, at worst jitter, attempts land by 1.25, 3.75, 8.75, 18.75, 31.25, 43.75, 56.25, 68.75, 81.25 s: 9. With 60 s, at best jitter: 0.75, 2.25, 5.25, 11.25, 23.25, 47.25 s: 6. Threshold 8 [DR-2]. (b) Bound: after a relay restart the relay is empty; a joiner whose first attempt comes before the convener has re-created the channel gets `NotFound` and returns (`link.rs:319-322`), then waits one more period. R8's 1 s window does not cover that. The SERVICES runs (BACKLOG :2196: 51.3 to 96.4 s, 3 of 5 over 60 s) fit "sometimes two periods". The attachment bucket also makes the steady pace about 12 s, not 10 s, once an outage has lasted about 2-3 minutes (`recovery.rs:95-96`, `:2107-2128`; `docs/DAEMON.md:404-405` says the same). Expected: about 12 s usually, at most about 25 s plus a 100 ms tick. "Twice the cap" (20 s) would stop on an honest run. REPLACE 2, 13, 20, 27, 32, 34.
5. **Item 7 (R7): the test races, and the retry on every call blocks the engine.** (a) Test (7) relies on "the old relay frees within the window" after a SIGKILL. The old guard kills its relay within milliseconds of the pipe's end (`relay_child.rs:673-681`), usually before the new daemon tries, so the base often passes and `saved_port_once` does not go red. Deterministic instead: wait for the old pids to be gone (as `tests/rr_retry.rs:88-90`), hold the port with a listener the test owns, drop it 1 s after the restart (saved port), or 5 s after it (new port and the line). (b) `ensure_own_relay` has three callers: `restore` (`engine.rs:1041`), the R6 retry clock on the tick (`:3338`), and `on_relay_exited` (`:3390`, which has already waited up to 3 s in `wait_pid_gone`, `:3380`). A 3 s retry on the tick path blocks the engine (IPC, link events, recovery clocks) for 3 s at every due retry while the port stays taken. Scope it to `restore` only. That also keeps `docs/DAEMON.md:511` ("same port if free") true. During `restore` the engine loop has not started and the stop signals are not installed yet (`engine.rs:547-548`, `:555-556`): IPC requests queue (the accept task runs) and a SIGTERM takes the default action, as during today's single start. (c) Don't retry a `BANNER_MISMATCH` (`relay_child.rs:382-395`; each costs up to 5 s). (d) A peer holding the old address gets refused connects and backs off; falling back to a new port is today's behaviour (the `relay.moved` line). REPLACE 3, 14, 21.
6. **FROZEN misses the status key-path pin.** `tests/aw_off.rs:15-103` lists every `status` key path, and `:170-171`, `:175-186`, `:240-244` compare the WHOLE sorted set: idle, in a live session paired in this life (both sides), and after `end`. `git grep -l 'key_paths'` over `crates`: only `aw_off.rs`. So R10's `session.restored` must be ABSENT (never `false`) for a session paired in this life (R10 (a) is right; (b) would fail). No item may add a `status` key in those states, and Item 11's latch must not appear in `status`. REPLACE 9, 10, 17, 30, 31, 45.
7. **Item 1 (R2): pid reuse, order, bound, scope.**
   - How the pid is learned: once, at spawn. The guard prints `relay-guard: relay pid <n>` right after spawning the relay (`relay_child.rs:645`); the daemon parses it from the guard's stdout (`:363-364`) and stores it (`:373`, `:440`). There is no later check (no process group, start time or parent).
   - Reuse window in the draft's order (kill after the guard is killed): if the relay has already exited, its zombie belongs to the stopped guard. Once the guard dies the zombie is reaped by the system, and its pid can be reused before `pid_alive`/`kill_pid` run (`:466-498`). The banner path (`:389-393`) and `on_relay_exited` (`engine.rs:3375-3381`) carry the same window today.
   - Fix (REPLACE 12): kill the relay BEFORE killing the guard. At that point the guard is alive (its `wait` did not return), so the relay is still its child, running or a zombie the stopped guard cannot reap, and its pid cannot be reused. Then kill and reap the guard, then `wait_pid_gone(≤ 2 s)`. The wait goes last because a zombie may answer `kill -0` until reaped (NOT ESTABLISHED on macOS; the seat says).
   - Residual: a guard that is NOT stopped, has reaped its relay and still fails to exit within 5 s. Not testable (no test can plant a pid reuse). Promise 1's "is ever signalled" claims more than any test covers: reworded (REPLACE 1).
   - A parent check (`/bin/ps -o ppid= -p <pid>` equal to the guard's pid) would close the residual, but no test can show it red. Not added: **yours to rule** if wanted.
   - Bound: 5 s + two `/bin/kill` runs + reaping + ≤ 2 s ≈ 7.1 s, inside `stop`'s 8 s (`relay_child.rs:454`). `shutdown` adds a flush and 50 ms (`engine.rs:3396-3418`). SIGTERM goes through the same `shutdown` (`engine.rs:573`, `:589`). So the exit stays inside the app's 10 s `EXIT_WAIT` (`apps/desktop/src-tauri/src/service/mod.rs:104`, `:1094`; one SIGTERM, then 10 s, never SIGKILL: `:1103-1109`).
   - `end` already answers only after the stop (`engine.rs:2465`, `:2483-2484`), over the app client's 5 s (`src/client.rs:34`) in the stuck-guard case. This is true at main; the app's session daemon has no relay child.
   - Scope: this fix covers ONLY the relay `coagentd` starts itself (`coagentd relay-guard` → `coagent relay --listen 127.0.0.1:<port> --identity-stdin`, `relay_child.rs:622-637`). The app's session relay (`coagent relay --listen … --allow-non-loopback --identity-file …`, `service/relay.rs:202-213`, BACKLOG :2139) is a different process started by the app, and is NOT covered.
8. **Added Item 11 (BACKLOG :2075) needs a latch, and its field cannot go in `Pend`.** `Machine::channel_proven()` is `live.is_some() && live_since.is_some()` (`recovery.rs:724-731`) and turns false again once `live` is cleared after a lost link (`recovery.rs:719-723`), so a bare map would flip a proven link back to "confirming" at every outage. The latch is set at the end of `drive` (`engine.rs:3038`), the one place the machine changes. `Pend` literals are built inside the four pairing commands (`engine.rs:1736`, `:1832`, `:1918`, `:2034`), so the field goes in `Sess` (literals in `restore` `:1025-1039` and `new_sess` `:1437`, already touched by Item 5). `pend` is never cleared (only replaced; `self.pend = ` at those four lines), so "done" stays shown after a link today: the rule is "Done and a session exists and not latched → confirming".
   - Readers: the app reads only `pairing.state == "waiting"` (`views.rs:58`, used at `service/daemon.rs:405`).
   - Tests and docs: no daemon test, app test, script or doc compares `"done"`. `git grep '"done"'` over the daemon, apps, docs, preview and scripts gives only `engine.rs:1495`, a shell `done` in `pk_scripts.rs:111`, `:215`, and a mailbox reason at `link.rs:629`; control `"waiting"`: 20+ test hits.
   - Invite rule: unchanged (`engine.rs:1611-1618` reads `PendState::Waiting`; `docs/DAEMON.md:262`).
   - Both roles: the map is one place, and the joiner's "done" has the same gap. **Yours to rule** if you want the convener only (gate on `p.role == PairingRole::Inviter`).
   - Written as Item 11 (REPLACE 26), with tests, two reds, the docs row and the differential cell.
9. **The standing rules are not "copied with these changes only".** The draft drops three clauses of the model (`2026-11-29_coagent_GATE-BIND_brief.md`):
   - `:160`: "(the counter matches only that form)";
   - `:163`: "Hits on lines byte-identical to a base line are reported as such.";
   - `:170`: the session-id / `tool_use_id` / `_meta` and generated-test-id sentence.

   It also changes "Friday" to "the coordinator" and adds a clause to the compaction rule, without listing either. A byte check like the model's `:220` would fail. REPLACE 36 to 39.
10. **No PARALLEL SEATS section** (the model has one, `:222-224`). Written from your list (REPLACE 41). The draft names CONVERSATION as an appender to `build.rs` and the red script, and forbids `conversation.rs`. CONVERSATION is not in your list of this round's seats: harmless as a forbidden path, but **say whether it runs**.
11. **W-10 "NOT ESTABLISHED" is settled.** The session record becomes `self.sess` in `Engine::restore` (`engine.rs:918`; the `Sess` literal `:1025-1039`), called at `:547-548` before the engine loop. Item 5's field also needs the `Sess` struct (`:269-289`) and `new_sess` (`:1437`). REPLACE 8, 11, 17.
12. **R13 names one docs place; there are two.** `docs/DAEMON.md` states the session back-off as 1 s → 60 s in §4 at `:405` and `:510`; `:518` is the relay child's restart clock (unchanged). REPLACE 23, 47.
13. **R3 (`:815`'s log line) is safe.** No test, app file, script or doc parses `relay guard exited by itself`, `relay guard stopped` or `killed after the 5 s wait` (`git grep -i` over crates, apps, scripts, docs and preview: hits only in `relay_child.rs:412`, `:425-429`). The app copies the daemon's stderr to a file it never parses (`service/daemon.rs:89-92`, `:290-322`).
14. **R4/R5 `end` fields are safe.** The one whole-reply compare is the fresh daemon's `{"ended": false}` (`apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs:42-45`), whose path stays untouched. Everything else reads `["ended"]` or `["ok"]` (`service/session.rs:125`; daemon tests, e.g. `aw_off.rs:238`). `rr_never_printed.rs:118` keeps the reply only for its scan. The app reads replies as `serde_json::Value` with no `deny_unknown_fields` on `end`. Note: an `end` with a waiting pairing AND an already-ended session answers `ended: true` today (`engine.rs:2448-2467`); with R4 and R5 both fields appear. Allowed, but the seat must expect it.
15. **H2 note (R14 :332), not this half:** recommendation (a) "not counted in `lost_outbound`" changes `tests/recovery_model.rs:3178`, which asserts `lost_outbound == 300` after a peer stated position 0 with 300 acknowledged: a STOP in H2 unless that brief names the edit. REPLACE 25.
16. **W-1 is stated too strongly.** The app's session flow restarts the daemon with its relay's flags before a session (`service/mod.rs:1231-1242`). Other app starts pass no relay flags (`service/mod.rs:1519`; `mac_args(…, None)`, `daemon.rs:145-175`). Whether an invitation can reach such a daemon is NOT ESTABLISHED. Also, the app test `as_ipc_against_a_real_daemon.rs:57-59` drives a daemon that DOES start its own relay child (no relay flags, `invite`); it is not stopped with a stuck guard, so it is unaffected. REPLACE 7.
17. **Item 0's Q1 diff list misses paths the brief now rests on:** `crates/coagent-relay/src` (R6, Item 8; RELAY-NOTES works there), `apps/desktop/src-tauri/src/views.rs`, `client.rs` (FROZEN, Item 11). REPLACE 6.
18. Low: the banner loop takes the pid from ANY stdout line with the guard's prefix (`relay_child.rs:359-370`), and the relay's stdout is the guard's (`:634`). The guard prints first and the relay prints nothing before reading its identity, so this is REASONED harmless. Recorded only.

Checks the commission asked for, with no finding: nothing ordered touches `gate.rs`, `datadir.rs`, `store.rs`, `ipc.rs`, `main.rs`, `recovery.rs` (read only for `channel_proven`), `watch.rs`, `activity.rs`, `audit.rs`, another crate, a Cargo file or `apps/**`. The only out-of-OWNED edits are the two named test edits of findings 1 and 2, which need your ruling. Red mechanism: `DN_RED` (`build.rs:194-212`) feeds the check-cfg list and the variable's guard (`:358-386`); appending names to its end is a list append. Rows use `variable|name|package|target|test|item` (`scripts/red-controls-daemon.sh:19-20`); there are 217 rows (`^  "COAGENT_RED`, count RAN). Item 2 (R3) has no red: its promise is REASONED only, as the draft says.

## Replace blocks (each OLD copied from the draft; each occurs exactly once in it, counted by program)

### REPLACE 1 (promise 1 claims more than any test covers; add the order and scope)
<<<OLD
1. When `coagentd` stops its own relay child (at `end`, at `shutdown`, at SIGTERM) and the guard has to be killed after its 5 s wait, the relay it started is stopped too, by the pid its own guard reported. No relay process the daemon did not start is ever signalled. (BACKLOG :1614.)
OLD>>>
<<<NEW
1. When `coagentd` stops its own relay child (at `end`, at `shutdown`, at SIGTERM) and the guard has to be killed after its 5 s wait, the relay it started is stopped too, by the pid its own guard reported, signalled before the guard is killed so that the pid is still the guard's child (Item 1). Measured on the stuck-guard shape; the app's own session relay (BACKLOG :2139) is a different process and is not covered. (BACKLOG :1614.)
NEW>>>

### REPLACE 2 (the reconnect promise: bucket and the second period)
<<<OLD
4. A session whose relay comes back after an outage reconnects within the ruled cap (recommended 10 s plus jitter) instead of up to 60 s plus jitter. (BACKLOG :2196; R6.)
OLD>>>
<<<NEW
4. A session whose relay comes back after an outage reconnects with the back-off capped at 10 s (the coordinator's ruling R6): about 12 s after the relay listens again in the usual case, at most about 25 s (one more period when the joiner reaches the restarted relay before the convener has re-created the channel), instead of up to two 60 s periods plus jitter. (BACKLOG :2196; R6.)
NEW>>>

### REPLACE 3 (R7 is scoped to the start with a restored session)
<<<OLD
5. A host daemon restarted while its old relay is still releasing the port gets the saved port back if it frees within a short bounded wait, so the joiner needs no `relay.moved` line in that case. (BACKLOG :789; R7.)
OLD>>>
<<<NEW
5. A host daemon restarted while its old relay is still releasing the port gets the saved port back if it frees within 3 s (at start, when the saved session is restored; the relay child's later restarts keep their single try), so the joiner needs no `relay.moved` line in that case. (BACKLOG :789; R7.)
NEW>>>

### REPLACE 4 (the added item's promise)
<<<OLD
8. Records: the daemon-side guard-exit line no longer comes before the engine is told (BACKLOG :815, its 2026-11-25 R-3 line); resolution entries appended for every entry the coordinator rules "record only".
OLD>>>
<<<NEW
8. Records: the daemon-side guard-exit line no longer comes before the engine is told (BACKLOG :815, its 2026-11-25 R-3 line); resolution entries appended for every entry the coordinator rules "record only".
9. `status.pairing.state` reads `"confirming"` from the welcome until the other side has proven itself on the session channel, then `"done"` as today, and stays `"done"` after a later outage (BACKLOG :2075, trust read M-1; moved into this lane by the coordinator; Item 11).
NEW>>>

### REPLACE 5 (R15 as ruled, and Item 11)
<<<OLD
**The P entries (264, 2100, 2058, 2090, 2126, 1619) are recommended for PAIR-HARDEN** (R15); none of them is in H1, and H1 touches no pairing function (W-10).
OLD>>>
<<<NEW
**The P entries (264, 2100, 2058, 2090, 2126, 1619) wait for a later daemon round** (the coordinator's ruling R15: PAIR-HARDEN holds only the crypto and proto crates): recorded here, not built now; none of them is in H1, and H1 touches no pairing command (W-10). H1 also takes BACKLOG :2075 (trust read M-1), moved from PAIR-HARDEN by the coordinator (Item 11).
NEW>>>

### REPLACE 6 (Q1's diff must cover every path the brief now rests on)
<<<OLD
`git diff d3f9f3f origin/main -- crates/coagent-daemon apps/desktop/src-tauri/src/service apps/desktop/src-tauri/tests docs/DAEMON.md scripts/red-controls-daemon.sh | wc -c`
OLD>>>
<<<NEW
`git diff d3f9f3f origin/main -- crates/coagent-daemon crates/coagent-relay/src apps/desktop/src-tauri/src/service apps/desktop/src-tauri/src/views.rs apps/desktop/src-tauri/src/client.rs apps/desktop/src-tauri/tests docs/DAEMON.md scripts/red-controls-daemon.sh | wc -c`
NEW>>>

### REPLACE 7 (W-1 stated too strongly)
<<<OLD
The installed app never uses it:
OLD>>>
<<<NEW
The installed app's session flow does not use it (before a session the app restarts the daemon with the flags of its own relay, `service/mod.rs:1231-1242`, read by the second reader; some other app starts pass no relay flags, `service/mod.rs:1519`, and whether an invitation can reach such a daemon is NOT ESTABLISHED):
NEW>>>

### REPLACE 8 (W-10: the restore place is found; Items 5 and 11 add functions)
<<<OLD
`on_link`'s `LinkEvent::Down` arm (`:2980-2996`), and the place the session record is loaded at start (the seat finds it; NOT ESTABLISHED by the drafter); `link.rs` `run_link`'s attach (`:317-323`).
OLD>>>
<<<NEW
`on_link`'s `LinkEvent::Down` arm (`:2980-2996`); for Items 5 and 11 the `Sess` struct (`:269-289`), `Engine::restore` (`:918`; its `Sess` literal `:1025-1039`, found by the second reader), `new_sess` (`:1437`; its `Sess` literal), the `status` pairing map (`:1491-1501`) and the end of `drive` (`:3038`); `ensure_own_relay`'s call in `restore` (`:1041`) and its two other calls (`:3338`, `:3390`) for the argument of Item 7; `link.rs` `run_link`'s attach (`:317-323`).
NEW>>>

### REPLACE 9 (FROZEN: the status key-path pin the list missed)
<<<OLD
6. **Not frozen** (a change shows only as a placeholder text or a timing): `end`'s other cases, `invite`'s `session_active` (never compared), added fields in `status`, the back-off, every pairing error text and `CODE_DEAD_TEXT` (never read; only codes are) [SR].
OLD>>>
<<<NEW
6. **Not frozen** (a change shows only as a placeholder text or a timing): `end`'s other cases, `invite`'s `session_active` (never compared), added fields in `status` as far as the app goes (but see 7), the back-off, every pairing error text and `CODE_DEAD_TEXT` (never read; only codes are) [SR].
7. **The `status` key paths (a daemon test pins them):** `tests/aw_off.rs:15-103` lists every `status` key path, and `:170-171`, `:175-186`, `:240-244` compare the WHOLE sorted set, idle, in a live session paired in this life (both sides) and after `end` (read by the second reader). So no item adds a `status` key in those states: R10's `session.restored` is ABSENT, never `false`, for a session paired in this life, and Item 11's latch is not in `status`. A new VALUE is not a key path: `pairing.state` may read `"confirming"` (Item 11). The app reads only `pairing.state == "waiting"` (`src/views.rs:58`).
NEW>>>

### REPLACE 10 (Item 0 (3): the seat re-checks FROZEN 7 too)
<<<OLD
open each `apps/desktop/src-tauri` line FROZEN 1 to 5 cites and confirm or correct it in STATUS.
OLD>>>
<<<NEW
open each `apps/desktop/src-tauri` line FROZEN 1 to 5 cites and confirm or correct it in STATUS, and the `aw_off.rs` lines of FROZEN 7.
NEW>>>

### REPLACE 11 (Item 0 (8): the place is known; the seat confirms)
<<<OLD
8. Find where a session record loaded from disk at start becomes `self.sess` (for Item 5), and quote it.
OLD>>>
<<<NEW
8. Confirm where a session record loaded from disk at start becomes `self.sess` (the second reader read it: `Engine::restore`, `engine.rs:918`, its `Sess` literal `:1025-1039`, called at `:547-548`, before the stop signals are installed at `:555-556`; fresh sessions: `new_sess`, `:1437`), and quote it.
NEW>>>

### REPLACE 12 (Item 1: kill before the guard, so the pid cannot have been reused; scope)
<<<OLD
In `relay_child.rs`, the stop arm of the task spawned in `RelayChild::spawn`: when the guard had to be killed after the 5 s wait (`killed`, `:419`), also stop the relay the guard reported: `relay_pid > 1 && pid_alive(relay_pid)` → `kill_pid(relay_pid)` → `wait_pid_gone(relay_pid, <at most 2 s>)`, exactly the rule of the banner path (`:392-393`) and `on_relay_exited` (`engine.rs:3375-3381`). `relay_pid` is moved into the task (it is a `u32`).
OLD>>>
<<<NEW
In `relay_child.rs`, the stop arm of the task spawned in `RelayChild::spawn`: when the guard had to be killed after the 5 s wait (`killed`, `:419`), also stop the relay the guard reported, in this order (the coordinator's ruling R2 (a), with the order the second reader found at the code): (1) BEFORE the guard is killed, `relay_pid > 1 && pid_alive(relay_pid)` → `kill_pid(relay_pid)`; (2) then `start_kill` + `wait` of the guard exactly as today (`:420-423`); (3) then `wait_pid_gone(relay_pid, <at most 2 s>)`. Why this order: at that point the guard is alive (its `wait` did not return), so the relay is still its child, running or, if it already exited, a zombie the stopped guard cannot reap, and its pid cannot pass to another process. Killed AFTER the guard (the order of the banner path `:389-393` and of `on_relay_exited`, `engine.rs:3375-3381`), a relay that had already exited is reaped by the system the moment the guard dies, and its pid can be reused before `pid_alive` asks. The wait (3) comes after the guard's death because a zombie may answer `/bin/kill -0` until it is reaped (quote in STATUS what your machine answers for a zombie, or write NOT ESTABLISHED). `relay_pid` is learned once, at start, from the guard's own stdout line `relay-guard: relay pid <n>` (`:363-364`, printed by the guard at `:645` right after it spawned the relay), and is moved into the task (it is a `u32`). This covers ONLY the relay `coagentd` starts itself (`relay_child.rs:622-637`); the app's session relay (`apps/desktop/src-tauri/src/service/relay.rs:202-213`, BACKLOG :2139) is a different process and is not covered. Residual, to be written in Item 10's words: a guard that is NOT stopped, has already reaped its relay and still fails to exit within 5 s leaves a free pid; not measured, and no test can plant a pid reuse.
NEW>>>

### REPLACE 13 (Item 6: expected bound and the STOP threshold)
<<<OLD
Re-run Item 0 (7)'s measurement at your head: quote each run; the expected bound is the ruled cap plus jitter plus the attach bucket [DR: `recovery.rs:1171-1177`; the bucket's own wait is NOT ESTABLISHED]. If a run exceeds twice the cap, `STOP Q3` with the runs.
OLD>>>
<<<NEW
Re-run Item 0 (7)'s measurement at your head: quote each run. Expected bound (the second reader's reading, unverified): each wait is the back-off before doubling with ±25 % jitter (`recovery.rs:868-873`, `:1175-1176`), so at most 12.5 s. Under it, the attachment bucket (5, one more per 12 s, `recovery.rs:95-96`, `:2107-2128`) sets the pace to one attempt per about 12 s once an outage has lasted about 2 to 3 minutes. A joiner whose first attempt after the relay's return finds no channel (the relay restarted empty, the convener not back yet: `link.rs:319-322` returns on `NotFound` for a joiner; Item 8's 1 s window does not cover this) waits one more period. So: about 12 s usually, at most about 25 s plus one 100 ms tick. If a run exceeds 30 s (three times the cap), `STOP Q3` with the runs.
NEW>>>

### REPLACE 14 (Item 7: restore path only; no retry of a mismatch; what waits)
<<<OLD
In `ensure_own_relay` (`engine.rs:1060-1078`): when the saved port (`s.rec.relay_port`) is set and its first start fails, try it again per R7 (recommended: every 250 ms for at most 3 s, the figure `on_relay_exited` already gives the port, `engine.rs:3380`), then fall back to port 0 exactly as today. The first invitation's start (`convener_relays`, port 0, `:1675`) is unchanged.
OLD>>>
<<<NEW
In `ensure_own_relay` (`engine.rs:1048-1078`), ONLY on its call from `Engine::restore` (`:1041`, the start with a restored session; e.g. a `bool` argument). The two other calls keep today's single try and pass `false`: `:3338` (`on_tick`, R6's retry clock) and `:3390` (`on_relay_exited`, which has already waited up to 3 s for the old relay's pid, `:3380`). Rule: when the saved port (`s.rec.relay_port`) is set and its first start fails with any error other than `relay_child::BANNER_MISMATCH`, try it again every 250 ms (the coordinator's ruling R7); no new try starts later than 3 s after the first failure; then fall back to port 0 exactly as today. The first invitation's start (`convener_relays`, port 0, `:1675`) is unchanged. What waits meanwhile (the second reader's reading): the engine task itself. `restore` runs before the engine loop and before the stop signals are installed (`engine.rs:547-548`, `:555-556`). For up to 3 s plus one start's own time (a start that fails on a busy port ends when the relay exits, `relay_child.rs:360-361`; the 10 s banner bound `:374` is the worst case of the last try), IPC requests queue unanswered (the test helper waits 15 s for readiness, `tests/common/mod.rs:215`), and a SIGTERM ends the process by the default action, as it already can during today's single start. The app is not on this path (W-1). A peer holding the old address meanwhile gets refused connects and backs off (Item 6). A fallback to a new port is today's behaviour (the `relay.moved` line, unchanged). Why not every call: on the tick path the retry would block the engine 3 s at every due retry while the port stays taken, and `docs/DAEMON.md:511` says the relay child's restart takes the same port "if free", which stays true.
NEW>>>

### REPLACE 15 (Item 8: the relay's answer, the Unauthorized gap, the named edit of `dn_g28.rs`)
<<<OLD
In `link.rs` `run_link` (`:317-323`): for a joiner (`p.create` is None) whose `chan.open` is answered `NotFound`, per R8 (recommended: send the same `chan.open` again on the same connection up to 4 times, 250 ms apart, before returning "relay refused chan.open (not_found)"). **First establish that the relay accepts a second `chan.open` on the same connection after a `NotFound`** (read `crates/coagent-relay/src/state.rs` around `:608-611` and the connection handler; the drafter did NOT read it): if it does not, `STOP Q4` with what you found (do not edit the relay crate). Test: `tests/dn_g28.rs` reproduces the race with the tap holding `chan.create` 700 ms [CF: STATUS_DAEMON_NOTES `:64`]; your `dl_` test does the same and asserts `reconnects == 0` and no "session link down" line, and a hold longer than the window still heals by the old path (one reconnect).
OLD>>>
<<<NEW
In `link.rs` `run_link` (`:317-323`): for a joiner (`p.create` is None) whose `chan.open` is answered `NotFound`, send the same `chan.open` again on the same connection up to 4 times, 250 ms apart (the coordinator's ruling R8), before returning "relay refused chan.open (<code>)" as today. Inside that loop an `Unauthorized` answer that FOLLOWS a `NotFound` is retried too. The convener creates the channel and registers its slots in two separate operations (`link.rs:327-352`), and between them the relay answers `Unauthorized` "slot not registered or bad token" (`crates/coagent-relay/src/state.rs:612-619`). **What the relay does (read by the second reader at `d3f9f3f`; confirm it by your test run):**
- a `chan.open` is handled only in `Mode::Fresh` (`server.rs:710-718`);
- a refused one is answered with an error frame, and the connection stays `Fresh` and open (`server.rs:738`, `state.rs:608-611`);
- each `chan.open` spends one per-address control-operation token (`server.rs:719`, `:594-606`; 2 per second, burst 30, `limits.rs:60-61`); only an empty bucket answers `rate_limited` and cuts that one connection, with no lasting penalty (`meter.rs:25-65`). Five opens per attempt sit inside the burst, also with both daemons on one address.

If your run shows the relay cutting the connection after a refused open, `STOP Q4` with what you found (do not edit the relay crate; RELAY-NOTES owns it this round).
**Named edit of one existing test (the coordinator's ruling on R8):** `tests/dn_g28.rs:74` asserts exactly one `not_found` line and one reconnect for a 700 ms hold on the convener's `chan.create` (`:72`). The new window heals that hold, so it would read (0, 0). Change only the hold at `dn_g28.rs:72` from `700` to `2000` and the figure in its doc comment (`:5-6`); every assertion stays as it is. Why 2000 (the second reader's reading, unverified): the first attempt's window (4 × 250 ms) ends before the create; the joiner's next attempt, 0.75 to 1.25 s later (back-off minimum with jitter), either finds the channel or heals inside its own window, giving one line and one reconnect. Quote the test's printed `G28` line at your base (700) and your head (2000).
Test: your `dl_` test holds `chan.create` 700 ms (as `dn_g28.rs` did) and asserts `reconnects == 0` and no "session link down" line on the joiner; with a 2000 ms hold, one line and one reconnect (the old path).
NEW>>>

### REPLACE 16 (Item 9: the named edit of `dn_cert.rs`, without which the ruling breaks an existing test)
<<<OLD
In `on_link`'s `LinkEvent::Down` arm (`engine.rs:2980-2996`): when `why == link::DOWN_IDENTITY_CHANGED` and the flag was already set (not `newly_changed`), do not log the per-attempt line; every other `why` logs as today. The reconnect rule is unchanged (it is `recovery.rs`'s). `tests/dn_cert.rs` reads the per-attempt line [CF: BACKLOG :1502 "each attempt logs …"]: if one of its assertions' expected value must change, `STOP Q3`.
OLD>>>
<<<NEW
In `on_link`'s `LinkEvent::Down` arm (`engine.rs:2980-2996`): when `why == link::DOWN_IDENTITY_CHANGED` and the flag was already set (not `newly_changed`), do not log the per-attempt line; every other `why` logs as today. The reconnect rule is unchanged (it is `recovery.rs`'s).
**Named edit of one existing test (the coordinator's ruling on R9):** `tests/dn_cert.rs:86-90` waits up to 120 s for the per-attempt line to appear 3 times ("two more attempts with the same cause"). With this item it appears once, so the wait would time out, in the final clean run and in the red rows `pin_mismatch_dropped` and `identity_field_never_set` (`scripts/red-controls-daemon.sh:262-263`). Change only that wait:
- read `r0 = status.session.reconnects` right after `:83`;
- wait until `reconnects >= r0 + 2` and the guest's log contains `DOWN_CHANGED`. Each failed attach is one `LinkDown`, counted at `recovery.rs:977-983`, `:1174`. Keeping `DOWN_CHANGED` in use avoids a dead-code warning under `clippy -D warnings`.

The assertions at `:92-93` stay as they are. Both red rows still go red at the earlier wait (`:77-81`: the field never turns true under either variant; the second reader's reading): quote both rows.
NEW>>>

### REPLACE 17 (Item 5: where, and absent rather than false)
<<<OLD
One additive field in the `status` session object (`engine.rs:1503-1545`), per R10's name and rule, set where Item 0 (8) found the load. Fresh sessions paired after this start: absent or `false` per R10. No other field moves.
OLD>>>
<<<NEW
One additive field in the `status` session object (`engine.rs:1503-1545`), `restored: true`, from a `Sess` field set in `Engine::restore` (`engine.rs:918`, its `Sess` literal `:1025-1039`) and false in `new_sess` (`:1437`). Sessions paired after this start: the key is ABSENT (R10 (a); `false` would fail `tests/aw_off.rs`'s key-path compare, FROZEN 7). No other field moves.
NEW>>>

### REPLACE 18 (Owned: Item 11 and the two named test edits)
<<<OLD
`crates/coagent-daemon/src/engine.rs` (Items 3 to 7 and 9, only the functions W-10 names);
OLD>>>
<<<NEW
`crates/coagent-daemon/src/engine.rs` (Items 3 to 7, 9 and 11, only the functions W-10 names); `crates/coagent-daemon/tests/dn_g28.rs` and `crates/coagent-daemon/tests/dn_cert.rs` (ONLY the two named edits of Items 8 and 9);
NEW>>>

### REPLACE 19 (Forbidden: the two named edits excepted)
<<<OLD
every existing test file (no edit; new behaviour gets new `dl_` tests)
OLD>>>
<<<NEW
every other existing test file, and every line of `dn_g28.rs` and `dn_cert.rs` outside the two named edits (no edit; new behaviour gets new `dl_` tests)
NEW>>>

### REPLACE 20 (test (6): a red that cannot pass by luck, and the 30 s bound)
<<<OLD
  - (6) Item 6: the reconnect measurement as an assertion with a margin (the ruled cap × 2), run once; the measurement runs of Item 0 (7) at head quoted in STATUS.
OLD>>>
<<<NEW
  - (6) Item 6, run once: (i) with the relay down 90 s, the joiner's `session.reconnects` grows by at least 8. The second reader's reading: at least 9 with the 10 s cap at the worst jitter, at most 6 with 60 s at the best jitter. This is the part the red row needs: the time to `connected` under a 60 s cap depends on where the attempt schedule lands and can pass by luck. (ii) Both sides `connected` within 30 s of the relay listening again. The measurement runs of Item 0 (7) at head quoted in STATUS.
NEW>>>

### REPLACE 21 (test (7): deterministic, so the red row cannot pass by luck)
<<<OLD
  - (7) Item 7: kill the daemon (SIGKILL) while it hosts; start it again at once; assert it comes back on the saved port when the old relay frees within the window (no `relay_moved_line` in `status`), and on a new port with the line when it does not (hold the port with a listener the test owns past the window).
OLD>>>
<<<NEW
  - (7) Item 7: kill the daemon (SIGKILL) while it hosts; wait until its old relay and guard are gone (as `tests/rr_retry.rs:88-90` does); hold the saved port with a listener the test owns; start the daemon again and drop the listener 1 s later: it comes back on the saved port (no `relay_moved_line` in `status`); in a second run drop it after 5 s: a new port and the line. A race with the old relay's own exit is not used: the old guard frees the port within milliseconds (`relay_child.rs:673-681`), so the base would often pass and the red row would not go red.
NEW>>>

### REPLACE 22 (tests for Item 11)
<<<OLD
  - (9) Item 9: a changed certificate on a guest: the per-attempt line appears once per change; the design-06 text once per change (as today).
OLD>>>
<<<NEW
  - (9) Item 9: a changed certificate on a guest: the per-attempt line appears once per change; the design-06 text once per change (as today).
  - (11) Item 11:
    - (11a) a peer that never proves itself: an in-process joiner whose tap drops every outgoing binary frame after its first outgoing `chan.open` text frame (its session link carries nothing), paired with a convener daemon. The convener's `pairing.state` is `"confirming"` at every read for 20 s (longer than T-BLIND's first 15 s), with `session.ended == false`.
    - (11b) an honest link: both sides read `"done"` once both are `connected`.
    - (11c) the latch: after (11b), cut the link (the test's outside relay stopped, or a tap `Disconnect`); while `connected == false`, both still read `"done"`.
    - Opposites: (11b) is (11a)'s; (11a)'s reads are (11c)'s.
NEW>>>

### REPLACE 23 (Item 10's docs: Item 11, and both §4 back-off sentences)
<<<OLD
stating Items 1 and 3 to 9 as built, with measured rows. Edits outside that section only as R13 allows (recommended: the §3 `end` row and the §3 `status` row, one sentence each, and the §4 "Reconnect" line that states 1 s → 60 s, if it does).
OLD>>>
<<<NEW
stating Items 1, 3 to 9 and 11 as built, with measured rows, and Item 1's residual (a guard that already reaped its relay). Edits outside that section only as R13 rules:
- the §3 `end` row: one sentence, the two fields;
- the §3 `status` row (`:185`): two sentences, `session.restored` and Item 11's words: `pairing.state` is `waiting`, `confirming` (a session exists from this pairing and the other side has not yet proven itself on the session channel), `done` (it has, once, in this daemon's life) or `failed`;
- the two §4 sentences that state the session back-off as 1 s → 60 s (`:405`, `:510`);
- NOT `:518`, which is the relay child's restart clock (unchanged).
NEW>>>

### REPLACE 24 (Item 10's BACKLOG: the moved entry)
<<<OLD
(for :1614, :2105, :2164, :2154, :2196, :789, :1215, :1502)
OLD>>>
<<<NEW
(for :1614, :2105, :2164, :2154, :2196, :789, :1215, :1502, :2075)
NEW>>>

### REPLACE 25 (R14 :332: an H2 collision, recorded now)
<<<OLD
(b) refuse a position below an acknowledged one (changes the protocol's recovery rule, design 09); (c) leave. **Recommend (a).**
OLD>>>
<<<NEW
(b) refuse a position below an acknowledged one (changes the protocol's recovery rule, design 09); (c) leave. **Recommend (a).** H2 note (second reader): (a) changes `tests/recovery_model.rs:3178`, which asserts `lost_outbound == 300` after a peer stated position 0 with 300 acknowledged; the H2 brief must name that edit or (a) is a STOP there.
NEW>>>

### REPLACE 26 (Item 11, the item moved from PAIR-HARDEN, in the draft's item form)
<<<OLD
### NOT in this lane (say so in STATUS)
OLD>>>
<<<NEW
### Item 11. A pairing reads "confirming" until the other side has proven itself (BACKLOG :2075, trust read M-1; moved from PAIR-HARDEN by the coordinator's ruling; built before Item 10's words)
Today `status.pairing.state` reads `"done"` from the moment the convener sends the welcome (`engine.rs:2780-2782`) or the joiner accepts it (`:2832-2833`), whether or not the other side ever answers on the session channel (`:1491-1501`).
Build:
1. A new field in `Sess` (engine-owned, never in `status`, never saved), e.g. `proven_once: bool`, false in both `Sess` literals (`restore` `:1025-1039`, `new_sess` `:1437`).
2. At the end of `drive` (`:3038`), set it once `s.m.channel_proven()` is true (`recovery.rs:724-731`, read only; `drive` is the one place the machine changes), and never clear it.
3. In `status`'s pairing map, `PendState::Done` reads `"confirming"` while a session exists and its `proven_once` is false, and `"done"` otherwise.

This applies to both roles: the map is one place, and the joiner's "done" has the same gap. `"waiting"`, `"failed"`, `role` and `error` are unchanged.

Two reasons for the shape:
- The latch is needed: `channel_proven()` is false again after any lost link (`recovery.rs:719-723`), so without it a proven link would read "confirming" at every outage.
- The field lives in `Sess`, not `Pend`, because `Pend` is built inside the four pairing commands (`:1736`, `:1832`, `:1918`, `:2034`), which this lane does not touch (W-10).

No key is added to `status` (FROZEN 7).
FROZEN consequences (read by the second reader at `d3f9f3f`):
- The app reads only `pairing.state == "waiting"` (`apps/desktop/src-tauri/src/views.rs:58`, used at `service/daemon.rs:405`), so to the app `"confirming"` is exactly what `"done"` is (not waiting); its Quit and uninstall refusals for a waiting pairing are unchanged.
- A sister lane's linking screen treats an unknown word as "still forming", which is what the word says.
- The daemon's invite refusal reads `PendState::Waiting`, not the word (`engine.rs:1611-1618`), and `docs/DAEMON.md:262` says "not `waiting`": both unchanged.
- No daemon test, app test, script or doc compares the word `"done"`. `git grep '"done"'` over the daemon crate, `apps`, `docs`, `preview` and `scripts` gives only `engine.rs:1495`, a shell `done` in `apps/desktop/src-tauri/tests/pk_scripts.rs:111`, `:215`, and a mailbox reason at `link.rs:629`; control `"waiting"`: 20+ test hits.
- The tests that wait for `!= "waiting"` and then expect `"failed"` (`invites.rs:34-38`, `mitm.rs:277-281`, `pc_code.rs:629-632`, `:729-731`) run on failing pairings, untouched.

The `docs/DAEMON.md` §3 `status` row: Item 10.
**Red controls** (R12):
- `pairing_done_unproven`: the variant ignores the latch and reads `"done"`. Red on test (11a); its opposite is (11b).
- `pairing_proof_not_latched`: the variant reads `s.m.channel_proven()` now instead of the latch. Red on test (11c); its opposite is (11a).

### NOT in this lane (say so in STATUS)
NEW>>>

### REPLACE 27 (STOP Q3 threshold follows Item 6)
<<<OLD
a reconnect run over twice the cap.
OLD>>>
<<<NEW
a reconnect run over 30 s (Item 6).
NEW>>>

### REPLACE 28 (W-2: `end` already exceeds the app's 5 s at a stuck guard; the tests' client wait)
<<<OLD
So the fix's extra wait must keep the stop inside the 8 s bound (5 s + kill + at most 2 s of `wait_pid_gone`) [DR].
OLD>>>
<<<NEW
So the fix's extra wait must keep the stop inside the 8 s bound (5 s + kill + at most 2 s of `wait_pid_gone`) [DR]; with `shutdown`'s flush and 50 ms (`engine.rs:3414-3417`), the exit stays inside the app's 10 s. `end` answers only after the stop (`engine.rs:2465`, `:2483-2484`), so with a stuck guard it already takes longer than the app client's 5 s at main (`src/client.rs:34`); the app's session daemon has no relay child (W-1), and the lane's tests use a client wait over 8 s.
NEW>>>

### REPLACE 29 (red list: Item 11's two names)
<<<OLD
`joiner_open_not_retried` (Item 8), `identity_line_every_attempt` (Item 9).
OLD>>>
<<<NEW
`joiner_open_not_retried` (Item 8), `identity_line_every_attempt` (Item 9), `pairing_done_unproven` and `pairing_proof_not_latched` (Item 11).
NEW>>>

### REPLACE 30 (existing tests: the two named edits, and the key-path rule)
<<<OLD
- Existing tests: none edited. Every existing assertion keeps its expected value; one that must change is `STOP Q3`.
OLD>>>
<<<NEW
- Existing tests: none edited except the two named edits (`dn_g28.rs`'s hold, Item 8; `dn_cert.rs`'s wait, Item 9), each quoted old and new in STATUS with its `git diff`. Every existing assertion keeps its expected value; one that must change is `STOP Q3`. No key is added to `status` in a state `tests/aw_off.rs` scripts (FROZEN 7).
NEW>>>

### REPLACE 31 (differential: the "confirming" cell)
<<<OLD
(iii) timing-only cells (`not_connected_since`, `reconnects` counts in Item 8's race, `relay.relay_pid`/`guard_pid` values, `relay_moved_line` in Item 7's case).
OLD>>>
<<<NEW
(iii) timing-only cells (`not_connected_since`, `reconnects` counts in Item 8's race, `relay.relay_pid`/`guard_pid` values, `relay_moved_line` in Item 7's case); (iv) `status.pairing.state` reading `"confirming"` where the base read `"done"`, only between a welcome and that session's first proven channel, or for a session whose peer never proved itself. No `status` key path differs in any state (FROZEN 7).
NEW>>>

### REPLACE 32 (Final (e): the new tests that fail at the base)
<<<OLD
(1), (3), (4), (5), (7), (8), (9) FAIL at the base
OLD>>>
<<<NEW
(1), (3), (4), (5), (6) (i), (7), (8), (9), (11a) FAIL at the base
NEW>>>

### REPLACE 33 (the check's branch list: Item 11)
<<<OLD
the joiner's re-open, the once-per-change line)
OLD>>>
<<<NEW
the joiner's re-open with its `Unauthorized`-after-`NotFound` case, the once-per-change line, the "confirming" word and its latch)
NEW>>>

### REPLACE 34 (the owner's words for the reconnect: the figures)
<<<OLD
- (ii) "After the relay comes back from an outage, the two sides link again within about <cap> seconds instead of up to a minute and a half." Rows: Item 6's runs.
OLD>>>
<<<NEW
- (ii) "After the relay comes back from an outage, the two sides link again within about 12 seconds, at most about 25, instead of up to a minute and a half." Rows: Item 6's runs.
NEW>>>

### REPLACE 35 (the owner's words: Item 11)
<<<OLD
- (iv) "Nothing the app reads changed; `end` and `status` gained fields the app can use later." Rows: the differential's allowed class only.
OLD>>>
<<<NEW
- (iv) "Nothing the app reads changed; `end` and `status` gained fields the app can use later." Rows: the differential's allowed class only.
- (v) "When a link forms, CoAgent's program now says 'confirming' until the other side has proven itself on the session, then 'done'; the app does not show this word yet." Rows: tests (11a) to (11c).
NEW>>>

### REPLACE 36 (the standing rules: say every change from the model)
<<<OLD
its lane-specific stop-frequency rule is replaced by section 6 above.
OLD>>>
<<<NEW
its lane-specific stop-frequency rule is replaced by section 6 above; `Friday` → `the coordinator`; the after-compaction rule gains its last clause (the forms of answer); the heavy-runs rule gains its last sentence (the red script's shared log folder). (The second reader restored three clauses the draft had dropped: the heavy-runs "(the counter matches only that form)", the redaction rule's last sentence, and the model's session-id and test-id sentence; GATE-BIND `:160`, `:163`, `:170`.)
NEW>>>

### REPLACE 37 (heavy runs: the clause the draft dropped)
<<<OLD
Start yours as `bash scripts/…` from your worktree root; one heavy run of yours at a time.
OLD>>>
<<<NEW
Start yours as `bash scripts/…` from your worktree root (the counter matches only that form); one heavy run of yours at a time.
NEW>>>

### REPLACE 38 (redaction: the sentence the draft dropped)
<<<OLD
Tool outside the repository; output quoted in STATUS.
OLD>>>
<<<NEW
Tool outside the repository; output quoted in STATUS. Hits on lines byte-identical to a base line are reported as such.
NEW>>>

### REPLACE 39 (the model's id sentence the draft dropped)
<<<OLD
dates in committed text are the output of `date +%F`. New commits only (never an amend, never a force push).
OLD>>>
<<<NEW
dates in committed text are the output of `date +%F`; committed words never carry a Claude Code session id, `tool_use_id` or `_meta` value from any run, real or fixture (fixtures generate them at run time). Test ids are generated, never literal strings that look like real ones. New commits only (never an amend, never a force push).
NEW>>>

### REPLACE 40 (the rulings header: ruled, with the second reader's readings)
<<<OLD
## FOR THE COORDINATOR TO RULE (each with the drafter's recommendation; they can be ruled in one pass)
OLD>>>
<<<NEW
## RULED BY THE COORDINATOR (2026-12-11; nothing below is a measurement of the coordinator's)
R1 to R14 are ruled AS RECOMMENDED: (a) in each, and in R14 each recommended option. R6 and R8 are ruled on the second reader's reading of the relay crate (stated in each). R8 and R9 each carry one named edit of an existing test (Items 8 and 9). R2's order, R7's scope and R10's "absent" follow the second reader's reading of the code (Items 1, 7, 5). R15 is ruled otherwise (below). The drafter's options are kept for the record.
NEW>>>

### REPLACE 41 (the missing PARALLEL SEATS section)
<<<OLD
## NOT READ / NOT ESTABLISHED
OLD>>>
<<<NEW
## PARALLEL SEATS (other seats build now; none of their ground is yours)
- SCANNER-WIRE: `crates/coagent-daemon/src/gate.rs` and the daemon's `Cargo.toml`; it holds the root `Cargo.lock`. It appends to `build.rs` under its OWN red variable and to `scripts/red-controls-daemon.sh` under its own comment (both sides kept at a merge).
- WIN-SECURITY: `crates/coagent-daemon/src/datadir.rs`, `crates/coagent-ipc/**`, and two text places in `main.rs`.
- RELAY-NOTES: `crates/coagent-relay/**`, `crates/coagent-cli/**`. R6 and Item 8 rest on the relay as read at `d3f9f3f`; if RELAY-NOTES lands first and changes its limits or its answer to a refused `chan.open`, the coordinator's merge-in addendum re-runs your Item 8 test against it.
- PAIR-HARDEN: `crates/coagent-crypto/**`, `crates/coagent-proto/**`.
- KNOWN-TOOLS: `crates/coagent-policy/**`.
- ROSTER-NOTES and AUDIT-NOTES: their own files, named in their briefs (`audit.rs` is forbidden to you in any case).
- The app lanes: `apps/**`.
- Each seat works in its own worktree under `coagent/worktrees/` and its own scratch under `coagent/tools/tmp/`. The seats share no mailbox; each reads only its own brief, by its file name, and its own STATUS file. Shared: the heavy-run counter, the red script's log folder (section 7), and `BACKLOG.md`, `docs/M0-OUTCOMES.md`, `build.rs` and `scripts/red-controls-daemon.sh` on different branches (the coordinator's merge-in addendum settles them after your check). A `coagentd`, relay or test process you did not start is never yours to stop.

## NOT READ / NOT ESTABLISHED
NEW>>>

### REPLACE 42 (R6 ruled, on the relay's limits as read)
<<<OLD
**Recommend (a)**, recorded as the coordinator's ruling over the design figure; two peers retrying every 10 s is far inside any relay limit the drafter knows of (the relay's per-address limits were NOT read: the seat confirms in Item 0 that they cannot refuse a 10 s retry).
OLD>>>
<<<NEW
**Ruled (a), 10 s**, recorded as the coordinator's ruling over the design figure. The relay's limits, read by the second reader at `d3f9f3f`:
- Per address: 5 accepts per second (burst 40), 16 connections, 2 control operations per second (burst 30) (`crates/coagent-relay/src/limits.rs:46`, `:60-64`).
- A refusal refuses that connection or operation only, with no ban or lasting penalty (`meter.rs:25-65`, `:118-120`; `server.rs:594-606`).
- One attempt costs 1 accept and 1 operation (joiner) or up to 4 (convener, `link.rs:318-357`).
- The daemon's attachment bucket bounds the steady pace to about one attempt per 12 s per session whatever the cap (`recovery.rs:95-96`), and the 1 s, 2 s, 4 s steps exist today.
- While the relay is down nothing reaches it.

So the relay sets no lower cap.
NEW>>>

### REPLACE 43 (R8 ruled, with the relay's answer and the correction)
<<<OLD
(Item 8; `STOP Q4` if the relay refuses it); (b) keep the reconnect but log the joiner's first `not_found` more quietly and not count it; (c) leave. **Recommend (a).**
OLD>>>
<<<NEW
(Item 8; `STOP Q4` if the relay refuses it); (b) keep the reconnect but log the joiner's first `not_found` more quietly and not count it; (c) leave. **Ruled (a)**, on the second reader's reading that the relay answers a refused `chan.open` without closing the connection and counts each open as one operation token (Item 8), with the `Unauthorized`-after-`NotFound` retry of Item 8 and the named edit of `tests/dn_g28.rs`.
NEW>>>

### REPLACE 44 (R9 ruled, with the named edit)
<<<OLD
(a transient impostor would then end the session for good); (c) leave. **Recommend (a).**
OLD>>>
<<<NEW
(a transient impostor would then end the session for good); (c) leave. **Ruled (a)**, with the named edit of `tests/dn_cert.rs:86-90` (Item 9). As written without it, the ruling makes that test time out (it waits for three per-attempt lines), in the clean run and in two red rows.
NEW>>>

### REPLACE 45 (R10: why absent)
<<<OLD
the name is the coordinator's.
OLD>>>
<<<NEW
the name is the coordinator's. **Ruled (a), name `restored`**; (b) would fail `tests/aw_off.rs`'s whole key-path compare (FROZEN 7).
NEW>>>

### REPLACE 46 (R15 as ruled)
<<<OLD
- **R15. The pairing entries and PAIR-HARDEN.** :264 and :2100 (mailbox connects off the engine loop), :2058 (learned pin vs stored contact pin; needs `store.rs`), :2090 (failed-guess texts, with LINK-UI), :2126 (`CODE_DEAD_TEXT` words; the entry offers "this code cannot be used here now; make a new code on the Mac"), :1619 (joiner's text when the inviter's relay died). (a) all six to PAIR-HARDEN, which may then ask this lane for nothing in H1 (W-10 lists H1's functions, none of them pairing); (b) keep them here as an H3. **Recommend (a).** :2138 (tests only, no code) stays here in H2 either way. :1188 is the owner's (below).
OLD>>>
<<<NEW
- **R15. The pairing entries. Ruled otherwise than recommended:** PAIR-HARDEN holds only the crypto and proto crates this round, so :264 and :2100 (mailbox connects off the engine loop), :2058 (learned pin vs stored contact pin; needs `store.rs`), :2090 (failed-guess texts, with LINK-UI), :2126 (`CODE_DEAD_TEXT` words) and :1619 (joiner's text when the inviter's relay died), all in daemon files, wait for a LATER daemon round: recorded here, not built now. :2075 (trust read M-1) moved INTO this lane (Item 11). :2138 (tests only, no code) stays here in H2. :1188 is the owner's (below).
NEW>>>

### REPLACE 47 (R13: both §4 sentences and Item 11's sentence)
<<<OLD
(a) the lane's own new section plus exactly: the §3 `end` row, the §3 `status` row, and the §4 "Reconnect" sentence that states the cap;
OLD>>>
<<<NEW
(a) the lane's own new section plus exactly: the §3 `end` row, the §3 `status` row (with Item 11's sentence), and the two §4 sentences that state the session back-off (`:405`, `:510`; not `:518`, the relay child's restart clock);
NEW>>>

### REPLACE 48 (the overlap section, as ruled)
<<<OLD
Pairing-related entries among the 39: :264, :2100, :2058, :2090, :2126, :1619 (R15, recommended PAIR-HARDEN), :1188 (owner), :2138 (tests only, H2 here). H1's `cmd_end` change touches only the reply after the existing abort branch; if PAIR-HARDEN rewrites `cmd_end`'s abort branch, the two edits sit in one function: the coordinator orders the merges.
OLD>>>
<<<NEW
None by file: PAIR-HARDEN holds `crates/coagent-crypto/**` and `crates/coagent-proto/**` only. Pairing-related entries among the 39: :264, :2100, :2058, :2090, :2126, :1619 (R15: a later daemon round), :1188 (owner), :2138 (tests only, H2 here). :2075 is this lane's Item 11.
NEW>>>

### REPLACE 49 (NOT READ: the relay was read by the second reader)
<<<OLD
- **NOT READ:** `crates/coagent-relay/**` (Item 8's second `chan.open`, R6's relay limits);
OLD>>>
<<<NEW
- **NOT READ by the drafter:** `crates/coagent-relay/**` (read by the second reader for Item 8 and R6: `limits.rs` whole, `meter.rs:1-120`, `server.rs:560-800`, `state.rs:570-700`);
NEW>>>

### REPLACE 50 (NOT ESTABLISHED: what the second reader settled by reading)
<<<OLD
- **NOT ESTABLISHED:** whether the relay accepts a second `chan.open` on one connection (Item 8); whether the relay's per-address limits could refuse a 10 s retry (R6); the attach bucket's own share of the reconnect wait (Item 6);
OLD>>>
<<<NEW
- **NOT ESTABLISHED:** settled by the second reader's reading but not by a run: the relay answers a second `chan.open` on one connection (Item 8), its per-address limits cannot refuse a 10 s retry (R6), and the bucket's share of the wait (Item 6). Also: whether `kill -0` answers for a zombie on macOS (Item 1); whether an app start without relay flags can receive an invitation (W-1);
NEW>>>

## NOT READ / NOT ESTABLISHED (this reader)

- **NOT READ:**
  - `crates/coagent-relay/src/server.rs` outside `:560-800` (the accept loop, `reply`, `denied_frame`'s body); `state.rs` outside `:570-700` (`chan_create`, `chan_slots`); `client.rs`; the relay's tests.
  - `apps/desktop/src-tauri/src/service/mod.rs` outside `:95-112`, `:570-600`, `:765-785`, `:940-960`, `:1075-1125`, `:1168-1180`, `:1225-1246`, `:1495-1525`; `service/session.rs` beyond the `git grep` lines; `tray.rs`; `windows/hooks.nsh`; the app tests other than `as_ipc_against_a_real_daemon.rs:25-140` and `git grep` hits.
  - `tests/common/mod.rs` beyond `git grep` lines; `dn_invite.rs`, `invites.rs`, `mitm.rs`, `pc_code.rs` beyond the cited lines.
  - `recovery.rs` outside `:36-100`, `:700-760`, `:855-873`, `:977-1000`, `:1150-1215`, `:2100-2140`.
  - `engine.rs` outside `:140-300`, `:540-600`, `:985-1085`, `:1195-1240`, `:1460-1620`, `:2440-2520`, `:2655-2860`, `:2960-3060`, `:3325-3440`.
  - The CONVERSATION, PAIR-HARDEN, RELAY-NOTES and LINK-UI drafts; `CLARIFICATIONS.md`; notes 25, 26, 33; the BACKLOG sort; the STATUS files and verdicts.
  - The model brief, beyond `:156-227`.
- **NOT ESTABLISHED:**
  - that tokio's `TcpListener::bind` (the relay, `server.rs:185`) sets `SO_REUSEADDR` on macOS, so a freed listening port binds at once (Item 7's 1 s case);
  - that `kill -0` answers success for a zombie on macOS (Item 1's order of the wait);
  - the 9-versus-6 attempt counts of REPLACE 20 by run (computed from the jitter formula and the bucket; the joiner's attempt pace could also be shaped by `Event::AttachFailed`, `recovery.rs:994-997`, not followed);
  - that the 2000 ms hold gives (1, 1) in `dn_g28` under load;
  - that an in-process joiner tap can drop its session frames without touching its mailbox frames in every build (11a; the tap sees bytes only, `link.rs:53-56`);
  - whether CONVERSATION runs this round;
  - every seat-day figure.
