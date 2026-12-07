READ WHOLE FIRST; no answers here. Readings and substance rulings: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_QA-SERVICES-R6_AFTER-BLIND.md`, opened only after your blind list is in STATUS with its time.

**Fixed** (write `"${H6}:path"`): `H6=f2c74c06a79b027ea6180d8626cdb569d8ce2c7f`; `A13=4a64674e23c20348d7d5c287f5ea3fc0701e4d5c` (the round's first commit); `HEAD5=b7182a39f572eaa80a2a6360bb192b9b0497ef25` (diff base); `B=6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d`; `M=fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` (main).
**Names:** `<proj>`=`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent`; `<repo>`=`<proj>/2_Project_Files` (read verbs only); `<rev>`=`/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review`; `<ev5>`=`<rev>/gate_services_r5_tests` (read only); `<bd>`=`/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts`; `Q`=`/private/tmp/qa-s6-<hex>`; `mod.rs`=`apps/desktop/src-tauri/src/service/mod.rs`.

You are a NEW seat, **QA-SERVICES-R6**: the sixth check of `services` (CoAgent), fix round 6 only. Five ended NO GO; **a sixth goes to the owner**. Answers come only as a briefs-folder file `2026-12-07_coagent_QA-SERVICES-R6_ADDENDUM*`.

# Round 6's lines: do they do what was ordered, and what do they break in the functions they sit in?

**Owner (verbatim).** "One more short round, then a check of those lines".
**Ordered.** Round 6's order is ADDENDUM-13 AS CORRECTED BY ADDENDUM-14 (both in `<bd>`, named in section 2); you read them only after your blind list. The round is TWO commits, `HEAD5..A13..H6`. Take the real diff yourself; this brief gives no reading of it. Your scope: that diff, what the two orders order, and what those changes can break in the functions they sit in. **Report every changed line no order asked for.** **This is a SHORT check of those lines.** **Out of scope:** the rest of the lane; earlier rounds' items; merging main; a lock redesign.

## 0. First acts
1. Verdict FIRST, `IN PROGRESS`: `<rev>/gate_SERVICES_R6_verdict.md`; evidence `<rev>/gate_services_r6_tests/`.
2. STATUS `<proj>/5_Project_History/STATUS_QA_SERVICES_R6.md`, updated every 20 minutes; last line `IN PROGRESS: …`, `STOP Q<n>` or `VERDICT WRITTEN: <line 1>`.
3. `<hex>`: `python3 -B -c 'import secrets; print(secrets.token_hex(3))'`.
4. Facts (one differs: `STOP Q1`): `ls-remote origin services main` = H6, M; `$HEAD5` an ancestor of `$A13`, `$A13` an ancestor of `$H6`; `rev-list --count $HEAD5..$H6` = 2; `merge-base $H6 $M` = B; no merges in `$B..$H6`; ONLY the last two lines of `<proj>/5_Project_History/STATUS_SERVICES.md` (H6, `READY FOR QA SERVICES R6`); `ls -la ~/Library/LaunchAgents | shasum -a 256` (record 0).

## 1. THE BLIND PART
**MAY read:** `<rev>/gate_SERVICES_R5_verdict.md`; `apps/desktop/src-tauri/src/` and `apps/desktop/README.md` at HEAD5, A13 and H6, and `git diff` between them restricted to those paths; `apps/desktop/ui/`. **NOT:** `tests/`; commit messages; the lane's STATUS (beyond item 0.4); `…SERVICES_ADDENDUM-*` or other `…QA-SERVICES-R6_*` files.
**STATUS heading `BLIND LIST R6`:** (a) Each function the diff changes (name them from the diff, with its lines at H6): each probe or request in it (`git grep -n 'daemon::probe(\|\.call(\|\.ask('` at H6, count; control HEAD5) and, for a program at the name that (i) answers and is not held, (ii) gives no usable answer: what is sent, whether anything is started, the line after, `gen`, owner, watchers, app.log. (b) Each caller of each changed function (count by grep, with a positive control): its arm when the changed function refuses or returns early; the line the owner then sees; what can act next (a watcher, a child's exit, a later action) and what it does. (c) Every place at H6 that can start a daemon (find them by grep, count, control): the probe before it, and whether it can start while that probe gives no usable answer. (d) Each `set_line(` the diff adds or guards: the line standing after the next page check, the tray's Start session and app start; worse/same/better than HEAD5, why. (e) Your attacks, their lines, the item that runs each. Then `date`; then the time you open the AFTER-BLIND file.

## 2. After the blind list: read WHOLE
The AFTER-BLIND file (it binds); in `<bd>`: `2026-12-07_coagent_SERVICES_ADDENDUM-13_line-says-so-and-silent-holder.md`, `2026-12-07_coagent_SERVICES_ADDENDUM-13_second-reader_findings.md`, `2026-12-07_coagent_SERVICES_ADDENDUM-14_nothing-started-over-a-silent-holder.md`, `2026-12-07_coagent_SERVICES_ADDENDUM-14_second-reader_findings.md`; the lane's STATUS from `## ADDENDUM-13 (fix round 6)` to its end (the sub-section `### ADDENDUM-14` included; read the LAST READY block), and each line in it marked `[Corrected in fix round 6`; `git diff $HEAD5 $H6` whole (tests included) and `git diff $A13 $H6`; both commit messages. **The lane's words are CLAIMS.** Before any run: your (a)-(d) against the lane's case tables, with the deciding lines.

## 3. Where you work
**Never `cd`.** `python3 -B`.
- **Trees:** `git init Q/gho`; `git -C Q/gho fetch '<repo>' services`; `Q/h6` = `git archive $H6` untarred. Mutant copies of `Q/h6` as the AFTER-BLIND names them, each by a script asserting its anchor once in its file (`diff -r`: that hunk only); you take each anchor from H6 and write it in STATUS before the copy is made.
- **Tools:** links `Q/tools/cargo/bin`, `Q/tools/rustup` → `<proj>/tools/…`; dirs `Q/tools/home`, `Q/tools/tmp`, `Q/logs`. `<ev5>/scripts/runin.py`, `T.sh`, `mutate.py`, `strip_named.py` copied to `Q/w/` (sha256 first; `qa-s5-184b8b` → yours; `/h5/` → `/h6/`; changes in STATUS). `cargo fetch --locked`, also with `--manifest-path apps/desktop/Cargo.toml`. cwd `Q/h6`: `CARGO_TARGET_DIR=Q/tr cargo build --locked -p coagent-daemon -p coagent-cli --bins`.
- **Targets EMPTY, never reused:** `Q/tr`, `Q/th` (suite), one `Q/t<mutant>` per mutant. **A run counts only if its log shows `Compiling coagent-app v0.0.1 (Q/<copy>/apps/desktop/src-tauri)`**. Scratch `Q/it`, one `Q/i<letter>` per mutant (each at most 32 bytes, README "Build and test"); `COAGENT_TEST_BIN_DIR=Q/tr/debug`. Socket paths ≤ 103 bytes. A red run's leftovers: SIGTERM, then `pgrep` empty.
- **Before each build or test:** 8 GiB free on `/private/tmp`, 2 on `/Volumes/Laptop-DEV`, else `STOP Q-DISK`; `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` 0-2; one run at a time.

## 4. What to check (CLOSED; time each run)
Each: FOUND / TESTED (and NOT) / HOW.
**S. Scope.** `diff --name-only` for `$HEAD5 $A13` and `$A13 $H6`; each `diff -U0` hunk named and mapped to an order item (ADDENDUM-13 or ADDENDUM-14) and its FILES line as ADDENDUM-14 supersedes it; **every changed line no order asked for, listed**; in `mod.rs` and `tray.rs` the functions the orders do not name byte-equal (`strip_named.py`, with a control that fails); `session.rs`, `state.rs`, `daemon.rs`, `client.rs`, `lib.rs`, `commands.rs`, `BACKLOG.md`, `apps/desktop/ui/` unchanged by `diff --quiet` (control: `mod.rs`); no Cargo, lock, manifest or `crates/` change.
**R. Rows (by the suite).** Quote every row the orders add or change, and every new assert (can it pass emptily; can it pass or fail by timing?). The lane's red-first copies and its lists of earlier mutant copies (RE-RUN / NOT RE-RUN): CLAIMS; lay each against the diff and the functions it names.
**M. Mutants.** As the AFTER-BLIND rules. cwd the copy: `cargo test --manifest-path apps/desktop/Cargo.toml --locked --test <binary> -- --test-threads=1 --nocapture`. Quote each panic. A mutant not red at the row the AFTER-BLIND names, or red at any other row: a finding.
**W. Words (READ against the code).** True or false at H6, as worded: the README sentence that says a program the app does not hold is "never sent anything" (README:72 at HEAD5; follow it to H6) and the sentences at HEAD5 `mod.rs:11-13`, `state.rs:17-20` (follow them to H6); each doc, comment and README line the diff changes; the doc comments of every function the diff changes; every sentence the two orders name; the lane's ADDENDUM-13 section with its `### ADDENDUM-14` sub-section (case tables, both "FOR THE OWNER" sentences, the lines marked `[Corrected in fix round 6`); each sentence the AFTER-BLIND names; the `grep -n -i -w -E 'each|every|all|only|never|always|none|any|exactly'` hits in that STATUS section and the added doc/README lines (control: a planted line). Grading: the AFTER-BLIND's RULED.
**Suite (once).** The whole suite, once. `T.sh` via `runin.py`, cwd `Q/h6`: build; fmt `--all --check`; clippy `--all-targets --locked -- -D warnings`; test `--locked -- --test-threads=1 --nocapture`; `-- --list`; the four `cargo deny … check licenses` targets. Every exit; the list against `<ev5>/logs/list5.txt`, each difference named.

## 5. NO GO (CLOSED)
- **(R6-C)** On a path whose lines round 6 changed: a program at the name that the app does not hold (one that answers, or one that gives no usable answer) is sent more than the status request (a stop, a signal, an `end`, a filing); a daemon is started while the probe gives no usable answer; a page check that refuses a program that answers and is not held returns with another line standing; the tray's Start session or app start replaces that line where the order says it must stay; a mutant not red as the AFTER-BLIND rules. Paths the AFTER-BLIND's RULED list carries are not graded against the lane.
- **(R6-W)** a sentence of section 4's words false at H6, graded as the AFTER-BLIND rules.
- **(R6-S)** item S fails; the suite fails (any step).
- Else: Major, Minor or Note by effect.

## 6. The verdict
**Line 1 `GO`, `GO WITH NOTES` or `NO GO`**; line 2 `head f2c74c06a79b027ea6180d8626cdb569d8ce2c7f`. GO = no section-5 reason, no Major. Then: BLUF; facts; BLIND LIST R6, both times; a section per item; **Findings against the lane** (rating, file:line, reproduction, fix; on NO GO a CLOSED fix list), **against the coordinator** (the orders, ADDENDUM-13 and ADDENDUM-14, each item by name); **For the owner** (plain sentences, at least those the AFTER-BLIND's RULED orders there); **NOT CHECKED** (window, tray, a real Tauri command, PC, …), with one plain line saying whether you ran the README "Build and test" block as written, and if you did not, that you did not.

## 7. Rules
- **STOP:** anything not settled here, a forbidden path, a literal failing after ONE correction: question in STATUS, `STOP Q<n>`; go on with the rest.
- **Bounds:** the suite and each mutant once; nothing more built.
- **Never:** edit, commit, push, merge, remove; run in `<proj>/worktrees`, `<ev5>` or another seat's folder; write outside `Q`, STATUS, verdict, evidence; start `coagent-app`, a Claude session or a model; `launchctl`, `osascript`, real `ipconfig`, login items, macOS dialogs, PC programs; listen beyond `127.0.0.1` or `Q`; the owner's real home.
- **After compaction:** re-read this brief, any `…R6_ADDENDUM*`, STATUS, and post-blind the AFTER-BLIND file.
- **Done:** line 1 replaced; `VERDICT WRITTEN: <line 1>` last in STATUS; `pgrep -fl qa-s6-<hex>` and `lsof -nP -iTCP:7443` show nothing of yours; LaunchAgents record 1 = record 0; `MANIFEST.sha256` last.

## RULED BY THE COORDINATOR
Friday, 2026-12-07; binding.
1. H6 = the line above `READY FOR QA SERVICES R6` in the lane's STATUS = `ls-remote origin services`, read at READY.
2. Time: about 60 minutes as an aim. Past 100 minutes, write what is left in STATUS and go on; do not stop to ask. If over, cut only the one mutant the AFTER-BLIND names as the cut (NOT CHECKED).
3. A sixth NO GO goes to the owner.
4. No merge of main this round; ADDENDUM-10's merge round comes after this check.
5. Which mutants you run: in the AFTER-BLIND.
