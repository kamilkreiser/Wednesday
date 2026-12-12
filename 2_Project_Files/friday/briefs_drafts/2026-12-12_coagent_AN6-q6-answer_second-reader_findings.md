# Second reader: AN6 (Q6 answer) candidate, 2026-12-12

Read whole: the candidate (26 lines), ADDENDUM-5 (204 lines), the seat's STOP block (`tail -n 16`). Ran nothing that writes; no rustup, cargo or rustc.
Tags: [RAN] = printed by my read-only command; [DR] = argued, not run.

## Facts established
- F1 [RAN] `<an5>` = `/private/tmp/an5-a51b2c`. `wc -c run.sh` 4104, `git hash-object --no-filters` `508a6867fd8d9ee21a62aa4dc9c4d90227bb0976` (the candidate's figures hold). `<an5>/logs` holds only `v.log` and `fmt_b1.log`. There is no `<an5>/target`, so nothing was built under `stable` and there is no target to reuse.
- F2 [RAN] `scripts/env.sh` at `H` (`:19-21`): when `$COAGENT_TOOLS/cargo/bin/cargo` is executable it exports `RUSTUP_HOME=$COAGENT_TOOLS/rustup` and `CARGO_HOME=$COAGENT_TOOLS/cargo`. The wrapper sets `COAGENT_TOOLS=<an5>/tools`, and `tools/cargo` and `tools/rustup` are links to the project's `tools/`. So the moved `HOME` plays no part: rustup and cargo read their explicit homes. env.sh never touches `RUSTUP_TOOLCHAIN`. Its `cd` runs only inside `$( )` subshells.
- F3 [RAN] The project rustup home holds `toolchains/1.100.0-aarch64-apple-darwin`, whose `bin` has `cargo-fmt`, `rustfmt`, `cargo-clippy` and `clippy-driver`. It also holds `stable-aarch64-apple-darwin`. `settings.toml` has `default_toolchain = "stable-aarch64-apple-darwin"`, with no overrides. Inside the wrapper, `1.100.0` is found and no download can arise.
- F4 [RAN] `scripts/red-controls-audit.sh` at `H`: `:15` `cd` to its checkout, `:16` sources env.sh, then plain `cargo test --locked`. Its mutant rows use `--manifest-path` into a mutcopy. It has no `cargo +`, no `RUSTUP_`, no `CARGO_HOME`. The variable reaches every cargo it runs. With or without the variable, the `cd` would also pick up `rust-toolchain.toml`, so the toolchain is the same either way.
- F5 [RAN] `git grep` at `X` for `RUSTUP|rust-toolchain|cargo +|CARGO_HOME` under `crates scripts Cargo.toml` found only env.sh, `scripts/windows/*` and a fuzz comment. None of these is run by any mode of the order.
- F6 [RAN] `v.log` and `fmt_b1.log` match the STOP block: the same `rustc` line, then `cargo-fmt is not installed for the toolchain 'stable-aarch64-apple-darwin'` and `fmt-audit exit=1`.

## Findings
**MAJOR 1: Closing (e) conflicts with sentence 2.** ADDENDUM-5 line 165 has `diffs_an5.sh` make its builds "through `run.sh harness`", so the wrapper is started from inside a script. The candidate's sentence 1 requires the prefixed start line for every wrapper run, and sentence 2 says "no line in a script". The seat therefore has either a run without the variable (void under the candidate's last rule) or a forbidden script line. On top of that, `<aun>/scripts/diffs.sh:5` sources `<aun>/env.sh`, which `export`s `RUSTUP_TOOLCHAIN=1.100.0`, `RUSTUP_HOME`, `CARGO_HOME` and `CARGO_TARGET_DIR` [RAN]. A copy that keeps that line puts the variable in a script. Changed: added sentence 3 (start the script with the prefix, the inner runs inherit it, no `RUSTUP_`/`CARGO_HOME`/`CARGO_TARGET_DIR` and no env.sh in the script, line 5 left out).

