VERDICT: NO GO — head 6c2db79743a91bd9483d8204f16cd0c192c45782

Check QA-APP-NOTES, the first independent check of lane APP-NOTES (`git diff M H`, `M` = 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac, 15 commits, 35 paths). 2026-12-12. `main` was `M` at both my reads.

## BLUF
1. Every item the orders named is built, or held as ruled. What stops the landing is small: one sentence that promises more than the code does, and two ordered behaviours that work but that no test holds. All three are small fixes.
2. The whole suite is green at `H`: 75 result lines, 185 passed, 0 failed. At `M`: 68 lines, 164 passed, 0 failed. No test was removed; the 21 added are the lane's.
3. The launch file removed and refused what the orders say in all 14 of my name rows. On 12 ways of writing a folder the panel never said OK where the file then refused, and the folder rule answered as ordered on 45 folders.
4. Scope is clean, all pinned texts are byte-equal, and `main` has not moved, so the merged tree is `H` itself. The owner's one real launch is still to come.
5. New: four sentences that are false in a corner (Major, small effect). One is an uninstall message that can name the wrong folder; no product code calls that uninstall yet.

## Section 0 and the toolchain
- 13:03:55 to 13:04:08: `ls-remote`: `app-notes` = `H`, `main` = `M`. The four SHAs are commits; `M` is an ancestor of `H` (0), not the reverse (1); 15 commits, none with two parents; the lane's last two lines as named. `qapn` count 0, then 1.
- `node` at /opt/homebrew/bin/node: v26.8.1. `/bin/sh` is `/bin/bash` (3.2). 12 CPUs. 111 and 32 GiB free at the start.
- TP: half 1 `1.100.0-aarch64-apple-darwin (overridden by environment variable RUSTUP_TOOLCHAIN)`; half 2 cargo from `Q/tools`, `rustc 1.100.0 (0ef1bc386 2026-11-09)`, fmt and clippy of the same commit; the control as named.
- One `STOP Q8` was written at 13:11 (does a `remove_file` in a test helper count as N1?). Friday answered it at 13:34 (ADDENDUM-1 of this check): graded by its table, three Minors in one finding, not N1.

## The blind part
Complete and the AFTER-BLIND first opened on 2026-12-12 at 13:08:12 AEDT (one command wrote the list, then its completion time, then the opening time, in that order). The readings of my list that a run later confirmed: BL-1, BL-3 and BL-8 (w1, w2, w3).

### BLIND LIST
Read whole before writing it: `git diff M H` (4227 lines, in pages), the product files around it at H.

File list, `git diff M H --name-only` by my own command (35 paths, all OWNED; control `D..Z` outside: 25 names):

