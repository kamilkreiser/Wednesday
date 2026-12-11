SECOND READER'S FINDINGS on `2026-12-11_coagent_APP-NOTES_brief_DRAFT.md` (44815 bytes), 2026-12-11, for the coordinator (Friday). Not the drafter. Base read: `git -C REPO ls-remote origin main` printed `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (same as the commission). Every `path:line` below is at that SHA unless `wizard` (`00e5f6302abd7ba697e7ce9a24ba608500061cb7`, read with `git show`/`git grep`) is named. Read verbs only; nothing built or run.

## Findings, in order of weight

**F1. S1's test row cannot go red as written, and the draft's recommended shape has two faults. Would have caused a STOP Q2 at best, a NO GO if the row shipped green-on-both.**
- What really happens at the base when End's restart meets an adoptable-but-not-held program: `stop_ours` returns `Ok(())` without a probe when the owner is not `Ours` (`service/mod.rs:1039-1043`), then `start_daemon` runs (`:1466`). `start_daemon` calls `daemon::spawn`, which FIRST renames the running program's `coagentd.log` to `coagentd.log.1` (`service/daemon.rs:309-315`). The new child takes the daemon's single-instance lock first (`crates/coagent-daemon/src/engine.rs:424`), loses it, and exits. Meanwhile `start_daemon`'s first probe already meets the answering program (`service/mod.rs:819-821`), whose pid is not the child's, so it goes through `found` and is adopted (`:859-866`). So no second program stays running. The harm is a needless spawn, a rotated log, and the relay flags dropped (the restart passes `None` when the owner is not `Ours`, `:1461-1464`).
- Therefore the draft's row (a), "afterwards exactly one daemon answers and it is not a second start over the stranger", already holds at the base; its red control ("the old arm restored turns (a) red") will not fire. The row must assert what the base gets wrong: no spawn, seen as `coagentd.log` NOT rotated (inode and first bytes unchanged) and the answering pid unchanged.
- The draft's first shape (pass a non-held program through `found` at the top of End) calls `adopt`, which STOPS an adoptable program when no session or invitation is live and the Mac waits between sessions (`:645-648`); End would then send its `end` to nothing. Its second shape ("start only when `Ours` held before `stop_ours`") leaves NO program in a case that starts one today: owner `None`, nothing answering, `Between::Running`.
- Reachability: `restart_at_end` is set only by `reload` (`:1505-1506`), and no product code calls `reload` at the base (`git grep` finds its only caller at `commands.rs:248` on `wizard`). The fix guards a path that opens when WIZARD lands. The module doc's sentence "End's restart … gets one started over it" (`service/mod.rs:15-18`) must be kept true by the fix.
- REPLACE 8 and 9 give a shape that starts only over nothing, and rows that go red at the base.

**F2. WIZARD's pinned tests read this lane's files; editing those lines turns `wizard`'s tests red at the merge. Would have caused a NO GO at the end-of-lane merge.** On `wizard`: `tests/wz_words.rs:338-339` asserts `service/mod.rs` contains "nothing there → start (Mac: only with valid settings and" (that is `service/mod.rs:8` at the base); `:347-348` asserts "/// End session (`cmd_end`): seal, `end`, relay (Mac); `end` (PC)." (`service/mod.rs:1397`); `:365-368` asserts `launch::words::NO_WORK_FOLDER_TEXT` holds "(screen 3)" and `ADDON_ABSENT_TEXT` holds "the Install step (screen 4)". None of these runs at this lane's head (no `wz_` file on main), so the seat's suite stays green while the merge breaks. S2 edits `service/mod.rs:11`, next to the pinned `:8`; W1, L8 and S1 work in the same places. REPLACE 17 and 24 make these four texts byte-equal at the head.

**F3. U1, the delete arm, could move a folder that is not CoAgent's, and it is under-specified on four other points (heavy item 1).**
- `<CoAgent>` is the PARENT of the data folder (`service/daemon.rs:41-58`), and the data folder comes from `plugin::paths_with`, which `COAGENT_APP_DATA_DIR` overrides (README `:38`, "tests"). With an override, "move `<CoAgent>` whole" moves whatever folder holds that data folder. ToTrash must be refused unless `<CoAgent>` is exactly `<home>/Library/Application Support/CoAgent` (the real Mac layout, which the throwaway homes reproduce: `tests/sv_support/mod.rs:51-53`).
- The primitive is right: one `fs::rename` into `<home>/.Trash` with the module's `trash()` and `free_name()`, at `uninstall.rs:87-120` (the draft cites `:84-120`; `:84-85` is the end of `bundle_of`). `rename` never follows the last name, so a `<CoAgent>` swapped for a link moves only the link, and a link inside moves as a link with its target untouched. But `record::folders_ok(<CoAgent>, 0)` ran once, at `uninstall.rs:135`, before the add-on and app moves. It must run again just before the data move.
- A taken Trash name: `free_name` looks then renames (`:106-120`). Between the two another program can create the name, and on POSIX `rename` over an existing EMPTY folder replaces it. The `x` fallback after 1000 names (`:119`) is not looked at. These are what remains (write them in the doc), not a reason for a new dependency.
- Daemon and relay gone: `stop_for_uninstall` stops the held program and the held relay and sets `done` (`service/mod.rs:1730-1760`). It does not look for a relay the app does not hold (one left by a killed app is reaped only at app start, `:499-500`). The data move must re-probe (`NotRunning` or `NoDataDir`), check `relay_pid()` is `None` (`:465`), and check the relay record the seat finds in `relay.rs`.
- Half-way: the data goes LAST (after the app has moved, `:148-158`). A data failure therefore leaves the app already in the Trash, so the owner finishes by hand, and the words must say so. Fixed `Display` words cannot carry a path (`:32-51`). With the layout condition above, fixed words naming "Library/Application Support/CoAgent in your home folder" are true.
- "Keep = today's behaviour exactly" (U1) contradicts R2 (a) (U2 moves `launch/` in BOTH arms). `Done.kept: PathBuf` (`:61`) cannot describe ToTrash. The new shape belongs in the MERGE-IN NOTE.
- The draft's row "`OtherDisk` for the data folder" needs a second disk. No throwaway home gives EXDEV without mounting something, which is forbidden. It is UNTESTED.
- Who can pass the delete argument: only tests. `uninstall::run` has no product caller at the base or on `wizard` (`git grep 'uninstall::'`: `sv_uninstall.rs:57,74,87,135`, `sv_one_stop_request.rs:204`, and `uninstall.rs:127` itself). The arm is dead code in the product until WIZARD R5. Keep is safe "by default" only if the enum has no `Default` that is ToTrash; the brief should forbid a `Default` derive so every caller names its choice.
- REPLACE 2, 11. U2's own line ("as R2 rules") needs no block: the foot rules R2 (a).

