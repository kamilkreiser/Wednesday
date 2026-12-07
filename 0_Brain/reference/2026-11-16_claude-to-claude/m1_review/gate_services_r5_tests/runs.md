
## The suite (TESTED once, 18:13-18:16, cwd `Q/h5`, `Q/logs/T.log`, 206.8 s) — PASSES
- `STEP build exit 0`, `STEP fmt exit 0`, `STEP clippy exit 0` (`--all-targets --locked -- -D warnings`), `STEP test exit 0`, `STEP list exit 0`, `STEP deny aarch64-apple-darwin exit 0`, `STEP deny x86_64-apple-darwin exit 0`, `STEP deny x86_64-pc-windows-msvc exit 0`, `STEP deny aarch64-pc-windows-msvc exit 0`.
- Counts: `Compiling coagent-app v0.0.1 (/private/tmp/qa-s5-184b8b/h5/apps/desktop/src-tauri)` 3 times. 38 `test result` lines: 61 passed, 0 failed, 0 ignored. 66 "red control … fired" lines (= the lane's 66: 59 + 7). One `NOT RUN`: `pr_make_plugin_live` (PLUGIN-RENDER opt-in, not this lane's).
- `--list`: 60 tests; against `<ev4>/T_list.txt` (59): the sorted diff is exactly `+ sv_page_commands_ask_through_the_check: test`. None gone.
- Longest socket path: 101 bytes (suite), 98-99 bytes (mutant runs): all <= 103.

## Item R — rows, read in the suite's output (TESTED by the suite; READ for "own body")
Quoted from `T.log`:
```
se: End met a stranger: RunningOutsideUnchecked at its return; nothing sent
sfa: File away the log met a stranger: RunningOutsideUnchecked at its return; nothing sent
ps: the page's request status met a stranger: refused, RunningOutsideUnchecked at its return; nothing sent
pi: the page's request invite met a stranger: refused, RunningOutsideUnchecked at its return; nothing sent
pj: the page's request Join { blob: <53 bytes, not shown> } met a stranger: refused, RunningOutsideUnchecked at its return; nothing sent
pa: the page's request activity met a stranger: refused, RunningOutsideUnchecked at its return; nothing sent
pv: the page's request verify_start met a stranger: refused, RunningOutsideUnchecked at its return; nothing sent
pw: the page's request verify_confirm met a stranger: refused, RunningOutsideUnchecked at its return; nothing sent
pg ps: status -> Ok(status, pid 30497); sent 0
pg pj: Join { blob: <53 bytes, not shown> } -> Err(Refused("invite_refused")); sent 1
pg pa: activity -> Ok(Object {"dropped": Number(0), "last": Number(0), "lines": Array [], "more": Bool(false), "next": Number(0), "start": String("6051cdb8bc855dbbc3d10feda0edda1d")}); sent 1
pg pv: verify_start -> Err(Refused("no_session")); sent 1
pg pw: verify_confirm -> Err(Refused("no_session")); sent 1
pg pi: invite -> Ok(<an invitation, 3 keys>); sent 1
pg: Quit refused (A link to the other computer is being made: cancel it or let it finish first, then quit CoAgent.); the app's daemon stopped by SIGTERM
pg: the six requests through page_ask to the app's own daemon: each sent once (status: the check's own read); 0 stops; line Running
red control 1 fired: cmd_status: does not ask through page_ask alone
red control 2 fired: cmd_invite: does not ask through page_ask alone
red control 3 fired: cmd_join: does not ask through page_ask alone
red control 4 fired: cmd_activity: does not ask through page_ask alone
red control 5 fired: cmd_verify_start: does not ask through page_ask alone
red control 6 fired: cmd_verify_confirm: does not ask through page_ask alone
red control 7 fired: live: does not ask through page_ask alone
```
- Each control changes only its own body (READ, test file :795-864: `body` :795-799, `page_check` :812-835, the controls :838-864): `body(file, start)` takes the first `pub async fn <name>(` (or `fn live(`) to the next `\n}\n`; it asserts `page_ask(` occurs once in that body; `file.replacen(b, &b.replace("page_ask(", "client.call("), 1)` replaces that one body's text once, and `page_check` is run on the changed file with the other file unchanged. The named commands are distinct strings, and the check returns at the FIRST failing body in fixed order, so the error names the mutated one only if the earlier bodies pass (they are unchanged): `assert!(e.contains(name))` holds for all seven. CONFIRMED.
- The rows (READ, test file `se_rows` :455-498, `page_rows` :706-792): `se`/`sfa`, `ps`-`pw` assert the refusal, `not_running` at the return (line == RunningOutsideUnchecked), one `PAGE_REFUSED` line (page rows), `(stops, others) == (0, 0)`; `ps` adds the repeat. The front counts neither `status` nor the stop in `others` (sv_support/mod.rs:411-414): **the rows cannot see how many status requests reached the stranger** (AFTER-BLIND A8). Status counts are READ (my (a)/(b)): 1 per action.
- Rows' limits (A13, confirmed): `ps`-`pw` start from owner Ours, line Running, no session; nothing drives owner Foreign from start, owner None/Silent, a broken service, an unreadable reply, an adoption, `Between::Stopped`, the quiet repeat after another line was set (K8), or the tray. `pg` prints inner results and asserts counts and the line.

