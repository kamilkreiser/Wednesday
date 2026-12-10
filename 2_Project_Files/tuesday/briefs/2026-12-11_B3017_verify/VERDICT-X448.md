# VERDICT X448 (B3017, single reader). G1 round 2: OXPd_2 X447 plus its fix round.

Reader: claude-opus-5-5. Read on Fri 11 Dec 2026 from 01:14:22 to after 01:14:47 AEDT (`date`). The clone `.tools/b3016a-x448/clone` was read with `git --no-optional-locks` rev-parse, rev-list, diff, ls-tree, show, grep and archive only. Nothing was fetched or checked out, and nothing was committed there. I made no GitHub call because the clone held every commit. I opened no `4_Credentials` or `3_Access_Keys` file. One unit run was made on a `git archive` copy of feb92137 in my scratchpad.

Subject:
- Branch at `feb92137a630873a72a12a654e9c2be3ceea3919`. Its parent is `9901aa102350ee302d702d9273a813ecc2cb9741`, which is X447 rebased.
- feb92137^^ = `6ca09c66f07b1ead1bec3a23fc2910fdea10f589` (main).
- `rev-list --count 6ca09c66..feb92137` = 2, and `feb92137..6ca09c66` = 0.

## 1. Fix commit = kit Rules 1-3
- `diff --numstat feb92137^ feb92137`:
  - ci.yml 1/1
  - release_guard.py 4/3
  - test_release_guard.py 21/0
  - That is 3 files, 26 added and 4 removed.
- I printed the diff whole. The hunks are:
  - ci.yml:253 `FLOOR=164` -> `FLOOR=166` (Rule 2).
  - RG:63-66: the OLD1 three lines are replaced by the NEW1 four lines, word for word as in the kit (Rule 3). This is Limits docstring text only.
  - TRG:609-628: the two CELLS, inserted after TRG:607, the end of `CertificateFormsBeyondThePemCertificate`, with a blank line first, byte for byte as the kit's block (Rule 1).
- Blobs at feb92137 equal the kit's Rule 4: RG 3a96ef94b9, TRG 82fb253a18, CI 8ac516f1be. RM is unchanged at 353583a542.
- No guard code changed. RG:150-160 and RG:186-210 at feb92137 read `DER_LONG_FRAME_MIN = 1 << 16`, `DER_LONG_FRAME_MAX = 1 << 18`, and the inclusive `DER_LONG_FRAME_MIN <= size <= DER_LONG_FRAME_MAX and data[start + 5] == 0x30 and end <= len(data)`. These are unchanged from 561f3ba7cb, and the only RG hunk is @@ -60,9 +60,10.
- MET.

## 2. Rebase kept X447's content
- `git diff --no-renames 70711e0b bce7adc3` and `git diff --no-renames 6ca09c66 feb92137^` both give 129 lines.
- `diff` of the two patch files prints nothing. They are identical, including the hunk headers and the index lines.
- Blobs: bce7adc3 and feb92137^ have the same four blobs (CI 5f6da05700, RM 353583a542, RG 561f3ba7cb, TRG da9e79533d).
- 70711e0b and 6ca09c66 have the same blobs for all four owned files and for TPC (7630e2f4ee).
- Main's move touches 9 paths under `src/` and `tests/` and none of the owned paths.
- No finding.

## 3. Cost words and bound cells
**B's Minor (cost figures): MET.**
- NEW1 says "costs time, which varies by machine: measured on one Mac, 1.39 s per 256 KiB of 30 82 frames and 4.18 s per 256 KiB of the longest 30 83 frames".
- Verdict B section 2 says "Dense 30 82 FF FF, 256 KiB of heads: 1.39 s" and "Dense 30 83 04 00 00 (max ...), 256 KiB of heads: 4.18 s". The words are true to B's measures.
- The text is honest about the machine: it says one Mac and that the cost varies.
- See Info 1 for A's lower measures.

**A's Minor 1 (exact bounds): MET.**

