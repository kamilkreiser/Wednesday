# B2762 — re-base kit B2754A (seat X329, OXPd lane CP1) onto OXPd main bd13ab89

From Tuesday (s469), Datasec / OXPd_2. You are a READ-ONLY drafter. One job: make kit B2754A true at today's main so Tuesday can stamp and launch it tonight. Commission written 20:37:36 AEDT Mon 2026-12-07 (printed by `date`).

## Why
Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2754A_SEAT-X329_oxpd2-cp1-info-guide-pages.md` (10585 B) was drafted at OXPd main `f25abc4c2a6804722478b870312e1abab119fc0d` by drafter B2754 (report: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2754_DRAFTER-REPORT.md`, read it whole). Since then two pull requests landed (recorded in Tuesday's note for today):
- PR 224 (seat X328, QR host; owned `src/Datasec.Suite.Server/README.md` 292-293 among others) -> main `afe5ebfa...`
- PR 225 (seat X330, kit B2754B, `Adapters.Oxpd1`) -> main `bd13ab8950d19fc45ecb63b1052bdc1beca76e3a` (Tuesday s469 read it by `git ls-remote` just before this commission; re-read it yourself first; if main is not bd13ab89 when you start, use the new head and say so).
The kit's BASE, totals, line numbers, partition and Q-5 ("push after X328 lands") were written for f25abc4c.

## Places
- OXPd project: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (READ ONLY: never write, never a git write verb in its checkout; `git --no-optional-locks` for status). GitHub repo `datasecau/OXPd_2`; use `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` and name the repo explicitly (never `{owner}/{repo}`), GET calls only (`gh api -X GET`). Never `cd`.
- The B2754 drafter's state: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s466/d2754/` (tools in `kitA-tools`, `owned_x329.txt` there, `disjoint2754.py`). Do NOT modify it.
- Your writes ONLY to: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s469/d2762/` (scratch, logs, any clone you need: clone by SHA there) and the two outputs below.

## Measure (each with its instrument and a control)
1. Main head and its push run on `bd13ab89`: run id, both legs' `total:`, Linux and Windows `skipped:`, the four guard file counts, `RULES: clean (N files)`, `Ran N tests`, `floor N` (from the job logs, as the B2754 drafter did for run 47762954261). Open pull requests (GET). `matching-refs/heads/b2754a` length (control `heads/b27`).
2. Files changed f25abc4c..bd13ab89 (compare GET). Intersect with the 31 rows of `kitA-tools/owned_x329.txt` and with every path the kit names in OWNED PATHS, THE DESIGN, REFUSE and Step 2. List each hit with what changed.
3. Every `file:line` the kit cites (e.g. `TeamsRoutes.cs:37-56`, `:37-90`, `MailflowRoutes.cs:337-340`, `MailListPage.cs:72`, `SV/README.md:18`, `SV/ServerHost.cs:202`, `CommonViews.cs:150`, the seven pinner cells, BACKLOG 324 at 2540-2546 and 393 at 3075-3081, the B2721F design lines): print each at bd13ab89 (blob GET or a clone by SHA in your scratch) and say SAME or MOVED (with the new lines). BACKLOG.md: re-check both item texts (today's records seat may have ticked or edited items; say what each reads now).
4. The kit's PRIOR WORK grep (`CommonApp` over Server: nothing; control over Panel: rows) and its `x329` name check over `<project>/1_Project_Definition/Briefs` as they stand now.
5. Tool sha256 of every file in `kitA-tools` (for S6), and whether they are byte-equal to the copies X330's lane used today (`<project>/.tools/b2754b-x330/gate` if present).
6. Partition today: X330 and X328 have LANDED. Check `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/cockpit/cockpit.sh status` (read its header first; use only the read verb) for any live OXPd2 pane; read `<project>/.tools/heavy-slots`; list `<project>/.tools/` lane folders with today's modification times.
7. The PREDICTED rules count (kit says 1145 + 3 = 1148): re-derive from the new run's rules count + the kit's 3 new files.

## Outputs
A. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2754A2_SEAT-X329_oxpd2-cp1-info-guide-pages.md`: the kit, re-based. Change ONLY what the measurements require: BASE line, Step 8's hosted line numbers (`--total`, `--rules`, skips, unit, floor, guards, BASE run id), moved line numbers, OWNED PATHS rows if a landing changed them, the PARTITION section (X328 and X330 landed: say so; keep or drop the X328 clauses in PARTITION and Step 8 with a stated reason), Q-5's default (now: push when green, if nothing else blocks). Keep the Stamp slots EMPTY (Tuesday fills them) and the last line `READ-WHOLE-BY-TUESDAY: ____`. The launch line's kit path becomes the new file name. Mark each changed fact MEASURED with a sidecar `<kit A2>.measured` beside it (copy the shape of the old `.measured`). Keep it at or under about 10.5 KB. Write by temp file then `os.replace`.
B. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2762_DRAFTER-REPORT.md`: FIRST LINE `STARTABLE: YES|NO <reason>`; then BLUF; a table of every changed fact (old -> new, instrument); every SAME check; anything the kit now gets wrong that you could not fix (a STOP for Tuesday); UNMEASURED / never run; outside the fences (writes and calls you made). Run `python3 -I /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py <kit A2>` (read its header first; it is read-only) and quote its last line and rc.

## Fences
No build, no test run, no push, no PR, no Jira, no mail, no message to any human, no Azure, no printer. No secrets read or printed. Never delete: move to `.../d2762/_quarantine/`. Counts carry a control. If something blocks the whole job, write the report with `STARTABLE: NO` and the reason, and stop.

Time box: about 30 minutes.
