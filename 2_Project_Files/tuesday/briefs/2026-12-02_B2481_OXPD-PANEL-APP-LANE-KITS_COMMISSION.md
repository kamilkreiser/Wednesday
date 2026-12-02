# COMMISSION B2481 (Tuesday s364, 2026-12-02): draft the build kit for ONE OXPd panel lane from the B2474 plan

This one file commissions FOUR read-only drafters in parallel. Each drafter does exactly ONE row of the table below (the row named in the prompt that launched it) and ignores the others. The four share a scratch root; each writes only under its own sub-folder.

**You are a read-only drafter.** Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` whole first; it binds you. `<OXPd_2>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`. `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`. Model: Opus (the project's `CLAUDE.md:7`). Time box about 75 minutes.

| Row | Lane (plan B2474 section 2) | Seat | Kit path you write | Report path | Scratch |
|---|---|---|---|---|---|
| A | L4 ONEDRIVE v2 (OXPD2-78) | X194 | `<T>/2026-12-02_B2481A_SEAT-X194_oxpd2-panel-onedrive-v2.md` (+ `.measured`) | `<T>/2026-12-02_B2481A_DRAFTER-REPORT.md` | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s364/d2481a/` |
| B | L5 SHAREPOINT v2 + L6 TEAMS v2 (OXPD2-79), TWO kits, one per lane | X195 (SharePoint), X196 (Teams) | `<T>/2026-12-02_B2481B_SEAT-X195_oxpd2-panel-sharepoint-v2.md` and `<T>/2026-12-02_B2481B_SEAT-X196_oxpd2-panel-teams-v2.md` (+ `.measured` each) | `<T>/2026-12-02_B2481B_DRAFTER-REPORT.md` | `.../fleet/state/s364/d2481b/` |
| C | L7 MAILFLOW v2 (OXPD2-80) | X197 | `<T>/2026-12-02_B2481C_SEAT-X197_oxpd2-panel-mailflow-v2.md` (+ `.measured`) | `<T>/2026-12-02_B2481C_DRAFTER-REPORT.md` | `.../fleet/state/s364/d2481c/` |
| D | L2 STATES (OXPD2-70; ST-01 to ST-14 and C8) | X198 | `<T>/2026-12-02_B2481D_SEAT-X198_oxpd2-panel-states-v2.md` (+ `.measured`) | `<T>/2026-12-02_B2481D_DRAFTER-REPORT.md` | `.../fleet/state/s364/d2481d/` |

