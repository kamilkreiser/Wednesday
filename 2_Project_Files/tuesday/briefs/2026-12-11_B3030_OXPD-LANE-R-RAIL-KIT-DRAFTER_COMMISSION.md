# COMMISSION B3030 (Tuesday s543, Fri 2026-12-11, after the 07:20:50; written 07:22:18 GET of main 244ec064): ONE kit drafter, OXPd_2 Lane R (panel rail: apps switched off for the session). Read only except your own output files.

You draft one kit. You do not run, stamp or launch it, or write in any project folder.

| Drafter | Lane | Seat id | Kit file | Report |
|---|---|---|---|---|
| B3030 | Lane R panel rail: BACKLOG 488 (core), plus any OPEN panel item whose fix lives only in the same files (read each whole; at most 3 extra; candidates 497 and the panel items 485, 486 if they fit; drop anything needing Kam, a device run, Azure or HP) | X453 | `<T>/2026-12-11_B3030A_SEAT-X453_oxpd-lane-r-panel-rail-switched-off-apps.md` | `<T>/2026-12-11_B3030_DRAFTER-REPORT.md` |

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`. The kit: 6 to 10 KB, standalone, Stamp section with `____` slots in the template's labelled shape (S1-S7), last line `READ-WHOLE-BY-TUESDAY: ____`, plus its `.measured` sidecar (`python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, rc 0). Report last line `DRAFTER B3030: DONE` or `DRAFTER B3030: STOPPED <reason>`; write a first line within 5 minutes and add a progress line at least every 15 minutes. If the kit exists, STOP and write only the report.

## Read (whole)
- BACKLOG item 488 in `<project>/BACKLOG.md` (items start `^<n>\. - \[`), whole: Where `src/Datasec.Suite.Panel/PanelShell.cs` lines 61 to 79 (`Rail(`), the fix shape (the rail reads the session's apps; a switched-off app is a mark that is not a link, or is left out; a cell pinning the rail of a session with one app switched off, proved red at BASE). Find at source, on main, WHERE the session's switched-off apps are known (the launcher, the server's 403 NotAllowed gate) and how PanelShell can be handed them; say whether the fix needs a Server path and which.
- Template = the newest build-lane kit and its records: `<T>/2026-12-11_B3019A_SEAT-X449_oxpd-lane-s-server-panel-routes.md`, `<T>/2026-12-11_B3019_DRAFTER-REPORT.md`, and `<T>/2026-12-11_B3011A_SEAT-X445_oxpd-lane-p-panel-follow-ups.md` with `<T>/2026-12-11_B3011A_X445_ANSWER-1.md` (why that seat stopped: the kit's mutant prediction missed EXISTING cells pinning the same lines). Follow the kit's shape: WHY with file:line, CLOSED RULES, frozen texts T/M, CELLS AND PREDICTION, PLACES, OWNED PATHS, PARTITION, REFUSE AT ONCE (BASE blobs), THE WORK steps 0-8, READ LIST, Questions with defaults, Stamp. Tools folder `<src>` = the one X449's kit names.
- `<project>/CLAUDE.md` and the head of `<project>/1_Project_Definition/CLARIFICATIONS.md` (C-375, C-376, C-386 to C-388, and any newer C-entry naming the panel, the rail or the launcher).
- Main by `gh api -X GET repos/datasecau/OXPd_2/branches/main` with `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`; print the sha. Expected 244ec064; X449's PR (4 Server files below) will land first: the kit's BASE is whatever main is at the stamp, and its moved-main clause covers it.

## Partition (state it from both sides in the kit)
Beside Lane R: **X449's PR** owns `src/Datasec.Suite.Server/Composition/StoreCertificate.cs`, `src/Datasec.Suite.Server/Panel/ScanRoutes.cs`, `src/Datasec.Suite.Server/README.md`, `tests/Datasec.Suite.Server.Tests/CompositionCellTests.cs` (lands before this kit runs; if Lane R needs one of these, name it and the kit's BASE must be the landed main). Records seats own `BACKLOG.md` and `CLARIFICATIONS.md`. Lane R owns only the Panel (and, if required, Server) files and test cells it names; never `PanelPhone*`/`PhoneLink*` unless an item requires it (then say so in the report). HEAVY: the kit queues via heavy.py, never STOPs on it.

## Tuesday's rules for this kit (mine, from the ledger)
1. **Mutant predictions are a census**: for each mutant, (a) read it against the kit's own Rules, and (b) grep the WHOLE test tree (`tests/`) for existing cells asserting the mutated literal, value or member (rail markup, `rl-on`, item heights PB06/PB11, the launcher's tiles); list every expected red, or write PREDICTED-MINIMUM and say extra reds on named callers are expected, not a STOP.
2. **Frozen texts tested at drafting**: run `words.py --control` on every frozen subject, message and README line, and the seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` (0 hits, control fires); print both in the report.
3. Every "not built / none exists" sentence is checked by a whole-tree name search on main with a positive control.
4. Any count the kit predicts (tests, rules/tracked files) is derived from its own OWNED PATHS (each A path adds one tracked file) or marked "predicted, unmeasured".
5. The playbook style cells (PB01-PB12) stay green: a switched-off mark uses only the design system's classes; name the classes and the cells that read them. Nothing HP-facing; a new input names who else can call it with a value they choose.
6. Kit read list at most 60 KB by `wc -c`, printed in the report.

## Rules
Model: Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine); never `cd`; never type a clock (print `date`); read-only git verbs on project clones (a scratch clone in your own scratchpad may use write verbs); no build of the project. Questions for Tuesday in the report with defaults. Reply under 60 words.
