# B2583 G1 gate: OXPd_2 release guard, G3 formats and R6 limits (seat X242), round 1 of 2

Reviewer: independent read-only G1 (Opus 5.5). Head `687da095abc1285db970abd2717dd1cfc0fc0e3f` on `b2581c/x242-release-guard-formats` (GET of the ref: this sha), one commit on `a1c8eadc0483b162a71b898f8ccd27cb75885bd4`. Reviewed 2026-12-04 from 16:42:49 to about 16:53 AEDT (clocks from `date`).

**Origin main:** GET `git/ref/heads/main` at 16:43 = `a1c8eadc0483b162a71b898f8ccd27cb75885bd4`. It has NOT moved off BASE, so no rebase or squash simulation is needed. Compare BASE...head: `ahead_by 1`, `behind_by 0`, 4 files. Pull requests from this branch: none yet (newest is 165, closed).

## What I did (all under `fleet/state/s381/d2583/`; nothing in the project or the lane)
- GET tarballs of the head and BASE into `d2583/head` and `d2583/base`. `diff -rq` showed exactly the four paths. I read the whole diff and read `build/release_guard.py` whole at head. The four head sha256 values match the kit's PREDICTED values (`3c86db3f...`, `9b5c3999...`, `3fff5656...`, `18a0fe1e...`).
- Whole suite, head: `Ran 152 tests`, `OK`. Whole suite, BASE: `Ran 149 tests`, `OK`.
- Red first, done again on my own: the BASE tree plus the head's `test_release_followups.py` gave `Ran 152`, `FAILED (failures=3)`. The three were the floor cell, K17 and K18, which equals `logs/red1.out`.
- I copied the frozen runner and json (sha256 `691a1a68...`, `15729250...`, equal to the kit) and ran the 13 rows on my own head copy: `MUTANTS: 13 of 13 MATCH, 13 of 13 undone equal`. Each row's red set is the one in the table, and `diff -r` of the head with the copy afterwards was empty.
- I ran 11 extra mutants of my own (`probes/mut.py`, `probes/extra-mutants.out`), with the whole suite for each row.
- False-finding scan, done again on my own (`probes/fp.py`). It runs BASE's guard and the head's guard over every `.tools/*/out/{linux,windows,linux-oxpd1,windows-oxpd1}` folder, with `--edition oxpd1` on the edition folders. Result: `FOLDERS 362 SAME 362 DIFF 0 HEAD-NONZERO 0 FILES 9873 BIGGEST-BYTES 2063360`. The control was a folder with a planted zlib file: BASE clean, head `GUARD: G3 planted.zz`, `DIFF 1`.
- Reach beyond the publish folders (`probes/packscan.py`). I imported the head's four new functions and ran them over:
  - the six .NET 10.0.15 host and runtime packs in `.tools/nuget-packages` (754 files)
  - the local SDK `.tools/dotnet/sdk/10.0.404` (3658 files)

  The four functions hit 0 files. The marker is present in 13 files (4 host templates; 9 SDK files, among them `apphost`, `csc` and `Microsoft.NET.HostModel.dll`), every one preceded by `0000000000000000`.
- Edge and size probes (`probes/edge.py`):
  - An empty file and a 1-byte file: the guard prints `GUARD: clean (2 files)`, rc 0, with no exception.
  - `is_zlib` over 300 MiB of text-like bytes with one control byte: 1.1 s.
  - `is_bundle` over 100 MiB of plain-host markers: 0.55 s.
- Hosted run `47274628769`. Event push, attempt 1, success; the only run for this sha. The four check-runs read by GET, each completed success. In the saved logs:
  - linux: `GUARD: clean (48 files)` 1, `GUARD: clean (46 files; edition oxpd1)` 1, `total: 4786` 2
  - windows: `GUARD: clean (49 files)` 1, `(47 files; edition oxpd1)` 1, `total: 4786` 2
  - rules: `Ran 152 tests`, `UNIT-TEST FLOOR: ran 152, floor 152`, `RULES: clean (1099 files)`
  - `GUARD: G<n>` 0 in both legs. The same regex matched the clean lines, which is the positive control.