The cells as read at TRG:609-628:
- Each row is `30 83` + size (3 bytes, big-endian) + `30` + `5a` x (size-1). The frame content is therefore exactly `size` bytes, and the row is the whole frame (5 + size bytes).
- Each row is put between 100 bytes of `07` and 100 bytes of `09`.
- The deny-list holds the SHA-256 of each row.
- Fires cell: sizes 65536 (`01 00 00`) and 262144 (`04 00 00`). It asserts rc 1 and `GUARD: G2 min.bin` and `GUARD: G2 max.bin` separately, so each bound is pinned on its own.
- Not-read cell: sizes 65535 (`00 ff ff`) and 262145 (`04 00 01`). It asserts rc 0 and `GUARD: clean (2 files)`.

Attack: can a cell pass for a reason other than the bound?
- **Deny-list.** Both cells list the rows' own fingerprints. So in the not-read cell the clean result cannot come from an absent fingerprint, and in the fires cell the fingerprint is the frame's.
- **The 30 next byte.** It is present in all four rows. So in the not-read cell the clean result cannot come from the next-byte check.
- **`end <= len(data)`.** The 100-byte `09` tail keeps the end inside the file, so the clean result cannot come from a truncated frame.
- **Pads.** `07` and `09` hold no `30`. The size bytes and the `5a` body hold no `30 82` or `30 83`. So each file has exactly one head, at offset 100.
- **Another path to the fingerprint.**
  - The long run of `5a` ('Z') could be read as bare base64. It decodes to repeating `65 96 59`, which has no `30 83`, so it cannot reproduce a listed row hash.
  - PEM and UTF-16 paths also only hash DER frames (RG:310-322).
  - No other route fires.
- Conclusion: in each cell the only clause that differs from a fired frame is the size bound.

Mutants, checked against the cells' text and the seat's logs (`logs/mutant_*.txt`, read, not re-run):
- **mMinUp** (MIN+1): min.bin is no longer found, so F goes red. The log shows only F failed, Ran 166, failures=1.
- **mMinDown** (MIN-1): under.bin is found, so N goes red. The log shows only N.
- **mMaxDown** (MAX-1): max.bin is no longer found, so F goes red. The log shows only F.
- **mMaxUp** (MAX+1): over.bin and the older shape cell's 262145 frame are found. The log shows N and `..._read_only_in_the_shape_of_a_der_certificate`, failures=2.
- All four claims agree with the cells.
- See Info 2: the logs do not echo the mutated line.

## 4. FLOOR 166
- TPC:1-13 says "A new planted control raises FLOOR in the workflow by one in the same commit".
- TPC:95-97, `test_unit_test_floor_equals_the_number_of_planted_controls`, asserts `floors(workflow) == [planted_controls(TESTS)]`. Two new cells give 164 + 2 = 166, so the floor is required and correct.
- The fingerprint tests need no change:
  - `REVIEWED_RULES_JOB` (TPC:27) and `REVIEWED_WORKFLOW` (TPC:29) are hashed after `FLOOR_NUMBER.sub("FLOOR=N", ...)` (TPC:33, 55, 59).
  - The fix's only ci.yml hunk is the FLOOR number, so both fingerprints are invariant.
  - TPC's blob is unchanged (7630e2f4ee), which is correct.
- My run proves it. `python3 -I -B -m unittest discover -s <scratch>/tree/build/tests` on a `git archive feb92137` copy printed `Ran 166 tests in 13.469s`, `OK`. That run includes the floor test and both fingerprint tests.

## 5. Hosted (read, not re-run)
`logs/hosted3.txt` reports run 48562334319, attempt 1, with four check runs (linux, rules, secret-scan, windows), all completed success:
- rules: `Ran 166`, `UNIT-TEST FLOOR: ran 166, floor 166`, `RULES: clean (1217 files)`.
- windows: total 6261, skipped 21, `GUARD: clean (49 files)`, 0 warnings and 0 errors.
- secret-scan: every proof line at its count; `NEUTRAL-SCAN` objects of this commit not among them 0.
- Last lines: `HOSTED feb92137a630873a72a12a654e9c2be3ceea3919: PASS`, `rc 0`.
- The STATUS records linux total 6261, skipped 4, `GUARD: clean (48 files)`.

