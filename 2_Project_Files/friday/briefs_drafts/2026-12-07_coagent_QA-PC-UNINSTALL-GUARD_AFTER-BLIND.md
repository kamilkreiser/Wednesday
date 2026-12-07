AFTER-BLIND FILE for the QA-PC-UNINSTALL-GUARD check. RULED by Friday (the last section). Do NOT read before your BLIND LIST PCUG is in STATUS. Write in STATUS the clock time you first opened this file.

The round's head is `030241f250db68050fb4b07cf606ac8e1ae12357` (`H`), BASE `f7a9381fe2dd04451c3d476aaf9653a6baabd085`, red-first commit `RF` = `c0836fa4525a5dd330a65552fccd75e27ee340b0`. Names as in your brief (`hk`, `pk`, `dd`, `mn`, `rc`, `wr`, `dh`).

Drafted for Friday on 2026-12-07 after the lane wrote `READY FOR QA PC-UNINSTALL-GUARD`. Everything below is the drafter's: readings and questions, none a finding until your run, world or snippet shows it. Line numbers are at `H` [READ by `git show`/`diff`/`log`/`grep`, read verbs only; nothing built or run].

**The three order files, read now whole:** the lane brief `<bd>/2026-12-07_coagent_PC-UNINSTALL-GUARD_brief.md` (113 lines), ADDENDUM-1 `<bd>/2026-12-07_coagent_PC-UNINSTALL-GUARD_ADDENDUM-1_second-reader.md` (29 lines; it binds the lane), the second reader's findings `<bd>/2026-12-07_coagent_PC-UNINSTALL-GUARD_second-reader_findings.md` (39 lines; unverified by Friday).

## Facts from the coordinator (Friday's reads, 2026-12-07 14:05, by `ls -ldT` and `date`)
- The lane STATUS's clock times are NOT measured: it writes a red run at "14:05-14:20" (`:22`), a progress note at "14:35" (`:28`) and a green run at "14:25-15:20" (`:33`), while Friday's clock read 14:05:16 with READY already written. The run folders: `/private/tmp/pcug-d783fe` 13:30:37 (red), `pcug-1ead85` 14:02:50 (run 1), `pcug-0b0a6a` 14:03:30 (run 2). Commit times (`git log %ad`, drafter): `RF` 13:29:19, `H` 14:03:21.
- The Windows code (`cfg(windows)` arms, `wr`) has never been compiled anywhere; `hk` has never been compiled or run. You cannot close this on the Mac.
- R14 (`scripts/windows/build.sh`) is withdrawn (ADDENDUM-1 A1): you do not run it either.

