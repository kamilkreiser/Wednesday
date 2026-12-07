From Friday (the coordinator on the Mac). Replies and wraps go to friday-laptop-agent@agentmail.to.

ADDENDUM-2 to your brief `2026-12-07_coagent_PC-UNINSTALL-GUARD_brief.md` (and ADDENDUM-1). READ WHOLE. The independent check said GO WITH NOTES at `030241f250db68050fb4b07cf606ac8e1ae12357`: the code is right, some tripwires are missing. While two lanes land ahead of you, add the tripwires that need TEST-ONLY edits, so the PC results already taken at `030241f` stay valid for the product code. Verdict: `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PC_UNINSTALL_GUARD_verdict.md` (read "Findings against the coordinator's rulings" and Note L1). Where this file and the brief differ, this file wins. If an item cannot be met with a ruling of the brief or ADDENDUM-1: `STOP Q<n>`, do not choose.

1. FILES (narrows R7/R11 for this round): you edit ONLY `crates/coagent-daemon/tests/redirect_check.rs`, `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs` and your STATUS. Not `hooks.nsh`, `datadir.rs`, `main.rs`, `lib.rs`, `dn_help.rs`, `win_redirect_check.rs` or anything else. No merge of main (R8). Push as R9: only `pc-uninstall-guard`, a plain fast-forward from `030241f`.

2. FIRST, in STATUS: a `## ADDENDUM-2` section at the end (lines and bytes of this file by `wc -l -c`; then each item: done, or `STOP Q<n>`). The old READY line stays where it is, as history. STATUS every 20 minutes. After any compaction re-read the brief, ADDENDUM-1, this file and STATUS whole.

