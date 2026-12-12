STATE: DONE Sat 12 Dec 2026 19:12:35 AEDT (begun: STATE: IN PROGRESS Sat 12 Dec 2026 18:54:25 AEDT)

# ROSTER-NOTES ADDENDUM-4 (landing order) -- drafter notes

Drafter scratch (mine, ends with the session): `/private/tmp/claude-501/s/689213864191/scratchpad/` (helpers `qlabels.py`, `deps.py`, `ids.py`, `figs.py`, `trees.py`, `gproofs.py`, `prot.py`; test files under `t1/`). R = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'`. Every git command on R and on the lane worktree was a read verb (`ls-remote`, `rev-parse`, `cat-file`, `show`, `diff`, `ls-tree`, `merge-base`, `grep`, `log`, `hash-object` without `-w`); no fetch, no status, no checkout, no write. I also read the check's scratch repository `/private/tmp/r3qa/sr/.git` with `rev-parse`, `log` and `cat-file` only.

## Reads (in order)
1. 18:54:25 `ls -la B | grep -i ROSTER-NOTES`: ADDENDUM-1 (answer-Q4) + its second-reader findings; ADDENDUM-2 (fix-round-after-no-go); ADDENDUM-3 (DRAFT, FINAL, issued copy, drafter notes, second-reader findings). **No ADDENDUM-4 file existed.** Agrees with Friday's 18:53 listing.
2. The verdict `gate_ROSTER_NOTES_3_verdict.md` WHOLE (Read tool, lines 1-231; `wc -l -c`: 231 lines, 27 548 bytes; sha256 `ac6715addaf1194197e3a5430ea6b7eef5c92eb8aca795a5e0c5323046a7d390` at 19:00:53).
3. The model `APP-NOTES_ADDENDUM-5_landing_FINAL.md` WHOLE (157 lines, 35 951 B) and its second-reader findings WHOLE (86 lines, 17 520 B).
4. The lane brief `2026-12-11_coagent_ROSTER-NOTES_brief.md` WHOLE (253 lines, 71 294 B; read in two parts, 1-185 and 186-254).
5. ADDENDUM-3 issued copy WHOLE (434 lines by `wc -l`; read 1-328 and 329-435).
6. ADDENDUM-2: lines 1-12 and 210-225 (by `sed`), and a grep for its merge-in Item 1 (lines 19-31). NOT read whole: the rest (Items 2-4 of the fix round, done and checked).
7. ADDENDUM-1: headings only (grep of `^#`, `^**`, RULED): its subject is item18 (a done fix). NOT read whole.
8. Lane STATUS: `tail -3` (blank, `8424e22b12a3de50cd2cb4b4cd54090385a6c95d`, `READY FOR QA ROSTER-NOTES`), `stat` mtime `Dec 12 14:09:30 2026`, 97 307 bytes, 418 lines (`wc -l`); grep for `merge|5a81469b` (lines 7, 139, 196-199, 235, 265, 277, 288, 291, 312, 399). NOT read whole.
9. Evidence `gate_roster_notes_3_tests/G/`: `ls -la` (17 entries), `wc -l` of each; `G.py` WHOLE (75 lines); `G_A.log` WHOLE (35); `grade_G.log` WHOLE (72); heads/tails of `GA_coagent-daemon.log`, `GA_suite.log`, `GA_build.log`, `GA_bins.log`; `grade_joins.log` whole (7).
10. The check brief `QA-ROSTER-NOTES-3_check_brief.md` by grep (`bins|socket|103|TMPDIR`): lines 62, 64, 67, 71, 90, 149, 180, 182, 183, 233.
11. `fleet/heavy_runs.sh` lines 1-60 (74 lines): its PATTERN (line 23) matches only `bash scripts/...` command lines.
12. At N3: `scripts/red-controls-roster.sh` lines 1-24 and 160-240; `scripts/env.sh` lines 1-27.
13. At AL: `crates/coagent-daemon/tests/common/mod.rs` lines 1-14, 26-32, 100-145 (the run folder is `tools_dir()/tmp/m1-daemon/<8 hex>`; `tools_dir()` is `$COAGENT_TOOLS` when set, :26-28; socket at `<root>/<name>/ipc/daemon.sock`, :131-132); `crates/coagent-daemon/src/engine.rs:90-91` (`MAX_SOCKET_PATH = 103`).
14. `apps/desktop/README.md` at AL lines 100-140 (block 104-117) and at app-notes `e87103be` lines 112-135 (block 122-131): the five cargo lines are the same text in both.
15. `gate_APP_LOCK_verdict.md` by grep: line 8 and line 43 (`68 result lines, all ok: 164 passed, 0 failed, 0 ignored`, the app suite at AL).