**F4. R6, the refusal rule: the draft leaves the comparison method open and the system list ambiguous; a literal reading breaks every `sv_` test or is bypassed by letter case (heavy item 3).**
- Bypasses: `settings::check` already refuses a relative path, an empty, `.` or `..` name, and a trailing separator (`settings.rs:27-29`, the rules applied by `check_workspace` from `:122`). A trailing slash, a relative path and a `..` therefore never reach the rule. What still defeats a TEXT compare: a different letter case on a case-insensitive disk (`/users/<name>` is the home folder); a link in a FOLDER part of the path (only the last part is looked at without following, `service/mod.rs:729-731`, `launch/mod.rs:342-344`); and Unicode normalisation. The rule must compare identity (device and inode) along the real path (`fs::canonicalize`), not text.
- System roots: the draft lists `/private`. The tests' work folders live under `/private/tmp` (`sv_support/mod.rs:96-100`: `ws = run.join("ws")`, `run` under `COAGENT_TEST_SCRATCH`, default `/private/tmp/sv/`). A seat that reads "system roots" as "and anything inside" turns every `sv_` row red. The list must say THEMSELVES ONLY. `/Users` and `/Volumes` should join it: `/Volumes` holds every drive, and `/Users` is above every home.
- Missing classes: a folder ABOVE `<CoAgent>` (for example `~/Library`, which holds `~/Library/LaunchAgents`) and a folder above the Claude settings folder. "Home and above" covers these only in the default layout.
- "`CLAUDE_CONFIG_DIR` or `~/.claude`" must be BOTH. The launch file removes `CLAUDE_CONFIG_DIR` from the window (`plan.rs:213`), so a window always uses `~/.claude`. The app already has a case-folding Claude-folder rule, `plugin::checks::forbidden` (`plugin/checks.rs:252-286`, `pub`, read-only for this lane). It refuses `~/.claude`, `~/.claude.json`, `CLAUDE_CONFIG_DIR` and any path holding a `.claude` name. Reuse it for the "inside" half. Sub-folders of the Claude settings folder: refuse them (they hold Claude Code's own settings, plugins and hooks).
- Placement: the draft puts the rule at `service/mod.rs:728-735`, which is inside `mac_args_now`. `adoptable` also calls `mac_args_now` (`:591`). Placed there, a CoAgent program already running over a refused folder becomes "not ours", which the app then never stops: End is refused (`:1408-1411`) and so is uninstall (`Foreign`, `:1740`). For the coordinator to rule (C1).
- Changed before use: a folder swapped between the check and the daemon's start, or between LAUNCH's check and Terminal's `cd`, is not caught. L-m3 (the `cd -P` compare) is held with L10 (R11). Write this as what remains.
- Lockout: no product code writes `settings.json` at the base. `settings_file::write` has callers only on `wizard` (`setup/folders.rs:112`). So no owner is locked out by a save made from main. After WIZARD lands, its screen 3 is the way out, and the refusal words must say so. The tray line is one fixed string (`state.rs:77`), so its widened text names the classes and ends with screen 3.
- REPLACE 14.

**F5. R13's fact IS available at the base, so R13 (a) is buildable without a STOP (heavy item 4).** `daemon::mac_args` emits `--workspace` and the folder as two separate items (`service/daemon.rs:150-151`). `start_daemon` records `args: daemon::texts(&args)` in `<CoAgent>/service/daemon.json` (`service/mod.rs:879-889`). `record::read`, `DaemonRecord` and its `args` are `pub` (`record.rs:29-35`, `:65`). An adopted program always ran exactly the current settings' arguments when it was adopted (`adoptable`, `:579-613`). LAUNCH can therefore read the record from `launch/` code with no `commands.rs` line. Two gaps in the draft: the excluded sub-folder changes the gate the same way (`daemon.rs:152-155`), and a missing record while the program answers (a failed record write is only logged, `:887-889`) needs a ruled answer (C3). PC: no work folder in `pc_args` (`daemon.rs:178`), so the PC is unchanged. Reachable in the product only after WIZARD's save lands (same `reload` fact as F1). REPLACE 15.

**F6. The standing rules miss the LAUNCH lane's rule h, which this lane needs (it edits `launch/**` and its stand-in tests).** `B/2026-12-06_coagent_LAUNCH_brief.md:205`: no `claude` started, not even `--version`; no `open`, Terminal or `osascript`; every test takes a scratch `HOME` through the env closure; none sets a process-wide variable. Production entry points read the process environment and `/usr/bin/open`: `Ctx::production()` (`launch/mod.rs:203-214`), `check`/`start` (`:499-518`). A new test must never call them. The bounds omit the model's Q4 (a red control that will not fire, at most 6) and the "at most 6" on Q2 (`WIZARD_brief.md:87`). REPLACE 18, 19.

**F7. L1's extra sentence names only one of the two ways the launch file stops before Claude Code.** Besides the `ANTHROPIC_` refusal (`plan.rs:213`), the file runs `cd -- '<ws>' || exit 1` (`plan.rs:258-260`), and a folder removed between the check and Terminal prints the shell's own message, not "CoAgent did not start Claude Code". REPLACE 12.

**F8. R9 (granted) is true at the code and needs its scope lines.** `windows/hooks.nsh:168` and `tests/pk_nsis_hooks.rs:63` hold the same box text. They are the only two copies in the repository: `git grep -F 'or something inside it, points to another place'` gives exactly these two lines; control `git grep -c 'Keep your CoAgent data'` gives one in each file. `pk_nsis_hooks.rs:581` asserts KL appears once in `hooks.nsh`, and `:226` refuses non-ASCII in `hooks.nsh`. The draft's scope regex and FORBIDDEN list exclude both files, so the granted change would fail its own scope check. The card's option text itself was NOT re-read by me (NOT ESTABLISHED). REPLACE 3, 4, 5, 7.

**F9. R11 (held) is not yet in the body.** L10, section 4.5, F1's UNVERIFIED list and section 7 still describe building or launching L10. REPLACE 13, 16, 20, 22.

**F10. Smaller, each checked:**
- L4: the drafter reports 3 lines for `git grep -c '!"|\?"'` on `ln_check_states.rs`. I find none. `grep -F` with the patterns `!"` and `?"` gives 0 lines, against a control of 3 lines for `program_part` in the same file. So no `!`/`?` row exists, and L4 is a real gap.
- S9: `README.md:118` "the two integration tests say so" is also false at the base: many `sv_`, `ln_` and `as_` tests need `COAGENT_TEST_BIN_DIR`. REPLACE 21.
- S7: `pk_identifier_one_place.rs:59-63` ALLOWS `README.md` to hold the identifier. The draft's "never write `live.coagent.desktop` into any file under `apps/desktop/`" is stricter than the pin. That is harmless; no change proposed.
- N-9: a scan for `launch::start(` misses a caller that imports the name (`use crate::launch::start;` then `start(`). The seat's scan should also refuse a `use` of `launch::start`/`start_with` outside `commands.rs`. Not given a block (the seat can see it).
- S5 (c) and N-11 must read UNTESTED now that R4 is out (REPLACE 6, 10); `tray.rs`, `commands.rs` and `lib.rs` become FORBIDDEN outright.
- Lines I re-read and found as cited: `service/mod.rs:11`, `:623-625`, `:671-680`, `:874-877`, `:1407-1419`, `:1459-1466`, `:1505-1506`, `:1740-1748`; `state.rs:19`, `:74`, `:77`; `uninstall.rs:1-4`, `:123`, `:135-158`; `launch/mod.rs:152-157`, `:179-186`, `:345-353`, `:361-370`, `:398-399`, `:734-738`; `plan.rs:32-36`, `:209-213`, `:258-260`; `lib.rs:27-40` (12 handler names); `README.md:11-14`, `:73`, `:90-92`, `:103-116`, `:122-126`; `login.rs:2-4`, `:20`, `:143` (no `launchctl`: `login.rs:4`); `sv_login_item.rs:16`, `:24`; `sv_uninstall.rs:23`; `ln_mac_script.rs:255-314`; `ln_mac_start_standin.rs:6`, `:40-49`. The WIZARD README diff is at `:44-45`, `:59-61` and a paragraph after `:116`, as the draft's F2 says.

## For the coordinator to rule
- **C1 (W1 placement).** (a) The rule runs in `start_daemon` and Start session's 8a only, not in `adoptable`. A program already running over a refused folder is then adopted as today and runs until next stopped; the next start refuses. (b) The rule sits in `mac_args_now` (one place), which makes such a program "not ours" and leaves it running unstoppable by the app. (c) It is adopted, then stopped at once (new behaviour, live-session cases to design). **Recommend (a)**; at the base no product code can save such a folder.
- **C2 (system folders).** (a) The roots themselves only, plus `/Users` and `/Volumes`. (b) Also refuse anything inside `/System`, `/usr`, `/bin`, `/sbin`. **Recommend (a)**: (b) adds nothing the gate does not already give, and any wider "inside" rule risks the test folders under `/private/tmp`.
- **C3 (R13, no record while the program answers).** (a) Blocked, fail closed, with its own line. (b) Allowed. **Recommend (a).**
- **C4 (S1 row a).** If the seat cannot make an adoptable-but-not-held program answer at End without a new seam, it may stop Q2 for (a) and build rows (b) and (c) only. **Recommend accepting that** (the path opens only when WIZARD lands).
- The widened tray line (`state.rs:77`) and the R13 lines are words the owner reads. The draft treats them as the lane's plain default, and I agree: they state facts and ask no choice.

## Replace blocks

### REPLACE 1 (the header must say the draft is ruled and point the seat at the foot first)
<<<OLD
DRAFT, 2026-12-11, by an in-session drafter for the coordinator (Friday). NOT RULED. The coordinator rules section 8 and writes a RULED BY THE COORDINATOR section at the foot before this goes to a seat. Where the foot and the body differ, the foot wins.
OLD>>>
<<<NEW
RULED by the coordinator (Friday), 2026-12-11; drafted the same day by an in-session drafter, a second reader's corrections applied. READ THE LAST TWO SECTIONS, RULED BY THE COORDINATOR and PARALLEL SEATS, FIRST: they bind you. Where the foot and the body differ, the foot wins.
NEW>>>

### REPLACE 2 (R1 ruled in; U2 in both arms; the delete arm has no product caller this round)
<<<OLD
- The Mac uninstall can move CoAgent's data folder to the Trash when the caller asks, and keeps it byte for byte when the caller does not (U1, if the coordinator rules it into this lane: section 8, R1). The tray question that asks the owner stays WIZARD's.
OLD>>>
<<<NEW
- The Mac uninstall can move CoAgent's folder to the Trash when the caller passes the delete choice. When the caller passes Keep, it keeps the data, settings, records and relay identity byte for byte (U1, ruled in: R1). In both arms `<CoAgent>/launch` goes to the Trash (U2, R2). No product code calls `uninstall::run` at the base: `git grep` finds only `sv_uninstall.rs` and `sv_one_stop_request.rs:204`. So after this lane only tests reach the delete arm. It stays dead code in the product until WIZARD R5 calls it: the tray item and the owner's question, with keep pre-selected. The tray question stays WIZARD's.
NEW>>>

### REPLACE 3 (R9 granted for two lines only; R11 holds every launch-file byte)
<<<OLD
the Windows uninstaller's words (`windows/hooks.nsh`, see R9); switching the login item on; any build of a bundle or installer.
OLD>>>
<<<NEW
any line of `windows/hooks.nsh` or `tests/pk_nsis_hooks.rs` but the two R9 grants (the owner's ruled box words, nothing else); switching the login item on; any build of a bundle or installer; any byte of the Mac launch file (`launch/plan.rs` `mac_script` and `MAC_REMOVE`: L10 is HELD whole, R11).
NEW>>>

### REPLACE 4 (R9: the two granted lines join OWNED, with the constraints the pinned test enforces)
<<<OLD
- `BACKLOG.md`: APPEND ONLY; at a merge both sides are kept. `docs/M0-OUTCOMES.md`: append only, if at all.
OLD>>>
<<<NEW
- R9 (granted): exactly two lines outside the modules. (1) `apps/desktop/src-tauri/windows/hooks.nsh:168`: the text inside the quotes of its `MessageBox MB_OK|MB_ICONINFORMATION "…" /SD IDOK`. (2) `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs:63`: the `KL` constant's text. Each becomes the owner's ruled words of R9 option (a), the two byte-equal to each other and plain ASCII (`pk_nsis_hooks.rs:226` refuses anything else in `hooks.nsh`; `:581` wants KL once there). Nothing else in either file changes, not even the dated comments at `pk_nsis_hooks.rs:20` and `:61-62`.
- `BACKLOG.md`: APPEND ONLY; at a merge both sides are kept. `docs/M0-OUTCOMES.md`: append only, if at all.
NEW>>>

### REPLACE 5 (FORBIDDEN must carve out the two R9 lines and nothing more)
<<<OLD
`src-tauri/windows/**` (unless R9 rules otherwise)
OLD>>>
<<<NEW
`src-tauri/windows/**` (except the one line `windows/hooks.nsh:168`, R9; and every `tests/pk_*` except the one line `tests/pk_nsis_hooks.rs:63`, R9)
NEW>>>

### REPLACE 6 (R4 out and R7 (a): the three shared files are forbidden outright; S5 c is UNTESTED)
<<<OLD
**`tray.rs`, `commands.rs`, `lib.rs`:** the drafter's design needs **no line** of any of them by default. Two options in section 8 would need lines, named exactly there: R4 (`tray.rs:193-197`, the tray's Start session match) and R7 option b (`commands.rs:196-204`). If the coordinator rules neither in, these three files are FORBIDDEN.
OLD>>>
<<<NEW
**`tray.rs`, `commands.rs`, `lib.rs`: FORBIDDEN** (R4 is out of this round; R7 is (a)). A new module under `service/` gets its `pub mod` line in `service/mod.rs` (OWNED), never in `lib.rs`. S5 (c) and L11 N-11 are listed UNTESTED, with the reason that `tray.rs` is forbidden.
NEW>>>

### REPLACE 7 (the scope check must admit the two R9 files and prove only their two lines changed)
<<<OLD
git -C '<wt>' diff --name-only d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c...HEAD | /usr/bin/grep -v -E '^(apps/desktop/src-tauri/src/(service|launch)/|apps/desktop/ui/claude\.js$|apps/desktop/README\.md$|apps/desktop/src-tauri/tests/(sv|ln)_|BACKLOG\.md$|docs/M0-OUTCOMES\.md$)'
OLD>>>
<<<NEW
git -C '<wt>' diff --name-only d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c...HEAD | /usr/bin/grep -v -E '^(apps/desktop/src-tauri/src/(service|launch)/|apps/desktop/ui/claude\.js$|apps/desktop/README\.md$|apps/desktop/src-tauri/tests/(sv|ln)_|apps/desktop/src-tauri/windows/hooks\.nsh$|apps/desktop/src-tauri/tests/pk_nsis_hooks\.rs$|BACKLOG\.md$|docs/M0-OUTCOMES\.md$)'
# R9 line check: the next command must print exactly 4 lines (hooks.nsh line 168 old and new; pk_nsis_hooks.rs line 63 old and new); quote them.
git -C '<wt>' diff -U0 d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c...HEAD -- apps/desktop/src-tauri/windows/hooks.nsh apps/desktop/src-tauri/tests/pk_nsis_hooks.rs | /usr/bin/grep -E '^[-+][^-+]'
NEW>>>

### REPLACE 8 (S1: the base's real consequence and its reachability, read at the code)
<<<OLD
So if the answering daemon was adoptable but not held, nothing is stopped and a second daemon is started while it still answers [DR].
OLD>>>
<<<NEW
So if the answering daemon was adoptable but not held, nothing is stopped and `start_daemon` spawns a second `coagentd` while it still answers. What follows at the base (read by the second reader):
- `daemon::spawn` first renames the running program's `coagentd.log` to `coagentd.log.1` (`service/daemon.rs:309-315`).
- The child takes the daemon's single-instance lock first (`crates/coagent-daemon/src/engine.rs:424`), loses it, and exits.
- `start_daemon`'s first probe already meets the answering program, whose pid is not the child's, so it is adopted through `found` (`service/mod.rs:819-821`, `:859-866`).

So no second program stays running. The harm is a needless spawn, a rotated log, and the relay flags dropped (the restart passes `None` when the owner is not `Ours`, `:1461-1464`). Reachability: `restart_at_end` is set only by `reload`, and no product code calls `reload` at the base (its only caller is `commands.rs:248` on `wizard`). A program that is adoptable but not held at End also needs the owner to have left `Ours` while the recorded program answers.
NEW>>>

### REPLACE 9 (S1: a shape that starts only over nothing, and rows that go red at the base)
<<<OLD
Do: make End's restart start nothing unless the daemon it just stopped is the one it holds and is gone. Recommended shape (the seat may choose another and says why): on End's `Probe::Up(s)` arm, when `!Service::held(st, &s)`, pass it through `found` (which adopts an adoptable one, `:671-680`) before the filing, so the later `stop_ours` probes and stops it; and in the restart arm start only when `matches!(st.owner, Owner::Ours(_))` held before `stop_ours`. Rows (sv_): (a) an adoptable stranger answering at End with `restart_at_end` set: afterwards exactly one daemon answers and it is not a second start over the stranger; (b) a held daemon: today's restart unchanged; red control: the old arm restored in a copy turns (a) red. A row needs a way to set `restart_at_end` from a test: the seat finds it at the base (a `reload` during a live session); if none exists without a new seam, `STOP Q2`.
OLD>>>
<<<NEW
Do: End's restart starts a program only over nothing. This shape binds unless the seat writes a reason in STATUS. In the restart arm (`:1459-1471`):
- When the owner is `Ours` before the stop: today's `stop_ours`, then `start_daemon`.
- When it is not `Ours`: probe once.
  - A program answers: it goes through `found` (adopted if adoptable, else the not-ours line), and NOTHING is started.
  - Nothing answers (`NotRunning`): `start_daemon`, as today.
  - No usable answer: nothing is started, and the line is `NoAnswer`.

Do NOT adopt at the top of End: `adopt` stops an adoptable program when no session or invitation is live and the Mac waits between sessions (`:645-648`), which would stop it before End's own `end` is sent. Keep the module doc's sentence on End's restart (`service/mod.rs:15-18`) true.

Rows (sv_):
- (a) A CoAgent program that is adoptable but not held answers at End with `restart_at_end` set. Assert that NO `coagentd` is spawned: `coagentd.log` is not rotated (its inode and first bytes are unchanged; use the existing log helpers), the answering pid is unchanged, and the program is adopted. "Exactly one daemon answers" alone is NOT a valid assertion: it already holds at the base. The base's arm, restored in a copy, turns (a) red (the spawn rotates the log): that is its red control.
- (b) A held program: today's restart is unchanged (the log rotated once, a new pid).
- (c) The owner is not `Ours`, nothing answers, `Between::Running`: a program is started, as today.

Setting things up: `restart_at_end` is set from a test by the `pub` `reload()` during a live session (`:1486`, `:1505-1506`). To make the answering program adoptable but not held, the test moves the owner off `Ours` while that program answers. For example: the held program goes and is not restarted; a stranger is first found not adoptable (`not_ours`); then the test rewrites its record so it becomes adoptable. End's filing must succeed for the restart arm to run: with only an invitation waiting, no seal is sent and `end` is (`service/session.rs:87-127`, LINK-UI's draft says; re-read it). If (a) cannot be reached without a new seam: `STOP Q2` for (a), and build (b) and (c) either way.
NEW>>>

