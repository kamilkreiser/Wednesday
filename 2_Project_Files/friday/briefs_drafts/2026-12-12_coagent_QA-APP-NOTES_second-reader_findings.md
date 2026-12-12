# QA-APP-NOTES check pair: second reader's findings (2026-12-12, 12:30 to 13:05 AEDT, a network cut about 12:46 to 12:55)

Files written: `…_check_brief_FINAL.md` (163 lines, written whole before the cut and checked after it: it ends on RULED item 9, so it was not re-written), `…_AFTER-BLIND_FINAL.md`, this file. The DRAFT files were not edited.

## Findings, ranked (draft line → what was wrong → what changed)

### Major
1. **Brief (F), draft :100: a wrong expected answer.** The table said "`/private/tmp` … (accepted)". With the throwaway home under `Q` (`/private/tmp/qapn-6c2db79/home`), `/private/tmp` is ABOVE the home, so class (2) refuses it (`workfolder.rs:156-158` `AboveHome` at `H`). A seat that followed the brief would grade a false N2 by RULED 5 (f). Fixed: no expected answers in the brief; the seat writes its own from the orders; the table lists "each folder above it up to `/` (`Q` and `/private/tmp` among them)" and "an ordinary folder of yours under `Q` that is neither inside nor above any folder named". RULED 5 now says the yardstick is the orders' words, never the seat's expectation.
2. **Brief section 4 result 1, draft :77: a void trap.** "a test that says it did not run for want of … `COAGENT_TEST_SCRATCH`". `pr_make_plugin_live` prints `NOT RUN (set COAGENT_TEST_MAKE_PLUGIN=1 and COAGENT_TEST_SCRATCH)` (`tests/pr_make_plugin_live.rs:57` at `H`), at `M` and `H` alike (lane STATUS :108). So every suite run would be VOID twice, then `STOP Q2`. Fixed: a run is void only when the line names nothing but what the seat was told to set. New section 3 bullet: never set `COAGENT_TEST_MAKE_PLUGIN` or `COAGENT_TEST_PC_CONSOLE`. Those two lines are reported, not voided.
3. **Brief (T1), draft :95-96: an outcome with no sentence.** Grade (c) needs "a test red again alone", but nothing ordered a re-run except result 6, which covers only reds that could be timing. A plain assertion red at `H` fell through to (h), "no finding". Fixed: "Every test red at `H` is run again alone (`--exact`), whatever its cause" (the model has the same sentence).
4. **Brief section 0, draft :30: two sentences for one outcome.** `MN` not in the clone was `STOP Q1` there, while (G) step 2 makes the same thing (`MG` not a commit) a Note. Other lanes may land on `main` during the check, and the seat cannot fetch. That would halt the whole check for nothing. Fixed: `MN` missing is written down, not a STOP; (G) step 2 rules what follows.
5. **Leaks in the blind list, draft :41, :42, :43, :46.** Four items carried the drafter's readings into the brief:
   - (1) "a timing window in the front the test puts at the socket";
   - (2) "which leg of condition (ii) no row reaches" (= Y-NR);
   - (3) "what the data disk's second spelling adds" (= `holders`);
   - (6) "the record's pid, the record's age" and "what `write_record` does to every older `ln_` row" (= the AFTER-BLIND's suspect 1).

   Fixed: each is now a neutral question (for each leg, the row that reaches it or none; how each class treats one folder by two spellings; what is compared, what is left uncompared, and who wrote the record each test reads). Also dropped: "rows a to d" (taken from the lane's account) and "`words.rs`' three new constants" (a count).
6. **AFTER-BLIND mutant X-B1, draft :61: does not compile.** "its first line after `if os != Os::Mac { return None; }` becomes `return None;`". That replaces `let tail = …`, and `tail` is still used below, so the result is `STOP Q2` on a mutant Friday named. Fixed: an inserted line with an exact anchor, counted 1 at `H` (Python). There is no `deny(warnings)` in the crate (`lib.rs:7` forbids only `unsafe_code`) and no `.cargo/` config, so unreachable code is only a warning.
7. **Brief (N), draft :116: a false NO GO.** "the drive and workspace path parts" would make `Volumes` a needle. The product adds `/System/Volumes/Data` lines by design (lane STATUS :222: 8 hits). Fixed: a needle is a name, never a common word or a macOS system folder name; the drive's own name and the workspace's own folder names only.
8. **Brief (L), draft :98: inputs the seat could not read.** "QA-LAUNCH-3's rows x2 … lc2 as `<a1>` lists them". `<a1>` gives only their outcomes. The rows are in `<rev>/gate_LAUNCH_3_verdict.md:40-48`, which is not on the read list, and x8 there names an "E1" that the verdict never defines. Fixed: the eight rows are written out in the brief (inputs only; the outcomes are the orders').

### Minor
9. The `Q/x<n>` copy names did not map to the named mutants (X-S1 …). Fixed: `Q/x1`-`Q/x4` in the AFTER-BLIND's order, Y-NR in `Q/y1`, scratch `Q/i<n>`; the mapping is written in both files.
10. Undefined or wrong names:
    - `<CoAgent>` was undefined: now in Names.
    - "`<a1>` C3" (items (6) and (I)) is `<lb>`'s C3: corrected.
    - "`<a1>` C-2, the coordinator's C1 and C2" now reads "`<lb>` C1 and C2".
    - (I)'s bare "F" was undefined: now "its section 3 Scratch sentence and its source scan", and `<lb>` C1 to C4 were added.
11. The forbidden list held `tests/sv_support/`, which `<lb>` section 3 makes OWNED, and left out `<src>/windows/**` (FORBIDDEN but for R9's line). Fixed both. No effect at this head: `sv_support` is untouched, and so is every other `windows/` file.
12. "Protected items byte-equal" against "`NEVER_PASS`'s doc lines" allowed to change: the extraction is now named, from the `pub` line to the item's end with its doc lines excluded. I re-derived this: all 7 items are equal, and the `MAC_REMOVE` control differs.
13. (I) "N2 only where a run of yours shows the property broken" could count one break twice. Fixed: (I) adds no NO GO reason; the cell that ran it grades it.
14. (T1) (g) duplicated (c) for a pin red at `H` and green at `M`. (g) was reached only when (c) did not apply, which never happens for that case once every red is re-run (item 3). Removed, per Friday's ruling: (c) now names the pin and adds no count. (T1)'s last grade is now (g) "none".
15. `node`: per ruling 8 it is now a section 0 fact before any build: `ls -l`, then `--version` must print a line beginning `v`, else `STOP Q8`. RULED 3 repeats it.
16. A seat's own probe file that did not compile had no sentence. Added to result 3: it is the seat's instrument, corrected as needed, never a finding.
17. A SKIPPED or "not passed by this shell" probe row had no grade. Added RULED 5 (a2): not graded; What was NOT checked.
18. The (F) "panel answer" was undefined. `work_folder_part_of` applies no class rule (`launch/mod.rs:380`); the panel is the class rule, then the real-path rule. Now defined that way. The `env` closure answers only throwaway values.
19. Shell traps (commission F) were absent. Added one bullet: bash 3.2, zsh glob abort, no exit code after a pipe, no `sleep`, no heredoc, banned words in names, a hook refusal is an answer. The slot reads and the 15 s kill wait are now "a later command, by `date`".
20. `cd`. The draft's working-folder rule and the README's "from the repository root" needed `cd`; this machine's hook refuses `cd` (the second reader met the refusal). Fixed: absolute `--manifest-path` everywhere, Python `cwd=` for a program that needs a folder, no `cd` ever.
21. (G) step 4 lacked the model's "No two folders under `Q` may differ only in letter case". It is now in section 3's Trees. `Q/b`'s and `Q/ga`'s `COAGENT_TEST_BIN_DIR` are made explicit (`tbr`, `tgar`).
22. RULED 2 (e) needed an input built in a mutant copy, which the copy-equality void rule forbade. Its form is now given ((M): `Q/y<n>p`).
23. RULED 2 (d) against (f): (d) needed "shown by reading"; (f) now says "and (d) was not shown".
24. If (T1) at `M` is cut, (T1) (f)'s list comparison has no input. Added a fallback by program over the diff's removed `fn` lines.
25. The RULED header said "DRAFT: these become binding…" and pointed at the drafter's notes. It now reads as issued.
26. AFTER-BLIND citations corrected:
    - `write_record` is called from `Setup::write_settings()` (`ln_support/mod.rs:268`), not `settings()`;
    - `real_path_refusal` is `:345-370`; `program_folder` `:471-492`; `folder_items` `:458-464`;
    - `sv_end_restart.rs` red-control doc `:22-23`.

    X-U1 and X-S1 now carry exact anchors (each counted 1). The protected items and the drafter's NOT-measured byte-equality are now measured, marked [SR].

## Outcome table (every procedural rule of the FINAL brief, one sentence each)
| rule | outcome | the one sentence |
|---|---|---|
| §0 ls-remote | app-notes = H, main = M / app-notes ≠ H / main ≠ M / fails once / fails twice | go on / STOP Q1 / MN, RULED 4 / once more / STOP Q1 |
| §0 cat-file | H, M, D, Z commits / one missing / MN not in clone | go on / STOP Q1 / written, (G) step 2 |
| §0 ancestry | M⊂H 0 and H⊂M ≠0 / M⊂H ≠0 / H⊂M 0 / two-parent commit | go on / STOP Q1 / STOP Q1 / STOP Q1 |
| §0 `<ls>` tail | H then READY / other | go on / STOP Q1 |
| §0 prefix | 0 then 1 / other | go on / STOP Q1 |
| §0 node | `v` line / nothing, other, fails / `v` not 26.8.1 | go on / STOP Q8 / written |
| §0 TP | both halves and control / other | go on / STOP Q6 |
| socket bound | ≤103 / over | go on / STOP Q1 |
| floors | above / under | go on / STOP Q-DISK |
| slot | <8 twice / ≥8 | start / wait, re-read |
| result 1 void | not void / void once / twice; NOT RUN line naming an unset variable | grade / fix and re-run / STOP Q2; not void, (T1) reports it |
| result 2 | moved HOME/TMPDIR build fail | STOP Q4 |
| result 3 | applies / fixed once / AFTER-BLIND edit still fails / own edit still fails / own probe fails | run / run / STOP Q2 / UNRUN / correct, no finding |
| result 4 | control missed | cell VOID, STOP Q5 |
| result 6 | red could be timing | re-run alone, second graded |
| light-run slip | Compiling line | Note, result counts |
| leftover process | found | STATUS, kill by pid, Minor |
| (T1) | a0 / STEP other / a / b / c / d / e / f / g | N3 / STOP Q8 / N3 / Note / N3 (pin named) / Note / Note / N3 or Note / none |
| (T1) at M cut | H fully green | figures quoted as the lane's; removals by diff |
| (L)/(F) RULED 5 | a / a2 / b / c / d / e / f / g | VOID / not graded / N2 / N2 or Major / N2 / Note / N2 or Major / none |
| (M) RULED 2 | a / b / b2 / c / d / e / f / g | killed / Note / STOP Q8 / N2 / Note / N2 / Major / Note |
| (I) | not done binding / differently, no reason / with reason | Major / Minor / Note (no NO GO of its own) |
| (W) RULED 6 | a-f | N4 / Major / Minor / Note / Note / none |
| (G) step 1 | fails twice | NOT checked |
| (G) step 2 | MG = M / not commit or not after M / H in MG / else | build nothing / Note / nothing more / steps 3-5 |
| (G) tree proof | differs | STOP Q1 |
| (G) merge | clean / BACKLOG only / other | build, test / resolve, build, test / hunks, no build (RULED 8 Major) |
| (N) | hit / trailer only | N5 / listed |
| caps | past cap | Major "over the cap" |
| time | past ~4 h | write what is left, go on, RULED 1 cuts |
| comparer fault | first / second | correct once with control / STOP Q3 |
| dialog | appears | STOP Q7 |
| hook refusal | any | STATUS; STOP Q8 if the act is needed |

The drafter's table was checked row by row. Its rows hold, but for: "Void" (item 2 above); the (T1) row (items 3 and 14); and the cat-file row (item 4).

## Figures re-derived (git read verbs, `ls`, `df`, `sysctl`, `date`, Python over `git show`; 12:36-12:55)
- **Commits.** `cat-file -t` gives `commit` for H, M, D, Z. Ancestry: M⊂H 0, H⊂M 1, D⊂Z 0, D⊂M 0. `M..H` holds 15 commits, one parent each, dated 11:39:36-12:08:09 +1100; first `dd712a4` (parent M), last H (parent `9012b6e`).
- **Diff.** `diff --numstat M H`: 35 paths, 3066 insertions, 205 deletions; 8 new files with the counts the AFTER-BLIND gives.
- **Scope.** The scope filter of `<lb>` §3 prints 0 over M H and 25 over D Z (D...Z: 27 names either way). Over D M it prints 57.
- **Root crates.** `diff --name-only M H -- crates Cargo.toml Cargo.lock` prints nothing.
- **R9 and BACKLOG.** R9 holds 4 `-`/`+` lines (hunks at :63 and :168). `BACKLOG.md`: M 462494 B and 2446 lines; H 465569 B and 2471 lines; prefix True, flipped-byte control False.
- **plan.rs.** Hunks lie in the module doc, `NEVER_PASS`'s doc, `MAC_MOVED_LINE`, `MAC_REMOVE`'s doc, `mac_script` and `pc_plan`'s doc and body. The 7 protected items are byte-equal (doc excluded); `MAC_REMOVE` and `mac_script` differ.
- **Pins.** `words.rs`: 10 constants at M, 13 at H, inserts only; the pinned texts are untouched. The service doc phrase and the End line each count 1.
- **Surface the probe needs.** Public: `mac_script` (`plan.rs:250`), `workfolder::refused` (`:128`, `Os` from `plugin`), `work_folder_part_of` (`mod.rs:377`), `real_path_refusal` (`:345`), `MAC_MOVED_LINE` (`:206`), `MAC_REMOVE` (`:222`). Modules `launch`, `service`, `plugin`, `settings` are `pub`. No `autotests` setting, so the added test file builds.
- **Packages.** `coagent-app` with workspace version 0.0.1 (`src-tauri/Cargo.toml:2`, `apps/desktop/Cargo.toml:9`); lib `coagent_app`. `coagent-ipc` and `coagent-daemon` by path (`:27-28`).
- **Toolchain.** `rust-toolchain.toml` pins 1.100.0 (rustfmt, clippy). The pinned `bin` holds `cargo-fmt`, `cargo-clippy`, `clippy-driver`; `stable`'s holds neither `cargo-fmt` nor `clippy-driver`. `rustlib` holds `x86_64-pc-windows-msvc`. The manifest holds `0ef1bc386 2026-11-09`. The registry cache holds 1321 `.crate` files, incl. `tauri-2.13.0` and `tauri-plugin-single-instance-2.5.5`, whose `src/` is present.
- **scripts/env.sh.** Line :20 exports the homes, :21 defaults `CARGO_TARGET_DIR` under `COAGENT_TOOLS`, :24 prints the no-toolchain message.
- **README at H.** 165 lines: block :122-131, root line :128, scratch :116-120, node :133-135, `--nocapture` :146-147, bin-dir :149-150, socket :154-158, rule :81.
- **Tests and support.**
  - `wz_support:150` and `lk_support:70` read `COAGENT_TEST_NODE`.
  - `pr_make_plugin_live:57` is the NOT RUN line.
  - `sv_uninstall_data.rs` names `relay_pid` 0 times (control: `relay` 23).
  - The lane's tests remove one `fn` (a helper) and add 69.
- **Machine.** `/opt/homebrew/bin/node` → node 26.8.1; `/private/var/select/sh` → `/bin/bash`. `/private/tmp` holds 0 `qapn*` names and 1 `qan*` (`qan-190b740`); `an-17c0bd` is present. `<wt>` and the project's `CLAUDE.md` exist; the verdict, the evidence folder and the STATUS are absent. df at 12:39: 114 / 32 GiB; load 7.02; 12 CPUs.
- **Lane STATUS line cites** used by the AFTER-BLIND: all checked, lines 100-230.
- **Earlier verdict.** `gate_LAUNCH_3_verdict.md:40-48` holds the x/lc rows; "E1" is not defined there.

## What I did NOT check
- I ran no `node --version`: its link was read, and the brief has the seat print the version.
- The plugin's socket-name source.
- The bodies of most new tests beyond names and doc tables.
- `<lsw>`'s files, and the commit messages.
- Whether the app workspace builds offline from the cache.
- Whether the check seat's own session has the no-`cd` hook. The brief now needs no `cd`, so it does not matter.
- Every [S] claim of the AFTER-BLIND as fact: they are marked as claims.
- The AFTER-BLIND's [DR] readings, beyond their line numbers.

## QUESTIONS FOR FRIDAY
None blocks issue. One to confirm (recommended answer YES): the two tests that need `COAGENT_TEST_MAKE_PLUGIN` and `COAGENT_TEST_PC_CONSOLE` stay NOT RUN in this check, as at the lane's base and head. `pr_make_plugin_live` is unchanged by the lane and is not in its scope.
