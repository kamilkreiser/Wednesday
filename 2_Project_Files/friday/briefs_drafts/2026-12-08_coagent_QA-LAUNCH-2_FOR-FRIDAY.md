FOR FRIDAY: the drafter's note on the QA-LAUNCH-2 pair (`…_check_brief_DRAFT.md`, `…_AFTER-BLIND_DRAFT.md`). Not for the checking seat.

## VERIFIED
- RAN `cat-file -t`: `50fb78d…` and `3f800cd…` are both `commit`. `merge-base` of the two is `3f800cd…`. `log M..H` gives 6 commits (a443dd5, 2358d33, the merge 8349839, 7fd47c5, bea0a8a, 50fb78d). `diff --numstat M H` gives 30 paths.
- READ whole: the old check brief (232 lines), the lane brief, ADDENDUM-1, -2 and -3, both second readers' files, ADDENDUM-3's FOR-FRIDAY, STATUS_LAUNCH.md (733 lines), and the QA-SERVICES-R6 pair (the model). I skipped nothing.
- READ at 50fb78d: `ln_program_state.rs` whole; `as_daemon/mod.rs:1-130`; `sv_support/mod.rs:60-200`; `launch/mod.rs:1-60`, `:136-165`, `:305-365`, `:480-510`; `commands.rs:56-72`, `:176-204`; `service/daemon.rs:14-60`, `:138-175`; README `:80-133`; grep for `mac_args` and `unprotected`.
- `ls -d` on every disk path the two files name (key, tools, xwin cache, heavy_runs.sh, WO records, `<rev>`, gate_APP_SHELL verdict, SERVICES brief). The verdict file and `gate_launch_tests/` are absent.

## NOT VERIFIED
- STATUS_QA_LAUNCH.md: I did not check whether it exists. Your order let me open only STATUS_LAUNCH.md in that folder.
- The expected red for each mutant, M-1 to M-13, is my reasoning. None was run.
- How a `--gate-dir` covers subfolders in `crates/coagent-policy`: not read (U2).
- Whether the checker's harness can build a `Service` for a home and call `start_with` with a test context. That depends on the public API at the new head.
- Some files are named by their published names, and these do not exist yet: the AFTER-BLIND (line 1 of the brief) and the `ADDENDUM-<n>` names.

## RULINGS for you
1. **The real launch's approval (please confirm).** The old brief rests the launch on its own RULED point 1, dated 2026-12-06: "The owner will have been told on the board that a Terminal window with Claude Code will appear for up to a minute during this check." I quote it as that brief's sentence, not as a fact. I also kept R3's `STOP Q-LAUNCH` wait for your addendum saying he was told and is at the Mac. **Recommend:** tell him again before you send that addendum, because the board notice is a day old. I also dropped the old R1's "WARN for 2.1.337": his version may have changed, so the checker records whatever it is.
2. **Daemons started through the app's `Service`, not by hand.** This applies to (B), (S), (P) and R1. After ADDENDUM-3 R5/R6, `page_ask` refuses a daemon the app did not start. A hand-started `coagentd` would then make the Program part BLOCKED in every OK row, including the real launch. **Recommend:** confirm. A hand-started daemon now appears only as a row of its own (B15, G3).
3. **Time (RULED 6), which I invented.** The old brief set no aim. I wrote "past four hours, write what is left and go on; cut (K) then (X)". **Recommend:** confirm, or set your own figure.
4. **Mutants.** M-1 to M-10 come from the old list. M-9 is restated for the run-time `ANTHROPIC_` loop. M-11 to M-13 are new (link following; the `Err` arm of `program_state_from`; the settings error arm). M-14, the tray, is read only. N14's bound is 1 + 13. There is one more harness re-run (S13 on M-11). **Recommend:** confirm.
5. **New NO GO kinds.** N16 is settings, N17 is the Program part and N18 is the tray. N9 now includes cell (P), because the old RULED point 7 says "unprotected then is a NO GO". The effects of a check press are graded by effect, not as a NO GO (ADDENDUM-3 says "none a stop"). **Recommend:** confirm.
6. **The AFTER-BLIND's RULED is marked DRAFT throughout, and each point is yours.** Point 2 says the effects of a check press count against the lane only where LAUNCH's code makes them worse. Point 3 says the "Unprotected until lane SERVICES protects it" lines are report only: ADDENDUM-3 told the lane to leave them, the same way the R6 pair graded a sentence it had ordered left. Point 6 makes U1 a Major against the test. **Recommend:** confirm all three.
7. **The README block, run once.** The old (T) planned it, so I kept it. Its `<folder>` must fit within 16 characters and a 32-byte scratch under `{{CHECK_DIR}}`; the checker says so if it cannot. **Recommend:** choose a `{{CHECK_DIR}}` of 25 bytes or less (for example `/private/tmp/qa-l2-xxxxxx`).

**Rules I kept or changed from the old brief.** I kept the shell, disk floor, heavy-run, STOP, verdict-form and no-network rules. Changes:
- `Q` is now `{{CHECK_DIR}}`, which you give, instead of a hex name the checker draws. `pgrep` matches that folder.
- One shape only: the head that has taken main in. Shapes A and B are gone.
- The four root programs are built at the start (ADDENDUM-1 A3).
- R0 uses form b only.
- The addendum prefix is now `2026-12-08_coagent_QA-LAUNCH-2_ADDENDUM`.
- Listening is limited to `127.0.0.1` or `Q`, as in the R6 pair.
- No-`launchctl`, no-`osascript` and no-`coagent-app` lines are added to the rules.

The heavy-run rule now applies to every build or test, not only to runs over five minutes.

## What may still leak in file 1
- (PG) says "every thread or timer the press can leave running and what it does next". That points toward `watch_held`. It is needed if the checker is to cover your "what a check press does" item; cut it if you think it says too much.
- (Y) says "which test, if any, drives the item". That hints that none does.
- Section 3, "Daemons", says a hand-started daemon is "a program this app did not start". That is ADDENDUM-3's promise, but it shows the refusal path.
- (S)'s attack on a swap between the check and `cd` is my own idea. No reader raised it.
- (W) names main's `settings.rs` sentence about LAUNCH. Both earlier orders named it.
- File 1's foot block lists sentences for you to re-read. Delete it before sending.
