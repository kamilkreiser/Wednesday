FOR FRIDAY: the QA-WIZARD pair (drafter's note, 2026-12-08). Nothing written in briefs_drafts; nothing built, no cargo, no fetch.

## What I verified, and how (read verbs only, in the repo; ls-remote once)
- `git ls-remote origin wizard main` at 14:34:41: wizard `00e5f630…`, main `d3f9f3fc…` (as you read them). `cat-file -t 00e5f63` = commit (the check can `git archive` it without a fetch).
- `git log --first-parent 71a85fc..00e5f63`: 23b11ba, d1fa16e, 4e95348 (merge, parents d1fa16e d3f9f3f), 00e5f63. `merge-base d3f9f3f 00e5f63` = d3f9f3f, so `diff M...H` = `diff M H`.
- Merge 4e95348: tree 640c7aee (as ordered); `show --remerge-diff` and `show --cc` show only `+pub mod setup;` in lib.rs; message holds the two `# Conflicts:` lines.
- Scope M...H: 27 paths; the brief's owned pattern 0 lines (control 6358137...8f2ead0: 31); forbidden set 0; tray.rs untouched; part 2 changes no Cargo file, lock or notices.
- README "Build and test" at H: section `:96`, code block `:104-117`; root `scripts/env.sh` needs `COAGENT_TOOLS` in a copy; `<proj>/tools/cargo/bin` holds cargo, cargo-deny, clippy, rustfmt; node at `/opt/homebrew/bin/node`.
- Product diff read whole (lib.rs, commands.rs tail, setup/*, setup.js, index.html, as_* hunks, README, views.rs, BACKLOG); tests wz_start, wz_dialog_unreachable, wz_support/page.js read; tauri-2.13.0 `webview/mod.rs:2200-2265` read in the registry; `tauri` has a `test = []` feature.
- `/private/tmp/qwz-00e5f63` absent; `gate_WIZARD_verdict.md`, `gate_wizard_tests/`, `STATUS_QA_WIZARD.md` absent. df: /private/tmp 137 GiB free, /Volumes/Laptop-DEV 19 GiB (99%).
- Every line number in the AFTER-BLIND §4 re-checked at H by `grep -n` (six corrected before saving).

## Rulings you must give (my proposal first)
1. **Time** (brief RULED 8): 2.5 hours. A full lane check with early part included, about 7 builds (root, suite, harness, up to six mutants with empty targets). Alternative: 4 hours as QA-LAUNCH-2 had.
2. **Mutants** (RULED 5): six, each its own empty target. Alternative: four (drop MW-2 and MW-6) to save about 20 minutes of builds.
3. **The deny loop** (RULED 4): run, offline (`CARGO_NET_OFFLINE=true`). This lane added five crates, so the licence check matters. QA-LAUNCH-4 forbade the loop; that delta changed no dependency. If cargo-deny needs the network offline, the check reports it rather than going online.
4. **A stat-only record of the owner's real CoAgent folder around the suite** (RULED 6): inode, mtime and size of the folder and its direct names, before and after (T); never contents. Reason: the suite runs with his real HOME, and the add-on step reads the process's HOME. I found no lane test that reaches it (`git grep`), but no one has shown the suite leaves that folder alone. Alternative: no record (then it goes under NOT checked). This is closest to the owner's data; your call.
5. **The optional Tauri mock-runtime run** in (G): allowed only in the check's own copy, with no Cargo.lock change and no window. Alternative: READ only.
6. **AFTER-BLIND RULED 7, a page-typed work folder.** `cmd_setup_save` takes the folder as page text, and SERVICES' `check` accepts the home, `~/.claude`-shaped folders and CoAgent's own folder. Proposal: a finding against the lane only if its code makes this worse than `check` allows; otherwise a Note to you. You may prefer to grade it outright (the brief promised the picker).
7. **AFTER-BLIND RULED 3, word grading.** Only sentences the page shows can be NO GO (N6, at most 3); docs, commits and STATUS are Minors. This is QA-LAUNCH-4's pattern widened to five screens.
8. **AFTER-BLIND RULED 4:** the global dialog API on every page is accepted; NO GO only if a page call is answered. This restates your ADDENDUM-3 acceptance as a grading line. Confirm.
9. **Blind part includes the tests** (brief RULED 3). LAUNCH-4 hid the test delta; here the tests are what is under attack. Alternative: hide `tests/` until after the blind list.
10. Fill `{{LSREMOTE_TIME}}` (twice in the brief) with your own `ls-remote` time; re-check that wizard is still `00e5f63` and main `d3f9f3f`.

## NOT VERIFIED (by me)
- Any build, test, figure or timing. The lane's 64 / 130 / 0 and its mutant results are its claims only.
- How Tauri builds `invoke.acl` from the capability files (authority.rs / resolved.rs). I read only the rejection in `webview/mod.rs`.
- Whether Tauri's mock runtime can load the app's capability files, and whether it builds offline.
- Whether `cargo deny check licenses` runs offline.
- What LAUNCH does when the saved work folder differs from the one the running program guards (the [DR] on Save during a session).
- The renderer's panic sites below `addon::run_with`.
- `wz_words_on_the_page`, `wz_folders` and `wz_writes_confined` bodies (not read).
- The SERVICES `session_end` order behind the End confirm sentences.
- That the needles of `<bl2>` cell (N) fit this lane: forms reused, not re-read for fit.
