# OXPd app to Azure Log Analytics: what it can send about the printer, print jobs and scan jobs (B2655)

For Kam, from Tuesday's analyst. Read-only analysis, 2026-12-05. Nothing is designed into 02 or built by this file. It is for you to approve or change.

## BLUF

1. **HPAM sends two tables, and NexusAI reads those two.** `HpamPrinterLogs_StatisticsJobData_CL` gets one row per finished job (print, scan, copy, fax: user, job, pages, scan delivery, printer identity). `HpamPrinterLogs_Supply_CL` gets toner and drum levels with the printer's identity. Both are defined in the HPAM Azure offer, and reporting is off by default there. HPAM sends nothing else: no device events, no alerts, no sign-in records.
2. **OXPd 2 can match HPAM almost field for field.** Its job-statistics API returns the same blocks HPAM sends (jobInfo, printInfo, scanInfo, emailInfo, folderInfo, httpInfo, driverInfo, fax), and its supplies API returns toner and drum data. OXPd 1.x can send job statistics but no supplies (your ruling C-10). The design already plans this (F63, C14, spike S11, WP5.5), but none of it is built yet.
3. **OXPd 2 can send more than HPAM does:** printer status, lifetime meter counts and scanner state. The OXPd server can also log its own events, such as scan-to-OneDrive/SharePoint/Teams/Mail results, cloud print releases and sign-in outcomes. The two `deviceInfo` columns accept any key, so printer status and counters can go there without changing the Azure offer. New tables need an offer release.
4. **Privacy is the main decision.** HPAM sends user names, e-mail addresses, document names, file names, mail subjects, recipients and scan paths unmasked. The OXPd server's own logging deny-list bans file names, document names and mail subjects. You need to choose which rule applies to the reporting feed.
5. **Recommendation:** match HPAM first (items 1, 3, 7 to 13). Put printer status and counters inside `deviceInfo` (items 4 and 5). Send document names, file names and destination paths off by default. Leave the new event tables (items 14 and 15) for later. Note that reporting is in phase 5 of the plan, after the 12 January slice.

## How to read each item

Each item lists:
- **Source in OXPd.** References under `gh:` are to `datasecau/OXPd_2` main at `2e356dc`. References under `02:`, `03:` and `C-` are to the OXPd_2 design files and CLARIFICATIONS.
- **HPAM equivalent.** HPAM's feed is defined in the HPAM Azure offer template, `hpam-marketplace-main/bicep/main.bicep`, a copy of which is under OXPd_2 `Source_Documents`. Report A1 §4.18 describes the HPAM app code that fills it. The two HPAM PDFs only say *that* print and scan records are sent, not *what* is sent.
- **NexusAI equivalent.** File:line under `NexusAI/2_Project_Files/backend/`.

**The column constraint behind most items.** The HPAM offer's data collection rule accepts exactly 17 top-level columns for jobs and 3 for supplies. It drops any other top-level name (`main.bicep:375-428`, `:474-503`; A9:244). It also overwrites `TimeGenerated` with the arrival time (`main.bicep:457`, `:463`). All columns except `TimeGenerated`, `jobId` and `resourceId` are `dynamic`, so keys **inside** a block are kept.

**Effort scale:** S = days, M = one to two weeks, L = more, including a customer-side Azure release. These are the analyst's estimates, not measured.

---

## A. About the printer

### 1. Printer identity on every record (`deviceInfo`)
- **What:** the printer's host name, IP, MAC, model, serial, product number, firmware, device id and formatter serial, plus licence state (`LICENSE`, `LICENSE_INFO`). HPAM attaches this to every job and supply record.
- **Source in OXPd:**
  - OXPd 2: the device service `identity` and `deploymentInformation` (gh `src/Datasec.Suite.Adapters.Oxpd2/Generated/Device/Models.cs:273` Identity, `:350` NetworkAdapterInfo, `:407` OwnerConfiguredInformation; B1:459-460).
  - OXPd 1.x: `GetManufacturerInfo` and `GetCustomerInfo` (gh `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Read.cs:11-15`; C1:265).
  - Licence state: the server's licence client.
  - Mapping these onto HPAM's `DA_*` key names is still owed by spike S11 (`03:202`).
