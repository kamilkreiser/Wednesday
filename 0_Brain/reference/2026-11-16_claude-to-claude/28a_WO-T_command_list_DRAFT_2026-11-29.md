---
date: 2026-11-29
type: DRAFT command list for the PC work order WO-T (for the coordinator; nothing sent, no bundle made)
source: seat T-REHEARSAL; the draft sheet's part 2.2, re-read at 4aa910411365fbc5c808ea36a5806ba8ed3ad6b2; the orders that ran: `2026-11-23_windows-pc_WO-11_C2_prepare.md`, `2026-11-23_windows-pc_WO-13_run-file_for_the_day.md`, `2026-11-23_windows-pc_WO-14_C2_day.md` (with `…_WO-14_start_the_agent.md`, `…_WO-14_stop.md`), and `2026-11-23_windows-pc_WO-7_C1_guest.md` for status.cmd / join.cmd.
---

# WO-T: command list at 4aa9104, beside the last orders that ran

Nothing here ran on a PC. Counts were re-read at 4aa9104 with `git grep -c` (`#[test]` and `#[ignore`), not by running tests.

## 1. Facts re-read at 4aa9104

- Commit: `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2` (= `git ls-remote origin main`, 2026-11-29 20:45:50). Bundle name proposed: `coagent-main-4aa9104.bundle`; size and SHA-256 to be computed when the coordinator makes it.
- `git diff --stat 3164374 4aa9104` on the four `crates/coagent-daemon/tests/win_*.rs` files and `preview/plugin-template`: empty. On `crates/coagent-mcp`: `build.rs | 2 +`, `src/main.rs | 104 +++++++--` (2 files, 101 insertions, 5 deletions).
- `#[test]` / `#[ignore` per file at 4aa9104:

| file | `#[test]` | `#[ignore` | expected result line (unchanged from WO-11, files unchanged) |
|---|---|---|---|
| crates/coagent-daemon/tests/win_datadir.rs | 8 | 1 | 7 passed; 1 ignored |
| crates/coagent-daemon/tests/win_guards.rs | 5 | 0 | 5 passed |
| crates/coagent-daemon/tests/win_guest.rs | 7 | 1 | 6 passed; 1 ignored |
| crates/coagent-daemon/tests/win_rules.rs | 16 | 0 | 16 passed |
| crates/coagent-mcp/src/main.rs | 3 | 0 | 3 passed (was 2 in WO-11) |
| crates/coagent-mcp/tests/stdout_audit.rs | 2 | 0 | 2 passed |

- MCP texts used by the by-hand rehearsal, re-read: `crates/coagent-mcp/src/main.rs:197` "coagent: no new peer messages.", `:327` "coagent: the CoAgent daemon is not running.", `:346` "coagent: the daemon refused ({code}).".
- Refusals on Windows (L1, L2), re-read: `engine.rs:98` (`--gate`), `audit.rs:55` (`--audit`).
- Invitation lifetime: `PAIRING_TIMEOUT` 600 s (`engine.rs:74`, reported as `expires_in_s` at `engine.rs:1660`). A real line on the Mac today: 359 characters plus newline (360 bytes).

## 2. Command list, side by side

