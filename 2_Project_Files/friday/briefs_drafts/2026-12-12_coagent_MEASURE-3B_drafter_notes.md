MEASURE-3B DRAFTER NOTES, 2026-12-12. PARTIAL: the drafter was stopped by a safety classifier at about 15:40 AEDT while listing the old brief's flagged passages (section A). Sections A, B, D and the brief were NOT written. Only facts already gathered are recorded below.

## C. Base read
- `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' ls-remote origin refs/heads/main refs/heads/measure-3`, run 2026-12-12T04:33:20Z (15:33 AEDT): main = `7034b233cfd781eec5802c97550e67fd95d0bacb`. measure-3: no line (not on origin).
- `merge-base 1d4f136 7034b23` = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`. 7 commits on (SCANNER-WIRE landed).
- Changed from 1d4f136 to 7034b23: BACKLOG.md (+27), Cargo.lock (+1: `coagent-scanner` added to the daemon's dependencies; that crate was already in the lock), `crates/coagent-daemon/Cargo.toml` (+1 path dependency), `crates/coagent-daemon/build.rs` (new; reads `COAGENT_RED_DAEMON` at build time), `crates/coagent-daemon/src/gate.rs` (+230: a scan for Share-kind calls only), `crates/coagent-daemon/tests/sw_scan.rs` (new), `docs/DAEMON.md` (+51), `docs/SCANNER.md`, `scripts/red-controls-daemon.sh`.
- No change under `apps/desktop`, `crates/coagent-hook`, `crates/coagent-ipc`, `spikes/lib`, `spikes/U-B2-host-facts`, `docs/M0-OUTCOMES.md`, root `Cargo.toml`. These blobs are the same at both SHAs: the daemon's `main.rs`, `engine.rs`, `ipc.rs`, `datadir.rs`, `tests/p1p_support/mod.rs`, and the hook's `main.rs`.
- Cited line moved: `docs/DAEMON.md:1125-1126` is now at `:1161-1162`, with the same text. `:198` (`activity`) is unchanged.
- [DR] The old seat's `env.sh` unsets `COAGENT_RED*` by name but not `COAGENT_RED_DAEMON`, which the new `build.rs` reads. A seat building at 7034b23 should unset that too.

## Reusable state of MEASURE-3 (by ls/stat/file read only)
- The worktree's HEAD is `refs/heads/measure-3`. In packed-refs that ref is `1d4f136…`, so the branch has no commits. The worktree has no `spikes/U-C1-owner-channel-facts/`.
- Scratch `/private/tmp/m3-4ff8a8`: the root build finished (`rc=0`, `--locked --offline`, own `CARGO_TARGET_DIR`), and `root/debug/{coagentd,coagent,coagent-hook}` exist. `bin/`, `rec/` and `app/` are empty, so no rustc program, recorded status or app harness build exists. The Item 0 script and its output (`item0.py`, `item0.txt`) and `others.before` and `settings.before` are there.
- STATUS (71 lines, last changed 11:17:02) ends `IN PROGRESS: builds …`.

## E. UNRUN / not done
- Section A (the flagged-passage list), section B (changes), section D (the "launch module" note) and the replacement brief: NOT DONE.
