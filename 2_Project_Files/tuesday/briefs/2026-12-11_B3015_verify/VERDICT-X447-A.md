# VERDICT X447, reader A (B3015A, whole lane). G1 round 1.

Reader: claude-opus-5-5, Fri 11 Dec 2026, read from 00:31 to 00:34:26 AEDT (`date`). It was read-only on the clone (`git --no-optional-locks` show/diff/archive/rev-parse only). GitHub was read by `gh api -X GET` only. Runs were made in my scratchpad (`.../scratchpad/b3015a`) and never in the clone. No `4_Credentials`/`3_Access_Keys` file was opened.

Subject: branch `b3013a/x447-oxpd-release-guard-long-frame` at `bce7adc347724d01ca58c9220738450101d2add4`. It is one commit on `70711e0b6c28d9ff78efee2be572e76f9f27b2f1` (rev-list count 1).

## 1. Diff against the kit (Rules 1-5, CELLS)
- `diff --name-status --no-renames 70711e0b bce7adc3` shows exactly `M` for these four: `.github/workflows/ci.yml`, `README.md`, `build/release_guard.py` and `build/tests/test_release_guard.py`. The change is +50 -7. I printed it whole.
- The blobs at head equal the kit's: RG 561f3ba7cb, TRG da9e79533d, CI 5f6da05700, RM 353583a542. Read hunk by hunk:
  - RG:153-155 = Rule 1.
  - RG:188-189 docstring and RG:197-204 = Rule 2.
  - RG:61-66 = Rule 3.
  - RM:20 and RM:67-69 = Rule 4.
  - CI:253 `FLOOR=164` = Rule 5.
  - TRG:583-607 = the two CELLS, placed after TRG:581 with a blank line before each.
- **No change the kit did not name.** Non-ASCII added bytes: 0.

## 2. New or changed sentences, true against RG at bce7adc3
- RG:61-63, "found by its 30 82 frame, or by a 30 83 frame whose length is 65536 to 262144 bytes with the byte 30 next". TRUE: RG:153-155 and RG:197-204 (`DER_LONG_FRAME_MIN <= size <= DER_LONG_FRAME_MAX and data[start + 5] == 0x30 and end <= len(data)`).
- RG:63, "(one shorter than 256 bytes is not, nor one longer than 262144 bytes)". TRUE in substance. 262144 is the frame's length; the whole certificate can be up to 262149 bytes with its 5-byte head (Info 1).
- RG:63-64, the cost sentence. TRUE as one Mac's measure (Apple M5 Max, `/usr/bin/time`, one fingerprint listed, head guard):
  - 1 MiB of `30 83 04 00 00 30` frames: 10.27 s, which is about 2.6 s per 256 KiB.
  - 256 KiB of `30 82 ff ff`: 1.00 s.
  - The same 1 MiB of frames as a 1.33 MiB base64 file: 10.27 s.
  - Cost is linear in file size because each head hashes at most 262149 bytes (RG:199-204). With an empty list there is none (RG:278, 282, 316).
- RG:64-65, EnvelopedData. TRUE: no reader in RG decrypts. The PEM/DER paths hash the plaintext only (RG:269-295, 316-320).
- RG:188-189 docstring. TRUE against RG:190-204.
- RM:20, "rules G1 to G4". TRUE (RG:8-55).
- RM:67, the G2 forms:
  - DER 30 82 / 30 83: RG:190-204.
  - The six PEM labels: RG:121, identical to RG:15-16.
  - UTF-16: RG:311-315 (unchanged wording, Info 5).
  - Base64 "while the list holds a fingerprint" with x5c, bare, wrapped or indented: RG:20-26, 123-127, 281-295.
  - The CA file name in the path: RG:307.
  - TRUE.
