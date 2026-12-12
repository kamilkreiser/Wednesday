# APP-NOTES ADDENDUM-2: drafter notes (2026-12-12)

Candidate: `B/2026-12-12_coagent_APP-NOTES_ADDENDUM-2_base-1d4f136_candidate_UNREAD-BY-FRIDAY.md`. R = the repository, OLD = `d3f9f3f…`, NEW = `1d4f136…`. Every git call used `git -C R` with read verbs only. No fetch, no status, no worktree read.

## Commands run (one line each)
1. Read the brief whole (313 lines), ADDENDUM-1 whole (333 lines), and LINK-UI ADDENDUM-2 (the form).
2. `rev-list --count OLD..NEW` gave 32. `merge-base --is-ancestor OLD NEW` gave ANCESTOR. `diff --stat OLD NEW` gave 59 files.
3. `log --format='%h %p %s' OLD..NEW` (32 commits), then `diff --name-status OLD NEW -- apps/desktop`.
4. `diff --stat OLD NEW --` over the service, launch, claude.js, sv_support, ln_support, settings, tray, plugin, windows, pk_nsis_hooks, tauri.conf, record, engine.rs and M0-OUTCOMES paths: empty. The control, README plus lib.rs, gave 2 files.
5. `cat-file -t NEW:<path>` for 14 of those paths: all blobs (so the empty diff was not a wrong path). Then `ls-tree NEW tests/` to list the sv_ and ln_ tests.
6. `diff OLD NEW -- apps/desktop/README.md` (3 hunks, all from 00e5f63). `log OLD..NEW -- README.md` gave 00e5f63 only.
7. `grep -n` of README phrases at OLD and at NEW, then `show NEW:README.md` for lines 9-22, 36-39, 48-51, 72-75, 88-94 and 98-131 (and later 56-64). `grep -o -c 'never sent anything'` on NEW line 74 gave 1.
8. `diff OLD NEW -- lib.rs`, then `show NEW:lib.rs` lines 20-60.
9. `grep -n` in `commands.rs` for cmd_claude_check, cmd_start_claude, reload, launch::start/check and uninstall, at OLD, at 00e5f63 and at NEW.
10. `grep -n` for settings::check, settings_file::write and work_folder_part_of in setup/, wz_folders and tray, at 00e5f63 and at NEW. `diff --stat 00e5f63 NEW` over setup, wz_words, wz_folders, README and commands.
11. `diff 00e5f63 NEW -- wz_words.rs` (one line, LINK-UI's array), then `show NEW:wz_words.rs` lines 334-370.
12. `show OLD:as_client_has_six_commands.rs` lines 140-156 and `diff -U1 OLD NEW` on that file. Then `grep -n` of the scan's lines at OLD, at 71a85fc and at NEW.
13. `show NEW:as_short_code_is_inert.rs` lines 1-45, 228-275 and 280-290. `grep -n` for the rules. The OLD lines 138-172 and NEW lines 290-324 went to the scratchpad and through `diff`: only the "(a) " comment prefixes and the tail differ.
14. `grep -n` for n-3, pairing_ended and "ended" over as_ipc, service, client.rs, views.rs and the daemon. Then `show NEW:service/session.rs` lines 85-130 and `show NEW:engine.rs` lines 2445-2468.
15. `grep -n` at OLD and at NEW for callers of uninstall::run, settings_file::write, .reload(), addon::at_start and work_folder_part_of.
16. `log --name-only OLD..NEW` over the cited and relevant files (section "Commits" below).
17. `diff --numstat OLD NEW -- BACKLOG.md` gave 179 / 0. `diff -U0` lines 1-45, plus a grep of the added lines for lane words.
18. `ls B | grep` for the five open lanes' briefs. `grep -o -c 'apps/desktop'` in five of them; `grep -n` in DAEMON-LEFTOVERS and KNOWN-TOOLS.
19. `grep -n -o '(service|launch)::…'` over setup/, link.rs, commands.rs, wz_* and lk_*. `grep` for WorkFolderMissing, TRUST_TEXT and the words constants in the merged code; control: `state.rs` gave 3.
20. `grep -n` in the wz_, lk_ and as_ tests for reads of `src-tauri/src/service|launch`, `ui/claude.js` and README. Then `show NEW:lk_page.rs` lines 165-200 and `NEW:lk_words.rs` lines 55-150.
21. Wrote `B/_scratch_APP-NOTES_cited_files.txt` (47 cited paths). `xargs ls-tree --name-only` gave 44 present at OLD and 47 at NEW. `xargs diff --name-status OLD NEW` gave 10 files (7 M, 3 A).
22. `grep` for COAGENT_TEST_NODE and "node" in the tests at NEW.
23. `show --stat c816a20` and `show --stat 23b11ba`. `grep` for `mod sv_support|ln_support` outside sv_/ln_ at OLD (0) and at NEW (3, the control for the OLD zero). `grep` of how those 3 use sv_support.
24. `show NEW:BACKLOG.md | wc -l` gave 2446, and OLD gave 2267.
25. The addendum: `wc -l`, plus `grep -o -c` of the token (1).

## Counts
- **same:** every citation into 37 files whose blob is unchanged from OLD to NEW (step 21). Also README `:11-14`, `:18-21`, `:38`, `:50`; the existing lines of `BACKLOG.md`; and `as_handler_list_is_closed` by name.
- **moved:** 14. README gives 10 (`:73`, `:90-92`, `:99-101`, `:103-116`, `:109`, `:112-115`, `:118`, `:122-126`, ADDENDUM-1's `:104` and `:110`). The other 4 are `commands.rs:184-192` and `:196-204`, `as_client_has_six_commands.rs:144-154`, and `as_short_code_is_inert.rs:138-151`.
- **CHANGED:** 7 table rows: WIZARD's README lines, `commands.rs:248`, `lib.rs:27-40`, `lib.rs` at_start, `setup/folders.rs:111-112`, `wz_words` pins, `wz_folders:92-93`. These rest on CHANGED facts, answered by R-4 to R-9, R-17 to R-20.
- **Build items, rows and assumptions affected:**
  - No build item's code place moved: service, launch and claude.js are byte-equal.
  - Design assumptions that no longer hold:
    - W1, brief line 159: no product writes settings.
    - ADDENDUM-1 B1: no lockout.
    - A3's reason, which is record only.
  - S1's and W3's "unreachable in the product" is now false. That changes no row.
  - Section 5's pins now run at the head.
  - New pins reach OWNED files: `as_short_code_is_inert` (b) and (g), `lk_page:180`, `lk_words`, and 3 forbidden tests that compile `sv_support`.
  - The suite now needs `node`.
  - S9 has new false README sentences.
  - No item of the lane is DONE on NEW by a merged lane: no OWNED file changed.

## Commits of the 32 that touch a cited or edited file (sha7, subject, files)
- 1d4f136 BACKLOG: open entries from the second independent check: BACKLOG.md
- 00afbf1 BACKLOG: open entries from the second LINK-UI check: BACKLOG.md
- ec3e8ac RELAY-NOTES: BACKLOG, the fix round: BACKLOG.md
- 82c0fc5 RELAY-NOTES: BACKLOG, the letter-case tests: BACKLOG.md
- ab868f0 RELAY-NOTES: BACKLOG resolutions for the six G22 entries: BACKLOG.md
- 87eae0c PAIR-HARDEN: CRYPTO-GLUE G-5, G-7…; BACKLOG notes appended: BACKLOG.md
- 6afbe28 LINK-UI: BACKLOG quote corrected: BACKLOG.md
- bda5b6a LINK-UI: BACKLOG the long line's Linked placeholder: BACKLOG.md
- aa27664 LINK-UI fix round: the countdown race…: BACKLOG.md, as_ipc_against_a_real_daemon.rs, as_short_code_is_inert.rs
- 179f738 LINK-UI fix round: the routes test prints (A) and (B): as_short_code_is_inert.rs
- 98da940 LINK-UI: rustfmt; the join_code arm written out: as_ipc…, as_short_code_is_inert.rs
- 13c431e LINK-UI: screen 6 links by the short code: BACKLOG.md, commands.rs, lib.rs, as_client_has_six_commands.rs, as_handler_list_is_closed.rs, as_ipc…, as_short_code_is_inert.rs, wz_words.rs
- 82617ae WIZARD: the start step survives a panic of the add-on step: lib.rs, setup/addon.rs, setup/words.rs
- 00e5f63 WIZARD part 2: BACKLOG.md, README.md, commands.rs, lib.rs, setup/{addon,folders,mod,words}.rs, as_client…, as_handler…, wz_folders.rs, wz_words.rs
- d1fa16e WIZARD early part: lib.rs, setup/{addon,mod,words}.rs, wz_words.rs
- c816a20 LINK-UI: one dead_code allowance for sv_support: as_join_blob_not_logged.rs. It compiles OWNED `sv_support`, so it is listed.
- Merges 0ab4c22, 14a0cd6 and 4e95348 show no first-parent file list in `log`. Not inspected separately.

## Outcome walk (brief plus ADDENDUM-1 plus ADDENDUM-2)
1. All citations as sections 2 and 3: R-13, "If a line reads as … not a STOP". One sentence applies.
2. A moved line in the table: the same R-13 sentence. One applies.
3. A listed CHANGED line: R-13, "a CHANGED row is answered by the R-sentence the table names". One applies.
4. A CHANGED or moved line not listed: R-13, "If a line reads otherwise, that is `STOP Q1`". Brief line 217 was rewritten in R-13 so it does not also apply. One applies.
5. origin main is not NEW at the seat's FIRST step: section 1, second bullet. Brief line 7 is replaced by R-1, so only one applies.
6. Main moves after the worktree exists: F2 as R-15. One applies.

Residual: section 1 and R-13 both use the label Q1. That matches the brief, where Q1 covers both the base and CHANGED lines; brief line 219's "Q1 once" bound applies to the pair. Not a two-sentence clash.

## NOT checked, and why
- The verdict, STATUS and Friday-side brief files the documents cite (`V/gate_*`, `STATUS_*`, `B/…WIZARD_brief.md:74/:87`, `B/…LAUNCH_brief.md:205`, the WZ-A4 fix order, ADDENDUM-10/17): they are outside R, so main's movement cannot change them.
- The two second-reader findings files: not needed. Every citation was re-read in R.
- `as_handler_list_is_closed.rs` content beyond its diff stat (16 lines, from 13c431e and 00e5f63).
- `views.rs` (4 lines changed), `index.html` and `app.js` diffs: not cited, and FORBIDDEN.
- Whether the current OWNED files already pass rules (b) and (g): assumed from LINK-UI's GO at its head [DR], not run.
- `lk_words.rs` Kind::Answer table contents: what exact texts are barred from `claude.js` was not read.
- The single-instance, PAIR-HARDEN and RELAY-NOTES crate changes: outside apps/desktop and not cited.
- The five open lanes' briefs beyond an `apps/desktop` grep (DAEMON-LEFTOVERS and KNOWN-TOOLS mention app files only as read or "outside this lane"). Their worktrees were not read, by rule.
- No build or test was run.
- Scratch: `B/_scratch_APP-NOTES_cited_files.txt` is left in B (47 lines of paths). The shell rules forbid removal verbs.

## Questions for Friday (each with the drafter's recommendation)
1. W1's and B1's "no product writes settings, so no lockout" premise is gone: WIZARD's Save writes settings with only `settings::check`. Keep the rule on the start paths only and accept "Save accepts, start refuses, words send the owner to screen 3" until a WIZARD round? **Recommend yes**, as R-6 and R-17 are drafted. Holding W1 and B1 would leave the launch file's L-m3 refusing in the window instead.
2. Widen S9 to `README.md:11-21` whole, so the short-code and wizard-words sentences made false by LINK-UI and WIZARD are corrected here (R-20)? **Recommend yes**: the README is OWNED, it is words only, and no other lane owns it now.
3. Should the lane add its own README sentence after WIZARD's `:119-120` saying the `lk_` page tests need `node`, leaving WIZARD's lines untouched? **Recommend yes.**
4. LINK-UI's BACKLOG entry on the PC's "Session: on" tray line lies in OWNED `service/mod.rs`. Keep it out of this lane (R-21)? **Recommend out**: it is SERVICES' PC-line rule, and the brief's list is closed.
5. Three forbidden tests (`as_join_blob_not_logged`, `lk_invite_view`, `lk_join_words`) compile OWNED `sv_support`. Is "keep names and signatures, and STOP if one of them needs editing" the right binding? **Recommend yes.**
6. Rules (b) and (g) of `as_short_code_is_inert` and `lk_page:180` now constrain words in OWNED code and comments. Is stating them as pins (R-9) enough, with no ruling needed? **Recommend yes.**
7. The scope check's control range stays `OLD...00e5f63`, which is still valid. Or should it become `OLD...NEW`? **Recommend keep**: it is already in the brief and prints WIZARD's names.
8. The as_ipc n-3 ruling: R-9 tells the seat to assert nothing of the `end` answer but `ended`. **Recommend keep.** It matches `session.rs:124-127` and does not contradict the ruling.