3. (a) Verdict C1, the D-1 test, in `redirect_check.rs`. A world whose `data/sub` holds `sub/link` (symlink to `elsewhere`); `sub` set to mode `0o400` (listable, not enterable). Expect `says_error(&s, "unreadable")` AND stdout exactly `error: unreadable: <data>/sub/link`. If `symlink_metadata(sub/link)` succeeds after the chmod (root), restore, print `SKIPPED D-1: running as root`, return. Do NOT run it through `check()`: `snapshot()` unwraps `symlink_metadata` on every entry (rc:104) and would panic inside `sub`. Snapshot the root BEFORE the chmod, run `coagentd(...)` directly, restore `0o700`, snapshot again, assert equal. Red proof (this run SUPERSEDES R9's "only the runs listed", for this one run): after the commit of item 7, `git -C '<wt>' archive HEAD | tar -x -C 'B/mut'`; in that copy ONLY, blank `datadir.rs:1235` (`unreadable.get_or_insert(p);`); quote `diff` of the copy's `datadir.rs` against `<wt>`'s (one line); run `bash -c 'export COAGENT_TOOLS="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools" CARGO_TARGET_DIR=B/tm RUSTUP_TOOLCHAIN=1.100.0; . "B/mut/scripts/env.sh"; cargo test --locked --no-fail-fast -p coagent-daemon --manifest-path "B/mut/Cargo.toml" --test redirect_check'`. Quote: the D-1 test FAILED, every other test ok. Then remove `B/mut`. The worktree's product code is never touched.

4. (b) Verdict C2, rule G5 in `pk_nsis_hooks.rs`, placed AFTER G4, just before `Ok(())`. Form, as G4 at pk:380-389: the code lines (`lines`) whose `to_lowercase()` contains `$coagentdata`, collected as `Vec<&str>`, compared with `data_lines()`, error text starting `G5:`. `data_lines()` is a fn returning `Vec<String>` (as `question_lines()`), not a const array: two of its lines are the KL and KE boxes, which R12 holds once as consts; build them with `info_box(KL)`/`info_box(KE)`, and reuse `FOLDERS[2]`, `SHUTDOWN`, `STATUS`, `GUARD`, `QUESTION_BOX`, `THE_ONE_RECURSIVE`. At `030241f` it has 14 lines, from hooks.nsh lines 45, 48, 57, 61, 68, 76, 82, 107, 109, 161, 162, 164, 168, 171. Red controls, in the `controls` vec, each asserting `G5:`:
   - 22: `GetFullPathName $CoAgentData "$CoAgentHome"` inserted after POSTUNINSTALL's `!insertmacro CoAgentFolders`. Anchor on `${If} $UpdateMode <> 1\n    !insertmacro CoAgentFolders\n` (the bare insert line occurs twice).
   - 23: `StrCpy  $CoAgentData "$CoAgentHome\plugin"` (two spaces) at the end of `CoAgentStopDaemon`'s outer block, between its two closing `${EndIf}`. Anchor on `      Abort\n    ${EndIf}\n  ${EndIf}\n!macroend` (it occurs once).
   The widened count at pk:280-291: the `ReadEnvStr` row (1) and the `StrCpy $CoAgentHome` row (1) become token counts over `code(s)`, lower-cased and split on whitespace as the rule at pk:305-311: first token `readenvstr`; first two `strcpy`, `$coagenthome`. The `StrCpy $CoAgentData ` row STAYS EXACTLY AS IT IS: widened, it runs before G5 and catches control 23 first (3, not 2); G5 pins every `$CoAgentData` line, so it loses nothing.

5. (c) Verdict Note C3, ONLY the trailing-backslash rule: G6, after G5, the LAST rule. Over ALL lines of the file (comments included; `code()` drops them), refuse any line whose `trim_end()` ends in `\`, message `G6:`. It must stay after the `$CoAgentOwner` rule at pk:350-360: control 11 continues a line with `\` and must still fail on that rule's own message. Red control 24: `    ; x \` inserted before the `StrCmp $CoAgentGuard "0"` line, asserting `G6:`. Not in this round: anything else of C3 (D-7, D-8, an instruction allow-list).

6. (d) Note L1, in your STATUS: line 71 `now :195-198` reads `now :196-199`; line 72 `(:163 /r, :197, :198, :200)` reads `(:164 /r, :198, :199, :201)`.

7. Commit: ONE new commit on top of `030241f` holding the two test files. Then the red proof of item 3, then the runs of item 8, then push.

8. Runs (from the brief's "Scope and runs", the test-only subset): heavy_runs 0-2 and the `df` floors before each; a fresh empty `B = /private/tmp/pcug-<6 hex>` per run. (i) the daemon literal (build bins, then `cargo test --locked --no-fail-fast -p coagent-daemon`): expect `redirect_check` 15 passed; (ii) the pin literal (`--test pk_nsis_hooks`, with `-- --nocapture`): controls 1-24 `fired`, 22 and 23 on `G5:`, 24 on `G6:`, 12-21 on their rules as before; (iii) fmt `--check` and clippy `--all-targets --locked -- -D warnings`, both workspaces. Not run: `build.sh` (A1), any app, installer, makensis or PC step.

9. NOT IN THIS ORDER (do not do them): the AT/D-2 and D-3 tests (they need `main.rs` made injectable: product code, next round); D-7; D-8; any change to the PC appendix in STATUS.

10. Stop. Scope proof: `git -C '<wt>' diff --name-only 030241f250db68050fb4b07cf606ac8e1ae12357..HEAD` lists exactly the two test files; the brief's scope check from BASE still prints nothing, and its `lib.rs` control prints it. `ls-remote` shows your head. Last two lines of STATUS: the new head sha, then

READY FOR QA PC-UNINSTALL-GUARD R2

DRAFTER'S NOTES FOR FRIDAY (cut before sending)

Cites are at head H = 030241f (files read whole via `git show H:<path>`). hk = hooks.nsh, pk = pk_nsis_hooks.rs, rc = redirect_check.rs, dd = datadir.rs, mn = main.rs.

Choices
- C1. Verdict says "a const DATA_LINES array". Chosen: `fn data_lines() -> Vec<String>`. Reason: two of the 14 lines are the KL/KE boxes, and R12 holds each text once as a const in pk; a const &str array would spell them a second time. The comparison `Vec<&str> != Vec<String>` already compiles at pk:374 (`q != question_lines()`). Lines hk:76 and hk:82 (stop boxes) are held in no const today: the seat must spell them in data_lines() (new duplication, test-only).
- C2. CLASH between two verdict proposals: widening the count at pk:280-291 to case/space-insensitive tokens for ALL rows makes control 23 (two spaces) fail on the count rule (StrCpy $CoAgentData count 3, not 2), which runs before G4/G5, so 23 could not "fail on G5:". Simulated in Python on hk at H: control 23 widened data count 3; exact count 2. Chosen: widen only ReadEnvStr and StrCpy $CoAgentHome; keep the $CoAgentData row exact (G5 strictly covers it). Alternative for you: widen all and let 23 assert the count rule's message.
- C3. G5 placed after G4 (verdict; brief R7 "rules after 2b's"). Being after every existing rule, no control 1-21 can reach it first (each already fails earlier; the loop asserts its own message). Controls 22/23 checked by reading against every earlier rule (NEVER, hooks, bodies, PRE/POST, nsExec 3, stop, folders, exact counts, deletes, recursive, question, owner rules, G1-G4): none trips. Not compiled or run.
- C4. Trailing-backslash rule named G6, control 24 (verdict names neither). Must be last: pk control 11 (pk:465) inserts `StrCpy \` + newline and asserts the owner rule's message (pk:471-474); G6 earlier would steal it.
- C5. D-1 test bypasses `check()` because `snapshot()` unwraps `symlink_metadata` (rc:104), which fails with EACCES inside a 0o400 folder [REASONED, macOS search-bit semantics; the checker's w13 used 0444 and got `unreadable: …/data/r/lnk`]. chmod changes ctime, not mtime, so snapshot equality holds [REASONED].
- C6. Mutant red proof by `git archive` copy + COAGENT_TOOLS, modelled on the checker's run_mut.sh (gate_pc_uninstall_guard_tests/run_mut.sh); copy method not shown in its scripts. This needs R9 superseded for one run; said by name in item 3.
- C7. Stop line `R2` (capital): fleet briefs use both `r2` (more often) and `R2` (AUDIT-EMAIL-6, GATE-BIND-B); the brief itself has no round form. Begins with READY.
- C8. Runs: took the daemon literal, the pin literal, fmt and clippy from the brief; dropped nothing else (build.sh already withdrawn). Daemon suite kept whole though only rc changes.

Facts (H)
- dd:1235 = `unreadable.get_or_insert(p);` in the `Err(_)` arm of the entry `symlink_metadata` (dd:1230-1237); dd:1215/1221 are the folder-level arms. Blanked, entry errors vanish and dd:1243 gives Ok(None) -> mn:326-328 exit 0. Names are sorted (dd:1225), so `link` < `own.txt` is the first remembered.
- dd:1066 Display `unreadable: {path}`; mn:334-336 prints `error: {e}`, exit 3.
- hk lines ending in `\`: 0 (`grep -c '\\[[:space:]]*$'`; positive control on a sample printed 2). So (c) is IN.
- Code lines naming $coagentdata: 14 (listed in item 4); comments name it nowhere (hk:31 holds `$CoAgentHome\data`, not the variable).
- Anchors: control 22's occurs once, control 23's once; `    !insertmacro CoAgentFolders\n` twice (hk:56, hk:194).
- ReadEnvStr: once (hk:43); StrCpy $CoAgentHome: once (hk:47).
- L1: hk:164 RMDir /r, 196-197 Delete, 198-199 RMDir, 201 RMDir. STATUS:71 and :72 hold the off-by-one cites.
- mn:338-345 Timeout/Disconnected arms: unchanged, untested (next round).

Could not determine
- Whether `--locked` in the B/mut copy needs network (registry cache under tools/cargo used by earlier runs; unverified).
- The brief has no network rule and no BACKLOG rule bearing on this; no "no edit after READY" rule either.
- Nothing compiled or run by me.
