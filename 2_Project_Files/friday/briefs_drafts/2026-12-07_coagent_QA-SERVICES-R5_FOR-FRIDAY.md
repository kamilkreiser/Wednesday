FOR FRIDAY: QA-SERVICES-R5 drafts, 2026-12-07 (brief drafter). Not for the check seat.
Files: `2026-12-07_coagent_QA-SERVICES-R5_check_brief_DRAFT.md` (i), `2026-12-07_coagent_QA-SERVICES-R5_AFTER-BLIND_DRAFT.md` (ii), this file (iii), all in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/`.
Instruments: Read tool; `git --no-optional-locks -C '<repo>'` show / grep / ls-tree / ls-remote / rev-parse / diff --stat / cat-file / log; `ls -d`, `wc`, `df -g`, `heavy_runs.sh`, `sed`/`grep` over files saved from `git show` into my scratchpad. Nothing built or run in the project.

## 1. Slots Friday fills
1. `<HEAD5>` in (i) (header, sections 0, 3, 4, 6) and (ii) (header, sections 1-4): the line above `READY FOR QA SERVICES R5` in the lane's STATUS, with `git ls-remote origin services`. At drafting the STATUS ended `IN PROGRESS: ADDENDUM-11 read; re-reading …` (read by `tail -3`); `services` = `21374a5…` (ls-remote).
2. The AFTER-BLIND file's ruled name. (i) points at `…_QA-SERVICES-R5_AFTER-BLIND.md` (no `_DRAFT`), as R4 did; it does not exist yet (`ls -d`: No such file).
3. (ii)'s last heading "RULED BY THE COORDINATOR" is empty. Points for it:
   a. A4 (NOTE 7's optional mutant: `file_log`'s refusal arm disabled, must FAIL): run it or not. (i)'s bounds allow it only if named there.
   b. The commands.rs question: (i) asks the check to judge whether the page's direct `Client` commands are "actions" in README:71, graded R5-W only "for an action the owner can reach". If the check finds them covered, the sentence cannot be made true inside the ruling ("You do nothing further"). Friday may want to rule now how that is graded (R5-W, or a named finding for the owner).
   c. Time: (i) says "aim about sixty minutes", no cut order (there is nothing to cut). R4 had a 150-minute go-on rule in its RULED section.
4. Size: (i) is about 12.4 KB, over the 6-10 KB target. I kept the R4 mechanics whole (facts, set-up, floors, never-list, end checks); the cut would have to come from those.

## 2. Command literals in (i) that I did NOT run (all UNRUN)
- `python3 -B -c 'import secrets; print(secrets.token_hex(3))'`
- `ls-remote origin services main`, `rev-parse services` (RAN at `21374a5`, not at `<HEAD5>`); `merge-base --is-ancestor $H4 $HEAD5`; `merge-base $HEAD5 $M`; `log --merges --oneline $B..$HEAD5`; `diff --numstat $H4 $HEAD5`; `ls -la ~/Library/LaunchAgents | shasum -a 256`
- `git grep -n 'daemon::probe('` (at either head); `git diff $H4 $HEAD5 -- apps/desktop/src-tauri/src`
- `git init Q/gho`; `git -C Q/gho fetch '<repo>' services`; `mkdir Q/<n> && git -C Q/gho archive <sha> | tar -x -C Q/<n>`; `diff -r Q/h4 Q/h4n`; `diff -r Q/h5 Q/m26`
- `cargo fetch --locked` (twice); `CARGO_TARGET_DIR=Q/tr cargo build --manifest-path Cargo.toml --locked -p coagent-daemon -p coagent-cli --bins`
- `cargo test --manifest-path apps/desktop/Cargo.toml --locked --test sv_stranger_never_running -- --test-threads=1 --nocapture` (on `Q/h4n` and `Q/m26`)
- `diff --name-only $H4 $HEAD5`; `rev-list --count $H4..$HEAD5`; `diff -U0 $H4 $HEAD5 -- <mod.rs>`; `diff --quiet $H4 $HEAD5 -- BACKLOG.md apps/desktop/README.md apps/desktop/src-tauri/src/service/state.rs`
- `grep -n -i -w -E 'each|every|all|only|never|always|none|any'`
- `T.sh` via `runin.py` with the appended `for t in … cargo deny … check licenses; echo "STEP deny $t exit $?"; done`
- `pgrep -fl qa-s5-<hex>`, `pgrep -fl coagentd`, `pgrep -fl 'coagent relay'`, `lsof -nP -iTCP:7443`, `du -sh Q`
- `bash …/heavy_runs.sh` RAN once (printed `1`); `df -g` RAN (`/private/tmp` volume 54 GiB free, `/Volumes/Laptop-DEV` 21 GiB free).
Read, not run: `<ev4>/scripts/runin.py` (16 lines, 1 `qa-s4-2bd51c`; it sources `Q/h/scripts/env.sh`, and `scripts/env.sh` exists at `21374a5` by `cat-file -e`), `T.sh` (7 lines, 3 `qa-s4-2bd51c`, no `deny` step, cwd and list path name `Q/h` and `Q/logs`). The brief's "cwd `Q/h5`" means the check must also change `runin.py`'s `Q + '/h/scripts/env.sh'` to `/h5/`: (i) says "`qa-s4-2bd51c` → your name; cwd `Q/h5`" and leaves that edit to the seat [REASONED: it is the same edit].

## 3. Line numbers cited, with the line seen at `21374a5` (`git show`)
`mod.rs`:
- :11-12 `//!   adopted; anything else → left alone, never stopped or sent anything, and shown as not the` / `//!   app's from the probe that meets it: every action's own, or the held daemon's periodic one`
- :289 `pub fn file_log(&self) -> Result<bool, String> {`; :293 `let st = self.inner.st.blocking_lock();`; :296 `Probe::Up(s) if !self.ours(&st, &s, rec.as_ref()) => {`; :299 `}`
- :423 `pub fn start(&self) -> Line {`; :562 `fn ours(&self, st: &St, s: &Status, rec: Option<&DaemonRecord>) -> bool {`; :563 `Service::held(st, s) || self.adoptable(s, rec).is_ok()`
- :594 `fn not_ours(&self, st: &mut St, s: &Status, why: &str) {` (:595 `st.gen += 1;`, :596 `st.owner = Owner::Foreign;`, :600 `self.set_line(Line::RunningOutsideUnchecked);`)
- :604-607 `found`'s doc ("on every action (start, a start that lost the lock, the watchers, a restart after a death, / reload, Start session, a stop)"); :608 `fn found(&self, st: &mut St, s: Status) -> bool {`
- :750 `Service { inner: i }.died(gen);`; :786 `let Some(s) = up else {`; :789 `st.owner = Owner::Ours(Ours {`; :794 `return Err(StartError::NotReady);`; :846 `if st.gen != gen`; :908 `if st.gen != gen || st.done {`; :925 `return;`
- :1054 `pub fn session_start(&self) -> Result<String, String> {`; :1096 `if !Service::held(st, &s) && !self.found(st, s) {`; :1102 `self.found(st, s);`
- :1310 `pub fn session_end(&self) -> Result<bool, String> {`; :1314 `let mut st = self.inner.st.blocking_lock();`; :1315 `let st = &mut *st;`; :1320 `Probe::Up(s) if !self.ours(st, &s, rec.as_ref()) => {`; :1323 `}`
- :1393 `pub fn reload(&self) {`; :1405 `Probe::Up(s) if !Service::held(st, &s) => {`; :1410 `self.found(st, s);`; :1411 `}`
- :1438 `pub fn quit(&self) -> QuitOutcome {`; :1450 `let ours = matches!(probe, Probe::Up(s) if self.ours(st, &s, rec.as_ref()));`; :1496 `pub fn logout_stop(&self) {`; :1547 `fn logout_daemon(&self, held: Option<u32>) {`; :1550 `if held == Some(s.pid) || self.adoptable(&s, rec.as_ref()).is_ok() {`; :1571 `pub fn quit_timed_out(&self) -> bool {`; :1577 `let probe = daemon::probe(&self.inner.client);`; :1637 `pub fn stop_for_uninstall(…)`; :1647 `Probe::Up(s) if !self.ours(st, &s, rec.as_ref()) => return Err(E::Foreign),`
`state.rs:19-20` `/// app would give it now): left alone, never stopped, sent nothing; this line, not a running` / `/// one, from the probe that meets it; Start session refused until it is gone.`
`apps/desktop/README.md:71` begins "A CoAgent program that this app did not start or cannot vouch for …" and holds "The app checks which program answers at each of its actions and, while it holds a program of its own, every 10 seconds; …". README :101-114: the "Build and test" block with the four-target `cargo deny` loop (:111-113).
`daemon.rs:338-339` `#[derive(Debug, Clone, Copy, PartialEq, Eq)]` / `pub struct Status {` (the reader cited :339).
Test file: :107 `fn not_running`, :125 `fn every_action`, :136 the End assertion, :139-143 the File away assertion, :158-159 the ONE `#[test] fn sv_stranger_never_running()` holding every row, :526 `fn rb_wc_rows`, :564 `for (row, session) in [("wc", false), ("wcs", true)] {`. `sv_adopt_only_protected.rs:99` `assert_eq!(s.session_end(), Err(END_NOT_OURS.to_string()), "{row}");`, :107 `at(&log, "End refused");`. `sv_support/mod.rs:145` `mac_probe`, :405 `swap`, :412 `others`, :504 `stops`.
`commands.rs` (page commands): :18 `cmd_status`, :28 `cmd_invite`, :35 `cmd_join`, :72 `cmd_activity`, :95 `cmd_verify_start`, :102 `cmd_verify_confirm` call `client.call(…)` directly; :47 `cmd_end` → `session_end`; :89 `cmd_audit_seal` → `tray::seal_if_live` (`tray.rs:66`, :71 `svc.file_log()`); :118 `cmd_session_start` → Service. `stop_for_uninstall`'s only caller `uninstall.rs:127`; `git grep -i uninstall` in tray.rs, commands.rs, lib.rs: 0 lines.
None of these line numbers appear in (i) except README:71, mod.rs:11-12, state.rs:19-20 (as `H4` places); (ii) cites :562-564, :594-602, :750, :786-794, :846, :1096, :1410 and the test lines above, plus the B TABLE's own.

