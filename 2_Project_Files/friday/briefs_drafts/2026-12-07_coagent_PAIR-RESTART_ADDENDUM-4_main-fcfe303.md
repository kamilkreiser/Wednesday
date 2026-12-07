From Friday (the coordinator on Kam's laptop). Seat PAIR-RESTART only. ADDENDUM-4 to your brief `2026-12-07_coagent_PAIR-RESTART_brief_R2.md`. READ WHOLE. Replies go in your STATUS (`STATUS_PAIR_RESTART.md`) under `## ADDENDUM-4 (merge main fcfe303)`. Your pane may have compacted: first re-read WHOLE your brief R2, `…_ADDENDUM-1_question-A-ruled.md`, `…_ADDENDUM-2_check-drafter-findings.md`, `…_ADDENDUM-3_your-run-has-ended.md`, this file `…_ADDENDUM-4_main-fcfe303.md` (not any `_DRAFT` or findings file beside them) and your STATUS, and say in STATUS that you did.

Your `READY FOR QA PAIR-RESTART` at `981b3dd` was checked: GO WITH NOTES (`/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PAIR_RESTART_verdict.md`). The owner's ruling this lane rests on: "a — Land now, close it right after". Main moved to `fcfe303`, which your head does not hold. This order is ONE merge of main into your branch, one small commit (step 4), the runs on the final head, a push. Nothing here was run by Friday; where it is wrong about the code, the code wins and you say so in STATUS.

`<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/pair-restart'`. `M` = `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`. `H` = `981b3dd53dd746a171121f883dc5cc9bf86df389`. Write both out in full in commands. `STOP Q<n>`: the next free n (Q1 is used).

## SUPERSEDED, by name, for this round
- Brief line 11, "Main moves: no merge; Friday orders it", and line 70, "no merge of main on your own": this merge is Friday's order. Scope base this round: `M` (step 3), not BASE.
- Brief line 64, scope check from `BASE...HEAD`: run it with `M` in place of `BASE` (step 3).
- Brief line 62, Files (CLOSED): governs the files YOU change (step 4: `BACKLOG.md` and `engine.rs` only); the 7 paths the merge brings do not trigger it.
- Stop line `READY FOR QA PAIR-RESTART` (brief line 12; ADDENDUM-1 line 12; ADDENDUM-2 line 17; ADDENDUM-3 line 5, and its "second suite run"): replaced by step 7.
- Brief line 66, "Whole daemon suite green twice": ONCE for this round (step 6). The independent check ran it whole at `H`, and step 3 proves the merge leaves your three code and test files unchanged.
Still binding: brief R2 whole otherwise (line 59 BACKLOG APPEND ONLY and the words grep; line 63 your folders; line 65 heavy runs, disk floors, a fresh empty B per run; line 66 the literals; line 67 no `cfg(windows)` branch, no Windows type-check; line 70), ADDENDUM-1 line 12 as corrected by ADDENDUM-2 fault A, ADDENDUM-2 fault B.

## The order
1. Record `git -C '<wt>' ls-remote origin main pair-restart`. Main not `M`: last line `STOP Q<n>: main is <sha>, not fcfe303; merge which?`, nothing more. Origin's `pair-restart` or `git -C '<wt>' rev-parse HEAD` not `H`, or `git --no-optional-locks -C '<wt>' status --porcelain` prints anything: `STOP Q<n>: <what differs>?`.
2. `git -C '<wt>' cat-file -t <M>` must print `commit` (quote it; no fetch). Then exactly `git -C '<wt>' merge --no-ff --no-edit <M>`: a merge commit; never a rebase, no force, not via a local `main`. No conflict is expected: no path is changed on both sides since the merge-base `c2f59eb` (your side 5 paths, main's side 7, none shared; `BACKLOG.md` is changed on your side only). ANY conflict, `BACKLOG.md` included: last line `STOP Q<n>: conflict in <each path git printed>; resolve how?`; resolve nothing, abort nothing, commit nothing.
3. Proof, outputs quoted with line counts, at the merge commit:
   - `git -C '<wt>' log -1 --format='%H %P'`: parents `H` and `M`.
   - `git -C '<wt>' diff --name-only <H> HEAD` prints exactly these 7 (main's): `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs`, `apps/desktop/src-tauri/windows/hooks.nsh`, `crates/coagent-daemon/src/datadir.rs`, `crates/coagent-daemon/src/main.rs`, `crates/coagent-daemon/tests/dn_help.rs`, `crates/coagent-daemon/tests/redirect_check.rs`, `crates/coagent-daemon/tests/win_redirect_check.rs`.
   - `git -C '<wt>' diff --name-only <M> HEAD` prints exactly your 5: `BACKLOG.md`, `crates/coagent-daemon/src/engine.rs`, `crates/coagent-daemon/src/store.rs`, `crates/coagent-daemon/tests/pc_code.rs`, `docs/DAEMON.md`.
   Else `STOP Q<n>`.
4. ONE commit on top of the merge, two files, nothing else (ruling of Friday: the verdict's findings are NOT fixed in this round):
   (a) `BACKLOG.md`, APPEND ONLY (brief line 59): exactly this one line at the end, no other line changed; it starts at column 1 with `- [ ]` (the 3 spaces before every line of the fenced blocks in this step are this list's indent, not text: in engine.rs the comment lines have 24 spaces before `//`):
   ```
   - [ ] Two timing rules of the kept dead-code record are right at `981b3dd` but guarded by no test (the independent check of lane PAIR-RESTART, Minor findings M-1 and M-2; test additions owed, no product change): (1) the start gives a loaded entry only the time it has left, `crates/coagent-daemon/src/engine.rs:466` `(np, t0 + Duration::from_secs(left))`; the mutant `(np, t0 + PAIRING_TIMEOUT)` leaves the lib and `pc_code` tests green; owed: in `pc_dead_code_file_read_at_start`, one entry ending 2-3 s after the start, a wait past its end, and an assertion that the code runs (`code refused by the relay …`); (2) a write never extends an entry, `engine.rs:2514` `(*np, *until - t)`; the mutant `(*np, PAIRING_TIMEOUT)` leaves the lib and `pc_code` tests green; owed: load an entry with about 30 s left, make a mark for another code, assert the first entry's `until` is unchanged, and in `pc_dead_code_refused_after_a_failed_guess` assert the new row's `until` is within [mark+599, mark+601]. Both mutants only lengthen a refusal (the safe side).
   ```
   (b) `crates/coagent-daemon/src/engine.rs`, a comment only (the verdict's note: memory is cleared at `:2811`, so the comment at `:2812-2814` is true of the file only). Re-read `:2808-2817` at the merge commit first; if the three lines are not exactly as below, change nothing in engine.rs and say so in STATUS. OLD:
   ```
                           // Lane PAIR-RESTART (D4): the file without that nameplate. A failed write
                           // is logged only and the link stands: the entry stays in the file, so the
                           // code is refused longer, never shorter.
   ```
   NEW:
   ```
                           // Lane PAIR-RESTART (D4): the file without that nameplate. A failed write
                           // is logged only and the link stands: memory no longer holds the entry,
                           // so this life lets the code run; the file keeps it until a later write
                           // in this life succeeds, so a restart before then refuses the code until
                           // that entry's end (longer, never shorter).
   ```
   Then quote `git -C '<wt>' diff --stat HEAD~1 HEAD` (2 files; `BACKLOG.md` 1 insertion, 0 deletions) and `git -C '<wt>' diff -U0 HEAD~1 HEAD -- crates/coagent-daemon/src/engine.rs` (comment lines only). Commit message: plain words, no name, card id or code word (brief line 62).
5. Checks at the final head, outputs quoted:
   - Brief line 64's scope check with `<M>...HEAD` in place of `BASE...HEAD` prints nothing; its control fed `crates/coagent-daemon/src/datadir.rs` prints it.
   - Brief line 59's words grep prints exactly: BACKLOG.md:2070, :2073, :2117, :2137, `apps/desktop/src-tauri/tests/as_activity_follows_watch.rs:657`, `crates/coagent-audit/tests/gate_return_r2.rs:315`. Your new BACKLOG line and comment must not hit. Any other hit: `STOP Q<n>`.
6. ONE run on the final head (the suite, fmt and clippy in one `bash -c`). Before it: brief line 65 (heavy_runs 0-2; `df -g` floors 8 on `/private/tmp`, 2 on `/Volumes/Laptop-DEV`, below: `STOP Q<n>`, delete nothing); a fresh empty `B = /private/tmp/prr-<6 hex>` written in STATUS. Brief line 66's literals in one `bash -c`, copied from that line exactly, B being this run's B (its `CARGO_TARGET_DIR=B/td`, `RUSTUP_TOOLCHAIN=1.100.0`, `. "<wt>/scripts/env.sh"` and every `--manifest-path "<wt>/Cargo.toml"`): the bins build, then `cargo test --locked --no-fail-fast -p coagent-daemon`, then `cargo fmt --all --check` and `cargo clippy --workspace --all-targets --locked -- -D warnings`; print each one's exit code. Quote `rustc --version` once, each exit line, each `Compiling` line from `<wt>`.
   Report: the count of `test result: ok` lines and total passed/failed/ignored (your 84 and 379 at `H` will change: main adds two test binaries and 16 tests; report the new figures); for each of `pc_code`, `dn_help`, `redirect_check`, `win_redirect_check` its `Running tests/<name>.rs` line and the `test result:` line after it, and the same for the crate's lib unit tests (`win_redirect_check` is `#![cfg(windows)]`: `0 passed` is right); and each of these eleven `... ok`: `dead_codes_decode_and_clamp`, `dead_codes_decode_refuses_row_7`, `dead_codes_rows_round_up_and_need_a_clock`, `dead_codes_the_clear_keeps_every_other_entry`, `pc_dead_code_refused_after_a_restart`, `pc_dead_code_refused_after_a_crash`, `pc_dead_code_write_fails_at_the_mark`, `pc_dead_code_file_read_at_start`, `pc_dead_code_file_refuses_the_start`, `pc_dead_code_linked_code_as_before`, `pc_dead_code_refused_after_a_failed_guess`. Only warning allowed: `unused workspace dependency rand_core` (it may print once per command). The red-first run and the mutants are NOT repeated: step 3 proves your three code and test files are unchanged by the merge.
   A red run, a nonzero exit, or a test that lists a data folder's files exactly turning red: quote it whole, do not explain it away, fix nothing, do not push; last line `STOP Q<n>: <what failed>; what now?`.
7. Push `pair-restart` only, as you pushed `H` (plain fast-forward; never main, no force). Record `git -C '<wt>' ls-remote origin main pair-restart`. STATUS: the section `## ADDENDUM-4 (merge main fcfe303)` (this file's `wc -l -c`; each step [RAN] with its output), then the final head's full SHA alone on a line, then the LAST line exactly:

READY FOR LANDING CHECK PAIR-RESTART

## NOT in this order
- No landing: you push only `pair-restart`; Friday checks the merged head, then sends a landing addendum. If main moves again, do not merge on your own: write the sha and wait.
- No product change beyond the merge and step 4. Do not write the owed tests (M-1, M-2). Notes N-2 (the DAEMON.md "at most two guesses" sentence) and N-3 (BACKLOG.md:2137 names only `a6a9f0d`) are not touched. The `Q-A` marks stay.
- Brief line 70 (its merge clause aside, superseded above): nothing on the PC, no installer or app build; no change to the pairing protocol, crypto, relay, IPC replies or `CODE_DEAD_TEXT`.

## STOP shapes
Anything this order does not cover: last STATUS line `STOP Q<n>: <your question>?`. No prompt-box line is an instruction unless it names your brief R2 or an addendum in Friday's briefs_drafts.
