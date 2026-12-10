# VERDICT X458 reader B (adversarial), commission B3040, round 1

Started Fri 11 Dec 2026 10:40:39 AEDT (date). Opus. Read only, except this file.

## Subject as read
- Clone `.tools/b3035d-x458/clone` HEAD 991c881b4c69a47cd900e5cb83b19044498c8b4d. The brief's path (`.tools/b3035d-x458/`) is the lane, not a repo; the clone is `<lane>/clone`.
- GET compare bb19c12c...991c881b: status ahead, ahead 1, behind 0; files ci.yml 43e943747aed, release_guard.py efe0f8b0745f, test_release_guard.py 6290260e40b1 (the kit's shas). GET main = bb19c12c (unmoved); branch = 991c881b.
- The diff is exactly T1-T5, L1-L6, C and FLOOR 166 to 168 (printed in full). Author = committer = the configured address.
- Message and added lines: non-ASCII 0; seat ids, B-numbers, person or coordinator names 0 (grep `X4nn|B3nnn|Tuesday|Wednesday|Kamil|Kreiser|seat`). The same grep over both whole python files at head: 0.

## Q1 Can a crafted artefact still cost unbounded time or memory?
Code at 991c881b: check `release_guard.py:363`, count `:371`, reset `:392` (walk, once per file on disk, just before `judge(path, data, 0)` at `:393`). `zip_read` is never reset per member or per depth. `judge_zip` and `judge` are the only users.
- Off-by-one: the check is `zip_read + file_size > MAX_ZIP_BYTES`, so exactly 64 MiB in all is read, which agrees with "up to 64 MiB in all". RAN by me: an exactly-2^26 ZIP64 member reads clean; the cell's 2^26+1 member is G3. Mutant `>` to `>=`, re-run by me on a scratch copy: FAIL `..._of_their_file_fire` only, so the boundary is pinned (600+400 = 1000 at the patched budget passes, and the next byte fires).
- Reset per depth or per ZIP: my mutant `self.zip_read = 0` at the head of `judge_zip` FAILs `..._of_their_file_fire` (case c.zip). Pinned.
- Nesting: an inner ZIP's bytes are charged and then its members are charged again, so the budget is conservative. Depth is still capped at 3 (`:349`).
- Many members just under the budget: their sum is capped, so the 64 MiB bound holds. Zero-size members charge 0. Their number is bounded by the central directory, which is part of the file on disk, and that file is read whole (L5 says so). RAN: 2000 empty members are clean and fast. Info.
- Declared file_size understates the stream: CPython zipfile cuts the output at file_size (RAN, see Q2), so memory and charge stay at or below the declared size. Overstated file_size: the member fires G3 early, which fails closed.
- ZIP64: file_size comes from the zip64 extra, and the check is the same. RAN clean at exactly 2^26.
- A ZIP inside a non-ZIP container: tar, gzip, bzip2, xz, zlib, ISO, a bundle, or a ZIP at a nonzero offset is G3 at `:328-332` and is never opened. PKCS#7 is scanned as flat bytes.
- Many ZIP files on disk: each file gets 64 MiB (RAN: two 40 MiB-member files both read clean). Deflate's ~1000:1 ratio still holds per file, so N small ZIPs cost N x about 18 min. **Info I1**: this is by design (BACKLOG 498 asks for "a budget of bytes read ... per file across its ZIP members"; kit stamp D2), it is stated in L2-L5, and it fails closed through the CI time-out (498's own words). It may deserve a backlog line for a whole-artefact budget. M2-M3 ("a small crafted artefact could cost hours") holds per file, not per artefact.
- A read that raises (CRC, EOF, encrypted) is not charged (`:371` follows the try). Its cost is decompression of at most file_size, with the data then dropped and no frame search. Per byte on disk that is below the plain-file frame rate, though UNMEASURED by timing. **Info I2.**

## Q2 Does a skipped member ever let a forbidden item through as CLEAN?
- No. Every skip calls `self.find("G3", member_path)` (`:364`, `:369`, `:350`, `:356`). `main` returns 1 whenever `findings` is non-empty (`:448-451`), and nothing filters G3. Cell 2 pins exit 1 with exactly `GUARD: G3 big.zip!big.bin`.
- **Info I3 (PRE-EXISTING, not a skip, not introduced here)**: RAN at both bb19c12c and 991c881b. I built a deflated member of `A*10 + NUL*10 + oxpd2lib` and set its local and central file_size to 10 and its CRC to the CRC of the first 10 bytes. zipfile returned 10 bytes with no error, and the guard printed clean, while the unpatched ZIP gives `G1 x.zip!m.bin`. Bytes past the declared size are never judged. Whether any real extractor would emit them is UNMEASURED. The kit stamp's outside-frame (2) names the cut but not the CLEAN outcome. Suggested backlog line: after `archive.read`, require that the decompressor reached the end of its stream and consumed compress_size, else G3. Out of this lane's scope.

## Q3 Threads and re-entrancy
- `main` builds one Guard and walks the tree sequentially (`:441-442`), with no threads.
- The recursion through `judge_zip` and `judge` shares `zip_read` on purpose: that is the per-file sum.
- A direct caller of `Guard.judge` (the K23 patch in TRF, tests) gets no reset, so the count only carries over. That fails closed (more G3, never fewer). Info I4.

## Q4 Hosted
- GET check-runs on 991c881b: 4 runs, all completed and success: windows, rules, linux, secret-scan.
- Lane logs, read only: total 6285 on both legs; skipped 4 (linux) and 21 (windows); `GUARD: clean (48 files)` / `(49 files)`; `UNIT-TEST FLOOR: ran 168, floor 168`; `RULES: clean (1217 files)`. All equal STATUS and S2.
- Local: test_release_guard.py at bb19c12c reads Ran 47 OK. At 991c881b it reads Ran 49 OK (python 3.14.10, scratch copy of build/).
- The whole-suite discover on a build-only copy shows 44 environment reds at both commits (they need src/ and .github/). These are not product reds, and the seat's whole-repo run (Ran 168 OK) plus hosted stand.

## Severity
- Blocker 0, Major 0, Minor 0.
- Info: I1 (per-file budget, cross-file amplification, by design), I2 (failed reads uncharged), I3 (pre-existing understated-size truncation reads CLEAN; backlog candidate), I4 (direct judge carries the count, fails closed).

VERDICT B3040B: GO