| # | WO-T (4aa9104) | Last order that ran | Change, one sentence |
|---|---|---|---|
| 0 | Check none of `C:\c2c\mT`, `C:\c2c\tT`, `C:\c2c\woT`, `C:\wdcT`, `C:\wdcTq` exists; else STOP. | WO-11 step 0 (`m11`, `t11`, `wo11`, `wdc11`, `wdc11q`). | New folder names, so nothing of WO-11 is reused; DO NOT TOUCH grows by `C:\c2c\m11`, `t11`, `wo11`, `C:\wdc11`, `C:\wdc11q`, `C:\c2c\wo12`. |
| 1 | Bundle `coagent-main-4aa9104.bundle`, SHA-256 checked. | WO-11 step 1 (`coagent-main-3164374.bundle`, 2,932,728 bytes, 187E2B7A…). | New commit; size and hash filled in when the bundle is made. |
| 2 | `git clone -b main C:\c2c\coagent-main-4aa9104.bundle C:\c2c\mT`; HEAD must be `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`; `git status --porcelain` empty; `git ls-files --eol -- Cargo.toml crates/coagent-mcp/src/main.rs`. | WO-11 step 2. | Only names and the expected HEAD change. |
| 3a | `$env:CARGO_TARGET_DIR="C:\c2c\tT"` | WO-11 step 3 (`C:\c2c\t11`). | New folder only. |
| 3b | `cargo build --locked -p coagent-daemon --bins` | same | Unchanged. |
| 3c | (dropped) `cargo build --locked -p coagent-cli --bin coagent` | WO-11 build-cli | Dropped as the draft proposes: the PC never runs a relay in this session (draft cites `preview/demo/windows.md:24-27`, not re-read by this seat); optional to keep. |
| 3d | `cargo build --locked -p coagent-mcp` | same | Unchanged. |
| 3e | `cargo test --locked --no-fail-fast -p coagent-daemon --test win_rules --test win_datadir --test win_guest --test win_guards` — expected as in the table above. | same, same expected counts | Unchanged: the four test files are unchanged since 3164374 (the daemon's source is not). |
| 3f | `cargo test --locked --no-fail-fast -p coagent-mcp` — expected **3 passed** (src/main.rs) and 2 passed (tests/stdout_audit.rs). | WO-11: 2 + 2 | The unit count rises from 2 to 3 (`#[test]` count at 4aa9104). |
| 3g | `Get-FileHash` and size of `coagentd.exe`, `coagent-mcp.exe` in `C:\c2c\tT\debug`. | WO-11 (three files incl. `coagent.exe`) | `coagent.exe` drops out with 3c. |
| 4 | `claude --version`; is `CLAUDE_CONFIG_DIR` set (yes/no); settings checksums before. The `claude --help` quotes are dropped. | WO-11 step 4 | `--help` facts were for WO-11's allow-list form, which WO-13 replaced; the version and checksums stay. |
| 5 | Rehearsal daemon: `mkdir C:\wdcTq\prof`; `cmd.exe /d /c "set USERPROFILE=C:\wdcTq\prof&& C:\c2c\tT\debug\coagentd.exe --data-dir C:\wdcTq\prof\g --idle-exit-secs 120 2> C:\wdcTq\g.log"`; `status-q.cmd`. | WO-11 step 5 | Names only. |
| 6-7 | `coagent-mcp.exe` by hand over stdio with WO-11's seven lines (marker `C2T-0 rehearsal`), and the letter-case variant. Expected texts as re-read in section 1. | WO-11 steps 6-7 (`C2W-0`) | Marker and folders change; the expected texts are the same strings at 4aa9104. |
| 8 | `C:\c2c\woT\plugin-q` and `C:\c2c\woT\plugin-g` by hand: `plugin.json` copied byte for byte; `.mcp.json` with `"command": "C:\\c2c\\tT\\debug\\coagent-mcp.exe"` and `"args": ["--data-dir", "C:\\wdcTq\\prof\\g"]` (plugin-q) / `"C:\\wdcT\\prof\\g"` (plugin-g); no hooks folder; `mkdir C:\c2c\woT\ws-g`; `claude plugin validate` on each. | WO-11 step 8 | Names only; the template is unchanged since 3164374. |
| 9a | `status.cmd`, `join.cmd` as WO-7 with `C:\c2c\tT` and `C:\wdcT\prof\g`, log `C:\c2c\logs\woT-join.log`; `join-q.cmd` with `C:\wdcTq\prof\g`. | WO-11 step 9a | Names only. |
| 9b | `fake-line.txt` (`coagent join ` + 350 × `A`), `join-q.cmd` on it: expected `invite not readable` (invite_refused), exit 3. | WO-11 step 9b | Unchanged. |
| 9c | `C:\c2c\woT\start-T.txt`, the three lines: `mkdir C:\wdcT\prof` / `set USERPROFILE=C:\wdcT\prof` / `C:\c2c\tT\debug\coagentd.exe --data-dir C:\wdcT\prof\g --idle-exit-secs 86400 2> C:\wdcT\g.log`. | WO-11 step 9c (`start-g.txt`) | Names only; no `--gate`, no `--audit` (both refused, L1, L2). |
| 9d | `C:\c2c\woT\run-agent.cmd` in WO-13's skip-all-prompts form with: the model id written INTO the file on the day (no `%1`), markers `C2T-1` / `C2T-4`, plugin `C:\c2c\woT\plugin-g`, folder `C:\c2c\woT\ws-g`, log `C:\c2c\logs\woT-agent.log`, and a last line `echo PC agent finished`. | WO-13 step 2 (`%1`, `C2W-`, no final echo) | The owner starts it himself in step 12 (no argument to type), so the id goes into the file and a visible end line is added. |
| 10 | Let the rehearsal daemon idle out; step 6's command again (expected "daemon is not running" for ids 3-5). | WO-11 step 10 | Unchanged. |
| 11 | Settings checksums after; compare. | WO-11 step 11 | Unchanged. |
| D1 | Day: process watcher; checksums before; `C:\wdcT` absent. | WO-14 step 1 | Names only. |
| D2 | After the owner's three lines: `type C:\wdcT\g.log`; `Test-NetConnection <the Mac's address> -Port 7443` True; `status.cmd` ok. | WO-14 step 2 | Address read on the day. |
| D3 | Show the owner `C:\c2c\woT\join.cmd X:\c2c-line.txt`; expected `"paired":true`. | WO-14 step 3 | Names only. |
| D4 | `status.cmd` every 5 s up to 60 s until connected. | WO-14 step 4 | Unchanged; the Mac rehearsal saw `connected` within 5 s. |
| D5 | The owner types `C:\c2c\woT\run-agent.cmd` himself (sheet step 12); the helper watches `status.cmd` every 20 s while it runs. | WO-14 step 5 + "START THE AGENT" mail | No start mail: the owner starts it; the helper still watches. |
| D6 | After the owner's Ctrl-C ONCE in W1: `findstr /c:"C2T-" C:\wdcT\g.log` (expected 0) with a positive control; `type C:\wdcT\g.log`; checksums after; `dir /a C:\c2c\woT\ws-g`. | WO-14 step 6 + "STOP" mail | Marker `C2W-` → `C2T-`; the stop comes from the sheet's step 21. |

Not done by this seat: the bundle, any mail, anything on the PC.
