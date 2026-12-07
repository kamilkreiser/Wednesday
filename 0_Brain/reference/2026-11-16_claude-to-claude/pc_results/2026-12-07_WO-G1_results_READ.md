# WO-G1 results, read against the order (second reader, 2026-12-07)

Order: `2_Project_Files/friday/briefs_drafts/2026-12-07_windows-pc_WO-G1_uninstall-guard_at-030241f.md` (79 lines, read whole; cited as O:n).
Results: `0_Brain/reference/2026-11-16_claude-to-claude/pc_results/2026-12-07_WO-G1_results_at-030241f.txt` (1,714 lines by `wc -l`, read whole; cited as R:n).
Lane: head 030241f, base f7a9381 (merge-base of the two is f7a9381 itself).

## A. Every row and step the ORDER names

Note on `out=`: the order says "`out=` may end in a line break before `]`: report as seen" (O:47). Rows below that show `out=[...` then `]` on the next line are scored MATCH on that basis. Byte check: in each of the 13 rows with the break, the guard.txt size in the step-4 listing is exactly expected-string-length + 1 (r1 21, r2 63, r3 74, r4 66, r5 78, r6 21, r7 58, r7bp 33, r7ba 41, r7bl 47, r7bc 55, r11a 79, r11b 90; R:1534-1688); r14 (22) and r17 (15) are exactly the expected length, no break. So the break is one byte (LF or a bare CR, not CRLF) and nothing else differs in length.

