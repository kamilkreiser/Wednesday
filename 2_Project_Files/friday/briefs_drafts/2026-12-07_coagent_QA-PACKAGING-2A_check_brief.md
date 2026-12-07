From Friday, 2026-12-07. RULED. READ WHOLE FIRST. It holds NO answers. The drafter's readings, traps and findings on the order are in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_QA-PACKAGING-2A_AFTER-BLIND.md`, opened only after your blind list is in STATUS.

**Head** `f3900ec28af9ea481ef8123a842ca453dc4878d8` (filled by program) = the line above `READY FOR QA PACKAGING-2A` in the lane STATUS. **Fixed:** `BASE` = main `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1` (the branch point of `packaging-2a`).

From Friday. Project CoAgent; no client. You are a NEW seat **QA-PACKAGING-2A**, on Opus, no memory: ONE SHORT check of a small round (two Minors, two Notes). Aim: about one hour. You report in STATUS; you are answered only by a `<bd>/2026-12-07_coagent_QA-PACKAGING-2A_ADDENDUM*` file named in your pane.

**Names.** `<proj>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent`; `<repo>` = `<proj>/2_Project_Files`; `<rev>` = `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review`; `<bd>` = `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts`; `<ev1>` = `<rev>/gate_packaging_2_tests` (the PART 1 check's evidence; read and copy only); `Q` = `/private/tmp/qa-2a-<6 hex>` (25 bytes). Single-quote paths. [RAN] = the drafter ran it; UNRUN = never run. A failing literal: corrected ONCE, said in STATUS.

# Are PART 2a's four items done as ordered at `f3900ec28af9ea481ef8123a842ca453dc4878d8`, each new rule real, nothing outside two files changed? Nothing else.

**Read now, whole (the ORDERS):** `<bd>/2026-12-07_coagent_PACKAGING-2_ADDENDUM-3_part2a-minors.md`; `<bd>/2026-12-07_coagent_PACKAGING-2_ADDENDUM-4_second-reader-answers.md` (it WINS over ADDENDUM-3); `<bd>/2026-12-07_coagent_PACKAGING-2_ADDENDUM-3_second-reader_findings.md`; from `<rev>/gate_PACKAGING_2_verdict.md` sections R, K and "Findings against the lane"; the lane brief `<bd>/2026-12-07_coagent_PACKAGING-2_brief.md` sections 5 and RULED. Their words are their authors'; the code decides.

**Scope, CLOSED.** (i) Minor 1: a text rule pins the filter in `images_new`; control 10b applies K-4's exact edit (`<ev1>/K_diffs.txt:17-20`: `package-mac.sh:144` `case " $images_before " in *" $d "*) ;; *) echo "$d" ;; esac` → `echo "$d"`) and asserts its error names the filter. (ii) Minor 2 and the sixth row: no false closing line in any row below; a text rule pins the fix's shape, with its own red control. (iii) Note 3: exit 1, a `package-mac.sh` line naming what failed. (iv) Note 5, BOTH pins: `MAC_PIN` gains the Mac "differs" line (`package-mac.sh:104` at BASE), `WIN_PIN` the PC one (`package-windows.ps1:105` at BASE), each with its own red control. (v) Only the two files changed. **NOT:** Notes 4 and 6, PART 2, the PC, BACKLOG words (record only whether the MERGE-IN line is in the lane STATUS).

## The case table (the order's six rows, ADDENDUM-3 item 2 and ADDENDUM-4 ruling 5; Note 3's row, ruling 6; D-rows are the drafter's, graded per FOR FRIDAY)
Every row: a stand-in run at `f3900ec28af9ea481ef8123a842ca453dc4878d8` and at BASE (control), the build failing after the trap is set.
| # | Before the build, and during it | The order's outcome |
|---|---|---|
| 1 | nothing under the target; the build fails before any attach | no detach call; no false line |
| 2 | nothing under the target; the bundler's image attached, detach works (world `e`) | only it detached; lines say none of this build's is attached |
| 3 | as 2, but every detach of it fails | three tries, the last `-force`; lines name it still attached; never "no image … is attached" |
| 4 | a foreign image under the target and one outside it; the bundler's added (world `a`) | neither foreign image in any detach call; the bundler's detached; the foreign one named left alone |
| 5 | the recorded foreign image goes away during the build and the bundler's gets its `/dev/diskN` (world `b`) | no line says no image of this build is attached while it is; no false "left alone" |
| 6 | as 4, then every `hdiutil info` after the build call fails | lines say the check could not be made; never "no image … is attached" |
| N3 | the first `hdiutil info` fails (world `c`) | exit 1; a `package-mac.sh` line naming what failed; not exit 2 |
| D1 | the recorded image goes away, number not reused | no false line |
| D2 | rows 4 and 5 with a target folder holding a space (ruling 4, if the `image-path` shape) | as 4 and 5 |
| D3 | the pin's stand-in `cargo test` exits 1, then 0 with `pinned:` | refusal: exit 2, the "differs" line, no `stage-programs.sh` call; must-pass: the run goes on |

## 0. First acts
1. Verdict FIRST, one line `IN PROGRESS`: `<rev>/gate_PACKAGING_2A_verdict.md`; evidence `<rev>/gate_packaging_2a_tests/` (both absent [RAN `ls`]); logs copied as you go; `MANIFEST.sha256` last.
2. STATUS `<proj>/5_Project_History/STATUS_QA_PACKAGING_2A.md` (absent [RAN]); last line `IN PROGRESS: …`, `STOP Q<n>: …` or `VERDICT WRITTEN: <line 1>`; every 20 minutes.
3. 6 hex: `python3 -B -c 'import secrets; print(secrets.token_hex(3))'`.
4. Facts (`git --no-optional-locks -C '<repo>'`); one differs: `STOP Q1`. `ls-remote origin packaging-2a main`: `f3900ec28af9ea481ef8123a842ca453dc4878d8`, main = BASE (moved: say so); `merge-base --is-ancestor BASE f3900ec28af9ea481ef8123a842ca453dc4878d8` exits 0; `log --merges --oneline BASE..f3900ec28af9ea481ef8123a842ca453dc4878d8` empty; `log --format='%h %p %s' BASE..f3900ec28af9ea481ef8123a842ca453dc4878d8` and `diff --numstat BASE f3900ec28af9ea481ef8123a842ca453dc4878d8` quoted; the lane STATUS `<proj>/5_Project_History/STATUS_PACKAGING_2.md`'s last two non-empty lines `f3900ec28af9ea481ef8123a842ca453dc4878d8`, `READY FOR QA PACKAGING-2A` (nothing more of it now); real `hdiutil info` WHOLE to `hdiutil_0.txt` (any image listed is the owner's).

