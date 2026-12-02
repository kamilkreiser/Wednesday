# COMMISSION B2451 (Tuesday s361, 2026-12-02): G2 review of OXPd seat X189 (OXPD2-68, the design system at real panel sizes)

**You are an independent, READ-ONLY reviewer.** Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2451_verify/` (make it). Write `VERDICT.md` there, plus your scratch. Its LAST line is exactly `GATE B2451: <GO|GO WITH FINDINGS|NO GO> @ <first 7 hex of the READY manifest sha>`.

Fences:
- No write in the project folder, on GitHub or on Jira (GETs only).
- No `cd`. Quote every path (it holds a `!`).
- Never read `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/`. Every recursive search under the project carries `--exclude-dir=Source_Documents --exclude-dir=3_Access_Keys --exclude-dir=4_Credentials`.
- No web read. No device, no Azure.

Every finding carries FOUND, TESTED (its scope, and what you did NOT test) and HOW (the command, a positive control and a negative control). Severity is Blocker, Major, Minor or Info. Time box: about 45 minutes. Model: Opus. Tier G2 (docs, spec, a prototype; nothing built or deployed). Round 1 of 2.

## What it is
- The kit, which is the acceptance. Read it whole, with its answer file:
  - `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2447_SEAT-X189_oxpd2-68-real-size-profiles.md`
  - `..._B2447_ANSWER-1_x189-ten-rows-and-tsv-scan.md` (10 tsv rows; the S check per cell).
- The seat's STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-02_B2447_X189_STATUS.md`. Its last line is `READY B2447: 2e73f691...`. Its manifest is `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2447-x189/READY.manifest`.
- The placed folder: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Embedded_Design_System_v1_Real_Size/`.
- The Jira comment: 41632 on OXPD2-68. Read it with a GET only, using the project's login in-process by name. If you cannot read it without opening `4_Credentials/`, say so and skip it.
- X187's folder `Embedded_Design_System_v1/` and its manifest `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2438-x187/READY.manifest`.
- The PDF has already gone to the product owner. Your findings feed a follow-up round, not a recall.

## What you do
1. The manifest: every line's sha256 is equal to the placed file. X187's folder is unchanged against ITS manifest (37 of 37).
2. The design is unchanged: `prototype/ds.css` is byte-equal to X187's. Every `rs.css` selector starts `.p-h ` or `.rs-`. No `rs.css` rule resizes a control.
3. The arithmetic: recompute every ppi, mm-per-px, panel mm and 44-px mm of `profiles.tsv` from px and diagonal. Each `*_source` cell must point at a line that holds its resolution.
4. The real size: read `pdfimages -list` of the PDF. Each panel image's ppi must be within 1 of its resolution's. Read one ruler's 0-100 span by `pdftotext -bbox`. Render page 1 and three real-size pages (`pdftoppm -png -r 60` into your scratch) and LOOK at them.
5. The words: no sentence claims anything approved, measured on a device, built or sent. No market-share claim. The product owner's email is cited, never his name.
6. The Jira comment equals J-68R filled.

Name anything the seat did that its kit did not allow, and anything the kit asked for that is missing.
