Drafter notes for `2026-12-12_coagent_KT4-fixorder_candidate_UNREAD-BY-FRIDAY.md` (KNOWN-TOOLS ADDENDUM-4 candidate), 2026-12-12 ~11:15-11:50 AEDT. In-session drafter for Friday; nothing built, run or written outside folder B; the repository R was read with git read verbs only.

## 1. Sources read
- WHOLE: the verdict `gate_KNOWN_TOOLS_2_verdict.md` (271 lines); ADDENDUM-2 (144), ADDENDUM-3 (24), ADDENDUM-1 (11); the brief (249/250, in two reads: 1-160, 161-250); the model AUDIT-NOTES ADDENDUM-5 (204) and ADDENDUM-6 (29).
- STATUS_KNOWN_TOOLS.md: `tail -n 40 | cut -c1-1500` as ordered; plus `grep -n` hits for toolchain/clippy/fmt words and lines 68-73 (the toolchain note at :71). 393 lines, 68 650 bytes. Not read whole.

## 2. Commands run (all read-only; outputs in this session)
- `git -C R ls-remote origin refs/heads/main refs/heads/known-tools` at `Sat 12 Dec 2026 11:15:33 AEDT`:
  - `88fd7ba855d8a0b8364c385ab66a68178a434e87	refs/heads/known-tools`
  - `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac	refs/heads/main`
- `git cat-file -t` of `88fd7ba8…`, `1d4f136d…`, `8d4b3194…`, `75805f2e…`: `commit` each (H is in R; quotes in the order come from R, not from the verdict).
- `git log --first-parent -6 H`: the five commits of the last round over `X` = `8d4b3194` (parents `75805f2e`, `fc59c31c`).
- `git show H:<path>` with awk line ranges: `docs/POLICY.md` 165, 255-272, 815-827, 860-877; `known.rs` 96-120; `BACKLOG.md` 2318-2322; `engine.rs` 600-612, 1040-1110; `action.rs` 366-385, 455-520, 660-680, 718-760; `owner_mode.rs` 70-94; `t30` 770-903; `t25` 706-757; `t12_docs` 1-80; `t21` 396-420; `rust-toolchain.toml`; `scripts/env.sh`. At `MN`: `gb_call_bound.rs` 68-76, 205-230; daemon `engine.rs` 1538-1547.
- `git merge-base H MN` = `fc59c31c…` (= `M`); `rev-list --count M..MN` = 19; `diff --name-only M MN | wc -l` = 30, `M H` = 13; `diff --stat M MN -- scripts rust-toolchain.toml Cargo.lock Cargo.toml crates/coagent-policy crates/coagent-daemon`: empty.
- `git grep` at H: `fn docs_name_the_owner_origin` (t25:706); files under tests naming POLICY.md / known.rs; `^4[0-2]\. In the owner` (POLICY.md 815, 819, 823).
- Q labels: `/usr/bin/grep -o -i -E 'Q[0-9]+'` over brief, ADDENDUM-1/2/3 and STATUS: Q1 7, Q2 3, Q3 4, Q4 3, Q5 3, Q6 10, Q7 9, Q8 4, Q9 12, Q10 20 (75), plus `q01` 12 (file names). Highest Q10 → this order uses Q11-Q14. STATUS alone: `STOP Q10` 4, `STOP Q2` 1, `STOP Q6` 2, `STOP Q7` 1, `STOP Q9` 2.
- `ls` of `coagent/tools/cargo/bin`, `coagent/tools/rustup/toolchains`, and the `bin` of both toolchains: `1.100.0-aarch64-apple-darwin/bin` holds `cargo-fmt`, `cargo-clippy`, `clippy-driver`, `rustfmt`; `stable-aarch64-apple-darwin/bin` holds only `cargo rust-gdb rust-gdbgui rust-lldb rustc rustdoc`. `df -g`: /private/tmp 130 GiB free, /Volumes/Laptop-DEV 34.
- `grep -c '#\[test\]'` over t30 at H: 9.
- Python (`python3 -B -I`, scripts in B named `_scratch_KT4_*.py`), reading blobs through `subprocess` `git show`:
  - `_scratch_KT4_widths.py`: line widths; mutant anchor counts at H (Y-D, Y-W, Y-G, MY-3 old 1, new 0; the fallback `match` 1).
  - `_scratch_KT4_sim.py`: my blob-sha1 reproduces `git rev-parse` of `H:BACKLOG.md` and `MN:BACKLOG.md` (control); `M`'s BACKLOG (431 842 B, 2 288 lines) is a prefix of H's (446 245) and MN's (462 494); lane tail 14 403 B (= the check's figure); merged file 476 897 B, 2 480 lines, sha1 `8b7b25a3…` = the check's figure [V:188]; subsequence M/MN/H True, control MN-in-H False 2288; markers 0. Wrapped the new texts; t25's 36 pinned phrases all found once in the new POLICY.md; §3a rows 24 and sentence kept; "a tool the gate has not been taught" 5 before/after; steps 7c/7d kept; no new markdown line starts with `-`, `|`, `#`, a number-dot.
  - `_scratch_KT4_figs.py`: heredoc sizes, hashes after each step.
  - `_scratch_KT4_verify.py`: EXTRACTS every heredoc from the order file by regex (24 heredocs) and re-derives every figure from them: sizes 145/447/388/690/536/844/221/571; swaps (1,0)->(0,1); POLICY.md `418a735a…` 983 lines 88 326 B; known.rs `99e01e81…` 169 lines 12 772 B; the merge helper EXECUTED on the real blobs printed exactly the order's seven lines; block B `ad3b2a08…` 2 128 B, W BACKLOG `bae2fc05…`; block C `11223a00…` 1 076 B, N BACKLOG `1abc4ac8…` 2 491 lines 480 101 B; count helper H (3,0)(1,0)(1,0), new (0,3)(0,1)(1,1); t30 swaps as stated, pre-fmt sha1 `61cbdba5…`, assert lines 856/881; mutants as stated; the swap helper executed on POLICY.md printed `before old 1 new 0 | after old 0 new 1`. Absolutes regex over all added texts: two `every` (old §11 words, rewrapped).
