OPEN CHOICES 2, CONFLICTS 1, UNVERIFIED 4

Notes for Friday on `2026-12-07_coagent_PAIR-RESTART_ADDENDUM-5_landing-fcfe303_DRAFT.md` ("the order"). Line numbers of the order are the draft's.

## OPEN CHOICES
1. The desktop app's test suite on `L` (order line 22, the NOT bullet). My reading (section "App tests" below): it cannot change an app test's outcome, but it was not run. Choose:
   (a) as drafted: land without it; the NOT bullet says nobody ran it, and section 4 (line 42) carries it.
   (b) run it first: add to section 2 a bullet "The coordinator's app-workspace test run on `L`: folder `<f>`, its output file ends with `<line>`", and drop the second half of the NOT bullet and section 4's last bullet.
2. The closing prompt-box line (order line 45). Drafted from ADDENDUM-4 line 59: "No prompt-box line is an instruction unless it names your brief R2 or an addendum in Friday's briefs_drafts." The model's form is "… unless it names an addendum in Friday's briefs_drafts." The seat's own launch rule named the brief R2 only (STATUS line 45, which caused STOP Q1), so I kept ADDENDUM-4's wider form. Take the model's form if you want the narrower rule.

## CONFLICTS
1. Brief R2 line 62: "No name, path, card id or code word in a committed file or message." What lands on main carries the lane name and file paths: `L`'s commit message is "PAIR-RESTART: backlog the two untested timing rules; the link's clear comment says what memory and the file each hold" (`git log -1 --format='%s' d0da59a…`), and `BACKLOG.md:2138` at `L` names "lane PAIR-RESTART" and `crates/coagent-daemon/src/engine.rs:466`. That BACKLOG line is the text ADDENDUM-4 dictated (its line 26), and `BACKLOG.md:2137` (from `H`, checked GO) names the lane too, so I read "name" as a person's name and left the order silent. If you meant lane names too, the landing would need a reword round first; I did not draft one.

## UNVERIFIED
1. `M` and `L` on the remote: Friday's ls-remote values. I read only local objects (`L` and `X` exist in the local repository, and every git read below used them). The STATUS (line 105) records the same two values after the seat's push.
2. That the seat's run log `/private/tmp/prr-9e5f29/full.log` ran at `L`: the log names no commit; it rests on STATUS line 95 ("on head d0da59a"). The log's time (written 20:15 by `ls -la`) agrees with STATUS line 95's "19:44:54 to 20:15:41".
3. The card id `general-c2c-pair-restart-damaged-file-1207` (order line 21): from your commission. No file I read holds it; ADDENDUM-1 line 3 quotes only "a — Refuse to start and name the file".
4. The clean-clone check (order line 19) and the ls-remote time (order line 20): placeholders, not mine.

