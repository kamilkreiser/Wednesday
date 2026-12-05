DONE: HPAM's Log Analytics feed is two tables, `HpamPrinterLogs_StatisticsJobData_CL` (17 columns) and `HpamPrinterLogs_Supply_CL` (3 columns), and NexusAI reads exactly those. OXPd 2 can fill both nearly field for field; OXPd 1.x can fill jobs only. 15 itemised proposals and 7 decisions for Kam are in PROPOSAL.md.

<!-- Saved by Tuesday s423 from the analyst's reply text (the harness blocked the subagent from writing a file named REPORT.md). Content as relayed by the analyst; Tuesday's source checks are in the daily note. -->

# B2655 REPORT: what the OXPd app can send to Azure Log Analytics

Analyst: in-session, read-only, re-commissioned after the first run died at rotation. 2026-12-05.

## FOUND

1. **The two HPAM PDFs do not describe HPAM's feed in any detail.**
   - The whitepaper (v4) says only that HPAM can send "print and scan records" to a customer-provisioned Logs Ingestion pipeline (p.3; p.10 "Logs Ingestion API (Optional)").
   - Its audit matrix (p.12) sends sign-in, sign-out and token events to App Insights and platform logs, not to Log Analytics.
   - The architecture PDF (v1.0) describes a broad target state: auth events, Intune, Entra, SignalR, Universal Print, "printer health/firmware signals" and "print release approvals" (p.5 §2.8, p.7 §4.6, p.9 §6, p.10 step 8). The HPAM offer does not create any of that.
2. **The real HPAM feed is defined in code**, in the HPAM Azure offer template (`hpam-marketplace-main/bicep/main.bicep`, under OXPd_2 `Source_Documents`, already analysed in OXPd report A9):
   - `HpamPrinterLogs_StatisticsJobData_CL`: `TimeGenerated`, `aFaxInInfo`, `aFaxOutInfo`, `driverInfo`, `emailInfo`, `extendedUserInfo`, `folderInfo`, `ftpInfo`, `httpInfo`, `ipFaxInInfo`, `ipFaxOutInfo`, `jobId`, `jobInfo`, `printInfo`, `resourceId`, `scanInfo`, `deviceInfo`. All except `TimeGenerated`, `jobId` and `resourceId` are `dynamic`. Retention is 370 days, 730 in total (`:375-407`).
   - `HpamPrinterLogs_Supply_CL`: `TimeGenerated`, `supplies`, `deviceInfo` (`:410-428`).
   - The data collection rule declares the same columns, so other top-level names are dropped (`:474-503`). It overwrites `TimeGenerated` with `now()` (`:457`, `:463`).
   - The template has no device-event table. Reporting is off by default in the wizard (A9:96, D16).
   - The HPAM app code sends job statistics and supplies only. Its `_DeviceEvent_CL` call is commented out. Supplies go only together with new jobs. It polls every minute, unfiltered except for removing the text `OXPd:` and replacing app UUIDs with app names (OXPd report A1 §4.18, lines 397-406).
3. **NexusAI's reporting reads these two tables.**
   - Default table: `HpamPrinterLogs_StatisticsJobData_CL` (`backend/syntheticFeed.js:46-47`; `AZURE_LOG_ANALYTICS_SETUP.md` "Schema notes").
   - Supply table: `HpamPrinterLogs_Supply_CL` (`services/supplyDataService.js:18`).
   - Parsers: nested blocks at `azureLogAnalytics.js:1100-1225`; the legacy HP shape, including `httpInfo.digitalSendInfo`, from `:1240` onward.
   - Reports: prints, scans, scan destinations, job status, supplies, cost centres (`server.js:18051`, `:18170`, `:18233`, `:18340`, `:20326`, `:19103`).
   - NexusAI also supports six normalised multi-vendor tables (`DeviceJobActions_CL`, `UserAccessAudit_CL`, `Vendor_Device_Telemetry_CL`, `_Supplies_CL`, `_Error_CL`, `_Security_CL`; `azureLogAnalytics.js:1695-1700`; the admin guide .odt §3 and §6). These are not in the HPAM workspace (`server.js:15063`, `:15120-15126`).
   - NexusAI's bicep creates no tables; it takes a workspace id (`bicep/nexusai-customer.bicep:100-101`).
   - Known gap: toner levels are not in the job table (setup doc). They come from the supply table.
4. **OXPd already plans this, but nothing is built.**
   - Design: F63 (`02:128`), C14 "Reporting forwarder" (`02:377`), §7.4 reporting row (`02:809`), spike S11 (`03:202`), WP0.8 (`03:297`), WP5.5 (`03:363`), E5.5.
   - Rulings: C-10 / Q21 "Best effort, no 1.x supplies". w15: "all reporting is done through microsoft log analytics" (CLARIFICATIONS:871). C-143 answer 13: "Nexus AI telemetry: not in the first release" (CLARIFICATIONS:2026).
   - Code on main `2e356dc`: the OXPd 2 generated clients for jobStatistics, supplies, deviceUsage and device exist. A code search finds each client referenced only in its own file. `LogsIngestion` and `StatisticsJobData` get 0 hits. The OXPd 2 notification sink discards everything "until onboarding is wired" (`src/Datasec.Suite.Server/Oxpd2/Sinks.cs:11-15`).
   - The repo has no OXPd 1.x Statistics contract; its 1.x reads are a closed list (DeviceInfo, auth, accessories, test; `Oxpd1Read.cs:9-33`).