## Origin refs (R2), my read beside Friday's
`git -C R ls-remote origin refs/heads/main refs/heads/roster-notes refs/heads/app-lock refs/heads/app-notes refs/heads/audit-notes`, between `date` 18:55:45 and 18:55:47 AEDT:
- main `7034b233cfd781eec5802c97550e67fd95d0bacb` (Friday 18:53:19: same)
- roster-notes `8424e22b12a3de50cd2cb4b4cd54090385a6c95d` (same)
- app-lock `4e6673a3e92e539b97cfbb142682ef680f11bb2f` (same)
- app-notes `e87103bedca836c86cdde01270a19e0cfeabe861` (same)
- audit-notes `77bac8fe342578f5c97a4aa2c2ad16d639d9a031` (not in Friday's list; equal to the verdict's 17:43:40 read)

## Worktree and objects (18:56:10-18:56:11)
`<wt>` exists; `rev-parse HEAD` = N3; `--abbrev-ref HEAD` = `roster-notes`; `--git-common-dir` = R's `.git` (so the worktree shares R's objects); `rev-parse --abbrev-ref roster-notes@{upstream}`: `fatal: no upstream configured for branch 'roster-notes'`, rc 128. `cat-file -t` of AL, app-notes head, 7034b233, N3 in R: `commit` x4. `log -1 AL`: parent `7034b233…`, subject `APP-LOCK: apps/desktop/Cargo.lock gains coagent-scanner, …`. `merge-base N3 AL` and `merge-base N3 e87103be`: both `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (= M).

## Figures re-made by program (with controls)
- STOP labels (`qlabels.py`, regex `\bQ(\d+)\b`, 18:55:11): brief max Q4; ADDENDUM-1 max Q4; ADDENDUM-2 max Q8; ADDENDUM-3 max Q12; STATUS max Q12 (it names Q9 once and Q12 once). Word labels `Q-[A-Z]+`: 0 in all five. Next free: **Q13**. Control: (to be run on the APP-NOTES FINAL, see below).
- Path lists (18:56:23): `diff --name-only M N3` 17 lines (listed in the order); `M AL` 10 lines; `M e87103be` 35; `LC_ALL=C comm -12` lane/AL: `BACKLOG.md`; lane/app-notes: `BACKLOG.md`; `LC_ALL=C sort -c` silent on both lists.
- Dependants (`deps.py`, 18:57:00): built on the roster (path dependencies, transitive, dev and build included) = coagent-app, coagent-audit, coagent-audit-host, coagent-daemon. Changed by main against M and built on the roster: for `7034b233` and for AL: **coagent-app and coagent-daemon** (AL: daemon and scanner files and lock entries); for app-notes `e87103be` (as if landed alone): coagent-app; for M itself (control, nothing changed): count 0.
- Subtree ids (`ids.py`, 18:57:31): `crates` at 7034b233 and AL both `1819c995334ccd67ae5111a89c8207d42810c1fe`; `Cargo.lock` at 7034b233 and AL both `ea46eba92490…`; `crates/coagent-daemon` at both `7058a28ab5c5…`; the check's tree A (`/private/tmp/r3qa/sr` branch `a`): tree `29a624be62cadc25231d3c3350e845ca76d26faa`, `crates` `a9c54498fe53…`, roster/proto/crypto/red-script ids = N3's.
- BACKLOG (`figs.py`, 18:58:07; the sha1 blob function's control: it gives each commit's own `rev-parse` blob id, 5 of 5 equal): M 462 494 B / 2 446 lines; N3 477 464 / 2 519 (`3c0a5fc5…`); 7034b233 468 523 / 2 473; AL 469 585 / 2 478 (`90bbafbf…`); app-notes head 467 645 / 2 476. M a byte prefix of N3, 7034b233, AL, app-notes head (True x4; control flipped first byte: False). Lane block = `tail -c +462495` of N3's: **14 970 B, 73 lines, blob `71447cc66197d328e9ff14d50663bf09ff870d81`**. Main side 7034b233: 6 029 B, 27 lines (the verdict's "73 lines against 27"); AL: 7 091 B, 32 lines. X BACKLOG for 7034b233: 483 493 B, 2 546 lines, blob `e7b866b5…` = **the check's tree A BACKLOG byte for byte** (True; control lane-block-first order: False). X BACKLOG for AL: **484 555 B, 2 551 lines, blob `ee3e37cc1d911c5b0df3e6065f92c36fe0411e01`**.
- Finding-1 block (verdict lines 191-195; fences `~~~` at 190 and 196, checked by `sed -n '190p;196p'`): **936 B, 5 lines, sha256 `096c733fd9ce2446b85682de40180ef27df426e7d9892db4bb4cab35c2b40718`, blob `d1726d02d0e14eacc759a72e1f2b516f3326903e`**; made twice (Python split, and `sed -n '191,195p'` then `shasum -a 256`, `git hash-object --no-filters`, 19:00:53): equal. Non-ASCII 0 (control: the verdict 11 lines), CR 0, one `- [ ] ` line; `never every only always all nothing` 0 each by `\b` regex, case ignored (controls: `only` 9 in the lane block, `every` 199 in N3's BACKLOG). Not already in N3's, AL's or app-notes' BACKLOG.
- Z BACKLOG for AL: **485 491 B, 2 556 lines, blob `31ae259750ac090ddaeba6127cdffe497f0b23c8`**; by literal `cat` in `t1/`: same; `head -c 484555` cmp X: silent; `tail -c +484556` cmp f1: silent.
- Joined trees (`trees.py`, 19:00:08; control: the tree function reproduces `rev-parse <c>^{tree}` for M, N3, 7034b233, AL: True x4): X for 7034b233 = **`29a624be62cadc25231d3c3350e845ca76d26faa` = the check's tree A** (strong control); X for AL: tree **`d2ede64a0cb3d8665e777aea12b930f2acd8c886`**, `crates` **`a9c54498fe532ae6d4372546d15d91dd04b06e2e`** (= tree A's); Z for AL: tree **`28f42bd8b1c51ea8f0c56f09cfaa57a4a9127ae7`**.
- Line proofs of G.py (`gproofs.py`, my copy of G.py's `proofs` with the diff3 base marker added, 19:00:42) over M/AL/N3/X-for-AL: all six True; the three controls fail as G's did (main line dropped: main False, count False; foreign line: lines False, count False; marker: False).
- Owned-path filter (19:00:21): over `M N3` prints 0 names; control over `M AL` prints main's 9 non-BACKLOG names.
- Protected sha256 (`prot.py`, 19:02:57; the 30 lines of brief :112-141): N3 30 equal; AL 29 equal, `Cargo.lock` differs (AL's sha256 `5b32e2be98b6469b02580aa8d9b074e638459e0d05a816a880a6b60eaed68869`); 7034b233 the same; app-notes head 30 equal. `head -218 api_stability.rs` sha256 `c5d8ee6b…` at N3 and AL.
- BACKLOG read by code (19:01:34-19:01:52): no file under `crates`, `apps` or `scripts` holds a string naming BACKLOG save one `#[ignore = "... see BACKLOG"]` text (`gr3.rs:730`); control: `"…DAEMON.md…"` string form counts 1 (`la_wrap.rs`); script hits outside comments: 0.
- Scratch prefix (18:58:47): `ls -d /private/tmp/lrn4*`: no match; `grep -l -i lrn4` over B's 12-11 and 12-12 files: 0 (control `r3qa`: 14). `/private/tmp` holds 146 entries. `df -g`: Laptop-DEV 31 GiB available, Data 32. `uptime` 18:58: load 8.12 8.23 7.23.

