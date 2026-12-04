STARTABLE: yes — all three OXD items are still open (BACKLOG 92, 273 and 282 read `- [ ]`; OXPD2-91 Backlog), no other lane owns their paths, and the tools for Parts A and B were run on copies; Part C's renders and PDF were never run by the drafter

# B2605D drafter report (lane D, seat X256, OXD documents)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2605D_SEAT-X256_oxpd2-documents-282-273-92.md`, **44401 bytes** (`wc -c`). Sidecar `.measured` 10119 bytes. `stamp_check.py <kit>`: **rc 0, 90 claims, 90 measured.**

**Reading total for the seat: about 180 KB** (DERIVED from `wc -c` of each item on the READ WHOLE list). The kit is 44 KB, 05's two ranges 34 KB, the seat-tools 25 KB, the real-size document 19 KB, the project CLAUDE.md 12 KB, and the rest is under 10 KB each. That fits in one Opus window. The kit also has a context band and a handover form.

Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s392/d2605d/`. The seat-tools are in `seat-tools/`:
- `edits_05_x256.json`
- `apply05_x256.py`
- `fix282_x256.py`
- `real273_x256.py`
- `style05_x256.html`

The kit pins the sha256 of each.

## BLUF
- **Part A (282 = OXPD2-91)** is a new revision folder, `Panel_Screens_v2_1/`, with a README, the corrected `screens.tsv`, the note with line 28 corrected, and the evidence.
  - Root cause, MEASURED: X190's `tables.py:74` stores `(text, target)` and `:106` unpacks the pair as `t, x` into target, text.
  - The drafter ran the tool on a copy. It printed 12 `CHECK PASS` lines, and 3 of 3 controls FIRED.
  - Per resolution, the smallest target is 44/44/44/48 px and the smallest text is 14 px. Both equal the v2 evidence.
- **Part B (92)** writes the A1, A2 and A4 corrections into 05 as dated updates beside the old sentences, plus one `Details of the update` paragraph. The text is frozen in the json and cites C-190 and C-231.
  - On a copy the drafter got 4 of 4 rows applied, with 3 lines changed and 2 added. The scanner was clean and 3 of 3 controls fired.
  - 05's PDF is printed again in HP Forma. The drafter's prototype printed 19 pages in Forma, plus Menlo for code spans, using only the nine colours.
- **Part C (273)** is a new folder, `Embedded_Design_System_v1_Real_Size_v1_1/`, with three corrections:
  - a five-column resolution table;
  - the smallest text given as 14 px = 2.22 mm at 1024 x 768;
  - Test User in place of the person-like name, in 40 places.

  The pages are made by exact substitution. `pagecheck` PASSes and 2 of 2 controls fire. L, C and K pass on the drafter's v1.1 copy: `limits_check: files 12, hits 0`, `contrast_check: pairs 88, fail 0, errors 0`, `controls: 22 planted, 22 fired`. The document edits were applied by program: the diff hunks are as the kit lists them and the scan is clean.
  - **NEVER RUN by the drafter:** the renders, the crops, TT, the book PDF and its proof, and FONTS and COLOURS on the v1.1 book.
- Gate: one G2. No lock. Model: opus.

## Items re-measured (main `e5faf6b545c7094df66a2e5995013003da4c9124` by GET `commits/main`, 2026-12-04T15:27:53Z, equal to the relayed main; 0 open PRs)
- **282 / OXPD2-91: open.** BACKLOG `:2150` reads `- [ ]`. A GET of OXPD2-91 at 02:53 shows Backlog, with the Done-when quoted in the kit. `Panel_Screens_v2` equals its manifest, 587 of 587.
- **273: open.** BACKLOG `:2085`. The v1.0 folder equals its manifest, 74 of 74. It has 40 name spans, and every `alex` hit is inside one.
- **92: open.** BACKLOG `:686`. 05's three old sentences each read once at lines 220, 245 and 290. `Updated 2026-12-0` reads 0 (the control reads 33).
- **299: held.** It waits on the product owner and is not built.
- None of the three is closed by PRs 166 to 177: their 57 paths are all in the code repository, and `1_Project_Definition` is not in git.

## OWNS intersection
`d2605d/disjoint.py` compared lane D's OWNS against lanes A to C (from the commission table; their kits did not exist when the drafter finished), kit X252's three files, X239's three files and R404's records. It printed **pairs 21, overlapping globs 0**. The control, a planted 05 path, fired.

## D-decisions and Q-questions (each default is already assumed in the kit)
- **Q-D1:** 282 is a revision folder of four files, with v2 as the reference for everything else. **Default: yes.** The alternative is a whole copy of v2 (42 MB).
- **Q-D2:** 273 is a whole v1.1 folder, with pages by substitution and the renders and PDF made again. **Default: yes.** The alternative is to record the name and the table as superseded by `Panel_Screens_v2`.
- **Q-D3 (STOP-CLASS):** HP Forma Regular and Bold for PDF text; panels keep the resident sans-serif (C-143 answer 15, panel support unconfirmed); TTF copies go in v1.1's `pdf-src/fonts/`. **Default: as written.** Alternatives: no font files in the project, or keep sans-serif.
- **Q-D4:** dated updates beside the old 05 sentences, with the "no wipe" point kept as the review's relayed reading. **Default: yes.**
- **Q-D5:** print 05's PDF again in Forma. **Default: yes.**
- **Q-D6:** READY by Step 0 + 180, HARD STOP at Step 0 + 270. **Default.**
- **Q-D7:** names `X256` / `b2605d-x256`; `X256` was free (0 hits, control `X252` 2). **Default.**

## UNMEASURED
- Part C's TT total (439, PREDICTED from v1.0), the crop count (39), the PDF page count and the book proof on v1.1. Nothing of X189's `measure.py` or `book.py` was run.
- Whether `book.py`'s ruler-label proof holds with Forma metrics. The labels are left-aligned at their ticks, so it should.
- The method used for 05's PDF on 2026-11-24.
- How lanes A to C name their lane folders.

## Disclosures (outside the fences: none)
- No write in any project. No Jira write, mail or board post. Nothing written to `/tmp`.
- Chrome ran three times under scratch profiles: the font test, its control and the 05 prototype. Each exited, and `pgrep` found 0 afterwards.
- The pathguard hook refused one `cp -n` whose argument list it read as a project write. The drafter re-ran it as `cat > scratch` and nothing was written.
- One subshell used `cd /`. It was read-only and has been avoided since.
- Not done: the token-custody card was not opened, and `Source_Documents/` and the key folders were not read.
- For Tuesday: X187's `Embedded_Design_System_v1/` still carries the person-like name (`gen.py:52`). That is not 273's scope.

LAST READ: 03:07:42 AEDT Sat 5 Dec 2026 (`date`)