- **HPAM equivalent:** `deviceInfo` column, `dynamic` (`main.bicep:401`). HPAM fills it with every string device attribute under its `DA_*` name (A1:316, :337, :375; `02:809`). The architecture PDF p.5 §2.8 only says "printer health/firmware signals".
- **NexusAI equivalent:** `azureLogAnalytics.js:1396-1406` reads `DA_NETWORK_HOSTNAME`, `DA_NETWORK_IPADDRESS`, `DA_NETWORK_MACADDRESS`, `DA_SYSTEM_MODELNAME`, `DA_SYSTEM_SERIALNUMBER`, `DA_SYSTEM_PRODUCT_NUMBER`, `DA_SYSTEM_FIRMWARE_VERSION`, `DA_DEVICE_VENDOR`, `DA_SYSTEM_DEVICE_ID`, `LICENSE` and `LICENSE_INFO`. `services/supplyDataService.js:73-77` keys every printer on `deviceInfo.DA_NETWORK_HOSTNAME`.
- **Proposed table and columns:** existing `deviceInfo` in both tables, with the same `DA_*` keys.
- **Privacy:** serial, IP and MAC identify a device, not a person. They stay in the customer's own workspace. Low risk.
- **Effort:** S. **Recommendation:** this phase.

### 2. Platform marker (Workpath, OXPd 1.x or OXPd 2)
- **What:** a key that says which platform produced the record, so mixed-fleet reports can split the fleet.
- **Source in OXPd:** the server knows each device's platform (gh `src/Datasec.Suite.Devices/Device.cs:10-18`, `Platform`).
- **HPAM equivalent:** none. Workpath records carry no platform key (A1 §4.18).
- **NexusAI equivalent:** none. The nearest is `_vendor` and `_region` on normalised rows (`azureLogAnalytics.js:1988-1991`).
- **Proposed table and columns:** `deviceInfo.platform`.
  - `02:809` says "goes inside `deviceInfo` only if S11 shows that column is dynamic". The offer template declares `deviceInfo` as `dynamic` (`main.bicep:401`, `:500`), so this needs no Azure change.
  - A given customer's live rule could still differ from the template (A9:245). That remains for S11 to check in the test tenant.
- **Privacy:** none.
- **Effort:** S. **Recommendation:** this phase.

### 3. Supplies snapshot (toner, drum, other consumables)
- **What:** per supply, the type, colour, percent remaining, pages remaining, state, product number, serial, install dates and last error. Also the printer's low-supply thresholds and anti-theft mode.
- **Source in OXPd:**
  - OXPd 2: the `supplies` service, pull only (gh `.../Generated/Supplies/Models.cs:378` Supply, `:297` SuppliesConfiguration, `:513` SupplyLifetimeCounter; B1:453).
  - OXPd 1.x: **NOT AVAILABLE**. You ruled "no 1.x supplies" (C-10, CLARIFICATIONS:58-62; `03:485` Q21), and the repo has no OXPd 1.x supplies contract.
  - The generated client exists, but nothing in the repo calls it yet (code search: `SuppliesClient` appears in its own file only).
- **HPAM equivalent:** `HpamPrinterLogs_Supply_CL` (`TimeGenerated`, `supplies` dynamic, `deviceInfo` dynamic; `main.bicep:410-428`). HPAM sends it only together with new jobs (A1:403). A printer that does not print therefore never reports its toner.
- **NexusAI equivalent:**
  - `services/supplyDataService.js:18` (table), `:73-77` (latest row per host).
  - `server.js:20326` `/api/supplies` feeds the Fleet Health "Printer Status & Consumables" and Maintenance tabs.
  - The supply JSON keys NexusAI expects (`ConsumableTypeEnum`, `MarkerColor`, `ApproxPercentRemaining`, ...) are shown in `syntheticFeed.js:355-400`. They are Workpath SDK names, not OXPd 2 names (`percentLifeRemaining`, `supplyColor`, ...). Spike S11 must map them.
