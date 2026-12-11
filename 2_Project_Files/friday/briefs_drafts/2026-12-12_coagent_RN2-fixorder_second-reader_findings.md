# Second reader's findings: ROSTER-NOTES fix order (ADDENDUM-2), 2026-12-12

Candidate read: `2026-12-12_coagent_RN2-fixorder_candidate_UNREAD-BY-FRIDAY.md` (212 lines, whole). FINAL written: `2026-12-12_coagent_RN2-fixorder_FINAL_UNREAD-BY-FRIDAY.md` (this folder).
Also read whole: the drafter's notes (115 lines), the verdict (250 lines, working copy), the lane brief (254 lines), ADDENDUM-1 (93 lines), the model ADDENDUM-6 (381 lines).
Opened in the repository (read verbs only: `ls-remote origin`, `show`, `merge-base`, `rev-list`, `rev-parse`, `ls-tree`, `diff` of commits, `grep` of commits, `log`): see "What I checked".
Built, ran or wrote in the repository: nothing.

**Main read from origin:** `git -C <repo> ls-remote origin main roster-notes audit-notes` at Sat 12 Dec 2026 09:24:25 AEDT gave:
- main = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (= M, as expected);
- roster-notes = `846fcbcc2470057c66cd98bc9afbd802502c7971` (= H);
- audit-notes = `190b740a40f5fed5a84cadeaf1ee7ae92a881c1e`.

Severity counts: **Major 7, Minor 7, Note 6** (20 findings).

## Findings (numbered; severity; source; what the FINAL changed)

1. **Major.** Closing (b) would raise a false `STOP Q6`.
   - Source: candidate :195 says the saved list `list_head_roster_proto.txt` is "at `4d28f76`, 271 names" and that `d42aaff` and `846fcbc` renamed no test.
   - What I found: the file was written at 01:57; commit `4d28f76` (which renamed two tests) is 01:58:16. The file holds the two OLD names, `rn_b_…for_every_kind_and_sender` and `rn_f_…survives_every_later_kind_of_version…`.
   - Compared by name against the check's `<ev>/list_h.txt` (271 names, the new names): exactly those two differ each way.
   - Effect: the candidate's rule "a name added or removed other than rn_h → STOP Q6" fires on every run.
   - FINAL: names the exact expected difference (2 removed, 3 added, each with its program) and adds a second control by name against `<ev>/list_h.txt`.

2. **Major (ruling 4).** The suite left out crypto.
   - Source: candidate Closing (c) :196 runs roster + proto only.
   - What I read in the `Cargo.toml` files at M: roster depends on proto and crypto (`crates/coagent-roster/Cargo.toml:12-13`), and crypto depends on proto (`:16`). Neither cli nor relay is a roster dependency. `apps/desktop` is excluded from the workspace.
   - Tree A ran roster+proto+crypto [V:170].
   - FINAL: Closing (c) is `-p coagent-roster -p coagent-proto -p coagent-crypto`, with the reason written. Expected 40 result lines and 356 passed [DR from V:170 + 1]. Departure (11) added.

3. **Major.** The proof order was wrong in two ways.
   - Source: candidate (p1) and (p2) run "at your head `N`" (:173-174), but N includes the BACKLOG commit.
   - First problem: BACKLOG entry (b) states "the test was shown RED under the independent check's mutant". Written before (p2), that claims more than was measured.
   - Second problem: a fmt or clippy fix in Closing (b) after the proofs changes the test, and nothing re-proves it.
   - FINAL:
     - a new name, `T` = the test commit;
     - fmt and clippy run before `T`;
     - (p1) and (p2) run at `T`;
     - BACKLOG is written only after T1;
     - a re-proof rule, applied once, if Closing (b) changes the test;
     - Scope checks `X..T` and `T..HEAD` separately.

