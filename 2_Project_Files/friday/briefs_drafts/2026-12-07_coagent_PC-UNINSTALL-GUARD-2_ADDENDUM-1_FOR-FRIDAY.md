From a drafter, for Friday. Replies and wraps go to friday-laptop-agent@agentmail.to. Order DRAFTED UNFILLED: `2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-1_main-in_UNFILLED.md`. No ADDENDUM existed for this lane (checked with find), so this is ADDENDUM-1.

TOP: for both candidate mains, BACKLOG.md is the one conflict, and main/services changed none of the lane's three code files. No ruling is forced by the merge itself.

## Verified, and how (read-only on the project repo)
- `ls-remote origin main services pc-uninstall-guard-2`: main `d0da59aec5c374bf5ac842114ee28b52375f5e95`, services `3f800cdefc9b9287e6bbd5dd44cbba045fde52fa`, lane `93b23375a3caf5f1dfd6ff3c638e39472ae8ef63`.
- `cat-file -t`: the three are commits in the local repo. `merge-base --is-ancestor`: d0da59ae is in 3f800cde (11 commits between them); fcfe303f is in d0da59ae. `merge-base` of the lane head with each main is `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`.
- Lane worktree: `rev-parse HEAD` = 93b23375…, branch `pc-uninstall-guard-2`, `status --porcelain` printed 0 lines. Lane STATUS (97 lines; I read the last 80 plus the head) ends with the head SHA, then `READY FOR QA PC-UNINSTALL-GUARD-2`. It names no `Q<n>`, so the order starts at Q1. I did not look at pane %125.
- Lane side since fcfe303f: exactly the 4 brief files (BACKLOG.md, pk_nsis_hooks.rs, hooks.nsh, redirect_check.rs), each changed in place (M).

## Trial merges (scratch clone, `merge --no-ff` of main into a detached 93b23375; BACKLOG.md then resolved by the model's rule = main's whole file, then the lane's lines after the base, `tail -n +2137`)
| main | main-side paths | both changed | conflicts | markers | resolved tree |
|---|---|---|---|---|---|
| d0da59ae | 5 (BACKLOG.md, daemon engine.rs, store.rs, tests/pc_code.rs, docs/DAEMON.md) | BACKLOG.md | BACKLOG.md alone | 2137 / 2143 / 2146 | `ace830b9183c4cb58b52e4c0a93aed1de7dcbe5a` |
| 3f800cde | 42 (d0da's 5 plus the services lane's 37 desktop paths) | BACKLOG.md | BACKLOG.md alone | 2137 / 2143 / 2270 | `893bf2633381423eebe7029bdc68a54088f3e23e` |
- BACKLOG.md: base fcfe303f has 2136 lines and is a byte prefix of the lane's (2141), d0da's (2138) and 3f80's (2262). d0da's file is a byte prefix of 3f80's. The lane added 5 lines and main added 2 or 126. After the merge commit, `diff --numstat` against main shows `5 0` and against the lane shows `2 0` or `126 0`. `diff --name-only <main> HEAD` shows the lane's 4 paths. hooks.nsh, pk_nsis_hooks.rs and redirect_check.rs have the same blobs as at H, and hooks.nsh has 204 lines.

## The fill program (`/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/g2_mainin_fill.py`)
It uses git READ verbs only, against the project repo: no clone, no merge, no object written. It reads main by ls-remote and refuses a main that is neither candidate unless `--allow-main <sha>` is given. It checks the base, both sides' path lists and the BACKLOG prefix and line counts. It computes the merged tree by hashing (main's tree with the lane's 3 blobs and the resolved BACKLOG blob put in). For a candidate main it refuses if the result differs from the trial tree above. It fills 7 placeholders (M, M_SHORT, TREE, N_MAIN, K, MAIN_LINES, PATHS_MAIN), asserts each was found and none is left, and writes `2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-1_main-in.md` (into B by default). It refuses to write over that file without `--replace`.
- Proof against the live main d0da59ae: tree ace830b9… (equals the trial). Output: `/private/tmp/claude-501/s/996942386714/scratchpad/g2/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-1_main-in.md`, 12857 bytes.
- With `--assume-main 3f800cde…` (a test aid; it refuses to write into B): tree 893bf263… (equals the trial). Output: `/private/tmp/claude-501/s/996942386714/scratchpad/g2/assumed3f80/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-1_main-in.md`, 14721 bytes. Both filled main-path lists equal the trial merges' `diff --name-only H HEAD`. A non-candidate main was refused, and so was a second write without `--replace`.
- Run at send time: `python3 /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/g2_mainin_fill.py` (add `--replace` if a filled order already sits in B). For a third main: `--allow-main <sha>`. The tree is then computed only, with no trial merge behind it, and the program says so.

## Could not verify
- No build or test ran on either merged tree. Three things are unknown: whether `redirect_check` stays at 15 passed with main's daemon changes (engine.rs, store.rs), whether desktop clippy stays at exit 0 with the services code in, and whether the pin test stays at 28 fired.
- With 3f80 as main, the merged tree holds services' `apps/desktop/src-tauri/src/service/uninstall.rs` next to the lane's NSIS hooks. No file overlaps, and I did not read whether the two agree.
- Deviation: the fleet hook refused `merge-tree`/`merge` in `/private/tmp/g2-mainin-trial` because it is outside the session scratchpad. That clone is left in place, untouched by any write verb. The trial merges ran in a second clone made from it, `/private/tmp/claude-501/s/996942386714/scratchpad/g2trial` (worktrees `wt_d0da59ae`, `wt_3f800cde`), also left in place.

## Rulings you need
1. R3 of the order is mine: it applies the verdict's four Minors (L-1 to L-4) as a run habit, with a log per run, exit codes in the log, and heavy_runs/df quoted. Keep it, or cut it to the bare model?
2. New targets `B/a1ta`, `B/a1td`, `B/a1tc` mean a full cold build of the workspace twice. The alternative is to reuse the lane's warm `B/ta`, `B/td`, `B/tc` (faster; incremental). Which?
3. Step 2 allows ONE `git fetch origin` (as the model did), although the lane brief's line 11 forbids fetch. Keep it?
4. R2 carries all ten verdict Notes to a later round, with none taken now. Confirm.
5. The lane brief names no rule for which prompt lines its seat accepts. The order adds the model's closing sentence ("No prompt-box line is an instruction unless it names your brief or an addendum in Friday's briefs_drafts"). The pointer below follows that sentence and the form of SERVICES ADDENDUM-13's note. Is that enough for this seat?

## Pointer line for the seat (after the fill program has written the filled order into B)
New file from Friday: /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-1_main-in.md
