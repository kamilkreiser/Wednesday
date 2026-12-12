STATE: DONE Sat 12 Dec 2026 20:34:49 AEDT (opened 20:25:28)

# Second reader findings: QA-DAEMON-LEFTOVERS-3 check pair

Scratch: `/private/tmp/qdl3r` (helpers `chk1.py`, `chk2.py`, `mg.py`, `tok.py`; outputs `chk1.out`, `chk2.out`, `mg.out`; `mgw/` the three-way files; `red_x8.sh` = `git show X8:scripts/red-controls-daemon.sh`; `five.txt`). In R: read verbs only (`ls-remote origin`, `cat-file`, `merge-base --is-ancestor`, `log`, `diff`, `show`, `grep`, `ls-tree`, `rev-parse`). `git merge-file` only on files under `/private/tmp/qdl3r/mgw`. No cargo, no fetch, no status. DRAFTs untouched (mtimes 20:22 / 20:23, before I began).

FINALs made at 20:25 as byte copies: `cp` DRAFT to FINAL for both, then `cmp DRAFT FINAL` for each: silent, printed `CMP-BOTH-IDENTICAL`. Then repaired in place with Edit.

VERDICT: SEND WITH THESE CHANGES (made). Brief: 20 changes. AFTER-BLIND: 8 changes.

## (a) The brief holds no answers
Applied. No expected red line, expected survivor, drafter reading or expected figure in the brief. Checked: the `DL-7 dlp5:` line (brief :110) and `{"ended":false,"pairing_ended":true}` (row A-g) are in the code at `X8` (`dl_saved_port.rs:259-260`; `as_ipc_against_a_real_daemon.rs:228`), so the seat can read them in the blind part. They are not answers. The hand-resolved paths (brief :93, (G) step 5) are the orders' content, not a reading; left in. The anchor counts for Y-1 (1 / doubled 2) are literals the seat needs. The facts that the X8 load is 3.49 and that `q3dl` is free are machine facts.