4. **Major (ruling 6).** The outcome table was not exclusive and had gaps.
   - Source: candidate T0 to T7 (:176-185).
   - Not exclusive:
     - T5's two sentences both apply when the new test fails at the named assertion and another test fails;
     - T2 and T5's second sentence both apply when a fixture line fails and another test fails.
   - No row for:
     - a (p1) log holding a `RED CONTROL BUILD` line;
     - the new test not running at all (its name absent from the output);
     - `diff -r -u` showing more than the X-9 line;
     - a build error in a file this round did not write.
   - FINAL:
     - V (void) is read first, then B (not built or not run), then T4;
     - (p1) is graded on the new test first, and the other 7 tests only when it passed;
     - the gaps get rows: B, and Q6 for a bad `diff`.
   - The walk below shows each result lands in one row.

5. **Major (ruling 7).** T2's "no re-run" rested on a false premise.
   - Source: candidate :179 and drafter note 7 ("deterministic except keys").
   - What I found: `t0()` is `Instant::now()` (`tests/prop_common/mod.rs:162-164` at H), a clock read. The test passes it to both intakes. Identities are also generated at run time.
   - Ruling 7's condition for no re-run ("no timing, clock, port or load dependence") is therefore not met.
   - FINAL: T2 gives one re-run alone under the same build. The expected row on the re-run means go on; anything else is `STOP Q7`.

6. **Major (ruling 8).** T1 and T7 demanded exactly six labels.
   - Source: candidate :178 and :184.
   - Ruling 8: fewer than three deciders failing under X-9 is written down and the seat goes on; none failing is a STOP.
   - Under the candidate, the [DR] at the deputy's intake and in `propose` being false would stop the seat at T7.
   - FINAL:
     - T1 accepts any non-empty, ordered, duplicate-free subset of the six "removed second" labels, written down in STATUS and marked FALSE in UNVERIFIED;
     - T3 (passes, so no decider moved) stays a STOP;
     - FOR THE CHECK BRIEF expects the labels the seat recorded.
   - Ruling 8's own condition holds: each label names its decider, the device (first or second) and the key, so the one collected message names every failing decider and key twin.

7. **Major.** The X-9 claim was wider than the measurement.
   - Source: candidate :41 says "on a two-removal version the second device's twins come back [V:107-108]".
   - [V:107-108] and `<ev>/M/P9_x9p.log` show this at the starter's intake only.
   - FINAL: "Why" and Item 2 say MEASURED at the starter's intake only, and REASONED, not measured, at the deputy's intake and `propose`. The seat is told what to do if the reasoning is false (T1).
   - Also confirmed for that reasoning: `RosterChain::apply` calls `apply_with_report` (`lib.rs:944-945`), so P's chain is on the mutated path too.

8. **Minor (ruling 3).** The candidate re-ran a seed when a figure differed.
   - Source: candidate Item 3 (a) :151 re-runs "a log missing or a figure other than the drafter's".
   - Ruling 3 allows a re-run only when a log is missing.
   - FINAL:
     - a log present with another figure → `STOP Q6`, no run;
     - a log missing → a one-seed re-run, with the exact command from [V:195];
     - a missing base log is re-run in a `git archive D` tree;
     - a re-run that exits other than 0 → `STOP Q6` (that case had no row).

9. **Minor.** Item 3 (a)'s anchor count could be read two ways.
   - Source: candidate :151 says ":151's string count 2 in the file". After the `:63` edit it counts 1, so a seat counting before its edit meets 1, not 2.
   - FINAL: fixed order (`:63` first, then `:151`), with both counts named (2 before, 1 after), and "count again before you edit" for every anchor of the item.

10. **Minor.** Closing (a)'s `pub` grep cannot see a `pub` at column 0.
    - Source: candidate :194 reuses the brief's section-6 pattern. The check proved it misses a `pub` at column 0 [V:184, V:205].
    - FINAL: pattern `^[-+](pub\b|[^-+].*\bpub\b)` with two planted controls, one at column 0 and one indented.

11. **Minor (ruling 5).** The dependants were left as Friday's choice.
    - Source: candidate :212 leaves "whether the dependants are re-run" to Friday.
    - Ruling 5 sends them to the re-check.
    - FINAL: departure (6) says no audit or daemon run this round; FOR THE CHECK BRIEF orders audit, audit-host and daemon at N, beside main's crypto and proto.

