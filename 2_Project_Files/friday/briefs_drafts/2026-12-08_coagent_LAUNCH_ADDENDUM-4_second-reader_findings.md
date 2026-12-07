BLOCKERS: 0  FIXES: 5  NOTES: 5
Read whole: the order (68 lines, 16196 bytes), the FOR-FRIDAY note, ADDENDUM-2, ADDENDUM-3; the brief lines 7 and 195-230; STATUS_LAUNCH.md lines 610-732 plus a grep of the whole file (lines 1-609 otherwise not read). Commits present in `<repo>`: M 3f800cde, M2 3266ab97, H3 50fb78d6, 93b23375, 83498396; `refs/remotes/origin/main` = M2, `origin/launch` = `launch` = H3.

Re-run, all equal to the order and the note: merge-base H3 M2 = M; is-ancestor M M2 rc 0; M2 parents `93b23375… 3f800cde…` (first = guard lane, second = M); diff M M2 = the four paths, 94+/10-; diff M H3 = 30 paths, overlap with main's four `grep -x -F -f` rc 1; the six numstat figures; the four M2 blob ids; 19 of ADDENDUM-3's 20 tree ids equal at M, M2, H3, `crates` 650570d8 -> 60efc937; `#[test]` 1/1 (pk_nsis_hooks.rs) and 15/15 (redirect_check.rs) at M/M2; red controls 1-24 at M, 1-28 at M2 (labelled list 12-24 and 12-28; 9-11 a loop, `pk_nsis_hooks.rs:561-576` at M2); std::process|Command::new at H3: launch/mod.rs 5, version.rs 4, service 6,3,1,1,3,1. No figure differs.

Derived (item 2), after a clean merge of M2 into H3: `diff --name-only M2...HEAD` = merge-base(M2,HEAD) is M2, so it prints the 30 lane paths; `diff --name-only H3 HEAD` prints main's 4; `diff --name-only M2 HEAD` prints the 30. All three as the order expects. The order uses no `M...HEAD` form and no first-parent reading; `M...HEAD` would now print 34 (line 24 overtakes ADDENDUM-3's `M` base, so it is not asked). `log -1 --format='%H %P'` at the merge prints `H3 M2`: the order's "parents `H3` then `M2`" is right.

1. FIX. A merge that fails without a CONFLICT line has no named STOP. Order line 32: "Any CONFLICT line: R2's STOP." A refusal over local or untracked files, a hook failure or any non-zero exit with no CONFLICT falls only to line 67's catch-all, and nothing says "push nothing" at that point. --no-ff --no-edit with a SHA is exactly a merge: H3 is not an ancestor of M2 (merge-base = M), so no fast-forward could happen even without --no-ff; no rebase, no force. Not verified: the worktree's state.

2. FIX. Proof mismatches after the merge have no STOP. Line 33-37 (PART A step 4) and lines 51-56 (PART B steps 2, 3) give expected values but only the `crates` id (line 54) and step 2 of PART A name a STOP. A different path list, blob id, numstat, tree id or grep count leaves the seat to choose between "the code wins" (line 3) and pushing.

3. FIX. Numstat command ambiguous. Line 53: "Numstat against `M2`, each the same as against `M` before [RAN `diff --numstat M2 H3`]". `git diff --numstat M2 H3` (two trees) prints 34 rows, main's four reversed: `0 5 BACKLOG.md`, `7 71 pk_nsis_hooks.rs`, `3 3 hooks.nsh`, `0 15 redirect_check.rs`. The six figures are right, but the seat must run against `HEAD`, where those four rows vanish. The order names no command.

4. FIX. Merge subject is known exactly. Line 34: "(`Merge commit '3266ab97…' into launch` is expected; the exact text is to be read by you)". Git puts the argument as typed into the subject. The lane's own merge 83498396 reads `Merge commit '3f800cdefc9b9287e6bbd5dd44cbba045fde52fa' into launch` [log]. With the full SHA in step 3, the subject is the full 40 hex.

5. FIX. Carried items incomplete. Line 64 lists "README B1, count words, `launch/mod.rs:20-23`, `ln_no_skip_option`'s reach, any PC run, the one real launch". STATUS:728 also carries "PLUGIN-RENDER's `second_render_is_already_current` single failure", still OPEN.

6. NOTE. "the drafter's clone printed `commit`" (line 31). `<repo>` is not a clone: the brief line 7 makes `<wt>` a worktree of `<repo>` (`git -C '<repo>' worktree add`), so the two share one object store and one set of remote refs. `origin/main` there is already M2. The fetch branch is almost certainly not needed. The fetch is a network act, and the order itself allows it (line 27), which brief line 205's "No network" does not otherwise allow.

7. NOTE. Line 14's STOP template nests angle brackets ("<each path and its count of <<<<<<< blocks>"), which reads ambiguously.

8. NOTE (item 4, holds). No lane or `as_*` test reads main's four files. `ln_support::sources()` walks `src-tauri/src` and `ui` only (`ln_support/mod.rs:298-327` at H3). `ln_no_skip_option` scopes `src/launch/`, `commands.rs` and `ui/` (`:22-26`), so 13 stays. `as_web_view_rules.rs:332` compares the string `windows/hooks.nsh` in `bundle/windows.json` (unchanged) only. No app test names `BACKLOG`. `redirect_check.rs` is root-workspace and gets no `--bins` build. The only figure that moves is pk_nsis_hooks' fired lines 24 -> 28, and the order says so. Replace 6 makes the "must not move" half explicit.

