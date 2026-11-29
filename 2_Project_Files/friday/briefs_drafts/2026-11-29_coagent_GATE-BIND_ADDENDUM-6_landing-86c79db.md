This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat GATE-BIND only. It is the merge GO. It changes no other rule. Report under "## ADDENDUM 6 (merge)" in your STATUS file; last line when done exactly `MERGED GATE-BIND`.

**FIRST, before any other act: you were compacted while you waited (your pane showed it at 04:35 on 2026-11-30). Re-read WHOLE, in this order: your brief `2026-11-29_coagent_GATE-BIND_brief.md`, its addenda 1 to 5 beside it, and your STATUS file. Say in STATUS that you did, with the line count of each file as you read it.**

# GATE-BIND ADDENDUM 6: merge GO for one exact SHA

## 1. What stands behind it
- The second independent check: `VERDICT: GO WITH NOTES — head 86c79db2c0c55d800b3449ca913169ebc10493b2`: `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_GATE_BIND_R2_verdict.md` (176 lines; the coordinator read it whole). Its Notes N-1 to N-6 are NOT a further round on this branch: do NOT edit anything for them. N-2 (an over-bound event replaces a live witness and no test reads it; it fails closed) is owed by the next daemon lane.
- Your head is one line of history on main: `git log --format='%h %p' 4aa9104..86c79db` prints four commits, each the next one's parent, the oldest on `4aa9104` (the coordinator's read in the project repository, 2026-11-30 after her merge check ended). So no merge of main is needed and your push is a fast-forward.
- **Main is still `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`** and `gate-bind` is `86c79db2c0c55d800b3449ca913169ebc10493b2` by her own `git ls-remote` in that same read.
- Her clean-clone merge check (her own clone, target and cargo home, under `/private/tmp`) on `86c79db`: `scripts/check.sh` exit 0 (its log's last line: `CHECK OK: fmt, clippy, test, deny all passed`; 254 lines holding `test result: ok`, 0 holding `test result: FAILED`, counted by grep); `scripts/red-controls-daemon.sh` WHOLE, exit 0: 208 lines holding `RED (as required)`, then `final clean run: green (82 test binaries; ignored under rulings: 2)`. Last line `MERGE CHECK OK gate-bind 86c79db2c0c55d800b3449ca913169ebc10493b2`. She did not compare test names against main's check log.

## 2. The GO
Merge GO for `86c79db2c0c55d800b3449ca913169ebc10493b2`, and for no other SHA.
1. Confirm: `git ls-remote origin main` is `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`, `git ls-remote origin gate-bind` is still `86c79db2c0c55d800b3449ca913169ebc10493b2`, your worktree clean. If either differs, or you made any commit since, STOP and say so (then do NOT push; write `STOP Q<n>`).
2. `git push origin 86c79db2c0c55d800b3449ca913169ebc10493b2:refs/heads/main` (fast-forward only: main is an ancestor of that commit; never force, never a new merge commit, never a rebase; not via the local `main`). If refused, STOP and quote it.
3. Record `git ls-remote origin main` after the push in STATUS.
4. **Outside the repository, TWO rulings of the owner for `coagent/1_Project_Definition/CLARIFICATIONS.md`**, as the next two free C-numbers in the order below (read the last number by program; do not assume it: the coordinator's read today shows the last heading as C-30), each in the form of the entries before it (heading with time and card, a Context line that is the coordinator's, "The ruling, verbatim:", the quote), by program, the file before a byte prefix of the file after. Each ruling is the ONE line between its markers, copied by program; report each C-number and the length your program reads. Nothing of that file is committed. Your brief's sentence that you write nothing in that file is lifted for these two entries alone.

   **First entry.** Time: 2026-11-29 22:49:40 (live board). Card: `general-c2c-gate-callid-plugin-runs-1129`. Context line: "The lane GATE-BIND could not show, without a real session, that the plugin path carries the call id the gate binds a read to. The card asked for up to three short model runs on the Mac for that one measurement; with none, the lane would not merge before the measurement. Two of the three were used; the measurement is recorded in docs/DAEMON.md and docs/M0-OUTCOMES.md." The coordinator's program reads 78 characters.

BEGIN-RULING-1
Decision general-c2c-gate-callid-plugin-runs-1129: a — Yes, up to 3 short runs
END-RULING-1

   **Second entry.** Time: 2026-11-30 06:55:45 (live board). Card: `general-c2c-disk-full-old-build-output-1130`. Context line: "The drive that holds the project was full. The card asked whether one seat may delete the cargo build output of this project's merged lanes, each folder proven first, records kept. The coordinator read the answer as the exception to this project's rule 3 (never delete: move to quarantine) for that one job and for the 355 folders of one checked list alone; rule 3 stands for everything else. The record of the job is coagent/5_Project_History/STATUS_DISK_CLEAN.md." The coordinator's program reads 100 characters.

BEGIN-RULING-2
Decision general-c2c-disk-full-old-build-output-1130: a — Yes, delete the merged lanes' build output
END-RULING-2

5. Then write the last line `MERGED GATE-BIND` and stop. Nothing else.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.