## 1. THE BLIND PART
**MAY read:** the orders; `git diff BASE f3900ec28af9ea481ef8123a842ca453dc4878d8 -- apps/desktop/scripts`; any file at BASE or `f3900ec28af9ea481ef8123a842ca453dc4878d8` outside `apps/desktop/src-tauri/tests/`; `<ev1>/l2world.sh`, `l2run.sh`, `K_diffs.txt`. **NOT:** the tests' diff, commit bodies, more lane STATUS, the AFTER-BLIND file.

Under STATUS `BLIND LIST 2A`, file:line at `f3900ec28af9ea481ef8123a842ca453dc4878d8`, with `date`:
- **(a)** The CLOSED list: Minor 1, Minor 2, the sixth row, Note 3, Note 5 (two pins), rulings 1-11 of ADDENDUM-4: what shows each done; the test or control you expect, or "stand-in run only".
- **(b)** The case table: for each row, what the script at `f3900ec28af9ea481ef8123a842ca453dc4878d8` detaches and prints, and its exit, by line.
- **(c)** The shape chosen for Minor 2: how records are kept and compared; every place word splitting still acts on a record.
- **(d)** At most six attacks (product broken, `pk_scripts` green), each with its run.
- `date` when done; next line, when you first open AFTER-BLIND.

## 2. Then read WHOLE
AFTER-BLIND (its rulings bind); the lane STATUS from `## ADDENDUM-3 (PART 2a)`; `git diff BASE f3900ec28af9ea481ef8123a842ca453dc4878d8`; commit bodies. Before any run: (a)-(c) against the lane's claims, each disagreement with its lines. **Your lists are the reference.**

