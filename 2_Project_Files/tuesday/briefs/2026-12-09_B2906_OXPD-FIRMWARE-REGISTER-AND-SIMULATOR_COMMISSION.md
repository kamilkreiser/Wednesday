# COMMISSION B2906 (Tuesday s512, Wed 2026-12-09, written at 15:09): OXPd firmware register rows + M577 6.40 support + simulator-lane feasibility. Read-only research; writes ONE folder.

WHY: Kam, live board 2026-12-09 15:01:12, verbatim: "please keep track of which firmware is required for compatibility as this will be necessary for the help files". Register: `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-12-09_oxpd-firmware-compatibility/FIRMWARE.md` (read whole first). Two rows are owed, and two questions block the Beta 11 device test.

SOURCES (all read-only; never write, rename or extract in place there; copy anything you must unpack into your scratchpad):
- `/Volumes/DEV-Working/Datasec/WIP/OXPd2-SDK-Beta-10-20260416/` (Beta 10 SDK)
- `/Volumes/DEV-Working/Datasec/WIP/OXPd2-SDK-Beta-11/` (Beta 11 SDK + `HPExtSim_6.40.0.1701_202611012146/` .ova + .sig)
- `/Volumes/DEV-Working/Datasec/WIP/OXpd1.9/` (OXPd 1.9 portal downloads)
- `/Volumes/DEV-Working/Datasec/WIP/Jedi_Simulator_SDK1/`, `Steves Readme Notes.docx` (may describe simulators/firmware)
- the OXPd_2 project records `'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/'` (CLARIFICATIONS.md:1110 has the M577 read: bundle 5.10.0.7, FutureSmart 5), read-only.

QUESTIONS (every answer: verbatim quote + file path + page/line, or 'NOT FOUND' with the search terms AND a positive-control term that did hit in the same file):
1. Beta 10 minimum firmware (release notes / README / docs in the Beta 10 folder).
2. OXPd 1.9 minimum firmware and the device families / FutureSmart versions it supports.
3. Can the HP LaserJet MFP M577 (a FutureSmart 4/5 'Jedi' device) run firmware 6.40.x at all, and does OXPd2 support FutureSmart 5 devices or only FutureSmart 6+ ones? Search the Beta 10/11 docs for supported device lists, 'FutureSmart', 'M577', 'Jedi', 'Workpath', '6.x', '5.x'. If the documents on disk do not decide it, say so plainly: it then becomes a question for HP that Kam sends (draft that one question in two sentences, no internal names).
4. Simulator lane feasibility: what the HPExtSim .ova needs (read any README beside it or inside the Beta 11 SDK docs; `tar -tvf` the .ova into a listing only, read its .ovf for CPU architecture, RAM, disk, network). This Mac is Apple Silicon (M5 Max) and has NO UTM, QEMU, VirtualBox or Parallels on PATH (`which` read by Tuesday before this commission). Is the image x86-64? Options: (a) an Azure VM in the granted OXPd resource group (nested virtualisation size), (b) a local hypervisor install (Kam's call: machine-local, possibly paid), (c) the Windows PC on the direct Ethernet. Give each option's needs and rough cost from a cited Azure pricing page if you look one up (else 'unpriced').
5. What the simulator would let us test before the device (which OXPd2 services it emulates, per its docs).

OUTPUT: `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-12-09_oxpd-firmware-compatibility/B2906/FINDINGS.md` with FOUND / TESTED (and NOT tested) / HOW; a section 'PROPOSED REGISTER ROWS' (table rows ready to paste, each with source); a section 'SIMULATOR LANE PROPOSAL' (BLUF, options, recommendation, what it needs from Kam if anything). LAST LINE exactly `B2906 DONE: <one-line verdict on Q3>`. No writes anywhere else (scratchpad allowed); no VM start, no install, no Azure action, no download, no message to anyone; no file under any 4_Credentials or 3_Access_Keys. Reply under 80 words.
Model: Opus (routing: research feeding a decision card).
