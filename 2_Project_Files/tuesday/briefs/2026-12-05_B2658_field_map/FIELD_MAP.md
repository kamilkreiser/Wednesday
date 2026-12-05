# B2658 FIELD MAP: OXPd to HPAM's Log Analytics tables, no-hardware half of spike S11 (plan item WP0.8)

Read-only drafter, 2026-12-05 (clock at drafting: `date` printed 2026-12-05 21:09:15 AEDT). Nothing here is designed into 02 or 03 and nothing is built; a later documents pass lands it.

**Pinned sources.** GitHub `datasecau/OXPd_2` main = `2e356dc0c4570c70170fd4663e94a055497db1f0` (read 2026-12-05 by `gh api -X GET repos/datasecau/OXPd_2/commits/main`: **main has not moved** since B2655). Every `gh` file below was re-verified: its local copy hashes (`git hash-object`) to the blob sha GitHub serves for main. `gh:JS` = `src/Datasec.Suite.Adapters.Oxpd2/Generated/JobStatistics/Models.cs`; `gh:SUP` = `.../Generated/Supplies/Models.cs`; `gh:DEV` = `.../Generated/Device/Models.cs`; `gh:USE` = `.../Generated/DeviceUsage/Models.cs`; `gh:JSE`, `gh:SUPE`, `gh:DEVE` = the `Enums.cs` beside each. `bicep` = HPAM offer `hpam-marketplace-main/bicep/main.bicep`. `NX` = `NexusAI/2_Project_Files/backend/azureLogAnalytics.js`; `NXS` = `.../services/supplyDataService.js`; `NXSRV` = `.../server.js`. `RC` / `SR` / `PRS` = HPAM app `reporting/ReportingClient.kt` / `StatsRepository.kt` / `PrintReportingService.kt`. Every `file:line` here was printed by `awk NR` or `grep -n` in this session.

## BLUF

