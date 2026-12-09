# COMMISSION B2947 (Tuesday s521, Wed 2026-12-09): drafter for documents kit X412 (Datasec / OXPd_2 only). Read only except the two output files.

You draft a kit; you do not run it, stamp it, launch it or write in any project folder. Output: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2947A_SEAT-X412_oxpd-docs-02-pointers-05-render.md` (6 to 10 KB, standalone, a Stamp section with `____` slots in the same labelled shape as the template, last line `READ-WHOLE-BY-TUESDAY: ____`) and a report `..._B2947_DRAFTER-REPORT.md` whose last line is `DRAFTER B2947: DONE` or `DRAFTER B2947: STOPPED <reason>`. Follow `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` (read whole).

## Template and sources (read whole)
- Template, the last OXPd documents kit and its STATUS: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/` the file matching `2026-12-09_B2940A_SEAT-X410_*.md` (not `.measured`) and `'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-09_B2940A_X410_STATUS.md'` (copy its shape: STATUS channel, REFUSE AT ONCE, owned paths, the Word and PDF render path it used, the Jira attach through the project's own credentials by name only, final line).
- What is owed: R445's STATUS `'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-09_B2943A_R445_STATUS.md'` section OWED (the documents pass) and DEVIATIONS 3; BACKLOG items 452 and 453 in `'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md'`; the gate verdict `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2942_verify/VERDICT-X409-X410.md` (its two Minors).
- The rule for design docs: `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-24_oxpd-jira-holds-the-latest-design-docs-and-kams-actions.md` (a new 02 version gets its Word and PDF attached to OXPD2-55).

## What X412 does (one seat, documents only, nothing in `src/` or `tests/`)
1. 02 architecture: at each of 02's lines 366, 502, 881, 1466 and 1474 (measure each at source first; lines may have moved since X410), add a short pointer to the correction at 02's change-log entry (the 12.6 + correction X410 appended), or correct the stale sentence where the verdict says the text itself is wrong (row C3 at 366: the agent side IS built on main 3ab03792; read the verdict and main's tree by GET to word it). Keep table rows intact: a note on a Markdown table row goes inside its last cell, never after the final `|` (X409 STOPPED on exactly that).
2. Re-render 02 to Word and PDF the way X410 did; attach both to OXPD2-55.
3. 05 readiness-to-build: re-render its PDF (it still shows the pre-12-09 text per R445), with line 259's note moved inside the table row's last cell.
4. Tick BACKLOG items 452 and 453 in place, quoting what was changed (line numbers after the change).
For every item: measure at source before drafting the step and write the measurement into the kit. Anything that needs Kam is a `NEEDS KAM:` line in STATUS, never a message.

## Partition
Live seats: X402 (`src/Datasec.Suite.Server/Panel/PanelSessions.cs` and two Server test files), X411 (the lab printer only; its own `.tools/b2944a-x411`). X412 owns only `1_Project_Definition/02_architecture*` (md, docx, pdf), `1_Project_Definition/05_readiness-to-build*` (md, pdf), BACKLOG items 452 and 453, and the OXPD2-55 attachments. Say this in the kit, with the foreseeable breach (any other file, any repo commit) as a STOP. No GitHub writes, no printer, no message to any human.

Model: Opus (design docs Kam reads; Tuesday's choice, written as mine). Reply under 60 words.
