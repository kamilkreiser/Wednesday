# COMMISSION B3032 (Tuesday s543, Fri 2026-12-11, written 08:37:56): ONE records-kit drafter, OXPd_2 records seat R456. Read only except your own output files.

You draft one records kit. You do not run, stamp or launch it, or write in any project folder.

| Drafter | Seat id | Kit file | Report |
|---|---|---|---|
| B3032 | R456 | `<T>/2026-12-11_B3032A_SEAT-R456_oxpd-records-pr-297-and-x453.md` | `<T>/2026-12-11_B3032_DRAFTER-REPORT.md` |

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`. Report: first line within 5 minutes, a progress line at least every 15 minutes, last line `DRAFTER B3032: DONE` or `DRAFTER B3032: STOPPED <reason>`. If the kit exists, STOP and write only the report.

## Template (read whole)
The newest records kit and its commission: `<T>/2026-12-11_B3028_OXPD-RECORDS-R455-DRAFTER_COMMISSION.md`, `<T>/2026-12-11_B3028A_SEAT-R455_oxpd-records-prs-292-293-and-sweep-notes.md` (its STATUS `<project>/1_Project_Definition/Briefs/2026-12-11_B3028A_R455_STATUS.md` shows how it ran). Follow that kit's shape, slots, CLARIFICATIONS hash rule and checks exactly.

## Items for R456
- **PR 297** (merged 2026-12-11 as main `bd3625cf5cfa76ec0d7c990b814aefd0184e37c1`, read by Tuesday by GET): BACKLOG **173** its key-usage point met (others stay open: note, do not tick), BACKLOG **364** second half met (tick, first half landed earlier: check at source). Sources: the seat's STATUS FOR RECORDS `<project>/1_Project_Definition/Briefs/2026-12-11_B3019A_X449_STATUS.md` and the gate verdicts `<T>/2026-12-11_B3029_verify/VERDICT-X449-A.md`, `-B.md`. **New item**: B3029B's Minor (no cell pins that a refused certificate is disposed; StoreCertificate.Load) with the verdict's words, Where at bd3625cf.
- **X453** (BACKLOG 488): ONLY IF its PR has landed when you draft (GET `repos/datasecau/OXPd_2/pulls?state=closed&head=datasecau:b3030a/x453-oxpd-panel-rail-switched-off-apps`); then tick 488 from its STATUS FOR RECORDS `<project>/1_Project_Definition/Briefs/2026-12-11_B3030A_X453_STATUS.md` and add any Minor/Info items from `<T>/2026-12-11_B3031_verify/VERDICT-X453-*.md`. If not landed, leave a slot `X453-PART: ____` for Tuesday to fill at the stamp.
- Read every named item WHOLE in `<project>/BACKLOG.md` (items start `^<n>\. - \[`) at source; quote each title line in the kit; find the next free item number by program (`^<n>\.` 0 hits, control on the last).

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR `<project>/4_Credentials/.gh-config` by path is fine); never `cd`; never type a clock (print `date`); read-only git verbs; `gh api -X GET` only; no Jira write unless the template's slot allows it (none here). Kit read list at most 60 KB by `wc -c`. Questions for Tuesday in the report with defaults. Reply under 60 words.