- Commit, read by GET: one parent `a1c8eadc`. Author and committer `kamil.kreiser@datasec.com.au` are equal to `git config user.email` of the lane clone and of the shared checkout (git read verbs). The subject is ASCII and starts `OXPd release guard:`. The body is the one Co-Authored-By line. The 126 added lines hold 0 non-ASCII bytes (control `caf\xc3\xa9` counts 1). A case-insensitive scan of them for B-numbers, seat ids, names and 40-hex prints 0 (control: `G3` counts 7).

## NOT RUN / NOT TESTED
- No dotnet, no publish, no real single-file bundle (compressed or not). That the SDK writes a non-zero header offset before the marker is GENERAL KNOWLEDGE. K18 plants that offset, so K18 proves the code, not the format.
- No real lzma-alone written by an encoder other than Python's liblzma, no real ISO image, no real zlib from another producer. I did not run gitleaks myself; I relied on the seat's `logs/gitleaks-*.log` and checked by eye that the diff holds no 40- or 64-hex literal.
- CodeQL: NOT RUN by anyone. No pull request exists, so no `pull_request` run and no CodeQL check exists yet.
- I did not re-run `repo_rules.py` locally. The hosted rules job printed `RULES: clean (1099 files)`.

## Answers to the ask

**1. Detection correctness (file:line at head).**
- **lzma-alone**, `build/release_guard.py:200-207`. The check needs:
  - a properties byte below 225 (the largest valid lc/lp/pb byte is 224, GENERAL KNOWLEDGE)
  - a dictionary in `LZMA_ALONE_DICTIONARIES` (`:133`, from 2^12 to 2^31 and from 3x2^11 to 3x2^30)
  - a size of eight FF bytes, or with its top two bytes zero

  The guard asks for at least 13 bytes first (`:203`). Python's `FORMAT_ALONE` writes `5d`. My edge probe: a 13-byte head `5d 00 00 80 00` + 8xFF is True. Slips: a dictionary of another form (named at `:68-69`; see I3). Real-folder false positives: 0 of 9873 publish files, 0 of 4412 SDK and pack files.
- **zlib**, `:210-213`. The check needs:
  - CM 8 and CINFO <= 7
  - FCHECK, with FDICT allowed (wider, so it fails closed)
  - a byte outside `ZLIB_TEXT` (`:135`) anywhere in the file

  Slips: a zlib stream whose every byte is printable or tab/CR/LF (named at `:67-68`; see I2), and zlib not at offset 0 (named at `:70-72`). False positives: 0 in the reach above.
- **ISO 9660**, `:216-218`: `CD001` at `0x8001`, `0x8801` or `0x9001` (`:137`). Slips: raw 2352-byte-sector images, UDF-only images, and other disk-image formats (see M3). False positives: 0.
- **.NET bundle**, `:221-229`. Fires on any occurrence of the 32-byte marker (`:138-139`) whose 8 bytes before it are not all zero. A marker within 8 bytes of the file start counts as non-zero, which fails closed. The marker equals the bytes in the 10.0.15 host templates (`count 1` each, MEASURED by `probes/packscan.py`). Slips: none found within its frame.
- **R6 limits**, `build/repo_rules.py:72-74`. These are docstring lines only (the hunk is `-71,0 +72,3`, above `import hashlib`). No rule line changed.
- **The seat's two observations.**
  - Observation 1: "a managed assembly that carries the marker as a constant would be G3". It is fail-closed, so acceptable, and NOT a Major. MEASURED: the one such assembly at hand, the SDK's `Microsoft.NET.HostModel.dll` (and its net472 copy), carries the marker after 8 zero bytes, so it is CLEAN. The seat's DERIVED expectation does not hold for that file. No publish of today's shape ships it (`ci.yml:80`, `:115`: framework-dependent, not single-file; 0 `PublishSingleFile` in the tree, with `dotnet publish` matching 4 files as the control).
  - Observation 2: "a UTF-8 text starting with two zlib-valid bytes is G3". This is fail-closed and acceptable, NOT a Major. MEASURED: `b"x^ caf\xc3\xa9\n"` and `b"hb\xe2\x80\x94 note\n"` give `is_zlib` True. A BOM-prefixed text gives False. It is named at `:72-73`, and the stamped answer to Q-C2 covers it. It reds CI visibly and never passes a file silently. 0 of 9873 real publish files are hit. It is not pinned by a cell (M1).

