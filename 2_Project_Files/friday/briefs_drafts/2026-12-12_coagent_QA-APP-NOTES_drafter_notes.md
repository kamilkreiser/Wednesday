# QA-APP-NOTES check pair: drafter's notes (2026-12-12, 12:19 to 12:45 AEDT)

Files written (the only three):
- `2026-12-12_coagent_QA-APP-NOTES_check_brief_DRAFT.md` (the brief)
- `2026-12-12_coagent_QA-APP-NOTES_AFTER-BLIND_DRAFT.md` (opened by the check only after its blind list)
- this file

The brief names the issued files without `_DRAFT` (`…_check_brief.md`, `…_AFTER-BLIND.md`): Friday renames on issue, or corrects the two paths in the brief's first line and in the AFTER-BLIND's first line. Tokens: `@@LSREMOTE-LINE@@` once in the brief, none in the AFTER-BLIND; `<HH:MM>` once in each file (the model pair's FINAL files hold it once each) [RAN `grep -o -c`].

## What I read
- Whole: the model pair (`…_QA-DAEMON-LEFTOVERS-2_check_brief.md`, 175 lines, in two reads; `…_AFTER-BLIND.md`, 112 lines); the lane brief in its `_READ-ONCE` copy (314 lines, two reads); ADDENDUM-1 (334 lines); ADDENDUM-2 (70 lines); the ADDENDUM-2 Q1 decision note (16 lines); the lane's STATUS (`STATUS_APP_NOTES.md`, 239 lines).
- At `H` by `git show` / `git diff`: the whole diff of `launch/plan.rs`, `launch/mod.rs`, `launch/words.rs`, `launch/find_mac.rs`, `launch/version.rs`, `service/mod.rs`, `service/uninstall.rs`, `service/state.rs`, `service/daemon.rs`, `ui/claude.js`, `README.md`, `tests/ln_mac_start_standin.rs`, `tests/ln_support/mod.rs`; `service/workfolder.rs` whole; `tests/sv_end_restart.rs:1-250`; `tests/ln_program_folder.rs` whole; the headers of `tests/sv_uninstall_data.rs`, `tests/sv_work_folder.rs`, `tests/ln_mac_names.rs`; `service/mod.rs:70-90`, `:620-745`, `:1430-1580`; `daemon.rs:138-165`; `plugin/checks.rs:235-290`; `launch/mod.rs:905-935`; the README test block (`:110-131`).
- Commands run (all read verbs, `ls`, `df`, `sysctl`, `date`, Python over `git show`): listed under each [RAN] in the two files. One `ls-remote` (12:19:29).
- The model pair's FINAL and candidate drafts only by `grep` for the token forms (`@@…@@`, `sent \`…\``), to learn the sent-time token: no other text of them read.

## What I did NOT read
- The issued lane brief `2026-12-11_coagent_APP-NOTES_brief.md` (I read its `_READ-ONCE` copy; the brief tells the check that the issued one binds if they differ).
- The lane's second-reader files, its `_DRAFT`, `_UNREAD-BY-FRIDAY` and drafter-notes files, `_scratch_APP-NOTES_cited_files.txt`.
- The bodies of most new test files (see the AFTER-BLIND's NOT READ list); the `BACKLOG.md` lines appended; the commit messages of `M..H`; `<lsw>` (`/private/tmp/an-17c0bd`, listed only).
- The tauri single-instance plugin's source (its folder exists [RAN `ls`]; the README's socket-name sentence is left for the check).
- I did not count the AFTER-BLIND's mutant anchors (they are named by text; the check counts them).

## Procedure rules and their outcomes (each outcome has exactly one sentence that applies)
| rule | outcomes the check can reach | the one sentence that applies |
|---|---|---|
| Section 0 ls-remote | `app-notes` = `H` and `main` = `M` / `app-notes` ≠ `H` / `main` ≠ `M` / command fails once / fails twice | go on / `STOP Q1` / write `MN`, RULED 4 / once more / `STOP Q1` with the error line |
| Section 0 ancestry | `M H` 0 and `H M` non-0 / `M H` non-0 / `H M` 0 / a two-parent commit in `M..H` | go on / `STOP Q1` / `STOP Q1` ("main already holds the lane") / `STOP Q1` |
| Prefix check | 0 then 1 after `mkdir` / non-0 before / other than 1 after | go on / `STOP Q1` / `STOP Q1` |
| TP | both halves and the control as named / any other | go on / `STOP Q6`, build nothing |
| Void (section 4 result 1) | not void / void once / void twice in the same place | grade by the cell / fix once and run again / `STOP Q2` |
| Edit does not apply (result 3) | applies / fails, then applies after one correction / still fails, AFTER-BLIND's mutant / still fails, own mutant | run / run, said in STATUS / `STOP Q2` / UNRUN, choose another within 3 |
| Timing re-run (result 6) | red could be timing, green alone / red again alone / red not timing-shaped | Note (T1 (e)) or the second run graded / graded on the second run / graded at once |
| Slot rule | load < 8 twice / ≥ 8 on either read | start / wait, re-read every 5 min, waits written |
| Light-run slip | no `Compiling` line / a `Compiling` line | light / slot slip Note, result counts |
| Floors | above both / under one | go on / `STOP Q-DISK` |
| Instrument control | fires / misses | cell graded / cell VOID, `STOP Q5` |
| Comparer rule wrong | first fault / second fault in same rule | correct once with control / `STOP Q3` |
| Mutant grading (RULED 2) | a / b / b2 / c / d / e / f / g | the first that applies, each one sentence (no outcome falls through: a green on the lane's claimed control is (c); a green on own mutant is (e), (f) or (g) by where the branch is and whether an input moves it; equivalence is (d)) |
| Probe grading (RULED 5) | control misses / name leak or keep fails or command runs / refusal missing or wrong words / panel OK file refuses / panel refuses file runs / class answered wrong (run or read) / none | a / b / c / d / e / f / g, first that applies |
| (T1) grades | a0 / STEP fails otherwise / a / b / c / d / e / f / g (pin red at H, green at M) / h | as written, first that applies; (g) comes after (c), so a pin red at `H` and green at `M` is already N3 by (c) and (g) only names the pin (no double count) |
| (G) step 2 | `MG` = `M` / `MG` not a commit or not after `M` / lane already in `MG` / else | build nothing / no merged tree, Note / nothing more / steps 3-5 |
| (G) merge | clean / only `BACKLOG.md` / any other conflict | build and test / resolve by program, then build and test / report hunks, no build |
| M4-style case row | disk case-insensitive / case-sensitive | row runs / row SKIPPED, said so |
| N9 locale row | `locale -a` lists `en_US.UTF-8` / not | row runs / row SKIPPED, said so |
| Shell passes a planted name | passes / does not | the row counts as proof / "not passed by this shell", never proof |
| Planted `[` function | this `/bin/sh` takes it from the environment / does not | the row runs as proof / said so, the row is not proof |
| node | `--version` prints / prints nothing or fails | go on / `STOP Q8` |
| Time | inside ~4 h / past it | go on / write what is left and go on, cut only in RULED 1's order |

One overlap I could not remove without a ruling: (T1) (c) and (g) both catch "a pinning test red at `H`, green at `M`". I ordered (g) after (c) and wrote that (g) names the pin; Friday may prefer to drop (g).

## QUESTIONS FOR FRIDAY (each with my recommended answer)
1. **Time bound.** The model check had four and a half hours with an F-F series of 20 runs. This check has no such series but builds the Tauri app workspace from empty in every tree: `Q/h`, `Q/b`, `Q/pf`, four re-made mutants and one to three of the check's own (seven to nine app builds). **Recommend: about four hours, waits not counted, with RULED 1's cut order** (own extra mutants first, then the base suite unless `H` is red, then the NFC/NFD and case rows, then the `--nocapture` run). If Friday wants fewer builds, the next cut is one of the four re-made mutants (X-W1 first: the lane's own row names it most plainly).
2. **The owner at the Mac.** `<a1>` section 5 orders ONE real launch with the owner after the check. It needs the owner's own session, a real Terminal window and his real home. **Recommend: ruled OUT of this run** (the brief says so, and names it as a LANDING CONDITION in every verdict but NO GO, RULED 8), with the check's verdict carrying `<a1>` section 5's list for the coordinator to arrange the sitting.
3. **Windows-only parts.** The pinned toolchain DOES hold the std for `x86_64-pc-windows-msvc` [RAN `ls lib/rustlib`], so a `cargo check --target x86_64-pc-windows-msvc` of the app might be possible; whether Tauri's build scripts pass for that target offline on this Mac is unknown, and a failure would be hard to read. **Recommend: graded by reading only in this run** (RULED 9: each added `cfg(windows)` / `cfg(not(unix))` line, `pc_plan`'s refusal, which the Mac suite runs anyway, and R9's two lines; a wrong line is a Major, never a NO GO). A cross-target check could be a later, separate step.
4. **The check's own probe file in a copy of `H`** (cells (L) and (F)). The probe adds ONE test file of the check's own (`zz_qa_emit.rs`) in an archive copy `Q/pf`, built in its own target, to call the product's own `mac_script`, `workfolder::refused` and `work_folder_part_of`. It edits nothing of the project and no file of `H`. **Recommend: allow it** (the model's probes ran product binaries; this product's logic is a library, so a copy with one added test file is the smallest way to reach it). The alternative is to grade (L) and (F) only through the lane's own tests, which is what the lane already did.
5. **Mutants re-made from the lane's claims, graded NO GO when not killed (RULED 2 (c)).** The lane ran its 15 red controls in copies at `ed23a92`, not at `H` [S :159, :230]. I chose four to re-make at `H` (S1's arm, U1 (i), B1, W1's starts). **Recommend: keep (c) as NO GO (N2)**, as the model did for the first check's mutants: a claimed red control that does not fire at `H` means a property the lane says is guarded is not.
6. **Y-NR as the mandatory mutant** (the held-relay leg of the uninstall data step, which no row reaches). It may turn out EQUIVALENT (a held relay may be impossible once step 2 refuses a live session). **Recommend: keep it mandatory**; an EQUIVALENT result is a Note, a survivor no input moves is a Major (RULED 2 (f)) with a finding against the order, which named the leg (`<lb>` U1 (ii)).
7. **The base suite at `M`** (`Q/b`). It costs one more app build. **Recommend: run it** (it is the only way the check can say a red at `H` is the lane's), cuttable only when `H` is fully green, said.
8. **`COAGENT_TEST_NODE`.** The check sets it to `/opt/homebrew/bin/node` (a link to `node` 26.8.1, the one the lane used [S :21]). **Recommend: yes**; the alternative (leave `node` to the `PATH`) depends on a `PATH` the check's start form does not fix.
9. **The lane's brief copy.** I read `…_brief_READ-ONCE.md`; the brief tells the check `…_brief.md` binds if they differ. **Recommend: Friday confirms the two are the same text before issue** (I did not compare them).
10. **The WIZARD sentences and `~/Library/LaunchAgents`.** Two coordinator-side points are seeded in the AFTER-BLIND section 6 (the two WIZARD sentences untrue for a refused folder; class (3)'s stated reason not refused itself). **Recommend: leave them as seeded findings against the coordinator**, not grounds for NO GO.
11. **`D` and `Z` as control ranges.** The brief uses `D..Z` (the lane brief's own control, which prints 25 names [RAN]) for the scope filter's control and `D..M` for the forbidden filter's. **Recommend: keep**; both are commits in the clone [RAN].

## Three places I think a check is most likely to find a real defect
1. W3 (`program_folder`): it never compares the record's pid with the program that answers, and the test support now plants a matching record for every older `ln_` row.
2. B1 against the launch file: the panel uses `realpath`, the file `cd -P` + `/bin/pwd -P`; any spelling where they disagree (NFC/NFD, case, firmlinks, `/System/Volumes/Data`) locks the owner out at every start.
3. The work-folder rule's edges (`service/workfolder.rs:111-124`, `:150-177`): the data disk's second chain, `HOME` unset or empty (the home and `~/.claude` classes skipped), a relative `CLAUDE_CONFIG_DIR`; and, beside it, the uninstall data step's held-relay leg, which no row reaches (mutant Y-NR).