### REPLACE 10 (R4 out: the tray guard row is UNTESTED)
<<<OLD
(c) the tray guard (`tray.rs:193-197`): only if R4 rules it in; otherwise listed UNTESTED with the reason;
OLD>>>
<<<NEW
(c) the tray guard (`tray.rs:193-197`): R4 is out of this round, so it is listed UNTESTED (`tray.rs` is FORBIDDEN);
NEW>>>

### REPLACE 11 (U1: ruled in, with the layout guard, the re-checks, the order and the rows the code needs)
<<<OLD
Do: one more argument (an enum `Data::Keep` | `Data::ToTrash`, not a bare bool), Keep = today's behaviour exactly. ToTrash: after the add-on and the app (data LAST), the whole `<CoAgent>` folder is MOVED into the Trash with the module's own `trash()` / `free_name()` (`:84-120`), only when `record::folders_ok` holds for it (`record.rs:132`) and CoAgent's program and the relay are gone; no `remove_*` call anywhere (the pinned scan, `STATUS_WIZARD.md` says, allows only `remove_file` under `service/`; the seat reads `as_client_has_six_commands.rs` step 7 at the base and quotes it). A failed data move answers its own error naming where the data stays; the app and add-on moves already done stand. Rows (sv_uninstall): Keep leaves `data/` byte-equal; ToTrash moves it and nothing outside `<CoAgent>`; `<CoAgent>` a link: refused, nothing moved; a live session: `SessionLive` before anything; a taken Trash name: `free_name`; `OtherDisk` for the data folder: that step refused, words name where the data stays. Never anything under the real home or the real Trash: throwaway homes only.
OLD>>>
<<<NEW
Do (R1 a, ruled): add one argument, an enum, for example `Data::Keep` | `Data::ToTrash`. Never a bare bool, and no `Default` derive, so every call site names its choice. Keep = today's behaviour plus U2's move of `launch/`.

