BLOCKERS 0, FIXES 3, NOTES 7

Second reader, 2026-12-07 (git reads at 22:55:30 AEDT by `date`). Order read whole: `2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-2_landing-3f800cd.md` (57 lines, five placeholders untouched).

## FOR FRIDAY
No blocker. Every git fact in sections 1-3 re-read live and matches; section 3 can only fast-forward main to L or stop.
- FIX 1 (READ). Step 3's two STOP lines (after the push) say nothing about pushing again; steps 1 and 2 and the closing paragraph each say "no push" / "do not push again", but the closing paragraph covers only failures "not named above", and step 3's are named. Add the same "do not push again ..." clause there (REPLACE 1).
- FIX 2 (RAN). Section 4, card item: "Line 149 already names a card on main" reads as a precedent for a card ID. `hooks.nsh` line 149 (same text at M and at L) says "The owner's uninstall card was ruled a" and holds no id. The precedent that does exist is `BACKLOG.md` at M: 7 lines hold `general-c2c-` (REPLACE 2).
- FIX 3 (RAN/READ). Section 4, D-1 item: "Friday's two runs capture test output ... so neither log shows whether D-1 ran" is true, but it implies both runs run D-1. The app run tests only `apps/desktop/Cargo.toml`, a workspace whose one member is `src-tauri` (`members = ["src-tauri"]` at L, line 6), so `redirect_check` (D-1) runs only in the root run (REPLACE 3).

## REPLACE BLOCKS
Each OLD was counted with `/usr/bin/grep -c -F -f <file>` on the order as it is now: 1, 1, 1. None touches a placeholder.

### REPLACE 1 (step 3 STOPs: forbid a second push)
<<<OLD
`pc-uninstall-guard-2` not `L`: last line `STOP Q<n>: after the push pc-uninstall-guard-2 is <what it printed>, not 3266ab9; what now?`.
OLD>>>
<<<NEW
`pc-uninstall-guard-2` not `L`: last line `STOP Q<n>: after the push pc-uninstall-guard-2 is <what it printed>, not 3266ab9; what now?`. On either: do not push again, fetch, pull, rebase, merge, reset or force: wait for an order.
NEW>>>

### REPLACE 2 (line 149 holds no card id)
<<<OLD
Line 149 already names a card on main.
OLD>>>
<<<NEW
Line 149 (the same text at `M` and at `L`) names the owner's uninstall card but not its id; `BACKLOG.md` at `M` already holds card ids (7 lines hold `general-c2c-`).
NEW>>>

### REPLACE 3 (only the root run runs D-1)
<<<OLD
Friday's two runs capture test output (no `--nocapture`: `scripts/check.sh` line 13, `coagent_app_check.sh` line 63), so neither log shows whether D-1 ran or took its skip branch;
OLD>>>
<<<NEW
D-1 is in `redirect_check.rs`, which of Friday's two runs only the root run runs (the app run tests `apps/desktop/Cargo.toml`, whose workspace has the one member `src-tauri`: `coagent_app_check.sh` line 63), and the root run captures test output (no `--nocapture`: `scripts/check.sh` line 13), so neither log shows whether D-1 ran or took its skip branch;
NEW>>>