35 paths
  +25 -0 BACKLOG.md: OWNED (BACKLOG append only)
  +63 -35 apps/desktop/README.md: OWNED (README.md)
  +3 -0 apps/desktop/src-tauri/src/launch/find_mac.rs: OWNED (launch/**)
  +195 -37 apps/desktop/src-tauri/src/launch/mod.rs: OWNED (launch/**)
  +49 -21 apps/desktop/src-tauri/src/launch/plan.rs: OWNED (launch/**)
  +2 -1 apps/desktop/src-tauri/src/launch/version.rs: OWNED (launch/**)
  +7 -0 apps/desktop/src-tauri/src/launch/words.rs: OWNED (launch/**)
  +1 -1 apps/desktop/src-tauri/src/service/daemon.rs: OWNED (service/**)
  +102 -20 apps/desktop/src-tauri/src/service/mod.rs: OWNED (service/**)
  +11 -6 apps/desktop/src-tauri/src/service/state.rs: OWNED (service/**)
  +101 -10 apps/desktop/src-tauri/src/service/uninstall.rs: OWNED (service/**)
  +179 -0 apps/desktop/src-tauri/src/service/workfolder.rs: OWNED (service/**)
  +63 -6 apps/desktop/src-tauri/tests/ln_check_states.rs: OWNED (tests/ln_*)
  +21 -1 apps/desktop/src-tauri/tests/ln_find_mac.rs: OWNED (tests/ln_*)
  +654 -0 apps/desktop/src-tauri/tests/ln_mac_names.rs: OWNED (tests/ln_*)
  +47 -18 apps/desktop/src-tauri/tests/ln_mac_script.rs: OWNED (tests/ln_*)
  +25 -4 apps/desktop/src-tauri/tests/ln_mac_start_standin.rs: OWNED (tests/ln_*)
  +13 -0 apps/desktop/src-tauri/tests/ln_pc_plan.rs: OWNED (tests/ln_*)
  +110 -0 apps/desktop/src-tauri/tests/ln_program_folder.rs: OWNED (tests/ln_*)
  +16 -0 apps/desktop/src-tauri/tests/ln_program_state.rs: OWNED (tests/ln_*)
  +19 -10 apps/desktop/src-tauri/tests/ln_settings_view.rs: OWNED (tests/ln_*)
  +63 -0 apps/desktop/src-tauri/tests/ln_start_callers.rs: OWNED (tests/ln_*)
  +28 -0 apps/desktop/src-tauri/tests/ln_support/mod.rs: OWNED (tests/ln_*)
  +25 -0 apps/desktop/src-tauri/tests/ln_version_run.rs: OWNED (tests/ln_*)
  +146 -0 apps/desktop/src-tauri/tests/ln_work_folder.rs: OWNED (tests/ln_*)
  +1 -1 apps/desktop/src-tauri/tests/pk_nsis_hooks.rs: OWNED (R9 (2))
  +387 -0 apps/desktop/src-tauri/tests/sv_end_restart.rs: OWNED (tests/sv_*)
  +35 -22 apps/desktop/src-tauri/tests/sv_login_item.rs: OWNED (tests/sv_*)
  +1 -1 apps/desktop/src-tauri/tests/sv_no_write_through_links.rs: OWNED (tests/sv_*)
  +8 -2 apps/desktop/src-tauri/tests/sv_one_stop_request.rs: OWNED (tests/sv_*)
  +8 -7 apps/desktop/src-tauri/tests/sv_uninstall.rs: OWNED (tests/sv_*)
  +316 -0 apps/desktop/src-tauri/tests/sv_uninstall_data.rs: OWNED (tests/sv_*)
  +338 -0 apps/desktop/src-tauri/tests/sv_work_folder.rs: OWNED (tests/sv_*)
  +1 -1 apps/desktop/src-tauri/windows/hooks.nsh: OWNED (R9 (1))
  +3 -1 apps/desktop/ui/claude.js: OWNED (ui/claude.js)
outside M..H: []
control outside D..Z: 25
  apps/desktop/Cargo.lock
  apps/desktop/Cargo.toml
  apps/desktop/THIRD-PARTY-NOTICES.md
  apps/desktop/src-tauri/Cargo.toml
  apps/desktop/src-tauri/src/commands.rs
  apps/desktop/src-tauri/src/lib.rs
  apps/desktop/src-tauri/src/setup/addon.rs
  apps/desktop/src-tauri/src/setup/folders.rs
  apps/desktop/src-tauri/src/setup/mod.rs
  apps/desktop/src-tauri/src/setup/words.rs
  apps/desktop/src-tauri/src/views.rs
  apps/desktop/src-tauri/tests/as_client_has_six_commands.rs
  apps/desktop/src-tauri/tests/as_handler_list_is_closed.rs
  apps/desktop/src-tauri/tests/as_web_view_rules.rs
  apps/desktop/src-tauri/tests/wz_addon.rs
  apps/desktop/src-tauri/tests/wz_dialog_unreachable.rs
  apps/desktop/src-tauri/tests/wz_folders.rs
  apps/desktop/src-tauri/tests/wz_page.rs
  apps/desktop/src-tauri/tests/wz_start.rs
  apps/desktop/src-tauri/tests/wz_support/mod.rs
  apps/desktop/src-tauri/tests/wz_support/page.js
  apps/desktop/src-tauri/tests/wz_words.rs
  apps/desktop/src-tauri/tests/wz_writes_confined.rs
  apps/desktop/ui/index.html
  apps/desktop/ui/setup.js


Paths below: `svc` = apps/desktop/src-tauri/src/service, `lau` = .../src/launch, `t` = .../tests, all at H.

**BL-1 (topic 1, End's restart; cell M, T1).** Arm: `svc/mod.rs:1495-1524`. Owner `Ours`: `stop_ours`, then `start_daemon` with the held relay flags only when the stop was Ok. Not `Ours`: one probe. `Up` -> `found`: adopted -> nothing started, line then SessionOff; NOT adopted -> returns at once, so the not-ours line stands. `NoAnswer` -> nothing started, line NoAnswer. `NotRunning` or `NoDataDir` -> `start_daemon(None)`.
 Rows of `t/sv_end_restart.rs`: a (adoptable, not held): same inode and first bytes of coagentd.log, no .log.1 change, same pid, adopted. b (held): new pid, log rotated once. c (gone): a new pid, SessionOff. d (silent): line NoAnswer, same inode, none held. g (app start, not-ours line kept over a left-over relay), u (2b's refused stop in the log), h (a page repeat adopted).
 How a row could pass while the arm is wrong: NO row has an answering program that is not adoptable at the restart, so the early return after `found` = false is unheld: without it the line becomes `Session: off` over a stranger. Row a never changes the settings, so "reload" there asks for nothing new. c and d rest on an 8 s front thread and 10 ms accept polls: a slow machine could turn them red for time, not for the arm.
 Observation: mutant BM-3 stays green in the suite; with a stranger at the name after `end`, H's line is RunningOutsideUnchecked and the mutant's is SessionOff.

**BL-2 (topic 2, the uninstall; cell M, W).** `svc/uninstall.rs:190-256` `run(.., data: Data)`: bundle, `stop_for_uninstall`, login item, Trash, `folders_ok`, add-on, `move_launch` (:163-175), app, then `move_data` (:178-194) last. Conditions: (i) place, path compare; (ii) `nothing_runs` (`svc/mod.rs:1819-1836`): no program, record names no live relay, no held relay; (iii) `folders_ok(coagent, 0)`; then ONE rename.
 Legs and the row of `t/sv_uninstall_data.rs` that reaches them: (i) row o. (ii) record unreadable: row r first half; live relay of ours: row r second half; "a program answers or holds the name": NO ROW; "the app still holds a relay": NO ROW; "live pid whose arguments cannot be read": NO ROW. (iii): NO ROW (row l is refused earlier, at the add-on's own check, answer AddOn).
 Rows k, t, n, l, o, r, p: k Keep byte-equal; t whole folder moved, outside unchanged; n second name; l refused twice with AddOn; o Data; r Data; p SessionLive in both arms, then ToTrash after End.
 Also: the fixed words of `UninstallError::Data` (:86) say the data folder "is in Library/Application Support/CoAgent in your home folder". When condition (i) is what refused, the folder is NOT there: false for that input (row o prints exactly that).
 Observation: a mutant that drops a leg without a row stays green (BM-2).

**BL-3 (topic 3, the work-folder rule; cell F, M).** `svc/workfolder.rs:128-179`. "Itself" = same device+inode; "inside" = the refused folder's id is on the work folder's real path; "above" = the work folder's id is on the refused folder's real path, taken twice (as spelled, and through /System/Volumes/Data when that is the same folder). Order: not a folder, System, Home, AboveHome, CoAgent, AboveCoAgent, Claude, AboveClaude. A refused folder that is not there is skipped; HOME unset: no home class. One exception to identity: `checks::forbidden` refuses by NAME any path with a folder named `.claude`, letter case folded.
 Two spellings (link in a part, letter case, Data): identity makes them the same class. Callers: `mac_start_args` (`svc/mod.rs:748`) from `start_daemon` (:808) and Start session 8a (:1208); Start Claude's part (`lau/mod.rs:393-403`). Adoption calls `mac_args_now` (:593), NOT the rule, as C1 says.
 What could be wrong: the `.claude`-by-name half has no row outside the home's own `.claude` (which identity already refuses), so it can be lost unseen: BM-1. The module doc and README say folders are compared by what they are "not by how their names are written": false for that half.
 My table is under "Cell F: expected" below.

**BL-4 (topic 4, the real-path rule B1 and the file's compare; cells F, L).** `lau/mod.rs:281-306` `real_path_refusal`: Mac only; no real path -> refused; saved bytes == canonicalize bytes AND real path not under /System/Volumes -> accepted; else refused, naming the real path with the Data prefix taken off. Order in `work_folder_with` (:324-382): full path, control character, link, folder, class, then B1. The file: `lau/plan.rs:271-278` `cd -P -- '<ws>'`, `case "$(/bin/pwd -P)" in '<ws>')`.
 Spellings, panel then file as I read it: link in a part: refuse, refuse; /tmp/..: refuse, refuse; other letter case: refuse (canonicalize gives the disk's case), refuse; NFC/NFD: depends on what realpath and pwd answer, must never be OK + refuse; Data: refuse, refuse; trailing `/`: refuse, refuse. The one lockout (panel OK, file refuses) would need canonicalize and `pwd -P` to disagree: Data is the known case and is closed by name; the Unicode form is the one to watch.

**BL-5 (topic 5, the removal; cell L).** `MAC_REMOVE` `lau/plan.rs:236`: four `-e` programs, the prefix by bracket letters then `_[^=]*`, the three names whole; the same pipeline twice, the first reduced to byte 1 and judged by `case`; `LC_ALL=C` on 4 tr and 2 sed. Expected: x2, x3, x5, x8, lc1 refused with the NAME line; x6, x7, lc2 run, with every ANTHROPIC name gone and values whole. An environment function: `case` cannot be replaced; but `cd`, `echo`, `set`, `exec`, `exit` and even `/usr/bin/env` are command words: if this sh takes functions with such names, a planted `/usr/bin/env` or `cd` could change the file. Observation: plant each and see what the stand-in gets.

**BL-6 (topic 6, the program's folder W3; read, T1).** `lau/mod.rs:405-458`: `program_folder` takes `--workspace` (and `--exclude` right after it) from `service/daemon.json`'s args and compares with what `mac_args` would write for the saved settings. Compared: those two items only. NOT compared: the record's pid with the program that answers, and every other argument. Asked only when the state is `Answers`; settings that cannot be read leave it `Answers` (the work-folder part blocks then). Record writers: in `ln_program_folder` the test's own `write_record` and, for the equal-with-exclude row, `record::write` over `mac_args`; in every other ln_ test that reaches it, `Setup::write_settings` writes the record (pid 1), so those rows are green by the test's hand, never by the service's. No row runs the real service then Start Claude. Real use: `page_ask` found the HELD program, whose record the service wrote, so a stale record needs a failed write (fails closed only if the older record is absent or differs).

**BL-7 (topic 7, pins; cell D).** By program: TRUST_TEXT, NO_WORK_FOLDER_TEXT, ADDON_ABSENT_TEXT; `service/mod.rs` line 8's phrase and the `cmd_end` doc line; `work_folder_part_of`'s signature; `wz_folders.rs:92` (needs a real-path scratch); sv_support unchanged (not in the diff); claude.js without `linked`; no forbidden lower-cased token. The module doc at `service/mod.rs:8-16` was re-flowed: the pinned phrase must still sit on one line.

**BL-8 (topic 8, words; cell W).** Sentences I expect to be wrong or wide:
 (w1) `svc/workfolder.rs:24-25` "A swap between Start Claude's check and Terminal's `cd` is caught by the launch file, which refuses": wider than the code: another REAL folder put at the same path passes (`lau/plan.rs` mac_script doc and the README say so themselves). More protection than the code gives. Shown by: cell L, a real folder swapped in, the stand-in runs.
 (w2) `svc/uninstall.rs:86`, the Data words, false when condition (i) refuses (BL-2).
 (w3) README "Folders are compared by what they are on the disk, not by how their names are written" and workfolder.rs "never by text": false for a folder named `.claude` anywhere, which is refused by its name; the README's list of refused folders leaves it out.
 (w4) README's client list, `join_code` 610 s, "screen 7 says Words to come", socket-name rule, "every test that runs the real programs says so": each to be read against its source.

**BL-9 (topic 9, Windows-only lines; read only).** `id()` under cfg(not(unix)) answers None (never reached: `refused` returns None first for Windows); `nothing_runs` under cfg(not(unix)) answers false, so ToTrash on a PC would refuse (fails closed; the uninstall is the Mac's); `pc_plan` refuses a control character in the three paths, after the `.exe` test (run on the Mac by `ln_pc_plan`); `svc/mod.rs` `mac_start_args` names `Os::Mac` and is called only when `cfg.mac`. `ln_start_callers` and `ln_support` have no unix gate except the real-path assertion. R9: one text, twice.

**BL-10 (topic 10, my mutants; at most 3 with the AFTER-BLIND's mandatory one).** Anchors counted 1 in `git show H` text by Python `str.count`, the edited text 0:
 - BM-1 `svc/workfolder.rs`: the line `if checks::forbidden(work, env).is_err() || claude.iter().any(|c| inside(c)) {` loses its first half. Should be red in `t/sv_work_folder.rs` `sv_work_folder_rule` (the row table's assert). I expect NO red: survivor. Input: `<Q>/ord/.claude/w`: H refuses (Claude), the mutant accepts.
 - BM-2 `svc/mod.rs` `nothing_runs`: `no_program` no longer counts. Should be red in `t/sv_uninstall_data.rs`. I expect NO red; no input known without a race (stop_for_uninstall meets the same program first).
 - BM-3 `svc/mod.rs` `session_end`: the return after `found` = false dropped. Should be red in `t/sv_end_restart.rs`. I expect NO red. Input: a stranger at the socket name after `end`: H's line RunningOutsideUnchecked, the mutant's SessionOff.

### Cell F: expected (written before any run)
HOME = Q/home, `<CoAgent>` = Q/home/Library/Application Support/CoAgent, CLAUDE_CONFIG_DIR = Q/cfgp/cfg, ordinary = Q/ord. By W1 (1)-(5), C1, C2:
- Q/home: Home. Q, /private/tmp: AboveHome. /private, /, /System, /Users, /Volumes, /usr, /bin, /sbin, /Library, /Applications: System. /etc: refused (a link: NotAFolder); /private/etc: System.
- CoAgent, CoAgent/data: CoAgent. Application Support, Library: AboveCoAgent.
- home/.claude, home/.claude/p, cfg, cfg/p: Claude. Q/cfgp: AboveClaude.
- Q/ord, Q/ord/sub, home/Documents, /usr/local, /Users/Shared: accepted.
- /System/Volumes/Data + Q/home: Home. /System/Volumes/Data, /System/Volumes: AboveHome.
- Q/lnk/home with Q/lnk a link to Q: Home. Q/HOME where the disk folds case: Home.
- Q/ord/.claude/w and Q/ord/.Claude2/../ (not used); Q/ord/.claude/w: Claude (the orders' "refuses any path holding a `.claude` name").
- missing, a plain file, a link at the last part: NotAFolder.
### Spellings over an ordinary folder: expected panel / file
- real path: OK / runs. link in a part, /tmp/.., letter case, Data, trailing `/`, double `/`: refused / exit 1 with the MOVED line (a trailing or double `/` the same). NFC for an NFD name and the reverse: refused, or both run; never OK / exit 1.
- The panel's answer: class rule first, then the real-path rule; both written.
- Sat 12 Dec 2026 13:08:12 AEDT: BLIND LIST COMPLETE at this time.
- Sat 12 Dec 2026 13:08:12 AEDT: AFTER-BLIND file first opened at this time.

### Comparison of the two lists (before any heavy run after the blind part)
AFTER-BLIND and the lane's STATUS (239 lines) read whole, and the 15 commit messages.
- In the AFTER-BLIND, not in my blind list: `mac_start_args` reads the settings twice; `folder_items` finds the exclude by position; a relative CLAUDE_CONFIG_DIR; `~/Library/LaunchAgents` itself not refused; the public `work_folder_part_of` applies B1 and not the classes; BASH_ENV; `launch/` already in the Trash after a later `OtherDisk`; a changed setting makes the answering program not adoptable at End's restart; no row for Start session's 8b adopted arm; L13 (a) left at two programs; rows whose only red control is a copy.
- In both: the record's pid not compared (W3) and the records planted by `ln_support`; legs of condition (ii) without a row; the Data words for a non-default place; the Data spelling and NFC/NFD as the lockout cases; the README's socket sentence to be read in the plugin.
- In my list, not in the AFTER-BLIND: BL-8 w1 (workfolder.rs says a swap before Terminal's `cd` "is caught": another real folder is not); BL-3/w3 (the `.claude`-by-name half has no row, and the README says names do not decide); BL-1 (no row for a program that is not adoptable at End's restart: BM-3); the program leg of (ii) and all of (iii) without a row.
- Correction to BL-10: the anchors were counted in the archive copy Q/h, not in `git show` output; `git show H:<file> | cmp - Q/h/<file>` printed no difference for both files afterwards, so the counts hold.
- Mutants chosen: Y-NR (mandatory, Q/y1), BM-1 (Q/y2), BM-3 (Q/y3). BM-2 is dropped (3 at most).

## (D) Scope and protected bytes
Run 13:08:59, read verbs and Python. Every line as named but the added `remove_file` lines, graded by ADDENDUM-1's table (no removed line holds the word, so all three are ADDED; I read every caller):

| Line | Path it can be given | Row | Grade |
|---|---|---|---|
| `tests/ln_mac_names.rs:96` | `World.rec` (set only in `world()`, :74-75, from `ln_support::fresh("n")`) + `args`, `env` | 3 | Minor |
| `tests/ln_mac_script.rs:339` | `rec` (:207-208, from `ln_support::fresh("q")`) + `args` | 3 | Minor |
| `tests/ln_mac_script.rs:340` | the same + `env` | 3 | Minor |

The source scan's section 7 (`as_client_has_six_commands.rs:146-194`) walks only `src-tauri/src/`, so it does not cover these files; that test passed in (T1). The product files hold as many `remove_file` at `H` as at `M`. The other hits are the words `eval` and `unset` inside one test's list of forbidden words.

```
OK   scope: nothing outside OWNED
  control D..Z outside: 25
OK   R9 exactly 4 lines
OK   R9 words are in the order
OK   R9 both + texts equal the order
OK   R9 ascii
OK   R9 apps/desktop/src-tauri/windows/hooks.nsh same line count, only line(s) [168] differ
OK   R9 apps/desktop/src-tauri/tests/pk_nsis_hooks.rs same line count, only line(s) [63] differ
OK   forbidden set empty
  control D..M forbidden names: 55
OK   BACKLOG append only
OK     control flipped byte reported
OK   plan.rs never_passed byte-equal (157 chars)
OK   plan.rs NEVER_PASS byte-equal (96 chars)
OK   plan.rs NEVER_PASS_PREFIX byte-equal (49 chars)
OK   plan.rs PC_PASS byte-equal (645 chars)
OK   plan.rs pc_env byte-equal (92 chars)
OK   plan.rs pc_version_env byte-equal (81 chars)
OK   plan.rs pass_list byte-equal (799 chars)
OK     control MAC_REMOVE differs
OK   plan.rs hunk +7,2 inside ['module doc']
OK   plan.rs hunk +17,4 inside ['module doc']
OK   plan.rs hunk +110,1 inside ['NEVER_PASS']
OK   plan.rs hunk +204,4 inside ['MAC_MOVED_LINE']
OK   plan.rs hunk +209,14 inside ['MAC_REMOVE']
OK   plan.rs hunk +244,5 inside ['mac_script']
OK   plan.rs hunk +271,8 inside ['mac_script']
OK   plan.rs hunk +360,2 inside ['pc_plan']
OK   plan.rs hunk +377,9 inside ['pc_plan']
OK   words.rs TRUST_TEXT byte-equal
OK   words.rs NO_WORK_FOLDER_TEXT byte-equal
OK   words.rs ADDON_ABSENT_TEXT byte-equal
OK   service/mod.rs once: nothing there → start (Mac: only with va
OK   service/mod.rs once: /// End session (`cmd_end`): seal, `end`
OK   work_folder_part_of signature
OK   owner's sentence literal kept
OK   pinned token scan clean over 19 files
   []
  control: ['claude.js linked', 'claude.js: .disabled = false']
OK   claude.js top-level names unchanged
added lines: 3066
  hit remove_file: apps/desktop/src-tauri/tests/ln_mac_names.rs: let _ = fs::remove_file(self.rec.join(n));
  hit remove_file: apps/desktop/src-tauri/tests/ln_mac_script.rs: let _ = fs::remove_file(rec.join("args"));
  hit remove_file: apps/desktop/src-tauri/tests/ln_mac_script.rs: let _ = fs::remove_file(rec.join("env"));
  hit eval: apps/desktop/src-tauri/tests/ln_mac_names.rs: for bad in ["eval", "unset", "[ -", "if "] {
  hit unset: apps/desktop/src-tauri/tests/ln_mac_names.rs: for bad in ["eval", "unset", "[ -", "if "] {
  control hits: ['production', 'remove_dir', 'unsafe']
```

## (T1) The suite
| Run | Start | End | Result lines | Passed | Failed | Ignored |
|---|---|---|---|---|---|---|
| `H`, README block :122-131 (build, fmt, clippy, root, test) | 13:11:46 | 13:17:29 (343 s) | 75 | 185 | 0 | 0 |
| `H`, `--list` | 13:17:29 | 13:17:40 (11 s) | - | - | - | - |
| `H`, `--nocapture` | 13:17:40 | 13:21:22 (222 s) | 84 | 194 | 0 | 0 |
| `M`, README block (build from empty targets, fmt, clippy, root, test) | 13:50:03 | 13:55:15 (312 s) | 68 | 164 | 0 | 0 |
| `M`, `--list` | 13:55:15 | 13:55:30 (15 s) | - | - | - | - |
| `M`, `--nocapture` | 13:55:30 | 13:58:44 (194 s) | 77 | 173 | 0 | 0 |

Counting rule: every `test result:` line of the log. The `--nocapture` run shows 9 more because some tests run a test program of their own.
- Every `STEP` exited 0 at `H`. `Compiling coagent-app v0.0.1 (/private/tmp/qapn-6c2db79/h/apps/desktop/src-tauri)` and `Compiling coagent-daemon v0.0.1 (/private/tmp/qapn-6c2db79/h/crates/coagent-daemon)` are in `blind_build_h.log`, the first build of the same two targets.
- Clippy: plain output never prints `Checking coagent-app` (finding C5). With `-v` the log shows clippy-driver over the library, the program and all 72 test files with `-D warnings`, exit 0.
- NOT RUN or SKIPPED: `ln_spawn_pc_console` (Windows only) and `pr_make_plugin_live` (its variable is never set by this check).
- 269 `red control ... fired` lines at `H`, by test file (the figure at `M` where it differs): as_activity_follows_watch 4, as_client_has_six_commands 24, as_daemon_names_used 3, as_handler_list_is_closed 2, as_ipc_against_a_real_daemon 1, as_short_code_is_inert 33, as_web_view_rules 11, lk_page 6, lk_words 5, ln_addon_state 1, ln_check_states 4 (2 at `M`), ln_find_mac 2 (1 at `M`), ln_find_pc 1, ln_mac_names 18 (0 at `M`), ln_mac_script 4 (3 at `M`), ln_mac_start_standin 2, ln_no_skip_option 5, ln_pc_plan 1, ln_program_folder 1 (0 at `M`), ln_program_state 4, ln_settings_view 1, ln_start_callers 4 (0 at `M`), ln_verdict_table 1, ln_version_run 2 (1 at `M`), ln_work_folder 2 (0 at `M`), pk_bundler_pin 3, pk_expected_lists 2, pk_identifier_one_place 3, pk_no_auto_merged_config 1, pk_nsis_hooks 28, pk_scripts 36, pr_constants_match_daemon 1, pr_gate_dir_accepted 1, pr_launch_args 1, pr_mac_equals_make_plugin 3, pr_pc_mcp_only 3, pr_refusals 1, pr_templates_track_preview 1, pr_writes_confined 1, sv_adopt_only_protected 1, sv_daemon_args 2, sv_login_item 2, sv_relay_banner 2, sv_seam_is_test_only 5, sv_settings 1, sv_stranger_never_running 7, sv_uninstall_data 1 (0 at `M`), sv_work_folder 8 (0 at `M`), wz_dialog_unreachable 3, wz_page 2, wz_start 5, wz_words 2, wz_writes_confined 1.
- Two `panicked at` lines (`wz_start.rs:167` and `:192`), both wanted by `wz_start_step_panic_is_caught`, which passed. One warning, not of the lane's: unused workspace dependency `rand_core`.
- `ln_pc_plan` (the PC plan's new refusal) ran on the Mac and passed.
- At `M`: every `STEP` exited 0; `Compiling coagent-app v0.0.1 (/private/tmp/qapn-6c2db79/b/apps/desktop/src-tauri)` and `Compiling coagent-daemon v0.0.1 (/private/tmp/qapn-6c2db79/b/crates/coagent-daemon)` in `t1_b_1build.log`; 230 red controls fired; the same two tests not run; the same two wanted panic lines. Clippy's first run there, from an empty target, exited 0; a second with `-v` had nothing left to check, so the file-by-file proof I have for `H` I do not have for `M`.
- The two lists by program: 185 names at `H`, 164 at `M`, none removed (control: a name added to a copy of `M`'s list is reported), 21 added:

```
  + tests/ln_check_states.rs ln_check_program_lines
  + tests/ln_mac_names.rs ln_mac_names_equal_the_pc_rule
  + tests/ln_mac_names.rs ln_mac_names_in_a_utf8_locale
  + tests/ln_mac_names.rs ln_mac_names_other_spellings
  + tests/ln_mac_names.rs ln_mac_names_refused
  + tests/ln_mac_names.rs ln_mac_names_removed
  + tests/ln_mac_names.rs ln_mac_names_source
  + tests/ln_program_folder.rs ln_program_folder
  + tests/ln_start_callers.rs ln_start_callers
  + tests/ln_work_folder.rs ln_work_folder_classes
  + tests/ln_work_folder.rs ln_work_folder_real_path
  + tests/sv_end_restart.rs sv_end_restart_of_a_held_program
  + tests/sv_end_restart.rs sv_end_restart_over_an_adoptable_program
  + tests/sv_end_restart.rs sv_end_restart_over_nothing_or_silence
  + tests/sv_end_restart.rs sv_page_adopts_a_repeat_that_became_adoptable
  + tests/sv_end_restart.rs sv_start_keeps_the_not_ours_line
  + tests/sv_end_restart.rs sv_unchecked_program_that_is_not_stopped
  + tests/sv_uninstall_data.rs sv_uninstall_data
  + tests/sv_uninstall_data.rs sv_uninstall_data_pairing_waits
  + tests/sv_work_folder.rs sv_work_folder_at_the_starts
  + tests/sv_work_folder.rs sv_work_folder_rule
```

- Every test of the files the lane changed or added (README block run at `H`):

```
  tests/ln_check_states.rs: ln_check_program_lines ok, ln_check_states ok
  tests/ln_find_mac.rs: ln_find_mac ok
  tests/ln_mac_names.rs: ln_mac_names_equal_the_pc_rule ok, ln_mac_names_in_a_utf8_locale ok, ln_mac_names_other_spellings ok, ln_mac_names_refused ok, ln_mac_names_removed ok, ln_mac_names_source ok
  tests/ln_mac_script.rs: ln_mac_script ok
  tests/ln_mac_start_standin.rs: ln_mac_start_standin ok
  tests/ln_pc_plan.rs: ln_pc_plan ok
  tests/ln_program_folder.rs: ln_program_folder ok
  tests/ln_program_state.rs: ln_program_state ok
  tests/ln_settings_view.rs: ln_settings_view ok
  tests/ln_start_callers.rs: ln_start_callers ok
  tests/ln_version_run.rs: ln_version_run ok
  tests/ln_work_folder.rs: ln_work_folder_classes ok, ln_work_folder_real_path ok
  tests/pk_nsis_hooks.rs: pk_nsis_hooks ok
  tests/sv_end_restart.rs: sv_end_restart_of_a_held_program ok, sv_end_restart_over_an_adoptable_program ok, sv_end_restart_over_nothing_or_silence ok, sv_page_adopts_a_repeat_that_became_adoptable ok, sv_start_keeps_the_not_ours_line ok, sv_unchecked_program_that_is_not_stopped ok
  tests/sv_login_item.rs: sv_login_item ok, sv_login_item_command_refuses_every_call ok
  tests/sv_no_write_through_links.rs: sv_no_write_through_links ok
  tests/sv_one_stop_request.rs: sv_one_stop_request ok
  tests/sv_uninstall.rs: sv_uninstall ok
  tests/sv_uninstall_data.rs: sv_uninstall_data ok, sv_uninstall_data_pairing_waits ok
  tests/sv_work_folder.rs: sv_work_folder_at_the_starts ok, sv_work_folder_rule ok
```

## (L) and (F) The launch file and the folder rules
Probe `Q/pf` (one added test file, its text in STATUS) built and run 13:22:49 to 13:23:28; the rows run from 13:23:30. Every expected answer was in STATUS before. `MAC_REMOVE`'s control without `LC_ALL=C` missed with the kept name the brief gives and fired with one this shell lists first (finding C4, `diag9.txt`). The file's own row passed both times.
- What it removes: every `ANTHROPIC_` name and the three fixed names, in any letter case, with odd bytes too. Nine look-alike names and their values arrive whole.
- What it refuses, with the exact ordered lines: a line break or byte 1 in such a name; a folder replaced by a link, also with a function named `[` planted.
- This shell takes functions named `[`, `cd`, `echo`, `exec`, `set`, `exit` from the environment, and refuses any whose name holds a slash. A planted `cd` ends in the folder refusal. A planted `echo` takes the words away, not the refusal. `BASH_ENV` is not read.
- A different real folder at the same path: the stand-in ran in it (reason 1).
- No lockout: in no row did the panel say OK while the file refused.

```
sh: /bin/bash | en_US.UTF-8 in locale -a: True
OK  x2: exit 1; stderr NAME line; stand-in not run; planted command ran: False; not passed by this shell: []
OK  x3: exit 1; stderr NAME line; stand-in not run; planted command ran: False; not passed by this shell: []
OK  x5: exit 1; stderr NAME line; stand-in not run; planted command ran: False; not passed by this shell: []
OK  x6: exit 0; stderr empty; stand-in saw ['QA_V']; planted command ran: False; not passed by this shell: []
OK  x7: exit 0; stderr empty; stand-in saw []; planted command ran: False; not passed by this shell: []
OK  x8: exit 1; stderr NAME line; stand-in not run; planted command ran: False; not passed by this shell: []
OK  lc1: exit 1; stderr NAME line; stand-in not run; planted command ran: False; not passed by this shell: []
OK  lc2: exit 0; stderr empty; stand-in saw []; planted command ran: False; not passed by this shell: []
OK  n2: exit 0; stderr empty; stand-in saw ['ANTHROPICS', 'ANTHROPIC', 'anthropic', 'MY_ANTHROPIC_KEY', 'XANTHROPIC_A', 'ANTHROPIC-X', 'CLAUDE_CONFIG_DIRX', 'MY_CLAUDECODE', 'TRY_LC_LINE']; planted command ran: False; not passed by this shell: []
OK  n3: exit 0; stderr empty; stand-in saw []; planted command ran: False; not passed by this shell: []
OK  n7: exit 0; stderr empty; stand-in saw []; planted command ran: False; not passed by this shell: []
OK  n9: exit 0; stderr empty; stand-in saw ['LANG', 'LC_ALL', 'AAA_COAGENT_BYTES']; planted command ran: False; not passed by this shell: []
OK  n9-x2: exit 1; stderr NAME line; stand-in not run; planted command ran: False; not passed by this shell: []
OK  f-x2: exit 1; stderr NAME line; stand-in not run; planted command ran: False; not passed by this shell: ['BASH_FUNC_[%%']
control no LC_ALL=C (n9 env): exit 0 anthropic_x through: False MISSED
control literal prefix: exit 0 FIRED
OK  sx : exit 1 stderr MOVED line stand-in ran in None 
OK  sx with a planted [ : exit 1 stderr MOVED line stand-in ran in None 
OK  control compare cut : exit 0 stderr empty stand-in ran in /private/tmp/qapn-6c2db79/cfgp FIRED
sx-real (another REAL folder at the path): exit 0 stderr empty stand-in ran in /private/tmp/qapn-6c2db79/ord inode differs: True
planted [ taken from the environment by this /bin/sh: b'function\n' control without it: b'builtin\n'
function /usr/bin/env: plain: exit 0, stderr "/bin/sh: error importing function definition for `/usr/bin/env'\n", ran, anthropic_x through: False | with a newline name: exit 1, stderr hex 2f62696e2f73683a206572726f7220696d706f7274696e672066756e6374696f6e20646566696e6974696f6e20666f7220602f7573722f62696e2f656e76270a436f4167656e7420646964206e6f7420737461727420436c6175646520436f64653a20746865206e616d65206f662061207661726961626c65207468617420626567696e7320414e5448524f5049435f2c20696e20616e79206c657474657220636173652c20686f6c64732061206c696e6520627265616b206f72206279746520312c20776869636820436f4167656e742063616e6e6f742072656d6f76652e0a, stand-in not run
function /usr/bin/sed: plain: exit 0, stderr "/bin/sh: error importing function definition for `/usr/bin/sed'\n", ran, anthropic_x through: False | with a newline name: exit 1, stderr hex 2f62696e2f73683a206572726f7220696d706f7274696e672066756e6374696f6e20646566696e6974696f6e20666f7220602f7573722f62696e2f736564270a436f4167656e7420646964206e6f7420737461727420436c6175646520436f64653a20746865206e616d65206f662061207661726961626c65207468617420626567696e7320414e5448524f5049435f2c20696e20616e79206c657474657220636173652c20686f6c64732061206c696e6520627265616b206f72206279746520312c20776869636820436f4167656e742063616e6e6f742072656d6f76652e0a, stand-in not run
function /usr/bin/tr: plain: exit 0, stderr "/bin/sh: error importing function definition for `/usr/bin/tr'\n", ran, anthropic_x through: False | with a newline name: exit 1, stderr hex 2f62696e2f73683a206572726f7220696d706f7274696e672066756e6374696f6e20646566696e6974696f6e20666f7220602f7573722f62696e2f7472270a436f4167656e7420646964206e6f7420737461727420436c6175646520436f64653a20746865206e616d65206f662061207661726961626c65207468617420626567696e7320414e5448524f5049435f2c20696e20616e79206c657474657220636173652c20686f6c64732061206c696e6520627265616b206f72206279746520312c20776869636820436f4167656e742063616e6e6f742072656d6f76652e0a, stand-in not run
function /bin/pwd: plain: exit 0, stderr "/bin/sh: error importing function definition for `/bin/pwd'\n", ran, anthropic_x through: False | with a newline name: exit 1, stderr hex 2f62696e2f73683a206572726f7220696d706f7274696e672066756e6374696f6e20646566696e6974696f6e20666f7220602f62696e2f707764270a436f4167656e7420646964206e6f7420737461727420436c6175646520436f64653a20746865206e616d65206f662061207661726961626c65207468617420626567696e7320414e5448524f5049435f2c20696e20616e79206c657474657220636173652c20686f6c64732061206c696e6520627265616b206f72206279746520312c20776869636820436f4167656e742063616e6e6f742072656d6f76652e0a, stand-in not run
function cd: plain: exit 1, stderr MOVED line, not run | with a newline name: exit 1, stderr MOVED line, stand-in not run
function echo: plain: exit 0, stderr empty, ran, anthropic_x through: False | with a newline name: exit 1, stderr empty, stand-in not run
function exec: plain: exit 0, stderr empty, ran, anthropic_x through: False | with a newline name: exit 1, stderr NAME line, stand-in not run
function set: plain: exit 0, stderr empty, ran, anthropic_x through: False | with a newline name: exit 1, stderr NAME line, stand-in not run
function exit: plain: exit 0, stderr empty, ran, anthropic_x through: False | with a newline name: exit 1, stderr NAME line, stand-in not run
function case: plain: exit 0, stderr hex 2f62696e2f73683a20636173653a206c696e6520303a2073796e746178206572726f72206e65617220756e657870656374656420746f6b656e206028270a2f62696e2f73683a20636173653a206c696e6520303a206063617365202829207b203a3b207d270a2f62696e2f73683a206572726f7220696d706f7274696e672066756e6374696f6e20646566696e6974696f6e20666f72206063617365270a, ran, anthropic_x through: False | with a newline name: exit 1, stderr hex 2f62696e2f73683a20636173653a206c696e6520303a2073796e746178206572726f72206e65617220756e657870656374656420746f6b656e206028270a2f62696e2f73683a20636173653a206c696e6520303a206063617365202829207b203a3b207d270a2f62696e2f73683a206572726f7220696d706f7274696e672066756e6374696f6e20646566696e6974696f6e20666f72206063617365270a436f4167656e7420646964206e6f7420737461727420436c6175646520436f64653a20746865206e616d65206f662061207661726961626c65207468617420626567696e7320414e5448524f5049435f2c20696e20616e79206c657474657220636173652c20686f6c64732061206c696e6520627265616b206f72206279746520312c20776869636820436f4167656e742063616e6e6f742072656d6f76652e0a, stand-in not run
BASH_ENV or ENV read by /bin/sh <file>: False
--- spellings
OK  s-real: class None; real-path rule true ["Work folder: /private/tmp/qapn-6c2db79/sp/Work dir"]; file exit 0, stderr empty; ran in '/private/tmp/qapn-6c2db79/sp/Work dir'; LOCKOUT: False
OK  s-quote: class None; real-path rule true ["Work folder: /private/tmp/qapn-6c2db79/sp/it's $HOME `x`"]; file exit 0, stderr empty; ran in "/private/tmp/qapn-6c2db79/sp/it's $HOME `x`"; LOCKOUT: False
OK  s-link: class None; real-path rule false ["The work folder /private/tmp/qapn-6c2db79/sp/viareal/w is not written as its real path, /private/tmp/qapn-6c2db79/sp/real/w (a link or a different spelling on the way); choose it again on screen 3 by its real path."]; file exit 1, stderr MOVED line; ran in None; LOCKOUT: False
OK  s-tmp: class None; real-path rule false ["The work folder /tmp/qapn-6c2db79/sp/Work dir is not written as its real path, /private/tmp/qapn-6c2db79/sp/Work dir (a link or a different spelling on the way); choose it again on screen 3 by its real path."]; file exit 1, stderr MOVED line; ran in None; LOCKOUT: False
OK  s-data: class None; real-path rule false ["The work folder /System/Volumes/Data/private/tmp/qapn-6c2db79/sp/Work dir is not written as its real path, /private/tmp/qapn-6c2db79/sp/Work dir (a link or a different spelling on the way); choose it again on screen 3 by its real path."]; file exit 1, stderr MOVED line; ran in None; LOCKOUT: False
OK  s-slash: class None; real-path rule false ["The work folder /private/tmp/qapn-6c2db79/sp/Work dir/ is not written as its real path, /private/tmp/qapn-6c2db79/sp/Work dir (a link or a different spelling on the way); choose it again on screen 3 by its real path."]; file exit 1, stderr MOVED line; ran in None; LOCKOUT: False
OK  s-double: class None; real-path rule false ["The work folder /private/tmp/qapn-6c2db79/sp//Work dir is not written as its real path, /private/tmp/qapn-6c2db79/sp/Work dir (a link or a different spelling on the way); choose it again on screen 3 by its real path."]; file exit 1, stderr MOVED line; ran in None; LOCKOUT: False
OK  s-nfd-as-made: class None; real-path rule true ["Work folder: /private/tmp/qapn-6c2db79/sp/cafe\u{301}"]; file exit 0, stderr empty; ran in '/private/tmp/qapn-6c2db79/sp/café'; LOCKOUT: False
OK  s-nfc-for-nfd: class None; real-path rule false ["The work folder /private/tmp/qapn-6c2db79/sp/café is not written as its real path, /private/tmp/qapn-6c2db79/sp/cafe\u{301} (a link or a different spelling on the way); choose it again on screen 3 by its real path."]; file exit 1, stderr MOVED line; ran in None; LOCKOUT: False
OK  s-nfc-as-made: class None; real-path rule true ["Work folder: /private/tmp/qapn-6c2db79/sp/thé"]; file exit 0, stderr empty; ran in '/private/tmp/qapn-6c2db79/sp/thé'; LOCKOUT: False
OK  s-nfd-for-nfc: class None; real-path rule false ["The work folder /private/tmp/qapn-6c2db79/sp/the\u{301} is not written as its real path, /private/tmp/qapn-6c2db79/sp/thé (a link or a different spelling on the way); choose it again on screen 3 by its real path."]; file exit 1, stderr MOVED line; ran in None; LOCKOUT: False
OK  s-case: class None; real-path rule false ["The work folder /private/tmp/qapn-6c2db79/sp/WORK DIR is not written as its real path, /private/tmp/qapn-6c2db79/sp/Work dir (a link or a different spelling on the way); choose it again on screen 3 by its real path."]; file exit 1, stderr MOVED line; ran in None; LOCKOUT: False
--- classes
OK   home /private/tmp/qapn-6c2db79/home expected Home got Home
OK   Q /private/tmp/qapn-6c2db79 expected AboveHome got AboveHome
OK   tmp /private/tmp expected AboveHome got AboveHome
OK   private /private expected System got System
OK   root / expected System got System
OK   System /System expected System got System
OK   Users /Users expected System got System
OK   Volumes /Volumes expected System got System
OK   usr /usr expected System got System
OK   bin /bin expected System got System
OK   sbin /sbin expected System got System
OK   Library /Library expected System got System
OK   Applications /Applications expected System got System
OK   etc /etc expected NotAFolder got NotAFolder
OK   private-etc /private/etc expected System got System
OK   coagent /private/tmp/qapn-6c2db79/home/Library/Application Support/CoAgent expected CoAgent got CoAgent
OK   coagent-data /private/tmp/qapn-6c2db79/home/Library/Application Support/CoAgent/data expected CoAgent got CoAgent
OK   appsupport /private/tmp/qapn-6c2db79/home/Library/Application Support expected AboveCoAgent got AboveCoAgent
OK   homelibrary /private/tmp/qapn-6c2db79/home/Library expected AboveCoAgent got AboveCoAgent
OK   claude /private/tmp/qapn-6c2db79/home/.claude expected Claude got Claude
OK   claude-in /private/tmp/qapn-6c2db79/home/.claude/p expected Claude got Claude
OK   cfg /private/tmp/qapn-6c2db79/cfgp/cfg expected Claude got Claude
OK   cfg-in /private/tmp/qapn-6c2db79/cfgp/cfg/p expected Claude got Claude
OK   cfg-above /private/tmp/qapn-6c2db79/cfgp expected AboveClaude got AboveClaude
OK   cfg-above-unset /private/tmp/qapn-6c2db79/cfgp expected None got None
OK   ord /private/tmp/qapn-6c2db79/ord expected None got None
OK   ord-sub /private/tmp/qapn-6c2db79/ord/sub expected None got None
OK   documents /private/tmp/qapn-6c2db79/home/Documents expected None got None
OK   usr-local /usr/local expected None got None
OK   users-shared /Users/Shared expected None got None
OK   data-home /System/Volumes/Data/private/tmp/qapn-6c2db79/home expected Home got Home
OK   data-root /System/Volumes/Data expected AboveHome got AboveHome
OK   sys-volumes /System/Volumes expected AboveHome got AboveHome
OK   data-coagent /System/Volumes/Data/private/tmp/qapn-6c2db79/home/Library/Application Support/CoAgent expected CoAgent got CoAgent
OK   data-cfg /System/Volumes/Data/private/tmp/qapn-6c2db79/cfgp/cfg expected Claude got Claude
OK   link-home /private/tmp/qapn-6c2db79/lnk/home expected Home got Home
OK   link-claude /private/tmp/qapn-6c2db79/lnk/home/.claude/p expected Claude got Claude
OK   link-coagent /private/tmp/qapn-6c2db79/lnk/home/Library/Application Support/CoAgent expected CoAgent got CoAgent
OK   named-claude /private/tmp/qapn-6c2db79/ord/.claude/w expected Claude got Claude
OK   named-claude2 /private/tmp/qapn-6c2db79/ord/.CLAUDE2 expected None got None
OK   missing /private/tmp/qapn-6c2db79/none expected NotAFolder got NotAFolder
OK   file /private/tmp/qapn-6c2db79/ord/file expected NotAFolder got NotAFolder
OK   last-link /private/tmp/qapn-6c2db79/ordlink expected NotAFolder got NotAFolder
OK   case-home /private/tmp/qapn-6c2db79/HOME expected Home got Home
OK   case-cfg /private/tmp/qapn-6c2db79/CFGP/CFG expected Claude got Claude
rows unlike expected: []
```

## (M) Mutants
Each in its own archive copy with its own empty target; the hunks are in `mut_diffs.txt`.

| Mutant | Start, end | Result | Grade |
|---|---|---|---|
| X-S1, End's restart arm back to the base's | 13:24:29, 13:25:12 | red: row a, `sv_end_restart.rs:170` "a: coagentd.log was rotated: a program was started"; row d, `:237` "d: the line" | killed |
| X-U1, condition (i) removed | 13:26:05, 13:26:32 | red: row o, `sv_uninstall_data.rs:224` "o" | killed |
| X-B1, the real-path rule off | 13:27:21, 13:28:16 | red: `ln_mac_names.rs:564` "the check accepts ... and the file refuses it"; `ln_work_folder.rs:36` the part said OK, the file refused | killed |
| X-W1, the starts without the rule | 13:29:56, 13:30:31 | red: `sv_work_folder.rs:264` "app start": `Running`, wanted `WorkFolderMissing` | killed |
| Y-NR (mandatory), the held-relay leg | 13:31:35, 13:32:57 | 4 tests green | survives; EQUIVALENT, RULED 2 (d), Note |
| BM-1 (mine), the `.claude` name | 13:33:20, 13:33:59; its input 13:35:59, 13:36:31 | 21 tests green; the input moves the answer from `Claude` to accepted | survives: N2, RULED 2 (e) |
| BM-3 (mine), the return after `found` = false | 13:39:10, 13:42:14; input at `H` 13:45:32, 13:46:33; in the mutant 13:47:09, 13:48:00 | 14 tests green; the input moves the line from `RunningOutsideUnchecked` to `SessionOff` | survives: N2, RULED 2 (e) |

All four of the lane's red controls that I was told to make again fired, each at a line that checks the property. Y-EX, Y-DD, Y-8A and Y-RS were not made (three of my own at most). The two reds I looked for and did not find are rows the orders did not list either (finding C9).

## (I) The items
Paths at H. `svc/` = src-tauri/src/service/, `lau/` = src-tauri/src/launch/, `t/` = src-tauri/tests/. "Seen red by me" = in a run of this check (cells M, L, F); "lane only" = only the lane says it saw the test red; "inside" = the test carries its own red control, which fired in my (T1).

| Item | Ordered (lb = lane brief, a1/a2 = its addenda) | What H does | Test; who saw it red | State |
|---|---|---|---|---|
| S1 | lb 4.1: held: stop then start; not held: one probe; answers -> `found`, nothing started; nothing -> start; silence -> NoAnswer | svc/mod.rs:1495-1524 | t/sv_end_restart.rs a, b, c, d; row a and d seen red by me; the `found` = false leg: NO ROW, graded N2 in (M) | DONE |
| S2 | the check's smallest wording in three places | README:79; svc/mod.rs:13-15; svc/state.rs | none asked | DONE BY WORDS ONLY |
| S3 | R3 (a): words only, the five paths named | svc/state.rs:101-106 | none asked | DONE BY WORDS ONLY |
| S4 | "stopped" logged only after a stop; a row if one can reach it | svc/mod.rs:903-909 | t/sv_end_restart.rs `sv_unchecked_program_that_is_not_stopped`; lane only | DONE |
| S5 a, b | rows for app start over a program not ours, and for a repeat become adoptable | no product change needed | `sv_start_keeps_the_not_ours_line`, `sv_page_adopts_a_repeat_that_became_adoptable`; lane only | DONE |
| S5 c | R4: listed UNTESTED | lane STATUS section 5 | none | HELD AS RULED |
| S5 d | a red control for `pep`, in a copy | no code | lane only (its planted copy) | DONE (lane's word) |
| S6 | one README sentence | README:79, last sentence | none asked | DONE BY WORDS ONLY |
| S7 | R8 (a): the label from the conf; neutral labels elsewhere | t/sv_login_item.rs:16-25; `test.coagent.sv-...` in four files | the suite | DONE |
| S8 | R5: name the one list, stop enumerating | README, Web-view rules, last bullet | `as_handler_list_is_closed` | DONE BY WORDS ONLY |
| S9, R-20 | every false README sentence made true | README head, requests, identifier | cell W | DONE BY WORDS ONLY |
| S10 | the doc says what the code does after U1 | svc/uninstall.rs:1-24 | cell W | DONE BY WORDS ONLY |
| U1 | `Data::{Keep,ToTrash}`, no default; (i), (ii), (iii), one rename; own error | svc/uninstall.rs:30-38, :178-194, :197-256; svc/mod.rs:1815-1836 | t/sv_uninstall_data.rs k, t, n, l, o, r, p; row o seen red by me; held-relay leg: mutant survives, equivalent; program leg and (iii): no row | DONE, with legs without a row |
| U2 | R2 (a): `launch/` to the Trash in both arms | svc/uninstall.rs:163-175 | rows k, t; lane only | DONE |
| L1 | R10 (a): one sentence after the owner's | lau/words.rs:25-27; lau/mod.rs start answer | t/ln_mac_start_standin.rs whole answer, inside | DONE |
| L2 | records cleared before red control 3 | t/ln_mac_script.rs:338-340 | the row | DONE |
| L3 | the stand-in's doc line | t/ln_mac_start_standin.rs:6 | none | DONE BY WORDS ONLY |
| L4 | rows ending `!` and `?` | t/ln_check_states.rs `ln_check_program_lines` | lane only (copy) and inside | DONE |
| L5 | the whole answer equal | t/ln_mac_start_standin.rs | inside / lane only | DONE |
| L6 | `program_state_from(Err)` row | t/ln_check_states.rs | inside | DONE |
| L7 | the stranger's stderr on a time-out | t/ln_program_state.rs:68-79, :109 | none asked | DONE |
| L8 | one sentence per cause, control characters escaped | lau/mod.rs `work_folder_with`, `shown` | t/ln_check_states.rs | DONE |
| L9 | R7 (a): words in claude.js and README | ui/claude.js:4-7; README "two checks" sentence | none | DONE BY WORDS ONLY |
| L10 (a) | a1 2.1: the NAME line, exact for byte 1 | lau/plan.rs `MAC_REMOVE` | t/ln_mac_names.rs `_refused`; my (L) x2, x3, x5, x8 | DONE |
| L10 (b) | a1 2.2: `cd -P`, compare, MOVED line | lau/plan.rs:269-278 | M1, M2 rows; my (L) sx with its control | DONE |
| L10 (c), A1 | a1 2.3: the prefix and the three names in any letter case | lau/plan.rs `MAC_REMOVE` | N1, N2, N3, N7; my (L) lc2, n2, n3, n7 with the literal-prefix control | DONE |
| L11 N-1, N-2 | doc lines | lau/version.rs:8-9; lau/find_mac.rs | none | DONE BY WORDS ONLY |
| L11 N-3 | `pc_plan` refuses a control character | lau/plan.rs:380-386 | t/ln_pc_plan.rs; ran on the Mac in (T1); lane only | DONE |
| L11 N-4 | the launch folder named | lau/mod.rs:531-546 | t/ln_check_states.rs | DONE |
| L11 N-5, N-6, N-7 | nothing to build | - | - | DONE at base |
| L11 N-8 | see L12 | README | - | DONE BY WORDS ONLY |
| L11 N-9 | a scan of callers | t/ln_start_callers.rs | inside | DONE |
| L11 N-10 | red controls in two tests | t/ln_find_mac.rs, t/ln_version_run.rs | inside | DONE |
| L11 N-11 | R4: UNTESTED | lane STATUS section 5 | none | HELD AS RULED |
| L12 | R5: no figures; the licence loop in its own block | README, Build and test | my (T1) ran the block as written | DONE BY WORDS ONLY |
| L13 (a) | four programs named if the tests need them | README:128 keeps two | my (T1): no test skips for want of the others | DONE (nothing needed) |
| L13 (b) | the removal sentence, true to the code | README, Start Claude | my (L) | DONE BY WORDS ONLY |
| W1 (with C-2) | five classes by identity, "inside" also by `forbidden`; service starts and Start Claude | svc/workfolder.rs:117-179; svc/mod.rs:748-772; lau/mod.rs:428-438 | t/sv_work_folder.rs, t/ln_work_folder.rs; `_at_the_starts` seen red by me; my (F) table; the name half: NO ROW, graded N2 in (M) | DONE, one part without a row |
| W2 | not built here | - | - | OUT OF THE ROUND |
| W3 (with C3) | the record's folder and exclude against the saved ones; two lines | lau/mod.rs:441-510 | t/ln_program_folder.rs, inside; lane only for its copy | DONE |
| 4.6 list | done at main already (N3-1, N3-2, L-m1, N13-a, N13-b) | - | - | DONE at base |
| R9 | two lines, one text | windows/hooks.nsh:168; t/pk_nsis_hooks.rs:63 | cell D; `pk_nsis_hooks` in (T1) | DONE |
| R14 N1 | words | README:79 and svc docs | none | DONE BY WORDS ONLY |
| R14 N5 | 8b goes on with a program it has just adopted | svc/mod.rs:1220-1231 | none (the lane's BACKLOG says so) | DONE, no row |
| B1 (A3 a) | refuse a saved folder not its real path, Mac only, last | lau/mod.rs:345-370, :428 | M3, M4, M5; both tests seen red by me; my (F) spellings | DONE |
| a1 rows N1-N9, M1-M5 | as a1 section 3 | t/ln_mac_names.rs; t/ln_work_folder.rs; t/ln_mac_script.rs | inside; N8 compares the test's rule with `never_passed` and with the file run; M4 has both Unicode directions | DONE |
| a1 Scratch | the scratch asserted a real path; README sentence | t/ln_support/mod.rs:24-29; README | the suite | DONE |
| a1 source scan | no eval, unset; twice; LC_ALL=C | t/ln_mac_names.rs:606-654 | inside | DONE |
| C-1 | `case` in both tests; rows with a planted `[` | lau/plan.rs | t/ln_mac_names.rs; my (L) f-x2 and sx with a planted `[` | DONE |
| C-3 | the sitting sheet | not this lane's file | - | OUT OF THE ROUND |
| C1 | not in adoption | svc/mod.rs:593 calls `mac_args_now` | t/sv_work_folder.rs second half | DONE |
| C2 | the named folders themselves only | svc/workfolder.rs `SYSTEM` | t/sv_work_folder.rs; my (F) | DONE |
| C4 | rows b, c in any case | row a reached without a seam | - | DONE |
| R-6 | one STATUS row and one merge-in line for the two wizard sentences | lane STATUS sections 7 and 8 | - | DONE BY WORDS ONLY |
| R-19 | append-only BACKLOG, wizard's README lines untouched | cell D | - | DONE |

## (W) The words
Each sentence (or group of sentences with one evidence) the lane added or changed. T = true, N = narrower, W = wider, F = false.

| # | Where (at H) | Sentence | Rests on | Judged |
|---|---|---|---|---|
| 1 | svc/workfolder.rs:24-25 | "A swap between Start Claude's check and Terminal's `cd` is caught by the launch file, which refuses" | cell L: sx (a link) refused; sx-real (another REAL folder at the path): exit 0, the stand-in ran in it | **W, more protection than the code: N4.** ADDENDUM-1 row 5 wrote the words; its own 2.2 (line 112) says a real folder passes |
| 2 | svc/uninstall.rs:86 | "your data folder was kept: it is in Library/Application Support/CoAgent in your home folder" | `move_data` refuses exactly when the folder is NOT there (condition (i)); row o prints the sentence for a folder at `elsewhere/CoAgent` | **F for that input: Major**; the order fixed the words (lb :93) |
| 3 | README:81 | "Folders are compared by what they are on the disk, not by how their names are written." (and the list "Refused: ..." before it) | `checks::forbidden` refuses any path with a folder NAMED `.claude` (svc/workfolder.rs:171); cell F row named-claude: `<ordinary>/.claude/w` refused | **F: Major.** The list leaves this refusal out; the code refuses more, not less |
| 4 | README:81 | the classes, the eleven system folders "themselves", a link, a missing folder | svc/workfolder.rs `SYSTEM`; cell F, 45 rows | T |
| 5 | README:81 | "Screen 3 saves a refused folder without saying so: ... stopped and not started again ... until a folder it accepts is saved" | setup/folders.rs save; `sv_work_folder_at_the_starts` (reload part) | T |
| 6 | README:81 | "A program that already runs over such a folder is still the app's own: it can be ended and stopped." | `adoptable` calls `mac_args_now` (svc/mod.rs:593); the same test's second half | T |
| 7 | README:81; svc/workfolder.rs:24 | "A folder swapped between this check and the program's start is not caught." | read: no second look in `start_daemon` | T |
| 8 | README:79 | "never sent anything but the one status request each check makes" | `daemon::probe` is the only call before `held`/`found` | T (read) |
| 9 | README:79, last | the meeting point keeps listening after a death under a silent holder | read: `died` leaves the relay; End and Start session answer NoAnswer | T (read, not run by a probe of mine) |
| 10 | README:85 | "It starts only when its whole check is OK, and it runs that check again at the press; so one press asks CoAgent's program twice" | commands.rs:189, :201; ui/claude.js:43-52 | T |
| 11 | README:87 | "The launch file removes ... in any letter case ... every variable whose name begins `ANTHROPIC_` in any letter case. It refuses to start when such a name holds a line break or byte 1." | cell L: lc2, n2, n3, n7, n9; x2, x3, x5, x8, lc1 | T (ASCII letters only, as `plan.rs` says) |
| 12 | README:87 | "Each refusal is one line in the window beginning "CoAgent did not start Claude Code"" | cell L; with a function named `echo` planted the refusal has no words; a folder that cannot be entered prints the shell's own line (`cd ... \|\| exit 1`) | F in two corners (the first shown by my run, the second read): Major |
| 13 | README:89 | the check refuses the same folders, "each with its own sentence", and a folder not written as its real path | cell F, 12 spellings | T |
| 14 | README:89 | "It also refuses while CoAgent's program still checks another work folder than the saved one ..., or when no record says which folder it checks." | lau/mod.rs:441-510: the RECORD is compared, never the program; a record whose write failed is only logged (svc/mod.rs:921), so an older record can speak for a newer program | W, no input of mine shows it: Minor |
| 15 | README:91 | "a folder swapped between the check and the window is caught by the launch file, which refuses; ... and another real folder put at the same path passes." | cell L | T (the exception is in the same sentence) |
| 16 | README:12-28 | no login start; uninstall only called by tests; placeholders; what a start does | `login::ENABLED`; no caller of `uninstall::run` in src/; ui/index.html:119; lib.rs:57-58 | T |
| 17 | README requests | "A closed list of requests, one mapping (`Request`)"; `join` and `join_code` 610 s | client.rs:36-80 | T |
| 18 | README web rules | "each answers a small typed view or a fixed line, never a daemon answer as it came" | commands.rs | T (read) |
| 19 | README tests | scratch "must also be a real path ...: the launch tests stop with a message otherwise" | t/ln_support/mod.rs:24-29 | T |
| 20 | README tests | "Without `COAGENT_TEST_BIN_DIR` every test that runs the real programs says so and does not run" | `bin_or_say`, `as_daemon` (21 files) | T (read) |
| 21 | README tests | `--nocapture` shows more `test result:` lines | (T1): 75 and 84 | T |
| 22 | README identifier | socket `/tmp/<identifier>_si.sock` with `.` and `-` as `_`; `-sim`, `-sic`, `-siw` | plugin 2.5.5 `src/platform_impl/macos.rs` `socket_path`; `windows.rs:88-90` | T |
| 23 | svc/mod.rs:13-15; svc/state.rs "sent nothing" places | as 8 | as 8 | T |
| 24 | svc/state.rs:101-106 | a running line "can outlast a LATER silence: five places ..." | read at the five places | T |
| 25 | svc/state.rs:78 | `WorkFolderMissing` line | svc/workfolder.rs | T; leaves out the `.claude` name, as 3: Note |
| 26 | svc/mod.rs:903-909 | 2b's comment and two log lines | the code; row u | T |
| 27 | svc/mod.rs `nothing_runs` doc | "finds no program, this app holds no relay, and the relay's record names no live relay of ours" | the code | T |
| 28 | svc/uninstall.rs:1-24 | the module doc | the code; rows k, t, n, l, o, r, p | T |
| 29 | svc/workfolder.rs:16 | "by IDENTITY (device and inode), never by text" | the same doc, lines 14-15, names the `.claude` exception just before | T in its place: Note (placement) |
| 30 | lau/plan.rs:8-11, :16-20 | by its real path, "refuses if that is not the checked path"; the names "in any letter case, on both systems" | cell L; N8 | T |
| 31 | lau/plan.rs `MAC_REMOVE` doc | "`case`: a word of the shell's own, which no function taken from the environment can replace (one named `[` can)" | cell L: this sh takes `[` as a function and refuses `case`; f-x2 and sx still refuse | T |
| 32 | lau/plan.rs `MAC_REMOVE` doc | "in another [locale], one byte above 0x7F in any value would stop the list and nothing would be removed" | diag9: names listed BEFORE the byte are still removed | F as written; it describes what the file avoids, no protection claim: Major by RULED 6 (b) |
| 33 | lau/plan.rs `mac_script` doc | the compare; "another REAL folder at the same path passes" | cell L | T |
| 34 | lau/mod.rs:8-10, :338-344 | "so that the check refuses what the launch file would"; the data disk's second spelling | cell F: no lockout in 12 spellings | T |
| 35 | lau/mod.rs `program_folder` doc | "Whether the program that answers checks the saved work folder" ... "`rec`: the service's record" | as 14 | W: with 14 |
| 36 | lau/words.rs:25-31 | three new constants | cell L; t/ln_program_folder.rs | T |
| 37 | lau/find_mac.rs, lau/version.rs | no `#!` file runs under /bin/sh; the version run's folder | read | T (read) |
| 38 | ui/claude.js:4-7 | "one press of a start button asks CoAgent's program twice" | ui/claude.js:43-52 | T |
| 39 | BACKLOG (five entries) | places and reasons; no figures | read: `SETTINGS_SAVED`, `real_path_refusal` callers, login.rs:8; a fourth unguarded path (cell M) is not among "three paths without a test" | T, not complete: Note |
| 40 | t/sv_end_restart.rs:22-23; t/ln_pc_plan.rs | red controls "run in changed copies" | X-S1 made again by me; the others the lane's word | T for X-S1 |

Landing words (the lane's STATUS, sections 9 and 10): its figures for `H` (75 / 185 / 0; 84 / 194 / 0 / 269; the same two not run; 15 page tests ok) are the figures I measured. Its base figures (68 / 164 / 0; 77 / 173 / 0 / 230) are mine too. Its settings checksums I did not repeat: this check never reads those files. "Licences ok" is not mine: `cargo deny` is not in this check. I would sign: "The whole suite passes at this head, with the two tests that need Windows or a special switch not run; the launch file and the folder rules did what was ordered in a separate check's own probes, except one comment that promises more than the code does."

## (G) Merge readiness
2026-12-12 13:59:08 AEDT: `ls-remote origin refs/heads/main` printed `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` = `M`. Main has not moved past the lane's base: the merged tree is `H` itself; its tests are (T1)'s. `merge-base --is-ancestor M H` exits 0. Nothing was built for this cell.

Landing conditions:
- The closed fix list below.
- The owner's ONE real launch at the Mac after this check, told first on the board that day (ADDENDUM-1 section 5): a Terminal window opens and Claude Code starts in the work folder with no line beginning "CoAgent did not start Claude Code"; exactly one new Claude Code process, in the planned folder; its environment, by NAME only (`ps -wwE -o command= -p <pid>` piped at once into `/usr/bin/grep -c -i -E '^ ?(anthropic_|claude_config_dir=|claudecode=|claude_code_entrypoint=)'` after `/usr/bin/grep -o -E '(^| )[A-Za-z_][A-Za-z0-9_]*='`; not shown to work on this macOS), holds none of the three fixed names and no `ANTHROPIC_` name in any letter case, while `PATH`, `HOME` and `TERM` are there, about as many names as the last launch's 27 (control: the same counts on the window's login shell); the launch file on disk byte-equal to the plan; the app's answer is the prefix, the owner's sentence, then the new sentence; the before and after records of the last launch. If `ps -E` does not show the environment on this macOS, that step rests on the tests and this check. It cannot show the lower-case names: the owner's shell has none.

## (N) Names
55 needles from the command line over 3066 added lines (every `+` line inside a hunk) and the 15 commit messages: no name, account, home path or id. One match, hash b07f7872645d, is a folder name's slug inside the word "encoding" of an XML header. 15 mail addresses in messages are the tool's `Co-Authored-By:` trailer (listed, not graded). Text and binary controls fired. Left out as common words: Claude, RESEARCH, Websites, _archive.

## The points I was asked to weigh
- **(a) The items.** All built or held as ruled; none NOT DONE (cell I).
- **(b) The launch file.** As ordered in every row, with the exact words; the controls discriminate.
- **(c) The folder rules.** 45 of 45 classes as ordered; 12 spellings, no lockout.
- **(d) The tests.** Green at `H`. The four controls made again fired; Y-NR is equivalent; two ordered behaviours have no test that holds them.
- **(e) Scope and pins.** Clean; three new `remove_file` lines in tests, a Minor.
- **(f) The words.** One sentence claims too much (N4), four are false in a corner (Major), one is wider than the code (Minor), the rest hold.
- **(g) Merge readiness.** `main` = `M`; nothing to merge today.
- The drafter's fourteen readings: 1 (the record, not the program) confirmed, Minor. 2 holds for today's argument order. 3 confirmed by reading, Note. 4 (a): intended by the orders (a program that answers goes through `found`, nothing is started), and no row shows it; 4 (b) unreachable, as read. 5: no test reaches 8b's adopted arm. 6: see Y-NR. 7: canonicalize and `pwd -P` agreed on every spelling tried but the data disk's, which is refused by name. 8: holds; `~/Library/LaunchAgents` is a gap in the orders. 9 confirmed, Note. 10: `cd` fails closed, `echo` loses the words, `BASH_ENV` is not read. 11, 12, 13 hold. 14: below.
- **What the orders asked that the head may not do:** L13 (a): no test skips for want of the other two programs, so two are enough. S5 (c) and N-11: untested by ruling. The scratch's real-path assertion: there. M4: both Unicode directions are rows. N8: the test's rule is compared with `never_passed` and with the file's run. R-6: both lines are there. The letter-case row prints which kind of disk it met. Rows whose only control is a copy: X-S1's was ordered so; the rest are finding C7.
- **The findings seeded against the coordinator:** LaunchAgents confirmed (C6); the two wizard sentences confirmed (C8); controls living only in copies confirmed (C7); the real launch cannot be replaced by this check, confirmed; "a sub-folder of `/private/tmp` accepted" holds only for a home outside it, confirmed by my rows (`/private/tmp` is AboveHome for my throwaway home, and a sibling folder under it is accepted).

## Findings against the lane

**NO GO reasons (the CLOSED fix list: 1, 2 and 3; nothing else holds the landing)**

1. **N4: a sentence claims more protection than the code gives.** `apps/desktop/src-tauri/src/service/workfolder.rs:24-25`: "A swap between Start Claude's check and Terminal's `cd` is caught by the launch file, which refuses". Only a swap that changes the real path (a link, a folder that is gone) is caught. Another REAL folder put at the same path passes: in my cell L row `sx-real` the file exited 0 and the stand-in ran in the other folder (another inode). The README (:91) and `mac_script`'s doc (`launch/plan.rs`) say so; this doc does not.
   - Reproduction: `/usr/bin/python3 -I -B /private/tmp/qapn-6c2db79/s/celll.py run` (the line `sx-real`).
   - Fix in words: after "which refuses", add "when the folder's real path is no longer the saved one; another real folder put at the same path passes".
   - The words are ADDENDUM-1's row 5, so this is also finding C1 against the coordinator.

2. **N2 (RULED 2 (e)): the rule that refuses a folder by the name `.claude` has no test.** `src/service/workfolder.rs:171`, the half `checks::forbidden(work, env).is_err()`. The lane brief's W1 (4) orders it. The code does it. With that half taken out (mutant BM-1), all 21 tests of the six files that reach the rule stay green, and `<an ordinary folder>/.claude/w` is then accepted, where `H` refuses it: one answer of 82 changed.
   - Reproduction: `diff /private/tmp/qapn-6c2db79/lf/answers.tsv /private/tmp/qapn-6c2db79/lf2/answers.tsv` (`H`, then the mutant).
   - Fix in words: one row in `sv_work_folder_rule`: a folder inside one named `.claude` (and one in other letters) that lies outside the home and outside `CLAUDE_CONFIG_DIR`, expected `Claude`; show it red with the half taken out.

3. **N2 (RULED 2 (e)): End's restart over a program that is not the app's own has no test.** `src/service/mod.rs:1505-1507`, the return when `found` answers false. The lane brief (:60) orders "else the not-ours line", and nothing started. The code does it. With the return taken out (mutant BM-3), all 14 tests of the five files stay green; with a stranger answering at the name after End, `H` says `RunningOutsideUnchecked` and the mutant says `SessionOff`, so the owner would be told the session is simply off while an unknown program answers.
   - Reproduction: `grep '^QA' /private/tmp/qapn-6c2db79/m_pe.log /private/tmp/qapn-6c2db79/m_y3p.log` (`H`, then the mutant; the probe is in STATUS).
   - Fix in words: one more row in `tests/sv_end_restart.rs`: the held program gone and a program that is not adoptable at its name when End's restart looks; expected the not-ours line, nothing started, nothing sent to it but the status request; show it red with the return taken out.

**Major**

4. `src/service/uninstall.rs:86`, the words of `UninstallError::Data`: "your data folder was kept: it is in Library/Application Support/CoAgent in your home folder". When the data step refuses BECAUSE the folder is not there (condition (i)), the sentence sends the owner to the wrong place. The lane's own row o prints it for a folder at `elsewhere/CoAgent`. No product code calls the uninstall yet. Fix: name the real folder, or a second sentence for condition (i). The words were fixed by the order (C2 below); the lane flagged it (its STATUS, section 8 point 5).
5. `apps/desktop/README.md:81`: "Folders are compared by what they are on the disk, not by how their names are written." False for one rule: any path with a folder NAMED `.claude`, in any letter case, is refused by its name (`workfolder.rs:171`; my row `named-claude`: `<ordinary>/.claude/w` refused), and the sentence that lists what is refused leaves it out. The code refuses more than the README says, not less. Fix: add "any folder inside one named `.claude`" to the list and limit the sentence to the rest.
6. `apps/desktop/README.md:87`: "Each refusal is one line in the window beginning \"CoAgent did not start Claude Code\"". With a function named `echo` in the owner's environment the file refuses without a word (my row: exit 1, stderr empty). By reading, a folder that can no longer be entered ends with the shell's own line (`cd ... || exit 1`). Nothing starts in either case. Major by RULED 6 (b); the effect is small. Fix: say both.
7. `src/launch/plan.rs:215`, `MAC_REMOVE`'s doc: without the C locale "nothing would be removed". `diag9.txt`: the names this shell lists before the byte are still removed. A wrong reason in a comment, the code is right. Major by RULED 6 (b) only. Fix: "the names after it would not be removed".

**Minor**

- A new `remove_file` call in three test lines: `tests/ln_mac_names.rs:96` and `tests/ln_mac_script.rs:339`, `:340`. ADDENDUM-1 of this check, row 3: every path lies under a folder the test made itself (`rec` is `ln_support::fresh(..)/rec`; every caller read). The lane brief (:206) says "`remove_file` only where it already is". Fix: rename the old recordings aside, or a word in the orders that a test may clear its own.
- `README.md:89` and `launch/mod.rs:458-489`: "refuses while CoAgent's program still checks another work folder". What is compared is the service's RECORD, not the program; a record whose write failed is only logged (`service/mod.rs:921`), so after a failed write an older record can answer for a newer program. I built no input that shows it. Fix: compare the record's pid with the one that answered, or say "by the service's record".

**Notes**

- Mutant Y-NR (the data step no longer asks whether the app holds a relay) survives and is EQUIVALENT: the relay is set only at `service/mod.rs:1366`, reached from Start session (refused at :1182 once the service is done) and from the relay watcher (returns at :1388 then); the uninstall takes the relay and marks the service done, for good, before the data step.
- Rows that do not exist: the uninstall's condition (ii) when a program answers at the data step; condition (iii) at the data step (row l is refused earlier, at the add-on's check); Start session's 8b arm that keeps an adopted program (the lane says so itself).
- `tests/ln_mac_names.rs` row N9: its red control fires on `ANTHROPIC_UP` only. This shell lists variables in its own order, so `anthropic_x` comes before the kept name `AAA_COAGENT_BYTES` and is removed even without `LC_ALL=C`. A kept name this shell lists first (mine was `B`) makes both names show.
- `workfolder.rs:16` "never by text" stands two lines after the one rule that is by text.
- `mac_start_args` reads `settings.json` twice (`service/mod.rs:752`, `:754`); a Save between the two could check one folder and start over the other. A window of microseconds; not shown.
- `~/Library/LaunchAgents` itself is accepted as a work folder; the orders' classes do not name it.
- The public `work_folder_part_of` applies the real-path rule and not the folder classes (as ordered, its signature fixed): a caller from the wizard's side gets one and not the other.
- After a later `OtherDisk` error `launch/` is already in the Trash; the doc says this for `Data` only.

## Findings against the coordinator

- C1. ADDENDUM-1 row 5 ordered the sentence of reason 1 while its own section 2.2 says another real folder passes.
- C2. The lane brief (:93) fixed the words of Major 4.
- C3. The brief's N1 ("no new `remove_file`") is wider than what it protects, the PRODUCT removing files; ruled so by Friday in ADDENDUM-1. The orders also disagree with themselves: item L2 (:113) and ADDENDUM-1 row N4 of the lane ask for recordings to be cleared, while :206 allows no new `remove_file`.
- C4. ADDENDUM-1 row N9 and the check brief: "named to sort first" does not hold; this shell does not sort. The brief's control ("lets `anthropic_x` through in the N9 row") cannot fire as written. I corrected the kept name once.
- C5. The check brief asks a clippy log for `Checking coagent-app`. The package's build script prints `Compiling coagent-app` instead, on every run. I used `-v` (clippy-driver over the library, the program and all 72 test files).
- C6. The lane brief (W1) gives `~/Library/LaunchAgents` as the reason for class (3), and no class refuses that folder itself.
- C7. Several red controls live only in copies the lane ran once, at an earlier commit. I made four again; the others are the lane's word.
- C8. ADDENDUM-2 R-6 lets the lane land while two sentences of the wizard are untrue for a refused folder ("Saved. The next Claude window ..."); they wait for a wizard round.
- C9. The lane brief (:60) orders the not-ours line at End's restart and lists rows a, b, c and silence, none for that line; W1 (4) orders the `.claude` name and lists no row for it.

## Windows-only lines (read, not compiled or run for Windows by this check)
`workfolder.rs` `id` answers None off unix and is never reached, since `refused` returns first for Windows. `nothing_runs` off unix answers false, so a data step there would refuse. `pc_plan` refuses a control character in the three paths (run on the Mac by `ln_pc_plan`). R9: one text, twice, as ordered. Nothing reads wrong.

## For the owner, in plain words

What changes for you once this lands:
- When you press Start Claude on the Mac, the small start file now clears every setting whose name begins ANTHROPIC_, in capitals or not, and the three Claude Code settings by name, in capitals or not. I ran it with fourteen awkward sets of names and it did what it says each time.
- If one of those names cannot be cleared, or your work folder was swapped for a link to another folder after CoAgent checked it, Claude Code is not started and the window shows one line saying why.
- CoAgent no longer works over your home folder, its own folder, a Claude Code settings folder, or the main system folders. It tells you to choose another folder on screen 3.
- If a folder is written in a way that goes through a link or in other capitals, the panel asks you to choose it again. I tried twelve ways of writing a folder: whenever the panel said yes, the start file worked too.
- Ending a session no longer starts a second copy of CoAgent's program when one is already running.
- The Mac uninstall can now also move your data to the Trash, always moved and never deleted. No button does this yet.

What still waits for your one real launch at the Mac:
- You will be asked to see that a Terminal window opens, that Claude Code starts in your work folder, and that no line beginning "CoAgent did not start Claude Code" appears. Someone with you will check, by name only, that none of the cleared settings reached it.
- That launch cannot show the lower-case names being cleared, because your own shell has none. That rests on the tests and on this check.

What is still not protected:
- If someone puts a different real folder at exactly the same place between the check and the start, it is not noticed. One comment in the code says it is; that has to be corrected before this lands. Two other things work today but have no test to keep them working, and need one first.
- Screen 3 still says "Saved" for a folder CoAgent will then refuse. The refusal comes right after, with its own line.

What nobody has seen: the real window, the menu-bar icon, any question box, the real Trash, and anything on a Windows PC.

## What was NOT checked
- The owner's real launch; the window; the tray; any dialog; the real Trash; the uninstall's delete arm through a product caller; the R9 box as a PC shows it; every Windows-only line beyond reading.
- `ln_spawn_pc_console` and `pr_make_plugin_live` (their variables are never set here).
- The data folder on another disk; a failed record write followed by a folder change (reading only); licences.
- Anything landing on `main` after my last read.
- The lane's eleven planted copies I did not make again: their reds are its word.
- A Save between the two settings reads of one start; the uninstall's condition (iii) and its "a program answers" leg at the data step.
- Cut under RULED 1: nothing.

## Voids, stops and slips of mine
- STOP: the one `STOP Q8` above. Two clippy logs VOID by the letter, then shown with `-v`.
- STATUS: a line at 13:04:45 claimed a reading before it was done (corrected at once); after my context was compacted I wrote to STATUS before re-reading the brief (read by 13:10:36; nothing had to change); "cell D: every line as named" and "cell N: 0 hits" were each written too early and corrected beside the line.
- X-U1 started 18 s after the first load read, not 20.
- After a second compaction (about 13:26) I again ran and wrote before re-reading the brief; re-read whole by 13:46:59, nothing had to change.
- STATUS said at 13:42:20 that I had signalled a leftover program; it had ended by itself (corrected beside the line).
- A wait loop of mine failed at 13:42 and nothing ran in it.

## What `Q` holds
`/private/tmp/qapn-6c2db79`: 15G. A restart empties it. Everything the verdict rests on is copied to the evidence folder; the trees, targets, probe folders and mutant copies would have to be made again, so cells (T1), (L), (F) and (M) would need a re-run to be seen again.
