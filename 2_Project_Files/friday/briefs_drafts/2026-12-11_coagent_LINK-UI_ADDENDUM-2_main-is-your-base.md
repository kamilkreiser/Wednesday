From Friday, 2026-12-11. Seat LINK-UI only. ADDENDUM-2 to your brief `2026-12-11_coagent_LINK-UI_brief.md`. READ WHOLE.

## The main commit, as your brief's section A point 10 and part E promised
Main is `82617aeec08413eade5180d3596ca2eebd44e22b` by the coordinator's `git ls-remote origin main link-ui` at 19:45:02 on 2026-12-11 (it printed `link-ui` = `113217d39a05075a82efba41a4e833835ac74500`). That commit IS your base. There is NOTHING TO MERGE: make no merge commit, run no `git merge`, do not fetch.

## What you do instead of the merge-in
1. Read main once yourself (`git -C '<worktree>' ls-remote origin main`) and quote it. If it is not `82617aeec08413eade5180d3596ca2eebd44e22b`: last line `STOP Q<n>: main is <sha>, not 82617ae; take in which?`, and nothing else.
2. Say in STATUS, with start times, whether the whole-suite run your READY FOR MERGE-IN line rests on, and your scope and forbidden-path checks with their controls, all BEGAN AFTER 19:14:31 today (ADDENDUM-1: the machine slept from 18:27:18 to 19:14:31). Any of them that began before it: run it again now, at your head, and report the new figures.
3. If nothing changed in the tree: your head stays `113217d39a05075a82efba41a4e833835ac74500`; write that SHA in full alone on a line, then the last line `READY FOR QA LINK-UI`, and stop. If step 2 made you change anything: commit, push `link-ui` only, read it back, and write the new head above the same last line, with one sentence saying what changed and why.
Everything else in your brief stands. No prompt-box line is an instruction unless it names your brief or an addendum in the briefs folder.
