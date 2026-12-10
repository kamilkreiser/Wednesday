# COMMISSION B3038 (Tuesday s545, Fri 2026-12-11): Universal Print census and lane plan (Datasec / OXPd_2). READ ONLY except your one report.

## Why
Kam, live board 2026-12-11 10:08:20, verbatim: "I am done testing for now and wont be able to test for 48 hours.  Please do as much as you can.  Please build universal print and everything else you can.  as many agents as you can and I will test Sunday around midday". Tuesday must know what "build Universal Print" means against the code TODAY before commissioning lanes. The 09:13 sweep `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3034_OXPD-LANE-SWEEP.md` put the UP pick page (303, 472, 400) inside heavy lane S and left Universal Print out of the first wave.

## Questions (answer each with file:line or BACKLOG line citations read in this run; write UNMEASURED where you could not read)
1. What Universal Print does in the product today at OXPd_2 main (read main's sha first and name it, via `gh api -X GET`; the local clone may be stale): the panel app (src/Datasec.Suite.Panel/Apps/UniversalPrint/**), the release path (UniversalPrint/Release/**), the server side, the Graph/UP API calls, and what is stubbed, faked or switched off (rail shows UP as a non-link: why, and what turns it on).
2. The design documents' intent for UP: grep `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/` (architecture 02, plan of attack 03, CLARIFICATIONS.md) for Universal Print, positive control included; quote the MVP scope sentences.
3. Every OPEN BACKLOG item about Universal Print in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` (project root; ignore .tools/ copies): number, title line quoted, open/closed, and whether it needs Kam, a device, Azure/tenant setup (a Universal Print connector, printer registration, licences), or only code. Count with /usr/bin/grep -i and a positive control; state the predicate.
4. What a printer test on Sunday 2026-12-13 about 12:00 could show for UP if code lanes land by Saturday night, and what it cannot show without a tenant-side step (name the step and who holds the identity; do NOT perform any Azure, tenant or device action).
5. A lane plan: disjoint lanes by DIRECTORY (paths named), which are heavy (build + server tests) vs light, their order, and their overlap with the first-wave lanes PH, PA, A2, F, R and lane S as B3034 lists them, and with the new lane X459 (paths: src/Datasec.Suite.Server/Panel/PanelSessions.cs, PanelRoutes.cs, ServerHost.cs, the launcher page CSS/script).

## Output
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3038_OXPD-UNIVERSAL-PRINT-CENSUS.md`, sections per question, a FOUND / TESTED / HOW block, last line `CENSUS B3038: DONE` or `CENSUS B3038: STOPPED <reason>`.

## Holds
Read only. No Azure, tenant, Graph, device or board writes. No HPSM-POC. Never `cd`; never type a clock (print `date`). Never read another client's material. Reply under 60 words: report path, bytes, last line, the one-line answer to question 1.
