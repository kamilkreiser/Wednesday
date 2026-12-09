# B2892 + B2893: stamp prep for six staged kits from the 06:20 sweep (Datasec only), commissioned by Tuesday s509, 2026-12-09

Read-only. Each agent writes ONE output file in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/` and nothing else. Tuesday stamps; you never stamp, edit a kit, write a `.measured` file, launch, post, mail or push.

## Kits (all in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`)
- **B2892** (output `2026-12-09_B2892_STAMP-PREP-N233-N234-X389.md`, last line `B2892 DONE: <n> findings, <m> STOP-class`):
  `2026-12-09_B2868A_SEAT-N233_nexusai-rd1081-patch-refuses-unknown-values.md`, `2026-12-09_B2868B_SEAT-N234_nexusai-rd1014-part2-census-then-text.md` (NexusAI = repo datasecau/Reporting_Dashboard_Au, project `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI`, GH_CONFIG_DIR its `4_Credentials/.gh-config`; find the folder with `ls` if the name differs), `2026-12-09_B2867D_SEAT-X389_oxpd2-lab-print-stub-dispose-cuts-delay.md` (OXPd_2, main now `586ff2953b9738671fd8f7eb37f8eec6aabf734c`).
- **B2893** (output `2026-12-09_B2893_STAMP-PREP-M196-M197-C120.md`, same last-line form with B2893): `2026-12-09_B2868C_SEAT-M196_mpscalc-contract-states-manual-line-refusal.md`, `2026-12-09_B2868D_SEAT-M197_mpscalc-v4-absent-calculates-as-before-239.md` (MPS Calculator), `2026-12-09_B2868E_SEAT-C120_composer-pcomp66-rendered-scan-union.md` (Security Composer). Find each project folder under `/Volumes/Datasec_DEV/!CODING/Datasec/` and its repo from the kit.
- Each kit has a `.measured` sidecar and the drafter reports `2026-12-09_B2867_DRAFTER-REPORT.md` / `2026-12-09_B2868_DRAFTER-REPORT.md`.

## For each kit, per the checklist `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md` (read it whole)
1. Read the kit WHOLE (Read tool). Has main moved since its drafting base? (GET `commits/main` now vs the kit's BASE; compare GET; list files changed.) Item 16: frozen state words or lane/PR names the moved main falsifies.
2. Item 3: every sentence about what code/tests DO, with its source line printed at the CURRENT main (note lines that moved).
3. Item 2: who decided. For every 'Kam', 'ruling', 'product owner', 'decided' hit, run `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/decision_queue.sh show <id>` (read its header first) and check client_project + option detail name this lane.
4. Items 5, 6, 13: predicted numbers (test totals, counts, mutant OLD texts occurring once, expected reds vs the census) measured or flagged.
5. Item 14: each REFUSE AT ONCE condition: does it fire today against a correctly stamped kit? (branch/lane names already existing, etc.)
6. Item 9: grep `/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/NEXT-PICKUP-TUESDAY.md` lines 1-140 and `/Volumes/Datasec_DEV/TUESDAY/0_Brain/daily_tuesday/2026-12-09.md` for the seat id and ticket keys; report any DROPPED/HELD line. Check the ticket is still open on its board (read-only; the project's own tracker key may be sourced transiently per Tuesday's read-only tracker grant; never write to a board).
7. Holds: no HPSM-POC work (hold to end of 2026-12-10). Composer: NO deploy of a changed content release (Kam's card composer-pr85-land-held-deploys-1120); confirm C120 deploys nothing. NexusAI merges are merge-commits, never squash (its CLARIFICATIONS.md).
8. Give each kit's proposed S-slot values (BASE sha, totals) where the kit asks, as MEASURED or DERIVED, and a one-line verdict: STAMPABLE / STAMPABLE WITH CORRECTIONS (list) / NOT STAMPABLE (why).

## How
Code by `gh api .../contents/<path>?ref=<sha>` into your own scratchpad; in project checkouts git read verbs only (never fetch/checkout/worktree/status without --no-optional-locks). Every zero with a positive control. Clocks from `date` in the same command. Never `cd`. Never discard stderr. Never write under `/Volumes/Datasec_DEV/!CODING/`.
