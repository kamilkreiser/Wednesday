BLOCKERS 0, FIXES 10, NOTES 6

Second reader's findings on `2026-12-07_coagent_PAIR-RESTART_ADDENDUM-5_landing-fcfe303.md` (45 lines). Line numbers are the order's. No BLOCKER: I found no state in which a seat following section 3 to the letter pushes anything but `d0da59aec5c374bf5ac842114ee28b52375f5e95`, pushes to another ref, or makes a merge commit. The FIXES are untrue or incomplete sentences and one gap with no instruction.

## FIXES

### REPLACE 1
<<<OLD
ADDENDUM-1 line 12 ("push only your branch"), ADDENDUM-4's "Still binding" line
OLD>>>
<<<NEW
ADDENDUM-1 line 12 ("push only your branch"), ADDENDUM-2 line 17 ("Still binding: brief R2 whole", which keeps brief line 70), ADDENDUM-4's "Still binding" line
NEW>>>
WHY: ADDENDUM-2 line 17 reads "Still binding: brief R2 whole and ADDENDUM-1 as corrected". That keeps brief R2 line 70 ("Push only `pair-restart`") and ADDENDUM-1 line 12. The order's line 8 does not name it, but line 13 says "Every other line of your brief and addenda stands".

### REPLACE 2
<<<OLD
(lines 81-84) are section 4's list.
OLD>>>
<<<NEW
(lines 81-84) are in section 4's list, with the rest of what is carried.
NEW>>>
WHY: Section 4 (lines 34-42) also carries L-4, the Q-A marks, the PC rows, the REASONED rows and the app suite. As written, line 16 says the list is only M-1, M-2 and N-1 to N-4.

### REPLACE 3
<<<OLD
this lane's files are the daemon's, docs and `BACKLOG.md`), and nobody ran the desktop app's own test suite (`apps/desktop/src-tauri/tests/`, a separate workspace) on `L`;
OLD>>>
<<<NEW
this lane's files are the daemon's, docs and `BACKLOG.md`, but the app builds `coagent-daemon` from its path, `apps/desktop/src-tauri/Cargo.toml:27`, so this lane's daemon code is in the app's build), and no step named in this file built the app or ran its own test suite (`apps/desktop/src-tauri/tests/`, a separate workspace) on `L`; the whole daemon suite ran once on `L`, not twice (ADDENDUM-4 line 12);
NEW>>>
WHY: At `L`, `apps/desktop/src-tauri/Cargo.toml:27` reads `coagent-daemon = { path = "../../../crates/coagent-daemon" }`, so the bracket's reason suggests the app is untouched when it is not. Friday's ruling 1 stands: the bullet still says the app was not run. The NOT bullet also left out that brief R2 line 66 ("green twice") was cut to ONCE at `L` by ADDENDUM-4 line 12 (STATUS line 95: one run).

### REPLACE 4
<<<OLD
In every command above `<wt>` is written out in full, single-quoted, as in step 1; never `cd`.
OLD>>>
<<<NEW
In every command above `<wt>` is written out in full, single-quoted, as in step 1; never `cd`. A command in steps 1 to 3 that fails in a way not named above (an `ls-remote` that cannot reach origin, a push that errors without git saying it was refused): quote its lines whole, then last line `STOP Q<n>: <what failed>; what now?`; do not push again: wait for an order.
NEW>>>
WHY: Steps 1-3 cover only a moved main, a differing branch, HEAD or parent, a refused push and main not `L` afterwards. A network or authentication error leaves the seat with no instruction. ADDENDUM-4's catch-all (its line 59, "Anything this order does not cover") speaks of ADDENDUM-4, not this file. `<what failed>` is the slot ADDENDUM-4 line 48 already uses.

### REPLACE 5
<<<OLD
in the row-8-then-restart world): not recorded anywhere.
OLD>>>
<<<NEW
in the row-8-then-restart world): in the verdict (line 82) and ADDENDUM-4 line 55 only; no BACKLOG line.
NEW>>>
WHY: "not recorded anywhere" is untrue as worded. Verdict line 82 records N-2, and ADDENDUM-4 line 55 names it. The drafter meant "not in BACKLOG.md or DAEMON.md" (FOR-FRIDAY line 32).

