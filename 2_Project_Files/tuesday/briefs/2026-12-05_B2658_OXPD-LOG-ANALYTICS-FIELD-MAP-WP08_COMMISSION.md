# COMMISSION B2658 (Tuesday s423, 2026-12-05, written after the 21:03 note line): the OXPd no-hardware Log Analytics FIELD MAP (plan item WP0.8), carrying Kam's seven rulings of 21:01-21:02 today

**You are a read-only DRAFTER (Opus).** Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` whole first; it binds you. You write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2658_field_map/` (create it; `cp -n`; never delete): `FIELD_MAP.md`, `NOTES.md` (first line `DONE: <one line>` or `PARTIAL: <what is missing>`, then FOUND / TESTED (read and NOT read) / HOW), and `SOURCES.md` (every file read, sha256 and size). Never cd (absolute paths; `<OXPd_2>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`, single-quote it). Nothing in any project folder, Jira, GitHub write, Azure, mail, board or card. GitHub reads only by `gh api -X GET repos/datasecau/OXPd_2/...` with `GH_CONFIG_DIR='<OXPd_2>/4_Credentials/.gh-config'`. In other projects' checkouts git read verbs only (never plain `git status`). Never print a credential, `.env` value, real serial number or printer address. Datasec material only. `/usr/bin/grep -i` with a positive control for every count or absence.

## Why (Kam, live board, verbatim)
- 21:01:09: "I got your email.  1st, we send things to log analytics.  Not every client will use nexus AI but the ones that do will get the reports as you specified.  Others will use their own systems to report on the data we send to log analytics"
- Cards ruled (read each with `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh show <id>`, the only verb you may run):
  - `datasec-oxpd-loganalytics-scope-1205` = a: match HPAM's two tables first, the rest later.
  - `datasec-oxpd-loganalytics-extra-1205` = a: printer status and lifetime counters as keys inside `deviceInfo` now; new tables later.
  - `datasec-oxpd-loganalytics-user-1205` = a: allow-listed user identity fields in clear, with a per-tenant switch to hash them.
  - `datasec-oxpd-loganalytics-names-1205` = **b: document names, file names, mail subjects, recipients and scan paths ON, as HPAM sends them.**
  - `datasec-oxpd-loganalytics-platform-1205` = a: `deviceInfo.platform` = Workpath, OXPd1 or OXPd2.
  - `datasec-oxpd-loganalytics-timing-1205` = a: reporting stays in plan phase 5; the no-hardware field map (WP0.8) starts now (this commission).
  - `datasec-oxpd-loganalytics-time-1205` = a: the arrival-time stamp is handled by a NexusAI ticket, no offer change. (Consequence the map must still honour, for consumers other than NexusAI: every record carries the job's own start and done times.)

## Inputs (read)
- The analysis this builds on, whole: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2655_log_analytics/PROPOSAL.md`, `REPORT.md`, `SOURCES.md`, and the fetched copies in `gh_main_2e356dc/` there (re-verify any line you rely on against GitHub main; say if main moved from `2e356dc0`).
- HPAM offer template (the column contract): `<OXPd_2>/1_Project_Definition/Source_Documents/2026-11-20_from-product-owner/hpam-marketplace-main/bicep/main.bicep` lines 340-525 (filter out any line naming a secret, password, key or connection string before display).
- The analyst's named next reads: `ReportingClient.kt:66-90` and `StatsRepository.kt:53-135` (the HPAM app source; find them under `<OXPd_2>/1_Project_Definition/Source_Documents/`), `hpam-api-main/API/deploy/hpam_logs.sh:108-167`. HP's OXPd 1.x statistics spec on the NAS only if the project's `CLAUDE.md` names a mounted path you can read; otherwise say so.
- OXPd design: `<OXPd_2>/1_Project_Definition/Design/02_architecture.md` (382 KB: never whole; read F63 at :128, C14 at :377, §7.4 at :809 and their neighbours), `03_plan-of-attack-and-build.md` (S11 :202, WP0.8 :297, WP5.5 :363). Read what WP0.8 says it must deliver and shape your output to it.
- NexusAI parsers (one consumer, not the spec): `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/2_Project_Files/backend/azureLogAnalytics.js` :1100-1225 and :1240 onward, `services/supplyDataService.js`, `syntheticFeed.js` :355-400.

## What FIELD_MAP.md must hold
1. A BLUF (5 lines max) and the seven rulings, verbatim with card ids, at the top.
2. **Job table** `HpamPrinterLogs_StatisticsJobData_CL`: one row per column (all 17), each with the OXPd 2 source (generated model and property, gh file:line), the OXPd 1.x source or `NOT AVAILABLE` / `UNMEASURED`, the transform (rename, filter, allow-list, hash-switch), and which ruling governs it. Include: `userInfo` -> `extendedUserInfo` rename; where `sequenceNumber` goes; the job's own start/done timestamps always filled; suite app UUID -> app name in `jobInfo.applicationName` (proposal item 13); the names fields ON per ruling names-1205 = b.
3. **Supply table** `HpamPrinterLogs_Supply_CL`: the same, for its 3 columns, OXPd 2 only (OXPd 1.x NOT AVAILABLE per C-10), plus the periodic send (not only with jobs).
4. **`deviceInfo` keys**: the `DA_*` names NexusAI reads, each mapped to its OXPd 2 / 1.x source; `platform`; the status keys and the `counters` object (ruling extra-1205 = a), named and typed.
5. **The two key-name gaps** where NexusAI expects Workpath SDK names (supply keys; `totalPages` vs `totalImpressions`): list each, with both options (OXPd renames, or NexusAI adds a fallback) and a recommendation. These are recommendations for Tuesday, not rulings.
6. **Design consequence of names-1205 = b**: the reporting record must travel a path separate from the server's diagnostic logger, whose deny-list (`src/Datasec.Suite.Logging/DenyListData.cs`) strips subject, filename, filepath and documentname. Say where in the design (02 C14) the separation belongs, in one paragraph. Do not edit 02.
7. **Open items**: everything UNMEASURED that a device run or spike S11 must settle, each one line.
8. **For the NexusAI ticket** (ruling time-1205 = a): one paragraph Tuesday can paste as the ticket's scope: reports window on the job's own done time from the record, falling back to `TimeGenerated`; cite the NexusAI lines you read.

## Bounds
- Nothing is designed into 02/03 by you: a later documents pass lands the map. No build, no card, no message.
- If context runs short: write what you have, mark NOTES.md `PARTIAL`, list the next reads.

Reply under 120 words: NOTES first line, the count of job-table rows mapped (of 17), supply rows (of 3), deviceInfo keys, open items, and the two key-name gap recommendations.
