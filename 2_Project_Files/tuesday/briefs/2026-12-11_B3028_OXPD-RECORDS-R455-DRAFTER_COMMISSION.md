# COMMISSION B3028 (Tuesday s542, Fri 2026-12-11): drafter for records kit R455 (Datasec / OXPd_2 only). Read only except the output files.

You draft a kit. You do not run it, stamp it, launch it or write in any project folder. Outputs:
- the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3028A_SEAT-R455_oxpd-records-prs-292-293-and-sweep-notes.md` (6 to 10 KB, standalone, a Stamp section with `____` slots in the template's labelled shape, last line `READ-WHOLE-BY-TUESDAY: ____`);
- its `.measured` sidecar (`python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, rc 0);
- a report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3028_DRAFTER-REPORT.md` whose last line is `DRAFTER B3028: DONE` or `DRAFTER B3028: STOPPED <reason>`.

If the kit file already exists, STOP and write only the report. **Write a progress line to the report at least every 15 minutes.**

`<B>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs`. `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`. GitHub reads: `gh api -X GET` only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.

## Template (read whole)
The records kit that has just run: `<T>/2026-12-11_B3027A_SEAT-R454_oxpd-records-prs-294-295-296.md` (stamped), its drafter report `<T>/2026-12-11_B3027_DRAFTER-REPORT.md` and its STATUS `<B>/2026-12-11_B3027A_R454_STATUS.md` (READY at 07:03:25, verified by Tuesday: CLARIFICATIONS unchanged, BACKLOG top 498). Copy the shape. Re-measure the BACKLOG and CLARIFICATIONS sha256 (they are R454's after-state), the next free item number and main (Tuesday read `244ec064bad2632746f70645023d2b939e1177c8`; if it moved, name the PR).

## Items owed: the "Overflow: R455 list" section of the B3027 report, items R455-a to R455-d
Measure each at source (BACKLOG row, the code at main by contents GET, the verdict or report file) before drafting its step, and write the measurement into the kit. A report's "met" is a pointer, not a fact.
- **R455-a:** X437 ticks per verdicts B3003 A/B and B3007 (landed as PR 292; read its body's Records line by GET).
- **R455-b:** X442 items per B3008A (landed as PR 293): 202 and 203 close; 169/193/132/191 per verdict A. **Item 205: Tuesday rules (a) tick**, on condition that you confirm at source that every named limit in 205's own close condition is written at main (the B3027 report's reading: UPR:82-83, 103-106). If one limit is not written, a Note instead, and say so in the report.
- **R455-c:** a 132 note (B3014 Info 1); 456 and 483 ticks (sweep `<T>/2026-12-10_B3010_OXPD-LANE-SWEEP.md`, DONE-BUT-OPEN: confirm each at source); 17/20/50 notes (B3013 report). 490 is already closed by R454: drop it.
- **R455-d:** B3019 Q3 (a) records-close notes for 246, 252(6), 266 and 415's cells (`<T>/2026-12-11_B3019_DRAFTER-REPORT.md`, section "Lane S items"). Notes only; close an item only if its every point is met at source.

## Partition
Beside it: **X449** (pane `Datasec/OXPd2-X449`: writes only `src/Datasec.Suite.Server/Panel/ScanRoutes.cs`, `src/Datasec.Suite.Server/Composition/StoreCertificate.cs`, `src/Datasec.Suite.Server/README.md`, `tests/Datasec.Suite.Server.Tests/CompositionCellTests.cs`). R455 owns only BACKLOG, CLARIFICATIONS if one is owed, and its own STATUS; no Jira write unless an item names one (then say so in the report as a question with the default "no Jira write"). Never tick or note 173 or 364 (X449's). A foreseeable breach = STOP.

## Rules
Model: Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine). Never `cd`. Never type a clock (print `date`). Read-only git verbs only in any project (`git --no-optional-locks`). The kit is 6 to 10 KB; its read list is at most 60 KB by `wc -c`, printed in the report. Questions for Tuesday go in the report with defaults. Reply in under 60 words.