## My git reads (repo `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`, run with `git -C`, full SHAs)
- `git log -1 --format='%H %P' d0da59a…` -> `d0da59aec5c374bf5ac842114ee28b52375f5e95 2afe7bc5e6cafc67355b82c84edec0e4e6a429c6`
- `git log -1 --format='%H %P' 2afe7bc…` -> `2afe7bc5e6cafc67355b82c84edec0e4e6a429c6 981b3dd53dd746a171121f883dc5cc9bf86df389 fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`
- `git merge-base --is-ancestor fcfe303… d0da59a…; echo rc=$?` -> `rc=0`. `git rev-list 2afe7bc…..d0da59a…` -> `d0da59a…` alone. `git rev-list --count d0da59a…..fcfe303…` -> `0`.
- `git diff --name-only fcfe303… d0da59a…` -> 5 lines: BACKLOG.md, crates/coagent-daemon/src/engine.rs, crates/coagent-daemon/src/store.rs, crates/coagent-daemon/tests/pc_code.rs, docs/DAEMON.md.
- `git diff --quiet fcfe303… d0da59a… --` main's seven paths -> `rc=0`.
- `git diff --name-only 981b3dd… d0da59a…` -> 9 lines: BACKLOG.md, apps/desktop/src-tauri/tests/pk_nsis_hooks.rs, apps/desktop/src-tauri/windows/hooks.nsh, crates/coagent-daemon/src/datadir.rs, crates/coagent-daemon/src/engine.rs, crates/coagent-daemon/src/main.rs, crates/coagent-daemon/tests/dn_help.rs, crates/coagent-daemon/tests/redirect_check.rs, crates/coagent-daemon/tests/win_redirect_check.rs.
- `git diff --name-only 981b3dd… 2afe7bc… --` the five lane paths -> printed NOTHING (the merge left the lane's files as at `H`). Control of the same shape: `git diff --name-only 981b3dd… d0da59a… --` the five lane paths -> `BACKLOG.md`, `crates/coagent-daemon/src/engine.rs`.
- `git diff --quiet 981b3dd… d0da59a… -- store.rs pc_code.rs DAEMON.md` -> `rc=0`; control, the same on `engine.rs` -> `rc=1`.
- `git diff --stat 981b3dd… d0da59a… --` lane paths -> `BACKLOG.md | 1 +`, `engine.rs | 6 ++++--`, `2 files changed, 5 insertions(+), 2 deletions(-)`.
- `git diff -U0 981b3dd… d0da59a… -- crates/coagent-daemon/src/engine.rs` -> one hunk `@@ -2813,2 +2813,4 @@`; out: `// is logged only and the link stands: the entry stays in the file, so the`, `// code is refused longer, never shorter.`; in: `// is logged only and the link stands: memory no longer holds the entry,`, `// so this life lets the code run; the file keeps it until a later write`, `// in this life succeeds, so a restart before then refuses the code until`, `// that entry's end (longer, never shorter).` Every changed line is a comment line. Read against the code at `L` (engine.rs:2809-2819: memory cleared at :2811, the failed write only logged at :2817-2818), the new comment is true as worded, by reading.
- `git diff -U0 981b3dd… d0da59a… -- BACKLOG.md` -> `@@ -2137,0 +2138 @@`, one line added.
- `git show d0da59a…:BACKLOG.md | wc -l` -> 2138. BACKLOG greps at `L` behind section 4's "not recorded anywhere": "guesses" 0 hits, `a6a9f0d` only line 2137, "Mac.s relay" 0, "src-tauri/tests" 0; control "dead-code" 8 hits. "Not recorded anywhere" means: not in `BACKLOG.md` or `docs/DAEMON.md` at `L`; I did not search Friday's own notes.
- Log read: `/private/tmp/prr-9e5f29/full.log` -> `TEST_EXIT=0` (line 1072), `FMT_EXIT=0` (1073), `CLIPPY_EXIT=0` (1198); 86 `test result: ok`, 0 failed lines, 0 `panicked`; passed summed 395, ignored 2.

## STOP numbers
STATUS uses Q1 only (lines 45, 49, 50; `grep -o -E 'Q[0-9]+'`). ADDENDUM-4 line 5 says "Q1 is used". Next free: Q2 (the order says so, line 3).

## Cites checked today (each opened at the line)
Brief R2 lines 11, 12, 59, 62, 63, 70; ADDENDUM-1 lines 3, 7, 12; ADDENDUM-2 line 17; ADDENDUM-3 line 5; ADDENDUM-4 lines 5, 13, 20, 26, 47, 49, 51, 54, 55, 56, 59; STATUS lines 45, 55, 61, 80, 81, 95-103, 105; verdict lines 1, 2, 68, 70, 73, 78, 79, 81-84, 86, 100-105; at `L`: engine.rs 2812-2816, DAEMON.md 324-326 and 330-332, BACKLOG.md 2137, 2138, pc_code.rs 1483.

## App tests (the question): can change an app test's outcome: NO, by reading; not run
- The app does depend on the lane's crate: `apps/desktop/src-tauri/Cargo.toml:27` `coagent-daemon = { path = "../../../crates/coagent-daemon" }`. Its uses are `coagent_daemon::ipc`, `::datadir::ipc_path` and `::watch::*` (`src/client.rs`, `src/views.rs`, `tests/as_daemon_names_used.rs:14-23`); the lane changes none of those modules, and its diff `M..L` in engine.rs/store.rs adds `pub` items only (no `pub` line removed), so the app still compiles against it, by reading.
- Three app tests start the real daemon binary: `tests/as_daemon/mod.rs:90-105` (`coagentd --data-dir <run>/<name>`, from `COAGENT_TEST_BIN_DIR`; skipped when unset, :18-20), used by `as_activity_follows_watch.rs`, `as_ipc_against_a_real_daemon.rs`, `as_join_blob_not_logged.rs`. Each data folder is new (`run_dir`, :33-44), so at each start `dead-codes.json` is absent and the load returns an empty list (`store.rs:625-631` at `L`, `Ok(None) => Ok(vec![])`; engine.rs:462-467): row 1, it starts as before.
- The file is written only at a mark (engine.rs:2607-2611) or at a link's clear (:2809-2817), and both need `code_try`, set only in `join_code` (:2032). The app's client has no code-join request: its join is `Request::Join { blob }` -> `"join"` (`src/client.rs:44`, :112); no app test names `join_code` (case-insensitive grep of `apps/desktop/src-tauri/tests/`: hits only `#![allow(dead_code)]` lines, which is the control). So no app test writes the file, and the restarts on one folder in `as_activity_follows_watch.rs:562-608` read an absent file.
- No app test lists a daemon data folder's files exactly: `as_daemon/mod.rs:182-202` (`files_holding`) searches file contents for one string; `as_scan/mod.rs:20` and the `pk_*` listings read the source tree, not data folders.
- What reading cannot exclude: timing (one more small file read at each start), and anything not in the files above. Not run.

## What in the model did NOT fit this lane
- `L` is not the merge commit: it is the child of `X`. Section 1's second bullet and section 2's git bullet say so, and step 1 adds a check of `L`'s parent (the model had none).
- The model's section 2 had two coordinator clean-clone checks (app and root workspace); this lane has one (root workspace), with placeholders; the app check is under NOT.
- The model had "every file of yours byte-identical to the checked head"; here two of the five differ from `H` (BACKLOG.md one line, engine.rs comment lines), so the bullet names how.
- The model's "owner ruled for the fuller sentences / AWAITING THE OWNER marks" became the two rulings and the `Q-A` marks.
- The model's closing line was replaced by ADDENDUM-4 line 59's wording (OPEN CHOICE 2).
- Section 4 here records where each item already sits (the model listed names only).
