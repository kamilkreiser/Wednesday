# COMMISSION B3043 (Tuesday s547, Fri 2026-12-11): G1 round 1, TWO readers, OXPd_2 X456 (Lane PA, panel app pages: BACKLOG 244, 249, 239, 324 code; 238, 242, 222 for records only). Read only except your own verdict file.

You are ONE of two readers; your prompt says A or B. Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3043_verify/VERDICT-X456-<A|B>.md` (create the folder), last line exactly `VERDICT B3043<A|B>: GO` or `VERDICT B3043<A|B>: NO GO <one line>`. Write a first line early and keep the file current. Reply to Tuesday under 60 words.

## Subject
- Repo datasecau/OXPd_2. Main `e4f7ee50e4b795ec791e9f508ab205379f5f7a85`. Branch `b3035b/x456-oxpd-panel-app-pages` at `1331ae86c2c80a924c83d3505f8ba0092b216100` (one commit, ahead 1 behind 0; six files, all modified: `src/Datasec.Suite.Panel/Apps/Common/Options/README.md`, `src/Datasec.Suite.Panel/Apps/SharePoint/{README.md,SharePointViews.cs}`, `tests/Datasec.Suite.Panel.Mailflow.Tests/MailflowFollowUpTests.cs`, `tests/Datasec.Suite.Panel.OneDrive.Tests/OneDriveNameCutTests.cs`, `tests/Datasec.Suite.Panel.SharePoint.Tests/SharePointPageTests.cs`), read by Tuesday s547 by gh GET compare; equal to the seat's `gate/owned_x456.txt`. Re-read both by GET and print them.
- Clone (read only; `git --no-optional-locks` read verbs only, never fetch/checkout/commit/worktree): `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3035b-x456/clone/` (print its HEAD, expect 1331ae86). Its `../logs/` and `../gate/` are read only. No dotnet runs (the seat's runs are relayed from STATUS; say so). GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Kit (read whole, it is stamped): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3035B_SEAT-X456_oxpd-panel-app-pages.md`; drafter report `.../2026-12-11_B3035B_DRAFTER-REPORT.md`; the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-11_B3035B_X456_STATUS.md` (whole); BACKLOG items 244, 249, 239, 324, 238, 242, 222 in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md`; `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`. Read-only context the kit names (OneDrive BrowsePage/ScanPage/PrintPage, Mailflow MailMessagePage, PanelShell, PanelRoutes, OneDriveV2Tests).

## Reader A (whole lane)
1. The diff `e4f7ee50..1331ae86` against the kit's RULES and frozen texts. Any change the kit did not name is a finding.
2. Every changed comment and README sentence is TRUE at 1331ae86 (cite file:line).
3. The new or changed cells call the product the HOST SERVES (the v2 renders the routes use, `PanelRoutes.cs`), not a page the host no longer serves; they go red without what they pin (mutants in STATUS, relayed: eight red as predicted, mScript 0 red; say whether mScript's 0 is by design per the kit), and their expected lines are right.
4. Each BACKLOG item met or open, quoting its words; the records-only items' claims.
5. **PR body draft** under `## PR BODY` (what changed, cells, mutants as measured by the seat (relayed), hosted numbers from STATUS (relayed), NOT RUN, records line). No seat ids, B-numbers or person names; ASCII only; no code fences.

## Reader B (adversarial)
1. The one product change, `SharePointViews.cs`: what a panel user sees before and after, for every input shape the view is handed (empty, very long, non-ASCII, markup characters, null); is every output HTML-encoded at the point of output; does any other caller of the changed member depend on the old output (enumerate callers by grep at 1331ae86)?
2. Could a cell pass while the defect it names is present (asserting on a helper copy, on v1 markup the host no longer serves, or on a substring that also appears elsewhere on the page)? Name each cell and the mutant that proves it.
3. Hosted: check-runs on 1331ae86 by GET and STATUS's hosted line (total 6289 linux / 6268 windows passed, skipped 4/21, unit/floor 168, rules 1217, guards 48/49). The rules count 1217 with 0 files added is consistent; say so or not. Any seat id, B-number, person name or non-ASCII in the commit message or files.

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine); never `cd`; never type a clock (print `date`); no GitHub writes; no writes anywhere under `!CODING`. Severity: Blocker/Major/Minor/Info; GO = no Blocker or Major.
