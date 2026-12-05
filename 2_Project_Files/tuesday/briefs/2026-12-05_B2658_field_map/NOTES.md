DONE: The WP0.8 no-hardware field map is filed in FIELD_MAP.md. It maps 17 of 17 job columns and 3 of 3 supply columns to OXPd 2 sources (OXPd 1.x field detail UNMEASURED) and names the deviceInfo keys: 13 identity keys (11 `DA_*` plus `LICENSE` and `LICENSE_INFO`; 12 mapped, `DA_SYSTEM_LANGUAGE` NOT AVAILABLE), 3 optional owner keys, `platform`, 4 status keys and the `counters` object (5 groups). It sets out the two key-name gaps with recommendations, plus three further gaps (enum value prefixes, the user-block wrap, minor print keys), the logger-separation paragraph, 13 open items, the NexusAI ticket scope, and a WP5.5 resize from S to M.

# B2658 NOTES (drafter, read-only, 2026-12-05; `date` at drafting 21:09:15 AEDT)

## FOUND

1. **The contract is HPAM's code, and it agrees with B2655.** The offer has 17 and 3 columns (`main.bicep:384-402`, `:419-423`), and its rule overwrites `TimeGenerated` (`:457`, `:463`). The script twin is identical. HPAM's app builds the job record by serialising the Workpath `StatisticsJobData` with gson and adding `deviceInfo` (`ReportingClient.kt:66-90`). It sends supplies as one `{supplies, deviceInfo}` object, only after new jobs (`PrintReportingService.kt:81-85`).
2. **OXPd 2's job model has the same top-level names as the 17 columns, with four exceptions.** `userInfo` must become `extendedUserInfo`. `resourceId` is a `long`, but the column is `string` (`gh:JS:1291-1292` vs `bicep:399`); this was not in B2655. `sequenceNumber`, `links` and `$opMeta` are not columns. `deviceInfo` is server-built.
3. **New, not in B2655: the user block must be wrapped.** NexusAI's parser for HPAM rows reads `extendedUserInfo.authenticatedUserInfo.userName` and `extendedUserInfo.authenticationAgentName` (`azureLogAnalytics.js:1337-1344`). A flat rename of OXPd 2's `AuthenticatedUserInfo` would show every user as `Unknown`.
4. **New, not in B2655: enum value prefixes.** OXPd 2 serialises `jcDigitalSend`, `jdsSucceeded`, `stTonerCartridge`, `sccK` and so on (`Enums.cs` of JobStatistics, Supplies and Device at the pinned sha). NexusAI compares against `DigitalSend` (`azureLogAnalytics.js:1361`) and `succeeded`/`failed`/`canceled` (`server.js:18346-18368`).
5. **The `totalPages` gap is narrower than B2655 said.** HPAM rows (columns without `_s`) take `parseLegacyRow` (`azureLogAnalytics.js:902-915`), which already reads `totalImpressions`, `monochromeImpressions` and `colorImpressions` (`:1367-1369`). Only `parseNestedRow` (`_s` rows from NexusAI's own ingest script) reads `totalPages` (`:1160-1166`). The recommendation is that OXPd keeps OXPd 2 names.
6. **The deny-list does not catch every name field.** Its stems (`DenyListData.cs:16-17`) catch `emailSubject` and `fileName`. They do not catch `deviceJobName`, `uncPath`, `directoryPath`, `uri` or the address lists. With names ON, the case for keeping the reporting record off the suite logger is therefore consistency, not only the deny-list (FIELD_MAP section 6).
7. **NexusAI's supply panels drop any row with an empty `deviceInfo.DA_NETWORK_HOSTNAME`** (`supplyDataService.js:76`). No OXPd 1.x read in the repo returns a host name (`Oxpd1Read.cs:9-33`; `host` 0 hits, control `manufacturer` 5).
8. **The platform enum on main is `Oxpd2`, `Oxpd1`** (`src/Datasec.Suite.Devices/DeviceVocabulary.cs:4-8`). `Workpath` has 0 hits there (control `oxpd` 2), and HPAM records carry no platform key. Consumers read absent as Workpath unless HPAM changes (O4).
9. **HP's OXPd 1.x statistics specification is in the project folder, not only on the NAS:** `Source_Documents/2026-11-19_library-from-friday-nas-backup/OXPd/OXPd1-NET-Java/Docs/oxpd-statistics-service-specification.md`. It describes the method of operation, not the data fields. `printinfo` has 0 hits (control `jobstatisticsdata` 2); line 44 names only "JobStatisticsData (All data pertaining to the job)". OXPd 1.x field mapping stays UNMEASURED (O7).
10. **A commission path is wrong:** `hpam-api-main/API/deploy/hpam_logs.sh` does not exist. The file is `hpam-api-main/deploy/hpam_logs.sh`, and it has the same sha256 as `hpam-marketplace-main/deploy/hpam_logs.sh`.
11. **The design is consistent with the map, with one gap.** 02 C14 (`02:377`) names "Job statistics and supplies (OXPd 2)" only, while F63 (`02:128`) includes the OXPd 1.x Statistics agent. A later documents pass should make C14 name the 1.x job feed too. 03 WP0.8 (`03:297`) owes "map filed; WP5.5 resized from it". Both are in FIELD_MAP sections 9 and 10.

## Questions for Tuesday (each has a default; the map uses the default)

- **Q1.** Does `emailInfo.fromAddress` follow the user switch (user-1205: in clear, hash on the tenant switch) or names-1205 (ON)? Default: the user switch, because it is the signed-in user's own address. Recipients and subject stay ON per names-1205 = b.
- **Q2.** Should `fullyQualifiedUserName` (`gh:JS:271`, required on OXPd 2) join the user allow-list? NexusAI uses it as a fallback (`azureLogAnalytics.js:1339`). Default: yes, under the same hash switch. It was not in B2655's allow-list, so it needs Tuesday's nod.
- **Q3.** Do the destination account names (`folderInfo`, `ftpInfo` and `httpInfo` `.userName`, `driverInfo.userName`) follow the user hash switch? Default: yes for `driverInfo.userName` and `userDomain`, which are the job's user. Destination account names are ON as HPAM sends them, and hashed too when the switch is on.
- **Q4.** What interval for the periodic supply, status and counters row? Default: hourly, plus after jobs as HPAM does.

## TESTED

**Read:**
- The commission and DRAFTER_RULES, whole.
- The seven cards, by `decision_queue.sh show <id>` only, into the scratchpad. Each output held its id once.
- B2655 `PROPOSAL.md`, `REPORT.md` and `SOURCES.md`, whole.
- B2655's GitHub copies: the JobStatistics, Supplies, Device and DeviceUsage models, `DenyListData.cs`, `Device.cs`, `ScanTypes.cs` and `Oxpd1Read.cs`, by the line ranges cited.
- Four more GitHub files fetched at the pinned sha: three `Enums.cs` and `DeviceVocabulary.cs`.
- `main.bicep:340-525`, filtered: 1 line naming a key-type word was suppressed.
- `hpam_logs.sh:100-175`, filtered.
- `ReportingClient.kt`, `StatsRepository.kt`, `PrintReportingService.kt` and `DummyDataFactory.kt`, whole, filtered.
- HP's 1.x statistics spec: headings and a grep.
- `02_architecture.md`: lines 126-130, 374-379 and 796-815.
- `03_plan-of-attack-and-build.md`: lines 200-203, 295-299 and 361-365.
- `CLARIFICATIONS.md:56-63`.
- NexusAI `azureLogAnalytics.js`: lines 615-630, 850-920 and 1095-1500.
- NexusAI `supplyDataService.js` whole, `syntheticFeed.js:340-410`, and `server.js:18340-18380` plus a route grep.

**NOT read:**
- `02` and `03` beyond the ranges above.
- The remaining NexusAI report routes (scans, scan destinations, job status) line by line.
- `azureLogAnalytics.js` beyond line 1500.
- The Workpath SDK `DeviceAttribute`, `StatisticsJobData` and `Supply` classes (binary, not in the library's source).
- The NAS. It was not needed: the spec copy is in the project.
- The OXPd 2 server code that will host C14 (none exists on main per B2655).
- `SheetCounter`'s fields.

**NOT run:** no build, no test, no Azure, no live Log Analytics query, no device. No real HPAM row was seen.

## HOW

- **GitHub:** `gh api -X GET` only, with `GH_CONFIG_DIR` set to OXPd_2's `.gh-config`. Main was read first (`2e356dc0`, unchanged). Each relied-on file's main blob sha was compared with `git hash-object` of the local copy; all equal (SOURCES section 3). No git verb ran in any project folder.
- **Line pointers:** every `file:line` in FIELD_MAP was printed in this session by `awk NR`, `grep -n` or an awk filter on JSON property lines. None was copied from B2655 without a re-print, except the B1, B2, C1, C2 and A9 report lines, which are marked RELAYED.
- **Absence claims and their positive controls (`/usr/bin/grep -o -i -c`):**
  - `pixel` in the JobStatistics models: 0 (control `impressions` 18).
  - `language` in the Device models: 0 (control `firmware` 3).
  - `host` in `Oxpd1Read.cs`: 0 (control `manufacturer` 5).
  - `workpath` in the Platform enum: 0 (control `oxpd` 2).
  - `printinfo` in the 1.x spec: 0 (control `jobstatisticsdata` 2).
- **Fences kept:**
  - Writes only in this folder (`mkdir -p`, then these three files; SOURCES placed with `cp -n`). Nothing deleted, no `cd`.
  - No Jira, mail, board, card or GitHub write.
  - No credential, `.env` value, real serial or printer address printed into any file. The HPAM emulator branch's dummy values and NexusAI's synthetic `SYNTH-` values were seen on screen but not copied.
  - Key folders (`certificates`, `keys`, `*.key`, `*.pem`) were excluded from the one bounded library grep.
- **Clock:** from `date` in the session (21:09:15 AEDT). The scratchpad copies of the four enum and vocabulary files and the card outputs are not kept, because the commission allows three files. SOURCES gives their sha256 and blob ids so they can be re-fetched.
