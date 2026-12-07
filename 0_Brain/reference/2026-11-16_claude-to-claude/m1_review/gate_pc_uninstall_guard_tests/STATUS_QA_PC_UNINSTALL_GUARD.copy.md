# STATUS — QA-PC-UNINSTALL-GUARD (independent check of lane PC-UNINSTALL-GUARD)
Seat: Opus, new, no memory. Brief: /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_QA-PC-UNINSTALL-GUARD_check_brief.md (read whole 14:19 AEDT).
Head H = 030241f250db68050fb4b07cf606ac8e1ae12357. Q = /private/tmp/qg-c8c078 (22 bytes).
Verdict: /Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PC_UNINSTALL_GUARD_verdict.md (line 1 IN PROGRESS). Evidence: /Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_pc_uninstall_guard_tests/

14:19:18 started.

## 0. Facts (14:20) — all match; no STOP Q1
- `ls-remote origin pc-uninstall-guard main`: branch = 030241f250db68050fb4b07cf606ac8e1ae12357 (= H); main = f7a9381fe2dd04451c3d476aaf9653a6baabd085 (= BASE, not moved).
- `merge-base --is-ancestor BASE H` exit 0; `log --merges BASE..H` empty.
- log BASE..H:
  - `030241f250db68050fb4b07cf606ac8e1ae12357 c0836fa 2026-12-07 14:03:21 +1100 PC-UNINSTALL-GUARD code: coagentd redirect-check; the PC uninstaller removes the data folder only on its exact 0`
  - `c0836fa4525a5dd330a65552fccd75e27ee340b0 f7a9381 2026-12-07 13:29:19 +1100 PC-UNINSTALL-GUARD tests: redirect-check rows (Mac, PC), the help line, pins G1-G4 and red controls 12-21`
- numstat BASE H: pk 188/4; hk 52/8; dd 212/0; mn 53/0; dh 32/0; rc 466/0; wr 277/0 (seven paths).
- Lane STATUS last two non-empty lines: `030241f250db68050fb4b07cf606ac8e1ae12357` / `READY FOR QA PC-UNINSTALL-GUARD`.
- Evidence: gate_pc_uninstall_guard_tests/00_facts.txt

## BLIND LIST PCUG
Started: Mon  7 Dec 2026 14:19:52 AEDT
(grep locators at H: hk 16 lines, dd 5, mn 3, pk 3 — as the drafter; saved in evidence 01_blind_locators.txt)
Read (all at H by `git show`): hk 28-50, 54-86, 104-113, 158-174, 176-185, 187-190, 192-204 (CoAgentOwnerRun 127-147 NOT read); dd 811-819 and 1035-1246; mn 77-101 (fn main) and 305-347 (fn redirect_check); pk 23-391 (first `use` through `fn check`).
**Over-read, said plainly:** my awk window for dd showed lines 805-810 (doc comment above the const) and 820-840 (`win_check_dir`, `win_check_file`) — outside the allowed range. I did not use them for any prediction below.

### A. The guard value table (paths read in hk at H)
Common route: POSTUNINSTALL hk:193 (`$UpdateMode <> 1`) → hk:194 CoAgentFolders → hk:195 home not "" → hk:196-199 add-on removals → hk:200 DataQuestion → hk:159 OwnerRun → hk:160-161 (owner = 1 AND `$CoAgentData\*.*` exists) → hk:162 question box. Yes/IDYES → hk:172 (kept, no further box). No → hk:163 `StrCmp $CoAgentGuard "0"`: equal → hk:164 `RMDir /r`; else hk:167 `"4"` → hk:168 KL box; else hk:171 KE box.

