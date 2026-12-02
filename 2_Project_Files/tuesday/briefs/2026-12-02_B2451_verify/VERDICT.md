# VERDICT B2451: G2 review of OXPd seat X189 (OXPD2-68, design system at real size), round 1 of 2

Reviewer: independent, read-only, Opus. Clock at writing: 2026-12-02 13:18:15 AEDT (printed by `date` into clock.txt here).
READY line read: `READY B2447: 2e73f69133020af104f9bcc95c5ba41cb19f61b0 | ...`; `shasum -a 256` of `.tools/b2447-x189/READY.manifest` = `2e73f69133020af104f9bcc95c5ba41cb19f61b0b3e700ef404704f83260b946` (prefix equal).
Read whole: the commission B2451, kit B2447 (lines 1-192), ANSWER-1, X189 STATUS (186 lines), the placed `01_Real_Size_Profiles.md` and `FOR-KAM.md`, `rs.css`, `profiles.tsv`.
Nothing written outside this folder. No `cd`, no web, no device, no Azure, no Jira request, nothing under Source_Documents/, 3_Access_Keys/ or 4_Credentials/ opened.
Scratch and programs in this folder: c1_manifest, c2_rs, c3_res, c4_pdf, c5_quotes, c6_jira (.py and .txt), pdfinfo.txt, pdfimages.txt, bbox.html, pdf.txt, render_p*.png.

## Commission items

1. Manifest. PASS. X189: 74 rows, 74 sha256 EQUAL to the placed files, 74 files on disk, no extra file. X187: 37 rows, 37 EQUAL, 37 on disk.
   HOW: `python3 -I -B c1_manifest.py`. Positive: the real run. Negative: one hash forced wrong (FOR-KAM.md) reads 73 of 74 and names the file.
2. Design unchanged. PASS. `cmp` of prototype/ds.css against X187's ds.css: rc 0 (negative: rs.css against ds.css rc 1). rs.css: 84 rules, every comma part starts `.p-h ` or `.rs-`. No rule touching `.btn .hb .fld .row .tile .cb .sw .chk` sets font-size, height, min-height, width, min-width, padding or line-height. rs.css colours #0D293C and #FFFFFF, both among ds.css's 9. RT: 66 tick rules, each `left` = round(k x 10 x ppi / 25.4); tick counts 10/17/17/22 = floor(panel mm / 10) + 1.
   HOW: `c2_rs.py`. Negatives fired: planted `.btn { }` refused (SEL); planted `.p-h .btn { height: 30px }` refused (CTRLSIZE); one tick +5 px refused.
   NOT TESTED: whether a `.p-h` layout rule (row reveal `.r-l6`, column widths) changes a control's size through layout. The rendered pages and TT show 44 px minimum held.
3. Arithmetic. PASS. 10 data rows (4 redrawn), as ANSWER-1 allows. ppi, mm_per_px, panel_mm_w/h and target44_mm recomputed from px and diagonal, each EQUAL at its rounding. The 3 C2 rows are UNMEASURED in every computed cell, as ANSWER-1 says. Every `*_source` reference (22) was re-read at its line and holds its resolution (C1:293-299, B1:140-146, REPORT.md:4, C2:134).
   HOW: `c3_res.py`. Negatives fired: ppi +1 refused; the 800x600 diagonal_source moved to C1:297 refused.
4. Real size. PASS. pdfinfo: 36 pages, Producer Skia/PDF m158, 27 A4 portrait plus 9 A4 landscape (pages 28-36 = every 1280 x 800 page). `pdfimages -list`: 39 images (12 at 480x272, 9 each at the other three). Each x-ppi and y-ppi is 128/125/160/149, within 1 of 128.305/125/160/149.449.
   `pdftotext -bbox`: 39 horizontal rulers, each 0-to-100 span 283.453 pt (want 283.465 +-0.5); 39 vertical rulers, each 0-to-50 span 141.750 pt (want 141.732 +-0.5); 31 pages carry rulers. Text needles present (real size 3, Actual size 33, UNMEASURED 12, LABEL 39, the four resolutions 15 to 23 each); zzqxnonexist 0.
   HOW: `c4_pdf.py` (my own parser: a ruler zero needs its own `10` label 28.35 pt away, so the "0 to 100 mm" note line is not a false ruler). Negatives: a `100` label shifted 1.5 pt (centred-label error) fails; a 2 per cent wider image gives 122.5 ppi, outside 1.
   Looked at, `pdftoppm -png -r 60`: page 1, and real-size pages 7 (480x272 sheet frames 3-5), 19 (1024x768 O1), 21 and 22 (1024x768 sheet), 33 (1280x800 landscape tiles).
   What I saw: rulers left-aligned, 0 at the panel's left edge; captions carry the LABEL; no clipped panel; no control overlap; 7 rows at 1024x768 as section 7 says. Page 1's 17-column table is crushed (see Minor 2).
   NOT TESTED: a printed sheet with a real ruler.
5. Words. PASS. Each hit was read:
   - `approved` / `approval`: in negations or "approval point B stays open".
   - `measured on`: only inside the LABEL.
   - `deployed`: only inside the quoted email.
   - `sent`: only in X187's "the job is not sent".
   - `market share` / `installed-base`: only in "No source gives a market share or an installed-base count" and FB:109's quote.
   - `most popular`: only in the email and in section 11's paraphrase of his ask.
   No `built` claim. The ban-list names (scanner b1785 NAMES plus tuesday) read 0 in every text file and in the PDF text. Positive: `kam` reads 4 in the kit.
   The email is cited as "the product owner's email of 2026-12-02". Its quote equals the kit's AUTHORITY quote, double space included. Every text file is ASCII (25 files; control: the feedback has 512 bytes above 126).
   Quote rule: each of sections 3 to 7 holds a quote found in FB, B1, C1 or CLARIFICATIONS after normalisation. Control span: found in none.
