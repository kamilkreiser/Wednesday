# VERDICT B2709: G2 gate of branch `b2706a/x301-k25-job-key-quote-row` (seat X301, kit B2706A, lane OXR5, owed 377), round 1 of 2

Head `7635661bc859882f44735e9edea9e2140d0c9cd5`, one commit on `5ba45756fabadd0c7a90c87860b88cab49102cb2`, repo `datasecau/OXPd_2`. I am a read-only reviewer running Opus. Written 2026-12-06, 10:49 to about 10:57 AEDT (`date`).
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s448/g2709/`. `head/` and `base/` are GET tarballs with `certificates`, `.key` and `.pem` excluded: 1132 files each, and the key-path count is 0 in both the listing and the tree (positive control: `build/tests/` is in the listing 8 times). `mut/` holds one copy per mutant. Evidence is in `evidence/` beside this file. Every unittest run was the whole suite (`python3 -I -B -m unittest discover -s <copy>/build/tests`, with TMPDIR in the scratch). I wrote nothing in any project folder, made no gh write, and ran no .NET.

## Re-measured (gh api -X GET, 10:49)
- main is `5ba45756...` (committed 2026-12-05T21:22:09Z), so it has not moved. Open pull requests: 0. The branch ref is `7635661b...`.
- The compare `5ba45756...7635661b` reads `ahead`, ahead 1, behind 0, with 1 file: `build/tests/test_release_followups.py` +6 -2 `modified`. `diff -rq base head` lists that one file only.
- The head has one parent, `5ba45756`. Its four check runs (windows, linux, secret-scan, rules) are all `completed success`. The push run is 47583479065, attempt 1, success.

## The six questions
1. **The row's reach: yes, it goes through the job reader's own key rule.** I ran the seat's `probe_x301.py` on my head copy. It prints `REACH test_k25 | a later job's key followed by a quote | OTHER` and the last line `REACH k25 rows 23 TEXT 1 R6 2 OTHER 5 PLAIN 15`. `reach.py` (from B2690) gives OTHER 18 at head against 17 at BASE. The new row is not listed among the TEXT or R6 refusals; the positive controls are the tab row as TEXT and the two quoted-key rows as R6. `branch.py` traces where `plain_jobs` returns for the new row:
   - it returns at **line 170** (`elif not line.lstrip().startswith("#"): return set()`);
   - `check_spellings` gives `[]` and `check_plain` gives `[]`;
   - `JOB_KEY.match("  windows':")` is None;
   - controls: the plain workflow returns at 187 with 4 jobs; `'windows'` returns at 143 (R6, `[89]`); the tab row returns at 140 (TEXT, `check_plain [88]`).
