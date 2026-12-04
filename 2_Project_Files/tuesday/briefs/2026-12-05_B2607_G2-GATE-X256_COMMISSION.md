# COMMISSION B2607 (Tuesday s394, 2026-12-05, written after X256's READY `5368bd47d00fad26833a5d5778360eafbc23b175` at 03:33:49): G2 gate of OXPd seat X256 (documents: owed 92, 273, 282; kit B2605D), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`). Row G2 (`fleet/specs/model-routing.md`), the kit's own FOR TUESDAY: documents and design folders at the project root, NOT in the repository; no product code. The verdict form is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2599_verify/VERDICT.md` (read it for the form only).

**Limits** (as commission B2603's, `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2603_G2-GATE-X249_COMMISSION.md` section Limits, token for token, with these changes): your copy folder is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s394/d2607/`; no tarball is needed (nothing of this lane is in git); the seat's lane `<project>/.tools/b2605d-x256/` and the folders it placed are READ-ONLY to you (copy what you run Python over into your folder first). No Chrome, no pandoc run of your own unless on a copy in your folder.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2607_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2607-X256: <GO|GO WITH FINDINGS|NO GO>`.

## Read whole
- The kit, stamped: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2605D_SEAT-X256_oxpd2-documents-282-273-92.md` (all of it; the Stamp's S4 for Q-D3).
- Tuesday's ANSWER-1 to this seat: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2605D_ANSWER-1_X256_a-chk-count.md` (A-CHK is 11 `CHECK PASS` lines plus the summary line; the kit's "12" was the kit's error). Do NOT grade the 11 as a defect; DO check the 11 lines are all PASS and the summary reads 0 failed.
- STATUS: `<project>/1_Project_Definition/Briefs/2026-12-05_B2605D_X256_STATUS.md` (READY; DEVIATIONS; NOT RUN; FOR RECORDS; FOR TUESDAY).
- The manifest `<project>/.tools/b2605d-x256/READY.manifest`: Tuesday read its sha256 starting `5368bd47d00fad26833a5d5778360eafbc23b175` (= the READY); re-check every file hash line against the file on disk.

## The ask (the kit's G2 brief, plus Tuesday's)
1. The manifest: every listed file's sha256 equals the file on disk; no file in the two new folders is missing from it, none is listed that is absent.
2. A-CHK and its controls (re-run `check` and `control` of the seat's tool on a COPY in your folder; print both).
3. The 05 diff: are the three dated updates (A1, A2, A4) true to C-190 and C-231 as written in `<project>/1_Project_Definition/CLARIFICATIONS.md` (read those two entries at source); does the A4 update keep the no-wipe point as a relayed reading, not a claim.
4. Part C: D-DOC diff, C-PAGE, TT, P, FONTS, COLOURS and the four looked pages, as the kit defines them. FONTS: the v1.1 PDF's text is in HP Forma and the panels' own font rule is unchanged (style guide :148; the product owner has an OPEN card on the panel font, `datasec-oxpd-panel-font-1205`: no panel font change belongs in this lane).
5. That no byte of the three earlier folders changed (`Panel_Screens_v2/`, `Embedded_Design_System_v1/`, `Embedded_Design_System_v1_Real_Size/`, and any other the kit names): compare against the kit's recorded hashes or a manifest of them.
6. Anything in the new folders that names a real person, a B-number, a seat id, a secret or a credential (underscore-aware scans, with planted controls that fire).
7. Is every line of the seat's FOR RECORDS true of what is on disk (a records pass will tick 92, 273, 282 from it).

Grade each finding Blocker / Major / Minor / Info with its evidence line. A NO GO means a fix round; say exactly what the round must change.
