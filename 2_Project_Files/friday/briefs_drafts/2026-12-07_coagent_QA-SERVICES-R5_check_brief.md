READ WHOLE FIRST; no answers here. Readings and substance rulings: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_QA-SERVICES-R5_AFTER-BLIND.md`, opened only after your blind list is in STATUS with its time.

**Fixed** (write `"${HEAD5}:path"`): `HEAD5=b7182a39f572eaa80a2a6360bb192b9b0497ef25`; `A11=a2260ed99f2d83bd4d136a63728aaa5c009842e0`; `H4=21374a5e38578211ff076d5cea3a680cbefdc67f` (diff base); `B=6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d`; `M=c2f59eb8d130cb592ea3a9e8f101737b1141abdb` (main).
**Names:** `<proj>`=`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent`; `<repo>`=`<proj>/2_Project_Files` (read verbs only); `<rev>`=`/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review`; `<ev4>`=`<rev>/gate_services_r4_tests` (read only); `Q`=`/private/tmp/qa-s5-<hex>`; `mod.rs`=`apps/desktop/src-tauri/src/service/mod.rs`.

You are a NEW seat, **QA-SERVICES-R5**: the fifth check of `services` (CoAgent), rounds 4 and 5 together. Four ended NO GO; **a fifth goes to the owner**. Answers come only as a briefs-folder file `2026-12-07_coagent_QA-SERVICES-R5_ADDENDUM*`.

# A program the app does not hold: refused, shown, sent nothing more, at every owner action?

**Owner (verbatim).** "Fix the code, one short check" / "End and File away update the status line when they meet a foreign program, with one new test for it; then one short check of that point only. You do nothing further. The sentence becomes true." Then "b — Fix the code, then the one short check"; option b: "The page's commands go behind the same check as the service actions: if the program answering is not ours, the command is refused, the status line says so, and the foreign program is sent no request. …"
**Ordered.** Round 4 (`H4..A11`): `file_log`'s and `session_end`'s refusal arms call `found`; rows `se`, `sfa`. Round 5 (`A11..HEAD5`): `Service::page_ask`, the check before each page request, used by six `commands.rs` commands and the tray's `live`; rows `ps pi pj pa pv pw`, control `pg`, a source test with seven red controls. **Out of scope:** the fourth check's items 1-3, F3-F6; merging main; a lock redesign.

## 0. First acts
1. Verdict FIRST, `IN PROGRESS`: `<rev>/gate_SERVICES_R5_verdict.md`; evidence `<rev>/gate_services_r5_tests/`.
2. STATUS `<proj>/5_Project_History/STATUS_QA_SERVICES_R5.md`, updated every 20 minutes; last line `IN PROGRESS: …`, `STOP Q<n>` or `VERDICT WRITTEN: <line 1>`.
3. `<hex>`: `python3 -B -c 'import secrets; print(secrets.token_hex(3))'`.
4. Facts (one differs: `STOP Q1`): `ls-remote origin services main` = HEAD5, M; `$H4`, `$A11` ancestors of `$HEAD5`; `rev-list --count $H4..$HEAD5` = 2; `merge-base $HEAD5 $M` = B; no merges in `$B..$HEAD5`; ONLY the last two lines of `<proj>/5_Project_History/STATUS_SERVICES.md` (HEAD5, `READY FOR QA SERVICES R5`); `ls -la ~/Library/LaunchAgents | shasum -a 256` (record 0).

## 1. THE BLIND PART
**MAY read:** `<rev>/gate_SERVICES_R4_verdict.md`; `apps/desktop/src-tauri/src/`, `apps/desktop/README.md` at H4, A11, HEAD5, and diffs; `apps/desktop/ui/`. **NOT:** `tests/`; commit messages; the lane's STATUS; `…SERVICES_ADDENDUM-*` or other `…QA-SERVICES-R5_*` files.
**STATUS heading `BLIND LIST R5`:** (a) each hit of `git grep -n 'daemon::probe(\|\.call(\|\.ask('` at HEAD5 (count; control H4): its arm for a daemon the app does not hold: line, `gen`, owner, watchers, relay, sent. (b) End, File away, `page_ask`: each state at that arm; worse/same/better than H4, why. (c) Each command and `live`: via `page_ask`? sent to such a program? (d) Each `page_ask` branch: sent, line, app.log, lock time. (e) Your attacks, their lines, the item that runs each. Then `date`; then the time you open the AFTER-BLIND file.

## 2. After the blind list: read WHOLE
The AFTER-BLIND file (it binds); in its folder `2026-12-07_coagent_SERVICES_ADDENDUM-11_end-and-file-away-status.md` and `2026-12-07_coagent_SERVICES_ADDENDUM-12_page-commands-behind-the-check.md`; the lane's STATUS from `## ADDENDUM-11 (fix round 4)` on; `git diff $H4 $HEAD5`; the commit messages. **The lane's words are CLAIMS.** Before any run: your (a)-(d) against the lane's lists, with the deciding lines.

