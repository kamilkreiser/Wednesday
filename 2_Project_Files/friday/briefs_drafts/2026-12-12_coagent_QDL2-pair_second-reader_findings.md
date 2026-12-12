# QDL2 pair: second reader's findings (2026-12-12, 11:45 to about 12:05 AEDT)

Files written (both complete before this one):
- `2026-12-12_coagent_QDL2-pair_brief_FINAL_UNREAD-BY-FRIDAY.md` (174 lines, 71 007 bytes; issue as `2026-12-12_coagent_QA-DAEMON-LEFTOVERS-2_check_brief.md`)
- `2026-12-12_coagent_QDL2-pair_after-blind_FINAL_UNREAD-BY-FRIDAY.md` (111 lines, 29 252 bytes; issue as `2026-12-12_coagent_QA-DAEMON-LEFTOVERS-2_AFTER-BLIND.md`)
Method: each FINAL was made by `cp -n` of its candidate and then repaired with exact-string edits (same result as a whole-file write; the candidates are untouched). `<HH:MM>` is kept once in each file for Friday.

Marks: [RAN] = run by me with git read verbs on R, `ls`, `wc`, `shasum`, `df`, `sysctl`, `od`, or Python over `git show` output (scratch `/private/tmp/claude-501/s/440978779392/scratchpad/qdl2r/`). [REASONED] = my reading, not run. I built nothing, ran no cargo, no rustup, no test, and wrote nothing in R.

