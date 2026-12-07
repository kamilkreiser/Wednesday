FINAL ORDER READY: `2026-12-07_coagent_SERVICES_ADDENDUM-16_main-in.md` (rulings 1-8 applied; the DRAFT is left as it was).

## Placeholder values (A = scratch folder `/private/tmp/claude-501/s/531108208080/scratchpad/a16/`)
main = fcfe303:
- {{M}} fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 · {{M_SHORT}} fcfe303
- {{PATHS_MAIN}} A`main_fcfe303fbcd055cc61cbd1c64064beaeb5c362b3.txt`, 40 paths
- {{PATHS_LANE}} A`lane_fcfe303fbcd055cc61cbd1c64064beaeb5c362b3.txt`, 38 paths
- {{TREE}} f6c0743a31fa6b46c18124540c274de822f87cf2
main = d0da59a:
- {{M}} d0da59aec5c374bf5ac842114ee28b52375f5e95 · {{M_SHORT}} d0da59a
- {{PATHS_MAIN}} A`main_d0da59aec5c374bf5ac842114ee28b52375f5e95.txt`, 41 paths (fcfe's 40 plus `crates/coagent-daemon/src/store.rs`)
- {{PATHS_LANE}} A`lane_d0da59aec5c374bf5ac842114ee28b52375f5e95.txt`, 38 paths (the same list as for fcfe)
For both, the merge base is 6358137e, and BACKLOG.md is the one conflict. The two {{TREE}} values hold only if main lands as exactly one of these commits. A new landing commit at another sha needs a fresh trial merge for every value.

## Ruling 8
- STATUS_SERVICES.md lies OUTSIDE the repository tree, confirmed at source. The worktree's top level is `…/coagent/worktrees/services`, and the repo's is `…/coagent/2_Project_Files`. STATUS lives in `…/coagent/5_Project_History/`, and no path holding STATUS_SERVICES appears in `ls-tree -r` of 4251016. M1 cannot move {{TREE}}, and the order says so in step 5.
- Each {{TREE}} is the trial merge-tree with BACKLOG.md replaced by M's file plus lines 2048 onward of H's file, written with `git write-tree` in the scratch clone. The check is step 4, after the merge commit and before M1.

## M1, in the lane's own form
The OLD text, unique in STATUS by `grep -c -F` = 1 (line 1575), is `keeps round 5's note (the status read). Unchanged.` The NEW text keeps it and adds the mark `[Corrected in the merge round, ADDENDUM-16: the pointer `README.md:72` is wrong at `4a64674`; the sentence is `README.md:73` there and at `4251016` (`:72` at `b7182a3`)]` before "Unchanged.". The line numbers were read by `git grep` at 4a64674, 4251016 and b7182a3. I named the round "the merge round"; rename it if the lane uses another name.

## New absolute-word sentences
I added none. The new text holds "no further step" and "alone". The ADDENDUM-10 claim (live.coagent.desktop in tauri.conf.json alone under apps/desktop) is my `git grep -c` of the resolved fcfe tree, and the order marks it as a reading, not a run.

## Not done
I did not check the d0da tree for the identifier claim (main's conf is unchanged between the two: d0da touches no apps/ path). I built nothing and ran nothing.