6. Jira. PASS on the saved read-back; the live GET was NOT RUN. No Jira login exists in this environment (0 JIRA variables), and the only login is in the project's 4_Credentials/.env, which this commission fences, so I skipped the live read as the commission says.
   Instead: J-68R was parsed from kit B2447 (1533 chars, 5 lines, sha256 59df2ae4..., equal to the FROZEN TABLE) and filled by me with WRITE-DATE 2026-12-02, PAGES 36 (pdfinfo of the placed PDF) and PAIRS 88 (evidence/contrast.txt). Result: 1515 chars, sha256 81cc4f29..., no `<<` left.
   That text is EQUAL, paragraph by paragraph (5 of 5), to the ADF of the seat's saved read-back `.tools/b2447-x189/jira/readback.json` (code 200, id 41632, created 2026-12-02T13:10:18+11:00). It also equals the seat's J-68R-filled.txt. Negative: PAIRS 87 is unequal.
   Pre-post comments: total 1, [41626]. After: status Backlog.
   NOT TESTED: that the live comment 41632 still holds this text now.

## Findings

Blocker: none. Major: none.

Minor 1: P's look at three real-size pages was short by one.
- FOUND: the kit (P) asks for page 1 plus three real-size pages. STATUS names 1, 3, 14 and 36, but page 3 is a document page (sections 3 to 6), so the seat looked at two real-size pages.
- TESTED: the STATUS text, and page 3's bbox text has no ruler (my c4 lists ruler pages 6-36 only). Mitigated: I looked at five real-size pages and saw no defect.
- HOW: c4_pdf.txt (pages with rulers start at 6). Positive: page 14 is listed. Negative: page 3 is absent.

Minor 2: the PDF's resolution table on page 1 is hard to read.
- FOUND: section 3's 17-column table renders on A4 portrait with cells wrapped to 6-8 characters ("resoluti on", source cells split across 5 lines). The kit asked for the table (it is met), but the product owner already has this PDF.
- TESTED: looked at page 1 at 60 dpi; pages 2-5 not looked at.
- HOW: render_p1-01.png. Positive: the table is present. Negative control: n/a (a by-eye finding).
- Follow-up: a narrower table (resolution, diagonal, ppi, mm, groups) in the PDF, with the full tsv as a link.

Minor 3: the BLUF understates the smallest text.
- FOUND: the BLUF (doc line 4) and FOR-KAM give the smallest text as body 16 px = 2.54 mm at 1024 x 768. Section 5's own table shows metadata text 14 px = 2.22 mm there. The kit's BLUF asks for "the smallest physical target and text".
- TESTED: section 5 values recomputed (px x 25.4 / ppi) against X187's section 4/5 tokens (header 44/56/64, title 24/26/28, body 16/16/18, metadata 14/14/16, primary 48/52/56, row 56/60/64): all equal.
- HOW: the doc's lines 4 and 83, and X187 doc lines 156, 158. Negative: no section 5 cell disagrees.

Minor 4: process deviations the kit did not allow (all self-declared in STATUS Deviations).
- (a) The seat changed two rules of its own P check program during Step 3, before PASS. The kit says fix your own layout or text, "never a check".
- (b) Many chained Bash calls, against "one simple command per call".
- (c) WRITE-DATE was filled by time.strftime, not `date +%Y-%m-%d`.
- (d) The lsof writer check had no positive control.
- (e) One stray read of a non-existent `.tools/b2147-x159/README`.
- TESTED: (a) independently. My own ruler parser reproduces 39+39 spans in band, with its own centred-label control firing, so the result does not rest on the amended rule. (b) to (e) are not re-testable after the fact; the value of (c) is correct (2026-12-02 equals the readback's created date).
- HOW: STATUS Deviations; c4_pdf.txt; c6_jira.txt.

Info 1: the live Jira GET was skipped (see item 6). The comparison rests on the seat's saved read-back.

Info 2: the panels carry the synthetic user "Alex Test" (initials "AT" on Compact). This is inherited from X187's generator, unchanged, so not this seat's choice. It is a person-like name under the kit's "no person's name" hold, and the scanner ban-list does not catch it.

Info 3: two citation details.
- profiles.tsv cites `REPORT.md:4` by basename. It resolves to the coordinator's v1 report (row 3), and the line holds 800 x 600.
- Section 9 prints doubled prefixes ("T: T: tools", "TT control: TT control:").
- STATUS gives the 4b clock as 13:11:40, while the POST and created time are 13:10:18. This is the line-write time, not a contradiction of substance.

Info 4: the STATUS section order begins with Step 0 and not with Questions, BLUF as the kit lists.

Info 5: files in 1_Project_Definition newer than the kit copy, outside the Real_Size folder, belong to other seats: CLARIFICATIONS.md, Registers/DEVIATION-REGISTER_DRAFT.md and Design/03 are R382's lane, and the other Briefs STATUS files are X183 to X186's. Nothing ties them to X189, but I did not check authorship beyond the partition. `.tools/b2438-x187/` has no file newer than the kit copy.

Missing from the kit's asks: none, beyond Minor 1 (one real-size page short in the seat's own look).
Beyond the kit's allowance: Minor 4 (a) to (e) only. Every write found is inside the owned set: the folder, .tools/b2447-x189/, Briefs/ kit copy and STATUS, and one Jira comment.

Summary: every commission check passes by program with its controls firing. Three Minor findings concern presentation and process, one concerns self-amended check rules (mitigated by independent reproduction), and nothing needs a recall.

GATE B2451: GO WITH FINDINGS @ 2e73f69