12. **Minor (attack 4).** Three rules could fire without end, or had no answer for a case.
    - Closing (b)'s "fix and run (b) again" had no bound. FINAL: the same report on the same line after a second fix → `STOP Q6`.
    - Closing (c) had no row for "no failure but the counts differ", nor for a build error. FINAL: `STOP Q6` and `STOP Q8`.
    - The Item 2 compile-fix rule let the seat add an import by editing a `use` line, which Scope then stops (no line before the anchor may change). FINAL: a new name is written as a full path inside the appended items; any other needed change is T4.

13. **Minor.** Red-control variables were not ruled out.
    - Source: candidate (p1) only says "the log holds no `RED CONTROL BUILD`", and nothing graded that line.
    - What I read: main's crypto `build.rs` now also reads `COAGENT_RED_PAIR` (`git diff D M -- crates/coagent-crypto/build.rs`).
    - FINAL: no `COAGENT_RED*` variable set in any cargo command of this round, with one `env` count quoted before (p1). V treats a banner in (p1) or (p2) as void.

14. **Minor (attack 5).** It was not said plainly that the sketch is uncompiled.
    - The candidate said "[DR], not compiled" inside a parenthesis at :145.
    - FINAL: a bold paragraph in Item 2 where the seat acts: what is not established, what the seat may fix, what it must not, and the T4 route.

15. **Note.** One count in the candidate's STOP-label check was wrong.
    - Source: candidate :13 says "[CNT: the labels in your STATUS are Q2, Q3, Q4]".
    - STATUS also names Q1 (at :168, "Q1 to Q4 not fired").
    - The highest label is Q4 in the STATUS, the brief and ADDENDUM-1, counted with `/usr/bin/grep -o -i -E 'Q[0-9]+'`. So Q5 to Q8 are still the right next labels.
    - The `Q6` in `QA-ROSTER-NOTES_ADDENDUM-1_answer-Q6-Q3.md` is the check seat's own numbering, not the lane's.
    - FINAL: text corrected.

16. **Note.** Departure (2) said "main's 40 paths". After the merge the three-dot form adds main's 39 other paths (`BACKLOG.md` is already the lane's). FINAL corrected.

17. **Note.** Relative log paths (`tools/tmp/rn/logs/…`) are now absolute, as `<rnlogs>`.

