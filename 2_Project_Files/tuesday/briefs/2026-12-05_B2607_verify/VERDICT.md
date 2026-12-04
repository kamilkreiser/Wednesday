# VERDICT B2607: G2 gate of X256 (OXPd 2 documents: owed 92, 273, 282; kit B2605D), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 03:34:38 AEDT, last measurement 03:39:24 AEDT, written about 03:41 AEDT 2026-12-05.
READY `5368bd47d00fad26833a5d5778360eafbc23b175`: `shasum -a 256` of `<lane>/READY.manifest` reads `5368bd47d00fad26833a5d5778360eafbc23b1757eeaf60f33dfee911529f831` (= the READY).
Copy folder `fleet/state/s394/d2607/` (`copy/` holds byte copies of both new folders, version 1.0 of the real-size folder, the v2 files the
check reads, the probe log, the 05 files and print HTML, and the lane's tools). Every Python run was on those copies with `python3 -I -B`.
No Chrome, no pandoc, no git, no Jira, no az. Nothing written in the project; no credential folder opened.

## Answers

1. **Manifest: holds.** 88 hash lines; each equals `shasum -a 256` of the file on disk: OK 88, BAD 0 (`d2607/mancheck.txt`;
   control: a zeroed hash for `Panel_Screens_v2_1/README.md` reads BAD). Set check: the listed paths against `find -type f` of both new
   folders plus `ls Design/05_readiness-to-build*`: the only difference is `05_readiness-to-build.pre-1124b.md` and `.pdf`, which are
   older files (24 Nov), not this lane's. So no new file is unlisted and no listed file is absent. Trailer lines: `A checks 11 pass`
   (ANSWER-1), `B rows 4 of 4`, `C pages 9 names 40`, `limits hits 0`, `pairs 88 fail 0`, `controls 22 of 22`,
   `targets under44 0 of 439`, `pdf 35 pages 39 images`. Each matches what I re-measured below.
2. **A-CHK and controls: hold (re-run on copies).** The kit hash of `fix282_x256.py` is `c7a9208d...` and the copy is equal. The other
   four tools also equal the kit's sha256, and the probe log equals SOURCES row 5. `check` printed:
   ```
   CHECK PASS header equal, rows 268 of 268
   CHECK PASS every other cell unchanged in 268 of 268 rows
   CHECK PASS the two columns are the old ones exchanged in 268 of 268 rows
   CHECK PASS each row equals the probe log of the placed pages in 268 of 268 rows
   CHECK PASS target_min_px equals evidence/targets.txt per page in 268 of 268 rows
   CHECK PASS 480x272 rows 58 smallest target 44.0 (targets.txt 44.0) smallest text 14.0 (mintext.txt 14.0)
   CHECK PASS 800x600 rows 70 smallest target 44.0 (targets.txt 44.0) smallest text 14.0 (mintext.txt 14.0)
   CHECK PASS 1024x768 rows 70 smallest target 44.0 (targets.txt 44.0) smallest text 14.0 (mintext.txt 14.0)
   CHECK PASS 1280x800 rows 70 smallest target 48.0 (targets.txt 48.0) smallest text 14.0 (mintext.txt 14.0)
   CHECK PASS note: lines 30, changed lines [28]
   CHECK PASS note line 28 names the five classes once each
   CHECKS PASS: 0 failed
   ```
   rc 0. There are 11 `CHECK PASS` lines and 0 `CHECK FAIL` lines, and the output is `cmp`-equal to the placed `evidence/checks.txt`.
   `control` printed `CONTROL one row swapped back: FIRED`, `CONTROL another cell changed: FIRED` and
   `CONTROL a second note line changed: FIRED`, each preceded by `CHECKS FAIL: n failed`.
   - Direction checked independently: the probe log line `PAGEMIN r1024x768-C1.html text 14 target 44.0`. In the new table
     `r480x272-H1.html` reads target 44.0 / text 16, where v2 read 16 / 44.0. Rows with target < text: 0 of 268.
   - The README is byte-equal to the kit's frozen block (lines 82 to 88, date 2026-12-05).
   - The five classes on line 28 are the ones v2's own document names at `Panel_Screens_v2/01_Panel_Screens_v2.md:75` and `:275`.
3. **05 diff: true to C-190 and C-231, with one wording finding (m1).** `diff` of `.pre-1205.md` against the live file gives exactly
   `220c220`, `245c245`, `290c290` and `310a311,312`. Every changed byte is ASCII (05: 0 bytes above 127).
   - Sources read: `CLARIFICATIONS.md` (sha256 `c9858154...`, headings `## C-190` :2450 and `## C-231` :3032, read at source).
   - A1 and A2: "by HP's firmware readme for it, the M577 is an OXPd 1.x printer (FutureSmart 5)" is C-190 :2452 almost word for word.
     "firmware read 2510156_069175 at the test runs of 2026-12-03" is C-231 :3034 ("two measurements on the test M577 on 2026-12-03 ...
     The printer's firmware read 2510156_069175").
   - A4 (`05:220`): "the M577 is OXPd 1.x (C-190)" is true. The no-wipe point is written as "The coordinator's design review of
     2026-11-23 reads that an OXPd 1.x printer needs no wipe into developer mode for this test; that reading is relayed and not measured
     on the printer". So it is kept as a relayed reading, not a claim, and the old "Needs: the printer wiped ... (P2, C-47)" stands
     beside it.
   - Two citation details are graded I2 and I3.
   - The live 05 PDF: `pdftotext` holds `Updated 2026-12-05 (owed item 92` 3 times and the details paragraph once (control
     `zzqxnonexist` 0).
4. **Part C: holds.** Each item below was re-checked on the copies.
   - **D-DOC:** the hunks are `1c1`, `4,5c4,5`, `39c39`, `41,52c41,52`, `119c119` and `166a167,185`. The added section 12 carries the 6
     check lines.
   - **C-PAGE:** `PAGECHECK PASS pages 9, name places 40, extra pages 0` (`cmp`-equal to the placed `evidence/names.txt`). `control`
     printed `CONTROL extra byte: FIRED` and `CONTROL old name left: FIRED`.
   - **C-COPY:** `cmp` equal for `profiles.tsv`, `ds.css`, `rs.css`, `sim.js` and `tools/{contrast_check,controls,limits_check}.py`.
     The two TTF match rows 7 and 8.
   - **L, C, K:** re-run on the copy: `limits_check: files 12, hits 0`, `contrast_check: pairs 88, fail 0, errors 0` and
     `controls: 22 planted, 22 fired`. Each equals the last line of the placed evidence.
   - **TT:** not re-run (it needs Chrome). The placed `evidence/targets.txt` reads per page 76+10+92+17+100+21+100+23 =
     `TT summary: pages 8, controls 439, under44 0` and `TT control: FIRED`. `diff` against version 1.0's file differs only in the
     Chrome pid line (451c451).
   - **P:** `book.py check` was not re-run (Chrome). From my side:
     - `pdfinfo`: 35 pages, `Skia/PDF m158`, 3485086 bytes.
     - `pdfimages -list`: 39 images, and the multiset of their pixel sizes equals that of the 39 crops in `pdf-src/`.
     - Per-resolution image ppi: 480x272 at 128 (12 images), 800x600 at 125 (9), 1024x768 at 160 (9), 1280x800 at 149 (9). These
       equal the profiles' 128.3047, 125.0000, 160.0000 and 149.4492, so the panels are at 1:1.
     - The placed `evidence/realsize.txt` reads `realsize: PASS (pages 35, images 39, rulers 39 + 39)` with both controls FIRED.
   - **Adapted copies:** `diff` against X189's originals shows only `book.py:13`, `:94-96` (two `@font-face`), `:98` (body
     font-family) and `:128` (title), and `render_x187_copy.py:9` (PROFILE). `measure.py` and `profiles.py` are `cmp`-equal. This is the
     kit's list exactly.
   - **FONTS:** `pdffonts` of the v1.1 PDF gives `HPFormaDJROffice-Bold` and `HPFormaDJROffice-Regular` only. For 05's PDF it gives
     those two plus `Menlo-Regular` and `Menlo-Bold` (code spans; `print05.html` has one `font-family: monospace`). No Helvetica, Times
     or Arial. Control: version 1.0's PDF gives 7 Helvetica rows.
   - **Panel font rule unchanged:**
     - The style guide (`01_Embedded_Design_System_v1.0.md`) still reads "the printer's resident sans-serif ... no web font and no font
       file" (:148), and it equals SOURCES row 9.
     - `ds.css` is byte-equal to version 1.0 (`font-family: sans-serif` 4 times).
     - `@font-face` count is 0 in each of the 9 pages and both stylesheets.
     - So no panel font change is in this lane (card `datasec-oxpd-panel-font-1205` untouched).
   - **COLOURS:** `book.html` and 05's print HTML each hold only `#0d293c #475569 #ffffff`. All are among the nine (section 3:
     `#0075ad #0d293c #16734a #475569 #926000 #b42318 #e5f3fa #f1f5f9 #ffffff`). Off-guide 0, `rgb(` 0. Control: `#123456` planted
     reads 1 off-guide and `rgb(` 1.
   - **LOOK** (`pdftoppm -r 60` of my copy, by eye):
     - Page 1: title, BLUF and the five-column table in Forma; every row on one line; no cell wrapped.
     - Page 5 (480 x 272): rulers 0-100 / 0-60 mm in Forma, panels in sans-serif, header `TU` (see I4).
     - Page 9 (800 x 600): ruler to 170, header `Test User`.
     - Page 18 (1024 x 768): `Test User`.
     - Page 27 (1280 x 800, landscape): ruler to 220, `Test User`, preview column.
     - 05 page 1: readable Forma, no clipping. 05 page 13: the A4 update follows the Test 1 caveat in place.