- **Proposed table and columns:** the existing `HpamPrinterLogs_Supply_CL`, sent on a timer (for example hourly) as well as with jobs.
- **Privacy:** none.
- **Effort:** S (OXPd 2). **Recommendation:** this phase for OXPd 2. Drop for OXPd 1.x, per C-10.

### 4. Printer status heartbeat
- **What:** ready, in error, power save, initialising or shutting down; scanner online/busy and paper in the feeder; print engine online/busy. Also the server's own view of the printer: last seen, reachable, onboarded.
- **Source in OXPd:**
  - OXPd 2: device `status`, `scanner` and `printEngine` (gh `.../Generated/Device/Models.cs:492`, `:457`, `:434`; B1:461-462). HP's guide says print-engine status is "not supported this release" (B1:465), so engine status is **UNMEASURED** on a real device.
  - Server: gh `src/Datasec.Suite.Devices/Device.cs:37` `LastSeen`.
  - OXPd 1.x: **NOT AVAILABLE** from the reads the code has (`Oxpd1Read.cs:9-33` is a closed list with no status read). The scan and copy services have a `GetDeviceStatus` (C1:276-279), which is **UNMEASURED** for this use.
- **HPAM equivalent:** none sent. HPAM has a `_DeviceEvent_CL` sender, but its call is commented out (A1:319, :403), and the offer has no device-event table (A9:244). The architecture PDF p.5 §2.8 and p.9 §6 describe "printer health" in Log Analytics that the offer does not create.
- **NexusAI equivalent:** `Vendor_Device_Telemetry_CL` (`azureLogAnalytics.js:1697`, `:2017-2034`; `Status_s`) and the Device Unified View (`:2134-2140`). These normalised tables are not in the HPAM workspace (`server.js:15063`, `:15120-15126`).
- **Proposed table and columns:** two options, your decision (Decision 2):
  - **(a)** keys `deviceStatus`, `scannerState`, `engineState`, `lastSeen` inside `deviceInfo` of a periodic `HpamPrinterLogs_Supply_CL` row. No Azure change.
  - **(b)** a new table `OxpdDeviceStatus_CL` (`TimeGenerated`, `deviceInfo`, `status`, `scanner`, `printEngine`, `serverLastSeen`). This needs a new release of the Azure offer (R19).
- **Privacy:** none.
- **Effort:** S for (a), L for (b). **Recommendation:** (a) this phase for OXPd 2; (b) later.

### 5. Lifetime meter counts (page and scan counters)
- **What:** lifetime print impressions (mono, colour, blank), sheets by size, type and tray; scan images and sheets (ADF, flatbed, duplex); copy, fax and e-mail job counts.
- **Source in OXPd:**
  - OXPd 2: `deviceUsage`, pull only, no per-user breakdown (gh `.../Generated/DeviceUsage/Models.cs:364` LifetimeCounters, `:686` PrintUsage, `:776` ScanUsage, `:321` JobUsage; B1:453). Nothing in the repo calls the generated client yet.
  - OXPd 1.x: **NOT AVAILABLE** through OXPd (no deviceUsage service on 1.x; C1:310).
- **HPAM equivalent:** none.
- **NexusAI equivalent:** `Vendor_Device_Telemetry_CL` `CounterMono_d`, `CounterColor_d`, `CounterTotal_d` (`azureLogAnalytics.js:2137-2138`). These are empty in the HPAM workspace today.
- **Proposed table and columns:** the same choice as item 4. Either (a) a `counters` object inside `deviceInfo` on the periodic supply row, or (b) a new table.
- **Privacy:** none.
- **Effort:** S for (a). **Recommendation:** (a) this phase for OXPd 2.

