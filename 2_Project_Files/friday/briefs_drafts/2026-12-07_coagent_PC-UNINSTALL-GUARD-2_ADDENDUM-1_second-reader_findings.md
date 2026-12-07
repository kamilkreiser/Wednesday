BLOCKERS 0, FIXES 6, NOTES 7

From the second reader, for Friday. Replies and wraps go to friday-laptop-agent@agentmail.to. Order read: `2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-1_main-in_UNFILLED.md` (62 lines) and both filled proofs.

## FOR FRIDAY
Top: every git fact holds. My own merge of 3f800cde into 93b23375, with BACKLOG.md resolved exactly as step 3 says, gives tree `893bf2633381423eebe7029bdc68a54088f3e23e`. My own merge with d0da59ae gives `ace830b9183c4cb58b52e4c0a93aed1de7dcbe5a`. Both trees equal the drafter's. No blockers.
- F1 (your ruling 2). The order makes three new cold targets `B/a1ta|a1td|a1tc`. REPLACE 1-7 switch it to the warm `B/ta`, `B/td`, `B/tc`, and add the sentence that the runs are incremental and that your clean-clone check follows. The one brief rule this breaks is line 84 ("a fresh empty target"); the order's SUPERSEDED list already names that line, and REPLACE 1 rewrites that entry. Nothing else in the brief depends on empty targets. `td/tmp/rc` is empty, and redirect_check makes its own named folders under it. The mutant targets `tm3`/`tm6` are not touched. Neither side changed Cargo.lock or env.sh.
- F2. Stop shapes. Step 4 ends "Any figure unlike the above: `STOP Q<n>`", with no question and no "no push". Step 3's pre-stage checks have no failure path. Step 1's second STOP lacks "last line ... stop there". Step 6 has no path for a refused push. REPLACE 8-11 fix these.
- F3. Step 5 says "another warning: quote it whole" but does not say stop. A cargo-level warning leaves clippy at exit 0. A `pgrep` line after the run also has no path. REPLACE 12-13 send both to the STOP.
- F4. Step 4 quotes `log -1 --format=%B` and gives no expected value. `commit --no-edit` keeps `# Conflicts:` / `#	BACKLOG.md` in the message: seen in my clone, git 2.54.0. A careful seat could stop on that, so REPLACE 14 states it.
- F5. Line 48 says "main's desktop files are compiled by the desktop clippy run". With main at d0da59ae that is false: its 5 paths include no `apps/desktop` file. REPLACE 15 makes the sentence true for both mains.
- F6. Citations. Line 20 quotes "your one push" as brief line 93, but those words are on line 11; line 93 only gives the push command. Line 18 lists 52 (the W3 mutant) among the red-first runs. REPLACE 16-17.
- Ruling 1: R3 stands as written. Ruling 3: the one fetch is in step 2, and SUPERSEDED names brief line 11 for it, which is right. Brief line 14 also says "no fetch", but that is a base check, and SUPERSEDED line 16 already sets it aside. Ruling 4: the order takes none of the ten Notes (R2, and "NOT in this order"). Ruling 5: the closing sentence is present (line 61), and the drafter's pointer line has the `New file from Friday: <path>` form.
- C: no proof the brief required at its ready line is dropped: pin, build, check (with `id -u`), fmt twice and clippy twice, the scope check and its control, scratch list. The red-first runs and mutants are set aside by name. A red result or a nonzero exit: STOP, "do not fix" (line 49). Of the three unknowns, the pin test reads only `hooks.nsh` (pk:202, pk:495), whose blob is unchanged, so 28 fired is expected once the desktop crate compiles; that is a reading, not a run. redirect_check with engine.rs/store.rs and the desktop clippy with services in are still unrun.
- D (uninstall.rs at 3f800cde, 164 lines, vs hooks.nsh at 93b23375, 204 lines):
  1. They act on different systems and folders. uninstall.rs is the Mac's (an `.app` bundle, `<home>/.Trash`, the login item, `layout().coagent`/`plugin`). hooks.nsh is the PC's (`%USERPROFILE%\AppData\Local\CoAgent\{data,plugin}`). No path is touched by both.
  2. They do not match on the add-on. The Mac MOVES the add-on folder to the Trash ("Nothing is deleted"). The PC DELETES the add-on's two files and its empty folders.
  3. They do not match on the data folder. The Mac keeps it and asks nothing, "until the owner's uninstall-data card is ruled and a screen asks" (uninstall.rs:1-4). hooks.nsh says the owner's uninstall card was ruled a on 2026-12-07 and asks (owner-started runs only), removing the data on No when the guard said 0.
  4. So uninstall.rs's header may now be stale against the ruling hooks.nsh cites. Unless the two are different cards, which I could not settle from the code. This is for the owner and a later services round, not this order.
  5. `service::uninstall` is not cfg-gated, so it compiles on Windows. There it would refuse with NoBundle (no `.app`) before acting. The order states nothing false about any of this.
