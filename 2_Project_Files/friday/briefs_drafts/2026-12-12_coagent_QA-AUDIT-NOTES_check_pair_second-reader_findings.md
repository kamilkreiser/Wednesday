SEND WITH THESE CHANGES (applied)

# Second reader's findings: the QA-AUDIT-NOTES check pair (for Friday)
Read 2026-12-12 02:30-03:05 AEDT with git read verbs only (`show`, `diff`, `log`, `ls-tree`, `grep`, `rev-list`, `merge-base`, `ls-remote`) at `H` = `190b740a…`, `B` = `82617ae…`, `D` = `d3f9f3f…`, `P` = `fc59c31…`, plus `ls`, `stat`, `df`, `od` and small Python counts over files extracted with `git show` into `an/sr2/`. No cargo, no build, no test, no fetch: every build or test outcome below is NOT RUN (REASONED). `ls-remote` at 02:43:06 gave `audit-notes` = `H`, `main` = `B`, `pair-harden` = `P`: main has still not moved and `P` has not landed.

Finals: `AN_check_brief_FINAL.md` (178 lines, 24 edits) and `AN_after_blind_FINAL.md` (113 lines, 10 edits; 2 of them are the RULED block and a fix to my own wording in it). Each was made by `cp` from its candidate, then exact-string edits. Neither final keeps a `[DRAFT` or `[OPEN` mark. Each holds `SENT-TIME` exactly once (counted).

## Friday's rulings, where they went
1. Time: check brief RULED 1 (OPEN mark struck; the rule on mutants added). AFTER-BLIND O-1 now points there.
2. Session comparison: check brief RULED 4 rewritten; (SD) (4) split into (a) GRADED (the F1 sentence, N2) and (b) ATTACK; (SD) (5) reworded. AFTER-BLIND RULED 3: the compounding set is an attack for the check.
3. Trial merge: check brief (G) rewritten (two trees) and RULED 5 rewritten as an outcome rule. Section 3 gains the trees `Q/m`, `Q/p`, `Q/mgp` and the target `Q/tmgp`; section 7 now says "merges".
4. R1's new drops: AFTER-BLIND §0 item 3, §6 item 6, §8 (c) and the new RULED 5 (with exactly one grade). The check brief gets only a neutral work order in (RD) Probes: a table of each character, at `B` and `H`.
5. Resolution: check brief RULED 4. A difference that only the full `Debug` text or the store digest shows is an attack, graded only when shown to be a real fault, and then as exactly one of N2, N3 or Major.
6. G-1: AFTER-BLIND new RULED 6 and §6 item 7.
7. DRAFT marks struck in both; `SENT-TIME` once in each file.

## Findings
**F1. HIGH (a cell grades wrongly): a plant its comparison misses was graded N4, a NO GO against the lane.** Check brief N4 ("a planted loosening of (RD) or PLS-1 of (SD) that its comparison does not catch") and RULED 3 ("A plant of (RD) or (SD) its comparison does not catch: N4"). PL-1 to PL-4 and PLS-1 test the CHECK's own comparers (and, for PLS-1 through (SD) (2), the coordinator's procedure). A comparer that misses a plant shows a fault in the tool, not in the lane, and a lane could be graded NO GO for the check's own bug. Changed: N4 drops the clause (its header becomes "(B, R)"). RULED 3 now says: a plant that is not caught is never a ground against the lane. For PL-1 to PL-4, (RD)'s result counts for nothing until the one allowed correction makes the plant fire; if it still passes, `STOP Q4`. PLS-1 is handled as (SD) (5) says.

**F2. HIGH (a cell can read green for a false reason): "outside a mask" was not defined for the direction rule.** The R1 permission ("an invisible character kept outside a mask") can be read against the head's OUTPUT. PL-2 (READ: it inserts `out.extend(text[s..e].chars().filter(is_kept_invisible))` AFTER `out.push_str(MASK)`) puts the kept character after the `[REDACTED]` text, outside the mask in the output. X-1 does the same, between two masks. Read on the output, both pass as allowed R1 KEEP-MORE: PL-2 "passes" and X-1 "moves no outcome". Changed: one sentence after the direction rule. It judges on the input's offsets and cites `<lb>` `:123` ("a removed character inside or between two masked bytes is inside the mask").