### 6. Printer alerts and error events (jams, doors, service codes)
- **What:** alert code, category, level, message and time.
- **Source in OXPd:**
  - OXPd 2: the contract has an `Alert` model (gh `.../Generated/Device/Models.cs:7`), but HP's guide says device alerts are "not supported this release" (B1:465; B1 item 34 at :532). **UNMEASURED.**
  - OXPd 1.x: **NOT AVAILABLE**.
- **HPAM equivalent:** none (see item 4).
- **NexusAI equivalent:** `Vendor_Device_Error_CL` (`azureLogAnalytics.js:2082-2097`, `:2165-2166` error-code analysis).
- **Proposed table and columns:** a later `OxpdDeviceAlert_CL`, once the platform supports alerts.
- **Privacy:** none.
- **Effort:** M, but blocked on HP. **Recommendation:** later. Check whether a real OXPd 2 printer answers `alerts` at the first device lab.

---

## B. About print jobs

### 7. One job-statistics record per finished job (the core row)
- **What:** the full per-job record for print, copy and fax, and for scans (items 11 and 12). It carries job id, category (print, copy, DigitalSend and so on), source, destinations, done status, start and done times, application name, device job name and durations.
- **Source in OXPd:**
  - OXPd 2: the `jobStatistics` agent, registered **non-critical**, delivered by push with acknowledgement or by pull (gh `.../Generated/JobStatistics/Models.cs:1229` Job, `:2040` StatisticsData, `:1323` JobInfo; B1:446-451; B2:273-279).
  - OXPd 1.x: the Statistics agent, `EndJobNotification(DeviceId, JobId, Ordinal, JobStatisticsData, ...)` (C1:254-261). The 1.x statistics contract is **not in the repo** (the `contracts/oxpd1/hp/` list has no statistics service), so the 1.x field mapping is **UNMEASURED**.
  - Nothing in the repo calls the client or forwards to Log Analytics yet (code search: `JobStatisticsClient` appears in its own file only; `LogsIngestion` 0 hits; `StatisticsJobData` 0 hits). gh `src/Datasec.Suite.Server/Oxpd2/Sinks.cs:11-15` is a discarding notification sink "until onboarding is wired".
- **HPAM equivalent:** `HpamPrinterLogs_StatisticsJobData_CL`, 17 columns: `TimeGenerated`, `aFaxInInfo`, `aFaxOutInfo`, `driverInfo`, `emailInfo`, `extendedUserInfo`, `folderInfo`, `ftpInfo`, `httpInfo`, `ipFaxInInfo`, `ipFaxOutInfo`, `jobId`, `jobInfo`, `printInfo`, `resourceId`, `scanInfo`, `deviceInfo` (`main.bicep:375-407`). HPAM polls every minute, with a high-water mark on job-done time (A1:403). The whitepaper p.3 and p.10 only say "can store print/scan records".
- **NexusAI equivalent:**
  - The default table is `HpamPrinterLogs_StatisticsJobData_CL` (`syntheticFeed.js:47`; `AZURE_LOG_ANALYTICS_SETUP.md` "Schema notes").
  - Parsed by `azureLogAnalytics.js:1100-1225` (nested) and `:1240` onward (`parseLegacyRow`).
  - Reports: `server.js:18340` `/api/stats/prints`, `:18233` `/api/reports/job-status`, `:18051` `/api/stats/scans`, `:18170` `/api/reports/scan-destinations`.
- **Proposed table and columns:** the existing table and its 17 columns, unchanged. Mapping facts from the code:
  - The OXPd 2 block `userInfo` must be renamed `extendedUserInfo`, or the rule drops it.
  - `sequenceNumber`, `links` and `$opMeta` are not columns. Keep the sequence inside `jobInfo` for de-duplication, or drop it.
  - `customAttributes` are dropped before sending (already designed: `02:377`, R22 at `02:1023`).
  - HPAM replaces the six suite app UUIDs with app names before sending (A1:406). OXPd must do the same (item 13).
