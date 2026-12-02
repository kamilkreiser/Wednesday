# B2511 G1 gate: OXPd_2 lane OA1 release (seat X208), round 1 of 2

Reviewer: independent read-only G1 (Opus 5.5). Head `1a277e8c629a5aeec292cf2161fbea188749b55f` on `b2509a/x208-oa1-release` (GET: the ref is this sha), one commit on `8221dd32`. Reviewed 2026-12-03 between about 06:10 and 06:25 AEDT.

## What I did (all in my session scratchpad, none of it in the project or the verify folder)
- GET tarballs of the head, BASE `8221dd32` and main `b7608eca`. `diff -rq` BASE vs head: exactly the six paths (5 M, 1 A: `build/tests/test_release_followups.py`). I read the whole diff of all six files.
- Head tree (in a scratch git so `repo_rules.py` can list files): `python3 -I -B -m unittest discover -s build/tests` gave `Ran 140 tests`, `OK`. `repo_rules.py` gave `RULES: clean (1020 files)` (Python 3.14.10).
- Squash simulation: main `b7608eca` with the six head files copied over it gave `Ran 140`, `OK`, `RULES: clean (1021 files)`.
- Re-ran all 8 mutant rows myself from `mutants_x208.json` (read-only). Each row edits one place (count asserted 1) and is then restored. See (g).
- Wrote my own probes for G4, G3, the folder binding and H8, importing the head's own modules: `probes/g34.py`, `bind.py`, `bind2.py` and `mut.py` in the scratchpad.
- Hosted run `46947018085`: I read the job list and the check-runs by GET, and the four job logs with `--allow-escape-sequences`, sizing each before any grep (linux 77950 B, windows 73663 B, rules 42076 B, secret-scan 45654 B).
- `actions/setup-dotnet`: GETs of `git/ref/tags/v6.1.0`, `releases/latest` and `commits/0f4a354d...`.
- I read the seat's logs (read only): `s3-newguard-*.log`, `s4-redfirst.log`, `s4-pin-red.log`, `s5-mutants.out`.

## NOT RUN / NOT TESTED
- No dotnet and no publish. That the new guard is clean on the four REAL publish folders rests on two things: the seat's local logs (`s3-newguard-*`, Step 6) and the hosted guard lines, which I read myself. I did not run the guard on real publish files.
- No CodeQL: there is no pull request yet, so no `pull_request` run and no CodeQL check exists.
- The format magic bytes were checked against my own knowledge of the formats only (DERIVED). I tested no real lzip, xar, squashfs, WIM or OLE file.

## Answers to the G1 brief
**(a) G4.** FOUND: no publish of the edition fires falsely. TESTED: the head guard fires on `/oxpd2` at the end of the file and before `"`, NUL, `?`, `%`, `-` and `_`. It also fires in UPPER and mixed case, after a UTF-8 BOM, in UTF-16LE at the end, at an odd byte offset, before a surrogate, before U+FEFF and before a non-ASCII letter. It fires on the real #US-heap shape (length byte, UTF-16LE string, terminator byte), and by chance on UTF-16BE. It stays quiet on `/oxpd2x`, `/oxpd21` and `oxpd2/`. Hosted: linux printed `GUARD: clean (38 files; edition oxpd1)` once and windows `(39 files; edition oxpd1)` once, with `GUARD: G` 0 in both logs. The seat's real-output control (the new guard with `--edition oxpd1` on `out/linux`) fires the same five G4 lines as BASE. The route shapes that read clean are in **F4** below.

**(b) G3.** FOUND: the new magic values and `is_tar_header` fire on no real publish file. Evidence: the hosted `GUARD: clean (40 files)` and `(41 files)`, and the seat's byte-equal outputs of the new and the BASE guard (seat logs, not re-run). TESTED: ustar, GNU, pax, an unsigned v7 tar (6-digit and 7-digit checksum fields) and a bare 512-byte v7 header all fire. xar with header size 28, lzip v1, squashfs in both byte orders, WIM and OLE fire. The slips are in **F5**.

**(c) The folder binding.** FOUND: it is a real improvement on BASE, but not closed. The cases that fail closed: a guard on another folder, a guard flag in another place (`--release out/linux`), `path: |`, an `${{ x }}` path with blanks, `--file`, a Dockerfile with no plain COPY, `docker save`, `gh release upload`, and a push with no earlier build. The cases that pass with an unguarded or different folder are in **F1**, **F2** and **F3**.

