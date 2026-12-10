# COMMISSION B3034 (Tuesday s544, Fri 2026-12-11): a FRESH OXPd lane sweep (Datasec / OXPd_2). Read only except the output file.

## Why
Kam's standing rule to 2026-12-25 (live board 2026-12-09 10:23:57 + 10:25:01, verbatim "Please use as many agents as you can to move as fast as you can on this" / "for OXPd, make this a standing rule"): every free slot runs as many OXPd lanes as the code partition (disjoint directories, own clone each), the one heavy build slot and load allow. Scope ruling 2026-12-09 15:36:51 verbatim: "Lets focus on 1.8 and 1.9. if you can test yourself, lets do so after the initial 1.9 build" (OXPd2-only lanes stay HELD). New ruling today 09:07:21, card `datasec-oxpd-cancel-during-redeem-1210` = a, verbatim "Grey out Cancel once a number is tapped": include it as a lane candidate.

## Inputs (read whole)
- The previous sweep `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B3010_OXPD-LANE-SWEEP.md` (DATED 12-10 23:57; lanes landed since: P, A, G, S = PR 297, R = PR 298). Re-check every item at SOURCE; nothing carried on its word.
- OXPd_2 main at GitHub: `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config' gh api repos/datasecau/OXPd_2/commits/main` (expect bb19c12c; read it, do not assume), the merged PR list since 12-10, and `<OXPd_2>/BACKLOG.md` (project root, NOT 1_Project_Definition; ignore copies under .tools/; open items; 499 and 500 are new), `<OXPd_2>/1_Project_Definition/CLARIFICATIONS.md`, `<OXPd_2>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.
- The pickup head (lines 1-100 of `/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/NEXT-PICKUP-TUESDAY.md`) for HELD/DROPPED lines.

## Output
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3034_OXPD-LANE-SWEEP.md`: BLUF; main sha read and when; a table of next lanes (id, BACKLOG items quoted by their title line, owned paths, heavy or not, disjoint-from list, needs Kam? with the written rule that says so); HELD items with reasons; the 3-5 lanes to commission FIRST in parallel (at most one heavy). Every fact with its instrument (FOUND / TESTED / HOW). Last line `SWEEP B3034: DONE` or `SWEEP B3034: STOPPED <reason>`.

## Holds
Read-only toward OXPd_2 (git read verbs only: log, show, diff, ls-tree, cat-file; `git --no-optional-locks status`; `gh api -X GET`). No HPSM-POC (held to 2027-01-15). Never `cd`. A zero you report uses /usr/bin/grep -i with a positive control. No messages to anyone. Reply under 80 words: output path, bytes, the first-wave lanes.