- Could not check: no cargo run on either merged tree (the three unknowns stay unknown). I did not look at the seat's pane. Free space: `/private/tmp` (Data volume) showed 11 GB at 22:14 by `df -g`, against the 8 floor.

## REPLACE blocks (format of `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/apply_replace_blocks.py`: `### REPLACE <n>`, then `<<<OLD` … `OLD>>>`, then `<<<NEW` … `NEW>>>`; tested on a copy of the UNFILLED file: 17 applied, the 7 placeholders still present, nothing doubled)

### REPLACE 1 (F1: SUPERSEDED Runs)
<<<OLD
this round's targets are `B/a1ta`, `B/a1td`, `B/a1tc`, new and empty (step 5).
OLD>>>
<<<NEW
this round reuses your round-1 targets `B/ta`, `B/td`, `B/tc` as they are (step 5); no new target is made.
NEW>>>

### REPLACE 2 (F1: step 5 target check)
<<<OLD
`ls -d` of `B/a1ta`, `B/a1td`, `B/a1tc` fails before you make them; then make them.
OLD>>>
<<<NEW
`ls -d` of `B/ta`, `B/td`, `B/tc` prints all three (your round-1 targets: make none, empty none). These runs are incremental on those warm targets, not from empty folders, so only what the merge changed is compiled again; Friday's own clean-clone check of the merged head follows before any landing.
NEW>>>

### REPLACE 3 (F1: pin target)
<<<OLD
CARGO_TARGET_DIR=/private/tmp/pcug2-357281/a1ta cargo test
OLD>>>
<<<NEW
CARGO_TARGET_DIR=/private/tmp/pcug2-357281/ta cargo test
NEW>>>

### REPLACE 4 (F1: build target)
<<<OLD
CARGO_TARGET_DIR=/private/tmp/pcug2-357281/a1td cargo build
OLD>>>
<<<NEW
CARGO_TARGET_DIR=/private/tmp/pcug2-357281/td cargo build
NEW>>>

### REPLACE 5 (F1: check target)
<<<OLD
CARGO_TARGET_DIR=/private/tmp/pcug2-357281/a1td cargo test
OLD>>>
<<<NEW
CARGO_TARGET_DIR=/private/tmp/pcug2-357281/td cargo test
NEW>>>

### REPLACE 6 (F1: fmt target)
<<<OLD
CARGO_TARGET_DIR=/private/tmp/pcug2-357281/a1tc cargo fmt
OLD>>>
<<<NEW
CARGO_TARGET_DIR=/private/tmp/pcug2-357281/tc cargo fmt
NEW>>>

### REPLACE 7 (F1: clippy target)
<<<OLD
CARGO_TARGET_DIR=/private/tmp/pcug2-357281/a1tc cargo clippy
OLD>>>
<<<NEW
CARGO_TARGET_DIR=/private/tmp/pcug2-357281/tc cargo clippy
NEW>>>

### REPLACE 8 (F2: step 1 second stop)
<<<OLD
prints a line: `STOP Q<n>: <what differs>?`.
OLD>>>
<<<NEW
prints a line: last line `STOP Q<n>: <what differs>?`, and stop there.
NEW>>>

### REPLACE 9 (F2: step 3 pre-stage checks)
<<<OLD
   - Then `git -C '<wt>' add BACKLOG.md`