ToTrash runs only after steps (1) to (4) and the app's move (6) succeeded (data LAST), in this order:
- (i) Refused, nothing of `<CoAgent>` moved, unless `<CoAgent>` is exactly `<home>/Library/Application Support/CoAgent` for the `home` passed in. That is the real Mac layout, which the throwaway homes reproduce (`sv_support/mod.rs:51-53`). Why: `Layout::from_env` takes `<CoAgent>` as the parent of a data folder that `COAGENT_APP_DATA_DIR` can override (`service/daemon.rs:41-58`; README `:38`), and with an override that parent may hold files that are not CoAgent's.
- (ii) Refused unless all three hold: a fresh probe finds no program (`NotRunning` or `NoDataDir`); the app holds no relay (`relay_pid()` is `None`, `service/mod.rs:465`); and no relay record names a live relay. For the last, the seat reads `relay.rs`'s record and reap at the base and quotes the check it uses. `stop_for_uninstall` stops only the held relay, `:1730-1760`.
- (iii) `record::folders_ok(<CoAgent>, 0)` again, just before the move. It ran at `uninstall.rs:135`, but the app's move came between.
- (iv) ONE `fs::rename` of `<CoAgent>` to `free_name(trash, "CoAgent", "")` (`uninstall.rs:87-120`), with `data/`, `settings.json`, `service/`, `relay/` and (if still there) `launch/` inside it. `rename` never follows the last name: a `<CoAgent>` swapped for a link after (iii) moves only the link, and a link inside `<CoAgent>` moves as a link, its target untouched.

