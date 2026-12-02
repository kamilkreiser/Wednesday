# VERDICT: G2 gate B2469 on seat X190 (OXPD2-67, Panel_Screens_v2), round 1 of 2

Reviewer: independent, read-only (re-run after the first run was stopped). Clock: this review started 15:46:48 AEDT and the last check ran 15:50:12 AEDT on Wed 2 Dec 2026 (each printed by `date`). Model: claude-opus-5-5 (the commission named Sonnet as the tier model, but this run had Opus).
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s362/d2469b/run3/` (a new subfolder. The parent `d2469b/` already held files from 15:39 to 15:41 left by the earlier run. I ran none of them and opened none of them).
Object: the placed folder `<project>/1_Project_Definition/Panel_Screens_v2/` (587 files), copied whole to `run3/copy/` with `cp -R`. Every check below ran on that copy. At the end, `diff -r` of the copy against the placed folder returned rc 0, so the copy was identical.

## Manifest and identity
- READY.manifest sha256 = `c20240eb9f66dd309676b8dbeee2fb2198db573cfb69746da0770f66ff19bd9b`. Its first 40 hex characters (`c20240eb...`) match the READY line.
- The manifest has 587 file rows. `shasum -a 256 -c --quiet` over all 587 rows returned rc 0 with no failures. The placed folder also holds 587 files. The 8 summary lines say: limits hits 0, pairs 89 fail 0, controls 22 of 22, targets under44 0 of 2399, tok offsystem 0 exceptions 399, clip 0 overlap 0, pages 268 png 268, pdf 4 files 239 pages.

## Q1: re-run of the kit's checks (on the copy, each with its controls)
| check | result | positive / negative control |
|---|---|---|
| L | `limits_check: files 273, hits 0`, rc 0; `find prototype -type f` = 273 | control: `rgba(` and `transparent` planted in a scratch ps.css gave `hits 2` |
| C | `contrast_check: pairs 89, fail 0, errors 0` | control: a planted text rule with no usable bg comment gave `errors 1` |
| T | tools/*.py: `cmp` equal to the EDS v1 tools; sha256 26df93b0, 95e219de, 840479fc = SOURCES rows 10 to 12 | - |
| DS | ds.css and rs.css: `cmp` equal to the placed EDS v1 and Real_Size copies; sha256 ace1afaa, fbad57ac = rows 13 and 14 | own program `prog/stat.py`: planted `.btn {}`, `.ps-x .btn {height:30px}` and `#ps-id` each refused |
| TOK-T | ps.css (584 bytes, 6 rules: `.ps-drw` and `.ps-di` plus the p-c and p-l variants). Colours: `#FFFFFF` only, which is one of the nine (the nine were read by program from ds.css). No font-size. Every padding (8, 4, 12, 8, 4, 10) is in the 15-value spacing set read by program. Hits 0 | planted `font-size:15px`, `#123456` and `padding:15px` each refused |
| TOK-L (extra) | bottom 40, width 360 / 300 (p-c) / 520 (p-l): each is a value ds.css/rs.css takes for the same property under the same profile | planted `width:223px` refused |
| CNT | prototype pages 58/70/70/70 = 268. Per resolution the ids equal THE SCREEN LIST exactly: no id missing, no extra id. Compact lacks exactly O2, O11, S6 and M1 to M9. The 4 H3 variants and 14 states are at every resolution. screens.tsv has 268 rows and its page set equals the files. PNGs are 58/70/70/70 | control run on a 3-page scratch tree printed its own count (3) |
| H3F / NOPK / NOQR | 0 iframe/frame/frameset/object/embed/canvas/img tags on all 268 pages. "passkey" appears 0 times on every H1 page. Each H3 hand-off page holds the "Microsoft's own page opens here ..." sentence exactly once. T4, M4, M5 and C7 each hold "Not in the first release (C-143 answer" exactly once | planted `<iframe>` in H3 and in H1 and the word `Passkey` in H1 were each caught |
| PNG | 268 PNGs. Each IHDR matches the page's resolution, colour type is 0 or 2, and there is no tRNS chunk | a 480x272 PNG in place of an 800x600 one was refused |
| D-1 | THE LABEL appears exactly once on each of the 268 pages. FOR-KAM.md reads 0 | a page with the label altered read 0 and was refused |
| D-5 | In 01_Panel_Screens_v2.md and FOR-KAM.md, every hit for approved/approve/measured on/deployed/built/sent is a negation, quoted source text, or the coordinator's reading (section 1, line 21). Across the page text, every hit is a negation ("nothing here is measured on a device", "the job is not sent") or "as sent" for print settings. The BLUF and FOR-KAM minima equal `mintext.txt` | read by eye, line by line |

TOK-C, TT, CLIP and OVERLAP need Chrome and were NOT re-run (Q1 does not list them). I took their values from the seat's evidence only: TT smallest per resolution 44/44/44/48 px, read from `targets.txt` by program.

## Q2: PDFs
- Ruler proof with c4_pdf.py: copied to `run3/prog/`, `cmp` equal, sha256 622bc174, read whole before running. Its input files were made with `pdftotext -bbox` and `pdfimages -list`.
  - 480 x 272: H 59, V 58, bad 0; images 58, ppi bad 0.
  - 800 x 600: H 71, V 70, bad 0; images 70, ppi bad 0.
  - 1024 x 768: H 71, V 70, bad 0; images 70, ppi bad 0.
  - 1280 x 800: H 71, V 70, bad 0; images 70, ppi bad 0.
  - On every PDF both controls failed as they should: the label shifted by 1.5 pt gave a span of 284.953 pt (fail), and the 2 per cent wide image gave 122.55 ppi (outside 1 ppi).
- Producer `Skia/PDF m158` on all four. Pages: 22, 72, 72, 73. Every page is A4 portrait except the 1280 PDF, whose 73 pages are all landscape. Bytes: 2925632, 6801451, 7047820, 7866569, which match FOR-KAM.
- Text checks with `pdftotext` and whitespace collapsed:
  - "real size", "Actual size", "UNMEASURED", `<W> x <H>` and THE LABEL are each 1 or more in every PDF.
  - `zzqxnonexist` 0, `Alex` 0, `passkey` 0.
- LOOKED at 12 rendered pages (`pdftoppm -r 70`, in `run3/look/`):
  - 480 p3 (H1, H2, H3): badge card first, "Sign in with Microsoft" beneath, no QR on Compact. H3 shows the labelled "not drawn" panel and Continue to Microsoft. Rulers are left-aligned, 0 to 100.
  - 480 p20 (ST-08, ST-09, ST-10): Warning/Error badges and the four declarations, with Cancel and an action in the footer.
  - 800 p14 (O1): list view, Print on each file row, Scan to this folder, the native bar reserve labelled UNMEASURED.
  - 800 p39 (M3): To / Subject / "Message (plain text, C-143 answer 11)", Attachments, Send.
  - 1024 p3 (H1): two badge cards first, other ways beneath, a labelled QR reserve that states it draws no code.
  - 1024 p5 (H3): the hand-off page with the labelled empty panel, no frame and no Microsoft UI.
  - 1024 p9 (H3-d): "Blocked by Conditional Access" on the status template.
  - 1280 p1 (cover): BLUF, the label and a 100 mm ruler.
  - 1280 p6 (H3): as at 1024.
  - 1280 p15 (O1): list with the expanded preview beside it, plus two extra columns.
  - 1280 p60 (ST-01): Loading.
  - 1280 p2: the page list.
  - Also the 480 x 272 contact sheet, all 58 thumbnails.
  - I saw no clipped control, no overlapping control and no text running out of its box. This was by eye at 70 dpi, not a measurement.

## Q3: traceability (section 6)
- Checked by program over all 52 rows. Each row names a v1 mock that exists (the mocks folder holds 52 files). Its INDEX.md line holds that id, and its matrix line holds that id (the matrix's id column is the "source id").
- Each P0, P0/P1 and P1 row quotes a span of 20 characters or more. Each span was found within FB:line plus or minus 1, after normalisation. The 4 P2 rows quote nothing, as allowed. Result: bad 0.
- Spot-checked 10 by eye at source (index line, matrix line and FB line printed): H1 (7/58/FB:119), H5 (11/65/131), O1 (14/68/153), O6 (19/73/168), O12 (25/79/186), S4 (29/84/207), T3 (34/89/222), M3 (39/97/248), U2 (47/109/284), C9 (58/120/317). All 10 are consistent.

## Q4: FOR-KAM.md
- 30 lines; the title line is exact.
- Sizes: 480 44 px = 8.71 mm / 14 px = 2.77 mm; 800 44 = 8.94 / 14 = 2.84; 1024 44 = 6.99 / 14 = 2.22; 1280 48 = 8.16 / 14 = 2.38. These equal `mintext.txt`, and the minimum per resolution in `targets.txt` (44, 44, 44, 48).
- It names Gate B, the sizing method, the four P2 screens, the UNMEASURED assumptions and the 8 open points (see Minor F2 on the five classes).

## Q5: imitation, names, client or tenant
- No page draws a Microsoft page or a frame of one. H3 shows only the labelled empty panel. The headers name the product's own app modules (OneDrive, SharePoint, Teams, Mailflow, Universal Print) on the design system's own components; that is not Microsoft's interface.
- The user is "Test User" / "TU". `alex` was found nowhere.
- No client or tenant name: a grep for datasec, secuura, contoso, fabrikam, onmicrosoft, tenant and `@` found 0 pages.
- "Project Meridian" (a team name, T1 to T5, 19 pages) is synthetic data carried over from the v1 mocks (T1 to T5): Info.
- "HP" appears only in the furniture captions, as a source citation (HP qualification groups, HP look-and-feel guide).

## Findings
- **Blocker: none. Major: none.**
- **Minor F1: screens.tsv's `target_min_px` and `text_min_px` columns are swapped in all 268 rows.**
  - FOUND: by awk. Every row has target = 14 or 16 and text = 44 or 48; for example the H1 Compact row reads `target_min_px 16, text_min_px 44.0`.
  - TESTED: all 268 rows (`uniq -c`: 1024 70 rows at 14/44.0, 1280 70 at 14/48.0, etc.). NOT tested: which generator line causes it.
  - HOW: the values are cross-read against `targets.txt` (smallest 44/48) and `mintext.txt` (14). The negative case: no row holds a target value of 44 or more in the target column.
  - Effect: a reader of the page table would think every target is 14 px. FOR-KAM, the document and the PDFs are correct.
- **Minor F2: FOR-KAM's "Open points" line names "14 px type on Large" but not the five classes.**
  - FOUND: FOR-KAM line 28 lists the point generically. Section 11 point 2 of the document names all five classes (`.ty`, `.nat`, `.tt`, `.tag`, `.dk`) with the v1.1 addendum recommendation, as ANSWER-1 asked.
  - TESTED: FOR-KAM was read whole.
  - HOW: read by eye, `cat -n` of all 30 lines; no class name appears. Positive control: the document's line 275 holds all five.
- **Info F3: the millimetre value of 44 px at 1024 x 768 is printed two ways.**
  - FOUND: relative_mm.tsv and document lines 91 and 274 give 6.98 mm. The BLUF, section 5 line 126, FOR-KAM and targets.txt give 6.99 mm. The exact value is 6.985, so this is a rounding-rule difference.
  - TESTED: python print `6.985 6.98`.
- **Info F4: the B2443 F-X2 pattern recurs in the evidence, not in the document.**
  - FOUND: `evidence/contrast.txt` has a pair label that carries the ps.css header comment (`PAIR control /* ps.css - ... */ .ps-drw ...`).
  - The document prints no pair table, so it is evidence-only.
  - Also, `.ps-drw` sets `background-color:#FFFFFF` with `/* nontext bg:#475569 */`, so the checker scored white on slate (7.58). This is plausible for the drawer edge.
- **Info F5: "Project Meridian" is a synthetic team name carried over from the v1 mocks.** It is not a person or a client. The product owner may prefer a role-like name.
- **Info F6: the ANSWER-1 judgement holds.** Widening EXC to five classes on `p-l` only, with ds.css untouched (byte-equal as proven above) and MT still reporting 14 px on Large, is consistent with DESIGN RULES 1 and with the approved v1.0. The open point is carried in section 11 point 2.

## Fit to send
Yes for the material the product owner reads (FOR-KAM.md, the four PDFs, the contact sheets, the document): its claims, sizes, negations and traces hold. Before or alongside sending, the coordinator should note F1. The page table should not be cited for sizes until a follow-up pass corrects it; the placed folder is not edited after placing.

## Process notes (this reviewer)
- Chrome was NOT used in this run. The PDFs were checked with poppler tools only.
- `pgrep -f -- '--user-data-dir=/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s362/d2469b/run3/chrome-profile'` printed nothing (rc 1), and the profile folder is empty. No Chrome process was touched.
- Deviation: one Bash call ran `cd` inside a subshell for `shasum -c` over the manifest. It was read-only.
- Nothing was written to the project, Jira, GitHub or mail.

GATE B2469: GO WITH FINDINGS @ c20240e