**F3. HIGH (the merge cell could not be carried out as ruled): (G) merged with `P` IN PLACE of the main of the day.** It also had no second tree, and no grade for the second tree. Ruling 3 orders a trial merge against main as `ls-remote` gives it, plus main plus `P` plus the lane when main does not hold `P`. Today main = `B`, so the candidate's merge was really "`H` with `P`", and the main-plus-lane case was never named. Changed: (G) now names both trees, the branches `m`/`p`/`hp`, the case main = `B` (no merge: the tree is `H`'s by tree id and (S) stands), `-c user.*` on every MERGE as well as on commits (a merge commit with no identity under `GIT_CONFIG_GLOBAL=/dev/null` may fail; REASONED), and `git archive hp` into `Q/mgp` with its own target. RULED 5 now gives exactly one grade per result (table below).

**F4. MEDIUM (can stop a cell or void every run): (R2)'s "a run without the RED CONTROL BUILD line is void".** (R2) orders several commands under one red name in one target (the row's file, then `fix_notes_pinned`, `gate_r5`, `gate`, `gate_r2`). The second command under the same `COAGENT_AUDIT_RED` value does not re-run the build script (`build.rs:208` reruns only when the value changes). Whether cargo replays the build script's `cargo::warning` on a fresh unit is NOT ESTABLISHED (the model pair's reader left it open too). If it does not, every later command is void by the brief's own rule. Changed: under each name, every file runs in ONE `cargo test … --no-fail-fast --test a --test b …` command. One log then holds the line, and a failing file stops none after it.

**F5. MEDIUM (two grades for one outcome): N2 against RULED 3 on mutants.** N2 said "survives every lane test". RULED 3 says "killed: no finding". A mutant killed only by an EXISTING test (`gate`, `redaction`, `ae*`, `gate_r5`, `receive`…, all in (M)'s lists) was N2 by one and no finding by the other. Changed: N2 now says "survives every test it is run against ((M)'s named files, then the whole crate suite)". RULED 3 defines "killed".

**F6. MEDIUM (wrong grade target): (SD) (5) "for the lane, graded as the fault it is"** applied to mutants and PLS-1, which are not the lane's code. Changed: a mutant or PLS-1 that (2) passes and (1) or (4) catches is a finding against the coordinator's procedure. A mutant keeps RULED 3's grade. A difference on `H` itself is graded only by RULED 4.

**F7. MEDIUM (seat stalls or calls N1 wrongly): G-2's "one hunk".** `git diff -U0 B H -- tests/fix_notes_pinned.rs` shows TWO hunks: `@@ -317,0 +318,6 @@` and `@@ -319,3 +325,2 @@` [READ]. The statement's `assert_eq!(` and `);` are kept live, and only the three middle lines change. The default-context diff shows one (`^@@` count 1 [READ]). (D) orders both diff forms. ADDENDUM-1 also gives the lines as "316 to 320 at main", but they are 318 to 322 [READ `cat -n`]. Changed: AFTER-BLIND RULED 2 defines the hunk, gives the program checks with the right lines, and records the line slip as a finding against the coordinator.

**F8. MEDIUM: ADDENDUM-4's removal test is written in the lane harness's columns.** `Some((None, None, 0, None))` is the lane's own projection; `peer()` returns `Option<&ReceivedChain>` (`session.rs:1361` [READ]). A check that makes the procedure again "in its own form" had no ruled translation. Changed: AFTER-BLIND RULED 3 makes the check state its removal test in its own terms before its first run, with a control.

**F9. MEDIUM: X-8 was misdescribed in AFTER-BLIND §0 item 2** ("evidence written BEFORE the failed write stays stored"). X-8 takes out the `break` (`session.rs` `receive_heads_seen`), so evidence AFTER a failed write is still written. It can move an outcome only with a store that fails ONE write. The gate's switch fails every write while set. Changed: the item, with that condition.

