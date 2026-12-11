# Second reader's findings: the RN2 re-check pair (QA-ROSTER-NOTES-2), 2026-12-12

Read whole: both candidates (164 + 124 lines), the drafter's notes (42), the fix order `<a2>` (226), the model pair QA-KNOWN-TOOLS-2 (205 + 141), the first verdict (250), the lane's STATUS `:181-294`, the first check's brief RULED section `:183-211` and its (M) lines `:120-128`.
Wrote: `2026-12-12_coagent_RN2-recheck_brief_FINAL_UNREAD-BY-FRIDAY.md` (178 lines) and `2026-12-12_coagent_RN2-recheck_AFTER-BLIND_FINAL_UNREAD-BY-FRIDAY.md` (135 lines). My changes carry the mark [SR] or [SR-READ] in both.
Built, ran, tested: nothing. Git read verbs only on the repository (no fetch, status or write verb, the worktree never used). One `ls-remote origin`, 10:08:51-10:08:54: main `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`, roster-notes `7c16ef9490c1ae8de99002eb24e9f5525c98c9ef`, audit-notes `190b740a40f5fed5a84cadeaf1ee7ae92a881c1e` (all as expected).

## Findings (severity; what I changed)

1. **Major, leak: the brief told the checker the X-9 result.** Candidate RULED 2 (a) said X-9 is killed when "the new test … fails at its final assertion with a list that names only the device removed second". The checker reads RULED before the blind list. Moved: the brief's RULED 2 (a) now says "a test the round added goes red at its own check of the property X-9 attacks (the AFTER-BLIND names the test, the line and the list)". The AFTER-BLIND's section 3 X-9 line now says it is what RULED 2 (a) refers to.

2. **Major, leak: lane claims and counts stated as fact in the brief.** Removed or made generic:
   - "(cell (S) T2: the lane did not run them this round)", in Covered and again in T2 (a seat claim);
   - "the round's one new test" in the title, and "the round's two" paths in NOT re-opened and in (D): the blind list is meant to establish these;
   - "the lane's two shared-log pairs" in Covered and (R), and "one of the lane's four pair rows" in N4;
   - the `09:4x` / `09:5x` patterns in (E), which named the seat's own slips;
   - RULED 6's "a re-read claimed at a time …" and its naming of the `STOP Q6` departure. These now read generically, and the case itself is in the AFTER-BLIND §8 item 3.
   - Ruling 1's own reason ("a two-removal test and no more", "three devices") was in the brief's RULED. It now says "the AFTER-BLIND gives the reason" and "more devices than the surviving bound".

3. **Major, blind breach after the blind list.** This pair's drafter's notes and these findings are named `…RN2-recheck…`, not `…QA-ROSTER-NOTES…`. The candidate forbade `RN2` files only before the blind list. Its "never opened" clause matched `QA-ROSTER-NOTES` names only, so after the blind list nothing stopped the checker opening the pair's answers and Friday's questions. Added to section 1: "Never, at any time: a `<bd>` file whose name holds `RN2-recheck`". Section 2 now names the fix-order second-reader file as "the ONE `RN2` file you open, and only now".

4. **Major, ruling 1 not carried.** Candidate RULED 2 (d) made a Y-2 survivor a NO GO (N2). Rewrote brief RULED 2:
   - (b) is the count-cap family: a bound of two or more on the record loop, from either end. A survivor is a Major against the lane's tests plus a finding against the order, NOT a NO GO. The probe still runs (EQUIVALENT gives a Note), and the fix goes to the landing round.
   - A bound of ONE (X-9, Y-L) is outside the family.
   - (e) keeps NO GO for a survivor of another kind on a reachable input.
   - (h) is new: a probe showing `N` itself accepting a removed key is a NO GO.
   - N2 in section 5 says a count-cap survivor is not N2.
   - Blind item (3) forbids the checker's own count-cap mutants, so take(3), take(4) cannot regress.
   - The AFTER-BLIND §3 and §8 carry the ruling and its reason.