## Item M — mutants (TESTED, each once, cwd the copy, each its own new empty target; `COAGENT_TEST_BIN_DIR=Q/tr/debug`)
| Mutant | Scratch / target | Time | `Compiling coagent-app v0.0.1 (Q/<copy>/…)` | Result | Leftovers |
|---|---|---|---|---|---|
| mse | `Q/ia` / `Q/tse` | 58.6 s, exit 101 | 1 (`/private/tmp/qa-s5-184b8b/mse/apps/desktop/src-tauri`) | **RED at `se`**: `panicked at src-tauri/tests/sv_stranger_never_running.rs:132:5:` / ``assertion `left == right` failed: se`` / `left: SessionOn` / `right: RunningOutsideUnchecked`. Rows before it (…, `wc`, `wcs`) printed ok. | app's own daemon pid 42911 (`ia/sv/se20`, moved aside): SIGTERM, pgrep empty. The stranger was already gone. |
| m26 | `Q/ib` / `Q/t26` | 59.3 s, exit 101 | 1 (`…/m26/…`) | **RED at `sfa`**: `:132:5:` / ``failed: sfa`` / `left: SessionOn` / `right: RunningOutsideUnchecked`; `se` printed ok in the same build. | pid 48708 (`ib/sv/sfa21`): SIGTERM, pgrep empty. |
| mn7 | `Q/ic` / `Q/tn7` | 33.5 s, exit 101 | 1 (`…/mn7/…`) | **RED at a File away assertion, `n1r: File away the log`** (test :162-166, inside `every_action`, row `n1r` — earlier than `sfa`, so `sfa` never ran): `panicked at …:162:5:` / ``failed: n1r: File away the log`` / `left: Err("There is no live session: nothing to file away")` / `right: Err("CoAgent's program was not started by this app, so this app does not end its session or file its log.")`. My prediction named `sfa`; it fired at the first File away assertion over a stranger in the file (n1r). | none (pgrep empty). |
| m27 | `Q/id` / `Q/t27` | 81.7 s, exit 101 | 1 (`…/m27/…`) | **RED at `ps`**: `panicked at …:718:22:` / `ps: the page's request was not refused: Ok(Object {"contacts": Array [], "gate": String("off"), … "pid": Number(60836), …` (the stranger's own status reached the caller); `se`, `sfa` printed ok before it. | pid 60833 (`id/sv/ps22`): SIGTERM, pgrep empty. |
- Each mutant is red exactly where item M says (mn7: at a File away assertion, named above). The second test `sv_page_commands_ask_through_the_check` passed in each copy (`1 passed; 1 failed`): the commands are unmutated.
- **AFTER-BLIND §5.6 explained:** in every red run the STRANGER was already gone and only the app's own (moved-aside) daemon was left. `Run`'s `Drop` (sv_support/mod.rs:335-337) sends `Shutdown` to whatever answers at the app's socket name, i.e. through the swapped front to the stranger, during the panic's unwinding. The harness, not the app, ended the lane's two strangers.
