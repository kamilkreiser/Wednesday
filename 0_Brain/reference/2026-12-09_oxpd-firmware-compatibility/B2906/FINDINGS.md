---
date: 2026-12-09
type: reference
source: B2906 research agent (Opus, in session, s512); its file write was refused by the harness, so Tuesday s512 saved its returned text here, condensed. Decisive quotes re-read at source by Tuesday s512 (how-it-works.md:28 and :36, README_Beta_10.txt:5-7 and :56, 1.9.0 Release Notes.txt:27-28, compatible-devices.md:9, forum thread :152).
status: live
---

# B2906: OXPd firmware rows, the M577 and FS6, simulator feasibility

LIB = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Source_Documents/2026-11-19_library-from-friday-nas-backup/OXPd`; WIP = `/Volumes/DEV-Working/Datasec/WIP`.

## FOUND
- **Beta 10 min firmware:** 6.38.0.793-202605190445 (`LIB/OXPd2/SDK/README_Beta_10.txt:5-7`, released 2026-06-01, build 20260416.1). Known issue :56: a Beta 9 bundle on Beta 10 firmware hangs the device. (No README in the WIP Beta 10 folder.)
- **Beta 11 min firmware:** 6.40.0.1701 is NOT stated on disk (no README; 0 hits in its docs app); it stays RELAYED from Kam's 07:25 post of HP's release note. Simulator .ovf line 19 names `HPExtSim_6.40.0.1701_11092026`.
- **OXPd 1.9:** "The first fleet release to support the full OXPd 1.9 feature set is FutureSmart 4.7." (`WIP/OXpd1.9/1.9.0 Release Notes.txt:27-28`). OXPd1 is "a standard feature in every subsequent firmware version up to and including FutureSmart 5" (`LIB/OXPd2/Docs/how-it-works.md:36`). The M577 is listed for OXPd .NET/Java and JavaScript (`LIB/OXPd1-NET-Java/Docs/sdk-compatibility-guide.md:133`, agent-read).
- **OXPd2 and FS5:** "OXPd2 is available on only the newest devices running FutureSmart 6 and later firmware versions ... Those devices will not support OXPd1" (`how-it-works.md:28`). Supported models "will be defined prior to production release" (`compatible-devices.md:9`). Whether an M577 can run any FS6 firmware is NOT on disk (M577/Jedi 0 hits in OXPd2 docs; control 'FutureSmart 6' hit). Relayed: `OXPd_2/1_Project_Definition/Briefs/2026-11-23_B1974_SEAT-X48_oxpd2-h.md:5` quotes Tuesday's B1968 read of HP's M577 firmware readme: 21 'FutureSmart Bundle Version 5' lines, 0 'Version 6'.
- **Project records already agree:** OXPd_2 CLARIFICATIONS.md:1064 calls the M577 "the project's lab printer for the older-generation tests"; the OXPd2 test path is HP's simulator on Kam's old Windows PC (CLARIFICATIONS.md:330-362, card datasec-oxpd-simulator-windows-host-1120; Hyper-V / Credential Guard on that PC left as a question there).
- **Simulator image:** VMware hw 17, `ubuntu64Guest` (x86-64), 8 vCPU, 16384 MB, 50 GiB disk, one E1000 NIC bridged, `nestedHVEnabled=true` (.ovf :131). HP forum (LIB Support-Forum 2026-10-14 thread :152, re-read by Tuesday): nested virtualisation required, Hyper-V must be disabled on a Windows host, cannot be hosted inside a Hyper-V VM. :144 wired network; :83-93 each simulated printer has its own MAC/IP.
- **What it emulates:** "uses the same firmware installed on OXPd2 compatible print devices" (`LIB/OXPd2/Docs/oxpd2.md:50`); Large and Small Display MFP; SDK examples bind and get an admin token; solution bundles install; Simulated HID Device API covers card swipe (`sdkSupportServiceOverview.md:8`). A per-service list is in HP's Simulator Guide PDF, not on disk.

## TESTED / NOT TESTED
- Tested read-only: .ovf (extracted to scratchpad only), 1.9 release note, README_Beta_10, both docs apps (scratchpad copies), forum threads, Azure Retail Prices API once.
- Not tested: nothing booted, installed or converted; .sig not verified; .vmdk not extracted. Encrypted, unread: the 1.9 docx, Steve's Readme Notes docx, the Jedi simulator PDFs.

## HOW
Verbatim quotes with path:line; every NOT FOUND paired with a positive-control term that hit in the same file (agent's report). Tuesday re-printed the decisive lines with sed -n.

## PROPOSED REGISTER ROWS
(pasted into ../FIRMWARE.md by s512)

## SIMULATOR LANE PROPOSAL
BLUF: the simulator is an x86-64 VMware image needing nested VT-x and a wired bridged NIC, and HP says it cannot run inside Hyper-V. That rules out this Apple Silicon Mac (no x86 nested virtualisation: general platform knowledge, not an HP document) and makes Azure a poor fit (Azure VMs run on Hyper-V; Standard_D8s_v5 australiaeast US$0.48/h Linux, US$0.848/h Windows per the Azure Retail Prices API 2026-12-09). Recommendation: Kam's old Windows PC, the host already chosen on 2026-11-20 — it needs VMware Workstation 16+, VT-x passthrough, Hyper-V/VBS off, 8+ cores, about 24-32 GB RAM, about 60 GB disk, the cabled adapter.

Question for HP if Kam wants a real OXPd2 device (Kam sends; no internal names): "Is the HP Color LaserJet MFP M577, currently on FutureSmart 5 (bundle 5.10.0.7), able to run FutureSmart 6 firmware, and in particular the 6.40.0.1701 build that the OXPd2 Beta 11 SDK requires as its minimum? If it cannot, which current HP device models do you recommend as an OXPd2 Beta 11 development and test device?"

B2906 DONE: OXPd2 runs only on FutureSmart 6+, so the FS5 M577 cannot be a Beta 11 device as it stands; whether HP offers FS 6.40 for the M577 is not on disk, so the question goes to HP.
