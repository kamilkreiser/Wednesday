From Friday (the coordinator on Kam's laptop). Seat SERVICES only. ADDENDUM-16 to your brief `2026-12-06_coagent_SERVICES_brief.md`. READ WHOLE. Reply in your STATUS (`STATUS_SERVICES.md`) under `## ADDENDUM-16 (merge main {{M_SHORT}})`. Your pane may have compacted: first re-read whole your brief, ADDENDUM-1 to ADDENDUM-15 (not any `_DRAFT`, `_FOR-FRIDAY` or findings file beside them), this file `…_ADDENDUM-16_main-in.md` and your STATUS, and say in STATUS that you did.

Your `READY FOR QA SERVICES R6` at `4251016` was checked: GO WITH NOTES (`/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_SERVICES_R6_verdict.md`). Main moved to `{{M_SHORT}}`, which your head does not hold. Friday's rulings for this round, binding:
- R1. This round is the merge of main at `{{M}}` into `services`, plus M1 (step 5), and NO product change of any other kind.
- R2. M1, the sixth check's one Minor: the wrong line pointer in your STATUS near line 1575 is fixed in place (step 5).
- R3. The README wording the check offered (its C-1) and its Notes N1, N2 and N5 are carried to a next round, not this one: do not act on them, or on any other finding of that verdict.
- R4. After the merge: your suite ONE time on the merged tree, with fmt and clippy, as your brief's literals (step 6); then a push of `services` (step 7; main is not pushed); then the last line of STATUS is exactly `READY FOR LANDING CHECK SERVICES`, with the merged head's full SHA on the line before it. A conflict this order does not describe, a red test, or main not at `{{M}}` when you read it: STOP with a question in STATUS, no push.
- R5. You do not build the app and you do not touch the PC in this round.
Friday ran no step of this order; a drafter made the trial merge in a scratch copy. Where this order is wrong about the code, the code wins and you say so in STATUS.

`<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/services'`. `M` = `{{M}}`. `H` = `4251016467f0450fba3331be6d929be202536e69`. `MB` = `6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d` (your base, the merge base of `H` and `M`). `B` = `/private/tmp/sv-42f31e` (your folder). Write `M`, `H` and `MB` out in full in commands. `STOP Q<n>`: the next free n, starting at Q13 (Q12 is the last one named).

## SUPERSEDED, by name, for this round
- Merging main. Brief line 242, "if `origin/main` moves, do not merge it in"; ADDENDUM-11 line 15, ADDENDUM-12 line 25, ADDENDUM-13 line 62, ADDENDUM-14 line 30 and ADDENDUM-15 line 21, each "DO NOT MERGE MAIN" with its "your base stays `6358137…`"; ADDENDUM-15 line 21's "ONE more commit on top of `f2c74c0…`": this merge is Friday's order, and the one commit of this round is the merge commit (step 3).
- Ready lines. Brief line 7 (the three last-line forms) and line 272 (`READY FOR QA SERVICES`); ADDENDUM-3 (`… R2`), ADDENDUM-5 (`… R3`), ADDENDUM-8 (`… R4`), ADDENDUM-12 (`… R5`), ADDENDUM-13 line 64, ADDENDUM-14 line 32 and ADDENDUM-15 line 23 (`… R6`): replaced for this round by step 8's last line.
- Brief section 6, line 266 (scope and forbidden set from `MB...HEAD`): run with `M...HEAD` in place of `MB...HEAD` (step 4). Its two controls (`746f8d5 9f73196`: 11; `746f8d5 83e5387`: 2) stay as written.
- Brief section 6, line 267: the hashes of Item 0 (4) and `HEAD:crates` are compared with `M`, not with `MB` (main changed `tauri.conf.json` and `crates/`); `BACKLOG.md` at `MB` AND at `M` are each a byte prefix of the head (step 4).
- Brief section 6, line 268, and brief section 7 (line 272) whole: the root programs are built at the merged head into a new target (step 6), not at `MB`; the red-first copies, the README block from a fresh target and the mutant copies of ADDENDUM-13 and ADDENDUM-14 item 7 are NOT repeated.
- ADDENDUM-10 ("in your merge-main round"): its item 1 is answered by step 6 (quote the lines it asks for); its item 2 (the four test files reading the identifier from the conf) is carried to a next round under R1; its item 3 stands: `login::ENABLED` is not changed.
Still binding: brief section 4 (STOP rule, heavy runs, floors, no `cd`, no removal, no network but 127.0.0.1, push `services` and not main, rule h, the traps, names and redaction); section 5's owned list and forbidden set as ADDENDUM-2 A1 widened them (`ui/app.js` lines 2-3 and the capability description); ADDENDUM-1 to ADDENDUM-15 where not superseded here. Name no card or question id in anything you commit.

## The order
1. Record `git -C '<wt>' ls-remote origin main services`. Main not `M`: last line `STOP Q<n>: main is <sha>, not {{M_SHORT}}; merge which?`, and stop there. Origin's `services` or `git -C '<wt>' rev-parse HEAD` not `H`, or `git --no-optional-locks -C '<wt>' status --porcelain` prints anything: `STOP Q<n>: <what differs>?`.
2. `git -C '<wt>' cat-file -t <M>` must print `commit` (quote it; no fetch; anything else is `STOP Q<n>`). Then exactly `git -C '<wt>' merge --no-ff --no-edit <M>`: no rebase, no force, not via a local `main`. ONE conflict is expected, in `BACKLOG.md`, and no other: since `MB` each side appended to it and left its first 2047 lines as they were (`MB`'s file is a byte prefix of `H`'s file and of `M`'s). Your side added 124 lines, main's side added the lines after line 2047 of `M`'s file; git shows them as one conflict after line 2047, yours first. `git -C '<wt>' diff --name-only --diff-filter=U` must print exactly `BACKLOG.md`. Any other path in that list, or a conflict of another shape in `BACKLOG.md`: last line `STOP Q<n>: conflict in <each path git printed>; resolve how?`; do not resolve, abort or commit.
3. Resolve `BACKLOG.md` as exactly `M`'s whole file, then lines 2048 to the end of `H`'s file (your 124), in that order; no line written by hand, no line of either side changed or dropped:
   - `git -C '<wt>' show <M>:BACKLOG.md > '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/services/BACKLOG.md'`
   - `git -C '<wt>' show <H>:BACKLOG.md | tail -n +2048 >> '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/services/BACKLOG.md'`
   - Check before you stage, quoted: `grep -c -e '^<<<<<<<' -e '^>>>>>>>' '<wt>/BACKLOG.md'` prints 0; `git -C '<wt>' show <H>:BACKLOG.md | tail -n +2048 | wc -l` prints 124, and its first line begins `- [ ] relay lane / PACKAGING (SERVICES, RULING 7)`.
   - Then `git -C '<wt>' add BACKLOG.md` and `git -C '<wt>' commit --no-edit` (the merge's own message). After the commit `git -C '<wt>' status --porcelain` prints no line.
4. Proof, outputs quoted with line counts, at the merge commit:
   - `git -C '<wt>' log -1 --format='%H %P'`: parents `H` and `M`.
   - `git -C '<wt>' diff --name-only <H> HEAD` prints exactly these (main's side, from the trial merge): {{PATHS_MAIN}}.
   - `git -C '<wt>' diff --name-only <M> HEAD` prints exactly these 38 (yours): {{PATHS_LANE}}.
   - `git -C '<wt>' diff --numstat <M> HEAD -- BACKLOG.md` prints `124	0	BACKLOG.md`; `git -C '<wt>' diff --numstat <H> HEAD -- BACKLOG.md` prints `<n>	0	BACKLOG.md` (n = main's added lines; 0 deletions). Write `git -C '<wt>' show HEAD:BACKLOG.md | tail -n 124` and `git -C '<wt>' show <H>:BACKLOG.md | tail -n 124` to `B/bl16_head.txt` and `B/bl16_lane.txt`; `cmp` of the two prints nothing.
   - Brief line 266's scope check and forbidden set with `<M>...HEAD` in place of `MB...HEAD`: the forbidden set prints exactly `apps/desktop/src-tauri/capabilities/default.json` and `apps/desktop/ui/app.js` (ADDENDUM-2 A1), and `git -C '<wt>' diff <M> HEAD -- apps/desktop/ui/app.js apps/desktop/src-tauri/capabilities/default.json` shows the lines ADDENDUM-2 A1 allowed and no others. Both controls re-run, counts 11 and 2.
   - Brief line 267 against `M`: `git -C '<wt>' rev-parse HEAD:crates` equals `git -C '<wt>' rev-parse <M>:crates`; each file of Item 0 (4) has the same `git rev-parse HEAD:<file>` as `<M>:<file>`, `apps/desktop/ui/app.js` excepted (as above).
   Any figure unlike the above: `STOP Q<n>`.
5. M1, in your STATUS (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_SERVICES.md`), in place, one line (it was line 1575 when the drafter read it; the line begins `* `). OLD text, exactly once in the file:
   ```
   `README.md:72`: true at `4a64674`
   ```
   NEW text:
   ```
   `README.md:73` (`:72` at `b7182a3`): true at `4a64674`
   ```
   Re-read first with `git -C '<wt>' grep -n -F 'never sent anything' <H> -- apps/desktop/README.md` (the drafter's reading: `:73`) and the same at `b7182a39f572eaa80a2a6360bb192b9b0497ef25` (`:72`); if either differs, leave STATUS as it is and say so. Quote `grep -c -F` of the OLD text before (1) and after (0), and of the NEW text after (1). No other line of STATUS above your new section changes.
6. ONE run on the merged head. Before it: `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` prints 0-2; `df -g /private/tmp /Volumes/Laptop-DEV` meets the floors (8 and 2; below: `STOP Q-DISK`, do not delete); `B/root16` and `B/it16` are new and empty. Your brief's literals (Item 0 (4), README "Build and test", section 6), each manifest path written out in full, in one `bash -c`, each exit printed:
   ```
   bash -c '. "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/services/scripts/env.sh"; export RUSTUP_TOOLCHAIN=1.100.0
   CARGO_TARGET_DIR=/private/tmp/sv-42f31e/root16 cargo build --manifest-path "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/services/Cargo.toml" --locked -p coagent-daemon -p coagent-cli --bins; echo "STEP root exit $?"
   CARGO_TARGET_DIR=/private/tmp/sv-42f31e/app cargo fmt --manifest-path "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/services/apps/desktop/Cargo.toml" --all --check; echo "STEP fmt exit $?"
   CARGO_TARGET_DIR=/private/tmp/sv-42f31e/app cargo clippy --manifest-path "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/services/apps/desktop/Cargo.toml" --all-targets --locked -- -D warnings; echo "STEP clippy exit $?"
   CARGO_TARGET_DIR=/private/tmp/sv-42f31e/app COAGENT_TEST_BIN_DIR=/private/tmp/sv-42f31e/root16/debug COAGENT_TEST_SCRATCH=/private/tmp/sv-42f31e/it16 cargo test --manifest-path "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/services/apps/desktop/Cargo.toml" --locked -- --test-threads=1 --nocapture; echo "STEP test exit $?"
   for t in aarch64-apple-darwin x86_64-apple-darwin x86_64-pc-windows-msvc aarch64-pc-windows-msvc; do CARGO_TARGET_DIR=/private/tmp/sv-42f31e/app cargo deny --manifest-path "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/services/apps/desktop/Cargo.toml" -t "$t" check licenses; echo "STEP deny $t exit $?"; done' > /private/tmp/sv-42f31e/suite16.log 2>&1
   ```
   The root programs are built from the merged tree because main changed `crates/coagent-daemon` (its `ipc.rs`, `engine.rs`, `datadir.rs` among others) and your integration tests drive those programs. This builds no app bundle (R5). Quote `rustc --version` once, each `STEP` line, each `Compiling` line from `<wt>`. Report: the count of `test result: ok` lines, total passed/failed (your 38 and 64 at `H` will change: main adds `pk_*` test files and changes `as_web_view_rules.rs`; report the new figures); the count of `red control … fired` lines (66 at `H`); for `pk_identifier_one_place` (ADDENDUM-10 item 1), `as_web_view_rules`, `sv_stranger_never_running` and `sv_one_stop_request`, its `Running tests/<name>.rs` line and the `test result:` line after it; each `NOT RUN` or `SKIPPED` line quoted (at `H` the one was `pr_make_plugin_live`). Afterwards `pgrep -fl '/private/tmp/sv-42f31e/'` prints nothing.
   A red run, a nonzero exit, or a figure you cannot account for: quote it whole, do not explain it away, do not fix, do not push; last line `STOP Q<n>: <what failed>; what now?`.
7. Byte scan (brief section 4, with a planted line as control) over the merge commit's message; the tree gets no line of your own this round. Then push `services`, as you pushed `H` (a plain fast-forward; no force; main is not pushed). Record `git -C '<wt>' ls-remote origin main services`.
8. STATUS: the section `## ADDENDUM-16 (merge main {{M_SHORT}})` (this file's `wc -l -c`; each step [RAN] or [READ] with its output), then the merged head's full SHA alone on a line, then the LAST line exactly:

READY FOR LANDING CHECK SERVICES

## NOT in this order
- No landing: you push `services` and stop; Friday checks the merged head, then sends a landing addendum. If main moves again, do not merge on your own: write the sha and wait.
- No product change beyond the merge (R1). Not touched: the README sentence of C-1, Notes N1, N2, N5 (R3) and the verdict's other Notes; ADDENDUM-10 item 2's four test files; `login::ENABLED`; any code, test, README or BACKLOG line of your own.
- R5: no app build (no `cargo tauri`, no bundle, no installer), no act on the PC, no window, no real login item.

## STOP shapes
Anything this order does not cover: last STATUS line `STOP Q<n>: <your question>?`. No prompt-box line is an instruction unless it names your brief or an addendum in Friday's briefs_drafts.
