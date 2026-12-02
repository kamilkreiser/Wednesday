STARTABLE: YES (once Tuesday places `heavy.py` in `<src>` (S8) and fills S2; BASE `81010b55` holds no open pull request and no lane has touched THE OWNED PATHS)

# B2513 lane OA1 release round 2 (seat X210) drafter report

Drafter: read-only, Opus, for Tuesday s367. First `date` `Thu  3 Dec 2026 07:19:14 AEDT`; kit written by 07:36; sidecar, fixes and checks done by 07:39:31.
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2513_SEAT-X210_oxpd2-oa1-release-round2.md` (+ `.measured`). `stamp_check.py` prints `168 claims, 168 measured, 0 not measured`, rc 0. The kit has 9 unfilled slots: S1 to S8 and the last line.
Scratch and seat tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s367/d2513/`:
- `seat-tools/`: the 10 files of THE TOOLS. `heavy.py` is not there yet: Tuesday places it.
- `base/`: the `81010b55` tarball.
- `proto/`: the head prototype.
- `red/`: the red-first run.
- `steps/`: the step-by-step runs.
- `hosted/`: main's push-run logs.

## BLUF
- **Main has not moved.** It is `81010b55`, the squash of pull request 142. The files there are byte-equal to round 1's PREDICTED sha256 values, so the round-2 programs apply to exactly what the gate reviewed.
- **F1 (Major) is closed in the helpers of `build/tests/test_oxpd1_edition.py`:**
  - `folder()` keeps a folder as written, with no `.lower()`.
  - It returns `None` (a finding) for a folder that holds `$` or `%`, and that covers `${{ }}`.
  - Both folder readers return `None` when any folder they read is `None`.
  - Every shape the gate TESTED is a red-proof row (red at `81010b55`, MEASURED):
    - an expression the job sets through `$GITHUB_ENV`;
    - `$D`;
    - `out/Linux` against `out/linux`, for both the upload and the packaging case.
  - Two rows the gate's HOW named go beyond what it tested: `%D%`, and a Dockerfile `COPY $SRC` after a guard on `$SRC`.
- **F2 is closed.**
  - Every `COPY` and `ADD` line of the Dockerfile is now read, in any case. A line other than a plain two-word `COPY` makes the step a finding.
  - `docker image build` is packaging, which BASE missed. `buildx build` and `builder build` were already caught as substrings; they are now held by pattern.
- **F3: the guard half is closed; the upload half is a named limit.**
  - The guard half is one small, testable change, `GUARD_RUN`: a guard counts only when its run line is the guard and its own options alone.
  - So `|| true`, `echo ...` and `&& echo done` now judge nothing.
  - The upload half is named in the helper's docstring and given a BACKLOG line in FOR RECORDS, as the commission's default asks.
- **F4: named limits in the guard's docstring** for each shape the gate tested. There is no cell. K01 and E03 are landed assertions that block a slashless rule.
- **F5 is closed as the gate's HOW asks**, with one deviation:
  - G3 now also reads lzip version 0, `xar!` at any header size, `qshs` and `shsq`, `WLPWM`, and a signed tar checksum.
  - The deviation: lzip is `LZIP\x00` and `LZIP\x01`, not a bare `LZIP`, because K04's quiet row `LZIP is a format name` is landed.
  - The ISO image, the appended archive and the text false positives are named limits.
- **Size:**
  - 4 files modified and 0 added.
  - 6 new cells (K08 to K13), so `Ran 146`, FLOOR 140 -> 146.
  - 16 mutants: `MUTANTS: 16 of 16 MATCH, 16 of 16 undone equal`.
  - `REVIEWED_WORKFLOW` is unchanged, because the fingerprint reads FLOOR as N.
  - `RULES: clean (1021 files)` (+0).
  - Hosted `--total 4315` (+0): there is no C# change, which is true.
  - One G1 gate. This is round 2 of 2; NO GO 0 of 2 so far.