**F10. LOW: wrong literal counts.** Section 3 said the red script holds "`git` 6 times (comments and `--exclude .git`)" with "control `cargo`: 5 lines". By `grep -i -w -c` at `H` the counts are `git` on 6 lines (4 email row strings, 1 comment, the rsync) and `cargo` on 4 lines (`:299`, `:360`, `:361`, `:376`). Corrected.
**F11. LOW: (R1) "run its two commands by hand in `Q/b`".** A row of this script is ONE command (`:299`); "two" came from the daemon model. Corrected (with the source-mutant case).
**F12. LOW: AFTER-BLIND §3 "the red rule (`:287-290`)"** cites `B`-era lines although the file says lines are at `H`. At `H` the lines are `:301-306` [READ]. Corrected.
**F13. LOW: (S) test-list difference "set difference".** The list files carry no binary names, and a name repeated across binaries would hide a removal. Changed to multisets. (B): one command per `aun_` target. Section 3: "the plant's hunks" (PL-3 has two). The target count is now about 33.
**F14. LOW, no change: (G) `add -A` honours `.gitignore` and `.gitattributes` in the work tree.** Checked: no tracked path at `H` or `P` matches the root `.gitignore` (0) or the nested ones (the one candidate, `spikes/U6-configchange-block/raw/latest`, is not matched: `raw/latest` is anchored to `spikes/`). `git grep -I -l $'\r'` gives 0 at `H` and `P`. The tree-id proof stays the guard.

## Literals verified at `H` (READ; nothing run)
- All 19 anchors, counted by Python over the exact old text in `redact.rs`/`session.rs` at `H`: PL-1, PL-2, PL-3a, PL-3b (= X-5), PL-4, PLS-1a, PLS-1b and X-1 to X-10 each count 1. The controls `out.push_str(MASK);`, `self.keep_evidence(&ev, Some(author))?;` and `self.drop_unused_chain(` each count 2.
- Each new text compiles by reading (REASONED; no `[workspace.lints.rust]`, so unused-variable warnings from X-2/X-6 are not errors). Each attacks the clause its cell names. Notes: X-1 is equivalent to "never join", since `merged()` already joins touching ranges. PLS-1's second hunk always fires once its first hunk lets the call through.
- The test targets of (M) are all `[[test]]` names in the crate manifest: `gate_r2`, `gate_r3` and `gate_r5` are wrapper paths, and `ae*`, `aun_*`, `receive`, `redaction`, `a5_all_or_nothing`, `fix_r5m2_roster_check_first`, `fix_notes_pinned` and `gate` exist.
- The test functions cited exist (file:line): `aun_redact_time.rs:10`, `gate_attacks.rs:624` (`#[ignore]`, via `gate.rs` `mod gate_attacks`), `:569`, `gate_r5.rs:925`, `aun_chain.rs:135`, `:247`, `gate_r3.rs:363`, `aun_fork.rs:120`, `:173`.
- `build.rs:208` holds `rerun-if-env-changed` and `:224` holds `RED CONTROL BUILD`. The `RED` list is 167 names at `B` and 181 at `H`. The red script's rows are 198+2 at `B` and 214+2 at `H`. `COAGENT_AUDIT_RED_TARGET`/`_LOGS` are at `:15-18`, `-mut` target `:360`, green count `:375-379`. `scripts/env.sh` keeps a `CARGO_TARGET_DIR` that is set. The toolchain channel is 1.100.0.
- The daemon `aw_*`/`an_*` files are 13 (one is `aw_util.rs`), all auto-discovered targets. `tools_dir()` reads `COAGENT_TOOLS`. `bin()` fails "not built". Socket paths: not computed (the brief orders it).
- Fixed facts re-read: `merge-base B H` = `B`; `B..H` holds 21 commits, each with one parent; `B..P` 8; `D..B` 5 (`apps` 26 paths, `BACKLOG.md`). `P` changes `coagent-crypto`, `coagent-proto` and `BACKLOG.md`.
- Paths: `Q`, the verdict, the evidence folder and the check STATUS are absent; `<lsw>`, `<lt>`, the toolchain, `heavy_runs.sh`, `<proj>/CLAUDE.md` and `gate_GATE_BIND_verdict.md` are present (its line 1 holds U+2014, by `od -c`). Free space: 197 GiB on `/private/tmp`, 16 GiB on Laptop-DEV. `<ls>`'s last two non-empty lines are `HEAD 190b740…` and `READY FOR QA AUDIT-NOTES`.
- AFTER-BLIND [S] line numbers spot-read: `:14`, `:83`, `:146`, `:147`, `:151`, `:170`, `:223`, `:229`, `:246`, `:250-252`, `:300`, `:421`, `:478`, `:495`, `:499`, `:501`, `:554-555`, `:568-572`, `:595`, `:599`, `:601`, `:604-605`, `:611`, `:620-622`, `:646` all match their claims. The addenda times and commits match (`204649e` 00:15:13, `b668394` 00:33:31, `25a62b5` 01:47:09; `e34e9b6` 00:08:53). `e34e9b6..H` changes `BACKLOG.md` only. `5847f59..H` is empty over audit `src` and audit-host.

