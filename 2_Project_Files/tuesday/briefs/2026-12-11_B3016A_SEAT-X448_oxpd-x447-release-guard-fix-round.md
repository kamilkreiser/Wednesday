From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X448 (kit B3016A): fix round on X447's `bce7adc347724d01ca58c9220738450101d2add4`** (Tuesday's ruling after G1 round 1 GO/GO, not the product owner's). ONE new commit on the same branch. **Limits words, two cells; no guard code change.** Python only.

## WHY (MEASURED by drafter B3016, scratch clone at bce7adc3, after `date` read 00:38:57)
`RG` = `build/release_guard.py`, `TRG` = `build/tests/test_release_guard.py`, `CI` = `.github/workflows/ci.yml`; READ ONLY `RM` = `README.md`, `TPC` = `build/tests/test_pipeline_controls.py`.
- **Fix (i), verdict B3015B Minor (cost figures low).** `RG:63-65` (OLD1 below) say about 1 s and 3 s per 256 KiB. Verdict B, section 2, verbatim: "Dense 30 82 FF FF, 256 KiB of heads: 1.39 s (Limits: "about 1 s")." and "Dense 30 83 04 00 00 (max, 30 next = next head), 256 KiB of heads: 4.18 s (Limits: "about 3 s"); same text as base64: 4.28 s." `RM` repeats no figure (`grep -ci 'per 256'` 0; control `G2` 1).
- **Fix (ii), verdict B3015A Minor 1 (no exact-bound cell).** `RG:154-155` set `DER_LONG_FRAME_MIN = 1 << 16` and `DER_LONG_FRAME_MAX = 1 << 18`; `RG:202` compares inclusive. `TRG:583-607` use 65520, 70005 and 262145 only: a bound off by one survives.
- **FLOOR.** `TPC:95-97`: `FLOOR` = the number of cells under `build/tests`, so 164 -> 166 (`CI:253`): the one edit outside (i) and (ii), forced by (ii) (Q1).

## RULES (CLOSED; any other edit, or a count not 1: STOP)
1. **Cells** by ONE program: CELLS (blank first line included) after `TRG:607`, the end of class `CertificateFormsBeyondThePemCertificate`. Helpers, unchanged: `GuardCase.write_denylist`, `.put`, `.guard`.
```
CELLS

    def test_g2_30_83_frame_of_exactly_65536_or_262144_bytes_fires(self):
        rows = {name: bytes.fromhex("3083") + size.to_bytes(3, "big") + bytes.fromhex("30") + b"\x5a" * (size - 1)
                for name, size in (("min.bin", 65536), ("max.bin", 262144))}
        self.write_denylist([hashlib.sha256(row).hexdigest() for row in rows.values()])
        for name, row in rows.items():
            self.put(name, b"\x07" * 100 + row + b"\x09" * 100)
        code, lines = self.guard()
        self.assertEqual(code, 1, lines)
        for name in rows:
            self.assertIn("GUARD: G2 " + name, lines)

    def test_g2_30_83_frame_of_65535_or_262145_bytes_is_not_read(self):
        rows = {name: bytes.fromhex("3083") + size.to_bytes(3, "big") + bytes.fromhex("30") + b"\x5a" * (size - 1)
                for name, size in (("under.bin", 65535), ("over.bin", 262145))}
        self.write_denylist([hashlib.sha256(row).hexdigest() for row in rows.values()])
        for name, row in rows.items():
            self.put(name, b"\x07" * 100 + row + b"\x09" * 100)
        code, lines = self.guard()
        self.assertEqual(code, 0, lines)
        self.assertIn("GUARD: clean (2 files)", lines)
```
2. **FLOOR**: in `CI`, the line `          FLOOR=164` (count 1) becomes `          FLOOR=166`.
3. **Limits**: in `RG`, OLD1 (3 lines, count exactly 1) becomes NEW1 (4 lines); temp + `os.replace`. A block is the text under its label line:
```
OLD1
256 bytes is not, nor one longer than 262144 bytes). A file made of such frames costs time: about
1 s per 256 KiB of 30 82 frames, and about 3 s per 256 KiB of the longest 30 83 frames. A
certificate inside the encrypted content of a PKCS#7 EnvelopedData is not read.
NEW1
256 bytes is not, nor one longer than 262144 bytes). A file made of such frames costs time, which
varies by machine: measured on one Mac, 1.39 s per 256 KiB of 30 82 frames and 4.18 s per 256 KiB
of the longest 30 83 frames. A certificate inside the encrypted content of a PKCS#7 EnvelopedData
is not read.
```
4. **Blobs** after Rules 1-3 (drafter's round trip of this kit's text): `git hash-object` RG `3a96ef94b9147ba0ea2ba9278a554247ef58281f`, TRG `82fb253a181730e910b56726f9d1aaec71d9315a`, CI `8ac516f1be2e31f4967d724dd7b4b2e06dc21a83`. Else print the diff, STOP q; never hand-edit.