No `remove_*` call: the scan (`as_client_has_six_commands.rs:144-154` at the base) allows only `remove_file` under `service/`.

A refused or failed data step answers its own new error variant. Its fixed words say the data folder was kept in Library/Application Support/CoAgent in the home folder and can be dragged to the Trash by hand. The add-on and app moves already done stand: the module doc says that after a data failure the app is already in the Trash, so the owner finishes by hand.

`Done` says where `launch/` and the data went, for example `kept: Option<PathBuf>`, `data: Option<PathBuf>`, `launch: Option<PathBuf>`. Its new shape goes into the MERGE-IN NOTE for WIZARD R5.

What remains, written in the module doc (no new dependency to close it): `free_name` looks, then renames; between the two another program could create the name, and POSIX `rename` over an existing EMPTY folder replaces it. Its `x` fallback after 1000 taken names is not looked at (`:119`).

Rows (sv_uninstall, throwaway homes only):
- Keep leaves `data/`, `settings.json`, `service/` and `relay/` byte-equal (a tree hash before and after) and moves `launch/`.
- ToTrash moves `<CoAgent>` whole into the throwaway Trash and changes nothing outside it (a tree hash of the run folder without `<CoAgent>` and `.Trash`).
- `<CoAgent>` a link: refused before anything of it is moved.
- A non-default layout (`COAGENT_APP_DATA_DIR` pointing elsewhere in the env closure): ToTrash refused, nothing of that folder moved. Red control: condition (i) removed in a copy turns this row red.
- A pairing waiting: `SessionLive` before anything, as step 2 today.
- A taken Trash name: a second name used.

`OtherDisk` for the data folder needs a second disk, and nothing is ever mounted (no `hdiutil`, no disk image), so that row is UNTESTED, said in STATUS. Who can pass ToTrash this round: only tests. WIZARD R5 is its first product caller.
NEW>>>

### REPLACE 12 (L1: R10 (a) ruled, and the sentence must cover the `cd` failure too)
<<<OLD
Do: as R10 rules (drafter: one sentence AFTER the owner's sentence, e.g. "If the window shows a line beginning "CoAgent did not start Claude Code", nothing was started."; the owner's sentence itself is not changed by one byte).
OLD>>>
<<<NEW
Do (R10 a, ruled): add one sentence AFTER the owner's sentence. The owner's sentence (`words::TRUST_TEXT`, `launch/words.rs:24`) is not changed by one byte. The launch file can stop before Claude Code in two ways: the refusal line beginning "CoAgent did not start Claude Code" (`plan.rs:213`), and `cd -- '<ws>' || exit 1` when the folder cannot be entered (`plan.rs:258-260`), which prints the shell's own message. So the sentence covers both, for example: "If the window shows a line beginning "CoAgent did not start Claude Code", or says it cannot enter the folder, Claude Code was not started." It is a new constant in `launch/words.rs`; the PC answer (`launch/mod.rs:769-773`) is unchanged.
NEW>>>

