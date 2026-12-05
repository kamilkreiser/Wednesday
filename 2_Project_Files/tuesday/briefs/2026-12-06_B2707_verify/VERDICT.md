# VERDICT B2707: G2 docs gate of seat X302's documents pass (kit B2706B, lane DOCSD2, owed item 378, round 1 of 2)

Reviewer: Opus 5.5 (claude-opus-5-5), read-only. Clock: `date` printed Sun 6 Dec 2026 10:29:38 AEDT at the first measurement and 10:34:32 AEDT when the evidence was copied. This folder did not exist when the gate started; it was made empty (`ls -A | wc -l` printed 0 before the copy). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s448/g2707/`. Evidence here: E1 to E4, `manifest16.txt`, and the scripts that made them (`g2707_check.py`, `g2707_matrix.py`, `g2707_render.py`). Each script opens project files read-only; the matrix program was run from a scratch copy, imported, and only its `check_matrix` and `table_rows` were called. `b2706b.py` was not run.

## Result
No Blocker, no Major, no Minor. Six Info findings (I-1 to I-6). All nine hunks are exactly the kit's. Each added text is byte-equal to its frozen text, with only `<<WRITE-DATE>>` filled as 2026-12-06. Each line's earlier words are kept. No byte outside the hunks changed. No added byte is above 121. The matrix program reads 0 problems and recounts 13/1/9. The Word and PDF carry the changes and lose no Word text. The STATUS reproduces, including its MANIFEST.

## Q1: bytes
- **FOUND:** The six frozen texts parsed from Tuesday's kit match the FROZEN TABLE on characters, lines and sha256, unfilled, and each holds one fill. The kit copy in `Briefs/` is byte-equal to Tuesday's kit (`cmp` rc 0, sha256 `c2683d80...`).
- **How each file was rebuilt** from its `.pre-1206b` copy plus the filled texts and the four literals:
  - 02: line 613 plus a space plus L613X; a blank line, then CL02B.
  - 03: E31B inserted after the single anchor "and this pass does not change what the list says of them." (count 1), plus a space; a blank line, then CL03B.
  - Matrix: cells 11 and 9 set; the counts replaced; a blank line, `## 6. Amendments`, a blank line, then MX6.
  - Register: `02:81` made `02:82` three times; a blank line, `## Correction, 2026-12-06 (documents pass)`, a blank line, then REGC.
- **Result of the rebuild:**
  - Each rebuilt file equals the live file exactly, so no byte outside the hunks changed.
  - 02:613's whole old line is a prefix of the new line.
  - 03:247 minus the inserted passage equals the old line exactly, so the owed-item-353 passage is kept.
  - 03:247 holds 6 bytes above 127, the same sequence before and after.
  - Added texts: highest byte 121; none above 126; no `|`.
  - Every file still ends in LF.
- **HOW:** `diff` `.pre-1206b` against live printed `613c613 1459a1460,1461`, `247c247 926a927,928`, `118c118 258c258 280c280,284` and `33c33 82a83,86`. `g2707_check.py` produced E1. Negative control: a 1-byte change planted in memory at 02:100 was detected. The 16 sha256 values equal the STATUS manifest (`manifest16.txt`, `diff` rc 0).
- **NOT TESTED:** the tool's own `scan_line` was not run. Instead, a regex for a B-number, an IPv4 address, `seat`, `x302`, `r428`, a name or a card id found 0 hits in all six texts. Control: the same B-number regex found 2 hits in the kit.

