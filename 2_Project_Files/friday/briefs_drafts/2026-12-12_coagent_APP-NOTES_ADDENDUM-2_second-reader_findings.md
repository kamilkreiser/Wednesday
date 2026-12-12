# APP-NOTES ADDENDUM-2: second reader's findings (2026-12-12)

Read whole: the candidate (100 lines), the drafter's notes (98), the brief (313), ADDENDUM-1 (333). Repository read with `git -C R` read verbs only (show, diff, log, grep, ls-tree, rev-parse, cat-file, rev-list, merge-base, `ls-remote origin main|app-notes|wizard`). No fetch, no status, no worktree read, no build or test. `ls-remote origin main` printed NEW [RAN].

FINAL: `B/2026-12-12_coagent_APP-NOTES_ADDENDUM-2_base-1d4f136_FINAL_UNREAD-BY-FRIDAY.md`, 70 lines (long lines), token once, Q1 marker once [RAN `wc -l`, `grep -o -c`].

## Majors (3)
- **M1. Premise (i)'s consequences were understated (R-6/R-17).** [RAN] `setup/folders.rs:100-115`, `service/mod.rs:1486-1525`, `setup/words.rs:25`, `:110-111`. On the Mac, Save with no session live makes `reload` stop the held program and the refused start leaves it stopped (in a session: at End). And two WIZARD sentences the owner reads become untrue for a refused folder (`SETTINGS_SAVED`, `MAC_RUNS_WHILE_OPEN`), which the lane cannot edit. Also, screen 6 now shows Start session's refusal (`link.rs` `invite_press` propagates `start()?`). The candidate named none of this. FINAL: the Q1 paragraph states it and has the seat write a STATUS row and a MERGE-IN NOTE line; no new owner words.
- **M2. A premise the drafter did not name: FORBIDDEN product code now calls OWNED items.** [RAN `git grep` at NEW] The brief assumes only `tray.rs`/`commands.rs`/`lib.rs` reach `service`/`launch`. At NEW, `setup/folders.rs:112` calls `service::settings_file::write_on`; `setup/**` and `link.rs:233` read `service::BETWEEN`, `daemon::pc_args`, `login::ENABLED`, `relay::PORT`; `commands.rs:189-300` adds `reload`, `layout`, `session_start` callers. A rename or signature change there needs a FORBIDDEN edit. FINAL: section 5 pin line.
- **M3. The three forbidden tests that compile `sv_support` DRIVE a real Mac `Service`, not only compile it.** [RAN] `lk_invite_view.rs:200-237`, `as_join_blob_not_logged.rs:185-192`, `lk_join_words.rs:316-350`. So W1 (Start session 8a), S1 and U1 behaviour reach FORBIDDEN tests, and "keep names and signatures" was not enough. Their work folder is `<run>/ws`, a sibling of the throwaway home (`sv_support/mod.rs:96-100`), so W1 should pass it [DR]. FINAL: the pin says keep them green, and the pin-trip rule covers it.

## Minors (9)
- m1. No rule said what to do when the new pins trip (b/g/c, `lk_page`, `lk_words`). B line 206 would make every one a STOP, even a word the seat can change. FINAL: one rule. Change your own text if that cures it; STOP Q<n> if the ordered item, or the pinning file, would have to change. It replaces B line 206's sentence and leaves B line 166 and A1 section 7 for existing `sv_`/`ln_` rows.
- m2. With `node` absent, no sentence applied ("Have node"). FINAL: `STOP Q<n>`, install nothing, skip nothing.
- m3. Pins missed: `as_short_code_is_inert` rule (c) (four storage words in any `ui/` file, so `claude.js` too); the `.disabled = false` rule; `lk_page.rs:148-162`, which runs `claude.js` in one node context with the three other scripts. Also, (g) and most of (b) already held at OLD (`:107-127`); only `address-entry` and (c) are new. FINAL lists all of them as pins.
- m4. Only `lk_page` (not "the `lk_` page tests") needs node [RAN: only `wz_page` and `lk_page` call the harness]. Corrected in R-12 and R-20.
- m5. `README.md:3-4` "the wizard's seven screens as placeholders" is also false at NEW. FINAL puts it in R-20; strike it if Friday's ruling 2 means `:11-21` only.
- m6. R-19 left out OWNER-PIPE-D and MEASURE-3. By their briefs' partitions (OWNER-PIPE-D "nothing in `apps/**`", line 24; MEASURE-3 `spikes/**` only, per OWNER-PIPE-D line 221), neither edits a file this lane edits. FINAL: R-19 covers "open and alongside lanes".
- m7. The F1 forbidden check's control range was left unnamed. FINAL: `OLD...NEW`, which prints WIZARD's and LINK-UI's names.
- m8. R-10 cited only rule (a)(i) (`:290-303`). Brief line 207's "no lookup but `$`" is (a)(ii) at `:305-321`. FINAL: `:290-321`.
- m9. Friday's commission says Save writes "Claude Code's settings". It writes CoAgent's own `<CoAgent>/settings.json` (`settings_file::write_on`). Brief line 215's STOP for Claude Code's settings is not touched. The FINAL says this in so many words.