- Scratch files left in B (none removed; the shell rule forbids removal words): `_scratch_KT4_widths.py`, `_scratch_KT4_sim.py`, `_scratch_KT4_sim_out.txt`, `_scratch_KT4_sim_out.txt.texts`, `_scratch_KT4_sim_out.txt.mut`, `_scratch_KT4_figs.py`, `_scratch_KT4_blocks.txt`, `_scratch_KT4_verify.py`, `_scratch_KT4_res.bin`, `_scratch_KT4_mn.bin`, `_scratch_KT4_h.bin`, `_scratch_KT4_m.bin`, `_scratch_KT4_swaptest.bin`, `_scratch_KT4_p1_old.txt`, `_scratch_KT4_p1_new.txt`.

## 3. The decisions in the order, and why
- **N5 words** derived from the code (action.rs:671-674, engine.rs:606-607, :1068, :1074, :1080-1086, :1098, :1109, owner_mode.rs:88-92, :71-72, action.rs:486-496, :514-517) and the check's table [V:174-182]; not copied from the verdict's fix-list sentence [V:242], though it covers the same ground. It adds what the code shows and the verdict's sentence leaves out: the both-agree view ALLOWS a non-`true` flag and a relative cwd. "Excluded name … denied" rests on [V:179] alone (not re-read in engine.rs step [5]).
- Places 2 and 3 rewrap whole tails (267-270; 871-875) so no line exceeds the paragraph's widest; place 3 moves `(t30, rows (b))` to sit after the allow claim, since t30 (b) does not pin the both-agree half.
- **Item C**: the verdict's Major is ONE finding with four survivors and a four-row fix [V:223-226]; the task's "the Major mutant" maps onto it as one row per survivor. All four rows are ordered and each held by its own mutant by hand (model B3 form), no red features (model departure (6)), one BACKLOG entry.
- **gb_c test**: forbidden crate (brief §5) → no edit; one open BACKLOG entry (block B), words from [V:153]; Closing (c) replaces ADDENDUM-2's "one green alone" with five whole-binary runs (finding 6 [V:236]).
- **Toolchain trap**: OPEN for this seat in principle. The drive-local `stable` toolchain has no cargo-fmt/clippy-driver; the seat's STATUS:71 says `--manifest-path` from outside picks `stable`; the seat says it set `RUSTUP_TOOLCHAIN=1.100.0` on every run from 20:08 on 12-11, and its fmt/clippy runs were rc 0, so it was not bitten. The order makes the variable binding on one start form, with P0-P2 proofs (P2 the control that shows the trap) and a void-log rule.
- Merge figures: binding figures are the check's (`8b7b25a3…`, `099c7ff8…`, 14 403 B, one conflict). The helper's other printed figures (476 897 B, 2 480 lines, subsequence counts) are mine, marked [RAN], computed without a clone by Python over `git show` blobs; my blob equals the check's. Tree `099c7ff8` NOT recomputed by me.
- Departures (8) fixes the BACKLOG date text at 2026-12-12 (model ADDENDUM-5 departure (12)) so hash proofs hold.

