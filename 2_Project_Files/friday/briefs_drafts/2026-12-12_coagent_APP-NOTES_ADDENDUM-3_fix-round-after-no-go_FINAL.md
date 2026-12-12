From Friday, 2026-12-12, sent `<HH:MM>` AEDT. Seat APP-NOTES only. ADDENDUM-3 to your brief `2026-12-11_coagent_APP-NOTES_brief.md`: the fix round after the first independent check's NO GO at `6c2db797`. It adds to the brief, ADDENDUM-1 and ADDENDUM-2, and where they differ this addendum wins. READ WHOLE. You answer in your STATUS file and only there.

## What this round is
The first independent check found every ordered item built, the suite green, scope and pins clean, and closed its fix list at three small items [V:6, V:537]: one doc sentence promises more than the launch file does (`service/workfolder.rs:24-25`), and two ordered behaviours work but no test holds them: the refusal of a folder inside one named `.claude` (`service/workfolder.rs:172`, the half `checks::forbidden(work, env).is_err()`) and End's restart over a program that is not the app's (`service/mod.rs:1505-1507`, the return when `found` answers false) [V:539-550]. The check's two mutants of those lines leave green the 21 and the 14 tests that reach them [V:399-400, V:544, V:548]. This round: (1) four rows in `sv_work_folder_rule` (the check's two, a folder inside one named `.claude` in two letter cases, and two the second reader added so the rule's name half is held in the README's words: the folder named `.claude` itself, and a folder reached through a link in a folder above one) and one new test in `tests/sv_end_restart.rs`, each check shown RED under the check's mutant made by your hands in an archive copy with its own empty target, and green without it; (2) the sentence of reason 1 and the four sentences of the check's Majors 4 to 7 [V:552-557], as words only; (3) one BACKLOG entry for the check's Notes and one Minor. No other product line changes: nothing else under any `src/`, no `Cargo.toml`, no `Cargo.lock`, no `build.rs`, no script. Then Closing, push, READY. It starts from your head `H` and stays on it: **no merge-in and no fetch in this round, whatever `main` reads** (departure 2).

Your STATUS is `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_APP_NOTES.md`. Write under a new heading `## ADDENDUM-3 (the fix round after the first NO GO)` at its end; the heading's first line is the output of `date '+%F %T %Z'` at the moment you open this file, then `wc -l -c` of this file. While you work the last line is `IN PROGRESS: ADDENDUM-3 <step>` (every 20 minutes during a long run, with the last load read). First re-read WHOLE your brief, ADDENDUM-1, ADDENDUM-2, this file and your STATUS, and say in STATUS that you did (again after any compaction). Your brief's OWNED and FORBIDDEN lists (section 3, with ADDENDUM-2 R-3), its section 5 pins (with ADDENDUM-2 section 5), its section 6 STOP rule and standing rules, both RULED sections, ADDENDUM-1 and ADDENDUM-2 bind you, except where this order changes a named line. Where this order is wrong about the code or git, the code and git win and you say so in STATUS.

