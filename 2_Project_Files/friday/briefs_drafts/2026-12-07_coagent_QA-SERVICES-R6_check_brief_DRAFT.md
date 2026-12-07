READ WHOLE FIRST; no answers here. Readings and substance rulings: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_QA-SERVICES-R6_AFTER-BLIND.md`, opened only after your blind list is in STATUS with its time.

**Fixed** (write `"${H6}:path"`): `H6={{HEAD}}`; `HEAD5=b7182a39f572eaa80a2a6360bb192b9b0497ef25` (diff base); `B=6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d`; `M={{MAIN}}` (main).
**Names:** `<proj>`=`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent`; `<repo>`=`<proj>/2_Project_Files` (read verbs only); `<rev>`=`/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review`; `<ev5>`=`<rev>/gate_services_r5_tests` (read only); `Q`=`/private/tmp/qa-s6-<hex>`; `mod.rs`=`apps/desktop/src-tauri/src/service/mod.rs`.

You are a NEW seat, **QA-SERVICES-R6**: the sixth check of `services` (CoAgent), round 6 only. Five ended NO GO. Answers come only as a briefs-folder file `2026-12-07_coagent_QA-SERVICES-R6_ADDENDUM*`.

# Round 6's lines: do they do what was ordered, and what do they break in the functions they sit in?

**Owner (verbatim).** "One more short round, then a check of those lines".
**Ordered** (round 6, `HEAD5..H6`, one commit): `page_ask`'s repeat arm and its doc; app start's leftover-relay line (`start`); `found`'s doc; `stop_ours` after a probe that gets no usable answer; `session_end`'s probe match; two doc comments (`stop_ours`, `session_end`) only where the round makes them false; `tray.rs`'s `start_session` menu arm; `apps/desktop/README.md` lines 47-49; rows `pl`, `pe`, `pep` and a new `#[test]` in `tests/sv_stranger_never_running.rs`; row `m`'s count, its doc and one assert in `tests/sv_one_stop_request.rs`. **This is a SHORT check of those lines** and of what they can break in the functions they sit in. **Out of scope:** the rest of the lane; earlier rounds' items; merging main; a lock redesign.

## 0. First acts
1. Verdict FIRST, `IN PROGRESS`: `<rev>/gate_SERVICES_R6_verdict.md`; evidence `<rev>/gate_services_r6_tests/`.
2. STATUS `<proj>/5_Project_History/STATUS_QA_SERVICES_R6.md`, updated every 20 minutes; last line `IN PROGRESS: …`, `STOP Q<n>` or `VERDICT WRITTEN: <line 1>`.
3. `<hex>`: `python3 -B -c 'import secrets; print(secrets.token_hex(3))'`.
4. Facts (one differs: `STOP Q1`): `ls-remote origin services main` = H6, M; `$HEAD5` an ancestor of `$H6`; `rev-list --count $HEAD5..$H6` = 1; `merge-base $H6 $M` = B; no merges in `$B..$H6`; ONLY the last two lines of `<proj>/5_Project_History/STATUS_SERVICES.md` (H6, `READY FOR QA SERVICES R6`); `ls -la ~/Library/LaunchAgents | shasum -a 256` (record 0).

## 1. THE BLIND PART
**MAY read:** `<rev>/gate_SERVICES_R5_verdict.md`; `apps/desktop/src-tauri/src/` and `apps/desktop/README.md` at HEAD5 and H6, and `git diff $HEAD5 $H6` restricted to those paths; `apps/desktop/ui/`. **NOT:** `tests/`; commit messages; the lane's STATUS (beyond item 0.4); `…SERVICES_ADDENDUM-*` or other `…QA-SERVICES-R6_*` files.
**STATUS heading `BLIND LIST R6`:** (a) Each function the diff changes (name them from the diff): each probe or request in it (`git grep -n 'daemon::probe(\|\.call(\|\.ask('` at H6, count; control HEAD5) and, for a program at the name that (i) answers and is not held, (ii) gives no usable answer: what is sent, the line after, `gen`, owner, watchers, app.log. (b) Each caller of `stop_ours` (count by grep, with a positive control): its arm when `stop_ours` returns without stopping; the line the owner then sees; whether `died` or a watcher can still act, and what it does next. (c) Each `set_line(` reachable while the owner is `Foreign`: the line standing after the next page check, tray Start session and app start; worse/same/better than HEAD5, why. (d) End over a program that gives no usable answer, Mac and PC: sent, words, line, the failed-filing mark; vs HEAD5. (e) Your attacks, their lines, the item that runs each. Then `date`; then the time you open the AFTER-BLIND file.