2. **The mutants.** I ran each as a whole suite on its own copy (`evidence/mut-head.out`, `mut-base.out`).
   - Mutant 1 (`mK25QuotedJobKey`, the kit's json text): at head `FAILED (failures=1)`, with a single FAIL line, K25 `[a later job's key followed by a quote]`, `AssertionError: 0 != 1`. At BASE it gives `OK`, so it survives there.
   - Control `mK25KeyRowQuoted`: at head it fails the same row with `True != False` (the K25 pin).
   - The stricter `JOB_KEY` mutants. Each turns K25 red at the new row alone with `0 != 1`, or survives. Every one gives `OK` at BASE.

   | Mutant | At head |
   |---|---|
   | s1, trailing `["']?` | killed |
   | s2, trailing `'?` only | killed |
   | s3, trailing `"?` only | **survives, `OK`** (F1) |
   | s4, leading `["']?` only | survives, but it is equivalent (I3) |
   | s5, the class takes `'` and `"` | killed |
   | s6, the class takes `'` | killed |
   | s7, trailing `.?` | killed |
3. **The docstring.** Sentences 2, 3 and 4 are true of their cells, as measured above. Sentence 1 still says that every row except the two quoted-key rows "reaches its own rule". That is not literally true of the tab row (F2). Sentence 4 says "pins the job key pattern's own narrowness", and that holds only for a trailing single quote (F1).
4. **Unchanged files and rows.**
   - `test_oxpd1_edition.py` (sha256 `7fb9f0f8...`) and `ci.yml` (sha256 `d4c54353...`) are byte-equal to BASE.
   - The census gives 162 at both BASE and head, with 0 test definitions at column 1, and `ci.yml:253 FLOOR=162`.
   - The diff removes 2 lines, both in the docstring. All 105 row-label lines of BASE are present verbatim at head. The row hunk only adds lines.
5. **The hosted run** (job logs fetched by GET with ANSI stripped; `evidence/hosted_counts.out`) agrees with STATUS:
   - linux: `total: 5196` x2, `skipped: 4`, `failed: 0`, `GUARD: clean (48 files)`, `GUARD: clean (46 files; edition oxpd1)`.
   - windows: `total: 5196` x2, `skipped: 21`, `failed: 0`, `GUARD: clean (49 files)`, `GUARD: clean (47 files; edition oxpd1)`.
   - `GUARD: G` and `CELL-WATCH` are 0 on both legs. Positive control: the `GUARD: clean` lines are found on the same legs.
   - rules: `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1132 files)`.
   - secret-scan: `no leaks found` x3, `454 commits scanned`.
   - **CodeQL: NOT TESTED.** There is no pull request yet, so it has not run (I4).
6. **STATUS and the commit message.**
   - STATUS holds `## PRIOR WORK` with (a) to (d) and their controls.
   - Its claims match my re-runs: Ran 162/OK, the probe lines, the MUTANT lines, the log counts (`^FAIL:` 1 in each seat log, with the AssertionError lines as claimed), CHECKS 10 of 10, and the hosted numbers. The seat's logs are present under `.tools/b2706a-x301/logs/`, including `logs/mut/`.
   - STATUS FOR TUESDAY (1) predicted, as DERIVED, that the trailing double-quote mutant survives. My s3 run confirms it.
   - The commit message is 204 characters plus the Co-Authored-By line. It holds 0 seat ids, B-numbers, session ids, names, or decided/round/finding words. Negative control: a planted `_X301_ B2706A s448 decided by Kam` fires.

## Findings

### F1 (Minor): a JOB_KEY mutant that takes a trailing DOUBLE quote only survives
- FOUND: `^  ([A-Za-z0-9_-]+)\"?:\s*$` leaves the whole suite green at head. R6 accepts `  windows":`: `check_spellings` gives `[]` (`evidence/lead.out`), and `branch.py` shows it reaches the same refusal at :170. So the mutant is not equivalent; a row keyed `windows":` would kill it. That row is the kit's Q-A3 alternative, which Tuesday stamped out. The docstring's "pins the job key pattern's own narrowness" is true for a single quote only.
- Realism: low. A real widening would most likely add both quotes or a class, and those (m1, s1, s5, s7) are killed. A hand-written double-quote-only widening is unlikely.
- TESTED: s3 at head gives `OK` (`mut-s3-TrailingDoubleQuote-head.log`). The positive control is s2, the single-quote twin, killed at the new row. The negative control is s3 at BASE, `OK`. NOT TESTED: an actual `windows":` row under s3; this is DERIVED from the :170 trace.
- HOW: `python3 -I -B evidence/mut.py <scratch> head`, then the same with `base`.
- Fix: optionally, in a later test change, add one more K25 row keyed `windows":`.

### F2 (Minor): sentence 1 of the docstring still overstates "reaches its own rule" for the tab row
- FOUND: The sentence says "Every row ... is a spelling R6's spelling check accepts, so it reaches its own rule, but K25's two quoted-key rows". The tab row is accepted by the spelling check (`[]`), yet it does not reach the tail rule: it returns at :140 (TEXT). Sentence 3 then states correctly that this row fails closed before the tail rule. Read together, the two sentences are consistent only if the tab row's "own rule" means failing closed. Item 377 offered either arm, so this is wording only and changes no behaviour.
- TESTED: `branch.py` (tab row returns at 140, `check_spellings []`, `check_plain [88]`); probe `... | a tab before a key after the steps | TEXT`.
- HOW: `python3 -I -B evidence/branch.py <scratch>/head`.
- Fix: optionally, in a later change, use "but K25's two quoted-key rows and its tab row".

### I3 (Info): a mutant that takes a leading quote only survives, but it is equivalent
- s4 `^  [\"']?(...):` gives `OK` at head. Any line that starts with a quote is refused by `check_spellings` at :142, before `JOB_KEY` is read: `  'windows:` and `  "windows:` give `[2]` (`lead.out`). No input that R6 accepts can reach it. The STATUS FOR TUESDAY (2) claim holds.

### I4 (Info): CodeQL NOT TESTED
- There is no pull request yet. Tuesday should read the pull request's CodeQL check after opening it.

## Grades
Blocker 0, Major 0, Minor 2 (F1, F2), Info 2 (I3, I4).

GATE B2709-X301: GO WITH FINDINGS
