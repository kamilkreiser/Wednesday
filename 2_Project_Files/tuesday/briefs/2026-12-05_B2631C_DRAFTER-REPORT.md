STARTABLE: YES - gate B2625 m1 and I2 reproduced OPEN at BASE bc60ff07 and m3 unpinned; prototyped green (Ran 161 OK, red-first 17, 5 of 5 mutants MATCH, CHECKS 10 of 10); python only, no slot; stamp_check rc 0 (124 of 124)

# B2631C drafter report: lane C, seat X268, OXR2 (sweep B2630), OXPd_2

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2631C_SEAT-X268_oxpd2-job-reader-after-jobs-and-workflow-text.md`, **59535 bytes** (`wc -c`), 0 non-ASCII characters, plus `.measured` (124 claims, 124 measured; `stamp_check.py <kit>` rc 0). 9 slot lines left as four underscores (S1 to S8 and READ-WHOLE). **Seat reading total about 158 KB** with the kit (MEASURED `wc -c`), plus CLARIFICATIONS' last six entries (not measured). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s406/d2631c/` (seat tools in `seat-tools/`, drafter programs in `drafter-tools/`, earlier prototype trees moved to `_quarantine/`, nothing deleted). Model kit: `2026-12-05_B2620B_SEAT-X262_...` (same lane, same three files, landed as PR 185); it is the newest landed OXPd build kit of this size and lane.

## Differences from the sweep (my read at source wins)
1. **Owed 274 has no code left in this lane.** Sweep B2630 row OXR2 carried "274 rest: E08's upload case (:109-:116, CARRIED)". At bc60ff07:
   - "E08 scans every source file of the Server outside its OXPd 2 folder" is done by K03 (`test_release_followups.py:127`, `server_sources()`).
   - "the upload case binds the folder it judges" is done by K05 (`:154`, rows "upload of another folder" and "push of another folder").
   - Only "one start of the edition's host" is left. That is OUT (host plus slot).
   - 274 goes to R414 with these reads.