OLD>>>
<<<NEW
   - Either check prints another figure: quote it, last line `STOP Q<n>: <check> printed <value>; what now?`; do not stage or commit.
   - Then `git -C '<wt>' add BACKLOG.md`
NEW>>>

### REPLACE 10 (F2: step 4 stop shape)
<<<OLD
   Any figure unlike the above: `STOP Q<n>`.
OLD>>>
<<<NEW
   Any figure unlike the above: quote it, last line `STOP Q<n>: <check> printed <value>, not <expected>; what now?`, no push.
NEW>>>

### REPLACE 11 (F2: step 6 refused push)
<<<OLD
main is not pushed). Record
OLD>>>
<<<NEW
main is not pushed). A refused or rejected push: quote git's lines, last line `STOP Q<n>: push refused: <git's line>; what now?`; no second try, no force. Record
NEW>>>

### REPLACE 12 (F3: another warning)
<<<OLD
(another warning: quote it whole)
OLD>>>
<<<NEW
(another warning: quote it whole and stop, as below)
NEW>>>

### REPLACE 13 (F3: stop clause)
<<<OLD
A red run, a nonzero exit, or a figure you cannot account for:
OLD>>>
<<<NEW
A red run, a nonzero exit, a warning other than `rand_core`'s, a line from that `pgrep`, or a figure you cannot account for:
NEW>>>

### REPLACE 14 (F4: merge message expected)
<<<OLD
`git -C '<wt>' log -1 --format=%B` quoted.
OLD>>>
<<<NEW
`git -C '<wt>' log -1 --format=%B` quoted (expected, as in the trial merges: `Merge commit '<M in full>' into pc-uninstall-guard-2`, a blank line, then `# Conflicts:` and `#	BACKLOG.md`, which `commit --no-edit` keeps; leave them).
NEW>>>

### REPLACE 15 (F5: sentence true for both mains)
<<<OLD
and main's desktop files are compiled by the desktop clippy run:
OLD>>>
<<<NEW
and any `apps/desktop` file in that list is compiled by the pin run and the desktop clippy run:
NEW>>>

### REPLACE 16 (F6: push cite)
<<<OLD
- Push. Brief line 93 ("your one push")
OLD>>>
<<<NEW
- Push. Brief line 11 ("your one push") and line 93 (the push command)
NEW>>>

### REPLACE 17 (F6: red-first vs mutant lines)
<<<OLD
Brief lines 49, 52, 57, 62, 64 (red-first runs), 69 and 89
OLD>>>
<<<NEW
Brief lines 49, 57, 62, 64 (red-first runs), 52, 69 and 89
NEW>>>

## NOTES
- N1. Fill program hole (third main only). For `--allow-main` it does not check main's added BACKLOG lines for marker-shaped lines (`^<<<<<<<`, `^=======$`, `^>>>>>>>`), and it does not check that git aligns the conflict as the one hunk that K assumes. Both failures are caught by the seat at step 2 (shape) or step 4 (tree), so the program fails safe. Adding the check is optional. A main that moves after the fill is caught by the seat's step 1. A lane head that moves is caught by step 1 too, because the program takes `H` as a constant.
- N2. The program replaces `{{M}}` before `{{M_SHORT}}`. That is safe, because the literal `{{M}}` does not match inside `{{M_SHORT}}`. Each of the seven placeholders is present in the UNFILLED file: M_SHORT 5, M 3, TREE 2, N_MAIN 2, K 1, MAIN_LINES 1, PATHS_MAIN 1. None sits in prose that turns false for d0da or 3f80, except the line F5 fixes, which holds no placeholder.
- N3. Absolute words: "ONE conflict ... and no other", "not changed on main's side", "merge without a conflict" and "exactly" are each backed by both trial merges and mine. No clock time is typed by hand in the order.
- N4. Two careful seats produce the same bytes: step 3 is two redirections of `git show`, with no hand edit. The proofs are the tree id, `numstat` 5/0 and N/0, the tail `cmp` and the two prefix `cmp`s. All of them passed in my clone for 3f80.
- N5. `git -C '<wt>' diff --name-only M...HEAD` after the merge is the same as `M..HEAD`, because the merge base becomes M. It printed the lane's 4 paths in my clone, so the scope check prints nothing.
- N6. `/private/tmp` has 11 GB free. Warm reuse (F1) also keeps clear of the 8 GB floor, which three cold targets (about 2 GB, judging by the round-1 sizes 980M/327M/742M) would have come near.
- N7. With `id -u` 501 and the check test at 15 passed, `SKIPPED D-1` 0 is expected as at H. CF-7 (the guard drop going to the root-skip branch) is not touched this round, per R2.