## Re-made classifications (check a) [RAN]
- All 14 moved agree. README: a +1 shift for OLD lines 60-117 and +4 from OLD 118 (hunks `-41,8 +41,8`, `-56,8 +56,9`, `-115,6 +116,9`). `commands.rs` +1. `as_client_has_six_commands` +9 (`:149-151` to `:158-160`). `as_short_code_is_inert` OLD `:138-151` (same blob at `71a85fc`) to NEW `:290-303`.
- All 7 CHANGED agree (`lib.rs:32-51` = 18 entries; `:57` at_start; `commands.rs:249` reload; `setup/folders.rs:111-112`; `wz_words.rs` 338-339/347-348/365-368 and `wz_folders.rs:92-93` identical to `00e5f63` except one `wz_words` line elsewhere).
- Sample of 13 `same`, from edited files: blob ids equal at OLD and NEW for `service/{mod,state,uninstall,daemon}.rs`, `launch/{mod,plan,words}.rs`, `claude.js`, `ln_mac_script.rs`, `ln_check_states.rs`, `sv_uninstall.rs`, `hooks.nsh`, `pk_nsis_hooks.rs`. The README blob differs, as the control. Lines read at NEW: `mod.rs:623-625`, `:1040-1042`, `:465`, `state.rs:99-100`, `launch/mod.rs:734-738`, `plan.rs:258-260`, `ln_mac_script.rs:69`, `uninstall.rs:123`, `hooks.nsh:168`, `pk_nsis_hooks.rs:63`, `words.rs:24`. All as cited.
- No disagreement. BACKLOG: 179/0, 2267 to 2446, one hunk `-2267,0 +2268,179`.

## Other checks
- Q7: the control range `OLD...00e5f63` (merge-base = OLD) prints 25 names through the scope filter, including `setup/*` and `wz_*` [RAN]. KEEP is safe.
- Q8: n-3 at NEW already asserts `{"ended": false}` (`as_ipc…:220-226`). `ended` is false before DAEMON-LEFTOVERS lands and false after it. The service reads only `ended == true` (`session.rs:125`), and the restart arm runs on any `Ok` (`mod.rs:1446-1471`). KEEP is safe. The FINAL also bars comparing the whole answer.
- Q3: `apps/desktop/README.md` is OWNED (brief section 3), so the sentence is kept.
- Files the lane CREATES: no `service/` module beyond the nine listed at NEW, no `ln_mac_names.rs`, no `app-notes` on origin (control: `wizard` printed), no `STATUS_APP_NOTES.md` [RAN].
- `uninstall::run` callers, `.reload()` callers (commands.rs:249 plus sv_ tests), and `work_folder_part_of` callers (`ln_check_states.rs:95`, `wz_folders.rs:92`) were read at NEW. W2 is still unbuilt (`folders_ok` 0 in `setup/`; control `record.rs` 4).
- The widened `WorkFolderMissing` text is pinned by no `wz_`/`lk_`/`as_` test (search hits only `setup/words.rs` and `wz_words.rs:366`, which acts as the control).

## Could NOT check
- Whether the current OWNED files already pass rules (b), (c) and (g) (no test run).
- `link::WORDS`'s Answer lines, for `lk_words`.
- Whether the macOS picker can return a path that B1 refuses (A1 already lists it as NOT ESTABLISHED).
- Whether WIZARD's `SETTINGS_SAVED` and `MAC_RUNS_WHILE_OPEN` are owner-ruled texts.
- The open lanes' later addenda, beyond DAEMON-LEFTOVERS ADDENDUM-6's grep lines.
- Merges 0ab4c22, 14a0cd6, 4e95348.
- Any build or test.

## What I changed from the candidate
Every Major and Minor above. I also compressed section 2 and the table (the README rows merged into two rows with every mapping kept), and folded R-14, R-15 and R-16 into section 1's general rule. I named the 25-line control result and added the lanes paragraph. R-12 gets the node STOP, and R-13 keeps the candidate's wording. Length went from 100 lines to 70.

## Questions for Friday (recommended answer)
1. Q1: rule the safe default, option A of the decision note, as the FINAL writes it. **Recommend yes.**
2. Keep `README.md:3-4` in S9 (R-20)? It is words only and in an OWNED file. **Recommend yes.**
3. Do WIZARD's `SETTINGS_SAVED` and `MAC_RUNS_WHILE_OPEN` need an owner card for WIZARD's next round, once Save calls W1's rule? **Recommend: Friday checks whether they are owner-ruled; nothing for this lane.**
4. Is F1's forbidden-check control `OLD...NEW` acceptable? **Recommend yes.**

Scratch left in B (no removal verbs): `_scratch_AN2-reader_pat1.txt`, `_pat2.txt`, `_pat3.txt`, `_scope.txt`.
