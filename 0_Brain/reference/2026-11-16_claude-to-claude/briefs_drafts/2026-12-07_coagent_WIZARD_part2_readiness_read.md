# WIZARD part 2: readiness read (read-only reader for Friday, 2026-12-07)

Repo `G` = coagent/2_Project_Files. Briefs = `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/` (the folder named in my order, `0_Brain/reference/.../briefs_drafts/`, does not exist; the WIZARD STATUS:3 and brief:5 name this one). This file is written in the folder named in my order.

## 0. Can part 2 be ordered now?
No. Part 2's base is main after SERVICES and LAUNCH have landed (brief:118, section A). Neither has: `merge-base --is-ancestor` says services 21374a5 and launch 2358d33 are NOT ancestors of main c2f59eb. SERVICES waits on Kam's open card `general-c2c-services-fourth-nogo-words-1207` (decisions.json: status open); LAUNCH sits at `STOP Q6: tray item waits for SERVICES (RULING 14)` (STATUS_LAUNCH.md last line).
Main's move since the fork does not touch the lane: 0 shared paths (section 4). The only order possible today is optional: merge main c2f59eb into `wizard` and re-run the early-part suite. Section A ties the merge to the part 2 addendum, so Friday must rule that first.
When part 2 is ordered, the addendum needs:
- the new base;
- Friday's 10:43 rulings (daily_friday/2026-12-07.md:40);
- R5's shape now that SERVICES owns the delete arm;
- a home for L-1 and L-3.

## 1. What part 2 is; what part 1 delivered; branch
Files (`ls -l`), each read whole:
- `2026-12-07_coagent_WIZARD_brief.md`: 26157 bytes.
- `2026-12-06_coagent_WIZARD_brief_DRAFT.md`: 20997 bytes. Same as the brief, with `{{BASE}}` and an empty ruled section.
- `2026-12-07_coagent_WIZARD_ADDENDUM-1_second-reader.md`: 3070 bytes.
- `2026-12-07_coagent_WIZARD_second-reader_findings.md`: 12209 bytes.
- `2026-12-07_coagent_WIZARD_ADDENDUM-2_readings-while-waiting.md`: 2689 bytes.

Part 2 is everything outside the early-part closed list (brief:118 "NOT in the early part"):
- `commands.rs` 4 commands (R1);
- `lib.rs` `.plugin(tauri_plugin_dialog::init())` + handlers (item 3);
- `index.html` screens 1/3/4/5 + `#end-confirm`;
- `ui/setup.js`;
- `views.rs` doc lines (C.5);
- the three `as_*` tests (item 4);
- R3 work folder (`wz_folders`), R4 screen 5 both branches;
- R5 tray Uninstall: held until an addendum names the delete-branch owner (B);
- README/BACKLOG APP-FIX notes (item 5);
- `wz_login_branch`, `wz_uninstall_confirm`, `wz_writes_confined`;
- the waiting sentences (STATUS_WIZARD:67-73);
- the merge of main and a re-read of every cited line (brief:118).

Part 1 delivered (STATUS_WIZARD):
- commits 23b11ba (tauri-plugin-dialog =2.9.0, 5 crates added to the lock, licences ok on 4 targets, notices) and d1fa16e (`setup/addon.rs`, `mod.rs`, `words.rs`, `wz_addon` 16 rows, `wz_words` 6 rows) (:21-30, :54-66);
- suite 61 passed / 0 failed, clippy/fmt/deny green (:85-88);
- red-first and mutant copies (:76-95);
- scope 0, forbidden set 0 (:99-100).

Branch `wizard`, head d1fa16eaeec766a9729f06d55bdd4a3827a2fc86 (`ls-remote origin wizard`; refs/heads/wizard and refs/remotes/origin/wizard the same). Fork point: `git merge-base d1fa16e c2f59eb` = 71a85fcd20933f31bb8830557518423290e6cbf9. Main is c2f59eb8d130cb592ea3a9e8f101737b1141abdb by my `ls-remote origin main`; packaging-2c is the same sha.

