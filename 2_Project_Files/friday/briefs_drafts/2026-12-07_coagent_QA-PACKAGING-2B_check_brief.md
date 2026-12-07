From Friday, 2026-12-07. RULED. READ WHOLE FIRST. It holds NO answers. The drafter's readings, proposed mutants and findings on the order are in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_QA-PACKAGING-2B_AFTER-BLIND.md`, opened only after your blind list is in STATUS.

**Head** `f7a9381fe2dd04451c3d476aaf9653a6baabd085` (filled by program) = the line above `READY FOR QA PACKAGING-2B` in the lane STATUS. **Fixed:** `BASE` = main `f3900ec28af9ea481ef8123a842ca453dc4878d8` (the branch point of `packaging-2b`).

Project CoAgent; no client. You are a NEW seat **QA-PACKAGING-2B**, on Opus, no memory: ONE SHORT check of a small round (four test pins, one closing line, words). Aim: about one hour after the blind part. You report in STATUS; you are answered only by a `<bd>/2026-12-07_coagent_QA-PACKAGING-2B_ADDENDUM*` file named in your pane.

**Names.** `<proj>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent`; `<repo>` = `<proj>/2_Project_Files`; `<rev>` = `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review`; `<bd>` = `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts`; `<ev2a>` = `<rev>/gate_packaging_2a_tests` (the 2a check's evidence; read and copy only); `Q` = `/private/tmp/qa-2b-<6 hex>` (25 bytes). Single-quote every path (they hold `!`). UNRUN = never run by the drafter. A failing literal: corrected ONCE, said in STATUS.

# Are PART 2b's five items done as ordered at `f7a9381fe2dd04451c3d476aaf9653a6baabd085`, each new rule real, nothing outside three files changed? Nothing else.

**Read now, whole (the ORDERS):** `<bd>/2026-12-07_coagent_PACKAGING-2_PART2b_brief.md` (its RULED BY THE COORDINATOR section binds); every `<bd>/2026-12-07_coagent_PACKAGING-2_ADDENDUM-*` file dated after it that names PART 2b; the lane brief `<bd>/2026-12-07_coagent_PACKAGING-2_brief.md` sections 5 and RULED; `<bd>/…PACKAGING-2_ADDENDUM-1_second-reader.md`; `<bd>/…PACKAGING-2_ADDENDUM-4_second-reader-answers.md` rulings 3, 4, 10; `<rev>/gate_PACKAGING_2A_verdict.md` "Findings against the lane" and "Against the coordinator". Their words are their authors'; the code decides.

**Scope, CLOSED.** Items 1-5 of the PART 2b brief: (1) the path-capture pin; (2) the skipped detach, its line and the case table; (3) the PC guard pin; (4) the `$CoAgentOwner` write forms; (5) the words (comments in the three files; MERGE-IN texts in the lane STATUS, as documents). Only `apps/desktop/scripts/package-mac.sh`, `apps/desktop/src-tauri/tests/pk_scripts.rs`, `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs` changed. **NOT:** section (c) of that brief, the PC, `hooks.nsh`'s delete arm, any build of the app or of an image.

## 0. First acts
1. Verdict FIRST, one line `IN PROGRESS`: `<rev>/gate_PACKAGING_2B_verdict.md`; evidence `<rev>/gate_packaging_2b_tests/` (both absent at drafting); logs copied as you go; `MANIFEST.sha256` last.
2. STATUS `<proj>/5_Project_History/STATUS_QA_PACKAGING_2B.md`; last line `IN PROGRESS: …`, `STOP Q<n>: …` or `VERDICT WRITTEN: <line 1>`; update every 20 minutes.
3. 6 hex: `python3 -B -c 'import secrets; print(secrets.token_hex(3))'`; make `Q`.
4. Facts (`git --no-optional-locks -C '<repo>'`); one differs: `STOP Q1`. `ls-remote origin packaging-2b main`: head `f7a9381fe2dd04451c3d476aaf9653a6baabd085`, main = BASE (moved: say so); `merge-base --is-ancestor BASE f7a9381fe2dd04451c3d476aaf9653a6baabd085` exits 0; `log --merges --oneline BASE..f7a9381fe2dd04451c3d476aaf9653a6baabd085` empty; `log --format='%h %p %s' BASE..f7a9381fe2dd04451c3d476aaf9653a6baabd085` and `diff --numstat BASE f7a9381fe2dd04451c3d476aaf9653a6baabd085` quoted; the lane STATUS `<proj>/5_Project_History/STATUS_PACKAGING_2.md`'s last two non-empty lines `f7a9381fe2dd04451c3d476aaf9653a6baabd085`, `READY FOR QA PACKAGING-2B` (nothing more of it now); real `hdiutil info` WHOLE to `hdiutil_0.txt` (any image listed is the owner's: never touch it).