## MUTANTS (red-first: each bound off by one each way, before Rule 3)
Each: ONE `RG` line by program; `<clone>/build` `__pycache__` moved to `<lane>/_quarantine/`; `python3 -I -B -m unittest discover -s '<clone>/build/tests'`; `cp <lane>/keep/release_guard.py` back, `git hash-object` RG = `561f3ba7cb2676229c6967fa9858ae28aa99de89`. `F` = `..._exactly_65536_or_262144_bytes_fires`, `N` = `..._65535_or_262145_bytes_is_not_read`.
- **mMinUp** `DER_LONG_FRAME_MIN = (1 << 16) + 1`: red `F` only.
- **mMinDown** `DER_LONG_FRAME_MIN = (1 << 16) - 1`: red `N` only.
- **mMaxDown** `DER_LONG_FRAME_MAX = (1 << 18) - 1`: red `F` only.
- **mMaxUp** `DER_LONG_FRAME_MAX = (1 << 18) + 1`: red `N` AND the existing `..._read_only_in_the_shape_of_a_der_certificate` (its `long.bin` is 262145): 2 failures.
Other red: STOP. Each: `Ran 166`.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3016a-x448`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy clone.py, hosted3.py, words.py); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3013a/x447-oxpd-release-guard-long-frame` (push only it); launch `Datasec/OXPd2-X448`; never `cd`; `python3 -I`. Tuesday squashes; no PR, no merge.
**OWNED** (`<lane>/gate/owned_x448.txt`, `diff --name-status --no-renames`): `HEAD~1 HEAD` exactly `M` of `RG`, `TRG`, `CI`; `<main> HEAD` exactly `M` of those and `RM`; `rev-list --count <main>..HEAD` = 2. **Else STOP.** A seat beside on an owned path: STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3013a` (`gh api -X GET`) not the one branch at bce7adc3; main not S2's; an `x448` name in `<briefs>` but this seat's; a pane S3 refuses; blobs at bce7adc3 not RG `561f3ba7cb`, TRG `da9e79533d`, CI `5f6da05700`, RM `353583a542`.

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3016A_X448_STATUS.md`: `PROGRESS B3016A-X448: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date`).
1. **Setup.** `<lane>/{logs,gate,keep,_quarantine}`; tools (cmp); owned list; `<lane>/gate/commit-message-x448.txt` = MESSAGE; `python3 -I <lane>/clone.py '<clone>' seat`; `switch` to the branch; **rebase** onto S2's main (conflict: STOP); the four blobs again. **PRIOR WORK** (`gh api -X GET`): an open PR or another unlanded branch on an owned path: STOP. WHY re-printed by `awk` (mismatch: STOP q). Unit tests: `Ran 164`, `OK`.
2. **Rules 1-2**: `Ran 166`, `OK` (green at once; the mutants show the red). Copy `RG` to `<lane>/keep/`.
3. **MUTANTS**, in that order.
4. **Rule 3**, Rule 4; `Ran 166`, `OK`.
5. **Chain:** `git add` the 3 by name; OWNED by program (plant a byte in `build/squash_scan.py`: fires; copy to `_quarantine`, restore); `python3 -I build/repo_rules.py .` prints `RULES: clean (1217 files)`.
6. **CHECKS:** `words.py` on MESSAGE and added lines: `WORDS: clean (2 files)`, exit 0; `--control` `CONTROL FIRED: 13 of 13`; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` 0 over both (control `_X448_` fires); non-ASCII added 0; added lines 26.
7. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -2`; OWNED again; push with `--force-with-lease=b3013a/x447-oxpd-release-guard-long-frame:bce7adc347724d01ca58c9220738450101d2add4`; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total 6261 --rules 1217 --skipped-linux 4 --skipped-windows 21 --unit 166 --floor 166 --hardened-scan --guard-linux 48 --guard-windows 49` (main 6ca09c66's push run 48557474671, drafter's hosted3 read). Main moved again: Q3. Hosted red: STOP, never re-run.
8. ~70% context no new step; ~75% `<briefs>/2026-12-11_B3016A_X448_HANDOVER.md`, last `HANDOVER B3016A-X448: next <step> | done <steps>`.
9. STATUS: PRIOR WORK, rebase, mutants, blobs, NOT RUN (dotnet, timing); FOR RECORDS: B3015B Minor and B3015A Minor 1 met at `<sha40>`; B3015B Info (per-file time not capped through ZIP members) is not this round (R454 takes it to BACKLOG). **LAST LINE:** `READY B3016A-X448: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## MESSAGE (frozen, 11 lines, LF, final LF; sha256 `15c3677b36ef5c39fcc9f689ec1cdf742017e3d75d73c64bf06d50e8c3632981`, else STOP)
```
Release guard: the frame cost is given as one Mac's measure; two cells pin the 30 83 length bounds

The guard's Limits now give what a file made of frames costs as measured
on one Mac (1.39 s per 256 KiB of 30 82 frames, 4.18 s per 256 KiB of the
longest 30 83 frames) and say that the time varies by machine. Two cells
pin the 30 83 length bounds exactly: frames of 65536 and 262144 bytes are
found, frames of 65535 and 262145 bytes are not. FLOOR 166.

The guard's code is unchanged: Limits words, two cells and the floor.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
```