## NOTES
- N1 (RAN, 22:55). Neither check is finished: `/private/tmp/mc-g2a1.out` exists and is empty; `/private/tmp/ac-g2a1.out` does not exist yet (`/private/tmp/ac-g2a1.run.sh` does, and sets `APP_CHECK_SCOPE_ANY` as ruling 1 of the drafter's note asks, with `MERGE_CHECK_EXIT $?` appended). Its scope reason holds no backtick, so the fill's backtick-wrapping stays clean.
- N2 (READ). The fill checks that the time is HH:MM, nothing more. It does not confirm the ls-remote was made, or that it came after both checks ended. That rests on Friday (drafter's ruling 2).
- N3 (READ). The fill's date pattern `\d{4}-\d\d-\d\d \d\d:\d\d` accepts any day in each output's first line, not only 2026-12-07. Harmless here because the paths are fixed and the run is new.
- N4 (READ). Step 1's "You made a commit since your READY line" adds nothing beyond `rev-parse HEAD` = L. Harmless.
- N5 (REASONED). Section 4's "no independent check has read `L` or the merge" has no cite. It is consistent with verdict line 2 (head H) and with ADDENDUM-1 line 57 (Friday checks next). I did not list `m1_review/` for another gate file.
- N6 (READ). Drafter's NOT VERIFIED 6 (brief line 21, 0-based positions 161 and 171): no code line moved. Lines 1-154 and 158-204 are byte-equal BASE to H (verdict line 39), and `hooks.nsh` has one blob at H and L (RAN). So whatever held at fcfe303 still holds. At L, the YESNO box is 1-based 162 (0-based 161) and the KE box is 1-based 171 (0-based 170). Whether the stand-in wants 171 0-based is outside this order.
- N7 (RAN). The repo config has no `remote.origin.mirror`, no `remote.origin.push`, no `core.hooksPath`, and no non-sample file in `.git/hooks`. So step 2's explicit `<L>:refs/heads/main` push, with no `+` and no `--force`, can only fast-forward main, or be refused, or print "Everything up-to-date" (if main is already L, step 3 then passes). Branch protection on GitHub is unread (no `gh`).

## CHECKED
- A (RAN). `ls-remote origin main pc-uninstall-guard-2`: main `3f800cde…fa`, branch `3266ab97…5c`. `log -1 --format='%H %P %T' L`: L, H, M, tree `893bf2633381423eebe7029bdc68a54088f3e23e`. `merge-base --is-ancestor M L` rc 0. `diff --name-only M L`: the four paths, in the order's order. Numstat: 5/0, 71/7, 3/3, 15/0. `diff -U0 M L -- hooks.nsh`: the one hunk `@@ -155,3 +155,3 @@`. `rev-parse L:<f>` = `H:<f>` for all three files (`e7a1147a…`, `7ccf3cbd…`, `811fd074…`). `log M..L`: L, H, `adc15d9c…`. H's parent is `adc15d9c…`. Worktree: `rev-parse HEAD` = L, branch `pc-uninstall-guard-2`, `status --porcelain` 0 lines.
- B (READ + RAN config). The three steps, line by line. Every STOP line in steps 1-3 and the closing paragraph is `STOP Q<n>: …?` with a `?`: 12 `STOP Q` mentions; the `<what you saw>?` and `<what failed>; what now?` forms included. "No push" is stated for step 1 (line 35), step 2 (line 36) and the closing paragraph (line 39); for step 3 see FIX 1. STATUS holds no `stop q` (`grep -i` rc 1), so Q1 is right. Model `SERVICES_ADDENDUM-17` steps 2-3 have the same shape.
- C (READ). Brief lines 1, 11, 14-18, 33, 39, 54, 59, 93, 96, 101 and ADDENDUM-1 lines 1, 4-8, 14-16, 20, 21, 41, 51, 54, 57: every quote is verbatim and every line number is right. STATUS line 108 ("no fetch was made") is right. No forbidding line is left un-overtaken: the push to main is forbidden by brief 11/33/93 and ADDENDUM-1 7/21/51/57, and all are named. The widening is bound to "the ONE push in section 3 ... nothing else", and line 15 re-binds Your shell, Files, NOT IN SCOPE, W7, R2 and R5, so nothing is overtaken wider than needed. ADDENDUM-1 line 21's "Name no card or question id in anything you commit" is not restated, but this order makes no commit.
- D (READ, more than 15 lines). Verdict lines 1, 2, 11, 17, 24-28, 39, 40, 45-54, 56-117, 98, 136, 139-155, 161-162. READ file parts 4 and 7. STATUS lines 66, 108, 114-143 (138, 140, 141, 142, 134, 137). Brief 32, 39, 54, 59, 96. ADDENDUM-1 6, 8, 21, 41. At L (`git show`): `hooks.nsh` 149, 156, 168, 171; `pk_nsis_hooks.rs` 63, 65 (KL, KE); `scripts/check.sh` line 13 (`cargo test --workspace --locked`, no `--nocapture`); root `Cargo.toml` line 20 `exclude = ["spikes", "apps/desktop"]`; `apps/desktop/Cargo.toml` members `["src-tauri"]`. At fcfe303: `main.rs` 338-345 (the Timeout and Disconnected arms). Friday's `coagent_app_check.sh` lines 34, 59-72, 63 (no fmt, no clippy, no `--nocapture`, no makensis) and `coagent_merge_check.sh` line 29 (runs `scripts/check.sh`).
  Every sentence is true as written, except the two in FIX 2 and FIX 3, which are true but misleading. "Major 0" is a count by reading (the verdict has no Major). "Notes 10 (lines 143-153)" is right: L-5, CF-2, CF-3, CF-7, B-PB3, B-PB1, B-PB5, CF-4, CF-5, CF-1. Line 154's "Note (P-6 case)" says none arose.
  Absolute words: "no NSIS ... by you, by the check or by Friday" is backed by verdict 11/161, ADDENDUM-1 R5 and both Friday scripts as read. "only in that incremental seat run" is backed by app check 59-72 and root `Cargo.toml` line 20. "No owner has seen either box" is backed by verdict 158/161 and R5. "no independent check has read L" is unbacked (N5).
- E (RAN). A Python comparison of the two quoted strings in order line 54 with `git show L:…/hooks.nsh` lines 168 and 171: equal as bytes, 185 and 110 bytes. KL and KE at `pk_nsis_hooks.rs` 63 and 65 carry the same text (READ).
- F (READ + RAN on a copy). It accepts only a path ending `_PC-UNINSTALL-GUARD-2_ADDENDUM-2_landing-3f800cd.md` with no `_DRAFT`, and a valid HH:MM. The root output must be exactly 4 non-empty lines (head/want L, `check.sh exit 0`, `MERGE CHECK OK … L`, `MERGE_CHECK_EXIT 0`). The app output must be exactly 15 (the scope NOT ENFORCED form, the BACKLOG prefix at 425982 bytes, `app tests exit 0` with at least 1 ok line and 0 failed, four deny exit 0, `APP CHECK OK`, `MERGE_CHECK_EXIT 0`). Each placeholder must occur exactly once, and no `{{`/`}}` may remain. It writes in place. Runs in `/private/tmp/claude-501/s/232904857226/scratchpad/g2land2/`: time `25:00` refused; app output with a 16th line refused; outputs swapped refused; a good pair filled (rc 0, 0 `{{` left, only lines 21-23 changed); a second fill refused (placeholder found 0 times). The real order was not run on.
- G (RAN). The file name `2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-2_landing-3f800cd.md` and the pointer line (present once in `_FOR-FRIDAY.md`, line 28) hold none of the nine words (lower-cased substring test).

## NOT CHECKED
- The two check outputs (not finished), and so the filled text of section 2's lines 21-22.
- GitHub branch protection on main, and the seat's own shell or hooks beyond the repo `.git/config` and `.git/hooks`.
- Whether the PC stand-in's 0-based 171 is meant as the KE box (N6).
- Anything NSIS, makensis, Windows or the PC does with L.
- The `_DRAFT` beside the order, and the earlier second-reader files.
