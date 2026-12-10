# COMMISSION B3031 (Tuesday s543, Fri 2026-12-11, after the 08:37:27 GET): G1 round 1, TWO readers, OXPd_2 X453 (Lane R, panel rail: BACKLOG 488, the rail no longer links apps switched off for the session). Read only except your own verdict file.

You are ONE of two readers; your prompt says A or B. Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3031_verify/VERDICT-X453-<A|B>.md` (create the folder), last line exactly `VERDICT B3031<A|B>: GO` or `VERDICT B3031<A|B>: NO GO <one line>`. Write a first line early and keep the file current. Reply to Tuesday under 60 words.

## Subject
- Repo datasecau/OXPd_2. Main `bd3625cf5cfa76ec0d7c990b814aefd0184e37c1`. Branch `b3030a/x453-oxpd-panel-rail-switched-off-apps` at `4fa8e8fb489ac26111d20b3e6cfd02144c1b1a83` (one commit, ahead 1 behind 0; 4 files, all modified: `src/Datasec.Suite.Panel/PanelShell.cs` +32 -1, `src/Datasec.Suite.Server/Panel/PanelRoutes.cs` +7 -1, `tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs` +25 -0, `tests/Datasec.Suite.Server.Tests/CommonRoutesCellTests.cs` +27 -0); check-runs linux, rules, secret-scan, windows all success. All read by Tuesday by gh GET at the time above.
- Clone (read only; `git --no-optional-locks` read verbs only, never fetch/checkout/commit/worktree): the lane folder `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3030a-x453/` (find the clone; print its HEAD, expect 4fa8e8fb). Its `logs/` are read only. You may copy files into your OWN scratchpad. Do NOT run dotnet builds; reason from the code and the seat's logs. GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Kit (read whole): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3030A_SEAT-X453_oxpd-lane-r-panel-rail-switched-off-apps.md`; drafter report `.../2026-12-11_B3030_DRAFTER-REPORT.md`; the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-11_B3030A_X453_STATUS.md` (read whole: red-first, MUTANTS, FOR RECORDS); BACKLOG item 488 in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` (read whole); `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`; C-375, C-376, C-386 to C-388 in `1_Project_Definition/CLARIFICATIONS.md`.

## Reader A (whole lane)
1. The diff `bd3625cf..4fa8e8fb`: print it and hold it against the kit's Rules 1-3 and frozen texts T1-T10, M1-M5. Any change the kit did not name is a finding; any behaviour change beyond the rail's marking is at least Major.
2. Every new summary or comment is TRUE at 4fa8e8fb: cite file:line.
3. Cells F11 and CI14: each calls the product (PanelRail.Render and the real host route), would go red without what it pins (mutants mRailRead, mKeep, mLeak in STATUS, relayed), and has a meaningful control. Do the playbook cells (PB01-PB12) and every existing rail cell still read unscoped renders, unchanged?
4. BACKLOG 488 met or open, quoting its words (fix shape: no link to a switched-off app; red at BASE).
5. **PR body draft** under `## PR BODY` for the squash (what changed, cells, mutants as measured by the seat (relayed), hosted numbers from STATUS (relayed), NOT RUN incl. device/browser render, records line). No seat ids, B-numbers or names of people; ASCII only; no code fences.

## Reader B (adversarial)
1. `[ThreadStatic]` scope in PanelRail.Render: is every rail render that should be scoped done synchronously on the thread that set it (WriteAsync's `render()`)? Any await, continuation, parallel render or nested Render that could leak the set to another request's page, or lose it? Is `finally` restore correct under an exception and under nesting?
2. `HttpContext.Items` keyed by the private object: is it set on every route that draws a rail for a live session (all `LiveSessionAsync` callers), and never for a request whose session was ended (sign-out, broker refusal)? Could a stale or wrong session's apps be applied?
3. Who else can call `PanelRail.Render` (public) with a value they choose, and what can they do with it? Is a switched-off app still refused by its own gate (403) independent of the rail (the rail is display, not enforcement)?
4. Hosted: check-runs on 4fa8e8fb by GET and STATUS's hosted line against S2 moved main (total 6285, rules 1217, unit 166 floor 166, skipped 4/21). Any seat id, B-number, person name or non-ASCII in the commit message or files.

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine); never `cd`; never type a clock (print `date`); no GitHub writes; no writes anywhere under `!CODING`. Severity: Blocker/Major/Minor/Info; GO = no Blocker or Major.