## 4. OUTCOME TABLE (every result the seat can reach → the ONE sentence of the order that applies)
| item | result | the sentence that applies |
|---|---|---|
| any | log void (wrong rustc, cargo path, install/sync text, no `exit=`, no `Compiling coagent-policy` on an empty-target build) | "A void log: make the run once more; void twice: `STOP Q12`." |
| any | load ≥ 8 | ADDENDUM-2 load-slot rule kept ("wait … never a STOP", table row "any") |
| any | disk below floor | "Available below 8 … `STOP Q12: disk <volume> <n> GiB`" |
| A0 | P0/P1/P2 as named / unlike | "Any of P0 to P2 unlike: quote it, `STOP Q12`." |
| A1 | main moved (≠ MN) | A1 (1): "`STOP Q11: main is <the sha you read>, not 1d4f136d; take in which?`" |
| A1 | worktree/branch/HEAD unlike; porcelain; cat-file not commit | A1 (2), (3), (4): `STOP Q11` |
| A2 | git resolves itself / BACKLOG only / other path / other | MA / MB / MC / MD |
| A3 | helper figures and check's blob agree | "All as named: … add … commit" |
| A3 | any figure differs (check's or drafter's) | "Any unlike: quote it, do not stage, `STOP Q11`." |
| A4 | tree/blob/name lists agree / differ | "Any unlike: both values, `STOP Q11`; no push." |
| B | heredoc sizes unlike once / twice | "Unlike: write them once more; unlike again: `STOP Q12`." |
| B | a swap prints counts unlike / hash unlike | "Any unlike: restore that file from `X4` …, apply once more; unlike again: `STOP Q12`." |
| B | block B proof unlike once / twice | "Unlike the first time: restore … write once more; unlike again: `STOP Q12`." |
| B | count control silent / figures unlike | "Control silent … `STOP Q12`. Any other figure: `STOP Q12`." |
| B | docs tests green / pinned phrase broken / red otherwise | "All green: commit `W`" / "your brief's `STOP Q4`" / "`STOP Q14` with the log" |
| C | compile error in a new row | "Fix rule … A fix needing any other change: `STOP Q12` with the compiler's first error." |
| C | fmt changes a line not this round's | "any other line: `STOP Q12`" |
| C | block C proof unlike | "Unlike: restore `W`'s blob, once more; again `STOP Q12`." |
| C1 | all ok, 9, REACH 1008 | table row C1 → C2 |
| C1 | a new row red / an existing t30 test red / REACH other | table row C1: `STOP Q13` / `STOP Q14` / `STOP Q13` |
| C2 | helper counts or diff -r unlike | "Any unlike: `STOP Q12`." |
| C2 | killed as named / not killed / killed elsewhere / compile error | K / NK `STOP Q13` / KO `STOP Q13` / KC `STOP Q12` |
| Scope | as named / unlike or control silent | "Anything unlike: `STOP Q12` naming it." |
| (b) | 88 RED OK, GREEN, 39 lines, 316/0/0 | table (b) → (b2) |
| (b) | `red_decide_slow` RED MISSING | one re-run alone; missing again `STOP Q14` |
| (b) | other RED MISSING, NOT GREEN (suite red on an existing test) | `STOP Q14` |
| (b) | rows ≠ 88 / counts unlike with all green | `STOP Q12` / `STOP Q12`, both counts |
| (b2) | 316 equal sets / other | (c) / `STOP Q12` |
| (c) | 395/0/2, 86 lines | D0 |
| (c) | a daemon red | D1: five whole-binary runs; all green Note; any red `STOP Q14` |
| (c) | counts unlike, no red | D2 `STOP Q12` |
| (d) | fmt/clippy clean | go on |
| (d) | fmt report on a line it wrote | layout commit, C1 and (b2) again; twice `STOP Q12` |
| (d) | fmt report on a line it did not write, in a main file it did not change | the `MN` copy: same report Note, else `STOP Q14` |
| (d) | fmt report on a line it did not write in its own four paths, or any clippy report | "otherwise `STOP Q14`" / "clippy not clean: `STOP Q14`" |
| (e) | unexplained scan hit | `STOP Q12` |
| Final | main moved past MN at push | "write the sha down and go on; no second merge" |
| Final | push refused / not N | `STOP Q12` |
Checked for two-or-none: one gap found and fixed while drafting (a daemon red that `--test` cannot select: now `--lib`, else `STOP Q14`); the commit-before-proof contradiction in Item C was fixed (T is committed first; Q13 leaves it local). C1's "existing t30 test red" is Q14 and "a new row red" Q13: the seat tells them apart by the panic message naming one of the four new strings [DR]; if a failure in test (i) names an old row it is Q14.