## 2. After the blind list: read WHOLE
The AFTER-BLIND file (it binds); in its folder `2026-12-07_coagent_SERVICES_ADDENDUM-13_line-says-so-and-silent-holder.md` and `2026-12-07_coagent_SERVICES_ADDENDUM-13_second-reader_findings.md`; the lane's STATUS from `## ADDENDUM-13 (fix round 6)` on, and each line in it marked `[Corrected in fix round 6`; `git diff $HEAD5 $H6` whole (tests included); the commit message. **The lane's words are CLAIMS.** Before any run: your (a)-(d) against the lane's case tables, with the deciding lines.

## 3. Where you work
**Never `cd`.** `python3 -B`.
- **Trees:** `git init Q/gho`; `git -C Q/gho fetch '<repo>' services`; `Q/h6` = `git archive $H6` untarred. Mutant copies of `Q/h6` as the AFTER-BLIND names them, each by a script asserting its anchor once in its file (`diff -r`: that hunk only); you take each anchor from H6 and write it in STATUS before the copy is made.
- **Tools:** links `Q/tools/cargo/bin`, `Q/tools/rustup` → `<proj>/tools/…`; dirs `Q/tools/home`, `Q/tools/tmp`, `Q/logs`. `<ev5>/scripts/runin.py`, `T.sh`, `mutate.py`, `strip_named.py` copied to `Q/w/` (sha256 first; `qa-s5-184b8b` → yours; `/h5/` → `/h6/`; changes in STATUS). `cargo fetch --locked`, also with `--manifest-path apps/desktop/Cargo.toml`. cwd `Q/h6`: `CARGO_TARGET_DIR=Q/tr cargo build --locked -p coagent-daemon -p coagent-cli --bins`.
- **Targets EMPTY, never reused:** `Q/tr`, `Q/th` (suite), one `Q/t<mutant>` per mutant. **A run counts only if its log shows `Compiling coagent-app v0.0.1 (Q/<copy>/apps/desktop/src-tauri)`**. Scratch `Q/it`, one `Q/i<letter>` per mutant (each at most 32 bytes, README "Build and test"); `COAGENT_TEST_BIN_DIR=Q/tr/debug`. Socket paths ≤ 103 bytes. A red run's leftovers: SIGTERM, then `pgrep` empty.
- **Before each build or test:** 8 GiB free on `/private/tmp`, 2 on `/Volumes/Laptop-DEV`, else `STOP Q-DISK`; `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` 0-2; one run at a time.

