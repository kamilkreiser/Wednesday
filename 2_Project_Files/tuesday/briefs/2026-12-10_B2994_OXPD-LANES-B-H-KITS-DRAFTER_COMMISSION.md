# COMMISSION B2994 (Tuesday s534, Thu 2026-12-10): drafter for two OXPd build kits, X437 (Lane B) and X438 (Lane H). Read only except the output files.

Why: Kam, live board 2026-12-10 20:16:41: "Please go ahead with the build.  Build as much of the apps, site and functionality as you can"; and, in the Tuesday terminal just after the 20:28 note line: "keep going with the OXPd build as many agents as possible.  as much work in parrallel as its safe and logical". Which lanes run is Tuesday's decision from sweep B2988.

You draft kits; you do not run, stamp or launch them and you write nothing in any project folder. Outputs in `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`:
- `2026-12-10_B2994A_SEAT-X437_oxpd-lane-b-phone-signin-server.md` + `.measured`
- `2026-12-10_B2994B_SEAT-X438_oxpd-lane-h-graph-app-modules.md` + `.measured`
- report `2026-12-10_B2994_DRAFTER-REPORT.md`, last line `DRAFTER B2994: DONE` or `DRAFTER B2994: STOPPED <reason>`.
Each kit 6 to 10 KB, standalone, Stamp section with `____` slots in the template's labelled shape, last line `READ-WHOLE-BY-TUESDAY: ____`; sidecar by `python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, rc 0. If a kit file already exists, STOP and write only the report.

## Read first (whole)
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md`.
- Template: `<T>/2026-12-10_B2989A_SEAT-X434_oxpd1-action-security-agents-cells.md` (+ `.measured`, its Stamp S1 correction on C-376) and `<T>/2026-12-10_B2989_DRAFTER-REPORT.md`. Copy its shape: own clone, STATUS channel, REFUSE AT ONCE, OWNED PATHS by program, heavy.py for every dotnet call, hosted3.py, push branch only (Tuesday opens the PR and merges), PRIOR-WORK CHECK, final READY line.
- The sweep `<T>/2026-12-10_B2988_OXPD-LANE-SWEEP.md`, lanes B and H (its classes are from titles only). Read every listed item's FULL text in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` before putting it in a kit; DROP to the report any item that needs a Kam ruling, an HP answer, a device run, Azure or a tenant, or touches a path another live seat owns.
- OXPd main is now `3a52f970d0bbe6315aac50847598fd912cd51de0` (PR 289, the panel restyle, landed; GitHub GET read by Tuesday). Re-measure by `git ls-remote`. Read files at main from a read-only clone with `git show <sha>:<path>` only; if no local clone has 3a52f970, read via `gh api -X GET repos/datasecau/OXPd_2/contents/<path>?ref=<sha>` under OXPd_2's own `GH_CONFIG_DIR` (`/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config`, a directory path only: never open files inside 4_Credentials).

## Lane B, seat X437 (sweep items 433,437,438,462,463,464,466,426,229,250,259)
Dirs (confirm): `src/Datasec.Suite.Server/Oxpd1/{PanelPhoneSignIn,AgentHandlers,PhoneLink}.cs`, `tests/Datasec.Suite.Server.Tests/PanelPhone*`, `tests/Datasec.Suite.Server.Tests/Oxpd1/*`. Check against PR 289's changed paths (GitHub GET of the PR's files) and against `ActionRoute.cs` (X434/X436 do not own it, but keep it out of Lane B unless an item needs it; say so). No wiring of the Security check into a route before the 1.9 floor (Tuesday's reading of C-376). Phone sign-in behaviour Kam tested today must not change for a legal request: say per item whether it changes a reply.

## Lane H, seat X438 (sweep items 275,277,212,202,203,205,257,264,295,302,171,191,215,213,184,180,178,189,193,169,132)
Dirs (confirm): `src/Datasec.Suite.{Mailflow,SharePoint,Teams,OneDrive,UniversalPrint,Identity.Entra}` and their tests (not Panel). 21 items is too many for one seat: pick the ones that fit one session (about 6-10 hours of seat time, a 6-10 KB kit), ranked by Christmas app parity, and list the rest for a later H2 kit. No live Graph, tenant or Azure call (fakes only); any item needing one is DROPPED.

## Partition (state in BOTH kits; a foreseeable breach = STOP)
Live or planned beside: X436 (X434 fix: `src/Datasec.Suite.Adapters.Oxpd1.Agents/{Action,Security}` 8 paths + one test file, `.tools/b2992a-x436`), X435 (`build/release_guard.py`, its test, `ci.yml`, root `README.md`), R451 (`1_Project_Definition/CLARIFICATIONS.md`, `BACKLOG.md`), X439 (docs lane G: `1_Project_Definition/{Design,Registers}`, READMEs it names), X440 (lab redeploy: no repo writes). X437 and X438 own disjoint paths from each other and all of these; neither writes BACKLOG.md, CLARIFICATIONS or another seat's clone. Heavy slots: `<project>/.tools/heavy-slots` (read its value and say it); every dotnet call through heavy.py.

## Rules
Model: Opus. Never open `4_Credentials/` or `3_Access_Keys/` files; never `cd`; never type a clock (print `date`); read-only git verbs in any project. Each kit's read list at most 60 KB by `wc -c`, printed in the report. Questions for Tuesday in the report with defaults. Reply under 60 words.