## 4. Could not establish
- `<HEAD5>`; anything at it; whether the lane's new row is a new `#[test]` or inside `sv_stranger_never_running()` (at `21374a5` there is one `#[test]` for all rows, so the must-fire run executes every earlier row first; the check's "fail AT the new row's End step" covers that).
- Socket length of the new row's tags under `Q/it`, `Q/if`, `Q/im` (R4's longest under `Q/it` was 101 of 103; `if`/`im` are the same length as `it`).
- `cargo-deny` is in `<proj>/tools/cargo/bin` (`ls | grep -i deny`); not run.
- Whether F5 and F6 of the fourth verdict are in `BACKLOG.md` (the order's draft says F3, F4 are; F5, F6 "go to the merge-in or a words lane"). (i) names F3-F6 as out of scope, not as in BACKLOG.
- Whether Quit or logout over a stranger can leave a running-kind line the owner sees (order item 3's STOP Q10 condition): not read.

## 5. Faults found in the ORDER (ADDENDUM-11) while laying the check against it
1. Item 3's list of functions that probe for an action (start, Start session, End, File away, reload, Quit, logout, `stop_for_uninstall`) omits `quit_timed_out` (:1571, probe :1577), which the same item names in the :1023 correction; and "logout" can mean `logout_stop` (:1496) or `logout_daemon` (:1547, the probe :1549). The check's blind (a) finds probes by `git grep 'daemon::probe('`, so it will meet both.
2. Item 4's reason says "Every line you change is one of the two arms, and both have their own red control here." Item 2 gives `file_log`'s arm a mutant (`m11_26`); `session_end`'s arm has only the red-first copy (the test red on the pre-fix code), no mutant at the fixed head [REASONED]. The sentence is true only if the red-first copy counts as that arm's control. (ii) section 4 asks the check to judge it.
3. The order does not name the lane brief's section 7(c) (README "Build and test" block from a fresh target); the reader flagged it; (i) lists it under NOT CHECKED for the check.
4. Not a fault: the order's line numbers (:289, :296-299, :1310, :1314-1315, :1320-1323, :1405-1411, :1096, :1102, :604-607) all match `21374a5`.

## 6. Section lists: R4 pattern beside this brief
R4 brief: header (placeholder, fixed facts, seat, marks, names) / title / The scope / OUT of scope / 0 First acts / 1 THE BLIND PART / 2 After the blind list / 3 Where you work / 4 What to check (S, 1, 2, 3, R, suite, 4, Time) / 5 NO GO / 6 The verdict / 7 Rules / RULED BY THE COORDINATOR / FOR FRIDAY TO RULE / NOT READ / UNRUN.
R5 brief (i): header (placeholder, fixed facts, seat, names) / title / owner's ruling + Ordered + Out of scope / 0 First acts / 1 THE BLIND PART / 2 After the blind list / 3 Where you work / 4 What to check (S, 1 code, 2 row + must-fire, 3 mutant, 4 words, suite) / 5 NO GO / 6 The verdict / 7 Rules. Cut: marks legend, item R, harness rows, time cut order, RULED/FOR FRIDAY/NOT READ (moved here).
R4 AFTER-BLIND: 1 drafter's readings / 2 lane's claims / 3 faults in the order / 4 Friday's words / 5 FOR FRIDAY TO RULE / NOT READ / RULED. R5 (ii): 1 the order, findings asked by name / 2 B TABLE whole / 3 to attack (A1 NOTE 8, A2 drafter's warning, A3 adoptable-not-held, A4 NOTE 7 mutant) / 4 the narrowing / 5 not established / RULED (empty).

## 7. Paths named in (i) and (ii), printed by `ls -d` at drafting
Present: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts`; `…/2026-12-07_coagent_SERVICES_ADDENDUM-11_end-and-file-away-status.md`; `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_SERVICES.md`; `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/services`; `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/cargo/bin`; `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/rustup`; `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_SERVICES_R4_verdict.md`; `…/m1_review/gate_services_r4_tests` and its `scripts/`; `…/gate_services_r4_tests/T_list.txt`; `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh`; `~/Library/LaunchAgents`. `<proj>` and `<repo>` are parents of printed paths; repo paths (`mod.rs`, `state.rs`, `README.md`, the test file, `commands.rs`, `tray.rs`, `lib.rs`, `uninstall.rs`) by `git ls-tree` at `21374a5` (7 + 1 matched).
Absent (to be made by the check or Friday; `ls -d`: No such file): `…/m1_review/gate_SERVICES_R5_verdict.md`, `…/m1_review/gate_services_r5_tests`, `…/5_Project_History/STATUS_QA_SERVICES_R5.md`, `…/2026-12-07_coagent_QA-SERVICES-R5_AFTER-BLIND.md`. `/private/tmp` seat folders present: `pc-04e53e`, `qa-s2-f3efdf`, `qa-s3-95859e`, `qa-s4-2bd51c`, `qa-sv-4d3cea`, `sv-42f31e` (no `qa-s5-*`).