1. All 17 job columns and all 3 supply columns are mapped to an OXPd 2 source; OXPd 1.x has a source for none of them field by field (its statistics contract is not in the repo and HP's spec does not list fields): UNMEASURED.
2. Four transforms are mandatory or HPAM-shaped queries break: `userInfo` becomes `extendedUserInfo` **wrapped** as `{authenticatedUserInfo:{...}, authenticationAgentName}`; `resourceId` goes from a number to a string; suite app UUIDs become app names; `sequenceNumber` moves inside `jobInfo`.
3. New gap not in B2655: OXPd 2 enum values carry prefixes (`jcDigitalSend`, `jdsSucceeded`, `stTonerCartridge`, `sccK`). NexusAI matches `DigitalSend` and `succeeded`, so raw OXPd values would count every scan as a print and no job as succeeded.
4. Names are ON (ruling names-1205 = b), so the reporting record must never pass through the server's diagnostic logger, whose deny-list strips them (section 6).
5. WP5.5 resize: the drafter's estimate is M, not S (section 9).

## The seven rulings (Kam, live board, 2026-12-05; verbatim option labels from `decision_queue.sh show <id>`)

| Card | Choice | Option text, verbatim | Ruled at |
|---|---|---|---|
| `datasec-oxpd-loganalytics-scope-1205` | a | "Yes, match HPAM first, the rest later" | 2026-12-05T21:03:08 |
| `datasec-oxpd-loganalytics-extra-1205` | a | "Inside deviceInfo now; new tables later" | 2026-12-05T21:03:05 |
| `datasec-oxpd-loganalytics-user-1205` | a | "Yes, allow-listed fields in clear, per-tenant switch to hash" | 2026-12-05T21:02:38 |
| `datasec-oxpd-loganalytics-names-1205` | **b** | **"On, as HPAM does"** (card: document names, file names, mail subjects, recipients and scan paths) | 2026-12-05T21:02:35 |
| `datasec-oxpd-loganalytics-platform-1205` | a | "Yes, add the platform marker" | 2026-12-05T21:01:41 |
| `datasec-oxpd-loganalytics-timing-1205` | a | "Keep phase 5; start the no-hardware field map (WP0.8) now" | 2026-12-05T21:02:02 |
| `datasec-oxpd-loganalytics-time-1205` | a | "Yes, NexusAI ticket, no offer change" | 2026-12-05T21:01:59 |

Kam, 21:01:09, verbatim: "I got your email.  1st, we send things to log analytics.  Not every client will use nexus AI but the ones that do will get the reports as you specified.  Others will use their own systems to report on the data we send to log analytics"

**What follows from that sentence:** the spec is HPAM's record shape. It is not NexusAI's parser. NexusAI is one consumer. Where NexusAI and the HPAM shape differ, the map follows HPAM, and NexusAI's lines are cited only as evidence of the shape HPAM sends.

## What HPAM does (the contract, from source)

- Columns: `bicep:384-402` (17, job), `:419-423` (3, supply). The data collection rule declares the same lists, so it drops other top-level names (`:474-503`). It also sets `TimeGenerated = now()` (`:457`, `:463`). The script twin is identical (`hpam-api-main/deploy/hpam_logs.sh:114-140`, `:154`, `:160`; the commission's path `hpam-api-main/API/deploy/` does not exist, and the `hpam-api-main` and `hpam-marketplace-main` copies of `hpam_logs.sh` have the same sha256).
- Job record = `gson.toJsonTree(StatisticsJobData)` plus `deviceInfo`. The body then has every `OXPd:` removed and the six app UUIDs replaced by names (`RC:66-90`, map `RC:178-185`). The whole body is also written to the app's debug log in chunks (`RC:91-93`); OXPd must NOT copy that (section 6).
- Supply record = one object `{supplies: List<Supply>, deviceInfo}` per send (`RC:142-158`, `:187-189`). It is sent only after new jobs were sent (`PRS:81-85`). The poll runs every minute (`PRS:98`), with a high-water mark on `jobInfo.jobDoneTimestamp.time` (`PRS:141-171`).
- `deviceInfo` = every String-typed Workpath `DeviceAttribute` under its enum name, plus `LICENSE` and `LICENSE_INFO` (`SR:98-114`). The emulator branch names 11 of them (`SR:75-85`).
- The table prefix comes from the reporting string, `<dce>@<base>@<dcr id>`. The stream name is `<base>` + `_StatisticsJobData_CL` or `_Supply_CL` (`RC:40-64`; validation `PRS:216-231`).

## 2. Job table `HpamPrinterLogs_StatisticsJobData_CL` (17 of 17 mapped)

OXPd 2 has two job models with the same members: `Job` (`gh:JS:1229`, the pull model) and `StatisticsData` (`gh:JS:2040`, an item of the push `StatisticsCallbackPayload.jobDetails`, `gh:JS:2008-2009`). Lines below are `Job`'s; `StatisticsData` lines are given where they differ. OXPd 1.x: the 1.x statistics contract is not in the repo, and HP's spec names only "JobStatisticsData (All data pertaining to the job)" (`oxpd-statistics-service-specification.md:44`) with no field list, so every 1.x cell is **UNMEASURED**. A 1.x job record can only be mapped once a real `EndJobNotification` payload is captured.

| # | Column (type, `bicep` line) | OXPd 2 source | OXPd 1.x | Transform | Ruling |
|---|---|---|---|---|---|
| 1 | `TimeGenerated` (datetime, :385) | not a job member; the server fills it with `jobInfo.jobDoneTimestamp.time` (`gh:JS:1357-1358`; `LocalPointInTime.time` `:1609`, `.offset` `:1605`) | UNMEASURED | Send the job's done time. The offer's rule overwrites it with arrival time (`bicep:457`), so no consumer may rely on it. Section 8 covers the NexusAI side. | time-1205 = a |
| 2 | `aFaxInInfo` (dynamic, :386) | `Job.aFaxInInfo` `gh:JS:1239-1240`; `AFaxInInfo` `:7` (`callerId` {`name`,`number`} `:558-568`, `stationId`, `totalAnalogFaxDuration`, `totalImagesReceived`) | UNMEASURED | Pass through as the device gives it | scope-1205 = a |
| 3 | `aFaxOutInfo` (dynamic, :387) | `gh:JS:1243-1244`; `AFaxOutInfo` `:30` (`faxCalls[]` = `FaxCall` `:851`: `billingCode`, `duration`, `faxNumber`, `faxResult`) | UNMEASURED | Pass through | scope-1205 = a |
| 4 | `driverInfo` (dynamic, :388) | `gh:JS:1247-1248`; `DriverInfo` `:680` (`applicationId`, `applicationName`, `applicationVersion`, `clientHostName`, `driverName`, `driverVersion`, `fileName`, `jobAcct13`-`16`, `jobId`, `partnerId`, `userDomain`, `userName`) | UNMEASURED | `fileName` **ON**. `userName`/`userDomain` are the job's user, so they follow the user hash switch. Everything else passes through. | names-1205 = b; user-1205 = a |
| 5 | `emailInfo` (dynamic, :389) | `gh:JS:1251-1252` (one object, not a list); `EmailInfo` `:747` (`bccAddresses`, `ccAddresses`, `digitalFaxCalls`, `digitalSendInfo`, `emailSubject`, `failedRecipientsList`, `fromAddress`, `hostName`, `ipAddress`, `port`, `toAddresses`) | UNMEASURED | `emailSubject`, `to`/`cc`/`bcc`, `failedRecipientsList` **ON**. `digitalSendInfo` (`:653`: `deliveredFiles`, `result`, `totalDataSize`, `totalImagingDuration`, `totalTransmissionDuration`) passes through, with `deliveredFiles.files[].fileName` (`File` `:874-884`) **ON**. For `fromAddress` see Q1 in NOTES. | names-1205 = b |
| 6 | `extendedUserInfo` (dynamic, :390) | `Job.userInfo` `gh:JS:1303-1304` = `AuthenticatedUserInfo` `:237` (null when nobody signed in) | UNMEASURED | **Rename and wrap.** Output: `{"authenticatedUserInfo": {<allow-list>}, "authenticationAgentName": <:247-248>}`. Allow-list (B2655 item 9): `userName` :299, `displayName` :259, `emailAddress` :263, `userPrincipalName` :307, `userDomain` :295, `authenticationKind` :251, `authenticationAgentName` :247. Dropped: `customAttributes` :255 (already designed, `02:377`), `ldapBindUser` :279, `homeFolderPath` :275, `exchangeMailboxUri` :267, `sidString` :291, `permissionSets` :283, `userPolicyAgents` :303, `authenticationAgentId` :243, `sAMAccountName` :287, and `fullyQualifiedUserName` :271 unless Q2 adds it. With the per-tenant switch on, `userName`, `displayName`, `emailAddress` and `userPrincipalName` become an HMAC with a per-tenant key, so counts per user still group. Why wrap: NexusAI's HPAM-row parser reads `extendedUserInfo.authenticatedUserInfo.userName` and `extendedUserInfo.authenticationAgentName` (`NX:1337-1344`). That is consumer evidence of Workpath's shape, UNMEASURED at Workpath source. | user-1205 = a |
| 7 | `folderInfo` (dynamic, :391) | `gh:JS:1255-1256` (a list); `FolderInfo` `:904` (`digitalFaxCalls`, `digitalSendInfo`, `uncPath`, `userName`) | UNMEASURED | `uncPath` **ON**; delivered file names **ON**; for `userName` see Q3 | names-1205 = b |
| 8 | `ftpInfo` (dynamic, :392) | `gh:JS:1259-1260` (a list); `FtpInfo` `:927` (`digitalFaxCalls`, `digitalSendInfo`, `directoryPath`, `hostName`, `ipAddress`, `port`, `userName`) | UNMEASURED | `directoryPath` **ON**; Q3 for `userName` | names-1205 = b |
| 9 | `httpInfo` (dynamic, :393) | `gh:JS:1263-1264` (a list); `HttpInfo` `:1033` (`digitalSendInfo`, `uri`, `userName`) | UNMEASURED | `uri` **ON**; `digitalSendInfo.deliveredFiles.files[].fileName` **ON**. For suite apps the device's `uri` is the OXPd server's upload address, so the app name in row 13 is what tells destinations apart (`NX:1473-1483`). | names-1205 = b; scope-1205 = a |
| 10 | `ipFaxInInfo` (dynamic, :394) | `gh:JS:1267-1268`; `IpFaxInInfo` `:1199` (`callerId`, `stationId`, `totalImagesReceived`) | UNMEASURED | Pass through | scope-1205 = a |
| 11 | `ipFaxOutInfo` (dynamic, :395) | `gh:JS:1271-1272`; `IpFaxOutInfo` `:1218` (`ipFaxCalls[]` = `IpFaxCall` `:1165`) | UNMEASURED | Pass through | scope-1205 = a |
| 12 | `jobId` (**string**, :396) | `gh:JS:1275-1276` `required string` | UNMEASURED (HP spec names `JobId` in `EndJobNotification` only through B2655's C1:254-261, RELAYED) | Copy as is | scope-1205 = a |
| 13 | `jobInfo` (dynamic, :397) | `gh:JS:1279-1280`; `JobInfo` `:1323` (`activeJobDuration`, `applicationName`, `deviceJobName`, `jobCategory`, `jobDataSource`, `jobDestinations`, `jobDoneStatus`, `jobDoneTimestamp`, `jobPaused`, `jobStartedTimestamp`, `parentJobId`, `processedBy`, `totalJobDuration`) | UNMEASURED | (a) **`applicationName`** (`:1333-1334`): for jobs the suite's own apps started, write the app name, as HPAM's UUID map does (`RC:178-185`; proposal item 13). OXPd's own app identities and names are UNMEASURED; also remove the text `OXPd:` as `RC:85` does. (b) **`sequenceNumber`** (`:1299-1300`) goes in as `jobInfo.sequenceNumber`, the de-duplication key with the device (`02:377`). (c) **`deviceJobName`** **ON**. (d) **`jobStartedTimestamp` and `jobDoneTimestamp` are always filled** (both `required`, `:1357-1358`, `:1365-1366`); a 1.x record without them is a deviation. (e) **Enum values**: `jobCategory`, `jobDoneStatus`, `jobDataSource` and `processedBy` carry OXPd 2 prefixes (`gh:JSE`: `jcDigitalSend`, `jdsSucceeded`, ...). See section 5, gap 3. | scope-1205; names-1205 = b; time-1205 = a |
| 14 | `printInfo` (dynamic, :398) | `gh:JS:1287-1288`; `PrintInfo` `:1682` (`totalImpressions` :1752, `colorImpressions` :1728, `monochromeImpressions` :1736, `totalSheets` :1760, `simplexSheets` :1744, `duplexSheets` :1732, `blankSides` :1724, the `a4Equivalent*` set :1688-1712, `agents` :1720 (per-job supply use, `Agent` :45), `printSettings.econoMode` :1740 / :1771, `supplementalPrintInfo.printedSheetInfo.printedSheetSets[]` :1748 / :2121 / :1786, durations) | UNMEASURED | Pass through under OXPd 2 names (section 5, gap 2) | scope-1205 = a |
| 15 | `resourceId` (**string**, :399) | `gh:JS:1291-1292` **`required long`** (`StatisticsData.resourceId` `:2094-2095` is `long?`) | UNMEASURED | **Number to decimal string.** Omit when null. NexusAI falls back from `jobId` to `resourceId` (`NX:1347`). | scope-1205 = a |
| 16 | `scanInfo` (dynamic, :400) | `gh:JS:1295-1296`; `ScanInfo` `:1860` (`totalSheets`, `adfSheets`, `flatbedSheets`, `simplexSheets`, `duplexSheets`, `a4Equivalent*`, durations, `scannedSheetInfo.scannedSheetSets[]` {`count`,`mediaInputId`,`mediaSizeId`,`plex`} `:1919-1952`) | UNMEASURED (the server's own scan job status is a different source, `Oxpd1Scan.cs`) | Pass through. These names already match what NexusAI reads (`NX:1437-1453`). | scope-1205 = a |
| 17 | `deviceInfo` (dynamic, :401) | not a job member: built by the server per device (section 4) | section 4 | On job rows: identity `DA_*` keys + `LICENSE`, `LICENSE_INFO` + `platform`. Status and counters ride the supply row only. | platform-1205 = a; scope-1205 = a |

**Top-level members that are NOT columns and are removed before sending:** `$opMeta` (`gh:JS:1235`), `links` (`:1283`), `sequenceNumber` (`:1299`; moved into `jobInfo`), `userInfo` (`:1303`; renamed). The rule would drop them anyway (`bicep:474-495`), but sending them wastes ingestion and hides mistakes.

## 3. Supply table `HpamPrinterLogs_Supply_CL` (3 of 3 mapped; OXPd 2 only)

OXPd 1.x: **NOT AVAILABLE** (the product owner's ruling C-10, "Best effort, no 1.x supplies", `CLARIFICATIONS.md:58-62`). A 1.x device sends no supply row.

| # | Column | OXPd 2 source | Transform | Ruling |
|---|---|---|---|---|
| 1 | `TimeGenerated` (datetime, `bicep:420`) | snapshot time on the server | Send the read time; the rule overwrites it (`bicep:463`) | time-1205 = a |
| 2 | `supplies` (dynamic, :421) | `SuppliesInfo.suppliesList` (`gh:SUP:354`), items `Supply` (`gh:SUP:378`: `supplyType` :500, `supplyColor` :492, `supplyDescription` :496, `percentLifeRemaining` :452, `approximatePagesRemaining` :384, `productNumber` :460, `serialNumber` :464, `capacity` = `UnitCounter` {`count`,`unit`} :400 / :653-663, `state` :480, `levelState` :444, `stateReasons` :484, install/use dates :412-440, `lastErrorCode` :428, `brand` :396, `slotId` :468, `supplyUniqueId` :504) | Re-key to the Workpath names (section 5, gap 1, recommendation a) and keep the OXPd 2 keys beside them. Thresholds and anti-theft (`SuppliesConfiguration` `gh:SUP:297`) are **not** sent: they are not in the HPAM shape (scope-1205 = a). | scope-1205 = a |
| 3 | `deviceInfo` (dynamic, :422) | section 4 | identity + `platform` + status keys + `counters` | extra-1205 = a; platform-1205 = a |

**Periodic send.** HPAM sends supplies only after new jobs (`PRS:81-85`), so an idle printer never reports toner. OXPd sends one supply row per device **on a timer as well as after jobs**. The interval is not ruled; the drafter's default is hourly (Q4). This row is also the carrier for status and counters (ruling extra-1205 = a). NexusAI keeps a per-printer snapshot only from rows less than 7 days old by `TimeGenerated`, and **skips any row whose `deviceInfo.DA_NETWORK_HOSTNAME` is empty** (`NXS:73-77`). An OXPd row without a host name is therefore invisible to NexusAI's supply panels.

## 4. `deviceInfo` keys

**Identity keys (job and supply rows).** These are the ones NexusAI reads (`NX:1396-1406`, `NXS:232-245`). Workpath sends every String `DeviceAttribute` (`SR:98-114`). The full Workpath list is UNMEASURED (the SDK enum is in a binary, not in the library's source), and S11's real-row export settles it.

| Key | Type | OXPd 2 source | OXPd 1.x source | Note |
|---|---|---|---|---|
| `DA_NETWORK_HOSTNAME` | string | `DeploymentInformation.networkInfo[].hostName` (`gh:DEV:169`, `:360`) | server `Device.DnsName` (`gh Device.cs:26`); device read UNMEASURED | **Must be non-empty** (`NXS:76`). Which adapter, when there are several: UNMEASURED. |
| `DA_NETWORK_IPADDRESS` | string | `networkInfo[].ipV4` (`gh:DEV:364`) | server `Device.Address` (`Device.cs:24`) | |
| `DA_NETWORK_MACADDRESS` | string | `networkInfo[].macAddress` (`gh:DEV:372`) | UNMEASURED | |
| `DA_SYSTEM_MODELNAME` | string | `Identity.makeAndModelInfo.model` (`gh:DEV:299`, `:345`) | `GetManufacturerInfo` (`Oxpd1Read.cs:11-12`); server `Device.Model` (`Device.cs:22`) | Workpath's exact text (model vs family) UNMEASURED |
| `DA_SYSTEM_SERIALNUMBER` | string | `Identity.serialNumber` (`gh:DEV:307`) | `GetManufacturerInfo`; `Device.Serial` (`Device.cs:16`) | |
| `DA_SYSTEM_PRODUCT_NUMBER` | string | `Identity.productNumber` (`gh:DEV:303`) | UNMEASURED | |
| `DA_SYSTEM_FIRMWARE_VERSION` | string | `Identity.firmwareVersion` (`gh:DEV:287`) | `GetManufacturerInfo`; `Device.Firmware` (`Device.cs:20`) | |
| `DA_SYSTEM_FORMATTER_SERIAL_NUMBER` | string | `Identity.formatterSerialNumber` (`gh:DEV:291`) | UNMEASURED | read by `NXS:240` |
| `DA_SYSTEM_DEVICE_ID` | string | `Identity.deviceUuid` (`gh:DEV:283`) | UNMEASURED | |
| `DA_DEVICE_VENDOR` | string | constant `HP` set by the server | constant `HP` | Workpath's value UNMEASURED; NexusAI's synthetic feed uses `HP` (`syntheticFeed.js:397`) |
| `DA_SYSTEM_LANGUAGE` | string | **NOT AVAILABLE** in the OXPd 2 device models read | UNMEASURED | omit; read by `NXS:242` only for display |
| `LICENSE`, `LICENSE_INFO` | string | licence client C13 (state, message) | same | Workpath's value vocabulary (`SR:113-114`) UNMEASURED |
| `deviceName`, `deviceLocation`, `assetNumber` | string | `OwnerConfiguredInformation` (`gh:DEV:429`, `:425`, `:413`) | `GetCustomerInfo` (`Oxpd1Read.cs:14-15`) | Optional. Workpath's `DA_*` names for these are UNMEASURED; NexusAI's nested parser reads `deviceLocation` (`NX:1184`). |

**Platform (ruling platform-1205 = a).** `platform`: string, `"OXPd2"` or `"OXPd1"`, from the server's `Device.Platform` (`gh Device.cs:18`; enum `Oxpd2`, `Oxpd1` at `src/Datasec.Suite.Devices/DeviceVocabulary.cs:4-8`). It goes on every job and supply row. `"Workpath"` is written by no OXPd code: HPAM's records carry no platform key (`SR:98-114`). Until HPAM adds one, a consumer reads **absent = Workpath** (open item O4).

**Status keys (ruling extra-1205 = a; supply row only; OXPd 2 only, 1.x NOT AVAILABLE):**

| Key | Type | Source |
|---|---|---|
| `deviceStatus` | string, one of `dsReady`, `dsInPowerSave`, `dsInitializing`, `dsInError`, `dsOtherOperable`, `dsOtherInoperable`, `dsShuttingDown` | `Status.status` (`gh:DEV:492`, `:506-508`; values `gh:DEVE:1119-1140`) |
| `scannerState` | object {`isOnline` bool, `isBusy` bool, `hasPaperInAdf` bool, `hasPaperOnFlatbed` bool, `adfOutputBinIsFull` bool} | `Scanner` (`gh:DEV:457-487`) |
| `engineState` | object {`isOnline` bool, `isBusy` bool} | `PrintEngine` (`gh:DEV:434-452`); HP: "not supported this release" (B1:465, RELAYED): UNMEASURED on a device |
| `lastSeen` | string, ISO 8601 UTC | server `Device.LastSeen` (`gh Device.cs:37`) |

**`counters` object (ruling extra-1205 = a; supply row only; OXPd 2 `deviceUsage` `LifetimeCounters`, `gh:USE:364`; 1.x NOT AVAILABLE).** All values are integers (`long`):

| Key | Source |
|---|---|
| `counters.printImpressions` {`total`,`monochrome`,`color`,`blank`} | `PrintUsage.printImpressions` (`gh:USE:728`) = `ImpressionCounter` (`gh:USE:298-316`) |
| `counters.copyImpressions`, `counters.faxInImpressions`, `counters.printOtherImpressions` (same four keys) | `PrintUsage` `gh:USE:708`, `:720`, `:732` |
| `counters.printSheets` | `PrintUsage.printSheets` (`gh:USE:736`) = `SheetCounter` (`gh:USE:839`; inner fields not read: UNMEASURED) |
| `counters.scan` {`totalImages`,`adfImages`,`adfSheets`,`adfSimplexSheets`,`adfDuplexSheets`,`flatbedImages`,`flatbedSheets`,`copyImages`,`sendImages`,`faxImages`} | `ScanUsage` (`gh:USE:776-834`) |
| `counters.jobs` {`printJobCount`,`copyJobCount`,`emailJobCount`,`networkFolderJobCount`,`sendFaxJobCount`,`receiveFaxJobCount`,`internalStorageJobCount`,`removableStorageJobCount`} | `JobUsage` (`gh:USE:321-359`) |

None of the extra keys starts with `DA_`, so none can collide with a Workpath attribute name. The by-media-size, by-tray and dimensional breakdowns (`gh:USE:712-756`) are left out for now (scope-1205 = a, "the rest later").

## 5. Key-name and value gaps (recommendations for Tuesday, not rulings)

**Gap 1: supply keys.** NexusAI reads the Workpath SDK names `ConsumableTypeEnum`, `MarkerColor`, `Description`, `ApproxPercentRemaining` (a string, `parseInt`), `ProductNumber`, `SerialNumber`, `Capacity.MaxCapacity`, `Capacity.Unit` and `MakeAndModel` (`NXS:213-223`; shape in `syntheticFeed.js:354-375`). OXPd 2 sends `supplyType` (`stTonerCartridge`), `supplyColor` (`sccK`), `supplyDescription`, `percentLifeRemaining` (a number), `productNumber`, `serialNumber` and `capacity` {`count`,`unit`}.
- (a) OXPd writes the Workpath keys and values: `stTonerCartridge` to `tonerCartridge`, `stImageDrum` to `imageDrum`, `sccK` to `Black`, `sccC` to `Cyan`, `sccM` to `Magenta`, `sccY` to `Yellow` (value lists `gh:SUPE:163`, `:695`), and keeps its own keys beside them.
- (b) NexusAI's `parseSupplies` adds a fallback to the OXPd 2 names.
- **Recommendation: (a).** Kam's 21:01 sentence makes the HPAM shape the contract for every consumer, and a NexusAI fallback helps NexusAI only. **Caveat:** the Workpath names are known only from NexusAI's parser and synthetic feed, never from a real HPAM row. S11's export must confirm them before WP5.5 freezes the re-key (O1).

**Gap 2: `totalPages` vs `totalImpressions`.** This is narrower than B2655 thought. HPAM's columns have no `_s` suffix, so HPAM rows go to `parseLegacyRow` (`NX:902-915`), and that parser already reads `totalImpressions`, `monochromeImpressions` and `colorImpressions` (`NX:1367-1369`). Only `parseNestedRow` (rows from NexusAI's own ingest script with `_s` columns) reads `totalPages`/`colorPages`/`monoPages` (`NX:1160-1166`).
- (a) OXPd renames to `totalPages` and the others.
- (b) NexusAI adds the `*Impressions` fallback in `parseNestedRow`.
- **Recommendation: neither for OXPd; (b) as an optional NexusAI tidy.** Keep the OXPd 2 names: they are HP's job-statistics names and match what the HPAM-row parser reads. Renaming would break that parser.

**Further gaps found (not in B2655; each needs the same choice):**
- **Gap 3, enum values** (the largest). OXPd 2 serialises `jcDigitalSend`, `jcPrint`, `jdsSucceeded`, `jdsFailed`, `jdsCanceled` (`gh:JSE` JobCategory at :201, JobDoneStatus at :318). NexusAI tests `category === 'DigitalSend'` (`NX:1361`) and status `succeeded`/`failed`/`canceled` (`NXSRV:18346-18368`). With raw values, every OXPd scan counts as a print and no job counts as succeeded. **Recommendation:** OXPd strips the prefix to the Workpath value, with a fixed table per enum. Workpath's exact value text is UNMEASURED (O2).
- **Gap 4, user block nesting.** Covered by the wrap in job row 6. Without it NexusAI shows every OXPd job's user as `Unknown` (`NX:1337-1340`). `authenticationType` (`NX:1343`) has no OXPd 2 twin; the nearest is `authenticationKind` (`ak*` values, `gh:JSE:27`): O3.
- **Gap 5, minor print keys.** NexusAI reads per-job toner from `printInfo.tonerUsage.*` (`NX:1372-1376`), but OXPd 2 has `printInfo.agents[]`. It reads media size from `printInfo.printedSheetInfo[].mediaSizeId` (`NX:1415-1421`), but OXPd 2 nests it at `printInfo.supplementalPrintInfo.printedSheetInfo.printedSheetSets[]`. It reads pixels from `printedSheetInfo[].pixelInfo` (`NX:1380-1392`), which OXPd 2 does not have (NOT AVAILABLE). Per-job toner and media size would read empty. Which of these Workpath itself fills is UNMEASURED (O2), so the recommendation waits for S11's rows.

## 6. Design consequence of names-1205 = b: reporting travels apart from the diagnostic logger

The server's logging deny-list (`gh src/Datasec.Suite.Logging/DenyListData.cs:13-18`) masks values by property-name stem. Its "mail content" class (`subject`, `body`, ...) and its "file name" class (`filename`, `filepath`, `documentname`) match `emailSubject` and both `fileName` keys. It does not match `deviceJobName`, `uncPath`, `directoryPath`, `uri` or the address lists, because their normalised names contain no stem.

So with names ON, a record that passed through the suite logger would arrive half masked and inconsistent, and a logger that let the values through would break the server's own rule. **Where it belongs: in 02's C14 "Reporting forwarder" row (`02:377`), as one added rule.**
- The forwarder builds each record from the typed OXPd models straight into the Logs Ingestion request body.
- The record never passes through `ILogger` or the suite logger. The diagnostic log may record only counts, device, sequence numbers and the HTTP status.
- Unlike HPAM, which logs every body in chunks (`RC:91-93`), OXPd never logs a reporting body at any level.
- The deny-list stays as it is for diagnostics. The C14 tests prove both halves: a record with names ON reaches the ingestion stub unaltered, and the diagnostic log of the same run holds none of its name values.

## 7. Open items (UNMEASURED; settled by S11's tenant export or a device run)

- O1. The Workpath supply JSON keys and values in a real `HpamPrinterLogs_Supply_CL` row (gap 1). Tenant export.
- O2. Workpath's enum value text for `jobCategory`, `jobDoneStatus`, `jobDataSource` and `processedBy`, and whether Workpath fills `tonerUsage`, `printedSheetInfo` and `pixelInfo` (gaps 3 and 5). Tenant export.
- O3. The exact shape of Workpath `extendedUserInfo` (wrapper keys, `authenticationType` vs `authenticationKind`, any department or location keys). Tenant export.
- O4. Whether HPAM will add `platform: "Workpath"`, or consumers keep reading absent as Workpath. Tuesday or the Workpath team.
- O5. The full list of `DA_*` keys Workpath sends, and the text of `DA_SYSTEM_MODELNAME`, `DA_DEVICE_VENDOR`, `LICENSE` and `LICENSE_INFO`. Tenant export.
- O6. A given customer's live rule may differ from the template (A9:245, RELAYED). Tenant export of the rule.
- O7. Every OXPd 1.x job field: needs a captured `EndJobNotification` payload. Device run on a 1.x printer.
- O8. `DA_NETWORK_HOSTNAME` on OXPd 1.x (no 1.x read in `Oxpd1Read.cs:9-33` returns a host name), and which adapter's `hostName` to use on a multi-adapter OXPd 2 device. Device run.
- O9. `engineState`, and whether `status`, `scanner` and `deviceUsage` answer on a real OXPd 2 printer. Device run.
- O10. OXPd's own app identities, and the names that replace them in `jobInfo.applicationName` (row 13). What does a device record of an OXPd-app scan carry in `applicationName`? Device run.
- O11. `SheetCounter` inner fields (`gh:USE:839`). Read at build; no hardware.
- O12. Whether the 1.x `EndJobNotification` carries start and done times (the always-filled rule, row 13 d). Device run.
- O13. The supply timer interval (Q4), and whether the periodic row needs its own high-water mark. Tuesday.

## 8. For the NexusAI ticket (ruling time-1205 = a): paste as scope

> The HPAM Azure offer's data collection rule overwrites every record's `TimeGenerated` with its arrival time (`transformKql: 'source | extend TimeGenerated = now()'`, offer `main.bicep:457`, `:463`). After an outage, a backlog of printer jobs therefore lands as "now". NexusAI windows and orders the job table on `TimeGenerated`: `backend/azureLogAnalytics.js:859-861` (`where TimeGenerated > ago(...)`), `:874` (`order by TimeGenerated desc` before `take`), and the 7-day default at `:621-626`. Its parsers already read the job's own times but fall back to `TimeGenerated` (`:1217-1218` nested, `:1351-1352` legacy). Scope: report windows and ordering on the job's own done time from the record, `todatetime(jobInfo.jobDoneTimestamp.time)`, falling back to `TimeGenerated` when it is absent, in the KQL itself, not only in the parser. Keep a coarse `TimeGenerated` pre-filter, widened by a backlog margin, for query cost. The supply snapshot query (`backend/services/supplyDataService.js:73-77`, `arg_max(TimeGenerated, ...)`) stays on `TimeGenerated`: a snapshot's arrival time is its age. No change to the Azure offer. OXPd will always fill `jobInfo.jobStartedTimestamp` and `jobInfo.jobDoneTimestamp`.

## 9. WP5.5 resize (what WP0.8 owes: "map filed; WP5.5 resized from it", `03:297`)

The drafter's estimate, not measured: **M** (`03:363` says "S in the draft"). The map adds work the draft did not count:
- per-enum value tables (gap 3)
- the supply re-key (gap 1)
- the user wrap with allow-list and per-tenant HMAC switch
- the app-name substitution
- a timer-driven supply, status and counters row with three more OXPd 2 pull clients (`supplies`, `device`, `deviceUsage`; nothing calls them on main, B2655)
- the logger separation and its two-sided test (section 6)

OXPd 1.x job rows stay UNMEASURED until O7.

## Deviation register (S11's pass rule: "every field a customer query can use is filled or listed as a deviation", `03:202`)

| Field | Deviation |
|---|---|
| `printInfo.printedSheetInfo[].pixelInfo` | NOT AVAILABLE on OXPd 2 (no pixel member in `gh:JS`) |
| `DA_SYSTEM_LANGUAGE` | NOT AVAILABLE in the OXPd 2 device models read |
| `deviceInfo.platform` | added; absent on Workpath rows |
| `HpamPrinterLogs_Supply_CL` from OXPd 1.x | NOT AVAILABLE (C-10) |
| status, `counters` from OXPd 1.x | NOT AVAILABLE |
| every OXPd 1.x job field | UNMEASURED (O7) |
| `TimeGenerated` | arrival time on both platforms (offer rule); job time is in `jobInfo` |
