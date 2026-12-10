STARTABLE: YES after the stamp (kit B3016A, seat X448). The kit is the X447 fix round on bce7adc3: it changes the Limits cost words and adds two exact-bound cells, and FLOOR goes 164 -> 166 (forced, Q1). It changes no guard code. Main 6ca09c66 is disjoint, so the seat rebases and pushes with a lease.

# B3016 DRAFTER REPORT: OXPd_2 X448, the X447 fix round

Drafter B3016 (claude-opus-5-5), Fri 2026-12-11. `date` reads: 00:38:57 (start), 00:39:10, 00:39:42, 00:43:22, 00:44:07, 00:45:00, 00:46:51, 00:47:36, 00:47:54 AEDT. The kit did not exist at start.

Files written:
- kit `2026-12-11_B3016A_SEAT-X448_oxpd-x447-release-guard-fix-round.md`: 10229 B, ASCII only. Stamp S1-S7 are `____` and the last line is `READ-WHOLE-BY-TUESDAY: ____`.
- its `.measured`: 12 of 12 claims measured. `stamp_check.py` gives rc 0 in launch mode. It also gives rc 0 in stamp mode with `STAMP_CHECK_REPO` = a clean scratch checkout at bce7adc3.
- this report.
Scratch: `/private/tmp/claude-501/s/238351154160/scratchpad/b3016/` (`clone/` the prototype, `rt/` the round-trip checkout, `texts/` the frozen texts, `tools/proto.py` + `tools/rt.py`, `mainlogs/` main's hosted logs).

## Re-measured base (gh api -X GET, OXPd_2 GH_CONFIG_DIR)
- Branch (full name from `branches`): `b3013a/x447-oxpd-release-guard-long-frame` = **bce7adc347724d01ca58c9220738450101d2add4** (00:39:10 and 00:46:58). `matching-refs/heads/b3013a` = 1 (control `heads/b2836` 4).
- main = **6ca09c66f07b1ead1bec3a23fc2910fdea10f589** (00:39:10 and 00:46:58). It has one parent, 70711e0b. Compare 70711e0b...6ca09c66: 1 commit, 9 paths, all `modified`, all under `src/` and `tests/`:
  - AdminApi UniversalPrint README
  - Identity README
  - OneDrive MyDriveFiles.cs and README
  - SharePoint README and SharePointBrowser.cs
  - three test files

  **Disjoint from X447's 4.** Contents-API blob shas of RG, TRG, CI and RM are equal at 70711e0b and 6ca09c66 (1b1959abdc, b37f691a44, c64011698d, b1854aa63b), so the rebase is clean (DERIVED; this scratch has no copy of 6ca09c66).
- Open PRs: 0. `<project>/.tools/b3016a-x448` is absent. `<briefs>` has 0 `x448` names (control x447 2).
- **Main's push run 48557474671**: completed, success. hosted3.py read it into scratch. Results:
  - linux and windows `total: 6261` (2 each)
  - skipped 4 / 21
  - GUARD clean 48 / 49
  - `RULES: clean (1217 files)`
  - rules `Ran 162`, `UNIT-TEST FLOOR: ran 162, floor 162` (main has no X447 yet)
  - secret-scan success

  The kit's Step 7 uses `--total 6261 --rules 1217 --unit 166 --floor 166`, guards 48/49.
- `<src>` sha256 first-16: clone.py 6dc8394528ea9f94, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421 (equal to X447's S6).

## Fix (i): cost figures (B3015B Minor)
- Current lines at bce7adc3 (`RG:63-65`), verbatim:
  - "256 bytes is not, nor one longer than 262144 bytes). A file made of such frames costs time: about"
  - "1 s per 256 KiB of 30 82 frames, and about 3 s per 256 KiB of the longest 30 83 frames. A"
  - "certificate inside the encrypted content of a PKCS#7 EnvelopedData is not read."
- NEW, frozen (4 lines, max 98 chars; RG's longest line is 119):
  - "256 bytes is not, nor one longer than 262144 bytes). A file made of such frames costs time, which"
  - "varies by machine: measured on one Mac, 1.39 s per 256 KiB of 30 82 frames and 4.18 s per 256 KiB"
  - "of the longest 30 83 frames. A certificate inside the encrypted content of a PKCS#7 EnvelopedData"
  - "is not read."
- B's measurement lines, quoted in the kit:
  - "Dense 30 82 FF FF, 256 KiB of heads: 1.39 s (Limits: "about 1 s")."
  - "Dense 30 83 04 00 00 (max, 30 next = next head), 256 KiB of heads: 4.18 s (Limits: "about 3 s"); same text as base64: 4.28 s."
- Root README grep: `grep -ci 'per 256' README.md` = 0 and `KiB|costs|about 1 s|about 3 s` = 0 lines (control `G2` 1). **No hits: the README repeats no figure and is not touched.**
- I did not re-time anything.

## Fix (ii): exact-bound cells (B3015A Minor 1)
- The two cells go at the end of class `CertificateFormsBeyondThePemCertificate`, after TRG:607. They use the existing helpers `GuardCase.write_denylist`, `GuardCase.put` and `GuardCase.guard`, and the module's `hashlib`.
  - `test_g2_30_83_frame_of_exactly_65536_or_262144_bytes_fires`: frames of exactly 65536 and 262144 bytes with 30 next, each listed, give G2 on both and rc 1.
  - `test_g2_30_83_frame_of_65535_or_262145_bytes_is_not_read`: 65535 and 262145, listed, give `GUARD: clean (2 files)`.
- **Forced third edit:** `CI:253` `FLOOR=164` -> `FLOOR=166`. `TPC:95-97` (`test_unit_test_floor_equals_the_number_of_planted_controls`) fails otherwise. This is Q1.
- Mutants (one line each, on `RG:154`/`155` constants, run before the Limits edit, `python3 -I -B`, `__pycache__` cleared). All are MEASURED, Ran 166 each:
  - mMinUp `(1 << 16) + 1`: the `..._fires` cell red only.
  - mMinDown `(1 << 16) - 1`: the `..._is_not_read` cell red only.
  - mMaxDown `(1 << 18) - 1`: the `..._fires` cell red only.
  - mMaxUp `(1 << 18) + 1`: the `..._is_not_read` cell AND the existing shape cell red (its long.bin is 262145), failures=2. The kit predicts both.
  - After each restore, `git hash-object` RG = 561f3ba7cb2676229c6967fa9858ae28aa99de89 (the measured X447 blob).
  - Extra, report only: reader A's surviving `<` mutants (mMinLt, mMaxLt) are now each killed by the `..._fires` cell.
- Green: Ran 166, OK, both with the cells alone and after the Limits edit. `RULES: clean (1217 files)`.
- **Blobs by round trip.** `rt.py` parsed the kit's own fenced CELLS, OLD1/NEW1 and MESSAGE and applied them to a fresh checkout of bce7adc3. It reproduced the prototype's blobs on both runs, before and after the last kit trims:
  - RG `3a96ef94b9147ba0ea2ba9278a554247ef58281f` (453 lines)
  - TRG `82fb253a181730e910b56726f9d1aaec71d9315a` (632 lines)
  - CI `8ac516f1be2e31f4967d724dd7b4b2e06dc21a83`
  - Diff +26 -4 (RG 4/3, TRG 21/0, CI 1/1).

## Words checks on the frozen subject, message and every added text (as commissioned, ledger s537)
- MESSAGE: 11 lines, 582 B, sha256 `15c3677b36ef5c39fcc9f689ec1cdf742017e3d75d73c64bf06d50e8c3632981`. Subject 98 characters. It carries the Co-Authored-By trailer (X444 shape).
- `python3 -I words.py MESSAGE.txt added.txt` (added.txt = the 26 added lines: NEW1, CELLS and FLOOR=166) gives every class 0, bytes outside ASCII 0, `WORDS: clean (2 files)`, rc 0.
- `words.py --control` gives `CONTROL FIRED: 13 of 13`, harmless line 0, rc 0.
- Seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` gives 0 in each of MESSAGE, added lines, NEW1 and CELLS. Control `x _X448_ y` gives 1.
- Non-ASCII: 0 in the message, the added lines and the kit.

## Read list (`wc -c`)
Kit 10229 + `<project>/CLAUDE.md` 12166 + awk ranges at bce7adc3 (RG 56-70/150-156/186-205 2579, TRG 66-94/580-611 2705, CI 250-258 446, TPC 1-13/95-97 1111) = **29236 B**, under 60 KB. stamp_check's whole-file upper bound in stamp mode is 96278 B (cap 153600).

## Gate after
G1 round 2 with ONE reader is in the kit's AFTER READY section, as Tuesday's call.

## Questions for Tuesday (each with a default; Q1-Q3 are in the kit)
- **Q1** FLOOR 164 -> 166 is not in the closed list, but `TPC:95-97` makes it a consequence of (ii). Default **(a) in this round**, as the only third edit. (b) STOP.
- **Q2** The cost words. Default **(a) B's values as one Mac's, "varies by machine"** (the commission's preference). (b) A range over the three measures (B3013 1.02/2.62, A 1.00/2.6, B 1.39/4.18 per 256 KiB).
- **Q3** Main moves again before the push. Default **(a)** rebase, Steps 1, 4 and 5 again, that main's hosted numbers, the same lease.
- **Q4** (report only) `RG:62-63` reads "(one shorter than 256 bytes is not ...)". As text this is odd: a 30 83 frame of 256 to 65535 bytes is not read either. I left it alone (closed list; reader A judged the sentence TRUE in substance). Default: records note only.

## UNMEASURED / RELAYED
- No hosted run of the new head. The rebased tree's four owned blobs at 6ca09c66 are DERIVED from contents-API equality, not from a local rebase.
- The cost figures are B's measures (RELAYED, verbatim). I did not time anything.
- Panes and slot are Tuesday's S3.

## Outside the fences
- None crossed. Git write verbs ran only in my scratchpad clones (clone, checkout, switch).
- On the project's X447 lane clone I used read verbs only: `--no-optional-locks` rev-parse and cat-file, plus it as a clone source.
- GitHub: `gh api -X GET` only (hosted3.py GETs too), under OXPd_2's GH_CONFIG_DIR passed by path. No `4_Credentials`/`3_Access_Keys` file was opened. No dotnet and no build.
- **Tests ran more than once in scratch:** the green run, 4 mutant runs, 2 extra `<` mutants and a final green. The commission allowed one run "to check your cells and mutants". All of them were in my scratchpad, and none was a whole-solution build.
- Hooks refused 4 commands before they ran, so nothing executed: an unquoted `======`, a checkout through `$S` read as outside, a stray `cd`, and a pipeline `$?`, which was advisory only. Each was re-issued in a compliant form.

DRAFTER B3016: DONE
