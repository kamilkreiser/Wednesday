STARTABLE: YES - resume kit B2703A has seat X300 finish lane SIGN1 of kit B2702A from its Step 6 TAIL (rebuild, then Server.Tests), then Steps 7, 8 and 9, in seat X299's existing lane, clone and branch. These match the HANDOVER exactly: the five paths (3 M, 2 ??), 3 of 3 named hashes, 21 of 21 kept mutant copies equal, nothing staged, no process, no lock. Main is still BASE 5ba45756 (nothing landed). Read list 56381 B, about 102 KB with the kit. stamp_check rc 0 (127 of 127). 4 Qs, one of them STOP-class (Q-R1).

# B2703A drafter report (commission B2703, Tuesday s448)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2703A_SEAT-X300_oxpd2-signin-on-app-open-resume.md`
- 46292 B, 145 lines, unstamped.
- 8 slots: S1 to S7 and the last line (`grep -c` of four underscores: 8).
- 0 non-ASCII bytes; person names 0 (underscore-aware, control fired); card ids 0 (control fired); email addresses 0.

Sidecar: `<kit>.measured` (14365 B, 127 lines).
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s448/d2703a/`.
Clock: first `date` `Sun  6 Dec 2026 10:44:22 AEDT`; last `date` 10:53:29.

## BLUF
- **The tree is the HANDOVER's tree.** These match exactly:
  - branch `b2702a/x299-signin-on-app-open`; HEAD and local `origin/main` both `5ba45756`;
  - porcelain 5 lines (3 ` M`, 2 `??`), nothing staged, no stash;
  - sha256 of PanelSignIn.cs, PanelRoutes.cs and README.md equal the HANDOVER's and STATUS's; ServerHost.cs (`b5372178...`) and SignInOnOpenCellTests.cs (`ef56c985...`) were never recorded by X299 and are now bound by the kit;
  - 21 kept `.cs` copies (keep 9, keep-compile 9, keep3 3) `cmp`-equal to the clone, control fired;
  - `s6-mutants.out` and `s6-mutants3.out` last lines as the HANDOVER says;
  - no `b2702a-x29[9]` process, no lock folder, no `s6t`/`s7`/`s8`/`s9`/`rb` logs, no `out/`.
- **The binaries still hold the last mutant (`mAllToPanel`).** The Server dll is from 10:40:15 (the mutant build); the undone `PanelSignIn.cs` is 10:41:44. So the kit's Step 6t builds FIRST, then proves that the dll is newer than 10:41:44, then runs Server.Tests (PREDICTED 683, Failed 0). This is the HANDOVER's D-8.
- **Ownership (Q-R1).** X300 owns `<lane>`, `<clone>` and the branch from R0. It may write:
  - new log labels `s6t-`, `s7-`, `s8-`, `s9-`, `rb-`;
  - new `x300` scratch files, `out/`, and the build outputs;
  - the index, one commit, the fetch, the rebase and the push.

  It never writes a file X299 wrote. That includes X299's `scratch/status.py`, whose target is X299's STATUS; X300 writes its own `status_x300.py`. `checks_x299.py` itself makes and removes two temporary folders under `scratch/` (`:131`, `:150`), and the kit names that as allowed.
- **Main since BASE: nothing.** At 10:45:22 and 10:53:29, `commits/main` returned `5ba45756`. The compare was `identical` and there were 0 open pull requests. Two landings could still come before the push, and neither is a STOP:
  - **X301 (pushed `7635661b`, no PR yet).** It changes one file, `build/tests/test_release_followups.py` (+6 -2: the docstring and one K25 row). That is "any landing that touches none of the paths": name it and rebase.
    - At BASE, K03 reads every Server `.cs` file outside `Oxpd2/`, `bin/` and `obj/`, so it DOES read the new `Oxpd1/PanelSignIn.cs`. It refuses `oxpd2` outside the switch.
    - The new file has `oxpd2` on 0 lines (control: `oxpd1` on 9), so K03 is PREDICTED to accept it. Step 7's unittest proves this at BASE, and `rb-unittest` proves it again after a rebase.
    - X301's patch does not touch K03. Its STATUS records unit 162 and rules 1132, so the hosted flags are PREDICTED unchanged at 5217 / 1134 / 162 / 162.
  - **X298 (Step 7, 10 files staged).** Its hunks and this lane's hunks in the three shared files are at least 27 lines apart (MEASURED with `diff -U0` in both clones). The B2701A stamp makes this lane's landing a rebase for X298, and `<K>` line 214 makes X298's landing a rebase for this lane. If X298 lands first, PREDICTED: local Server.Tests 706, solution 5240, hosted numbers re-derived from that main.
- **Step 8 is de-risked.** `checks_x299.py` was NEVER RUN. A copy changed only in `git()` (working tree in place of index) and its temp folder (`<d>/tools/make_proto.py`) printed `CHECKS: 9 of 9 PASS, 14 of 14 controls FIRED` (26 lines). `words.py` over 943 added lines plus the message printed `WORDS: clean (2 files)`. `gitleaks dir` over a copy of the five files printed `no leaks found`; its planted control printed `leaks found: 1`, rc 1.
- **Time.** HARD STOP 15:00 (`<K>` S6) stands. Latest start is 12:30 (Q-R3). The work is about 15 minutes of heavy jobs, about 8 more for a rebase, and about 25 minutes of hosted run, plus waits for a slot beside X298.

## Facts re-measured (instrument; control)
- **Commission figures:**
  - The X299 STATUS was "about 18 KB"; `wc -c` gives 21980 B, 152 lines.
  - The HANDOVER is 3795 B, as stated.
  - ANSWER-3 sha256 starts `e149ef4d`, as stated (the REWRITTEN copy).
- **`commit-message.txt` is at `<lane>/commit-message.txt`, not under `scratch/`.** The HANDOVER says so; kit B2695A's analogue sat under `scratch/`. The subject is 160 characters, starts `Server:`, and the body is the Co-Authored-By line.
- **`checks_x299.py` signature.** It takes TWO arguments (`<lane> <message>`), not three as `checks_x291.py` did. BASE is at `:14`, the only `^BASE` line. The rebased copy changes line 14 only.
- **R2 note for the gate.** The second exempt `ToString` line (`PanelSignIn.cs:160`) sits in `private sealed class Entry`, which is nested inside `internal sealed class PanelSignInFlow`. `checks_x299.py:190` accepts `internal` or `private`. ANSWER-1 says "inside an `internal sealed` type". The kit's G1 brief asks the gate to judge this. I did not raise it as a STOP: the line is literally inside the internal sealed type, and it adds no public surface.
- **Command forms (RELAYED from X299's lock `owner.txt` files in `_quarantine/locks`):**
  - `s5-build`: `dotnet build Datasec.Suite.slnx -c Release --no-restore -p:NuGetAudit=false`
  - `base-restore`: `dotnet restore Datasec.Suite.slnx --locked-mode -p:NuGetAudit=false` (the kit adds `CI=true`)
  - `s5-solution`: `dotnet test -c Release --no-build`
- **Tools:** 6 of 6 tools sha256 equal THE TOOLS. `mutants_x299.json` is `267a6d72...`, matching the HANDOVER.
- **Panes (10:53):** only `Datasec/OXPd2-X298` (%1641) and `Datasec/OXPd2-X301` (%1647) besides tuesday. No X299 pane, no X300 pane.
- **Machine:** `heavy-slots` `2\n`. Load at 10:45 was 9.25 / 9.92 / 10.08. 655 GiB free.
- **Refs and repo:** `matching-refs/heads/b2702a` 0 (control `heads/b26` 36). Briefs `b2703a|x300` 0 (control 6). `.private` and `.permissions.push` both true. dotnet 10.0.404, gitleaks 8.30.1.

## D-decisions (drafter's, within kit B2702A)
- D-R1: the substitution table maps X299 to X300 for STATUS, HANDOVER, last lines and owner word. `<BASE>` is `5ba45756`.
- D-R2: Step 6t comes first. Its build is the solution, as in X299's `s5-build` (Q-R4). It proves by mtime that the dll was recompiled, and a red in the sign-in, panel, entry or agent cell classes is a STOP.
- D-R3: after a rebase, unittest and `repo_rules` re-run as well, because K03 reads the new Server file and X301 changes that test file.
- D-R4: MAIN MOVED follows B2695A's mechanism with `<K>` line 214's eleven STOP paths. A hit on one of the three shared files is X298's case: it is named, and it is not a STOP. A hit on either added path is a STOP.
- D-R5: the context band allows an `ESTIMATE`. A HANDOVER between Steps 8 and 9, or after the push, is a normal end.

## Q for Tuesday
- **Q-R1 (STOP-class): ownership of X299's lane by X300.** Default: as OWNERSHIP says.
- **Q-R2: rebase moment.** Default: commit at Step 9, then MAIN MOVED.
- **Q-R3: window.** Default: READY by R0 + 150, push by R0 + 120, latest start 12:30, HARD STOP 15:00.
- **Q-R4: Step 6t's build target.** Default: the solution, as in X299's `s5-build`.

## CHAIN INPUTS
This is the kit's table. Every input is present at drafting or is produced by an earlier step. `added_x300.txt`, the fetched `origin/main` and `checks_x300_rebased.py` are each made inside their own step, before they are used.

## UNMEASURED / NEVER RUN
- `checks_x299.py` on the STAGED tree. Only the working-tree prototype was run.
- Every heavy run: the tail, restore, build, solution, publishes, guards, unittest and rules.
- The fetch, the rebase and any merge with X298's hunks (no merge-tree was run).
- `checks_x300_rebased.py`.
- The hosted run on the seat's head.
- Whether X298 or X301 lands first.
- Whether the seat can read its own statusline.

## Outside the fences
None.
- I wrote only the kit, its sidecar, this report and scratch files under `<d>`.
- The `checks_x299.py` copy, the `words.py` copy and the gitleaks copies ran only under `<d>`.
- In X298's clone I used read verbs only (`rev-parse`, `status --porcelain`, `diff -U0`, `diff --cached --name-only`), to measure the hunk partition.
- I read X298's and X301's STATUS files by `tail` and `grep` only. I read the B2701A kit's lines 198-204 and 232-236.
- A hook refused one Bash call before it ran (an unquoted `====` separator). One read stopped partway on a zsh no-match glob (`wave1-heavy.lock.d*`). Both were rerun in a safe form, and the kit tells the seat to use `find` for that reason.
- No fetch, build, lock or write in `<lane>`, `<clone>` or `<project>`. No card, Jira, mail, az or device.
