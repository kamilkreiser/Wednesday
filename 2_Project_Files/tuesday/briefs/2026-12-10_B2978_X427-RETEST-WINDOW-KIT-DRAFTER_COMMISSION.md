# COMMISSION B2978 (Tuesday s529, Thu 2026-12-10): drafter for kit B2978A, seat X427 — the forwarder window for Kam's number-match retest, 4pm to 5pm TODAY (Datasec / OXPd_2). Read only except the output files.

Kam ruled card `datasec-oxpd-number-match-retest-time-1210` = a, "4pm today" (live board 15:02:32; read it with `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh show datasec-oxpd-number-match-retest-time-1210`). Window 4pm to 5pm AEDT; the step sheet goes on the board at 3.50pm. The seat must have the forwarder up and checked BEFORE 15:55.

## Output (you draft; you do not stamp, launch, message or write under `!CODING`)
1. Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2978A_SEAT-X427_oxpd-number-match-retest-window.md` + `.measured` (`python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, rc 0), Stamp section with `____` slots, last line `READ-WHOLE-BY-TUESDAY: ____`.
2. The STEP SHEET text for Kam, as a separate file `..._B2978_STEP-SHEET.md`: plain words, numbered, one action per step, exactly as this morning's (find the morning's step sheet: grep `/Volumes/Datasec_DEV/TUESDAY/0_Brain/daily_tuesday/2026-12-10.md` for "step sheet" and the board id it names; read the X421 kit and STATUS), with the button "Datasec Phone", and what to report back (what the printer shows after his tap). No paths, ids or jargon.
3. Report `..._B2978_DRAFTER-REPORT.md`, last line `DRAFTER B2978: DONE` or `DRAFTER B2978: STOPPED <reason>`.

## Template (read whole)
The X421 kit `.../tuesday/briefs/2026-12-10_B2966A_SEAT-X421_oxpd-passkey-retest-window.md` (as stamped) + `.measured`, its STATUS and ANSWER-1 `<OXPd_2>/1_Project_Definition/Briefs/2026-12-10_B2966A_X421_{STATUS,ANSWER-1}.md`. Same shape; change only: seat X427 / B2978A, window 15:50 to 17:00 (forwarder up by 15:55, stopped and 443 closed at window end or on Tuesday's word), the lab image now `datasec-suite-server:46522dcb2802` (X426 READY, STATUS `<OXPd_2>/1_Project_Definition/Briefs/2026-12-10_B2974A_X426_STATUS.md`), and fold every X421 DEVIATION / FOR TUESDAY lesson. List every changed line in the report.

## Holds
Read-only toward OXPd_2 (git read verbs, `gh api -X GET`). No az, no forwarder, no printer, no message. Never `cd`; never type a clock (print `date`). A zero you report uses /usr/bin/grep -i with a positive control. Reply under 60 words: kit path and bytes, stamp_check result, step-sheet path, report's last line. Be quick: Tuesday must stamp and launch by about 15:35.