## 3. Where you work
Only `Q`, STATUS, verdict, evidence. **Never `cd`.**
- `git init Q/gho`; `git -C Q/gho fetch '<repo>' packaging-2a` (UNRUN); `FETCH_HEAD` = `f3900ec28af9ea481ef8123a842ca453dc4878d8`. Test copies by `git -C Q/gho archive <sha> | tar -x -C Q/<d>`: `Q/h` (`f3900ec28af9ea481ef8123a842ca453dc4878d8`, never edited), `Q/r0` (BASE + `f3900ec28af9ea481ef8123a842ca453dc4878d8`'s `pk_scripts.rs`), `Q/k<n>` (mutants); `diff -r` of each against `Q/h` kept. Stand-in runs need a git work tree (PART 1 verdict C-1): `git clone -q Q/gho Q/c_h` then `git -C Q/c_h checkout -q f3900ec28af9ea481ef8123a842ca453dc4878d8`; `Q/c_b` at BASE; `Q/c_k4` = `Q/c_h` + K-4.
- Tools as PART 1: links `Q/tools/cargo/bin` → `<proj>/tools/cargo/bin`, `Q/tools/rustup` → `<proj>/tools/rustup`; `COAGENT_TOOLS=Q/tools`, `RUSTUP_TOOLCHAIN=1.100.0`, `TMPDIR=Q/tools/tmp`, `HOME=Q/home`; own EMPTY target per copy, outside `apps/desktop/`. **A run counts only if its log shows `Compiling coagent-app v0.0.1 (Q/<copy>/apps/desktop/src-tauri)`.**
- Stand-in: copy `<ev1>/l2world.sh` and `l2run.sh` to `Q/sa/` (sha256 first). `l2run.sh:6` names the PART 1 check's folder for `HOME` and `TMPDIR`: point both into `Q` before any run; every change to either file in STATUS first. New worlds for rows 1, 3, 6, D1, D2, D3 are yours. Before EVERY run: under the run's own environment, `/bin/bash -c '. <copy>/scripts/env.sh; command -v hdiutil'` prints the world's shim, else no run. Stand-in device numbers must not be any `/dev/diskN` in `hdiutil_0.txt`.
- Floors before each build: 8 GiB `/private/tmp`, 2 GiB `/Volumes/Laptop-DEV`, else `STOP Q-DISK`; `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` at 0-2.

## 4. What to check (CLOSED; TESTED / READ; seconds per run)
**S. Scope.** `git -C '<repo>' diff --name-only BASE...f3900ec28af9ea481ef8123a842ca453dc4878d8 | /usr/bin/grep -v -E '^apps/desktop/(scripts/package-mac\.sh|src-tauri/tests/pk_scripts\.rs)$'` prints nothing [RAN over `BASE...BASE`: 0]. Controls [RAN]: over `71a85fcd20933f31bb8830557518423290e6cbf9...BASE` it prints 5 names; `printf 'BACKLOG.md\n' |` the same grep prints `BACKLOG.md`.

**T. Tests.** `Q/h`: `cargo fmt --all --check`; `cargo clippy --all-targets --locked -- -D warnings`; `cargo test --manifest-path Q/h/apps/desktop/Cargo.toml --locked --test pk_scripts --test pk_identifier_one_place --test pk_nsis_hooks --test pk_expected_lists --test pk_bundler_pin --test pk_no_auto_merged_config --test as_web_view_rules -- --test-threads=1 --nocapture` (UNRUN at `f3900ec28af9ea481ef8123a842ca453dc4878d8`); every `red control … fired` line of `pk_scripts` quoted. **Red-proof:** `Q/r0` red, panic line quoted (a compile error is not red). Then mutants of `Q/h`, at most six, ONE edit each, red on the NEW rule's own assertion or "survives": **K-4** exactly as in Scope (i) (if that text is not at `f3900ec28af9ea481ef8123a842ca453dc4878d8`: as AFTER-BLIND's ruling 3 says); **K-5** the Mac "differs" `refuse` replaced by `:`; **K-6** the PC "differs" `Refuse` line replaced by `$null = 0`; **K-7** Note 3's new line removed; K-8, K-9 from your (d). Each unaffected test still green in each mutant log.

