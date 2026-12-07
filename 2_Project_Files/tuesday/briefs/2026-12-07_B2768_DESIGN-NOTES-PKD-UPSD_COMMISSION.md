# COMMISSION B2768 (Tuesday s471, Mon 2026-12-07 late evening): TWO OXPd design notes (beside lanes PKD and UPSD of sweep B2752). Read-only toward every repository; no code, no kit.

Read whole first: sweep `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2752_SWEEP.md` §3 rows B1 (PKD) and B2 (UPSD), which give each note's ticket sentence; `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` items 389, 390, 391, 392 (headings `NNN. - [ ]`); the OXPd project's `CLAUDE.md`; `/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` row "OXPd EMULATED CLIENT ENVIRONMENT" (the 12-03 grant; it is the only authority an Azure store could rest on).

Code is read at OXPd_2 main **3db58c9373fb271efa0d5e91b60f7a2de907354d** by GitHub GET or `git show <sha>:<path>` (read verbs only in that checkout: never fetch, checkout, worktree or status without --no-optional-locks). Every code claim carries path:line at that sha.

Outputs (in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`):
1. `2026-12-07_B2768A_PKD-PANEL-KEY-DESIGN.md`: where each device's panel key is made and kept and how the button register writes it; whether a server-issued value can make the proof single-use; how the start bound keys on the device the key proves (both entries, PR 223 Minor-A, C-341). Each choice a Question with a default; build lanes split by FILE with owned paths.
2. `2026-12-07_B2768B_UPSD-AUTO-RELEASE-STORE-DESIGN.md`: the store that keeps each user's auto-release choice keyed by the session's own user only (item 392; `ServerHost.cs` `NotWiredAutoRelease` line by your read); where it lives, its failure class, the settings link from the pick page, the uncovered branches; build lanes split by file. Any Azure resource is named with its monthly cost estimate and marked as needing the board line the 12-03 grant requires (Tuesday posts it, not you).

Each note ends with FOUND / TESTED (and what was NOT) / HOW, and a last line `DESIGN B2768A: DONE` or `DESIGN B2768B: DONE`. Opus. Reply under 80 words naming both files and byte counts.
