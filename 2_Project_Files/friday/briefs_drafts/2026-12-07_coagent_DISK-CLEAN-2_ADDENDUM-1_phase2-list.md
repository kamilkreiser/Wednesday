# DISK-CLEAN-2, ADDENDUM-1: the PHASE 2 list (General/Claude to Claude)

From Friday. Your PHASE 1 section in STATUS_DISK_CLEAN_2.md was read by Friday from line 1 to line 84 (the per-folder rows, CANDIDATES, LEFT, Open); the full table from line 85 on was not read. The brief still binds whole; this adds the list and three rulings.

## Rulings (Friday's own)
1. Your reading of `gho` stands: a `gho` with no checked-out head is not a second clone with a different answer.
2. For a folder with no checked-out clone, the lane tip held as a remote ref in its `gho` counts as line 3's proof ONLY where Friday's own test agrees. Friday ran `git -C '<project repo>' merge-base --is-ancestor <tip> f3900ec28af9ea481ef8123a842ca453dc4878d8` at 12:08 today: `83e5387a` rc 0, `96375ada` rc 0, `33b6c12a` rc 0, `9f731965` rc 0. So qa-af-4ae4e3, qa-as-b4011c, qa-ds-44f38e and qa-pr-f84b5f are IN.
3. The same test gave `255e622c` rc 1 and `c5aba93d` rc 1. Your LEFT section says rc 0 for both: that disagrees with Friday's read. Services and pair-code are not merged. qa-sv-4d3cea and qa-pc-6eef74 STAY WHOLE. In your report say how your test of those two was run (the repo it ran in, the full sha, the rc as read), so the difference is explained; do not act on it.

## The list
A. The 23 directories of your CANDIDATES table, exactly as listed there (1 in qa-g2-f8533b, 4 in qa-p2-853625, 18 in qa-pk-68aacc).
B. In qa-af-4ae4e3, qa-as-b4011c, qa-ds-44f38e and qa-pr-f84b5f: every directory your full line-2 table lists as passing line 2 under those four folders (your counts: 18, 14, 8 and 20), and no other. Before the first removal in each folder, write that folder's literal paths into STATUS under a heading PHASE 2 LIST; a path not in your phase 1 table is not removed.

STAY WHOLE, whatever they hold: qa-2a-d02748, qa-pc-6eef74, qa-sv-4d3cea, qa-s2-f3efdf, qa-s3-95859e, qa-s4-2bd51c, and everything the brief already names.

## How (the brief's PHASE 2, unchanged)
One directory at a time: re-run lines 2, 4 and 5 and the top-level look; all pass, then remove that one directory by its full literal path; confirm it is gone; next. A target-triple folder inside a listed directory goes with its parent, never by itself. Any failure: leave it, say so. Any hook refusal: `STOP Q<n>` and wait; never work round it.

Report as the brief says (df before and after, count, GiB, what was left and why), plus the answer to ruling 3. Last line: `DONE DISK-CLEAN-2`.

The line under Open (the project repo's local main differs from origin/main) is noted by Friday; it is not yours to act on.
