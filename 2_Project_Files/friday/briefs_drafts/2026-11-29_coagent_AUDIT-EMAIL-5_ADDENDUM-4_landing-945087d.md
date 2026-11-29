This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat AUDIT-EMAIL-5 only. It is the merge GO. It changes no other rule. Report under "## ADDENDUM 4 (merge)" in your STATUS file; last line when done exactly `MERGED AUDIT-EMAIL-5`.

If your context was compacted while you waited (about two hours): re-read your brief, its addenda 1 to 3 and your STATUS file WHOLE before doing anything, and say so in STATUS.

# AUDIT-EMAIL-5 ADDENDUM 4: merge GO for one exact SHA

## 1. What stands behind it
- The independent check: `VERDICT: GO WITH NOTES — head 0609a3f6612134f3a50d1e14cefb09b60c0e0c2e`: `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_AUDIT_EMAIL_5_verdict.md` (the coordinator read it whole). Its one Minor is corrected by your commit `945087d`; its Notes are NOT a further round on this branch: do NOT edit anything for them.
- Your merge of main and your correction line (addendum 3): head `945087df630682d89bba4751ab79371842472471`. The coordinator's own read verbs in the project repository: `945087d` sits on `f194567`, whose parents are exactly `0609a3f` and `86c79db`; `git show --numstat 945087d` is `1 0 docs/M0-OUTCOMES.md`; `git diff 0609a3f 945087d` over `crates/coagent-audit`, `docs/AUDIT.md` and `scripts/red-controls-audit.sh` is 0 bytes; `git diff --name-only 86c79db 945087d` lists 12 paths.
- **Main is still `86c79db2c0c55d800b3449ca913169ebc10493b2`** and `audit-email-5` is `945087df630682d89bba4751ab79371842472471` by her own `git ls-remote` after her merge check ended (2026-11-30 09:53): main is the second parent of your merge commit, so your push is a fast-forward.
- Her clean-clone merge check (her own clone, target and cargo home, under `/private/tmp`) on `945087d`: `scripts/check.sh` exit 0 (its log's last line `CHECK OK: fmt, clippy, test, deny all passed`; 255 lines holding `test result: ok`, 0 holding `test result: FAILED`, by grep); `scripts/red-controls-audit.sh` WHOLE, exit 0: "rows: 198 cfg rows + 2 source-mutant rows", 0 lines holding `NOT-RED`, `GREEN: 345 tests ok`, `RED CONTROLS OK: every guard went red under its control, on its property, and green without`. Last line `MERGE CHECK OK audit-email-5 945087df630682d89bba4751ab79371842472471`. She did not count the red rows one by one and did not compare test names against main's check log.

## 2. The GO
Merge GO for `945087df630682d89bba4751ab79371842472471`, and for no other SHA.
1. Confirm: `git ls-remote origin main` is `86c79db2c0c55d800b3449ca913169ebc10493b2`, `git ls-remote origin audit-email-5` is still `945087df630682d89bba4751ab79371842472471`, your worktree clean. If either differs, or you made any commit since, STOP and say so (then do NOT push; write `STOP Q<n>`).
2. `git push origin 945087df630682d89bba4751ab79371842472471:refs/heads/main` (fast-forward only: main is an ancestor of that commit; never force, never a new merge commit, never a rebase; not via the local `main`). If refused, STOP and quote it.
3. Record `git ls-remote origin main` after the push in STATUS.
4. Then write the last line `MERGED AUDIT-EMAIL-5` and stop. Nothing else: no entry in CLARIFICATIONS is owed by this addendum.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.