| # | Order item | Order expected (quoted) | Results (deciding line) | Verdict |
|---|---|---|---|---|
| 0a | Test-Path C:\c2c\pg | "-> False" (O:14) | R:17 `Test-Path C:\c2c\pg -> False` | MATCH |
| 0b | rustup toolchain list | "must list a toolchain whose name starts 1.100.0 (report the whole list)" (O:15) | R:18 `stable-x86_64-pc-windows-msvc (active, default) \| 1.100.0-x86_64-pc-windows-msvc` | MATCH |
| 0c | Test-Path $mk | "-> True" (O:16) | R:19 `Test-Path $mk -> True` | MATCH |
| 0d | symlink privilege + Developer Mode | "Report both" (O:17-18) | R:20 `(no output line)`; R:21 `AllowDevelopmentWithoutDevLicense -> 1` | MATCH (both reported) |
| 0e | cargo home sizes | size line for registry and git (O:19) | R:22 `<PROFILE>\.cargo\registry 944869247`; R:23 `<PROFILE>\.cargo\git  (empty sum; folder absent)` | MATCH ("folder absent" is the helper's reading: the order's command, with SilentlyContinue, prints the same empty sum for an empty folder) |
| 0f | make C:\c2c\pg, tmp, nsi, prog | no output asked (O:20) | R:1475-1494 (step-4 listing has nsi, prog, tmp) | MATCH (by the end listing) |
| 0g | bundle size + hash | "4319953 and af2e9189...fd97 (case ignored)" (O:22) | R:25 `Bundle: 4319953 bytes, SHA256 AF2E9189...33FD97 (match)`; R:1502 `g1.bundle 4319953` | MATCH |
| 1 | clone, checkout, rev-parse, status, ls-files --eol | "HEAD 030241f... and status empty ... Report the eol line" (O:26) | R:31 `030241f250db68050fb4b07cf606ac8e1ae12357`; R:32 `status []`; R:33 `i/lf    w/lf    attr/text=auto eol=lf ... hooks.nsh` | MATCH |
| 1-rustc | rustc --version | "starts `rustc 1.100.0`" (O:27) | R:35 `rustc 1.100.0 (0ef1bc386 2026-11-09)` | MATCH |
| 1a | cargo test win_redirect_check | "Report every `test ` line, every `UNRUN:` line ... and the `test result:` line; 10 tests expected" (O:29) | R:37 `exit 0`; R:38-47 ten `test ... ok` lines (counted: 10); R:48 `test result: ok. 10 passed; 0 failed` | MATCH for the test lines and result. "No UNRUN: line" is NOT SHOWN: only 11 lines of 1a.log are in the mail (about 592 bytes with CRLF) while 1a.log is 5136 bytes (R:1497) |
| 1b | cargo clippy --all-targets -D warnings | "Send its output WHOLE. A warning or error does NOT stop the order" (O:31). No expected exit given. | R:49 `exit 101 - WHOLE`; R:50-634. Byte check: R:50-634 is 585 lines, 26,629 bytes of text; with CRLF that is 27,799, exactly 1b.log's size at R:1498 | MATCH as an instruction (sent whole, went on). The result is a FAILURE of clippy on Windows: see C |
| 1c | cargo build --release coagentd, copy | "Not exit 0: send the log WHOLE, STOP" (O:33) | R:636 `exit 0`; R:638 `Finished release ... in 1m 09s`; R:639 `7261696 bytes`; R:1531 `prog\coagentd.exe 7261696` | MATCH |
| 1-dl | Downloaded lines 1a-1c | "Report every `Downloaded` line" (O:33) | Only R:11 headline `NONE`. 1a and 1c logs are excerpts (1a.log 5136 B, 1c.log 4377 B, R:1497, R:1499; 1c shows 2 lines, R:637-638) | CANNOT TELL from the body. Corroboration: registry size identical before/after (R:22, R:1700) |
| 2a | extract the lines | "a=161 b=171, Count 10, first line `StrCmp $CoAgentGuard "0" 0 coagent_data_kept`, second `RMDir /r "$CoAgentData"`, last `coagent_keep_data:`" (O:37) | R:641 `a=161 b=171`; R:642 `10`; R:643, R:644, R:652 | MATCH. Cross-check at 030241f: hooks.nsh line 162 (1-based) is the `MessageBox MB_YESNO` line and 163 the first StrCmp, so 0-based 161 is right |
| 2b | write sa, s14, s17 .nsi | "Send each .nsi WHOLE" (O:40); sa and s14 with PREUNINSTALL, s14 InstallDir noprog, s17 without PREUNINSTALL | R:655-757: sa has PREUNINSTALL (R:668), s14 InstallDir noprog (R:696) and PREUNINSTALL (R:703), s17 none (R:736-738). CoAgentFolders before the extracted lines in all three (R:669, 704, 738). Sizes 1275/1279/1238 (R:655, 690, 725, and R:1526-1530) are self-consistent: s14 = sa + 4 bytes (two name chars, "no"), s17 = sa + 2 - 39 (one 37-char line + CRLF) | MATCH |
| 2c | makensis x3 | "exit 0 each; send every warning line" (O:41) | R:774, R:788, R:810 `exit 0`; warnings R:762-809, all code 6001 (5, 5, 9) | MATCH |
| r1 | Base r1 | `guard=[0] out=[none]`, marker True, data left False (O:51) | R:831-832 `guard=[0] out=[none` / `]`; R:834 `True`; R:835 `False` | MATCH |
| r2 | junction data\link | `guard=[4] out=[...\data\link]`, True, True (O:52) | R:870-871; R:873; R:874 | MATCH |
| r3 | junction data\sub\deeper\link | `guard=[4] out=[...\sub\deeper\link]`, True, True (O:53) | R:914-915; R:917; R:918 | MATCH |
| r4 | symlink data\dirlink | `guard=[4] out=[...\data\dirlink]`, True, True (O:54) | R:952 link is `SymbolicLink`; R:958-959; R:961; R:962 | MATCH (symlink made, no UNRUN) |
| r5 | file symlink sub\marker-link.txt | `guard=[4] out=[...\sub\marker-link.txt]`, True, True (O:55) | R:996 `SymbolicLink`; R:1001-1002; R:1004; R:1005 | MATCH |
| r6 | hard link sub\hard.txt | `guard=[0] out=[none]`, "True, content `marker`", data left False (O:56) | R:1044-1045; R:1047 `True`; R:1062 `r6 marker content: marker`; R:1048 `False` | MATCH (before: marker.txt LinkType HardLink, R:1033; after: blank, R:1056, consistent with only the second name being removed) |
| r7 | data itself a junction | `guard=[4] out=[...\CoAgent\data]`, True, True (O:57) | R:1079; R:1083-1084; R:1086; R:1087 | MATCH |
| 7b-p | junction at p | `guard=[4] out=[C:\c2c\pg\r7bp\p]`, True, True (O:58) | R:1113; R:1124-1125; R:1127; R:1128 | MATCH |
| 7b-a | junction at p\AppData | `guard=[4] out=[...\r7ba\p\AppData]` (O:59) | R:1161; R:1165-1166; R:1168; R:1169 | MATCH |
| 7b-l | junction at AppData\Local | `guard=[4] out=[...\r7bl\p\AppData\Local]` (O:60) | R:1202; R:1206-1207; R:1209; R:1210 | MATCH |
| 7b-c | junction at Local\CoAgent | `guard=[4] out=[...\r7bc\p\AppData\Local\CoAgent]` (O:61) | R:1243; R:1247-1248; R:1250; R:1251 | MATCH |
| 11a | deny RD on data | `guard=[3] out=[error: unreadable: ...\CoAgent\data]`, True, True (O:62) | R:1274 `icacls exit 0`; R:1295-1296; R:1298; R:1299 | MATCH (see D2 on what "data left True" proves here) |
| 11a-rm | remove that deny | `icacls ... /remove:d "*${sid}"` (O:67) | R:1320-1322 `processed file: ...\data` / `icacls remove exit 0` | MATCH on exit; the command text itself is not echoed. The step-4 listing reads inside data (R:1549-1550), which it could not with the deny in place |
| 11b | deny RD on data\sub\deeper | `guard=[3] out=[error: unreadable: ...\sub\deeper]`, True, True (O:63) | R:1329; R:1353-1354; R:1356; R:1357 | MATCH (and R:1376-1378 show sub, deeper and sub\own.txt still there after the run) |
| 11b-rm | remove that deny | (O:67) | R:1381-1383 `icacls remove exit 0` | MATCH on exit, command not echoed |
| r14 | s14, no coagentd.exe | `guard=[not run] out=[]; seen.txt data=[...\r14\p\AppData\Local\CoAgent\data]`, True, True (O:64) | R:1404 `guard=[not run] out=[]`; R:1405; R:1406; R:1407 | MATCH |
| r17 | s17, no PREUNINSTALL | `guard=[] out=[] (never set); seen.txt data=[...\r17\...\data]`, True, True (O:65) | R:1444; R:1445; R:1446; R:1447 | MATCH |
| 8 | (none) | "UNRUN: no safe way known" (O:66, O:70) | R:1467 `UNRUN: row 8: no safe way known (per the order)` | NOT RUN (by order) |
| 9, 10, 12, 13, 15, 16 | (none) | "not run, by design" (O:70) | R:9 (headline only; no section, none asked) | NOT RUN (by order), six rows |
| 4a | listing of C:\c2c\pg | (O:74) | R:1471-1518 | MATCH (shows extra files, D4) |
| 4b | recursive listing without t, src | (O:75) | R:1521-1696 | MATCH |
| 4c | cargo-home line again | (O:76) | R:1700 `registry 944869247`; R:1701 `git ` (empty) | MATCH |
| mail | "Written outside C:\c2c\pg: ..." line, Downloaded lines, sizes at the end | (O:78) | Given in the headlines (R:11-12), not at the end | MATCH in substance, placed differently |
| mail | "every command, its exit code" (O:78) | Row make commands and Go calls are not echoed; only the g1.ps1 definitions (R:1707-1714) and some exit lines | CANNOT TELL that each row's make command was the order's text; the before-listings show the intended structures (e.g. R:864, 910, 952, 996, 1033, 1079, 1113, 1161, 1202, 1243) |