5. **Earlier folders: unchanged.**
   - `Panel_Screens_v2`: 587 of 587 against `.tools/b2457-x190/READY.manifest` (sha256 `c20240eb...` = SOURCES row 1).
   - `Embedded_Design_System_v1_Real_Size`: 74 of 74 against `.tools/b2447-x189/READY.manifest` (`2e73f691...` = row 2).
   - `Embedded_Design_System_v1`: 37 of 37 against `.tools/b2438-x187/READY.manifest`. The kit recorded no hash for that one (I6).
   - The path set of each manifest equals `find -type f` of its folder.
   - None of the three manifests is newer than the seat's Step-0 kit copy (`find -newer`: 0).
6. **Scan: no secret, credential, email or added name.** I ran my own scan (`d2607/scan_d2607.py`, underscore-aware lookarounds) over
   every text file and file name of both new folders, plus `pdftotext` of the v1.1 PDF. It looks for persons (kam, kamil, kreiser,
   alex, philip, anupam, baidya, cuffy), emails, B-numbers, seat ids, secrets and card ids. The planted control file fired every class
   (person 2, email 1, bnum 1, seat 2, secret 2, card 1).
   - Part A: person 1, which is the file name `FOR-KAM.md` (I1). The 4 "secret" hits are the screen name "PDF encryption password"
     (C9), not a secret. Everything else is 0.
   - Part C: person 1 (`FOR-KAM.md`), seat `X187` 26 and `B2438` 3. All of these are text inherited byte-for-byte from version 1.0
     (m2). The 15 "secret" hits are the design word "tokens". Email 0, card 0.
   - The seat's own new text (05's added lines, section 12, both notes, the README) has 0 hits.
   - The project scanner copy (`scan_copy.py`, sha256 = row 6) returns `[]` for `B2438` and `X187` text and `['S-NAME']` for
     `FOR-KAM.md`.
