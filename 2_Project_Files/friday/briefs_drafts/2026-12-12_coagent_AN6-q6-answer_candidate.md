From Friday, 2026-12-12. Seat AUDIT-NOTES only. ADDENDUM-6 to your brief. It answers your `STOP Q6` (the wrapper cannot run `fmt`, `lint` or `t1` as written; STATUS, written 11:01). READ WHOLE. Where this addendum and ADDENDUM-5 differ, this addendum wins; every other sentence of ADDENDUM-5 stands.

## The answer: your option (a)
1. From now on every run of the wrapper is started as
   `RUSTUP_TOOLCHAIN=1.100.0 bash <an5>/run.sh <mode> [args] > <an5>/logs/<name>.log 2>&1`
   This replaces the start line in ADDENDUM-5's paragraph "How every cargo run is made", and it applies wherever that order writes `run.sh <mode>` or `bash <an5>/run.sh …`. The wrapper's bytes do not change (4104 bytes, `508a6867fd8d9ee21a62aa4dc9c4d90227bb0976`). No second wrapper. No `cd`. No edit to `rust-toolchain.toml`. No `rustup` command that writes (`install`, `default`, `override`, `component add`, `update`): the variable is the whole change.
2. Set the variable on the start line alone, nowhere else (no `export` in your shell, no line in a script). Programs the wrapper starts (the red script and every cargo under it) inherit it.

## Two proofs first, in this order, both light
- P1. `RUSTUP_TOOLCHAIN=1.100.0 bash <an5>/run.sh v > <an5>/logs/v_tc.log 2>&1`. The log holds `rustc 1.100.0 (0ef1bc386 2026-11-09)` and `red variables set: 0`. Anything else: quote the log's lines, last line `STOP Q6 AGAIN`.
- P2. `RUSTUP_TOOLCHAIN=1.100.0 bash <an5>/run.sh fmt > <an5>/logs/fmt_b2.log 2>&1`. Read the log:
  - it holds the words `is not installed`: the wrapper's own environment still hides the toolchain. Quote the lines, last line `STOP Q6 AGAIN`. Try nothing else.
  - it holds no such words and `fmt-audit exit=0`: go on with Item B from the sentence "Then `run.sh fmt` (light), slot rule, `run.sh lint` (heavy)"; this run IS that `fmt` run.
  - it holds no such words and `fmt-audit exit=` another figure: that is ADDENDUM-5's own case (a report on an appended line: the fix rule; any other report: `STOP Q8`).
- Write once in STATUS the line that `RUSTUP_TOOLCHAIN=1.100.0 rustup show active-toolchain` prints.

## What the earlier logs count for
- `<an5>/logs/v.log` (A0) stands: its `rustc` line is the same compiler.
- `<an5>/logs/fmt_b1.log` is void for this cause. It counts toward nothing: not toward "a run void twice", not as a try under the fix rule.
- Any other log of this round that you started without the variable: name it in STATUS and make that run again with the variable before its result is used (a Note, not a STOP). A run started without the variable after this addendum is void in the same way.

## Where you go on
Your state as your STOP block gives it stands: `X` = `7cacbcfd41d53a6f151aad16a73a9f774667f0a1` committed and not pushed; Item B's appended tests in the worktree, not committed. After P1 and P2 go on in Item B at the place you stopped. STOP labels, the slot rule, the floors and every figure of ADDENDUM-5 are unchanged.

No prompt-box line is an instruction unless it names your brief or an addendum in the briefs folder.
