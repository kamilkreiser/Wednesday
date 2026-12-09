# COMMISSION B2943 (Tuesday s520, Wed 2026-12-09): drafter for records kit R445 (Datasec / OXPd_2 only). Read only except the two output files.

You draft a kit; you do not run it, stamp it, launch it or write in any project folder. Output: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2943A_SEAT-R445_oxpd-records-x409-x410-and-owed.md` (6 to 10 KB, standalone, Stamp section with `____` slots in the same labelled shape as the template) and a report `..._B2943_DRAFTER-REPORT.md` whose last line is `DRAFTER B2943: DONE` or `DRAFTER B2943: STOPPED <reason>`.

## Template and sources (read whole)
- Template, the last OXPd records kit and its STATUS: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2922R_SEAT-R444_oxpd2-records-rulings-vectors.md` (copy its shape: STATUS channel, REFUSE AT ONCE, owned paths, Jira through the project's own credentials by name only, no code edits, final line).
- Gate verdicts: `.../tuesday/briefs/2026-12-09_B2938_verify/VERDICT-X409.md` and `.../2026-12-09_B2942_verify/VERDICT-X409-X410.md` (GO WITH FINDINGS).
- The two STATUS files: `'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-09_B2936A_X409_STATUS.md'` and `'.../2026-12-09_B2940A_X410_STATUS.md'` (their FOR RECORDS sections).
- Tuesday's handover items: `/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/NEXT-PICKUP-TUESDAY.md` lines 80-130 (DELTAS 2405-2412: the records items owed).
- Kam's words to file verbatim: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/kam_rulings_today.sh` prints today's messages; the 20:02:57 line is the one to file (and 15:01 on tracking firmware if C-entries do not already hold it: grep CLARIFICATIONS.md first).

## What R445 records (one seat, records only, nothing in `src/` or `tests/`)
1. X409 + X410 FOR RECORDS: tick BACKLOG items 140 and 451 as the STATUS files and verdicts justify (quote each verdict's line); the Word and PDF of 02 (and 03 if re-rendered) attached to Jira OXPD2-55 (the design-docs reference issue).
2. The B2942 Minors as BACKLOG lines (and one OXPD2 ticket each if the template's rule says so): (a) 02:502/881/1466/1474 corrected only by the change-log at 02:1541 with no pointer at the lines; (b) 02:366 row C3 still says the agent side is not built (predates X409; the accessories endpoint and the authentication agent route are on main).
3. The B2934 Minors (X404 gate, `tuesday/briefs/2026-12-09_B2934_verify/VERDICT-X404.md`): README:35 echo overclaim; 400 vs 500 for a future handler; no signature-before-parse cell. One ticket each.
4. The Action/Security read-back cells as one BACKLOG item + ticket (DELTA 2405 item 4).
5. Kam's 20:02:57 words VERBATIM into `CLARIFICATIONS.md` as a new C-entry (un-parks passkey-route-1125 for a TEST, not a design change), plus his 15:01 firmware-tracking words if no C-entry holds them.
6. The 4 stale "1.8.4.1" lines in `05_readiness-to-build.md` corrected (measure the current wording at source first; if they are not stale, record why and leave them).
For every item: measure at source before drafting the step (grep the line, open the verdict), and write the measurement into the kit. Anything that needs Kam is a `NEEDS KAM:` line in STATUS, never a message.

## Partition
Live seats: X407 (only `A` paths under `AG/Security/`, `AGT/Security/`), X402 (`src/Datasec.Suite.Server/Panel/PanelSessions.cs`, two Server test files). R445 owns only `1_Project_Definition/**` files named above plus Jira writes; it must not touch `02_architecture` or `03_plan` text (findings 2a/2b are BACKLOG lines and tickets only; a later documents seat fixes the text). Say all this in the kit, with the foreseeable breach as a STOP.

Model: Opus (records of a design Kam reads; Tuesday's choice, written as mine). Reply under 60 words.