This matches the STATUS and Tuesday's GET. The squash's tree equals feb92137's tree, which already sits on 6ca09c66, so the hosted run covers the squash content.

## Findings
- Blocker 0, Major 0, Minor 0.
- **Info 1.** Round 1 reader A measured lower on another Mac: 1.00 s and about 2.6 s per 256 KiB. The Limits give B's higher figures under "measured on one Mac ... varies by machine". That is true and conservative, and not a defect.
- **Info 2.** The seat's mutant logs hold only the unittest output, not the mutated line. The attribution rests on the log file names and the STATUS Step 3 line. It agrees with what each cell can and cannot see, so it is not re-run.
- **Info 3 (carried, not this round).**
  - Reader B's round 1 Info still stands: per-file time is not capped through ZIP members. STATUS gives it to R454 and BACKLOG.
  - The "(one shorter than 256 bytes is not ...)" wording at RG:63-64 is from X447 and is a records note per the kit's S4.

## PR BODY
```
Release guard: a DER certificate framed 30 83 is found; the root README names G1 to G4 as they read

What changed
- build/release_guard.py: embedded_der_fingerprints also reads a 30 83 frame whose 3-byte length is
  65536 to 262144 and whose next byte is 30 (the certificate's first part), so a listed DER
  certificate longer than 65539 bytes is found in a file and in base64 text (an x5c value). The
  262144 cap keeps the cost of a crafted file bounded. The Limits text now names the 30 83 bounds,
  what a file made of frames costs (measured on one Mac, varying by machine), and that a
  certificate inside the encrypted content of a PKCS#7 EnvelopedData is not read.
- README.md (root): build/ names rules G1 to G4; G2 lists the DER frames, the six PEM labels and
  the base64 forms; G3 lists the formats the guard reads by their magic (lzma-alone and a tar
  without ustar are no longer called unseen); G4 is added.
- .github/workflows/ci.yml: FLOOR 162 -> 166 (four new cells).

Cells (build/tests/test_release_guard.py)
- test_g2_listed_certificate_framed_30_83_fires: a listed 70010-byte 30 83 certificate in a binary
  file and in a JSON x5c value fires G2 for both; with another fingerprint listed both are clean.
  Red before the change (clean (2 files)).
- test_g2_30_83_frame_is_read_only_in_the_shape_of_a_der_certificate: a frame of length 65520,
  one with a byte other than 30 next, and one of length 262145 are not read (clean (3 files)).
- test_g2_30_83_frame_of_exactly_65536_or_262144_bytes_fires: listed frames of exactly the two
  bounds fire G2, each file named.
- test_g2_30_83_frame_of_65535_or_262145_bytes_is_not_read: listed frames one byte outside each
  bound, with 30 next and the whole frame in the file, are not read (clean (2 files)).
- Mutants on the guard, each red in its own cell: the 30 83 search removed, the length bounds
  removed, the upper bound removed, the lower bound removed, the next-byte check removed, the frame
  end off by one, and each bound moved by one in either direction (the lower bound up or the upper
  bound down: the exact-bound cell; the lower bound down: the one-outside cell; the upper bound
  up: the one-outside cell and the shape cell).

Measured costs (one Mac, Apple silicon, one fingerprint listed; a runner may differ)
- 256 KiB of 30 82 ff ff frames: 1.39 s. 256 KiB of the longest 30 83 frames: 4.18 s; the same
  bytes as base64 text: 4.28 s. Another Mac measured about 1.0 s and 2.6 s for the same shapes.
  32 MiB of random bytes: about 0.5 s. With an empty deny-list no frame is hashed.

Not measured
- No local dotnet build or test (no project or source file changed); the dotnet legs ran hosted.

Checks: rebased onto the current main (its last change touched other paths only; this change's
content is unchanged by the rebase). Unit tests ran 166 (floor 166); linux, windows, rules and
secret-scan green on the head.

Records: the backlog's release-guard item is met for its 30 83 frame, EnvelopedData, frame-cost
and README points; its decisions (release mode in a packaging job, .pdb and web.config in a
package) and the empty deny-list stay open. The time per file is linear and not capped across
the members of a ZIP; that goes to the backlog.
```

VERDICT B3017: GO
