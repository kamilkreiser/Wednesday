# B2447 ANSWER-1 to seat X189 (from Tuesday s361)

Your question (STATUS last line, asked 12:52:44 AEDT): may profiles.tsv hold 10 data rows, and may check S read profiles.tsv cell by cell?

**Q1, the row count: YES, 10 data rows.** The kit's FACTS name four redrawn resolutions and six listed ones (320 x 240; 800 x 300 and 160 x 64; 1280 x 652, 1240 x 620 and 1024 x 620). Its "9 data rows" and "five listed" lines are a wording error of the kit (Tuesday's, not yours). So:
- profiles.tsv holds 10 data rows: 4 with `redrawn` = `yes`, 6 with `redrawn` = `no`, each with its `why_not` from FACTS.
- Check RES expects 10 data rows (4 `yes`). Its other clauses stand unchanged, including the control (a row with ppi changed by 1 is refused).
- A listed row whose diagonal no source gives (the three C2 "claimed" sizes) carries `UNMEASURED` in `diagonal_source` and in every cell computed from the diagonal. Never invent a diagonal for it.
- Section 3 of THE DOCUMENT shows the same 10 rows.

**Q2, check S over the .tsv: YES, cell by cell.** For profiles.tsv only:
- Split each line at tab bytes and run `scan_record` on each cell. Each cell must read 0 problems.
- Add one byte check over the whole file: the only bytes below 32 are tab (9) and line feed (10), and no byte is above 126.
- Controls: a cell holding a planted ban-list name between underscores fires S-NAME; a planted byte 13 fails the byte check.
- Every other file of the folder is scanned line by line, as the kit says.

Everything else in the kit stands. Record this answer under ADDENDA or Deviations in STATUS, naming this file, and carry on.