- **Privacy:** the record carries the user (item 9) and names (item 10). See those items.
- **Effort:** M. This is spike S11's map (WP0.8, S) plus WP5.5 (`03:297`, `:363`). Fax blocks pass through as the device gives them.
- **Recommendation:** this phase, with plan phase 5 as the timing (Decision 6).

### 8. Print metrics per job
- **What:** total, mono and colour impressions; simplex and duplex sheets; blank sides; A4-equivalent counts; per-job supply use (`printInfo.agents`); economy mode; media size, type and tray per sheet set; print duration.
- **Source in OXPd:**
  - OXPd 2: `PrintInfo` (gh `.../Generated/JobStatistics/Models.cs:1682`), `PrintedSheetSet` (`:1791`), `Agent` per-job supply use (`:45`).
  - Pixel counts are **NOT AVAILABLE**: no pixel field appears in the OXPd 2 contract model.
  - OXPd 1.x: **UNMEASURED** (see item 7).
- **HPAM equivalent:** the `printInfo` column (`main.bicep:398`).
- **NexusAI equivalent:**
  - `azureLogAnalytics.js:1160-1178` reads `totalPages`, `colorPages`, `monoPages`, `duplexSheets`, `simplexSheets`, `paperSize`, `econoMode` and `tonerUsage.*`.
  - Its pixel totals (`:1383-1390`, from `printedSheetInfo[].pixelInfo`) would read zero from OXPd records.
  - Where NexusAI's key names (`totalPages`, `colorPages`) differ from OXPd 2's (`totalImpressions`, `colorImpressions`), spike S11 decides whether OXPd renames them or NexusAI adds a fallback. NexusAI's legacy parser already reads `totalImpressions`, `colorImpressions` and `monochromeImpressions` (`:1367-1369`).
- **Proposed table and columns:** `printInfo` (existing).
- **Privacy:** none.
- **Effort:** S, inside item 7. **Recommendation:** this phase.

### 9. Who ran the job (user identity on the record)
- **What:** user name, display name, e-mail, UPN, domain, authentication kind and agent name. OXPd 2 also offers `sAMAccountName`, `sidString`, `homeFolderPath`, `ldapBindUser`, `exchangeMailboxUri`, `permissionSets` and `customAttributes`.
- **Source in OXPd:**
  - OXPd 2: `userInfo` = `AuthenticatedUserInfo` "only if a user was signed in" (gh `.../Generated/JobStatistics/Models.cs:237`; B1:448; B2:276, :319).
  - OXPd 1.x: security-context attributes appear in statistics data (C2:149). Field detail **UNMEASURED**.
- **HPAM equivalent:** the `extendedUserInfo` column (`main.bicep:390`). Workpath sends it unmasked (A1 §4.18 lists no filter except the `OXPd:` text and the UUID substitution, A1:406).
- **NexusAI equivalent:** `azureLogAnalytics.js:1131-1145` and `:1337-1345` read `authenticatedUserInfo.userName`, `displayName`, `emailAddress`, `userDomain`, `authenticationType` and `authenticationAgentName`. These drive "top users", the cost-centre reports (`server.js:19103-19217`) and the per-user scan counts (`:18170`).
- **Proposed table and columns:** `extendedUserInfo` with an allow-list: userName, displayName, emailAddress, userPrincipalName, userDomain, authenticationKind, authenticationAgentName.
  - Drop by default: `customAttributes` (already designed), `ldapBindUser`, `homeFolderPath`, `exchangeMailboxUri`, `sidString`, `permissionSets`.
- **Privacy:** **personal data.** It stays in the customer's own tenant workspace (whitepaper p.11 privacy table; ISAR 6.9 asks "whether User ID, UPN, email ... job metadata is logged"). HPAM sends it today and NexusAI's user reports need it.
  - Proposed default: on, with the allow-list above. A tenant switch could hash the identity (an HMAC with a per-tenant key, so counts per user still work). **Your decision (Decision 3).**
- **Effort:** S. **Recommendation:** this phase.

