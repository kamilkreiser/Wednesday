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