## Q2: truth against the cited records
- **The quoted 'line read whole' in L613X:** It equals line 613 of `02_architecture.pre-1206.md` exactly (`grep -c -x -F` 1). It also equals line 613 of `.pre-1205` and `.pre-1205b`. Control: the count is 0 in `.pre-1206b` and live, where the line has since changed. It is absent from `.pre-1124`, `.pre-1124b` and `.pre-1202`, where the bullet did not yet exist. So the quote is the line as it stood before 2026-12-06.
- **The C-193 point:** "which design document his message thanks (it names none; OXPD2-68 holds two comments of the design lane, 41626 and 41632, and the coordinator reads the message as covering both)" is verbatim from C-193's "NOT settled" sentence (CLARIFICATIONS line 2540 on).
- **DEV-14 under C-191:** C-191 (line 2454) has his line "Q38 - yes but note these so we know". Question 38 in the coordinator's list reads "Do you approve the six design differences from Workpath, DEV-14 to DEV-19?". Tuesday's reading in C-191 is that "his line Q38 approves the six design differences the question names, DEV-14 to DEV-19". Register line 32: DEV-14 is class 3, W17 (substring match made exact), APPROVED under C-191. E31B's quotes are verbatim. On "under OQ-6", see I-2.
- **`02:81` -> `02:82`:** The register's line 3 pins 02 at `de71e0377a67...`, which is `02_architecture.pre-1124.md`. There, F18 is at line 81 and line 82 is F19. In `.pre-1124b` (11-24 12:40), `.pre-1202`, `.pre-1205`, `.pre-1205b`, `.pre-1206`, `.pre-1206b` and live, F18 is at line 82. REGC is true. See I-3.
- **C-233** ("a, Both, in the first build"; DEV-16 amended) supports MX6's "amended on 2026-12-03 (C-233)". **C-143 answer 8** (line 2016 area) reads "Administrator status screen: not built until you rule on the server-console design choice; read-only if approved". That supports MX6's "D19 that answer 8 left to the product owner".
- **Owed item 378** (BACKLOG line 2949; control 377 at 2942 and 379 at 2956) is still `- [ ]`, as the kit requires. Its four places and the citation are each addressed. BACKLOG, CLARIFICATIONS and history.md are unchanged since 09:03.
- **HOW:** `/usr/bin/grep -n` found the headings: C-143 at 1986, C-191 at 2454, C-193 at 2540 and C-233 at 3062. Controls: C-190 at 2450 found; C-99999 not found. Each entry was read by `awk` line range. Register lines 1 to 5 and 28 to 38 were read.

## Q3: the matrix
- **FOUND:** The matrix program `b2432b.check_matrix` (a scratch copy, imported) reads:
  - `.pre-1206`: 0 problems, 12/2/9.
  - `.pre-1206b`: 2 problems, `disposition C7` and `DR status DR-12`, 12/2/9.
  - Live: **0 problems**, and a recount by its rule of **ruled 13, ruled in part 1 (DR-01 only), open 9**, 0 other. Line 280 says the same.
- The fifth place is real and is fixed. Cell counts are unchanged: row 97 12/12, DR-12 9/9. DR-12's approval date `2026-11-30 (C-143)` is kept, as the program's rule requires for a ruled record.
- Row 97's value `ruled: C-143 answer 8` is exactly its `.pre-1206` value.
- **Section 6 keeps the earlier amendment whole:** MX6 contains each removed cell, in double quotes, byte for byte (E1: `True`, `True`). Moving the wording is acceptable: the record is kept, and both cells are back on their closed lists. See I-1 for what a reader of row 97 alone now sees.
- **HOW:** `g2707_matrix.py` produced E2. Negative control: a bad DR-12 status planted in memory gave `DR status DR-12`.

## Q4: Word and PDF
- **FOUND:** The placed files are byte-equal to the lane renders (`cmp` rc 0 for all four). The lane render inputs are byte-equal to the live Markdown.
- PDFs: 02 has 136 pages and 03 has 82, as before. Producer Skia/PDF m158.
- Word text (`word/document.xml`, whitespace and markdown marks ignored): L613X, CL02B, E31B and CL03B are each present whole; none is in the old files.
- **Word-level diff of the Word text, old against new (my own check):**
  - 02: exactly 2 insertions (L613X, CL02B), **0 tokens lost**.
  - 03: exactly 2 insertions (E31B, CL03B), **0 tokens lost**.
- PDF text: L613X, CL02B and E31B are present whole. CL03B's one missing chunk is pdftotext joining "2026-12-" with "06" across a line break ("2026-1206"); the raw text at line 10556 shows it. The PDF diffs otherwise show only table reflow (see I-5).
- The 02 Word title reads "...revised by the documents pass of 2026-12-06 (owed item 378, line 613)". The 03 title is unchanged.
- **LOOK (pdftoppm -r 60; E4):**
  - The pages were found by program: "41626 and 41632" is on 02 page 65 only, and "row DEV-14" on 03 page 19 only (old PDFs: none).
  - 02 page 65: the deliverable bullet carries the 353 amendment and then the 378 passage. The whole earlier line is set in a monospace span, with its `**` printed as written. Nothing is cut off.
  - 03 page 19: E3.1 carries the 353 passage and then the 378 passage naming DEV-14 and C-191, followed by E3.2 to E3.5. Readable; nothing is cut off.