- RM:68, the G3 formats against the code:
  - gzip `1f8b`, xz, zstd, 7z, rar, cab, lz4 frame and legacy, Unix compress `1f9d`, ar, cpio (3 ASCII and 2 binary), lzip, xar, squashfs (4), WIM (2), OLE: UNOPENED_MAGIC RG:128-132.
  - bzip2: RG:133.
  - tar by `ustar` at 257 or by checksum: RG:323 and RG:207.
  - lzma-alone: RG:220 and RG:139-141.
  - zlib outside plain text: RG:230 and RG:142-143.
  - ISO 9660: RG:236 and RG:144-145.
  - .NET bundle: RG:241 and RG:146-148.
  - Brotli unseen and not a closed list: RG:71-72 and RG:80-83.
  - Key store or certificate container in release mode: RG:327-329.
  - TRUE. The old README claim that lzma-alone and old tar are unseen is gone.
- RM:69, G4. TRUE:
  - RG:332-337: base name starts with the adapter name; the name in ASCII or UTF-16LE; `/oxpd2(?![a-z0-9])` on the lowered text (RG:161-162).
  - "both build legs run it on that folder": ci.yml:86-87 (linux, `out/linux-oxpd1 --edition oxpd1`) and ci.yml:119-120 (windows).

## 3. Cells
- Both cells call the product: `GuardCase.guard` calls `release_guard.main([...])` (TRG:89-93). It is the real entry, with a real folder and a real deny-list file.
- **Red without the rule.** MEASURED on a scratch copy at head. I ran with `python3 -I -B` and moved away `__pycache__` before each run; see Info 3.
  - BASE RG with head tests (full `git archive` tree): Ran 164, only `test_g2_listed_certificate_framed_30_83_fires` FAILS.
  - Head: Ran 164 OK.
- Mutants (each undone, `cmp` OK):

| Mutant | What it changes | Result |
|---|---|---|
| mNo3083 | first find reads -1 | fires red only |
| mNoShape | condition reads `end <= len(data)` | shape red only |
| mNoMax | max bound removed | shape red only |
| mNoMin | min bound removed | shape red only (by short.bin) |
| mNoNext | the `== 0x30` check removed | shape red only |
| mEndOff | `end = start + 4 + size` | fires red only |
| mMaxLt | `<` in place of `<=` at the max | SURVIVES (Minor 1) |
| mMinLt | `<` in place of `<=` at the min | SURVIVES (Minor 1) |

- Every clause of the new condition is pinned by its own cell. Only the exact boundaries are not.

## 4. BACKLOG 130 (quoted), met or open at bce7adc3
- MET: "a DER certificate over 65 539 bytes (a `30 83` frame) is not found either (rare)". It is now found up to a 262144-byte frame, in a file and in x5c base64 (fires cell). Over that it is named as a limit.
- MET: "a certificate inside EnvelopedData's encrypted content is unreadable by any guard". This is now a Limits sentence (RG:64-65).
- MET: "crafted repeated `30 82 ff ff` frames about 1 s per 256 KB, as the landed raw search". This is now in Limits with the 30 83 cost (RG:63-64).
- MET: "the root README's G2 form list is incomplete, not false". RM:67 now names all six labels, the 30 83 frame and the base64 forms. RM:20, RM:68 and RM:69 were also made true.
- OPEN, decisions:
  - "NOT DECIDED 1 (must a packaging job call the guard in release mode)".
  - "NOT DECIDED 2 (do `.pdb` files and the Windows `web.config` belong in a package)".
- OPEN, owed: "the deny-list holds no fingerprint (owed item 2), so the base64 rule is dormant on every hosted leg today". The new 30 83 search is dormant for the same reason (RG:316).
- OPEN, records only (no code owed):
  - "Local CodeQL cannot run on this Mac".
  - The relayed Info facts: "PKCS#7 and CMS shapes outside the tested PEM one ... are seen" (no cell pins DER, BER or OriginatorInfo); "32 MB of base64 text costs 0.43 to 0.59 s"; "a no-break space as indentation, CR CR LF and a backslash-newline continuation read clean"; "no false fire on the .NET shared framework folders or the publish folders".
- 130 stays open as a records item. Its code and text part is met.