### 10. Document name, file names, client and driver details
- **What:**
  - `jobInfo.deviceJobName` (often the document title).
  - `driverInfo`: application name and version, client host name, driver name and version, `fileName`, user name and domain, and the `jobAcct13-16` accounting fields.
- **Source in OXPd:** OXPd 2 `DriverInfo` (gh `.../Generated/JobStatistics/Models.cs:680`) and `JobInfo.deviceJobName` (`:1323`). OXPd 1.x: **UNMEASURED**.
- **HPAM equivalent:** the `driverInfo` and `jobInfo` columns, sent unmasked.
- **NexusAI equivalent:**
  - `azureLogAnalytics.js:1152` `Device_Job_Name` (from `documentName`/`deviceJobName`).
  - `:1409-1411` `driverName`, `jobPosterClientIPAddress`, `driverVersion`.
- **Proposed table and columns:** `jobInfo` and `driverInfo` (existing). Name fields are off by default.
- **Privacy:** **sensitive.** A document title or file name can reveal content (for example a patient's or an employee's name).
  - The OXPd server's own logging deny-list bans `filename`, `filepath` and `documentname` (gh `src/Datasec.Suite.Logging/DenyListData.cs:17`). Sending them to Log Analytics would contradict the server's own rule unless you rule that the reporting feed is different. The SAAB and ISAR documents (ISAR 3.7) ask that "document contents are excluded" and "personal information is minimised".
  - Proposed default: names off, or hashed, by tenant switch. Client host name and driver stay on. **Your decision (Decision 4).**
- **Effort:** S. **Recommendation:** this phase, with names off by default.

---

## C. About scan jobs

### 11. Scan metrics per job
- **What:**
  - Total sheets; ADF and flatbed sheets; simplex and duplex; A4-equivalents; scan durations; media size and tray per sheet set.
  - From the device side: done status (`jdsSucceeded`, `jdsFailed`, ...) and images scanned, processed and transmitted.
- **Source in OXPd:**
  - OXPd 2: `ScanInfo` (gh `.../Generated/JobStatistics/Models.cs:1860`) and `ScannedSheetSet` (`:1934`). Scan-job status counters come from B1:403 and B2:248.
  - OXPd 1.x: the Statistics agent plus the scan job status the server already polls (gh `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Scan.cs`; C1:276). The 1.x statistics field detail is **UNMEASURED**.
- **HPAM equivalent:** the `scanInfo` column (`main.bicep:400`). A scan is a `jobInfo.jobCategory` of `DigitalSend`.
- **NexusAI equivalent:**
  - `azureLogAnalytics.js:1133-1134` (DigitalSend means Scan), `:1202-1207` (`totalSheets`, `adfSheets`, `flatbedSheets`, `duplexSheets`, `simplexSheets`, `a4EquivalentTotalDeciSheets`), `:1451` scan method from `mediaInputId`.
  - Reports: `server.js:18051` `/api/stats/scans`.
- **Proposed table and columns:** `scanInfo` (existing).
- **Privacy:** none.
- **Effort:** S, inside item 7. **Recommendation:** this phase.

### 12. Scan delivery details (where the scan went)
- **What:**
  - `emailInfo`: from, to, cc, bcc, subject, host, failed recipients.
  - `folderInfo`: UNC path, user name.
  - `ftpInfo`: host, directory, user name.
  - `httpInfo`: URI, user name.
  - Each also carries `digitalSendInfo` (result, total data size, delivered file names, durations).
- **Source in OXPd:** OXPd 2 `EmailInfo`, `FolderInfo`, `FtpInfo`, `HttpInfo`, `DigitalSendInfo` and `File` (gh `.../Generated/JobStatistics/Models.cs:747`, `:904`, `:927`, `:1033`, `:653`, `:874`). OXPd 1.x: **UNMEASURED**.
- **HPAM equivalent:** the `emailInfo`, `folderInfo`, `ftpInfo` and `httpInfo` columns (`main.bicep:389`, `:391-393`).
- **NexusAI equivalent:**
  - `azureLogAnalytics.js:1460-1480` takes `httpInfo[0].uri`, `digitalSendInfo.result`, `totalDataSize` and `deliveredFiles.files[0].fileName`. It derives OneDrive or SharePoint from the URI or the application name.
  - Reports: `server.js:18170` `/api/reports/scan-destinations` (jobs, sheets, MB, success rate and unique users per destination).
