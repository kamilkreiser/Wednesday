STARTABLE: YES - resume kit B2695A has seat X296 finish lane OXHR2 PART A from kit B2686A's Step 7, in seat X291's existing lane, clone and branch. They match the HANDOVER exactly: 12 of 12 hashes, 14 of 14 kept copies equal, no process, no lock. Main moved to 68bd66d0 (pull requests 207 and 208); the overlap with the lane is 0. The read list is 44924 B, about 83 KB with the kit. stamp_check rc 0 (97 of 97). 3 Qs, one of them STOP-class (Q-R1).

# B2695A drafter report (commission B2695, Tuesday s442)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2695A_SEAT-X296_oxpd2-up-pick-and-release-host-resume.md`
- 38613 B, 148 lines, unstamped.
- 8 slots: S1 to S7 and the last line (`grep -c` of four underscores: 8).
- 0 non-ASCII bytes.

Sidecar: `<kit>.measured` (10857 B, 97 lines).
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s442/d2695a/`.
Clock: first `date` `Sun  6 Dec 2026 07:34:47 AEDT`; last `date` 07:44:37.

## BLUF
- **The tree is green and whole.** These match exactly what the HANDOVER describes:
  - branch `b2686a/x291-up-pick-and-release-host`;
  - HEAD and the local `origin/main` both `11a39c02`;
  - porcelain 12 lines (9 ` M`, 3 `??`), nothing staged;
  - the twelve sha256: 5 equal kit B2686A's AFTER hashes, 7 equal the HANDOVER's;
  - the 14 kept mutant copies `cmp`-equal to the clone files;
  - `s6-mutants.out` last line `MUTANTS: 7 of 7 MATCH, 7 of 7 undone equal`;
  - no `b2686a-x29[1]` process and no lock folder;
  - no `s7`, `s8`, `s9` or `rb` logs, and no `out/` (the chain has not begun).
- **Ownership (OWNERSHIP section, Q-R1).** X291 has ended: its STATUS last line is the HANDOVER line, and its pane was not live at 07:35:44. By the kit, X296 owns `<lane>`, `<clone>` and the branch from R0. It may write:
  - new log labels `s7-*`, `s8-*`, `s9-*`, `rb-*`;
  - new `x296` scratch files, `out/` and `scratch/checks/`;
  - the index, one commit, the fetch, the rebase and the push.

  It never writes a file X291 wrote. The heavy owner word is `'B2695A seat X296'`.
- **Main since BASE.** At 07:36:02 GitHub returned `68bd66d0`, with 4 files changed since BASE:
  - pull request 207: three READMEs (Lab oxpd1, SharePoint app, Hub);
  - pull request 208: `build/tests/test_release_followups.py`.

  Since `cdd36548` there are 10 files, adding pull request 206 (Mailflow). Overlap by program (`<d>/tools/overlap2695a.py`, with its control fired) is 0 against the TWELVE and 0 against the 21-path STOP list at `<K>` line 204. So the rule is "name it and rebase". Main was still `68bd66d0` at 07:44:37, with 0 open pull requests.
- **Rebase rule.** It is `<K>` line 204 combined with the MAIN MOVED mechanism that Tuesday stamped for B2667C (Q-R2 default):
  1. Steps 7 and 8 run at BASE `11a39c02`.
  2. Step 9 commits there, then fetches, runs the overlap STOP check with a planted control, and rebases.
  3. It re-runs the checks from a `cp -n` copy, `checks_x296_rebased.py`, with only `:11` BASE changed.
  4. It re-runs the restore, the build, Server.Tests (PREDICTED 662), the solution (5191), unittest (162) and the rules (1132). There is no mutant or publish re-run.
  5. It pushes and runs `hosted3.py`.

  I added the unittest and rules re-runs: pull request 208's cell K03 reads every Server source (`test_release_followups.py:132`-`:139`), per DRAFTER_RULES rule 8.
- **Hosted numbers are unchanged.** The push run on `68bd66d0` is `47563445276` (attempt 1, 4 of 4 jobs success). By job-log GET: linux and windows `total: 5162`, skipped 4 and 21, guards 48 and 49, `Ran 162 tests`, floor 162, `RULES: clean (1129 files)`. So the flags are `--total 5191 --rules 1132 --unit 162 --floor 162`.
- **Step 8 de-risked.** HANDOVER said `checks_x291.py` had NEVER RUN. A copy adapted to the working tree (writes only under `<d>`) printed `CHECKS: 9 of 9 PASS, 14 of 14 controls fired`. `words.py` over 878 added lines plus the message printed `WORDS: clean (2 files)`. `gitleaks dir` over a copy of the twelve printed `no leaks found`; its planted control printed `leaks found: 1`.
- **Designed against a second resume.** Context, not the work, is what ended B2667A, B2667B and X291:
  - the read list is 44924 B, against B2667B's 200393 B;
  - X291's STATUS (21177 B) is carried into the new STATUS by `sed -n '10,172p'`, never read;
  - logs are read by grep and tail only;
  - the band allows an `ESTIMATE`;
  - there are two named normal-end boundaries (between Steps 8 and 9, and after the push).
- **Time.** X291's run lengths imply about 15 minutes of heavy work plus about 25 minutes of hosted run. The HARD STOP of 14:00 stands; the latest start is 11:30 (Q-R3).

## Facts re-measured (instrument; control)
- **Commission figure:** the commission said the X291 STATUS was "about 13.5 KB"; `wc -c` measured 21177 B (187 lines). The HANDOVER is 4124 B, as the commission said.
- **Clone and kit copy:**
  - `.git` config `core.sshCommand` names OXPd's deploy key.
  - `<K>` (X291's Step-0 copy) sha256 `48bd0354...`, `cmp` rc 0 against Tuesday's file.
- **Gate files:** 8 of 8 equal THE TOOLS; `mutants_x291.json` `0b5bce82...`.
- **Panes:** at 07:43:28 `panes.txt` showed OXPd2-X296 0, OXPd2-X291 0, OXPd2-X295 1, tuesday 1.
- **Lane state:** `heavy-slots` `2 \n`; `.private` and `.permissions.push` true. `matching-refs/heads/b2686a` 0 (control `heads/b26` 34). Briefs `b2695a|x296` 0 (control `x291|b2686a` 5).
- **Load:** at 07:39 load1 was 17.23 (X295 was running).
- **X295 partition:** its 4 paths vs the TWELVE overlap 0, and 0 under its globs. Control: a planted Entra path fired. From X295's side, RELAYED from kit B2691A lines 181 and 185.
- **Kit scans:**
  - person names, underscore-aware: 0 (control fires);
  - card-like ids: 0;
  - the clone's email address was removed from the kit text (rule 7);
  - non-ASCII bytes: 0.

## D-decisions (drafter's, within kit B2686A)
- D-R1: the substitution table maps X291's names to X296's for STATUS, HANDOVER, last lines and owner word. `<BASE>` in Steps 7 and 8 is `11a39c02`.
- D-R2: after the rebase, unittest and `repo_rules` also re-run, because pull request 208 changed a `build/tests` file that reads Server sources.
- D-R3: `checks_x291.py` and `commit-message.txt` are used as X291 left them, each pinned by sha256 at R0.
- D-R4: the context band accepts an `ESTIMATE`. A HANDOVER between Steps 8 and 9, or after the push, is a normal end.
- D-R5: the Step 7 and Step 8 command forms are RELAYED from the B2667C STATUS (lines 167-170, 197, 250):
  - publishes with `CI=true` and `-o <lane>/out/<leg>`;
  - python run through `heavy.py` with `/opt/homebrew/bin/python3` (`heavy.py:7` allows only dotnet, codeql or an absolute path);
  - gitleaks `git --staged`, plus a `dir` control.

## Q for Tuesday
- **Q-R1 (STOP-class): ownership of X291's lane by X296.** Default: as OWNERSHIP says. Alternative: a fresh lane with a copy of the files; it costs a re-run of BASE.
- **Q-R2: rebase moment.** Default: commit at Step 9, then MAIN MOVED, as `<K>` line 204 and the stamped B2667C form. Alternative: rebase before Step 7, which saves about 5 minutes of heavy work but uses an order no kit names.
- **Q-R3: window.** Default: READY by R0 + 150, push by R0 + 120, latest start 11:30, HARD STOP 14:00.

## CHAIN INPUTS
This is the kit's table. Every input is present at drafting or comes from an earlier step. The fetched `origin/main` and `checks_x296_rebased.py` are made inside Step 9, before they are used.

## UNMEASURED / NEVER RUN
- `checks_x291.py` on the STAGED tree. Only the working-tree prototype was run.
- Every heavy run: the restore, build, solution, publishes, guards, unittest and rules at BASE or after the rebase.
- The fetch and the rebase. The clone lacks `68bd66d0`: `cat-file -e` rc 1.
- `checks_x296_rebased.py`.
- Hosted on the seat's head.
- Whether X295 lands first. Its +5 cases are PREDICTED in its own kit.
- The seat's ability to read its own statusline.

## Outside the fences
None.
- I wrote only the kit, its sidecar, this report and scratch files under `<d>`.
- The `checks_x291.py` copy and the gitleaks copies ran only under `<d>`.
- One Bash call was refused by a hook before it ran: a `git stash list` read, which the hook classes as a write verb. It was replaced with `for-each-ref refs/stash`.
- No fetch, build, lock or write in `<lane>`, `<clone>` or `<project>`.
- No card, Jira, mail, az or device.