## Slips
- 18:55 one command began with `cd /dev/null`; the hook refused it, nothing ran.
- 18:57 a `for` loop with `$c:crates` (zsh modifier); refused by the shell (`bad substitution`); redone in Python.
- 18:58 one echo separator began with `=`; the hook refused it; redone.
- 19:00:53 I read `$?` after a pipe into `cmp` (`cmp` was the last command, so the code was `cmp`'s; the hook advised). The order's literals write files and `cmp` two files, no pipe.

## Further runs (after the first notes)
- 19:04:43 `qlabels.py` over the APP-NOTES FINAL (the control for the Q-label count): Q1..Q13, max Q13, `Q-DISK` 3. `ls -l /opt/homebrew/bin/node`: link to `../Cellar/node/26.8.1/bin/node`. `ls /private/tmp | grep -c '^r3qa'` 1, `'^lrn4'` 0.
- 19:04:54 red-script row lines at N3 whose name or target holds a tap word: 7 (`propose_starter_ok`, `start_skips_earlier_admissions|deputy_start`, `start_without_own_admission`, `starter_intake_accepts_deputy`, `starter_intake_uses_set_aside`, `starter_may_propose`; the target `deputy_start`). Script line 189: `log="$LOGDIR/$name.$target.log"`.
- 19:05:07 `<wt>` config: `core.hooksPath`, `merge.conflictstyle`, `core.autocrlf` rc 1 each; R `.git/hooks` non-sample files 0; `check-attr -a BACKLOG.md`: `text: auto`, `eol: lf`.
- 19:05:30 `git -C R -c merge.conflictStyle=diff3 merge-tree --write-tree --name-only N3 AL`: rc 1; tree `34d56647505760ccd6f2c9895f9ac6834d29f6d2`; conflicted `BACKLOG.md`; "CONFLICT (content)". **This wrote loose objects (no ref, no worktree change) into R's object store**, which your rules allow for `merge-tree --write-tree`; said here so you know.
- 19:05:37 over that tree's `BACKLOG.md`, through pipes only (no raw copy; hex copy `t1/conflicted_AL.hex`, 985 510 bytes): `hunks.py`: `hunks 1`, `hunk at line 2447: lane side 73 lines, base part 0, main side 32 lines, last line of the file: True`; marker grep 4; sha256 `8b54cd0c…` (labels differ in a real merge: not given in the order); its `crates` `a9c54498…`, `Cargo.lock` `ea46eba9…`, `apps` `53ec1ba1…`. Control: the marker grep over my X-for-AL file: 0.
- 19:05:53 manifest forms: no `[dependencies.<x>]` table form; root `Cargo.toml` holds no `coagent-*` workspace dependency (only member paths); one `[target.'cfg(windows)'.dependencies]` (coagent-ipc) -> I widened `deps.py`'s section test to `dependencies]$` and added a Cargo.lock control (direct dependants by lock = by manifests). 19:06:07 re-run: AL as before plus `control ... equal True`; M-self `count 0`; audit-notes 4 RUN lines (positive control of the transitive walk). `deps.py` sha256 `058277008a413365333138b1f80becc4f587068873c16d9fc9e4ec54df99495c`, 71 lines.
- 19:06:33 `diff --name-only MG AL -- crates docs scripts Cargo.lock Cargo.toml`: 0 lines (control `M AL`: 8); `AL AL -- apps crates Cargo.lock Cargo.toml`: 0; `MG AL -- apps crates ...`: `apps/desktop/Cargo.lock`. Ids at N3: roster `22fa04a8984949d985b5e986671cbcb90203ea07`, proto `17f95b5f8baf73fd61af16ba99330deaf25bf3e8`, crypto `c7d539fd35e48b28da0f24d46bf071c3b8675379`, red script `e6665a590ae98abf6dc7a45ce7eaeebdbfead288`; `docs/M0-OUTCOMES.md` `271313ecb3c407f66de7545a0b35659eab3545af` at N3 and AL.
- 19:10:14 `diff --name-only N3 AL | wc -l` 26; `N3 AL -- . ':(exclude)BACKLOG.md'` 25 lines; `grep -c -F -x -f lane_paths.txt` over lane_paths itself 17, over that list 16.
- 19:11:05-19:11:14 the order's fences at 87/159, 181/199, 203/224; `sed -n` of 88-158, 182-198, 204-223 -> sha256 equal to my scratch helpers (`058277…`, `380c303f93cfa5dc5c609e022dd76677c70228b5be605afa9e2092f54155a39f`, `6eb2890640fc45aa06a4a4e6eb3bdf2e094cd5d44ec44e126ca7e23fc6872f26`); the extracted `gproofs.py` on the AL bytes prints `ALL PROOFS HOLD`.
- 19:12:21 `selfcheck.py` on the order: 279 lines, 53 580 bytes (`wc -l -c` agrees); non-ASCII lines 0; `MAIN AT ISSUE:` 1, `<sha filled by Friday>` 1, `<HH:MM>` 1; 49 distinct `/private/tmp/lrn4/...` path strings, none with a tap word (control: the regex fires on a planted `merge_x`); STOP labels Q13..Q19 only; R1..R10 all present; no `cd` command.

## Literals of the order I RAN (on R or my scratch, in the order's form with R or my scratch in place of `<wt>`/`<s>`)
`ls-remote` (0c's form); `rev-parse HEAD`, `--abbrev-ref HEAD`, the upstream check on `<wt>`; `cat-file -t`; `merge-base`; every `diff --name-only` list of 0d, 1e, 3b, 4(a)-(c) for the AL case; `LC_ALL=C comm -12`; `deps.py`; `cat-file blob ... > file`, `tail -c +462495`, `head -c`, `cat a b > c`, `cmp` (files, no pipe), `wc -l -c`, `hash-object --no-filters`, `sed -n '191,195p'`, `sed -n '190p;196p'`, `shasum -a 256`; `gproofs.py`; `hunks.py` (through a pipe on the merge-tree blob); the marker grep; the owned-path filter; `grep -c -F -x -f`; `ls /private/tmp | grep -c '^lrn4'`.

## READ, NOT RUN (marked so in the order)
The slot and wait forms (they hold `sleep`); 0a `mkdir`/`ln -s`; 0b's `env.sh` + `rustc -V`; 0c's porcelain; 1a's merge; 1b's `xxd -p` and `hunks.py` on the worktree file; 1d's `add`/commit; 2a-2f every cargo command and the red script; the archive into `/private/tmp/lrn4/j`; the process listing and `kill -TERM`; 3a's `>>` append into the worktree and 3b's commit; 4(d) per-path sha256 at Z; 4(e) the names scan (the seat writes the helper); Step 5's push.

## Figures in the order marked "copied, not re-made" ([CP])
V:18 rustc line; V:73-75 (fmt 0, clippy 0, 359/0/0 = 268+7+84, 40 lines); V:88 (122 RED, 4 GREEN, the two property lines, 268, 323 s); V:149 (daemon 87 lines 412/0/2, 1860 s; suite on tree A); V:145 (73 against 27; I re-made 27 and 73 by program: equal); V:185 (Note 8); V:231 (6.5 GiB); `gate_APP_LOCK_verdict.md:43` (app 68 lines, 164/0/0 at AL); the APP-NOTES landing order's slot form, Step 3b app commands and its Step 2a figure (477 029 B, 2 514 lines, used only for the [DR] APP-NOTES-landed case); ADDENDUM-3 :25 (start form), :342 (red command), :422 (push); the check brief :67 (`--offline`, HOME/TMPDIR form); `G/GA_*.log` line 2 (daemon command form).

## Rulings laid against the lane brief
| R | Applied? | Where in the order / why |
|---|---|---|
| R1 | applied | "FOR A NEW SEAT" read list (brief, ADD-1..3, this file, STATUS, verdict); "What this order overtakes", line by line (brief :3, :108-109, :110-143, :147, :149, :152, :158, section 6, section 7; ADD-2 :217, Item 1; ADD-3 dep. (2), (3), :29, :338-343, :421-424). |
| R2 | applied | my read beside Friday's (all four equal; also audit-notes); ONE `MAIN AT ISSUE:` line and one `<HH:MM>` (counted 1 and 1); list RE-MADE AT ISSUE (6 items + the APP-NOTES-landed [DR] line) with read-only commands; 0c (1)/(2) STOP. |
| R3 | applied | R3 text; Step 1 merge commit (`--no-ff`, `-m`), Step 5 plain push of `roster-notes` only, last line `READY FOR LANDING ROSTER-NOTES` with Z above. |
| R4 | applied | 1a-1d: one hunk, base 0 (diff3 so the base part is visible, as G.py did); resolution from blobs MI first then lane bytes; `cmp` proofs plus G.py's line proofs (`gproofs.py`); any other path STOP Q14; conflicted copy only as `xxd -p` hex. |
| R5 | applied | brief :108 allows "append only"; no other form fixed by the brief. Brief :155 (four words): block holds none. Brief :157 (`date +%F` in committed text): the block's fixed date is kept by carrying ADDENDUM-3 departure (8) explicitly (a line of the brief this order overtakes for this block). Figures: 936 B, 5 lines, sha256 `096c733f…`, blob `d1726d02…`; proof commands in 3a. |
| R6 | applied | (a) Step 4(a) owned-path filter, control = main's 9 names; (b) 1e(iii) and 4(b) `N3..X`/`N3..Z` = main's list, `X..Z` = BACKLOG alone, control 26 vs 10; (c) 1e(ii) and 4(c) `MI..X`/`MI..Z` = lane's 17, and no lane path but BACKLOG differs from N3, control 16. Notes 2-9 not acted on. |
| R7 | applied, with one addition the program forced | each run: command, expected figure, source; ONE outcome table for Step 2 (first-row-matches, one sentence per cell, read by me twice). `deps.py` lists **coagent-app** besides the daemon (the app depends on the daemon by path, which depends on the roster), so the app suite is in 2f; see Q2. After the append: nothing re-runs, because no code or script reads BACKLOG.md (grep with control) and 3b proves X..Z = BACKLOG alone. |
| R8 | applied | prefix `lrn4` (count 0 both ways; `/private/tmp/lrn4/tl` = 20 chars like `r3qa/tl`); disk floors stated (Laptop-DEV <=5 as the lane's; /private/tmp <12 new); load wait in the APP-NOTES form, no helper; no name-wide pkill/pgrep; kill by pid; the lane brief has no case rule (grep 0, control 9); tap-word check on every `/private/tmp/lrn4/...` path (0). |
| R9 | applied | ADD-3 record rules bind (R9); Q labels from Q13, with the grep and the control in the order. |
| R10 | applied | no main step, no message, no install; paths only under `<wt>` and `/private/tmp/lrn4` (plus reading Friday's verdict file). |

## Questions to Friday
1. The red script, started as `bash '<full worktree path>/scripts/red-controls-roster.sh'` (ADDENDUM-3's form, no `cd`), is NOT counted by `heavy_runs.sh` (its PATTERN, line 23, needs `bash scripts/...`), so other seats will not see it as a heavy job. Accept, or do you want a form the counter sees?
2. `deps.py` lists coagent-app (path chain app -> daemon -> roster). Running the app suite adds the app build, its clippy, a root build and ~4 min of tests, with node. Keep 2f, or rule the app out of this order (APP-LOCK and APP-NOTES carry the app)?
3. The `/private/tmp` floor of 12 GiB is mine (four targets plus the app's two). Confirm, or name yours.
4. If APP-NOTES lands before issue, row A2 needs the app figure for that `apps` tree (APP-NOTES Step 3's figure, expected 75/186/0/0 by its order). You fill it at issue, or the seat reports with no expected count?
5. The slot form holds `sleep 20` / `sleep 300`; if the seat's tool refuses a foreground `sleep`, the order tells it to use background mode. Acceptable?
6. HOME/TMPDIR are moved into scratch for the daemon run (as the check's tree A run did) but not for the app run (as the APP-NOTES order did). Do you want one rule for both?
7. The merge message carries no SHA ("Take main in; ..."); ADDENDUM-2's carried `1d4f136d`. Want `MI`'s short SHA in it (it would be another value filled at issue)?
8. My `merge-tree --write-tree` (19:05:30) left loose unreachable objects in R's object store; no ref or file changed. Flagging it in case your rule meant "write nothing at all".
9. The verdict file is read by `sed -n '191,195p'` at the seat's step 3a and its sha256 checked first; if you edit the verdict before issue, the five-line range and both shas change. Freeze it?

STATE: DONE Sat 12 Dec 2026 19:12:35 AEDT