## 5. What I did NOT check
- Nothing built or run: rustfmt's layout of the new t30 lines (the vertical `OTHER_GLOBS` form is my reading of rustfmt's defaults; the order accepts rustfmt's layout on this round's lines); the first-panic statements and messages under each mutant (from the loops' order, [DR]); the exact P0 output text and the `0ef1bc386` in `cargo fmt/clippy --version` lines (taken from AUDIT-NOTES ADDENDUM-6's P0 form, same rustup home).
- That the four new rows pass at T: rests on [V:98-99] (P) rows and code reading.
- engine.rs step [5] for "an excluded name in the input is denied" (rests on [V:179], [V:48]).
- The merged tree id `099c7ff8…` (check's figure only).
- Whether every other test file reads `docs/POLICY.md` lines I changed: I grepped the test files naming POLICY.md (t12, t14, t21, t25, t29, t30, q01) and read t12, t21's and t25's docs tests; t14, t29, q01 only name it in comments by their grep lines.
- The daemon socket-path length under `/private/tmp/kt4-xxxxxx` (reasoned shorter than the check's).
- STATUS beyond the tail, grep hits and lines 68-73.
- The seat's worktree and scratch folders (not read, as ruled).

## 6. Questions for Friday (one per line, my recommendation after each)
1. The verdict calls the four Major rows "worth adding", not blocking [V:244]; the order makes them binding (ruling R-B). Recommend: keep them in.
2. The four rows get no red feature (hand-applied mutants + BACKLOG entry, as AUDIT-NOTES ADDENDUM-5 did) rather than four new `red_*` features and red-script rows (88 → 92). Recommend: hand-only, as drafted.
3. The BACKLOG texts carry a fixed date 2026-12-12 instead of the brief's `date +%F`, so the hash proofs hold. Recommend: keep fixed.
4. Your brief asked for the check's merge figures only; the order also quotes my Python-derived figures (size, lines, subsequence counts), marked [RAN], all consistent with the check's blob. Recommend: keep (they are what the helper prints); strike if you want the check's figures alone.
5. "An excluded name in the input is denied" rests on the check's table [V:179] only. Recommend: a second reader confirms it in `engine.rs` step [5] at H before issue.
6. The `gb_c_…` BACKLOG entry is written by this lane for a daemon test it does not own. Recommend: yes (the lane owns BACKLOG appends; the check offered the words); otherwise move it to the daemon's next lane.
7. The daemon suite runs at N only, judged against the check's merged-tree figures, with no base run. Recommend: yes (the policy side is equal by blob; the check already ran the merged tree).
8. The new words drop "(measured on these shapes)": the both-agree "allows those two" is a code reading plus [V:177-178] measurements, unpinned by any t30 row. Recommend: accept, and leave a pinning row to DAEMON-MODE or the re-check's list (it is in the last section as item 1).
