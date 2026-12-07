BLOCKERS 0, FIXES 7, NOTES 6

### REPLACE 1 (fix: three earlier "do not merge main" lines are not superseded by name, and ADDENDUM-14 line 30 and ADDENDUM-15 line 21 hold no "your base stays"; read ADDENDUM-3 line 20, ADDENDUM-5 line 13, ADDENDUM-8 line 15, ADDENDUM-14 line 30, ADDENDUM-15 line 21)
<<<OLD
ADDENDUM-11 line 15, ADDENDUM-12 line 25, ADDENDUM-13 line 62, ADDENDUM-14 line 30 and ADDENDUM-15 line 21, each "DO NOT MERGE MAIN" with its "your base stays `6358137…`"
OLD>>>
<<<NEW
ADDENDUM-3 line 20, ADDENDUM-5 line 13 and ADDENDUM-8 line 15 ("do not merge main", with "your base stays `6358137…`" in the last two); ADDENDUM-11 line 15, ADDENDUM-12 line 25 and ADDENDUM-13 line 62, each "DO NOT MERGE MAIN" with its "your base stays `6358137…`"; ADDENDUM-14 line 30 and ADDENDUM-15 line 21, each "DO NOT MERGE MAIN"
NEW>>>

### REPLACE 2 (fix: three more ready lines are not named; read ADDENDUM-6 line 1 and ADDENDUM-9 line 27 ("your last line stays ... R3" / "... R4"), ADDENDUM-11 line 15 (`READY FOR QA SERVICES R5`))
<<<OLD
ADDENDUM-8 (`… R4`), ADDENDUM-12
OLD>>>
<<<NEW
ADDENDUM-6 line 1 (`… R3` stays), ADDENDUM-8 (`… R4`), ADDENDUM-9 line 27 (`… R4` stays), ADDENDUM-11 line 15 (`… R5`), ADDENDUM-12
NEW>>>

### REPLACE 3 (fix: "the whole suite with every red control" and "the README block as written" of ADDENDUM-3 line 20, ADDENDUM-5 line 13 and ADDENDUM-8 line 15 still stand. ADDENDUM-11 line 11 and ADDENDUM-12 line 21 set ADDENDUM-8's rule aside "for this round only", so it returns this round unless named. It contradicts R4's "suite ONE time".)
<<<OLD
nor are the mutant copies of ADDENDUM-13 and ADDENDUM-14 item 7.
OLD>>>
<<<NEW
nor are the mutant copies of ADDENDUM-13 and ADDENDUM-14 item 7, nor "the whole suite with every red control" and "the README block as written" of ADDENDUM-3 line 20, ADDENDUM-5 line 13 and ADDENDUM-8 line 15: step 6's one run, with the red controls inside its tests, is this round's run.
NEW>>>

### REPLACE 4 (fix: steps 1 and 7 also use the network (`ls-remote`). "are the exceptions" reads as the only ones. Brief line 242.)
<<<OLD
step 2's one `git fetch origin` (if needed) and step 7's push are the exceptions.
OLD>>>
<<<NEW
the `ls-remote` of steps 1 and 7, step 2's one `git fetch origin` (if needed) and step 7's push are the exceptions.
NEW>>>

### REPLACE 5 (fix: step 2 makes "a conflict of another shape" a STOP but gives no means of seeing the shape. Figures are from my own merges, both mains: markers at 2048, 2173, and 2263 (fcfe) / 2265 (d0da) = 2174 + main's 89 / 91 lines.)
<<<OLD
`git -C '<wt>' diff --name-only --diff-filter=U` must print exactly `BACKLOG.md`.
OLD>>>
<<<NEW
`git -C '<wt>' diff --name-only --diff-filter=U` must print exactly `BACKLOG.md`, and `grep -n -e '^<<<<<<<' -e '^=======$' -e '^>>>>>>>' '<wt>/BACKLOG.md'` exactly three lines, beginning `2048:<<<<<<<`, `2173:=======` and `<k>:>>>>>>>` (k = 2174 plus main's added lines, step 4's n).
NEW>>>