**(d) R6 H8.** `check_spellings(head ci.yml)` gives `[]`, and the hosted rules job printed `RULES: clean (1020 files)`. Refused: `run: ${{ a }} |`, `${{ a }}|`, `${{ a }} >-`, `- ${{ a }} |`, two expressions then `|`, and `>${{ a }}`. Quiet: `run: | # ${{ a }}`, `if: ${{ a }}` and `run: ${{ a }} # |`. Info: `run: '${{ a }}' |` is not refused, but it is not valid YAML and opens no block.

**(e) The pin.** GET `git/ref/tags/v6.1.0` gives type `commit`, `0f4a354dd5547a28c70b7853dbd95d5b67886e73`. `releases/latest` is `v6.1.0`, published 2026-11-03T02:51:23Z. Both `uses:` lines (`ci.yml:37`, `:102`) hold it. In the hosted logs, each leg holds the line `Download action repository 'actions/setup-dotnet@0f4a354d...' (SHA:0f4a354d...)` once. The old pin `a98b5685` appears 0 times. Both legs are `success` (attempt 1), each with `total: 4306` and `failed: 0`. `workflow_sha256` (the file's own function) over the committed `ci.yml` gives `d5706285...9981`, which equals `REVIEWED_WORKFLOW`: True. `job_sha256` for `rules` and `secret-scan` equals the unchanged constants.

**(f) No release mode, deny-list untouched.** `--release` appears 0 times in `ci.yml` (control: `--edition` appears 2 times). `build/denylist/dev_ca_sha256.txt` at the head is byte-equal to BASE (`cmp`). The only `--release` text in the diff is inside K05's in-memory plants.

**(g) The mutants.** I re-ran all 8. Each is a single replace (count 1), and the tree was clean after (`status --porcelain` 0). Each run reports `Ran 140` and exactly one red, its expected cell: mRouteSlashOnly K01, mRouteNoBoundary K01, mRouteWideSlashOnly K02, mNoNewMagic K04, mNoV7Tar K04, mUploadAnyFolder K05, mPackagingAnyFolder K06, mH8Gone K07. Result: 8 of 8 MATCH. Red first, from the seat's log: exactly FLOOR, K01, K02, K04 and K07. The pin red proof: exactly `test_the_whole_workflow_is_the_reviewed_text`.

**Landing onto `b7608eca` by squash.** Compare `8221dd32...b7608eca`: 1 commit, which changes five `tests/Datasec.Suite.Panel*/PageScan.cs` files and adds `PageScanOriginTests.cs`. It touches no `src/Datasec.Suite.Server/**` file (what K03 reads), no `build/**` or `.github/**` file, and not the Dockerfile. The squash simulation passes (`Ran 140`, `OK`, `RULES: clean (1021 files)`), so the squash changes no verdict above. Main's own push run `46948213168` was a success. The PR's `pull_request` run will read `total: 4315` on both legs, as on PR 141's run (4306 + 9), with `RULES` at 1021.

## Findings
- **F1 Major: the folder binding accepts a folder named by an expression or variable, and folds case.** FOUND in `test_oxpd1_edition.py`:
  - `folder()` lowercases.
  - `guarded_folder` and `uploaded_folders` compare text only.
  TESTED (probe `bind.py`, `uploads_without_release_guard` count 0 = passes):
  - A guard on `${{env.D}}`, then a step that writes `D=out/secret` to `$GITHUB_ENV`, then an upload with `path: ${{env.D}}`: passes.
  - A guard on `$D` with an upload of `$D`: passes (upload-artifact does not expand shell variables).
  - A guard on `out/Linux` with an upload of `out/linux` (two different folders on the linux runner): passes. Packaging passes the same way with the guard on `out/Linux`.
  The commission asks that such a folder be a finding. The kit's D3 says "an upload whose folder cannot be read is a finding". Not exploited by today's `ci.yml`, and BASE accepted any folder at all, so this is no regression. HOW (round 2):
  - Refuse any guarded, uploaded or packaged folder that holds `$`, `${{` or `%`.
  - Compare folder names case-sensitively (drop `.lower()` in `folder()`).
  - Add one K05 subTest for each shape, with a mutant.
- **F2 Minor: `packaged_folders` reads only a plain two-word `COPY` line.** FOUND: `COPY_SOURCE` (`^COPY\s+(\S+)\s+\S+\s*$`). TESTED: beside a plain `COPY out/linux/ ./`, none of these is read, and packaging passes with only `out/linux` guarded:
  - `ADD out/secret /s`
  - `COPY --chown=1:1 out/secret /s`
  - `COPY out/a out/b /s/`
  - lowercase `copy out/secret /s`

  Also, `docker image build` is not seen as packaging at all (with no guard, the count is 0). The seat flagged the COPY half itself. HOW: treat any `ADD`, `COPY` or JSON-form line the pattern cannot read as unread (`None`, a finding), and match the `docker image build` and `buildx` forms.
- **F3 Minor (pre-existing, not a regression): the upload and guard detection is narrow.** TESTED, the same at BASE and at the head (`bind2.py`): with no release guard, each of these counts 0 and is not seen as an upload: `docker buildx build --push`, `docker/build-push-action` with `push: true`, `docker image push`, `az acr build`. Also counted as a release guard:
  - `python3 build/release_guard.py out/linux --release || true` (its exit code is swallowed)
  - `echo build/release_guard.py out/linux --release`

  A step between the guard and the upload may change the folder. HOW: record these as named limits, or widen `is_upload` and require that the guard step's run line starts with the interpreter and has no `||`.
- **F4 Minor: G4 has route shapes that read clean but are not named as limits.** TESTED (`g34.py`), each with `--edition oxpd1`, no G4:
  - a route template without its leading slash (`MapGroup("oxpd2")`, `[Route("oxpd2/devices")]`). ASP.NET Core accepts such templates (DERIVED, UNMEASURED here). K01 asserts that `oxpd2/devices` stays quiet.
  - `%2Foxpd2/...`
  - JSON `/oxpd2`
  - XML `&#47;oxpd2`
  - a fullwidth slash
  - `/oxp` NUL `d2/`

  The docstring names only "a route put together at run time from parts". Backstops: the adapter-name check of G4, and K03 at source level for Server sources (not for other projects). HOW: name the slashless template and the escaped shapes as limits in the docstring, or decide (Tuesday) to widen the rule.
- **F5 Minor: G3's new formats can slip by version or variant.** TESTED, no G3 on each of these:
  - a v7 tar whose checksum is the signed-char sum (a name byte above 127, as historic tars wrote it; POSIX readers accept both: DERIVED)
  - xar with a header size other than 28 (`\x00\x40`)
  - lzip version 0
  - squashfs LZMA-variant magics `qshs` and `shsq`
  - a wimlib pipable WIM (`WLPWM\0\0\0`)
  - an ISO 9660 image (`CD001` at 0x8001)
  - an archive appended after a PE (startswith only; the same at BASE)

  A plain-text file that starts with `sqsh` or `hsqs` is a G3 false positive (fail closed). Each format byte is DERIVED: K04 plants the same bytes, so it proves the code, not the formats. HOW: accept a signed checksum too, match `xar!` and `LZIP` without the version and size bytes, add `qshs` and `shsq` (or name them), and name ISO and the appended archive as limits.
- **F6 Info:** the seat's DEVIATIONS 2 (rules 1019 before `git add`) and DEVIATIONS 4 (`words.py` hits on `\x71` and `\x11`) are what they say: hex escapes in frozen magic bytes, not seat IDs. No seat ID, B-number or person's name is in the commit message (read by GET).

## What Tuesday must read on the PR before landing
1. Open the PR from `b2509a/x208-oa1-release` (no PR exists yet). Its `pull_request` run on the merged tree with `b7608eca` must show all four jobs green. Expect `total: 4315` on both legs, `RULES: clean (1021 files)` and `UNIT-TEST FLOOR: ran 140, floor 140`.
2. The PR's CodeQL check must be green. It is NOT RUN by anyone yet.
3. The PR head is still `1a277e8c...` (use `--match-head-commit`).
4. Carry F1 (Major) and F2 to F5 into round 2 (or record them as limits). None of them is reached by today's `ci.yml`, and the head's rules are each at least as strict as BASE's, so none blocks this landing.

GATE B2511: GO WITH FINDINGS @ 1a277e8
