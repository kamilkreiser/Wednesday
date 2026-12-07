# COMMISSION B2784 (Tuesday s477, Tue 2026-12-08, before dawn): ONE drafter, TWO build-seat kits. Drafter only.

Commission B2753 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2753_THREE-KITS-QR-NH-ML4A_COMMISSION.md`, read it whole) binds you for every rule in its first paragraph (DRAFTER_RULES.md, read verbs only, no `cd`, no credentials folders, Datasec only, kits 6 to 10 KB and standalone, claim marks, stamp_check --init and one measured line per claim, blank Stamp section ending `READ-WHOLE-BY-TUESDAY: ` plus four underscores, branch only, READY FOR QA, PRIOR WORK check, the project's own CLAUDE.md read for merge and deploy rules). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s477/d2784/`. Your source for both lanes is sweep `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2781_SWEEP.md` (read it whole); quote each ticket's or alert's scope from its own source by GET, not from the sweep. Re-read each main.

Seat numbers: N225 and M193 are the next free by Tuesday's `ls` of `tuesday/briefs/`; confirm by `ls` of each project's `1_Project_Definition/Briefs/` and take the next free if either is used.

## Kit A: seat N225, NexusAI lane NI, RD-1084 (form: kit `2026-12-07_B2753B_SEAT-N224_nexusai-rd1083-feedback-page-url-refuse.md`, its twin, which landed as PR 303)
Refuse (or store as text) a `created_by` that is not a string on feedback create, as the sweep's lane NI says, in `backend/routes/feedback.js` and `static/js/feedback-admin.js`. Carry the twin's answered STOP: `2026-12-07_B2753B_ANSWER-1_fifth-lock-acquisition.md` (read it; carry its ruling into the kit so the seat does not stop on it again). NexusAI merges are MERGE COMMITS per its C-190 (read at source).

## Kit B: seat M193, MPS lane MD14, Dependabot alert 14 (form: the newest MPS build kit under `tuesday/briefs/`, found by `ls -t`)
Read alert 14 by GitHub GET with MPS's GH_CONFIG_DIR (package, severity, scope, the fixed version). Bump it in `web/package.json` and the lockfile only, as the sweep's lane MD14 says; the kit names the exact install command, proves the alert's version is gone from the lockfile, and runs the web build and tests the MPS CI runs. If the fix needs a major version or touches any other dependency, the kit says STOP and ask.

## Partition
Live now: seat `Datasec/OXPd2-X339` (OXPd). In session: drafters B2782 (OXPd records) and B2783 (OXPd sweep). Neither kit may touch OXPd_2. Show by program that kits A and B share no path (control that fires).

## Report `2026-12-08_B2784_DRAFTER-REPORT.md`
`STARTABLE:` first (per kit yes/no), per kit: lock needed, disjointness (by program, firing control), questions with defaults, the read list's byte total (refuse above about 250 KB without ranges), what was never run. Reply under 100 words.