## 2. What the seat waits for
It does not say in its own words. STATUS_WIZARD:225-226 is only `d1fa16e…` then `READY FOR PART 2 WIZARD`, at the end of its ADDENDUM-2 answer. The wait is defined by the brief (brief:118): "you wait: an addendum from Friday will give the new base once SERVICES and LAUNCH have landed … Your wake is a pane line from Friday naming that addendum". ADDENDUM-2:1 repeats it: "Part 2 still waits for SERVICES and LAUNCH to land." ADDENDUM-2:1 also says the early part "gets its check with part 2". So the wait is for an order from the coordinator, gated on two other lanes. It is not waiting on a check or a Kam ruling.

## 3. Blocked today?
- **SERVICES: BLOCKED.**
  - Not an ancestor of main (my merge-base).
  - Verdict R4 NO GO (gate_SERVICES_R4_verdict.md:1, :8).
  - Card `general-c2c-services-fourth-nogo-words-1207` is open (decisions.json).
  - Its STATUS ends `READY FOR QA SERVICES R4` at 21374a5.
  - Part 2 needs its `settings_file::write`, `Service::reload`, `login::ENABLED`, `uninstall::run`, `off_thread` (STATUS_WIZARD:156-168).
- **LAUNCH: BLOCKED.** Not an ancestor of main; STATUS_LAUNCH last line `STOP Q6: tray item waits for SERVICES (RULING 14)`. Part 2 needs its `SCRIPTS` list and screens 2 and 7 (brief:14).
- **PAIR-CODE: NOT BLOCKED.** 83fffc3 is an ancestor of main. Its `BACKLOG.md` change is a text conflict to expect in part 2 (findings F12). Whether LINK-UI's "address beside the code" code now exists: not established.
- **PACKAGING-2C: NOT BLOCKED.** main = packaging-2c. It set the identifier to `live.coagent.desktop` (`git diff 71a85fc c2f59eb -- tauri.conf.json`). `pk_identifier_one_place` scans every file under apps/desktop. `git grep -c live.coagent.desktop d1fa16e -- apps/desktop` gives 0 hits (rc 1), and the control at c2f59eb gives 1 hit (the conf). Nothing in the lane trips it by text. Not run.
- **R5's delete arm: BLOCKED.** Friday ruled that SERVICES owns it, in a follow-up round "AFTER the fourth check's verdict and the landing" (daily_friday:40). No addendum carries this to the seat yet. The option text of the uninstall-data card has not been read for that round (same line: "NOT YET DONE").
- **Card replace-on-click `general-c2c-installer-addon-replace-on-click-1207`: NOT BLOCKED.** Ruled a at 10:20:30 (decisions.json ruled_choice a). The brief's C.2 "RESTS ON AN UNRULED CARD" is stale.
- **Card `general-c2c-uninstall-folder-left-message-1207` (open): NOT BLOCKED.** It is the Windows uninstaller's message (its title). R5 is Mac only, "PC: none (NSIS)" (brief:66).

## 4. Paths changed since the fork (71a85fc)
`git diff --name-only 71a85fc c2f59eb` gives 23 paths (16 commits):
```
BACKLOG.md
apps/desktop/scripts/check-bundle.sh
apps/desktop/scripts/package-mac.sh
apps/desktop/src-tauri/tauri.conf.json
apps/desktop/src-tauri/tests/pk_identifier_one_place.rs
apps/desktop/src-tauri/tests/pk_nsis_hooks.rs
apps/desktop/src-tauri/tests/pk_scripts.rs
apps/desktop/src-tauri/windows/hooks.nsh
crates/coagent-daemon/build.rs
crates/coagent-daemon/src/{engine,invite,ipc,link}.rs
crates/coagent-daemon/tests/{ds_service,pc_code,pc_code_win}.rs
crates/coagent-relay/README.md
crates/coagent-relay/red-controls/run.py
crates/coagent-relay/src/{client,tls}.rs
crates/coagent-relay/tests/learn_pin.rs
docs/DAEMON.md
scripts/red-controls-daemon.sh
```
(The tool printed each path on its own line; I folded the braces here only to save room.)