- **NOT TESTED:** the Word files were not opened in Word, and no pixel comparison was made.

## Q5: STATUS truth
- **FOUND:** The PRIOR WORK section is present. Its ten counts reproduce on the `.pre-1206b` copies with `grep -o -i -F | wc -l`: 0 for each of the six probes, and the controls give 3, 3, 2 and 5. On live, `owed item 378` reads 2, 2, 1 and 1.
- The eight `.pre-1206b` copies are each byte-equal to `<lane>/before/` (`cmp` rc 0, all 8) and to the pins.
- `READY.manifest` hashes to `89a0578d1c719f28...`. That equals READY and the STATUS block (`diff` rc 0).
- `writes.json` holds the WRITES table's hashes.
- No `*.b2706b.tmp` file is left (count 0; control `*.pre-1206b.*` 8). `pgrep -fl b2706b-x302/chrome-profile` returns rc 1, so no Chrome is left running.
- Since 10:24, `find -newermt` over the project, outside the lane, finds only the 16 target and copy files, the kit copy and the STATUS. The other files belong to X298, X299 and X301's lanes and Briefs, and to the shared heavy locks. No records file was touched.
- The logs hold `SELFTEST: 44 cases, 0 FAIL`, CHECK OK twice, BUILD OK, MATRIX LISTS, RENDERPROOF 02 and 03 OK, RENDER OK, the five WRITE lines and the MANIFEST, with 0 `STOP:` lines (control: 11 ` OK` lines).
- The FOR TUESDAY list carries the tick for records, the OXPD2-55 attachment and the SIBLINGS.
- **NOT REPRODUCED:** I did not run the tool, so its prints (selftest, check, the Chrome pids, `lsof`, the panes) are taken from its logs, not re-run.

## Findings
- **I-1 (Info), row 97 alone:**
  - FOUND: With the 353 wording moved to section 6, the matrix states D19's approval only at line 284. Outside it, `DEV-16` and `C-191` appear on no line (grep: both on line 284 only), and `section 6` appears nowhere. A reader of row 97 alone sees `ruled: C-143 answer 8`, and answer 8 says "not built until you rule on the server-console design choice". DR-12 now reads plainly ruled.
  - This is Tuesday's stamped Q4 choice, forced by the closed list. The record is kept whole. A later pass might allow a pointer to section 6 in the closed list.
  - TESTED: `grep -n -i -F` for `DEV-16`, `C-191`, `section 6` and `C-143 answer 8` (control: hits on 118, 145, 258 and 284).
- **I-2 (Info), "under OQ-6":**
  - FOUND: E31B says DEV-14 was approved "under OQ-6". C-191's entry holds `OQ-6` 0 times; `DEV-14` appears 2 times there (the control).
  - The phrase comes from register line 32 ("approval of 2026-12-02 under OQ-6, C-191") and from E3.1's own OQ-6 frame. The pass of 2026-12-06 used the same words. True by the register; not a word of C-191.
- **I-3 (Info), register frame:**
  - FOUND: DEV-15 now cites the live 02 (`02:82`). The register's line 3 still pins the `.pre-1124` 02, where line 82 is F19, and line 4 says "a line with a citation is read at that line".
  - REGC states both frames, and DEV-16 (line 34) already cites the live 02, so this is precedent, not new. The drafter listed it as exemption 7.
- **I-4 (Info), OXPD2-68 comment ids:**
  - FOUND: The kit does not measure 41626 and 41632 at Jira. It cites them as C-193's text, "the coordinator's reading in C-193, quoted as such". The drafter's Jira GETs were of OXPD2-55 only.
  - So their source is C-193 (RELAYED). L613X attributes them as such. I could not read Jira.
- **I-5 (Info), PDF text artefacts:**
  - FOUND: As a multiset, the PDF text loses 3 tokens in 02 and 18 in 03. All of them come from hyphens at line breaks (`ger-`/`main`, `email`/`e-mail`, `per-user`/`peruser`) or from repeated table-header pieces whose page breaks moved.
  - The Word text loses 0 tokens in both files, so no source text was lost. The PDF alone does not prove this. This is the same class as B2692's I-7.
- **I-6 (Info), commission paths:** As in B2692 I-6, `<project>/CLARIFICATIONS.md` does not exist; the file is `<project>/1_Project_Definition/CLARIFICATIONS.md` (800885 bytes). BACKLOG is at `<project>/BACKLOG.md`, as named.

GATE B2707-X302: GO WITH FINDINGS