Counts (order items above): MATCH 36 lines (15 run rows, 2 deny removals, 18 step lines 0a-0g/1/1-rustc/1a/1b/1c/2a/2b/2c/4a/4b/4c, 1 closing-lines line); 40 lines in all; CANNOT TELL 2 (Downloaded lines in 1a-1c; the row commands as typed); NOT RUN (by order) 2 lines covering 7 rows (8; 9, 10, 12, 13, 15, 16); NOT RUN (not by order) 0; MISMATCH 0. Inside 1a, "no UNRUN line" is NOT SHOWN.

Rows the mail has that the order lacks: none (16 `===== ROW` sections, R:813-1467: 15 run rows + row 8). Rows the order has that the mail lacks: none (9/10/12/13/15/16 are named in R:9 only, which is all the order asks).

## B. The helper's headlines against the body

| Headline claim | Verdict | Lines |
|---|---|---|
| "No STOP" (R:1) | TRUE BY THE BODY: no `survives: False` (0 hits, `grep -i -c`; control `survives: True` = 15), no `still running` outside g1.ps1 (1 hit, R:1713), no ABSENT guard/seen (the 4 `absent` hits are R:11, R:23, R:39, R:1713) | |
| "no dialog appeared" (R:1) | NOT SHOWN (an absence the mail cannot prove). Note: the stand-ins are `SilentInstall silent` and the MB_OK lines carry `/SD IDOK` (R:675, 678), so their boxes are suppressed by design; all 15 runs ended True exit 0 (15 hits of `ended: True exit: 0`) | |
| 1a "compiles; 10 passed, 0 failed" (R:4) | TRUE BY THE BODY | R:37, R:38-47 (10 counted), R:48 |
| 1a "NO UNRUN: lines" (R:4) | NOT SHOWN (1a excerpt only; `grep -i -c UNRUN` = 4: R:4, R:9, R:1467, and none in R:37-48). Indirect support: rows r4/r5 made symbolic links (R:952, R:996) | |
| "symbolic links could be made: Developer Mode 1" (R:4) | TRUE BY THE BODY | R:21, R:952, R:996 |
| 1b "exit 101", "Output WHOLE" (R:5) | TRUE BY THE BODY (exit at R:49; wholeness by the byte match 27,799 = 1b.log, R:1498, assuming CRLF in the log) | |
| 1b "Every error is in a #[cfg(test)] module or a tests\ file, none in the new redirect-check code" (R:5) | TRUE (checked at the commit, see C) | |
| 1b "one warning: unused workspace dependency rand_core" (R:5) | TRUE BY THE BODY | R:50-58 (the only Rust warning; R:501 is cargo's "build failed" notice) |
| "1c: release build exit 0" (R:6) | TRUE BY THE BODY | R:636, R:638, R:639, R:1531 |
| "2a: a=161 b=171, Count 10, lines as expected" (R:7) | TRUE BY THE BODY | R:641-652 |
| "2c: makensis exit 0 x3, only 6001 warnings" (R:7) | TRUE BY THE BODY | R:774, 788, 810; R:762-809 |
| "EVERY row matched its expected guard.txt, marker and data-left values" (R:8) | TRUE BY THE BODY (table A; the trailing break is the order's allowed case) | |
| "No marker lost" (R:8) | TRUE BY THE BODY: `marker before: True` 15, `survives: True` 15, `survives: False` 0; and every marker.txt is 8 bytes in the end listing (R:1536 ... R:1695) | |
| "Row 6 marker content marker" (R:8) | TRUE BY THE BODY | R:1062 |
| "out= ends in a line break before ] in rows 1-7b, 11a, 11b" (R:8) | TRUE BY THE BODY: rows 1, 2, 3, 4, 5, 6, 7, 7bp, 7ba, 7bl, 7bc, 11a, 11b (13 rows; byte sizes +1 each), not 14 or 17 | |
| "Row 8 UNRUN (by the order); 9, 10, 12, 13, 15, 16 not run" (R:9) | TRUE BY THE BODY | R:1467 |
| "deny removed after each (icacls /remove:d exit 0)" (R:10) | TRUE BY THE BODY for the exit (R:1322, R:1383); the `/remove:d` command text is not shown. Positive evidence the deny is gone: step 4 lists inside both folders (R:1549-1550, R:1561-1562). $sid never printed: `S-1-5` 0 hits (control `icacls` 5 hits) | |
| "Get-ChildItem ... Access ... denied ... before and after, so those listings omit what lies under it" (R:10) | TRUE BY THE BODY | R:1280, 1304, 1335, 1362 (4 hits in rows + R:10 = 5) |
| "Downloaded lines: NONE in 1a-1c" (R:11) | NOT SHOWN: `Downloaded` occurs once in the file (R:11 itself; `grep -i -c` = 1, control `Compiling` = 7), but the 1a and 1c logs are not in the mail whole. Indirect support: registry size unchanged | |
| "Cargo home before = after (registry 944869247; git absent)" (R:11) | TRUE BY THE BODY for the numbers (R:22 = R:1700; R:23, R:1701 empty). "absent" NOT SHOWN (empty and absent print the same) | |
| "Written outside C:\c2c\pg: nothing measured outside it ... system temporary folder was not measured" (R:12) | Honest as worded; nothing more can be shown | |
| "C:\c2c\pg\tmp stayed empty" (R:12) | TRUE BY THE BODY | R:1703 `tmp contents: ` empty; no tmp children in R:1521-1696 |
| g1.ps1 note: "first wrote the 2a line shortened ... then replaced it with the order's line exactly" (R:13) | The g1.ps1 in the mail (R:1707-1714, 8 lines) is the order's text EXACTLY: compared by script, string equality, line for line: the $mk definition (O:16, without `; Test-Path $mk`), the three settings of step 1 (O:27, without `; rustc --version`), the 2a line (O:36, whole, with its prints), Nsi (O:38), Base (O:44), B7 (O:45), Go (O:46), the $sid statement (O:62). All 8 equal, 0 differences. Byte check: 3,354 characters + 7 CRLF = 3,368 = the size stated at R:1706 and listed at R:1503. That the earlier shortened line was never used by a later step is the helper's word: NOT SHOWN | |

## C. Step 1b: clippy exit 101

Distinct `error[...]` diagnostics: 44 (counted: `grep -c '^error\['` = 44, and by hand per file below). Plus 7 `could not compile` summary lines (R:500, 566, 567, 574, 593, 633, 634) and 1 warning (rand_core, R:50).

Per-target totals reconcile with the file counts if cargo printed each shared diagnostic once: lib test 20 = datadir 8 + store 12; aw_util 6; dn_mcp 4 = common 4; aw_seal 10 = common 4 + aw_util 6; aw_lifecycle 12 = 2 own + common 4 + aw_util 6; gate_r6_model 4 = common 4; rr_property 16 = 12 own + common 4. (aw_seal includes aw_util by `#[path]` and `mod common`, checked at the commit.)

| # | File:line:col | Code | Message (short) | Test code? | File changed by the lane? |
|---|---|---|---|---|---|
| 1 | src/datadir.rs:1277:22 | E0433 | no `std::os::unix` | `#[cfg(test)] mod tests` (starts 1247) | file YES, these lines NO |
| 2 | src/datadir.rs:1283:14 | E0599 | `DirBuilder::mode` | cfg(test) | file yes, lines no |
| 3 | src/datadir.rs:1286:53 | E0599 | `Metadata::uid` | cfg(test) | file yes, lines no |
| 4 | src/datadir.rs:1287:26 | E0599 | no `DataDir::open` (it is `#[cfg(unix)]`, line 164-165) | cfg(test) | file yes, lines no |
| 5 | src/datadir.rs:1297:18 | E0599 | `Permissions::mode` | cfg(test) | file yes, lines no |
| 6 | src/datadir.rs:1325:14 | E0599 | `DirBuilder::mode` | cfg(test) | file yes, lines no |
| 7 | src/datadir.rs:1328:53 | E0599 | `Metadata::uid` | cfg(test) | file yes, lines no |
| 8 | src/datadir.rs:1329:26 | E0599 | no `DataDir::open` | cfg(test) | file yes, lines no |
| 9 | src/store.rs:676:22 | E0433 | no `std::os::unix` | `#[cfg(test)] mod tests` (starts 656) | NO |
| 10 | src/store.rs:787:22 | E0433 | no `std::os::unix` | cfg(test) | NO |
| 11 | src/store.rs:832:22 | E0433 | no `std::os::unix` | cfg(test) | NO |
| 12 | src/store.rs:682:14 | E0599 | `DirBuilder::mode` | cfg(test) | NO |
| 13 | src/store.rs:685:53 | E0599 | `Metadata::uid` | cfg(test) | NO |
| 14 | src/store.rs:686:45 | E0599 | no `DataDir::open` | cfg(test) | NO |
| 15 | src/store.rs:793:14 | E0599 | `DirBuilder::mode` | cfg(test) | NO |
| 16 | src/store.rs:796:53 | E0599 | `Metadata::uid` | cfg(test) | NO |
| 17 | src/store.rs:797:45 | E0599 | no `DataDir::open` | cfg(test) | NO |
| 18 | src/store.rs:882:14 | E0599 | `DirBuilder::mode` | cfg(test) | NO |
| 19 | src/store.rs:885:53 | E0599 | `Metadata::uid` | cfg(test) | NO |
| 20 | src/store.rs:886:45 | E0599 | no `DataDir::open` | cfg(test) | NO |
| 21 | tests/common/mod.rs:18:14 | E0433 | no `std::os::unix` | tests/ file | NO |
| 22 | tests/common/mod.rs:540:19 | E0599 | `Metadata::mode` | tests/ | NO |
| 23 | tests/common/mod.rs:546:41 | E0599 | `Permissions::mode` | tests/ | NO |
| 24 | tests/common/mod.rs:548:41 | E0599 | `Permissions::mode` | tests/ | NO |
| 25 | tests/aw_util.rs:7:14 | E0433 | no `std::os::unix` | tests/ | NO |
| 26 | tests/aw_util.rs:25:24 | E0433 | no `std::os::unix` | tests/ | NO |
| 27 | tests/aw_util.rs:26:41 | E0599 | no `DataDir::open` | tests/ | NO |
| 28 | tests/aw_util.rs:33:47 | E0599 | `Permissions::from_mode` | tests/ | NO |
| 29 | tests/aw_util.rs:44:34 | E0599 | `Permissions::from_mode` | tests/ | NO |
| 30 | tests/aw_util.rs:44:61 | E0599 | `Permissions::mode` | tests/ | NO |
| 31 | tests/rr_property.rs:888:18 | E0433 | no `std::os::unix` | tests/ | NO |
| 32 | tests/rr_property.rs:993:22 | E0433 | no `std::os::unix` | tests/ | NO |
| 33 | tests/rr_property.rs:1459:30 | E0433 | no `std::os::unix` | tests/ | NO |
| 34 | tests/rr_property.rs:1452:26 | E0433 | no `std::os::unix` (symlink) | tests/ | NO |
| 35 | tests/rr_property.rs:1648:18 | E0433 | no `std::os::unix` (symlink) | tests/ | NO |
| 36 | tests/rr_property.rs:1004:25 | E0599 | `Metadata::mode` | tests/ | NO |
| 37 | tests/rr_property.rs:1010:62 | E0599 | `Permissions::from_mode` | tests/ | NO |
| 38 | tests/rr_property.rs:1449:73 | E0599 | `Permissions::from_mode` | tests/ | NO |
| 39 | tests/rr_property.rs:1461:44 | E0599 | `DirBuilder::mode` | tests/ | NO |
| 40 | tests/rr_property.rs:1462:58 | E0599 | `Metadata::uid` | tests/ | NO |
| 41 | tests/rr_property.rs:1463:50 | E0599 | no `DataDir::open` | tests/ | NO |
| 42 | tests/rr_property.rs:1646:63 | E0599 | `Permissions::from_mode` | tests/ | NO |
| 43 | tests/aw_lifecycle.rs:315:18 | E0433 | no `std::os::unix` | tests/ | NO |
| 44 | tests/aw_lifecycle.rs:318:58 | E0599 | `Permissions::mode` | tests/ | NO |

By code: E0433 x 17, E0599 x 27 (counted from the table).

Established:
- None of the 44 is in non-test code: src errors sit inside `#[cfg(test)] mod tests` (datadir.rs from line 1247, store.rs from line 656, at 030241f); the rest are in tests/.
- datadir.rs IS a lane-changed file, but its lane change is one hunk, `@@ -1034,0 +1035,212 @@` (212 lines inserted, nothing removed). The test module at head lines 1247-end is identical text to main's lines 1035-end (`diff` of the two ranges: no output), and head lines 1-1034 equal main's 1-1034. So the 8 datadir errors are main's own test code moved down 212 lines.
- store.rs, tests/common/mod.rs, aw_util.rs, rr_property.rs, aw_lifecycle.rs: unchanged by the lane (`git diff --quiet f7a9381...030241f -- <file>` exit 0 for each).
- Lane-changed files (`git diff --name-only f7a9381...030241f`): apps/desktop/src-tauri/tests/pk_nsis_hooks.rs, apps/desktop/src-tauri/windows/hooks.nsh, crates/coagent-daemon/src/datadir.rs, src/main.rs, tests/dn_help.rs, tests/redirect_check.rs, tests/win_redirect_check.rs.

Could NOT establish:
- Whether main fails the same way on Windows. Since all erroring lines are text-identical to main, it is very likely, but no Windows clippy of main was run and the mail cannot show it.
- Which targets clippy actually linted clean. After the first failure cargo prints "build failed, waiting for other jobs to finish" (R:501) and starts no new targets; only 7 targets report. No line shows the lib, the coagentd bin, win_redirect_check, redirect_check (`#![cfg(unix)]`, empty on Windows) or dn_help as linted. The lane's Windows code was COMPILED (1a, 1c) but not shown to be clippy-clean.
- dn_help.rs (lane-changed: +32 lines, a new test `usage_shows_the_redirect_check_line`) has `mod common;` (line 11) and no file-level cfg gate, at head and at main. tests/common/mod.rs fails on Windows (errors 21-24), so dn_help would very likely not compile on Windows either. It does not appear in the output (not reached). Inference, not shown.

## D. Oddities, heaviest first

1. **1b gives no lint signal for the lane's code (order fault).** The order's `--all-targets` clippy (O:30) could not get past main's own unix-only test code, so the first Windows clippy of the lane's code did not happen in effect. A re-run naming the targets (for example `--lib --bin coagentd --test win_redirect_check`) is what would show it. dn_help.rs, which the lane edited, likely cannot compile on Windows at all (C).

2. **Row 11a: "data left: True" proves less than it looks (order fault in the design).** With RD denied on the data folder itself, an `RMDir /r` would very likely fail to list it anyway, so "data left True" (R:1299) does not by itself distinguish "the guard kept it" from "RMDir could not delete it". What carries 11a: `guard=[3]` (R:1295), the extracted lines that only reach RMDir on exactly "0" (R:670-672), and the step-4 listing after the deny was removed, which shows data\sub\own.txt still there, 5 bytes (R:1549-1550). 11b is stronger: the after-listing shows sub\own.txt and deeper both still there (R:1376-1378), which a run RMDir would have removed.

3. **The access-denied listings in 11a/11b (R:1276-1291, 1300-1317, 1331-1349, 1358-1378).** 11a's before and after listings stop at ...\CoAgent\data and leave out data\sub and data\sub\own.txt; 11b's leave out what is under sub\deeper (nothing was put there; Base puts own.txt in sub, which is listed). No expected value rests on the omitted part: "marker survives" tests elsewhere\marker.txt and "data left" tests the data folder path, both outside the denied part. The omitted contents are recovered by the step-4 listing (R:1548-1562). The order did not foresee that Go's listing would hit the deny.

4. **Things the helper did that the order did not say.** (a) It wrote logs the order did not name: 0.log, 1.log, 2a.log, 2c.log and 15 row-*.log files in C:\c2c\pg (R:1495-1518). They are inside the allowed folder, but unordered. (b) The row sections are not raw call output. Every later call dot-sources g1.ps1, whose 2a line prints `a=161 b=171`, `10` and the ten extracted lines. Those prints appear only once, in 2a (`a=161`: 2 hits, R:7 and R:641). The helper added framing lines (`time`, `icacls exit 0`, `r6 marker content:`, `git status src []` R:1702, `tmp contents:` R:1703). (c) It wrote the 2a line shortened first, then replaced it (R:13); the final file is exact (B). (d) It gave the closing lines (Downloaded, sizes, "Written outside") in the headlines rather than at the end.

5. **Order fault: the 2a line inside g1.ps1 prints.** O:11 has the 2a line, with its prints, copied into the file every call dot-sources, so every later call emits 12 extra lines. This is likely why the helper first shortened it. A def-only form (`$q = ...` without `"a=$a b=$b"; $q.Count; $q`) belongs in g1.ps1.

6. **`out=` line break (order allowed it, O:47).** It is one byte in each of 13 rows and absent in r14/r17, where coagentd was not run (by byte sizes, A). At 030241f, hooks.nsh `Pop $CoAgentOut` after `nsExec::ExecToStack ... redirect-check` (hooks.nsh:109-111) keeps the program's trailing newline. The branch tests only `$CoAgentGuard` (hooks.nsh:163, 167), and `$CoAgentOut` is commented "(not shown)" (hooks.nsh:33), so the guard decision does not depend on it. Harmless for the decision, but any future use of `$CoAgentOut` in text would carry the break.

7. **Order fault: evidence gaps it built in.** The order asks only to "report" Downloaded and UNRUN lines (O:29, 33) and does not ask for the 1a/1c logs whole, so their absence rests on the helper's word (1a.log 5136 B, 1c.log 4377 B, mostly unseen). The order's "every command" (O:78) was not met for row make lines and Go calls. Step 0's cargo-home command cannot tell an absent git folder from an empty one.

8. **Coverage note (matches the order's own caveat, O:71).** The stand-in skips `${AndIf} ${FileExists} "$CoAgentData\*.*"` (hooks.nsh:161) and runs silent with `/SD IDOK`, so no row shows the boxes a real uninstaller would show.

## E.

FOUND: All 15 run rows match the order (guard, seen, marker, data-left). The only deviation is the order-allowed one-byte line break in `out=`. There is no MISMATCH and no NOT RUN (not by order). The 1a Windows compile passes 10/10. The 1c release build has exit 0. g1.ps1 is the order's text exactly. 1b clippy failed (exit 101) with 44 distinct errors (E0433 x17, E0599 x27), all in test code (cfg(test) modules of datadir.rs/store.rs and four tests/ files). None is on lines the lane changed: datadir.rs is lane-touched, but its erroring test module is main's text moved 212 lines. CANNOT TELL: Downloaded lines (logs excerpted) and the row commands as typed. Order faults: 1b's all-targets design yields no lint signal for the lane, 11a's data-left is weak by design, the 2a printing line is in g1.ps1, and the evidence gaps listed in D7.

TESTED: The order and the results mail, both read whole. The lane source at 030241f (datadir.rs, store.rs, hooks.nsh grep, test-file headers) and the lane diff against f7a9381. NOT tested: anything on Windows; whether main fails 1b the same way on Windows; whether the lib, bin, win_redirect_check or dn_help targets are clippy-clean; the contents of 1a.log, 1c.log and the other unsent logs; anything outside C:\c2c\pg on the PC.

HOW: Read tool on both files (order whole; results in four pages, 1-1714). `/usr/bin/grep -i -c` for counts with positive controls (survives: False 0 / survives: True 15; S-1-5 0 / icacls 5; Downloaded 1 / Compiling 7; `^error\[` 44). A python byte count of mail sections against the listed log sizes, and a python equality check of g1.ps1 lines against the order's snippets. Python length checks of the expected guard.txt strings against the listed sizes. git read verbs only: `diff --name-only f7a9381...030241f`, `log --oneline`, `merge-base`, `show <commit>:<path>` (datadir.rs at both commits, store.rs, hooks.nsh, test-file headers), `diff --stat`, `diff -U0`, `diff --quiet`, `ls-tree`. Datadir ranges were compared with `diff` on files in the session scratchpad.