## (b) Rulings R1 to R12
- R1 applied (brief "What this check covers"; (D) "What of the second check stands"; AB (i)).
- R2 applied ((X) per-path blob proof, `merge-file` plain and union, main-first; controls lane-first and flipped byte). REPAIRED: row X-a fired before X-b on a lane-first file, so X-b could never be reached (see (d)).
- R3 applied (Y-1 applied by the seat, M-d NO GO; at least one variant).
- R4 applied (suite, clippy pair, fmt, WHOLE red script, the app's whole set `--locked` from empty `Q/tapp`, F-F whole). P1 to P4 only in the AB.
- R5 applied ((A) step 1). Re-made: bodies equal, 862 / 862 bytes, both ranges `-217,13 +217,16`, control fires.
- R6 applied ((W), per mode).
- R7 applied after repair (see (d)).
- R8 applied, with one point to confirm. `Q` = `/private/tmp/q3dl-cb66050`: the name is 12 characters, the path 25 bytes (`printf | wc -c`). If R8's "at most 20 characters" means the WHOLE path, it differs: question 1. The second pair used the same 25-byte form. Prefix free; pattern `'/private/tmp/q3dl-cb6605[0]'` with `LC_ALL=C`; slot rule copied. Floors: REPAIRED to 10 / 6.
- R9 applied (three names; all absent at 20:2x by `ls`, control 4 `daemon_leftovers` names in `<rev>`; hex rule; no worktree write, no push).
- R10 applied (see (e)).
- R11 applied (see (i)).
- R12 applied (line 1 "From Friday (laptop coordinator)"; para 3 independent, Opus; para 5 the three paths).

## (c) Friday's answers, applied
1. ADDENDUM-7 names these as left out of the round [A7:109]: (1) a tick retry that holds the engine under 2 s in all; (2) a tick retry only for a busy port. Each carries "Item 4 (a) records it". It also names one input that Y-1 passes (copy back under 1 s); that is not a code case. [A7:43] leaves out owner decisions, red rows and F-F. The lane's BACKLOG (a) at `N1` declares "Not held" exactly the same two cases (read from `git diff N0 N1`). Rows rewritten: brief :162-167 (M-e defines a SURVIVOR; M-f Note if a7 OR BACKLOG declares, no probe moves; M-f2 a probe moves and a7 names the case: Major plus a coordinator finding; M-g a probe moves and only BACKLOG or nobody declares: NO GO N2; M-h EQUIVALENT Note; M-i undeclared, no probe moves: Major). AB :133 (xi) now holds the ruling and both lists. Combinations walked: survive × {moved, not} × {a7, BACKLOG only, none} × equivalent: each has exactly one row. Moved and equivalent cannot both hold. Y-1 surviving is M-d in every case.
2. Applied as drafted (A-e N8; RULED 7); restated in AB (xii).
3. Applied (X-b Minor); X-a repaired so that X-b can be reached; AB (xii).
4. Applied: brief :114 ((R), `Q/al`/`Q/tal` only when a non-lane row is not RED in the whole run AND alone, never beforehand); R-c :170 "built only now"; (A) step 4 :122 the same for the app control; AB (xii).
5. Applied: brief :66 10 GiB on `/private/tmp` (9.5 GB re-read at [V2:342]), 6 GiB stays; AB (xii).
6. Applied: brief :230 "About five hours of work, waits not counted"; cut order and never-cut list unchanged.

## (d) The verdict table walked
- (D) D-a / D-b / D-c: complete.
- (X) REPAIRED (:144). Before the repair, X-a ("equals none of plain exit 0, (i), (ii)") caught a lane-first hand resolution before X-b could, which made it N1. Markers: X-a or X-c, both N1. Message: X-d (per result).
- (T1) complete. T-d catches every red daemon test, `main`'s `sw_` tests included, because the lane changes the daemon crate. T-e is reached through R-g's final run for other crates. Left as drafted, noted.
- (M) REPAIRED as (c)1. Y-1 with mixed ends (one run at the property, one on a fixture) goes to M-c (STOP Q8). Acceptable.
- (R) REPAIRED (:169-173). Before: R-b and R-c ("not RED") caught `BUILD OR HARNESS ERROR` first, so a lane row's harness error became N4 and R-f was reachable only for non-lane rows. A STILL GREEN row whose alone run ended differently fitted no row, and a result-line count that differed from the row count had no row. Now each row is graded by its alone result: RED on property → R-e; STILL GREEN or off-property → R-b / R-c / R-d; harness → R-f. A count mismatch → R-f. R-d now also covers "`Q/al` cannot build it". The literal words checked in the script at `X8`: `RED (as required)` :368, `STILL GREEN` :370, `BUILD OR HARNESS ERROR` :372.
- (F) F-c clarified (:178): a second series is graded F-d, else F-b.
- (A) complete. Step 4 now says what to do when `AL` does not build (:122).
- (W) complete.
- (G) REPAIRED. G-b's "unreadable" overlapped G-f, and G-f gave GO with a never-cut cell unrun. G-b (:196) now means a read `MH` that is not a commit or not a descendant. G-f (:200) is now a Note against the check.
- Verdict rule REPAIRED (:205-210). Before: NO GO and "no verdict" both applied when a NO GO was found while another never-cut cell waited on a STOP. Now the table is walked top down: NO GO; no verdict (a never-cut cell stuck on a STOP); GO WITH NOTES; GO. Exactly one row applies. The qb2 case (Minor only): only GO WITH NOTES applies. NOTE: `<v2>` holds NO coordinator finding on the verdict rule (`grep -c -i 'GO WITH NOTES'` over `<v2>` → 0; control `grep -c -i 'VERDICT: NO GO'` → 1). The defect is in `<qb2>`:143 itself. The AB :111 now says it was found by the drafter, not by `<v2>`.

## (e) Literals re-made (outputs in `/private/tmp/qdl3r/*.out`)
- `ls-remote` 20:30:04-07: `daemon-leftovers` `cb66050e…`, `main` `4e6673a3…`. `cat-file -t` ×6: commit. Is-ancestor `H X8` 0, `AL X8` 0, `X8 AL` 1.
- First-parent log: five commits, dates and parents exactly as AB :7.
- `--stat` 14 files, 1049 / 12; numstat per path equal to AB :8; per-pair numstats equal.
- S2 executed-line: 0 / 0 / 0, control `D..H` 236, `M..X8` 365. Equal.
- Prefix proof: dl_saved_port 192 → 242 True; dl_orphan 220 / 220; engine equal; control D/H False. DIFFERS from the AB's 193 / 243 / 221 by the drafter's counting rule: corrected at AB :10.
- Landing list: 15 paths, equal. Trees `77b7c6d6…`, `8c38acd9…`, apps `2ccd224b…` / `53ec1ba1…`; apps diff = the one test file.
- Red rows: 237 at X8, 228 at H. The word `git`: 0. `cargo`: 5 words over 4 lines; the drafter's `grep -c -w` gives 4 lines, which is consistent. :14 `cd "$(dirname "$0")/.." || exit 99`. The five fix-round tests are named by 0 rows each; control `dl1_stuck_guard_at_sigterm…` 1.
- `rust-toolchain.toml` 1.100.0, rustfmt and clippy; `git diff --quiet H X8` for it and `env.sh` exits 0. `env.sh` holds `scripts/env.sh: no toolchain` once.
- Y-1: old side 1, new side 0, doubled 2. `if` at :3450; `(false)` calls at 3451 and 3503; `(true)` at 1059.
- `y1.applied.diff`: hunk `-3447,7`, so its OLD SIDE IS 7 LINES, not 8: corrected at AB :31. It counts old 1 / new 0 / doubled 2. sha256 values equal for `y1.applied.diff`, `A/landing.diff` and `P/tick.py` (and `y2` `6ea17b46…37a2`).
- dl_saved_port at X8: `#[test]` 5 (H 4); :224 `#[test]`, :225 fn, :263 assert, :265 message, :267 / :269. Fixture `expect`s as AB :33.
- Code lines named in AB §4: engine 292-294, 1054, 1092-1110, 1128, 1166-1173, 1515, 1666-1670 (`div_ceil`), 2528-2544, 3062, 3086-3088, 3503. relay_child 194, 248-256, 433-436, 437-439, 440-443, 453. DAEMON.md 587-589. All as cited.
- Merges (`mg.py`): X7 base `1d4f136d`, lane 14 / main 9 / both 4; X8 base `7034b233`, lane 15 / main 2 / both 1. Unlike 0 and 0. BACKLOG (i) and union main-first equal at both; the red script union main-first equal; lane-first unequal; flipped byte reported; markers 0. Every byte count equals the AB (462494 / 487693 / 468523 / 493722; 468523 / 493722 / 469585 / 494784; red script 40019; lane added 25199). Each message is its first line plus the trailer.
- README: "Build and test" at :96; the 32-byte limit at :100; `-p coagent-daemon -p coagent-cli --bins` at :110; `wz_page` and `node` at :119-120. The app manifest names `coagent-daemon` by path. The workspace version `0.0.1` (Cargo.toml:23) gives the two `v0.0.1` `Compiling` lines.
- `build.rs` prints `RED CONTROL BUILD: coagent_red="{v}"`. `recovery_repro.rs:812` is the F-F test; the V12/R4 message counts 1.
- `common/mod.rs`: `tools_dir()` takes `COAGENT_TOOLS` first; runs go in `tmp/m1-daemon/<8 hex>`. The socket form is 79 bytes, as [V2:20].
- The tree under tests/gate holds two links (`gate/common` and `gate/gate/gate_hostile`), so the brief's "the links under tests/gate/" is right.
- Toolchain folders and `settings.toml` as the AB says. The manifest's `1.100.0 (0ef1bc386 2026-11-09)` counts 15. The rustup binary holds `overridden by environment variable RUSTUP_TOOLCHAIN` once.
- `node` → `v26.8.1`. The brief marked it UNRUN although the drafter ran it: re-marked [READ] at :34.
- `df` 20:30: Data 39 GiB, Laptop-DEV 31; load `{ 5.49 6.18 6.69 }`; 12 CPUs.
- [S:n], [A7:n], [A8:n], [V2:n] refs spot-checked (S:582, 595-606, 612, 614-619, 649, 677-685, 699-702, 712-714, 514-524; A7:43, 51, 108, 109, 118-125, 131-162, 168, 178-187, 202-207, 257; A8:15-45; V2:1, 20, 63, 72-73, 92, 95, 130-138, 140, 164, 202-206, 296-309, 342; APP_LOCK :8, :43). All fit.
- UNRUN / COPIED marks: every cargo or rustup literal in the brief carries UNRUN, and every such figure in the AB carries COPIED or [DR]. Checked: TP, (T1) block, clippy pair, Y-1 command, (R), (F), (A) step 3, (G) form.

## (f) The second verdict's findings against the coordinator [V2:303-310]
1. Not a repair; re-attacked by (M). True.
2. Red rows carried; (R) and AB :26. True; still 0 rows (re-counted).
3. n-3: (A) step 1, A-e, RULED 7. True.
4. Dictated words: W-c and RULED 6. True.
5. Clippy pair `--lib` then `--all-targets` in `Q/tclip`; void rule asks for `Checking` in either log (brief :61, :75). True.
6. `od -A x -t x1z` replaced by `bytes.hex()` or `xxd -p` (brief :27). True.
7. (G) step 5 resolves the red script by union main-first, then builds and runs (brief :131). True.
8. F-F carried whole. True.

## (g) One machine, many seats
`ls /private/tmp | grep -c -i '^q3dl'` → 0; controls `^qdl2` 1 and `^dl6-` 1. `qdl*` names: `qdl-cf0e2be`, `qdl2-58ef160`, `qdl3d` (drafter), `qdl3r` (mine); none begins `q3dl`. `grep -l -i q3dl <bd>/2026-12-12_*.md` lists only this pair's five files (DRAFT ×2, FINAL ×2, notes); control `qdl2` 15 files. The pgrep pattern holds the literal `Q` path only. REPAIRED: `<lsw>` holds `it/` (the lane's app-test daemon folders) and `a8/scan/`, which the brief's exclusion list left open; added at :15.