### REPLACE 13 (R11: L10 is held whole; nothing of the launch file's bytes is built)
<<<OLD
- **L10. Launch-file bytes** (only as R11 rules): (a)
OLD>>>
<<<NEW
- **L10. Launch-file bytes: HELD WHOLE this round** (R11: the owner has not answered N3-3, which goes to the owner on a card). Build NONE of (a), (b), (c) below. `launch/plan.rs`'s `mac_script` and `MAC_REMOVE` (`plan.rs:213`, `:237-269`) stay byte-equal, and `ln_mac_script`'s pinned bytes stay as they are. STATUS lists L10 as HELD (R11). For the record only: (a)
NEW>>>

### REPLACE 14 (W1: R6 (a) ruled, with the comparison method, the full class list and the placement)
<<<OLD
Do: as R6 rules (drafter: option a: this lane writes ONE pure rule, `service::workfolder::refused(path, env) -> Option<reason>` (name the seat's), refusing the home itself and every folder above it, `<CoAgent>` and anything inside it, `CLAUDE_CONFIG_DIR` or `~/.claude` and anything inside them, the system roots `/`, `/System`, `/usr`, `/bin`, `/sbin`, `/etc`, `/Library`, `/private`, `/Applications`, and anything that is not an existing real folder; called by the service's start at `:728-735` (the line stays `WorkFolderMissing`, its text widened, `state.rs:77`) and by LAUNCH's work-folder part. WIZARD's save calls the same function in a later WIZARD round (listed in the MERGE-IN NOTE). Rows: each refused class, one accepted ordinary folder, red control per class.
OLD>>>
<<<NEW
Do (R6 a, ruled): write ONE rule in a new `service/` module, with its `pub mod` line in `service/mod.rs`. The name is the seat's, for example `service::workfolder::refused(path, env, coagent) -> Option<Reason>`. It takes the SAME environment closure and `<CoAgent>` the caller already uses (the service's `Config` env and `Layout.coagent`; LAUNCH's `Ctx` env and the `<CoAgent>` of `work_folder_part`, `launch/mod.rs:361-370`), never the process's own.

Refused:
- (1) Anything that is not an existing real folder (today's test, kept).
- (2) The home folder itself (`HOME` of that env) and every folder above it.
- (3) `<CoAgent>`, anything inside it, and every folder above it. A work folder at `~/Library` would put the agent over `~/Library/LaunchAgents`.
- (4) The Claude settings folders: `~/.claude` AND `CLAUDE_CONFIG_DIR` when set (both, not either: the launch file removes `CLAUDE_CONFIG_DIR` from the window, `plan.rs:213`, so the window always uses `~/.claude`). Also anything inside them, and every folder above them. For the "inside" half, reuse `plugin::checks::forbidden` (`plugin/checks.rs:252-286`, `pub`; read only, `plugin/**` stays forbidden). It already folds letter case and refuses any path holding a `.claude` name; map its refusal into this lane's words.
- (5) The system folders `/`, `/System`, `/usr`, `/bin`, `/sbin`, `/etc`, `/Library`, `/private`, `/Applications`, `/Users`, `/Volumes`, THEMSELVES ONLY. A sub-folder of them is NOT refused: the tests' work folders live under `/private/tmp` (`sv_support/mod.rs:96-100`), and a drive's own folders under `/Volumes`.

How the comparison is made (binding): never by text. `settings::check` already refuses a relative path, an empty, `.` or `..` name and a trailing separator (`settings.rs:27-29`). What is left that would defeat a text compare is letter case on a case-insensitive disk, a link in a FOLDER part of the path (the last part being a link is already refused), and Unicode normalisation. So take the work folder's real path (`fs::canonicalize`) and compare each folder on it, from itself up to `/`, with each refused folder by identity: device and inode from `fs::metadata` (`std::os::unix::fs::MetadataExt`).
- "Itself only" classes match the work folder alone.
- "Inside" classes match any folder on its path.
- "Above" classes match when the refused folder's own real path passes through the work folder.
- A refused folder that does not exist is skipped.

Callers:
- The service's start: in `start_daemon` (`service/mod.rs:779`) and Start session's 8a (`:1175`). NOT in `adoptable` (`:591`), unless the coordinator's C1 says otherwise: a CoAgent program already running over a refused folder is adopted as today, and the next start refuses. The refusal answers `WorkFolderMissing`, with its text (`state.rs:77`) widened to name the classes and end "choose another work folder on screen 3".
- LAUNCH's work-folder part: one sentence per class, naming the folder (alongside L8's per-cause sentences).

What remains, written in the module doc and the README: a folder swapped between this check and the daemon's start, or between LAUNCH's check and Terminal's `cd`, is not caught (L-m3 is held, R11).

A saved folder the rule now refuses: no product code at the base writes `settings.json` (`settings_file::write` has callers only on `wizard`, `setup/folders.rs:112`), so no save made from main can lock an owner out. After WIZARD lands, the refusal words send the owner to screen 3 to choose another folder, and the README says so. WIZARD's save calls the same function in a later WIZARD round (MERGE-IN NOTE).

Rows (sv_/ln_, pure where possible, throwaway env):
- Each class refused, including through a link in a folder part.
- A different letter case, where the scratch disk is case-insensitive; the row prints which, and is said SKIPPED otherwise.
- A sub-folder of `~/.claude` refused; a sub-folder of `/private/tmp` accepted; one ordinary folder accepted.
- A red control per class.
- Every existing sv_ and ln_ row still green; one that turns red is a STOP.
NEW>>>

### REPLACE 15 (W3: R13 (a) ruled; the fact is available at the base, so no STOP)
<<<OLD
Do: as R13 rules (drafter: LAUNCH's program part is Blocked while the work folder in `settings.json` differs from the one the held daemon was started with, with the line "CoAgent's program still checks your earlier work folder until the session ends; end the session, then press Check again" — read from the daemon record's arguments (`DaemonRecord.args`, `service/mod.rs:879-883`); whether those arguments carry the work folder as one item is NOT ESTABLISHED: the seat reads `daemon::mac_args` and says; if they do not, `STOP Q<n>`).
OLD>>>
<<<NEW
Do (R13 a, ruled; the fact IS available at the base): the daemon record carries the work folder as one item.
- `daemon::mac_args` emits `--workspace` and `s.workspace` as two separate items (`service/daemon.rs:150-151`).
- `start_daemon` writes `args: daemon::texts(&args)` into `<CoAgent>/service/daemon.json` (`service/mod.rs:879-889`).
- `record::read`, `DaemonRecord` and its `args` are `pub` (`record.rs:29-35`, `:65`).
- An adopted program always ran exactly the current settings' arguments when it was adopted (`adoptable`, `:579-613`).

So, on the Mac only: when the program part's input is `ProgramState::Answers` (page_ask found the held program, `:326-367`), LAUNCH reads the record through `record::read`, from `launch/` code with no `commands.rs` line. It takes the item after `--workspace`, and the `--exclude` item if any, compared against `<ws>/<sub>/**` built as `mac_args` builds it (`daemon.rs:152-155`).
- If either differs from the saved settings, the program part is Blocked with the line "CoAgent's program still checks your earlier work folder until the session ends; end the session, then press Check again".
- No record, or one that cannot be read, while the program answers: Blocked with "CoAgent cannot tell which work folder its program checks; end the session, or quit and reopen CoAgent, then press Check again". This fails closed because a failed record write is only logged (`:887-889`); this point is the coordinator's C3.
- The PC is unchanged: `pc_args` has no work folder (`daemon.rs:178`).

In the product this is reachable only once WIZARD's save lands: no `reload()` caller at the base (`commands.rs:248` on `wizard`).

Rows (ln_, throwaway home, a record written by the test):
- Equal: OK.
- The work folder differs: Blocked with the line.
- The exclude differs: Blocked.
- No record while Answers: Blocked.
- Red control: the comparison removed in a copy turns the "differs" row red.
NEW>>>

### REPLACE 16 (order of work: L10 is held, W1/W3/U1/U2 are ruled in)
<<<OLD
then U1/U2 and W1/W3 if ruled in, L1, L9, L10 last (if ruled in).
OLD>>>
<<<NEW
then U1/U2 and W1/W3 (all ruled in), L1, L9 last. L10 is HELD (R11): not built.
NEW>>>

### REPLACE 17 (pinned files: the R9 exception, and the WIZARD pins that read this lane's files)
<<<OLD
- Pinned or protected files: NONE of `as_*`, `pk_*`, `pr_*`, `wz_*` is edited.
OLD>>>
<<<NEW
- Pinned or protected files: NONE of `as_*`, `pr_*`, `wz_*` is edited. Of `pk_*`, only the one line `pk_nsis_hooks.rs:63` is edited (R9).

Pins on another branch that read this lane's files: they do not run at this lane's head, but they run at the merge. `tests/wz_words.rs` on `wizard` (`00e5f63`, lines 338-339, 347-348, 365-368) requires:
- `service/mod.rs:8`'s phrase "nothing there → start (Mac: only with valid settings and";
- `service/mod.rs:1397`'s doc line "/// End session (`cmd_end`): seal, `end`, relay (Mac); `end` (PC). Answers `ended`." (the test matches its first sentence);
- `launch/words.rs`' `NO_WORK_FOLDER_TEXT` holding "(screen 3)" and `ADDON_ABSENT_TEXT` holding "the Install step (screen 4)".

Keep each of these byte-equal; a change that needs one is a STOP. S2 edits `service/mod.rs:11`, not `:8`.
NEW>>>

### REPLACE 18 (standing rules: copy the LAUNCH lane's rule h, which this lane's ln_ work needs)
<<<OLD
- **Never `cd`. No window, no dialog, no Claude Code, no model run, no network** but `ls-remote` and the pushes of `app-notes`.
OLD>>>
<<<NEW
- **Never `cd`. No window, no dialog, no Claude Code, no model run, no network** but `ls-remote` and the pushes of `app-notes`. Copied from the LAUNCH brief's rule h (`B/2026-12-06_coagent_LAUNCH_brief.md:205`):
  - No `claude` started, not even `--version`; no `open`, no Terminal, no `osascript`.
  - The Mac start is exercised only with a scratch stand-in opener and a stand-in claude, as `ln_mac_start_standin` does.
  - No new test calls `Ctx::production()` (`launch/mod.rs:203-214`) or `launch::check`/`launch::start` (`:499-518`): they read the process's own environment and `/usr/bin/open`.
  - Every test takes a scratch `HOME` through the env closure, and none sets a process-wide variable.
NEW>>>

### REPLACE 19 (bounds: the model's Q4 and its maxima)
<<<OLD
Bounds (as the model brief): Q1 once (base); Q2 once per row that cannot go red; Q-DISK per floor met; met again after an answer: `STOP Q<n> AGAIN`.
OLD>>>
<<<NEW
Bounds (as the model brief, `B/2026-12-07_coagent_WIZARD_brief.md:87`):
- Q1 once (base).
- Q2 once per row that cannot go red (at most 6).
- Q4 once per red control that will not fire after one fix (at most 6).
- Q-DISK once per floor met.
- Met again after an answer: `STOP Q<n> AGAIN`.
NEW>>>

### REPLACE 20 (F1's UNVERIFIED list: L10 is held; R9's box is never shown on a PC here)
<<<OLD
the PC and every `cfg(windows)` line; a real launch if L10 changed the file)
OLD>>>
<<<NEW
the PC and every `cfg(windows)` line; the R9 box as a PC shows it; the delete arm through a product caller (none until WIZARD R5))
NEW>>>

### REPLACE 21 (S9: one more false README sentence at the base)
<<<OLD
The login item: say it is off (`login::ENABLED`, `login.rs:20`) and nothing more about when.
OLD>>>
<<<NEW
The login item: say it is off (`login::ENABLED`, `login.rs:20`) and nothing more about when. Also `README.md:118`, "Without `COAGENT_TEST_BIN_DIR` the two integration tests say so": many `sv_`, `ln_` and `as_` tests need it now. Say so without a count (R5).
NEW>>>

### REPLACE 22 (section 7: with L10 held there is no real launch to ask of the owner)
<<<OLD
- If L10 changes the launch file's bytes, the last real launch no longer stands for the head (`gate_LAUNCH_4_verdict.md:5`: it stood only because the file was byte-equal). The check then needs ONE real launch with the owner at the Mac, told first on the board that day (as `B/2026-12-08_coagent_QA-LAUNCH-2_second-reader_findings.md:10` asks).
OLD>>>
<<<NEW
- L10 is HELD (R11), so the Mac launch file stays byte-equal to the base, and the last real launch (`gate_LAUNCH_4_verdict.md:5`) still stands for the head. No real launch is asked of the owner this round. The check confirms the byte-equality: `git diff d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c...<head> -- apps/desktop/src-tauri/src/launch/plan.rs` shows no change inside `mac_script` or `MAC_REMOVE` (L11 N-3 may add lines to `pc_plan` only).
NEW>>>

### REPLACE 23 (F2 points to the merge rules; the foot gets the coordinator's rulings and PARALLEL SEATS)
<<<OLD
Expected conflicts [DR]: `README.md` (WIZARD changes `:44-60` and inserts after `:116`, `git diff` at `00e5f63` [RAN]; L12 moves `:112-115` next to that insert); `BACKLOG.md` (both sides kept).
OLD>>>
<<<NEW
When an addendum says merge, the merge rules in PARALLEL SEATS (at the foot) bind for `README.md`, `BACKLOG.md` and WIZARD's pins.
NEW>>>

### REPLACE 24 (append the RULED BY THE COORDINATOR and PARALLEL SEATS sections after the last line)
<<<OLD
the gate's behaviour after a save during a live session (c3, the check's UNVERIFIED); every build and test (none run by the drafter).
OLD>>>
<<<NEW
the gate's behaviour after a save during a live session (c3, the check's UNVERIFIED); every build and test (none run by the drafter).
- Settled since by the second reader (`B/2026-12-11_coagent_APP-NOTES_second-reader_findings.md`): the daemon record does carry the work folder as one item (W3 above), and no line of `ln_check_states.rs` holds `!"` or `?"` (so L4 is a real gap).

