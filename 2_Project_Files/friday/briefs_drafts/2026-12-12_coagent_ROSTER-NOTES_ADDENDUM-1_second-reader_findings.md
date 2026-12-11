RO second reader: ROSTER-NOTES ADDENDUM-1 (answer to STOP Q4). 2026-12-12. For Friday. Read only; nothing built, nothing run but git read verbs, ls, grep, wc and a python width count of comment strings. Every behaviour claim below is REASONED, NOT RUN.

VERDICT: SEND WITH THESE CHANGES (11). The ruling (b) is sound. The changes are made in RO_addendum_FINAL.md.

## Edits (numbered, rated)

1. HIGH. The ruled-exception sentence was missing. The ruling says the addendum must call this "a ruled exception to the brief's rule on existing tests, for this one test". The candidate never said it. Added, in those words, at the top of the ruling section.
2. HIGH. The candidate did not quote the brief lines it departs from. Added: brief `:239` (RULING 6, "Nothing else in `tests/deputy_intake.rs` … changes"), `:86` (Item C, "nothing else in either test changes"), `:108` (Owned, "item18 only, RULING 6"), `:158` (STOP Q3 frequency). Said that this is not a `STOP Q3`.
3. HIGH. `docs/ROSTER.md:577` (8.4 storage table) says item18 holds "(250 held, 251st applies)". The edit makes this false, and the candidate's fence did not allow fixing it. Added to section 1: old `(250 held, 251st applies)`, new `(253 held, 254th applies)`. Point 6 now checks the docs hunks too.
4. HIGH. Outcome table overlap: "another existing row changes result (alone or in the whole run)" and "the second whole run differs anywhere but :130" both covered a row changing in the whole run. Repaired: outcome 4 is rows run alone; outcome 11 is the whole run.
5. HIGH. Outcome table gaps: (a) a bound below 256 met at 253 to 255 had no line (now 5); (b) item18 red in the normal build and another test changing were merged into one sentence (now 5, 6, 7); (c) fmt, clippy, the diff-scope check and the redaction scan failing had no line (now 10); (d) row `:130` RED alone but NOT-RED in the whole run had no line (now in 11); (e) whether the release property or the differential is re-run had no sentence (now stated: not re-run, because neither reads the changed file and `src` does not change; point 6 is the proof).
6. MEDIUM. `deputy_intake.rs:629`, the second item18 test's comment "As item18: … versions up to 251", becomes false once item18 goes to 254. The candidate's "every other line … unchanged" forbade fixing it. Added with new text of 98 characters. This is a comment in the second test; it is covered by the ruling's clause on stale comments, like `:676`.
7. MEDIUM. The candidate added a third comment line after `:493`. The ruling says the assertions and comments of item18 that state the figures change "and nothing else in the test". An added line is something else, and it moved the panic line from `:597` to `:598` (the source of the drafter's `:600` / `:598` confusion). Removed. The file now keeps its line count. The panic stays at `:597`. The sum 253 + 2 + 1 = 256 stays stated in the addendum, the docs sentence and BACKLOG.
8. MEDIUM. Section 1 now gives old text and new text for every line (the candidate gave only new text for `:492-493`, `:540`, `:676`). Each old text was checked against `git show 4d28f76:` byte for byte by reading.
9. LOW. The "Why not (a)" paragraph said the seat's (a) counts `evidence_unkept`. The seat's (a) counts `evidence_kept + evidence_unkept` (STATUS :112, 5 here). Reworded to "pairs seen … four of which the session does not hold". Same figure, 257.
10. LOW. The base comparison read "(250 + 2 + 4, where 252 and 254 did not fire)", in the opposite order to the sentence before it. Rewritten: without the admissions 254, without the pairs 252.
11. LOW. Section 4 now says the push stays part of Final (g), after every point of section 2, with `git ls-remote origin roster-notes main` recorded. The candidate only said it in the outcome line. "What Friday read" is widened to the lines this reader read. The red-script rule is cited as `:190-197`.

## Line numbers and quotes of the candidate at 4d28f76 (all READ)
- `deputy_intake.rs:489` (fn), `:492-493` (comment, 251/250), `:502` (`< 251`), `:540` (stale comment), `:576-579` (kept assert, text), `:580` (unkept 4), `:581` (`roster_versions, 250`), `:582-586` (`evidence().len()`), `:595-597` (member `apply_roster`, panic text on `:597`), `:600` (`roster_versions, 251`), `:606` (kept 1), `:626` (second test), `:629` (comment, 251), `:638` (`< 251`, second test), `:676` (stale comment), `:711-714` (tuple assert): all as quoted.
- The `:600` / `:598` question is settled. `:600` is the assertion line at `4d28f76`, so the candidate is right. `:598` was where the panic line would move with the added comment line. With that line removed (edit 7) the panic stays at `:597`.
- `deputy.rs:1236-1243` is the red (comment :1236-1237, test :1238-1240, return :1242). `keep_evidence` is :1335-1365 with doc, fn from :1339. `accounting` is :1213-1221, with `roster_versions` = `self.roster.seen.len()` at :1215.
- `lib.rs:675` reads `b.version > MAX_VERSIONS`. `MAX_VERSIONS` = 256 at `lib.rs:88`. `seen` is inserted only at :924 (start) and :1021 (apply).
- `intake.rs:507` reads `roster.version() >= MAX_VERSIONS` (check 8, `VersionBound`).
- `red-controls-roster.sh:130` and `:131` are as quoted. The RED rule is at :190-197: cargo exit not 0, `test $test ... FAILED`, the banner, and `grep -qF` of the text anywhere in the log.
- `docs/ROSTER.md:711-714` is as quoted.

## My walk of item18 with 253 versions (`< 254` at :502) [REASONED, NOT RUN]
- `versions` holds r1..r254 (the loop stops at len 254). `top` is version 254. Each version from r4 on is `restamp`ed, so the grant epoch of `top` is 254 (`deputy_common:36-43`).
- `session_at(v0, v2, r1, r2..)`: v2 is first listed in r2 (`:495-499`), so the chain starts at version 2 (`deputy_common:168-173`) and applies 3..=254 (252 applies, `:174-176`). Before each apply, admissions and evidence are 0. The largest `seen` before an apply is 252 (before applying 254). Under the red 252 < 256 and no fire. In the normal build the largest version is 254 ≤ 256. `seen` ends at 253. The deputy chain (v1, also first in r2) is the same: 253.
- `DeputyIntake::new(dep.view())` and three `receive` calls against `top`: `src/deputy_intake.rs` compares `at_version` with the held version only (`:200`, `:209`, `:265`). It has no numeric version bound (grep for MAX_VERSIONS: 0 hits in that file; the same grep finds 4 hits in lib.rs).
- a0, a1: the epoch is `epoch_of(top)` = 254, a u64. No bound applies.
- Five conflicts by v1: one pair is kept (holder v1), four are unkept (`deputy.rs:1352-1363`).
- `:575` admissions 2, `:577` kept 1, `:580` unkept 4, `:581` NEW 253, `:583` evidence 1.
- `next_plain(member.roster())` gives version 255 (`checked_add`, deputy.rs ~:293-296; refused only past u64::MAX). `settle` validates it with `validate_body`, and 255 ≤ 256.
- `:596` member `apply_roster(r_next)`:
  - Normal build: `lib.rs:675` gives 255 ≤ 256; the chain is contiguous, so the apply goes ahead.
  - Red `admissions_share_roster_store`: 253 + 2 + 1 = 256 ≥ 256 gives `TooManyVersions`, and the panic at `:597` reads "a roster version was refused because of admissions: TooManyVersions".
- `:598` dep apply. Normal build: ok. Under the red it is not reached; its own sum would be 253 + 2 + 0 = 255.
- `:600` NEW 254 (`seen` holds 2..=255). `:603` admissions 0 (the epoch changed). `:606` kept 1.
- `intake(&v[0], &r_next)`: `RosterChain::start` at 255 is ≤ 256. `ProposalIntake::new` is next. Then `receive` of a proposal at 255: check 8 tests 255 ≥ 256, which is false, so it passes. `:616` pending 1.
- Every bound I found, and whether 253, 254 and 255 stay inside it:

  | Bound | 253 | 254 | 255 |
  |---|---|---|---|
  | `lib.rs:675` (> 256) | inside | inside | inside |
  | `intake.rs:507` (≥ 256) | inside | inside | inside |
  | `deputy.rs:1238-1240` (red only) | inside (sum 252) | inside | inside |
  | `next_plain` / `next_with_cap` `checked_add` (u64) | inside | inside | inside |
  | `src/deputy_intake.rs` | none | none | none |
  | Helpers (`common::next` `version += 1`, u64; `prop_common::proposal` and `body` copy `at_version`; `deputy_common::adm` u64 epoch) | none | none | none |

  The only sum that reaches 256 is the red's at `:596`. One further note: with 254 member versions, r_next would be 256 and intake check 8 would refuse at `:612`. So 253 is the largest count item18 can take, and it is the count that meets the red exactly.
- Without the 2 admissions: 254, no fire. Without the kept pair: 255, no fire. Without both: 253. So the red fires only on the sharing.
- Edge control (`< 253`): seen 252, 252 + 2 + 1 = 255, so no fire. The test is `ok` under the red. The assertions are 252 and 253.

## Row :131 and other rows
- `:131` `evidence_unbounded` on the same test with 253 versions: all five pairs are kept (`deputy.rs:1347-1348`). The first panic is at `:576-579`, "more evidence was kept than the bound", so RED. Nothing before `:576` depends on the evidence rule.
- Rows whose named test is either item18 test: only `:130` and `:131` (`git grep -F item18` over scripts: those two). Control: `item17` gives 2 hits in the script.
- Other rows on the `deputy_intake` target: `:126`, `:127` and `:133` are item16 tests on the file's own `world()` fixture (`deputy_intake.rs:27`). They do not read item18's fixture and are untouched.

## Other tests or rows resting on 250 / 251 (search with control)
- I ran `git grep -n -w -E '250|251|252|253|254|255'` over `crates/coagent-roster`, the red script and `docs/ROSTER.md`. The item18 hits are `:492`, `:493`, `:502`, `:581`, `:600` and, in the second test, `:629`, `:638`. The doc hit is `docs/ROSTER.md:577`. The rest are unrelated: `lifetime.rs:69`, `limit.rs:53`, `qa_r2.rs:279` and `qa_settle_gate.rs:154`, `:179`, `:330-332`, each on its own fixture. Control: `-w 256` gives hits in 8 files.
- Repository-wide `git grep -i -E '250 (held|versions|roster)|251st|251 versions|item18'` outside deputy_intake.rs finds BACKLOG.md:2291 (kept/unkept only, no 250/251), the docs rows :577-583 and the red-script rows :130-131. `:577` is the only figure that rests on 250/251 (edit 3).

## OUTCOME TABLE (as placed in the FINAL, section 5)
1. Row `:130` is RED at `:597` and every point of section 2 holds: the seat records them, pushes `roster-notes`, and ends with `READY FOR QA ROSTER-NOTES`.
2. Row `:130` fails on another line or another text: STOP Q4 AGAIN.
3. Row `:130` is still not red: STOP Q4 AGAIN.
4. Row `:131` or another row run alone changes result: STOP Q4 AGAIN.
5. Item18 fails in the normal build on a version bound (253 to 255): STOP Q4 AGAIN.
6. Item18 fails in the normal build for another reason: STOP Q4 AGAIN.
7. Another test of the normal build changes result, or the count is not 271: STOP Q4 AGAIN.
8. A compile error: STOP Q4 AGAIN.
9. The edge control is not ok under the red: STOP Q4 AGAIN.
10. fmt, clippy, the diff-scope check (a byte outside the three files included) or the redaction scan fails: STOP Q4 AGAIN.
11. The second whole run differs anywhere but `:130`, or `:130` is not RED in it: STOP Q4 AGAIN, and no third run.
- Re-runs: the release property and the differential are not re-run. The release property is deputy_props.rs over src. The differential harness, its helpers and src are all unchanged. A change there is outcome 10.
- I checked for overlap: each failing result maps to one line (alone versus whole run; normal versus red build; item18 versus other tests; version bound versus other cause).

## Section f / g checks
- Exact bytes are listed: file, line, old text and new text, for all eight test lines and the docs line, and the docs sentence is quoted whole. The BACKLOG entry is given in substance, and it says "the coordinator's ruling".
- Both ways: point 2 (red) and point 3 (edge ok), plus the normal build (point 1).
- STATUS section and Final (g) push: stated. `STOP Q4 AGAIN` form: stated (brief `:158`).
- FORBIDDEN: nothing named in it is forbidden. It touches `tests/deputy_intake.rs` in its two item18 tests only (owned, brief `:108`), `docs/ROSTER.md` and `BACKLOG.md` (owned). Scratch goes under `tools/tmp/rn/<6 hex>/` (brief `:152`). No protected file, no `src`, no script and no Cargo file is touched.
- Addendum name: no ROSTER-NOTES addendum exists. `ls briefs_drafts | /usr/bin/grep -i -c 'ROSTER-NOTES_ADDENDUM'` gives 0; the controls `ROSTER-NOTES` and `AUDIT-NOTES_ADDENDUM` give 4 and 5.
- SENT-TIME count in the FINAL: 1.

## NOT ESTABLISHED
- Every figure of the walk is REASONED, NOT RUN: that item18 stays green with 253 versions, that the red fires at `:597`, and that the edge control is ok.
- `settle` body: I did not read it whole. I read only its version and epoch lines (deputy.rs ~:280-505, by grep). I relied on its `validate_body` for the ≤ 256 check.
- `ProposalIntake::receive` checks other than check 8: not read for version use beyond `:495-511`.
- `apply_admission`'s rules (`check`): not read. The admissions' epoch moves from 251 to 254, but the relation to the grant's epoch is the same as at base.
- Whether `cargo fmt --check` accepts the new comments: there is no rustfmt.toml at 4d28f76. The default rustfmt neither wraps nor errors on comments, and every new line is ≤ 100 characters. NOT RUN.
- The count of 12 tests in `deputy_intake` and 271 in roster + proto at the head are the seat's figures.

## Findings against the coordinator
1. The ruling names ":540 and :676" as the stale comments. It misses `deputy_intake.rs:629` and `docs/ROSTER.md:577`, which become false because of this ruling's own edit (edits 3, 6).
2. The ruling's phrase "and nothing else in the test" conflicted with the candidate's added comment line. The candidate went past the ruling, and the coordinator's brief to me did not flag it (edit 7).
3. This repeats RULING 6's root cause: the brief's NOT ESTABLISHED (`:221`) listed "the exact current assertions of item18" as unread, and the ruling was given without closing it. Item18's second test was also never named by the original lane text as sharing the fixture figures.

## Rules
I used no `cd`, no fetch, no status, no checkout, no build and no cargo. I used git read verbs only (`show`, `grep`, `ls-tree`, `rev-parse`). I wrote only in the scratch `ro/` folder, including `ROSTER_4d28f76.md`, a `git show` copy of docs/ROSTER.md used for reading. Two greps were case-sensitive, and the hook advisory flagged one of them: the helper listing. It was a listing, not an absence claim. One `git grep -E '\bseen\b'` returned nothing because git grep's ERE has no `\b`. I did not report that as an absence: I re-ran it with `-F 'seen'` and a control (`MAX_VERSIONS`, 4). One `cut -c` was used on a listing of hits, not to report an absence.