5. **Major, the seat's times: the candidate could not reach the NO GO Friday asked for.** Its (E) marked SHOWN / LOOSE / UNSHOWN, and its RULED 6 gave only Notes and Majors. There was no false-READY reason and no binary evidence. Changes:
   - (E) is rewritten as eight points per claimed run: born after the commit and before READY; compile lines or the earlier compile in the same target; target empty or reused; the `stat` of every binary the log runs; the tree and how it was made; output against the commit's own test list; overlap; and a mark of SHOWN / LOOSE / NOT RUN / CONTRADICTED.
   - "A time alone never makes a run NOT RUN or CONTRADICTED."
   - A NOT RUN or CONTRADICTED run is replaced by the checker's own run.
   - New **N8, false READY**: a run the READY rests on marked NOT RUN or CONTRADICTED. RULED 6 names those runs: (p1), (p2), Closing (b), (c), (d).
   - The pre-`T` fmt+clippy run is excluded. By the order's design it ran BEFORE `T`, so point 2 would have marked it CONTRADICTED. It is now a Major at most.
   - If `<lsw2>` is gone (a restart), the rows rest on the AFTER-BLIND's recorded reads, so a reboot cannot turn the lane NO GO by itself.

6. **Major, mechanics: binary births can mislead.** By `stat`:
   - The lane used one target for the pre-`T` clippy, (p1), (b), (c) and (d).
   - (p1)'s test binary `…/target/debug/build/coagent-roster/55514a7890d5f97d/out/rn_removed_keys-55514a7890d5f97d` was born 09:51:57, inside (d)'s green run, so the binary (p1) ran was rebuilt later.
   - A checker reading births naively would mark (p1) CONTRADICTED and NO GO the lane. Brief (E) point 4 now says such a birth is neither proof nor disproof.
   - This toolchain puts test binaries under `debug/build/<crate>/<hash>/out/`, not `debug/deps/`.
   - Both facts, with (p2)'s binary (09:42:47, inside its window) and (c)'s crypto binary (09:46:08), are in the AFTER-BLIND §4.

7. **Major, cut order.**
   - Candidate RULED 1 made (N) cuttable, but (N) alone decides N7 and takes about a minute ([V:174]). The FINAL puts it under never cut. This departs from Friday's ruling 2 ("as drafted"): see Question 3.
   - The cross-effect runs (ruling 6) were absent from the brief. They are added as an (M) step (red-control runs by hand in `Q/n`, own targets `Q/tv-<name>`), FIRST in the cut order, and last in the heavy-run order.
   - Their grade is new, RULED 2 (g): never a NO GO. The test not red under a variant that drops a decider's check is a Major plus a finding against the order. Question 5.

8. **Minor, an instrument that could not work.** T1's "multisets of (binary, name)" against `<e1>/list_h.txt` is impossible. That file (337 lines) holds `<name>: test` blocks with no binary names, and the T1 command sends the `Running` lines to the log, not the list. Changed to multisets of test names, with the reason written in the brief.

9. **Minor, (G) scratch bases.** One `Q/gx` ("M for tree A, D for tree B") cannot give both merges their true base if main has moved. Rewritten: root `base` holds `D`'s tree; `mbase` on it holds `M`'s; `n` and `m` sit on `mbase`, and `an` on `base`. Each merge's base is checked. Folders `Q/gd`, `Q/gx`, `Q/gn`, `Q/gm`, `Q/gan` are named in section 3.

10. **Minor, evidence form missing.** Added the hex rule from today in section 0: conflict-marker or secret-shaped evidence goes in as `.hex` only, with the raw sha256 beside it. It is applied in (X)'s planted-marker copy, (G)'s conflicted files and (N)'s planted controls. The verdict lists the `.hex` files.

11. **Minor, AFTER-BLIND §2 contradicted the brief.** "Each as a light run in its own target": a run in an empty target cannot be light. Corrected to a heavy `--no-run` with the banner and compile-line rule, then the test alone, light.

12. **Minor, ungraded result in RULED 5.** A dependant red again alone at `N` whose fallback run at `M` cannot be built had no grade. Added: N3, with `M`'s first build error. Question 6.

13. **Note.** T2's two `cargo test …` commands had an ellipsis. Written out in full, inside `bash -c` with the toolchain lines and `CARGO_TARGET_DIR`.

14. **Note.** `<e1>/M/x9.diff` (232 bytes, 5 lines) starts with a `diff -r <tree> <tree>` command line before `1000c1000`. The AFTER-BLIND now says the program must skip it.

15. **Note.** Both files now carry the token `SENT-TIME` (once each). Every `[PROPOSED]` is gone (count 0, with the `SENT-TIME` count as positive control). The brief's RULED and the AFTER-BLIND §8 are written as Friday's rulings.

16. **Note.** The Y-2 probe needs `ids(14)` or more, because the fixture's fresh keys are `v[8]` to `v[11]` (AFTER-BLIND §3, reasoned).

17. **Note.** "Never `ls-remote` given a path in place of `origin`" was added to Names. The shell rules otherwise match the model's sections 3 and 7.

