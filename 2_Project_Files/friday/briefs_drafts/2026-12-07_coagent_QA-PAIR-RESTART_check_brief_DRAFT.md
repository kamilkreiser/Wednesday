From Friday (the coordinator, the laptop seat), 2026-12-07. DRAFT. READ WHOLE FIRST. It holds NO answers: readings and substance are in `<bd>/2026-12-07_coagent_QA-PAIR-RESTART_AFTER-BLIND.md`, opened only after your blind list is in STATUS with its time.

**Head** `<HEAD>` (filled by Friday from `git ls-remote origin pair-restart` at the lane's `READY FOR QA PAIR-RESTART` line; it is the line above it in the lane STATUS). **BASE** = main `c2f59eb8d130cb592ea3a9e8f101737b1141abdb`, the branch point.

Project CoAgent, personal. You are a NEW seat **QA-PAIR-RESTART**, on Opus, no memory: ONE SHORT independent check. You are answered only by a `<bd>/2026-12-07_coagent_QA-PAIR-RESTART_ADDENDUM*` file named at your prompt.

**Names.** `<proj>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent`; `<repo>` = `<proj>/2_Project_Files`; `<rev>` = `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review`; `<bd>` = `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts`; `Q` = `/private/tmp/qa-pr-<6 hex>` (test sockets: 103 byte limit; keep names under `Q` short). Single-quote every path. UNRUN = never run by the drafter. A failing literal: corrected ONCE, said in STATUS.

# Does `<HEAD>` keep the PC's dead-code record across a daemon restart as ordered, each new guard real, each refusal beside a success, nothing outside five files changed?

## The ORDER (read now, whole)
`<bd>/2026-12-07_coagent_PAIR-RESTART_brief_R2.md`, the lane's brief, and every `<bd>/2026-12-07_coagent_PAIR-RESTART_ADDENDUM*` file present when you start. Their words are their authors'; the code decides. Its rows: design rules D1-D8 (the file, its shape and cap, the write at the mark, the rewrite at a link, the load at start, expiry, mode, the `Q-A` refusal of the start), case-table rows 1-16, Tests, Words, the CLOSED files, the grep of old words.

**Scope, CLOSED:** the lane's five files (section 4 S). **NOT:** Windows, the PC, any installer or app build.

## 0. First acts
1. Verdict FIRST, one line `IN PROGRESS`: `<rev>/gate_PAIR_RESTART_verdict.md` (to be created).
2. STATUS `<proj>/5_Project_History/STATUS_QA_PAIR_RESTART.md` (to be created); updated at least every 20 minutes; its last line `IN PROGRESS: …`, `STOP Q<n>: …?`, or at the end exactly `VERDICT GO PAIR-RESTART` or `VERDICT NO GO PAIR-RESTART`.
3. `python3 -B -c 'import secrets; print(secrets.token_hex(3))'`; make `Q`.
4. Facts (`git --no-optional-locks -C '<repo>'`); one differs: `STOP Q1`. `ls-remote origin pair-restart main`: `pair-restart` = `<HEAD>`, main = BASE (moved: say so); `merge-base --is-ancestor BASE <HEAD>` exits 0; `log --merges --oneline BASE..<HEAD>` empty; `log --format='%h %p %ci %s' BASE..<HEAD>` and `diff --numstat BASE <HEAD>` quoted; of `<proj>/5_Project_History/STATUS_PAIR_RESTART.md` only its last two non-empty lines now (`<HEAD>`, `READY FOR QA PAIR-RESTART`).

## 1. THE BLIND PART (the check's spine)
From the order, the diff and the code, BEFORE AFTER-BLIND and the lane's account; 20 to 40 minutes. An entry without a file:line at `<HEAD>` does not count.

**MAY read:** the ORDER; `git diff BASE <HEAD>`; any file at BASE or `<HEAD>` by `git show`. **NOT:** the lane STATUS past the facts, commit bodies, any other `<bd>/*PAIR-RESTART*` file (drafts and reads of the order), AFTER-BLIND, `<proj>/worktrees/`, `/private/tmp/prr-*`.

Under STATUS `BLIND LIST PAIR-RESTART`, with `date` at its start:
- **(a)** For each of D1-D8: the code that does it (file:line), the test that proves it (file:line), and whether that test can reach the rule's own assertion or an earlier assertion fails first on the same defect.
- **(b)** The case table: each row 1-16, what the code at `<HEAD>` does in that world by your reading, and the test or the [REASONED] that covers it.
- **(c)** Every place a failed read or write of `dead-codes.json` is swallowed, logged only, or refused; every path by which the PC sends a frame after a peer's pake message.
- **(d)** At most eight attacks (product broken, the lane's tests green), each with its edit (file:line) and the run that shows it.
- `date` when done; on the next line the `date` when you first open AFTER-BLIND.

## 2. Then read WHOLE
AFTER-BLIND (its rulings bind); the lane STATUS; commit bodies. Before any run: (a)-(c) against the lane's claims, each disagreement with lines. **Your lists are the reference.**

## 3. Where you work
Only `Q`, your STATUS, the verdict. **Never `cd`. Never `rm`.**
- `git clone -q --no-checkout '<repo>' Q/c`; `git -C Q/c checkout -q --detach <HEAD>`; `rev-parse HEAD` = `<HEAD>` (UNRUN). Every copy is a clone one level below `Q` (unit tests write under their crate's `../../../tools`, at BASE `store.rs:678`: then `Q/tools`). `Q/c` is never edited.
- Red copy `Q/r0`: a clone at `<HEAD>`, then `git -C Q/r0 checkout BASE -- crates/coagent-daemon/src/engine.rs crates/coagent-daemon/src/store.rs` (the PRODUCT put back; the tests in `pc_code.rs` stay `<HEAD>`'s). Mutants `Q/k<n>`: a clone at `<HEAD>`, ONE edit, `git -C Q/k<n> diff` kept.
- Tools: links `Q/tools/rustup` → `<proj>/tools/rustup`, `Q/tools/cargo/bin` → `<proj>/tools/cargo/bin`; `cp -R '<proj>/tools/cargo/registry' Q/tools/cargo/` (about 1.3 GiB). Each cargo run: `env -i PATH=/usr/bin:/bin HOME=Q/home COAGENT_TOOLS=Q/tools TMPDIR=Q/tools/tmp RUSTUP_TOOLCHAIN=1.100.0 CARGO_NET_OFFLINE=true CARGO_TARGET_DIR=Q/t_<copy> /bin/bash -c '. Q/<copy>/scripts/env.sh; cargo …'` (UNRUN); its own EMPTY target; it counts only if its log shows `Compiling coagent-daemon` from `Q/<copy>`.
- **Disk.** Before each cargo step: `df -g /private/tmp /Volumes/Laptop-DEV` quoted; floors 8 and 2 GiB, else `STOP Q-DISK`, delete nothing. `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` must print 0-2.

## 4. What to check (CLOSED; each item TESTED or READ; seconds per run)
**S. Scope.** `git -C '<repo>' diff --name-only BASE...<HEAD>` quoted whole, then piped into `/usr/bin/grep -v -E '^(crates/coagent-daemon/(src/(engine|store)|tests/pc_code)\.rs|docs/DAEMON\.md|BACKLOG\.md)$'`: prints nothing. Positive control: `printf 'crates/coagent-daemon/src/datadir.rs\n' |` the same grep prints it. `git -C '<repo>' diff BASE <HEAD> -- BACKLOG.md` adds lines only.

**T. Tests.** In `Q/c` (UNRUN): `cargo build --locked --offline --workspace --bins --manifest-path Q/c/Cargo.toml && cargo test --locked --offline --no-fail-fast -p coagent-daemon --manifest-path Q/c/Cargo.toml` (the whole daemon suite, once), then `cargo fmt --all --check` and `cargo clippy --workspace --all-targets --locked --offline -- -D warnings` with the same manifest. Every new test's result quoted by name.
- **Red-first, re-proved by you.** `Q/r0`: every new or changed test in `pc_code.rs` run; each red one with its panic line quoted (which assertion fired, file:line). A test that passes at `Q/r0` is a guard: name the mutant that turns it red, and run it. The `store.rs` unit tests cannot exist at `Q/r0`: prove them by mutants only.
- **Mutants of `Q/c`**, at most ten, ONE edit each, at least one on each new guard of D2-D6 and on D3's failure path; each red on a NAMED test at the assertion that rule owns (quote it), while the unaffected tests of that binary stay green in the same log; else "survives".
- **Success beside refusal.** Beside every refusal you prove (a start, a code, a pairing), a run where the neighbouring good world succeeds (a good file starts, an ended or other code runs, a pairing links).

**A. Adversarial pass on the restart path**, TESTED where a run can show it: what survives a stop, a SIGKILL, two starts in a row; a damaged, empty, oversized, wrong-mode, symlinked or missing file at start; a file from a newer build; a failed write at the mark, then later writes in the same life; what the owner is told each time (IPC reply, `status`, stderr, exit code); nothing from the code, words, URL or pin on disk or in a log.

**W. Words.** Every owner-visible sentence the lane added or changed (`docs/DAEMON.md`, IPC and status texts, stderr refusals, log lines naming the file, the `BACKLOG.md` entry) against the code and your runs: true / wider / false, with lines. The order's grep of old words run at `<HEAD>` (`git -C '<repo>' grep`), quoted against the list it expects.

## 5. NO GO (CLOSED)
(A-1) a case-table row whose run at `<HEAD>` contradicts its Outcome; (A-2) a test the lane claims red first that is not red when the product is put back, and is not a named guard; (A-3) a new guard whose mutant survives with every test green; (A-4) any test, fmt or clippy red at `<HEAD>`; (A-5) scope: a path outside the five, a changed BACKLOG line, a merge; (A-6) the code, a word, the URL or the pin on disk or in a log; (A-7) a frame sent by the PC after a failed write at the mark; (A-8) a lane RAN claim your run contradicts. Else Major, Minor, Note.

## 6. The verdict
`<rev>/gate_PAIR_RESTART_verdict.md`. Line 1 exactly `GO`, `GO WITH NOTES` or `NO GO`; line 2 `head <HEAD>`. Then BLUF (four points); facts; BLIND LIST, both times, the comparison; S, T, A, W; findings against the lane (rating, file:line, reproduction, fix; NO GO = a CLOSED fix list); against the coordinator apart; for the owner (three plain sentences); NOT CHECKED. STATUS's last line `VERDICT GO PAIR-RESTART` (GO or GO WITH NOTES), else `VERDICT NO GO PAIR-RESTART`.

## 7. Rules
- Read-only outside `Q`, your STATUS and the verdict. Never: edit, commit, push, merge, fix; remove a file; run in `<proj>/worktrees/`, `/private/tmp/prr-*` or another seat's folder; write under `<proj>/tools/`; install; start a model; touch the owner's home, `~/.claude` or Keychain.
- Network: 127.0.0.1 only, apart from section 0's `ls-remote`.
- Time: one hour the aim after the blind part; past two hours, the rest goes under NOT CHECKED with its reason and the check finishes without asking.
- STOP: anything unsettled or forbidden: `STOP Q<n>: …?` as STATUS's last line until answered; continue what does not depend on it.
- After a compaction: re-read this file, every addendum, your STATUS (after the blind part, AFTER-BLIND too); say so.
- Done: `pgrep -fl qa-pr-<hex>` empty; `du -sh Q`; the verdict line last.

## RULED BY THE COORDINATOR
