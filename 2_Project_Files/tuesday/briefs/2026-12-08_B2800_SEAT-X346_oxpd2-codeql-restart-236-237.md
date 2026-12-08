From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X346 (kit B2800), lane CQ: restart CodeQL on the heads of PRs 236 and 237 by ONE EMPTY commit on each branch.** No file changes, no build, no test, no merge (Tuesday lands). Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`, newest Opus for every agent). Marks: MEASURED, DERIVED, PREDICTED.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`2_Project_Files` READ ONLY); `<lane>` = `<project>/.tools/b2800-x346`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2800/kit-tools`; `<briefs>` = `<project>/1_Project_Definition/Briefs`. Never `cd`; absolute single-quoted paths.

| PR | branch | recorded head (MEASURED GET 10:09) | tree |
|---|---|---|---|
| 236 | `b2795/x344-oxg-306` | `b07e86a8acbc17aab45ab019a4d3810c7983cd83` | `b1fdfe51` |
| 237 | `b2794/x343-up-settings-link` | `142a12a4564b33af66eebff447610cab0e2e55fa` | `a21bde30` |

Both have one parent, main `2272b752cac80e457a17ca5ad68d62d2b12530fe` (MEASURED).

## WHY (MEASURED by GET)
Each head reads 8 check runs, 4 names (linux, windows, rules, secret-scan; push and pull_request), 0 named Analyze or CodeQL. PR 235's head held 12: those plus `Analyze (csharp)`, `(python)`, `(actions)` and `CodeQL`. The CodeQL default setup runs as event `dynamic`, titled `PR #<n>`, when a pull request is opened or its branch is pushed while it is open: PR 223's second run `47761223957` began 06:06:36Z, the second its branch got `b2a01b2a`; a push with no open PR made none (PR 235's branch push at 18:17:18Z; its run came at the opening, 18:35:24Z). 236's run `47899926327` is stuck `queued`, 237's `47900340918` is `startup_failure`; the reopens at 19:51 and 20:03Z made none. So a push to each open branch is the restart (DERIVED).

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file's sha256 differs from S6; `<lane>` exists; an `x346` name in `<briefs>`; an OXPd2 pane S3 does not allow; either PR not open.

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2800_X346_STATUS.md`: `PROGRESS B2800-X346: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step ends `WORKING:` and a `date` clock.
1. **PRIOR WORK.** `mkdir -p '<lane>/logs'`; `cp -Rc '<src>' '<lane>/gate'`. For each recorded head: `python3 -I '<lane>/gate/cqwait.py' <head> '<lane>/logs/prior-<pr>.log' --once` must end `CQWAIT: CODEQL ABSENT` (MEASURED at drafting, rc 2 both; control: PR 235's head `4e4fc698578271803952cd9c58ea0faad13062b5` ends `CQWAIT: GREEN`, rc 0). If CodeQL already shows: STOP (nothing to restart).
2. **Per PR, 236 then 237** (`<c>` = `<lane>/clone-<pr>`): `python3 -I '<lane>/gate/clone.py' '<c>' seat`; `git -C '<c>' switch <branch>`; `git -C '<c>' rev-parse HEAD` and `git -C '<c>' ls-remote origin refs/heads/<branch>` each equal the recorded head, else STOP. Then ONE `git -C '<c>' commit --allow-empty -F '<lane>/gate/commit-message-x346.txt'` with the repo's configured identity only (never `git -c user.*`, never `GIT_AUTHOR_*` / `GIT_COMMITTER_*`). `python3 -I '<lane>/gate/emptycheck.py' '<c>' <recorded head>` must end `EMPTYCHECK: PASS <new sha40>` (tree equal, one parent = the old head, author and committer = configured email); FAIL is a STOP, nothing pushed. Print `git -C '<c>' log --format='%h %ae | %ce' -1`. Push by sha, no force: `git -C '<c>' push origin <new sha40>:refs/heads/<branch>`; re-read the branch by `gh api -X GET` (OXPd's `GH_CONFIG_DIR`): equals the new sha.
3. **Wait.** Two background runs, one per new sha: `python3 -I '<lane>/gate/cqwait.py' <new sha40> '<lane>/logs/cq-<pr>.log'` (CodeQL must appear by 20 min, all 8 gated names `success` by 45 min; polls every 60 s, GET only). `CODEQL ABSENT` (rc 2), `RED` (rc 3) or `NOT DONE` (rc 4; never seen on a real output): `STOPPED: NEEDS TUESDAY` with the log; never re-run, never close, reopen or cancel anything.
4. **CONTEXT:** ~75%: stop safely, write `<briefs>/2026-12-08_B2800_X346_HANDOVER.md`.
5. STATUS: a section per step, PRIOR WORK, both EMPTYCHECK blocks, both cqwait last lines, DEVIATIONS, NOT RUN, FOR TUESDAY (both new shas; trees unchanged, so the reviewed content is the same). **LAST LINE:** `READY B2800-X346: 236 <new sha40> 237 <new sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | `HANDOVER B2800-X346: next <step> | done <steps>`.

## PARTITION
No file changes; the only writes are two branch heads (each the PR's own) and `<lane>`. X332 holds the M577, relay, test server and Azure until 11:45: X346 runs no azbridge, printer, deploy or Azure call.

## STANDING LINES AND HOLDS
No `## PRIOR WORK`, no READY. Push only the two branches above; never main, never force. No message to any human; no Jira; never skip a failure; never delete (quarantine). STATUS and HANDOVER: whole temp file, then `os.replace`. **No history.md entry, even at wrap: STATUS only.** Callers with a value they choose: none (no product change).

## Questions with defaults
Q1 CodeQL absent at 20 min: STOP (b: a second empty commit). Q2 push both before waiting (b: 236 green first).

## Stamp
- (S1) STAMP: STAMPED 10:14:19 AEDT 2026-12-08 by Tuesday s482. Read whole with the Read tool. The gate verdicts B2796 (236) and B2797 (237) were given on the recorded heads; an empty commit leaves each tree equal, so Tuesday treats them as holding for the new heads by TREE EQUALITY (Tuesday's ruling). cqwait's NOT DONE path was never run on a real output: a failure traceable to the kit's own wording is a `STOPPED: NEEDS TUESDAY` question.
- (S2) HEADS: 236 b07e86a8acbc17aab45ab019a4d3810c7983cd83 and 237 142a12a4564b33af66eebff447610cab0e2e55fa, as the table (GET 10:09 by the drafter); main 2272b752 (GET 10:09 by Tuesday).
- (S3) PANES: LIVE beside you and ALLOWED: `Datasec/OXPd2-X332` (%1851, M577 window to 11:45) and `Datasec/OXPd2-X345` (%1854, Lab build lane; it never touches these branches). Any other OXPd2 pane: REFUSE.
- (S4) Q-ANSWERS: Q1 = (a) STOP if CodeQL is absent at 20 min. Q2 = (a) push both before waiting (Tuesday's rulings, the drafter's defaults).
- (S5) MODEL-AND-LEVEL: claude-opus-5-5, launched at level opus.
- (S6) TOOLS-SHA: clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; commit-message-x346.txt 8ab61c4db7fc43180498111fb488e83dc635508c61b6b783cb3449c04ad65cf0; cqwait.py b8de6fd9cc41f632c260b09b5a13357cfd837a0020161bdcd7b19eaabcf53ff1; emptycheck.py ce86302aebe4d5b8ef9be2ed26c21e266dfafc4aa0911d3a90fdf9f4aa8f4904; words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea
- (S7) HARD-STOP: start by 10:44; pushes by 11:14; READY by 12:14; stop 12:44 (AEDT 2026-12-08).

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X346 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2800_SEAT-X346_oxpd2-codeql-restart-236-237.md'"`

READ-WHOLE-BY-TUESDAY: DONE 10:14:19 AEDT 2026-12-08 Tuesday s482