## RULED BY THE COORDINATOR (2026-12-11)
Where a line above differs from this section, THIS SECTION WINS.
- **R1 (a):** build U1 as written in 4.2.
- **R2 (a):** `launch/` goes to the Trash in both arms.
- **R3 (a):** words only.
- **R4: NOT this round.** The tray guard row (S5 c) and N-11 are listed UNTESTED. `tray.rs` is FORBIDDEN.
- **R5 (a).**
- **R6 (a):** as written in W1.
- **R7 (a):** `commands.rs` is FORBIDDEN.
- **R8 (a).**
- **R9 GRANTED:** exactly the two lines (`windows/hooks.nsh:168` and its pinned test line `pk_nsis_hooks.rs:63`) join OWNED, for the owner's ruled wording only, byte-equal in both places. Nothing else in those files, and no other `windows/**` or `pk_*` line.
- **R10 (a):** as written in L1.
- **R11: the owner has NOT answered N3-3.** So all three changes to the launch file's bytes are HELD for a later round: the 0x01 refusal line (L10 a), L-m3 (L10 b) and N3-3 (L10 c). Build none of them. The README sentence of L13 (b) says that lower-case `anthropic_` names pass. The N3-3 question goes to the owner on a card; that is the coordinator's act, not the seat's.
- **R12:** confirmed as listed in L11.
- **R13 (a):** as written in W3; the fact it needs is at the base.
- **R14:** N1 and N5 are in; N2, N3, N6 and N7 are out.
- **The WIZARD-check items stand as the draft splits them:** W1 is built (R6 a); W2 is not built here (for a later WIZARD or plugin round); W3 is built (R13 a).
- **OWNER items:** N3-3, by card. Nothing is built behind it this round.

