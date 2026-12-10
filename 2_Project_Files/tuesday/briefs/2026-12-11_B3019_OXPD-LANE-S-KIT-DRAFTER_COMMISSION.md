# COMMISSION B3019 (Tuesday s540, Fri 2026-12-11, after the 01:18:57 GET of main 6ca09c66): ONE kit drafter, OXPd_2 Lane S (Server panel routes, not phone). Read only except your own output files.

You draft one kit. You do not run, stamp or launch it, or write in any project folder.

| Drafter | Lane (sweep B3010, section STARTABLE, item 4) | Seat id | Kit file | Report |
|---|---|---|---|---|
| B3019 | Lane S Server panel routes (not phone): items [364,403,415,261,266,256,252,246,200,173,314,367] | X449 | `<T>/2026-12-11_B3019A_SEAT-X449_oxpd-lane-s-server-panel-routes.md` | `<T>/2026-12-11_B3019_DRAFTER-REPORT.md` |

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`. The kit: 6 to 10 KB, standalone, Stamp section with `____` slots in the template's labelled shape (S1-S7), last line `READ-WHOLE-BY-TUESDAY: ____`, plus its `.measured` sidecar (`python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, rc 0). Report last line `DRAFTER B3019: DONE` or `DRAFTER B3019: STOPPED <reason>`; write it early, keep it current. If the kit exists, STOP and write only the report.

## Read (whole)
- The sweep `<T>/2026-12-10_B3010_OXPD-LANE-SWEEP.md` (Lane S's row, the in-flight list, the overlaps paragraph). It classed items from titles and Where lines only: **read every Lane S item WHOLE in `<project>/BACKLOG.md` (items start `^<n>\. - \[`) against main and drop any item that needs a Kam word, a device run, Azure, an HP answer, or touches an in-flight path; say which you dropped and why.** Items already ticked/closed since the sweep: drop, say so.
- Template = the newest build-lane kit and its records: `<T>/2026-12-11_B3011A_SEAT-X445_oxpd-lane-p-panel-follow-ups.md`, `<T>/2026-12-11_B3011_DRAFTER-REPORT.md`, `<T>/2026-12-11_B3011A_X445_ANSWER-1.md` (why that seat stopped: the kit's mutant prediction missed EXISTING cells that pin the same lines). Follow the kit's shape: WHY with file:line, CLOSED RULES, frozen texts T/M, CELLS AND PREDICTION, PLACES, OWNED PATHS, PARTITION, REFUSE AT ONCE (BASE blobs), THE WORK steps 0-8, READ LIST, Questions with defaults, Stamp. Tools folder `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` as X445's.
- `<project>/CLAUDE.md` and the head of `<project>/1_Project_Definition/CLARIFICATIONS.md` (C-375, C-376, C-386 to C-388 at least, and any newer C-entry naming panel routes).
- Main by `gh api -X GET repos/datasecau/OXPd_2/branches/main` with `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`; print the sha. Expected 6ca09c66; PR 294 (build/** + ci.yml + root README, disjoint) may land meanwhile: the kit's moved-main clause covers it.

## Partition (state it from both sides in the kit)
Live or queued beside Lane S: **X446** Lane A (`src/Datasec.Suite.Adapters.Oxpd1.Agents/**` + its tests), **X445** Lane P (Panel projects + 3 Panel READMEs; NOT Server), **PR 294** (`build/**`, `.github/workflows/ci.yml`, root `README.md`), **records seat R454** (BACKLOG.md, CLARIFICATIONS.md). Lane S owns only Server panel/composition files and Server.Tests cells it names (never `PanelPhone*`/`PhoneLink*` files, never `ServerHost.cs` lines X445's texts cite unless an item requires it: then list it and say so in the report). HEAVY: Server.Tests is the one heavy slot; the kit queues via heavy.py, never STOPs on it.

## Tuesday's rules for this kit (mine, from the ledger)
1. **Mutant predictions are a census** (ledger s539 and s490 rows): for each mutant, (a) read it against the kit's own Rules (does a rule's new code survive it?), and (b) grep the WHOLE test tree (`tests/`) for existing cells asserting the mutated literal, value or member; list every expected red, or write PREDICTED-MINIMUM and say extra reds on named callers are expected, not a STOP.
2. **Frozen texts tested at drafting**: run `words.py --control` on every frozen subject, message and README line, and the seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` (0 hits, control fires); print both in the report.
3. Every "not built / none exists" sentence is checked by a whole-tree name search on main with a positive control.
4. Any count the kit predicts (tests, rules/tracked files) is derived from its own OWNED PATHS (each A path adds one tracked file) or marked "predicted, unmeasured".
5. No route wiring that a C-entry holds (C-376 floor) and nothing HP-facing; a security-surface item names, for each new input, who else can call it with a value they choose.

## Rules
Model: Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine); never `cd`; never type a clock (print `date`); read-only git verbs on project clones (a scratch clone in your own scratchpad may use write verbs); no build of the project. Kit read list at most 60 KB by `wc -c`, printed in the report. Questions for Tuesday in the report with defaults. Reply under 60 words.
