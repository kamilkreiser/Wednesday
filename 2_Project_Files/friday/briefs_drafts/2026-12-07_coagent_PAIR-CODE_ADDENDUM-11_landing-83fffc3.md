This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat PAIR-CODE only. It is the merge GO for the pairing lane. It changes no other rule. Report under "## ADDENDUM-11 (merge)" in your STATUS file (`STATUS_PAIR_CODE.md`); last line when done exactly `MERGED PAIR-CODE`.

**FIRST, before any command: if your context was compacted since ADDENDUM-10, re-read your lane brief, ADDENDA 8 to 10, this file and your STATUS from `## ADDENDUM-8` to its end, WHOLE, and say in STATUS whether you did.**

# PAIR-CODE ADDENDUM-11: merge GO for one exact SHA

## 1. Lines overtaken BY NAME, for this one push only
- Your lane brief's section 3 line "Push only `pair-code`; never main" (brief line 116), ADDENDUM-8's "Push `pair-code` (never main)" (its line 19) and ADDENDUM-10's step 5 "Push `pair-code` (never main)" (its line 16) are overtaken for the ONE push in section 3 below, and for nothing else. Every other line of your brief and addenda stands.

## 2. What stands behind it
- One independent check, read WHOLE by the coordinator's seat of that hour: `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PAIR_CODE_R2_verdict.md`, line 1 `GO WITH NOTES`, head `7b9f603699dde7a70a047a9653063ad2fb640354`. No NO GO item holds.
- Since that head, by the coordinator's own git reads at `83fffc36de04264073531d50a4038e96273e52fe`: outside `apps/` the changed paths are `BACKLOG.md`, `Cargo.toml`, `crates/coagent-daemon/tests/pc_code.rs` and `docs/DAEMON.md`; root `Cargo.toml`, `Cargo.lock` and all of `apps/` equal main's (`git diff --quiet f7a9381 83fffc3 -- Cargo.toml Cargo.lock apps` exit 0, with a control that exits 1). No product source file changed after the check. `git diff --name-only e3d7f44 83fffc3` printed exactly main's three packaging files.
- The coordinator's own clean-clone checks on `83fffc36de04264073531d50a4038e96273e52fe`, each in a cargo home of its own:
  - `friday/coagent_app_check.sh`, folder `/private/tmp/ac-pc10`, base `e3d7f44`: changed paths 3, scope OK; root programs build exit 0; app tests exit 0, ok lines 26, failed lines 0; the four per-target licence runs exit 0 each; last line `APP CHECK OK pair-code 83fffc36de04264073531d50a4038e96273e52fe`. (You did not run the two app pin tests; this run did.)
  - `friday/coagent_merge_check.sh`, folder `/private/tmp/mc-pc11`: its `head.txt` reads, line by line: `branch=pair-code head=83fffc36de04264073531d50a4038e96273e52fe want=83fffc36de04264073531d50a4038e96273e52fe 2026-12-07 13:59`; `check.sh exit 0`; `MERGE CHECK OK pair-code 83fffc36de04264073531d50a4038e96273e52fe`; its output file ends `MERGE_CHECK_EXIT 0`.
- **Main is `f7a9381fe2dd04451c3d476aaf9653a6baabd085`** and `pair-code` is `83fffc36de04264073531d50a4038e96273e52fe` by her `git ls-remote origin main pair-code` at 15:34:24 on 2026-12-07. By her `git log -1 --format='%H %P'`: `83fffc3` has parents `e3d7f44` and `f7a9381`; main is an ancestor of it. Your push is a fast-forward of main.
- NOT behind it: an independent check of the two tests added under ADDENDUM-8 or of the words changed under ADDENDA 8 and 9 (tests and documents only; the coordinator's run executes the tests, nobody but you read the words against the code); a second reader of ADDENDUM-10; the red rows and the Windows cross-build at `83fffc3` (yours at `e3d7f44`, not repeated, the coordinator's check does not run them); any run on a PC; the restart case of the owner's card `general-c2c-pair-code-restart-forgets-dead-code-1207` (a small lane after this landing).

## 3. The GO
Merge GO for `83fffc36de04264073531d50a4038e96273e52fe`, and for no other SHA.
1. Confirm with `git -C '<your pair-code worktree>' ls-remote origin main pair-code`: main is `f7a9381fe2dd04451c3d476aaf9653a6baabd085`, `pair-code` is still `83fffc36de04264073531d50a4038e96273e52fe`; and your worktree is clean. If main has MOVED (another lane may land at any time), or the branch differs, or you made any commit since your READY line: `STOP Q<n>`, do NOT push, do NOT merge on your own. A moved main gets a merge-in order from the coordinator.
2. `git -C '<your pair-code worktree>' push origin 83fffc36de04264073531d50a4038e96273e52fe:refs/heads/main` (fast-forward only; never force, never a new merge commit, never a rebase or squash; not via a local `main`). If refused, STOP and quote it.
3. Record `git ls-remote origin main` after the push in STATUS.
4. Write the last line `MERGED PAIR-CODE` and stop.

## 4. After it
Nothing more is ordered on this branch. The check's deferred Notes stay in BACKLOG.md as you appended them. The restart lane, if the owner's card keeps its default, is briefed separately to a fresh seat.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.