18. **Note, accepted, not changed.** Blind items (1) and (2) carry the drafter's attack directions: key-id order, how many entries one version removes, a clock read. Blind item (3) and RULED 2 (b) necessarily hint that a removal count matters. These name no result, so they are kept. Friday may prune them.

19. **Note.** The AFTER-BLIND §0 now has my 10:08 ref read and my 10:10 disk read: Laptop-DEV 35 GiB, not 27 (a disk clean ran between the reads); load 3.01. It also has the privacy facts behind Y-P: `removed_keys` is declared without `pub` at `lib.rs:462`, and `removed_key_seen` is a private `fn` at `:517`.

## Checked against source (opened by me)
- Every SHA in both files. The first-parent list (`X` `5a81469b…` 09:39:33, parents `H` then `M`; `T` `54265779…` 09:41:43; `N` 09:44:05) and the three messages.
- numstat (21/0, 112/0); `X` and `N` trees; `BACKLOG.md` blobs, sizes, lines and prefixes (control fires).
- The crate tree table at D/H/M/N/AN.
- Every anchor of AFTER-BLIND §0 and §3, with lines 1000, 520, 1009, 357, 484, 474, 570 (control 2 each). New sides 0.
- `lib.rs` `:456-462`, `:515-521`, `:994-1013`, `:1047-1058`, `:1115-1119`, `:38`; `intake.rs:488`; `deputy_intake.rs:305`; `proposal.rs:343-360`.
- The dependants' Cargo.toml lines (daemon `:23-30`, audit-host `:16-19`); the gate symlinks at `N` and `D` (2 each); `gb_call_bound.rs:221`; `engine.rs:1544`; daemon `tests/common/mod.rs` run-folder form (`:131-133`).
- The red script `:18-21`, `:161-164`, `:189`, `:206`, `:237-238`.
- `<lb>` `:110-143` and `:155`; `<qb>` `:124`, RULED 4, 5, 10 O-4.
- Every [S:n] and [V:n] cited. [A2:n] at 3, 7, 11, 35-36, 42, 154-161, 165-171, 182, 203, 209, 215, 225.
- Every `<lsw2>` log's `stat`, its `Compiling`/`Finished`/`Running` figures, the target and mut folders, and the red-log folder (123 files).
- Every keyed path present or absent as the brief says. `/private/tmp` has no `qrn2` name.

## UNCHECKED
- That Y-2 survives, that Y-L and Y-P compile and are killed, that a three-removal version passes every decider's chain, and every expected red. All are reasoned.
- The daemon socket-path length under `Q/tools/tmp/m1-daemon/…` (not computed).
- `<lb>`'s 30 protected lines (the range was printed, not counted).
- `scripts/env.sh` calling no `git`. The red script showed no `git` line, but I ran no dedicated positive control.
- The first check's AFTER-BLIND, and `qa_x9_probe.rs`'s body.
- The fix-order second reader's findings beyond two greps.
- The bodies of `rn_removed_keys.rs`'s other seven tests.
- Whether (p1)'s 2.92 s is a figure this machine gives.

## Questions for Friday (the safest form is already in the FINALs)
1. **N8 standard.** The FINAL makes a READY-bearing run marked NOT RUN (it cannot be shown to have run) a NO GO, like CONTRADICTED. That is the literal reading of "a run that cannot be shown to have run is graded as NOT RUN … a READY resting on a run that did not run is a NO GO reason". The alternative: NOT RUN is a Major and only CONTRADICTED is N8.
2. **Program steps with no log** (anchor counts, Scope, S2, Closing (a), byte scan): the FINAL grades them a Note, with the checker's (D), (X), (W) and (N) standing in their place, and not N8. Is that right?
3. **(N) never cut.** This departs from your ruling 2 ("cut order as drafted"), because (N) decides N7 in about a minute. Keep it never cut, or restore it as last cut?
4. **Y-L (`rev().take(1)`) surviving** is graded as a different kind (a bound of one): NO GO if a probe shows a reachable input. Agree?
5. **Cross-effect grades (RULED 2 (g)).** The test not red under a variant that removes a decider's check it names is a Major plus a finding against the order. A wrong label list is a Note. Never a NO GO. Agree?
6. **RULED 5.** A red again alone at `N` with `M`'s fallback not buildable is N3. Agree?
7. **Your ruling 1's list of NO GO reasons** is read as not exhaustive: N4, N5 and N7 stay. Confirm.
8. **RULED 2 (h):** a probe showing `N` itself accepting a removed key is a NO GO. Confirm.
