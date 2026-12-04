STARTABLE: YES (after Tuesday's stamp; stamp_check.py exit 0, 98 of 98 claims measured)

# B2610 drafter report: kit X257, round 2 of 2 for lane X255 (pull request 178)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2610_SEAT-X257_oxpd2-x255-round2-plain-jobs-fix.md`, 49569 bytes, sha256 `fe675288a7f7fcdc2f7c5eb548eff03b0e9bacef2951642cb47d235316a50125` (at 04:12:59). Sidecar `.measured` 14159 bytes, 98 lines, `stamp_check.py <kit>` rc 0. 9 slot lines unfilled (S1 to S8 and READ-WHOLE), as the template wants.
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s395/d2610/` (`<d>`); the seat's tools in `<d>/seat-tools/`. Drafter clocks: first `date` 03:54:45, last 04:12:59 AEDT.

## BLUF
- ONE new commit on `d09dc846` (FIRST), same branch, two files changed (`build/tests/test_oxpd1_edition.py` +33/-11, `build/tests/test_release_followups.py` +41/-12). Against BASE `e5faf6b5` the pull request still has the same 3 files. `ci.yml` and `release_guard.py` byte-equal to FIRST. 0 new `def test_`: Ran 159, FLOOR 159.
- M1: `plain_jobs` keeps reading a job after `    steps:`; every line there must start with 6 spaces, or the job is out.
- M2: only lines under `jobs:` are read as jobs. There, a line that is neither a `JOB_KEY` nor a line of an open job empties the set. Also empties it: a job named twice, and a column-0 line that is neither a comment nor `key:`.
- K25 gets 14 new rows (13 red at FIRST, 1 quiet). K23 plants RuntimeError, ValueError and OSError (m3 taken).
- 25 mutant rows: round 1's 17 byte for byte, plus 8 new.
- Gate: ONE G1, round 2 of 2, the LAST.

## Prototype result (MEASURED, `<d>/proto2`, a copy of FIRST's tarball)
- FIRST whole unittest: `Ran 159 tests`, `OK` (`<d>/runs/head.out`).
- Red first, after `apply_followups_b2610.py` only: `Ran 159 tests`, `FAILED (failures=13)`. All 13 are K25 subtests (`awk|sort|uniq -c`), 0 ERROR (control: FAIL count 13 in the same file).
- After `apply_edition_b2610.py`: `Ran 159 tests`, `OK` (`green.out`; `green2.out` again after the mutants).
- Mutants: `MUTANTS: 25 of 25 MATCH, 25 of 25 undone equal` (04:05:47 to 04:09:52, every row `Ran 159`).
- Which subtests each new mutant turns red:

| Mutant | Red subtests |
|---|---|
| mTailUnread | 7: the 6 key rows and the comment row |
| mCommentSkipped | 1 |
| mFoldedKeyRead | 1: the line before the first job key |
| mDuplicateJobRead | 1 |
| mColumnZeroRead | 1: the tab row |
| mFoldAndTailUnread | 11: includes the three `windows` rows |
| mSwallowTypedWalk | 4 |
| mSwallowTypedMember | 2 |

- `mutants_c3.py --list`: `LIST: 25 mutants, 1 suites, 6 cells`. The first 17 rows equal round 1's JSON (python compare True).
- `checks_x257.py` over the scratch git `<d>/g-check` (commits BASE, then FIRST; index = prototype): `CHECKS: 11 of 11 PASS, 11 of 11 controls FIRED`. The first run printed 10 of 11 because my own CHECK 11 counted a literal the docstring also holds. I fixed the program, not the cell, before taking the sha256 in the kit.
- `repo_rules.py` in g-check: `RULES: clean (1113 files)`.
- `words.py`: over the 74 added lines and the sample message, `WORDS: clean (2 files)`; `--control` `CONTROL FIRED: 13 of 13`.
- Predicted sha256:
  - edition `fd8d0b3ce649921149ee233748c5539c4dd22550d4b1993f3b6db9637d1b9d87`
  - followups `7e852452bf42546571cb69891abdd8b32251ea9e090e557bdfd3605e7ba5ffde`
- Narrowing evidence (scratch, not committed):
  - `<d>/tools/fuzz_subset.py`, 2 x 3000 random line edits of the real ci.yml: new plain set not a subset of the old 0 times; a finding of the old read lost 0 times. Control: the reverse inclusion fails 1897 and 1902 times.
  - `<d>/tools/probe_edges.py`: the verdict's exact M2 shape (`windows: # c` plus an image step after the windows edition guard) gives `[]` at FIRST and `[('linux', 7), ('linux', 19)]` at the prototype. A flow job, `---`, and lines of 1, 3 or 5 spaces are all caught. The real workflow is unchanged: 4 plain jobs, `[]`.

## Facts re-measured (instruments)
- Commits and pull requests:
  - `commits/main` = `e5faf6b5`, 03:54:50 (main has not moved).
  - `compare e5faf6b5...d09dc846`: ahead 1, behind 0, 3 files.
  - `pulls/178`: open, head `d09dc846`. `pulls/179/files`: 5 UniversalPrint paths, disjoint from this lane.
  - `matching-refs/heads/b2605c`: one ref, at FIRST.
- Ruleset `rules/branches/main`: `strict_required_status_checks_policy` false. So the seat does not rebase or merge main if main moves on other paths.
- File hashes: FIRST's four files have the predicted sha256 of kit X255 (be7cb3ef / 42d29c2e / 2037b37c / a0cf1db2). BASE tarball: 234b3e6e / d6555d55 / d9a2b650 / a0cf1db2.
- Five runners (clone, hosted3, mutants_c3, run_mut, words) have sha256 equal to kit X255's table.
- `ls .tools | grep -i -c 'x257|b2610'` 0 (control x25: 6). `ls Briefs | grep -i -c 'x257|b2610'` 0 (control x255: 2).
- tmux at 04:11:45: one OXPd pane live, `%1427 Datasec/OXPd2-X253`, for S3.
- Line positions: FIRST `plain_jobs` :111, `head = None` :139, `jobs()` :93-:108. Prototype :67, :113, :132, :140, :146, :154, :162 (all by `grep -n` / `sed -n`).

## D-decisions (the drafter's; each a Q at the stamp)
- **D1 stricter than the verdict** (Q-D1): any line after the steps with fewer than 6 spaces takes the job out, comments included. The verdict's `^    \S` is a subset. Today's 4 jobs stay plain (green run).
- **D2 wider than the verdict** (Q-D2): two more fail-closed branches, each with its own row and mutant.
  - A job named twice. At FIRST, a second `linux:` job appended was plain and `jobs()` merged both jobs' steps.
  - A column-0 non-key line (a tab or `---`).
  - Also, `JOB_KEY` lines outside `jobs:` (the `on:` triggers) are no longer read as jobs.
- **m3 taken** (Q-D4): one loop, no new method, two mutants. Remaining named limit: a swallow typed to a class nobody plants (`KeyError`).

## Where I differ from the verdict or the commission (the verdict wins where it binds; I followed it)
1. Commission point 3 says "each with its own mutant that turns it red". This cannot hold with one mutant for the three `windows` M2 rows.
   - Those rows are closed twice: by the D2 fold check, and by D1. The folded job's 4-space `    name: windows` / `    steps:` lines land after linux's steps.
   - So no single-branch mutant turns those rows red. I added `mFoldAndTailUnread`, which removes both branches as one contiguous text, and it turns them red.
   - The single-branch D2 mutant turns "a line before the first job key" red.
   - This is said plainly in the kit (THE DECISIONS), so the gate is not surprised.
2. Commission: "the test count may rise". Under `test_unit_test_floor_equals_the_number_of_planted_controls`, FLOOR must equal the `def test_` count exactly. So with FLOOR staying 159 the count cannot rise. Rows were added as subtests, as the verdict's "no new `def test_`" says.
3. Verdict fix item 1 (`^    \S`) and item 2 ("non-`-`, non-`#`" two-space lines): my rules are stricter supersets. The verdict's property is met in both. Not a disagreement on substance.
4. No disagreement with the verdict's findings. M1 and M2 reproduce exactly (my probe and the red-first run).

## Q-questions for Tuesday (each with a default; also in the kit)
Q-D1 to Q-D6 as in the kit. The defaults are:
- the strict tail;
- the two extra D2 branches;
- no .NET;
- m3 taken;
- ONE G1, round 2 of 2;
- names X257 / b2610-x257 on the inherited branch; READY at Step 0 + 75, push by Step 0 + 45.

Plus, for the stamp only:
- **S3:** pane `Datasec/OXPd2-X253` was live at 04:11:45. Its paths (Common pages) are disjoint from this lane. Default: it may run beside this one.
- **PR text:** the kit says pull request 178's title and body are Tuesday's to edit after READY. Drop the "Known limit ... trailing comment" line then; the closed-list sentence becomes true at the new head.

## UNMEASURED / NEVER RUN
- Never run by the drafter: `hosted3.py`, `clone.py`, the `mutants_c3.py` apply/undo/run modes, any push, the seat's commit, and the seat's `merge-base` and `rev-list` on a real clone. For the last two the drafter used `compare` instead.
- YAML key-order freedom and the duplicate-key behaviour of GitHub Actions are GENERAL KNOWLEDGE.
- The CI predicates of `ci.yml` are RELAYED from kit X255. The file is byte-equal to FIRST, sha256 measured.
- The last six entries of `CLARIFICATIONS.md`: not read (the seat reads them at Step 0).

## Outside-the-fences disclosure
- Writes: the kit, its sidecar, this report, and scratch under `<d>`.
- `<d>/g-check` is a scratch git I initialised with a scratch identity (`-c user.name=scratch`). It is not a project repo. My first `git init` with a `$G` variable was refused by the hook and re-run with the literal scratch path.
- One `rm -rf` of my own scratch folder was refused by the hook. Nothing was deleted: the first prototype and its runs were moved to `<d>/_old/`.
- No project file written, no Jira, no GitHub write, no mail, no board post. Git in OXPd read-only, via `gh api -X GET` only (OXPd's `GH_CONFIG_DIR`).
- Nothing written to `/tmp`. The harness put two background outputs under `/private/tmp/claude-501/...tasks/`; that was the tool's own location, not my choice.
- No `cd` used (the `(cd_unused=1)` text in one command was a no-op variable, not a cd). No decision-card command run.
- The `fleet/briefs_staged/`, scoreboard and ledger were not read.