## 3. Where you work
**Never `cd`.** `python3 -B`.
- **Trees:** `git init Q/gho`; `git -C Q/gho fetch '<repo>' services`; `Q/h5` = `git archive $HEAD5` untarred. Mutant copies of `Q/h5`, each by a script asserting its anchor once in `mod.rs` (`diff -r`: that hunk only): `m26`, `mse` delete the `self.found(st, s);` after the log line `File away the log refused…`, `End refused…`; `mn7` writes `false && ` after `if ` in the guard `Probe::Up(s) if !self.ours(`… above that File away line; `m27` the same in `page_ask`'s `if !Service::held(st, &s) {` above `if matches!(st.owner, Owner::Foreign) {`.
- **Tools:** links `Q/tools/cargo/bin`, `Q/tools/rustup` → `<proj>/tools/…`; dirs `Q/tools/home`, `Q/tools/tmp`, `Q/logs`. `<ev4>/scripts/runin.py`, `T.sh` copied to `Q/w/` (sha256 first; `qa-s4-2bd51c` → yours; `/h/` → `/h5/`; `deny` loop appended; changes in STATUS). `cargo fetch --locked`, also with `--manifest-path apps/desktop/Cargo.toml`. cwd `Q/h5`: `CARGO_TARGET_DIR=Q/tr cargo build --locked -p coagent-daemon -p coagent-cli --bins`.
- **Targets EMPTY, never reused:** `Q/tr`, `Q/th` (suite), `Q/t26`, `Q/tse`, `Q/tn7`, `Q/t27`. **A run counts only if its log shows `Compiling coagent-app v0.0.1 (Q/<copy>/apps/desktop/src-tauri)`**. Scratch `Q/it`, `Q/ia`-`Q/id`; `COAGENT_TEST_BIN_DIR=Q/tr/debug`. Socket paths ≤ 103 bytes. A red run's leftovers: SIGTERM.
- **Before each build or test:** 8 GiB free on `/private/tmp`, 2 on `/Volumes/Laptop-DEV`, else `STOP Q-DISK`; `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` 0-2; one run at a time.

