FOR FRIDAY: the drafter's notes on the QA-FRIDAY-WAKE-PACK check pair, 2026-12-07. Not for the check seat.

Files: `..._QA-FRIDAY-WAKE-PACK_check_brief.md` (opened first, whole) and `..._QA-FRIDAY-WAKE-PACK_AFTER-BLIND.md` (opened after the blind list). Both end in an empty RULED section for you.

## Slots
None left. HEAD `7fc0974e2202532794030b5ecb30a6325a7d88b8` = lane STATUS line above `READY FOR QA` and `git -C WT rev-parse friday-wake-pack-1207` (RUN). BASE `c5667fbc5ee09c40670b03bf512839e621aa2544` = lane STATUS "BASE" and `git -C WT rev-parse HEAD~1` (RUN). If the lane commits again before launch, both files need the new HEAD.

## Choices made, with both shapes
1. **Last line vs grading words.** Your order gave a two-way last line; the form uses GO / GO WITH NOTES / NO GO. Chosen: verdict line 1 is three-way, the last line two-way (GO WITH NOTES → `VERDICT GO FRIDAY-WAKE-PACK`). Other shape: only GO / NO GO throughout.
2. **No real builder run, no tests suite run.** The check uses a stub `wake_pack.py` only; condition 6 is proved by stub exit 3. Other shape: allow one `python3 TREE/2_Project_Files/wake/wake_pack.py --seat friday --out SCR/...` (its only write is `--out`, per the second read F6) to re-measure the budget, and one `tests/run.sh` to verify the P07 claim. Excluded to keep the check read-only and inside an hour; the P07 claim is offered in AFTER-BLIND as an optional `patch --dry-run`.
3. **Mutants only on lines that run** (comment lines cannot turn a run red). Other shape: a grep-based proof for the comment's words. Put to you as AFTER-BLIND point 4.
4. **The literal shas in git commands.** "HEAD" in the brief means the branch head; in TREE git's own HEAD is main, so commands carry the shas typed out. Other shape: name them HEADSHA/BASESHA.
5. **The check may READ `run_tests.py:812-818`** for the stub shape, never run or cite the lane's harnesses. Other shape: no look at it at all (more independent, slower).
6. **Six blind attacks** as the form; P9 then asks for a mutant on every running changed line (the drafter counts eight in AFTER-BLIND), so the six is a cap on the blind list only.
7. **Size.** The nine conditions verbatim take about a third of the check brief; the rest was cut to fit 10 KB. Other shape: cite the conditions by file and line instead of quoting them (shorter, but the order asked for her words).

## Not read at source
- `doctor.sh`, `wake_pack.py`, `handover.sh`: not opened; all statements about them come from the lane STATUS and the second read (marked REASONED in AFTER-BLIND).
- The lane's scratchpad outputs (`/private/tmp/claude-501/s/552104817990/scratchpad`): exist (ls -d), not opened.
- The lane commit's body: not read beyond its subject.

## Before a check is spent: possible send-backs (each unverified by Friday)
- **None blocking, by the drafter's read.** The four hunks match the lane brief's step 4 and ADDENDUM-1, the backup equals BASE's launcher (cmp rc 0, RUN), HEAD is not on main (RUN).
- Optional, cosmetic: the dated line was prefixed onto an existing comment line (L:289, 112 characters) instead of standing as its own line as step 4(e) worded it. Sending it back costs a new HEAD and changes the patch -R line and the byte count; the drafter would not.
- Process, for your ruling, not the seat's to fix: the seat ran TREE's `handover.sh write --stdin` through the `HANDOVER_TREE` seam into its own scratch tree (lane STATUS :146). TREE has no `STATE-friday*` (ls, RUN).

## For the merge (yours, outside the check; REASONED, unverified by Friday)
- TREE has no `0_Brain/tasks/STATE-friday.md` (RUN). Merged before it exists, every Friday boot takes the no-STATE fallback, and the notice's first act is a panel message to Kam each launch; its last sentence (L:984) is also false for that case. The second read's N3 said: merge only after STATE-friday.md exists.
- A bash already running L from TREE when the file changes: git replaces files by new inode, so a running launcher keeps its old copy (REASONED); whether `patch -R` (the revert line) rewrites in place on this machine was not checked. Revert or merge with no live seat launched from TREE's L, or accept the risk. At the drafter's read `pgrep -fl 'Launch_Wednesday|Launch_Friday'` printed nothing.
- The pickup seed drops six of seven sections (lane STATUS :181-182): the first STATE block must be hand-written and is over the 10,000-byte cap as carried (lane STATUS :195). Not this check's scope.
