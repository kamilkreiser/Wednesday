From Friday (the owner's laptop coordinator seat), 2026-12-07. Replies and wraps go to friday-laptop-agent@agentmail.to. Client: General. Project: CoAgent. Lane PC-UNINSTALL-GUARD-2. You report in `STATUS_PC_UNINSTALL_GUARD_2.md` in the project's `5_Project_History` folder; your last two lines when done: your head sha in full, then exactly `READY FOR QA PC-UNINSTALL-GUARD-2`. DRAFT: READ WHOLE FIRST.

For a NEW Opus seat, no memory. `<repo>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`. `<coagent>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent`. `<wt>` = `<coagent>/worktrees/pc-uninstall-guard-2`. Single-quote every path (they hold `!` and spaces). `BASE` = `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`, main when this brief was sent (Friday's ls-remote).

# The PC uninstall guard, round 2: the owner's words are ruled, and four more tripwires

## Why
Lane PC-UNINSTALL-GUARD landed on main at `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`. Its two checks said GO WITH NOTES. This round does the small, Mac-only remainder: it takes off the "AWAITING THE OWNER" marks (the owner ruled the fuller sentences today, card general-c2c-uninstall-folder-left-message-1207, option a), and it adds the test tripwires the checks found missing. It changes no line of code that the uninstaller or `coagentd` runs. Every cite below was read by the drafter at `fcfe303` (`hk` = `apps/desktop/src-tauri/windows/hooks.nsh`, `pk` = `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs`, `rc` = `crates/coagent-daemon/tests/redirect_check.rs`, `mn` = `crates/coagent-daemon/src/main.rs`). Every code sketch below is REASONED: nobody compiled it. Where this brief is wrong about the code, the code wins and you say so in STATUS.

## Your shell
You cannot change folder: never `cd`; use absolute paths and `git -C '<path>' ...`. A shell command must not hold a removal-looking word or pattern (the words for deleting files or folders, in any case): to search for such words, write the patterns into a file in your own scratch folder with your file-writing tool, then run `/usr/bin/grep -n -i -f <that file> <target>`; or read the file with your file-reading tool. Run no command that removes anything, and no git command that resets, cleans, stashes, checks out, fetches or merges (the worktree add, your commits and your one push are your only git writes); leave your scratch folders in place and list them in STATUS. Write every sha out in full, and never put `$VAR:path` in a zsh command (zsh reads `:a`, `:p` and the like as modifiers). A zsh glob that matches nothing aborts the whole command: list a folder and filter with `/usr/bin/grep -i`. No foreground `sleep`.

## Base, branch, STATUS, stop
1. `git -C '<repo>' ls-remote origin main` must print `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`; `git -C '<repo>' cat-file -t fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` must print `commit` (no fetch: if it does not, `STOP Q<n>: fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 is not in the local repository; will you fetch it?`). `git -C '<repo>' merge-base --is-ancestor fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` must exit 0.
2. `git -C '<repo>' diff --stat fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 -- apps/desktop/src-tauri/windows/hooks.nsh apps/desktop/src-tauri/tests/pk_nsis_hooks.rs crates/coagent-daemon/tests/redirect_check.rs crates/coagent-daemon/src/main.rs` must print nothing; then every cite here holds at your base. If it prints anything: `STOP Q<n>: main changed <files> since fcfe303; re-cite?`.
3. `git -C '<repo>' ls-remote origin pc-uninstall-guard-2` must print nothing. Then `git -C '<repo>' worktree add --no-track -b pc-uninstall-guard-2 '<wt>' fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`.
4. STATUS every 20 minutes. Write the time with `date`, never from memory. A question you cannot settle: last line `STOP Q<n>: <your question>?`, then go on with what does not depend on it. After any compaction, re-read this brief and your STATUS whole.
5. If main moves while you work: do not merge it. Write the new sha in STATUS and go on; Friday orders any merge.

## Files (CLOSED)
- `apps/desktop/src-tauri/windows/hooks.nsh`: comment lines 155-157 ONLY, rewritten in place, so the file keeps 204 lines and every code line keeps its number (the PC stand-in finds the question's lines by their text, then expects them at 0-based positions 161 and 171 and stops on anything else: WO-G1 order, step 2a).
- `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs`
- `crates/coagent-daemon/tests/redirect_check.rs`
- `BACKLOG.md`: ONE entry appended at the end of the file; no other line changed.
Any other file: `STOP Q<n>: <file> needs a change for <reason>; may I?`.
Scope check, must print nothing: `git -C '<wt>' diff --name-only fcfe303fbcd055cc61cbd1c64064beaeb5c362b3...HEAD | /usr/bin/grep -v -x -E 'apps/desktop/src-tauri/windows/hooks\.nsh|apps/desktop/src-tauri/tests/pk_nsis_hooks\.rs|crates/coagent-daemon/tests/redirect_check\.rs|BACKLOG\.md'`. Control: `echo crates/coagent-daemon/src/main.rs | /usr/bin/grep -v -x -E 'apps/desktop/src-tauri/windows/hooks\.nsh|apps/desktop/src-tauri/tests/pk_nsis_hooks\.rs|crates/coagent-daemon/tests/redirect_check\.rs|BACKLOG\.md'` prints that path.

## NOT IN SCOPE (do none of these)
- Any change to what the uninstaller deletes or keeps: no code line of `hk` changes (lines 1-154 and 158-204 stay byte for byte).
- The two owner sentences' wording: `hk:168` and `hk:171`, and the consts `KL` (`pk:60`) and `KE` (`pk:62`), stay byte for byte.
- `crates/coagent-daemon/src/main.rs` and `src/datadir.rs` (the Timeout and Disconnected tests need product changes there: a later round).
- Any installer or app build, `makensis`, `scripts/windows/build.sh`, anything on the PC, anything installed.
- Any other lane's branch or worktree (lanes SERVICES, PAIR-RESTART, WIZARD part 2 and LAUNCH are live or waiting). Push only `pc-uninstall-guard-2`, a plain push of your own branch: never main, never force.

## The work
**W1. The owner's words are ruled: take off the marks.** `git -C '<repo>' grep -n -i 'awaiting the owner' fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` must list exactly five lines: `hk:156`, `pk:20`, `pk:58`, `pk:61`, `pk:544`. After your commit, `git -C '<wt>' grep -n -i 'awaiting the owner' HEAD` lists none (exit 1); the same command on `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` still lists the five, as its control.
- `hk:155-157` become exactly these three lines (each starts with `;`; none ends in `\`; plain ASCII):
  `; anything else the folder is kept and one box says so. The two boxes' words are the owner's, as`
  `; he ruled them on 2026-12-07 (card general-c2c-uninstall-folder-left-message-1207, option a; each is`
  `; held once, below). Every other start (any set-up, passive, silent, update) keeps it, asking nothing.`
- `pk:20`: `AWAITING THE OWNER` becomes `ruled by him 2026-12-07`. `pk:58-59`: `AWAITING THE OWNER (R6, R12): a` / `placeholder, held once here and once in hooks.nsh.` becomes `ruled 2026-12-07 (R6, R12): held` / `once here and once in hooks.nsh.`. `pk:61`: `AWAITING THE OWNER (R12)` becomes `ruled 2026-12-07 (R12)`. `pk:544`: `(placeholders, AWAITING THE OWNER)` becomes `(ruled 2026-12-07)`.
- Proof in STATUS: `git -C '<wt>' diff -U0 fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 HEAD -- apps/desktop/src-tauri/windows/hooks.nsh` shows hunks at lines 155-157 only, every changed line starting with `;`; `wc -l` of the file is 204.
- The old lane's STATUS (`STATUS_PC_UNINSTALL_GUARD.md` lines 53, 56, 63) still names the marks: do not edit it; write in your STATUS that the marks are off, by this lane.
- No test: nothing reads comments for these words. Not red-first; the grep count (5 before, 0 after) is the proof.

**W2. G5b: a second `$CoAgentHome` write in the middle of a line, in any case (R2 verdict Note CR2-1).** At `pk:309-320` the old loop counts `"StrCpy $CoAgentHome "` anywhere, but only in that exact case and spacing; G5a (`pk:321-340`) counts any case and spacing, but only as a line's first tokens. So `${IfThen} 1 = 1 ${|} strcpy  $CoAgentHome "$TEMP" ${|}` passes both (the check ran it green at `f576d97`, its B1).
- Add G5b right after G5a (after `pk:340`), leaving the old loop and G5a as they are. Sketch: for (`"ReadEnvStr"`, `"readenvstr"`) and (`"StrCpy $CoAgentHome"`, `"strcpy $coagenthome"`): count the lines of `code(s)` whose lower-cased words, joined by one space, CONTAIN the needle; not 1: `Err` starting `G5b:`. At your base each count is 1 (`hk:43`, `hk:47`).
- Red control 25: `s.replacen(after_folders, ...)` inserting `    ${IfThen} 1 = 1 ${|} strcpy  $CoAgentHome "$TEMP" ${|}` after the anchor (the anchor is `pk:551`, asserted once at `pk:553`), asserting `G5b:`.
- RED FIRST: write control 25 before the rule. On the base the check passes that copy, so the test fails with `RED CONTROL 25 (...) did not fire`. Quote it.

**W3. Control 26: G6 with a trailing space (Note CR2-2).** Control 24 (`pk:641-649`) ends its line exactly at `\`, so nothing tests the `trim_end()` in G6 (`pk:453`). Add control 26: as control 24, but the inserted line is `    ; x \ ` (one space after the backslash), asserting `G6:`.
- It cannot be red on the base: G6 already catches it. Its bite is shown by a mutant of the test: in a scratch copy (below), the G6 line (`pk:453` at `fcfe303`; at your head it sits lower, after G5b and G7: find it by its text `l.trim_end().ends_with('\\')`) without `.trim_end()`; control 26 must then fail with `RED CONTROL 26 (...) did not fire`, after controls 1-25 fired. Quote it.

**W4. G7: no `!define` in hooks.nsh (verdict Note C3, D-7).** G4 (`pk:429-438`) cannot see `$CoAgentGuard` built from a define: `!define CG CoAgentGuard` then `StrCpy $${CG} 0` (whether NSIS builds the name this way is UNVERIFIED; the check ran this edit green at `030241f`). At your base no line of `hk` holds `!define` (any case).
- Add G7 between G5 (ends `pk:450`) and G6, so G6 stays the last rule: a line of `code(s)` whose first word, lower-cased, is `!define`: `Err` starting `G7:`.
- Red control 27: an added macro (as control 19, `pk:604-608`) holding `!define CG CoAgentGuard` and `StrCpy $${CG} 0`, asserting `G7:` (mind the braces inside `format!`).
- RED FIRST: with control 27 in and G7 not yet written, the test fails with `RED CONTROL 27 (...) did not fire`. Quote it.

**W5. A quoted `/r` counts as recursive (verdict Note C3, D-8).** The recursive rule (`pk:354-363`) looks for the word `/r` exactly (`pk:357`), so `RMDir "/r" "$CoAgentHome\plugin"` passes (the check ran it green). Whether NSIS reads `"/r"` as the switch is UNVERIFIED; the rule should refuse it either way.
- Change `pk:357` only: compare each word with its double quotes taken off its ends (`x.trim_matches('"') == "/r"`). The message stays `recursive removals are ...`.
- Red control 28: an added macro holding `RMDir "/r" "$CoAgentHome\plugin"`, asserting `recursive removals are`. In Rust source the backslash and the quotes must be escaped (`\\plugin`, `\"`) or the text put in a raw string: a bare `\p` in a normal string does not compile. The same holds for control 25 (`\"$TEMP\"`) and control 26 (`\\` then a space).
- RED FIRST: before the change to `pk:357`, the test fails with `RED CONTROL 28 (...) did not fire`. Quote it.

**Order for W2-W5, so each red shows:** put controls 25-28 in the `controls` vec (`pk:556-650`) first; run the pin test: the first failure is control 25. Write G5b, run: the first failure is control 27. Write G7, run: the first failure is control 28. Change `pk:357`, run: green. Quote each run's failing line. Control 26 never fails on the base (W3). If a control fails on ANOTHER rule's message: re-form it at most twice (older rule first), then `STOP Q<n>: control <k> fails on <message>; re-form how?`. Also: `pk:550` says `Red controls 12-24`: make it `12-28`; add two or three lines to the header comment (`pk:1-27`) naming G5b, G7, the quoted `/r` and controls 25-28. Nothing else in `pk` changes.

**W6. The D-1 test's mode restore and its exit code (Notes LR2-1, CR2-3).** In `rc:352-380`:
- LR2-1: between the chmod (`rc:359`) and the restore (`rc:370`), `coagentd()` can panic (`c.output().unwrap()` at `rc:142`, `String::from_utf8(...).unwrap()` at `rc:145-146`) and leave `sub` at mode 0o400. Add a small guard value, made right after `rc:359` and bound to a name such as `_restore` (never to `_`, which drops it at once), whose `Drop` sets mode 0o700 on `sub` and ignores an error. Keep the restores at `rc:361` and `rc:370` (before any assertion) as they are.
- CR2-3: write `assert_eq!(s.code, Some(3), ...)` in the test itself, just before `says_error` (`rc:372`).
- Neither can be red first: the guard acts only on a panic that no run here makes, and the exit code is right at the base. Proof for the guard: by reading, in STATUS. Proof for the assert: a mutant (below), `mn:336` (`3` after `println!("error: {e}");`) changed to `0`: the D-1 test must fail at YOUR new assert's line. Quote that line. Other tests failing too is expected.

**W7. `learn_pin`: nothing to do.** `crates/coagent-relay/tests/learn_pin.rs` came to main with lane PAIR-CODE. Friday's clean-clone check of the last lane at `fcfe303` (`scripts/check.sh`, its step `cargo test --workspace --locked`) ran it: `Running tests/learn_pin.rs`, then `test result: ok. 3 passed`. Do not run it and do not edit it; in STATUS write `W7: no work (run by Friday's check at fcfe303)`.

**W8. BACKLOG, one entry appended at the end of the file.** `BACKLOG.md:1060-1064` (at `fcfe303`) already holds the open entry "Windows: the daemon's existing test files and the unit tests inside `src/` are not compiled for Windows". Do not edit it. Append, as the last lines of the file:
```
- [ ] Windows: daemon test targets that do not build on Windows, as seen on the owner's PC (adds evidence to the open entry "Windows: the daemon's existing test files and the unit tests inside `src/` are not compiled for Windows", 2026-11-22)
  - Where: crates/coagent-daemon/tests/common/mod.rs (`std::os::unix`, Unix modes), so each test file that holds `mod common;` (among them tests/dn_help.rs:11); the `#[cfg(test)] mod tests` of src/datadir.rs and src/store.rs
  - Symptom: Friday's PC work order WO-G1 at 030241f (2026-12-07): `cargo clippy --locked -p coagent-daemon --all-targets -- -D warnings` exit 101, 44 errors (E0433 x17, E0599 x27), each in test code, none in product code; a Windows run must name its targets one by one (WO-G2 at fcfe303 did, and was green)
  - Why deferred: those test files are outside lane PC-UNINSTALL-GUARD-2; a Windows test layer is its own lane
  - Discovered: 2026-12-07 by Friday's WO-G1 results
```
Other lanes append to BACKLOG too: append only, never reorder. If your branch and main later both append, the merge keeps both.

## Runs
- Before each: `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` prints 0-2; `df -g` at least 8 free on `/private/tmp` and 2 on `/Volumes/Laptop-DEV` (below: `STOP Q<n>: heavy runs <k>, free <n> GB on <volume>; wait or go on?`). `B = /private/tmp/pcug2-<6 hex>`, a fresh empty target, in STATUS; the four pin runs of W2-W5 may share one `B` (same files, your own folder: say so).
- You never `cd`, so set `RUSTUP_TOOLCHAIN=1.100.0`. Literals (UNRUN by Friday):
  - Pin test: `bash -c 'export CARGO_TARGET_DIR=B/ta RUSTUP_TOOLCHAIN=1.100.0; . "<wt>/scripts/env.sh"; rustc --version; cargo test --locked --manifest-path "<wt>/apps/desktop/Cargo.toml" --test pk_nsis_hooks -- --nocapture'`. Final run: `ok. 1 passed`, 28 lines holding `fired`; 1-24 on their rules as at `fcfe303` (12 `nsExec:: appears 4 times, not 3`; 13, 20 `G1:`; 14, 15 `G2:`; 16, 17, 18, 21 `G3:`; 19 `G4:`; 22, 23 `G5:`; 24 `G6:`), 25 `G5b:`, 26 `G6:`, 27 `G7:`, 28 `recursive removals are`.
  - Check test: `bash -c 'export CARGO_TARGET_DIR=B/td RUSTUP_TOOLCHAIN=1.100.0; . "<wt>/scripts/env.sh"; cargo build --locked --workspace --bins --manifest-path "<wt>/Cargo.toml" && cargo test --locked -p coagent-daemon --manifest-path "<wt>/Cargo.toml" --test redirect_check -- --nocapture'`: `ok. 15 passed`; lines holding `SKIPPED D-1`: 0 (quote `id -u`).
  - fmt and clippy, same shape with `B/tc`, for each of `<wt>/Cargo.toml` and `<wt>/apps/desktop/Cargo.toml` as `M`: `cargo fmt --manifest-path "M" --all --check`, then `cargo clippy --locked --manifest-path "M" --workspace --all-targets -- -D warnings`: rc 0 four times; no warning but `unused workspace dependency rand_core`.
- Mutants (W3, W6): only after the commit that holds W1-W6 (`git archive HEAD` copies what is committed, nothing else; quote `git -C '<wt>' status --short` printing nothing first). Each in its own copy: `mkdir 'B/mut3'` (W3) or `mkdir 'B/mut6'` (W6), then `git -C '<wt>' archive HEAD | tar -x -C 'B/mut3'` (or `'B/mut6'`), then `ls` of the file to change; make the ONE edit with your editing tool in the copy only; quote `diff` of the copy's file against `<wt>`'s (one line); run the same literal with `--manifest-path` into the copy and an empty target of its own (`B/tm3`, `B/tm6`), still sourcing `<wt>/scripts/env.sh` (the copy has no `tools` folder above it). The worktree is never the one edited. Leave the copies; list them.
- Quote `rustc --version` once, each exit code, and each `Compiling` line from `<wt>` (or from the copy, for a mutant).

## Commits and push
Commits on `pc-uninstall-guard-2`: one for W1-W6 (tests and comments) is enough; W8 may be its own. Push: `git -C '<wt>' push origin pc-uninstall-guard-2` (no force). Then `git -C '<wt>' ls-remote origin pc-uninstall-guard-2 main` into STATUS.

## What stays for later (not yours; Friday carries it)
The Timeout and Disconnected arms (`mn:338-341`, `mn:342-345`) still have no test: they need `main.rs` made injectable, a product change for its own round with a Windows build. The PC items (row 8, a list-only folder holding a junction, `makensis` on a `; x \` line and on `RMDir "/r"`) go to a PC work order. The link box's words for a link ABOVE the data folder are with the owner (card general-c2c-uninstall-link-above-folder-words-1207, open); you change no word of either box and no code for that case. The rest of a Windows run of main (the daemon test targets that need `tests/common`, the relay tests, the app build, a real installer and its boxes) is PC work too.

## Done
STATUS holds: the base checks; W1-W8, each done or `STOP Q<n>`; every red quoted; the runs; the scope check (prints nothing) and its control; the list of your scratch folders. Then your head sha alone on a line, then the last line:

READY FOR QA PC-UNINSTALL-GUARD-2