## 1. THE BLIND PART (real work, not a formality)
The 2a check's blind part lasted about two minutes. This one is the check's spine: write it from the diff and the code, BEFORE any other file of this pair (AFTER-BLIND) and before the lane's account is opened. Expect 20 to 40 minutes. An entry without a file:line at `f7a9381fe2dd04451c3d476aaf9653a6baabd085` does not count.

**MAY read:** the orders above; `git diff BASE f7a9381fe2dd04451c3d476aaf9653a6baabd085` (all three files); any file at BASE or `f7a9381fe2dd04451c3d476aaf9653a6baabd085` by `git show`; `<ev2a>/l2world.sh`, `l2run.sh`, `K_diffs.txt`. **NOT:** commit bodies, the lane STATUS past the facts, the AFTER-BLIND file, the lane's build folder.

Under STATUS `BLIND LIST 2B`, with `date` at its start:
- **(a)** For each item 1-4: the rule added (file:line), where it sits in its `check()` (the rule before it and after it), its red control (file:line), and whether that control can reach the NEW rule's own assertion or an older rule fires first, by reading `check()`'s order. For item 5: each comment changed and the line it describes.
- **(b)** The case table: every row the PART 2b brief names (its six rows and the five unchanged ones), what the script at `f7a9381fe2dd04451c3d476aaf9653a6baabd085` and at BASE detaches and prints, and its exit, line by line, counting each `hdiutil info` call after the bundler.
- **(c)** Every place in `package-mac.sh` at `f7a9381fe2dd04451c3d476aaf9653a6baabd085` where a failure of `hdiutil info` is swallowed or word splitting acts on a record.
- **(d)** At most six attacks (product broken, the three tests green), each with its edit (file:line) and the run that shows it.
- `date` when done; on the next line, the `date` when you first open AFTER-BLIND.

## 2. Then read WHOLE
AFTER-BLIND (its rulings bind); the lane STATUS from `## PART 2b`; commit bodies. Before any run: (a)-(c) against the lane's claims, each disagreement with its lines. **Your lists are the reference.**

