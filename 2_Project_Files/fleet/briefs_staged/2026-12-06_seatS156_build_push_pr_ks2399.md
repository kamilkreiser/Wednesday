# BRIEF: Seat S 156th, Secuura/Blockchain-S. RAISE seat (Sonnet, routing row C1: "raise ... push, write the PR text"). KS-2399: build the measured ten-advisory bump, ONE commit, push through the hook, ONE PR, READY FOR QA, then STOP. Nothing merges, nothing deploys.

This brief is SHORT on purpose: five seats today filled their context on long layered briefs. Your recipe is Seat S 155th's HANDOVER, not this file.

## CONTEXT RULES (read first)
- Open NO memory note except the S 152nd note. Read this brief once, then `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-06_seatS-155th/HANDOVER.md` WHOLE (48 lines). Its FINAL block is your recipe; its line 21 ("the decision now sits with Wednesday and Kam") is STALE: the ruling is its line 7 (option a).
- Long outputs go to files in your record folder; read back counts, rc and the needed lines only. Your pane statusline is the instrument; Wednesday reads it and will mail you if you must hand over.
- NO `cd` (absolute paths), zsh rules (no unquoted word starting with an equals sign), never `rm` (use `mv -n`), never `--no-verify`, never a baseline row, never `npm ci` inside a workspace member, keys only inside python, never printed.

## IDENTITY
Seat S 156th; record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatS-156th/` (P2). Ordinal (Wednesday's read 2026-12-06): `/usr/bin/grep -i -c -E '^## .*seat s 156th'` over history.md = 0, control 'seat s 155th' = 1. Re-run it. Mail: subjects `[Secuura/Blockchain-S -> Wednesday] <KIND> ... (Seat S 156th)`, body line 1 `Seat S 156th`, to Wednesday's inbox only, no at-sign, no cc.

## STATE (from S 155th's HANDOVER; re-measure each)
- Clone `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-s153-base` at develop `1d4c4cfe78f30fcca7f1da65f9a20cd3368deebd`, porcelain 0, core.sshCommand and core.hooksPath set (licensed). Yours to build and push from.
- Ticket KS-2399 (filed 2026-12-06, priority 1, In Progress; branchName `feature/ks-2399-ten-npm-advisories-refuse-every`).
- The build script `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-06_seatS-155th/tools/build_s155.sh` (NEVER RUN): branches off base (refuses if develop moved), refreshes 17 locks byte-equal to S 155th's dry runs, applies route A (one override line in root, services/governance, services/originate package.json), asserts the tree equals the measured scratch tree `9022c7fdc2282f246b5507b19f9389e7974854f4`. The commit message file is S 155th's `mail/commit_msg.txt`.

## YOUR STEPS (exactly S 155th's HANDOVER FINAL block steps 1 to 7)
1. Boot: preflight saved verbatim; `gh auth status` names kksecura; `ls-remote origin refs/heads/develop` equals `1d4c4cfe78f3` (a moved develop is a STOP and a QUESTION).
2. Run the build script with the branch name above, output to P2/evidence/build.log; expect 17 lines `byte-equal to the dry run: True`, three route-A locks byte-equal, and `equal: YES` against tree 9022c7fd. Any other result: STOP and QUESTION.
3. ONE commit, identity through the environment only (as the HANDOVER says), message from the file; read back: one parent = develop, exactly 20 files (17 locks, 3 package.json), subject starts `Refs KS-2399:`.
4. Mail a STATUS with the commit sha and file count, then a one-line QUESTION `push now? (Seat S 156th)` and WAIT for Wednesday's answer.
5. On the answer: the push-tree install and the queue push exactly as the HANDOVER's push steps (S 152nd's `push_install_s152.py` and `push_driver_s152.sh`, re-keyed by counted derive; legs 6 and 7 must be green on the branch). Quote the hook's verdict line verbatim.
6. The PR: base develop, title starting `Refs KS-2399:`, body with Test Evidence (dated figures from S 153rd to S 155th's evidence, named as theirs), "Before this deploys: nothing deploys from this PR; deploy is Kam's tap", and the NOT COVERED list from HANDOVER step 6 (test-exclude 6.0.0 under glob 14; the root glob selector `^14.0.2`; the stale GHSA-gcqx row; the mobile lock KS-1981). Refs KS-2398 and KS-1894; closes nothing.
7. ONE KS-2399 comment naming the PR (the filing/comment tools re-keyed from S 155th's `linear_s155.py`; read back), then mail `READY FOR QA, KS-2399, PR <n>, tier 1 (Seat S 156th)` with the PR number and its head sha read from origin, and STOP.
8. WRAP on Wednesday's word: history entry, HANDOVER, DECLARED, watcher stopped and shown, vault note by explicit path.

## AUTHORITY
The build is Wednesday's commission under the measured plan S 155th sent (plan ANSWER 2026-12-06T04:05Z; ticket licence C 04:07Z; route-A ruling option a 04:11Z, all in S 155th's mail folder as .licence files). Route A rests on Kam's card `secuura-glob-minimatch-advisory-freeze-1031` = b (31 Oct): read it with `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-glob-minimatch-advisory-freeze-1031`. Merging is NOT yours: a tier 1 QA gate, then Wednesday's head-pinned GO to a merge seat under the open-ended register row "We approve and merge our own TESTED Platform K work".

## RULED BY KAM, NOT YET IN AN ARTEFACT
- `secuura-glob-minimatch-advisory-freeze-1031` = b (31 Oct 2026): "Force the new major versions now"; it lands in this PR's route-A override lines and its body's not-covered line about test-exclude. Kam was told on the panel today that this case was decided under it, with an offer to revert.

## OUT OF SCOPE
KS-937 (its successor re-applies after this merges), KS-2393, any deploy, any other PR or ticket, the mobile lock, the stale baseline row, the test-exclude fix (a follow-up on KS-1894).

PROVENANCE:
- recipe, state, tools, evidence | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-06_seatS-155th/HANDOVER.md (read whole by Wednesday) | read 2026-12-06
- ordinal counts | /usr/bin/grep -i -c over /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-06
- route-A authority | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-glob-minimatch-advisory-freeze-1031 | read 2026-12-06
- routing row C1 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/specs/model-routing.md line 91 | read 2026-12-06
- merge authority row | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md, row "We approve and merge our own TESTED Platform K work" | read 2026-12-06

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-06 15:15 | Wednesday: steps match S 155th's HANDOVER FINAL block; its stale line 21 named; the push waits for a push-now answer; no merge, deploy or baseline; ordinal counts read this session