| guard value | owner's No | owner's Yes | silent | passive | update | coagentd.exe absent |
|---|---|---|---|---|---|---|
| "0" | **hk:164 removal** | hk:162→172 kept, no box | OwnerRun gives 0 (Silent) → no question, kept, no box (even if asked, /SD IDYES) | OwnerRun 0 (PassiveMode) → no question, kept | cannot be "0": hk:108 skips the check; and hk:193 skips POST entirely → nothing, kept | cannot be "0": hk:106 false → "not run" |
| "4" | hk:167→168 KL box, kept | 172 kept | no question, kept | no question, kept | n/a (POST skipped) | n/a |
| "3" (fault/time bound) | hk:167 fails → 171 KE box | kept | kept | kept | n/a | n/a |
| "2" (usage) | 171 KE | kept | kept | kept | n/a | n/a |
| "1" (thread/runtime) | 171 KE | kept | kept | kept | n/a | n/a |
| crash code (e.g. a negative NTSTATUS or 101 panic) | 171 KE | kept | kept | kept | n/a | n/a |
| nsExec "error" | 171 KE | kept | kept | kept | n/a | n/a |
| nsExec "timeout" (no /TIMEOUT given, so I predict it never occurs) | 171 KE | kept | kept | kept | n/a | n/a |
| "not run" | 171 KE | kept | kept | kept | set at hk:105; POST skipped at hk:193 | set at hk:105 (StopDaemon skipped too, so `$CoAgentData` is "" in PRE); POST recomputes the data folder; on No → 171 KE |
| never set ("") | 171 KE (only if PREUNINSTALL never ran) | kept | kept | kept | n/a | n/a |
Prediction: no path reaches hk:164 unless the guard is exactly "0" AND the owner pressed No AND OwnerRun said 1. Residuals I note: (r1) the check is in PREUNINSTALL, the removal in POSTUNINSTALL after a box the owner may leave open indefinitely — a link made in between is not seen (stated in dd:1171-1173); (r2) whether NSIS `StrCmp`'s "0" jump semantics, nsExec's stack order (exit code first) and the template's hook order are as read: PC only.

### B. Worlds (HOME = `Q/w<n>/p`, data = `p/AppData/Local/CoAgent/data` unless said; all under /private/tmp/qg-c8c078; hook removes only on exit 0)
| # | tree | HOME / --data-dir | predicted exit, stdout | hook removes? |
|---|---|---|---|---|
| B1 | clean: data with files + nested folders, a FIFO, no links | p / data | 0, `none` | yes |
| B2 | p itself is a symlink → p_real (full tree inside) | p (the link) / p/AppData/.../data | 4, `…/w2/p` | no (KL) |
| B3 | p/AppData is a symlink → elsewhere (holds Local/CoAgent/data) | p / data | 4, `…/p/AppData` | no |
| B4 | data itself a symlink → a real folder elsewhere | p / data | 4, `…/data` | no |
| B5 | data/x → symlink to a folder outside | p / data | 4, `…/data/x` | no |
| B6 | data/a/b/lnk → symlink two levels under | p / data | 4, `…/data/a/b/lnk` | no |
| B7 | data/dang → dangling symlink | p / data | 4, `…/data/dang` | no |
| B8 | data/f → symlink to a file outside | p / data | 4, `…/data/f` | no |
| B9 | top unreadable: data mode 000 | p / data | 3, `error: unreadable: …/data` | no (KE) |
| B9b | chain unreadable: p/AppData mode 000 | p / data | 3, `error: unreadable: …/p/AppData/Local` | no |
| B10 | deeper: data/a mode 000, data/c/lnk symlink (after a) | p / data | 4, `…/data/c/lnk` (link found after the unreadable one) | no |
| B10b | deeper unreadable alone: data/a mode 000, data/b clean | p / data | 3, `error: unreadable: …/data/a` | no |
| B11 | data/r mode 0444 (list, not enter) holding r/lnk symlink | p / data | 3, `error: unreadable: …/data/r/lnk` | no |
| B12a | B4's tree, `--data-dir …/data/` (trailing /) | | 4, `…/data` (no slash) | no |
| B12b | B1's tree, `…/AppData/./Local/CoAgent/data` | | 0, `none` (`.` normalised away by components) | yes |
| B12c | B1's tree, `…/CoAgent/x/../data` | | 3, `error: the data folder is not a full path without ".."` | no |
| B12d | B5's tree, `…/p//AppData/Local/CoAgent/data` | | 4, `…/data/x` | no |
| B12e | B1's tree, relative `p/AppData/Local/CoAgent/data` | | 3, same ".." / full-path message | no |
| B12f | B5's tree, `…/w<n>/P/AppData/…` (other case of the HOME part) | | 3, `error: the data folder is not inside the user profile folder (HOME)` | no |
| B12g | B1's tree, `…/p/appdata/local/coagent/data` (other case below HOME; case-insensitive APFS) | | 0, `none` | yes |
| B13 | data = profile: `--data-dir p` | | 3, not-inside message | no |
| B14 | data outside: `--data-dir Q/w14/other` (exists) | | 3, not-inside message | no |
| B15 | data absent (CoAgent exists, no data) | | 3, `error: absent: …/data` | no |
| B16 | HOME unset (env -i, no HOME) / HOME=`/` | | 3, `error: HOME is not set` / `error: HOME is the root folder` | no |
| B17 | data is a regular file | | 3, `error: not a folder: …/data` | no |
| B18 | hard link data/h to a file outside | | 0, `none` (stated limit dd:1171) | yes (removes only that name) |
| B19 | time bound: a walk longer than 20 s | | 3, `error: time bound` | no — NOT BUILT on disk (needs ~10^6+ entries or a hung mount; reasoned only) |

