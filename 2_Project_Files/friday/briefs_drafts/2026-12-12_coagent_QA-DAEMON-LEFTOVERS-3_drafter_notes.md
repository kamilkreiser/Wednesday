STATE: DRAFTED, NOT SECOND-READ 2026-12-12 20:24 AEDT (opened 20:07; both drafts written; tokens counted; questions in section 7)

# QA-DAEMON-LEFTOVERS-3 check pair: drafter notes

Drafter: in-session drafter for Friday. Scratch folder: `/private/tmp/qdl3d` (helpers `mg.py`, `mgctl.py`, `n3cmp.py`, `anch.py`, `hunk.py`, `own.py`; their outputs `*.out` beside them; `mgw/` holds the three-way files). Nothing else of mine anywhere. In `<repo>` I used read verbs only (`ls-remote`, `cat-file`, `log`, `diff`, `show`, `grep`, `ls-tree`, `rev-parse`, `merge-base`). `git merge-file -p` ran on files under `/private/tmp/qdl3d` only. No cargo, no build, no fetch, no status, no clone.

## 1. Commands run, each with its output (R10)
`R` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`.

1. `date; git -C "$R" ls-remote origin refs/heads/daemon-leftovers refs/heads/main; date` →
   `20:08:21 AEDT` / `cb66050e5b22d0063117cf84234729f1ec6970fc refs/heads/daemon-leftovers` / `4e6673a3e92e539b97cfbb142682ef680f11bb2f refs/heads/main` / `20:08:24`.
2. `git -C "$R" cat-file -t <sha>` for X8, H, AL, MG, M, D → `commit` six times.
3. `git -C "$R" log --first-parent --format='%H %P %ad' --date=iso H..X8` →
   `cb66050e… dfa63a75… 4e6673a3… 2026-12-12 19:52:39 +1100`; `dfa63a75… f12853dd… 19:52:26`; `f12853dd… d596751a… 7034b233… 17:51:52`; `d596751a… 1e563bb7… 17:51:09`; `1e563bb7… 58ef160f… 17:46:37`. (Friday's chain, re-made: equal.)
4. `git -C "$R" diff --stat H X8` → `14 files changed, 1049 insertions(+), 12 deletions(-)` (re-made: equal to Friday's figure). `--numstat` per path: written in the AFTER-BLIND section 0.
5. `merge-base --is-ancestor`: `H X8` → 0; `AL X8` → 0; `X8 AL` → 1.
6. Per-commit numstat: `H..N0` → engine.rs 2/1, dl_orphan.rs 6/2, dl_saved_port.rs 65/3; `N0..N1` → BACKLOG.md 18/0; `X7..N7` → the app test 5/2. Subjects (`--format='%h %s'`): `cb66050 Take main 4e6673a3 in; BACKLOG.md: main's side first, then this branch's`; `dfa63a7 app test n-3: end on a waiting code also answers pairing_ended: true (the coordinator's ruling)`; `f12853d Take main 7034b233 in; BACKLOG.md and the red script: main's side first, then this branch's`; `d596751 BACKLOG: the retry-clock entry resolved; …`; `1e563bb daemon tests: the relay child's restart on its retry clock keeps status answered; …`.
7. `/usr/bin/python3 -B -I /private/tmp/qdl3d/mg.py` → (whole output in `mg.out`): X7 base `1d4f136d`, lane 14, main 9, both [BACKLOG.md, build.rs, docs/DAEMON.md, red script]; BACKLOG plain exit 1, union main-first True, main+lane-added True, sizes 462494/487693/468523/493722; build.rs plain exit 0 equal True; DAEMON.md plain exit 0 equal True; red script (100755) plain exit 1, union main-first True; `UNLIKE total 0`. X8 base `7034b233`, lane 15, main 2, both [BACKLOG.md]; plain exit 1, union True, main+lane-added True, sizes 468523/493722/469585/494784; `UNLIKE total 0`. `ALL UNLIKE 0`.
8. `mgctl.py` → `control red script, union LANE first equal to X7: False`; `X7 BACKLOG lane-first equal: False | main-first equal: True | lane added 25199 main added 6029`; `X7 control one flipped byte … (not equal): True`; the same three for X8 (main added 1062). Controls fire.
   (A first form of this control used `cd`; the hook refused it; re-made as the Python file.)
9. `n3cmp.py` → `hunk ranges commit / landing: b' -217,13 +217,16 ' / b' -217,13 +217,16 '`; `bodies equal byte for byte: True 862 862`; `sha256 … f216b288d46aaeb4` both; `control (one flipped byte) equal: False`.
10. `shasum -a 256 <e2>/A/landing.diff` → `a3b8ac69fb69e3772ebc9982e27948627fa4630c82b1aaf06627c1e0951bf6af`. `cat` of it: first line `Only in /private/tmp/qdl2-58ef160/h/apps/desktop/src-tauri: gen`, then the `diff -r -u` header and the one hunk.
11. `ls -d` of the three R9 paths → `No such file or directory` for each (verdict, evidence folder, STATUS). Control: `ls <rev> | grep -c -i daemon_leftovers` → 4.
12. `anch.py` → `Y-1 old side at X8 1 new side 0 doubled control 2`; `Y-3 old side at X8 1`; `ensure_own_relay(false) calls 2 true calls 1`; `Y-1 anchor first line at X8: 3450`; `new test fn at X8 1 line 225`; `status assertion message 1 line 265`; `tries assertion message 1 line 269`; `assert! … line 263`; five fix-round test names in the red script: 0 each; control sigterm test 1; `#[test]` in dl_saved_port 5 at X8, 4 at H.
13. `hunk.py` over `<e2>`'s seven `*.applied.diff` → every hunk `old at X8 1 new at X8 0 old in doubled file 2` (y1 1 hunk; y2; y3; x8 2 hunks; x7; x1; x9).
14. `shasum -a 256 <e2>/y1.applied.diff <e2>/y2.applied.diff <e2>/P/tick.py` → `101835759f…a08f`, `6ea17b46…37a2`, `babd1e56…07b8`.
15. `own.py` → H..N0: engine.rs minus 1 plus 2, not-comment 0/0, hunk `-293 +293,2`; dl_orphan.rs 2/6, 0/0, `-169,2 +169,6`; dl_saved_port.rs 3/65, not-comment 0/49, hunks `-90 +90,3`, `-200,2 +202,4`, `-210,0 +215,58`. N0..N1: BACKLOG 0/18 `-2570,0 +2571,18`. X7..N7: app test 2/5 (`-220 +220`, `-226 +226,4`). `S2 H..N0 0 | N0..N1 0 | X7..N7 0 | control D..H 236 | M..X8 365`. dl_saved_port non-doc 193 at H, 243 at N0, prefix True; dl_orphan 221/221 True; engine.rs non-doc equal True, control D/H False.
16. Landing list: `git diff --name-only AL X8` (15) against `git diff --name-only M H` + the app test file, both sorted, `cmp` → silent; `wc -l` 15. (A first comparison against `D..H` was the wrong base: it lists `main`'s M changes too; discarded, said here.)
17. `git rev-parse X8^{tree} H^{tree}` → `77b7c6d6206717ca80cbc21b51da3aaeacf033bd`, `8c38acd90c770e0e987dd286502ed6b3be9571db`; `X8:apps` `2ccd224b91bfc7e4e19bcd0e9965aa511e937208`, `AL:apps` `53ec1ba1406a0f1f2645d9e9182afd4a2f03c619`; `git diff --name-only AL X8 -- apps` → the app test file only.
18. Red script at X8: rows `grep -c '^  "COAGENT_RED'` → 237 (H: 228); `grep -c -w git` → 0 (control `-w cargo` → 4); `grep -n -F dirname` → `14:cd "$(dirname "$0")/.." || exit 99`.
19. `git show X8:rust-toolchain.toml` → `channel = "1.100.0"`, `profile = "minimal"`, `components = ["rustfmt", "clippy"]`; `git diff --quiet H X8 -- rust-toolchain.toml scripts/env.sh` → exit 0.
20. Toolchain folders: `ls <tools>/rustup/toolchains/` → `1.100.0-aarch64-apple-darwin`, `stable-aarch64-apple-darwin`; stable `bin`: cargo, rust-gdb, rust-gdbgui, rust-lldb, rustc, rustdoc (no cargo-fmt, no clippy-driver); pinned `bin`: cargo, cargo-clippy, cargo-fmt, clippy-driver, …, rustfmt; `settings.toml` `default_toolchain = "stable-aarch64-apple-darwin"`; manifest `grep -c -F '1.100.0 (0ef1bc386 2026-11-09)'` → 15 (control `version` → 24); `grep -a -c -F 'overridden by environment variable' <tools>/cargo/bin/rustup` → 1; `'environment override by'` → 0 (exit 1).
21. `ls /private/tmp | grep -c -i '^q3dl'` → 0; `'^qdl2'` → 1 (control); `'^qdl'` → 3. `ls <bd> | grep -c '^2026-12-12'` → 281; `grep -l -i q3dl <bd>/2026-12-12_* | grep -v -c QA-DAEMON-LEFTOVERS-3` → 0; control `grep -l -i qdl2` lists 5 files (two of them the second pair). Prefix `q3dl` chosen because my own scratch `qdl3d` begins `qdl3`.
22. `date; df -g /private/tmp /Volumes/Laptop-DEV; sysctl -n hw.ncpu vm.loadavg; bash …/fleet/heavy_runs.sh` → `20:10:58`; Data 43 GiB available, Laptop-DEV 31; `12`, `{ 3.49 5.79 7.10 }`; `0`. `printf … | wc -c`: `Q` 25, the 79-byte socket form 79, `Q/it` 28.
23. `ls -l /opt/homebrew/bin/node` → link to `../Cellar/node/26.8.1/bin/node`; `/opt/homebrew/bin/node --version` → `v26.8.1`.
24. `head -1 <v2> | od -c` → the line holds `—` (U+2014) after `NO GO `.
25. Code reads at X8 (by `git show "${X8}:…" | sed -n`): engine.rs 1060-1132 (`ensure_own_relay`, the saved-port loop at 1092-1110, `relay_start_failed` 1166-1173, `end_relay_life`, reset at 1128), 1660-1672 (`retry_in_s`), 2524-2548 (`cmd_end`), 3076-3102 (the Down arm), 3445-3455 (`on_tick`), 3495-3506 (`on_relay_exited`); relay_child.rs 189-196 (`identity_survives`), 220-275 (`RespawnClock`), 425-456 (the stop arm); rr_support/mod.rs 25-95; docs/DAEMON.md 586-590. `git grep -n relay_identity_changed` → :125, :294, :295, :1054, :1515, :1585, :3062, :3087, :3088.
26. `git grep -c -i` at X8 over the app's tests and src for `osascript`/`launchctl`/`"open"`/`/usr/bin/open`/`COAGENT_TEST_NODE` → hits in 11 files (launch/mod.rs, plan.rs, login.rs, as_short_code_is_inert.rs, lk_support, ln_mac_start_standin.rs, ln_no_skip_option.rs, ln_support, pk_scripts.rs, sv_login_item.rs, wz_support). Then `git grep -n -i -e osascript -e launchctl -e /usr/bin/open X8 -- apps/desktop/src-tauri/tests` → six lines, each a string constant or a doc line: `ln_mac_start_standin.rs:207` `assert_eq!(MAC_OPENER, "/usr/bin/open");`; `ln_no_skip_option.rs:14` and `:67` (`"osascript"` in a list / a planted text); `ln_support/mod.rs:4` "No test here runs the real `claude`, `/usr/bin/open` or Terminal"; `pk_scripts.rs:62` `"osascript",`; `sv_login_item.rs:4` (a doc line naming `launchctl`). By reading, no app test runs one of them. The QA-APP-LOCK check ran the whole app test set at `AL` today with `COAGENT_TEST_NODE` and its forbidden list (no `launchctl`, no `osascript`) and returned 164/0/0 (`gate_APP_LOCK_verdict.md:8, :43`).
27. `git -C /private/tmp/qdl3d merge-file -p <three X8 BACKLOG files>` → output 494 892 bytes written: `merge-file` runs outside a repository.

## 2. Copied, not re-made (also marked in the AFTER-BLIND)
- TP's two halves at `Q` (needs `rustup` and cargo runs): the form is `<qb2>`'s with new paths.
- Every cargo literal of the brief: (T1)'s block, the clippy pair (its remedy is the second check's own [V2:63, :307]), Y-1's and the variants' runs, the WHOLE red script, the F-F runs, the app's build and test set, (G)'s scratch merge form.
- The lane's figures: suite 93/431/0/2 and `--list` 433 on X7; red subset 26/26 and final 95/436/2 on X7; p1 and p2 figures; the app n-3 pass on X8.
- The second check's figures (F-F, tick probe, Y-2 18 of 18) and QA-APP-LOCK's 164/0/0.
- BACKLOG (c)'s "14 tests" (needs `<v1>`, not read).

## 3. The second verdict's findings against the coordinator, laid against the new brief (by number, [V2:303-310])
1. `<a6>` saw the on_tick gap, ordered BACKLOG only: **not applicable** to this brief as a repair (closed by `<a7>` Item 1); the check re-attacks it (cell (M), Y-1 plus a variant).
2. The new tests have no red row: **carried** (still none: now five, BACKLOG (d)); the brief has (R) count the naming by program; AFTER-BLIND section 7 seeds it; not a ground of this check.
3. n-3 left to the landing: **repaired by the lane** (`N7`); the brief's (A) step 1 compares the bytes (R5), and RULED 7 / AFTER-BLIND (x) make a red app test the lane's.
4. Dictated words (two Minors): **not applicable as a repair** (replaced by `<a7>` Item 4); the check walks the replacements (W), and the brief keeps "dictated text is also against the coordinator" (RULED 6, row W-c).
5. Clippy rule unmeetable from an empty cache: **repaired** (section 3: the clippy pair `--lib` then `--all-targets` in `Q/tclip`; void rule asks the `Checking` line in either log).
6. `od -A x -t x1z` refused: **repaired** (section 0 item 1: `bytes.hex()` or `xxd -p`; the old form named as refused).
7. (G) step 5 untested for a conflict outside BACKLOG: **repaired** (step 5 now resolves the red script too, by union main-first, then builds and runs; any other conflict still reported, row G-e).
8. F-F rule fixed in the brief: **carried** (no objection was raised; (F) copied whole).

## 4. Friday's rulings R1 to R12 laid against the text
- R1 scope: **applied** (brief "What this check covers", cell (D) "What of the second check stands"; AFTER-BLIND ruling (i)).
- R2 the two merges: **applied** (cell (X): per-path blob proof over `ls-tree` + `git merge-file` three-way and union, main-first, controls lane-first and flipped byte; rows X-a to X-e). **Differs** in one point: I chose the `merge-file` method (no `merge-tree --write-tree`, no scratch clone); and a main-first breach with every byte kept is a Minor (X-b), not a NO GO: question 3.
- R3 Y-1 and a variant: **applied** (cell (M); Y-1's edit is in the BRIEF, because the seat must apply it; its expected line only in the AFTER-BLIND; M-d makes a surviving Y-1 NO GO; variant rows M-e to M-i). The variant cell: **proposed** M-f / M-f2 for the two declared limits: question 1.
- R4 the lane's limits as attack list: **applied** (suite, clippy pair, fmt, WHOLE red script, app's whole set `--locked` from empty `Q/tapp`, F-F carried whole); P1 to P4 only in the AFTER-BLIND section 2.
- R5 n-3 bytes: **applied** ((A) step 1, row A-a); my own reading: equal (862 bytes).
- R6 words: **applied** ((W), rows W-a to W-g; per-mode walk; the unchanged DAEMON.md sentence included; the lane's one-word departure in BACKLOG (d) is row W-e).
- R7 the table: **applied** (section 5, one table; walked: section 5 below). **Repaired** from the second pair: its verdict rule gave a Notes-only check two sentences (GO and GO WITH NOTES); this brief's verdict table separates them.
- R8 machine: **applied** (slot rule copied; serial runner; `LC_ALL=C pgrep`; `Q` = 25 bytes, name 12 characters; prefix counted 0 with control; floors 8/6 on the system disk and the drive; pattern holds `Q` only). Load at my read 3.49 (Friday expected four heavy seats; the brief says so).
- R9 evidence and paths: **applied** (three paths named, absent by `ls`; hex rule; nothing in the worktree, no push).
- R10 literals: **applied** for every read-verb literal (section 1 above); every cargo literal marked UNRUN in the brief and COPIED in the AFTER-BLIND; anchors counted 1 by program (Y-1 old side 1, doubled 2).
- R11 tokens: **applied** (counts in section 6 below).
- R12 first lines: **applied** (line 1 "From Friday (laptop coordinator)"; para 2 independent, Opus; para 3 the three paths).

## 5. The verdict table walked (R7)
Each cell's results enumerated against its rows; the FIRST matching row applies:
- (D): scope breach → D-a; landing-list breach → D-b; else D-c. Complete.
- (X): bytes of its own → X-a; order only → X-b; markers → X-c; message → X-d; else X-e. (Markers with every byte otherwise kept: X-a would not fit since the blob then equals none of the three; X-a fires first. Acceptable: both are N1.)
- (T1): T-a … T-h; a fmt/clippy report on a lane path the delta did not write is T-b (the lane lands it). Complete.
- (M): Y-1 → M-a, M-b, M-c, M-d (all outcomes of two runs after the re-run: both red at the named line / a run red at another property line / fixture only / green or crash); the six-file run's other tests → M-a2; variants → M-e, M-f, M-f2, M-g, M-h (EQUIVALENT), M-i. Complete; no row has two sentences (the earlier M-h with two outcomes was split).
- (R): R-a F-F; R-b lane row; R-c/R-d other rows with the `AL` control; R-e once-only; R-f harness; R-g final clean; R-h none.
- (F): F-a, F-b, F-c (second series), F-d.
- (A): A-a bytes; A-b fmt on the file; A-c offline missing; A-d lock/Rust; A-e red at X8 only; A-f red at both; A-g once-only, other fmt, or no n-3 line printed; A-h none. (The earlier A-h with a second sentence was folded into A-g.)
- (W), (G), (N): one sentence each row; G-d now includes a clean merge (it had no row before my walk).
- Verdict: NO GO / GO WITH NOTES / GO / no verdict while a never-cut cell waits on a STOP. One applies to each state.

## 6. Issue tokens (by program, Python over the files)
Python over each file at 20:24 (the `@@LSREMOTE-LINE@@` token removed before counting the other `@@`): brief: line 1 `<HH:MM>` 1, whole file `<HH:MM>` 1, `@@LSREMOTE-LINE@@` 1, other `@@` 0. AFTER-BLIND: line 1 `<HH:MM>` 1, whole file `<HH:MM>` 1, `@@LSREMOTE-LINE@@` 0, `@@` 0. (Hunk headers are written as bare ranges, e.g. `-217,13 +217,16`, so that no `@@` enters either file.)
After the counts, one `sed -i ''` on the brief corrected three row-range references (`T-a to T-h`, `M-a to M-i` twice); counts taken after it.

## 7. Questions for Friday
1. Rows M-f / M-f2 (declared limits): a surviving variant that is one of the two cases the lane's BACKLOG (a) declares not held is a Note when no input moves it, and a Major plus a finding against the coordinator (NOT a NO GO) when an input moves it. Confirm, or rule it NO GO (N2) by the second pair's ruling (ii), which made any moved survivor on the lane's new branch a NO GO.
2. Row A-e / RULED 7: a red app test at X8's daemon that is green at AL's daemon is NO GO (N8, a new kind), not a landing condition, because the lane now carries the n-3 change. Confirm.
3. Row X-b: a hand-resolved file with every byte of both sides kept but the lane's side first is a Minor, not a NO GO (R2 says "in the order the orders rule"). Confirm or make it N1.
4. Row R-c: a row of `main`'s not RED at X8 is a NO GO (N4) only when the same row is RED at AL (an extra heavy build `Q/al` / `Q/tal`); else R-d Major for the owning lane. Confirm the cost.
5. Floors kept at the second pair's 8 GiB (system disk) and 6 GiB (drive); `<a8>` gave the lane a 10 GiB floor on `/private/tmp`. Keep 8 or raise to 10?
6. Time ruled "about four hours": my estimate of the runs alone is suite ~35 min, WHOLE red script ~95 min (237 rows), F-F ~25 min, app build and set ~15 min, Y-1 and one variant ~20 min, plus waits. Confirm four hours, or five.

## 8. What I could not verify
- Any cargo, rustup or test literal (not run by rule).
- Whether any app test needs a forbidden program at run time: by `git grep` and reading of the six hit lines, none does; not run.
- BACKLOG (c)'s "14 tests" against `<v1>` (not read).
- Whether the clippy pair's `Checking` line appears as the second check reported.
