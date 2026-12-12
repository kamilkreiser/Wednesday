## FOR A NEW SEAT (read this section first; then the rest of this file whole)
You are a NEW seat, DAEMON-LEFTOVERS, on Opus, with no memory. You CONTINUE the lane that an earlier seat of the same name built on 2026-12-11 and 2026-12-12. Wherever this file says "your" (your brief, your STATUS, your head, your scratch, your saved list), it means the lane's, left by that earlier seat and now yours. Nothing you did caused the earlier seat to end.

The facts (the coordinator's reads of 17:38:57 to 17:39:00 AEDT today, re-made by a second reader between 17:40:30 and 17:42:25 AEDT; Step 0 re-reads the refs and the scratch folder):
- The STATUS file was last written at 11:26:40 today (580 lines, 113333 bytes); its last two lines are the SHA `58ef160ff9a6bd792f2dc1c3f664e3fcd24731c3` alone on a line, then `READY FOR QA DAEMON-LEFTOVERS`. The second independent check then returned NO GO at that head. The terminal session that held every seat on this Mac ended between 16:43:39 and 16:44:36 AEDT today (copied, not re-made: the coordinator's earlier order of today); how it ended is not established.
- The worktree `<wt>` exists; `rev-parse HEAD` printed `58ef160ff9a6bd792f2dc1c3f664e3fcd24731c3` and `rev-parse --abbrev-ref HEAD` printed `daemon-leftovers`. `ls-remote origin` printed `daemon-leftovers` at that same SHA and `main` at `7034b233cfd781eec5802c97550e67fd95d0bacb`.
- The scratch folder `/private/tmp/dl6-3019ce` exists and holds exactly 19 names: `cg6.sh`, `dry`, `dry-clean`, `edit`, `ff`, `ffD`, `ffD-target`, `logread`, `logread-target`, `logs`, `merge`, `mut`, `p2`, `p3`, `s2`, `scan`, `slot.sh`, `target`, `tools`. No `r7` is among them. `tools` holds the two links of ADDENDUM-6 "Where your builds go" (`cargo`, `rustup`, to the project's `coagent/tools/cargo` and `coagent/tools/rustup`) and `tmp` (the tests' and the red script's folders); `target/debug` exists.
- `pgrep -fl '/private/tmp/dl6-3019ce'` printed no line (control: `pgrep -fl 'Claude'` printed 801 lines): no process of the earlier seat was running.
- The STATUS file holds no line with `ADDENDUM-7` (count 0; control: `ADDENDUM-6` counted 3): the earlier seat never saw this order.
- NOT read by the coordinator or the reader: the worktree's `status --porcelain` (Step 0 reads it); whether `/private/tmp/dl6-3019ce/target` still holds a whole build of the head (a first build of yours may compile everything again).

What this means for you:
- DONE, not repeated: your brief's opening paragraph (the branch, the worktree cut from `origin/main`, the `d3f9f3f` checks) and its section 3 Item 0 (base measurements); ADDENDUM-6 Item 1 (A0, the scratch folder `/private/tmp/dl6-3019ce` and its `tools` links; the merge-in, commit `78e12ef57da6061af95b11f9e4f0ac4b457415ab`), its Items 2 to 8, Closing and Final. You cut NO worktree and make NO new scratch folder; every new folder of this round is under `<r7>` (Step 0).
- Used as they stand: ADDENDUM-6 "Where your builds go" (the exports in every cargo command, the socket-path bound, the disk floor; its links are made) and its heavy-run slot rule (the paragraph after Closing (g)). `scripts/env.sh` is sourced inside each cargo command, as this order's command form shows: that step is repeated every time.
- Your brief and ADDENDA 1 to 6 are in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/`: the brief `2026-12-11_coagent_DAEMON-LEFTOVERS_brief.md` (not its `_DRAFT` or `_READ-ONCE` twins), and exactly these six:
  `2026-12-11_coagent_DAEMON-LEFTOVERS_ADDENDUM-1_machine-slept-notice.md`
  `2026-12-11_coagent_DAEMON-LEFTOVERS_ADDENDUM-2_answer-Q3.md`
  `2026-12-11_coagent_DAEMON-LEFTOVERS_ADDENDUM-3_answer-Q10.md`
  `2026-12-11_coagent_DAEMON-LEFTOVERS_ADDENDUM-4_answer-Q12.md`
  `2026-12-12_coagent_DAEMON-LEFTOVERS_ADDENDUM-5_answer-Q12-again.md`
  `2026-12-12_coagent_DAEMON-LEFTOVERS_ADDENDUM-6_fix-round-after-no-go.md`
  The other files there with `ADDENDUM-7` in their names (drafts, notes, reader findings) are the coordinator's working papers, not orders. Read the brief, the six and your STATUS whole before Step 0 (the STATUS is long: it is the lane's memory).
- The earlier seat's helpers, read whole before you use them (neither is named in STATUS): `slot.sh` prints `df -g` of both disks, stops at 5 GiB or less on `/Volumes/Laptop-DEV`, and takes two `uptime` reads 20 s apart against 8.00 (the slot rule); `cg6.sh <tree> <target> <subcommand> <args>` runs cargo in this order's form and also sets `RUSTUP_TOOLCHAIN=1.100.0`, the channel `rust-toolchain.toml` pins at `H`. Where one is not what ADDENDUM-6 describes, say so in STATUS and use this order's command form.
- `H`'s saved `--list` for B4 is `/private/tmp/dl6-3019ce/logs/list_N.txt` (415 names; STATUS line 508 names it, taken in ADDENDUM-6 Closing (b) at `H`).
- `/private/tmp/dl6-3019ce/tools/tmp/m1-daemon-red/` holds the earlier seat's 228 row logs and `final_green.log` (last written 11:17 today); the red script does not empty that folder, so read each log's time before you quote it in B4.
- A process that is not yours is never stopped by you; other seats run heavy builds on this Mac: the slot rule before every heavy run of yours stands.
