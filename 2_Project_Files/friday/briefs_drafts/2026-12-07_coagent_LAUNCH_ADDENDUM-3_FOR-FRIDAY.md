FOR FRIDAY: the drafter's note on `2026-12-07_coagent_LAUNCH_ADDENDUM-3_settings-and-program-check_DRAFT.md`. Not for the seat.

## VERIFIED
- RAN `git ls-remote origin main launch` (23:00 AEDT): main `3f800cdefc9b9287e6bbd5dd44cbba045fde52fa`, launch `7fd47c55067e9c722a1b9ebb4e646cbd2f2830e0`. Both match your figures.
- RAN: `merge-base M H2` is `M`; `diff --name-only M...H2` gives 31 paths, `launch/settings.rs` among them; the numstat against M of the files the order touches.
- RAN, the order's controls at H2: `page_ask(` occurs in 6 lines of `commands.rs` (also 6 at M). `.call(` / `.ask(` / `Client::new` under `launch/` match one line, `mod.rs:143`. `serde_json` / `settings.json` under `launch/` match 7 lines, all in `settings.rs`. `settings::read` under `src/` matches `service/mod.rs:720` only.
- RAN: `df -g` shows `/private/tmp` with 27 GiB available and `/Volumes/Laptop-DEV` with 19.
- RAN: STATUS has no Q7/Q8, case-insensitive (control: "Q6" counts 3), so the next free stop number is Q7.
- READ whole, or at the lines cited: the brief, ADDENDUM-1 and -2, and STATUS 100-129 and 280-473. At H2: `launch/settings.rs`, `launch/mod.rs`, `commands.rs`, `ln_settings_view`, `ln_program_state`, and parts of `ln_check_states`, `ln_mac_start_standin` and `ln_support`. At M: `settings.rs`, `service/mod.rs` 1-420, 575-745 and 1780, `state.rs` 1-100, `settings_file.rs` 1-40, `record.rs` 132-159, `sv_stranger_never_running.rs` 700-910, `sv_support` 76-192, and `as_daemon` 60-115.

## NOT VERIFIED
- Nothing was built or run. I did not check that `page_ask` behaves the same inside `tauri::async_runtime::spawn_blocking`; the order uses `off_thread` to avoid depending on that.
- That `mod sv_support;`, `mod as_daemon;` and `mod ln_support;` compile together in one test file.
- That main's writer accepts `ln_support`'s `<CoAgent>` folder. The renderer makes folders 0700 (`plugin/write.rs:56`), but I did not confirm that this applies to the parent folder. The order STOPs if the writer refuses.
- That serde refuses `null` or a missing field for `OnDisk`'s `String` fields. This is general knowledge, and the seat's `ln_settings_view` row checks it.

## RULINGS for you (each is also in the draft with a bracket note)
1. **R2: the lane takes main's refusals as they are.** The lane's reader at H2 (`launch/settings.rs:91-134`) ignores unknown keys, accepts a missing or null field, allows 65536 bytes, and has no mode, owner or path rules. Main's reader (`settings.rs:103-109`, `:135-186`, `:213`, `:225-230`, `:242-245` at M) refuses each of these. I found nothing that main accepts and the lane refuses. **Recommend: confirm.** The daemon refuses the same file (`service/mod.rs:720-726`, NeedSettings), so a window would be blocked anyway.
2. **R3: `workspace` null or absent.** At H2 this shows the screen-3 line (`launch/mod.rs:319-320`). Under main's reader it is `NotTheFormat`. **Recommend: confirm.** Only "no file" shows the screen-3 line, and main's `encode` never writes null.
3. **R4: a work folder that is a link.** The brief's RULING 7 part 2 says links are followed (`mod.rs:322` uses `metadata`). Main's daemon refuses a link (`service/mod.rs:728-735`, "the gate matches the literal path"). **Recommend: refuse it on both systems, with the existing sentence.** On the Mac a window opened through the link could run in a folder whose literal path is not the daemon's `--workspace`.
4. **R5: route the check through `commands.rs`, not by passing `&Service` into `launch/`.** `page_ask` uses `blocking_lock` (`:331`), and `Ask for Client` calls `block_on` (`:58-68`), so it has to run off the async task. `commands.rs` already does this with `off_thread`. **Recommend R5 as drafted.** `launch/` then holds no client at all.
5. **R6: the "not ours" words.** The draft uses `Line::RunningOutsideUnchecked.text()` verbatim (`state.rs:74`). It ends "…and Start session is refused until it is gone", which is slightly off-topic on the Start Claude panel. The alternative is a new LAUNCH sentence, which is yours or the owner's to write. **Recommend: verbatim now.** A words lane can reword it later in one place.
6. **R7: widening `sv_page_commands_ask_through_the_check`.** The test reads only `commands.rs` and `tray.rs` (`:845-868`, `:870-875`) and pins "Seven red controls". Widening it means editing SERVICES' file, which is outside LAUNCH's owned list (brief line 211). **Recommend: do not widen; put the same rule, with 3 red controls, in `ln_program_state`.** The independent check reads both.
7. **R8: `ln_settings_view` is kept by name and rewritten** around `gather` and main's reader. The alternative is retiring it in favour of SERVICES' `sv_settings`. **Recommend: keep.** The 13-test table stays stable, and it is the only test of LAUNCH's own mapping and the R4 rule.
8. **R9: `ln_program_state` uses `sv_support`, under `<scratch>/sv/`.** This departs from brief line 202's `<scratch>/ln/`. **Recommend: confirm.** Building an "ours" daemon needs `Service::start` with settings, which `sv_support::Run` already does (`:96-161`).

## Surprises in the code
- `ln_support`'s `Setup` writes `{"workspace": …}` with `fs::write` (`ln_support/mod.rs:245-255`). Under main's reader on the Mac that file is both `NotTheFormat` and `WrongMode`, so every Setup-based start row (`ln_check_states`, `ln_mac_start_standin`) would go red unless the writer changes in the same commit.
- `ln_mac_start_standin.rs:204` pins the literal `crate::launch::start(&client).await`, so R4/R5 breaks it.
- Main's `check_workspace` has no control-character rule (`settings.rs:135-165`). LAUNCH's `has_control` refusal must stay, and the order keeps it.
- After R5, a LAUNCH check that meets a foreign daemon for the first time sets the tray line and writes one app.log line (`service/mod.rs:353-355`). This is consistent with main, but new for LAUNCH.
- Your cite "sv test lines 857-875" spans the comment-cut loop and the test's head. The whole test is `:870-897` and `page_check` is `:845-868`. The order cites those.
- Disk: the order builds a fresh `B/root-a3` as you asked. `crates/` is tree-equal at M and H2, so reusing `B/root-a2/debug` would save one root build if `/private/tmp` gets tight. I did not measure how much space that build takes.