## 4. What to check (CLOSED; time each run)
Each: FOUND / TESTED (and NOT) / HOW.
**S. Scope.** `diff --name-only $HEAD5 $H6`; each `diff -U0` hunk named and mapped to an order item and its FILES line; **every changed line the order did not ask for, listed**; in `mod.rs` and `tray.rs` the functions the order does not name byte-equal (`strip_named.py`, with a control that fails); `session.rs`, `state.rs`, `daemon.rs`, `client.rs`, `lib.rs`, `commands.rs`, `BACKLOG.md`, `apps/desktop/ui/` unchanged by `diff --quiet` (control: `mod.rs`); no Cargo, lock, manifest or `crates/` change.
**R. Rows (by the suite).** Quote `pl`, `pe`, `pep`, row `m`; read each new assert (can it pass emptily?). The lane's red-first copy and its list of earlier mutant copies (RE-RUN / NOT RE-RUN): CLAIMS; lay each against the diff and the functions it names.
**M. Mutants.** As the AFTER-BLIND rules. cwd the copy: `cargo test --manifest-path apps/desktop/Cargo.toml --locked --test <binary> -- --test-threads=1 --nocapture`. Quote each panic. Pass, or red elsewhere only: a finding.
**W. Words (READ against the code).** True or false at H6: README:72 and the sentences at HEAD5 `mod.rs:11-13`, `state.rs:19-20` (follow them at H6); README:47-49; the doc comments of every function the diff changes; each doc and README line the diff changes; the lane's ADDENDUM-13 section (its case tables and its "FOR THE OWNER" sentence included) and its lines marked `[Corrected in fix round 6`; each sentence the AFTER-BLIND names; the `grep -n -i -w -E 'each|every|all|only|never|always|none|any|exactly'` hits in that STATUS section and the added doc/README lines (control: a planted line).
**Suite (once).** `T.sh` via `runin.py`, cwd `Q/h6`: build; fmt `--all --check`; clippy `--all-targets --locked -- -D warnings`; test `--locked -- --test-threads=1 --nocapture`; `-- --list`; the four `cargo deny … check licenses` targets. Every exit; the list against `<ev5>/logs/list5.txt`. [SLOT 3: Friday rules]

## 5. NO GO (CLOSED)
- **(R6-C)** An action whose lines round 6 changed sends a program at the name that the app does not hold (one that answers, or one that gives no usable answer) more than the status request: a stop, a signal, an `end`, a filing; a page check that refuses a program that answers and is not held returns with another line standing; the tray's Start session or app start replaces that line where the order says it must stay; a mutant not red as item M says.
- **(R6-W)** a sentence of section 4's words false at H6 (graded as the AFTER-BLIND rules).
- **(R6-S)** item S fails; the suite fails (any step).
- Else: Major, Minor or Note by effect.

## 6. The verdict
**Line 1 `GO`, `GO WITH NOTES` or `NO GO`**; line 2 `head {{HEAD}}`. GO = no section-5 reason, no Major. Then: BLUF; facts; BLIND LIST R6, both times; a section per item; **Findings against the lane** (rating, file:line, reproduction, fix; on NO GO a CLOSED fix list), **against the coordinator** (the order, ADDENDUM-13); **For the owner** (2-3 plain sentences); **NOT CHECKED** (window, tray, a real Tauri command, PC, …), with one plain line saying whether you ran the README "Build and test" block as written, and if you did not, that you did not.

## 7. Rules
- **STOP:** anything not settled here, a forbidden path, a literal failing after ONE correction: question in STATUS, `STOP Q<n>`; go on with the rest.
- **Bounds:** the suite and each mutant once; nothing more built.
- **Never:** edit, commit, push, merge, remove; run in `<proj>/worktrees`, `<ev5>` or another seat's folder; write outside `Q`, STATUS, verdict, evidence; start `coagent-app`, a Claude session or a model; `launchctl`, `osascript`, real `ipconfig`, login items, macOS dialogs, PC programs; listen beyond `127.0.0.1` or `Q`; the owner's real home.
- **After compaction:** re-read this brief, any `…R6_ADDENDUM*`, STATUS, and post-blind the AFTER-BLIND file.
- **Done:** line 1 replaced; `VERDICT WRITTEN: <line 1>` last in STATUS; `pgrep -fl qa-s6-<hex>` and `lsof -nP -iTCP:7443` show nothing of yours; LaunchAgents record 1 = record 0; `MANIFEST.sha256` last.

## RULED BY THE COORDINATOR
Friday, 2026-12-07; binding.
1. H6 = the line above `READY FOR QA SERVICES R6` in the lane's STATUS = `ls-remote origin services`, read at READY.
2. Time: [SLOT 1: Friday rules]
3. After the verdict: [SLOT 2: Friday rules]
4. No merge of main this round; ADDENDUM-10's merge round comes after this check.
5. Which mutants you run: in the AFTER-BLIND.