## CHECKED
- `ls-remote origin main services pc-uninstall-guard-2` (project repo, 22:1x): main d0da59ae…, services 3f800cde…, lane 93b23375…. `cat-file -t`: all three are commits. `merge-base 93b23375 <each main>`: fcfe303fbcd055cc61cbd1c64064beaeb5c362b3.
- `diff --no-renames --name-status fcfe303f 93b23375`: the 4 lane files, each M. `diff --name-only fcfe303f 3f800cde | wc -l`: 42. The same against d0da59ae gave 5 paths: BACKLOG.md, engine.rs, store.rs, tests/pc_code.rs, docs/DAEMON.md.
- `git show <c>:BACKLOG.md | wc -l -c`: fcfe303f 2136/404056, H 2141/404996, d0da 2138/406694, 3f80 2262/425982. So N_MAIN is 2 or 126, MAIN_LINES 2138 or 2262, K 2146 or 2270.
- Own clone `/private/tmp/claude-501/s/996942386714/scratchpad/g2reader` (cloned from g2trial). Branch pc-uninstall-guard-2 at H, then `merge --no-ff --no-edit 3f800cde`: conflict in BACKLOG.md alone; markers at 2137/2143/2270. Resolved by step 3's two commands: `grep -c` 0, tail 5 lines, first line as the order says. Commit: tree 893bf263…; parents H M. `status --porcelain` 0 lines. `diff --name-only H HEAD`: 42 paths, equal in order to the filled 3f80 list (python compare). `diff --name-only M HEAD`: the 4. numstat `5 0` and `126 0`. Tail `cmp` rc 0; prefix `cmp` vs main's and base's files rc 0. The three code blobs are equal to H's. hooks.nsh has 204 lines. `grep 'awaiting the owner' HEAD` exit 1. `M...HEAD` prints the 4 lane paths.
- Same clone, branch t_d0da at H, merge d0da59ae: markers 2137/2143/2146; resolved tree ace830b9…; numstat vs H `2 0`; 5 main paths.
- The filled proofs are 12857 and 14721 bytes (`wc -c`), equal to the drafter's note.
- Lane brief opened whole: lines 1, 11, 14-16, 18, 20-33, 26, 49, 52, 57, 62, 64, 69, 71, 84, 86-88, 89, 93, 101 match the order's citations, apart from F6.
- `/private/tmp/pcug2-357281`: `ta`, `td`, `tc` present (980M/327M/742M); `td/tmp/rc` is empty. Lane STATUS (`find … -name 'STATUS_PC_UNINSTALL_GUARD_2*'`: one file, 97 lines) ends with H then `READY FOR QA PC-UNINSTALL-GUARD-2`, names no Q id, and lists those targets at line 88.
- `scripts/env.sh` at 3f80: it sets `CARGO_TARGET_DIR` only if unset; the per-command prefix wins. `diff --stat H 3f80 -- scripts/env.sh Cargo.lock apps/desktop/Cargo.lock Cargo.toml apps/desktop/Cargo.toml`: empty.
- `redirect_check.rs:32` uses `CARGO_TARGET_TMPDIR/rc`. `pk_nsis_hooks.rs:202,495` read only `windows/hooks.nsh`.
- Read `uninstall.rs` whole at 3f80, `hooks.nsh` lines 1-60 and 140-204 at H, and `git grep uninstall` in `service/mod.rs` (`pub mod uninstall;` with no cfg).
- Verdict file `gate_PC_UNINSTALL_GUARD_2_verdict.md` and `heavy_runs.sh` exist at the paths the order names.