**MAJOR 2: the `rustup show` line is unrouted and measured in the wrong environment.** The candidate's last proof bullet runs `RUSTUP_TOOLCHAIN=1.100.0 rustup show active-toolchain` in the seat's own shell. That shell has no `RUSTUP_HOME` of the wrapper's (F2), and `rustup` may not be on its PATH. The candidate gives no expected text and no case for a different line, which is outcome 8 of the task with no sentence. In addition, P1 cannot tell whether the variable took effect: `stable` prints the same `rustc 1.100.0 (0ef1bc386 …)` (the STOP block and F6). So the only proof of selection was P2. Changed: the read is now P0, made with the wrapper's `RUSTUP_HOME`/`CARGO_HOME` and `<an5>/tools/cargo/bin/rustup` (present [RAN]). Required text `1.100.0-aarch64-apple-darwin (overridden by environment variable RUSTUP_TOOLCHAIN)` (the seat's own read). Otherwise `STOP Q6 AGAIN`. P1 now says what it does and does not prove.

**Minor 1: P2's cases did not cover a log with no exit line.** "Neither words nor `fmt-audit exit=`" matched none of the three. Changed: one line above the proofs, "ADDENDUM-5's void rule first; then the cases in order, the first that matches". This mirrors ADDENDUM-5 line 169. A log with no `== end` is void (once more; twice `STOP Q6`).

**Minor 2: a toolchain fetch had no case.** If rustup auto-installs (versions from 1.28.1 do so by default for a missing toolchain [DR]), the download writes into the project's shared `tools/rustup`, outside `<an5>`. `CARGO_NET_OFFLINE` does not bind rustup [DR]. F3 shows this cannot happen inside the wrapper, but the words did not route it. Changed: P2's first case also matches `syncing channel`, `downloading component` and `installing component`.

**Minor 3: "void in the same way" was ambiguous.** "Void" under ADDENDUM-5 counts toward "void twice". Changed: "void in the same way as `fmt_b1.log` (it counts toward nothing): make it again with the variable."

**Minor 4: the rustup ban was an open list.** The list `install, default, override, component add, update` missed `toolchain …`, `set …` and `self update`. Changed: "No `rustup` command except the read in P0 below".

**Minor 5: no STATUS entry point.** Every earlier addendum makes the seat record `date`, the file's `wc -l -c` and a whole read. Changed: one line after the first line.

**Minor 6: "the same compiler" claimed more than was read.** It rests on the seat's two `rustc -V` lines (the same version and commit). Changed: "by your read of both toolchains".

## Q2 walk: sentences of ADDENDUM-5 that quote, compare or hash a start line, an environment or a log head
- "How every cargo run is made" (`:9`): replaced by sentence 1. Covered.
- Void rule (`:9`): the `== mode` line prints mode, tree and target only. `red variables set:` counts `^COAGENT_[A-Z_]*RED`, which `RUSTUP_TOOLCHAIN` does not match. `mut`'s `Compiling coagent-audit … (<an5>/mut/<m>/…)` and `RED CONTROL BUILD` are unaffected. Nothing to add [RAN, read of the wrapper text].
- Wrapper size and hash (A0 `:82`): the bytes are unchanged (F1). Covered by sentence 1.
- A0's `v` (`:82`): carved out by "v.log stands". Covered.
- B3 `mut`, C `time`/`b1`/X-2', D1 `harness`, table rows `one`: all are `run.sh <mode>` forms. Covered by "wherever that order writes `run.sh <mode>`".
- `red` (`:164`): inherits the variable (F4). Covered by sentence 2.
- `list` (`:162`): it writes `list_n.txt` and reads no environment. Unaffected.
- Closing (e) `diffs_an5.sh` (`:165`): NOT covered. This is Major 1; sentence 3 added.
- Timing (f), (a) t1 and (c) suites: `run.sh` forms. Covered.
- "FOR THE RE-CHECK BRIEF" (`:203-204`): this is Friday's section, not the seat's. See Q1.

## Q3: artefacts
Same rustc line (the seat's read; F6). There are no `stable`-built artefacts (F1), and every `<an5>` target starts empty as the order already plans, so there is no extra rebuild cost and no new disk use. The first round's target (`tools/target/aun-29b406`) was built under `RUSTUP_TOOLCHAIN=1.100.0` (`<aun>/env.sh` [RAN]), so it used the same toolchain as the fixed runs. ADDENDUM-5 sets no time bound that the variable could break.

## Q4 walk: exactly one sentence applies (FINAL)
| outcome | applies |
|---|---|
| P0 required line | go to P1 |
| P0 any other line, or rustup not found | P0's `STOP Q6 AGAIN` |
| P1 other rustc line / red count not 0 | void rule (red count: once more; twice `STOP Q6`). Otherwise P1's `STOP Q6 AGAIN` |
| P1 fine, P2 `is not installed` | P2 case 1 |
| P2 fetch lines (CARGO_NET_OFFLINE set) | P2 case 1 |
| P2 `fmt-audit exit=0` | P2 case 2 |
| P2 exit non-zero, report on an appended line | P2 case 3, then ADDENDUM-5's fix rule |
| P2 exit non-zero, report elsewhere | P2 case 3, then `STOP Q8` |
| P2 log with no exit line or no `== end` | void rule (once more; twice `STOP Q6`) |
| Any later run without the variable | last bullet of "earlier logs" |

One residue [DR]: a P1 log with `red variables set: 1` is void, and void comes first. Q6 AGAIN is reserved for the toolchain cause, as ADDENDUM-5 `:15` defines AGAIN ("the same cause after an answer").

## What I could NOT check
- The rustup version, and whether it auto-installs. I did not run rustup.
- Whether `rustup show active-toolchain` (P0) has any side effect on this version [DR: in 1.28 `show` no longer installs].
- That the seat's own `RUSTUP_TOOLCHAIN` checks were made in the wrapper's rustup home. P0 now settles this.
- The STATUS time "11:01" in the candidate's first line. The STOP block says "11:0x".

## Questions for Friday
1. Should the re-check brief say how the checker selects the toolchain (`RUSTUP_TOOLCHAIN=1.100.0`, or a `cd` into its copy)? Recommended: yes, one sentence. Its suites at `N` need `fmt`/`clippy` for T1, and its runs must use the same toolchain as the seat's.
2. What is ADDENDUM-6's file name in the briefs folder, and should it be named in the first line as ADDENDUM-5 names itself? Recommended: yes, `2026-12-12_coagent_AUDIT-NOTES_ADDENDUM-6_q6-toolchain.md`, named in line 1.
3. Should `RUSTUP_AUTO_INSTALL=0` join the start line as a belt? Recommended: no. The toolchain is present (F3), and a second variable widens the change. P2's fetch case routes the residue.