- **Proposed table and columns:** the existing blocks, with a filter:
  - Keep: result, sizes, durations, destination type, and the recipient count.
  - Off by default: addresses, subject, UNC path, URI path and file names.
- **Privacy:** **sensitive.** E-mail addresses are personal data; subjects, paths, URIs and file names can reveal content. The OXPd deny-list bans `subject` and `filename` (gh `DenyListData.cs:16-17`). **Your decision (Decision 4).**
- **Effort:** S. **Recommendation:** this phase, filtered.

### 13. Destination app name on records the suite's own apps made (parity rule)
- **What:** the application name on scan and print jobs that the suite's own apps (OneDrive, SharePoint, Teams, Mailflow, Universal Print) started. This is how NexusAI tells a scan to OneDrive from one to SharePoint.
- **Source in OXPd:**
  - The OXPd server knows which app started each scan; its upload receipt is gh `src/Datasec.Suite.Jobs/ScanTypes.cs:39` `ScanReceipt`.
  - On the device record, the destination is the OXPd server's own upload address, not OneDrive. So the server must write the app name into `jobInfo.applicationName`, as HPAM does.
- **HPAM equivalent:** the Workpath reporting client replaces the six suite app UUIDs with app names and deletes the text `OXPd:` (A1:406, `ReportingClient.kt:84-90`, `:178-185`).
- **NexusAI equivalent:** `azureLogAnalytics.js:1472-1476` (`applicationName.toLowerCase().includes('onedrive')`, and the same for `sharepoint`).
- **Proposed table and columns:** `jobInfo.applicationName` (existing).
- **Privacy:** none.
- **Effort:** S. **Recommendation:** this phase. Without it, NexusAI's scan-destination report shows OXPd scans as "Unknown".

### 14. The server's own delivery events (scan-to-cloud, cloud print release, Mailflow send)
- **What:** one row per app action:
  - app, user, device, outcome, files, bytes, pages, duration, and Microsoft Graph error or throttling code;
  - for print releases: the IPP job id and final state (gh `src/Datasec.Suite.Jobs/PrintJobTypes.cs:56-85` `PrintJobResult`, RFC 8011 states).
  
  The device-side job record only shows "sent to the server". This row says whether the file actually reached OneDrive, SharePoint, Teams or the mailbox.
- **Source in OXPd:** server code paths (`ScanTypes.cs:39`, `PrintJobTypes.cs:56`, the Graph clients). The metrics are already designed as log metrics, "scan and print job outcomes" (`02:585`).
- **HPAM equivalent:** none in the tables. The architecture PDF p.9 §6 and p.5 §2.8 describe "print release approvals" and print workflow analysis in Log Analytics, which the offer does not create.
- **NexusAI equivalent:** `DeviceJobActions_CL` (UJAS: ActionType, JobSource, Destination, Status, ErrorCode; `azureLogAnalytics.js:1695`, `:1881-1990`; admin guide §3 and §6). That table is not in the HPAM workspace.
- **Proposed table and columns:** new `OxpdAppEvents_CL`: `TimeGenerated`, `eventTime`, `deviceInfo`, `app`, `action`, `outcome`, `errorCode`, `files`, `bytes`, `pages`, `durationMs`, `user` (per Decision 3), and the correlation id.
- **Privacy:** user identity as item 9. No file names (Decision 4).
- **Effort:** L: a new table and rule in the Azure offer, a customer redeploy (R19, A9 D11 two deployment routes), and a NexusAI parser. **Recommendation:** later. Kam's C-143 answer 13 keeps NexusAI telemetry out of the first release, but a Log Analytics-only table does not conflict with it.

