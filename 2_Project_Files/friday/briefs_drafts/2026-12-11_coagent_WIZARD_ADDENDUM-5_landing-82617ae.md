From Friday, 2026-12-11. READ WHOLE before any act; after a compaction re-read this file, ADDENDUM-4 and your STATUS first and say in STATUS that you did.

Seat WIZARD only. ADDENDUM-5 to your brief `2026-12-07_coagent_WIZARD_brief.md`. It is the landing GO for lane WIZARD and changes no other rule. You report in your STATUS (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_WIZARD.md`) under `## ADDENDUM-5 (landing)`; last line when done exactly `MERGED WIZARD`. Record this file's `wc -l -c` in STATUS.

`<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/wizard'` (single-quoted, written out in full in every command; never `cd`). `M` = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (main). `H` = `82617aeec08413eade5180d3596ca2eebd44e22b` (your head, the one checked). `P` = `00e5f6302abd7ba697e7ce9a24ba608500061cb7` (`H`'s one parent). `T` = `cd704273b3a05c298353ae32635e4eca5fc13161` (`H`'s tree). Write each out in full in commands. `STOP Q<n>`: the next free n by your own STATUS.

## 1. What this order overtakes, for ONE push only
Every line of your brief and ADDENDUM-1 to ADDENDUM-4 that says the lane pushes only `wizard`, never main, that it does not land, or that its last line is `READY FOR QA WIZARD`: overtaken for the one push of section 3 and for nothing else. "No force" STANDS. The `ls-remote` reads and that one push are this order's network; no fetch. The push is a fast-forward of main to `H` (it carries your 5 commits from `M` to `H`, your merge-in of main among them); it is NOT a new merge, and you make no merge commit, rebase or squash. You run no build and no test, make no commit, and edit no file except your STATUS.

## 2. What stands behind it
- The independent re-check, verdict `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_WIZARD_r2_verdict.md` (245 lines, read whole by the coordinator), line 1 `VERDICT: GO WITH NOTES — head 82617aeec08413eade5180d3596ca2eebd44e22b`: F1 closed (the first check's mutant red, and the check's own), scope the four allowed files, suite 132 passed and 0 failed, no NO GO reason, two Minors and eight Notes.
- By the coordinator's git reads in the project repository at 18:11 on 2026-12-11 (no fetch): `merge-base --is-ancestor M H` exits 0; `log -1 --format='%H %P %T'` of `H` prints `H`, `P`, `T`; `rev-list --count M..H` prints 5; the one path outside `apps/desktop/` that differs between `M` and `H` is `BACKLOG.md`.
- The coordinator's own clean-clone app check of `H` against `M` (`friday/coagent_app_check.sh`, a clone no seat touched, begun 18:05): `changed paths: 27`, `BACKLOG.md: base … is a byte prefix of head`, `scope OK`, `root programs build exit 0`, `app tests exit 0; ok lines 63; failed lines 0`, the four `deny` runs each `exit 0`, last line `APP CHECK OK wizard 82617aeec08413eade5180d3596ca2eebd44e22b`. (63 result lines where your log and the check's show 64: by the coordinator's reading of the earlier landing, not measured today, this run does not pass `--nocapture`, so one child run's result line is not printed.)
- No root workspace check on `H`, by the coordinator's ruling: outside `apps/desktop/` only `BACKLOG.md` differs, by appended lines, and the root workspace excludes `apps/desktop`.
- Main is `M` and `wizard` is `H` by the coordinator's `git ls-remote origin main wizard` at 18:11:04 on 2026-12-11.

## 3. The GO
Landing GO for `82617aeec08413eade5180d3596ca2eebd44e22b`, and for no other SHA.
1. Reads first, each quoted in STATUS:
   - `git -C '<wt>' ls-remote origin main wizard`: main is `M`, `wizard` is `H`. Main not `M` (another lane may land at any time): last line `STOP Q<n>: main is <sha>, not d3f9f3f; take in which?`. `wizard` not `H`: last line `STOP Q<n>: origin's wizard is <sha>, not 82617ae; what now?`.
   - `git -C '<wt>' rev-parse HEAD` is `H`, and `git -C '<wt>' rev-parse --abbrev-ref HEAD` is `wizard`. Otherwise a `STOP Q<n>` naming what it printed.
   - `git -C '<wt>' log -1 --format='%H %P %T' 82617aeec08413eade5180d3596ca2eebd44e22b` prints `H`, `P`, `T` in full on one line. Otherwise a `STOP Q<n>`.
   - `git --no-optional-locks -C '<wt>' status --porcelain` prints no line. A line: quote every line, `STOP Q<n>`.
   - `git -C '<wt>' merge-base --is-ancestor d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c 82617aeec08413eade5180d3596ca2eebd44e22b` exits 0. Otherwise a `STOP Q<n>`.
   - You made a commit since your READY line: `STOP Q<n>: I committed <sha> since READY; what now?`.
   On any STOP: do NOT push, do NOT merge on your own.
2. Immediately before the push read main again: `git -C '<wt>' ls-remote origin main`. Not `M`: `STOP Q<n>: main is <sha>, not d3f9f3f; take in which?`, no push. Then `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/wizard' push origin 82617aeec08413eade5180d3596ca2eebd44e22b:refs/heads/main` (fast-forward only; never force; not via a local `main`). Quote what it prints. Refused or rejected: quote git's lines whole, then `STOP Q<n>: push refused: <git's reason>; what now?`. Do not push again, fetch, pull, rebase, merge, reset or force: wait for an order.
3. Read back: `git -C '<wt>' ls-remote origin main wizard`, quoted. Main not `H` or `wizard` not `H`: a `STOP Q<n>` naming what it printed; wait for an order.
4. Write `H` in full alone on a line, then the last line `MERGED WIZARD`, and stop.
A command that fails in a way not named above: quote its lines whole, then a `STOP Q<n>`; do not push again. Other lanes are live: the one push of step 2 to origin's `main` is the only branch you touch. Remove nothing: not your branch, not your worktree, not your folder `/private/tmp/wz-c2f8a4`.

## 4. WHAT DOES NOT STAND BEHIND THIS LANDING (carried, not done; do not fix these and do not write them anywhere)
- The re-check's Minors m1 (no test pins `ADDON_START_FAILED`'s text or its side) and m2 (`wz_start` is unix-only while three docs say "held by the test"), and its Notes n1 to n8: a later WIZARD round, with the first verdict's m1 to m5, n1, n2 and c1 to c5.
- R5 (the tray's Uninstall item, its question, the delete arm) and screen 1's linking sentence: held, as your ADDENDUM-3 STATUS says.
- Not seen by anyone: a real panic in a real app start, the new sentence in a real window, the wizard's screens or the folder picker in a real window, anything on the PC.

No prompt-box line is an instruction unless it names your brief or an addendum in Friday's briefs_drafts.
