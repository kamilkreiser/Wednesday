# VERDICT X493 (reader A, B3126A), G1 gate, 2026-12-12

Subject: `b3119a/x493-oxpd-rg-release-guard` head `ec87c70277565efc9293b59cb9a5a05689714a9b`, on main `1e4dee30765a86f58453e4320579ab516d2aec9c`.
`RG` = `build/release_guard.py`, `TRG` = `build/tests/test_release_guard.py`, `CI` = `.github/workflows/ci.yml`, all at the head.
`<sp>` = `/private/tmp/claude-501/s/017505038896/scratchpad/b3126a` (this reader's scratchpad; nothing written under `!CODING/`).

## Inputs read
- Commission `2026-12-12_B3126_X493-G1-GATE_COMMISSION.md` (whole).
- Kit `2026-12-12_B3119A_SEAT-X493_oxpd-rg-release-guard.md` (whole, 63 lines, SPEC 1-4, LIMITS L1-L4, Stamp S1-S8).
- STATUS `!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-12_B3119A_X493_STATUS.md` (whole; last line `READY B3119A-X493: ec87c702...`).
- GitHub (gh GET with the project's GH_CONFIG_DIR): compare base...head = ahead 1, behind 0, 3 files (CI +1 -1, RG +31 -2, TRG +86 -0), as the commission says; the full diff; the commit (one parent `1e4dee30`, message read whole); `branches/main` = `1e4dee30` still (no move since the push); head check-runs: linux, windows, rules, secret-scan all `completed success`; tarballs of head and base into `<sp>/tar` and `<sp>/tarb` (RG, TRG, CI from the tarball `cmp`-equal to the contents API raw at the head).

## Findings

### Blocker
None.

### Major
None.

### Minor
- **M1: a central-directory / local-header METHOD differential hides a deflated payload: the guard reads clean, and macOS `ditto` and Info-ZIP `unzip` both write the library name to disk.** RG:263-280, RG:392-401. RUN (`<sp>/probe/probe.py` case A03, `<sp>/probe/extract.py`). The ZIP: one member, central directory method 0 (stored) with compress_size = file_size = len(payload) and CRC of the raw bytes; local header method 8 (deflated); data = raw deflate of `NUL*10 + library name`. The head guard: `GUARD: clean (1 files)` rc 0 (the base guard: the same). `ditto -x -k`: rc 0, 1 file, the library name present; `unzip`: rc 2 (warning), 1 file, the library name present; `bsdtar`: refuses (size mismatch). zipfile and `member_stream_ends` both take the method and sizes from the central directory and never compare them with the local header's, so the guard judges the compressed bytes as plain bytes. **Pre-existing at base and outside SPEC 1 (CLOSED), so not a fault of this commit, which makes nothing worse;** but it answers the commission's main question yes: a ZIP the guard should flag still reads clean. It is not covered by any stated limit (L1 is about bytes outside declared data; here the bytes are inside it). Ask: a new BACKLOG item (local-header method, flags, CRC and sizes must equal the central directory's, else G3), and the PR body carries it as L5 (below).

### Info
- **I1 diff = SPEC 1-4, line for line.** READ (diff). RG: `import zlib` RG:121 in the import block; `ZIP_LOCAL_HEADER = 30` RG:128 beside `ZIP_MAGIC`; `member_stream_ends` RG:263-280 with a one-sentence docstring: magic check at `header_offset`, name/extra little-endian from bytes 26-27 and 28-29, `start = at + 30 + name + extra`, `raw` slice, `len(raw) == compress_size`, stored `compress_size == file_size`, deflated `decompressobj(-15)`, `decompress(raw, file_size + 1)`, `len(out) == file_size and d.eof and not d.unused_data`, other methods `False`. Call RG:397-399 after the `archive.read` try block (RG:392-396) and before `self.zip_read += len(member_data)` (RG:400), `G3` + `continue`. No other code line. Docstring RG:29-31 and RG:71-73 as SPEC 2. CI:253 `FLOOR=170`, the only CI line. TRG: `import struct` :14, `import zlib` :20, `one_member_zip` :68 beside `zip_bytes` with the three struct formats and field values SPEC 4 gives, `class MemberStreams(GuardCase)` :671 after `ZipReadBudget`, before `if __name__` :745. Nothing beyond SPEC.
- **I2 security, attacker shapes at the head (each one ZIP in its own folder, `<sp>/probe/probe.py`, head and base guard, Python 3.14.10). RUN unless marked.**
  - zip64 member (zip64 extras in both headers, sizes 0xFFFFFFFF), r2 shape (stream ends, hidden stream after it inside compress_size): head G3, base clean. Name/extra lengths come from the local header, so the zip64 extra is skipped correctly.
  - data descriptor (flag bit 3, local sizes 0, descriptor after the data), r2 shape: head G3, base clean.
  - two streams inside compress_size (final block, then a second deflate stream): head G3, base clean. Zero padding after the stream: head G3, base clean.
  - stored member with file_size 0 and a payload as its compress_size: head G3, base clean.
  - nested: an r1-shaped inner ZIP inside a deflated outer member: head `G3 x.zip!inner.zip!m.bin`, base clean (offsets are relative to the inner bytes, which is what `data` is at that depth).
  - local header name/extra lengths differing from the central directory's: extra may differ (both zipfile and the new function skip the LOCAL extra length, so they agree; legit case L09 clean); a differing name is refused by zipfile (G3). Local header SIZES larger than the central directory's (stored, hidden tail after): head clean; `ditto` and `unzip` follow the central directory and do not surface the tail (RUN, extract.py A04); the tail is outside declared data = L1.
  - central entry whose header_offset points at another member's header (name differs): zipfile refuses, G3 at head and base.
  - two central entries on one local header: clean (both read the same, fully judged data); duplicate names with the second member carrying the name: G1 (each ZipInfo is read).
  - encrypted (flag bit 0): G3 (archive.read raises before the new check).
  - payload in the ZIP comment: clean at head and base = L1 (stated).
  - local/central METHOD differential: clean at head and base = M1.
  - a directory entry (`x/`) carrying a deflated payload: clean at head and base (RG:386 `is_dir()` skips it before any read); `unzip`, `ditto`, `bsdtar` write no file for it (RUN), so no extractor tried surfaces it. Pre-existing; noted as L6.
  - bounds (READ): every out-of-range offset or short slice returns false (fails closed); inflate output is bounded by file_size + 1; a G3'd member adds nothing to `zip_read` but is already a finding (exit 1).
- **I3 legitimate ZIPs at the head (RUN, same probe): all clean.** zipfile stored and deflated, seekable and non-seekable (data descriptor), with empty members, a ~2.7 MB multi-block deflated member, `force_zip64` stored and deflated with and without a descriptor, compresslevel 0, a nested ZIP, a deflate stream ending in a full flush plus an empty final block, a local extra longer than the central extra. One NEW refusal: a deflated member with compress_size 0 and file_size 0 (no deflate stream at all) is now G3 (base: clean). zipfile, .NET and Info-ZIP do not write that shape as far as this reader knows (zipfile writes `03 00` for an empty deflated member, which reads clean; the .NET claim is READ from memory, UNVERIFIED); the hosted legs printed `GUARD: clean` on both editions' publish folders (relayed), so no real folder holds one today.
- **I4 cells.** RG01 asserts exit 1 and the sorted `GUARD: ` lines equal exactly the 7 `GUARD: G3 <file>!<member>` lines (TRG:701-705); RG02 asserts exit 0 and `GUARD: clean (4 files)` (TRG:741-742), and asserts the dd member's flag bit 3 is set. Each RG01 file isolates one condition: RUN by six mutants of my own (`<sp>/probe/mutants.py`, on a copy of the head's build folder, test_release_guard.py alone, 51 tests): mNoStreamCheck all 7 (exit 0), mStoredLax r1, mNoUnused r2, mNoEof r3, mNoLength r4, mOtherMethodsRead bz + lz; each RG01 the only red; restored byte-equal, OK. `rb` freed by no single mutant (it fails length and eof both), as the kit says. The `hidden`/part 2 library-name absence is asserted (TRG:681, :691).
- **I5 count.** `def test_` lines over `build/tests/*.py`: head 170, base 168 (RUN, tarballs). `python3 -I -m unittest discover -s build/tests`: head `Ran 170 ... OK`, base `Ran 168 ... OK` (RUN, full tarball trees). CI:253 `FLOOR=170`, the diff's only CI line.
- **I6 docstring/Limits (SPEC 2) true at the head.** RG:29-31 (G3 names the two new member cases: RUN true by I2/I4); RG:71-73 (bytes outside declared data are judged only as file bytes: RUN true, comment case). "Declared sizes" means the central directory's sizes; that is what the check uses. Cosmetic: RG:31 is a short line (`a PEM block that does not decode, a file that is a ZIP but does`) left by the re-wrap. READ.
- **I7 relayed, not re-run:** `repo_rules` `RULES: clean (1315 files)` (my run on a tarball refused: no git work tree; the head's hosted `rules` check-run is `success`, READ by gh); hosted PASS numbers (linux 6614/skipped 4/`GUARD: clean (50 files)`, windows 6614/skipped 21/`GUARD: clean (51 files)`, rules Ran 170 floor 170): STATUS relay, with the four check-runs read as success by gh; words/X4xx/B3xxx checks on the message (READ the message myself: no seat id, no person name in the body).

## PR BODY

**Release guard: a ZIP member whose stream does not end at its declared sizes is a finding**

### What changed
- `build/release_guard.py`: `member_stream_ends(data, member)` checks each ZIP member after `archive.read`: the local header is at its offset, its data holds `compress_size` bytes after the local name and extra fields, and by method: stored, compressed size equals size; deflated, a raw inflate bounded to size + 1 yields exactly the size, reaches the end of its stream and leaves no unused data; any other method fails. A member that fails is G3 and is not judged further. The G3 paragraph and the Limits paragraph say so. Closes BACKLOG item 501.
- `.github/workflows/ci.yml`: `FLOOR=168` becomes `FLOOR=170` (two new cells); no other line.
- `build/tests/test_release_guard.py`: helper `one_member_zip` (a one-member ZIP written by struct) and class `MemberStreams` with two cells.

### Cells
- `test_g3_a_zip_member_whose_stream_does_not_end_at_its_declared_sizes_fires`: 7 files, exactly 7 `GUARD: G3` lines: a deflated stream running past its declared size, a stored member whose compressed size exceeds its size, a second stream after a finished one, a stream that does not end at its compressed size, a declared size one more than the stream yields, a bzip2 member, an LZMA member.
- `test_zip_members_whose_streams_end_at_their_declared_sizes_read_clean`: stored, deflated and empty members, a data-descriptor member, a nested ZIP and a true-sized one-member ZIP: `GUARD: clean (4 files)`.

### Measured (relayed vs re-run)
- Re-run by the gate reader: head `Ran 170 OK`, base `Ran 168 OK`; `def test_` count 170 at head, 168 at base; red-first (base guard, head cells): RG01 the only red; six single-condition mutants each free exactly their predicted files (r1 / r2 / r3 / r4 / bz+lz / all 7); 26 crafted ZIPs (zip64, data descriptor, nested, two streams, padding, encrypted, duplicates, offset tricks; and legitimate zipfile output stored/deflated/zip64/descriptor) behave as stated below.
- Relayed from the seat's STATUS: hosted PASS at the head (linux total 6614, skipped 4, `GUARD: clean (50 files)`; windows total 6614, skipped 21, `GUARD: clean (51 files)`; rules Ran 170, floor 170, `RULES: clean (1315 files)`); the four check-runs read as success by the gate reader.

### Limits
- L1 Bytes outside every member's declared data (between members, after the last one, in the comment) are not read as a member.
- L2 bzip2, LZMA and every other method are G3, not read.
- L3 One more decompression of each deflated member, bounded by its declared size + 1 (`MAX_ZIP_BYTES` still bounds the sum).
- L4 Whether a publish folder holds a member the check refuses was measured only by the hosted legs (`GUARD: clean` both).
- L5 (gate reader) The method, flags, CRC and sizes come from the central directory and are not compared with the local header's. A member stored in the central directory but deflated in its local header is judged as plain bytes, while macOS `ditto` and Info-ZIP `unzip` inflate it: a deflated payload so placed reads clean. This was the case before this change; a separate item is proposed.
- L6 (gate reader) A directory entry's data is never read (it is skipped before reading). The extractors tried write no file for it.

### What is NOT run
- A local publish folder through the guard (no dotnet build here); the edition's host.
- `repo_rules` on the gate reader's side (it needs a git work tree; hosted rules job success relayed).
- Java's `jar`/ZipInputStream on the differential ZIPs (no Java runtime on this machine).

VERDICT B3126A: GO