## PARALLEL SEATS (this round; binding)
- **WIZARD fix round** (branch `wizard`).
  - It owns `src-tauri/src/setup/**` (with `setup/words.rs`), `ui/setup.js` and `tests/wz_start.rs`, and it also edits `apps/desktop/README.md`.
  - Its pinned `wz_words.rs` reads this lane's `service/mod.rs:8`, `service/mod.rs:1397` and two `launch/words.rs` constants (section 5): keep them byte-equal.
- **LINK-UI.**
  - It owns `ui/link.js`, a new `src/link.rs` with one `pub mod` line in `lib.rs`, two variants in `client.rs`, tail-appends in `commands.rs` and in the handler list, section 6 and screen 1's linking sentence in `ui/index.html`, and one array in `wz_words.rs`.
  - It also edits the pinned `as_*` tests named by note 32.
  - This lane touches none of these files. LINK-UI's new commands are why the README stops enumerating the handler list (R5 a).
- **Crate lanes:** they do not touch `apps/**`.
- **Shared files:** this lane's OWNED set is disjoint from all of the above except `apps/desktop/README.md` (shared with WIZARD) and `BACKLOG.md` (append only, every lane).
- **End-of-lane merge rule** (when an addendum tells you to merge main, or `wizard` once it lands):
  - `apps/desktop/README.md`: keep every line WIZARD's side added or changed, byte for byte. At `00e5f63` these are the Activity window sentence (`:44-45`), the three-word check sentence (`:59-61`), and the paragraph after the code block naming `wz_page` and `node`. Apply this lane's changes around them. The licence loop that L12 moves goes into its own block AFTER WIZARD's `wz_page` paragraph. If a WIZARD line is false at the merged head, do not edit it: write a STATUS row for the coordinator.
  - `BACKLOG.md`: keep both sides' appended entries in full, in date order.
  - Then run the suite whole again at the merged head, including WIZARD's `wz_*` tests (they need `node`, as WIZARD's README paragraph says, and are never skipped), and update the MERGE-IN NOTE.
  - A conflict in any other file is `STOP Q<n>`.
NEW>>>

## NOT READ / NOT ESTABLISHED
- NOT READ: every verdict and STATUS file the draft cites (I checked code lines only, and took the verdict line numbers as "the draft says"); `tauri.conf.json:4`; `relay.rs` (its record and reap, left to the seat); `service/session.rs:87-127` (the waiting-invitation End path, taken from LINK-UI's draft); `ln_program_state.rs`, `ln_find_mac.rs`, `ln_version_run.rs`, `launch/version.rs`, `find_mac.rs`, `pc_plan` bodies; `as_handler_list_is_closed.rs`; `as_short_code_is_inert.rs`; `BACKLOG.md`; the plans (notes 25, 26, 32, 33); `CLARIFICATIONS.md`; the WIZARD fix-order file and STATUS_WIZARD; LINK-UI's draft beyond a grep for overlap; `crates/coagent-daemon/src/engine.rs` beyond the one comment line at `:424`; the S3, S4, S5 (a, b, d), S6, S8, L7, L11 and L13 code places beyond what is listed under F10.
- NOT ESTABLISHED: the owner's card text for R9 (not re-read with `decision_queue.sh`); whether a test can reach S1 row (a) without a new seam; whether `fs::canonicalize` and device-and-inode identity behave as stated on the seat's scratch disk (case sensitivity of `/private/tmp` not checked); whether the spawned child in F1 always exits before `start_daemon` returns (its lock refusal was read from a comment, not run); whether any existing `ln_check_states` row uses a work folder that W1's rule would refuse; every build and test (none run).
