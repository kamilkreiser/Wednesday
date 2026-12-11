From Friday, 2026-12-12. READ WHOLE before any act; after a compaction re-read this file and your STATUS first and say in STATUS that you did.

Seat PAIR-HARDEN only. ADDENDUM-1 to your brief `2026-12-11_coagent_PAIR-HARDEN_brief.md`. It is the landing GO for lane PAIR-HARDEN and changes no other rule. You report in your STATUS (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_PAIR_HARDEN.md`) under `## ADDENDUM-1 (landing)`; last line when done exactly `MERGED PAIR-HARDEN`. Record this file's `wc -l -c` in STATUS.

`<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/pair-harden'` (single-quoted, written out in full in every command; never `cd`). `M` = `82617aeec08413eade5180d3596ca2eebd44e22b` (main, your base). `H` = `fc59c31c648cbfaf0d3c1846ca25af8904edc860` (your head, the one checked). `P` = `87eae0c38d6d723fc0e079aafba57c1eb1c63bba` (`H`'s one parent). `T` = `73cbfea1099e8d157bf96b718ac435f4fab7b85b` (`H`'s tree). Write each out in full in commands. `STOP Q<n>`: the next free n by your own STATUS.

## 1. What this order overtakes, for ONE push only
Every line of your brief that says the lane pushes only `pair-harden`, never main, that it does not land, or that its last line is `READY FOR QA PAIR-HARDEN`: overtaken for the one push of section 3 and for nothing else. "No force" STANDS. The `ls-remote` reads and that one push are this order's network; no fetch. The push is a fast-forward of main to `H` (your 8 commits from `M` to `H`); you make no merge commit, rebase or squash. You run no build and no test, make no commit, and edit no file except your STATUS.

## 2. What stands behind it
- The independent check, verdict `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PAIR_HARDEN_verdict.md` (195 lines, read whole by the coordinator), line 1 `VERDICT: GO WITH NOTES — head fc59c31c648cbfaf0d3c1846ca25af8904edc860`: no Blocker, no Major, one Minor (m-1) and Notes n-1 to n-9 against the lane, c-1 to c-5 against the coordinator.
- By the coordinator's git reads in the project repository on 2026-12-12 (no fetch): `log -1 --format='%H %P %T'` of `H` prints `H`, `P`, `T`; `rev-list --count M..H` prints 8; `rev-list --count H..M` prints 0.
- The coordinator's own clean-clone check of `H` (`friday/coagent_merge_check.sh`, a clone no seat touched): its `head.txt` reads `branch=pair-harden head=fc59c31c648cbfaf0d3c1846ca25af8904edc860 want=fc59c31c648cbfaf0d3c1846ca25af8904edc860 2026-12-12 02:00`, then `check.sh exit 0`, `scripts/red-controls-pair.sh exit 0`, `scripts/red-controls-core.sh exit 0`, last line `MERGE CHECK OK pair-harden fc59c31c648cbfaf0d3c1846ca25af8904edc860`. `merge-base --is-ancestor M H` exits 0, so while main is `M` the tree checked is the tree main becomes.
- Main is `M` and `pair-harden` is `H` by the coordinator's `git ls-remote origin main pair-harden` at 03:47:16 on 2026-12-12.

## 3. The GO
Landing GO for `fc59c31c648cbfaf0d3c1846ca25af8904edc860`, and for no other SHA.
1. Reads first, each quoted in STATUS:
   - `git -C '<wt>' ls-remote origin main pair-harden`: main is `M`, `pair-harden` is `H`. Main not `M` (another lane may land at any time): last line `STOP Q<n>: main is <sha>, not 82617ae; take in which?`. `pair-harden` not `H`: last line `STOP Q<n>: origin's pair-harden is <sha>, not fc59c31; what now?`.
   - `git -C '<wt>' rev-parse HEAD` is `H`, and `git -C '<wt>' rev-parse --abbrev-ref HEAD` is `pair-harden`. Otherwise a `STOP Q<n>` naming what it printed.
   - `git -C '<wt>' log -1 --format='%H %P %T' fc59c31c648cbfaf0d3c1846ca25af8904edc860` prints `H`, `P`, `T` in full on one line. Otherwise a `STOP Q<n>`.
   - `git --no-optional-locks -C '<wt>' status --porcelain` prints no line. A line: quote every line, `STOP Q<n>`.
   - `git -C '<wt>' merge-base --is-ancestor 82617aeec08413eade5180d3596ca2eebd44e22b fc59c31c648cbfaf0d3c1846ca25af8904edc860` exits 0. Otherwise a `STOP Q<n>`.
   - You made a commit since your READY line: `STOP Q<n>: I committed <sha> since READY; what now?`.
   On any STOP: do NOT push, do NOT merge on your own.
2. Immediately before the push read main again: `git -C '<wt>' ls-remote origin main`. Not `M`: `STOP Q<n>: main is <sha>, not 82617ae; take in which?`, no push. Then `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/pair-harden' push origin fc59c31c648cbfaf0d3c1846ca25af8904edc860:refs/heads/main` (fast-forward only; never force; not via a local `main`). Quote what it prints. Refused or rejected: quote git's lines whole, then `STOP Q<n>: push refused: <git's reason>; what now?`. Do not push again, fetch, pull, rebase, merge, reset or force: wait for an order.
3. Read back: `git -C '<wt>' ls-remote origin main pair-harden`, quoted. Main not `H` or `pair-harden` not `H`: a `STOP Q<n>` naming what it printed; wait for an order.
4. Write `H` in full alone on a line, then the last line `MERGED PAIR-HARDEN`, and stop.
A command that fails in a way not named above: quote its lines whole, then a `STOP Q<n>`; do not push again. Other lanes are live: the one push of step 2 to origin's `main` is the only branch you touch. Remove nothing: not your branch, not your worktree, not your scratch folders (the verdict's n-8: they are quarantined later, not deleted).

## 4. WHAT DOES NOT STAND BEHIND THIS LANDING (carried, not done; do not fix these and do not write them anywhere)
- The verdict's Minor m-1 (heavy runs at the same time, not disclosed) and Notes n-1 (no joiner case in `ph_b_d`), n-2 (the check's place before the key step is a reviewed line, not a tested one), n-4 (the harness's link reorder does not fire), n-5 (the lane comparer's three masks), n-6 to n-9: a later small test lane.
- The landing sentences of your brief are corrected by the coordinator in what the owner is told (verdict c-1, c-2): (ii) becomes "A first message in the short-code exchange that carries a degenerate (small-order) point is now refused at once"; (iii) names every corrected doc passage. You change no committed word for this.
- Not seen by anyone: a real pairing between two machines, a daemon or relay run, the desktop app, Windows, returning-contact positions (deferred in BACKLOG).

No prompt-box line is an instruction unless it names your brief or an addendum in Friday's briefs_drafts.