5. **OXPd 2's job record uses the same block names as HPAM's columns.** jobInfo, printInfo, scanInfo, emailInfo, folderInfo, ftpInfo, httpInfo, driverInfo and the fax blocks match (`Generated/JobStatistics/Models.cs:1229`, `:2040`). Two mapping facts the design does not state yet:
   - OXPd 2 calls the user block `userInfo`, but HPAM's column is `extendedUserInfo`. Without a rename the rule drops it.
   - `sequenceNumber` is not a column.
6. **One design question can be settled from the template.** `02:809` makes the `platform` marker conditional on whether `deviceInfo` is dynamic. The offer template declares it `dynamic` (`main.bicep:401`, `:500`). A customer's live rule could still differ (A9:245).
7. **Privacy conflict.** HPAM sends document and file names, mail subjects, recipients and paths unmasked. The OXPd server's own logging deny-list bans `subject`, `filename`, `filepath` and `documentname` (`src/Datasec.Suite.Logging/DenyListData.cs:16-17`). Kam has to decide which rule applies to reporting (PROPOSAL Decision 4).
8. **Penetration test report:** a text grep for "Log Analytics" and "telemetry" found 0 hits (control: "the" = 192 lines). Nothing was quoted from it.
9. **HP OXPd SDK documents.** The project holds HP's OXPd 2 OpenAPI contracts and the OXPd 1.x WSDL and XSD in the repo (`contracts/oxpd2/hp/`, `contracts/oxpd1/hp/`; no 1.x statistics contract). The full HP library is on the NAS copy named in OXPd_2 `CLAUDE.md`; it was **not** opened. HP-document facts here come through the project's analysis reports B1, B2, C1 and C2, with their line references.

## TESTED (what was and was NOT read)

**Read**
- Commission: read whole.
- HPAM `Security Review`: architecture PDF and whitepaper (reused text extractions, grepped, matching sections read in full); ISAR .docx and SAAB .docx (grepped for logging, telemetry and audit, matching lines read); penetration test (extracted to text, two-term grep only).
- NexusAI: `AZURE_LOG_ANALYTICS_SETUP.md` read whole; `backend/azureLogAnalytics.js` lines 215-260, 926-1240 and 1881-1995, with selected greps of 1240-1560 and 1695-2230; `syntheticFeed.js` lines 1-140 and 335-470; `services/supplyDataService.js` lines 1-80; `server.js` route list and table greps, plus lines 18051-18070 and 18170-18240; `llm/tools.js` one grep line; `bicep/nexusai-customer.bicep` grep; `docs/... Admin Guide.odt` reused extraction, read whole.
- OXPd_2: `CLAUDE.md` read whole; `02_architecture.md` and `03_plan-of-attack-and-build.md` grepped, matching lines read; `CLARIFICATIONS.md` grepped only, with C-10, w15 and C-143 answer 13 read by `sed`; analysis reports A1 (§4.18 and greps), A9 (greps and cited lines), A10, B1, B2, C1, C2 (greps and cited lines); offer `main.bicep` lines 340-525 (lines naming a secret, password, key or connection string filtered out before display); GitHub main `2e356dc`: tree listing, 18 files fetched (SOURCES §3) and 5 code searches.

**Not read**
- NexusAI `routes/sustainability.js` and the other report routes, line by line; the NexusAI frontend; NexusAI `CLAUDE.md`.
- `hpam-api-main/API/deploy/hpam_logs.sh` (the script twin of the rule; A9 cites it).
- The HPAM app source (`ReportingClient.kt`, `StatsRepository.kt`; only through report A1). The exact JSON shape of Workpath `extendedUserInfo` and the supply keys is therefore UNMEASURED here; that is spike S11's job.
- OXPd 2 server sign-in code line by line.
- The HP library on the NAS.
- `02_architecture.md` and `CLARIFICATIONS.md` beyond the grep hits.

**Not run:** no live Log Analytics query, no Azure, no device, no code execution. No real HPAM rows were seen; the column list comes from the offer template, and a customer's live rule could differ (A9:245).

## HOW

- Text extraction: the five `text/*.txt` files from the dead run were checked non-empty (wc -c: 18,478 / 16,301 / 41,364 / 8,975 / 6,627 bytes), re-extracted into the session scratchpad and compared with cmp: all five IDENTICAL, so reused. `text/pentest.txt` was extracted in this run.
- PDF page numbers counted from form feeds in the pdftotext output (physical pages).
- GitHub: read-only `gh api -X GET` with GH_CONFIG_DIR set to the OXPd_2 project's `.gh-config`. Fetched copies in `gh_main_2e356dc/`. No git verb run in any project folder.
- Absence claims (`LogsIngestion` 0, `StatisticsJobData` 0, penetration test 0) each have a positive control: `JobStatisticsClient` found by the same code search; "the" matched 192 lines of the penetration test. GitHub code search indexes the default branch and may lag the newest commit.
- Controls kept: no credential, .env value, real serial number or printer address printed or copied (only NexusAI's synthetic SYNTH- demo serials seen, not reproduced); the NexusAI setup doc's workspace and tenant ids read but not copied; writes only in this output folder with cp -n, nothing deleted; no GUI app; Datasec material only; no message, card, mail or board post.
- Next reads, if Kam wants the field map started (WP0.8, no hardware): (1) `ReportingClient.kt:66-90` and `StatsRepository.kt:53-135` for the exact Workpath JSON shape; (2) `hpam-api-main/API/deploy/hpam_logs.sh:108-167` for the script-route rule; (3) HP's OXPd 1.x statistics specification on the NAS (`D/oxpd-statistics-service-specification.md`).
