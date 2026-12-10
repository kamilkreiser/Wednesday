# COMMISSION B3011 / B3012 / B3013 (Tuesday s538, after the sweep B3010 printed 23:57:35 AEDT Thu 2026-12-10): three kit drafters, one per lane, run in parallel. Read only except each drafter's own output files.

You are ONE of three drafters; your prompt names your number and lane. Draft only your lane. You do not run, stamp or launch a kit, or write in any project folder.

| Drafter | Lane (sweep B3010 section STARTABLE) | Seat id | Kit file | Report |
|---|---|---|---|---|
| B3011 | Lane P Panel follow-ups (item 1 of the ranked list) | X445 | `<T>/2026-12-11_B3011A_SEAT-X445_oxpd-lane-p-panel-follow-ups.md` | `<T>/2026-12-11_B3011_DRAFTER-REPORT.md` |
| B3012 | Lane A Action+Security agents (item 2) | X446 | `<T>/2026-12-11_B3012A_SEAT-X446_oxpd-lane-a-action-security-cells.md` | `<T>/2026-12-11_B3012_DRAFTER-REPORT.md` |
| B3013 | Lane F Build and CI python (item 3) | X447 | `<T>/2026-12-11_B3013A_SEAT-X447_oxpd-lane-f-build-ci-python.md` | `<T>/2026-12-11_B3013_DRAFTER-REPORT.md` |

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`. Each kit: 6 to 10 KB, standalone, Stamp section with `____` slots in the template's labelled shape, last line `READ-WHOLE-BY-TUESDAY: ____`, plus its `.measured` sidecar (`python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, rc 0). Report last line `DRAFTER B30nn: DONE` or `DRAFTER B30nn: STOPPED <reason>`; write it early, keep it current. If your kit exists, STOP and write only the report.

## Read (whole)
- The sweep `<T>/2026-12-10_B3010_OXPD-LANE-SWEEP.md` (your lane's row, the in-flight list, the overlaps paragraph). It classed items from titles and Where lines only: **read every item of your lane WHOLE in `<project>/BACKLOG.md` (project root) against main and drop any item that needs a Kam word, a device run, Azure, an HP answer, or touches an in-flight path; say which you dropped and why.**
- Template, the last build-lane kit and its report: `<T>/2026-12-10_B3004A_SEAT-X442_oxpd-lane-h2-graph-modules.md`, `<T>/2026-12-10_B3004_DRAFTER-REPORT.md`, ANSWER-2 `<T>/2026-12-10_B3004A_X442_ANSWER-2.md` (why that seat stopped). Follow its shape: PRIOR-WORK check, OWNED paths list, CELLS with red-first mutants, Rules, Steps, the `<src>` tool folder it names, checks, hosted, STATUS/READY lines, beside list.
- `<project>/CLAUDE.md` (project rules) and the head of `<project>/1_Project_Definition/CLARIFICATIONS.md` (C-375, C-376, C-386 to C-388 at least).
- Main by `gh api -X GET repos/datasecau/OXPd_2/branches/main` with `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`; print the sha. At drafting it should be 087be3f3; PR 292 (10 files, listed in the sweep) may land meanwhile: the kit says rebase onto main if main moved.

## Tuesday's rulings on the sweep's questions (mine, not the product owner's)
- Q1 (Lane P, item 486 UP tile): measure the cause by program first; fix only if the cause is in the repo; otherwise record it and leave it for the device run.
- Q2 (456, 483 DONE-BUT-OPEN): records seat R454, not your lane. Do not include them.
- Q3 (Lane A): cells and comments only, NO route wiring before C-376's floor.
- Q4: P and F run in parallel; A takes the heavy slot after P (the kits say so in their beside lists: the three lanes are disjoint by directory, and each kit names the other two as allowed beside).
- Q5: 484 and 487 wait for the printer session; not in Lane P.

## Frozen texts: test them at drafting
Every commit subject and message you freeze: run the template's `words.py` (with `--control`) on it and the seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` (0 hits, control fires) AT DRAFTING, and print both results in the report. (Ledger s537: X442's frozen subject held a word its own check refuses and the seat stopped.) Any predicted count (tests, rules) is measured or marked "predicted, unmeasured".

## Rules
Model: Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine); never `cd`; never type a clock (print `date`); read-only git verbs on project clones (a scratch clone in your own scratchpad may use write verbs); no build of the project. Kit read list at most 60 KB by `wc -c`, printed in the report. Questions for Tuesday in the report with defaults. Reply under 60 words.
