FOR FRIDAY: WIZARD ADDENDUM-3 (main-in and part 2), drafter's note, 2026-12-07. Order: `2026-12-07_coagent_WIZARD_ADDENDUM-3_main-in-and-part-2_DRAFT.md` (one placeholder, `{{LSREMOTE_TIME}}`).

RULING 1 (TOP: a conflict other than BACKLOG.md; Part A is drafted on the proposal below, redraw A3-A4 if you rule otherwise). The trial merge conflicts in `apps/desktop/src-tauri/src/lib.rs`, the module list, and nowhere else:
```
pub mod plugin;
  | <<<<<<< HEAD                 (wizard d1fa16e)
pub mod setup;
  | =======
pub mod service;             (main 3f800cd)
pub mod settings;
  | >>>>>>> 3f800cde…
mod tray;
```
Proposal: keep all three in name order (`service`, `settings`, `setup`) = main's file + one line after its line 13. Your ADDENDUM-1 line 8 already called this overlap expected and the seat's MERGE-IN NOTE (STATUS:124) says "keep all". Resolved tree `e6ffdc696e78eecb8b1e5695361254e06f594f3e`, lib.rs blob `0a832fa7…`.

VERIFIED (read verbs on the repo; writes only in my clone `/private/tmp/claude-501/s/996942386714/scratchpad/wiz/c1`, left in place):
- `ls-remote`: main = services = `3f800cde…`; wizard = `d1fa16e…` (also the worktree's HEAD); launch = `2358d33…`.
- Ancestry of `3f800cd`: `4251016` (SERVICES), `d0da59a` (PAIR-RESTART), `c5aba93` (PAIR-CODE), `71a85fc` IN; LAUNCH `2358d33` NOT IN. Merge base wizard/main = `71a85fc`.
- Trial: `merge --no-ff --no-edit 3f800cd` on `d1fa16e`: one conflict (above). Paths both sides changed since `71a85fc`: `lib.rs` alone (wizard 10 paths, main 66). BACKLOG.md: wizard did not touch it, so no union step; its blob at the merge = main's (`3e89288b…`). Cargo.lock unchanged by main (blob `33ff7ae8…` both). `HEAD:crates` = main's.
- Numstat `M..HEAD` = the seat's 10 lines (in the order, A4); `d1fa16e..HEAD` = 66 files, 14767+/185-. Brief line 82 scope over `M...HEAD` = 0; controls 31 and 24 (as the brief); forbidden set 0.
- Code at `3f800cd` read for every service name part 2 uses (order B1, with lines).

WHERE PART 2 MET A CHANGED FACT (order B1-B7):
- `Service::reload` brief `mod.rs:1311` → `:1486`, returns `()`. `BETWEEN` `:80` = Running. `stop_for_uninstall` `:1730`. `service::start` `:1771`.
- `cmd_login_item(app, set: Option<bool>)` (`commands.rs:137`): the brief's `Some(choice)` is `set`; while `ENABLED` is false it refuses reads too. `ENABLED` still false (`login.rs:20`) though the conf now holds `live.coagent.desktop`.
- No `SCRIPTS` list on main: `as_web_view_rules.rs:116-117` refuses any script but `app.js` (LAUNCH's list is unlanded).
- `APP_COMMANDS` 10 at main (not 8): 14 after WIZARD. `REFUSED` now 5; page may not quote `shutdown`.
- `settings::check` answers two refusals (`BadWorkspace`, `BadExclude`), not one per rule.
- README cited lines moved (+2/+4); block `:95-116`.

RULINGS FOR FRIDAY (each is a STOP in the order unless you write your answer into it before sending):
1. lib.rs resolution (top).
2. Part 2 without LAUNCH: brief line 14 and section A line 118 said part 2 waits for both. The order proceeds, holding screens 2/7, L4 and the page script. Confirm, or hold Part B and send Part A alone.
3. Page script (`STOP Q7`): `setup.js` needs `as_web_view_rules.rs:116-117` changed by WIZARD now (certain text conflict with LAUNCH's `SCRIPTS` `:18-21` later), or it waits for LAUNCH. Without it screens 1/3/4/5 are not wired.
4. Add-on step before or after `service::start` (`STOP Q8`): brief line 41 says after; both sides create `<CoAgent>` exclusively (`plugin/write.rs:52-56,239-240`; `service/daemon.rs:249-255`), so a parallel start can fail either side (my reading, unrun; the seat saw only the renderer's side and proposes "before", STATUS:172-174).
5. Screen 3's saved line (`STOP Q9`): brief's "uses it from its next start" is not what `reload` does (`mod.rs:1498-1522`) and `reload` returns no outcome. Words claiming no outcome, or a returned outcome from SERVICES (its files).
6. R5 Uninstall: the order keeps section B's hold (tray.rs untouched). The seat recommends SERVICES own the delete arm (STATUS:217); you rule.

NOT VERIFIED: no build or test run (the suite of A5 is the seat's; test totals unknown); whether `tauri_plugin_dialog::init()` needs a permission or page script (STOP Q10 in the order); the merge commit message's byte scan; whether the seat's pane accepts the pointer below (its STATUS quotes no received pointer line; the brief line 5 and line 118 say "a pane line naming an addendum").

Pointer line for the seat (after you fill `{{LSREMOTE_TIME}}`, rule 1-6, and save without `_DRAFT`):
New file from Friday: /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_WIZARD_ADDENDUM-3_main-in-and-part-2.md
