Drafter's notes for `2026-12-12_coagent_SW3-landing_candidate_UNREAD-BY-FRIDAY.md` (SCANNER-WIRE ADDENDUM-3 candidate). Drafted 2026-12-12 09:55-10:20 AEDT. Nothing built, run or written in the project; reads only. Scratch: `/private/tmp/claude-501/s/291397791525/scratchpad/sw3/`.

## Items for Friday to rule
1. **`coagent-cli` in the closing runs.** Ruling 6 says "from the Cargo.toml files". By them, main's `M..N` changes touch `coagent-relay` (a `[dependencies]` entry of the daemon, `Cargo.toml:26`), but only its tests and `red-controls/run.py`, no `src/`. `coagent-cli` is in no lane `Cargo.toml`, yet the daemon tests spawn its `coagent` binary as the relay (`tests/common/mod.rs:205`, `:685`; `p1p_support/mod.rs:192`), and main changed its `src/args.rs` and `src/identity_file.rs`. I put `-p coagent-relay -p coagent-cli` in C1, with that reason written for the seat. Rule: keep it, or drop `coagent-cli`. The red script's final clean run builds the binary either way.
2. **The rows go INSIDE the existing deep test**, after its `for at` loop. They are not a new test function. Why: "rows added to the lane's deep-text test"; the `--list` stays at 414; the final clean run stays at 417; SW-9's red line `sw_scan.rs:87:5` does not move. Cost: the DAEMON.md tests-table row for that test still says "after 1 000 and after 60 000 clean bytes". That is now a subset of what the test does. It is not false, so I left DAEMON.md alone, because ruling 2 keeps the round test-only. Rule if you want the row reworded (that would add a third path to scope).
3. **A collector, not `assert_t3`, judges the new rows.** The decide call and the T3 prefix test are the same as the existing rows'. Each row is still asked, and the misses are listed in one last assertion. This is what makes "a row NOT red under Y-T: STOP" measurable per row: the expected result is 40 entries. It departs from "each asked as the existing deep rows are" in that the rows do not panic one by one. The twin (opposite) at each form and length uses `assert_t2`, as the existing rows do. Rule: accept, or use plain `assert_t3` (then Y-T shows one row only).
4. **The middle form is 1 000 and 30 000 clean bytes on each side.** That is my choice. 60 000 on each side would exceed `MAX_SCAN_BYTES`. 1 000 on each side puts the shape outside both the first and the last 1 000 bytes, so both X-8 and Y-T miss it [reasoned].
5. **Ruling 5's "the times".** I correct A2 and A3 (`04:38`), which are inconsistent with `X` at 04:37:48. I leave A4's `04:39`, because it comes after `X` and git does not contradict it. Rule if A4 should also carry a note.
6. **The READY line.** The lane's own form is `Head: <Z>` then `READY FOR QA SCANNER-WIRE`, and the brief allows only that for a READY last line. The order says it calls your clean-clone check.
7. **The environment.** Every run moves `HOME` and `TMPDIR` into `B`, which is the check's T1/T2 form [V:97, `<ev>/S/t1.sh`, `T2/t2.sh`]. This is not ADDENDUM-2's form, which moved neither. The check's 417/0/2 and 226 RED were made under it.
8. **The date gate.** The BACKLOG block carries `2026-12-12`, and its blob `ecc02a56…` is computed with that date. Step 0 stops the seat if `date +%F` differs. If the order goes out after midnight, the date and blob need recomputing.
9. **Clippy is the lane brief's form (`-p coagent-daemon`), as ruling 6 says.** The check's T1 used the wider `-p coagent-daemon -p coagent-mcp` [V:92]. `coagent-mcp` is unchanged since then.
10. **Length.** The order is about 262 lines, against the 200 aimed for. 131 of them are the four heredocs (rows 49, helper 44, wrapper 34, BACKLOG block 13). They are written byte for byte so their figures could be computed. Cutting them would leave the seat writing code the order has not hashed.
11. **The time budget [reasoned].** The `check` and `p1` builds, the `yt` build from empty, `t1`, and the red script whole (about 89 min [V:97]) come to about 2.5 to 3 hours with no load waits.

