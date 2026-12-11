# COMMISSION B3046 (Tuesday s548, Fri 2026-12-11): G1 round 1, TWO readers, OXPd_2 X459 (lane AC, HEAVY, kit B3037A: app-card tap state, 5-minute idle, request timing line). Read only except your own verdict file.

You are ONE of two readers; your prompt says A or B. Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3046_verify/VERDICT-X459-<A|B>.md` (create the folder). Its last line is exactly `VERDICT B3046<A|B>: GO` or `VERDICT B3046<A|B>: NO GO <one line>`. Write a first line early and keep the file current. Reply to Tuesday in under 60 words.

## Subject
- Repo datasecau/OXPd_2. Main `30bdb7c5f146853fc1ee1117ec3f13cc67b02f54` (PR 302 landed by Tuesday; its 5 files are under Adapters.Oxpd1.Agents and its tests). Branch `b3037a/x459-oxpd-app-card-busy-idle-timing` at `501d1c17e130e31cc3e848558ac5ee26a35f0a75`: one commit on `1b9ae8c5cff9b8c289bf857bc466c91c6c6a403f` (ahead 1, behind 0 there; behind 1 on 30bdb7c5, by Tuesday's ANSWER-4 ruling, which allowed no rebase). Nine files (M PanelAssets.cs, PanelStyle.cs, Server/Panel/PanelSessions.cs, Server/README.md, ServerHost.cs, Panel.Tests/ShellFrameTests.cs, Server.Tests/PanelScreenTimeoutCellTests.cs; A Server/RequestTiming.cs, Server.Tests/RequestTimingCellTests.cs). Tuesday read them by gh GET compare, and they equal `gate/owned_x459.txt`. Re-read both by GET and print them. Also prove by compare GET that 1b9ae8c5..30bdb7c5 shares 0 paths with the nine (print both lists).
- Clone, read only: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3037a-x459/clone/` (print its HEAD and expect 501d1c17). Use `git --no-optional-locks` read verbs only; never fetch, checkout, commit or worktree. Its `../logs/` and `../gate/` are read only. No dotnet runs: relay the seat's runs from STATUS and say so. GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Kit, stamped (read whole): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3037A_SEAT-X459_oxpd-app-card-busy-state-idle-5min-timing-logs.md`. Also read: the drafter report `.../2026-12-11_B3037_DRAFTER-REPORT.md`; Tuesday's answers `.../2026-12-11_B3037A_X459_ANSWER-1.md` to `ANSWER-4.md`; the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-11_B3037A_X459_STATUS.md` (whole); the diagnosis `.../2026-12-11_B3036_APP-CARDS-DIAGNOSIS.md` (why the apps could not be tapped at Kam's 10:07 printer test); and `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`.
- Record lines Tuesday carries: ANSWER-1 (F09 end literal, D1 placement) and ANSWER-2 (mNoDrop also reds P23) were faults of Tuesday's kit stamp; ANSWER-3 set the rules count at 1219 (main's 1217 + 2 added files).

## Reader A (whole lane)
1. Check the diff `1b9ae8c5..501d1c17` against the kit's RULES and frozen texts, as amended by ANSWER-1 to ANSWER-4. Any change the kit did not name is a finding.
2. Every changed comment and README sentence must be TRUE at 501d1c17 (cite file:line).
3. Do the cells pin what they name: the tap busy state, the 5-minute idle (and that nothing still says three minutes), the timing line? Relay the mutant reds from STATUS and say whether each one matches the kit's prediction.
4. Does the change address the defect Kam hit (apps could not be tapped after sign-in), per B3036's diagnosis? Answer yes, partly or no, with the evidence.
5. **PR body draft** under `## PR BODY`: what changed, cells, mutants as measured (relayed), hosted numbers from STATUS (relayed: total 6294, rules 1219), NOT RUN (the M577 printer itself), records line. No seat ids, B-numbers or person names; ASCII only; no code fences.

## Reader B (adversarial)
1. `RequestTiming.cs` and its wiring in ServerHost.cs: what does the timing line log? Prove from code that it never logs a query string, header, cookie, token, user name or body. Can it throw or block a request? Is it ordered correctly against the other middleware?
2. The idle change in PanelSessions.cs: can a session outlive the 5 minutes, or be dropped while still in use (a race between tap and expiry)? Does `sessions.Drop` (ANSWER-2, PanelRoutes area) behave the same as before on every path?
3. PanelAssets.cs and PanelStyle.cs: does the busy state ever leave a card disabled for good (no reset on error, back or timeout)? That would be Kam's 10:07 symptom again. Is all new markup or script output encoded, and is any inline script allowed by the page's CSP?
4. Hosted: read the check-runs on 501d1c17 by GET, plus STATUS's hosted line. Look for any seat id, B-number, person name or non-ASCII in the commit message or files.

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine). Never `cd`. Never type a clock (print `date`). No GitHub writes. No writes anywhere under `!CODING`. Severity: Blocker/Major/Minor/Info; GO = no Blocker or Major.