**2. Can the cells fail?** Yes:
- K17 and K18 are red at BASE (my own red-first run). K19 is green at BASE by design, and two R6 mutants red it.
- All 13 frozen mutants change `build/release_guard.py` or `build/repo_rules.py` (product code, not cells). Each red set matched, and each row was undone.
- `ci.yml` changes one line, `:253` `FLOOR=149` -> `FLOOR=152`. `test_the_whole_workflow_is_the_reviewed_text`, `test_rules_job_is_the_reviewed_text` and `test_secret_scan_job_is_the_reviewed_text` are green at head. `test_pipeline_controls.py` (holding `REVIEWED_WORKFLOW`) is byte-equal to BASE, so `REVIEWED_WORKFLOW` holds.
- My extra mutants surviving the whole suite: `FcheckOff`, `CinfoOff`, `ZlibTextPlusHigh`, `ZlibTextNoTab` and `LzmaLenOff` (M1, M2). Killed: `DeflateNibbleOff`, `LzmaUnknownOnly`, `LzmaKnownOnly`, `Dict3Off`, `IsoSecondOff`, `BundleOffset4`.

**3. The false-finding scan.** Sound for what it claims. 362 folders today (358 at the seat's run; 4 since) compared BASE against head: SAME 362, with a planted control that fires.

What it does NOT cover:
- **All one shape, and small.** Every folder is a framework-dependent publish of this server, from seats of earlier rounds. The largest file is 2,063,360 bytes.
- **No self-contained or single-file publish.** My pack/SDK reach covers the self-contained file set as loose files (0 hits). A single-file publish fires by design.
- **No Docker image layer.** The guard is not run on the image.
- **Not future dependencies.** A new package can add a UTF-8 text starting `x `, `hb`, `80`, `(r` and the like.

**4. Performance and robustness.**
- No new whole-file READ: `walk` already reads each file whole (`:360-361`, as at BASE).
- New per-file cost:
  - `is_bundle`: one `bytes.find` pass, plus one per marker found
  - `is_zlib`: `set(data)`, only after the two-byte header test passes; at most 256 entries, 1.1 s per 300 MiB
  - the rest: fixed-offset slices

  ZIP members are bounded at 1 GiB (`:112`).
- Exceptions: none reachable on `bytes` input. Empty, 1-byte and short files are handled (`:203`, `:212`, slices).

**5. The commit.** One commit, one parent `a1c8eadc`, the four paths only, each `modified` (+126 -10). The identity is the configured one. The message holds no seat, B-number, person, card or ruling. ASCII. No secret literal.

## Findings
- **M1 Minor: the zlib clause is under-pinned.** At `build/release_guard.py:135` and `:212-213`, four mutants survive the whole suite (`probes/extra-mutants.out`):
  - `FcheckOff`: the FCHECK test dropped
  - `CinfoOff`: the CINFO <= 7 test dropped
  - `ZlibTextNoTab`: tab and CR dropped from `ZLIB_TEXT`
  - `ZlibTextPlusHigh`: bytes 0x80-0xFF admitted as text

  The first three only widen G3, toward false positives. `ZlibTextPlusHigh` is a real weakening that no cell sees: a zlib stream with no control byte would pass. The Q-C2 behaviour (a UTF-8 text starting with zlib-valid bytes is G3) is also unpinned. Disposition: non-blocking. Next round: add K17 rows "`x^` + one UTF-8 letter fires", "a two-byte header failing FCHECK in a binary file stays quiet" and "CINFO 8 stays quiet".
- **M2 Minor: the length guard of `is_lzma_alone` is unpinned.** At `:203`, `LzmaLenOff` survives. Without the guard, an empty file raises `IndexError` at `data[0]`, a traceback in place of a G3 line. No cell anywhere plants an empty file into a guard run. Disposition: non-blocking. Next round: a cell with an empty and a 1-byte file, asserting `GUARD: clean`.
- **M3 Minor: the Limits read as a closed list of formats not seen, but are not one.** At `:67-75`, the Limits name brotli, zlib in plain text, other lzma-alone heads and appended archives. Formats with a magic that G3 neither checks nor names (GENERAL KNOWLEDGE): raw 2352-byte-sector CD images, UDF-only images, VHD/VHDX/VMDK/qcow2/DMG, LZO, an LZ4 skippable frame, framed Snappy, ARJ and LHA. Owed item 11 should be recorded as closed for the four formats, not as "the guard sees every format". Disposition: non-blocking. Records, plus one Limits sentence next round.
- **I1 Info:** observation 1. The bundle marker in `Microsoft.NET.HostModel.dll` (SDK 10.0.404) sits after 8 zero bytes and is clean (MEASURED). Any assembly that carries it otherwise fails closed. Acceptable.
- **I2 Info:** observation 2 and Q-C2. A UTF-8 text starting with two zlib-valid bytes is G3, which is fail-closed and named at `:72-73`. Acceptable. The kit's reason for Q-C2, "a plain text cannot hold a deflate body", overstates: printable-only deflate streams can be built on purpose (GENERAL KNOWLEDGE). The code's Limits are honest ("nor is zlib in a file of plain text"). No change.
- **I3 Info:** lzma-alone from an encoder that writes another dictionary form is not seen. One example: the LZMA SDK rounds dictionaries of 2 MiB and more to MiB multiples, for example 5 MiB (GENERAL KNOWLEDGE). This is named at `:68-69`.
- **I4 Info:** a reflow leaves the short docstring line `:44-45` "In release mode it / also holds for a key store". Cosmetic.
- **I5 Info:** the kit says the seat's scan saw 358 folders; today there are 362, all equal between BASE and head.

## FOUND / TESTED / HOW
- **FOUND:** the four new G3 detections do what the kit says, at the lines above. They only add findings, and none fires on 9873 real publish files or 4412 SDK and pack files. K17 and K18 are red-first, and K19 pins R6. 13 of 13 frozen mutants match. Five extra mutants survive (M1, M2). FLOOR 152 is the only workflow change, and `REVIEWED_WORKFLOW` holds. The hosted run is PASS with guard lines 48/49 and 46/47. The commit is clean. Main is unmoved.
- **TESTED:** both suites; red first; 13 frozen and 11 extra mutants; the BASE/head scan over 362 folders with a control; a pack and SDK reach; edge and size probes; the hosted logs and check-runs; the commit by GET.
- **NOT TESTED:** a real single-file bundle, real ISO, other lzma encoders, CodeQL, local gitleaks.
- **HOW:** gh GET under OXPd's own `GH_CONFIG_DIR`. Python 3.14 programs under `fleet/state/s381/d2583/probes/`. Git read verbs on the lane clone.

## Before landing
1. Open the pull request from `b2581c/x242-release-guard-formats`. Its `pull_request` run must be four jobs green, with `total: 4786` on both legs, `RULES: clean (1099 files)` and `UNIT-TEST FLOOR: ran 152, floor 152`. CodeQL must be green; nobody has run it.
2. Land by squash with `--match-head-commit 687da095abc1285db970abd2717dd1cfc0fc0e3f`.
3. Carry M1 to M3 to the next round or to records. None blocks this landing: every new clause only adds G3 findings.

GATE B2583-X242: GO WITH FINDINGS