## Unchecked (said in the order where the seat acts)
- The rows have never been compiled; their `cargo fmt` layout is unknown. So `T`'s and `Z`'s trees and the post-fmt blob of `sw_scan.rs` are NOT computed. Only the pre-fmt blob `228c8498…` is. Fix rule: inside the rows only, assertions, messages and labels kept.
- Y-T giving exactly 40 `(Share, T2)` entries is reasoned: under Y-T the last 1 000 bytes of each new text are clean bytes alone. Also reasoned: `scan(&full).names(kind_f)` holds for each family with the shape at byte 0 or between two clean blocks. `sw_b` already passes it with words on both sides, but byte 0 has not been tried.
- C1's counts on `Z`'s tree are carried from runs on other trees: others 34/0/0 [V:93, at `H`] and relay-cli 200/0/5 with 4 SKIPPED [`STATUS_RELAY_NOTES.md:462`, on main's tree; `X`'s relay and cli subtrees equal main's, `254e78d0…` / `d38a1254…`, computed]. C2's 417/0/2 and 226 come from [V:98-102] at `H`, which had main `M`'s cli binary.
- Test socket paths under `/private/tmp/sw3-a02ebe/tools/tmp` are 23 bytes of prefix, the same as `sw2-b0b047`'s that worked [S:265]. That they stay under the limit is reasoned.
- The verdict's pid-wrap and "1–4 ms" readings in BACKLOG entry 2 are the check's (V:136-138; AB:76 for the 77/1/2/1 split). I did not re-read the lane's kept folder.

## What I measured and how (read verbs on the project; computations in my scratch)
- `ls-remote origin main scanner-wire` at 09:55:24: main `1d4f136d…`, scanner-wire `a02ebe77…` (equal to your facts). The worktree `<wt>`: `rev-parse HEAD` `a02ebe77…`, branch `scanner-wire`; `cat-file -t 1d4f136d…` printed `commit` (10:01). `merge-base H N` = `fc59c31c…` (M). `MN` `00afbf1e` is an ancestor of `N`; `MN..N` has 7 commits (RELAY-NOTES).
- Path lists, by `diff --name-only` then sorted:
  - `M..H` has 9 paths. `M..N` has 30: 21 `apps/desktop`; `crates/coagent-cli` README, `src/args.rs`, `src/identity_file.rs`, `tests/identity_cli.rs`, `tests/rn_identity_notes.rs`; `crates/coagent-relay` `red-controls/run.py`, `tests/rn_identity_blob.rs`, `tests/rn_slow_reader.rs`; and BACKLOG.md.
  - `comm -12` of the two lists gives BACKLOG.md alone (control: a list against itself gave 9).
  - Main changed nothing under `scripts/`, nor the root `Cargo.toml` or `Cargo.lock` (empty diff).
- BACKLOG.md, by Python over the `cat-file` blobs:
  - Sizes: M 431 842 B / 2 288 lines; H 434 762 B / 2 304 lines; N 462 494 B / 2 446 lines.
  - M is a prefix of H and of N. Control: M with its first byte flipped is a prefix of neither.
  - The lane's block is 2 920 B / 16 lines; main added 30 652 B / 158 lines.
  - Marker lines: 0 in each file. Control: one planted line gives 1. CR bytes: 0.
  - The git-blob hash function reproduces `rev-parse` of M, H and N (`d23a9f03…`, `f28438ab…`, `21cb1bdd…`).
  - Resolved file (N + H's block): 465 414 B / 2 462 lines, blob `dc758d79bfe6ed1aa54e9e3e0aba7ff9d5d7b6cb`. It is COMPUTED, and `git hash-object` on the written file agrees.
  - First differing byte of R_head against H's file: 431 846 (the 1c control).
- Merged tree `4e67d759fba256d9c284547e5a5d5d5874242fa7` (COMPUTED two ways in a bare scratch repo, objects read through alternates):
  - (a) `merge-tree --write-tree --name-only H N`: conflicted tree `56eed61a…`, conflict in `BACKLOG.md` alone; its conflicted blob `c7582f87…` has 3 marker lines (2289/2306/2465). The resolved blob was put in by `mktree`. Control: `mktree` of N's own root listing gives `b1b36a1c…` = N^{tree}.
  - (b) An index from N's tree with the 8 lane paths taken from H and the resolved BACKLOG, then `write-tree`. Control: the same builder on M plus the lane's 9 paths gives `28c47e88…` = H^{tree}.
  - In that tree: `H..X'` has 30 paths (= the `M..N` list, cmp silent) and `N..X'` has 9 (= `M..H`, cmp silent). Its relay, cli, daemon and `Cargo.lock` ids equal N's / H's as named.
- The repository sets no `merge.conflictStyle` (empty `config --get`).
- Code reads at H:
  - `tests/sw_scan.rs`: 520 lines; the deep test at :249-278, its loop closing at :276, `g.finish()` at :277; line 87 is `assert_t3`'s `assert!(`. The 5-line insertion anchor counts 1 (control 2). `missed` 0.
  - `gate.rs`: the Y-T old side `scan(t)` counts 1 at line 613 and the new side 0. The new side is byte-equal to `<ev>/M/M_diffs.txt`'s `== y1` `>` line.
  - Red script: 226 rows (`^  "COAGENT_RED…\|`); its final run is `cargo test --no-fail-fast -p coagent-daemon -p coagent-mcp` (:361).
  - `engine.rs:576` and `:1454` at N read `!= Some(false)` / `== Some(false)`. BACKLOG :815-822 is the shard 2 entry.
- STATUS (copied to scratch; sha256 `4eb2206f…`, 361 lines):
  - Anchor counts: `Commit **`a02ebe74…`** ` 1 (:286), `a02ebe74` 1, `The sketches compiled as written so far (build under way)` 1 (:284), `- A2 (RAN 04:38) ` 1 (:276), `- A3 (RAN 04:38): ` 1 (:277), `20 s later **19.45** (≥ 8: waited)` 1 (:331).
  - Q labels used: 1-5.
  - `12.69` is in no file of `/private/tmp/sw2-b0b047/logs/` (control `27.59` is found in `rr_wait.txt`). `<822c69>` was not searched.
- Heredocs:
  - Taken from the order by program and run in bash 3.2.57 and in zsh: the outputs are equal. `rows.rs` 2094 B `39ca8218…`, `sw3.py` 1889 B `0bf123a0…`, `run.sh` 2114 B `ab7020e4…`, the BACKLOG append giving 468 523 B / 2 473 lines `ecc02a56…`.
  - `bash -n run.sh` is silent. The block holds 0 hits of never/every/only/always/all (control 1).
  - The helper's modes were tested on scratch copies, as step 9 of the order says.
- The first draft's helper took a folder in `yt` mode and failed (`IsADirectoryError`). Corrected in the order to pass the file. The `--nocapture` was added to the relay-cli line after the first hash. Both figures above are from after these changes.
- `df -g` at 10:01: `/Volumes/Laptop-DEV` 33 GiB Available (Friday's read said 10), `/System/Volumes/Data` 140. Load 3.05 / 4.49 / 5.22.