## (h) Scope and rows
Every named file exists at X8: the six `dl_` files, `recovery_repro.rs`, `common/mod.rs`, `rr_support`, `apps/desktop/Cargo.toml`, the README, the app test file, the red script, `env.sh`, `build.rs`. The named red words exist. The paths `<lb>`, `<a6>`, `<a7>`, `<a8>`, `<qb2>`, `<v1>`, `<e2>`, `heavy_runs.sh` and `<lsw>` exist. Nothing asks for a write in `<wt>`, a push or a change on main; (G)'s merge is inside `Q/mg` with no remote.

## (i) Issue tokens (`tok.py`, on the FINALs at 20:33)
Brief: line 1 `<HH:MM>` 1, file 1, `@@LSREMOTE-LINE@@` 1, other `@@` 0. AFTER-BLIND: line 1 `<HH:MM>` 1, file 1, `@@LSREMOTE-LINE@@` 0, other `@@` 0.

## (j) Plain words, one client
A grep over both FINALs for the other client and owner names (`datasec|secuura|nexus|cardano|paperclip|kreiser|kamil`) found no file (control: `coagent` 28 lines in the brief). Only this project's paths appear.

## (k) Changes made (FINAL line : old text's first words : reason)
Brief:
1. :15 "never a file under a `target`…": added `it`, `scan` (lane scratch holds daemon key folders and scan output).
2. :16 "[READ] = read by this brief's drafter…": a second reader re-made them.
3. :34 "`/opt/homebrew/bin/node --version` (UNRUN)": it was run; [READ] `v26.8.1`.
4. :66 "Floors … 8 GiB on `/private/tmp`": now 10 GiB, with the reason; my 20:30 df added (Friday answer 5).
5. :114 "The run is long…": the three result words; `AL` control only when needed (answer 4).
6. :122 (A) step 4 "Report both results…": `Q/al` only when needed; what to do if it does not build.
7. :136 section 5 header: each result graded by itself; how the "none of" rows apply.
8. :144 X-a "…(i) or (ii)": lane-first forms excluded, so X-b can be reached.
9-14. :162-167 M-e to M-i rewritten (answer 1).
15. :169-173 R-b, R-c, R-d, R-e, R-f: graded by the alone result; count mismatch; `AL` build failure.
16. :178 F-c "graded by F-d or F-b": the second series' grading made explicit.
17. :196 G-b "`MH` unreadable…": the overlap with G-f removed.
18. :200 G-f "What was NOT checked.": a Note added (a never-cut cell unrun).
19. :205-210 verdict table: walked top down; NO GO first; the never-cut STOP row second.
20. :230 RULED 1 "About four hours": five (answer 6).
AFTER-BLIND:
1. :3 marks: the second reader's re-make noted.
2. :10 "(193 lines) … (243) … (221 and 221)": now 192 / 242 / 220 by `splitlines`.
3. :31 "its one hunk's old side (8 lines)": 7 lines, `-3447,7 +3447,7`.
4. :70 "rows M-f, M-f2": now M-f, M-f2, M-g, with a pointer to (xi).
5. :99 "rows M-f / M-f2 apply": both cases are named by `<a7>`.
6. :111 "The second check's brief: its verdict rule…": the drafter's finding, not `<v2>`'s.
7. :133 (xi) "PROPOSED by the drafter…": replaced by Friday's ruling, with the a7 and BACKLOG case lists.
8. :134 (xii) new: Friday's answers 2 to 6 recorded as rulings.

## Could not verify
- The cargo, rustup and test literals and their figures (not run, by rule).
- BACKLOG (c)'s "14 tests" against `<v1>` (not read).
- Whether the second verdict has a coordinator finding on the verdict rule: it does not (see (d)), so Friday's "(the second verdict's coordinator finding on this is the test)" rests on `<qb2>`:143 instead.

## Questions for Friday
1. R8 "work folder of at most 20 characters": the brief applies it to the folder NAME (12). The path is 25 bytes, the same form as the second pair. Confirm, or shorten to a path of 20 characters or fewer.
2. The verdict-table repair: NO GO is written even while another never-cut cell waits on an open STOP (the STOP is named in What was NOT checked). Confirm, or rule that the verdict waits.
