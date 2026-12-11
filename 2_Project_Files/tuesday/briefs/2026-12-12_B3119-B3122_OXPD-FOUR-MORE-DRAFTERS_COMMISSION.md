# COMMISSION B3119-B3122 (Tuesday s569, Sat 2026-12-12): four more in-session Opus kit drafters for OXPd_2

Why: as `2026-12-12_B3114-B3117_OXPD-FOUR-DRAFTERS_COMMISSION.md` (read its "Rules binding every lane" section WHOLE: they bind you, with the changes below). Sweep B3117 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3117_OXPD-BACKLOG-WIDE-SWEEP.md`, read WHOLE first) names four lanes STARTABLE now: RG, LAB, ONB, PNL.

Changes to the binding rules:
- Main is now `fc48e96ccb54ed68b75d74865a403fe4208135c8` (PR 319 merged; re-measure). PR 319's files are no longer taken.
- The partition is against X490's 13 owned paths and Datasec.Suite.Server.Tests, AND the lanes T1 (kit B3114A) and C1 (kit B3115A) as B3117 lists them, AND the other three lanes of this commission. By program, with a planted control that fires.
- BACKLOG.md is at the PROJECT ROOT (`<project>/BACKLOG.md`), not under 1_Project_Definition (B3117 measured this).
- If a kit's change can move X490's hosted totals (`--unit`/`--total`) when it lands first, say so in a FOR TUESDAY line with the numbers.

You are ONE lane; your prompt names it. Outputs in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`: the kit (+ `.measured`), and a report whose first line is `STARTABLE: ...` and last line `DRAFT <B-id>: DONE` or `DRAFT <B-id>: BLOCKED <why>`.

- **B3119 — kit B3119A, seat X493, lane RG (release guard)**: B3117's lane RG (items 501, 274; python tests only, no heavy slot). Kit `2026-12-12_B3119A_SEAT-X493_oxpd-rg-release-guard.md`; report `2026-12-12_B3119_DRAFTER-REPORT.md`.
- **B3120 — kit B3120A, seat X494, lane LAB (lab timing cells)**: B3117's lane LAB (items 267, 292 R07 half, 260 part 1, 250 part 4, 228). A change to a flaky/slow cell needs its before/after timing measured by the seat, never predicted as fact. Kit `2026-12-12_B3120A_SEAT-X494_oxpd-lab-timing-cells.md`; report `2026-12-12_B3120_DRAFTER-REPORT.md`.
- **B3121 — kit B3121A, seat X495, lane ONB (onboarding cells, tests only)**: B3117's lane ONB (items 229, 259 parts 1-2). Kit `2026-12-12_B3121A_SEAT-X495_oxpd-onb-onboarding-cells.md`; report `2026-12-12_B3121_DRAFTER-REPORT.md`.
- **B3122 — kit B3122A, seat X496, lane PNL (Panel.Tests summaries)**: B3117's lane PNL (items 497, 500). Kit `2026-12-12_B3122A_SEAT-X496_oxpd-pnl-panel-summaries.md`; report `2026-12-12_B3122_DRAFTER-REPORT.md`.
