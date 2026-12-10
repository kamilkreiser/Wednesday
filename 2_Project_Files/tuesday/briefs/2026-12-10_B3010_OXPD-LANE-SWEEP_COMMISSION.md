# COMMISSION B3010 (Tuesday s538, Thu 2026-12-10, after the 23:53 date read): read-only sweep of Datasec / OXPd_2 for lanes a build seat can start NOW. Read only except the output file. It REPLACES the B2988 sweep of 19:43 (dated: PRs 289, 290, 291 have landed since and two more are in flight).

Output: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B3010_OXPD-LANE-SWEEP.md`, last line `SWEEP B3010: DONE` or `SWEEP B3010: STOPPED <reason>`. You write nothing else anywhere.

## Why
Kam's standing rule (live board 2026-12-09 10:23:57 + 10:25:01): run as many OXPd agents as the code partition, the one heavy build slot and machine load allow, to Christmas. His scope ruling (2026-12-09 15:36:51, verbatim): "HP support is closing on monday for Christmas.  There is almost 0 chance of getting a response from them.  Lets focus on 1.8 and 1.9.  if you can test yourself, lets do so after the initial 1.9 build". And (live board 2026-12-10 20:16:41, verbatim): "the screen designs are approved.  I will refine them once we can use the solution end to end but these look much better than before.  thank you.  Please go ahead with the build.  Build as much of the apps, site and functionality as you can". A printer test session with Kam is planned for the morning of Fri 12-11 (his card datasec-oxpd-restyle-test-when-1210 = a).

## Start from (read whole)
- The previous sweep `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2988_OXPD-LANE-SWEEP.md`: re-check each of its STARTABLE rows against the CURRENT main and BACKLOG; do not copy a row unchecked.
- Leftover lists Tuesday holds: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B3004_DRAFTER-REPORT.md` (H2 leftovers; the OneDrive download time-out cell that needs a fake change) and the verdicts `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B3008_verify/VERDICT-X442-A.md` and `-B.md` (what items 132, 169, 191, 193 still lack).

## Read
- `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md` (project rules) and `1_Project_Definition/BACKLOG.md` (confirm by ls): every OPEN item. The head of `1_Project_Definition/CLARIFICATIONS.md` for Kam's rulings (C-386 onward at least).
- OXPd main by `git -C '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/2_Project_Files' ls-remote origin main` (confirm the repo path by ls; read-only git verbs only) and `gh api -X GET` with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` for open PRs and their files.
- IN FLIGHT, so BLOCKED for a new lane: PR 292's files (`gh api -X GET repos/datasecau/OXPd_2/pulls/292/files`), and X442's 9 files (branch `b3004a/...` at a47cf0a7: `gh api -X GET repos/datasecau/OXPd_2/compare/087be3f3...a47cf0a7`), which gets a words-only README fix next.

## Classify every open BACKLOG item (one table row each, with item number and a one-line quote)
- STARTABLE: no Kam word, ruling, HP answer, device run, Azure spend, production or paid action needed; inside the 1.8/1.9 focus or the apps/site build Kam approved at 20:16:41; not an OXPd2-only lane held by the 12-09 ruling (e.g. the X400 vendor +json lane); not on an in-flight path.
- NEEDS-RULING (who, and the question in one line), NEEDS-DEVICE, HELD (by which ruling), BLOCKED-IN-FLIGHT, DONE-BUT-OPEN (the item looks met by code on main: cite file:line).
Then group the STARTABLE items into LANES that share no files (name each lane's directories and owned files), say which lanes need the heavy build slot (a whole-solution build/test) and which are text, records or test-only, and rank them: first what the morning printer session or an end-to-end use of the apps needs, then 1.9, then the rest. Recommend the top THREE lanes to draft kits for now. Count the rows yourself and print the total open items and the per-class counts. Questions for Tuesday at the end with defaults.

## Rules
Model: Sonnet. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine); never `cd`; never type a clock (print `date`); in any project only git read verbs (`git --no-optional-locks status`, log, show, ls-remote, cat-file). No Jira, no GitHub writes, no network write. Output at most 16 KB. Reply under 60 words.
