From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is its last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X447 (kit B3013A, Lane F): BACKLOG 130.** One commit, gate **G1**. Python only, no heavy slot.

## WHY (MEASURED by drafter B3013, 2026-12-11 00:00-00:10, scratch clone at main 087be3f3)
`RG` = `build/release_guard.py`, `TRG` = `build/tests/test_release_guard.py`, `CI` = `.github/workflows/ci.yml`, `RM` = `README.md` (root); READ ONLY `TPC` = `build/tests/test_pipeline_controls.py`.
- `RG:180-188` frames DER by `30 82` only: a listed 70000-byte `30 83` frame (file, `x5c`) is `clean` at BASE. `RM:20` says G1 to G3; `RM:67` lacks 3 PEM labels and base64; `RM:68` calls lzma-alone and old tar unseen (false, `RG:38-44`). Dropped items: the B3013 report.

## RULES (CLOSED; else STOP q; `RG:n` at BASE)
1. After `RG:148` lines 1-3 below. 2. `RG:181` (a docstring) becomes lines 4-5; after `RG:188` lines 6-13.
```
DER_LONG_HEAD = bytes((0x30, 0x83))
DER_LONG_FRAME_MIN = 1 << 16
DER_LONG_FRAME_MAX = 1 << 18
    """SHA-256 of every byte run that is framed like a DER certificate: 30 82 <2 length bytes>, or 30 83 <3 length
    bytes> with a length from 65536 to 262144 and the byte 30 next (the certificate's first part)."""
    start = data.find(DER_LONG_HEAD)
    while start != -1:
        if start + 6 <= len(data):
            size = int.from_bytes(data[start + 2:start + 5], "big")
            end = start + 5 + size
            if DER_LONG_FRAME_MIN <= size <= DER_LONG_FRAME_MAX and data[start + 5] == 0x30 and end <= len(data):
                yield hashlib.sha256(data[start:end]).hexdigest()
        start = data.find(DER_LONG_HEAD, start + 1)
```
3. `RG:61-62` become:
```
UTF-16 text starts at an even offset of the file. A DER certificate is found by its 30 82 frame,
or by a 30 83 frame whose length is 65536 to 262144 bytes with the byte 30 next (one shorter than
256 bytes is not, nor one longer than 262144 bytes). A file made of such frames costs time: about
1 s per 256 KiB of 30 82 frames, and about 3 s per 256 KiB of the longest 30 83 frames. A
certificate inside the encrypted content of a PKCS#7 EnvelopedData is not read.
Base64 without PEM markers is not seen in the URL-safe
```
4. `RM:20` becomes line 1 below; `RM:67-68` lines 2-4.
```
  - `build/release_guard.py`: rules G1 to G4, and a release mode
- G2: no certificate of a release artefact is on the deny-list: DER (by its 30 82 frame, or a 30 83 frame of 65536 to 262144 bytes), PEM labelled `CERTIFICATE`, `TRUSTED CERTIFICATE`, `X509 CERTIFICATE`, `PKCS7`, `PKCS #7 SIGNED DATA` or `CMS` (also in UTF-16 text that starts at an even byte of the file), and, while the list holds a fingerprint, base64 without PEM markers (a JSON `x5c` value, a bare, wrapped or indented base64 file; the guard's own text lists the forms and the limits); and no path, with every folder and ZIP member name in it, holds the development CA's file name.
- G3: a file the guard cannot read, a ZIP it cannot open or that does not start as a ZIP, or a compressed or archive format it does not open, known by its own magic bytes (gzip, bzip2, xz, zstd, lz4, Unix compress, 7z, rar, cab, ar, cpio, lzip, xar, squashfs, WIM, an OLE compound file, tar with `ustar` at offset 257 or by the checksum of its first header, lzma-alone, zlib outside plain text, an ISO 9660 image and a .NET single-file bundle), is a finding, never a skip; in release mode so is a key store or certificate container. Brotli has no magic bytes and is not seen, and the formats named are not a closed list (the guard's own text names the limits).
- G4: with `--edition oxpd1`, no file of the OXPd 1.x edition's publish folder is the OXPd 2 adapter, names it or holds an OXPd 2 route (`/oxpd2` followed by any character but a letter or a digit, or at the end of the file); both build legs run it on that folder.
```
5. `CI:253` `FLOOR=162` -> `FLOOR=164`.

## CELLS (end of `TRG`'s last class, after `TRG:581`, a blank line before each)
```
    def test_g2_listed_certificate_framed_30_83_fires(self):
        big = der(0x30, der(0x30, b"\x5a" * 70000))
        self.assertEqual(big[:2], bytes.fromhex("3083"))
        self.write_denylist([hashlib.sha256(big).hexdigest()])
        self.put("big.bin", b"\x07" * 100 + big + b"\x09" * 100)
        self.put("big.json", ('{"x5c":["%s"]}\n' % base64.b64encode(big).decode("ascii")).encode("ascii"))
        code, lines = self.guard()
        self.assertEqual(code, 1, lines)
        for name in ("big.bin", "big.json"):
            self.assertIn("GUARD: G2 " + name, lines)
        self.write_denylist([OTHER_SHA256])
        code, lines = self.guard()
        self.assertEqual(code, 0, lines)
        self.assertIn("GUARD: clean (2 files)", lines)

    def test_g2_30_83_frame_is_read_only_in_the_shape_of_a_der_certificate(self):
        short = bytes.fromhex("308300fff030") + b"\x5a" * 0xffef
        other = bytes.fromhex("3083011170") + b"\x5a" * 0x11170
        long = bytes.fromhex("308304000130") + b"\x5a" * 0x40000
        self.write_denylist([hashlib.sha256(row).hexdigest() for row in (short, other, long)])
        for name, row in (("short.bin", short), ("other.bin", other), ("long.bin", long)):
            self.put(name, b"\x07" * 100 + row + b"\x09" * 100)
        code, lines = self.guard()
        self.assertEqual(code, 0, lines)
        self.assertIn("GUARD: clean (3 files)", lines)
```
BASE + cells + Rule 5: **red = the `fires` cell only**, `Ran 164`. Mutants on `RG` (run, undo, `cmp` `<lane>/keep/RG`): **mNo3083** first `data.find(DER_LONG_HEAD)` read `-1`: `fires` red only; **mNoShape** the `if DER_LONG_FRAME_MIN` condition read `end <= len(data)`, and **mNoMax** it without `<= DER_LONG_FRAME_MAX`: `shape` red only. Else STOP. Unit +2, dotnet +0, files +0.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3013a-x447`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy `clone.py`, `hosted3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3013a/x447-oxpd-release-guard-long-frame` (push only it); launch `Datasec/OXPd2-X447`; never `cd`; `python3 -I`.
**OWNED** (`<lane>/gate/owned_x447.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` of `RG`, `TRG`, `CI`, `RM`; any other: STOP. **PARTITION** (0 shared; breach = STOP): X445, X446, X444, PR 292, records seats.

## REFUSE AT ONCE (Step 0)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3013a` not 0 (control `heads/b2836` 4); an `x447` name in `<briefs>`; a pane S3 refuses; BASE blobs not RG `1b1959abdc`, TRG `b37f691a44`, CI `c64011698d`, RM `b1854aa63b`.

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3013A_X447_STATUS.md`: `PROGRESS B3013A-X447: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date`).
1. **Setup**: `<lane>/{logs,gate,keep,_quarantine}`, tools, owned list, `<lane>/gate/commit-message-x447.txt` = MESSAGE (sha256 `334b294f70851af3`); `clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): a PR or branch on an owned path: STOP. Re-print WHY (mismatch: STOP q). `unittest discover -s '<clone>/build/tests'`: `Ran 162`; `build/repo_rules.py` clean at S2.
2. **Tests first**: cells + Rule 5; red as predicted, else STOP.
3. **Rules 1-4**: `Ran 164`, `OK`; copy `RG` to `<lane>/keep/`; the mutants; `git hash-object` RG `561f3ba7cb`, TRG `da9e79533d`, CI `5f6da05700`, RM `353583a542` (else print the diff, STOP q).
4. **Chain:** `git add` the 4; OWNED by program (plant a byte in `build/squash_scan.py`: fires; copy to `_quarantine`, restore); repo_rules clean.
5. **CHECKS:** `words.py` on MESSAGE and added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` 0 over both (control `_X442_` fires); non-ASCII added 0.
6. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T> --rules <R> --skipped-linux <SL> --skipped-windows <SW> --unit 164 --floor 164 --hardened-scan --guard-linux <GL> --guard-windows <GW>` (S2). **Main moved**: rebase (owned conflict: STOP), Steps 1, 3, 4 again; numbers = moved main's, unit/floor its FLOOR + 2. Hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-11_B3013A_X447_HANDOVER.md`, last line `HANDOVER B3013A-X447: next <step> | done <steps>`.
8. STATUS: PRIOR WORK, red-first, mutants, NOT RUN (no dotnet); FOR RECORDS: 130's `30 83`, EnvelopedData, cost and README points met at `<sha40>`. **LAST LINE:** `READY B3013A-X447: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## MESSAGE (frozen, checked at drafting)
```
Release guard: a DER certificate framed 30 83 is found; the root README names G1 to G4 as they read

The guard finds a listed DER certificate by a 30 83 frame of 65536 to 262144 bytes whose next byte
is 30, in a file and in base64 text; two planted controls pin the find and the frame's bounds. The
guard's Limits name what a file made of frames costs and that an EnvelopedData's encrypted content
is not read. The root README lists the G2 forms and the G3 formats the guard reads, and G4. FLOOR 164.
```

## READ LIST, HOLDS
Whole: `<project>/CLAUDE.md`. By `awk` range at BASE: `RG` 56-100, 145-200; `TRG` 440-482, 560-590; `RM` 17-26, 62-70; `CI` 250-260; `TPC` 1-30. No dotnet, docker, Azure, printer or human message; quarantine, never delete; no seat id in the repo.

## Questions
Q1 (the 262144-byte cap) and Q2 (README lines in short): the B3013 report, answered in S4.

## Stamp
- (S1) STAMP: Tuesday s538 at 00:15 (Opus 5.5). Checklist run: kit and B3013 report read whole with the Read tool; who-decided: Lane F and its scope are Tuesday's (sweep B3010 + commission B3011-B3013), no product-owner claim in the kit or MESSAGE; BASE re-measured at the moved main by gh GET 00:14:41: RG 1b1959abdc, TRG b37f691a44, CI c64011698d, RM b1854aa63b (all equal the kit's REFUSE list; PR 292 touched none), CI:253 reads FLOOR=162, matching-refs heads/b3013a 0 (control b2836 4), <lane> absent. Cells read against the rule by hand: short 0x00fff0 < 65536, other has 0x70 not 0x30 next, long 0x040001 > 262144, so 'clean (3 files)' is the true answer; red-first and the three mutants are the drafter's MEASURED prototype (RELAYED; the seat re-runs them, else STOP). Security surface (who chooses the input): a release artefact's bytes; a crafted file costs bounded time by the 262144 cap, and the Limits text says so. MESSAGE words.py clean and seat-id 0 at drafting (RELAYED); the seat re-runs both at Step 5.
- (S2) BASE (main sha40; hosted Total T; skipped linux/windows; unit and floor; guard counts; rules count): main = 70711e0b6c28d9ff78efee2be572e76f9f27b2f1 (gh GET 23:59:23, PR 292's squash; parent 087be3f3, which was the drafting base; the 4 owned blobs are unchanged). Main push run 48551334295 (RELAYED from X444's STATUS, read by hosted3.py): T 6256 both legs; skipped 4 linux / 21 windows; unit ran 162 floor 162 (this lane: --unit 164 --floor 164); guards 48 linux / 49 windows; rules 1217. So: --total 6256 --rules 1217 --skipped-linux 4 --skipped-windows 21 --guard-linux 48 --guard-windows 49. If main moves again before the push (X444's PR may land: README only, +5 dotnet from X442's cells), Step 6's moved-main clause applies: re-read the moved main's run.
- (S3) PANES AND SLOT: X444 %2194 live beside (OneDrive README, branch b3004a; disjoint from the 4 owned paths); no other OXPd seat pane. This lane needs no heavy slot (python only). load1 1.57 at 00:14.
- (S4) Q-ANSWERS: Q1 a (keep the 262144 cap; the Limits name it). Q2 a (README in short, pointing at the guard's text). Q3 a (21 and 234 to a later kit F2, each with its own stand-in proof; not beside this one). Q4 yes (17, 20's runbook line and 50 go to records R454 as notes).
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json 2026-12-10 23:53:08) at opus level; Tuesday's standing newest-Opus rule (2026-11-21); 7d gauge 58%.
- (S6) TOOLS-SHA (`<src>` files): clone.py 6dc8394528ea9f94, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421 (Tuesday's shasum at the X444 stamp, same folder, 00:00).
- (S7) HARD-STOP (start, push-by, READY-by, stop): start by 00:30; push by 01:30; READY by 02:15; hard stop 02:45 (HANDOVER per Step 7).

READ-WHOLE-BY-TUESDAY: DONE
