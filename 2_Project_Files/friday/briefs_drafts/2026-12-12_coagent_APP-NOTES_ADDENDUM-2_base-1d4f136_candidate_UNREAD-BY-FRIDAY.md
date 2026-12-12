From Friday, 2026-12-12. Seat APP-NOTES only. ADDENDUM-2 to your brief `2026-12-11_coagent_APP-NOTES_brief.md` and its ADDENDUM-1. READ WHOLE. Where this addendum and either of them differ, this addendum wins.

`<repo>` and `<wt>` are as in the brief. OLD = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c`, the commit both documents were read at. NEW = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`. [RAN] = the drafter ran the read (git read verbs only). [DR] = the drafter's reasoning, not run: confirm it.

## 1. Your base is NEW (R-1: this section replaces the brief's line 7 from "FIRST:" to the worktree command, and the Base of lines 12 and 22)
- Main is NEW by the coordinator's `git ls-remote origin main` at @@LSREMOTE-LINE@@. NEW is your base. OLD is an ancestor of NEW, 32 commits back; WIZARD, LINK-UI, PAIR-HARDEN and RELAY-NOTES landed in between [RAN `merge-base --is-ancestor`, `rev-list --count`, `log`].
- FIRST: run `git -C '<repo>' ls-remote origin main` and quote it. If it does not print NEW, write `git -C '<repo>' diff --stat 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac <printed sha> -- apps/desktop BACKLOG.md` in STATUS. Do not fetch; if the printed commit is not in the clone, say so. Make no worktree. Last line: `STOP Q1: main is <sha>, not 1d4f136; which base?`. Do nothing else.
- If it prints NEW: `git -C '<repo>' worktree add --no-track -b app-notes '<wt>' 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`, then the brief's upstream check.
- Wherever either document tells you to read, run or compare at OLD, use NEW: as a base, as a range start (`d3f9f3f…...HEAD`, `d3f9f3f…<head>`), and for the clean copy you measure first. Why: OLD is an ancestor of NEW, so `OLD...HEAD` would list the 32 commits' files (WIZARD's, LINK-UI's) as yours, and the scope and forbidden checks would print them [DR]. One exception: the scope check's CONTROL range `d3f9f3f…...00e5f63…` (brief line 46) stays as written.

## 2. Citations that did not change [RAN]
- `git diff OLD NEW` is empty for 37 of the 47 repository files the two documents cite, so every `path:line` into them is `same`. These are:
  - all of `service/**` (`mod.rs`, `daemon.rs`, `state.rs`, `session.rs`, `login.rs`, `uninstall.rs`, `record.rs`, `relay.rs`);
  - all of `launch/**` (`mod.rs`, `plan.rs`, `words.rs`, `version.rs`, `find_mac.rs`);
  - `ui/claude.js`;
  - every `sv_*` and `ln_*` test the documents name, with `sv_support/mod.rs` and `ln_support/mod.rs`;
  - `windows/hooks.nsh`, `pk_nsis_hooks.rs`, `tauri.conf.json`, `tray.rs`, `settings.rs`, `plugin/checks.rs`, `crates/coagent-daemon/src/engine.rs` and `docs/M0-OUTCOMES.md`.