## Facts checked [RAN], all as the pair states unless a Major or Minor says otherwise
- `ls-remote` at 11:45:17: `daemon-leftovers` 58ef160f…, `main` 1d4f136d… (as Friday's 11:43 read). `cat-file -t` commit for H, H1, D, M. `--is-ancestor` H1 H 0, M H 0.
- First-parent H1..H: X 78e12ef5… (parents H1, M, 08:40:56), f20ad9bd… 08:48:58, H 08:48:58.
- `diff --numstat X H`: the 7 paths and figures as stated; 310 insertions, 6 deletions. `diff --name-only M H` = `D H1` (14; `cmp` silent; control with a name dropped fires). `M X` = `D H1`; `H1 X` = `D M` (59; both `cmp` silent). The 13 lane paths but BACKLOG: no diff H1 to X.
- Trees: X^{tree} 2e3ca74c…, H^{tree} 8c38acd9…; `apps` c7c8b601… at H and M; every crate under `crates/` but `coagent-daemon` equal at M and H; relay_child.rs, build.rs, tests/common, tests/gate, tests/rr_support, docs/M0-OUTCOMES.md equal at H1 and H; engine.rs differs (control).
- BACKLOG: D 426 922 B, M 462 494, H1 440 760, X 476 332 / 2 530 lines / blob 117922ce…, H 483 041 / 2 570; M prefix of X; X's tail = H1's bytes after D; X prefix of H (control: flipped byte not a prefix); 0 marker lines at X and H; 40 lines, 8 entries appended.
- The four new tests at H: lines 92, 203 (dl_saved_port), 172 (dl_orphan), 65 (dl_cert_line). **Bodies read whole**: each holds `<a6>`'s sketch's assertions, messages and order, re-wrapped by `cargo fmt`. What each must go red on: X-8 → `slowest < 2 s` (the first assertion after the loop); X-7 → `assert_ne!(now, saved, "a new port: no try later than 3 s …")`; X-1 → `line.ends_with("; its relay was stopped by pid")` (the `KILLED` assertion before it holds under X-1); X-9 → `lines == 2` after `texts == 2`. These match the AFTER-BLIND's expected reds.
- Product anchors at H: engine.rs:1058, :1092, :3096, :3450, :3502; relay_child.rs:433. Y-T two-line anchor counts 1 at H (2 doubled), starts at :3449. x1/x7/x8/x9 hunks: old sides 16/7/7+7/8 lines, each counted 1 at H1 and at H, new sides 0 (after fixing my parser for the tab in the `+++` header). sha256 of the four diffs, p.py, lib.py as stated; p.py 358 lines, lib.py 247; the four `qdl-cf0e2be` path lines at p.py:197, :352, lib.py:5, :246.
- Red script at H: 228 rows (227 at H1); regex selects 17 (16 at H1; 6 at D). The added row as stated. Row comments :318-324 name no new test as an opposite; none of the four new names is in the script (count 0; control the SIGTERM name 1). The script calls no `git` (`cd` and `. scripts/env.sh` at :14-15); RED_ONLY matches the variant name (:342); final run `-p coagent-daemon -p coagent-mcp` (:368).
- docs/DAEMON.md: the round's three sentences are `<a6>` Item 7 (b)'s words byte for byte, re-wrapped; the pre-existing sentence "The relay child's later restarts (on its retry clock, after its exit) keep their single try." is re-wrapped too, so it is a changed line and in cell (W)'s scope (it is the sentence Y-T bears on).
- engine.rs comment hunk :3083-3084 as stated.
- Toolchain: rust-toolchain.toml as stated; `<tools>/rustup/settings.toml` default `stable-aarch64-apple-darwin`; stable's bin lacks cargo-fmt and clippy-driver, 1.100.0's has both; the 1.100.0 manifest names `1.100.0 (0ef1bc386 2026-11-09)`; `<tools>/cargo/bin/rustup` holds "overridden by environment variable" (1) and not "environment override by" (0); env.sh:20-24 as stated.
- App: test :220/:224/:226 and :64, :139 as stated; README :96-117 run form; root Cargo.toml:20 exclude; dl_end_status.rs :64-74 as stated; **`apps/desktop/src-tauri/Cargo.toml:28` depends on `coagent-daemon` by path** (new fact, used below).
- Fisher controls: 3/20 v 1/20 → 0.3025; 4/10 v 0/10 → 0.0433; the lane's 2/10 v 0/10 → 0.2368.
- Disk 125 GiB `/private/tmp`, 34 GiB Laptop-DEV; load 5.67; 12 CPUs; `qdl2` prefix count 0; `dl6-3019ce` present; first verdict line 1 holds the long dash.

## Outcome table (built from the FINAL brief's text; one sentence each)
| step | result | the one sentence |
|---|---|---|
| 0 ls-remote | dl not H / main not M / fails twice / cat-file missing | STOP Q1 / RULED 4 (MN) / STOP Q1 / STOP Q1 |
| 0 ancestry | H1 H or M H not 0; control H M prints 0 | STOP Q1; STOP Q1 (added) |
| 0 first-parent | not one two-parent oldest | STOP Q1 |
| 0 <ls> tail / prefix / mkdir control | unlike | STOP Q1 (mkdir control added) |
| 0 TP half 1, half 2, control | unlike | STOP Q6 |
| 3 socket > 103 / red script calls git / floor / load ≥ 8 / HOME moved | | STOP Q1 / STOP Q8 (added) / STOP Q-DISK / wait / STOP Q4 |
| 3 leftover process; light run compiled | | Minor against the test; slot-slip Note |
| 4 results 1-6 | void, HOME, edit fails, instrument miss, floor/load, timing red | as listed; result 1 now excludes (A)'s offline build |
| (D) any unlike | | N1 |
| (X) unlike | lane byte / new path; else | N1; Note against the merge-in |
| (T1) | compile fails; other STEP failure; fmt/clippy on a lane path; on main's file; red twice lane; red twice main-only; red once; list removed/added; none | (a0) N6; STOP Q8; (a) N6; (b) Note; (c) N6; (d) Major; (e) Note; (f) N6/Note; (g) |
| (M) X-mutants | kill expected line / other property line / fixture listed / green or crash or X-1 green once | RULED 2 (a) / (b) / (b2) STOP Q8 / (c) N2 |
| (M) own | equivalent; survives, input moves; survives, none; older code | (d) Note; (e) N2; (f) Major; (g) Note |
| (R1) | F-F row; V12 row; lane row not RED twice / RED once; wrong line; pre-lane row not RED twice; final run red; Cargo.lock changed | (a) via (F); (a)+(d) N3 (added); (b) N4 / Note; (c) N4; (d) N3; (e) T1 grades; STOP Q8 (added) |
| (R2) | own test red own line; own test red other line; other test red; own test not red | no finding; N4 (added); Note or Minor; N4 |
| (F) | no not-RED; not higher; higher, then higher / not; void twice; Fisher control misses | RULED 6 (a); (b) Major; (c) N3 / (b); STOP Q2; STOP Q5 |
| (P) | differs in kind at H; probe cannot run; mutant figures | N2; Note + NOT checked; evidence only |
| (A) | red H end-read, green D; red H other line, green D; Rust compile error; offline failure; red both; green H; control run cut | RULED 9 (a); (a2) (added); (a3) (added); step 3 last sentence; (b); (c); step 2's D probe is the control (added) |
| (W) | protection wider; false; wider untested; narrower; wording; true | RULED 7 (a)-(f) |
| (G) | step 1 fails; MG = M; MG not commit or not descendant; landed; tree proof differs; BACKLOG-only conflict; other conflict/build fail/new red | NOT checked; no build; Note vs coordinator; nothing more; STOP Q1; no finding; Major for the merge-in |
| (N) | hit on an added line or message; X-identical line; trailer only; control misses | N7; listed; listed; STOP Q5 |
| any cap full | a further reason | "Past a cap": Major over the cap (added) |

## Majors (each: what, where, what I changed)
1. **TP could not be done in the order the brief set** (section 0 TP, section 1, (T1)). TP's second half was "the fmt step of (T1)", but TP must come "before any build" and the blind part builds `Q/h` before (T1). Changed: the second half is now a light `cargo fmt --version` / `cargo clippy --version` run in the start form before any build, requiring the `command -v cargo` path, `rustc 1.100.0 (0ef1bc386 2026-11-09)`, `0ef1bc386` on both lines and none of the four words, with the stable/1.100.0 `ls` control; the first half now requires "begins … and holds …" (the exact string kept as expected). Section 4 result 1's "(but (T1)'s fmt step)" exclusion removed; (T1)'s note rewritten.
2. **The void rule did not check which toolchain ran** (section 3 Toolchain, section 4 result 1, (R1)). It voided only on env.sh's line and the four words; a run on `stable` that happened not to need fmt/clippy (every build and test) would count. Changed: VOID also when `command -v cargo` is not `/private/tmp/qdl2-58ef160/tools/cargo/bin/cargo`, `rustc --version` is not `rustc 1.100.0 (0ef1bc386 2026-11-09)`, or the start line lacks `RUSTUP_TOOLCHAIN=1.100.0`; every bare cargo command in (M), (R2), (F), (A), (G), `Q/h1` is named the inner command of the start form; (R1)'s command now prints `command -v cargo`, `rustc --version` and `TC` into `red.log` before the script.
3. **The clippy trap** (section 3 Targets, section 4 result 1). "A run counts only if its log … shows `Compiling coagent-daemon`" applied to every run, so (T1)'s clippy step (which prints `Checking`) could be voided. Changed: the Compiling rule is for `cargo build`/`cargo test`; clippy is asked for `Checking coagent-daemon v0.0.1 (<tree>/…)`, never `Compiling`; fmt for neither; (A)'s app build compiles the daemon crate (Cargo.toml:28) and its binaries are proven by `Q/th`'s and `Q/td`'s logs.
4. **The V12 row had no grade** (RULED 5 (a)). Both `seal_without_place` rows were "graded in (F) only", but (F) and RULED 6 grade only the F-F row on `recovery_repro`. Changed: V12 (`recovery_model`) is reported beside (F) and graded by RULED 5 (d) as a pre-lane row (N3). Question 1.
5. **(T1) results with no sentence.** A compile failure at H, and an fmt/clippy report on a lane line the round did not write, matched no grade. Changed: (a0) a compile failure → N6 (other STEP failure → STOP Q8); (a) now covers every path of `git diff --name-only M H` (with (b), main's unchanged files, it covers the whole space since H contains M). Question 2.
6. **Cell (A) results with no or two sentences** (RULED 9, (A) step 3, section 4 result 1). No sentence for: a red at H on a non-`end` line; a Rust compile error in the app (the app compiles `H`'s daemon crate); the control run cut by RULED 1. Two sentences for "a tool missing" in the app build (result 1 VOID → STOP Q2, and step 3's fallback). Changed: added (a2) Major + LANDING CONDITION, (a3) Major + LANDING CONDITION if the error names the daemon crate or a lane path, else Note; step 2's D probe stands as the cut control; result 1 now excludes (A)'s app build. None is a NO GO (Friday's ruling 2 kept). Question 3.
7. **(R2) and N4** — the row's own test red only on a wrong line had no sentence, and section 5's N4 named only (R1). Changed: RULED 5 (R2) adds "N4, as (R1) (c)"; N4 now names (R2) runs.
8. **A reason past a cap had no sentence** (section 5). With N2 capped at 4 and up to 4 re-applied mutants, a (P) difference or Y-T under (e) would have nowhere to go (the first verdict's own cap problem). Changed: added "Past a cap": a Major "over the cap (N<k>)", in the closed fix list; the cap excuses nothing. Question 4.
9. **Fixture red with two readings** (AFTER-BLIND section 1; RULED 2 (b2)). The fixture list omitted `"relay pid"`, `"guard pid"` (dl_orphan's `expect`s, which `<a6>` R2 lists), the `wait_gone` labels, "/bin/ps runs", the `end` assertion and "the guard had to be killed", and panics in `tests/common`/`rr_support`; such a red would be `red by crash` → N2 on a setup line. And X-1's three runs could mix (a) and (b2) with no rule. Changed: the list is rebuilt from the bodies at H; (b2) names `wait_gone` and the shared helpers; (M) says a listed fixture red goes to (b2), not `red by crash`; (b2) says how X-1's three runs combine.
10. **Small outcome gaps** (section 0, section 3, (R1)): `--is-ancestor H M` printing 0, the mkdir control not 1, the red script calling `git`, and `Cargo.lock` changing in (R1) had no sentence. Changed: STOP Q1, STOP Q1, STOP Q8, STOP Q8.

## Minors
1. Both candidates ended in stray `</content>` / `</invoke>` lines (brief :175-176, AFTER-BLIND :108-109): removed.
2. Blind-file leaks: "cell (A)'s result (RULED 9 grades it as a landing condition)" (presumes the outcome) → "(RULED 9 grades it)"; (A) step 3 "the test's printed `n-3:` line" (points at the case) → "every line the test prints that holds an `end` answer"; N1 "the 14 paths" → "exactly the paths of `git diff --name-only D H1`". RULED 2 (f) kept but worded "when `<a6>` itself names that branch". BL item (3) still asks about `on_tick` vs `on_relay_exited`; I kept it (a question, no answer).
3. "a tree may hold two targets" was false (`Q/h` holds `th`, `thr`, `tffh`, `tapp`) → "several"; `Q/h1`, `Q/th1`, `Q/tgapp` added to the tree/target lists; `Q/h1`'s `--no-run` build added to the heavy-run order.
4. zsh trap: a loop variable named `path` empties `PATH` (I met it); one clause added to "Fixed".
5. AFTER-BLIND: the mutant diffs' `+++` header ends in a TAB and a date; "take the path up to the tab" added (my own parser failed once on it).
6. Words rule (e): AFTER-BLIND 5.8 "the lane's own runs never execute it" had no covering row → "the daemon suite and the red script do not build it … and the lane says it did not run it"; the §4 table's "the daemon suite never runs its tests" → "`cargo test -p coagent-daemon` and the red script do not build its tests". RULED 3's "a wrapper that never changes folder … holds no cargo-fmt or clippy" given its row (settings.toml default stable; stable's bin lists) and reworded.
7. `[DR-PROPOSED]` marks and the drafter's marks line struck in the brief's RULED section; Friday's ten rulings written into the AFTER-BLIND as (ii) (question 1), (vi) (questions 2, 3) and (vii) (questions 4 to 10). Nothing in either file says otherwise.
8. AFTER-BLIND (iii) updated to the new TP form (and the KNOWN-TOOLS ADDENDUM-4 P1/void form named beside AUDIT-NOTES P0).
9. [SR] facts added to the AFTER-BLIND (BACKLOG figures now measured, the 17 rows split 11/6, toolchain facts, the app's daemon dependency, row comments); its NOT READ footer says what the second reader read.
10. Not changed, for Friday: (T1) (d) is near-unreachable for the daemon suite, since every daemon test builds on `coagent-daemon`, which the lane changed, so any red twice is (c) N6. Harmless; it is the stricter reading.

## What I did NOT check
- Nothing was run: the `rustup show` output, the fmt/clippy version lines, the app's offline build, every UNRUN literal.
- The 25 protected sha256 at H (only that main and the round do not touch those paths, by the path lists).
- `<v1>` beyond line 1; `[V:n]` citations; `<a1>`-`<a5>`; `<lb>` outside :180-274; `<qb>` outside its (F)/(R1) lines; the first check's AFTER-BLIND; `heavy_runs.sh`'s content.
- The panic message form of `wait_gone` and the `Run` methods in `tests/common`/`rr_support` (the fixture list names them by function).
- `<e1>/P/p.py` beyond its path lines; whether it runs at H.
- The commit messages of H1..H; the lane STATUS beyond a filtered tail.
- README line numbers to the line (the run block is :104-117).

## Questions for Friday (each with my recommendation)
1. V12 row (`seal_without_place` on `recovery_model`) not RED twice: grade it as a pre-lane row, N3 (my repair), or carry the first check's "graded only through (F)"? *Recommend N3 as repaired: (F) never runs V12, so "through (F)" grades nothing.*
2. (T1) (a) widened to every lane path (not only the round's lines) → N6. *Recommend yes: the lane lands with both, and with (b) the two cover every file.*
3. Cell (A) new grades (a2) and (a3): Major against the lane plus a LANDING CONDITION, never a NO GO. *Recommend yes; it keeps your ruling 2 and gives a red outside the `end` read, or an app that no longer compiles against the lane's daemon crate, a place to go.*
4. Over-the-cap reasons as Majors "over the cap", in the fix list. *Recommend yes (your C-5 ruling: a cap excuses nothing).*
5. The ADDENDUM file name the check waits on is `…_QA-DAEMON-LEFTOVERS-2_ADDENDUM-<n>*.md`; the `*` part is yours. *Recommend you keep it free of merge, push, start, deploy, continue, resume, archive, begin, proceed.*

READER DONE