## Outcome table (after the changes: exactly one grade per row)
| Cell | Result the seat can get | Grade |
|---|---|---|
| T (gate/aun timing, own probe) | ratio < 8 at `H` | none (a Note if `H` is several times `B` at the same size) |
| T | ratio >= 8 at `H`, not repeated alone | Note, both runs |
| T | ratio >= 8 at `H`, repeated alone; same unit < 8 at `B` (or no `B` counterpart) | N2 |
| T | ratio >= 8 at `H` and at `B` on the same unit, both repeated alone | Major against the base |
| T | T3 (`gate_r3` release) fails at `H`, repeated alone | N6 |
| R1 | existing row RED at `H` | none |
| R1 | existing row NOT-RED, RED when run again alone | Note |
| R1 | existing row NOT-RED twice at `H`, RED by hand at `B` | N3 |
| R1 | existing row NOT-RED at `H` and at `B` | Major (pre-existing) |
| R1 | lane row RED on its own label | none |
| R1 | lane row NOT-RED, or RED on another label, repeated alone | N4 |
| R1 | lane row NOT-RED once, RED alone | Note |
| R2 | variant also turns other tests of its file red | Note |
| R2 | named case differs from its R1 row | both re-run alone; the repeat is graded as R1 |
| M | killed (a test of the named files or the suite fails on a check of the property) | none |
| M | survives the tests, moves an outcome on the check's input (all ten attack lane branches) | N2 |
| M | survives, no outcome you can build moves | Minor |
| M | shown EQUIVALENT | Note |
| M | compile error after one correction of the edit | STOP Q4 |
| RD plants | PL-n fails its comparison | none |
| RD plants | PL-n passes after one correction | (RD) counts for nothing; STOP Q4; not the lane |
| RD | unattributed difference, or R7 difference at <= 65,536 bytes | N3 |
| RD | KEEP-MORE outside the three kinds, or a byte at/after the cut in a preview | N2 |
| SD (2) ruled | step unattributed (kept, or removed on answer or state) | N3, or N2 if shown to be one of N2's kinds |
| SD (2) ruled | a control does not fire after one correction | STOP Q4; not the lane |
| SD (4)(a) | a refused/failed first input leaves a chain at `H` | N2 |
| SD (1), (3), (4)(b), extra resolution | difference shown to be a real fault with an input | N2, else N3, else Major (plus a finding against the coordinator if (2) passed it) |
| SD (1), (3), (4)(b), extra resolution | difference not shown to be real | Note |
| SD (5) | mutant or PLS-1 that (2) passes and (1)/(4) catch | finding against the coordinator; the mutant keeps its M grade |
| G | conflict in either tree | Note (merge-in addendum) |
| G | red in main+P+lane, green on `H` alone | Note |
| G | red in either tree, also red on `H` alone | graded in (S) (N3/N6), not in (G) |
| G | red in main+lane of a lane test, green on `H` alone | N6 |
| G | other red in main+lane, green on `H` alone | Note |
| G | main = `B` | no merge; tree id = `H`'s; (S) stands |

## What I did NOT establish
- Whether cargo replays `cargo::warning` from a build script on a fresh unit (F4 removes the dependence in (R2). (R1)'s back-to-back same-name rows, `flag_after_space_only` ×2 and `evidence_store_error_answered` ×2, still depend on it. The lane claims 216 RED, which suggests it does.)
- That any literal compiles or runs: every build, test, git sequence in `Q/mg` and toolchain line is NOT RUN. The brief keeps UNRUN marks and one correction for each.
- Whether `aun_*` targets compile at `B` in `Q/bn` (REASONED yes: no public item was added and `tests/common` is unchanged).
- Whether the check's harness can read every field the removal test needs through the public `ReceivedChain` API (F8 makes the seat state it).
- The daemon socket length under `Q/tools/tmp/m1-daemon/…` (left to the check, with STOP Q1 at 103 bytes and over).
- Which mutants survive. Whether `aun_fork.rs` covers the heads-seen slot write (X-9) and `receive_head` (X-10). The seal path at `session.rs:2214-2217`.
- The test files beyond the hunks, `docs/AUDIT.md` and `docs/M0-OUTCOMES.md` words, and `P`'s code.