18. **Note.** `/private/tmp` now holds `fri_rn2_1212`, `fri_rn2_1212.out`, `fri_rn2_1212_rest.out` and `fri_rn2_1212_retest.out` (dated 04:53 to 07:39; not the seat's). None begins `rn2-`, so the drafter's "rn2-* count 0" still holds and A0's check works. FINAL: A0 names them and says touch none.

19. **Note.** The load was 13.54 / 10.97 / 7.93 at 09:29. The slot rule will make the seat wait; the FINAL says so.

20. **Note.** MB's wording was loose.
    - "an end hunk" comes from [V:10] ("only at BACKLOG.md's end"), not from [V:167].
    - The `add` and `commit` of A3 apply under MB only (under MA there is nothing to add).
    - FINAL: both clarified.

## Facts confirmed (opened by me; each matches the candidate)
- **Refs and ancestry:**
  - `cat-file -t`: H, D and M are each `commit`;
  - `merge-base H M` = D;
  - `merge-base --is-ancestor M H` rc 1;
  - `rev-list --count D..H` 15, `D..M` 27.
- **Paths:**
  - D..H 17 paths, D..M 40 paths, overlap `BACKLOG.md` only;
  - main by area: crypto 7 (`build.rs` among them), proto `handshake.rs` 1, cli 5, relay 3, `docs/CRYPTO-GLUE.md`, `scripts/red-controls-pair.sh`, `apps/desktop` 21;
  - no roster path, `Cargo.toml`, `Cargo.lock` or `env.sh` (empty `diff --stat`).
- **BACKLOG (Python over the `git show` blobs):**
  - sizes: D 428 997 B / 2 279 lines; H 437 552 / 2 325; M 462 494 / 2 446;
  - D is a prefix of H and of M; control (first byte flipped) prefix of neither;
  - the lane added 8 555 B, 46 lines;
  - merged file: 471 049 B, 2 492 lines, blob `21eaee4f…`; helper controls M `21cb1bdd…` and H `0397d5ae…` equal `rev-parse`;
  - `cmp <ev>/G/A_result.md` against the merged file: silent;
  - `12 / 10 / 10` appears 1 time in H (line 2320), 0 in M, 1 in the merged file (line 2487);
  - conflict markers: 0 in D, H and M.
- **Trees:**
  - merged tree `82e561f03927a58181621188ab6aa5452edee79b` both ways;
  - controls: H `b473598e…` and M `b1b36a1c…` recomputed;
  - merged proto subtree `17f95b5f8baf73fd61af16ba99330deaf25bf3e8`.
- **Closing (a) ids:**
  - roster src `8e6329f5…` (H);
  - build.rs `bd02eb2f…`;
  - red script `e6665a59…`;
  - ROSTER.md `a2d95785…`;
  - envelope.rs `eff0511e…`;
  - M0-OUTCOMES `271313ec…` at D, H and M;
  - crypto `c7d539fd…` (M);
  - apps `c7c8b601…` (M);
  - audit `12983733…` at D, H and M;
  - api_stability: the `head -218` sha is `c5d8ee6b…` at M.
- **Protected files:** 30 sha256 lines × H and M = 60 comparisons, 0 differ; control (one byte appended to `gate_roster.rs`) differs.
- **Code at H:**
  - lib.rs:1000 is the X-9 line (count 1; new side 0);
  - doc at :456-457;
  - block :994-1013;
  - check_transition loop :1047-1058;
  - `Applied::Advanced` :1115-1119;
  - deputy.rs:1246 calls `apply_with_report`;
  - lib.rs:944-945: `apply` → `apply_with_report`.
- **`x9.diff`:** normal format, `1000c1000`, `<` and `>` lines, 232 bytes.
- **`rn_removed_keys.rs` at H:**
  - 461 lines, 7 `#[test]`;
  - end anchor count 1 and the file ends with it (control 2);
  - `rn_h_` and `two_removal_world` both 0;
  - imports at :8-21;
  - helper line numbers as cited: ids :9/:13, session :17, next :50, add :62, remove :67; grant :17, session_at :160, twin :211; pid :15, proposal :44, genesis_at :88, t0 :162; enc :23, chain_of :29, starter_receive :57;
  - every name the sketch uses is imported or in a helper module.
- **Red script at H:**
  - 122 ROWS and 4 EQUIV;
  - 6 shared-log pairs at 88/94, 98/99, 128/129, 146/147, 161/162 and 163/164;
  - :17-21 log dir, :18 `cd`;
  - the green count is `grep -c '^test .* ok$'` on `green.log`.
- **Build scripts:**
  - crypto `build.rs` at M: `COAGENT_RED_ROSTER` 0 lines (control `COAGENT_RED` 18);
  - roster `build.rs`: 10 lines;
  - proto `#[test]` 7 at D and at M.
- **STATUS (179 lines):**
  - `:63` holds the false figures plus `109 / 108 / 109` and `110 / 109 / 110`, each count 1;
  - `:151` holds the false figures (2 in the file before any edit);
  - `:168` "None raised (Q1 to Q4 not fired)." count 1;
  - `:131` has the `property:` lines;
  - the STOP Q4 heading is at :108.
- **Seat's logs:**
  - reach class 10 / 12 / 28 at the committed seeds, 10 / 14 at its own;
  - `^reach: ` lines: head 110 / 110 / 109 and own seeds 109 / 110; base 109 / 109 / 108;
  - saved list: 271 names (with the old names; finding 1).
- **Paths and disks:**
  - the worktree `.git` points at `2_Project_Files/.git/worktrees/roster-notes`;
  - `tools/cargo` and `tools/rustup` exist;
  - /Volumes/Laptop-DEV has 10 GiB available.
- **File name:** the proposed issued name `2026-12-12_coagent_ROSTER-NOTES_ADDENDUM-2_fix-round-after-no-go.md` holds none of the nine words. So do this file's name and the FINAL's.

## Outcome walk (every result the seat can reach; the FINAL sentence that applies)
- **A1:**
  - main ≠ M → (1) Q5.
  - roster-notes, HEAD or branch differs → (2) Q6.
  - porcelain dirty → (3) Q5.
  - all match → A2.
- **A2:**
  - `cat-file` not commit → one fetch, then Q5.
  - Merge:
    - empty conflict list and a new commit with parents H, M → MA (blob ≠ `21eaee4f` → Q5);
    - conflict list exactly `BACKLOG.md` → MB;
    - any other conflicting path → MC Q5;
    - refused, or empty list with no commit → MD Q5;
    - another git failure → the Item 1 git rule, Q5.
- **A3 and A4:** each figure matches → A5. Any figure, control, parent, message, tree, path list or porcelain line differs → Q5.
- **Item 2, pre-commit fmt and clippy:**
  - clean → commit `T`;
  - a report on the new items → fix and run again; the same report twice → Q6;
  - other reports → Closing (b)'s rules;
  - disk below the floor → Q6;
  - high load → wait.
- **(p3) before the edit:** counts as named → go on; otherwise → Q6.
- **(p1), first V then B:**
  - a banner present → void; run again; void twice → Q6;
  - compile error in the new items → fix rule, then T4/Q6;
  - compile error elsewhere → Q8;
  - new test absent from the output → Q6.
- **(p1), the new test's result:**
  - ok, and the other 7 ok → T0.
  - ok, another fails → T5b (one re-run; green → go on; red → Q8).
  - fails at the named assertion → T5, Q7.
  - fails elsewhere → T2 (one re-run; ok → go on; else Q7).
- **(p2), before the build:**
  - helper count ≠ 1 → (p3) rule, Q6;
  - `diff` not exactly the X-9 line → Q6.
- **(p2), V and B:**
  - no `Compiling coagent-roster … (<rn2>/mut/x9/…)` line, or a banner → void; run again; twice → Q6;
  - build error at the X-9 line → Q6;
  - build error elsewhere → Q8.
- **(p2), the new test's result:**
  - passes → T3, Q7 (whatever the other tests do).
  - fails at the named assertion; the labels are a valid subset; the others pass → T1 (all six: as expected; fewer: written, go on).
  - fails at the named assertion, labels break the rule or another test fails → T7, Q7.
  - fails elsewhere → T2 (one re-run; T1 → go on; else Q7).
- **Item 3 (a):**
  - logs present with figures as named → correct both lines;
  - a figure differs → Q6;
  - a log missing → re-run; exit ≠ 0 or differs from the check → Q6.
  - Item 3 anchors ≠ the counts named → Q6.
- **Item 4:** append, then commit → N.
- **Scope and S2:**
  - lists and prefixes as named → go on; otherwise → Q6;
  - S2 control at 0 → Q6; S2 count > 0 → Q6.
- **Closing (a):** each invariant as named → go on; otherwise → Q6. `pub` check with both controls.
- **Closing (b):**
  - set difference other than named → Q6;
  - fmt or clippy clean → go on;
  - a report on own lines → fix; twice → Q6; a test change → re-proof once, a second → Q6;
  - a report on main's unchanged file → Note;
  - any other report → Q8.
- **Closing (c):**
  - all as named → go on;
  - build error → Q8;
  - a failing test → one re-run alone, then go on or Q8 with the main-dependency note;
  - no failure but counts differ → Q6.
- **Closing (d):**
  - D1 counts → Q6;
  - D2 rows → Q7;
  - D3 green: failing tests use (c)'s rule; a count other than 265 → Q6;
  - binary path outside `<rn2>/target` → void, Q6;
  - D0 → go on.
- **Closing (e):**
  - hit on a base line or the trailer → report;
  - hit on another line this round wrote → Q6.
- **Final:**
  - push refused, or read-back ≠ N → Q6;
  - main moved → write it down and go on;
  - otherwise the SHA line, then READY.

Re-run rules followed to their next firing:
- each one-re-run (T2, T5b, (c), D3) is spent once per failure, and the next failure of the same kind STOPs;
- a void allows one more run, and a second void STOPs;
- the red script WHOLE runs once (a second only by a STOP answer);
- the Item 3 re-run happens once per missing log;
- the re-proof after a Closing (b) test change happens once;
- the slot-rule wait repeats without a bound, by Friday's design (as in the model). Each wait goes in STATUS. The seat's only exit is a load below 8; no STOP ends a long wait. That is Friday's to keep or bound.

## Brief and ADDENDUM-1 laid against the order (attack 3)
Contradictions are resolved by named departures:
- brief :149 (no merge-in) → departure (1);
- :161 three-dot diff → departure (2);
- :147 heavy runs → departure (4);
- :152 fixtures folder → departure (5);
- :170-173 Final (b)-(e) → departure (6) and Closing;
- :158 red script twice → departure (7), once this round;
- A6/A7 "each property with its red" and Final (e) → departure (8);
- :157 tests first → departure (9);
- Final (b) suite → departure (11), new.

ADDENDUM-1's outcome-table STOP form (`STOP Q4 AGAIN`) is not reused: new causes get new labels, per the brief's :158.

No unlisted contradiction remains that I found. One brief rule (:155, words: "never a seat name") meets the lane name in BACKLOG. Ruling 9 ("as drafted") keeps "lane ROSTER-NOTES", and the FINAL Item 4 says so.

## UNCHECKED (with why)
- Whether the sketch compiles, and its fmt/clippy layout (for example a possible `clippy::useless_vec` on the fixture's `vec![…]`). Reason: no builds allowed.
- X-9's effect at the deputy's intake and in `propose`. Reason: reasoned only; no run allowed. The FINAL routes a false reading through T1.
- The expected counts: (p1) 8/0, (p2) 7/1, suite 356 and 40 result lines, red green 265. Reason: arithmetic on [V:50], [V:69] and [V:170]; nothing run.
- `rustc -V` through the `<rn2>` links. Reason: not run.
- The exact time of day Q4 was raised (the FINAL says only "2026-12-12"). Reason: the STATUS gives no time on its STOP Q4 section. The date follows from order: the redaction scan of 12-12 02:3x comes before it, and ADDENDUM-1 answered it at 03:44 the same day.
- Whether the lane's STATUS or logs change between my read (09:2x) and issue. Reason: the FINAL tells the seat to count again before editing.
- The verdict is modified in the Friday working tree (the drafter saw ` M`). I read the working copy, as the seat will; I did not compare it with the committed copy.
- Crypto tests' sensitivity to load or timing (for Closing (c)'s re-run rule). Reason: crypto test bodies were not read.

## Questions that are Friday's to rule (safest form written into the FINAL; flagged here)
1. **The folder name.** Your ruling says "a new /private/tmp/rn2 folder"; the FINAL keeps the candidate's `/private/tmp/rn2-<6 hex>`, which is always new. Rule whether the literal `/private/tmp/rn2` is wanted.
2. **Clippy and crypto.** Ruling 4 adds crypto to the suites. The FINAL does NOT add `-p coagent-crypto` to clippy or to the `--list` check, because clippy on crypto would lint main's code, which the seat cannot fix. Rule if wanted.
3. **A named-assertion red at the head.** T5 is a red at the named assertion at the head in (p1). The FINAL STOPs at once (`STOP Q7`, no re-run): ruling 7 speaks of fixture-line reds only. Rule whether one re-run applies here too.
4. **Fewer deciders under X-9.** If X-9 moves fewer than three deciders, the FINAL records it in STATUS and in FOR THE CHECK BRIEF only. BACKLOG entry (b) stays as worded, which is true either way. Rule whether BACKLOG should name the deciders.
5. **The slot-rule wait.** It has no bound (finding 19 and the walk). Kept as in the model; rule whether to bound it.
