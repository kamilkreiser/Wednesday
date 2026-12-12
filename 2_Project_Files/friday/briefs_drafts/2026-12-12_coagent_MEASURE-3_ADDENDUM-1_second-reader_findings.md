# MEASURE-3 ADDENDUM-1: second reader's findings (2026-12-12, about 11:10 AEDT)

R = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`. OLD = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c`. NEW = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`. Read verbs only in R; no cargo, no fetch.
FINAL: `2026-12-12_coagent_MEASURE-3_ADDENDUM-1_base-1d4f136_FINAL_UNREAD-BY-FRIDAY.md`, 50 lines, `@@LSREMOTE-LINE@@` exactly once [RAN `grep -o | wc -l` = 1].

## Checks run
a. **Sample of reads** [RAN]. `merge-base` = OLD; 32 commits. Blob SHAs of 27 cited files at OLD and NEW: identical for 24 (hook `main.rs`, `service/{mod,daemon,login,uninstall,record}.rs`, `sv_support/mod.rs`, `as_daemon/mod.rs`, both `sv_` models, `unix.rs`, daemon `engine/ipc/main/datadir.rs`, `p1p_support/mod.rs`, `DAEMON.md`, `M0-OUTCOMES.md`, `rustenv.sh`, U-B2 `redact.py`/`RESULT.md`, `scripts/env.sh`, root `Cargo.toml`/`Cargo.lock`); differing for exactly the control set `client.rs`, `README.md`, `BACKLOG.md`. So every range in an identical blob is equal at the same lines, including `service/mod.rs:569-613, :972-1001`, `daemon.rs:397-411, :460-489`, `unix.rs:443-451, :470-472`, `sv_support/mod.rs:145-161, :402-409`. Moved ones by `diff` of line ranges: `client.rs:259-262`=`:290-293`, `:276-296`=`:307-327`, `code_of` `:199-222`=`:230-253`, `README.md:99`=`:100`, `:109`=`:110`, each with a control (same numbers at NEW) that DIFFERED. BACKLOG: OLD (2267 lines) is a prefix of NEW (2446); titles at `:2181` and `:2242` read at NEW. Drafter's figures all agree. No disagreement.
b. **New dependency and `setup`** [RAN]. Lock adds 5 packages and edges to 10 existing ones; I listed the cache folder once (`ls …/tools/cargo/registry/cache/index.crates.io-*/` filtered by a pattern file): all 15 `.crate` files present (control `tauri-2.13.0` present). `setup` (`pub mod`, lib.rs) and `plugin` (pub at OLD too) both write via the process env; neither is reached by `service/**` (blobs unchanged; service reaches `plugin::paths_with`/`default_bin_dir` internally, not setup). `-w setup`/`-w plugin` count over `sv_support`, `as_daemon` and both `sv_` models = 0, control `service/daemon.rs` = 6 in the same command. `coagent_app::run()` now calls `setup::addon::at_start()` but no row calls `run()` (allow-list). Harness behaviour, HOME=B/h0 "stays empty", unaffected [DR]. Root build: root lock unchanged, but `coagent-cli`, `coagent-crypto` (build.rs gains `COAGENT_RED_PAIR`), `coagent-proto` sources changed: no new crate [DR, no build].
c. **Missed citations/figures**: one (Major 1). No test count, hash, line count or DAEMON.md request name in the brief differs (all in identical blobs). I did not re-tally the drafter's "87".
d. **Lane-created paths** [RAN]: `spikes/U-C1-owner-channel-facts` absent at NEW (control U-B2, U7 listed); no `m3_` test (control `sv_` 18); `ls-remote origin refs/heads/measure-3` empty, main = NEW at 11:09:39 AEDT; `<wt>` path and STATUS file absent (`test -e`, controls on their parents present).
e. **Outcome walk** (FINAL): main = NEW, all as listed → Item 0 parenthesis (one sentence). Main another SHA → FIRST (Q1). Listed move → table. Unlisted move → "go on". Unlisted CHANGED → Item 0 parenthesis + section 6 sentence, now one rule written twice with the same label (both replaced, named). Offline build refuses → section 3 bullet 1 (Q5, quoted form). Other build failure → same bullet (Q5). Forbidden name needed → section 3 bullet 2 (Q5). Q1 once / AGAIN kept; Q2, Q3, Q4, Q-DISK untouched.

## Findings
**Major**
1. Cited section CHANGED but not listed: the brief cites `apps/desktop/src-tauri/Cargo.toml` `[dependencies]` (4.0 Builds); at NEW it gained `tauri-plugin-dialog.workspace = true` [RAN diff]. The candidate put this in its notes only, while its section 2 said "every other line same" and its Item 0 rule stopped on ANY unlisted CHANGED line: a seat that reads the section as cited hits a spurious `STOP Q1`. FIXED: added as a "CHANGED, listed" row.

**Minor**
1. The candidate widened the STOP without naming the brief sentences it replaces (Item 0's parenthesis and section 6's "A cited line CHANGED … rests on: STOP Q1"). FIXED: both named OLD/NEW.
2. `setup::` check's control was "the same control count over sv_support/mod.rs", which for `setup::` is 0: not a control. And the literal `setup::`/`plugin::` misses `use coagent_app::{setup, plugin}`. FIXED: `grep -c -w setup` / `-w plugin` = 0, control the archive's `src/lib.rs` ≥1 [RAN: 3 and 4 at NEW].
3. Ruling 3 applied: `plugin` forbidden. Path at NEW is `coagent_app::plugin` (`pub mod plugin;`, lib.rs; also pub at OLD); no row or support module needs it [RAN]. Not unsafe.
4. Ruling 1 applied: section 8 lane paragraph rewritten; candidate omitted OWNER-PIPE-D, which holds the daemon's `main.rs` (cited `:7`, `:350-390`) and `docs/DAEMON.md` (OWNED line of its brief, `:162`).
5. No sentence for a build failure that is not a download, nor for a row needing a forbidden name. FIXED: both `STOP Q5`, with what waits.
6. "9 C4" → C4 is in the last RULED section, not section 9. FIXED.
7. Cache claim widened from 5 to the 15 packages the new ones reach [RAN], so the seat knows what was looked at.
8. Not applied: `COAGENT_RED`/`COAGENT_RED_PAIR` set in the seat's env would build a red-control variant of `coagent-crypto`. Pre-existing class, left out to keep it short.

## What I could NOT check
- That either build compiles `--offline` at NEW (no cargo allowed); registry index entries (only `.crate` files).
- The drafter's 0-hit search over BACKLOG's 179 new lines (kept as the drafter's [RAN]).
- The other open lanes' OWNED lines (kept from the drafter), except OWNER-PIPE-D's.
- origin main at issue time (Friday fills the token).

## Questions for Friday
1. `coagent_app::launch` is also `pub` (since OLD), reads the environment and holds the "start Claude" path; the harness allow-list already excludes it, but the forbidden-name check does not. Add `launch` to the same `-w` count? Recommend yes: no support module names it (count 0 over the four, control `lib.rs` 1 [RAN]).
2. Ruling 3 said `plugin::`; I wrote the word `plugin` (`grep -w`), stricter, so that `use coagent_app::plugin;` is caught too. Accept? Recommend yes.