2. **The I2 fix closes the forged GUARD but not a hidden UPLOAD.** A byte that `splitlines` reads as a line break and YAML does not can still split an upload command from its `run:` line, so the upload is never seen. MEASURED `drafter-tools/probe_hide.py`: uploads `[]` at BASE and at the prototype. R6 refuses every such byte in CI (`repo_rules.py:46`). This is a LIMIT in the kit (Q-C4).
3. **`mBeforeJobsOnly` (the gate's m3 mutant) is EQUIVALENT once D1 stands.** Applied alone over the final prototype it gives a whole suite `Ran 161`, `OK`. The kit kills it with a combined row `mNoAfterJobsBeforeJobsOnly` and proves it with the row-label counts in the logs. The runner matches method names only (gate I4).
4. **Builder row.** The commission names C2 (`model-routing.md:92`). Kit X262 put the same files under C3 (`:93`). Either way the seat runs on Opus (Q-C8).

## BLUF
- **Main** by my GET at 10:48:58 is `bc60ff078f99ef492ce609a035e939fbd4878b34` (PR 187), the same as the relayed BASE.
  - Open PRs: 0.
  - All 7 check-runs: success.
  - Push run 47447549729: linux and windows `total: 4985` (x2 each), rules `Ran 160`, `RULES: clean (1125 files)`.
- **Built in the kit:** `plain_jobs` now returns the empty set in two more cases:
  - **D1:** any top-level key comes after the jobs key.
  - **D2:** the workflow holds any character outside `WORKFLOW_TEXT = re.compile(r"[ -~\n]*\Z")`, which is printable ASCII plus the line feed (R6's class).
  - Both are conservative refusals, not recognisers.
  - `jobs()` and both consumers are unchanged.
  - New cell K28: 17 rows, 1 control and 1 pin.
  - 3 files change (all M), 56 lines added and 7 removed. FLOOR goes from 160 to 161. `REVIEWED_WORKFLOW` and `release_guard.py` are unchanged.
- One G1 gate. No .NET run and no slot.

## Facts re-measured (instrument; control)
1. **Census at BASE** (indented `def test_` per file): 4+12+7+27+43+54+13 = 160 = FLOOR. The column-1 count is 0. BASE unittest: `Ran 160`, `OK`.
2. **The holes at BASE** (`seat-tools/probe_x268.py`):
   - m1 `env:` after jobs with guard+upload: uploads `[]`.
   - I2 NEL in a run value: uploads `[]`.
   - m3 `on:` after jobs: already `plain []` (from PR 185).
   - Control: LF in place of the mark gives uploads `[]` both before and after the change.
   - On the prototype: m1 `['rules']`, I2 `['linux']`.
3. **Red-first:** `Ran 161`, `FAILED (failures=17)`. K28 has 16 (15 subtest rows plus the pin) and the floor cell has 1. After the edition edit only the floor cell fails. After the FLOOR edit: `Ran 161`, `OK`. All three files are `cmp`-equal to the prototype.
   - Predicted sha256: edition `6d31b4c0...`, follow-ups `a2c514a8...`, ci.yml `d785c2d1...`. BASE values equal X262's predicted head values.
4. **Mutants:** `MUTANTS: 5 of 5 MATCH, 5 of 5 undone equal`; `LIST: 5 mutants, 1 suites, 1 cells`.
   - Label counts: the `on:` row is 0 under `mNoAfterJobs` and 1 under `mNoAfterJobsBeforeJobsOnly`.
   - The `[CR]` row is 0 under `mTextCROnly`, while `[NEL]` is 1.
5. **Checks in a scratch git:**
   - `checks_x268.py`: `CHECKS: 10 of 10 PASS, 10 of 10 controls FIRED`.
   - `words.py`: `WORDS: clean (2 files)`. The first prototype had 1 hit: `\x85` reads as a seat id. The cell now writes `\u0085`.
   - `repo_rules.py`: `RULES: clean (1125 files)` at both BASE and the prototype.
   - No added line is over 120 characters, and no added byte is outside the class.
   - gitleaks is `8.30.1` (version only, not run on a tree).
6. **Partition** (sweep's `disjoint2630.py` copied unchanged, plus `disjoint_c.py`):
   - The sweep's lines again: `pairs 91 overlapping 0`, `28 of 28`, 4 controls True.
   - This lane's 12 owned and 3 changed paths against OXHR, OXAR and R414: `C PAIRS 6 overlapping 0`. All 3 controls fired.
   - The kits of lanes A and B (on disk at 11:04) name `build/**` and `.github/**` as lane C's.
7. **Tree and state:**
   - BASE tree (gh api): 1125 blobs, `truncated false`, equal to the sweep's `tree.txt`.
   - `heavy-slots` reads 2.
   - `heads/b2631c`: 0 refs. Branch list: 189 names, 0 matching x268. Briefs folder: 0 names matching x268. `.tools`: 0 names matching x268.
   - `[.private, .permissions.push]` = `[true,true]` (11:11:43).

## D-decisions (in the kit, each Tuesday's default)
- **D1:** the after-jobs refusal in the column-0 branch, set by `top.group(1) == "jobs"`.
- **D2:** `WORKFLOW_TEXT`, checked first in `plain_jobs`.
- **D3:** K28 appended after K27, plus a two-line docstring sentence. FLOOR 161.

## Q-questions for Tuesday (defaults assumed in the kit)
- **Q-C1** scope: m1, m3 and I2 (default). 274 goes to records.
- **Q-C2** m1 shape: refuse any top-level key after the jobs key, with `jobs()` unchanged (default).
  - Not chosen: `jobs()` reading under `jobs:` only. It fails open, for the same reason as X262's Q-B2.
- **Q-C3** I2 shape: a closed class (default).
  - Not chosen: a list of the 9 separator bytes. That would be a recogniser (the 11-17 and 11-27 lessons). `mTextCROnly` is that shape, and K28 kills it.
- **Q-C4** the upload hidden by such a byte: recorded as a LIMIT and owed to a later round (default).
  - Alternative: make the consumers report every job outside `WORKFLOW_TEXT`. Not prototyped.
- **Q-C5** 274's host start: OUT (default).
- **Q-C6** a new cell K28, so K27 stays unchanged (default).
- **Q-C7** no local .NET run (default).
- **Q-C8** Opus with builder row C2 as commissioned (X262 used C3). ONE G1 gate, round 1 of 2 (default).
- **Q-C9** names: `X268`, `b2631c-x268`, branch `b2631c/x268-job-reader-after-jobs-and-workflow-text`, pane `Datasec/OXPd2-X268`. READY by Step 0 + 75, push by Step 0 + 45 (default).

## NEEDS KAM
None.

## UNMEASURED / NOT RUN
- Not run: `hosted3.py`, `clone.py`, and `mutants_c3.py` in apply/undo/run mode. gitleaks was not run over a tree.
- Not known: whether GitHub's parser breaks on `\x85` or ` `, or accepts a top-level key after `jobs:` (GENERAL KNOWLEDGE / UNMEASURED in the kit).
- Not read: CLARIFICATIONS.md.
- The live pane list is S3's (Tuesday's).
- There is no project clone, so the merge-base and identity reads are the seat's.
- `.permissions.push` was read, but `gh auth status` was not run.

## Outside the fences (disclosure)
- **Read in Tuesday's tree:**
  - commission B2631, DRAFTER_RULES, sweep B2630, commissions B2620 and B2605 whole;
  - kit X262 whole and its drafter report;
  - verdict B2625 whole;
  - lanes A and B's kits (by `grep -o` only);
  - the headlines of the 12-04 and 12-05 rows of `_ledger_laptop_datasec.md`;
  - the heads of the two lesson files 2026-11-17 and 2026-11-27;
  - the `stamp_check.py` header and the `.pre-stamp` Stamp of B2620D;
  - `model-routing.md` rows by grep, and `models_latest.json` by grep.
- **Read in OXPd_2:**
  - BACKLOG item 274 and greps;
  - CLAUDE.md lines 7 and 82;
  - X262's STATUS (its tail) and ANSWER-1;
  - the names in the `Briefs` and `.tools` listings, and `heavy-slots`.
- **Remote reads:** GitHub by `gh api -X GET` only.
- **Not done:** no Jira call, no write in any project, no mail, no board post, no az/ssh/docker, no `/tmp`. `TMPDIR` was the scratch.
- **Git writes:** only in my scratch copy `chk/` (init, add and commit with a scratch identity).
- **Stopped processes:** a background recursive `grep` over the briefs folder (my own) was stopped by `pkill`.
- **Program writes:** one `py_compile` wrote `__pycache__` into `seat-tools/`. I moved it to `_quarantine/pycache-seat-tools`.

LAST READ: Sat  5 Dec 2026 11:13:00 AEDT