9. NOTE. `wc -l` on macOS pads with spaces (line 37: "prints 30"). The STATUS shows the same, so this is harmless.

10. NOTE. Placeholders: one, `{{LSREMOTE_TIME}}` (line 3), filled by Friday's own `ls-remote` read time. No other `{{`. The order never names its own path, so publishing it without `_DRAFT` breaks no self-reference. The STATUS heading `## ADDENDUM-4 (main 3266ab9 in)` is used twice, consistently. Line 1's "Read no `_DRAFT`, `_FOR-FRIDAY` or second-reader file" covers this file.

Rulings vs order: R1 and R2 match the order's text as written. R3: the order (line 15) says main's lines "are main's, already landed". It does not give the ruling's reason that they were the other lane's check's business. Replace R3 adds it.

### REPLACE R1
<<<OLD
 [R1 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
 (Friday confirmed.)
NEW>>>

### REPLACE R2
<<<OLD
 [R2 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
 (Friday confirmed.)
NEW>>>

### REPLACE R3
<<<OLD
are main's, already landed, and are not scanned as yours. [R3 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
are main's, already landed, and are not scanned as yours: they were the business of the other lane's own check, not this lane's. (Friday confirmed.)
NEW>>>

### REPLACE 1 (finding 1)
<<<OLD
Any CONFLICT line: R2's STOP.
OLD>>>
<<<NEW
Any CONFLICT line: R2's STOP. A non-zero exit with no CONFLICT line (for example a refusal over local or untracked files), or a merge that asks for a message: quote its output whole, `STOP Q<n>: the merge of 3266ab9 failed: <its last line>; what now?`, change nothing, push nothing.
NEW>>>

### REPLACE 2 (finding 2, PART A)
<<<OLD
from `H3` in exactly main's 4.
OLD>>>
<<<NEW
from `H3` in exactly main's 4. Any proof of this step that differs (parents, a path list, a blob id): both values in STATUS, `STOP Q<n>: <the line>; what now?`, push nothing.
NEW>>>

### REPLACE 3 (finding 2, PART B)
<<<OLD
2. Section 5 against `M2` (R3):
OLD>>>
<<<NEW
2. Section 5 against `M2` (R3). A figure of this step or of step 3 other than the one given: both values in STATUS, `STOP Q<n>: <the line>; what now?`, push nothing.
NEW>>>

### REPLACE 4 (finding 3)
<<<OLD
Numstat against `M2`, each the same as against `M` before [RAN `diff --numstat M2 H3`]:
OLD>>>
<<<NEW
Numstat, `git -C '<wt>' diff --numstat 3266ab971e28b7827e26e761f420d412b02b1a5c HEAD` (30 rows, your paths only), each the same as against `M` before [RAN as `diff --numstat M2 H3`, which also prints main's four paths reversed because `H3` lacks them; at the merged `HEAD` they are gone]:
NEW>>>

### REPLACE 5 (finding 4)
<<<OLD
the subject is git's own (`Merge commit '3266ab97…' into launch` is expected; the exact text is to be read by you).
OLD>>>
<<<NEW
the subject is git's own, expected exactly `Merge commit '3266ab971e28b7827e26e761f420d412b02b1a5c' into launch` (git writes the merged commit as typed; your ADDENDUM-2 merge `83498396…` reads `Merge commit '3f800cdefc9b9287e6bbd5dd44cbba045fde52fa' into launch` [READ]).
NEW>>>

### REPLACE 6 (finding 8)
<<<OLD
(`ln_no_skip_option`: 13 files)
OLD>>>
<<<NEW
(`ln_no_skip_option`: 13 files, unchanged: it scans `src/launch/`, `commands.rs` and `ui/` only; no `ln_*` or `as_*` test reads main's four files, so no figure but `pk_nsis_hooks`' moves [READ])
NEW>>>

### REPLACE 7 (finding 5)
<<<OLD
any PC run, the one real launch); say so in STATUS.
OLD>>>
<<<NEW
any PC run, the one real launch, and the OPEN `second_render_is_already_current` item); say so in STATUS.
NEW>>>

### REPLACE 8 (finding 6)
<<<OLD
(the drafter's clone printed `commit` [RAN];
OLD>>>
<<<NEW
(it printed `commit` in `<repo>`, whose objects and `origin/main` (already `M2`) your worktree shares [RAN];
NEW>>>

### REPLACE 9 (finding 7)
<<<OLD
<each path and its count of <<<<<<< blocks>
OLD>>>
<<<NEW
<each path, with its count of conflict blocks>
NEW>>>

## NOT VERIFIED
- That the merge is clean in fact (no merge-tree; the disjoint path lists and no main deletions, so no rename pairing, make it REASONED).
- That fmt, clippy -D warnings and pk_nsis_hooks pass at M2's test file under 1.100.0 on this Mac (no build run).
- The worktree's state, heavy_runs, `df` figures (not run).
- STATUS lines 1-609 beyond the grep; ADDENDUM-1 not read; the brief beyond lines 7 and 195-230 not read.
- Byte scan word list (`B/scan/scan.py`) not read.
