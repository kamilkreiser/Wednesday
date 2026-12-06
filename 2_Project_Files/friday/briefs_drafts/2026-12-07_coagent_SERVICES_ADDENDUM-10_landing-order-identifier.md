ADDENDUM-10 to the SERVICES brief, from Friday, 2026-12-07. Seat SERVICES only. It changes NOTHING in your current round (ADDENDUM-8 and 9): finish that first. Then answer under "## ADDENDUM-10" in STATUS. It is short.

WHAT CHANGED OUTSIDE YOUR LANE. The owner ruled the app identifier this morning: `live.coagent.desktop` (card general-c2c-installer-app-identifier-1206 = a). A new seat, PACKAGING-2, changes `apps/desktop/src-tauri/tauri.conf.json` line 4 to that value. Friday has ruled that its part 1 LANDS ON MAIN BEFORE YOUR BRANCH DOES.

WHY IT TOUCHES YOU. Main holds a test your branch was cut before: `apps/desktop/src-tauri/tests/pk_identifier_one_place.rs`. It fails when the value of the conf's `identifier` appears in any file under `apps/desktop/` other than `src-tauri/tauri.conf.json`, `README.md` and `scripts/placeholder-identifier.txt`. Your branch carries the placeholder `org.example.coagent` in four test files (`git grep -c` at origin/services, by Friday: `sv_login_item.rs` 2, `sv_uninstall.rs` 1, `sv_one_stop_request.rs` 1, `sv_no_write_through_links.rs` 1). Merged over a conf that still holds the placeholder, that test goes red. Friday read the test's source at origin/main; nobody has run it on a merged tree.

WHAT YOU DO, in your merge-main round (which Friday orders after your fourth check, not before):
1. After merging main with the new identifier in it, run `pk_identifier_one_place` and say what it printed.
2. For each of those four test files, say whether the literal is only a label of the test's own, or stands for the real identifier. Where it stands for the real identifier, the test reads it from the conf (so the next rename costs nothing); where it is only a label, leave it. Do not write `live.coagent.desktop` into any file under `apps/desktop/`: that would turn the same test red.
3. `login::ENABLED` stays false until PACKAGING-2's part 1 is on main. Switched on while the conf held the placeholder, the first login item would be named after the placeholder and stranded by the rename (your `service/login.rs:9-10`, by the packaging drafter's reading, unverified by Friday).

If any of this contradicts your code, follow the code and say so with the line. Nothing here is a stop for the current round.
