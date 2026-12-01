# Drafter report, gate 433 commission (2026-12-01)

## Facts in the task's list found wrong or incomplete
- C1. "glob across 17 lock files ... 4 4 on anchoring and nft-certificate": the glob rows are in THREE locks and FOUR rows, not two locks. The root lock also carries two glob 14.0.3 rows (node-pg-migrate/node_modules/glob and rimraf/node_modules/glob) [seat brief fact 5; seat mail 03: "3 glob locks (anchoring, nft-certificate, root)"]. The task's numstat list (root 11 9) is consistent with that; only its prose omits the root's glob rows. The commission says so in fact 5.
- C2. Reachability line names cross-spawn only in mcp-server and originate; the brief's census puts cross-spawn 7.0.6 in 16 locks (root, 14 standalone, mobile), so "installed in" is not limited to those two. The commission carries both as [C] and asks the gate to re-measure.
- C3. "Stale baseline row left": the baseline file holds the id GHSA-gcqx-w48m-w2h4 twice (grep -c 2 in the seat's worktree). Not wrong, but the gate is told not to treat the row staying as a finding and to treat any file change as one.
- No other carried fact contradicted the seat's mails 03 to 07 (numstats, legs 4 distinct/5 baselined, 3 match/3 baselined, 75/75, probe output, mobile lock).

## Could not establish
- The PR, its body, its real head, the real READY mail: not read (not yet exist for the drafter). Whether the pushed head equals 54e085b1b3a1.
- Develop's live tip, open PR 2099's state, other open PRs on the locks: not read.
- Whether glob 14.0.6 declares the same range (the seat says so from cached packuments); left as a gate check.
- The brief's lines were cut to 700 characters when read; the tails of facts 6 and 7 and of ITEM 1 lines were not read.
- Gate 350's verdict.md was read only to its first 12 lines; the 22 KB body was not read whole.
- The seat's HANDOVER FINAL block was still empty.

## Placeholder lines in COMMISSION.md
- {{PR_NUMBER}}: lines 1, 12, 44 (title; subject bullet 1; verdict format line, which also holds {{HEAD_SHA}} and the finding id G433-{{PR_NUMBER}}-N).
- {{HEAD_SHA}}: lines 12 (twice) and 44 (twice... once in the verdict line 1 template, once in the head sentence).
Fill both on all three lines before launch.