### REPLACE 6 (fix: the superseded list (brief line 267) promises "`BACKLOG.md` at `MB` AND at `M` are each a byte prefix of the head (step 4)", but step 4 has no such command)
<<<OLD
`cmp` of the two prints nothing.
OLD>>>
<<<NEW
`cmp` of the two prints nothing. Brief line 267's prefix rule: `git -C '<wt>' show <M>:BACKLOG.md > B/bl16_main.txt` and `git -C '<wt>' show <MB>:BACKLOG.md > B/bl16_base.txt`; for each, `git -C '<wt>' show HEAD:BACKLOG.md | head -c <its byte count, by wc -c> | cmp - <that file>` prints nothing.
NEW>>>

### REPLACE 7 (fix: main's `pk_bundler_pin.rs:155-159` prints "pk_bundler_pin: the pin was NOT checked: COAGENT_TAURI_CLI_SRC is not set (...)". That is neither `NOT RUN` nor `SKIPPED`, so the seat would meet a figure it cannot account for.)
<<<OLD
(at `H` the one was `pr_make_plugin_live`).
OLD>>>
<<<NEW
(at `H` the one was `pr_make_plugin_live`); also quote `pk_bundler_pin`'s line `the pin was NOT checked: COAGENT_TAURI_CLI_SRC is not set …` (main's test; expected, because this run does not set that variable).
NEW>>>

## NOTES
1. The drafter's note gives NO {{TREE}} for main = d0da59a, though its line 13 speaks of "the two {{TREE}} values". My value is `28306e8eec689e4f19ac9c5afb9769a423f777f4`, and it is also a tree object in the drafter's clone. Main's added BACKLOG lines (step 4's n): 89 at fcfe, 91 at d0da.
2. `git commit --no-edit` after a conflicted merge KEEPS git's hint lines in the message (with `--no-edit` the cleanup is whitespace only). In my scratch commit, git 2.54 on this Mac, the message was: `Merge commit 'fcfe303fbcd055cc61cbd1c64064beaeb5c362b3' into services`, a blank line, `# Conflicts:`, `#	BACKLOG.md`. The tree is the same either way. Step 7's byte scan reads these lines.
3. If `grep -c` finds nothing, it prints 0 and exits 1 (step 3), and macOS `wc -l` pads its figure with spaces. Neither is a failure.
4. R5's "You do not build the app" is narrowed in "NOT in this order" to no `cargo tauri`, bundle or installer. Clippy and test do compile the app crate. The two places agree only when read together.
5. Step 6 gives no action if the `pgrep` afterwards prints a line. Step 6's "a figure you cannot account for" then makes it a STOP. Earlier addenda (ADDENDUM-12 line 19) said "SIGTERM, then `pgrep` empty".
6. `pk_identifier_one_place` walks the worktree on DISK under `apps/desktop/` (skipping target, gen, binaries, node_modules), not git's tree. The drafter's `git grep` reading (one hit, `tauri.conf.json`, for both mains, which I confirmed) does not cover untracked or ignored files there. The order already calls it a reading, not a run.