## Findings
- **Minor 1.** The bounds 65536 and 262144 are inclusive in code, but no cell sits exactly on either. The cells use 65520, 70005 and 262145, so `<` mutants survive. A real certificate of exactly those lengths is improbable, and the text matches the code. A later cell could pin it.
- **Info 1.** In "nor one longer than 262144 bytes" (RG:63), "one" is a certificate, but the number is its frame length. The whole certificate can be 262149 bytes. RM:67 says "a 30 83 frame of 65536 to 262144 bytes", which is exact.
- **Info 2.** Main moved after the commit: `6ca09c66f07b1ead1bec3a23fc2910fdea10f589` (#293, GET 00:33:25). That is 9 files under `src/` and `tests/`, 0 shared with the 4 owned paths, and no `build/tests` change, so FLOOR 164 stays right. Check runs on bce7adc3: linux, windows, rules and secret-scan are all completed success. The squash onto 6ca09c66 has no hosted run of its own. The paths are disjoint.
- **Info 3.** A mutant harness that rewrites RG inside one second can import a stale `__pycache__` .pyc. My first pass misattributed mNoMin to the fires cell this way. Rerun with `-B` and no cache, it was correct. The seat's three reported mutants match my clean runs, so this has no effect on the verdict. Future mutant kits should run `-B`.
- **Info 4.** The cost has no time cap. It is linear (about 2.6 s per 256 KiB of worst-case frames here), so a 100 MiB crafted artefact would take minutes. The Limits say this per 256 KiB. The input is the build's own output, and only while the list holds a fingerprint.
- **Info 5.** In RM:67, "(also in UTF-16 text that starts at an even byte of the file)" leaves out "in a file that holds a NUL byte" (RG:18, 311). This is wording from before this change and is not false in short.

## PR BODY
```
Release guard: a DER certificate framed 30 83 is found; the root README names G1 to G4 as they read

What changed
- build/release_guard.py: embedded_der_fingerprints also reads a 30 83 frame whose 3-byte length is
  65536 to 262144 and whose next byte is 30 (the certificate's first part), so a listed DER
  certificate longer than 65539 bytes is found in a file and in base64 text (an x5c value). The
  262144 cap keeps the cost of a crafted file bounded. The Limits text now names the 30 83 bounds,
  what a file made of frames costs, and that a certificate inside the encrypted content of a PKCS#7
  EnvelopedData is not read.
- README.md (root): build/ names rules G1 to G4; G2 lists the DER frames, the six PEM labels and
  the base64 forms; G3 lists the formats the guard reads by their magic (lzma-alone and a tar
  without ustar are no longer called unseen); G4 is added.
- .github/workflows/ci.yml: FLOOR 162 -> 164.

Cells (build/tests/test_release_guard.py)
- test_g2_listed_certificate_framed_30_83_fires: a listed 70010-byte 30 83 certificate in a binary
  file and in a JSON x5c value fires G2 for both; with another fingerprint listed both are clean.
  Red before the change (clean (2 files)).
- test_g2_30_83_frame_is_read_only_in_the_shape_of_a_der_certificate: a frame of length 65520,
  one with a byte other than 30 next, and one of length 262145 are not read (clean (3 files)).
- Mutants on the guard, each red in its own cell: the 30 83 search removed, the length bounds
  removed, the upper bound removed, the lower bound removed, the next-byte check removed, the frame
  end off by one. Not pinned: the bounds' exact values 65536 and 262144 (inclusive in code).

Measured costs (one Mac, Apple silicon, one fingerprint listed; a runner may differ)
- 1 MiB of 30 83 frames of the longest length: about 10.3 s (about 2.6 s per 256 KiB); the same
  bytes as base64 text: about 10.3 s. 256 KiB of 30 82 ff ff frames: about 1.0 s. 32 MiB of random
  bytes: about 0.5 s. With an empty deny-list no frame is hashed.

Not measured
- No local dotnet build or test (no project or source file changed); the dotnet legs ran hosted.
- The hosted run is on the commit's own parent; main has since moved by one change on other paths.

Checks: unit tests ran 164 (floor 164); linux, windows, rules and secret-scan green on the head.

Records: the backlog's release-guard item is met for its 30 83 frame, EnvelopedData, frame-cost
and README points; its decisions (release mode in a packaging job, .pdb and web.config in a
package) and the empty deny-list stay open.
```

VERDICT B3015A: GO
