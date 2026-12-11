# B3108 — OXPd_2 next-lanes sweep (in-session Opus, READ-ONLY), commissioned by Tuesday s567 2026-12-12

## Why
Kam, live board 2026-12-11 10:08 (verbatim): "Please do as much as you can. Please build universal print and everything else you can. as many agents as you can and I will test Sunday around midday". Standing rule to 2026-12-25 (lesson 0_Brain/learnings/2026-12-09_oxpd-as-many-agents-as-possible-standing-to-christmas.md): run as many OXPd agents as the code partition, one heavy slot (heavy.py) and load allow. Scope ruling 2026-12-09 15:36: focus on the M577's OXPd 1.x path (1.8 + 1.9); OXPd2-only lanes are HELD.

## Job
Find the next agent-actionable OXPd_2 lanes and say which can start NOW beside the live lane, with no shared path.
1. Project: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (READ-ONLY: read files, git read verbs only; GitHub by `gh api -X GET` with `GH_CONFIG_DIR=<project>/4_Credentials/.gh-config`, repo datasecau/OXPd_2; never write, fetch, checkout or comment anywhere). Read `<project>/CLAUDE.md` whole first.
2. Sources, read as needed: `<project>/1_Project_Definition/BACKLOG.md` (newest items 508-521 came from records seat R459 tonight), `CLARIFICATIONS.md` (search, do not read whole: it is ~4500 lines), the Briefs folder's newest STATUS/VERDICT files, main at 16066f1a7907f116d255acfae6a6fecd4f98d05f (tree by GET). Tuesday's plan files: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-27_B2156_OXPD-ALL-APPS-BY-CHRISTMAS.md` and `2026-11-27_B2154_OXPD-WORKING-COPY-PLAN.md` if present (dated: re-check every claim against main).
3. LIVE lane to stay clear of: seat X487 (kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3105A_SEAT-X487_oxpd-flow1-serverhost-wiring.md`, its OWNED PATHS section: 13 paths under src/Datasec.Suite.Server, src/Datasec.Suite.Adapters.Oxpd1.Agents/Security, tests/Datasec.Suite.Server.Tests). It is HEAVY (Server.Tests).
4. For Universal Print first, then each other candidate: what exists on main (paths, by GET), what the backlog/clarifications say is next, whether it needs anything from Kam (licence, tenant, app registration, device run, HP contact: those are cards, not lanes), whether it is OXPd 1.x or OXPd2-only (held), its owned directories, heavy or light, and whether it shares any path or test project with X487.
5. Also list records-only work owed (e.g. `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/README.md` lines 11-12 are stale per drafter B3105 D6), as one possible R lane.

## Output
ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3108_OXPD-NEXT-LANES-SWEEP.md`. First line `STARTABLE NOW: <lane ids or none>`. Per lane: FOUND / TESTED (what you read, what you did not) / HOW (instrument, controls). Each fact names the file:line or GET it came from; anything you could not establish is written as such, never guessed. Rank by: serves Kam's Sunday test or the Christmas working copy, then disjointness from X487, then light before heavy. Last line exactly `SWEEP B3108: DONE`.
No code, no kit, no message to anyone, no Jira, no write outside that one file.
