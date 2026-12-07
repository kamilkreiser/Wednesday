From Friday, 2026-12-07. RULED by Friday. READ WHOLE FIRST. It holds NO answers. The drafter's readings, proposed mutants, findings on the orders and Friday's substantive rulings are in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_QA-PACKAGING-2C_AFTER-BLIND.md`, opened only after your blind list is in STATUS.

**Head** `554bc49eabc366c6c7ea38e36dc463f97101fff4` (filled by program) = the line above `READY FOR QA PACKAGING-2C` in the lane STATUS. **Fixed:** `BASE` = main `f7a9381fe2dd04451c3d476aaf9653a6baabd085` (the branch point of `packaging-2c`).

Project CoAgent; no client. You are a NEW seat **QA-PACKAGING-2C**, on Opus, no memory: ONE check of a small round (one test file, five pins over three line ranges of one script). Aim: about 90 minutes after the blind part. You report in STATUS; you are answered only by a `<bd>/2026-12-07_coagent_QA-PACKAGING-2C_ADDENDUM*` file named in your pane.

**Names.** `<proj>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent`; `<repo>` = `<proj>/2_Project_Files`; `<rev>` = `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review`; `<bd>` = `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts`; `<ev2b>` = `<rev>/gate_packaging_2b_tests` (the 2b check's evidence; read and copy only); `<lb>` = `/private/tmp/p3-3f8e59` (the lane's build folder; copy one file from it, nothing else); `Q` = `/private/tmp/qa-2c-<6 hex>` (25 bytes). `pm` = `apps/desktop/scripts/package-mac.sh`; `ps` = `apps/desktop/src-tauri/tests/pk_scripts.rs`. Single-quote every path (they hold `!`). UNRUN = never run by the drafter. A failing literal: corrected ONCE, said in STATUS.

# Does `ps` at `554bc49eabc366c6c7ea38e36dc463f97101fff4` pin pm:42, pm:140-146 and pm:166-172 (and the P2, P4, P5 pins) so that a one-line change around them goes red on its own rule, are the limits it states honest, is its control count true, and did nothing outside `ps` change? Nothing else.

**Scope, CLOSED.** The lane's closed list is ONE file, `ps`. `pm` must be unchanged from BASE. **NOT:** `pk_nsis_hooks.rs`, `hooks.nsh` and the daemon files (another lane's); any build of the app or of an image; any `hdiutil` verb; any run of a repo script other than the suite script of section 3.

## 0. First acts
1. Verdict FIRST, one line `IN PROGRESS`: `<rev>/gate_PACKAGING_2C_verdict.md`; evidence `<rev>/gate_packaging_2c_tests/` (both absent at drafting); logs copied as you go; `MANIFEST.sha256` last.
2. STATUS `<proj>/5_Project_History/STATUS_QA_PACKAGING_2C.md`; last line `IN PROGRESS: …`, `STOP Q<n>: …` or `VERDICT WRITTEN: <line 1>`; update every 20 minutes.
3. 6 hex: `python3 -B -c 'import secrets; print(secrets.token_hex(3))'`; make `Q`.
4. Facts (`git --no-optional-locks -C '<repo>'`); one differs: `STOP Q1`. `ls-remote origin packaging-2c main`: head `554bc49eabc366c6c7ea38e36dc463f97101fff4`, main = BASE (moved: say so); `merge-base --is-ancestor BASE 554bc49eabc366c6c7ea38e36dc463f97101fff4` exits 0; `log --merges --oneline BASE..554bc49eabc366c6c7ea38e36dc463f97101fff4` empty; `log --format='%h %p %s' BASE..554bc49eabc366c6c7ea38e36dc463f97101fff4` and `diff --numstat BASE 554bc49eabc366c6c7ea38e36dc463f97101fff4` quoted; the lane STATUS `<proj>/5_Project_History/STATUS_PACKAGING_2C.md`'s last two non-empty lines `554bc49eabc366c6c7ea38e36dc463f97101fff4`, `READY FOR QA PACKAGING-2C` (nothing more of it now).

## 1. THE BLIND PART (the check's spine)
Write it BEFORE you open any order, item, control or case table, and before the lane's account.

**MAY read, at `554bc49eabc366c6c7ea38e36dc463f97101fff4` by `git show`, nothing else:** pm:42, pm:140-146, pm:166-172; `ps` from its first `use ` line through the closing brace of `fn check` (the constants, the helpers, the rules). Find those two lines with `git show 554bc49eabc366c6c7ea38e36dc463f97101fff4:<ps> | /usr/bin/grep -n -E '^(use |fn check|fn pk_scripts)'` and quote the output. **NOT:** the rest of pm, the `//!` header of `ps`, `fn pk_scripts` (the controls), the diff, commit bodies, the briefs and addenda, the lane STATUS past the facts, the AFTER-BLIND file, `<lb>`.

