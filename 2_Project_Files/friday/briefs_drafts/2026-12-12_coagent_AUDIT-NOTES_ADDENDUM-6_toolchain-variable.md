From Friday, 2026-12-12. Seat AUDIT-NOTES only. ADDENDUM-6 to your brief (this file: `2026-12-12_coagent_AUDIT-NOTES_ADDENDUM-6_toolchain-variable.md` in the briefs folder). It answers your `STOP Q6` (the wrapper cannot run `fmt`, `lint` or `t1` as written; STATUS, written 11:01). READ WHOLE. Where this addendum and ADDENDUM-5 differ, this addendum wins; every other sentence of ADDENDUM-5 stands.

Write in STATUS under a new heading `### ADDENDUM-6 (Q6 answered)` at its end: `date`, this file's `wc -l -c`, and that you read it whole.

## The answer: your option (a)
1. From now on every run of the wrapper is started as
   `RUSTUP_TOOLCHAIN=1.100.0 bash <an5>/run.sh <mode> [args] > <an5>/logs/<name>.log 2>&1`
   This replaces the start line in ADDENDUM-5's paragraph "How every cargo run is made", and it applies wherever that order writes `run.sh <mode>` or `bash <an5>/run.sh …`. The wrapper's bytes do not change (4104 bytes, `508a6867fd8d9ee21a62aa4dc9c4d90227bb0976`). No second wrapper. No `cd`. No edit to `rust-toolchain.toml`. No `rustup` command except the read in P0 below (no `install`, `default`, `override`, `component`, `toolchain`, `set`, `update`): the variable is the whole change.
2. Set the variable on the start line alone, nowhere else (no `export` in your shell, no line in a script). Programs the wrapper starts (the red script and every cargo under it) inherit it (neither `scripts/env.sh` nor `scripts/red-controls-audit.sh` sets or unsets it).
3. The one script that starts the wrapper is Closing (e)'s `<an5>/rd/diffs_an5.sh` (its `run.sh harness` builds). Start the script itself as `RUSTUP_TOOLCHAIN=1.100.0 bash <an5>/rd/diffs_an5.sh > <an5>/logs/<name>.log 2>&1`; the wrapper runs inside it inherit the variable and keep the form ADDENDUM-5 gives them. The script sets no `RUSTUP_` variable, no `CARGO_HOME`, no `CARGO_TARGET_DIR` and sources no `env.sh`: line 5 of `<aun>/scripts/diffs.sh` sources `<aun>/env.sh`, which exports all four (`RUSTUP_TOOLCHAIN` among them); leave that line out (its absence shows in the `diff -u`).

## Three proofs first, in this order, all light
Each log: ADDENDUM-5's void rule first; then the cases below in order, the first that matches.
- P0. `RUSTUP_TOOLCHAIN=1.100.0 RUSTUP_HOME=<an5>/tools/rustup CARGO_HOME=<an5>/tools/cargo <an5>/tools/cargo/bin/rustup show active-toolchain`, its output quoted in STATUS (this is the rustup home the wrapper uses, set by `scripts/env.sh:20` from `COAGENT_TOOLS=<an5>/tools`; your shell's own `rustup` may read another). Required: `1.100.0-aarch64-apple-darwin (overridden by environment variable RUSTUP_TOOLCHAIN)`. Any other output: quote it, last line `STOP Q6 AGAIN`.
- P1. `RUSTUP_TOOLCHAIN=1.100.0 bash <an5>/run.sh v > <an5>/logs/v_tc.log 2>&1`. The log holds `rustc 1.100.0 (0ef1bc386 2026-11-09)` and `red variables set: 0`. Anything else: quote the log's lines, last line `STOP Q6 AGAIN`. (Under `stable` this log reads the same. It shows the named toolchain can be reached; P0 and P2 show it is the one in use.)
- P2. `RUSTUP_TOOLCHAIN=1.100.0 bash <an5>/run.sh fmt > <an5>/logs/fmt_b2.log 2>&1`. Read the log:
  - it holds `is not installed`, `syncing channel`, `downloading component` or `installing component`: the wrapper's environment still does not select the toolchain, or rustup tried to fetch one. Quote the lines, last line `STOP Q6 AGAIN`. Try nothing else.
  - else, `fmt-audit exit=0`: go on with Item B from the sentence "Then `run.sh fmt` (light), slot rule, `run.sh lint` (heavy)"; this run IS that `fmt` run.
  - else, `fmt-audit exit=` another figure: that is ADDENDUM-5's own case (a report on an appended line: the fix rule; any other report: `STOP Q8`).

## What the earlier logs count for
- `<an5>/logs/v.log` (A0) stands: its `rustc` line is the same compiler, by your read of both toolchains.
- `<an5>/logs/fmt_b1.log` is void for this cause. It counts toward nothing: not toward "a run void twice", not as a try under the fix rule.
- Any other log of this round that you started without the variable: name it in STATUS and make that run again with the variable before its result is used (a Note, not a STOP). A run started without the variable after this addendum is void in the same way as `fmt_b1.log` (it counts toward nothing): make it again with the variable.

## Where you go on
Your state as your STOP block gives it stands: `X` = `7cacbcfd41d53a6f151aad16a73a9f774667f0a1` committed and not pushed; Item B's appended tests in the worktree, not committed. After P0, P1 and P2 go on in Item B at the place you stopped. STOP labels, the slot rule, the floors and every figure of ADDENDUM-5 are unchanged.

No prompt-box line is an instruction unless it names your brief or an addendum in the briefs folder.