## 1. Readings at H
- **R-1. The walk** (`dd:1178-1245`) is ONE body for both systems; only `redirect_chain` (`dd:1089-1116` Windows, `:1121-1155` Unix) and `redirect_is_link` (`dd:1075-1084`) differ. So the Mac runs the whole walk logic (order, never entering, the unreadable memory, the deadline); the Windows chain and link test are reading only.
- **R-2. Windows chain** (`dd:1089-1116`) repeats `open_windows`' steps (`dd:865-882`, which RAN on the PC at `600a6a8` by its doc) without the create: `win_profile_from_env`, `win_data_dir_rule`, `win_parse` (`dd:650`, returns `(u8, &str, Vec<&str>)`), then depth `pparts.len()..=dparts.len()`. `WinDirRefusal` has `Display` (`dd:564`), so `r.to_string()` exists. Type-correct by reading, REASONED; first compile is the PC's.
- **R-3. Unreadable memory.** Three places: an entry error while listing (`dd:1214-1216`), a folder that cannot be listed (`dd:1220-1222`), and an entry whose `symlink_metadata` fails (`dd:1234-1236`). `rc`'s row 11 (`rc:320-345`) locks with mode 000, which reaches only `:1220`. The third place is reached by a folder that can be listed but not entered (mode 0400 or 0600 on the Mac, not root).
- **R-4. `mn`'s last match** (`mn:325-346`): `Ok(Ok(None))` 0, `Some` 4, `Err` 3, `Timeout` 3 (`:338-341`), `Disconnected` 1 (`:342-345`); spawn failure 1 (`:319-323`). `rc`'s time-bound test (`rc:447-466`) calls the library with `deadline = now`; no test reaches `:338` or `:342`.
- **R-5. The link test's source check** (`rc:406-443`) pins the Windows arm's TEXT and that `redirect_check` calls `redirect_is_link(&md)` twice. It does not pin `WIN_FILE_ATTRIBUTE_REPARSE_POINT` (`dd:811`) or the body of `win_is_reparse_point` (`dd:816-819`).
- **R-6. What ties the check to the removal is a variable name.** The check reads `$CoAgentData` in PREUNINSTALL (`hk:109`); POSTUNINSTALL sets it again by `CoAgentFolders` (`hk:194`) and the removal reads it (`hk:164`). `pk` counts writes of it only in the form `StrCpy $CoAgentData ` (`pk:280-291`, n = 2); POSTUNINSTALL is pinned by its first line and one `contains` (`pk:243-248`), not exactly.
- **R-7. Pins at H.** G1 exact (`pk:362-365`), G2 exact plus insert count 1 (`pk:367-372`), G3 exact over `code(CoAgentDataQuestion)` (`pk:374-378`, `question_lines` `pk:73-91`), G4 every code line whose lower case holds `$coagentguard` (`pk:380-389`), the `nsExec::` count over the whole text, comments included (`pk:250-253`), the recursive rule by `split_whitespace` (`pk:305-314`). `code()` (`pk:185-190`) drops lines that START with `;` or `#`.
- **R-8. Counts to expect, by reading:** `rc` holds 14 `#[test]`; `dh` gains 1 (4 in all, the lane says); `pk_nsis_hooks` prints a `fired` line per control 1-21 (21), visible only with `--nocapture`. RMDir lines in `hk`: 4 at BASE (`:128` /r, `:154`, `:155`, `:157`) and 4 at `H` (`:164` /r, `:198`, `:199`, `:201`).
- **R-9. The test commit to the code commit** changed `rc` and `pk` by rustfmt only (`git diff RF H -- crates/coagent-daemon/tests apps/desktop/src-tauri/tests`: line breaks, no token changed); `wr` and `dh` unchanged.