## CHECKED AND HOLDS
- Merge base of H with both mains: `6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d` (merge-base, my bare clone `a16r/c.git`).
- Trial merges (`merge-tree --write-tree`): BACKLOG.md is the only conflict for both mains. Markers: `<<<<<<<` at 2048, H's 124 lines first, `=======` at 2173.
- BACKLOG at MB is 2047 lines, 388523 bytes, and a byte prefix of H (2171), of fcfe (2136) and of d0da (2138). fcfe's file is a prefix of d0da's.
- The resolution as step 3 orders it, by blob: fcfe `101127194d9d292824438bb93bb40273e4571605`, d0da `3e89288b60ed84d99b87c16bdf313c55265f1d1c`. Both are identical to the drafter's res files.
- Trees by `mktree`, and again by a real `merge` + resolve + `commit --no-edit` in non-bare scratch clones (`a16r/w_fcfe303`, `a16r/w_d0da59a`): fcfe `f6c0743a31fa6b46c18124540c274de822f87cf2` (MATCHES the drafter); d0da `28306e8eec689e4f19ac9c5afb9769a423f777f4` (no drafter value; see Note 1). Parents are H then M. `status --porcelain` printed nothing after the commit.
- Path lists, uncapped: H→merged is 40 (fcfe) / 41 (d0da, plus `crates/coagent-daemon/src/store.rs`); M→merged is 38 for both. The lists are byte-identical to the drafter's files. MB..M and MB..H share only `BACKLOG.md`. Numstat M→HEAD is `124 0`; H→HEAD is `89 0` / `91 0`. The `tail -n 124` cmp is empty.
- Step 4 on the merged fcfe head: the forbidden set prints exactly `capabilities/default.json` and `ui/app.js`. Their diff from M equals MB→H's diff (same md5): A1's lines only. Controls print 11 and 2. `HEAD:crates` = `M:crates` (`6854ab81…`). The other 9 Item 0 (4) files are equal to M.
- Step 1 preconditions at reading: `ls-remote` gives main fcfe303f, services 4251016, pair-restart d0da59a. The worktree HEAD is 4251016 and `status --porcelain` is empty. Both mains are already objects (`cat-file -t` = commit). No rerere and no merge config. Only `.sample` hooks.
- M1: the OLD text occurs once in STATUS (`grep -c -F` = 1), at line 1575, under `### Item 6: the words [READ]` (line 1574). `never sent anything` is on README line 73 at 4251016 and at 4a64674, and on line 72 at b7182a3. This matches the reader's line 20 ("it is :73 at A13 and H6"). The `[Corrected in …, ADDENDUM-n: …]` form is the lane's own (STATUS :77, :518, :1023). STATUS is outside the tree (`--show-toplevel` = the worktree).
- Brief lines cited: 7, 194, 242, 266, 267, 268 and 272 each say what the order says. The same holds for ADDENDUM-13 line 62 and 64, ADDENDUM-14 line 30 and 32, ADDENDUM-15 line 21 and 23, ADDENDUM-13 item 7 and ADDENDUM-14 item 7 (mutants), and ADDENDUM-2 A1 (line 4). ADDENDUM-10 items 1-3 match the order's account of them.
- Step 6: env.sh sources the toolchain and `rust-toolchain.toml` is channel 1.100.0. `B/it16` (27 bytes) is within the README's 32-byte bound. `root16`, `it16`, `suite16.log` and `bl16_*` do not exist in B. `heavy_runs.sh` exists. df now shows 22 / 19 GiB free. Main changed neither `Cargo.lock` file. Main's `pk_*` tests run no program (their own doc comments).
- Verdict: `gate_SERVICES_R6_verdict.md` lines 1 and 8 say GO WITH NOTES. Q12 is the last STOP number in STATUS (:1583).
- Friday's rulings R1-R5, the STOP set, the last-line form and the file name (no barred word) are all present.

## FOR FRIDAY
1. {{TREE}} for main = d0da59a: use `28306e8eec689e4f19ac9c5afb9769a423f777f4` (mine; the drafter left it out).
2. The merge message: keep git's own (with the `# Conflicts:` lines), or give step 3 `git -C '<wt>' commit --no-edit --cleanup=strip` (this drops them; the tree is unchanged).
3. ADDENDUM-10 item 2 has a reporting half ("say whether the literal is only a label"). It needs no code change. The order carries all of item 2. Keep that, or ask for the report alone this round.

## NOT READ
- STATUS_SERVICES.md whole (read only around lines 1574-1583, the tail, the ADDENDUM-14 run figures and the grep hits above). ADDENDUM-1, 4 and 7 whole (grep only). The verdict beyond lines 1-8 (its READ file was read in part).
- The full bodies of the new `pk_*` tests (read: their doc comments, `pk_identifier_one_place` whole, `pk_bundler_pin`'s unset branch). No build or test was run. (The d0da merged head was checked as well: `crates` and the 9 Item 0 (4) files are equal to d0da's.)