Under STATUS `BLIND LIST 2C`, with `date` at its start:
- **A grid of 18 cells**: three rows (pm:42; pm:140-146; pm:166-172) by six kinds (a line before the range; a line after it; a setting above it; a function redefined; `IFS`; `PATH`). Each cell names one mutant; a mutant may fill more than one cell if you say which.
- **At least eight mutants** in all, each ONE edit to pm: where (pm:line at `554bc49eabc366c6c7ea38e36dc463f97101fff4`), the exact text, what it breaks in the product, and the rule predicted to catch it (`ps` line and the words of its message) or "survives".
- `date` when the list closes, NO SOONER than 10 minutes after its start; on the next line, the `date` when you first open AFTER-BLIND.
A wrong prediction is recorded in the verdict, never repaired in the list.

## 2. Then read WHOLE (the ORDERS)
AFTER-BLIND first (its rulings bind; it names two more files to read); then `<bd>/2026-12-07_coagent_PACKAGING-2C_brief.md` (its RULED section binds), `<bd>/2026-12-07_coagent_PACKAGING-2C_ADDENDUM-1_second-reader.md` (it wins where it differs), `<rev>/gate_PACKAGING_2B_verdict.md` (the reason for the round: its mutants k1, k5, k6), the rest of `ps` and pm at `554bc49eabc366c6c7ea38e36dc463f97101fff4`, the lane STATUS whole, commit bodies. Their words are their authors'; the code decides. Before any run: your grid against the lane's controls and stated limits, each disagreement with its lines. **Your list is the reference.**