**R. Stand-in runs (no build).** Every row of the case table at `f3900ec28af9ea481ef8123a842ca453dc4878d8` and at BASE; K-4 in world `a` (`Q/c_k4`) must show the foreign image in a detach call, which proves the world can see the fault. Per run: exit, stderr whole, the shim's call log, state before and after. Real `hdiutil info` whole after the last run, against `hdiutil_0.txt`.

**W. Words.** Each comment added or changed in the two files (ruling 10), and each closing line the script prints: true / wider / false against your runs.

## 5. NO GO (CLOSED)
(A-1) a case-table row 1-6 or N3 not as ordered in your run at `f3900ec28af9ea481ef8123a842ca453dc4878d8`; (A-2) any run detaches an image of the before-record, or one outside the target; (A-3) a new rule or control not red on its own assertion when its defect is put back (K-4, K-5, K-6 surviving); (A-4) the suite red at `f3900ec28af9ea481ef8123a842ca453dc4878d8`; (A-5) scope: a path outside the two files, BACKLOG.md touched, a merge; (A-6) a real attach or detach by the lane in the round (its STATUS shows a run without the shim check); (A-7) a lane RAN claim contradicted by your run. Else Major, Minor, Note.

## 6. The verdict
Line 1 exactly `GO`, `GO WITH NOTES` or `NO GO`; line 2 `head f3900ec28af9ea481ef8123a842ca453dc4878d8`. Then BLUF (four points); facts; BLIND LIST 2A, times, comparison; S, T, R, W; findings against the lane (rating, file:line, reproduction, fix; NO GO = CLOSED fix list); against the coordinator apart; for the owner (three plain sentences); NOT CHECKED (a real failed build and real `hdiutil` output; the PC; Notes 4 and 6; the closed sets' limits).

## 7. Rules
- STOP: anything unsettled or forbidden, a literal failing after one correction: question in STATUS, `STOP Q<n>: …`; continue what does not depend on it. `Q1` once; `STOP Q<n> AGAIN` after an answer.
- Never: edit, commit, push, merge, fix; remove a file; run inside the lane's worktree, its build folder, `<ev1>` or another seat's folder; run a real `hdiutil` verb other than `info`; build the app or a disk image; open a window; start a model or session; install; touch the owner's home, `~/.claude` or Keychain; run a PC program.
- After a compaction: re-read this file, every addendum, STATUS whole (after the blind part, AFTER-BLIND too); say so.
- Done: `VERDICT WRITTEN: <line 1>` last in STATUS; `pgrep -fl qa-2a-<hex>` empty; `hdiutil info` against `hdiutil_0.txt`; `du -sh Q`.

## RULED BY THE COORDINATOR
Ruled by Friday (the coordinator) before launch. These bind the check from its first act.
- **Head filled.** Every head placeholder in this file and in the AFTER-BLIND file was replaced by program with `f3900ec28af9ea481ef8123a842ca453dc4878d8`: the line above `READY FOR QA PACKAGING-2A` in the lane STATUS, and what `git ls-remote origin packaging-2a` printed from Friday's seat in the same hour.
- **Ruling 1, real attaches: NONE.** The check makes NO build of the app or of a disk image, and runs no real `hdiutil` verb other than `info` (section 7 stands as written). This is tighter than the PART 1 check. What only a real failed build could show goes under NOT CHECKED.
- **Ruling 2, network.** Allowed: `git ls-remote origin` (section 0) and ONE `cargo fetch --locked` per manifest. Nothing else. A need for more is a `STOP Q`.
- **Ruling 9, bounds.** At most six mutants. One hour is the aim. Past two hours, what is left goes under NOT CHECKED with its reason and the check finishes without asking.
- **The other points** (3 to 8, 10, 11) are ruled in the AFTER-BLIND file's last section; they concern grading, so they are read there, after the blind list.
- **Disk.** Friday read 13 GiB available on `/private/tmp` shortly before launch (`df -g`). The 8 GiB floor of section 3 is real: read `df` before each build and `STOP Q-DISK` under it.
- The lane was NOT sent the drafter's findings against the order (it had finished); they are graded as section 4 and the AFTER-BLIND rulings say.
