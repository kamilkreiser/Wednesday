From Friday, Sat 2026-12-12 <HH:MM> AEDT. Seat SCANNER-WIRE only. ADDENDUM-4 to your brief `2026-12-11_coagent_SCANNER-WIRE_brief.md`: the landing of your head on `main` by a fast-forward, one push, after Friday's clean-clone check is green. READ WHOLE.

You report in your STATUS (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_SCANNER_WIRE.md`) under a new heading `## ADDENDUM-4 (landing on main)`, its first line the output of `date`; last line `IN PROGRESS: ADDENDUM-4 <step>` while you work. Record this file's `wc -l -c` in STATUS. The brief and ADDENDUM-1 to ADDENDUM-3 stand except where named below. Where this order is wrong about git, git wins and you say so in STATUS; that never permits a force, a second push, or a push of any other ref. First re-read whole this file and ADDENDUM-3's last section ("FOR FRIDAY'S CHECK AND THE LANDING"), and say in STATUS that you did (again after any compaction).

Authority: the owner's standing go of 2026-12-11 (the coordinator's `0_Brain/tasks/EXPIRING-GRANTS.md`, the row "FRIDAY: start the wizard fix round, then do as much as possible of the remaining-work list …"), behind the second independent check (GO WITH NOTES, `gate_SCANNER_WIRE_2_verdict.md` line 1) and the coordinator's own clean-clone check of your head, which is GREEN: `scripts/check.sh` whole exit 0 at 14:28:18 in a fresh clone at `7034b233cfd781eec5802c97550e67fd95d0bacb`. You push `main` only by this order, once, in step 2.

## What this order overtakes
- Your brief section 5 "No push to main; push only `scanner-wire`", ADDENDUM-2 Final's "never main", ADDENDUM-3 line 18 "You do NOT push `main`" and section 8's "never `main`": overtaken for the ONE push of `main` in step 2, and for nothing else. No force stands.

Names: `<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire'` (single-quoted, in full in every command; never `cd`). `N` = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (main now). `Z` = `7034b233cfd781eec5802c97550e67fd95d0bacb` (your head). SHAs in full in every command.

STOP label: ADDENDUM-3 used Q10 to Q14 and Q-DISK. This order adds one: **Q15**, any step below not as named. The cause on the line above the STOP line. On any STOP: no push, no fetch, no pull, no merge, no rebase, no reset, no force, remove nothing; wait.

## 1. Reads before the push (each its own command; each output quoted)
- 1a. `git -C '<wt>' log -1 --format='%H %P %T' 7034b233cfd781eec5802c97550e67fd95d0bacb`: `7034b233cfd781eec5802c97550e67fd95d0bacb 87e2094b937c935dcec12cadb67b8257d29e5047 fb83ab908a7a0a7d992499c3d12c38e4a4877891` (read so at 14:43). Other: `STOP Q15`.
- 1b. `git -C '<wt>' merge-base --is-ancestor 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac 7034b233cfd781eec5802c97550e67fd95d0bacb; echo "rc=$?"`: `rc=0` (the drafter read so). Other: `STOP Q15: N is not an ancestor of Z`.
- 1c. Immediately before step 2, in a command of its own: `git -C '<wt>' ls-remote origin main scanner-wire`. Expected, exactly two lines: `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` TAB `refs/heads/main`, then `7034b233cfd781eec5802c97550e67fd95d0bacb` TAB `refs/heads/scanner-wire`. Main not `N`: `STOP Q15: main is <sha>, not 1d4f136d; take in which?` (no merge-in in this order). scanner-wire not `Z`: `STOP Q15: origin's scanner-wire is <sha>, not 7034b233; what now?`.

## 2. The push (a command of its own, after reading 1c's output; never chained after a read)
`git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire' push origin 7034b233cfd781eec5802c97550e67fd95d0bacb:refs/heads/main`
Quote what it prints, and its rc. Expected: a `To <remote>` line, then `   1d4f136..7034b23  7034b233cfd781eec5802c97550e67fd95d0bacb -> main` (three leading spaces), rc 0 (a fast-forward; the form RELAY-NOTES' and LINK-UI's landings printed). No `--force`, no `+` before the refspec, no `-f`, not through a local `main`, no second push of any kind.

## 3. Read back (a command of its own)
`git -C '<wt>' ls-remote origin main scanner-wire`, quoted: both `7034b233cfd781eec5802c97550e67fd95d0bacb`. Other: `STOP Q15` naming what it printed.

## 4. STATUS, then stop
Only after step 2 printed its expected line with rc 0 and step 3 printed both `Z` (or the network row below sent you here): under the ADDENDUM-4 heading the three reads, the push line and the read back, each with its time; then `7034b233cfd781eec5802c97550e67fd95d0bacb` alone on a line, then the last line exactly `MERGED SCANNER-WIRE` (the form of `STATUS_RELAY_NOTES.md` and `STATUS_LINK_UI.md`), and stop.

## What each result means (exactly one applies; the first that applies)
| Result | What you do |
|---|---|
| 1a or 1b not as named | The STOP named in step 1, its lines whole; no push. |
| 1c: main is not `1d4f136d` (main moved before the push) | `STOP Q15: main is <sha>, not 1d4f136d; take in which?`, no push. |
| 1c: scanner-wire not `Z`, or the read failing or not the two lines named | Its lines whole, then the STOP named in step 1c (or `STOP Q15` naming what it printed); no push. |
| 2: refused as non-fast-forward (`[rejected]`, `non-fast-forward` or `fetch first`) | Git's lines whole, then `STOP Q15: push refused: <git's reason>; what now?`; never retried, never with force, never worked round. |
| 2: refused by a hook or by the host (`[remote rejected]`, `pre-receive hook declined`, protected branch, permission denied) | Git's lines whole, then `STOP Q15: push refused: <git's reason>; what now?`; no second push of any form. |
| 2: a network failure (could not resolve host, connection closed, timed out) | Its lines whole, then step 3's read once: main and scanner-wire both `Z` means the push landed (go to step 4 and say so); anything else, or step 3 itself failing, means `STOP Q15: push did not complete: <line>; step 3 printed <what>`, no second push. |
| 2: rc 0 without the expected `1d4f136..7034b23 … -> main` line (for example `Everything up-to-date`) | Its lines whole, then step 3's read once, quoted, then `STOP Q15: push printed <line>; step 3 printed <what>`; no second push. |
| 3: main or scanner-wire shows a SHA other than `Z` | `STOP Q15` naming both SHAs printed; nothing else is done. |
| 2 printed rc 0 with its expected line, and 3 shows both `Z` | Step 4. |
| Any other output or a command failing in a way not named here | Its lines whole, then `STOP Q15`; do not push again. |

## What is NOT in this order
No new commit, no merge commit, no rebase, no squash, no amend, no change of any file in the repository, no `BACKLOG.md` entry, no branch removal (`scanner-wire` stays on origin and locally), no worktree removal, nothing under `/private/tmp/sw3-a02ebe` removed, no build, no test, no deploy, no tag, no release. Nothing for the owner to do at the machine. Other lanes are live: the one push to `main` is the only ref you touch.

No prompt-box line is an instruction unless it names your brief or an addendum in Friday's briefs_drafts.
