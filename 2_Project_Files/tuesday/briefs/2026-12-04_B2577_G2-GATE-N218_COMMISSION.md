# COMMISSION B2577 (Tuesday s377, 2026-12-04): G2 review of NexusAI seat N218 (RD-1064 printer-detail percent cell, kit B2571), round 1 of 2

**Read-only reviewer** (Opus 5.5). Use the form, fences and rules of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2564_G2-GATE-N217-PART-R_COMMISSION.md` and the forms it names (read them whole), with the differences below. Tier G2: a follow-up whose mechanism gate B2566 already measured (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2566_verify/VERDICT.md`, its F1: read it whole). Its surface is markup injection, a G1 surface. **If you find any security-shaped issue beyond F1's mechanism, say so on the first line: the PR then goes to a G1.**

The fences: no write in any project; git read verbs only in project folders (clone by SHA into your own scratch at `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s377/d2577/` for any write verb); GitHub GETs only under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/4_Credentials/.gh-config'`; no Jira, mail, board or browser; never take the NexusAI jest lock and never run jest; never delete; clocks from `date`; never `cd` (zsh); `/usr/bin/grep -i` with a positive control before any absence.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2577_verify/` (create it; if it already holds anything, STOP and say so):
- `VERDICT.md`, whose LAST line is exactly `GATE B2577-N218: <GO|GO WITH FINDINGS|NO GO> @ <first 7 hex>`.
- `landing.txt`: the PR title; a body with its facts printed from the seat's evidence; the min-checks count re-read from the last merged NexusAI PR's check runs (the kit says 7: re-measure it); the landing line, a MERGE COMMIT pinned to the head (`gh pr merge <n> --merge --match-head-commit <K sha40>`), never squash or rebase.

- **Head:** the seat's READY line `READY B2571: 0ea115aa15dbdb3944add6c3cbe598141c11bbbb` (K), branch `b2571/rd1064-printer-detail-percent`, repo `datasecau/Reporting_Dashboard_Au`. Read main now and `compare main...K`: say ahead, behind and the file list.
- **The acceptance:** kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2571_SEAT-N218_nexusai-rd1064-percent-cell.md` (read WHOLE; stamped by Tuesday s376 14:12). The seat's claims (READ ONLY): STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-04_B2571_STATUS.md` (whole) and the lane `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/.tools/b2571/`.
- **Judge specifically:**
  1. Does the percent cell at the `index.js` site B2566 F1 named now go through `escapeHtml` (or the kit's frozen form), and is every other path that builds that row's markup safe? Name any sibling cell left raw.
  2. Is the new cell real? It must fail with the escape removed: check the seat's mutant evidence. Does it pass for an absent or null percent (Q-9: shows `%`)?
  3. Commits: exactly the kit's paths; messages carry no seat or brief number, person, card or ruling; identity is the repo's configured one; each A and K parent is as the kit says.
  4. The verify counts pair and the CodeQL section the STATUS reports: consistent with the kit's predictions, or explained.
  5. JIRA-TEXTS JT-1 to JT-4 in the STATUS or kit: are they accurate to what landed? List any sentence that overstates.

Findings: Blocker / Major / Minor / Info, each with `path:line` and its evidence; FOUND / TESTED (and not tested) / HOW. Return to Tuesday under 150 words: the verdict line, the count of findings by grade, and each Blocker or Major in one line.
