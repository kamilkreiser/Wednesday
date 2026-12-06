RULED by Friday 2026-12-07 (drafted 2026-12-06 by an in-session drafter). READ THE LAST SECTION, RULED BY THE COORDINATOR, FIRST: it binds you and it changes where you start (an EARLY PART on today's main).

**Placeholder Friday fills before sending:** `71a85fcd20933f31bb8830557518423290e6cbf9` = the full SHA of `origin/main` after lanes SERVICES and LAUNCH have both landed (PRECONDITIONS). At drafting `git ls-remote origin main` printed `71a85fcd20933f31bb8830557518423290e6cbf9` [RAN]; `services` (`8f2ead0…`) and `launch` (`2358d33…`) are NOT ancestors of it [RAN `merge-base --is-ancestor`]. Line tags: **[at <sha>; re-read at 71a85fcd20933f31bb8830557518423290e6cbf9]**. [RAN] = drafter ran it, read verbs only. [DR] = drafter's reasoning, unrun: confirm it. Words from the plan (`0_Brain/reference/2026-11-16_claude-to-claude/32_installer-remaining-lanes-plan_DRAFT.md`, [PLAN n]), the design (`…/31_installer-app-design_DRAFT.md`, [DN n]), STATUS files and verdicts are their authors', true only where a code line is cited.

This brief is from Friday (the owner's laptop coordinator). Project: CoAgent ("Claude to Claude"), personal, no client. For a NEW seat, WIZARD, on Opus, with no memory. No mailbox: STATUS is how you report; a pane line naming an addendum in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/` is how you are answered.

`<repo>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`. FIRST: `git -C '<repo>' ls-remote origin main` must print `71a85fcd20933f31bb8830557518423290e6cbf9`; else STATUS gets `git -C '<repo>' diff 71a85fcd20933f31bb8830557518423290e6cbf9 origin/main --stat -- apps/desktop`, last line `STOP Q1`. Then `git -C '<repo>' worktree add --no-track -b wizard '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/wizard' 71a85fcd20933f31bb8830557518423290e6cbf9` (UNRUN: it writes; `ls coagent/worktrees/` shows no `wizard` [RAN]); `git -C '<worktree>' rev-parse --abbrev-ref wizard@{upstream}` must FAIL (quote it). Never use the local branch `main` (stale). STATUS: `coagent/5_Project_History/STATUS_WIZARD.md`; its last line always begins with one of `IN PROGRESS: `, `STOP Q<n>: `, `READY FOR QA WIZARD` (head SHA on the line above).

# WIZARD: screens 1, 3, 4 and 5 work; the add-on is written at every start; every screen carries its true limits

**In two sentences.** This lane is the owner's own wish answered: "a clean visual insller with a wizard and step by step guide" (`0_Brain/learnings/2026-12-06_owner-test-must-be-one-click-install-not-a-paste-sheet.md:4`, verbatim). It wires screen 1 (welcome and limits), 3 (work folder and an optional excluded sub-folder, saved through SERVICES' writer), 4 (the add-on written by PLUGIN-RENDER's `render_into` at every app start, replaced only on the owner's click), 5 (start at login, through SERVICES) and the tray's Uninstall item, and puts the words of design §6 on every screen ([PLAN 50], items 5, 11, 15 [PLAN 25], [PLAN 31], [PLAN 35]). **It is NOT:** screen 2 or 7 or "Start Claude" (LAUNCH), screen 6 or linking (LINK-UI), starting or stopping programs (SERVICES), the bundle or NSIS (PACKAGING), any file under `src/service/**`, `src/launch/**`, `src/plugin/**` (but FOR FRIDAY 6), `crates/`.

## PRECONDITIONS
- **Must have landed before launch:** SERVICES (writer `service::settings_file::write` `:17`, `Service::reload` `service/mod.rs:1311`, `login::ENABLED` `login.rs:20`, `uninstall::run` `uninstall.rs:123`, reader `settings::read` `settings.rs:198` [at 8f2ead0; re-read at 71a85fcd20933f31bb8830557518423290e6cbf9]) and LAUNCH (`as_web_view_rules`' closed `SCRIPTS` list `:18-21`, screens 2 and 7 in `index.html` [at 2358d33]). Plan order SERVICES → LAUNCH → WIZARD [PLAN 59]. SERVICES had a third NO GO tonight (`m1_review/gate_SERVICES_R3_verdict.md`); its APIs may move: every line above is re-read.
- **Could be built before, touching no file those lanes own (FOR FRIDAY 1):** Item 1's dependency step (the dialog crate, its licences) and `src/setup/addon.rs` with its `wz_addon_*` tests, on `71a85fc`, in this worktree, without `commands.rs`, `lib.rs`, `index.html`, `tray.rs`.

## RULED BY THE OWNER (option text verbatim, `bash …/tools/decision_queue.sh show <id>` [RAN])
- `general-c2c-installer-addon-where-loaded-1206` = a, "Only windows CoAgent opens": "A Start Claude with CoAgent button opens a Claude window with the add-on. Your other Claude sessions are untouched." (C-37, `CLARIFICATIONS.md:328`). So screen 4 writes only into CoAgent's own folder.
- `general-c2c-installer-pc-permission-prompts-1206` = a, "Ask as normal": "The PC's Claude asks you as Claude Code normally does. Skipping stays behind a setting with a red warning." (C-39, `:344`). No skip setting is built here.
- `general-c2c-installer-unsigned-first-test-1206` = a, "Unsigned for the first test": "One warning to click past on each machine. No spend now." (C-36, `:320`).
- `general-c2c-installer-first-test-pairing-1206` = a, "Wait for the short code": "Your first test links the machines by typing the short code. The test comes later." (C-38, `:336`).
- `general-c2c-pair-code-how-pc-finds-mac-1206` = a, "Address shown beside the code" (C-41, `:360`): LINK-UI's, named here so screen 1's words agree.
- Friday's defaults told to the owner, NOT his rulings: "start at login pre-selected" (`0_Brain/tasks/NEXT-PICKUP-FRIDAY.md:21`).

## LINES THAT REST ON AN UNRULED CARD
- **RESTS ON AN UNRULED CARD `general-c2c-installer-app-identifier-1206`:** screen 5. SERVICES keeps `login::ENABLED = false` until it is ruled (`login.rs:20` [at 8f2ead0]). Branch A (false): screen 5 shows one line, "Start at login will be offered in a later version", no switch, Next allowed; `cmd_login_item` is never called. Branch B (true at your base): a Yes/No switch, Yes pre-selected; Next calls `cmd_login_item(Some(choice))`; an error is shown and Next stays. You cannot flip the constant (forbidden file): build both, test A, test B's page logic against a stand-in answer.
- **RESTS ON AN UNRULED CARD `general-c2c-installer-uninstall-data-1206`:** the Uninstall confirm's data sentence. `uninstall::run` moves add-on and app to the Trash and keeps the data folder (`uninstall.rs:1-4` [at 8f2ead0]). Until ruled the confirm says exactly that. If the card is ruled a or c (a delete choice): `STOP Q5`; the delete is SERVICES' code, not this lane's.
- **RESTS ON AN UNRULED CARD `general-c2c-installer-mac-daemon-between-sessions-1206`:** the screen 1 sentence on what runs. a: "While CoAgent is open, its program runs and checks every Claude window CoAgent opened." b: "CoAgent's program runs only during a session." Write both as constants; show the one matching SERVICES' `BETWEEN` at your base.
- `general-c2c-installer-mac-only-first-look-1206`: nothing in the code; only when the owner first sees these screens.

## OWED TO THIS LANE (at source)
- APP-FIX check, five of its seven Notes (`0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_APP_FIX_verdict.md:243-249`; the other two, `:245-246`, are LINK-UI's): `:243` README "runs only in a live session" wider than the 120 s loop (README `:56`, BACKLOG `:2035` [at 71a85fc]); `:244` views.rs gate-off doc, add "if one was seen before" (`views.rs:172-173`); `:247` README "by the daemon's own … rule" is a copy (`README.md:42`); `:248` cite `watch.rs:480-482` (`views.rs:74-75`); `:249` a BACKLOG entry names the coordinator seat (`BACKLOG.md:2043`): append a correcting entry; never edit an old one.
- PLUGIN-RENDER check (`…/gate_PLUGIN_RENDER_verdict.md`): L-1 `:179` (`launch.rs:91-96` [at 71a85fc] `number()` takes `0333`: 2.1.0333 reads as measured); L-3 `:180` (words, `write.rs:10-13`, `mod.rs:8-9`); L-7 `:185` (programs folder not glob-checked: SERVICES' `gate_folders_plain`, `daemon.rs:205-214` [at 8f2ead0], checks `bin`: re-read, record, no work); L-8 `:186` (`.plugin-staging-*` left by a kill: count them on screen 4, remove nothing: step 7 bans it).
- APP-SHELL check, Notes for packaging (`…/gate_APP_SHELL_verdict.md`): `:237` hidden-window polling (the owner's click-through: section ACTS), `:240` identifier (the card above), `:241` and `:243` PACKAGING's (no code here).
- PACKAGING (`5_Project_History/STATUS_PACKAGING.md`): `:466` "the app must re-render it at every start … not only at first run"; `:445-450` two notice lines for `THIRD-PARTY-NOTICES.md`.
- PLUGIN-RENDER STATUS `:249-252` (the PC manifest's words "does not check or record" win over the design's L1/L2 draft, [DN 157], [PLAN 35]); `:442` (words for `SocketTooLong`).
- SERVICES STATUS `:237-238` (settings form), `:426` (Uninstall menu item and confirm: this lane), `:436`, `:438`.

## 1. Rulings (drafter's proposals, Friday rules)
- **R1 Where.** New `src-tauri/src/setup/` (`mod.rs`, `addon.rs`, `folders.rs`, `words.rs`), `ui/setup.js`. Every function takes `env: &dyn Fn(&str) -> Option<OsString>` and folders as arguments; tests pass a throwaway home. Commands appended at the END of `commands.rs`: `cmd_setup_state`, `cmd_pick_folder(which: String)`, `cmd_setup_save(workspace: String, exclude: String)`, `cmd_addon(replace: bool)` (4; no parameter named `cmd`).
- **R2 Add-on at every start, case table** (`plugin::render_into_with` → `Rendered` / `Refusal`, `plugin/mod.rs:75-125`, `:279-288` [at 71a85fc]). Called once from `setup` after SERVICES' start, and by `cmd_addon`:

  | Result | Action | Screen 4 / test row |
  |---|---|---|
  | `Written` | none | "Installed" / wz-a1 |
  | `AlreadyCurrent` | none | "Installed" / wz-a2 |
  | `Exists{at}` at start | nothing moved | "An earlier add-on differs from this version" + a Replace button / wz-a3 |
  | `Exists{at}` after Replace click | rename `plugin` to `plugin.aside-<UTC yyyymmddThhmmssZ>` (taken name: `-2` … `-8`, then refuse), render again | second `Written`: "Replaced; the earlier one is kept as <name>"; anything else: that refusal, the aside kept / wz-a4, a5 |
  | `SocketTooLong{bytes}` | none | "Your home folder's path is too long for CoAgent on this Mac (bytes over 103). Nothing was written." / wz-a6 |
  | `Link`, `NotAFolder`, `ClaudeFolder`, `OutsideHome`, `NotSibling`, `GlobCharacter`, `BadCharacter`, `NotUtf8`, `NotAbsolute`, `NotNormal`, `WindowsPath`, `Missing` | none; never moved aside | the refusal's own `Display` / wz-a7 (one row each) |
  | `NoDataDir`, `NoHome`, `NoProgramsFolder`, `ProgramMissing` | none | `Display` + "Reinstall CoAgent." / wz-a8 |
  | `Io` | none | `Display` + Check again / wz-a9 |
  | rename fails | none | "Could not move the earlier add-on aside: <reason>" / wz-a10 |

  Move-aside only on the owner's click: PLUGIN-RENDER refuses, never repairs (`write.rs:16-17` [at 71a85fc]), and a different folder may be another program's work [DR]. Also on screen 4: the count of `<CoAgent>/.plugin-staging-*` (L-8), none removed.
- **R3 Work folder, case table.** Folder picker = `tauri-plugin-dialog` called from Rust only (no capability, no page permission) [PLAN 50]. `which` = `workspace` | `exclude`; any other text: refused. Exclude is a second pick, turned into a path relative to the work folder.

  | Input | Result | Row |
  |---|---|---|
  | pick cancelled | no change | wz-f1 |
  | workspace picked, `settings::check` Ok, no exclude | `settings_file::write`, then `reload()`: "Saved. CoAgent's program uses it from its next start." | wz-f2 |
  | `settings::check` Err (`settings.rs:112` rules: glob characters, length, `..`, a component shared with the work folder…) | its text; nothing written | wz-f3 (one row per refusal at your base) |
  | exclude outside the work folder, or equal to it | "Pick a folder inside your work folder"; nothing written | wz-f4 |
  | path not UTF-8 | refused; nothing written | wz-f5 |
  | write Err | its text; `reload` not called | wz-f6 |
- **R4 Screen 5:** the two branches above. **R5 Uninstall (Mac):** one tray item "Uninstall CoAgent…"; a Rust confirm dialog (Cancel default) naming what moves to the Trash and that the data folder is kept; Yes → `service::uninstall::run`; each `UninstallError` shown in its words. PC: none (NSIS).
- **R6 Words.** Design §6 lines [DN 155-170], each tested against code before commit; L1/L2 become "On this PC CoAgent does not check or record what Claude does." Per-machine text sits in `<div class="side" data-side="mac|pc">`, which `app.js` `sides()` already hides by system (`app.js:36-41`, `:189` [at 71a85fc]). The eight placeholders "Words to come (lane WIZARD-WORDS)" (8 at 71a85fc, 7 at 2358d33 [RAN `grep -c`]): screens 1, 3, 4, 5 and `#end-confirm` filled; 6 and 7 left to their lanes.

## 2. Work items (CLOSED list; anything else `STOP Q<n>`)
0. Base checks: ls-remote; `merge-base --is-ancestor` of SERVICES' and LAUNCH's landed heads in `71a85fcd20933f31bb8830557518423290e6cbf9`; sha256 of `lib.rs`, `commands.rs`, `tray.rs`, `index.html`, `app.js`, every `as_*.rs`, both Cargo files, `Cargo.lock`, `deny.toml`; re-read every cited line (`same` / `moved to :n` / `CHANGED`; CHANGED → `STOP Q1`).
1. Dependency: `tauri-plugin-dialog` pinned exactly in `apps/desktop/Cargo.toml` `[workspace.dependencies]` (the pins live there, `:16-23` [at 71a85fc]) and in `src-tauri/Cargo.toml`; the four per-target `cargo deny … check licenses` of README `:98-100` green; new crates listed in `THIRD-PARTY-NOTICES.md` with PACKAGING's two lines. A licence outside `deny.toml`: `STOP Q3`.
2. Tests first (`wz_` prefix; no reader at 71a85fc: `git grep -E '\bwz_'` 0 lines [RAN]), each red before its code or with its red control inside: `wz_addon` (R2 rows), `wz_folders` (R3), `wz_login_branch` (R4 A), `wz_uninstall_confirm` (R5 words against `uninstall.rs`), `wz_words` (no screen says "checked" or "protected" on the PC side; L1/L2 text exact), `wz_writes_confined` (throwaway home: only `<CoAgent>/settings.json`, `plugin`, `plugin.aside-*` change; `~/.claude`, `~/.claude.json`, `CLAUDE_CONFIG_DIR` byte-equal).
3. Code (R1-R6); `lib.rs`: one `mod` line, one `.plugin(tauri_plugin_dialog::init())`, handler names appended after the last.
4. Pinned tests, only: `as_client_has_six_commands` and `as_handler_list_is_closed` `APP_COMMANDS` +4; `as_web_view_rules` `SCRIPTS` + `setup.js`. Traps: `setup.js` never writes `disabled` (`as_short_code_is_inert.rs:138-151` [at 71a85fc]; use `hidden`), no lookup but `$` and the two `querySelectorAll`; no quoted `end`, `status`, `gate`, `wait` in `src/` (steps 1, 4); no `std::process`, `create_dir`, `remove_` in `setup/` (step 7: `rename` is allowed).
5. The five APP-FIX word Notes (README, `views.rs` doc lines only, BACKLOG append).

## 3. Files
**Owned:** new `src-tauri/src/setup/**`, `ui/setup.js`, `src-tauri/tests/wz_*.rs`; appends to `commands.rs`, `lib.rs`; `tray.rs` (R5 item and arm); `index.html` (sections 1, 3, 4, 5, `#end-confirm` text, one script line); `views.rs` (two doc lines); `apps/desktop/Cargo.toml`, `src-tauri/Cargo.toml`, `apps/desktop/Cargo.lock`, `THIRD-PARTY-NOTICES.md`, `README.md`, `BACKLOG.md` (append); the three `as_*` of Item 4.
**Forbidden:** everything else, above all `src/service/**`, `src/launch/**`, `src/plugin/**`, `settings.rs`, `client.rs`, `ui/app.js`, `ui/claude.js`, `tauri.conf.json`, `capabilities/**`, `bundle/**`, `scripts/**`, `as_short_code_is_inert.rs`, `crates/**`, `docs/**`.
**Scope check** (run read-only by the drafter at main with controls [RAN]):
```
git -C '<worktree>' diff --name-only 71a85fcd20933f31bb8830557518423290e6cbf9...HEAD | /usr/bin/grep -v -E '^(apps/desktop/src-tauri/src/setup/|apps/desktop/ui/setup\.js$|apps/desktop/src-tauri/tests/wz_|apps/desktop/src-tauri/src/(commands|lib|tray|views)\.rs$|apps/desktop/ui/index\.html$|apps/desktop/src-tauri/Cargo\.toml$|apps/desktop/Cargo\.(toml|lock)$|apps/desktop/THIRD-PARTY-NOTICES\.md$|apps/desktop/README\.md$|apps/desktop/src-tauri/tests/as_(client_has_six_commands|handler_list_is_closed|web_view_rules)\.rs$|BACKLOG\.md$)'
```
must print nothing. Drafter's runs of exactly this pattern (piped to `wc -l`): `71a85fc...71a85fc` → 0 lines; controls `6358137...8f2ead0` (SERVICES) → 31, `6358137...2358d33` (LAUNCH) → 24. Forbidden-set form, `git diff --name-only 71a85fcd20933f31bb8830557518423290e6cbf9...HEAD -- ':(glob)crates/**' ':(glob)docs/**' ':(glob)apps/desktop/src-tauri/src/service/**' ':(glob)apps/desktop/src-tauri/src/launch/**' ':(glob)apps/desktop/src-tauri/src/plugin/**' apps/desktop/src-tauri/src/settings.rs apps/desktop/src-tauri/src/client.rs apps/desktop/src-tauri/tauri.conf.json ':(glob)apps/desktop/src-tauri/bundle/**' ':(glob)apps/desktop/scripts/**' ':(glob)apps/desktop/src-tauri/capabilities/**' apps/desktop/ui/app.js apps/desktop/ui/claude.js apps/desktop/src-tauri/tests/as_short_code_is_inert.rs`: `71a85fc...71a85fc` 0; controls `6358137...8f2ead0` 13, `6358137...2358d33` 10 [RAN].

## 4. Rules (standing)
- **STOP rule.** Anything unsettled: question in STATUS, last line `STOP Q<n>`; meanwhile continue what does not depend on it, and say which. Bounds: Q1 once (base); Q2 once per test that cannot go red (at most 6); Q3 once (licence); Q4 once per red control that will not fire after one fix (at most 6); Q5 once (data card); Q-DISK per floor met. Met again after an answer: `STOP Q<n> AGAIN`.
- **Where.** B = `/private/tmp/wz-<6 hex>/` (22 bytes): targets, copies, scratch. Test home `B/it/wz/h<n>` = 31 bytes; longest socket path 31 + 57 (`/Library/Application Support/CoAgent/data/ipc/daemon.sock`) = 88 (bound 103); the SocketTooLong row uses a home of 47 bytes. Floors: 8 GiB `/private/tmp`, 2 GiB `/Volumes/Laptop-DEV` (86 GiB free, 96% used [RAN `df`]). `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` before each build (exists [RAN]); one heavy run at a time.
- **Builds (rule c).** Each changed copy (red-first stub, mutant, final run) a `git archive` into its own folder with its own empty `CARGO_TARGET_DIR`; its log shows `Compiling coagent-app` from that copy. Suite: the README "Build and test" block (`README.md:81-100` [at 71a85fc]; UNRUN by the drafter), `COAGENT_TEST_SCRATCH` at most 32 bytes (`:85`).
- **Never `cd`. No window, no dialog shown, no Claude Code, no model run, no network.** Nothing written under the real home, `~/Library/LaunchAgents`, the Trash, Claude Code folders: the dialog and Trash calls take stand-ins in tests. No removal outside B. Push only `wizard`.
- **Names.** No person, account, machine, home path or card id in committed files or commit messages; byte scan before READY with a planted control.

## 5. Final (before READY FOR QA WIZARD)
Scope check and forbidden set with controls; the whole app suite green, every `as_*`, `pr_*`, `sv_*`, `ln_*`, `pk_*` with its own red controls; four licence runs; every R2 and R3 row named by a test; UNVERIFIED list (any dialog shown; the real picker; the real Trash; the PC; screen 5 branch B live); MERGE-IN NOTE (`lib.rs` lines, handler tail, `SCRIPTS`); `git ls-remote origin wizard main` quoted; last lines: head SHA, then `READY FOR QA WIZARD`.

## 6. ACTS for the check or the owner (never the seat)
The owner reads screens 1-5 at the click-through (or the Mac-only look). The check may open the app once, the owner told first: "The check will open CoAgent's window once to look at screens 1 to 5; it will pick a test folder and write nothing in your own folders." Hidden-window polling (`gate_APP_SHELL_verdict.md:237`) is watched then.

## FOR FRIDAY TO RULE
1. **Early part on 71a85fc (Item 1 and `setup/addon.rs`)** before SERVICES lands; drafter: no, wait for both (one base, one rebase fewer); alternative: yes, as PRECONDITIONS says.
2. **Replace on click, not automatic (R2)**; alternative: automatic move-aside at start (the plan's "replace-on-update" [PLAN 25]).
3. **The plan's file list lacks `apps/desktop/Cargo.toml`**, where the pins live; drafter: add it to WIZARD's owned files.
4. **Exclude by a second pick (R3)**; alternative: a typed relative name.
5. **`views.rs` doc lines and `tray.rs` added to WIZARD's files** (the plan lists neither); alternative: leave APP-FIX `:244`, `:248` and the Uninstall item to another lane.
6. **L-1 and L-3 need `src/plugin/**`, forbidden by the plan**: drafter: a narrow exemption to WIZARD (`number()` refuses a leading zero, one row in `pr_launch_args.rs`; L-3's doc lines); alternative: LAUNCH's merge round, or a later plugin lane.
7. **LAUNCH's `launch/words.rs` and SERVICES' `service/state.rs` texts** ("so lane WIZARD can reword them", `words.rs:1-3` [at 2358d33]; STATUS_SERVICES `:439`): drafter: not edited, proposed rewordings listed in STATUS; alternative: string-literal-only edits allowed.
8. **The notices screen** (STATUS_APP_SHELL `:150`): drafter: the file gets the lines, no screen this lane.
9. **SERVICES' "session left open" sentence** (STATUS_SERVICES `:435`): drafter: LINK-UI's (screen 6 is the session screen).
10. Owner's: the four open cards above.

## NOT READ / UNRUN (by the drafter)
UNRUN: every build and test; `worktree add`; the README block; `tauri-plugin-dialog`'s licences and whether a Rust-only call needs no permission [DR]; the dialog crate's version. NOT READ: `gate_SERVICES_R3_verdict.md` (what R4 may move); SERVICES' `BETWEEN` constant; `tray.rs` at 8f2ead0; `app.js` past the lines cited; `deny.toml`.

## RULED BY THE COORDINATOR
Ruled by Friday, 2026-12-07, after reading this brief whole. Where a line above differs from this section, THIS SECTION WINS. The words above are the drafter's; Friday verified only what this section says she read.

**A. YOU START TODAY, ON THE EARLY PART ONLY.** Your base today is main `71a85fcd20933f31bb8830557518423290e6cbf9` (read by Friday with `git ls-remote origin main` on 2026-12-07). SERVICES and LAUNCH have NOT landed. So wherever the brief writes the base, it is this SHA for now, and Item 0's ancestor check of SERVICES and LAUNCH is NOT made in the early part (make the other Item 0 checks). Friday's reason against the drafter's "wait": the floor has room today, and by `git diff --name-only 6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d...<head>` neither `services` (38 names at `8f2ead0`) nor `launch` (30 names at `2358d33`) shows a name holding cargo, notices, setup or deny, so the early part touches no file they change. `pair-code` was NOT checked by Friday: your first act after the worktree is the same diff for `pair-code` (`c5aba93db422445af036387e7ad9a30c516a6482`) against the early part's files; a shared file is `STOP Q1`.
THE EARLY PART, a closed list: (1) Item 1 whole (the dialog crate pinned, the four licence runs, the notices lines); (2) `src/setup/mod.rs` holding only what `addon.rs` needs, and `src/setup/addon.rs` with every `wz_addon` row of table R2, tests first; (3) `src/setup/words.rs` with the screen sentences as constants and `wz_words`, for the sentences that cite only code present at this base; a sentence that needs SERVICES' or LAUNCH's code is listed in STATUS as waiting, not written from their branches. NOT in the early part: `commands.rs`, `lib.rs` beyond the one `mod` line the new module needs to compile (if even that line cannot be added without a pinned test going red, `STOP Q2`), `index.html`, `tray.rs`, `views.rs`, `ui/setup.js`, the `as_*` tests, R3, R4, R5, the README and BACKLOG notes. When the early part is green and pushed, your last line is exactly `READY FOR PART 2 WIZARD` with the head SHA on the line above, and you wait: an addendum from Friday will give the new base once SERVICES and LAUNCH have landed (you then merge main into `wizard` and re-read every cited line). Your wake is a pane line from Friday naming that addendum.

**B. THE OWNER HAS RULED THREE OF THE FOUR CARDS the brief calls unruled (live board, 2026-12-07; option text read by Friday with `decision_queue.sh show`).**
- `general-c2c-installer-app-identifier-1206` = a, "Use your coagent.live domain": "The identifier is live.coagent.desktop. It is a domain you own, which is what Apple and Microsoft expect when the app is signed later." For you nothing changes yet: R4 still builds both branches in part 2, and you still never touch the constant.
- `general-c2c-installer-uninstall-data-1206` = a, "Ask, with keep selected": "Uninstall asks whether to keep the data; keep is already selected, so one more click keeps everything." So the brief's "STOP Q5" case has happened. R5 (the tray's Uninstall item and its confirm) is NOT built until the part 2 addendum says which lane owns the delete branch; do not stop for it now, it is not in the early part.
- `general-c2c-installer-mac-daemon-between-sessions-1206` = a, "Runs whenever the app is open". Write both screen 1 sentences as constants, as the brief says; which one shows is decided in part 2 from the code at that base.
- `general-c2c-installer-mac-only-first-look-1206` = a, "Yes, an early Mac look": the owner will see these screens early, on the Mac alone. Nothing in your code.

**C. FOR FRIDAY TO RULE, point by point.**
1. Early part: YES (section A).
2. Replace on the owner's click, as table R2 has it: build that. It is the OWNER's point (something of his on his machine) and goes to him as a card; write the move-aside so that "the owner asked" is an argument, so the other answer is a small change. This line RESTS ON AN UNRULED CARD.
3. `apps/desktop/Cargo.toml` is yours: yes.
4. Exclude by a second pick: yes (part 2).
5. `views.rs` doc lines are yours in PART 2: yes. `tray.rs` waits with R5 (section B).
6. L-1 and L-3: NOT yours. `src/plugin/**` stays forbidden to this lane, whole. Friday gives both to another lane's round; change nothing for them.
7. LAUNCH's and SERVICES' texts: not edited; your proposed rewordings listed in STATUS (part 2).
8. The notices: the file gets the lines, no screen.
9. SERVICES' "session left open" sentence: LINK-UI's.

**D. Reading rules.** Your pane may compact: re-read this brief and your STATUS whole after any compaction and say so. STATUS is updated at least every 20 minutes while you work. A second reader is going over this brief as you start; its findings reach you as an addendum marked unverified by Friday: where one contradicts the code, follow the code and say so.