### 15. Sign-in events at the printer
- **What:** method (card, QR, PIN, Microsoft), outcome, latency, failure reason, and sign-out.
- **Source in OXPd:** the server sign-in flow (gh `src/Datasec.Suite.Server/Oxpd1/SignInFlow.cs`, not read line by line). The metrics are designed as "sign-ins by method and outcome, sign-in latency" (`02:585`). Card strings and tokens are deny-listed (`DenyListData.cs:13-15`).
- **HPAM equivalent:** none in the tables. The whitepaper p.12 "Audit & Logging Matrix" logs sign-in, sign-out and token events to **App Insights and platform logs**, not to the customer's Log Analytics tables. The architecture PDF p.5 §2.8 lists "Authentication events" as Log Analytics telemetry.
- **NexusAI equivalent:** `UserAccessAudit_CL` (`azureLogAnalytics.js:1696`, `:1996-2011`; `:2193` failures by `AuthMethod_s`).
- **Proposed table and columns:** new `OxpdSignIn_CL`, or the same table as item 14 with `action=signIn`. Never a card number, token or session handle.
- **Privacy:** **personal data** (who signed in where and when). Same default as item 9.
- **Effort:** M, plus the offer release shared with item 14. **Recommendation:** later. Not asked for directly, but NexusAI has the report ready for it.

---

## Notes that apply to all items

- **Job time vs record time.** The offer's rule stamps `TimeGenerated` with the arrival time (`main.bicep:457`, `:463`; A9 X6). After a server outage, a backlog of jobs would all appear "now".
  - NexusAI falls back to `jobStartTime` and `jobEndTime` from the record (`azureLogAnalytics.js:1217-1218`, `jobInfo.jobStartedTimestamp.time` and `jobDoneTimestamp.time`), but its time-window filters are on `TimeGenerated`.
  - OXPd should always fill the job timestamps (Decision 7).
- **No job loss without locking printers.** Register job statistics as **non-critical** (your Q21 ruling, `03:485`; C-10). A critical agent locks the printer when the server is away (B2:279, :346; C2:149, error 48.A1.01). The cost is that jobs can be lost if the server is down longer than the device's ring buffer of at least 256 jobs (B1:448-451). Acknowledge every record and de-duplicate by device and sequence (`02:377`).
- **Reporting is optional.** It is off by default in the offer (A9:96, D16). An empty reporting string is valid, and the server must treat it as "not configured", not as an error.
- **Timing.** The plan puts reporting in phase 5, outside the 12 January slice (`03:110`). Kam's w15 answer: "all reporting is done through microsoft log analytics" (CLARIFICATIONS:871).

## Your decisions (one question each, with the recommended default)

1. **Scope now:** should the first OXPd reporting match HPAM's two tables exactly (items 1-3 and 7-13), with everything else later? **Default: yes.**
2. **Extra printer data (status and counters, items 4 and 5):** carry them as extra keys inside `deviceInfo` on a periodic supply row (no Azure change), or wait for new tables shipped through an Azure offer release? **Default: inside `deviceInfo` now; new tables later.**
3. **User identity on job records (item 9):** send user name, e-mail and UPN in clear, as HPAM does, to the customer's own workspace? **Default: yes, in clear, allow-listed fields only, with a per-tenant switch to hash them.**
4. **Document names, file names, mail subjects, recipients, scan paths and URIs (items 10 and 12):** send them? **Default: off by default, with an admin switch per tenant to turn them on. Destination type, result, sizes and counts are always sent.**
5. **Platform marker (item 2):** add `deviceInfo.platform` = Workpath, OXPd1 or OXPd2? **Default: yes.**
6. **Timing:** keep reporting in plan phase 5 (after the 12 January slice), or bring the OXPd 2 job and supply feed forward into the slice? **Default: keep phase 5. Spike S11's no-hardware map (WP0.8) can start now.**
7. **Record time:** the offer overwrites the record time with the arrival time. Leave the offer alone and ask NexusAI to window on the job's own done time? **Default: yes. No offer change; raise a NexusAI ticket through Tuesday.**
