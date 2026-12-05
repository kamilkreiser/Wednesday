# COMMISSION B2655 | analyst, Datasec / OXPd 2: what the OXPd app can send to Azure Log Analytics (printer, print jobs, scan jobs), modelled on HPAM and NexusAI

From Tuesday (the Datasec coordinator seat, s422). You are an in-session, READ-ONLY analyst on Opus. You write only under your output folder (below). Nothing in any project folder, Jira, GitHub, Azure, mail or the board; no GUI app opens any file (PDF and DOCX are read by text extraction into your folder: `pdftotext`, `python3 -I` with a library, or `textutil -convert txt -output <your folder>/...`).

## Kam's instruction (live board 2026-12-05 20:39:02, view=tuesday, verbatim; read by Tuesday with kam_msgs.sh)
"fantastic.  Please look at the information that HPAM feeds into Log analytics.  It is desirable to have the OXPd app to also feed as much information 1)about the printer 2) about print jobs 3)about scan jobs into log analytics as we can.  Reference NexusAI to see the reporting that we put together for reference"

Tuesday's reading (yours to correct with evidence): an ANALYSIS and an itemised PROPOSAL for Kam to approve or amend before anything is designed into 02 or built. No build is commissioned by this file.

## Output folder
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2655_log_analytics/` (create; `cp -n`; never delete). Files:
1. `REPORT.md`: first line `DONE: <one line>` or `PARTIAL: <what is missing>`; then FOUND / TESTED (what was and was NOT read) / HOW (each source, how read, controls).
2. `PROPOSAL.md`: Kam-facing, BLUF first (5 lines max), then one numbered item per data point or table, each with: what it is; the source in OXPd (the OXPd 1.x or 2.x API, event or app code path that yields it, with file:line or API doc reference, or `NOT AVAILABLE` / `UNMEASURED`); the HPAM equivalent if any (document and page); the NexusAI equivalent if any (file:line, table or query name); proposed Log Analytics table/columns; privacy note (user names, file names, document titles, scan destinations are personal or sensitive data: say so, propose a default such as hashing or off-by-default, never decide it); effort S/M/L; a recommendation (this phase / later / drop). End with a short list of the decisions that are Kam's (one question each, with a recommended default).
3. `SOURCES.md`: every file read with its sha256 and size.

## Sources (read; say which you could not)
- **HPAM** (what it feeds into Log Analytics): `/Volumes/Datasec_DEV/!CODING/Datasec/HPAM/Security Review/` — `HPAM and Entra Unified Access & Print Architecture v1.0 - March 2026.pdf`, `Whitepaper - HP Authentication Suite Technical Overview v4.pdf`; other files there only if they name Log Analytics, telemetry or audit. Do not open the penetration test report beyond a search for 'Log Analytics' / 'telemetry' (extract text, grep, quote only matching lines). If HPAM's feed is not described in these, say so plainly; do not guess it from general knowledge, and list what Tuesday would need to ask Kam for.
- **NexusAI's reporting** (the reference Kam names): `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/2_Project_Files/AZURE_LOG_ANALYTICS_SETUP.md`, then the code it points at under `2_Project_Files/backend/` (and `bicep/` for the workspace and tables). Read-only: no git write verb, no `git status` (use `git --no-optional-locks` if needed), no npm, no run.
- **OXPd** (what the app can read): `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/` — its `CLAUDE.md`; `1_Project_Definition/Design/02_architecture.md` (382 KB: grep for logging, telemetry, audit, Log Analytics, Application Insights, job, accounting, device status, and read those sections only); `03_plan-of-attack-and-build.md` the same way; the code on GitHub main by `gh api -X GET repos/datasecau/OXPd_2/...` with `GH_CONFIG_DIR=/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config` (logging setup, the OXPd 1.x adapters, any job or device-status reads). `CLARIFICATIONS.md` is over 700 KB: never whole; grep it for 'Log Analytics', 'telemetry', 'audit' and read the matching entries by `awk`. HP's OXPd SDK documents only if the project holds them (say where).
- Never read or print a credential, a `.env` value, a serial number or a printer address.

## Bounds
- Client: Datasec only. No other client's names or material.
- No card, no message to Kam or anyone: Tuesday delivers the proposal.
- If your context runs short, write what you have, mark REPORT `PARTIAL`, and list the next reads.