## 4. What to check (CLOSED; time each run)
Each: FOUND / TESTED (and NOT) / HOW.
**S. Scope.** `diff --name-only` for `$H4 $A11`, `$A11 $HEAD5`; each `diff -U0` hunk named and mapped to its round's order (item, FILES); in `commands.rs`, `tray.rs` the functions the order does not name byte-equal; `BACKLOG.md`, `state.rs`, `daemon.rs`, `client.rs`, `lib.rs` unchanged by `diff --quiet` (control: `mod.rs`).
**R. Rows (by the suite).** Quote `se`, `sfa`, `ps`-`pw`, `pg`, the seven red-control lines; read that each control changes only its own body.
**M. Mutants.** cwd the copy: `cargo test --manifest-path apps/desktop/Cargo.toml --locked --test sv_stranger_never_running -- --test-threads=1 --nocapture`. RED: `m26` at `sfa`; `mse` at `se`; `m27` at `ps`; `mn7` at a File away assertion (name it). Quote each panic. Pass, or red elsewhere only: a finding.
**W. Words (READ against the code).** True or false at HEAD5: the three sentences (at H4 README:71, `mod.rs:11-12`, `state.rs:19-20`); each doc and README line the diff changes; the lane's per-action list and send-site table; each lane sentence the AFTER-BLIND names; the `grep -n -i -w -E 'each|every|all|only|never|always|none|any|exactly'` hits in the lane's STATUS from `## ADDENDUM-11` and the added doc/README lines (control: a planted line).
**Suite (once).** `T.sh` via `runin.py`, cwd `Q/h5`: build; fmt `--all --check`; clippy `--all-targets --locked -- -D warnings`; test `--locked -- --test-threads=1 --nocapture`; `-- --list`; `for t in aarch64-apple-darwin x86_64-apple-darwin x86_64-pc-windows-msvc aarch64-pc-windows-msvc; do cargo deny --manifest-path apps/desktop/Cargo.toml -t "$t" check licenses; echo "STEP deny $t exit $?"; done`. Every exit; the list against `<ev4>/T_list.txt`.

## 5. NO GO (CLOSED)
- **(R5-C)** End, File away or `page_ask` over a program the app does not hold returns with a running-kind line or sends it more than one status request; a page command or `live` not through `page_ask`; a mutant not red as item M says.
- **(R5-W)** a sentence of section 4's words false at HEAD5 (graded as RULED 3).
- **(R5-S)** item S fails; the suite fails (any step).
- Else: Major, Minor or Note by effect.

## 6. The verdict
**Line 1 `GO`, `GO WITH NOTES` or `NO GO`**; line 2 `head b7182a39f572eaa80a2a6360bb192b9b0497ef25`. GO = no section-5 reason, no Major. Then: BLUF; facts; BLIND LIST R5, both times; a section per item; **Findings against the lane** (rating, file:line, reproduction, fix; on NO GO a CLOSED fix list), **against the coordinator** (both orders); **For the owner** (2-3 plain sentences); **NOT CHECKED** (window, tray, a real Tauri command, PC, README "Build and test", …).

## 7. Rules
- **STOP:** anything not settled here, a forbidden path, a literal failing after ONE correction: question in STATUS, `STOP Q<n>`; go on with the rest.
- **Bounds:** the suite and each mutant once; nothing more built.
- **Never:** edit, commit, push, merge, remove; run in `<proj>/worktrees`, `<ev4>` or another seat's folder; write outside `Q`, STATUS, verdict, evidence; start `coagent-app`, a Claude session or a model; `launchctl`, `osascript`, real `ipconfig`, login items, macOS dialogs, PC programs; listen beyond `127.0.0.1` or `Q`; the owner's real home.
- **After compaction:** re-read this brief, any `…R5_ADDENDUM*`, STATUS, and post-blind the AFTER-BLIND file.
- **Done:** line 1 replaced; `VERDICT WRITTEN: <line 1>` last in STATUS; `pgrep -fl qa-s5-<hex>` and `lsof -nP -iTCP:7443` show nothing of yours; LaunchAgents record 1 = record 0; `MANIFEST.sha256` last.

## RULED BY THE COORDINATOR
Friday, 2026-12-07; binding.
1. HEAD5 = the line above `READY FOR QA SERVICES R5` in the lane's STATUS = `ls-remote origin services`, read 2026-12-07.
2. Besides the lane's mutants (`m26`, `m27`) you run `mn7` and `mse`.
3. A command the owner can reach that still sends a program the app does not hold more than the one status request, while the README says "each of its actions" and "never sent anything", makes that sentence false: a Major, under R5-W (the owner ruled that the sentence becomes true).
4. Time: aim about ninety minutes; if over, cut only `m26` (NOT CHECKED). Past 150 minutes write what is left in STATUS and go on; do not stop to ask.
5. A fifth NO GO goes to the owner. No merge of main this round.
