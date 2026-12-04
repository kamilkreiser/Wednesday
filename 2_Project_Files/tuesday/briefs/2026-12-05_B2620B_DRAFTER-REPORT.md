STARTABLE: yes — owed 325 re-measured OPEN at BASE 589f8a12 (the hole reproduced) and prototyped green (Ran 160 OK, 4 of 4 mutants MATCH, CHECKS 10 of 10); python only, no slot; stamp_check exit 0 (110 of 110)

# B2620B drafter report: lane B, seat X262, sweep B2619 line 114 (OXR, release and CI), OXPd_2

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2620B_SEAT-X262_oxpd2-plain-jobs-trigger-named-job-325.md`, **51476 bytes** (`wc -c`), plus `.measured` (110 claims, 110 measured; `stamp_check.py <kit>` rc 0). 9 stamp slots left as four underscores. **Seat reading total about 145 KB** with the kit (MEASURED `wc -c`: 96490 bytes of files and tools plus the kit), plus CLARIFICATIONS' last six entries (not measured). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s401/d2620b/` (seat tools in `seat-tools/`, the drafter's programs in `drafter-tools/`, earlier prototypes moved to `_quarantine/`, nothing deleted). Model kit: `2026-12-05_B2605C_SEAT-X255_...` (same lane and files), in the shape of B2613B (code lane).

## BLUF
- **Main** by my GET (08:02:42): `589f8a12871e5c27be3de77cfe63af3d2067d8e4` = the relayed BASE. One pull request is open: 183, which is X260. None of its 11 files are under `build/` or `.github/`.
- **Built in the kit: owed 325.** `plain_jobs` now returns the empty set when a job under `jobs:` has the same name as a `JOB_KEY` line outside `jobs:` (for example, a trigger under `on:`).
  - `jobs()` is not changed.
  - New cell K27 has 8 rows and 2 pins. Its rows include the filter the B2612 gate measured, `- run:python3 ...`.
  - Three files change (all M): `build/tests/test_oxpd1_edition.py`, `build/tests/test_release_followups.py` and `ci.yml`, where FLOOR goes from 159 to 160.
  - `release_guard.py` is unchanged.
  - 61 lines added, 10 removed. One G1 gate.
- **Dropped with evidence:** 11, 23, 27 (the pin half), OXPD2-25. **274 is OUT** of this lane (stated as a limit). These go to the records pass.

## Items, re-measured at 589f8a12
| Item | State | The read |
|---|---|---|
| owed 325 | OPEN -> built | `probe325.py`: `jobs()` reads `push`, `pull_request` and `workflow_dispatch` as jobs. With job `push`, the guard-shaped filter and an upload with no guard, uploads read `[]` at BASE. |
| owed 11 | no code left; records | Only named limits remain (`release_guard.py:67`-`:69`). A non-ZIP archive is a G3 finding (`:27`-`:31`). |
| owed 23 | no code left; records | A compressed single-file host is a G3 finding via `is_bundle` (`:225`, `:309`). |
| owed 27 | pin half closed; records | `ci.yml:37`/`:102` pin `0f4a354d` = `v6.1.0` = `releases/latest` (GET 08:08). Control: `v6.0.0` is `a98b5685`. The `.pdb`/`web.config` half is Q-B4. |
| OXPD2-25 | closed in code; records/Jira | Board status: Backlog. `probe_r6.py`: both of its shapes are R6 findings at BASE. 4 of 4 rows as wanted, and the control fired. |
| owed 274 | OUT | Its last part needs one start of the edition's host, which takes a heavy slot (commission). |

## Facts (instrument; control)
1. BASE whole unittest: `Ran 159 tests`, `OK`. Census 4+12+7+26+43+54+13 = 159 = FLOOR. The column-1 count is 0 in all 7 files.
2. Main push run 47405610484, read from the job logs:
   - linux and windows: `total: 4948` (2 lines each); skipped 4 / 21; guards 48 / 49; edition 46 / 47.
   - rules: `Ran 159`, `RULES: clean (1122 files)`.
3. Red-first, cells only: `Ran 160`, `FAILED (failures=8)` (K27 7, floor 1). After the edition edit: only the floor fails. After the FLOOR edit: `Ran 160`, `OK`. All three prototype files are `cmp`-equal to the prototype.
4. `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`; `LIST: 4 mutants, 1 suites, 15 cells`.
   - `mDropJobOnly` first survived. I added K27's `plain_jobs(push) == set()` pin and re-froze.
   - `mCollectInside` turns 15 cells red. That expected set was fixed by a probe run before freezing.
5. `repo_rules.py` in a scratch git: `RULES: clean (1122 files)` at both BASE and the prototype.
   - `checks_x262.py`: `CHECKS: 10 of 10 PASS, 10 of 10 controls FIRED`.
   - `words.py`: `WORDS: clean (2 files)`; `--control` 13 of 13.
   - 0 lines over 120 characters; 0 non-ASCII bytes; gitleaks `8.30.1`.
6. Partition (`drafter-tools/disjoint_b.py`): `PAIRS 8 overlapping 0; controls fired 8 of 8`.
   - Checked against lanes A, C, D, E, F and G of B2620, X260's 11 paths (PR 183) and the records files.
   - The A, F and G kits (on disk at 08:15) each name `build/**` and `.github/**` as not theirs.
7. The 12 owned paths in sweep B2619's tarball equal BASE's tree blobs (`git hash-object`, 12 of 12).

## Q-questions (defaults assumed in the kit)
- **Q-B1** scope: 325 alone (default).
- **Q-B2** fix shape: the empty set from `plain_jobs`, with `jobs()` unchanged (default).
  - Not chosen: `jobs()` reading under `jobs:` only. It would fail OPEN on any other spelling of the `jobs:` line.
- **Q-B3** no local .NET run (default).
- **Q-B4** the `.pdb`/`web.config` half of 27 is not in this lane (default).
- **Q-B5** 274 OUT (default, per the commission).
- **Q-B6** a new cell K27 rather than a K25 row (default). K25's rows assert findings in job `linux` only.
- **Q-B7** ONE G1 gate on Opus 5.5, round 1 of 2 (default).
- **Q-B8** names X262 / `b2620b-x262` / branch `b2620b/x262-plain-jobs-trigger-named-job-325`; READY by Step 0 + 75, push by Step 0 + 45 (default).

## NEEDS KAM
None.

## UNMEASURED / NOT RUN
- Not run: `hosted3.py`, `clone.py`, and `mutants_c3.py` in run mode.
- No commit in a project clone, so the seat's merge-base and identity reads are unmeasured.
- Not run: `gh auth status`. Every `gh api -X GET` succeeded.
- Not known: whether GitHub accepts a guard-shaped branch filter or a job id equal to a trigger name (the item says so too).
- Not read: CLARIFICATIONS.md.
- tmux pane titles: 0 OXPd2 panes found by my read. S3 is Tuesday's.

## Outside the fences (disclosure)
- **Read in Tuesday's tree:**
  - the commission, B2605 and B2581 whole, and B2561's lane rules;
  - DRAFTER_RULES whole;
  - sweep B2619's head and lines 100-130;
  - kit X255 whole and its report;
  - B2612 VERDICT lines about m1, and the `tail -1` of B2608, B2611 and B2612;
  - the headlines of the 12-04 and 12-05 ledger rows;
  - the owned-path and `build/` lines of lanes A, C, F and G;
  - the `stamp_check.py` and `launch_when_cool.sh` headers.
- **Read in OXPd_2:** BACKLOG items 11, 23, 27, 274 and 325; CLAUDE.md lines 7 and 82 by grep; the `.tools` and `Briefs` listings by name only.
- **Remote reads:** GitHub by `gh api -X GET` only.
- **Not done:** no Jira call, no write in any project, no mail, no board post, no az/ssh/docker, no `/tmp` (TMPDIR was the scratch).
- **Git writes:** only in my scratch copy `chk/` (init, add and commit with a scratch identity).

LAST READ: 08:24:03 AEDT Sat 5 Dec 2026
