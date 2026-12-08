# What Datasec holds for HP OXPd development (read-only inventory, 2026-12-09)

Roots: WIP = `/Volumes/DEV-Working/Datasec/WIP`; NAS-LIB = `/Volumes/DEV-Working/Datasec/Friday/2026-11-19_oxpd-friday-work-and-library/OXPd`; PROJ = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; CLONE = `PROJ/.tools/b2867b-x387/clone` (newest seat clone of the code).

## BLUF
- We hold **1.9 release notes (9 Feb 2026) and the 1.9 DEMOS only**. We do NOT hold the OXPdLib 1.9 package, the Action/Security service WSDLs or clients, or the 1.9 guides (demos' Manifest lists 110 `OXPdLib-1.8.4*` entries, 0 `OXPdLib-1.9`).
- The newest full OXPd 1.x SDK on disk is **1.8.4.1** (NAS-LIB). The code is built on 1.8.4.1 WSDLs; the project's own record says "nothing is built on 1.9" until HP's package arrives (ask H7).
- OXPd 2: **Beta 10 and Beta 11 SDKs plus simulator 6.40.0.1701 (.ova)** are held. Beta 11 adds `service.action` and `service.licenseManager`.
- Could not read: both Word docs (`Understanding the HP OXPd 1.9SDK.docx`, `Steves Readme Notes.docx`) are password-encrypted (CDFV2 Encrypted).
- Firmware: only "FutureSmart 4.7 is the first fleet release with the full 1.9 feature set"; no device list for 1.9 is on disk.

## 1. OXPd 1.9 held (`WIP/OXpd1.9`)
- `1.9.0 Release Notes.txt` (read whole). Dated **February 9, 2026**, "Group XX", HP Confidential. Highlights:
  - Supported products: "Enterprise (FutureSmart): the first fleet release to support the full OXPd 1.9 feature set is FutureSmart 4.7." No model list.
  - OXPdLib rename: .NET -> ".NETFramework" (legacy), .NETCore -> ".NET"; JavaScript reintegrated into OXPdLib, "current JavaScript version is 2.6, which does not support the 1.9 release".
  - **Action Service added** (SOAP; replaces legacy Callback Operation service; filtering and polling for cloud / zero-trust).
  - **Security Service added** (cryptographic signatures for device <-> agent messages).
  - Known issues: none stated. Points to `https://developers.hp.com/oxpd-netjava/oxpd-netjava-documentation`; API docs named: `OXPdLib-1.9.chm` (.NET), `Java/docs/index.html`, JavaScript `dist/docs`. **None of those files are in what we hold.**
- `Understanding the HP OXPd 1.9SDK.docx` (114 KB): **encrypted, unreadable** (`file` = CDFV2 Encrypted; textutil returns ciphertext). Contents not known.
- `hp-ext-oxpd-demos-1.9/` (identical file set to NAS-LIB `OXPd1-NET-Java/Demos/hp-ext-oxpd-demos-1.9`; only a .vsd and a test PDF differ in bytes):
  - `Revision.txt`: package "hp-ext-oxpdui-1.4.zip", build date 05/01/2024, git rev 6350435c...; so the "1.9" demo bundle's own build metadata is a 2024 OXPdUI 1.4 build.
  - `Manifest.txt` (351 KB): lists OXPdLib **1.8.4** DLLs/JAR/CHM (110 hits), 0 for 1.9; only WSDLs listed are the AuthenticationAgent demo's SignOnService WSDLs. OXPdLib targets net8.0 (`OXPdLibCore-1.8.4.dll`). Also lists OXPdUI (Windjammer, Omni, MultiUI), Java codegen/docs, ExampleClients (DotNet/Java: Scan, Copy, SendFax, Accessories, UIConfiguration, Quota, Statistics, Ipp, Test) and ExampleAgentServices (Authentication, Authorization, Quota, Statistics).
  - `Demos/`: AuthnAuthz (AuthenticationAgent, AuthorizationAgent), CopyKiosk, MoreOptions, OneTouchScan, OXPdRemoteControlPanel, PullPrint (IPP), Quota, ScanPreview, SendFax, Statistics; plus `IIS-Setup.bat`, `IIS-SetupDemos.bat`.

## 2. OXPd 2 Beta 10 / Beta 11 held
- `WIP/OXPd2-SDK-Beta-10-20260416` (SDK 0.10.0): `documentation/` (oxpd2-sdk-documentation-0.10.0 .exe/.AppImage + .sig), `tools/` (postman collections OXPd2 + CDM + environment; `certificates/` with ExtSDKRootCA, generateHPExtSDKExample.sh, san.conf; `spu/` spu-cli + spu-gui), `specifications/` (`com.hp.ext.service.*` and `types.*` folders), `libraries/` (java `oxpd2lib.jar`, dotnet netstandard2.0, js), `examples/` (dotnet host, java gradle, js, common), `demos/` (simpleCopy, simpleScan, pullPrintAuth, storedJob, statsDemo, kioskAndBrowser), `LICENSE.txt`.
- `WIP/OXPd2-SDK-Beta-11/OXPd2_SDK_Beta11_20261711` (SDK 0.11.0): same layout. Spec differences vs Beta 10: **adds** `service.action`, `service.licenseManager`, `types.usb`, new demo `userPolicyAuth`; **drops/renames** `types.application`, `types.authentication`, `types.solutionManager`, `types.usbTypes`.
- `WIP/OXPd2-SDK-Beta-11/HPExtSim_6.40.0.1701_202611012146/`: simulator `.ova` (3.8 GB) + `.sig`. Not unpacked. (The project's H5 text still names the older `HPExtSim_6.38.0.793.ova`: `PROJ/1_Project_Definition/Registers/QUESTIONS_BY_OWNER.md` H5.)
- NAS-LIB also holds Beta 9 and Beta 10 zips (`OXPd2/SDK/`), 47 SDK guides (`OXPd2/Docs/SDK-Documentation/guides/`), `compatible-devices.md`, `platform-versions.md`, `publish.md`, `oxpd2-download.md`.
- Key material: the SDK tools folders carry `ExtSDKRootCA.key` (private key; path only, not read or copied).

## 3. Other WIP items
- `Jedi_ResourceAnalysis_1.2.1/`: HP Jedi Resource Analysis SDK 1.2.0/1.2.1 (release notes dated 2 Sep 2014; PDF guide, MemoryProfiler, worksheet) - memory-use analysis of solutions on old FutureSmart MFPs (CM4540, M4555, CP5520, M525, M575...). Read from its ReleaseNotes.txt.
- `Jedi_Simulator_SDK1/Jedi_Simulator_SDK_New/`: Jedi simulator SDK zip (`Sdk_20210603_...jedi-simulator-sdk.zip` + MD5) with Jedi/Print/Scanner Simulator user guides, memory-use tool guide, open-source attribution PDF.
- `OXPD Button/`: HP Button Manager (`ButtonManager.exe`, GUI zip, how-to PDF/ODT) to read/re-point the OXPd console-app launch button URL (from `steves Readme.txt`).
- `oxpd-javascript-2/`: generated HTML API docs (`doc/`) and `lib/` of the OXPd JavaScript library v2 (oxpddeviceinfo, oxpddiscovery, ...). Not opened beyond file names.
- `STBInstall-Base-files4/`: `STBInstall-Base-4.17.2.0_20190507.zip` + md5 - a base-install package (2019); purpose not stated in the folder; not unpacked.
- `OXPD Questions/`: 20 sample Android `.apk` files (AuthenticationAgent, CopySample, ScanSample, PrintSample, StatisticsSample, DeviceUsage, Supplies, LauncherSample, ...), a Button Manager copy, and a meeting recording (`Call with Kamil Kreiser-20261202_153232...mp4`, not played). Android-style OXPd/Workpath samples; provenance not stated.
- `Steves Readme Notes.docx`: **encrypted, unreadable**.

## 4. What the OXPd_2 code uses from OXPd 1.x and 2
- Caveat: `PROJ/2_Project_Files` on disk is a stale 26-file CI skeleton (`README.md` reserves names `Adapters.Oxpd1` / `Adapters.Oxpd2`). The real code is in the seat clones; I read `CLONE`.
- **Generation targeted: both.** `PROJ/2_Project_Files/README.md:3` "HP printers that run HP OXPd 1.x and OXPd 2".
- **OXPd 1.x (SOAP 1.2, own hand-written client, no HP library linked)**, built from **SDK 1.8.4.1** WSDLs:
  - `CLONE/contracts/oxpd1/hp/` (35 files from `OXPdLib-1.8.4.jar`; README `CLONE/contracts/oxpd1/README.md`): schema folders for common, media, options, security domain and services accessories, authentication, authenticationagent, authorization, certificatemanagement, deviceinfo, scan, test, uiconfiguration. No Action or Security service, no 1.9.
  - Client: `CLONE/src/Datasec.Suite.Adapters.Oxpd1/` (Oxpd1Client, Oxpd1Soap, Oxpd1Read, Oxpd1Writer, Oxpd1Scan, Oxpd1Session) and `Adapters.Oxpd1.Agents/` (Oxpd1AuthenticationAgent, Accessories, Callbacks).
  - Operations named in code: GetManufacturerInfo, GetCustomerInfo, GetAuthenticationAgentRecords, GetOwnedAccessoryRecords, GetSignInMethods, RegisterAuthenticationAgent / UnregisterAuthenticationAgent, Register/UnregisterTopLevelButton, GetTopLevelButtonRecords, GetScreenCapture (Test service), scan option calls (GetDefault/Basic/FileOptions, ...). Certificate management and Test enable/disable are described in the README as planned write lanes.
  - Brief: `PROJ/1_Project_Definition/Briefs/2026-11-25_B2100_SEAT-X75_oxpd2-row4-uiconfig.md` (UIConfiguration writer, "builds on 1.8.4.1").
- **OXPd 2 (REST/OpenAPI)**: `CLONE/contracts/oxpd2/hp/` holds 16 service folders (application, authentication, copy, device, deviceUsage, jobStatistics, printJob, scanJob, sdkSupport, security, solutionDiagnostics, solutionManager, supplies, usbAccessories, userPolicy, webHook) + types folders; hashes in `CLONE/contracts/oxpd2/inputs.sha256`. Some files are labelled "1.0 (Beta 11)" (e.g. `.../types.localizationTypes/1/0/openapi.json:6`), but there is no `service.action` or `service.licenseManager` folder. Datasec's own clients in `CLONE/src/Datasec.Suite.Adapters.Oxpd2/` (Generated, Device, DeviceAuth, Callbacks); HP's `OXPd2Lib` is deliberately NOT used or shipped (README rules G1, R2).
- Design: `PROJ/1_Project_Definition/Design/03_plan-of-attack-and-build.md:366` (C3, K-1) and `:887` (what is built for 1.x; "nothing has run on a device").

## 5. Gaps the project itself has recorded
- `PROJ/1_Project_Definition/Briefs/2026-11-25_B2100_SEAT-X75_oxpd2-row4-uiconfig.md:7`: "The project holds no 1.9 SDK package" (citing CLARIFICATIONS.md:1144); "whether anything is built on 1.9 before HP's package arrives (nothing is)" (CLARIFICATIONS.md:1146).
- `PROJ/1_Project_Definition/Registers/QUESTIONS_BY_OWNER.md` H7 (line 787, changed 2026-11-25 to ask for the 1.9 SDK package: "OXPdLib 1.9 with the Action and Security service clients, their WSDLs and the 1.9 guides"); also asks the lowest firmware 1.9 needs and OXPd 1.x support period.
- Same file, H5 (line 685): developer key for LaserJet Debug Bridge, simulator image + guide, pilot firmware. H3, H6 (licence terms), H8 (six technical points HP's OXPd 2 guides leave open).
- Same file, A22 (line 381): ask the team whether HP ever gave Datasec anything newer than 1.8.4.1.
- `PROJ/1_Project_Definition/Design/02_architecture.md:266`: 1.9 "soon" since 2017, "treat as absent"; superseded by Kam's tap of 2026-11-25 10:52 "Target HP's 1.9" (C-85, `Briefs/2026-11-25_B2083_SEAT-R322_oxpd2-records-hp19-hpasks.md`).
- `PROJ/1_Project_Definition/Briefs/2026-11-24_B2030_SEAT-R310_oxpd2-r-records-and-jira.md:195`: schedule note "OXPd 1.9 by 20 Dec, OXPd 2 by 12 Jan".
- `03_plan-of-attack-and-build.md` K-2 (line 1345): HP prose says WS-Addressing 2004, HP service files say 1.0; "which a device accepts: UNMEASURED". R32 (line 1033): HP's older SDK guide has a no-reverse-engineering clause, not weighed.
- No agent has run any call on a printer/simulator beyond one M577 first run (`PROJ/CLAUDE.md` line 62); PROJ BACKLOG.md has only "Owed" and a WP/Jira-key section (3,400 lines; headings only skimmed).

## 6. Questions the portal could answer (things not on disk)
1. OXPdLib 1.9 downloads: .NETFramework, .NET (net8), Java, JavaScript builds, and `OXPdLib-1.9.chm` / Java docs / JS docs named in the release notes.
2. WSDLs/XSDs for the **Action** service and **Security** service (1.9), and any 1.9 changes to existing service WSDLs.
3. The 1.9 guides: Understanding the OXPd 1.9 SDK (we hold it encrypted), Action and Security service specifications, security model update, SDK compatibility guide for 1.9 (NAS-LIB's `sdk-compatibility-guide.md` has no 1.9 mention).
4. Firmware compatibility matrix: which FutureSmart versions/models support Action/Security (notes say only FS 4.7+; the project says its FS5 M577 already offers both, per B2083 line 117).
5. A true 1.9 SDK package (`hp-ext-XX-oxpd-1.9`) with a Manifest/Revision (the demos' Revision.txt shows only an OXPdUI 1.4 build).
6. Signing/certificate tooling for the Security service (key/cert provisioning), and whether OXPd 1.9 solutions need HP approval.
7. 1.9 simulator (our 1.x simulator is 1.3; Jedi simulator 2021) and an updated Button Manager (held: 1.1.0).
8. Licence terms of the 1.9 package (redistribution; reverse-engineering clause); support period for OXPd 1.x.
9. Updated demos built on OXPdLib 1.9 (ours bundle 1.8.4 libs), and sample code for Action-service polling.
10. Beta 11 GA status, current simulator version, Beta 11 release notes/changelog (none found beside the SDK folder).

## Not read
Both encrypted .docx; the .ova; zips; meeting mp4; apks; Jedi PDFs; BACKLOG.md body; the CLARIFICATIONS.md lines cited (taken from briefs that quote them).