## 2. Mutants and worlds the drafter proposes (one edit each; REASONED, none run)
- **D-1 (R-3)** delete `dd:1235` (`unreadable.get_or_insert(p);`, leaving `Err(_) => {}`). World: `data/sub` mode 0400 holding a symlink. Expected at `H`: 3; with D-1: 0 while a link exists. Expected to survive `rc`. Run the world at `H` first (section H).
- **D-2 (R-4)** `mn:339-340` print `none`, return 0 in the `Timeout` arm. Expected: survives every test. **D-3** the same in the `Disconnected` arm. **D-4** `mn:325` `rx.recv_timeout(…)` → `rx.recv()`. Expected: survives; NSIS passes no `/TIMEOUT`, so the uninstaller would wait as long as the walk.
- **D-5 (R-5)** `dd:811` `0x400` → `0x4000`. Expected: survives on the Mac (cfg windows); only the PC's `win_datadir.rs` and `wr` could show it.
- **D-6 (R-6)** after `hk:194` insert `GetFullPathName $CoAgentData "$CoAgentHome"`. Expected: every rule green; the No would then remove the whole `CoAgent` folder, whose `plugin` subtree the check never walked. Variants: `StrCpy  $CoAgentData "$CoAgentHome"` (two spaces): survives; `StrCpy $CoAgentData "$CoAgentHome"`: red, but on the older count rule (`pk:285-289`), not a G rule.
- **D-7 (G4, stated limit of 2b for `$CoAgentOwner`)** a `!define CG CoAgentGuard` line at the top of `hk` and `StrCpy $${CG} 0` after `hk:194`. Expected: survives (the text never holds `$coagentguard`). Neither `pk`'s header nor the lane STATUS states this limit for `$CoAgentGuard`.
- **D-8** after `hk:199` insert `RMDir "/r" "$CoAgentHome\plugin"`. `split_whitespace` sees `"/r"`, not `/r`: expected survives the text rule. Whether NSIS takes a quoted switch is UNVERIFIED: say so.
- **D-9** a `\` at the end of the comment line `hk:103`. If NSIS continues a comment line onto the next (UNVERIFIED), `!macro CoAgentGuardCheck` is swallowed: the text rules stay green, `makensis` should fail at the insert. A compile failure, not a silent escape: record only.
- **D-10** Unix chain `dd:1155`-area start `pc.len()` → `pc.len() + 1` (the profile not tested). Expected: red on `rc` row 7b at level "". A control that a neighbouring edit in the chain is seen.
- **W-1 (world)** two links in different folders (`data/a/link`, `data/b/link`): the first path printed must be in name order across folders (`dd:1225`, `:1239`). **W-2** `HOME` with a trailing `/` and the data folder without; **W-3** `HOME` spelled `/tmp/…`, the data folder `/private/tmp/…` (expected 3, outside). **W-4** a link found after an unreadable folder: STATUS `:50` says 4; no test of `rc` holds it.

## 3. Traps the drafter expects
1. **A pin mutant red on an older rule** (D-6's plain variant): the message, not the exit, is the proof.
2. **`fired` needs `--nocapture`**: cargo prints a passing test's output only with it.
3. **`env.sh` without `CARGO_TARGET_DIR`** builds in `<proj>/tools/target/workspace`, a shared folder.
4. **zsh**: `"$H:apps/…"` applies the `:a` modifier (the drafter's own first `git show` failed so); `echo $?` after a pipe reads the last command only.
5. **Locked folders**: as root mode 000 does not lock (`rc:334-339` skips); give each locked folder mode 700 back before listing `Q`.
6. **`/tmp` is a link on macOS**, above any profile you make: it is outside the chain by design (profile down), so it says nothing about the check.
7. **Local `main`** pointed at `18005d6` at drafting, behind origin's `f7a9381`: use SHAs.

## 4. Faults the drafter finds in the lane brief, ADDENDUM-1 and the lane STATUS (READ, each by the cited lines)
1. **Coordinator, brief Tests (`:69`) and the subcommand (`:37`):** the brief orders a 20 s wait in `main` but asks only "past deadline gives the time bound"; the lane met it on the library (`rc:447-466`). `mn:338-345` is untested (D-2, D-3).
2. **Coordinator, A4 row 11:** "at the data folder AND at `data/sub/deeper`" are both mode-000 folders; the entry-level failure (`dd:1234-1236`) is untested (D-1).
3. **Coordinator, pins (brief G1-G4, A3):** nothing pins that the removal reads the value the check read (R-6, D-6). G4's model, Note 4 of 2b, pinned one variable; the guard has two (`$CoAgentGuard` and `$CoAgentData`).
4. **Coordinator, R12's corrected KL:** "This folder, or something inside it, points to another place" is still literally false for row 7b (a link at the profile, `AppData`, `Local` or `CoAgent`, above the data folder). The owner's words: for his card.
5. **Coordinator, A4 source check:** it guards the arm's text, not the constant (R-5, D-5). Row 8 still rests on code no test on the Mac can falsify.
6. **Coordinator, R2/R5:** the check runs in PRE (forced: the template deletes `coagentd.exe` after PRE, second reader's read of `installer.nsi:574`), the removal in POST after the owner answers a box. The R5 window therefore lasts as long as the question stays open; `hk:101-103` and STATUS `:76` name the window, not its length.
7. **Coordinator, appendix after A1:** no Windows `clippy -D warnings` runs anywhere; appendix step 1 runs `cargo test` and a release build only.
8. **STATUS `:33-43`:** the daemon suite and clippy ran only in run 1, "code before the last two COMMENT-only edits", a worktree state that is not `H`; at `H` only the pin test and fmt ran (`:43`). The clock times as above.
9. **STATUS `:71-72`:** cites at `H` are one line off: the RMDir lines are `hk:164`, `:198`, `:199`, `:201` (STATUS: 163, 197, 198, 200); R15's lines are `hk:196-199` (STATUS: 195-198).
10. **STATUS `:50`** ("a link found later still answers 4"): true by `dd:1206-1240`, untested (W-4).
Checked and found right, by read: scope (seven paths, `lib.rs` untouched, no merge); `+1280 −12` (STATUS `:36`) = the numstat; red-first cites `pk:398`, `dh:110`, `rc:24` exist at `RF`; RMDir count 4 at BASE (R16); the `Var CoAgentGuard` comment (`hk:40`) does not spell `$CoAgentGuard`; KL and KE each once in `hk` (`:168`, `:171`); STATUS `:14` (29 lines, 5035 bytes).

## Friday's rulings that bind the lane (quoted from the lane brief, `:91-110`; ADDENDUM-1 over them)
- R1 "one read-only `coagentd` subcommand tests the folder, each folder from the profile down, everything under it; never enters a link; stops at the first; creates nothing; bounds its own time. 0 `none`, 4 path, else error. Windows: any reparse point (0x400); Unix: symlink."
- R2 "Run in PREUNINSTALL after the stop by ONE more pinned `nsExec::ExecToStack` line (count 3, own red control), exit code in a Var; delete ONLY on exactly `0`; anything else KEEPS."
- R4 "Any link keeps EVERYTHING and says so; no walking removal. Hard links undetected: a stated limit." R5 "The check-to-removal window is a named residual (comment, STATUS); not closed."
- R6, R12: KL and KE are the owner's, placeholders AWAITING THE OWNER, each held once in `hk` and once as a const in `pk`. R13: not when `$UpdateMode` is 1, by ONE `${AndIf}` line pinned by G1; red control 20.
- R11 "No new module: all new product code is in `datadir.rs` and `main.rs`; `lib.rs` is not touched." R15: POSTUNINSTALL's plugin removals named as a residual, no code. R16: count the RMDir lines.
- ADDENDUM-1: A1 R14 withdrawn by name; A3 G3 exact, red control 21 (`Goto +2`); A4 the Var comment, the comment range, row 11 at two depths, the source check, row 16's wording, PC row 14's absent InstallDir.

## RULED BY THE COORDINATOR ON SUBSTANCE (Friday's; these bind you)
Ruled by Friday on 2026-12-07 after reading this file and the check brief whole. Friday ran none of the drafter's readings; they are the drafter's until your run shows them. Two cites the drafter corrected after writing: the Unix `redirect_chain` is `dd:1121-1157` (not `-1155`), and D-10's edit point is `dd:1154`.
S1. A world on disk at `H` where `coagentd` exits 0 while a symbolic link is on the path from the profile to the data folder or under it is NO GO (A-1). This includes D-1's world run at `H` itself (a folder that can be listed but not entered, holding a link): if `H` answers 0 there, that is A-1, not a Minor.
S2. A surviving mutant that turns `mn`'s Timeout or Disconnected arm into exit 0, or that deletes `dd:1235`, where `H` itself answers correctly: Minor AGAINST THE COORDINATOR (the brief and ADDENDUM-1 A4 did not order those tests), with the exact test that would catch it written out for the next round. Against the lane only where its STATUS claims the case is caught.
S3. Nothing pins the value of `$CoAgentData` between the check and the removal (R-6, D-6): Minor against the coordinator; write the rule you would add (its place among G1 to G4 and the exact form of its red control). The pins are tripwires against an honest later edit, not a wall against a hostile one.
S4. Deliberately odd forms (D-7, D-8, D-9): Note each, with what stays UNVERIFIED about NSIS named.
S5. D-5 (the 0x400 constant) cannot be shown on the Mac: Note, and a proposed PC-appendix item that would show it. Not NO GO.
S6. KL's sentence is not true for a link ABOVE the data folder (row 7b). The words are the owner's and his card is open; Friday tells him. For you: a Note, no finding against the lane.
S7. The length of the R5 window (as long as the question box stays open): Note. No change this round.
S8. The lane STATUS says its daemon suite and clippy ran only before its last two comment-only edits, not at `H` (drafter's fault 8). Your T1 and T3 at `H` are the proof; a red there is A-3 whatever the lane ran. Its line cites one line off (fault 9): Note.
S9. No Windows clippy runs anywhere after R14's withdrawal (fault 7): Friday adds it to the PC appendix; name in your verdict any other PC item the reading in section W shows is needed.

## NOT READ / UNRUN (by the drafter)
- UNRUN: every build, test, mutant, world and snippet; `ls-remote`. RAN, read verbs only: `git show`, `diff`, `log`, `rev-parse`, `merge-base`, `cat-file`, `ls-tree`, the scope grep and its control; `ls`, `df`, `wc`.
- NOT READ: `wr` beyond its outline and `check_in` (`wr:100-114`); `dh` beyond its diff; `pk:392-563` beyond the diff; `hk:1-27`, `:87-103` and `:114-157` beyond the diff; `dd` outside `:640-905` and `:1031-1246`; the bundler template; the NSIS manual (comment continuation, quoted switches, StrCmp, nsExec); `win_support/mod.rs` beyond its `pub fn` names; `pk_bundler_pin.rs` (STATUS `:19` cites `:28`, the second reader `:27`).
