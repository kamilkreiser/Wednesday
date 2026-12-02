# VERDICT B2443: G2 review of X187 and R379 (read-only; scratch scripts and GET answers in this folder)

Method: Python and shell over the placed files; Jira by GET only, login read in-process from the project's .env by name (never printed); nothing written outside this folder; no Source_Documents, 3_Access_Keys or 4_Credentials entry opened (the one .env read excepted).

## X187 (OXPD2-68)

Checked and held:
- Folder: all files of THE DELIVERABLE present; no extra file; text files ASCII (0 bytes above 126 in the document and FOR-KAM.md); FOR-KAM.md 24 lines, title exact, no person's name.
- 14 headings of THE DOCUMENT present once, in order (heading list by grep).
- Sections 3 to 5: 120 table rows; every non-header row has DS-/PF- and FB:. Three rows picked and read against feedback_v1.1.txt: screen title 24/26/28 (FB:63-64, range 24-28), primary action 48/52/56 (FB:75-76, range 48-56), file row/gap 56/60/64 and 8/10/12 (FB:77-78): all TRUE; nine colour rows FB:41-56 TRUE.
- Quotes: 32 double-quoted spans of 20+ characters; every one found (after normalisation) in the feedback text or C-142/C-143, except the product owner's note quoted in section 1 (from the ruling, which the kit itself quotes; not in either source file) and one regex artefact. Each of sections 3 to 11 holds at least 1.
- No sentence claims approval, a device measurement, a build or a send (grep of approved/measured/built/sent read line by line; all are negations, UNMEASURED marks or quoted feedback).
- states.html: 14 names each present (case-blind); each with the four FB:344 declarations and a tag word. Label: exactly 1 per prototype page (8 of 8), 0 in FOR-KAM.md.
- ds.css: exactly the nine colours (counts per value printed), no other hex; no transparent/rgba/gradient/inline style/svg/xmlns in any page. Action blue on selected 4.47 appears only as a 3:1 non-text pair (.tile-bar); no colour was changed to pass a pair.
- Re-run on the placed folder: 3 tools cmp-equal to the drafter's copies; limits_check: files 10, hits 0 (10 = find count); contrast_check: pairs 87, fail 0, errors 0 (identical to evidence/contrast.txt but for its two header/exit lines); controls: 22 planted, 22 fired.
- Rendered PNGs read: o1-standard.png and compact.png (also eight PNGs exist): no clipped or overlapping control seen; native bar reserve labelled UNMEASURED.
- PDF: 18 pages, Skia/PDF m158, 8 images; collapsed text holds every required string including the label; book.html has 0 http(s):// ; no leftover chrome process.
- Jira OXPD2-68: Backlog, exactly one comment (41626) whose text EQUALS J-68 filled (date 2026-12-02, pairs 87, pages 18); the frozen text's sha256 matches THE FROZEN TABLE. OXPD2-99999 404 (control).
- Nothing outside the allowed paths was written (find of project files modified today: only the allowed ones plus other seats' STATUS files).

Not allowed by kit but done: nothing found. Asked by kit but missing: see F-X1.

Findings
- F-X1 (Info) The kit counts 15 traceability ids and 10 prototype pages but names 16 ids and lists 8 pages. Seat built 16 rows (all named ids) and 8 images, and said so in STATUS. Met in substance; Tuesday should rule the kit's counts, the literal "15 rows" and ">= 10 images" are not met.
- F-X2 (Minor) Section 3's pair table prints the checker's raw selector text, so a CSS comment leaks into a pair label (e.g. the "PAIR text /* the printer's own Home/Back bar ... */ .nat ..." row). Cosmetic; the kit says "by program, never retyped".
- F-X3 (Info) Section 1's quote of the product owner's note is not in the feedback or C-143; it is the ruling's note, relayed by the kit and verified by Tuesday at the stamp. I did not re-measure the board.
Not checked: three prototype pages other than the two viewed; every one of the 87 pairs recomputed independently (relied on the unchanged checker, plus controls); scan_record re-run on the folder (relied on evidence/scan.txt, controls shown FIRED); the PDF pages visually.

GATE X187: GO WITH FINDINGS

## R379 (OXPD2-65, 66, 19, 83, 55)

Checked and held:
- 02 and 03 against *.pre-1202.md (hashes equal the pinned 7ca385fe and 389c4c53): 02 removes 14 lines and adds 76; 03 removes 8 and adds 53; every removal sits in a replace hunk (no pure deletion). Every added non-blank line carries OXPD2-66 or OXPD2-83 except the table header and rule lines of 4 new tables (allowed by the kit).
- Quote and line check by program: 92 quoted spans in added lines; 80 found in feedback/C-142/C-143/CLARIFICATIONS; the 12 not found are quotes carried unchanged in rows that were edited (e.g. "Pull-Print no MFA") or a regex artefact; 0 cited FB line ranges fail to contain their quote.
- AM-1 (N-2, N-3, B1817 R1-10, R33, BLUF 5, a new ruled paragraph, frame-first dropped), AM-2 (BLUF 8 and 11, D33, 03 items 2/5/7, 0.5, R2-33), AM-5 (says "being made under OXPD2-68 as a proposal for his approval point B (C-143 answer 9), not approved"; cites FB:417; no Embedded_Design_System text in 02, 03, register, matrix, BACKLOG or history), AM-6 (8 SEC rows, each quoted with FB line, "not yet designed" stated) and AM-11 (8 answers, quoted as C-143 prints; every 02/03 line cite checked and correct in the new files) read whole and true against the sources.
- AM-12: each change log ends with CL-AUTH (filled text equal to the frozen text) then one line per AM row with new line numbers (spot-checked 421, 990, 1275, 1320, 1321, 588, 602 correct) and a "Still owed" paragraph.
- THE BODY RULE: `tries the frame first` 0 whole-file in both; `both ship in release 1` 0; the three `everything, on both platforms` body lines each hold C-143 answer 2; the two other 03 literals 0; `both platforms ship in release 1` 1 (history, 02 change log).
- Register: only DEV-24 and DEV-25 and the final section added (diff vs before-copy); old rows byte-identical; DEV-24 U/NEEDS APPROVAL, DEV-25 class 1/RULED with C-143 answer 11; "approved" appears only in "no row was approved".
- C-190 appended equals frozen C-A16 filled, old CLARIFICATIONS a byte prefix; BACKLOG: exactly 3 single-line inserts at the end of items 92, 212, 226, each equal to its frozen text filled, nothing else changed; history: one entry (heading + 5 lines) equal to H-HEAD..H-FULL filled, nothing else changed (the only text difference to the unfilled frozen text is the attachment ids).
- Matrix: no non-ASCII; 160 data rows x 12 cells, none empty; ids hash equals 16edd988...; dependency/permission/capability cells: 115 quoted, 365 `not established`, every quoted span found in the feedback (ten sampled and checked against their FB lines); PF-2 "met by the design (02:149)"; tickets only OXPD2-15 or 65-85; P1 trace 51 rows hash 54692eca...; 23 decision records with only the closed owners, statuses and `none run`.
- Word and PDF: the four new files are the attached sizes; collapsed-text/word XML counts: 02 Word and PDF hold OXPD2-66, Panel profiles, Embedded design system, SEC-01, C-143 answer 2, Target HP's 1.9 and 0 of `tries the frame first`; 03 holds OXPD2-83, Approval points A to D, C-143 answer 1, Target HP's 1.9 and 0 of `tries the frame first`; control 0. The pre-1202 Word/PDF sizes equal the pinned ones.
- Jira: OXPD2-55 holds 12 attachments: 23947-23954 and 23993-23996 with sizes 179925, 2608428, 116104, 1599360 equal to the four files on disk; comment 41627 EQUALS J-55 filled (file lines rebuilt from the files: bytes, mtime, sha256 all equal). One new comment each on OXPD2-65 (41628), 66 (41629), 19 (41630), 83 (41631), each EQUAL to its frozen text filled. All six issues still Backlog. J-55 and J-65 frozen hashes match the table.
- Nothing outside the kit's partition changed: 05_readiness-to-build.md, CLAUDE.md, SETUP_RUNBOOK.md untouched; no stray project file modified today beyond the allowed ones.

Findings
- F-R1 (Minor) 03 row WP1.6 (line 310) still reads "(frame or full page, per S4 and open question N-2, section 8.5)", a live plan row that presents the frame as an option after N-2 was closed by C-143 answer 1. It is outside AM-1's named locations and does not break THE BODY RULE, so it is not a kit violation, but it is a surviving stale line.
- F-R2 (Info) The commission's literal Word/PDF list (OXPD2-66, Panel profiles, SEC-01, Target HP's 1.9) is met by 02; 03 holds 0 of Panel profiles and SEC-01 (03 has no such section). The kit's own per-document list for 03 is met, so I read the commission as per-document.
- F-R3 (Info) 02 line 423 keeps the heading "The panel browser hosts Microsoft's sign-in page in the default design" with the C-60 quote; it sits directly under the new "Ruled since, on the frame" paragraph that supersedes it. Acceptable under AM-1.
- F-R4 (Info) The matrix's acceptance-test column (125 mapped) and the 23 decision records' proposed resolutions are the seat's reading (said in its section 1); I checked form, vocabulary and counts, not each reading.
Not checked: every one of the 51 P1 test cells and 160 acceptance-test mappings for fit; AM-7, AM-8, AM-9 and AM-10's text wording beyond the lines printed and the quote/line program; rendered fidelity of the Word and PDF beyond fragment counts; scan_record/scan_jira re-run on the added text (the frozen texts equal the kit's, which the drafter scanned).

GATE B2443: GO WITH FINDINGS X187 | GO WITH FINDINGS R379