Each kit gets its REQUIRED `.measured` sidecar (`python3 -I /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, exit 0). The report's first line is `STARTABLE: YES` or `STARTABLE: NO <why>`.

## The authority (live board, verbatim; Tuesday read these lines at 17:48 by `kam_rulings_today.sh`)
- Kam, 2026-12-02 15:53, card `datasec-oxpd-v2-screens-gate-b-1202`: "a — Approve the v2 screens for build". Option a's detail (RELAYED from the B2474 plan line 6): "Build starts from these pages, phase-2 screens included in the design but not built first; sizes stay provisional until the M577 is measured."
- Kam, 15:54: "pales screens approved. go ahead and build".
- Standing: OXPd first until Christmas; as many agents as the code partition allows (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 18; open it and confirm the line still says so).

## Read first (at source; cite lines)
1. The plan: `<T>/2026-12-02_B2474_PANEL-PAGES-PLAN.md` WHOLE. Your lane's row in section 2, the breaches in section 2 that name your lane (from both sides), the page check in section 3 (static, no Chrome), and the Jira list in section 4.
2. The approved screens: `<OXPd_2>/1_Project_Definition/Panel_Screens_v2/` (`01_Panel_Screens_v2.md` sections naming your ids, `prototype/r<WxH>-<ID>.html` for your ids at all four profiles, `ds.css`, `relative_mm.tsv`, `profiles.tsv`). **Never take a size from `screens.tsv`: gate B2469 F1 found its `target_min_px` and `text_min_px` columns swapped in all rows.** First-release only: T4, M4, M5, C7 are phase 2 (drawn, not built).
3. **The shell your pages sit in is NOT on main yet.** It is X192's head `61e8098f95191e62d4c83339dbf9e5b876617028` (branch `b2474/x192-panel-shell-v2`, PR 131, gate `<T>/2026-12-02_B2480_verify/VERDICT.md` GO WITH FINDINGS, landing pending its checks). Read the frame, the stylesheet, the profile code, the widened `PageScan.cs` in `tests/Datasec.Suite.Panel.Tests/` and the legacy `.v1` block AT THAT HEAD by GitHub GET (`gh api repos/datasecau/OXPd_2/contents/<path>?ref=61e8098f...` with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`). Read B2480's F1 (the design system's element rules change the landed pages' look; the app lanes restyle them).
4. The scaffold X193 (head `97e84e32d91dc90f9b8d1fde245bfab44e60bef2`, gate `<T>/2026-12-02_B2477_verify/`) lands after X192; it adds empty Hub, Common and UniversalPrint test projects. Row D: decide from the plan whether States tests live in `Panel.Tests` (serial with L1) and say so.
5. Your app's code on main `4d19333ac10e218f140677ea294006b5324d4d5e` (GET): its `Apps/<App>/` folder, its README, its test project, the landed Server cells that assert its markup (`tests/Datasec.Suite.Server.Tests/PanelCellTests.cs`, e.g. line 275 for OneDrive's browse link).
6. The form: X192's kit `<T>/2026-12-02_B2474_SEAT-X192_oxpd2-panel-shell-v2.md` (newest landed-form OXPd kit: HEAVY, MUTANTS, COMPILE FIRST, G2 gate, PRIOR-WORK CHECK). Copy its structure, its runner and slot lines, its pre-push partition rule and its STOP set.

## What each kit must carry
1. BASE: write it as `<BASE>` with the rule "Tuesday re-pins BASE at the stamp to main after PR 131 (X192) and X193 have landed; the seat STOPs if `git merge-base --is-ancestor 61e8098f... <BASE>` fails". Do not guess the merged sha.
2. The lane's owned paths (only it writes) and the breaches from the plan, each with its default (row A: keep the exact `<p><a href="/panel/onedrive/browse">` markup or name `PanelCellTests.cs:275` as the one allowed outside edit; new OneDrive routes go in a new `Apps/OneDrive/OneDrivePaths.cs`, never the root `PanelPaths.cs`). The `PageScan.cs` copy rule: the lane copies the `Panel.Tests` copy at X192's head byte for byte into its own test project and widens only what its pages use. No new `PanelText` value without a census of every app test project.
3. Per page id: the renderer it changes or adds, the approved prototype file it must match, the static checks of plan section 3 (structure, tokens, text, sizes) as cells, with a must-succeed case and a red-proof mutant each.
4. Moving the lane's landed pages off the `.v1` legacy block onto the design system (and what of `.v1` remains for other lanes).
5. PRIOR-WORK CHECK: what each landed renderer does today and why (from the project history and C-entries), kept unless the v2 screen changes it.
6. The G2 gate tier, and the line that the round ends at READY FOR QA; no merge, no deploy, no device, no Azure, no Chrome.

## Binding lines
No `cd`; quote every path. Every recursive search under `<OXPd_2>` carries `--exclude-dir=Source_Documents --exclude-dir=3_Access_Keys --exclude-dir=4_Credentials`. Never type a clock (print `date`). GETs only on GitHub and Jira; you write nothing in `<OXPd_2>` and nothing on any board. No Chrome, no device, no Azure. Other live OXPd work at commissioning: PR 131 (X192 shell) waiting on checks; X193 (scaffold) to open after it; three sibling drafters of this commission (rows A to D), each writing only its own paths. If your lane cannot start after those two landings, say exactly what blocks it and the smallest lane that removes the block.