## Facts re-measured (instrument; control)
**GitHub (GETs under OXPd's `GH_CONFIG_DIR`):**
- `main` = `81010b55eab9fd7929eb1b08beac888718c3b81d` at 07:19 and at 07:33.
- Pull request 142 has `merged_at` `2026-12-02T19:41:15Z` and merge commit `81010b55`. There are 0 open pull requests.
- `matching-refs/heads/b2513` returns 0. Control: `heads/b25` returns 2 (`b2502/x202-pagescan-origin`, `b2509a/x208-oa1-release`).
- private/push read `true true`.

**Main's push run `46954788382`, attempt 1** (4 jobs success; check-runs 7 of 7 success including CodeQL; logs GET with `--allow-escape-sequences`):
- linux and windows: `total: 4315` (2 each), skipped 4 / 21, `failed: 0`.
- Guard lines: `GUARD: clean (40 files)`, `(38 files; edition oxpd1)`, `(41 files)`, `(39 files; edition oxpd1)`, each once.
- rules: `Ran 140 tests`, `UNIT-TEST FLOOR: ran 140, floor 140`, `RULES: clean (1021 files)`.

**BASE files:**
- BASE sha256 (`shasum` over the tarball, 1021 files) equals round 1's PREDICTED values for `release_guard.py`, `test_oxpd1_edition.py`, `test_release_followups.py`, `ci.yml`, `repo_rules.py` and `test_pipeline_controls.py`.
- 0 key-like paths in the tarball listing.
- Census at BASE: 4, 12, 7, 7, 43, 54, 13 = 140 = FLOOR; column 1 reads 0.
- PR 142's `ci.yml` patch moved `FLOOR=133` to `FLOOR=140` for 7 cells. That is round 1's pattern, applied here as 140 -> 146 for 6.

**Red-first at BASE** (cells only, `<d>/red`):
- `Ran 146 tests`, `FAILED (failures=17)`.
- The 7 methods: floor, K08, K09, K10, K11, K12, K13.
- The 16 subTest rows by label, from `FAIL:` lines:
  - K08: expression, shell var, Windows var, Dockerfile arg.
  - K09: upload, packaging.
  - K10: ADD, option, two sources, lower case.
  - K11: image build only. buildx and builder are green at BASE because `"docker build"` is a substring of both.
  - K12: `|| true`, echo, `&&`, packaging `|| true`.
- The six K13 plants each read `[]` with BASE's guard, imported by path.

**Step runs** (`<d>/steps`):
- after the edition program: failures=2 (the floor, K13);
- after the guard program: failures=1 (the floor);
- after the ci program: `OK`;
- the final tree is `cmp`-equal to `<d>/proto` in all 4 files.

**The head prototype** (`<d>/proto`):
- unittest `Ran 146 tests`, `OK`.
- `repo_rules.py` in a scratch git: `RULES: clean (1021 files)`.
- `apply_ci_b2513.py` printed `REVIEWED_WORKFLOW d5706285... unchanged True`, `RULES_JOB True SCAN_JOB True` and `FLOORS [146] PLANTED 146`.
- `diff -rq` against BASE: exactly 4 files.

**Mutants:**
- My runner gave 16 of 16 MATCH, 16 of 16 undone equal, every row `Ran 146`. The rows each mutant reds are in the kit's table.
- K13's per-file rows come from a program that judges the six plants with each mutated guard. Control: the unmutated guard leaves 0 plants clean.
- `mutants_c3.py --list`: `LIST: 16 mutants, 1 suites, 10 cells`.

**Scans and other reads:**
- The new and old guard over BASE's `src/` (542 files), `build/` and `contracts/` (80 files) give equal output. This is a no-false-fire control on source trees only, NOT on a publish.
- `words.py` over the 194 added lines: `WORDS: 4 hits`, all seat-id false positives from hex escapes: `x71` twice (BASE's cpio bytes on the rewritten line), `x11` (OLE), `x40` (K13 xar). `--control` gives `13 of 13`.
- The underscore-aware B/X id pattern reads 0, with controls that fired. sleep/subprocess/network: 0. Hosts: 0. 64-hex: 0. 40-hex: 0.
- Each named-limit literal counts 1 in the prototype and 0 at BASE (CHECK (9)).
- dotnet `10.0.404`. heavy-slots `2\n`. `.tools` holds 0 `x210|b2513` names (control: 8 `x20` names). Load at 07:33 was `19.65 16.04 18.15`.
- Model: OXPd `CLAUDE.md:7`; `models_latest.json:17` `claude-opus-5-5`; routing rows C2 (`:92`) and G1 (`:108`).
- Live OXPd2 panes at 07:34: X204, X205, X206, X209.

## D-decisions (Tuesday's defaults in the kit)
- **D1 F1:** the `$`/`%` refusal and case kept, plus `None` propagated by both readers.
- **D2 F2:** the `DOCKER_BUILD` regex and `DOCKERFILE_COPY`; an unread line returns `None`.
- **D3 F3:** `GUARD_RUN` with its end-of-line clause replaces `GUARD_SCRIPT`, which had no other reader. The upload half's limits go in the docstring.
- **D4 F4:** docstring limits only.
- **D5 F5:** the magic and signed-checksum changes, plus the docstring.
- **FLOOR:** 146, with `REVIEWED_WORKFLOW` unchanged.
- **Cells:** K08 to K13 appended. K01 to K07 and E01 to E12 are byte-equal.

## Q-questions for Tuesday (default first)
- **Q-B0:** no release-mode step.
- **Q-B1:** `$` and `%` (default), or also glob characters.
- **Q-B2:** close F2 (default), or name it a limit.
- **Q-B3:** close the guard half and name the upload half a limit with a BACKLOG line (default). Alternatives: all of F3 a limit (FLOOR 145, K12 dropped), or widen `is_upload`.
- **Q-B4:** F4 as limits (default), or G4 also reads the escaped slashes (one cell and one mutant; false-fire risk UNMEASURED).
- **Q-B5:** the gate's HOW with `LZIP\x00`/`\x01` (default), or also ISO by `CD001` at 0x8001.
- **Q-B6:** a guard step's `if:`, `continue-on-error:` and `working-directory:` named as a limit (default), or closed. This is my own addition; the gate did not test it.
- **Q-B7:** no local whole-solution run.
- **Q5:** Opus, one G1 gate, round 2 of 2.
- **Q6:** names `X210`, `b2513-x210`, branch `b2513/x210-oa1-release-round2`, pane `Datasec/OXPd2-X210`.
- **For the stamp:**
  - S2 must name the main at the stamp and its push-run numbers. If X209 or an app lane lands first, the total and rules move; the cells and sha256 values do not, unless a landing touches THE OWNED PATHS.
  - The FOR RECORDS BACKLOG line (F3's upload half) is for the records pass, not the seat.

## Chain inputs (each produced earlier or at BASE)
- **Step 0:** the kit and the stamp.
- **Step 1:** `<src>`, `heavy.py` (S8), the origin, S2's numbers.
- **Step 2:** the clone at BASE (Step 1).
- **Step 3:** Step 1's four publishes and `apply_guard_b2513.py` (Step 1's copy).
- **Step 4:** the clone and the four programs (Steps 1, 3).
- **Step 5:** the green tree (4), `mutants_x210.json` (1), and `keep`, made empty in 5.
- **Step 6:** the green tree (5).
- **Step 7:** the staged tree (6), `words.py` (1), and the message file, written before 7.
- **Step 8:** the commit (7), `origin/main`, `hosted3.py` (1).
- No step needs a file a later step makes.

## UNMEASURED / NEVER RUN
- No dotnet, no publish and no guard on a real publish folder. P4, that the new magic and the signed checksum fire on no real publish, is NEVER RUN. The seat's Step 3 is its first proof.
- The format bytes, and `docker builder build` being a real alias, are DERIVED, not measured.
- Step 7's checks were NEVER RUN on a staged tree. I ran their predicates only over the prototype's added lines (counts given in the kit).
- `heavy.py`, `hosted3.py`, `clone.py`, `run_step.py`, and `mutants_c3.py` in apply/undo/run mode were NEVER RUN by me.
- The PRIOR-WORK `git grep` / `git ls-files` lines were measured as equivalent greps over the tarball, not in a clone.
- The hosted runner's Python is UNMEASURED.
- The `--rules` and `--total` predictions hold only while S2 = BASE.

## Outside-the-fences disclosure
**What I read beyond the named sources:**
- the pre-stamp Stamp section of round 1's kit;
- the headers of `mutants_c3.py`, `words.py`, `hosted3.py` and `stamp_check.py`;
- the round-1 drafter's `apply_guard_b2509a.py`, `run_mut_b2509a.py` and `mutants_b2509a.json`, for form;
- `fleet/specs/model-routing.md` rows C2 and G1, and the `models_latest.json` line;
- the `tmux` pane names, and the `.tools` listing of OXPd (names only);
- main's push-run job logs by GET.

**What hooks refused** (none of them wrote anything):
- a `=====` echo;
- `git -C $P init`, because the hook cannot see a variable. I re-ran it with the literal path, inside MY scratch prototype `<d>/proto`, which is no project repo. `git init` and `git add` ran there only, so `repo_rules.py` could list files.
- `rm -rf` of my first prototype. I quarantined it instead, to `<d>/_quarantine/proto-1`.

**What I did not do:**
- I wrote nothing outside the kit, its sidecar, this report and `fleet/state/s367/d2513/`.
- I made no clone with a key, ran no build, made no push, and made no Jira, card or mail call.
- I made GitHub GETs only.
- I did not copy `heavy.py`: the commission says Tuesday places it.
