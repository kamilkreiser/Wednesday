# COMMISSION B3035 (Tuesday s544, Fri 2026-12-11): five kit drafters for the OXPd first wave (Datasec / OXPd_2). Read only except your own output files.

You are ONE lane of five; your prompt names your lane: PH, PA, A2, F or R. Draft only yours.

## Why
Kam's standing rule to 2026-12-25 (live board 2026-12-09 10:23:57 + 10:25:01, verbatim "Please use as many agents as you can to move as fast as you can on this" / "for OXPd, make this a standing rule"). The fresh sweep `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3034_OXPD-LANE-SWEEP.md` (main bb19c12c read 09:13) names these five lanes to commission first, one heavy (PH). Kam's ruling today, live board 09:07:21, card `datasec-oxpd-cancel-during-redeem-1210` = a, verbatim "Grey out Cancel once a number is tapped" (read it: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh show datasec-oxpd-cancel-during-redeem-1210`): lane PH builds it (item 466); lane R records it in CLARIFICATIONS verbatim.

## Read whole
1. The sweep B3034 (your lane's row, its HELD section, its "Commission FIRST" section).
2. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` (the kit rules; follow every one).
3. Your template: a build lane copies the shape of the newest landed build kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3030A_SEAT-X453_oxpd-lane-r-panel-rail-switched-off-apps.md` (+ `.measured`, and its commission `..._B3030_OXPD-LANE-R-RAIL-KIT-DRAFTER_COMMISSION.md`); lane R copies `..._B3032A_SEAT-R456_oxpd-records-pr-297-and-x453.md` (+ its commission B3032).
4. Every BACKLOG item your lane names, its title line quoted, in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` (project root; ignore copies under .tools/), and the source at bb19c12c through `gh api -X GET` (the local clone is STALE per the sweep: never read code from it).

## Seat ids (fixed here so lanes do not collide)
PH = kit B3035A, seat X455 (heavy). PA = B3035B, X456. A2 = B3035C, X457. F = B3035D, X458. R = B3035E, seat R457.
Kit path `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3035<L>_SEAT-<id>_oxpd-<short-name>.md` + `.measured` (`python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, rc 0), Stamp section with `____` slots (each slot line ENDS with the four underscores; nothing after them), last line `READ-WHOLE-BY-TUESDAY: ____`. Each kit's owned paths must be disjoint from the other four lanes' as the sweep lists them; name the other four lanes' paths as a STOP list.
Report `..._B3035<L>_DRAFTER-REPORT.md`: owned paths, predicted figures marked PREDICTED unless run, open questions with defaults, last line `DRAFTER B3035<L>: DONE` or `DRAFTER B3035<L>: STOPPED <reason>`.

## Holds
Read-only toward OXPd_2 (`gh api -X GET`, git read verbs). Write only your two kit files and your report. No HPSM-POC (held to 2027-01-15). No stamp, launch or message. Never `cd`; never type a clock (print `date`). A zero you report uses /usr/bin/grep -i with a positive control. Reply under 60 words: kit path and bytes, stamp_check rc, report's last line.