### REPLACE 6
<<<OLD
names only `a6a9f0d` as the closing commit): not recorded anywhere.
OLD>>>
<<<NEW
names only `a6a9f0d` as the closing commit): in the verdict (line 83) and ADDENDUM-4 line 55 only; no BACKLOG line.
NEW>>>
WHY: Same as REPLACE 5. Verdict line 83 and ADDENDUM-4 line 55 both name N-3.

### REPLACE 7
<<<OLD
recorded in your STATUS (line 55) only.
OLD>>>
<<<NEW
recorded in your STATUS (line 55) and the verdict (lines 84 and 92) only.
NEW>>>
WHY: "only" is untrue. Verdict line 84 (N-4) and line 92 (L-5) record it too.

### REPLACE 8
<<<OLD
- The verdict's note against the coordinator, L-4 (`docs/DAEMON.md:330-332` at `L`, "or at the Mac's relay, which refuses it", where the run shows nothing listening): not recorded anywhere.
OLD>>>
<<<NEW
- The verdict's notes against the coordinator: L-4 (`docs/DAEMON.md:330-332` at `L`, "or at the Mac's relay, which refuses it", where the run shows nothing listening; verdict lines 68 and 90) and L-1 (row 8's red-first order did not put the frame assertion first; verdict line 90): in the verdict only; no BACKLOG line.
NEW>>>
WHY: Verdict line 90 lists two Notes against the coordinator, L-1 and L-4. Section 4 carries only L-4. "not recorded anywhere" is untrue: verdict lines 68 and 90 record L-4. (L-2 and L-6 are "Not graded", and L-5 is N-4.)

### REPLACE 9
<<<OLD
- The desktop app's test suite on the merged head: not run, not recorded anywhere.
OLD>>>
<<<NEW
- The app's build and its test suite on the merged head: not run; named in this file only, no BACKLOG line.
NEW>>>
WHY: The item is recorded in this order itself (line 22), so "not recorded anywhere" is untrue. After REPLACE 3 the app build is named too. This keeps Friday's ruling 1.

### REPLACE 10 (counted as a FIX; it carries the third half of the gap REPLACE 4 closes)
<<<OLD
Quote what it prints. If refused (another lane may have landed in between):
OLD>>>
<<<NEW
Quote what it prints. If git says the push was refused or rejected (another lane may have landed in between):
NEW>>>
WHY: A non-fast-forward push prints `! [rejected]` and "failed to push some refs", not "refused". A seat could read "If refused" two ways for that output. With REPLACE 4, every failing push now has a named line.

## NOTES (no change)
- N1. The commands in steps 1-3 print `'<wt>'`, and the header defines `<wt>` as the already-quoted path. Substituted literally, that gives `''/Volumes/…''`, which leaves the spaces and `!` unquoted. Line 30 settles it ("written out in full, single-quoted, as in step 1"), and ADDENDUM-4 and the PC-UNINSTALL-GUARD landing used the same convention and were run without a question. Left as is.
- N2. The repository's local `main` is stale: `refs/heads/main 18005d63ae1311df9649893060caf1f98510a4c1`, an ancestor of `M` (is-ancestor rc 0), with `branch.main.merge refs/heads/main`. This is harmless: the push uses the explicit refspec `d0da59a…:refs/heads/main`, and step 2 says "not via a local `main`".
- N3. The only hook is `pre-commit`; there is no `pre-push` hook. `core.hooksPath` is unset, and there is no `push.*` config. Nothing intercepts the push.
- N4. The slots `<sha>`, `<what it printed>`, `<git's reason>`, `<n>` and `<wt>` are template slots for the seat, not program placeholders. The only `{{…}}` slots are the three that are meant to be there.
- N5. The Q-number is right. The STATUS holds Q1 only (lines 45, 49, 50), so the first free number is Q2, as line 3 says.
- N6. The report heading `## ADDENDUM-5 (landing)` (line 1) and the last line `MERGED PAIR-RESTART` (lines 1, 12, 29) are the same everywhere. The re-read list (line 3) names all five sources, this file and STATUS.

