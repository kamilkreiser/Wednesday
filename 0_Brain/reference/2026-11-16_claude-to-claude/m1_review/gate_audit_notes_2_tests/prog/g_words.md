Read 19:33:06 to 19:33:09, rc 0: `audit-notes` = N, `main` = `MG` = 7034b233cfd781eec5802c97550e67fd95d0bacb (the same as at 17:33; `M` at 14:32). `cat-file -t MG`: `commit`. `N` is no ancestor of `MG` (rc 1: the lane has not landed), `M` is (rc 0: `main` was not rewritten).
| `M..MG`, 7 commits, 9 paths | beside the lane's 21 paths |
|---|---|
| `BACKLOG.md` (27 lines appended at the end) | the one path both changed: the lane adds 46 lines, 26 of them inside the file, 20 at its end |
| `Cargo.lock`; the daemon's `Cargo.toml`, `build.rs`, `src/gate.rs`, `tests/sw_scan.rs`; `docs/DAEMON.md`, `docs/SCANNER.md`, `scripts/red-controls-daemon.sh` | not touched by the lane |
By tree id: `coagent-daemon` CHANGED (the `aw_*` and `an_*` tests start it); `coagent-audit`, `coagent-audit-host`, `coagent-roster`, `coagent-crypto`, `coagent-proto`, `coagent-cli`, `coagent-relay` and `apps` equal at `M` and `MG`; no new crate.