## READ LIST, HOLDS
Whole: `<project>/CLAUDE.md`. By `awk` at bce7adc3: `RG` 56-70, 150-156, 186-205; `TRG` 66-94, 580-611; `CI` 250-258; `TPC` 1-13, 95-97. No dotnet, docker, Azure or human message; quarantine, never delete; no B-number or seat id in the repo; no history.md.

## AFTER READY
Gate: **G1 round 2 with ONE reader** (Tuesday's call: words plus test cells, no product logic changed).

## Questions with defaults
Q1 FLOOR 166 (forced by `TPC:95-97`): (a) in this round; (b) STOP. Q2 cost words: (a) B's values, one Mac, varying; (b) a range of the three measures (1.0-1.4 s; 2.6-4.2 s). Q3 main moves again before push: (a) rebase (conflict: STOP), Steps 1, 4, 5 again, that main's hosted numbers, same lease; (b) STOP.

## Stamp
- (S1) STAMP: Tuesday s539 at 00:51 (Opus 5.5). Checklist: kit and B3016 report read whole with the Read tool; who-decided: the fix round is Tuesday's ruling (s538 after G1 round 1 GO/GO; closed list in commission B3016), written as Tuesday's, no product-owner claim. Source lines printed by Tuesday at bce7adc3 (git show in the X447 lane clone, read verbs only): RG:63-65 = OLD1 (second line count 1); RG:154-155 DER_LONG_FRAME_MIN = 1 << 16, MAX = 1 << 18; RG:202 inclusive (MIN <= size <= MAX); TRG:482 class CertificateFormsBeyondThePemCertificate, TRG:607 its last line (GUARD: clean (3 files)), TRG:611 end of file; the existing shape cell uses 0xfff0 (65520), 0x11170 (70000; the kit's 70005 counts the frame differently, descriptive only), 0x40001 (262145); TPC:1-13 and 95-97: FLOOR must equal the planted controls and a new control raises FLOOR by one in the same commit; CI:253 FLOOR=164. Main 6ca09c66 is disjoint from the 4 owned paths (drafter's compare GET; Tuesday's commit files list of 6ca09c66 shows 9 paths under src/ and tests/). No every/all property; security surface unchanged (no guard code change). words.py on MESSAGE and added lines: the drafter's run, clean, control 13 of 13 (RELAYED); the seat re-runs at Step 6. State words (not landed, in build, in flight, owed): none in frozen texts.
- (S2) BASE (branch sha40; main sha40; hosted Total T; guard counts; rules count): branch b3013a/x447-oxpd-release-guard-long-frame = bce7adc347724d01ca58c9220738450101d2add4; main = 6ca09c66f07b1ead1bec3a23fc2910fdea10f589. Main push run 48557474671, read by Tuesday with hosted3.py (HOSTED PASS): T 6261 both legs; skipped 4 linux / 21 windows; guards 48 linux / 49 windows; rules 1217; unit ran 162 floor 162 on main (this lane: --unit 166 --floor 166). Step 7's numbers stand as written.
- (S3) PANES AND SLOT: allowed beside: Datasec/OXPd2-X445 (pane %2200, Lane P, src/Datasec.Suite.Panel/** and its tests; 0 shared paths with RG, TRG, CI, RM). Any other OXPd2 pane appearing: STOP q. No heavy slot needed (python only).
- (S4) Q-ANSWERS: Q1 a (FLOOR 166 in this round: forced by TPC:95-97, read by Tuesday; it is the only third edit). Q2 a (B's values, one Mac, varies by machine). Q3 a (rebase, conflict STOP, Steps 1, 4, 5 again, that main's hosted numbers, same lease). Report Q4 (RG:62-63 wording) is a records note for R454, not this round.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json opus entry) at opus level; Tuesday's standing newest-Opus rule (2026-11-21); 7d gauge 59%.
- (S6) TOOLS-SHA (`<src>` files): clone.py 6dc8394528ea9f94, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421 (Tuesday's shasum this session).
- (S7) HARD-STOP (start, push-by, READY-by, stop): start by 01:16; push by 02:06; READY by 02:51; hard stop 03:21 (HANDOVER per Step 8).

READ-WHOLE-BY-TUESDAY: DONE
