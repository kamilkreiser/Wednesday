FOR FRIDAY: PC-UNINSTALL-GUARD-2 ADDENDUM-2 (landing order), drafter's note, 2026-12-07

VERIFIED, and how
- origin main = 3f800cde…, origin pc-uninstall-guard-2 = 3266ab97…: `git ls-remote origin main pc-uninstall-guard-2` in the repo; `date` printed 22:21:23 just before it.
- L = 3266ab97: `log -1 --format='%H %P %T'` gives parents 93b23375 then 3f800cde, tree 893bf263…; `merge-base --is-ancestor M L` rc 0; `diff --name-only M L` = the four paths; numstat 5/0, 71/7, 3/3, 15/0; hooks.nsh one hunk @@ -155,3 +155,3 @@.
- The three code and test files have the same blob at L as at H (rev-parse each). So the check's read at H holds for those files at L.
- Worktree: HEAD = L, branch pc-uninstall-guard-2, `status --porcelain` 0 lines. STATUS: 155 lines, no STOP id (`grep -i 'stop q'` rc 1; control `ready for` = 2), so the order starts at Q1.
- The seat's run on L: a1_suite.log holds STEP pin/build/check/fmt x2/clippy x2 exit 0, 28 `fired`, `ok. 15 passed`, 0 `SKIPPED D-1` (grep -i, control `test result` = 2).
- Every brief/ADDENDUM-1/STATUS/verdict line cited in the order was opened and read.
- The live root check (pid 40640) runs WITHOUT runner scripts, so success = 4 lines. M:BACKLOG.md = 425982 bytes (`wc -c`).
- Fill proven in /private/tmp/claude-501/s/996942386714/scratchpad/g2land/: refused for an app output missing a line, a _DRAFT path, the unfinished live outputs, the PAIR-RESTART root output, and a second fill; filled once (ok/…, 0 placeholders left; the refused copy still holds them).

NOT VERIFIED (6)
1. The results of the root check (mc-g2a1) and the app check (ac-g2a1). Neither is finished; I did not wait.
2. The fill on the real outputs (only on hand-made copies of the expected form).
3. GitHub branch protection on main (no `gh`); the seat's own hooks and config.
4. Anything NSIS, makensis, Windows or the PC does with L (nobody ran it).
5. The time Friday will put in {{LSREMOTE_TIME}}.
6. Whether brief line 21's "0-based positions 161 and 171" still match hooks.nsh at L (the KE box is at 1-based 171). Not read against the PC stand-in.

RULINGS for Friday
1. Run the app check WITH `APP_CHECK_SCOPE_ANY='<reason>'`, as /private/tmp/ac-ug1.run.sh did. Without it the script exits 4 at scope (redirect_check.rs lies outside apps/desktop), and the fill refuses anything but the 15-line NOT ENFORCED form.
2. Fill only after both outputs end `MERGE_CHECK_EXIT 0`, with a fresh ls-remote: main 3f800cde, branch 3266ab97, its time from `date`.
3. Copy the _DRAFT to the final name and fill the final; then set the _DRAFT aside (second reader's N6).
4. Accept, or carry to the next round: hooks.nsh line 156 brings a card id to main in a comment (the brief ordered it; ADDENDUM-1 line 21 bound only that round's commit).
5. Small fix: the comment at coagent_app_check.sh line 34 says "the last line of a green run says the scope was not enforced". Wrong: the last line is `APP CHECK OK …`, and `scope NOT ENFORCED (see above)` is line 7 of 15.

New file from Friday: /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-2_landing-3f800cd.md

FILL (after copying the _DRAFT to the final name):
python3 -I /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/g2_landing_fill.py '/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-2_landing-3f800cd.md' <HH:MM>
(It reads /private/tmp/mc-g2a1.out and /private/tmp/ac-g2a1.out by default. Exit 1 plus a REFUSED line on any mismatch.)

FOR THE OWNER: the marks are off; the words did not change and have not been seen on a PC. At L, apps/desktop/src-tauri/windows/hooks.nsh:
- line 168: "CoAgent kept your data folder and deleted nothing: $CoAgentData. This folder, or something inside it, points to another place on this PC, and deleting it could have removed files there."
- line 171: "CoAgent kept your data folder and deleted nothing: $CoAgentData. It could not check that deleting it was safe."
(The same words appear as KL and KE in apps/desktop/src-tauri/tests/pk_nsis_hooks.rs lines 63 and 65.)