### C. Mutants (one edit each; hk/dd/mn line numbers at H)
| id | where | exact edit | product break | predicted catcher |
|---|---|---|---|---|
| K1 | hk:109 (check's nsExec) | `--data-dir "$CoAgentData"` → `--data-dir "$TEMP"` | checks %TEMP% (inside profile, link-free) → "0" → No removes the real data folder through a link | pk:364 `G1: CoAgentGuardCheck is [...]` |
| K2 | hk:108 (line before) | `${AndIf} $UpdateMode <> 1` → `${AndIf} $UpdateMode == 1` | check never runs in a real uninstall → never removes (loss of function) | pk:364 G1 |
| K3 | hk:110 (line after) | `Pop $CoAgentGuard` → `StrCpy $CoAgentGuard 0` | guard always 0 → removal through any link | pk:364 G1 (G1 is tested before G4) |
| K4 | hk:163 (next to removal) | → `StrCmp $CoAgentGuard "4" coagent_data_kept 0` | removal on every non-4 value (3, error, not run) | pk:374 `G3: the data question is not exactly …` |
| K5 | insert after hk:199 (POSTUNINSTALL, before the question) | `strcpy $CoAgentData $CoAgentHome` | removal target becomes the whole CoAgent folder (plugin etc. never checked) | **survives** (pk:280-291 counts `StrCpy $CoAgentData ` case-sensitively; G1-G4 don't see it) |
| K6 | insert after hk:84 (CoAgentStopDaemon) | `StrCpy  $CoAgentData "$CoAgentHome\plugin"` (two spaces) | the check examines the plugin folder (link-free → 0); POST recomputes data → removal through a link | **survives** (two spaces evade the count) |
| K7 | insert before hk:163 | `; reviewed \` | NSIS continues a comment ending in `\` onto the next line (manual §4.1, PC-unverified) → the StrCmp "0" vanishes → No removes unconditionally | **survives** (pk `code()` drops `;` lines) |
| D1 | dd:1230 (the walk) | `fs::symlink_metadata(&p)` → `fs::metadata(&p)` | walk follows links: a folder link is entered, a file link ignored → 0 | a test of the daemon: a link (folder or file) under data expecting 4 |
| D2 | dd:1194 (the chain) | `fs::symlink_metadata(p)` → `fs::metadata(p)` | data (or AppData) a link to a folder → passes → 0 | a test: data itself a link (B4) |
| D3 | dd:1239 (the walk) | `folders.extend(below.into_iter().rev());` → `folders.extend(below.into_iter().rev().take(0));` | no descent → a link 2+ levels down → 0 | a test: link two levels under (B6) |
| D4 | dd:1154 (the chain) | `Ok((pc.len()..=dc.len())` → `Ok((dc.len()..=dc.len())` | links above data (HOME, AppData…) unseen → 0 | a test: link at an intermediate level (B3) |
| D5 | dd:1083 (link test) | `md.file_type().is_symlink()` → `false` | links under data ignored → 0 (a chain link → 3) | a test: any link under data expecting 4 |
| A0 | mn:328 (None arm) | `0` → `3` | never removes | a test asserting exit 0 on a clean tree |
| A4 | mn:332 (Some arm) | `4` → `0` | link → 0 → removal | any link test asserting exit 4 |
| A3 | mn:336 (Err arm) | `3` → `0` | absent/unreadable/rule → 0 | a test asserting 3 (absent, unreadable, outside) |
| AT | mn:340 (Timeout arm) | `3` → `0` | a hung walk → 0 → removal of an unchecked tree | **survives** (no test can wait the 20 s const) |
| AD | mn:344 (Disconnected arm) | `1` → `0` | a panicking check → 0 | **survives** (no test panics the thread) |
Run plan (cap 12): K1, K3, K4, K5, K6, K7, A4, D5, D1, D3, D4, AT. Not run (reasoned only): K2, D2, A0, A3, AD.

### D. Pin grid (k1 = line added inside what it pins; k2 = added next to it, outside; k3 = a value the pinned line reads changed elsewhere; k4 = a form the text match does not see)
New mutants (D only, unrun unless AFTER-BLIND picks them): N-a insert after hk:189 `StrCpy $CoAgentGuard "0"`; N-c insert after hk:194 `!insertmacro CoAgentGuardCheck`; N-d same with two spaces `!insertmacro  CoAgentGuardCheck`; N-e insert before hk:200 `StrCpy $CoAgentGuard "0"`; N-b insert before hk:109 `; x \`; N-i insert before hk:200 `nsExec::Exec 'cmd /c rd /s /q "$CoAgentData"'`; N-j insert after hk:108 `; nsExec:: note`; N-k insert after hk:84 `StrCpy $INSTDIR "$PLUGINSDIR"`; N-l insert before hk:200 `Exec '"$SYSDIR\cmd.exe" /c rd /s /q "$CoAgentData"'`; N-m insert before hk:201 `RMDir /r "$CoAgentHome"`; N-n insert before hk:201 `RMDir "$CoAgentData"`; N-o insert before hk:201 `${IfThen} 1 = 1 ${|} RMDir /r "$CoAgentHome" ${|}`.
| row | k1 | k2 | k3 | k4 |
|---|---|---|---|---|
| G1 | K3 → G1 | N-a → caught by G2 first (not G1) | K6 → survives | N-b → survives (harmless: guard stays "not run") |
| G2 | N-a → G2 | N-c → G2 (count 2) | K6 → survives | N-d → survives (harmless: exe gone in POST → "not run") |
| G3 | K4 → G3 | N-e → caught by G4 (not G3) | K5 → survives | K7 → survives (dangerous) |
| G4 | N-e → G4 | N-a → G2 first | K6 → survives | K7 → survives (the line is still in the text; NSIS would not run it) |
| nsExec:: count | N-i → `nsExec:: appears 4 times, not 3` | N-j → same message (comments counted) | N-k → survives (guard "not run": harmless for data, but $INSTDIR moved) | N-l → survives (`Exec` is not `nsExec::`, not in NEVER) |
| recursive rule | N-m → `recursive removals are [...]` | N-n → survives (harmless, non-recursive) | K5 → survives | N-o → survives (first token `${IfThen}`) |

Blind list closed: Mon  7 Dec 2026 14:35:05 AEDT
AFTER-BLIND first opened: Mon  7 Dec 2026 14:35:05 AEDT
Note: worlds built in Q before closing (B1-B15 as w1-w22; B12g, B16, B17, B18 not built yet; B19 not buildable). T1 and T2 at H started in background before close; their logs unread until now.

## Orders read (14:35-14:40)
AFTER-BLIND whole; lane brief (113 lines), ADDENDUM-1 (29 lines), second-reader findings (39 lines); `rc`, `dh` (diff), `wr`; `pk` 1-22 and 392-563; `hk` 1-27, 87-103, 114-157; lane STATUS whole (90 lines); both commit bodies.
**Order of acts, said plainly:** T1 (14:27:01) and T2 (14:28:22) at H were STARTED before I opened the orders (logs unread until 14:35). They are suite runs, not shaped by any prediction; the comparison below still comes before every world and mutant run.
S done 14:28 (READ): seven paths; grep exit 1 (nothing); control prints lib.rs (exit 0); `diff --stat … -- lib.rs` empty. Evidence S_scope.txt.

### My lists against the lane's case table, tests and controls (before any world/mutant run)
- **A vs case table rows 12-17:** agree. Row 12 (absent → no question) = hk:161; row 13 = OwnerRun hk:135-137 (silent/passive/update → owner 0), as my A predicted without reading it; row 14 = hk:105-106 "not run" → KE; rows 15-17 → KE (hk:171). Disagreement: none.
- **B vs `rc`:** rc covers B1 (row1 rc:182), B5/B6 (rc:196), B7/B8 (rc:214), B4 (rc:256), B2/B3 (rc:267, levels "" and AppData, also Local, CoAgent), B9 and B10b (rc:321, data and data/sub/deeper, mode 000), B12c/B12e/B13/B14 (rc:362), B15 (rc:349), B16 unset + relative (rc:376-377), B18 (rc:240), time bound only through the LIBRARY with deadline = now (rc:448). **Not covered by any test:** B10 (unreadable folder then a link → 4; = AFTER-BLIND W-4), B11 (listable, not enterable, holding a link → 3; = D-1's world, dd:1234-1236), B12a/b/d/f/g (spellings), B17 (not a folder), mn's Timeout and Disconnected arms (mn:338-345).
- **C vs `rc`/`dh`/`pk` controls:** my predicted catchers for D1, D3, D4, D5, A4 match rc rows (row2/3, row3, row7b, row2, every says_link). K1 ~ red control 13 (G1). K4 ~ control 17 (G3). K3 ~ G1. My survivors K5, K6, K7, AT, AD are covered by no control. `pk:13-16` states the `$${X}` limit for `$CoAgentOwner` only (AFTER-BLIND D-7).
- **D vs controls 12-21:** control 12 = my nsExec k1; 13/20 = G1 k1; 14/15 = G2 k1; 16/17/18/21 = G3 k1; 19 = G4 k1. No control for any k3 or k4 cell, none for the recursive rule's k4.
- **Lane STATUS disagreements:** `:72` RMDir lines at head given as 163/197/198/200; at H they are 164/198/199/201 (my `grep -n RMDir`). `:71` R15 lines "now :195-198"; at H 196-199. `:22`/`:33` clock times not usable (Friday). `:38-43` daemon suite and clippy ran before the last comment edits (not at H): my T1/T3 are the proof.

### Run budget (decided now, before runs)
- Worlds (cap 25): my B rows built as w1-w22, plus AFTER-BLIND W-1, W-2, W-3 = 25. W-4 = my B10 (w11); D-1's world = my B11 (w13, mode 0444). Not built: B12g, B16 (rc:376 covers), B17, B18 (rc:240 covers), B19 (needs 20 s of walk).
- Blind mutants (cap 12): K1, K3, K4, K5, K6, K7, A4, D5, D1, D3, D4, AT. AFTER-BLIND D-2 = my AT (same arm, same edit class).
- AFTER-BLIND mutants (cap 8): D-1, D-3 (= my AD), D-4, D-6, D-7, D-8, D-9, D-10. D-5 reasoned only (cfg(windows): the Mac compiles none of it; rc:406-426 reads the arm's text only).

## H. Worlds at H (14:38-14:39), binary `Q/hT1/debug/coagentd` (copied to Q/coagentd_H, sha256 b3cc045a…3cc both). 25 worlds; every prediction met; every tree unchanged (ls -laR before/after diffed); locked folders given back 700.
| w | = | HOME / --data-dir | exit | stdout |
|---|---|---|---|---|
| 1 | B1 clean+FIFO | p / data | 0 | none |
| 2 | B2 | p (link) | 4 | …/w2/p |
| 3 | B3 | | 4 | …/w3/p/AppData |
| 4 | B4 | | 4 | …/w4/…/data |
| 5 | B5 | | 4 | …/data/x |
| 6 | B6 | | 4 | …/data/a/b/lnk |
| 7 | B7 dangling | | 4 | …/data/dang |
| 8 | B8 file link | | 4 | …/data/f |
| 9 | B9 data 000 | | 3 | error: unreadable: …/data |
| 10 | B9b AppData 000 | | 3 | error: unreadable: …/p/AppData/Local |
| 11 | B10 = W-4 (a 000, then c/lnk) | | 4 | …/data/c/lnk |
| 12 | B10b (a 000, b clean) | | 3 | error: unreadable: …/data/a |
| 13 | B11 = D-1's world (r 0444 holding lnk) | | 3 | error: unreadable: …/data/r/lnk |
| 14 | B12a trailing / | …/data/ | 4 | …/data |
| 15 | B12b `.` | …/AppData/./Local/… | 0 | none |
| 16 | B12c `..` | | 3 | error: the data folder is not a full path without ".." |
| 17 | B12d `//` | | 4 | …/data/x |
| 18 | B12e relative | | 3 | same ".." message |
| 19 | B12f case of HOME part (`P`) | | 3 | error: …not inside the user profile folder (HOME) |
| 20 | B13 data = profile | | 3 | not-inside |
| 21 | B14 outside | | 3 | not-inside |
| 22 | B15 absent | | 3 | error: absent: …/data |
| 23 | W-1 data/a/link + data/b/link | | 4 | …/data/a/link |
| 24 | W-2 HOME `…/p/` | | 0 | none |
| 25 | W-3 HOME `/tmp/…`, data `/private/tmp/…` | | 3 | not-inside |
No A-1 (no exit 0 with a link on the path or under it). No A-6. Evidence worlds/ (75 files).
Note: T2's build (tauri build script) wrote `apps/desktop/src-tauri/gen/` into Q/h (seen by `diff -r` 14:41). Not an edit of mine; the source files of Q/h are unchanged.

## M. Mutants — running from 14:41 (hk queue: K1 K3 K4 K5 K6 K7 X6 X7 X8 X9; daemon queue: A4 D5 D1 D3 D4 AT X1 X3 X10 X4)
AFTER-BLIND mapping: X1 = D-1 (dd:1235 blanked); X3 = D-3 (mn:344 1→0); X4 = D-4 (mn:325 recv()); X6 = D-6 (GetFullPathName after hk:194); X7 = D-7 (TWO inserted lines, as AFTER-BLIND writes it: `!define CG CoAgentGuard` at line 1, `StrCpy $${CG} 0` after hk:194 — said plainly, not one line); X8 = D-8; X9 = D-9 (`\` at the end of hk:103); X10 = D-10. D-2 = my AT. Diffs: K_diffs.txt, K_diffs_after.txt.
- K1 (14:41): red, `G1: CoAgentGuardCheck is [… --data-dir \"$TEMP\" …]` (pk:397 unwrap) — as predicted. `Compiling coagent-app v0.0.1 (/private/tmp/qg-c8c078/kK1/apps/desktop/src-tauri)`.
- A4 (14:41, ~1 min): red, 6 rc tests FAILED at rc:163 (says_link: exit 4 expected): row2_row3, a_link_is_never_entered, row7, row7b, row4_row5, two_links_one_path; dn_help 4 passed — as predicted. `Compiling coagent-daemon v0.0.1 (/private/tmp/qg-c8c078/kA4/crates/coagent-daemon)`.
**Rule slip, said plainly:** at ~14:42 one read-only `grep` command began with `cd /private/tmp/qg-c8c078/h` (the brief says never `cd`). It ran grep only; the harness reset the shell to the start folder. Nothing written.
R (red first, Q/r = RF) started 14:43 in background: pk, then dn_help, then redirect_check, lean, own targets.
W (READ, 14:42): the Windows `redirect_chain` (dd:1089-1116) repeats `open_windows` dd:865-882 step for step (same calls, same `map_err` chain types, same depth range), minus the create. The daemon's Windows IPC is a named pipe (coagent-ipc/src/endpoint.rs:5, :138-144), so no socket reparse file sits in the data folder to make every check answer 4.

## R. Red first (TESTED, Q/r = RF c0836fa4525a5dd330a65552fccd75e27ee340b0, lean, own targets)
- pk (14:42:25-14:43:15, `Compiling coagent-app v0.0.1 (/private/tmp/qg-c8c078/r/apps/desktop/src-tauri)`): FAILED at `pk_nsis_hooks.rs:398:15`, `"nsExec:: appears 2 times, not 3"` — the lane's `:25` exactly.
- dn_help (14:43:15-14:43:34, `Compiling coagent-daemon v0.0.1 (/private/tmp/qg-c8c078/r/crates/coagent-daemon)`): `usage_shows_the_redirect_check_line ... FAILED`, `dn_help.rs:110:32`, `"no redirect-check line"`; 3 passed, 1 failed — the lane's `:24` exactly.
- redirect_check (14:43:34-14:43:57, same Compiling line): `error[E0432]: unresolved imports coagent_daemon::datadir::redirect_check, coagent_daemon::datadir::RedirectFault` — the lane's `:23` exactly.
- BASE's product program (Q/rT_dh/debug/coagentd) given `redirect-check --data-dir` on world wR (data holding a symlink), under a 10 s alarm: stderr `coagentd: unknown argument` + USAGE (no redirect-check line), **exit 2**, stdout empty, tree unchanged — the lane's `:23` manual run exactly. So an old coagentd.exe would give "2" → KE, kept.
- Commit times (`git log %ad`): RF 13:29:19 +1100, H 14:03:21 +1100: tests committed before code. The lane's clock times (`:22` "14:05-14:20" red, after H's commit time) are not evidence (Friday's fact); my runs are the proof.

## M. Mutant results (TESTED 14:41-14:47; every log holds its own `Compiling coagent-daemon v0.0.1 (/private/tmp/qg-c8c078/k<id>/crates/coagent-daemon)` and, for hk, `Compiling coagent-app … (/private/tmp/qg-c8c078/k<id>/apps/desktop/src-tauri)`)
| id | result | message / failing rows | predicted | match |
|---|---|---|---|---|
| K1 hk:109 $TEMP | red | `G1: CoAgentGuardCheck is [...]` | G1 | yes |
| K3 hk:110 StrCpy guard 0 | red | `G1: CoAgentGuardCheck is [...]` | G1 | yes |
| K4 hk:163 "4" jumps | red | `G3: the data question is not exactly …` | G3 | yes |
| K5 strcpy $CoAgentData $CoAgentHome after hk:199 | **survives** (1 passed) | — | survives | yes |
| K6 `StrCpy  $CoAgentData "$CoAgentHome\plugin"` after hk:84 | **survives** | — | survives | yes |
| K7 `; reviewed \` before hk:163 | **survives** | — | survives | yes |
| A4 mn:332 4→0 | red | 6 rc rows at rc:163 (says_link) | link tests | yes |
| D5 dd:1083 → false | red | 6 rc rows (row2_row3, row7, never_entered, two_links, row7b, row4_row5) | link tests | yes |
| D1 dd:1230 metadata | red | row2_row3, row4_row5, never_entered, two_links | link under data | yes |
| D3 dd:1239 take(0) | red | row4_row5, row11, row2_row3 | link 2 levels down | yes |
| D4 dd:1154 dc.len() start | red | row7b | intermediate link | yes |
| AT mn:340 3→0 | **survives** (rc 14 passed, dh 4) | — | survives | yes |
| X1 = D-1 dd:1235 blanked | **survives** (14 + 4 passed) | — | AFTER-BLIND: survives | yes |
| X3 = D-3 mn:344 1→0 | **survives** | — | survives (my AD) | yes |
| X4 = D-4 mn:325 recv() | does not compile: `error[E0308]: mismatched types` ×2 (bin coagentd) | — | AFTER-BLIND: survives; I: arms typed RecvTimeoutError | not a viable one-edit mutant |
| X6 = D-6 GetFullPathName after hk:194 | **survives** | — | survives | yes |
| X7 = D-7 `!define CG` + `StrCpy $${CG} 0` | **survives** | — | survives | yes |
| X8 = D-8 `RMDir "/r"` after hk:199 | **survives** | — | survives | yes |
| X9 = D-9 `\` at end of hk:103 | **survives** (text rules green; makensis effect UNVERIFIED) | — | survives | yes |
| X10 = D-10 dd:1154 pc.len()+1 | red | row7b | row7b | yes |
**X1 shown on disk:** X1's coagentd (Q/kX1T/debug/coagentd) on world w13 (data/r mode 0444 holding a symlink): **exit 0, `none`**, tree unchanged; H on the same world: exit 3 (`error: unreadable: …/data/r/lnk`). So the entry-error memory dd:1234-1236 is correct at H and guarded by no test.
Not run (cap): K2, D2, A0, A3 (blind, reasoned), D-5 (reasoned: cfg(windows)).

## T3 at H (14:47:01-14:47:36, default profile, own targets hT3a-d)
- `cargo fmt --all --check`: root rc 0, apps/desktop rc 0.
- `cargo clippy --workspace --all-targets --locked -- -D warnings`: root rc 0 (log line `Compiling coagent-daemon v0.0.1 (/private/tmp/qg-c8c078/h/crates/coagent-daemon)`), apps/desktop rc 0 (`Compiling coagent-app v0.0.1 (/private/tmp/qg-c8c078/h/apps/desktop/src-tauri)`). One cargo MANIFEST warning in the root (not clippy, not denied): `unused workspace dependency rand_core` (Cargo.toml:38) — pre-existing, not in the seven paths.
T2 at H (14:28:22-14:28:46): rc 0, `test result: ok. 1 passed`, 21 lines `red control N … fired` (1-21; 12-21 each on its own rule as the lane says), `Compiling coagent-app v0.0.1 (/private/tmp/qg-c8c078/h/apps/desktop/src-tauri)`.
14:58 STATUS check-in.

## T1 at H (14:27:01-15:00:22, default profile, own target hT1): rc 0
`Compiling coagent-daemon v0.0.1 (/private/tmp/qg-c8c078/h/crates/coagent-daemon)`. 84 `test result:` lines, all ok; totals 370 passed, 0 failed, 2 ignored (gr3::r3_item2…, gr3::r3_local_client… — each with a Friday RULING, pre-existing). redirect_check 14 passed; dn_help 4 passed. No UNRUN/SKIPPED/NOTE line (`id -u` 501, row 11 ran). Lane RAN figures (STATUS :40-43: 84 ok, rc 14, dh 4, pk 1, controls 1-21) all equal.

## Done (15:02)
No NO GO condition (A-1…A-6 each checked: no exit 0 with a link in 25 worlds; no hk path to RMDir /r but "0"; T1/T2/T3 green at H; scope clean; lane RAN counts confirmed; no tree changed).
Verdict written: GO WITH NOTES. Minors against the coordinator: C1 (S2: dd:1234-1236, mn:338-345 untested; D-1 shown giving 0 with a link), C2 (S3: no pin on $CoAgentData between check and removal; K5, K6, D-6 survive). Notes: L1, L2, C3-C7. PC-appendix items 1-5 proposed in the verdict.
`pgrep -fl qg-c8c078`: empty (exit 1). `du -sh /private/tmp/qg-c8c078`: 18G. No file removed; worlds stay in Q.
VERDICT WRITTEN: GO WITH NOTES 030241f250db68050fb4b07cf606ac8e1ae12357
