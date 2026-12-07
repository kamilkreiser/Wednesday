This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat PACKAGING-2C only. It is the merge GO for the packaging 2C lane. It changes no other rule. Report under "## ADDENDUM-3 (merge)" in your STATUS file (`STATUS_PACKAGING_2C.md`); last line when done exactly `MERGED PACKAGING-2C`.

**FIRST, before any command: if your context was compacted since ADDENDUM-2, re-read your lane brief, ADDENDA 1 and 2, this file and your STATUS, WHOLE, and say in STATUS whether you did.** `<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/packaging-2c'` (single-quoted).

# PACKAGING-2C ADDENDUM-3: merge GO for one exact SHA

## 1. Lines overtaken BY NAME, for this one push only
- Your lane brief's line "**Push** `packaging-2c` only. Never main, and no merge." (brief line 23): the words "Push `packaging-2c` only. Never main" are overtaken for the ONE push in section 3 below, and for nothing else. The words "and no merge" of that line stand, as ADDENDUM-2 (its line 8) says they bind again: the push below is a fast-forward of main to a commit you already made; it is NOT a new merge, and you make no merge commit, here or after. "Merge GO" and `MERGED` in this file name that push.
- ADDENDUM-2's step 5 words "push `packaging-2c` only (a plain fast-forward of the branch; never main)" and its closing "Then wait" paragraph: overtaken by this file, which is the landing addendum that paragraph names.
- Your brief's end line (`READY FOR QA PACKAGING-2C`) and ADDENDUM-2's last line (`READY FOR MERGE CHECK PACKAGING-2C`) stay in STATUS as history; the last line of STATUS after this order is `MERGED PACKAGING-2C`.
Every other line of your brief and addenda stands. You edit no file in this order except your STATUS.

## 2. What stands behind it
- One independent check, verdict `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PACKAGING_2C_verdict.md`, line 1 `GO WITH NOTES`, line 2 `head 554bc49eabc366c6c7ea38e36dc463f97101fff4` (both lines read by this coordinator seat today; the verdict whole was read by the coordinator seat of an earlier hour). No NO GO item holds.
- Since that head, by the coordinator's own git reads at `c2f59eb8d130cb592ea3a9e8f101737b1141abdb`: `git log -1 --format='%H %P'` gives parents `554bc49eabc366c6c7ea38e36dc463f97101fff4` and `83fffc36de04264073531d50a4038e96273e52fe`; `git diff --name-only 554bc49 c2f59eb` prints 16 paths (main's, from the pairing lane); `git diff --quiet 554bc49 c2f59eb -- apps` exits 0, so everything under `apps/` is byte-identical to the checked head; `git diff --name-only 83fffc3 c2f59eb` prints exactly `apps/desktop/src-tauri/tests/pk_scripts.rs`, so outside that one file the tree equals main's.
- The coordinator's own clean-clone check on `c2f59eb8d130cb592ea3a9e8f101737b1141abdb`, in a cargo home of its own: `friday/coagent_app_check.sh`, folder `/private/tmp/ac-2c2`, base `83fffc36de04264073531d50a4038e96273e52fe`: its `head.txt` reads, line by line: `branch=packaging-2c head=c2f59eb8d130cb592ea3a9e8f101737b1141abdb want=c2f59eb8d130cb592ea3a9e8f101737b1141abdb base=83fffc36de04264073531d50a4038e96273e52fe 2026-12-07 15:42`; `changed paths: 1`; `scope OK`; `root programs build exit 0`; `app tests exit 0; ok lines 26; failed lines 0`; `deny aarch64-apple-darwin exit 0`; `deny x86_64-apple-darwin exit 0`; `deny x86_64-pc-windows-msvc exit 0`; `deny aarch64-pc-windows-msvc exit 0`; `APP CHECK OK packaging-2c c2f59eb8d130cb592ea3a9e8f101737b1141abdb`; its output file ends `APP_CHECK_EXIT 0`. Your own test file ran in it (`test pk_scripts ... ok` in its app test log).
- The root workspace at this head was not run again by the coordinator: outside `apps/` the tree equals main `83fffc3`, whose root check passed in the coordinator's clean clone today (`MERGE CHECK OK pair-code 83fffc36de04264073531d50a4038e96273e52fe`, folder `/private/tmp/mc-pc11`).
- **Main is `83fffc36de04264073531d50a4038e96273e52fe`** and `packaging-2c` is `c2f59eb8d130cb592ea3a9e8f101737b1141abdb` by her `git ls-remote origin main packaging-2c` at 15:45:53 on 2026-12-07. `git merge-base --is-ancestor 83fffc3 c2f59eb` exits 0: main is an ancestor of your head. Your push is a fast-forward of main.
- NOT behind it: an independent check of the merge commit itself (it brings main's own files and changes none of yours; the coordinator's git reads above are the evidence); the verdict's Minor items and Notes (the next packaging round's list); any run on a PC; any build of the installer.

## 3. The GO
Merge GO for `c2f59eb8d130cb592ea3a9e8f101737b1141abdb`, and for no other SHA.
1. Confirm with `git -C '<wt>' ls-remote origin main packaging-2c`: main is `83fffc36de04264073531d50a4038e96273e52fe`, `packaging-2c` is still `c2f59eb8d130cb592ea3a9e8f101737b1141abdb`; `git -C '<wt>' rev-parse HEAD` is that sha; `git --no-optional-locks -C '<wt>' status --porcelain` prints nothing. If main has MOVED (another lane may land at any time), or the branch differs, or you made any commit since your READY line: `STOP Q<n>`, do NOT push, do NOT merge on your own. A moved main gets a merge-in order from the coordinator.
2. `git -C '<wt>' push origin c2f59eb8d130cb592ea3a9e8f101737b1141abdb:refs/heads/main` (fast-forward only; never force, never a new merge commit, never a rebase or squash; not via a local `main`). If refused, STOP and quote it.
3. Record `git -C '<wt>' ls-remote origin main packaging-2c` after the push in STATUS.
4. Write the last line `MERGED PACKAGING-2C` and stop.

## 4. After it
Nothing more is ordered on this branch. The next packaging round is briefed separately to a fresh seat.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.