## 3. Where you work
Only `Q`, your STATUS, the verdict, the evidence folder. **Never `cd`.**
- `git init Q/gho`; `git -C Q/gho fetch '<repo>' packaging-2b` (UNRUN); `FETCH_HEAD` = `f7a9381fe2dd04451c3d476aaf9653a6baabd085`. Test copies by `git -C Q/gho archive <sha> | tar -x -C Q/<d>`: `Q/h` (`f7a9381fe2dd04451c3d476aaf9653a6baabd085`, never edited), `Q/r0` (BASE + `f7a9381fe2dd04451c3d476aaf9653a6baabd085`'s two test files), `Q/k<n>` (one mutant each); `diff -r` of each against `Q/h` kept. Stand-in runs need a git work tree: `git clone -q Q/gho Q/c_h` then `checkout -q f7a9381fe2dd04451c3d476aaf9653a6baabd085`; `Q/c_b` at BASE; `Q/c_k<n>` for a mutant you run in a world.
- Tools as the 2a check: links `Q/tools/cargo/bin` → `<proj>/tools/cargo/bin`, `Q/tools/rustup` → `<proj>/tools/rustup`; `COAGENT_TOOLS=Q/tools`, `RUSTUP_TOOLCHAIN=1.100.0`, `TMPDIR=Q/tools/tmp`, `HOME=Q/home`. **Each copy its own EMPTY target, outside `apps/desktop/`; a run counts only if its log shows `Compiling coagent-app v0.0.1 (Q/<copy>/apps/desktop/src-tauri)`.**
- **Stand-in only.** Copy `<ev2a>/l2world.sh` and `l2run.sh` to `Q/sa/` (sha256 first). `l2run.sh:4` names the 2a check's folder: point it at `Q` before any run; write every change to either file in STATUS first. Worlds the harness lacks are yours to add. Every row runs in its OWN world, at `f7a9381fe2dd04451c3d476aaf9653a6baabd085` and at BASE, with a target folder name holding a space. Before EVERY run, under the run's own environment, `/bin/bash -c '. <copy>/scripts/env.sh; command -v hdiutil'` prints the world's shim, else no run. Stand-in device numbers must not be any `/dev/diskN` in `hdiutil_0.txt`.
- **Disk.** Before each heavy step (any `cargo` build or test): `df -g /private/tmp` and `df -g /Volumes/Laptop-DEV`, quoted; floors 8 GiB and 2 GiB. Below either: `STOP Q-DISK` with both figures; delete nothing (your own targets included); continue only with stand-in runs and reading. Also `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh`, which must print 0-2.

## 4. What to check (CLOSED; TESTED / READ; seconds per run)
**S. Scope.** `git -C '<repo>' diff --name-only BASE...f7a9381fe2dd04451c3d476aaf9653a6baabd085` quoted whole (expected: the three paths), then the same piped into `/usr/bin/grep -v -E '^apps/desktop/(scripts/package-mac\.sh|src-tauri/tests/pk_(scripts|nsis_hooks)\.rs)$'`, which must print nothing. Controls: `printf 'apps/desktop/src-tauri/windows/hooks.nsh\n' |` the same grep prints it; over `71a85fcd20933f31bb8830557518423290e6cbf9...BASE` it prints 4 names (the drafter ran it with read verbs).

**T. Tests.** `Q/h`: `cargo fmt --all --check`; `cargo clippy --all-targets --locked -- -D warnings`; `cargo test --manifest-path Q/h/apps/desktop/Cargo.toml --locked --test pk_scripts --test pk_nsis_hooks --test pk_identifier_one_place --test pk_expected_lists --test pk_bundler_pin --test pk_no_auto_merged_config --test as_web_view_rules -- --test-threads=1 --nocapture` (UNRUN); every `red control … fired` line of both test files quoted, per test. **Red-proof:** `Q/r0` red, panic line quoted (a compile error is not red). Then mutants of `Q/h`, at most six, ONE edit each, each red on the NEW rule's OWN assertion (quote it) or "survives": at least one per item 1-4. Each unaffected test still green in each mutant log.

**R. Stand-in runs (no build).** Every row as in section 3, at `f7a9381fe2dd04451c3d476aaf9653a6baabd085` and at BASE; per run: exit, stderr whole, the shim's call log, state before and after. One mutant of item 2's change run in the world that shows it. Real `hdiutil info` whole after the last run, against `hdiutil_0.txt`.

**W. Words.** Each comment added or changed in the three files, and each closing line the script prints: true / wider / false against your runs. The MERGE-IN lines of item 5b-c and the C-4 text (5d) read as documents against `f7a9381fe2dd04451c3d476aaf9653a6baabd085`; record whether each is in the lane STATUS, appended and not rewritten.

## 5. NO GO (CLOSED)
(A-1) a row of the PART 2b case table not as ordered in your run at `f7a9381fe2dd04451c3d476aaf9653a6baabd085`; (A-2) any run detaches an image of the before-record or one outside the target; (A-3) a new rule or red control (items 1-4) not red on its own assertion when its defect is put back; (A-4) a test red at `f7a9381fe2dd04451c3d476aaf9653a6baabd085`; (A-5) scope: a path outside the three files, `hooks.nsh` or `package-windows.ps1` changed, a README or BACKLOG word committed, a merge; (A-6) a real attach or detach by the lane in the round (its STATUS shows a stand-in run without the shim check); (A-7) a lane RAN claim contradicted by your run. Else Major, Minor, Note.

## 6. The verdict
`<rev>/gate_PACKAGING_2B_verdict.md`. Line 1 exactly the bare word `GO`, `GO WITH NOTES` or `NO GO`; line 2 `head f7a9381fe2dd04451c3d476aaf9653a6baabd085`. Then BLUF (four points); facts; BLIND LIST 2B with both times and the comparison; S, T, R, W; findings against the lane (rating, file:line, reproduction, fix; NO GO = a CLOSED fix list); against the coordinator apart; for the owner (three plain sentences); NOT CHECKED.

## 7. Rules
- STOP: anything unsettled or forbidden, a literal failing after one correction: the question in STATUS, `STOP Q<n>: …`; continue what does not depend on it. `Q1` once; `STOP Q<n> AGAIN` after an answer.
- Never: edit, commit, push, merge, fix; remove a file; run inside the lane's worktree, its build folder `/private/tmp/p2-b22025`, `<ev2a>` or another seat's folder; run a real `hdiutil` verb other than `info`; build the app or a disk image; open a window; start a model or session; install; touch the owner's home, `~/.claude` or Keychain; run a PC program.
- After a compaction: re-read this file, every addendum, your STATUS whole (after the blind part, AFTER-BLIND too); say so.
- Done: `VERDICT WRITTEN: <line 1>` last in STATUS; `pgrep -fl qa-2b-<hex>` empty; real `hdiutil info` against `hdiutil_0.txt`; `du -sh Q`.

## FOR FRIDAY TO RULE (process points; substance is in AFTER-BLIND)
1. **Real attaches: none.** No build of the app or of an image; no real `hdiutil` verb but `info` (as 2a). Drafter: yes.
2. **Network:** `git ls-remote origin` (section 0) and ONE `cargo fetch --locked` per manifest; nothing else. Drafter: yes.
3. **Bounds:** six mutants; one hour the aim after the blind part; past two hours, what is left goes under NOT CHECKED and the check finishes without asking. Drafter: yes.
4. **Build profile for `Q/r0` and the mutants:** `CARGO_PROFILE_DEV_DEBUG=0 CARGO_INCREMENTAL=0` allowed (the 2a check used it to stay above the floor); the head's tests in the default profile. Drafter: allow.
5. **The suite:** the seven named tests (as 2a), not the lane's whole suite with its 88 control lines. Drafter: named tests; the lane's own count is checked against its log only.
6. **The blind part's floor:** a BLIND LIST 2B that lacks (a) for any item or (b) for any row is a process finding against the check itself, written in the verdict. Drafter: yes.

## RULED BY THE COORDINATOR
Ruled by Friday (the coordinator) before launch. These bind the check from its first act.
- **Head filled.** Every head placeholder in this file and in the AFTER-BLIND file was replaced by program with `f7a9381fe2dd04451c3d476aaf9653a6baabd085`: the line above `READY FOR QA PACKAGING-2B` in the lane STATUS, and what `git ls-remote origin packaging-2b main` printed from Friday's seat in the same hour (main was BASE then).
- **One more ORDER to read now, by its exact name** (the pattern in "Read now" does not match it): `<bd>/2026-12-07_coagent_PACKAGING-2_PART2b_ADDENDUM-1_second-reader.md`. It was sent to the lane during the round: three lines of the lane brief settled by name and six corrections. It binds the lane as an order. It is NOT the second reader's findings file, which you do not open before AFTER-BLIND names it.
- **Points 1 to 6 above: each RULED as the drafter proposes.** 1: no build of the app or of an image, no real `hdiutil` verb but `info`. 2: network is `git ls-remote origin` and ONE `cargo fetch --locked` per manifest; a need for more is a `STOP Q`. 3: at most six mutants; one hour the aim after the blind part; past two hours what is left goes under NOT CHECKED with its reason and the check finishes without asking. 4: the lean profile is allowed for `Q/r0` and the mutants; the head's tests run in the default profile. 5: the seven named tests; the lane's count of control lines is checked against its own log only. 6: a blind list lacking (a) for an item or (b) for a row is a process finding against the check, written in the verdict.
- **Section 4 S, read by Friday with read verbs before launch** (hers, for you to repeat, not to rely on): the unfiltered list printed the three paths, the filter printed nothing, the control printed its line, the ancestor test exited 0 and no merge was listed.
- **Disk.** Friday read 75 GiB available on the /private/tmp volume before launch (`df -g`). Both floors of section 3 stand. You delete nothing.
- **Substance** is ruled in the AFTER-BLIND file's section RULED BY THE COORDINATOR ON SUBSTANCE, read there, after the blind list.
