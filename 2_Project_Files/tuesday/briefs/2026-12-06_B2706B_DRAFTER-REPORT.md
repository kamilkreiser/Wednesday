STARTABLE: YES - kit B2706B (seat X302, lane DOCSD2, owed item 378) appends to 02:613 and 03:247, sets matrix rows 97 and DR-12 back on their closed lists with section 5 recounted, fixes the register's DEV-15 citation, and makes 02/03 Word and PDF again; selftest 44/0, full write sequence passed on copies, stamp_check 83 of 83 rc 0.
READ LIST: 60233 bytes (kit 48067 + <project>/CLAUDE.md 12166), whole; 02, 03, the matrix, the register and CLARIFICATIONS are read only through the tool.

# DRAFTER REPORT B2706B (commission B2706, lane B, DOCSD2, seat X302)

`<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s447/d2706b/`. First `date` 10:07:12 AEDT; last read 10:21:29 AEDT.

## Jira first (the commission's first ask), MEASURED by GET
- OXPD2-55 (`<d>att55.py`, the login read in-process from OXPd's `.env` by name, never printed): 20 attachments, updated 2026-12-06T07:52:08.
- **The 12-06 Word and PDF of 02 and 03 ARE attached**: 24004 `02_architecture.docx` 186662, 24005 `02_architecture.pdf` 2717050, 24006 `03_plan-of-attack-and-build.docx` 118520, 24007 `03_...pdf` 1617974, all at 07:52 on 12-06. Each matches the live file by sha256 (content GET into `<d>att/`: c4a4f97b, 7da1103d, aa03436a, 10e46a29). Comment 41772 at 07:52:08 names them the latest.
- So the sweep's "UNMEASURED whether X293's Word/PDF reached OXPD2-55" is now MEASURED: **yes**. The records pass did it after C-318.
- X293's kit had no Jira step (READY `jira none`), so this kit attaches nothing either. **FOR TUESDAY:** attach the new 02 and 03 Word and PDF to OXPD2-55 after landing, with one comment naming them the latest (C-82).

## Sweep row B2 re-read at source
- BASE: main `5ba45756fabadd0c7a90c87860b88cab49102cb2` by GET at 10:08:17 and again at 10:21:29, so main has not moved. Check-runs 7 of 7 success, 0 open PRs. The lane touches no repository path.
- I re-read each CARRIED place at the live files and all four hold:
  - 02:613 does not name the "which design document" point, and its quote is the middle of the earlier line.
  - 03:247 does not say DEV-14 is approved.
  - matrix:258 still holds both readings.
  - register:33 cites `02:81` three times (the requirement-row, rebuild-behaviour and source-lines cells), while F18 is at 02:82.
- The pins are the files as X293 left them: 02 db40b46d, 03 32a91b58, matrix ece18c35, register 760c55c9, and the four Word/PDF files.
- **A difference from the sweep:** `.pre-1206` copies already exist (7, X293's), so this lane uses `.pre-1206b`.
- **A fifth place, found by program:** the matrix's own program (`.tools/b2432b-r379/b2432b.py` `check_matrix`, run from a scratch copy) reads **0 problems on `.pre-1206` and 2 on the live matrix**:
  - `disposition C7`: row 97's disposition broke section 1's "exactly one of" closed list.
  - `DR status DR-12`: DR-12's status broke the program's STAT_RE.
  - X293's M118T and M258T appends caused both, and gate B2692 did not catch them. After this kit's build the program reads 0 problems.
- **Why `02:81` was right once:** the register pins 02 at de71e037 (its line 3). That sha is `02_architecture.pre-1124.md`, which holds F18 at line 81. Every later copy holds it at 82.

## The kit
- Path: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2706B_SEAT-X302_oxpd2-documents-378-review-findings.md`
  - 48067 bytes, sha256 `b5deba50628137fb...`, ASCII only, 229 lines, 9 four-underscore lines.
  - Sidecar `.measured`: 13261 bytes, 83 lines, 0 TODO.
- Tool: `<d>seat-tools/b2706b.py`, sha256 `e9c3d8451a20...`.
  - Writes in this order: PRE, ARCH, PLAN, MATRIX, REGISTER. Slots ARCH (HOLD/WRITE) and RENDER (YES/NO).
  - No network imports (0) and no `.env` open.
- **D-lines (edits). None moves a line. Every append goes after the last line.**
  - D1, 02:613: L613X is appended at the end of the line. It names C-193's point "which design document his message thanks" (the coordinator's reading, quoted). It also quotes the whole pre-12-06 line in a code span (I-1, I-4).
  - D2, 03:247: E31B is inserted after the 12-06 passage. It says the class 3 example W17 is DEV-14, approved under C-191 (I-2).
  - D3, matrix:118: the cell is set to `ruled: C-143 answer 8`.
  - D4, matrix:258: the cell is set to `ruled (C-143 answer 8)`. The approval date `2026-11-30 (C-143)` is kept (I-3, the status word settled).
  - D5, matrix:280: the counts change from ruled 12/in part 2/open 9 to 13/1/9. The tool recounts them by the program's rule.
  - D6, matrix section 6 `## 6. Amendments` (MX6): it quotes both earlier cells whole. The tool refuses a `set` whose old cell is not quoted.
  - D7, register:33: `02:81` becomes `02:82` three times, plus a `## Correction, <date> (documents pass)` section (REGC).
  - D8, change logs: CL02B is appended to 02 and CL03B to 03.
- Diffs:
  - 02: `613c613 1459a1460,1461`
  - 03: `247c247 926a927,928`
  - matrix: `118c118 258c258 280c280,284`
  - register: `33c33 82a83,86`
- **Renderproof:** both pinned Markdown files give back the live Word (8 of 8 parts equal), the live HTML (33a43f9d / 16dab92f), and the live PDF (same text, pages 136 and 82, same bytes).
  - New renders: 02 is 136 pages and 03 is 82 pages. All 4 needles are new in both the Word and the PDF.
  - LOOK: 02 p65 and 03 p19 are readable and nothing is cut off.
- **Prototypes:**
  - proto-final ran every command with rc 0. MANIFEST `34a38a15...`. The project's `check_matrix` on its matrix reads 0 problems.
  - proto-hold: write refused ("slot ARCH is HOLD").
  - proto-nono: Markdown only, 4 `.pre-1206b` copies.
  - proto-moved: a changed register made `check` and `write PRE` STOP ("live file moved").
  - Out-of-order writes and second writes were refused. No Chrome process was left running.
- **Disjointness:** `<d>disjoint2706b.py`, a copy of the sweep's tool with DOCSD2 set to THE PARTITION, X293's form files added read-only and TMO/TICKS given their real files:
  - It printed `pairs 138 overlapping 0`, empty sets 0, named files missing from the tree 0, and item files 22 of 22.
  - All 10 controls printed True, including the planted form `.pre-1206` file and the `.pre-1206b`-only suffix.
- Names: 0 `Kam`, `Kamil`, `Kreiser` (underscore-aware, each control fired) and 0 card ids in the kit.

## Stamp checklist item 13 (each pair checked: a rule that bans a shape, or a frozen tool rule, set against the D-lines and the landed form files)
1. text_rules (printable ASCII, no `|`, one line, one date fill) vs the six texts: pass (frozen_check, selftest cases 8 and 9 fire).
2. scan_line (project scan_record plus B-number, card id, IPv4 and seat words) vs the six texts, the two headings, and OLD613 quoted inside L613X: 0 problems (`FB:417` is not a B-number, by the look-behind). Controls fire (cases 27 to 30).
3. Matrix section 1 disposition closed list vs the **landed form** line 118: **VIOLATED** (X293's M118T). It is fixed by D3. D3 itself complies.
4. The matrix program's STAT_RE and approval-date rule vs the **landed form** line 258: **VIOLATED**. It is fixed by D4. D4 complies, date kept.
5. Matrix "This file is ASCII only" vs D3 to D6: complies.
6. **Exemption, written into the kit:** the form's rule is that each changed cell keeps its earlier words. D3 and D4 drop words, which conflicts with that rule. Those words are quoted whole in section 6, and the tool enforces this.
7. **Exemption, written into the kit (REGC and Q5):** the register's frame says "a line with a citation is read at that line", against its pinned SOURCES. D7 cites live 02 against the pin. REGC states both frames.
8. The register header says "APPROVED is not on the list" vs D7: D7 does not touch the status cell. Rows using APPROVED came before this kit; this is a sibling.
9. The form's "no line moves" rule vs D1 to D8: complies (the diffs above). The real diff merges 280's change with the append (`280c280,284`); the tool expects that.
10. The form's rule that non-ASCII on 03:247 is kept vs D2: 6 bytes kept (case 35). This also corrects the form's "one byte" (I-5).
11. DRAFTER_RULES 7 (no name or card id) vs the kit: 0, controls fire.
12. stamp_check MATCH vs every literal: 83 of 83 measured.

## Questions (7, of which Q1 to Q4 are STOP-class; every default is already assumed)
- Q1 (scope). Default: item 378 plus the fifth place. Alternative: drop the fifth place, which means re-freezing MX6 and the tool.
- Q2 (line 613). Default: append and quote the whole earlier line in a code span. Alternative: rewrite the line.
- Q3 (Word/PDF). Default: RENDER YES.
- Q4 (matrix). Default: DR-12 becomes `ruled (C-143 answer 8)` with the counts recounted, row 97 goes back on its closed list, and the words move to section 6. Alternatives: A leaves row 97 as it is (1 problem left); B keeps `ruled in part`.
- Q5 (register). Default: all three `02:81` change, plus the Correction section. Alternative: change only the requirement-row cell.
- Q6 (names): X302, b2706b-x302, `.pre-1206b`.
- Q7 (window): READY by Step 0 + 60 minutes, HARD STOP at Step 0 + 90.

## For records (R428 or the next pass) and for Tuesday
- Tick item 378 when the seat's READY lands. The C-entry should name the fifth place.
- Tuesday: the OXPD2-55 attachment of the new 02 and 03 Word and PDF.
- SIBLINGS, not edited:
  - The register's other citations of 02 are against its pin.
  - Matrix line 273 still names build_records.py.
  - The register's header rule on APPROVED.
  - DEV-22 to DEV-24 on 03:247.

## UNMEASURED
- The seat's Word and PDF sha256 (zip and creation stamps change between runs; bytes and pages held across 3 prototype runs).
- Rulings after 10:21 (the RULINGS-NEW slot).
- Whether R428 is live at launch (REFUSE 3 bars an OXPd records pane).

## Fences and disclosures
- Writes: this report, the kit and its `.measured` in Tuesday's briefs, and scratch `<d>` only. Nothing in the project, in Jira or on GitHub. No mail, board or decision_queue.
- Reads outside the scratch: OXPd's files (with `cat >`), Tuesday's B2692 VERDICT, X293's lane files (copied), and two Jira GETs.
- **One slip:** I ran the proto-final tool copy once without `B2706B_PROTO` (`write PRE`). It pointed at the real project and crashed reading the absent kit copy (FileNotFoundError) before any write.
  - Checked afterwards: lane absent (0), `.pre-1206b` 0, Briefs B2706|X302 0, and the pins unchanged (02 db40b46d, register 760c55c9).
- Hooks refused two calls (one `cd`, one unquoted `====`). Neither ran.