Tags: [V:n] = line n of the verdict `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_APP_NOTES_verdict.md` (628 lines, 78 064 bytes; a CLAIM of the check until you see it). [READ path:n] = printed with `git show` at `H`, or the file named read. [RAN] = run by the drafter (git read verbs on the repository, `/usr/bin/python3 -B` over `git show` output written to the drafter's scratch; never a build, a test, or a write in the repository), with its positive control where one is named. [DR] = reasoning, unrun: confirm it. UNRUN = a literal of this order that nobody has run in this form. [2R] = re-made by the coordinator's second reader at `H` (git read verbs, Python `str.count`, `difflib` and `sha1("blob <len>\0" + bytes)` over `git show` output in its own scratch; never a build or a run); every figure of Items 1, 3 and 4, (p0-after) and Scope below was re-made so, after the second reader's changes. Nobody built or ran anything of this order: every test result and every print below is expected, unmeasured.

Names. `H` = `6c2db79743a91bd9483d8204f16cd0c192c45782` (your head, the one checked). `M` = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (your base, ADDENDUM-2). `T` = the commit of Item 1 (the tests). `W` = the commit of Item 3 (the words). `K` = the commit of Item 4 (BACKLOG). `N3` = your head after the last commit of this round (`K`, unless a layout commit follows: "Commits"). `<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/app-notes'` (`git -C '<wt>' rev-parse HEAD` printed `H` [RAN 14:02]). `<ev>` = `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_app_notes_tests` (the check's evidence; read only; its probe `<ev>/s_zz_qa_end.rs` is a QA file: read it, copy nothing of it). `<an3>` = a NEW folder `/private/tmp/an3-<6 hex>` you make at A0 (23 characters; `ls /private/tmp | /usr/bin/grep -c '^an3-'` printed 0 at 2026-12-12 14:10:28 AEDT [RAN]; control `'^an-'` printed 1, your `an-17c0bd`). SHAs in full in commands; in zsh write `"${H}:path"` with braces (`"$H:a…"` is read by zsh as a modifier: the drafter met it).

Origin, `git ls-remote origin refs/heads/main refs/heads/app-notes`, read between `date` 2026-12-12 14:02:07 and 14:02:10 AEDT [RAN]: `main` `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (= `M`), `app-notes` `6c2db79743a91bd9483d8204f16cd0c192c45782` (= `H`). The coordinator expects `main` to move today: that is not a STOP and changes nothing you do (departure 2).

## Where this order departs from your brief and its addenda (each binds over the line it names)
(1) Scope's base is `H`: `git diff --name-only H N3` is the round's list (Scope); your brief's F1 scope check over `M...HEAD` is also run (Closing (b)). (2) **No merge-in and no fetch this round (the coordinator's ruling).** At A1 and at Final you write in STATUS the `main` SHA you read and say whether it is `M`; if it is not, you go on with the round on your own head, unchanged: you merge nothing, fetch nothing, raise no STOP for it, and your brief's F2 wait does not apply this round. Taking a later `main` in is a later addendum of the coordinator's, which will name the commit. (3) Scratch: `<an3>`, a new folder (your `an-17c0bd` is not used). (4) The brief's section 5 ("every new row is red before its code, or carries a red control inside"): the new rows and the new test get NO red control inside; each is proven against the check's own mutant, applied by text in an archive copy of `T`, red under it and green without it (Item 2); the new test's doc says so. (8) Friday's answer 3: the new test's assertion on what the program not ours was sent may be narrowed once, by the narrowing (n) of Item 2, and only as written there. (5) The suite WHOLE (your README block) runs ONCE, at `N3` (Closing (a)); each mutant runs against its one test target only (the coordinator's ruling); a second whole run only when an answer to a STOP orders it. The `--nocapture` whole run and the licence loop are NOT run: no Cargo file changes (Scope proves it), as your F1 at `H` said for the licences [READ STATUS:220]. (6) The BACKLOG text carries the date `2026-12-12` as written, on any day, so its byte proof holds. (7) The record rules below bind every run and every program step. Nothing else of the brief or its addenda changes.

## The coordinator's two words for this round (R3)
(a) A test may clear recordings under a folder the test itself made. The brief's "`remove_file` only where it already is" (brief :206) protects the PRODUCT. The three test lines the check graded Minor (`tests/ln_mac_names.rs:96`, `tests/ln_mac_script.rs:339`, `:340` [V:561]) stand as they are; this round adds no `remove_*` anywhere.
(b) The check's Minor "by the service's record" [V:562] and every Note [V:564-573, and the (W) table's Notes 25, 29, 39 at V:494, :498, :508] go to BACKLOG as ONE appended entry listing them (Item 4). None of them is built.

## The order of work
A0, A1, P0; Item 1 (the test edits, fmt and clippy, commit `T`, the `L` lines); Item 2 (the root programs, then the copies `clean`, `bm1`, `bm3`, one at a time); Item 3 (the words, commit `W`); Item 4 (BACKLOG, commit `K`); (p0-after); Scope; Closing (a) to (d); Final. One step at a time, in that order.

## STOP labels
Your brief, ADDENDUM-1, ADDENDUM-2 and your STATUS name Q1, Q2, Q4 and Q-DISK and nothing higher [RAN 14:01:56: `\bQ([0-9]+|-DISK|<n>)` over the four files and the Q1 decision note: brief Q1 3, Q2 3, Q4 1, Q-DISK 1, Q<n> 6; ADDENDUM-1 Q<n> 4; ADDENDUM-2 Q1 3, Q<n> 4; STATUS Q1 2, Q2 1 (none raised); control: Q1 counted 3 in the brief]. This order adds four, and keeps Q-DISK: **Q5** = the start state is not the one named (origin `app-notes` or `HEAD` not `H`, the branch not `app-notes`, the upstream check not failing, the worktree not clean; `main` is NOT part of it); **Q6** = an item cannot be done as written (an anchor or count other than named, an edit whose figures are unlike twice, a mutant that does not apply or does not compile, the tree comparer naming another path, a path outside Scope, a compile error in the lines this round wrote that survives the fix rule, a run void twice, a `rustc -V` other than named, a push refused); **Q7** = a new check or a mutant proof does not do what this order names (a new check red at `T` after its one re-run, save the one narrowing (n) of Item 2; the narrowed assertion red, or that assertion red a second time; a check the expected table names PASSING under its mutant; a check failing at another line twice); **Q8** = an existing test red at a head of yours after its one re-run, a build error in a file this round did not write, an fmt or clippy report on a line this round did not write; **Q-DISK** = your brief's floor met (section "Machine rules"). The cause goes on the line above each STOP line. Each label fires once for each cause; the same cause met again after an answer: `STOP Q<n> AGAIN`; a different cause under a label already answered: a new `STOP Q<n>` with its cause. On any STOP: no push, fetch, reset, abort, amend or force; remove nothing; wait. (The check's own `STOP Q8` [V:16] is the check's label in its own file, not yours.)

## Machine rules
- Never `cd`. Every cargo command starts in this one form (UNRUN as a whole; its parts are your README block's commands [READ `apps/desktop/README.md:122-131`] and the toolchain links of A0):
  `COAGENT_TOOLS='<an3>/tools' CARGO_TARGET_DIR='<the target named>' RUSTUP_TOOLCHAIN=1.100.0 <the test variables, where named> bash -c ". '<tree>/scripts/env.sh' && cargo <subcommand> --manifest-path '<tree>/<manifest>' <cargo arguments> -- <test or clippy arguments>"`
  `<tree>` is `<wt>` or an archive copy under `<an3>`; `<manifest>` is `apps/desktop/Cargo.toml` (the app) or `Cargo.toml` (the root programs); `--manifest-path` stands right after the subcommand, BEFORE any `--` (after `--` cargo passes it to the test binary instead); a command with nothing after `--` drops the `--`. `scripts/env.sh` keeps a `CARGO_TARGET_DIR` already set and takes the toolchain from `COAGENT_TOOLS` when set [READ `scripts/env.sh` at `H`: `export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-…}"`, `RUSTUP_HOME="$COAGENT_TOOLS/rustup"`]. The test variables, on every `cargo test` of this round: `COAGENT_TEST_BIN_DIR='<an3>/root/debug' COAGENT_TEST_SCRATCH='<an3>/it'` (Closing (a) names its own).
- Format with `cargo fmt --manifest-path '<wt>/apps/desktop/Cargo.toml' -p coagent-app` (the package name [READ `apps/desktop/src-tauri/Cargo.toml:2`]); never `cargo fmt --all` without `--check` (with `--all` cargo also formats path dependencies [DR]).
- Python helpers under `<an3>/helpers/`, run as `/usr/bin/python3 -B -I`, never importing a project file.
- **Slot rule.** Heavy = a build into an empty target (the root programs, fmt-and-clippy's first build into `<an3>/target-wt`, each archive copy of Item 2, Closing (a)). Before each, in a log with `date '+%F %T %Z'` before and after: `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` (quote its number; it printed 2 at 14:14:00 [RAN]), `df -g /Volumes/Laptop-DEV /private/tmp`, both lines quoted; your brief's floors (section 6: 8 GiB on `/private/tmp`, 2 GiB on `/Volumes/Laptop-DEV`): Available below either: `STOP Q-DISK: <disk> <n> GiB, below <floor>` (they read 89 and 32 at 14:14:00 [RAN]). Then two `uptime` reads 20 seconds apart; both 1-minute loads below 8.00: start; either at 8.00 or above: wait 5 minutes, write the wait in STATUS, read again (as many times as it takes; never a STOP). The load read 6.23 at 14:10:28 and 5.21 at 14:14:00 [RAN]: expect waits. One heavy run of yours at a time. Your Claude Code settings checksums before and after every heavy run, as your STATUS 0.6 and 10 did, equal (brief section 6).
- **Sockets.** Tests of this round open sockets: `sv_end_restart` binds a listener at the app's socket name and starts real `coagentd` programs, whose socket is `<data>/ipc/daemon.sock` [READ `crates/coagent-ipc/src/endpoint.rs:130-131`] with `<data>` under `COAGENT_TEST_SCRATCH` [READ `tests/sv_support/mod.rs:16-30`, `:96-117`]. The bound is the README's: `COAGENT_TEST_SCRATCH` at most 32 bytes and a real path [READ `README.md:116-120`]; `<an3>/it` is 26 bytes and lies under `/private/tmp` [DR]. The tools folder holds no socket, so its length does not matter here [DR]. `Run::new` prints each run's socket path and its length [READ `tests/sv_support/mod.rs:101-109`]: quote the longest in STATUS. Expected longest [2R, arithmetic from `sv_support/mod.rs:15-30`, `:96-109` and `endpoint.rs:130-131`, unrun]: `<an3>/it/sv/ee<n>/home/Library/Application Support/CoAgent/data/ipc/daemon.sock`, 26 + 4 + 6 (tag and at most four digits) + 62 = 98 bytes; under Closing (a)'s `<an3>/n3/it` (29 bytes), 101; both under the daemon's bound of 103 (`README.md:117`).
- **Left-over programs.** After every run of Item 2 and Closing (a), in its log: `/bin/ps -axo pid=,command= | /usr/bin/grep -F '<an3>/'` (the grep line itself excepted), quoted; each `coagentd` or `coagent` pid it names is stopped with `/bin/kill -TERM <pid>` and the listing made again, both quoted (a pid still listed then: the outcome table's row for it). A red run can leave one (your STATUS :177 met three).

## Record rules (they bind every step of this round)
- **Times.** Every time in STATUS is copied from a `date '+%F %T %Z'` output that a log of this round holds (the heading's first line, written before `<an3>` exists, is the one exception: it is the `date` output itself); no time is written as a pattern (`09:5x`) or an estimate.
- **Each cargo run in its own log**, `<an3>/logs/<step>.log`, named in STATUS, made in this one form (UNRUN as a whole):
  `{ date '+%F %T %Z'; git -C '<wt>' rev-parse HEAD; git --no-optional-locks -C '<wt>' status --porcelain; echo 'porcelain-end'; <the cargo command>; echo "exit=$?"; date '+%F %T %Z'; } > '<an3>/logs/<step>.log' 2>&1`
  The run's result is its `exit=` line. Its first `date` is the start time, its last the end time. The `rev-parse` line must be the commit the step names, and no line may stand between `status --porcelain`'s output and `porcelain-end` (a clean worktree), save in Item 1's fmt and clippy runs before `T`, whose porcelain must be exactly the two lines ` M apps/desktop/src-tauri/tests/sv_end_restart.rs` and ` M apps/desktop/src-tauri/tests/sv_work_folder.rs` (its `rev-parse` then is `H`). A run in an archive copy prints in its log also `git -C '<wt>' rev-parse <the commit archived>` and the archive command as text; the copy is made from that commit by `git archive`, never from the worktree. A log whose `rev-parse` is not the commit named, or that holds a line between the porcelain and `porcelain-end`, or holds no `exit=` line, makes the run VOID (the outcome table's first row).
- **Each program step in its own log** (anchor counts, the edits, the mutant helper, the tree comparer, the line numbers, Scope, the pins, the names scan, the words review, slot reads): the same braces form, with the helper or git commands in place of the cargo command. A step with no log is a step not done.
- **`diff` is quoted, never graded**: every claim that two trees differ in one file rests on the tree comparer of Item 2.
- **Reading a test log run with `--test-threads=1 --nocapture`.** With one thread the harness prints `test <name> ... ` before the test runs and its result word after the test's own output, so a test's first printed line can stand on the same line as its name [DR, carried from the ROSTER-NOTES round's reading of the harness; unrun here]. So: find each panic by the text `panicked at` anywhere in a line; read which tests failed from the `test result:` line and the names listed under `failures:`, not from a `test … ok` or `test … FAILED` line.

## A. The start
- A0. `ls /private/tmp`, quoted; your `<an3>` name is not in it (if it is, choose another 6 hex and say so). `mkdir <an3>` (no `-p`), then `mkdir <an3>/tools <an3>/logs <an3>/helpers <an3>/mut <an3>/p0 <an3>/it` and exactly two symbolic links, `<an3>/tools/cargo` → `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/cargo'` and `<an3>/tools/rustup` → `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/rustup'` (both folders exist [RAN `ls -la`, 14:10]); quote `ls -la <an3>/tools`. Then, in a log, `COAGENT_TOOLS='<an3>/tools' RUSTUP_TOOLCHAIN=1.100.0 bash -c ". '<wt>/scripts/env.sh' && rustc -V"`: it must print `rustc 1.100.0 (0ef1bc386 2026-11-09)` [V:15] (UNRUN by the drafter).
- A1. In one log: `date '+%F %T %Z'`; `git -C '<wt>' ls-remote origin refs/heads/main refs/heads/app-notes`; `git -C '<wt>' rev-parse HEAD`; `git -C '<wt>' rev-parse --abbrev-ref HEAD`; `git --no-optional-locks -C '<wt>' status --porcelain`; `git -C '<wt>' rev-parse --abbrev-ref app-notes@{upstream}` (it must fail: quote it); `date '+%F %T %Z'`. Lay them against these IN THIS ORDER; the first one unlike stops you and the rest are not tried: (1) origin `app-notes` not `H`, or `HEAD` not `H`, or the branch not `app-notes`, or the upstream check printing an upstream: `STOP Q5: <what differs>`; (2) a porcelain line: `STOP Q5: the worktree is not clean (quoted)`. `main` decides nothing: write its SHA in STATUS and whether it is `M` (departure 2). None unlike: P0.
- P0. Anchor counts at `H`, BEFORE any edit, by a helper (`str.count` over `git -C '<wt>' show "${H}:<path>"` written to `<an3>/p0/`), each with its positive control (the anchor doubled in a scratch copy counts 2), every block taken from THIS file by the block rule (Item 1). The counts at `H` [RAN 14:11:43 and 14:12:02, the same method, every control 2]:
  - `apps/desktop/src-tauri/tests/sv_work_folder.rs` (338 lines, 11 493 bytes, blob `83f0db783487bcaf3044799bfcd6b3b4df25215a`): block `SW-A-OLD` **1**, `SW-A-NEW` 0; `SW-B-OLD` **1**, `SW-B-NEW` 0; `byname` 0; `bylink` 0; `#[test]` 2 [2R: each as named, controls 2].
  - `apps/desktop/src-tauri/tests/sv_end_restart.rs` (387 lines, 15 282 bytes, blob `b19a8dd5c14167ca6050339094b3670a1e374c02`): it ends with `}\n`; `fn front_then_stranger`, `fn sv_end_restart_over_a_program_not_ours`, `"ee"` 0 each; `#[test]` 6 [2R].
  - `apps/desktop/src-tauri/src/service/workfolder.rs` (179 lines, 6 421 bytes, blob `dff071c48c007bac282425b698cc750ed1d85349`): `WF-OLD` **1**, `WF-NEW` 0; `BM1-OLD` **1**, at line 172; `BM1-NEW` 0.
  - `apps/desktop/src-tauri/src/service/mod.rs` (1 916 lines, 80 170 bytes, blob `dc30d65ba6f58aacb7ee46e9ec6817b9e65b3a3b`): `BM3-OLD` **1**, its first line at 1505; `BM3-NEW` 0. (The shorter text `if !self.found(st, s) {` counts 3 there: the three-line block is the anchor, never that line alone.)
  - `apps/desktop/src-tauri/src/service/uninstall.rs` (255 lines, 9 910 bytes, blob `aa1551a3e0b67ce47287c95d7a99b3253981c4be`): `UN-OLD` **1** (line 86), `UN-NEW` 0.
  - `apps/desktop/src-tauri/src/launch/plan.rs` (416 lines, 17 039 bytes, blob `d21a73b00bbb0b6c9bc78d5591a3f317a680e3e7`): `PL-OLD` **1** (line 215), `PL-NEW` 0.
  - `apps/desktop/README.md` (165 lines, 15 508 bytes, blob `1a16bce13a81939f5b312229bacc9fbcec9de5b7`): `RM81-OLD` **1** (line 81), `RM87-OLD` **1** (line 87), `RM81-NEW` and `RM87-NEW` 0.
  - `BACKLOG.md` (2 471 lines, 465 569 bytes, blob `b09bc7c4d68d2cd8ce040c109bef84a05313c052`, ends with a newline): `BL-APPEND`'s first line 0.

## Item 1. The rows and the new test (the verdict's NO GO reasons 2 and 3 [V:544-550])
**What the code does at `H`, and what the checks pin** [READ at `H`]:
- `workfolder::refused` (`src/service/workfolder.rs:128-179`): after the not-a-folder, system, home and CoAgent classes, line 172 answers `Reason::Claude` when `checks::forbidden(work, env).is_err()` OR the work folder's path holds `~/.claude` or `CLAUDE_CONFIG_DIR` by identity. `checks::forbidden` (`src/plugin/checks.rs:252-286`) refuses when any spelling of the path (as written, and with each existing folder above resolved) holds a part equal to `.claude` after `fold` lowers its letters (`:212-219`, `:227-248`, `:273-278`). So `<a folder outside the home and outside CLAUDE_CONFIG_DIR>/.claude/w` is `Claude` at `H`, and with the first half taken out it is accepted: the check measured exactly that for `<ord>/.claude/w` [V:379, V:399, V:544-545]. `.CLAUDE` folds to `.claude` [DR from `:214`; unmeasured]. The two rows the second reader added [DR, unmeasured]: `byname/.claude` holds a part `.claude` in its written spelling (`:228`, `:274`), so it is `Claude` at `H` and accepted under BM-1; `bylink/w`, with `bylink` a link to `byname2/.CLAUDE`, holds none in its written spelling and one in its resolved spelling (`:231-240`), so it is `Claude` at `H` and accepted under BM-1; it is not a link at its last part, so `NotAFolder` does not take it first (`workfolder.rs:137-142`). The kind of mutant each adds a kill for: one that looks only at the folders above the work folder (`byname/.claude`), and one that looks only at the written spelling (`bylink/w`). `symlink` is already in the file's `use` lines (`tests/sv_work_folder.rs:12` [READ]). The rows also enter the file's own "through a link" loop (`:145-157` at `H`), which asks each row again through a link to the run folder: each is still `Claude` there by its spellings [DR].
- `session_end`'s restart arm (`src/service/mod.rs:1495-1524`): when the owner is not `Ours` it probes once; a program that answers goes through `found` (`:673-689`), which adopts it or calls `not_ours` (`:657-665`: owner `Foreign`, line `RunningOutsideUnchecked`, nothing sent); when `found` answers false, `:1505-1507` returns before `SessionOff` is set. The check's probe (`<ev>/s_zz_qa_end.rs`) met a stranger at the name after `end`: at `H` the line was `RunningOutsideUnchecked`, End answered Ok, nothing was held, Quit answered `Exit` [READ `<ev>/m_pe.log`]; with the return taken out the line was `SessionOff` [READ `<ev>/m_y3p.log`; V:96, V:400, V:548].

**The block rule (binds every block of this file).** A block is the lines strictly between a line `~~~ <NAME>` and the next line that is exactly `~~~`, each taken WITH its newline; each name occurs once in this file. Take them by program, never by hand; print the line numbers of this file you took each from.

**The edit (one program step; its own log).** In `<wt>`:
- `apps/desktop/src-tauri/tests/sv_work_folder.rs`: replace `SW-A-OLD` by `SW-A-NEW`, then `SW-B-OLD` by `SW-B-NEW` (each old count 1 and new count 0 before; after: `SW-A-OLD` 0, `SW-A-NEW` 1, `SW-B-NEW` 1, `SW-B-OLD` 1, since it is `SW-B-NEW`'s first line) [2R: as named].
- `apps/desktop/src-tauri/tests/sv_end_restart.rs`: the file becomes `H`'s file, then one empty line (`\n`), then the lines of `ER-APPEND`.
- No other line of either file changes, the `use` lines included. The helper asserts the counts before writing and prints after writing each file's line count, bytes and `git -C '<wt>' hash-object <path>` (no `-w`), which must be [2R: computed in Python from `H`'s files and the blocks of this file, the git blob id as `sha1("blob <len>\0" + bytes)`, whose control gives `H`'s own ids exactly]: `sv_work_folder.rs` **349** lines, **12 213** bytes, **`6fc467f094d8c9c4d8db574cb312154ae63d4bfe`**; `sv_end_restart.rs` **464** lines, **18 757** bytes, **`59f7988502f46eb0100c3d346486b2f1270f9d05`** (the appended part, the empty line and the 76 lines: 3 475 bytes). By `difflib.SequenceMatcher` over the files' lines taken with `splitlines(keepends=True)` against `H`'s (control: a planted change to one old line is reported as `replace` [2R]), the change is inserts only: `sv_work_folder.rs` lines 76-82 and 96-99 inserted, `sv_end_restart.rs` lines 388-464 inserted [2R]. Unlike: restore the file from `H` (`git -C '<wt>' show "${H}:<path>" > '<wt>/<path>'`, `<wt>` written out), make the edit once more; unlike again: `STOP Q6` with both values.

~~~ SW-A-OLD
    let w = world();
    let rows: Vec<(PathBuf, Option<Reason>)> = vec![
~~~

~~~ SW-A-NEW
    let w = world();
    // A folder named `.claude`, in two letter cases, outside the home and outside
    // CLAUDE_CONFIG_DIR, is refused by its name (`checks::forbidden`), not by what it is: the
    // folder itself, a folder inside it, and a folder reached through a link in a folder above it.
    for d in ["byname/.claude/w", "byname2/.CLAUDE/w"] {
        std::fs::create_dir_all(w.run.join(d)).unwrap();
    }
    symlink(w.run.join("byname2/.CLAUDE"), w.run.join("bylink")).unwrap();
    let rows: Vec<(PathBuf, Option<Reason>)> = vec![
~~~

~~~ SW-B-OLD
        (w.run.join("elsewhere"), Some(Reason::AboveClaude)),
~~~

~~~ SW-B-NEW
        (w.run.join("elsewhere"), Some(Reason::AboveClaude)),
        (w.run.join("byname/.claude/w"), Some(Reason::Claude)),
        (w.run.join("byname2/.CLAUDE/w"), Some(Reason::Claude)),
        (w.run.join("byname/.claude"), Some(Reason::Claude)),
        (w.run.join("bylink/w"), Some(Reason::Claude)),
~~~

~~~ ER-APPEND
/// Passes each request on to the app's own program (pid `pid`) until one that ends the session has
/// passed; then that program is killed, and each later request goes to `other`, where a program
/// this app did not start answers. Answers the commands of those later requests.
fn front_then_stranger(r: &Run, pid: u32, other: PathBuf) -> std::thread::JoinHandle<Vec<String>> {
    let sock = sock_of(r);
    let real = sock.with_file_name("e.sock");
    std::fs::rename(&sock, &real).unwrap();
    let l = UnixListener::bind(&sock).unwrap();
    std::thread::spawn(move || {
        let mut later: Vec<String> = Vec::new();
        let mut ended = false;
        l.set_nonblocking(true).unwrap();
        let t0 = std::time::Instant::now();
        while t0.elapsed() < Duration::from_secs(8) {
            let Ok((mut c, _)) = l.accept() else {
                std::thread::sleep(Duration::from_millis(10));
                continue;
            };
            c.set_nonblocking(false).unwrap();
            let mut line = String::new();
            let _ = BufReader::new(&c).read_line(&mut line);
            let req: serde_json::Value = serde_json::from_str(&line).unwrap_or_default();
            if ended {
                later.push(req["cmd"].as_str().unwrap_or("").to_string());
            }
            let to = if ended { &other } else { &real };
            let mut d = UnixStream::connect(to).unwrap();
            d.write_all(line.as_bytes()).unwrap();
            let mut back = String::new();
            let _ = BufReader::new(&d).read_line(&mut back);
            if !ended && req["cmd"] == "end" {
                ended = true;
                kill(pid, "KILL");
                until("the program is gone", T, || !alive(pid));
            }
            let _ = c.write_all(back.as_bytes());
        }
        later
    })
}

/// e. End's restart over a program that is not the app's: the app's own program, not held, answers
/// End's requests and then goes, and a program this app did not start answers at its name when
/// the restart looks. Nothing is started, the not-ours line stands, and the restart's look reaches
/// that program; what it was sent after End is printed. No red control inside: the check's own
/// mutant, run in a changed copy of the source (the return after `found` answers false taken
/// out), turns e red: the line becomes `SessionOff`.
#[test]
fn sv_end_restart_over_a_program_not_ours() {
    let Some(bin) = bin_or_say("sv_end_restart_over_a_program_not_ours") else {
        return;
    };
    let r = Run::new(&bin, "ee");
    let (s, d) = waiting_reload(&r, "e");
    move_owner_off(&r, &s, "e");
    let (mut c, other) = stranger(&r);
    let (ino, _) = log_of(&r);
    let h = front_then_stranger(&r, d, other);
    s.session_end().expect("e: End");
    let line = s.line();
    let held = s.daemon_pid();
    let ino2 = log_of(&r).0;
    let later = h.join().unwrap();
    let q = s.quit();
    kill(c.id(), "TERM");
    let _ = c.wait();
    assert_eq!(line, Line::RunningOutsideUnchecked, "e: the line");
    assert_eq!(held, None, "e: none held");
    assert_eq!(ino2, ino, "e: coagentd.log was rotated: a program was started");
    assert!(
        !later.is_empty() && later.iter().all(|x| x == "status"),
        "e: sent to the program not ours: {later:?}"
    );
    assert_eq!(q, QuitOutcome::Exit, "e: Quit");
    println!("e: nothing started; line {line:?}; the program not ours was sent {later:?}");
}
~~~

**Why the new test is built this way [READ `tests/sv_end_restart.rs` at `H`; DR].** It uses the file's own helpers unchanged: `waiting_reload` (a session, an invitation, a reload put off to End; `:98-109`), `move_owner_off` (the owner moved off `Ours` while the app's program still runs; `:84-95`), `stranger` (a `coagentd` over `<run>/s`, which `move_owner_off` stopped and waited for; the check's probe started a second one on the same folder after `move_owner_off` and it answered [READ `<ev>/s_zz_qa_end.rs`, `<ev>/m_pe.log`]), `log_of`, `sock_of`, `kill`, `alive`, `until`, `T`. `front_then_stranger` is `front_until_end` (`:114-150`) with one difference: after `end` has passed, the requests go on to the stranger's own socket and their commands are kept, so the test can say what that program was sent. The stranger is stopped BEFORE the assertions, so a red run leaves none of its programs (the app's own is killed by the front). Every name it uses is in the file's `use` lines or `sv_support` [READ `:24-39`; `tests/sv_support/mod.rs` `kill` `:252`, `alive` `:241`, `until` `:268`, `bin_or_say` `:286`, `Run` `:86-195`]; `Line` and `QuitOutcome` are compared with `assert_eq!` elsewhere in the file (`:153`, `:237`). `sv_support` is NOT edited (ADDENDUM-2 section 5: three LINK-UI tests compile it). The new names and the scratch tag `ee` are not in the file (0 each [RAN]).
**What is not established, said where you act:** the appended Rust has NOT been compiled by anyone, and its layout after `cargo fmt` is not known (the drafter set every line in rustfmt's usual layout by reading; no line of it is over 100 characters [RAN]). The commands the front keeps after `end` (non-empty, `status` each) are an expectation of this order, not a measure: the check's probe did not count them. If that one assertion fails while the three before it hold, the narrowing (n) of Item 2 applies (Friday's answer 3), not a STOP. If it does not compile: fix the Rust inside the lines this round wrote only, keep every assertion, its message and their order (the one narrowing (n) of Item 2 excepted, and only there), the row texts of `SW-B-NEW`, the link of `SW-A-NEW`, the test's name and the helper's behaviour, and say in STATUS what you changed and why. A name not yet imported is written as a full path inside the new lines, never by editing a `use` line. A fix that needs any other change (an assertion or its message changed, dropped or moved; a row changed; a line of `H`'s files changed; `sv_support` edited): do not make it; `STOP Q6` with the compiler's first error and what a fix would need.
- Then, in `<wt>` with `<an3>/target-wt` (heavy: the slot rule first): `cargo fmt --manifest-path '<wt>/apps/desktop/Cargo.toml' -p coagent-app`, then `cargo fmt --manifest-path '<wt>/apps/desktop/Cargo.toml' --all --check` and `cargo clippy --manifest-path '<wt>/apps/desktop/Cargo.toml' --all-targets --locked -- -D warnings` (your README block's two [READ `README.md:125-126`]), each in its log. fmt may change the layout of the lines this round wrote only: quote `git -C '<wt>' diff --stat` (the two files) and show by the `difflib` step above that each file is still `H`'s file with lines inserted and none replaced or removed. A clippy report or compile error on a line this round wrote: the fix rule above, then the three again; the same report on the same line after a second fix: `STOP Q6`. A report on any other line or file: `STOP Q8`. The clippy log's proof is its `exit=0` line; plain clippy output does not print `Checking coagent-app` (the check's finding C5 [V:228, V:581]). Both clean: commit `T` (Commits, below).
- At `T`, record by program (its own log) the line numbers: `L_w` = the line of `tests/sv_work_folder.rs` holding `assert_eq!(w.ask(p), *want, "{}", p.display());` (exactly one such line; **106** before fmt [2R]); `L_e` = the line of `tests/sv_end_restart.rs` holding `assert_eq!(line, Line::RunningOutsideUnchecked, "e: the line");` (exactly one; **455** before fmt [2R]). If fmt moved them, the numbers at `T` are the ones that count.

## Item 2. The proofs (each in its own log, named in STATUS)
- (r) The root programs, once (heavy), from the `clean` copy below, made first: `mkdir <an3>/mut/clean` and `git -C '<wt>' archive T | tar -x -C <an3>/mut/clean` (write `T` in full), then `cargo build --manifest-path '<an3>/mut/clean/Cargo.toml' --locked -p coagent-daemon -p coagent-cli --bins` with `CARGO_TARGET_DIR='<an3>/root'` [your README block's line, READ `README.md:128`]. `<an3>/root/debug/coagentd` and `<an3>/root/debug/coagent` exist after it (quote `ls -la`). Every test run of this round uses them: no crate of the root workspace changes in this round (Scope proves it).
- (p) For `<m>` in `clean bm1 bm3`, in that order, one at a time: for `bm1` and `bm3`, `mkdir <an3>/mut/<m>` and `git -C '<wt>' archive T | tar -x -C <an3>/mut/<m>`. Each copy builds into its own EMPTY target `<an3>/mut/t-<m>`, so no file times need changing. For `bm1` and `bm3`, the mutant helper (`/usr/bin/python3 -B -I <an3>/helpers/mutant.py <m>`) edits by TEXT, never by line number, with the blocks of this file:
  - `bm1` (the check's BM-1, `<ev>/mut_diffs.txt` section `y2`): in `<an3>/mut/bm1/apps/desktop/src-tauri/src/service/workfolder.rs`, `BM1-OLD` → `BM1-NEW`. Prints: old before 1, new before 0, new after 1, old after 0.
  - `bm3` (the check's BM-3, section `y3`): in `<an3>/mut/bm3/apps/desktop/src-tauri/src/service/mod.rs`, `BM3-OLD` → `BM3-NEW`. Prints: 1, 0, 1, 0.
  (The counts before are over `H`'s files, which `T` does not change [RAN: 1 and 0 each, controls 2]. Each new text is the check's own edit, which compiled in its copies [V:390, V:399-400; READ `<ev>/mut_diffs.txt`]; `BM1-NEW` keeps `checks` used, so no unused-import warning follows.) The helper holds the four blocks' texts as read from this file, prints the four counts, and refuses (writes nothing, exit 1) if an old count before is not 1 or a new count before is not 0.

~~~ BM1-OLD
    if checks::forbidden(work, env).is_err() || claude.iter().any(|c| inside(c)) {
~~~

~~~ BM1-NEW
    let _ = checks::forbidden;
    if claude.iter().any(|c| inside(c)) {
~~~

~~~ BM3-OLD
                                if !self.found(st, s) {
                                    return Ok(done.ended);
                                }
~~~

~~~ BM3-NEW
                                let _ = self.found(st, s);
~~~

  Then the **tree comparer** (`/usr/bin/python3 -B -I <an3>/helpers/trees.py <an3>/mut/clean <an3>/mut/<m>`): it walks both trees with `os.walk(followlinks=False)`, compares each symbolic link by `os.readlink`, each file by its bytes, and the two path sets, and prints every path that differs and the number of links it compared. Required: exactly one path (`apps/desktop/src-tauri/src/service/workfolder.rs` for `bm1`, `apps/desktop/src-tauri/src/service/mod.rs` for `bm3`), and the three committed links compared equal (the repository commits three at `H`: `crates/coagent-daemon/tests/gate/common`, `crates/coagent-daemon/tests/gate/gate/gate_hostile`, `spikes/U6-configchange-block/raw/latest` [RAN `git ls-tree -r H`, mode 120000: 3]; `.gitattributes` at `H` holds `* text=auto eol=lf` and no `export-ignore` [READ]). Run the comparer once BEFORE the helper too: it must print no path. Then quote `diff -r -u --no-dereference <an3>/mut/clean/apps/desktop/src-tauri/src <an3>/mut/<m>/apps/desktop/src-tauri/src`: a record, not a grade (if the option is refused, quote the refusal and go on: the comparer decides).
  Then the run, in its own empty target (heavy; the slot rule first), with the test variables, in the start form with `<tree>` = `<an3>/mut/<m>`: `cargo test --manifest-path '<an3>/mut/<m>/apps/desktop/Cargo.toml' --locked <targets> -- --test-threads=1 --nocapture`, where `<targets>` is `--test sv_work_folder --test sv_end_restart` for `clean`, `--test sv_work_folder` for `bm1`, `--test sv_end_restart` for `bm3`. Void (the outcome table's first row): the log holds no line `Compiling coagent-app v0.0.1 (<an3>/mut/<m>/apps/desktop/src-tauri)` with `<an3>` written out (the check's form [V:227]). Quote every `panicked at` line with its file:line:column and the message that follows it, the `failures:` names and every `test result:` line. Then the left-over programs step.
  **Expected [DR from the code; the check measured the answer the first new row and the line of `e` rest on; the other three rows are [DR] (V:379, V:399-400, `<ev>/m_pe.log`, `<ev>/m_y3p.log`); the cells marked [DR*] nobody measured]:**

| `<m>` | `test result` lines | the failing check, at its named assertion | what it prints |
|---|---|---|---|
| `clean` | `sv_work_folder` 2 passed, 0 failed; `sv_end_restart` 7 passed, 0 failed | none | `e: nothing started; line RunningOutsideUnchecked; the program not ours was sent ["status"]` [DR*: the list may hold more than one `"status"`] |
| `bm1` | 1 passed, 1 failed | `sv_work_folder_rule` at `…tests/sv_work_folder.rs:<L_w>:9` | the path ending `/byname/.claude/w` (the first of the four rows in the table's order), `left: None`, `right: Some(Claude)` |
| `bm3` | 6 passed, 1 failed | `sv_end_restart_over_a_program_not_ours` at `…tests/sv_end_restart.rs:<L_e>:5` | `e: the line`, `left: SessionOff`, `right: RunningOutsideUnchecked` |

  (Why the others pass [DR]: `bm1` changes nothing for a folder that is, or lies in, `~/.claude` or `CLAUDE_CONFIG_DIR` by identity, which the file's other `Claude` rows use (lines 91-94 of the edited file [2R]); `bm3` changes nothing where the restart meets nothing, silence, or a program it adopts (rows a, c, d) [V:399-400: 21 and 14 tests green under them].) The column of `bm1`'s panic is 9 because the assertion stands inside the `for` loop at eight spaces [2R: the `for` at line 105 of the edited file, the assertion at 106, column 9]; `bm3`'s is 5. **The [DR*] cell is an expectation of this order, not a measure (the coordinator's ruling):** a `clean` print that differs from it while every check passes is written in STATUS as a correction of this order and is not a STOP. A check the table names that PASSES under its mutant is `STOP Q7`.

  **(n) The one narrowing (Friday's answer 3; not a STOP).** It applies only when `sv_end_restart_over_a_program_not_ours` fails at its assertion whose message begins `e: sent to the program not ours:`, in the `clean` run or in Closing (a), and the narrowing has not been made before; the three assertions before it (the line, none held, `coagentd.log`) have then passed, as they must for that panic to be reached. Then: (1) write in STATUS, as a correction of this order, the list that message printed (what the program not ours was sent); (2) in `<wt>`, one program step in its own log, replace `NARROW-OLD` by `NARROW-NEW` in `apps/desktop/src-tauri/tests/sv_end_restart.rs` with the block rule (old 1 and new 0 before, old 0 and new 1 after; by `difflib` the change is those four lines replaced by one, nothing else; if fmt changed nothing at `T` the file becomes **461** lines, **18 703** bytes, `58c6fb02f641466512e50c83c645fb22cb820b0c` [2R], else quote the figures it reaches); (3) fmt, the fmt check and clippy as in Item 1 (the target `<an3>/target-wt`, already built: not a heavy run); (4) commit `T2` (Commits) and record `L_e` again at it (**455** if fmt changed nothing [2R]). After a narrowing in Item 2, `T` means `T2` in every later step: Item 2 starts again at `clean`, in the new folder `<an3>/mut/clean2` with the target `<an3>/mut/t-clean2` (heavy), then `bm1` and `bm3` archived from `T2`; the root programs of (r) are reused (no root crate changes). After a narrowing in Closing (a), `T2` is a commit on top of `K` and the layout commit's re-proofs follow at it (Commits). What stays asserted is what the lane brief's line 60 orders for this case (a program answers: it goes through `found`, and nothing is started): the restart reached the program not ours (the narrowed assertion), and nothing started (the `coagentd.log` assertion, before it). The narrowed assertion red, or that assertion red again after a narrowing: `STOP Q7`.

~~~ NARROW-OLD
    assert!(
        !later.is_empty() && later.iter().all(|x| x == "status"),
        "e: sent to the program not ours: {later:?}"
    );
~~~

~~~ NARROW-NEW
    assert!(!later.is_empty(), "e: the restart did not reach the program not ours");
~~~

## Item 3. The words (the verdict's reason 1 and its Majors 4 to 7 [V:539-541, V:554-557]; one program step; its own log; after Item 2 is graded)
Replace in `<wt>` each OLD block by its NEW block (old count 1 and new count 0 before; old 0 and new 1 after), with the block rule:
- (w1) `apps/desktop/src-tauri/src/service/workfolder.rs`: `WF-OLD` → `WF-NEW` (the module doc, `H`'s lines 24-27). Read against the code: the launch file runs `cd -P -- '<ws>' || exit 1` and then compares `$(/bin/pwd -P)` with the literal `'<ws>'` it was written with, refusing on a difference [READ `src/launch/plan.rs:271-278`]; a link put in the folder's place gives another physical path and is refused (the check's row `sx`), a folder that is gone fails the `cd` (exit 1), and another real folder at the same path gives the same physical path and passes (the check's row `sx-real`, the stand-in ran in it) [V:311-314, V:539]. The words are the check's "fix in words" [V:541], inserted after "which refuses".
- (w2, Major 4) `apps/desktop/src-tauri/src/service/uninstall.rs`: `UN-OLD` → `UN-NEW` (line 86, the words of `UninstallError::Data`). **Chosen: a second sentence for condition (i), which changes no signature;** naming the real folder would put a path into `UninstallError` (a `Copy` enum of unit variants [READ `:40-64`]) and change its shape and the tests that compare it (`tests/sv_uninstall_data.rs:224`, `:241`, `:279`). Read against the code, mode by mode: `move_data` answers `Data` (i) when the CoAgent folder is not `<home>/Library/Application Support/CoAgent`, (ii) when something runs, (iii) when the folder is not a real folder of the owner, or when the one rename fails [READ `:179-194`]; the CoAgent folder is the parent of the data folder, which is `<HOME>/Library/Application Support/CoAgent/data` unless `COAGENT_APP_DATA_DIR` names another [READ `src/service/daemon.rs:41-58`, `src/client.rs:316-334`]. In (ii), (iii) and a failed rename the folder is at the usual place and the first sentence stands; in (i) it is where `COAGENT_APP_DATA_DIR` put it, and the second sentence says so; nothing of it moved in any mode [DR]. Row o prints the words and compares none of them (`tests/sv_uninstall_data.rs:224-229`): no test changes. The first sentence is kept byte for byte (the brief fixed its words, :93; the check's C2 [V:578]).
- (w3, Major 7) `apps/desktop/src-tauri/src/launch/plan.rs`: `PL-OLD` → `PL-NEW` (line 215 becomes 215-217, in the doc of `MAC_REMOVE`). Read against the check's run: with `LC_ALL=C` dropped, the names this shell lists before the byte were still removed, the ones after it were not [V:501, V:557; `<ev>/diag9.txt` READ: `ANTHROPIC_UP` listed after the byte passed, `anthropic_x` listed before it did not]. The check's fix words ("the names after it would not be removed") are false for three names, so the order adds their exception: `CLAUDE_CONFIG_DIR`, `CLAUDECODE` and `CLAUDE_CODE_ENTRYPOINT` written in capitals are removed whatever the list holds, by the fixed `-u` of `MAC_REMOVE`'s last line (`exec /usr/bin/env -u CLAUDE_CONFIG_DIR -u CLAUDECODE -u CLAUDE_CODE_ENTRYPOINT "$@" `, `plan.rs:222` [READ]); `NEVER_PASS` holds exactly those three (`plan.rs:111` [READ]). The name whose own value holds the byte is not spoken of (nobody measured it). The doc only: `MAC_REMOVE`'s value, `MAC_MOVED_LINE`, `never_passed`, `NEVER_PASS`, `NEVER_PASS_PREFIX`, `PC_PASS`, `pc_env`, `pc_version_env` and `pass_list` stay byte-equal (Closing (b)).
- (w4, Major 5) `apps/desktop/README.md`: `RM81-OLD` → `RM81-NEW` (line 81): the list of refused folders names the `.claude` rule, and "Folders are compared by what they are on the disk, not by how their names are written." becomes "Folders are also compared by what they are on the disk, so the same folder written in another letter case, or reached through a link in a folder above it, is refused as well.": it says what the identity compare does and claims no exclusivity. Read against the code: a folder named `.claude` in any letter case, and any folder inside one, is refused by `checks::forbidden` at `workfolder.rs:172` (the paragraph begins "On the Mac", where `refused` applies [READ `workfolder.rs:134-136`]); the other classes compare identities on the real path, so another letter case or a link in a folder above a refused folder is refused too [READ `:103-124`, `:143-177`; V:371-378, V:384-385]. The new sentence claims nothing about text compares beyond that: `checks::forbidden` also compares every spelling of the path, letter case folded, with `~/.claude`, `~/.claude.json` and `CLAUDE_CONFIG_DIR` [READ `checks.rs:252-283`], which refuses MORE (on a disk that tells letter cases apart, a different folder whose path differs from `CLAUDE_CONFIG_DIR`'s only in letter case is refused by text [DR]). That corner is why the drafter's "Apart from that rule by name, folders are compared by what they are on the disk" was changed (it implied the name rule was the only text compare), and why "another spelling of a refused folder" became the two spellings the check measured (rows `link-home`, `link-claude`, `link-coagent`, `case-home`, `case-cfg` [V:376-385]); a data-disk spelling of a system folder was measured by nobody.
- (w5, Major 6) `apps/desktop/README.md`: `RM87-OLD` → `RM87-NEW` (line 87): the two cases where a refusal is not that one line. Read against the code and the check's run: `cd -P -- '<ws>' || exit 1` [READ `plan.rs:272-274`] leaves the shell's own `cd` message when the folder cannot be entered; with a function named `echo` in the environment, this Mac's `/bin/sh` (bash 3.2) runs the function in place of the `echo` builtin, and the check's row refused with exit 1 and no words [V:289, V:321, V:481, V:556]. "The app has answered by then that a window was opened." is the old sentence's last clause, now its own sentence. The parenthesis is Friday's answer 7: "on this Mac", the check's measured fact (`/bin/sh` is `/bin/bash` 3.2 [V:14, V:289]); ADDENDUM-1 2.0 says another Mac may point `/bin/sh` elsewhere.

~~~ WF-OLD
//! What remains: a folder swapped between this check and the daemon's start is not caught. A swap
//! between Start Claude's check and Terminal's `cd` is caught by the launch file, which refuses; a
//! swap after the file's compare and before Claude Code starts is not caught: Claude Code keeps the
//! folder it was started in.
~~~

~~~ WF-NEW
//! What remains: a folder swapped between this check and the daemon's start is not caught. A swap
//! between Start Claude's check and Terminal's `cd` is caught by the launch file, which refuses
//! when the folder's real path is no longer the saved one; another real folder put at the same path
//! passes; a swap after the file's compare and before Claude Code starts is not caught: Claude Code
//! keeps the folder it was started in.
~~~

~~~ UN-OLD
            UninstallError::Data => "CoAgent is in the Trash, but your data folder was kept: it is in Library/Application Support/CoAgent in your home folder, and you can drag it to the Trash yourself",
~~~

~~~ UN-NEW
            UninstallError::Data => "CoAgent is in the Trash, but your data folder was kept: it is in Library/Application Support/CoAgent in your home folder, and you can drag it to the Trash yourself. If COAGENT_APP_DATA_DIR names a data folder elsewhere, the folder kept is instead the one that holds that data folder",
~~~

~~~ PL-OLD
/// in another, one byte above 0x7F in any value would stop the list and nothing would be removed.
~~~

~~~ PL-NEW
/// in another, one byte above 0x7F in any value would stop the list, and the names this shell
/// lists after it would not be removed (the three of [`NEVER_PASS`] written in capitals excepted:
/// the last line's own `-u` removes them).
~~~

~~~ RM81-OLD
On the Mac the app starts CoAgent's program only over a work folder it accepts (`service/workfolder.rs`). Refused: a folder that does not exist or is a link; your home folder; CoAgent's own folder; a Claude Code settings folder (`~/.claude`, and `CLAUDE_CONFIG_DIR` when it is set); a folder inside the last two, or one that holds any of the three; and the system folders `/`, `/System`, `/usr`, `/bin`, `/sbin`, `/etc`, `/Library`, `/private`, `/Applications`, `/Users` and `/Volumes` themselves (not a folder inside them). Folders are compared by what they are on the disk, not by how their names are written. Screen 3 saves a refused folder without saying so: CoAgent's program is then stopped and not started again (during a session, at its end), with a line that sends you back to screen 3, until a folder it accepts is saved. A program that already runs over such a folder is still the app's own: it can be ended and stopped. A folder swapped between this check and the program's start is not caught.
~~~

~~~ RM81-NEW
On the Mac the app starts CoAgent's program only over a work folder it accepts (`service/workfolder.rs`). Refused: a folder that does not exist or is a link; your home folder; CoAgent's own folder; a Claude Code settings folder (`~/.claude`, and `CLAUDE_CONFIG_DIR` when it is set); a folder inside the last two, or one that holds any of the three; any folder named `.claude`, in any letter case, and any folder inside one; and the system folders `/`, `/System`, `/usr`, `/bin`, `/sbin`, `/etc`, `/Library`, `/private`, `/Applications`, `/Users` and `/Volumes` themselves (not a folder inside them). Folders are also compared by what they are on the disk, so the same folder written in another letter case, or reached through a link in a folder above it, is refused as well. Screen 3 saves a refused folder without saying so: CoAgent's program is then stopped and not started again (during a session, at its end), with a line that sends you back to screen 3, until a folder it accepts is saved. A program that already runs over such a folder is still the app's own: it can be ended and stopped. A folder swapped between this check and the program's start is not caught.
~~~

~~~ RM87-OLD
On the Mac the window runs a small file, `<CoAgent>/launch/start-claude.command`, rewritten at a start whenever it is not exactly what this start would write. The launch file removes `CLAUDE_CONFIG_DIR`, `CLAUDECODE` and `CLAUDE_CODE_ENTRYPOINT` in any letter case, and every variable whose name begins `ANTHROPIC_` in any letter case. It refuses to start when such a name holds a line break or byte 1. It also refuses when the folder it entered is not, by its real path, the work folder CoAgent checked. Each refusal is one line in the window beginning "CoAgent did not start Claude Code"; the app has answered by then that a window was opened.
~~~

~~~ RM87-NEW
On the Mac the window runs a small file, `<CoAgent>/launch/start-claude.command`, rewritten at a start whenever it is not exactly what this start would write. The launch file removes `CLAUDE_CONFIG_DIR`, `CLAUDECODE` and `CLAUDE_CODE_ENTRYPOINT` in any letter case, and every variable whose name begins `ANTHROPIC_` in any letter case. It refuses to start when such a name holds a line break or byte 1. It also refuses when the folder it entered is not, by its real path, the work folder CoAgent checked. Each refusal is one line in the window beginning "CoAgent did not start Claude Code", with two exceptions: a work folder that can no longer be entered ends with the shell's own message instead, and a function named `echo` in your environment (on this Mac `/bin/sh` is bash, which takes functions from it) prints what it likes in that line's place, or nothing. The app has answered by then that a window was opened.
~~~

  **Who quotes the old sentences (grep at `H`, the whole tree, case ignored [RAN by `git grep -n -i -F` at `H`, between the drafter's `date` reads 14:02:10 and 14:10:28; each phrase's own hit is its positive control]):** "in your home folder, and you can drag it" and "your data folder was kept": `service/uninstall.rs:86` alone; "compared by what they are on the disk" and "not by how their names are written": `README.md:81` alone; "Each refusal is one line": `README.md:87` alone; "nothing would be removed": `launch/plan.rs:215` and `docs/AUDIT.md:450` (another sentence, about the seal's `NothingToSeal`: untouched); "is caught by the launch file": `README.md:91` (it already names the exception: untouched [V:484]) and `workfolder.rs:25`. No test, pinned text or byte proof quotes any of them: `UninstallError::Data` is compared as a value (`tests/sv_uninstall_data.rs:224`, `:241`, `:279`) and printed once (`:226-229`); no test holds its words (the phrase grep above). **None of the five is a PINNED text** under your orders (the pins are brief section 5 with ADDENDUM-2 section 5 and ADDENDUM-1's `TRUST_TEXT`, `MAC_REMOVE`, `MAC_MOVED_LINE` and the two `ln_` literals), so no pin changes.
  **The scans the new words meet [RAN over the new text: 0 each].** Under `src-tauri/src/`, `as_client_has_six_commands` refuses a quoted or back-quoted `send`, `inbox_read`, `inbox_ack`, `wait`, `gate` anywhere, comments included [READ `tests/as_client_has_six_commands.rs` step 4, `tests/as_scan/mod.rs:81-88`], and `remove_`, `create_dir`, `std::process`, `Command::new` outside their folders (step 7); `as_short_code_is_inert` refuses its needles lower-cased [READ `:236-262`]; `ln_no_skip_option` refuses its nine words in `launch/` [READ `:10-20`]. The new words hold none of them [2R: every needle named, lower-cased, over `WF-NEW`, `UN-NEW` and `PL-NEW`: 0; control: `` `cd` `` counts in `workfolder.rs` at `H`].
  Proofs of the edit [2R, as Item 1]: `workfolder.rs` **180** lines, **6 529** bytes, blob **`39472302440e6116033b7e0a7e38fff3e86cd195`**; `uninstall.rs` **255**, **10 029**, **`d011ca7e942ab1afe86801e2df9ba80cd7367046`**; `plan.rs` **418**, **17 178**, **`2cb17fb6323f8c8e245c7159cb01b1476044ba7d`**; `README.md` **165**, **15 945**, **`e9355dddceac3cd8f02d83c2b2543e7153e48612`**. By `difflib` against `H`: `workfolder.rs` lines 25-27 replaced by 25-28; `uninstall.rs` line 86 replaced; `plan.rs` line 215 replaced by 215-217; `README.md` lines 81 and 87 replaced; nothing else [2R]. `BM1-OLD` still counts 1 in the new `workfolder.rs`, now at line 173 [RAN]. Unlike: restore the four files from `T` (`git -C '<wt>' show "${T}:<path>" > '<wt>/<path>'`), make the edit once more; unlike again: `STOP Q6` with both values. Then `cargo fmt --manifest-path '<wt>/apps/desktop/Cargo.toml' --all --check` in its log (the three `.rs` changes are doc and string lines [DR]: no layout change expected; a report on a line this round wrote: the fix rule, as words: keep the words, change only where a line breaks; a report on any other line: `STOP Q8`); then commit `W` (Commits). Clippy for these lines runs in Closing (a).

## Item 4. BACKLOG (append only, after `H`'s bytes; one program step; its own log)
Append `BL-APPEND`, byte for byte, by the block rule, after `H`'s file (which ends with a newline [RAN]). It is the coordinator's word (b): one entry listing the check's Minor "by the service's record" and its Notes, each as the check gives it [V:562, V:566-573; V:494, V:498, V:508].

~~~ BL-APPEND
- [ ] desktop app (lane APP-NOTES): the first independent check's Notes and one Minor, left for a later round
  - Where: `apps/desktop/src-tauri/src/launch/mod.rs` `program_folder` and README "Start Claude with CoAgent"; `service/mod.rs` `mac_start_args`, `nothing_runs` and Start session's 8b; `service/uninstall.rs` (module doc, `move_data`); `service/workfolder.rs` (module doc); `service/state.rs` (`WorkFolderMissing`); `launch/mod.rs` `work_folder_part_of`; `tests/ln_mac_names.rs` row N9
  - Symptom: (1) Start Claude compares the saved work folder with the service's record of its program, not with the program that answers; a record whose write failed is logged and the start goes on, so an older record can answer for a newer program (no input shown). (2) No row reaches the uninstall's data step while a program answers, or its condition (iii) there; no row reaches Start session's 8b arm that keeps a program it has adopted. (3) Row N9's red control fires on `ANTHROPIC_UP` alone: the shell lists variables in its own order, so `anthropic_x` can come before the kept name with the byte. (4) The module doc of `workfolder.rs` says the comparison is not by text two lines after the rule by name. (5) One start reads `settings.json` twice; a Save between the two could check one folder and start over the other (not shown). (6) `~/Library/LaunchAgents` itself is accepted as a work folder. (7) The public `work_folder_part_of` applies the real-path rule and not the folder classes. (8) After an `OtherDisk` error `launch/` is already in the Trash; the doc says so for `Data` alone. (9) The `WorkFolderMissing` line does not name the `.claude` name rule. (10) The mutant that drops the app's held-relay leg of `nothing_runs` is equivalent today: the relay is set from Start session and the relay watcher, both shut once the uninstall has marked the service done.
  - Why deferred: the coordinator's ruling for the fix round after the check: its closed fix list and four sentences, nothing else
  - Discovered: 2026-12-12, the first independent check of lane APP-NOTES
~~~

  Proofs (the append itself is UNRUN; computed as Item 1 [RAN]): `BACKLOG.md` **2 476** lines, **467 645** bytes, `hash-object` **`f0b17601bfd1beedaf93e8c32d76cfc5e956a738`**; `H`'s file (2 471 lines, 465 569 bytes, blob `b09bc7c4d68d2cd8ce040c109bef84a05313c052`) a byte prefix (`head -c 465569` of the file to `<an3>/p0/bl_head.bin`, `cmp` with `git -C '<wt>' cat-file blob "${H}:BACKLOG.md"` written to `<an3>/p0/H_BACKLOG.md`: silent); the appended part **2 076** bytes, 5 lines, blob `c7477495c9be9b7528e91dbf704f4437016f52ad` (`git hash-object --no-filters` of `tail -c +465570` of the file written to `<an3>/p0/block.bin`); none of never, every, only, always in it (by `\b` regex, case ignored; control: `only` found in `H`'s last 3 000 bytes [RAN]). Unlike: restore `H`'s blob (`git -C '<wt>' cat-file blob "${H}:BACKLOG.md" > '<wt>/BACKLOG.md'`, `<wt>` written out), append once more; unlike again: `STOP Q6`. Then commit `K` (Commits).

## (p0-after), at `N3` (its own log)
By the P0 helper over `git show "${N3}:…"`, with controls: `BM1-OLD` 1 (at line 173) and `BM3-OLD` 1 (at line 1505), so the next check can re-apply both mutants by text; `fn sv_end_restart_over_a_program_not_ours` 1; `#[test]` 7 in `sv_end_restart.rs` and 2 in `sv_work_folder.rs`; `byname` 6 and `bylink` 2 in `sv_work_folder.rs`; `NARROW-OLD` 1 and `NARROW-NEW` 0, or (after a narrowing) 0 and 1 [2R over the edited text].

## Scope (after `N3`, by program, each with a control; one log)
- `git -C '<wt>' diff --name-only H N3` is exactly these 7 paths: `BACKLOG.md`, `apps/desktop/README.md`, `apps/desktop/src-tauri/src/launch/plan.rs`, `apps/desktop/src-tauri/src/service/uninstall.rs`, `apps/desktop/src-tauri/src/service/workfolder.rs`, `apps/desktop/src-tauri/tests/sv_end_restart.rs`, `apps/desktop/src-tauri/tests/sv_work_folder.rs`; `H T` exactly the two tests (with a narrowing in Item 2, `T` is `T2`, and `T1 T2`, from the first test commit `T1`, is exactly `apps/desktop/src-tauri/tests/sv_end_restart.rs`); `T W` exactly the four words files; `W K` exactly `BACKLOG.md`; `K N3` empty, or exactly the test file(s) of a layout commit or of a narrowing made in Closing (a). Control: the same comparison with one name dropped from the list is caught.
- At `N3`, `git rev-parse "${N3}:<path>"` equals the blob of Item 3 and Item 4 for `workfolder.rs`, `uninstall.rs`, `plan.rs`, `README.md` and `BACKLOG.md`; for the two test files, the blob of Item 1 (of the narrowing (n), for `sv_end_restart.rs`, after one), or (if fmt changed them) the `difflib` step shows `H`'s file with lines inserted only (after a narrowing: inserted, and the four `NARROW-OLD` lines replaced by `NARROW-NEW`). Control: `H`'s blob of `workfolder.rs` is not the new one.
- Blob and tree ids equal at `H` and `N3` (`git rev-parse <sha>:<path>`), with the control that `apps/desktop/src-tauri/src/service/workfolder.rs` differs [RAN at `H`]: `apps/desktop/src-tauri/src/service/mod.rs` `dc30d65ba6f58aacb7ee46e9ec6817b9e65b3a3b`, `apps/desktop/src-tauri/src/service/state.rs` `ac3b10f82cc91611b5c37d287d499d5cd30d1332`, `apps/desktop/src-tauri/src/launch/mod.rs` `e4676f4b171cf8d4a3c2cd2bc2db69dd0b96a1f1`, `apps/desktop/src-tauri/src/launch/words.rs` `e5bc1702bb1d246791d99fbec0f10b83f9b26b3f`, `apps/desktop/src-tauri/tests/sv_support/mod.rs` `424b97d885594d40dda69ecd03ca57f09c96b6d4`, `apps/desktop/src-tauri/tests/ln_mac_script.rs` `68791bf60479afa2161c1034b8433fec92ba3ec8`, `apps/desktop/src-tauri/tests/ln_mac_start_standin.rs` `eb2f76aa44430a1a67e0fcd1de62f6b0dda77bbf`, `apps/desktop/src-tauri/tests/ln_mac_names.rs` `38ef2762932cc5b98aa068dccd2e3734ea1bfef1`, `apps/desktop/src-tauri/windows/hooks.nsh` `1d46b81c5ab0d835c2198077e2a99bced4bee700`, `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs` `8010dde145e70c81a607f0335f4626a30438649d`, `apps/desktop/ui/claude.js` `d0cdd16a03ab1c811e5019e4a9a2757470a99330`, `apps/desktop/src-tauri/build.rs` `d860e1e6a7cac333c3cc0bc9cb67faf286b07d69`, `apps/desktop/Cargo.toml` `86cc896365e8a16babd671f7b107136ed0e71f2d`, `apps/desktop/Cargo.lock` `33ff7ae89e5f8dedcdc8dee918bce0ff87907555`, `apps/desktop/src-tauri/Cargo.toml` `1e94f3b01f50067f3c60524d1832ed1bb5cdeb73`, `Cargo.toml` `874bdf7469718c4c15583ad7063370012ca358a0`, `Cargo.lock` `bc4b0a864edbca0f763da1838da451211afc7fcd`, `scripts` (tree) `a46e4224d1b71ee4e494771c66f7c1967c5a0b0d`.
- `H`'s `sv_end_restart.rs` (15 282 bytes) and `H`'s `BACKLOG.md` (465 569 bytes) are byte prefixes of `N3`'s; control: each with its first byte flipped is not [2R: `H`'s two figures as named].

## Closing (before READY; each in its own log at `N3`; heavy runs under the slot rule)
- (a) Your README block WHOLE, once, from a clean `git archive` of `N3` into `<an3>/n3` (the brief's section 5 and your F1 form, STATUS :211-212), with `<folder>` = `an3-<6 hex>/n3` (13 characters, under the README's 16): `CARGO_TARGET_DIR='<an3>/n3/app'` for build, fmt check, clippy and test; `CARGO_TARGET_DIR='<an3>/n3/root'` for the root programs; `COAGENT_TEST_BIN_DIR='<an3>/n3/root/debug' COAGENT_TEST_SCRATCH='<an3>/n3/it'` (29 bytes) for the test; each of the five commands of `README.md:124-130` [READ] in the start form with `<tree>` = `<an3>/n3`, in its own log, its archive line and `rev-parse N3` printed. The log of the build holds `Compiling coagent-app v0.0.1 (<an3>/n3/apps/desktop/src-tauri)`. Expected [DR]: every `exit=0`; the test log **75** `test result:` lines, **186 passed, 0 failed, 0 ignored** (the check's 75 / 185 / 0 at `H` [V:219], plus the one new test; the four rows sit inside `sv_work_folder_rule`, which is one test); the two tests not run as at `H` (`ln_spawn_pc_console`, `pr_make_plugin_live` [V:229]); `wz_page` and `lk_page` ok with your `node` (STATUS 0.2). Counting rule: every `test result:` line of the log [V:226]. The `rand_core` unused-workspace-dependency warning is known and not a failure [V:231]. Then the left-over programs step.
- (b) Pins and scope of your orders at `N3`, each with its control: your brief's scope check and forbidden check as your F1 ran them (STATUS :221: 0 names, controls 25 and 55), over `M...N3`; the R9 four-line check (STATUS :223-229); by `difflib`, `plan.rs` at `N3` differs from `H`'s in the one place of (w3) only, so `MAC_REMOVE`'s value, `MAC_MOVED_LINE`, `never_passed`, `NEVER_PASS`, `NEVER_PASS_PREFIX`, `PC_PASS`, `pc_env`, `pc_version_env` and `pass_list` are byte-equal to `H`'s (the check's (D) list [V:179-186]); `TRUST_TEXT`, `NO_WORK_FOLDER_TEXT`, `ADDON_ABSENT_TEXT`, `service/mod.rs`'s line-8 phrase and `cmd_end` doc line, `work_folder_part_of`'s signature, `sv_support`, `claude.js` are in files whose ids Scope showed equal.
- (c) The names scan of your brief's section 6 over the 7 paths of Scope (whole files) and the messages of `T`, `W`, `K` and any layout commit, with its planted control, as your F1 ran it (STATUS :222); a hit on a line byte-identical to one at `H`, or on your tool's `Co-Authored-By:` trailer: report it as such; any other hit: `STOP Q6` with file and line number, not the text. The words review over the lines this round added (`git diff H N3`, `+` lines): never, every, only, always, each hit read against what it speaks of. Expected [2R, `\b` regex, case ignored, over the blocks of this file; control: `only` 4 times in `H`'s last 3 000 bytes of `BACKLOG.md`]: two hits, both words of `H`'s own on the two README lines this round rewrites whole: `only` in line 81 ("starts CoAgent's program only over a work folder it accepts") and `every` in line 87 ("every variable whose name begins"); none in the words this round wrote (the drafter's note said 0 for the added text: true of the new words, not of the `+` lines).
- (d) STATUS: every item DONE with its commit (Item 1 `T`, Item 2 the three runs, Item 3 `W`, Item 4 `K`); every statement tagged READ, RAN, REASONED or UNVERIFIED; one UNVERIFIED list (the `clean` print of `e`, marked TRUE or FALSE by Item 2; the one-thread log layout; the owner's real launch, which stays a LANDING CONDITION and is not part of this round [V:518]; the wizard's two "Saved" sentences, which stay for the wizard's round [V:584]); NOT DONE; STOPs; one MERGE-IN NOTE line: `UninstallError::Data`'s words gained a second sentence (its shape is unchanged).

## Commits
New commits only, on top of `H`; messages name no person and no seat: Item 1 (`T`, called `T1` once a narrowing follows), `Service tests: the .claude name rule (two letter cases, the folder itself, through a link); End's restart over a program that is not the app's`; the narrowing (n), if made (`T2`), `Service tests: e asserts that End's restart reached the program not ours, not what it was sent`; Item 3 (`W`), `Words: the launch file's compare, the uninstall's data words, the .claude rule and the two refusals without the line in the README, the locale doc`; Item 4 (`K`), `BACKLOG: the first check's Notes and one Minor of lane APP-NOTES`. Your tool's `Co-Authored-By:` trailer may stand under each. If Closing (a)'s fmt or clippy makes you change a file this round wrote, or Closing (a) meets the narrowing (n): one more commit (`Layout of this round's lines`, or the narrowing's message) on top of `K` (it is `N3`), then the `L` lines, Item 2's three runs and (p0-after) again at that commit (reading `T` as it), then Scope and Closing (a) and (b) again at it (once; a second such change: `STOP Q6`); Scope keeps `T`, `W` and `K` as committed.

## What each result means (exactly one row applies: the first that matches, read from the top; every cell is one sentence)
| step | result | what you do |
|---|---|---|
| any run | its log void (the `rev-parse` not the commit named, a line between the porcelain and `porcelain-end`, no `exit=` line, or Item 2's void line missing) | clear the cause and make the run once more, and if it is void again write `STOP Q6` with both logs. |
| any heavy run | a disk below its floor | write `STOP Q-DISK: <disk> <n> GiB, below <floor>` and start nothing. |
| any heavy run | a 1-minute load at 8.00 or above | wait 5 minutes, write the wait in STATUS, and read again. |
| any heavy run | a Claude Code settings checksum changed | write `STOP Q6` with both values and start nothing more. |
| A0 | the chosen `<an3>` name is in the `ls` | choose another 6 hex, say so, and make A0 again. |
| A0 | the links and `rustc -V` as named | go to A1. |
| A0 | a link not as named, or `rustc -V` other than named | write `STOP Q6` with the lines quoted. |
| A1 | origin `app-notes` or `HEAD` not `H`, the branch not `app-notes`, or the upstream check printing an upstream | write `STOP Q5: <what differs>`. |
| A1 | the above as named and a porcelain line | write `STOP Q5: the worktree is not clean (quoted)`. |
| A1 | the above as named and no porcelain line, whatever `main` reads | write `main`'s SHA in STATUS, saying whether it is `M`, and go to P0. |
| P0 | every count as named and every control 2 | go to Item 1. |
| P0 | a count other than named, or a control not 2 | write `STOP Q6` with the count. |
| Item 1, edit | every count and figure as named | run fmt, the fmt check and clippy. |
| Item 1, edit | a figure unlike, the first time | restore the file from `H` and make the edit once more. |
| Item 1, edit | a figure unlike, the second time | write `STOP Q6` with both values. |
| Item 1, fmt/clippy | an error or report on a line this round did not write, or in another file | write `STOP Q8` with the line and the report. |
| Item 1, fmt/clippy | a fix the rule forbids, or the same report on the same line after a second fix | write `STOP Q6` with the first error and what a fix would need. |
| Item 1, fmt/clippy | a compile error or clippy report on a line this round wrote that the fix rule can mend | mend it under the fix rule, say what changed, and run fmt, the fmt check and clippy again. |
| Item 1, fmt/clippy | fmt changed only lines this round wrote, and the fmt check and clippy are clean | commit `T` and record the lines. |
| Item 1, lines | exactly one `L_w` line and one `L_e` line | go to Item 2. |
| Item 1, lines | anything else | write `STOP Q6` with the lines. |
| Item 2, (r) | a build error | write `STOP Q8` with the first error. |
| Item 2, (r) | `exit=0` and both programs there | go to `clean`. |
| Item 2, each `<m>` | the helper refuses, or its printed counts are not as named | write `STOP Q6` with its prints. |
| Item 2, each `<m>` | the comparer before the helper prints a path, or after it prints any path but the one named, or compares fewer than three links | write `STOP Q6` with its prints. |
| Item 2, each `<m>` | the copy does not compile | write `STOP Q6` with the compiler's first error if it is in a line this round wrote or in the mutant's line, and `STOP Q8` otherwise. |
| Item 2, any run | a `coagentd` or `coagent` pid still listed after its `TERM` | send `/bin/kill -KILL <pid>` once and list again, and if it is still listed write `STOP Q8` with both listings. |
| Item 2, `clean` | a test of `H` fails (any but `sv_end_restart_over_a_program_not_ours`) | run it once more alone (`--test <its target> -- --exact <name> --test-threads=1 --nocapture`) in the same copy and target, in its own log, and if it then passes write both and go on, otherwise write `STOP Q8` with both logs. |
| Item 2, `clean` | the new test fails at `e: sent to the program not ours`, no narrowing made before | write what it was sent in STATUS as a correction of this order and make the narrowing (n), which is not a STOP. |
| Item 2, `clean` | the narrowed assertion fails, or the new test fails at `e: sent to the program not ours` after a narrowing | write `STOP Q7` with both logs. |
| Item 2, `clean` | a new check fails at any other place (the new test, or `sv_work_folder_rule` at a row this round added) | run that test once more alone in the same copy and target, in its own log, and if it then passes write both results in STATUS and go on, otherwise write `STOP Q7` with both logs and change no row. |
| Item 2, `clean` | both targets as the table's row, whatever `e` printed | write `e`'s print in STATUS (a correction of this order where it differs from the [DR*] cell, not a STOP) and go to `bm1`. |
| Item 2, each mutant | the check its row names PASSES (the mutant not killed by it) | write `STOP Q7: <m> not killed by <test>` with the log. |
| Item 2, each mutant | the check its row names fails at another line, or a test its row does not name fails | run that test once more alone in the same copy and target, in its own log, and if it then gives its row's result write both in STATUS and go on, otherwise write `STOP Q7` with both logs. |
| Item 2, each mutant | the check its row names fails at its named line, and the others pass | quote it, write the message seen in STATUS (where it differs from the table's last cell, as a correction of this order, not a STOP), and go to the next `<m>` (after `bm3`: Item 3). |
| Item 3 | every count and figure as named, and the fmt check clean | commit `W` and go to Item 4. |
| Item 3 | a figure unlike, the first time | restore the four files from `T` and make the edit once more. |
| Item 3 | a figure unlike, the second time, or an fmt report on a line this round wrote that the fix rule cannot mend | write `STOP Q6` with both values or the report. |
| Item 3 | an fmt report on a line this round did not write | write `STOP Q8` with the report. |
| Item 4 | the figures as named | commit `K` and go to (p0-after). |
| Item 4 | a figure unlike, the first time | restore `H`'s blob and append once more. |
| Item 4 | a figure unlike, the second time | write `STOP Q6` with both values. |
| (p0-after) | every count as named | go to Scope. |
| (p0-after) | a count other than named | write `STOP Q6` with it. |
| Scope | every list, id and prefix as named, each control firing | go to Closing. |
| Scope | anything unlike, or a control silent | write `STOP Q6` naming it. |
| (a) | a build error | write `STOP Q6` if its first error is in a line this round wrote and `STOP Q8` otherwise, with the error. |
| (a) | fmt or clippy reports a line this round wrote | fix it under the fix rule and make the layout commit with its re-proofs (Commits). |
| (a) | fmt or clippy reports any other line | write `STOP Q8` with the report. |
| (a) | the new test fails at `e: sent to the program not ours`, no narrowing made before | write what it was sent in STATUS, make the narrowing (n) as a commit on top of `K`, and make the layout commit's re-proofs at it (Commits). |
| (a) | a failing test | run it once more alone (`--exact`, in the same copy, target and variables), and if it then passes write both and go on, otherwise write `STOP Q8` with its name and both logs (`STOP Q7` if it is a check this round added). |
| (a) | every `exit=0`, 75 lines, 186/0/0 (the added rows sit inside one test) | go to (b). |
| (a) | no failing test and a count other than named | write both counts in STATUS as a correction of this order and go to (b). |
| (b) | anything unlike, or a control silent | write `STOP Q6` naming it. |
| (b) | as named, controls firing | go to (c). |
| (c) | a hit not explained, or a control silent | write `STOP Q6` with file and line number. |
| (c) | every hit explained as named, controls firing | write (d), then go to Final. |
| Final | the push refused, the read-back's `app-notes` not `N3`, or the upstream check printing an upstream | write `STOP Q6` with the lines quoted, and never force. |
| Final | the push accepted and the read-back's `app-notes` is `N3`, whatever `main` reads | write `main`'s SHA as read (and whether it is `M`), then the closing lines. |

## What this round does NOT do
- No product line but the four sentences of Item 3 (`workfolder.rs` module doc, `uninstall.rs:86`'s string, `plan.rs:215`'s doc, `README.md:81` and `:87`); no `remove_*`, no red control inside a test, no edit of `sv_support`, of any `ln_`, `as_`, `pk_`, `pr_`, `wz_`, `lk_` test, or of any other `sv_` test but the two named.
- No fetch and no merge of `main`, whatever it reads (departure 2); no `--nocapture` whole run and no licence loop (departure 5).
- The check's Minors and Notes stay OUT OF THE ROUND, under the coordinator's two words; the three test lines with `remove_file` stand; `workfolder.rs:16` ("never by text") and `state.rs:78`'s line stay as written (BACKLOG (4) and (9)).
- The owner's one real launch at the Mac stays a LANDING CONDITION [V:516-518]: no seat starts it, and it is not part of this round. The wizard's "Saved" sentences [V:584] stay for the wizard's round.
- Your STATUS lines of the earlier rounds stay as written.

## Final
Push `app-notes` only, new commits on top of `H`, with `git -C '<wt>' push origin app-notes`: never main, never an amend, a rebase or a force push. Read back with `git -C '<wt>' ls-remote origin app-notes main`, quoted, in a log. `git -C '<wt>' rev-parse --abbrev-ref app-notes@{upstream}` still fails (quote its error). Last lines of STATUS, as your brief's F1 and your STATUS :238-239: `N3`'s full SHA alone on a line, then exactly

READY FOR QA APP-NOTES

## For the next check (Friday's, not the seat's)
A second check must re-run, at `N3`:
1. The two mutants by TEXT, each in its own archive of `N3` with its own empty target: `BM1-OLD` → `BM1-NEW` in `service/workfolder.rs` (it must be killed by `sv_work_folder_rule` at the named assertion, for the path `…/byname/.claude/w`; and each of the four rows on its own, by a run that drops the others in a copy) and `BM3-OLD` → `BM3-NEW` in `service/mod.rs` (killed by `sv_end_restart_over_a_program_not_ours` at `e: the line`); with the whole app suite `--no-fail-fast` under each, so that every test that kills it is named; both anchors count 1 at `N3` ((p0-after)).
2. The five changed sentences against the code, mode by mode, and the same `echo` corner in `MAC_REMOVE`'s doc at `plan.rs:218-219` at `H` ("for either the file prints one line and exits 1 before `exec`"), which this round does not touch (not one of the four Majors): the launch file's compare (`plan.rs:271-278`) for (w1); `move_data`'s four refusals and the data-folder rule (`client.rs:316-334`) for (w2); the check's `diag9` for (w3); `checks::forbidden` and the identity classes for (w4); the `cd` line and a planted `echo` function for (w5).
3. Scope at `N3`: `git diff --name-only H N3` exactly the 7 paths; the blobs of Scope; no `src/` line but the four of Item 3; `sv_support` and every pinned text byte-equal.
4. The app suite whole at `N3` (the README block), and the seat's record against the record rules (times from `date`, `rev-parse` and porcelain in each log, one log per program step), and the BACKLOG append.
5. `main` (expected to move today): the merge-in is the coordinator's later addendum, which names the commit; then the suite at the merged head and the BACKLOG resolution.
6. Then the owner's one real launch at the Mac (the landing condition [V:518]), told first on the board that day.
