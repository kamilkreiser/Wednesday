# B2519 G1 gate: OXPd_2 lane OA1 release (seat X210), round 2 of 2

Reviewer: independent read-only G1 (Opus 5.5). Head `6698c54e85672c67687a100dafc484c2765fda6a` on `b2513/x210-oa1-release-round2`. By GET at 09:08 and again at 09:17 AEDT, the ref is this sha. The head is one commit on main `0fc4f43e8e14dd3bf94a4d199878888dbfce5c94`: compare reads `ahead_by 1`, `behind_by 0`, and the merge base is `0fc4f43e`. Main had not moved at 09:17. One pull request is open: 146, the Teams lane, head `d3e597c5`. Its 7 files are all under `src/Datasec.Suite.Panel/` and `tests/Datasec.Suite.Panel.Teams.Tests/`, with none under `build/`, `.github/` or `packaging/`. Review ran from about 09:08 to 09:35 AEDT.

## What I did (all in my session scratchpad, under `.../scratchpad/g/`, none of it in the project or the verify folder)
- GET tarballs of the head and of main `0fc4f43e`. `diff -rq` of main against the head lists exactly the four paths: `.github/workflows/ci.yml`, `build/release_guard.py`, `build/tests/test_oxpd1_edition.py` and `build/tests/test_release_followups.py`. Compare by GET gives the same 4 rows, each `modified`. I read the whole diff of all four files, plus the head's `test_oxpd1_edition.py` helpers and `test_release_followups.py` K05 to K13 whole.
- Head tree, in a scratch git so `repo_rules.py` can list files:
  - `python3 -I -B -m unittest discover -s build/tests` gave `Ran 146 tests` and `OK` (Python 3.14.10).
  - `repo_rules.py` gave `RULES: clean (1025 files)`.
- `shasum -a 256` of the four head files equals the kit's four PREDICTED values: `3da4a8b9...`, `681ceb95...`, `63ac42ba...` and `3de7dc31...`. `cmp` against main: `build/repo_rules.py`, `build/tests/test_pipeline_controls.py`, `packaging/linux/Dockerfile` and `build/denylist/dev_ca_sha256.txt` are each byte-equal. The deny-list sha256 is `8ea49f21...`.
- I re-ran all 16 mutant rows myself from `<lane>/gate/mutants_x210.json`, read only, with my own runner `probes/mut.py`. Each row applied its OLD -> NEW (count asserted 1), ran ONE unittest `-v`, read the `FAIL:` lines and restored the file (`restored True` each). After the run, unittest gave `OK` and both edited files hash to PREDICTED again. For the five K13 rows, I also ran a direct check (`probes/k13.py`): each mutated guard ran over the eight K13 plants, and I listed which files it missed.
- Binding probes (`probes/bind.py`), importing the head's and main's own helpers over in-memory plants of the committed `ci.yml`, with planted Dockerfiles in a temp folder. The output is in `probes/bind-head.out` and `probes/bind-main.out`. YAML shapes were checked with Ruby's Psych (`ruby -ryaml`) on the planted workflow `probes/planted-cont.yml`.
- Hosted run `46980386082` (push, attempt 1, every job `success`; check-runs: the four jobs, all `success`): job list by GET. I fetched the four job logs with `--allow-escape-sequences` and sized each before any grep: linux 77722 B, windows 73770 B, rules 43386 B, secret-scan 46284 B. Main `0fc4f43e`'s own push run `46977594938`: every job `success`. Its linux log (79273 B) reads `total: 4378` twice.
- I read the seat's STATUS whole from line 95 on, its RED FIRST log, `s1-baseguard-*`/`s3-newguard-*` (with `cmp`), `s5-mutants.out`, `s5-mutants-reparsed.out`, and the `diff` of `mutrun_v1.py` against `mutrun.py`. All read only.

## NOT RUN / NOT TESTED
- No dotnet and no publish. That the widened G3 magic and the signed checksum are quiet on the four REAL publish folders rests on two things: the seat's logs (`cmp` of `s1-baseguard-*` against `s3-newguard-*`: all five byte-equal, which I checked), and the hosted guard lines, which I read myself (below). I ran no guard on real publish files.
- No docker. The Dockerfile shapes in N1 and N4 and the docker verb aliases in N3 are DERIVED from the Dockerfile and docker CLI references as I know them, not run. GitHub's own YAML parser was not run; the plain-scalar continuation in N2 was confirmed with Ruby's Psych (YAML 1.1), and is standard YAML folding (DERIVED for GitHub).
- No CodeQL: no pull request exists from this branch yet, so no `pull_request` run and no CodeQL check exist.
- Format magic bytes: the same as the kit's D5 (DERIVED). K13 plants the same bytes, so it proves the code, not the formats.
- **Process note (mine):** before I set up my own folder, I extracted the two tarballs over the pre-existing scratchpad folders `.../scratchpad/head/` and `.../scratchpad/main/`, which I did not create. They hold Tuesday's earlier tarball extractions, and files there may now be this head's or main's versions. All my results come from the fresh `.../scratchpad/g/head` and `g/main` only.

