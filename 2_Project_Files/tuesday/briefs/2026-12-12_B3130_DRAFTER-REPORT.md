STARTABLE: YES, lane RG2 (kit B3130A, seat X497): the gate's L5 (local header vs central directory agreement) only, python only, no heavy slot, no records seat needed; 3 OWNED paths (`build/release_guard.py`, `build/tests/test_release_guard.py`, the one `FLOOR=` line of `.github/workflows/ci.yml`), open PRs 0 by GET, planted control fired; FLOOR 170 to 172 (2 cells)

# B3130 drafter report, for Tuesday, Sat 2026-12-12 (05:52-06:05 AEDT by `date`)

Outputs: `2026-12-12_B3130A_SEAT-X497_oxpd-rg2-header-agreement.md` (15685 B MEASURED, 93 lines; Stamp slots and READ-WHOLE `____`) and its `.measured` (37 lines: 23 stamp_check claim ids plus 14 drafter claim lines). `stamp_check.py`: launch mode rc 0 (23 claims, 23 measured); stamp mode (`STAMP_CHECK_REPO` = the drafter's tarball of b140612a) rc 0, read list 110776 B (~27.7k tokens), under the 153600 cap. The kit is ~0.3 KB over the 15 KB guide because SPEC 1 gives the new function word for word (security code: the seat copies it, it does not design it).

## FOUND
- **Main** (GET 05:52:30): `b140612ad302da49075d54cc37a33f77a2c928a8`, PR 324's merge commit; open PRs 0; `heads/b3130a` 0, control `heads/b3119a` 1. Main's push run 48849992895: every job log read by GET (MEASURED). linux and windows `total: 6639`, skipped 4 / 21, `GUARD: clean (50 files)` / `(51 files)`. Rules: `Ran 170 tests`, `UNIT-TEST FLOOR: ran 170, floor 170`, `RULES: clean (1318 files)`. Rules moved from 1315 to 1318 since kit B3119A; S2 carries the new values.
- **M1 reproduced at main** (MEASURED; the gate's probe.py copied to scratch, sha256 prefix equal to the original's, Python 3.14.10). A03 reads `GUARD: clean (1 files)` rc 0. `ditto -x -k` gives rc 0, 1 file, library name present. `unzip` gives rc 2, 1 file, library name present. `bsdtar` refuses ("Inconsistent uncompressed size").
- **The fix, prototyped in scratch only** (`member_headers_agree`, SPEC 1). It compares the local header's method, whole flag word, CRC and sizes with the central entry, taking zip64 sizes from the local zip64 extra. With flag bit 3, each local value is 0 or the central value, and the descriptor after the data (signature optional, 32- or 64-bit sizes) must give the central CRC and sizes. Measured on the prototype:
  - On the full main tree plus the 3 patched files: `Ran 172`, `OK`.
  - Red-first with main's guard: `FAILED (failures=1)`, RG03 alone, `GUARD: clean (9 files)`.
  - 13 mutants, each with exactly the red set the kit names. 9 isolate one RG03 file or a pair (hs+h64, dd+dn). 4 are clean-side mutants that turn RG04 red (two of them also RG02).
  - Restored byte-equal.
- **The gate's 26 probe cases, main vs prototype** (MEASURED): only A03 and A04 change, both from clean to `G3 x.zip!m.bin`. Every legitimate L case is still clean. A05 (directory entry) is clean on both.
- **Legitimate writers** (MEASURED, 0 disagreements):
  - 22 ZIPs made in scratch (83 members): zipfile 10, Info-ZIP Zip 3.0 6, `ditto` 2, bsdtar 3.5.3 4. These include bsdtar's stored + descriptor with zero local values, ditto's deflated + descriptor, zipfile's non-seekable and zip64 forms, and Info-ZIP's zip64 local fields.
  - 219 NuGet packages in `~/.nuget/packages` (6600 members), read only. Every member there has flags 0.
- **Robustness** (MEASURED): 60000 mutated or truncated ZIPs, 42776 of them opened by zipfile; `member_headers_agree` raised 0 exceptions. The call is reached only after `archive.read` succeeded, so the header offset is one zipfile could seek to (READ, zipfile 3.14.10 `:1760-1830`).
- **BACKLOG** (`<project>/BACKLOG.md`, sha256 `1d53f7d0...7ef7d04e`, 521 items, highest number 521):
  - 0 lines match `local header|central directory`, and 0 match `ditto|differential`; control: `release guard` matches 23.
  - 0 lines match `directory entry`; control: `zip` matches 17.
  - Item 501 is still `- [ ]` at `:4055` (PR 324 closed it; ticking it is a records seat's job).

## FOR TUESDAY
1. FOR TUESDAY: no BACKLOG item holds this gap (grep 0, controls fire). Proposed item text for a records seat (number left to the seat): "Release guard: a ZIP member's local header is not compared with its central directory entry (method, flags, CRC, sizes), so a member stored in the central directory but deflated in its local header is judged as plain bytes while macOS ditto and Info-ZIP unzip inflate it, and a deflated payload so placed reads clean (the gate of pull request 324, round 1, its reader A's Minor M1; limit L5 of its body)". When kit B3130A lands, the same records seat ticks it with the merge commit.
2. FOR TUESDAY: PR 324's L6 (a directory entry carrying data is skipped before any read) has no BACKLOG item either (grep `directory entry` 0, control `zip` 17). It is NOT in this kit. Proposed text if wanted: "Release guard: a ZIP directory entry's data is never read (it is skipped before reading); the extractors tried write no file for it (the gate of pull request 324, round 1, its reader A's Info, L6 of its body)".
3. FOR TUESDAY: hosted risk. Whether a publish folder holds a ZIP whose headers disagree (for example .NET ZipArchive writing to a non-seekable stream) is UNMEASURED: no dotnet on this machine, and every NuGet member measured has flags 0. The hosted `GUARD:` lines measure it; a finding there means the seat stops (Q3).
4. FOR TUESDAY: landing this moves `FLOOR` 170 to 172. Any kit stamped afterwards carries `--unit 172 --floor 172`. No seat is live now (open PRs 0).
5. FOR TUESDAY: side effect, MEASURED. The gate's A04 shape (a local header claiming longer sizes, with a tail after the data) also becomes G3. PR 324's L1 (bytes outside the declared data, such as the comment or the space between members) is unchanged (A12 is still clean).

## DROPPED / UNMEASURED
- Not in this kit: the directory-entry case (FOR TUESDAY 2) and the empty deflated member with no stream (gate I3, already G3 at main).
- PREDICTED, not measured: the seat's own text giving the same counts as the prototype (`Ran 172`, red sets); `RULES: clean (1318 files)` locally (repo_rules needs a git work tree, so the drafter did not run it; the figure comes from the hosted log); hosted guard counts 50/51 unchanged.
- Not run: .NET-written ZIPs; Java `jar` (no Java runtime); a local publish folder through the guard.

## TESTED / HOW
GET (branches/main, pulls open and closed, matching-refs, contents `.sha`, tarball, actions runs and job logs with `--allow-escape-sequences`). `python3 -I` scripts in `/private/tmp/claude-501/s/680070737542/scratchpad/b3130/py/`: apply.py (prototype patch), mutants.py and fired.py (red sets), agree.py (writer census), partition.py, and copies of the gate's probe.py and extract.py. Writes: the kit, its sidecar and this report, plus scratch. Nothing under `!CODING`, no git write, no Jira, no mail, no message.

DRAFT B3130: DONE
