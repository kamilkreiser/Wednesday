STARTABLE: YES — lane PK, seat X286: 347, 332 and 311 open at main dea675b3 and frozen in 10 edits over 4 files; 280 DROPPED (its R03 and Script parts landed by PR 175; the rest is a cross-lane restyle).
READ-LIST: about 154 KB for the seat's whole boot read (98904 B of named files and ranges + the kit's 55008 B), under the 250 KB bound.
KIT: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2676A_SEAT-X286_oxpd2-panel-hub-readmes-and-h07-347-332-311.md`, 55008 B (under the 60 KB target), 8 unfilled stamp slots (S1 to S7 and READ-WHOLE). Sidecar `.measured` beside it: 97 claims, 97 measured; `stamp_check.py <kit>` rc 0; `stamp_check.py --selftest` rc 0 (`selftest: OK`).

## BLUF
- **Seat X286** (free: `ls briefs | /usr/bin/grep -c -i X286` 0, control X285 3). Branch `b2676a/x286-panel-hub-readmes-and-h07`. Size M (really S of text plus one cell), one heavy slot, Opus C2 (`model-routing.md:92`), ONE G2 gate (`:109`).
- **The change:** the Panel module README (347: the SharePoint and Teams scan pages and the Mailflow new-email form are served), the Hub README and `HubPaths.cs` summary (332: what the host serves of the hub and what its Microsoft path answers), Hub README Not built (311: H3 and H7 named as the approved design names them), cell H07 rewritten (311: all 42 hub pages scanned through one finder, and the planted control runs that same finder), the never-called helper `Classes` removed (311). Hosted total unchanged (5151 -> 5151), rules unchanged (1129).
- **Mutants:** 2 (an H2 page and an H4 page at Large carry a word of another method). Only the new H07 can see them. RP-H shows that BASE's H07 misses one of them.

## DIFFERENCES FROM THE SWEEP (my read at source wins)
1. **Base moved 2e356dc0 -> dea675b3** (`compare` ahead 6, behind 0, 34 files = PRs 196 to 201, GET). Of the PK row's 45 files only `src/Datasec.Suite.Panel/README.md` changed. PR 198 rewrote the Pages list's launcher bullet (`@@ -11,7 +11,9 @@`) and left 347's opening (`:6`-`:9`) and Not built (`:95`-`:97`) as they were: **347 is NOT fixed by PR 198**. PR 200 touched 0 PK paths (its 7 files are `SV/**` and `ST/**`). Tree 1129 files (PR 200 added one).
2. **347 grew:** since PR 200 the host also serves the SharePoint scan page (`ServerHost.cs:208`-`:209`). The item text says the SharePoint scan "is still not served". The frozen text names all three as served.
3. **280 is DROPPED from PK.** The sweep CARRIED "the colour finder (R03), the line ends of `PanelAssets.cs`". Both landed with PR 175: BACKLOG `:2169` evidence; at BASE `PageRuleTests.cs:16` holds 148 named colours and R03 has the seven/eight-digit rows; `PanelAssets.cs` uses plain literals and has 0 CR. What stays open (`:2165`) is the restyle of the landed `.v1` pages by their own build steps. Those pages are `SignOutPage` and `ErrorPage` (PK), `LauncherPage` (excluded from PK) and the OneDrive pages (OXA). That is a design build, not this lane's (Q-P1).
4. **311's module-README half and 332's Pages-list half had already landed** (BACKLOG `:2428` and `:2591`). The kit builds only the open halves.
5. **One more stale sentence in the lane's paths:** `Hub/HubPaths.cs:5` says "The host's routes for these paths are not built yet". It is folded into 332 as E06.
6. **BACKLOG moved** since the sweep's copy (`d056cada` -> `5cbe02f2`, the R421/R422 passes). The four items' lines are `:2162`, `:2421`, `:2584` and `:2696`.

## RE-MEASURED (instrument; control)
- main = `dea675b3...` (ls-remote and commits/main, 03:24 and 03:32); check-runs 7 of 7 success; open PRs 0.
- BASE's push run 47539840011 (job logs by GET): linux/windows `total: 5151`, skipped 4/21, `failed: 0`, guards 48/49 (46/47 oxpd1); rules `Ran 162 tests`, floor 162/162, `RULES: clean (1129 files)`.
- Items at BASE: 347 `PN/README.md:8` and `:95`; 332 `Hub/README.md:5`, `:28`, `:29`, `HubPaths.cs:5`; 311 `Hub/README.md:50`-`:51`, H07 `HubPageTests.cs:138`-`:159` loops `Combos()` (prompts only), `Classes` 1 line (its definition). Census pattern (in the kit) 8 at BASE, 0 after; control `host serves` 3 after.
- Host facts behind the frozen text: `ServerHost.cs:196`-`:198`, `:208`-`:217`; `PanelRoutes.cs:797` (Microsoft-only prompt at Standard), `:810` (503 General error page). `HubPaths.(Confirming|LinkBadge|Cancel)` appears in 0 route lines.
- Design names: `Panel_Screens_v2/screens.tsv` rows 4 to 8 and 12; `01_Panel_Screens_v2.md:139`, `:143`.
- Frozen group: `edits_x286.py proto` -> 10 of 10 `OLD-count 1`; a second `apply` refuses rc 1. Expected diff: 173 lines, 38 added, 41 removed. A fresh `git init` repo with `git apply` of the diff gives `equal 4 of 4` to AFTER (control: base differs). Added lines: 0 non-ASCII, 0 trailing space; `words.py` clean (control 13 of 13); B-number/seat-id 0 (controls 2); `oxpd2` 0 (control 1); banned calls 0; `rawcheck` 0 (control opener 2, close 0); gitleaks `no leaks found` (planted control `leaks found: 2`).
- Mutants: `--list` -> `LIST: 2 mutants, 1 suites, 1 cells`; `apply`/`undo` of both on a scratch repo -> `equal True`.
- Toolchain: dotnet `10.0.404` (drive-local), gitleaks `8.30.1`. `heavy-slots` = `2\n`, 0 lock names at 03:25. `matching-refs/heads/b2676a` 0 (control `heads/b26` 27). `.tools` x286|b2676 0 (control x28 6). Briefs x286|b2676a 0 (control x28 19).

## DISJOINTNESS (program, controls firing)
- `fleet/state/s435/d2676a/disjoint2676a.py` (a copy of `disjoint2657.py`'s `owns()` and the PK/OXA rows, with R423's files) over the 1129-file tree printed: PK row 45, OXA row 63; KIT 4 of 4 in tree, 4 in the PK row, 0 in the OXA row; the mutant files are 2 of 2 in the PK row.
- Pairs PK/OXA, PK/R423, KIT/OXA, KIT/R423 and OXA/R423: `pairs 5 overlapping 0`. All 4 controls `True`.
- The sweep's own `disjoint2657.py`, re-run on a copy over this tree: `pairs 136 overlapping 0`, `43 of 43`, all controls `True`.
- Lane B's kit (`2026-12-06_B2676B_SEAT-X287_...`, now present) lists 9 `M` paths, all under `PN/Apps/**` or `src/Datasec.Suite.Jobs/README.md`. It names none of my 4 paths. It lists `src/Datasec.Suite.Panel/README.md` only as a path it must NOT change.

## D-DECISIONS (in the kit)
D1 drop 280. D2 the H07 form (`Pages(profile)` x 3 profiles = 42 pages; the finder `OtherMethods` shared by the probe and the control; word list unchanged). D3 remove `Classes`. D4 the texts as frozen. Step 6 follows the ledger's 2026-12-05 false-STOP row: the compare is the AFTER hashes plus the expected diff applied to BASE in a fresh repo. The ordered +/- compare is advisory only.

## Q-QUESTIONS FOR TUESDAY (each with its default)
- **Q-P1 (STOP-CLASS):** drop 280 from this lane. Default: yes, dropped.
- **Q-P2 (STOP-CLASS):** H07 scans 42 pages through one finder that the planted control also runs. Default: yes.
- **Q-P3 (STOP-CLASS):** remove `Classes`. Default: yes.
- Q-P4: texts as frozen. Default: yes.
- Q-P5: ONE G2 gate. Default: yes.
- Q-P6: Opus C2, round 1 of 2. Default: yes.
- Q-P7: names, READY at Step 0 + 150, launch when a slot is free. Default: yes.
- **7 Qs, 3 of them STOP-class (Q-P1, Q-P2, Q-P3).**
- **For Tuesday, not a Q of the kit:** records seat R423 (B2675A) item 4 may file "stale README sentence" owed items. 347 and 332 are this lane's: R423 should not open a duplicate item for `PN/README.md` or `PN/Hub/README.md`. The app READMEs (`Apps/{SharePoint,Teams,Mailflow}/README.md:5`-`:7`, still "no route of the host serves the scan page / new-email form") are lane B's files. Whether X287 fixes them is lane B's report to answer.

## UNMEASURED
- Nothing was compiled. Every test number is PREDICTED.
- H07's green rests on DERIVED reasoning: no H2/H4 text holds a list word, read in `HubStrings.cs:103`-`:132`.
- The mutants' MATCH and RP-H's `Failed: 0` were NEVER RUN.
- The Hub executable's BASE total was not measured (the seat records it).
- Pane state and the live slot holders are Tuesday's S3.
- Whether lane OXA lands first does not affect this lane (disjoint).

## OUTSIDE THE FENCES (disclosure)
- I wrote only the kit, its sidecar, this report and files under my scratch `fleet/state/s435/d2676a/`.
- In scratch, `git init` made two repositories (`proto-git`, `applyrepo`) for the prototype and the apply check. Both are my own folders, not a project repo.
- A first `git apply` attempt in a plain scratch folder (`applycheck`) silently changed nothing (rc 0). Nothing was written elsewhere: I checked the TUESDAY root and `git status`.
- No `cd`, no `/tmp`, no build or test, no lock, no az/ssh/docker.
- GitHub reads were GET only, under OXPd's own GH_CONFIG_DIR.
- BACKLOG was read by copy only.
- No Jira and no card read. No `decision_queue.sh` in any form.
- The ledger was read by row headlines for 2026-12-04 to -06; the s417 row was opened whole.
- No HPSM, NexusAI, MPS or Composer read. Nothing of Log Analytics.
- Nothing of lane B was written.

LAST READ: Sun  6 Dec 2026 03:32:20 AEDT
