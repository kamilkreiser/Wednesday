# Drafter notes: ROSTER-NOTES fix order (ADDENDUM-2), 2026-12-12

Candidate: `2026-12-12_coagent_RN2-fixorder_candidate_UNREAD-BY-FRIDAY.md` (this folder).
Proposed name to issue it under: `2026-12-12_coagent_ROSTER-NOTES_ADDENDUM-2_fix-round-after-no-go.md`. Checked by Python: it holds none of merge, push, start, deploy, continue, resume, archive, begin, proceed; the control word `round` is found.
ADDENDUM number: **2**. COUNTED: `ls briefs_drafts | /usr/bin/grep -i 'ROSTER-NOTES_ADDENDUM'` lists 3 files: `ROSTER-NOTES_ADDENDUM-1_answer-Q4.md`, `ROSTER-NOTES_ADDENDUM-1_second-reader_findings.md`, and `QA-ROSTER-NOTES_ADDENDUM-1_answer-Q6-Q3.md` (that one is the check seat's). Control: `ROSTER-NOTES` matches 10 files. The highest addendum for this lane is 1.

**Which main my figures rest on:** `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`. READ: `git -C R ls-remote origin main roster-notes audit-notes` at 09:06:13 AEDT gave main = 1d4f136d…, roster-notes = 846fcbcc…, audit-notes = 190b740a…. This is the same main Friday read at 08:39. Every figure below rests on that read.

## FOR FRIDAY'S RULING (each written into the order as ruled, or as the gap needed; raised here)
1. **STATUS :151 also carries the false figures.** The verdict cites only `:63` (finding 2). COUNTED: `12 / 10 / 10 at the committed seeds, 28 / 14 at mine.` appears twice, at `:63` and at `:151` (the landing row iii). The order corrects both lines (Item 3 (a)). Rule whether `:151` is in scope.
2. **STATUS is corrected in place.** Rulings 3 and 4 say "STATUS line corrected". The order edits the named text in place, appends a "(corrected … under ADDENDUM-2)" suffix, and quotes old and new under the new heading. The other choice is append-only correction lines. Rule which.
3. **A fresh run for the figures is conditional.** Ruling 3 says "from the seat's own logs or a fresh run". I READ the seat's own logs and they exist: `coagent/tools/tmp/rn/logs/final/prop_head_<seed>.log` give 10 / 12 / 28 at the committed seeds and 10 / 14 at its own seeds. So the order uses the logs. It allows a one-seed release re-run (heavy) only if a log is missing or differs. That is a heavy run outside ruling 6's Closing list; departure (6) says so.
4. **The suite leaves out crypto.** Closing (c) runs `-p coagent-roster -p coagent-proto` (the brief's Final (b)), expected 272. Main changed coagent-crypto (7 paths) and the roster builds against it. The check's tree A ran roster+proto+crypto (355/0). The order does not add `-p coagent-crypto`; with it the expected count would be 356 [DR]. Rule whether to add it.
5. **The dependants are not run beside main's crypto and proto.** No run of audit, audit-host or daemon tests holds the lane together with main's crypto and proto. The check's 417/0 used D's crypto and proto, and its tree B ran roster+audit at 628/0. Ruling 5 (no differential) and ruling 6 (the Closing list) leave this out, so the order leaves it out too. It is flagged in the FOR THE CHECK BRIEF section for Friday to decide.
6. **The outcome table has 8 rows, not the 5 kinds listed.** Ruling 2 lists five kinds. The order has T0 to T7. The extra rows are:
   - T5: the test is red at N on the named assertion, or another test of the file is red at N;
   - T6: a void build;
   - T7: X-9 fires with the wrong list, or another file test fails under X-9.

   Walk, (p1): a compile failure is T4. New passes and the other 7 pass is T0. New passes and another fails is T5 (second sentence). New fails on the named assertion is T5 (first sentence). New fails elsewhere is T2.
   Walk, (p2): read T6 first. A build failure is T4. New passes is T3 (whatever the others do). New fails on the named assertion with the exact six labels and the others green is T1. It fails there with another list, or with the six labels and another test red, is T7. It fails elsewhere is T2.
   Each result lands in exactly one row.
7. **A fixture-line red stops at once (T2), with no re-run.** The model's R2 allowed one re-run (the daemon tests were timing-bound). The roster tests are deterministic except for keys generated at run time, so I chose STOP Q7 at once. Rule if a re-run is wanted.
8. **One collected assertion instead of three per-decider `assert_eq!`.** The test gathers the result of all 12 twins into a `missed` list and asserts it is empty. Each comparison is still exact equality with `Err(CandidateRemoved)` / `Some(CandidateRemoved)`. The point: one run under X-9 then shows all three deciders accepting the second device's twins (six labels), not only the first panic. Rule if you want one `assert_eq!` per decider instead; X-9 would then fail at the starter's-intake assertion only.
9. **The lane's name in BACKLOG.** The BACKLOG entries say "lane ROSTER-NOTES", which is also the seat's name. The brief's section 5 says repository words name "never a seat name". The lane's own committed entries at H already use `ROSTER-NOTES` as the lane name, and the check's names scan passed them. Commit messages in the order name neither. Rule whether BACKLOG should say "this lane" instead.
10. **x9.diff is a normal-format diff, not a unified one.** `<ev>/M/x9.diff` is `1000c1000` with `<` and `>` lines. The model's "lines beginning with space or `-`" wording would match nothing, so the order says "the line after `< ` / `> `". Not a disagreement; it matters for the check brief too.
11. **The new test is not run against the base.** The brief's Final (e) ran each new test against its old self at the base. Ruling 2 replaces that with the X-9 proof, so the order does not ask for a base run. At the base the test would fail on the first device too [DR].
12. **The deputy's intake and `propose` are covered only by reasoning.** The STOP labels Q5 to Q8 continue from Q4, and both lane STOP labels and STATUS were COUNTED. But the verdict tested X-9 only at the starter's intake. That the deputy's intake and `propose` also accept the second device's twins under X-9 is [DR]: each reads a chain advanced through `apply_with_report`, `deputy.rs:1246`, READ. If either refuses under X-9, T7 stops the seat.

## Findings against the verdict
- **Line counts in (G):** the verdict gives "2493 = 2447 + 46"; `wc -l` gives 2 492 = 2 446 + 46. The bytes are the same: `cmp` of `<ev>/G/A_result.md` against my computed merged file is silent, and `A_other.md` = M's blob and `A_yours.md` = H's blob (`cmp` silent). The check counted one more piece per file, a counting convention. COMPUTED.
- **Finding 2 misses STATUS :151** (point 1 above).
- **Confirmed, READ at H:** lib.rs:1000 is `                for k in removed {` (COUNTED: line 1000, count 1); check_transition's loop over new removals is :1047-1058 (the verdict says :1047-1057); the record block is :994-1013.
- **Confirmed by count:** six shared-log pairs (finding 7), and that the AFTER-BLIND's 7 is wrong.
- **Confirmed:** D..MG = 40 paths, as the verdict's (G) says. D..MG = 27 commits is new; the verdict gave D..M = 8 for the older main fc59c31.
- **Confirmed from the seat's logs:** classes per seed are head 110/110/109 and base 109/109/108, as the verdict measured.
- **The verdict file is modified in the working tree** (git status shows ` M` on gate_ROSTER_NOTES_verdict.md at session start). I read the working copy (250 lines). The lines I cite are from that copy.

## Findings against Friday's earlier briefs
- **Brief section 5 vs the lane's committed words** (point 9 above). The brief's words rule forbids a seat name, but the lane name equals the seat name. This was never ruled.
- **Brief section 6 three-dot form:** after a merge-in, the brief's `git diff --name-only <base>...HEAD` lists main's paths too. The order replaces it (departure 2), as the model did.
- **The brief's Final (b) suite** never named coagent-crypto, though the roster builds against it (point 4 above).

## What I read
- **Whole:**
  - the verdict (250 lines);
  - the lane brief (254 lines; 1-185 and 186-254);
  - ADDENDUM-1 (93 lines);
  - the lane STATUS (179 lines);
  - the model ADDENDUM-6 (380 lines; 1-269 and 270-381);
  - rn_removed_keys.rs at H (461 lines);
  - `<ev>/M/qa_x9_probe.rs`;
  - `<ev>/M/x9.diff`;
  - scripts/red-controls-roster.sh at H, lines 1-24 and 155-243 (the rows section 25-154 only by program);
  - scripts/env.sh at H.
- **In part:**
  - lib.rs at H: 440-470, 510-525, 960-1135, plus a grep for `removed`;
  - the helper modules' function lists, with common/mod.rs 1-20 and 50-75, deputy_common/mod.rs 1-35, 160-191 and 205-220, and prop_common/mod.rs 40-55 and 86-131;
  - BACKLOG at H 2280-2325 and M's last 12 lines;
  - `<ev>/M/M_summary.txt` (first 30 lines), P9_x9p.log and P9_hp.log tails;
  - `<ev>/G` listing;
  - the seat's prop logs (reach lines only) and saved test list (counts only).
- **Not read:**
  - deputy_intake.rs, intake.rs and proposal.rs bodies beyond the grep hits (record-test lines :305, :488, :357);
  - deputy.rs beyond :1246 by grep;
  - docs/ROSTER.md;
  - the QA check brief, the AFTER-BLIND, the QA ADDENDUM-1, and the second-reader findings files;
  - `<ev>` folders F, P, R and the X-1 to X-8 diffs.

## Every figure, with its command (R = the project repo, read verbs only; S = my scratch rn2 folder)
- **Refs** (READ): ls-remote as above. `cat-file -t` = commit for H, M, D, AN. `merge-base H M` = D (82617ae). `merge-base --is-ancestor M H` rc 1. `rev-list --count` D..H 15, D..M 27.
- **Paths** (READ): `git diff --name-only D H` = 17, `D M` = 40, `comm -12` = BACKLOG.md only. Main by top folder: apps/desktop 21, coagent-cli 5, coagent-crypto 7, coagent-proto 1 (handshake.rs), coagent-relay 3, docs/CRYPTO-GLUE.md 1, red-controls-pair.sh 1, BACKLOG 1. `git diff D M -- crates/coagent-roster | wc -c` = 0. `git diff --stat H M -- scripts/env.sh` is empty.
- **BACKLOG** (COUNTED, Python over the `git show` blobs saved in S):
  - D 428 997 B / 2 279 newlines; H 437 552 / 2 325; M 462 494 / 2 446; markers 0 in each.
  - D is a prefix of H and of M; control: D with its first byte flipped is a prefix of neither.
  - The lane added 8 555 B, 46 lines.
  - Merged = M + the lane's bytes: 471 049 B, 2 492 lines, blob 21eaee4fdfb6179c92741ebf564e22cda574f4f8 (COMPUTED; controls: the helper's M blob 21cb1bdd… and H blob 0397d5ae… each equal `git rev-parse`).
  - `12 / 10 / 10`: count 1 in H (line 2320), 0 in M, 1 in merged (line 2487).
- **Merged tree** 82e561f03927a58181621188ab6aa5452edee79b (COMPUTED two ways from `ls-tree -r -z` listings):
  - way 1 = M's tree + the lane's 16 other paths from H + the merged BACKLOG; way 2 = H's tree + main's 39 other paths from M + the same BACKLOG. Both agree.
  - Controls: the helper recomputed M^{tree} b1b36a1c… and H^{tree} b473598e…, equal to `rev-parse`.
  - Subtrees from the same helper: proto 17f95b5f8baf73fd61af16ba99330deaf25bf3e8 (new); roster 8f38f3e2…, crypto c7d539fd…, apps c7c8b601… and audit 12983733… each equal `rev-parse` (controls).
  - Cross-check: `<ev>/G/A_result.md` is `cmp`-identical to my merged BACKLOG.
- **Object ids** (READ, `git rev-parse`):
  - at H: roster src tree 8e6329f5…, build.rs bd02eb2f…, red script e6665a59…, ROSTER.md a2d95785…, envelope.rs eff0511e…, lib.rs 0d61a6cf… (8f319be2… at M), rn_removed_keys.rs 41d91bdd…, api_stability.rs e5333abc…;
  - M0-OUTCOMES 271313ec… at H and M;
  - proto tree H 0901e1c8…, M 2169b4a3….
- **Protected files** (COMPUTED): 30 sha256 lines of the brief vs `git show` at H and at M: 0 mismatches out of 60. Control: one byte appended to gate_roster.rs does not match. None of the 30 paths is in main's 40 (`comm`); control BACKLOG 1.
- **Anchors** (COUNTED, Python `str.count`, the anchor doubled in a copy counts 2):
  - X-9 old line count 1 (it is line 1000); new line count 0;
  - rn_removed_keys.rs end anchor 1 and the file ends with it (control 2); `rn_h_` 0; `two_removal_world` 0; `#[test]` 7; 461 lines;
  - red ROWS 122, EQUIV 4; `|rn_removed_keys|` 6; shared-log groups 6 (lines 88/94, 98/99, 128/129, 146/147, 161/162, 163/164).
- **STATUS** (COUNTED at my read, 179 lines):
  - the false figures at :63 and :151; `109 / 108 / 109` 1 and `110 / 109 / 110` 1, both at :63; `None raised (Q1 to Q4 not fired).` 1 at :168.
  - STOP labels: STATUS Q2, Q3, Q4; brief Q1 to Q4; ADDENDUM-1 Q3, Q4. Control: the generic `STOP Q<n>` occurs 8 times in the brief.
- **Seat's logs** (READ / COUNTED):
  - reach class lines: D3B0 10, 0BAD 12, 5EED 28, 2785 10, 43B5 14;
  - `^reach: ` lines: head 110 / 110 / 109 (committed seeds) and 109 / 110 (its own); base 109 / 109 / 108;
  - the saved list list_head_roster_proto.txt has 271 `: test` lines (the check's list_h.txt also 271).
- **Crypto build.rs at M:** `COAGENT_RED_ROSTER` 0 lines; control `COAGENT_RED` 18 lines. Roster build.rs `COAGENT_RED_ROSTER` 10 lines (COUNTED, `/usr/bin/grep -c -i`).
- **Proto `#[test]` lines:** 7 at D and 7 at M (READ, `git grep -c` summed).
- **Disk and load at 09:10:** /Volumes/Laptop-DEV 10 GiB available, /System/Volumes/Data 142 GiB; load 6.52 6.11 6.52 (READ). No `rn2-*` folder exists in /private/tmp (COUNTED 0; control `qro-`/`dl6-` = 2).
- **Worktree path** (READ): `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes` exists. Its `.git` points at `2_Project_Files/.git/worktrees/roster-notes`; STATUS :10 names the same.
- **Expected run figures** (REASONED, not measured):
  - 272 in the suite, from 271 [V:50] + 1;
  - GREEN 265 in the red script, from 264 [V:69] + 1;
  - 34 result lines [V:50];
  - (p1) 8 passed;
  - (p2) 7 passed, 1 failed, with the six labels.

## Could not establish
- **Compiling:** whether the sketch compiles as written, and what layout `cargo fmt` will choose. It is [DR] and uncompiled.
- **Expected results under X-9:** at the deputy's intake and in `propose` (reasoned; the verdict probed only the starter's intake).
- **STATUS anchors may move:** the seat's STATUS could change before the order is issued, which would move my STATUS anchor counts.
- **Main may move:** main could move again before the seat reads the order. A1 (1) stops it in that case.
