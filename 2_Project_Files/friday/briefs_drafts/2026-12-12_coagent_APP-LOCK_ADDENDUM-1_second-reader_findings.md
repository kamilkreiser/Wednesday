STATE: IN PROGRESS Sat 12 Dec 2026 16:52:24 AEDT

# APP-LOCK ADDENDUM-1, second reader findings

FINAL: 2026-12-12_coagent_APP-LOCK_ADDENDUM-1_seat-ended-at-1644_FINAL.md (cp of the DRAFT at 16:52, DRAFT untouched). After edits: `wc -l -c` 73 13466; `<HH:MM>` count 1 (grep -o -F | wc -l), control `AEDT` 3.

## Checks
(a) Facts, re-made 16:53:
- `ls -la -T <apl>/logs`: 27 files (wc -l of ls: 27). DRAFT listed 9 "among others"; the full set adds `lockcmp.log`, `denyhelp.log`, nine `after-*.log`, `slot-fault.log`, `slot-build.log`, five data files (`metadata.json`, `old.lock`, `root.lock`, `mutant.lock`, `backlog.base`). No clippy/root/test/pin log. REPAIRED (section 1 lists all 27).
- `tail -n 3 build.log`: `Finished \`dev\` profile [unoptimized] target(s) in 35.55s` / `exit=0` / `2026-12-12 16:12:24 AEDT`. Matches.
- `git -C '<wt>' rev-parse HEAD`: 7034b233cfd781eec5802c97550e67fd95d0bacb. Matches. Upstream read: `fatal: no upstream configured for branch 'app-lock'`.
- `shasum -a 256` lock: 39dcf3b18daf7835ec5e73137f1242b12026c11dadbfe50e599f713dad1987e2 = STATUS 4.3. Matches.
- `ls-remote origin refs/heads/main refs/heads/app-lock`: main 7034b233cfd781eec5802c97550e67fd95d0bacb, no app-lock line. Matches.
- STATUS `ls -la -T`: 3348 bytes, 12 Dec 16:39:26 2026; last line `IN PROGRESS: clippy waiting for a slot at 16:39:26 (loads 3.08 8.67, heavy count 0)`. Matches.
- `heavy_runs.sh`: 0. Matches.
- Processes 16:53: `ps -axo pid=,comm=` cargo|rustc count 0, control zsh|bash 13. Left-over listing (A6 literal): only my own zsh and grep lines. ADDED to section 1.
- build.log `Compiling coagent-app v0.0.1` (grep -c -F): 1; full brief line with `(<wt>/apps/desktop/src-tauri)`: 1; control `Finished` 1, `Compiling` 303. Reported to Friday only, NOT put in the FINAL as a fact.
(b) Step A literals: A1 ls-remote ran, as named. A2 both ran, as named. A3 NOT run (hook); form `git --no-optional-locks -C '<wt>' status --porcelain` is identical to brief 4.1/4.3/4.5/Logs uses. A4 ran, as named. A5 `ls -la <apl>/tools`: three links cargo/rustup/tauri-kit, targets exist; `rustc -V` through the start form (COAGENT_TOOLS, CARGO_TARGET_DIR=<apl>/app, RUSTUP_TOOLCHAIN=1.100.0, bash -c ". '<wt>/scripts/env.sh' && rustc -V"; env.sh read first: sets PATH/homes only) printed `rustc 1.100.0 (0ef1bc386 2026-11-09)` = STATUS 4.0; `which node` /opt/homebrew/bin/node = STATUS 4.0. A6 listing ran (no pid). Kill not run. All named paths exist.
(c) WHOLE/CUT/ABSENT over every log: DRAFT rule misclasses. MAJOR, REPAIRED:
- `item0.log` ends `porcelain-end` + date (exit lines inside) -> DRAFT rule says CUT -> re-run 4.0 (incl. `worktree add`), contradicting section 2. Now: not classed, 4.0 replaced by step A.
- nine `after-*.log` (end with porcelain-end + shasum line) and three `slot-*.log` (end with uptime + date) -> DRAFT says CUT -> "re-run that step". Now: companion evidence, no class, never re-run; slot-clippy without clippy.log = clippy ABSENT.
- `lockcmp.log` ends `exit=1` + date -> DRAFT says WHOLE judged by its row -> a 4.4 helper failure (STOP Q3) vs "leave both". Now: not classed, VOID, no STOP.
- `lockcmp2.log` last VERDICT line is `OUTSIDE the allowed kinds` (the planted control's); first is `inside`. A seat reading the tail could STOP Q3. Now named explicitly.
- Data files had no class. Now: data, no class; `backlog.base` used in 4.7 only if wc gives 2473 / 468523, else `backlog-r2.base`.
- `denyhelp.log`: WHOLE exit=0 (unmentioned in DRAFT).
- Registry `ls` of 4.6 has no log: re-make light before pin.log (added).
- Unknown file -> STOP Q7 (added). Result now: WHOLE fault, metadata, lockdiff, lockcmp2, denyhelp, deny, pinver, build; ABSENT clippy, root, test, pin; none CUT.
(d) Brief vs addendum:
- 4.0: DRAFT replaced only step 2 + one 4.9 row; steps 1, 3, 4 re-done as A1/A5 checks but 4.0's other row not replaced. Minor, REPAIRED (4.0 whole and both rows replaced by step A).
- Where/Slot/Logs: no contradiction. `chain45.sh` re-use would collide (begins with build; step.sh exits 90 on an existing log). Added: never run.
- File names: arrival.log, <name>-r2.log, app2, root2, backlog-r2.base, issued name `...ADDENDUM-1_seat-ended-at-1644.md`: none holds a forbidden word. Forbidden-word grep over the FINAL: 6 lines, all prose (start form, begins).
- Prompts: issued name holds `_coagent_APP-LOCK_ADDENDUM-1` and ends `.md`: fits. But the DRAFT, FINAL and this findings file ALSO fit the rule. Minor, REPAIRED (only the file the pane line names; _DRAFT/_FINAL/_second-reader_findings are not instructions). Friday: consider moving these out of the folder or relying on that line.
- Q7: brief 0, STATUS 0, control Q6 in brief 2. Free.
- 4.9 rows: DRAFT said "outcome rows of 4.9 stand as written" yet its CUT corrupt-target case overrides 4.5's "build failing for any cause -> STOP Q4". REPAIRED (section 2 bullet: widened, that one case not Q4).
- A6 DRAFT: "A pid it names ... stop it" = any pid; brief stops only coagentd/coagent. MAJOR (g), REPAIRED.
(e) Outcome table: DRAFT row "A1 to A5 -> go to B" skipped A6 (REPAIRED: go to A6; A6 rows go to B); A6 had no row for a non-coagent pid (added, STOP Q7). Step B had no table: ADDED (8 rows); CUT row and corrupt-target row de-overlapped ("save the one case of the next row"); build pass row names the Compiling line so it does not overlap the void row.
(f) app2/root2: COLLISION in DRAFT (4.5 void rule's `<apl>/app2` "used from then on" vs addendum's corrupt-target `app2`; two causes could each make it). REPAIRED: one `app2` = the ONE new empty app target, made at most once for either cause, then build re-run into it and used for clippy/test/pin; `root2` same for root (test bin dir becomes root2/debug); second cause -> STOP Q4.
(g) Licence: A6 kill widened (fixed); chain45.sh (fixed). No push/fetch/install/second resolve/kill-by-name granted. Q7 STOPs say changing/stopping nothing.
(h) `<HH:MM>`: 1.
(i) FINAL read whole at 16:55 after all but three one-line edits (lockcmp wording, build pass row, section 1 heading); those three confirmed by grep count 1 each at 16:56.

STATE: DONE Sat 12 Dec 2026 16:56:01 AEDT