## CHECKED AND HOLDS
Repo `R` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'`; worktree `W` = `'…/worktrees/pair-restart'`.
- `git -C R log -1 --format='%H %P' d0da59a…` -> `d0da59aec5c374bf5ac842114ee28b52375f5e95 2afe7bc5e6cafc67355b82c84edec0e4e6a429c6` (step 1's "prints `L` then `X`" holds).
- `git -C R log -1 --format='%H %P' 2afe7bc…` -> `2afe7bc… 981b3dd53dd746a171121f883dc5cc9bf86df389 fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`.
- `git -C R rev-list X..L` -> `d0da59aec5c374bf5ac842114ee28b52375f5e95` alone.
- `git -C R merge-base --is-ancestor M L` -> rc=0.
- `git -C R diff --name-only M L` -> the five lane paths exactly.
- `git -C R diff --quiet M L --` main's seven paths -> rc=0.
- `git -C R diff --name-only H L` -> 9 lines (main's seven + BACKLOG.md + engine.rs). numstat: BACKLOG 1/0, engine.rs 4/2.
- `git -C R diff --quiet H L -- store.rs pc_code.rs DAEMON.md` -> rc=0.
- `git -C R diff -U0 H L -- BACKLOG.md engine.rs` -> `@@ -2137,0 +2138 @@` (one line), and engine.rs `@@ -2813,2 +2813,4 @@`, where every line is a `//` comment line.
- At `L`: engine.rs:2812 starts `// Lane PAIR-RESTART (D4)` and :2816 is `// that entry's end (longer, never shorter).` (N-1 cite 2812-2816 holds). DAEMON.md:324-325 hold "at most / two guesses" and :330-331 hold "or at the Mac's / relay, which refuses it". BACKLOG.md has 2138 lines; :2137 names only `a6a9f0d` as the closing commit, and :2138 is the M-1/M-2 line. pc_code.rs:1483 holds `[Q-A: built as refuse-start]`. The Q-A count at `L` is 14 (engine 1, store 7, pc_code 2, DAEMON 3, BACKLOG :2137).
- Worktree: `git -C W rev-parse HEAD` -> `d0da59a…`, branch `pair-restart`, `status --porcelain` empty. Local remote-tracking: origin/main = fcfe303…, origin/pair-restart = d0da59a… (no network read made).
- Run log `/private/tmp/prr-9e5f29/full.log` (1198 lines, mtime 20:15): `TEST_EXIT=0` (:1072), `FMT_EXIT=0` (:1073), `CLIPPY_EXIT=0` (:1198); 86 `test result:` lines, all 86 `ok`; 0 `FAILED`; 0 `panicked`; sums are 395 passed, 0 failed, 2 ignored (the two gr3 RULING tests); the only warning is rand_core ×3; 0 `src-tauri` lines.
- Section 1 cites, each opened: brief R2 :11, :12, :59, :62, :63, :70; ADDENDUM-1 :7, :12; ADDENDUM-2 :17; ADDENDUM-3 :5; ADDENDUM-4 :13, :20, :47, :49, :51, :54, :55, :56, :59. Each says what the order says it does. I found no other sentence forbidding a push to main or a landing, beyond the one REPLACE 1 adds.
- Verdict: line 1 `GO WITH NOTES`, line 2 `head 981b3dd…`, :78-79 M-1/M-2, :81-84 N-1..N-4, :86 no NO GO, :70 the clear's log line READ, :73 pc_code.rs:1483 provisional, :100-105 NOT CHECKED. All hold.
- STATUS: :55 (N-4), :61 (14 sites), :80 (PC only), :81 (REASONED), :95-103 (run at `L`), :105 (push and ls-remote). All hold.
- The decision id `general-c2c-pair-restart-damaged-file-1207` and its words "a — Refuse to start and name the file" appear in `0_Brain/daily_friday/2026-12-07.md` (3 hits). The first decision's words match brief R2 line 63 verbatim.
- `/private/tmp/mc-pr4d0` exists (made 20:20). Its output was not read: those are the placeholders.
- The step-1 to push logic: step 1 asserts origin main = `M`, and `M` is an ancestor of `L`. Step 2 re-reads main = `M` right before the push. The refspec is an explicit SHA to `refs/heads/main` with no `+`. So the push can only be a fast-forward to `L`, or be refused.

## FOR FRIDAY
- The verdict's own limit (line 18): the blind part took 4 minutes, under its brief's 20-40. The order's NOT bullet does not name it. That is your choice; I made no text change.
- The FOR-FRIDAY reading that the app still compiles against `L` (only `pub` items added) is by reading only. REPLACE 3 keeps ruling 1 (no app run) and only makes the reason true.
