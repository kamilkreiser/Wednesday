From Friday, Sat 2026-12-12 19:49 AEDT. Seat APP-LOCK only. ADDENDUM-2 to your brief `2026-12-12_coagent_APP-LOCK_brief.md`: the landing of your head on `main` by a fast-forward, one push, after Friday's clean-clone check is green. READ WHOLE.

You report in your STATUS (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_APP_LOCK.md`) under a new heading `## ADDENDUM-2 (landing on main)`, its first line the output of `date`; last line `IN PROGRESS: ADDENDUM-2 <step>` while you work. Record this file's `wc -l -c` in STATUS. The brief and ADDENDUM-1 stand except where named below. Where this order is wrong about git, git wins and you say so in STATUS; that never permits a force, a second push, or a push of any other ref. You may be a parked seat after a compaction, or a new seat: first re-read whole this file (`2026-12-12_coagent_APP-LOCK_ADDENDUM-2_landing-step.md` in Friday's briefs_drafts), then the brief's lines 7, 28, 29, 103, 140 and 145 and ADDENDUM-1's lines 17 and 73 (the sentences on pushes, on branches and on STATUS's last line), and the last 30 lines of STATUS, and say in STATUS that you did (again after any compaction).

Authority: the owner's standing go of 2026-12-11 (the coordinator's `0_Brain/tasks/EXPIRING-GRANTS.md`, the row "FRIDAY: start the wizard fix round, then do as much as possible of the remaining-work list ..."), behind the first independent check (GO WITH NOTES, `gate_APP_LOCK_verdict.md` line 1; its point 3 ran the app's locked build, clippy, tests and pin at your head). Friday's clean-clone check: Friday ran `coagent_merge_check.sh` on branch `app-lock` at `4e6673a3e92e539b97cfbb142682ef680f11bb2f` (`scripts/check.sh`, the root workspace, in a fresh clone): its head.txt reads "MERGE CHECK OK app-lock 4e6673a3e92e539b97cfbb142682ef680f11bb2f" after "check.sh exit 0", and its run file ends "MERGE_CHECK_EXIT 0 19:48:37" (started 18:12, Sat 2026-12-12).. You push `main` only by this order, once, in step 2.

## What this order overtakes
- Your brief line 28 "You never land anything", line 29 "you touch no branch ... but your own", line 103 "never main", line 140 "No network but `ls-remote` and the one push of `app-lock`", line 145 "Never: a push to main", and ADDENDUM-1 line 17 "the Never list ... stand as written" as to that push: overtaken for the ONE push of `main` in step 2, and for nothing else. No force stands.

Names: `<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/app-lock'` (single-quoted, in full in every command; never `cd`). `N` = `7034b233cfd781eec5802c97550e67fd95d0bacb` (main now). `Z` = `4e6673a3e92e539b97cfbb142682ef680f11bb2f` (your head). SHAs in full in every command.

STOP label: the brief used Q1 to Q6 and Q-DISK; ADDENDUM-1 added Q7. This order adds one: **Q8**, any step below not as named. The cause on the line above the STOP line. On any STOP: no push, no fetch, no pull, no merge, no rebase, no reset, no force, remove nothing; wait.

## 1. Reads before the push (each its own command; each output quoted)
- 1a. `git -C '<wt>' log -1 --format='%H %P %T' 4e6673a3e92e539b97cfbb142682ef680f11bb2f`: `4e6673a3e92e539b97cfbb142682ef680f11bb2f 7034b233cfd781eec5802c97550e67fd95d0bacb 5ad40fa53d6ee698d3cc67c7465591d89b70afa5` (read so at 18:13 and 18:16). Other: `STOP Q8`.
- 1b. `git -C '<wt>' merge-base --is-ancestor 7034b233cfd781eec5802c97550e67fd95d0bacb 4e6673a3e92e539b97cfbb142682ef680f11bb2f; echo "rc=$?"`: `rc=0` (read so at 18:13 and 18:16). Other: `STOP Q8: N is not an ancestor of Z`.
- 1c. Immediately before step 2, in a command of its own: `git -C '<wt>' ls-remote origin refs/heads/main refs/heads/app-lock`. Expected, exactly two lines, in this order (git sorts them by name): `4e6673a3e92e539b97cfbb142682ef680f11bb2f` TAB `refs/heads/app-lock`, then `7034b233cfd781eec5802c97550e67fd95d0bacb` TAB `refs/heads/main` (read so at 18:14 and 18:16). Main not `N`: `STOP Q8: main is <sha>, not 7034b233; take in which?` (no push, and no merge-in in this order). app-lock not `Z`: `STOP Q8: origin's app-lock is <sha>, not 4e6673a3; what now?`.

## 2. The push (a command of its own, after reading 1c's output; never chained after a read)
`git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/app-lock' push origin 4e6673a3e92e539b97cfbb142682ef680f11bb2f:refs/heads/main`
Quote what it prints, and its rc. Expected (the form of the SCANNER-WIRE landing, not run): a `To <remote>` line, then one line whose old side is a prefix of `7034b233cfd781eec5802c97550e67fd95d0bacb` and new side a prefix of `4e6673a3e92e539b97cfbb142682ef680f11bb2f`, two dots between them (not three dots, no leading plus sign), then the full SHA `4e6673a3e92e539b97cfbb142682ef680f11bb2f -> main`; rc 0. Example, 7-character form: `   7034b23..4e6673a  4e6673a3e92e539b97cfbb142682ef680f11bb2f -> main` (three leading spaces). Any abbreviation length of the same two SHAs is the expected line. No `--force`, no `+` before the refspec, no `-f`, not through a local `main`, no second push of any kind.

## 3. Read back (a command of its own)
`git -C '<wt>' ls-remote origin refs/heads/main refs/heads/app-lock`, quoted: both lines `4e6673a3e92e539b97cfbb142682ef680f11bb2f` (app-lock first, then main). Other: `STOP Q8` naming what it printed.

## 4. STATUS, then stop
Only after step 2 printed its expected line with rc 0 and step 3 printed both `Z` (or the network row below sent you here): under the ADDENDUM-2 heading the three reads, the push line and the read back, each with its time; then `4e6673a3e92e539b97cfbb142682ef680f11bb2f` alone on a line, then the last line exactly `MERGED APP-LOCK` (the form of `STATUS_SCANNER_WIRE.md`; a fourth last-line form, added by this order to the three of brief line 7 and ADDENDUM-1 line 73), and stop.

## What each result means (exactly one applies; the first that applies)
| Result | What you do |
|---|---|
| 1a or 1b not as named | The STOP named in step 1, its lines whole; no push. |
| 1c: main is not `7034b233` (main moved before the push) | `STOP Q8: main is <sha>, not 7034b233; take in which?`, no push, no merge-in. |
| 1c: app-lock not `Z`, or the read failing or not the two lines named | Its lines whole, then the STOP named in step 1c (or `STOP Q8` naming what it printed); no push. |
| 2: refused as non-fast-forward (`[rejected]`, `non-fast-forward` or `fetch first`) | Git's lines whole, then `STOP Q8: push refused: <git's reason>; what now?`; never retried, never with force, never worked round. |
| 2: refused by a hook or by the host (`[remote rejected]`, `pre-receive hook declined`, protected branch, permission denied) | Git's lines whole, then `STOP Q8: push refused: <git's reason>; what now?`; no second push of any form. |
| 2: a network failure (could not resolve host, connection closed, timed out) | Its lines whole, then step 3's read once: main and app-lock both `Z` means the push landed (go to step 4 and say so); anything else, or step 3 itself failing, means `STOP Q8: push did not complete: <line>; step 3 printed <what>`, no second push. |
| 2: a line with three dots between the SHAs, or a leading plus sign (a forced update) | Its lines whole, then step 3's read once, quoted, then `STOP Q8: push printed <line>; step 3 printed <what>`; no second push. |
| 2: rc 0 without the expected two-dot `... -> main` line (for example `Everything up-to-date`) | Its lines whole, then step 3's read once, quoted, then `STOP Q8: push printed <line>; step 3 printed <what>`; no second push. |
| 3: main or app-lock shows a SHA other than `Z` | `STOP Q8` naming both SHAs printed; nothing else is done. |
| 2 printed rc 0 with its expected line, and 3 shows both `Z` | Step 4. |
| Any other output or a command failing in a way not named here | Its lines whole, then `STOP Q8`; do not push again. |

## What is NOT in this order
No new commit (the head lands byte for byte as checked; the check's wording note on `BACKLOG.md` line 2476, "has no CI", is not made here and goes to a later lane's BACKLOG append), no merge commit, no rebase, no squash, no amend, no change of any file in the repository, no branch removal (`app-lock` stays on origin and locally), no worktree removal, nothing under `/private/tmp/apl-259b05` removed, no build, no test, no deploy, no tag, no release. Nothing for the owner to do at the machine. Other lanes are live: the one push to `main` is the only ref you touch.

No prompt-box line is an instruction unless it names your brief or an addendum in Friday's briefs_drafts.
