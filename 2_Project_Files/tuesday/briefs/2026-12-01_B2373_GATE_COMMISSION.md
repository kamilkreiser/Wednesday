# B2373 GATE COMMISSION (tier G1, in-session, Opus, READ-ONLY) -- Datasec / OXPd_2: seat X152 (kit B2365 r1 of B2356, lane N7a the host's panel and scan routes), head 56bfaefb

Commissioned by Tuesday s353 (after the 01:15 note line). Seat X152 ended `READY B2356-X152: 56bfaefbd029ec806725915f6d90897c5c6cbc06` (its STATUS last line). Tuesday verified at GitHub in the command printed 01:16:31 (gh api under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`): `refs/heads/b2356/x152-n7a-panel-routes` = 56bfaefb; compare e5322eb4...56bfaefb ahead 1 behind 0; 13 files: modified `src/Datasec.Suite.Server/Composition/LibraryWiring.cs` +12 -6, `Datasec.Suite.Server.csproj` +1 -0, added `Panel/PanelRoutes.cs` +571, `Panel/PanelScanStarter.cs` +34, `Panel/PanelSessions.cs` +233, `Panel/ScanRoutes.cs` +284, modified `README.md` +113 -12, `ServerHost.cs` +25 -5, `packages.lock.json` +3 -0, `tests/Datasec.Suite.Server.Tests/HostCellTests.cs` +1 -1, added `PanelCellTests.cs` +749, `PanelFakes.cs` +585, modified tests `packages.lock.json` +4 -0; check runs linux, secret-scan, rules, windows all completed success. Pane closed.

Since BASE e5322eb4, main has moved by three squashes of sibling panel-page lanes (Teams PR 98 -> 8e88a0e5, SharePoint PR 99 -> 7969ce0a; Mailflow PR 100 open): those add files under `src/Datasec.Suite.Panel/Apps/` and their own test projects only. Your verdict is on 56bfaefb against BASE e5322eb4; say whether anything in those page lanes changes your answers (they are not served by any route yet; X152 is the route lane).

## READ WHOLE
1. The kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2365_SEAT-X152_oxpd2-n7a-host-app-routes-r1.md` (stamped), above all FOR TUESDAY's THE G1 BRIEF (line 363 onward), the D-rows, the new cells, the mutants, OWED and the stale README sentences.
2. Tuesday's answers to the seat, which change the kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2356_X152_ANSWER-1.md` (PanelScans), `-2.md` (logging; the receiver body limit = the spool's resolved per-job cap, NOT null), `-3.md` (guard counts 34/35, totals 3592/911).
3. The STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-11-30_B2356_X152_STATUS.md` whole; the lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2356-x152/` (logs, mutants, red-first, rows file) read-only.
4. The diff e5322eb4..56bfaefb whole (gh api compare and raw files at the head), the lock-file diffs included.

## THE QUESTIONS (THE G1 BRIEF; session and secret safety first)
- Does any panel page answer without a broker-checked session?
- Can a cookie, token, form key, scan id, secret or item id reach a page, a log or the `Location` header?
- Does any POST act without the form key?
- Can a scan job outlive a refused start, an upload or a sign-out?
- Does the receiver read a body for a wrong secret? Is its body limit the spool's resolved per-job cap (ANSWER-2), never unbounded?
- Can the upload write outside the chosen folder or overwrite (the `fail` conflict rule is the library's)?
- Is `Files.ReadWrite` the narrowest scope that works? (UNMEASURED is an acceptable answer; say what would measure it.)
- Does any fake assert a device or Microsoft behaviour as fact?
- Could any cell stay green with a property broken (a mutant beyond the kit's list)?
- The hosted run on both legs at the head (totals 3592, rules 911, guards 34/35 per ANSWER-3; read the job logs).
- PROBES WELCOME (the kit asks for them): a second browser holding a copied session cookie, and a receiver POST after sign-out, both against your own scratch build's host on a port in 47780-47789, never a device, tenant or network service.

## FENCES
READ-ONLY: no write in the OXPd project, its lanes or GitHub; a scratch build or test of your own only inside your output folder's `scratch/`, no lock, no port outside 47780-47789; do NOT move or delete that scratch folder: leave it and SAY its size in your final message (Tuesday moves it out of the repo). No Jira, board or mail; never read `3_Access_Keys/` or `4_Credentials/` contents; never cd (absolute single-quoted paths; the path holds '!'); never delete; never print a password, token, cookie or secret value (the synthetic ones in the cells included). No Azure, tenant, printer or Microsoft call. Output folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2373_verify/`: `VERDICT.md` whose FIRST line is exactly `GATE B2373: GO @ 56bfaef on main e5322eb`, `GATE B2373: GO WITH FINDINGS @ 56bfaef on main e5322eb` or `GATE B2373: NO GO @ 56bfaef on main e5322eb`, findings ranked, each with FOUND / TESTED (and what was not) / HOW, and a FOR-RECORDS paragraph (no person, card or seat names); `landing.txt` with the PR title and body draft (every workflow sentence citing its `.github/workflows/ci.yml` line at the head; say nothing is deployed only with those line cites) and `gh pr merge <n> --squash --match-head-commit 56bfaefbd029ec806725915f6d90897c5c6cbc06`. Final message under 1500 characters, first line the verdict line.
