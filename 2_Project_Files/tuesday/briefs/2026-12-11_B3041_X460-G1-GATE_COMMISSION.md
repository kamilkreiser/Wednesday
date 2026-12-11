# COMMISSION B3041 (Tuesday s547, Fri 2026-12-11): G1 round 1, TWO readers, OXPd_2 X460 (Lane UP1: BACKLOG 472, a held-job row's Print button posts its job; 303 m2 for records only; 314 left out). Read only except your own verdict file.

You are ONE of two readers; your prompt says A or B. Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3041_verify/VERDICT-X460-<A|B>.md` (create the folder), last line exactly `VERDICT B3041<A|B>: GO` or `VERDICT B3041<A|B>: NO GO <one line>`. Write a first line early and keep the file current. Reply to Tuesday under 60 words.

## Subject
- Repo datasecau/OXPd_2. Main `e4f7ee50e4b795ec791e9f508ab205379f5f7a85`. Branch `b3039a/x460-oxpd-up-pick-page-row-print` at `ac44339bc5a65aef5ea8a8cf69d11d7315684fb1` (one commit, ahead 1 behind 0; six files, all modified: `src/Datasec.Suite.Panel/Apps/UniversalPrint/{HeldJobsPage.cs,README.md,UniversalPrintLayout.cs,UniversalPrintPaths.cs}`, `tests/Datasec.Suite.Panel.UniversalPrint.Tests/{PageScan.cs,UniversalPrintPageTests.cs}`), read by Tuesday s547 by gh GET compare. Re-read both by GET and print them.
- Clone (read only; `git --no-optional-locks` read verbs only, never fetch/checkout/commit/worktree): `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3039a-x460/clone/` (print its HEAD, expect ac44339b). Its `../logs/` and `../gate/` are read only. No dotnet runs (the seat's runs are relayed from STATUS; say so). GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Kit (read whole, it is stamped): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3039A_SEAT-X460_oxpd-up-pick-page-row-print.md`; drafter report `.../2026-12-11_B3039A_DRAFTER-REPORT.md`; the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-11_B3039A_X460_STATUS.md` (whole); BACKLOG items 472, 303 and 314 in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md`; `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`. Read-only context the kit names: `src/Datasec.Suite.Panel/PanelAssets.cs` (the submit script), `src/Datasec.Suite.Server/Panel/UniversalPrintRoutes.cs` (what the host reads), `tests/Datasec.Suite.Server.Tests/PanelUniversalPrintCellTests.cs`.

## Reader A (whole lane)
1. The diff `e4f7ee50..ac44339b` against the kit's RULES and frozen texts. Any change the kit did not name is a finding.
2. Every changed comment and README sentence is TRUE at ac44339b (cite file:line).
3. The new or changed cells call the product, go red without what they pin (mutants in STATUS, relayed), and their expected lines are right. Q1 (a) as stamped: `id` and `form` join ONLY the UP copy of the page scanner; confirm the other copies are unchanged.
4. BACKLOG 472 met or open, quoting its words; 303 m2 records-only claim; 314 left out with the kit's reason.
5. **PR body draft** under `## PR BODY` (what changed, cells, mutants as measured by the seat (relayed), hosted numbers from STATUS (relayed), NOT RUN, records line). No seat ids, B-numbers or person names; ASCII only; no code fences.

## Reader B (adversarial)
1. With the PanelAssets script disabling the buttons of the form being sent: does each row's Print now post `job` (and whatever else the host reads at UniversalPrintRoutes) on a real submit? Walk it in the HTML the layout emits. If the fix uses the HTML `form` attribute or any feature an old embedded browser may ignore, say what the printer's browser would post if it ignored it (the drafter's Q2: the form attribute is UNMEASURED on the M577; Sunday's test checks Print). Grade that residual honestly: a Major if the fallback silently prints the wrong job or nothing with no error.
2. The handle in a hidden field or value: is it HTML-encoded at the point of output? Could one row's form post another row's handle (shared ids, duplicate `id` values across rows)? Does the host still authorise the handle against the signed-in session (read the route; do not assume)?
3. Does widening the UP page scanner to allow `id` and `form` weaken a check that guarded something else (what did the scanner refuse before, and why)?
4. Hosted: check-runs on ac44339b by GET and STATUS's hosted line (total 6286 = T+1, skipped 4/21, unit/floor 168, rules 1217). Any seat id, B-number, person name or non-ASCII in the commit message or files.

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine); never `cd`; never type a clock (print `date`); no GitHub writes; no writes anywhere under `!CODING`. Severity: Blocker/Major/Minor/Info; GO = no Blocker or Major.
