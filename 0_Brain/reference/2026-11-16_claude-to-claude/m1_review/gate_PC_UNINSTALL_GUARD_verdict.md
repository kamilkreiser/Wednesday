GO WITH NOTES
head 030241f250db68050fb4b07cf606ac8e1ae12357

# Gate verdict: PC-UNINSTALL-GUARD (independent check QA-PC-UNINSTALL-GUARD, Opus, 2026-12-07)

Q = `/private/tmp/qg-c8c078`. STATUS = `coagent/5_Project_History/STATUS_QA_PC_UNINSTALL_GUARD.md`. Evidence = `gate_pc_uninstall_guard_tests/` (logs/, worlds/, scripts, `MANIFEST.sha256`).

## BLUF
1. **No NO GO condition holds.** In 25 worlds on disk, `coagentd` at H never exits 0 while a symbolic link is on the path from the profile to the data folder or under it. That includes AFTER-BLIND's D-1 world (a folder that can be listed but not entered, holding a link: exit 3). Every tree was unchanged. By reading, no path in `hk` reaches `RMDir /r` (hk:164) unless the guard is exactly "0", the owner pressed No, and OwnerRun said 1.
2. **The suite is green at H, run by me:** T1 gave 84 `test result: ok` lines, 370 passed, 0 failed, 2 ignored (pre-existing rulings); `redirect_check` 14 passed, `dn_help` 4. T2 passed with 21 `fired` lines. fmt and clippy `-D warnings` are clean in both workspaces. Scope is closed (seven paths, `lib.rs` untouched, no merge). Red first was real: the three failures the lane quotes reproduce exactly at RF, and the BASE program answers exit 2.
3. **Every named pin fires on its own rule for a line added inside what it pins; none sees a value changed elsewhere or an odd form.** Ten mutants survive the tests, as I predicted blind. The ones that matter: the removal and the check can be made to read different `$CoAgentData` values (K5, K6, D-6 green), and an entry-level read error, the Timeout arm or the Disconnected arm can be turned into exit 0 unseen (D-1, AT, D-3). At H the code is right in every one of these; only the tripwires are missing. These are Minor, against the coordinator's orders (S2, S3).
4. **What the Mac cannot settle stays on the PC:** the Windows arms (`cfg(windows)` chain, the 0x400 constant), `wr`, and all NSIS meaning (StrCmp jumps, nsExec's stack, comment continuation, quoted switches) have never compiled or run. They are listed below as PC-appendix items.

## Facts (section 0, 14:19-14:20)
- `ls-remote origin`: `pc-uninstall-guard` = 030241f250db68050fb4b07cf606ac8e1ae12357 (= H); `main` = f7a9381fe2dd04451c3d476aaf9653a6baabd085 (= BASE, not moved). `merge-base --is-ancestor BASE H` exit 0; `log --merges BASE..H` empty.
- `log BASE..H`: `c0836fa4525a5dd330a65552fccd75e27ee340b0 f7a9381 2026-12-07 13:29:19 +1100` (tests), `030241f250db68050fb4b07cf606ac8e1ae12357 c0836fa 2026-12-07 14:03:21 +1100` (code).
- numstat: pk 188/4, hk 52/8, dd 212/0, mn 53/0, dh 32/0, rc 466/0, wr 277/0.
- The lane STATUS's last two non-empty lines are H, then `READY FOR QA PC-UNINSTALL-GUARD`. `id -u` = 501 (not root).

## BLIND LIST PCUG (in STATUS)
Started Mon 7 Dec 2026 14:19:52 AEDT · closed 14:35:05 · AFTER-BLIND first opened 14:35:05.
Said in STATUS: my awk window over-read dd 805-810 and 820-840 (outside the allowed range; not used). The T1 and T2 suite runs were started at 14:27 and 14:28, before I opened the orders; their logs were unread until 14:35. The worlds were built (not run) before the list closed.
- **A (guard value table): every cell held, by reading.** OwnerRun (hk:135-137, unread when I predicted) gives 0 for silent, passive and update, as predicted. "0" + No → hk:164; "4" + No → hk:168 (KL); every other value (3, 2, 1, crash code, "error", "timeout", "not run", never set) + No → hk:171 (KE); Yes, silent and passive → kept, with no box. Update → POST skipped (hk:193), and the check never runs (hk:108). `coagentd.exe` absent → "not run" → KE.
- **B (worlds): every prediction met** (section H). The rows I could not build: B19, the time bound (needs 20 s of walk); B12g, B16, B17 and B18 were left out under the 25-world cap. B16 and B18 are covered by rc:376 and rc:240.
- **C (12 blind mutants run): every prediction met.** K1, K3 → G1; K4 → G3; A4, D5, D1, D3, D4 → rc rows; K5, K6, K7, AT survive. Not run (cap): K2, D2, A0, A3.
- **D (pin grid):** every k1 cell is caught on its own rule (controls 12-21, and my K3/K4). Every k3 and k4 cell survives as predicted where run (K5, K6, K7; AFTER-BLIND D-6, D-7, D-8, D-9). The cells I filled with new mutants (N-a…N-o) were not run; they are reasoned only.
- Wrong predictions: none, so none is repaired. One prediction was refined by its run: AFTER-BLIND's D-4 (`recv()`) does not compile (E0308 ×2), so it is not a viable one-edit mutant. I reasoned this before running it.

## S. Scope: FOUND clean · TESTED (git) · HOW
`diff --name-only BASE...H` = the seven paths; the grep printed nothing (exit 1); the control printed `lib.rs` (exit 0); `diff --stat BASE H -- lib.rs` printed nothing; no merge. Evidence S_scope.txt.

## R. Red first: FOUND real · TESTED · HOW Q/r = RF, lean, own targets
- pk: `pk_nsis_hooks.rs:398:15` `"nsExec:: appears 2 times, not 3"`.
- dn_help: `dn_help.rs:110:32` `"no redirect-check line"`, 3 passed / 1 failed.
- redirect_check: `error[E0432]: unresolved imports coagent_daemon::datadir::redirect_check, …::RedirectFault`.
All three equal the lane STATUS :23-25. BASE's program on a world holding a link: `coagentd: unknown argument` + USAGE, **exit 2**, tree unchanged (so an old `coagentd.exe` would make the hook keep the data, with KE). Commit times: RF 13:29:19 is before H 14:03:21. The lane's clock times (red "14:05-14:20", after H's commit) are not evidence, as Friday ruled; my runs are the proof.

## T. Tests at H: FOUND green · TESTED · HOW default profile, own targets
- T1 (14:27:01-15:00:22): rc 0. 84 `test result:` lines, all `ok`. 370 passed, 0 failed, 2 ignored: `gr3::r3_item2…` and `gr3::r3_local_client…`, each carrying a Friday RULING. `redirect_check` 14 passed; `dn_help` 4 passed. No UNRUN, SKIPPED or NOTE line (not root, so row 11 ran). `Compiling coagent-daemon v0.0.1 (/private/tmp/qg-c8c078/h/crates/coagent-daemon)`.
- T2 (14:28:22-14:28:46): rc 0, `ok. 1 passed`, 21 lines holding `fired`; 12-21 each on its own rule.
- T3: fmt `--check` rc 0 in both workspaces. clippy `--workspace --all-targets --locked -D warnings` rc 0 in both. One cargo manifest warning, pre-existing and outside scope: `unused workspace dependency rand_core` (Cargo.toml:38).
- Against the lane's RAN figures (STATUS :40-43): 84 ok lines, rc 14, dh 4, pk 1, controls 1-21 fired: **all equal**. The lane ran its daemon suite and clippy before its last comment edits (not at H). Mine ran at H and are green (S8).
- NOT tested: `cargo test --workspace` (Friday's merge check); anything on Windows.

## H. Worlds: FOUND correct · TESTED (25 worlds) · HOW `env -i HOME=… Q/coagentd_H redirect-check --data-dir …`, `ls -laR` before and after diffed
0 + `none`: clean (with a FIFO), `.` spelling, HOME with a trailing `/`.
4 + the path: HOME a link; AppData a link; data a link; a folder link, a link two levels down, a dangling link and a file link under data; a trailing `/` on a linked data folder (prints it without the `/`); `//`; an unreadable folder then a link (W-4: 4, `data/c/lnk`); two links in different folders (W-1: `data/a/link`, name order).
3: data mode 000 (`unreadable: …/data`); AppData mode 000 (`unreadable: …/AppData/Local`); deeper 000 (`…/data/a`); **list-not-enter 0444 holding a link (`unreadable: …/data/r/lnk`)**; `..`; relative; the HOME part in another case; data = profile; outside; absent; HOME `/tmp/…` with data `/private/tmp/…` (W-3: not inside).
Every tree unchanged. **No exit 0 with a link anywhere (A-1 does not hold).**

## M. Mutants: TESTED 22 (12 blind + 8 AFTER-BLIND + the X1 binary shown on a world) · HOW each its own copy and own empty lean target; diffs in K_diffs*.txt, one line each (D-7 is two lines, as AFTER-BLIND writes it)
Caught, each on the predicted rule: K1 (hk:109 `$TEMP`) `G1:`; K3 (hk:110) `G1:`; K4 (hk:163 jumps) `G3:`; A4 (mn:332 4→0) 6 rc rows; D5 (dd:1083 false) 6 rc rows; D1 (dd:1230 metadata) 4 rows; D3 (dd:1239 no descent) 3 rows incl. row11; D4 (dd:1154 chain from data) row7b; D-10 (pc.len()+1) row7b.
**Survive (all tests green):**
- K5: `strcpy $CoAgentData $CoAgentHome` after hk:199. The removal reads the CoAgent folder.
- K6: `StrCpy  $CoAgentData "$CoAgentHome\plugin"` (two spaces) after hk:84. The check reads the plugin folder.
- D-6: `GetFullPathName $CoAgentData "$CoAgentHome"` after hk:194.
- K7: `; reviewed \` before hk:163. If NSIS continues the comment (UNVERIFIED), the StrCmp "0" is swallowed and No always removes.
- D-7: `!define CG CoAgentGuard` + `StrCpy $${CG} 0`.
- D-8: `RMDir "/r" "$CoAgentHome\plugin"`.
- D-9: `\` at the end of hk:103.
- AT = D-2: mn:340 Timeout → 0.
- D-3: mn:344 Disconnected → 0.
- **D-1: dd:1235 blanked.** Its built program on world w13 answers **exit 0, `none` with a symlink present**; H on the same world answers 3.
Not viable: D-4 (`recv()`), which fails to compile. Not run (reasoned): K2, D2, A0, A3; D-5 (cfg(windows): the Mac compiles none of it, and rc:406-426 reads only the arm's text; 0x400 appears in rc only in a comment, rc:404).

## G. The hook: FOUND as table A · READ · HOW hk at H, line by line
To reach hk:164, the run must not be an update (hk:193); USERPROFILE must be set (hk:195); OwnerRun must give 1 (hk:160); the data folder must exist (hk:161); the owner must press No (hk:162 falls through only on No; /SD IDYES); and the guard must be exactly "0" (hk:163). The guard is written only at hk:105 ("not run") and hk:110 (the Pop after the check). The check runs only when the exe exists, the data folder is spelled, and this is not an update (hk:106-108), after the stop (hk:188-189). For the PC: StrCmp's jump semantics (`0` = next line), nsExec::ExecToStack pushing the exit code above the output, the template running PREUNINSTALL before it deletes `coagentd.exe` (second reader's read of installer.nsi:574, not mine), and `RMDir /r` on a folder holding no reparse point.

## W. The Windows code: READ
- `redirect_chain` (Windows, dd:1089-1116) repeats `open_windows` dd:865-882 call for call (the same `win_profile_from_env`, `win_data_dir_rule`, `win_parse`, the same map_err types, the same depth range), minus the create. `WinDirRefusal: Display` exists (to_string). This is type-correct by reading; it first compiles on the PC.
- `redirect_is_link` (Windows) = `win_is_reparse_point`, which is BASE code that already ran on the PC (dd:809). The constant 0x400 is pinned by no test (R-5 confirmed).
- The daemon's Windows IPC is a named pipe (coagent-ipc/src/endpoint.rs:5, :138-144), so no socket reparse file sits in the data folder to make every check answer 4.
- A USERPROFILE ending in `\` would make `$CoAgentData` hold `\\`. win_parse refuses the doubled separator → 3 → kept (fails safe). This is a reading only.
- Only a PC run can show: that it compiles; mklink /J rows; the 0x400 test on junctions, OneDrive placeholders and AF_UNIX/AppExecLink reparse points; that `fs::symlink_metadata` does not follow a junction; the NSIS semantics in G.

## C. Case table (lane brief rows 1-17 as ADDENDUM-1 changed them)
| row | deciding code | shown by |
|---|---|---|
| 1 no link → 0 removed | dd:1243, mn:326-328, hk:163-164 | Mac w1, rc row1; removal: PC row 1 |
| 2-5 junction/symlinks → 4 KL | dd:1231, mn:330-332, hk:167-168 | Mac w5-w8, rc rows 2-5; junctions: PC rows 2-3 |
| 6 hard link → 0 | (stated limit dd:1171) | rc row6; outside file survives: PC row 6 |
| 7 data a link | dd:1195 | w4, rc row7; PC row 7 |
| 7b profile…CoAgent a link | dd:1154 / dd:1107, dd:1195 | w2, w3, rc row7b, D4/D-10 red; PC row 7b |
| 8 other reparse (OneDrive) | dd:1076-1078 (0x400) | nobody; rc:406 source check reads the text only |
| 9 link after the check | not caught (R5) | nobody, by design |
| 10 removal stops half way | NSIS | nobody |
| 11 unreadable → 3 KE | dd:1214-1222, 1234-1236, 1241-1242 | w9, w10, w12, w13; rc row11 (two depths, mode 000). The entry-level arm (dd:1235) is caught by no test (D-1) |
| 12 absent → no question | hk:161; dd:1198-1199 says 3 | w22, rc row12 |
| 13 Yes/silent/passive/update | hk:135-137, hk:162 /SD IDYES, hk:193 | READ; PC stand-in |
| 14 exe missing → not run, KE | hk:105-106, hk:171 | READ; PC row 14 (noprog) |
| 15 exit 1-3, crash → KE | hk:163, 167, 171; mn:334-345 | 3 by worlds; time bound by library only (rc:448); arms mn:338-345 by nobody (AT, D-3 survive) |
| 16 nsExec error/timeout → KE | hk:171 | nobody (NSIS) |
| 17 Var unset → KE | hk:163/167 on "" | PC row 17 |

## L. The lane's claims
Every RAN count is confirmed (T). The red-first quotes are confirmed exactly (R). Line cites at H are one off at STATUS :72 (RMDir lines are hk:164/198/199/201, not 163/197/198/200) and at :71 (R15 lines are hk:196-199, not 195-198). STATUS :50 ("a link found later still answers 4") is true on disk (w11) but no test of `rc` holds it. Clock times are not evidence (Friday). R16's count of four RMDir lines at BASE (128, 154, 155, 157) and four at H is confirmed by my grep.

## Findings against the lane
- **Note L1** (lane STATUS :71-72): cites one line off at H. Fix: 164/198/199/201 and 196-199.
- **Note L2** (ADDENDUM-1 A4 row 11, "a walk that skips errors below the top must fail a test"; lane STATUS :64): met for folders that cannot be listed (D3 makes row11 red). It is not met for entries that cannot be stat'ed (D-1 survives, and is shown giving 0 with a link on w13). The lane claims only the two mode-000 depths, which hold, so per S2 the rating goes against the coordinator (below).
No Major or Minor against the lane.

## Findings against the coordinator's rulings
- **Minor C1 (S2): tests the orders did not ask for.**
  - No test covers dd:1234-1236 (D-1), mn:338-341 (AT/D-2) or mn:342-345 (D-3); each survives.
  - The test for D-1, to be added to `rc`: `data/sub` mode 0o400 (listable, not enterable) holding `sub/link` → symlink to elsewhere; expect `says_error(&s, "unreadable")` with the path `…/data/sub/link`; skip when running as root. A mutant that blanks dd:1235 must go red.
  - The test for AT and D-3: make the bound and the walk injectable in `main` (e.g. a hidden env var or a `pub fn redirect_check_main(profile, dir, bound, walk: impl FnOnce…)`). Then assert exit 3 + `error: time bound` for a walk that sleeps past the bound, and exit 1 (never 0) for a walk that panics.
- **Minor C2 (S3): nothing pins `$CoAgentData` between the check and the removal.** K5, K6 and D-6 survive. The rule to add, **G5**, goes after G4: the code lines naming `$coagentdata` (lower-cased, any instruction, any spacing) must equal a const `DATA_LINES` array in file order. Red controls: **22** inserts `GetFullPathName $CoAgentData "$CoAgentHome"` after POSTUNINSTALL's `!insertmacro CoAgentFolders` and must fail on `G5:`; **23** inserts `StrCpy  $CoAgentData "$CoAgentHome\plugin"` (two spaces) at the end of CoAgentStopDaemon's outer block and must fail on `G5:`. Also widen the count at pk:280-291 to case- and space-insensitive tokens.
- **Note C3 (S4): odd forms, NSIS UNVERIFIED.**
  - K7/D-9 (a comment line ending in `\`, which NSIS's manual is said to continue; not re-read today): a guard would be a rule that refuses any line ending in `\` in hooks.nsh, with a control putting `; x \` before the StrCmp "0" line.
  - D-7 (`$${CG}`): G4 cannot see a name built by `!define`. `pk:16` states that limit for `$CoAgentOwner` only, not for `$CoAgentGuard`.
  - D-8 (`"/r"` quoted): whether NSIS accepts a quoted switch is UNVERIFIED.
  - Reasoned, not run: `${IfThen} … ${|} RMDir /r … ${|}` and `Exec 'cmd /c rd /s /q …'` both escape the recursive rule and the nsExec count. An instruction allow-list per code line would close all of these.
- **Note C4 (S5):** the 0x400 constant cannot be shown on the Mac; see the PC items.
- **Note C5 (S6):** KL ("This folder, or something inside it, points to another place") is untrue for row 7b. A link ABOVE the data folder: w2 and w3 answer 4 with the path of the profile or AppData. The words are the owner's.
- **Note C6 (S7):** the R5 window lasts as long as the question box stays open (check at hk:188-189 in PRE; removal at hk:164 after hk:162).
- **Note C7 (S9):** no Windows clippy anywhere; Friday adds it to the appendix.

## Proposed PC-appendix items (Friday alone sends work to the PC)
1. `cargo clippy --locked -p coagent-daemon --all-targets -- -D warnings` on the PC (the first lint of the `cfg(windows)` arms and `wr`).
2. Row 8 / D-5: a folder with a non-junction reparse point under data (a OneDrive placeholder if one exists; otherwise `fsutil reparsepoint query` on any reparse point the user can make) → expect 4. Plus one run of a copy whose `WIN_FILE_ATTRIBUTE_REPARSE_POINT` is 0x4000 on the junction row, which must fail.
3. Row 11 on Windows at the entry level: `icacls` deny on `data\sub` for list-only (traverse denied) holding a junction → expect 3, never 0.
4. Stand-in: put `; x \` before the StrCmp "0" line in a copy of hooks.nsh and run makensis. Record whether the line is swallowed (K7/D-9). Also record whether `RMDir "/r"` compiles as recursive (D-8).
5. Stand-in rows 1-2 also print `$CoAgentOut` and confirm that `Pop $CoAgentGuard` receives the exit code (nsExec stack order).

## For the owner
The uninstaller now deletes your CoAgent data only when you press No and CoAgent's own program has just found no link in or above the folder; every other answer keeps your data and tells you so. On this Mac that check was right in every case I built, and the existing tests passed, but none of the Windows parts (the check's PC code and the uninstaller script itself) has ever run, so the PC runs are still needed. A few test tripwires are missing, which a later change could slip past, and those are listed for the next round.

## NOT CHECKED
- Anything on Windows or in NSIS (no makensis, no PC): every READ item in G and W.
- World B19 (a real 20 s walk), and B12g/B16/B17/B18 (cap).
- Blind mutants K2, D2, A0, A3 and AFTER-BLIND D-5 (caps / cfg(windows)), and the grid's N-a…N-o mutants. All are reasoned only.
- `cargo test --workspace` (Friday's merge check); `scripts/windows/build.sh` (withdrawn); the bundler template (not read by me).
- The NSIS manual (comment continuation, quoted switches, StrCmp, nsExec): not re-read today; UNVERIFIED.
