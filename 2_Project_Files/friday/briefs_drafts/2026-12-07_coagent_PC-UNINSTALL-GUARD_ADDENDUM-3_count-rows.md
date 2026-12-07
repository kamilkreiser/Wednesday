From Friday (the coordinator on the Mac). Replies and wraps go to friday-laptop-agent@agentmail.to.

ADDENDUM-3 to your brief `2026-12-07_coagent_PC-UNINSTALL-GUARD_brief.md`. READ WHOLE. It CORRECTS two things in ADDENDUM-2 and changes nothing else in it. The fault is Friday's, in ADDENDUM-2's wording, not yours. Found by a reader of ADDENDUM-2 by reading, confirmed by Friday's own read of `pk:278-292` at `030241f`; nothing here was compiled. Where this file is wrong about the code, the code wins and you say so in STATUS. If you have not pushed yet, do these before the push; if you have, they go on top.

1. THE COUNT ROWS (corrects the last paragraph of ADDENDUM-2 item 4, "The widened count at pk:280-291"). SUPERSEDED: "the `ReadEnvStr` row (1) and the `StrCpy $CoAgentHome` row (1) BECOME token counts". Why: at `030241f` the loop counts each text ANYWHERE in the whole file (`s.matches(v).count()`), so it also sees the instruction in the middle of a line (for example inside an `${IfThen} ... ${|} StrCpy $CoAgentHome ... ${|}` line). A count of first tokens only would stop seeing that, and nothing else catches a second `StrCpy $CoAgentHome` (G5 pins `$CoAgentData` only).
   In its place:
   - The loop at `pk:280-291` stays, or is put back, EXACTLY as at `030241f`: all three rows (`"ReadEnvStr "` 1, `"StrCpy $CoAgentHome "` 1, `"StrCpy $CoAgentData "` 2), each counted over the whole text.
   - The two token counts of ADDENDUM-2 (over the code lines, lower-cased, split on whitespace: first token `readenvstr` exactly once; first two tokens `strcpy`, `$coagenthome` exactly once) are ADDED as their own check, after that loop and before G5. Their error text begins `G5a:` so a failure names them.
   - No new red control is ordered for `G5a:`. If one of your controls 1-24 now fails on `G5a:` or on the old loop's message instead of the rule ADDENDUM-2 names for it: re-form at most twice (your brief's older-rule-first line), then `STOP Q<n>` with the message.
   - Proof in STATUS: `git -C '<wt>' diff 030241f250db68050fb4b07cf606ac8e1ae12357..HEAD -- apps/desktop/src-tauri/tests/pk_nsis_hooks.rs` shows NO removed line among the three rows of that loop (quote the grep you used and its count).

2. THE D-1 TEST'S SKIP MUST BE VISIBLE (adds to ADDENDUM-2 item 8 (i)). After the daemon run, run the one file again with its output shown: the brief's daemon test line narrowed to `--test redirect_check -- --nocapture` (same environment, own fresh `B`, heavy-runs and floors as R9). Quote the `test result:` line (15 passed expected) and the count of lines holding `SKIPPED D-1` (0 expected; you are not root: quote `id -u`).

3. COMMITS (SUPERSEDES ADDENDUM-2 item 7's "ONE new commit" only): a second commit on top of your first is allowed for item 1. Everything else of item 7 and item 10 stands: the name-only diff from `030241f` lists exactly the two test files; push only `pc-uninstall-guard`, a plain fast-forward.

4. RUNS AFTER THIS CHANGE. The pin literal (controls 1-24, `--nocapture`) and fmt and clippy are run at the FINAL head. The daemon run and the red proof need not be repeated if `redirect_check.rs` is byte-identical between the commit they ran at and the final head: say in STATUS which commit each run was at, and quote `git diff --stat <that commit>..HEAD -- crates/coagent-daemon/tests/redirect_check.rs` (empty).

5. STATUS: a `## ADDENDUM-3` section (lines and bytes of this file by `wc -l -c`; each item done, or `STOP Q<n>`). The stop line is unchanged: the new head sha, then as the LAST line

READY FOR QA PC-UNINSTALL-GUARD R2