`git diff --name-only 71a85fc d1fa16e` gives 10 paths:
```
apps/desktop/Cargo.lock
apps/desktop/Cargo.toml
apps/desktop/THIRD-PARTY-NOTICES.md
apps/desktop/src-tauri/Cargo.toml
apps/desktop/src-tauri/src/lib.rs
apps/desktop/src-tauri/src/setup/{addon,mod,words}.rs
apps/desktop/src-tauri/tests/wz_addon.rs
apps/desktop/src-tauri/tests/wz_words.rs
```
Overlap (`comm -12` on the sorted lists): none. Expect no textual conflict from merging c2f59eb (my inference; no merge was run).

## 5. Merging main into the lane
- Brief:118 (section A, which "WINS", brief:115): "an addendum from Friday will give the new base once SERVICES and LAUNCH have landed (you then merge main into `wizard` and re-read every cited line)."
- Brief:7: "Never use the local branch `main` (stale)."
- Brief:90: "Push only `wizard`."
- Allowed, and tied to the part 2 addendum. No ruling number is given; it sits in section A of RULED BY THE COORDINATOR. Neither addendum mentions merging. Nothing allows or forbids a merge of an intermediate main.

## 6. My reading (labelled mine)
**Smallest correct next order:** none for part 2 today.

If Friday wants the lane kept current, a short ADDENDUM-3:
- merge origin main c2f59eb into `wizard`;
- re-run the README block and the four licence runs, with `pk_identifier_one_place` and `pk_scripts` named;
- re-run the early-part scope check from the new merge-base;
- push `wizard`;
- last line again `READY FOR PART 2 WIZARD`.

That needs a Friday ruling, because section A ties the merge to part 2. Its value is small: a second merge follows once SERVICES and LAUNCH land.

**Before part 2, Friday must:**
1. get Kam's tap on the services card, then SERVICES and LAUNCH landed;
2. carry the 10:43 rulings into the addendum:
   - add-on step BEFORE `service::start` (the brief's R2, brief:41, says "after");
   - handler order main, SERVICES, LAUNCH, WIZARD;
   - renumbering of the "red control 9…" blocks;
3. rule R5: build the tray question now with "keep" only, or wait for SERVICES' `keep_data` argument;
4. read the uninstall-data card's option text;
5. give L-1 and L-3 a home (C.6 takes them off WIZARD; daily_friday:40 says still unruled);
6. order the F11 read of the dialog crate before the `.plugin(...)` line;
7. order the R4 branch: B says identifier ruled a, but `login::ENABLED` stays false (STATUS_SERVICES tail, item 3), so branch A shows.

**Contradictions inside the brief and addenda:**
- brief:15 "without … `lib.rs`" vs A (brief:118) one `mod` line allowed.
- brief:11 "(but FOR FRIDAY 6)" plugin exemption vs C.6 "`src/plugin/**` stays forbidden … whole".
- brief:27 "STOP Q5" on a delete ruling vs B "do not stop for it now".
- brief:90 "no network" vs ADDENDUM-1 F1 crates.io allowed.
- brief:70 Item 0 "CHANGED → STOP Q1" and A "a shared file is STOP Q1" vs ADDENDUM-1 F3 (lib.rs overlap expected, not a stop).
- brief:82 scope pattern vs ADDENDUM-1 F8 (narrower one for the early part).
- brief:7 last-line set has no `READY FOR PART 2` (A adds it; A wins).
- brief:41 "after SERVICES' start" vs the seat's proposal accepted at daily_friday:40 ("BEFORE").
- brief:66 R5 confirm "data folder is kept", Cancel default, vs card uninstall-data = a (ask, keep selected; brief B).
- brief:14 `Service::reload` at `mod.rs:1311` vs seat's read `mod.rs:1393` at 21374a5 (STATUS_WIZARD:160). This is a moved line, not a conflict.
- C.2 "RESTS ON AN UNRULED CARD" is now stale (card ruled a).