7. **FOR RECORDS: each line is true of the disk, with one caveat.**
   - 282: table and note as stated; v2 is 587 of 587; OXPD2-91's Done-when is met.
   - 273: the five-column table, the 14 px = 2.22 mm metadata sentence (:4) and Test User in 40 places are present. The PDF text is
     Forma and version 1.0 is 74 of 74.
   - 92: the three dated updates stand beside their lines; C-190 is cited in A1, A2 and A4, and C-231 in A1 and A2. A3 stands in 03
     (`M577-GEN` count 2 in `03_plan-of-attack-and-build.md`). A16 is C-190 (its own first line).
   - Caveat (m1): A1 also re-tenses one earlier sentence, so "each earlier sentence keeps its words" in 05's details paragraph is not
     literally true. This does not stop 92 being ticked.

## Findings

| # | Grade | Where | Finding | Action |
|---|---|---|---|---|
| m1 | Minor | `Design/05_readiness-to-build.md:245`, `:312` | Row A1 changes the earlier 2026-11-21 sentence "Which OXPd generation an M577 belongs to is still not established (C-39)." to "... was not established on 2026-11-21 (C-39).". The new details paragraph (:312) says "each earlier sentence keeps its words as the record of what was known then". The meaning stays true as history, but the paragraph's claim is not literally true for this sentence. The words come from the kit's frozen `edits_05_x256.json` row A1, which the seat applied faithfully (sha256 `49eee915...` = the kit's prediction). This is kit wording, not seat error. | No fix round. At the next touch of 05, either restore the old words or make :312 say "keeps its words, except the tense of the 2026-11-21 sentence in the printers item". The records pass may tick 92. |
| m2 | Minor | `Embedded_Design_System_v1_Real_Size_v1_1/01_Real_Size_Profiles.md:12`, `:25`, `:29`, `:30`, `:77`, `:151`; `pdf-src/book.html:60`, `:61`, `:112`, `:128`, `:132`, `:301`, `:555`; `prototype/rs.css:3`; `tools/{limits_check,contrast_check,controls}.py:4` | The new folder carries the seat id `X187` (26 places) and the B-number `B2438` (3 places, in the tools' headers). All are inherited byte-for-byte from version 1.0: the kit's C-COPY requires byte copies, and section 12 keeps sections 1 to 11 as version 1.0's text. The kit's HOLD says "No ... B-number in any file you write in the project", so the HOLD and C-COPY conflict. The project scanner does not flag either (`scan_record` `[]`), and the seat's C-SCAN covered `.md`/`.html`/`.txt` only. | No fix in this lane (a fix would break C-COPY). For Tuesday: decide whether inherited seat ids and B-numbers in byte copies are acceptable, and say so in future kits. |
| I1 | Info | `Panel_Screens_v2_1/FOR-KAM.md`, `Embedded_Design_System_v1_Real_Size_v1_1/FOR-KAM.md` | Each new folder holds a file whose name carries the owner's first name. The kit freezes this name (`fix282 build`, `real273 note`) as the convention of v2 and version 1.0. The project scanner refuses it (`S-NAME`), and the README avoids naming the file by design. The contents of both notes have 0 name hits. | Recorded. |
| I2 | Info | `05:245`, `:290` | A1 and A2 write "established since" and cite C-190. C-190 :2452 holds the OXPd 1.x fact inside "The review reads that ...", and it closes with "That reading is relayed". Stronger records exist: C-72 (:724, "his HP M577, an older-generation (OXPd 1.x) printer") and C-87 :1192 (first-run row 1, "the device's information over OXPd 1.x", ran on the M577 on 2026-11-24, C-84). The fact is true in the records; the cited entry is the weaker one. | Recorded. |
| I3 | Info | `05:220` | A4's "the Chromium 87 test waits for a FutureSmart 6 printer or HP's simulator" takes "or the simulator" from the review's proposed A4 words. C-190 names HP's simulator only as where the C-63 revisit falls. The update does not contradict C-190, but C-190 does not source this phrase. | Recorded. |
| I4 | Info | v1.1 PDF page 5; `prototype/ds.css:194`-`:196` (byte copy) | Compact (480 x 272) shows the initials `TU`, not `Test User`: ds.css hides `.no-c` on `.p-c`, as version 1.0 showed `AT`. Section 12 (:174) says "Test User (initials TU)". I read this as meeting the kit's LOOK, as the seat did. | Recorded. |
| I5 | Info | STATUS Deviations D-2, D-3, D-5 to D-9 | Process only: the scan program was changed after its first run (its earlier reports are quarantined); compound shell lines at Step 0; Part B was worked in the lane while the A-CHK STOP stood (03:25 to 03:26, nothing placed); fonts were copied into the control scratch; the TT control was appended as version 1.0 does; LOOK used crops and a top band; there was an extra `find -newer`. None changes a measured number. The 11 against 12 count is ANSWER-1's and is not graded. | Recorded. |
| I6 | Info | Ask 5 | `Embedded_Design_System_v1/` was proved against X187's own `READY.manifest` (37 of 37, mtime 2 Dec 11:28). The kit records no hash for that manifest, so this proof rests on the manifest's age, not on a hash the kit recorded. | Recorded. |

Counts: Blocker 0, Major 0, Minor 2, Info 6.

## FOUND / TESTED / HOW

- **FOUND:**
  - The manifest is true: 88 of 88 hashes, the set is exact, and the READY hash is equal.
  - Part A's table now holds both size columns in place, taken from the probe log. The checks give 11 PASS and 0 failed, and all 3
    controls fire.
  - Part B's four hunks are exactly as frozen and true to C-190 and C-231, and the no-wipe point is kept as a relayed reading.
  - Part C's corrections are exactly D-DOC's hunks. Its pages, copies, limits, contrast and controls re-run equal, and its PDF is at
    1:1 with 39 images.
  - Every PDF's own text is set in HP Forma, while the panels keep the resident sans-serif, unchanged. Only colours from the nine are
    used.
  - The three earlier folders are byte-unchanged.
  - There are two Minors (a kit-wording tense change in 05; seat ids and a B-number inherited in byte copies) and no Blocker or Major.
- **TESTED (read-only):**
  - Read: the commission; kit B2605D whole with its Stamp; ANSWER-1; STATUS whole; B2603's Limits; the B2599 VERDICT for the form; C-190
    and C-231 at source; BACKLOG 273 whole; the review's rows A1 to A16.
  - Re-run on copies: `fix282 check`/`control`; `real273 pagecheck`/`control`; L, C, K.
  - Compared and measured: `diff` 05, D-DOC, the adapted-copy diffs, the README against the frozen block; `pdfinfo`, `pdffonts`,
    `pdfimages -list` and `pdftotext` of both PDFs and version 1.0's; the colour grep with controls; LOOK at 7 rendered pages; the
    three earlier manifests; my own name, secret and id scan with controls.
- **NOT TESTED:** `measure.py tt`/`render`/`crops` and `book.py build`/`check` (both need Chrome, which is barred here: read from
  the placed evidence and checked with `pdfimages` instead); the seat's Jira GETs (no Jira); pandoc rebuild of 05.
- **HOW:** `shasum -a 256`, `cmp`, `diff`, `find`, `/usr/bin/grep -i` with controls, poppler tools on copies, and `python3 -I -B` over
  copies in `fleet/state/s394/d2607/` only.

GATE B2607-X256: GO WITH FINDINGS
