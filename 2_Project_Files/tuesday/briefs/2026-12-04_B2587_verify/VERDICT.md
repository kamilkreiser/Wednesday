# B2587 G1 gate: OXPd_2 release guard pins (seat X244), round 2 of 2 on the class "G3 formats and R6 limits"

Reviewer: independent read-only G1 (Opus 5.5). Head `33cbdcfc8c1c4ec5962969e45ce6774a66bffa47` on `b2586b/x244-release-guard-pins` (GET of `git/ref`: this sha, at 18:46:38). One commit on `2e0ddcb1a8efd1f08dc30cc43045848838fe1450`. Reviewed 2026-12-04 from 18:39:34 to about 18:48 AEDT (clocks from `date`).

**Origin main:** GET `commits/main` at 18:39:47 and GET `git/ref/heads/main` at 18:46:38 both = `2e0ddcb1a8efd1f08dc30cc43045848838fe1450`. It has NOT moved off BASE; lane A (X243) has not landed. Compare BASE...head by GET: `ahead_by 1`, `behind_by 0`, 3 files (`ci.yml` +1 -1, `release_guard.py` +4 -0, `test_release_followups.py` +24 -0). Open pull requests: 0 (GET `pulls?state=open`, `length` 0).

## What I did (all under `fleet/state/s383/d2587/`; nothing written in the project or the lane)
- GET tarballs of head and BASE into `d2587/head` and `d2587/base`. `diff -rq` lists exactly the three paths, confirming the seat's compare. I read the whole `diff -u` of each, and the guard at head (`cat -n`, lines 40-100, 125-240, 290-420). The three head sha256 values equal the kit's PREDICTED values (`a0cf1db2...`, `d6555d55...`, `d9a2b650...`); the three BASE values equal the kit's BASE values.
- Whole suite (`python3 -I -B -m unittest discover`) on my own copies: head `Ran 154`, `OK`; BASE `Ran 152`, `OK`.
- Red first, done again on my own: the BASE tree plus the head's `test_release_followups.py` gave `Ran 154`, `FAILED (failures=1)`, the floor cell `test_unit_test_floor_equals_the_number_of_planted_controls` alone. That equals `logs/red1.out` and `logs/step-guard.out`; `logs/green.out` reads `Ran 154`, `OK`. So K20 and K21 are green on BASE's guard code (they are pins, as the kit says), and the red-first logs are real.
- AST compare (`probes/ast_wf.py`): `ast.dump` of `release_guard.py` with the module docstring dropped is equal at both ends (`True`); every function and class docstring is equal too (`True`); control, `0x7f` -> `0x80` in a copy, differs (`True`).
- Workflow (`probes/wf.py`, importing the head's own `test_pipeline_controls.py`, which `cmp` shows byte-equal to BASE): head `workflow_sha256 == REVIEWED_WORKFLOW` True, rules job True, secret-scan job True, `floors [154]`, planted 154; BASE the same with 152. Control: one byte changed outside FLOOR differs (`True`). `--release` in the head `ci.yml` 0 (control `release_guard.py` 4). The deny-list `cmp` BASE/head rc 0.
- Mutants of my own (`probes/mut.py`, `probes/mut.out`, whole suite per row, file restored, `UNDONE True`, and `diff -r` of my working copy against the head tarball empty): 21 rows. Combinations (`probes/combo.py`, `probes/combo.out`): 3 rows.
- The Limits sentence (`probes/limits.py`, `probes/limits.out`): synthetic heads of every format the sentence names, run through the head guard's `main`.
- Commit by GET (`probes/commit.json`), the check-runs and the Actions runs of the head by GET, and the saved hosted logs counted by `/usr/bin/grep -c -i -F`.

## Answers to the ask

**1. Is any code line of the guard changed?** No. MEASURED by my own AST compare (above): code equal, docstrings differ. The one hunk is `@@ -73,6 +73,10 @@`, four added lines at `build/release_guard.py:76-79`, inside the module docstring that closes at `:99` (`"""`) above `:100 import base64`. Agrees with the seat's check (6).

**2. Can the cells fail?**
- Gate B2583's four zlib survivors, in that gate's own exact rewrites (`d2583/probes/mut.py` lines 4, 5, 13, 14): `B83-FcheckOff`, `B83-CinfoOff`, `B83-ZlibTextNoTab` (tab AND CR dropped) and `B83-ZlibTextPlusHigh` each red K20 alone, by FAIL `AssertionError`. `B83-LzmaLenOff` reds K21 alone, by ERROR `IndexError`. (`probes/mut.out`.)
- The seat's 7 frozen rows (`logs/mutants.out`): `MUTANTS: 7 of 7 MATCH, 7 of 7 undone equal`, every row `Ran 154`. I read each `logs/mut/mu-*.log`: the red is real and of the right kind in each. `mCinfoOff` lists `GUARD: G3 window.bin` extra; `mFcheckOff` `fcheck.bin`; `mZlibTextNoCR` `crlf.txt`; `mZlibTextNoTab` `tab.txt`; `mZlibTextPlusHigh` exit `0 != 1` with `GUARD: clean (6 files)`; `mLzmaLenOff` and `mZlibLenOff` `IndexError: index out of range`.
- **On a guard that raises:** no. The cells call `release_guard.main` in-process (`test_release_followups.py:89-93`), and `Guard.walk` catches only `OSError` around the read (`release_guard.py:361-368`), so an exception in `judge` reaches the test as an ERROR. A guard that turns the exception into a G3 finding also reds K21 (`COMBO SwallowG3+LzmaLenOff`: red K21, exit 1). A guard that swallows the exception silently does not (I2).
- **On a guard that widens the text set:** partly. The full widening (0x80-0xFF) and dropping tab, CR or LF are killed. Narrower widenings survive the whole suite (m1).
- Extra kills of mine: `X-ZlibOff`, `X-TextPlusFF`, `X-TextNoLF`, `X-Cinfo8`, `X-Cinfo6`, `X-Fcheck01`, `X-CMAny` (K17), `X-ZlibLen1`, `X-NotTextAll`.

**3. The Limits sentence.** True. The code part of the guard (`tail -n +100`) counts 0 for each of `conectix`, `vhdxfile`, `KDMV`, `QFI`, `koly`, `LZO`, `sNaPpY`, `\x60\xea`, `-lh`, `BEA01`, `NSR0`, `TEA01`, `2352` and `\x2a\x4d\x18` (`/usr/bin/grep -c -i -F`; controls `CD001` 2, `MSWIM` 1). Behaviourally (`probes/limits.py`), 14 synthetic heads of the named formats give exit 0, `GUARD: clean (14 files)`: a raw 2352-byte-sector image with its sync bytes and `CD001` at sector 16, a UDF-only image (`BEA01`/`NSR02`/`TEA01` at 0x8001/0x8801/0x9001), dynamic and fixed VHD, VHDX, VMDK, qcow2, DMG (`koly` trailer), LZO, LZ4 skippable frames (`0x50` and `0x5F`), framed Snappy, ARJ and LHA. Control: an LZ4 frame head and a UDF bridge image (`CD001` at 0x8001) fire `GUARD: G3`, exit 1. The magic values are GENERAL KNOWLEDGE.

**4. The workflow.** `diff -u` of `ci.yml`: exactly one changed line, `:253` `FLOOR=152` -> `FLOOR=154`. `REVIEWED_WORKFLOW` holds the committed file: `workflow_sha256` of the head `ci.yml` equals the constant, and so do both job fingerprints (`probes/wf.py`). FLOOR 154 equals the planted-control count 154.

**5. Did the three B2583 Minors close as the kit says?**
- **M1:** closed for the four named survivors and the gate's three named rows (`utf8.txt` is "`x^` + one UTF-8 letter", `fcheck.bin` the failing FCHECK in a binary file, `window.bin` CINFO 8). Partial text-set widenings remain unpinned (m1).
- **M2:** closed. K21 plants an empty and two one-byte files and asserts `GUARD: clean (3 files)`, exit 0. A shorter length guard (`len(data) < 1`) survives, but it is an equivalent mutant (I1).
- **M3:** closed, and the sentence is true (answer 3). It slightly under-states what is seen (I3).

**6. The commit.** One parent, `2e0ddcb1a8efd1f08dc30cc43045848838fe1450` (GET). Three paths only, each `modified`. Author and committer `kamil.kreiser@datasec.com.au`, equal to `git config --get user.email` of the lane clone and of the shared checkout (git read verbs). The message is a 215-character subject starting `OXPd release guard:` plus the one Co-Authored-By line. It is ASCII, with 0 seat ids, B-numbers, S- or C-numbers (underscore-aware, control 2). It holds 0 names or process words (control 2). The 29 added lines hold 0 non-ASCII bytes (control 1), 0 40- or 64-hex literals (control 1), and 0 sleep/subprocess/socket/urllib/requests/environ/platform (control 1). The commit is unsigned (`verification.reason unsigned`), as was round 1's.

**Hosted run.** GET `actions/runs?head_sha=`: 1 run, `47289623348`, event push, attempt 1, completed success. GET `check-runs`: `total_count 4`; `linux`, `windows`, `rules` and `secret-scan` each completed success, app `github-actions`. `logs/hosted3.out` last line: `HOSTED 33cbdcfc8c1c4ec5962969e45ce6774a66bffa47: PASS`. My own counts over the saved logs (`/usr/bin/grep -c -i -F`):
- linux: `GUARD: clean (48 files)` and `GUARD: clean (46 files; edition oxpd1)`, `total: 4850` 2
- windows: `(49 files)` and `(47 files; edition oxpd1)`, `total: 4850` 2
- `GUARD: G` 0 in both legs (control `GUARD: clean (` 2 each)
- rules: `Ran 154 tests` 1, `UNIT-TEST FLOOR: ran 154, floor 154` 1, `RULES: clean (1112 files)` 1
- `CELL-WATCH` 0 in all three

The totals equal BASE's push run (4850 + 0).

## Findings
- **m1 Minor: K20 pins the text set at a few points, not the whole set.** Where: `build/release_guard.py:139` (`ZLIB_TEXT`) and `build/tests/test_release_followups.py:445-458`. Evidence (`probes/mut.out`): five widenings survive the whole suite, `Ran 154`, red `[]`:
  - `X-TextPlusCont`: 0x80-0xBF admitted
  - `X-TextPlusC3`: 0xC3 alone admitted
  - `X-TextPlusNUL`: 0x00 admitted
  - `X-TextPlusVTFF`: 0x0B and 0x0C admitted
  - `X-TextPlusDEL`: 0x7F admitted

  K20's two firing shapes hold only 0xC3, 0xA9 and 0xFF above 0x7E, and no control byte at all. Each surviving mutant makes G3 miss more zlib files (fail open). A real deflate stream of any length is very unlikely to avoid every byte outside such a set, so the practical reach is small (DERIVED). Disposition: non-blocking; records. When this clause is next touched, add a cell that plants one `x^`-headed file per byte value outside the set and asserts each fires.
- **I1 Info: `len(data) < LZMA_ALONE_HEAD` is equivalent to `len(data) < 1`.** Where: `release_guard.py:207`. For 1 to 12 bytes the size slice is shorter than 8 bytes, so neither size test can hold. MEASURED: 240000 short heads, 0 differences; control, a 13-byte FF head, True for both. `X-Lzma1` survives as an equivalent mutant, not a gap: K21's empty file pins all that the guard does.
- **I2 Info: the suite does not pin that an exception in `judge` is not swallowed.** A `try/except Exception: pass` around `self.judge` (`release_guard.py:369`) survives the whole suite. With `LzmaLenOff` on top, K21 passes (`COMBO SwallowSilent+LzmaLenOff`: red `[]`). This needs a new code path, not a broken clause, and it is outside this change's frame. Disposition: records.
- **I3 Info: the new sentence under-states what is seen.** `release_guard.py:78-79` says such a file "is not seen unless its first bytes also match a format named above". Such a file is also seen when it holds `CD001` at an ISO offset (control `udf-bridge.img` fired), the bundle marker anywhere, or a ZIP end record (`zipfile.is_zipfile`, `:308`). This errs toward claiming less and agrees with `:70-72`. No change.
- **I4 Info: CodeQL has not run.** No pull request exists, so there is no `pull_request` run and no CodeQL check (`check-runs` total 4, none CodeQL).

## FOUND / TESTED / HOW
- **FOUND:**
  - No code line of the guard changed (AST); the Limits sentence is true.
  - K20 reds under each of round 1's four zlib survivors, and K21 under `LzmaLenOff`. The red-first logs are real. The 7 frozen rows match.
  - FLOOR 154 is the only workflow change, and `REVIEWED_WORKFLOW` holds.
  - The commit is clean. The hosted run passes with guard lines 48/49 and 46/47. Main is unmoved.
  - One Minor: partial text-set widenings survive.
- **TESTED:**
  - both suites, and red first again
  - 21 of my own mutants plus 3 combinations, besides reading the seat's 7 rows and logs
  - the AST and workflow fingerprints
  - 14 named-format heads with controls
  - the commit, check-runs and runs by GET, and the saved hosted logs
- **NOT TESTED:**
  - CodeQL (no pull request)
  - local gitleaks (I relied on the hosted secret-scan job and on my hex scan of the added lines)
  - `repo_rules.py` locally (hosted `RULES: clean (1112 files)`)
  - real images of the named formats (synthetic heads only)
  - no dotnet, no publish
- **HOW:** gh GET under OXPd's own `GH_CONFIG_DIR`; git read verbs (`config --get`, `log`) on the lane clone and the shared checkout. Python 3.14 (`/opt/homebrew/bin/python3 -I -B`) programs under `fleet/state/s383/d2587/probes/`, run on copies under `d2587/work/`.

## Before landing
1. Open the pull request from `b2586b/x244-release-guard-pins`. Its `pull_request` run must be four jobs green, with `total: 4850` on both legs (or the then-main's total + 0), `RULES: clean (1112 files)` and `UNIT-TEST FLOOR: ran 154, floor 154`. CodeQL must be green.
2. Land by squash with `--match-head-commit 33cbdcfc8c1c4ec5962969e45ce6774a66bffa47`. If X243 lands first, it is path-disjoint (`src/`, `tests/`) and adds no `build/tests` cell, so FLOOR 154 holds.
3. m1 and I2 go to records. None blocks: this change adds no rule and no code, only pins and a true Limits sentence.

GATE B2587-X244: GO WITH FINDINGS