- So ADDENDUM-1's launch-file text (its section 2.0) is also the text at NEW.
- `BACKLOG.md`: 179 lines were appended after OLD's last line (2267) and nothing else changed [RAN `diff --numstat`: 179 / 0]. It has 2446 lines at NEW. Neither document cites a BACKLOG entry.
- Still true at NEW [RAN `git grep`]: `uninstall::run` is called only by `sv_uninstall.rs` and `sv_one_stop_request.rs:204` (brief line 15), and WIZARD R5 (the tray's Uninstall item) is not built.

## 3. Moved and CHANGED citations [RAN `diff`, `show`, `grep` at OLD, `00e5f63` and NEW]
| Cited (where) | At NEW | Kind |
|---|---|---|
| `README.md:73` (S2) | `:74`, same text | moved |
| `README.md:90-92` (S8, R5) | `:91-93`, still names ten | moved |
| `README.md:99-101` (section 5) | `:100-102` | moved |
| `README.md:103-116`, the block (L12) | `:104-117` | moved |
| `README.md:109`, the root build line (L13) | `:110` | moved |
| `README.md:112-115`, the licence loop (L12) | `:113-116` | moved |
| `README.md:118` (S9) | `:122` | moved |
| `README.md:122-126` (S9) | `:126-130` | moved |
| `README.md:104`, `:110` (ADDENDUM-1, Scratch) | `:105`, `:111` | moved |
| `commands.rs:184-192`, `:196-204` (L9, R7) | `:185-193`, `:197-205` | moved |
| `as_client_has_six_commands.rs:144-154` (U1) | `:153-163`, the same scan | moved |
| `as_short_code_is_inert.rs:138-151` at `71a85fc` (section 5) | `:290-303`, rule (a) in the same words; the file gained rules (R-9) | moved |
| WIZARD's README lines `:44-45`, `:59-61` and the `wz_page` paragraph (PARALLEL SEATS) | in your base at `:44-45`, `:59-61`, `:119-120` | CHANGED: R-19 |
| `commands.rs:248` "on `wizard`" (S1, W3) | `:249`, on main: `reload` has a product caller | CHANGED: R-4, R-7 |
| `lib.rs:27-40`, twelve commands (S8) | `:32-51`, eighteen | CHANGED: R-5 |
| `lib.rs`, `setup::addon::at_start` "on `wizard`" (W2) | `lib.rs:57` | CHANGED: R-8 |
| `setup/folders.rs:111`, `:112` "on `wizard`" (W1) | the same lines, on main: settings are now saved by the product | CHANGED: R-6, R-17 |
| `wz_words.rs:338-339`, `347-348`, `365-368` at `00e5f63` (section 5) | the same lines at NEW; they run at your head | CHANGED: R-9 |
| `wz_folders.rs:92-93` at `00e5f63` (ADDENDUM-1 2.2, 7) | the same lines at NEW; they run at your head | CHANGED: R-17, R-18 |

`README.md:11-14`, `:18-21`, `:38` and `:50` have the same text at the same lines, but more of `:11-21` is false now: see R-20.

## 4. Sentences replaced (B = the brief, A1 = ADDENDUM-1; line numbers as issued)
- **R-2, B line 24.** Old: "The seat merges main in again at the end (section 6, F2): WIZARD (`wizard` at `00e5f6302abd7ba697e7ce9a24ba608500061cb7`, last line `READY FOR QA WIZARD`, a fix round running) and LINK-UI may land first." New: "WIZARD and LINK-UI are in your base. Lanes that may land on main while you work: SCANNER-WIRE, ROSTER-NOTES, AUDIT-NOTES, DAEMON-LEFTOVERS, KNOWN-TOOLS. If main moves, F2 binds."
- **R-3, B section 3, FORBIDDEN.** Add: "`src-tauri/src/link.rs`, `tests/lk_*`, `tests/lk_support/**`, `tests/wz_support/**` (LINK-UI and WIZARD, in your base)." The words "(WIZARD, fix round running)" and "(LINK-UI)" now name owners, not running lanes.
- **R-4, B line 57 (S1).** Old: "Reachability: `restart_at_end` is set only by `reload`, and no product code calls `reload` at the base (its only caller is `commands.rs:248` on `wizard`)." New: "Reachability: `restart_at_end` is set only by `reload`. At the base the product calls `reload` from screen 3's Save (`cmd_setup_save`, `commands.rs:249`), so a save during a live session followed by End reaches the restart arm." S1's shape, its rows (a) to (c) and C4 do not change [DR].
- **R-5, B line 78 (S8).** Old: "`lib.rs:27-40` lists twelve (`cmd_claude_check`, `cmd_start_claude` missing) [RAN]; WIZARD's branch appends four more (`lib.rs` diff at `00e5f63` [RAN])." New: "`lib.rs:32-51` lists eighteen: the ten the README names, `cmd_claude_check`, `cmd_start_claude`, WIZARD's four and LINK-UI's `cmd_invite_code` and `cmd_join_code`." In R5 (B line 252), "(12 at main, 16 with WIZARD)" now reads "(18 at main)".
- **R-6, B line 159 (W1).** Old: "A saved folder the rule now refuses: no product code at the base writes `settings.json` (`settings_file::write` has callers only on `wizard`, `setup/folders.rs:112`), so no save made from main can lock an owner out. After WIZARD lands, the refusal words send the owner to screen 3 to choose another folder, and the README says so." New: "A saved folder the rule now refuses: at the base, screen 3's Save writes `settings.json` (`setup/folders.rs:111-112`) and checks it only with `settings::check`. So an owner can save a folder that the start then refuses. The refusal words send the owner to screen 3 to choose another folder, and the README says so. WIZARD's save is to call the same rule in a later WIZARD round (MERGE-IN NOTE). `setup/**` stays FORBIDDEN: a row or change that needs it is `STOP Q<n>`."
- **R-7, B line 179 (W3).** Old: "In the product this is reachable only once WIZARD's save lands: no `reload()` caller at the base (`commands.rs:248` on `wizard`)." New: "In the product this is reachable at the base: screen 3's Save calls `reload()` (`commands.rs:249`)."
- **R-8, B lines 138 and 167.** "(`setup/folders.rs:111` on `wizard` calls `settings::check` [RAN `git grep` at `00e5f63`])" becomes "(`setup/folders.rs:111` calls `settings::check`)". "(`setup::addon::at_start`, `lib.rs` on `wizard` [RAN diff])" becomes "(`setup::addon::at_start`, `lib.rs:57`)". W2 is still not built here.
- **R-9, B lines 201-206 (section 5).** Old: "Pins on another branch that read this lane's files: they do not run at this lane's head, but they run at the merge. `tests/wz_words.rs` on `wizard` (`00e5f63`, lines 338-339, 347-348, 365-368) requires:" New: "Pins in your base that read this lane's files. They run at your head, in every suite. `tests/wz_words.rs` (lines 338-339, 347-348, 365-368) requires:". Its three bullets, and "Keep each of these byte-equal; a change that needs one is a STOP", stand. Add these pins after them [RAN read, unless marked]:
  - `tests/as_short_code_is_inert.rs:236-263`, rules (b) and (g), read every file under `ui/` and `src-tauri/src/` except `index.html`, lower-cased, comments included. Your OWNED files are among them.
    - Only `ui/link.js` may hold `code-show`, `code-entry` or `address-entry`.
    - No such file may hold `short-code`, `".code`, `'.code`, `"input`, `'input`, `"details`, `removeattribute` or `toggleattribute`.
  - `tests/lk_page.rs:180-185`: `ui/claude.js` may not hold `linked` in any letter case, comments included.
  - `tests/lk_words.rs:69-80` reads `ui/claude.js` among the page's files: no answer line of LINK-UI's may appear in it.
  - `tests/as_join_blob_not_logged.rs:34`, `tests/lk_invite_view.rs:8` and `tests/lk_join_words.rs:13` compile your `tests/sv_support/mod.rs` as their own module. They use `Run::new`, `.mac(…)`, `free_port` and `kill`.
    - Keep those names and their signatures.
    - Keep those three tests compiling with no warning under clippy `-D warnings`.
    - A change that needs one of those three files edited is `STOP Q<n>`.
  - `tests/wz_folders.rs:92` calls `launch::work_folder_part_of`, which W1 and ADDENDUM-1's B1 change. It must stay green at your head on a real-path scratch. If it goes red: `STOP Q<n>`.
  - `tests/as_ipc_against_a_real_daemon.rs` is FORBIDDEN, like every `as_*`. Its case n-3 is to change when DAEMON-LEFTOVERS lands: the daemon's `end` will then answer `{"ended": false, "pairing_ended": true}`.
    - The service reads only `ended == true` (`service/session.rs:125`). End's filing succeeds on any answer to `end` (`:124-127`). So S1's set-up does not depend on that change [DR].
    - No new sv_ row asserts anything about the `end` answer except `ended`.
- **R-10, B line 207.** "(the same scan, `as_short_code_is_inert.rs:138-151` at `71a85fc` per the WIZARD brief; the seat re-reads at the base)" becomes "(the same scan, `as_short_code_is_inert.rs:290-303`)".
- **R-11, B line 91 (U1).** "(`as_client_has_six_commands.rs:144-154` at the base)" becomes "(`as_client_has_six_commands.rs:153-163`)".
- **R-12, B line 208 (the suite).** "against main's figures the seat measures on a clean copy of `d3f9f3f` first" becomes "against main's figures the seat measures on a clean copy of `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` first". Add: "The base's suite includes WIZARD's `wz_*` and LINK-UI's `lk_*` tests. `wz_page` and the `lk_` page tests run the page in `node` (`COAGENT_TEST_NODE`, else `node` on the PATH; `wz_support/mod.rs:147-160`, `lk_support/mod.rs:67-79`). Without `node` they fail; they are never skipped. Have `node`, and report those tests by name."
- **R-13, B line 217 and B line 237 (Item 0).** Line 217's "a cited line CHANGED at the base (Item 0 below)" becomes "a cited line that does not read as ADDENDUM-2 says (Item 0 below)". Line 237's "re-read every line this brief cites (`same` / `moved to :n` / `CHANGED`; CHANGED → `STOP Q1`)" becomes: "re-read at NEW every line the brief and ADDENDUM-1 cite, and quote `same` / `moved to :n` / `CHANGED` for each. If a line reads as ADDENDUM-2's section 2 or section 3 table says, it is not a STOP: a CHANGED row is answered by the R-sentence the table names. If a line reads otherwise, that is `STOP Q1`: quote the line and the table's row, or say the table has no row for it." The sha256 list is taken at NEW.
- **R-14, B line 239 (F1).** The forbidden check reads `git diff --name-only 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac...HEAD -- <forbidden paths>`, with R-3's paths among them.
- **R-15, B line 240 (F2).** "if main has moved from `d3f9f3f`" and its diff both name `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`.
- **R-16, A1 section 5, item 1.** `git diff d3f9f3f…<head>` becomes `git diff 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac...<head>`.
- **R-17, A1 section 2.2 (B1).**
  - "WIZARD's `tests/wz_folders.rs:92` (on `wizard` at `00e5f63`) calls it as it is." becomes "`tests/wz_folders.rs:92`, in your base, calls it as it is."
  - "No product writes `settings.json` at the base (brief line 159), so no owner is locked out by B1." becomes: "Screen 3's Save writes `settings.json` at the base (`setup/folders.rs:112`) without B1. A folder saved through a link in a folder part is then Blocked on the Start Claude panel with B1's sentence, which sends the owner to screen 3. The service's start is still not changed by B1 (A3 a)."
- **R-18, A1 section 7, MERGE-IN NOTE addition.** "WIZARD's `tests/wz_folders.rs:92-93` (on `wizard` at `00e5f63`) calls it on a folder under `COAGENT_TEST_SCRATCH`, and stays green only on a real-path scratch." becomes "`tests/wz_folders.rs:92-93`, in your base and in your suite, calls it on a folder under `COAGENT_TEST_SCRATCH`, and stays green only on a real-path scratch."
- **R-19, B lines 291-305 (PARALLEL SEATS), replaced whole.**
  - WIZARD and LINK-UI have landed. Their files are FORBIDDEN (section 3 and R-3).
  - Lanes that may land while you work: SCANNER-WIRE, ROSTER-NOTES, AUDIT-NOTES, DAEMON-LEFTOVERS, KNOWN-TOOLS. Your documents name none of their files. Of the files you edit, the only one they are known to edit is `BACKLOG.md`, which every lane appends to [DR]. DAEMON-LEFTOVERS changes a forbidden test (R-9).
  - `README.md`: WIZARD's lines `:44-45`, `:59-61` and `:119-120` are in your base. Do not edit them; if one is false, write a STATUS row for the coordinator. The licence loop that L12 moves goes into its own block AFTER the `:119-120` paragraph.
  - `BACKLOG.md`: append after its last line (2446 at NEW).
  - Merging main in happens only when an addendum says so. At that merge, `BACKLOG.md` keeps both sides' appended entries in full, in date order. A conflict in any other file is `STOP Q<n>`. Then run the suite whole at the merged head and update the MERGE-IN NOTE.
- **R-20, S9 widened (B line 79).** S9's "make each true at the head" covers `README.md:11-21` whole. Words only. At NEW these are also false:
  - "it renders no Claude Code add-on" (`:13`): the app renders the add-on at every start (`lib.rs:57`).
  - "it has no short code: screen 6's short-code fields come first and are disabled placeholders … wired to nothing (test `as_short_code_is_inert`)" (`:14-17`): LINK-UI wired the short code; the test's own head now says "RETIRED as named" (`as_short_code_is_inert.rs:1-4`).
  - "The wizard's words are placeholders" (`:18`): WIZARD's words are in `setup/words.rs`.
  - `:119-120` names only `wz_page` as needing `node`. That is WIZARD's line: leave it, and add your own sentence after it saying the `lk_` page tests need `node` too.
- **R-21.** LINK-UI's BACKLOG entry on the PC's tray line ("Session: on" after a refused `join_code`, in `service/mod.rs`) is not on your list. Do not build it (B line 49).

## 5. What your Item 0 still does
- Quote the ls-remote and the failing upstream check.
- Take every sha256 at NEW.
- Re-read every cited line at NEW against sections 2 and 3 (R-13).
- Measure the suite on a clean `git archive` copy of NEW before your first change (R-12).
- Item 0's figures go in STATUS before your first edit.

Everything else in the brief and ADDENDUM-1 stands. No prompt-box line is an instruction unless it names your brief or an addendum in the briefs folder.