## Answers to the G1 brief
**(a) Expression, variable or case (F1).** Closed as D1 says. TESTED (K08 and K09 green, and their five mutants red exactly their rows):
- `folder()` returns `None` for `$` or `%`, so also for `${{ }}`, `${X}` and `$SRC`.
- `uploaded_folders` and `packaged_folders` return `None` when any folder is `None`.
- Case is kept as written.

BASE did not refuse these at all, and no part of F1's three shapes passes at the head.

**(b) A Dockerfile line the check does not read (F2).** Closed for every single physical line: `ADD`, an option, two sources, lower case, and the JSON form (a finding, fail closed). `COPY` alone with the source on a continuation line is also a finding. **Not closed for a COPY whose first line already holds a source and a target and then continues.** See N1, which is Tuesday's question 2.

**(c) Today's guard steps.** All four still judge. TESTED: `guarded_folder` on the committed `ci.yml` gives `out/linux` (`:81`), `out/linux-oxpd1` (`:87`), `out/windows` (`:116`, the `python` form) and `out/windows-oxpd1` (`:120`). `packaging_without_guard(ci.yml)` gives `[]`, `uploads_without_release_guard(ci.yml)` gives `[]` and `edition_publish_problems(ci.yml)` gives `[]`.

**(d) A guard line that does more than the guard (F3's guard half).** The three one-line shapes judge nothing: `|| true` on the same line, `echo ...` and `&& echo done`. TESTED: K12 green, `mGuardLineTail` and `mGuardLineStart` red their rows. **Not closed for a run value that YAML continues onto the next line, nor for a `run:` key that is not the step's run.** See N2.

**(e) Widened magic and the signed checksum on real files.**
- FOUND quiet, from the hosted run, which I read myself: linux `GUARD: clean (40 files)` 1 and `GUARD: clean (38 files; edition oxpd1)` 1; windows `(41 files)` 1 and `(39 files; edition oxpd1)` 1.
- `GUARD: G` appears 0 times on both legs. Control: `GUARD: ` appears 2 times on linux.
- The seat's new-guard output on its four local publishes is byte-equal to the BASE guard's (`cmp`, 5 of 5, the edition control included: 5 G4 lines).

**(f) Named limits (F3's upload half, F4, F5).**
- In `release_guard.py`, each present: `ISO 9660`, `self-extracting`, the text false positives (`xar!`, `hsqs`, `sqsh`, `qshs`, `shsq`), `leading slash`, `%2F`, the JSON escape `\\u002f`, `&#47;`/`&#x2f;`, `fullwidth slash`, and `/oxpd2` split by a byte.
- In `test_oxpd1_edition.py`, each present: the upload words, `docker buildx build --push`, `docker/build-push-action`, `docker image push`, `az acr build`, a step between the guard and the upload, and `if:`, `continue-on-error:` and `working-directory:`.
- **The backslash-continued COPY that the seat found is NOT in the committed text.** `grep -o -i -c backslash` gives 0 in `test_oxpd1_edition.py`. The 2 hits in `release_guard.py` are G1's unrelated base64 text. It is only in STATUS (viii).

**(g) The pipeline's own controls.**
- `ci.yml`'s diff is exactly `FLOOR=140` -> `FLOOR=146` (`:253`).
- Run from the file's own functions: `floors(ci.yml)` gives `[146]`, and `planted_controls(build/tests)` gives 146 (4+7+12+13+43+13+54). `workflow_sha256(ci.yml)` gives `d5706285...9981`, which equals `REVIEWED_WORKFLOW`: True. `job_sha256` for `rules` and for `secret-scan` each equal their constants: True and True.
- `--release` appears 0 times in `ci.yml` (control: `--edition` appears 2 times). The deny-list is byte-equal to main's.
- Hosted rules job: `FLOOR=146`, `Ran 146 tests` 1, `UNIT-TEST FLOOR: ran 146, floor 146` 1, `OK` 2 and `RULES: clean (1025 files)` 1.

**(h) Hosted run 46980386082, attempt 1, all four jobs success.**
- linux: `total: 4378` 2, `succeeded: 4374`, `skipped: 4`, `failed: 0`, `0 Warning(s)` and `0 Error(s)`.
- windows: `total: 4378` 2, `succeeded: 4357`, `skipped: 21`, `failed: 0`, `0 Warning(s)` and `0 Error(s)`.
- Both legs load `setup-dotnet@0f4a354d` (2 each). CELL-WATCH: 0.
- secret-scan: `no leaks found` 3, `PLANTED-CONTROL secret-scan: rc 1` and `found under a neutral name 25 of 25`.
- The arithmetic holds: main `0fc4f43e`'s own linux log reads `total: 4378`, so the total is 4378 + 0 (no .NET file). The rules count is 1025 + 0 (no added file).

**(i) RED FIRST** (seat's `s4-redfirst.log`, read): `Ran 146 tests`, `FAILED (failures=17)`. The failures are exactly the floor cell, the 16 rows named in THE NEW CELLS, and K13. This matches the kit.

## Tuesday's two specific questions
**Q1, the mutant run.** FOUND: both rows red exactly what the kit names, and the runner change was a real parser fix. It did not hide a real DIFFER. TESTED:
- `mXarSizeBound`: `Ran 146`, `FAILED (failures=1)`. The only `FAIL:` is K13. Its assertion diff shows `b.xar` missing from the guard's lines; `c.sqfs` is marked on both sides only because the list's opening bracket moved onto it.
- `mLzipV1Only`: `Ran 146`, `FAILED (failures=1)`. The only `FAIL:` is K13, with `v0.lz` missing. `signed.tar` is marked `-`/`+` only because its trailing `]` became `,`.
- K13 has NO subTest rows: it is one assertion over the sorted `GUARD:` lines. I therefore judged the files directly: each mutated guard ran over the eight K13 plants, with no diff parsing. The misses: `mTarUnsignedOnly` `signed.tar`; `mXarSizeBound` `b.xar`; `mLzipV1Only` `v0.lz`; `mNoLzmaSquashfs` `c.sqfs` and `d.sqfs`; `mNoPipableWim` `pipe.wim`. No quiet file fired under any of them. This is exactly the kit's "Rows it reds" column.
- The seat's v2 rule counts a name when it is on a `+` line and on no `-` line. This is right for these mutants: a truly missing file is never in the actual list, so it can never be on a `-` line.
- Only the five K13 rows go through that parser. The other 11 rows take their rows from unittest's `[subTest]` labels. My own run confirms each of them independently: 16 of 16 red only their expected cell, each on exactly the kit's rows, and every file was restored.
- One honest limit of both parser versions: a quiet K13 file that fires falsely would show on a `-` line only, and neither version would list it. No kit mutant makes one, and the red METHOD would still be K13.
- Process: the kit says a DIFFER is `STOPPED: NEEDS TUESDAY`. The seat instead re-read its saved logs and recorded this under DEVIATIONS 4, and it kept `mutrun_v1.py`. The DIFFER was in the seat's own extra row check, not in the red method. The deviation is disclosed and the result is correct, so it is Info only (N5).

**Q2, the COPY continued by a backslash.** FOUND: **yes, it lets a packaged folder past its guard.** Severity **Minor**, the same class and reach as round 1's F2. TESTED (`probes/bind.py`, head and main helpers, `ci.yml` with only `out/linux` guarded):
- `COPY out/linux/ \` then `  out/secret /app/`: `packaging_without_guard` gives `[]`. `COPY_SOURCE` reads the first physical line as source `out/linux/` and target `\`. The second line is no COPY line, so it is skipped. Docker joins the two lines into a COPY of two sources (DERIVED), so `out/secret` goes into the image unread.
- The same with `# escape=\`` and a backtick continuation: `[]`.
- `COPY \` then `out/secret ./`: a finding (fail closed), because the first line has no target.
- At main (BASE), the same two shapes also give `[]`, so this is not a regression.

What it lets through: an unguarded folder in the CI image `datasec-suite-server:ci`. That image is built locally and is not pushed (`ci.yml:82` to `:83`, no push step). No release mode exists yet, and today's Dockerfile has one plain COPY. A Dockerfile edit in a reviewed pull request is needed to reach it. The limit is not named in the committed text, and the FOR RECORDS line "reads every `COPY` and `ADD` line" overstates. See N1.

## Findings
- **N1 Minor: a Dockerfile COPY that continues onto the next line hides its later sources (Q2; P2 not fully met).**
  - FOUND: `packaged_folders` reads each physical line on its own (`test_oxpd1_edition.py`, `DOCKERFILE_COPY` and `COPY_SOURCE` per `splitlines()`). A line ending with the escape character is read as a plain two-word COPY whose target is `\` (or `` ` ``).
  - TESTED: the two shapes in Q2 give `[]` at the head and at main. A control (no guard) gives `[('linux', 6)]`. The limit is not named in the committed docstrings (0 hits); it is named in STATUS (viii) only.
  - HOW: treat a COPY or ADD line whose last non-space character is `\`, or any Dockerfile holding a `# escape=` directive, as unread (`None`). Or join continued lines before matching. Add one K10 row and one mutant, or name it in `packaged_folders`' docstring and the BACKLOG line.
- **N2 Minor: a guard line is matched per physical line of the step, not as the step's `run` value (F3's guard half not fully met).**
  - FOUND: `guarded_folder` tries `GUARD_RUN` on every stripped line of the step.
  - TESTED with `uploads_without_release_guard` and `packaging_without_guard` (each gives 0 / `[]`, so each passes):
    - The run value continued as a YAML plain scalar: `run: python3 -I build/release_guard.py out/linux --release` then a more-indented `|| true` line. Psych reads the run as `... --release || true`. This also passes for the packaging guard at `:81`.
    - The same with `; exit 0` on the next line.
    - A `uses:` step whose `with:` holds `run: python3 -I build/release_guard.py out/linux --release` (an action input, never run).
    - The same text as an `env:` value beside `run: echo hi`.
    - A step with `shell: true {0}` (custom shell). This is not among the named limits, which are `if:`, `continue-on-error:` and `working-directory:`.
    - Each also passes at BASE, so this is not a regression. K12's "exit code swallowed" property holds only when `|| true` sits on the same line.
  - HOW: read the step's `run:` value as YAML would (refuse a plain-scalar run followed by a more-indented line, or accept the guard only from a step whose `run:` line is the only line after `name:`). Ignore `run:` lines nested under `with:` or `env:`. Add `shell:` to the named limits. Each with a K12 row.
- **N3 Minor: the docker verb pattern drops two shapes BASE saw, and misses others (P2's second half).**
  - FOUND: `DOCKER_BUILD = \bdocker\s+(?:image\s+|buildx\s+|builder\s+)?build\b`. BASE's substring `"docker build"` also matched inside `docker buildx ...`.
  - TESTED (guard removed, so a seen build must be a finding):
    - Regression: `docker buildx b -f <Dockerfile> .` gives `[]` at the head and `[('linux', 6)]` at BASE. `docker buildx bake -f <file>` gives the same pair.
    - Unseen at both: `docker --debug build` (a global option before the verb), `docker compose build` and `podman build`.
  - `b` as an alias of `docker buildx build`, and what `bake` builds, are DERIVED from the docker CLI reference (no docker here).
  - HOW: match `docker` with any global options, then `(image |buildx |builder )?(build|b)` or `buildx bake`, or treat any `docker`, `podman` or `buildah` line the pattern cannot read as packaging that is unread.
- **N4 Minor (pre-existing, not a regression): the packaging check does not read the build context or a `RUN --mount`.**
  - TESTED (head and BASE each give `[]`):
    - `docker build -f <Dockerfile> -t x:ci out/secret` with `COPY out/linux/ ./`. The image takes `out/secret/out/linux`, not the guarded `out/linux` (DERIVED from the context semantics).
    - `RUN --mount=type=bind,source=out/secret,... cp -r ...`.
    - `ONBUILD COPY out/secret /s`, which applies only to child images (DERIVED).
  - HOW: require the context argument to be `.` (else unread), and treat `RUN --mount=type=bind` as an unread line. Or name these as limits.
- **N5 Info: the mutant runner deviation (DEVIATIONS 4) is what it says.** The answer to Q1 holds, and 16 of 16 MATCH was re-measured independently. The seat did not stop as the kit asked, but disclosed the deviation and kept `mutrun_v1.py`.
- **N6 Info:** every round-1 finding closes as the kit's D-lines say, or stands as a named limit in the committed text, except for the gaps in N1 and N2:
  - F1: closed.
  - F2: closed per line; N1 and N3 remain.
  - F3: the guard half is closed per line (N2); the upload half is a named limit, present.
  - F4: named, present.
  - F5: closed; ISO, the appended archive and the text false positives are named, present.

  The commit message has no seat id, B-number or person's name (read by GET). Landed cells are unchanged: `test_release_followups.py` is +132/-0, and `test_oxpd1_edition.py` changes only above its class.

## What Tuesday must read on the pull request before landing
1. Open the pull request from `b2513/x210-oa1-release-round2`; none exists yet. Its `pull_request` run on the merged tree must show all four jobs green. Expect `total: 4378`, `RULES: clean (1025 files)` and `UNIT-TEST FLOOR: ran 146, floor 146`, unless PR 146 lands first. In that case, re-derive the numbers from the new main's own push run: total + 0, rules + 0. PR 146 touches only Panel and Teams test paths, so no cell of this lane moves.
2. The pull request's CodeQL check must be green. Nobody has run it yet.
3. The head is still `6698c54e...` (`--match-head-commit`).
4. Carry N1 to N4 to the records pass as BACKLOG lines or a follow-up. None of them is reached by today's `ci.yml` or Dockerfile. The head's rules are each at least as strict as BASE's except N3's two verb shapes, which BASE saw only by substring. None of them blocks this landing.

GATE B2519: GO WITH FINDINGS @ 6698c54