## 3. Where you work
Only `Q`, your STATUS, the verdict, the evidence folder. **Never `cd`.**
- `git init Q/gho`; `git -C Q/gho fetch '<repo>' packaging-2c` (UNRUN); `FETCH_HEAD` = `554bc49eabc366c6c7ea38e36dc463f97101fff4`. Copies by `git -C Q/gho archive <sha> | tar -x -C Q/<d>`: `Q/h` (`554bc49eabc366c6c7ea38e36dc463f97101fff4`, never edited); `Q/k<n>` (`554bc49eabc366c6c7ea38e36dc463f97101fff4` + ONE edit to pm, one per mutant); `Q/o<n>` (BASE + the same edit, for k1, k5, k6 only: what the old rules let through). `diff -r` of each against its source kept in `K_diffs.txt`; each must show one changed line or one inserted line.
- Tools: links `Q/tools/cargo/bin` → `<proj>/tools/cargo/bin` and `Q/tools/rustup` → `<proj>/tools/rustup` (both exist; drafter `ls -d`). Copy `<ev2b>/trun.sh` to `Q/bin/` (sha256 first; drafter read `70f2caac…2226`): its `:3` names the 2b check's `Q` and its `:18` names seven tests; point `:3` at your `Q`, and for mutants run `--test pk_scripts` only; write each change in STATUS before the first run. **Each copy its own EMPTY target, outside `apps/desktop/`; a run counts only if its log shows `Compiling coagent-app v0.0.1 (Q/<copy>/apps/desktop/src-tauri)`.**
- The suite: copy `<lb>/tools/suite-nolic.sh` to `Q/bin/` (sha256 first; drafter read `94c9d924075303ca0864fbf6291ebb5cc28667164a4d681af05c3b5a962be373`, the lane's claim). Usage (its `:2-3`): `COAGENT_TOOLS=Q/tools bash Q/bin/suite-nolic.sh Q/h Q/hT Q/it` (UNRUN), with `HOME=Q/home`, `TMPDIR=Q/tools/tmp`, and `CARGO_HOME`, `RUSTUP_HOME`, `CARGO_TARGET_DIR`, `COAGENT_TAURI_CLI_SRC` unset. It sources `scripts/env.sh` (present at `554bc49eabc366c6c7ea38e36dc463f97101fff4`; `rust-toolchain.toml` says 1.100.0) and builds the root programs.
- **Disk.** Before each heavy step: `df -g /private/tmp` and `df -g /Volumes/Laptop-DEV`, quoted; floors 8 GiB and 2 GiB. Below either: `STOP Q-DISK` with both figures; delete nothing; continue only with reading. Also `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` (exists), which must print 0-2. A lean target is about 1 GB (2b's logs).

## 4. What to check (CLOSED; TESTED / READ; seconds per run)
**S. Scope.** `git -C '<repo>' diff --name-only BASE...554bc49eabc366c6c7ea38e36dc463f97101fff4` quoted whole (expected: `ps` alone), then the same piped into `/usr/bin/grep -v -x -F 'apps/desktop/src-tauri/tests/pk_scripts.rs'`, which must print nothing; `git -C '<repo>' diff --stat BASE 554bc49eabc366c6c7ea38e36dc463f97101fff4 -- apps/desktop/scripts/` must print nothing. Controls: `printf 'apps/desktop/src-tauri/tests/pk_scripts.rs\napps/desktop/scripts/package-mac.sh\n' |` the grep prints the pm line; over `f3900ec28af9ea481ef8123a842ca453dc4878d8...BASE` it prints 2 names (the drafter ran all of S with read verbs, against the head the lane names).

**T. Tests.** The suite on `Q/h` (default profile): fmt, clippy, tests, `SUITE fail=0`. **The count, your own**: lines holding `fired` in your log, total and per test program, against the lane's 101 (= 88 + 13) and `ps`'s 36; every `pk_scripts` control line quoted.

**M. Mutants on disk** (lean profile allowed, `--test pk_scripts`): every mutant of your blind list; then k1, k5, k6 as the 2B verdict words them (skip one your list already holds, say so), each in `Q/k<n>` and in `Q/o<n>`. Per run: red on which message (quote it) or "survives"; against your prediction. Each must be red on its OWN rule's message, not on an older rule.

**A. After the blind part: P2, P4, P5.** For each pin, a short list of what a neighbouring line could undo, at most eight more mutants in all, each run as in M:
- **P2** (the shell options: the first code line, and the words no other code line may hold): an option turned off later without those words; a line that runs in the same shell before or instead of line 42.
- **P4** (the nine definitions and `IFS`): a definition the text form does not see; a command found elsewhere without any definition; an `IFS` value that reaches the shell without the three letters in pm.
- **P5, control 24** (the whole `on_exit`): the trap replaced or removed after it is set. **24b** (the loop's body): `hdiutil` resolving to another program. **24c** (`target_real`, set once, before the record): the value changed after the record by a form the rule does not count.
- **Limits the lane states** (`ps` header): `eval`, `source`, a name assembled from strings, odd spacing, an imported function, `$kit` first in PATH, `local -`, `CARGO_TARGET_DIR`, `CDPATH`, `SHELLOPTS`/`BASH_ENV`. For each: "stated honestly and acceptable" or "a gap that needs a rule", with the line it rests on. A shell effect you claim is shown by a `/bin/bash -c` snippet under `Q` with `env -i` (no repo script), or marked REASONED; quote `/bin/bash --version` once.

**W. Words.** Each comment added or changed in `ps` (the 2c header paragraph, the reworded 2b clause, the constant and rule comments) and each control message: true / wider / false against your runs. The lane STATUS's item 5 table and its W3 correction read as documents against BASE.

## 5. NO GO (CLOSED)
(A-1) k1, k5 or k6 on disk not red on its own rule (P1, P3, P2) at `554bc49eabc366c6c7ea38e36dc463f97101fff4`; (A-2) any control 20-24c, run on disk as its own mutant, not red on its own message; (A-3) a test red at `554bc49eabc366c6c7ea38e36dc463f97101fff4`; (A-4) scope: a path other than `ps`, pm changed, a merge; (A-5) a lane RAN claim contradicted by your run (the count included). Else Major, Minor, Note.

## 6. The verdict
`<rev>/gate_PACKAGING_2C_verdict.md`. Line 1 exactly the bare word `GO`, `GO WITH NOTES` or `NO GO`; line 2 `head 554bc49eabc366c6c7ea38e36dc463f97101fff4`. Then BLUF (four points); facts; BLIND LIST 2C with its three times, the grid, and each prediction against its run; S, T, M, A, W; findings against the lane (rating, file:line, reproduction, fix; NO GO = a CLOSED fix list); against the coordinator apart; for the owner (three plain sentences); NOT CHECKED.

## 7. Rules
- STOP: anything unsettled or forbidden, a literal failing after one correction: the question in STATUS, `STOP Q<n>: …`; continue what does not depend on it. `Q1` once; `STOP Q<n> AGAIN` after an answer.
- Never: edit, commit, push, merge, fix; remove a file; run inside the lane's worktree `<proj>/worktrees/packaging-2c`, `<lb>`, `<ev2b>` or another seat's folder; run `hdiutil` or pm; build the app or a disk image; open a window; start a model or session; install; touch the owner's home, `~/.claude` or Keychain.
- After a compaction: re-read this file, every addendum, your STATUS whole (after the blind part, AFTER-BLIND too); say so.
- Done: `VERDICT WRITTEN: <line 1>` last in STATUS; `pgrep -fl qa-2c-<hex>` empty; `du -sh Q`.

## RULED BY FRIDAY (process; these bind you)
1. **The blind reading set** is as section 1 says: the three pm ranges and `ps` from its first `use ` line to the end of `fn check`. Not the `//!` header, not `fn pk_scripts`, not the diff.
2. **Network:** `git ls-remote origin` and ONE `cargo fetch --locked` per manifest (`apps/desktop`, root). Nothing else.
3. **Bounds:** every blind mutant runs (at most 12), plus k1, k5, k6 twice each (`Q/k`, `Q/o`), plus at most eight in A. Aim 90 minutes after the blind part; past three hours, what is left goes under NOT CHECKED and you finish without asking.
4. **Profile:** lean (`CARGO_PROFILE_DEV_DEBUG=0 CARGO_INCREMENTAL=0`) for `Q/k*` and `Q/o*`; the suite in the default profile.
5. **The `Q/o` runs** stand in for a red-first copy (pm did not change this round); recorded only.
6. **Shell snippets** (`/bin/bash -c` under `Q`, `env -i`, no repo script) are allowed to show what an escape does.
7. **The blind floor:** a grid with an empty cell, fewer than eight mutants, or a list closed under 10 minutes is a process finding against the check, written in the verdict by you.
