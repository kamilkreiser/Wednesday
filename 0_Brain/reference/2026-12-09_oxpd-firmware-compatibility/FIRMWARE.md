---
date: 2026-12-09
type: reference
source: Kam live board 2026-12-09 15:01:12 view=tuesday; HP Beta 11 release note (Kam's post 07:25); OXPd_2 CLARIFICATIONS.md:1110
status: live
---

# OXPd firmware compatibility register (for the help files)

**Kam, live board 2026-12-09 15:01:12, verbatim:** "please keep track of which firmware is required for compatibility as this will be necessary for the help files"

| What | Firmware | Source |
|---|---|---|
| OXPd2 SDK Beta 11 (build 20261711.1, released 2026-12-08), minimum required | 6.40.0.1701-202611012146 | HP's release note as Kam posted it on the live board 2026-12-09 07:25 (RELAYED); the SDK folder ships `HPExtSim_6.40.0.1701_202611012146` (ls by Tuesday s511) |
| OXPd2 SDK Beta 10 (build 20260416.1, released 2026-06-01), minimum required | 6.38.0.793-202605190445 | OXPd_2 library `OXPd2/SDK/README_Beta_10.txt:5-7` (B2906; re-read by Tuesday s512). Known issue :56: a Beta 9 bundle on Beta 10 firmware hangs the device |
| OXPd 1.9 (the M577 path today), minimum for the full feature set | FutureSmart 4.7 | `/Volumes/DEV-Working/Datasec/WIP/OXpd1.9/1.9.0 Release Notes.txt:27-28` (B2906; re-read by Tuesday s512) |
| OXPd 1.x, upper bound | up to and including FutureSmart 5 | OXPd_2 library `OXPd2/Docs/how-it-works.md:36` |
| OXPd2, every version | FutureSmart 6 and later only; those devices do not run OXPd1 | `how-it-works.md:28`; supported models 'defined prior to production release' (`compatible-devices.md:9`) |
| OXPd2 Beta 11 simulator | HPExtSim 6.40.0.1701 (x86-64 VMware image; nested VT-x; not inside Hyper-V) | the SDK folder and its .ovf; HP forum thread in the library (B2906 FINDINGS) |
| Lab printer HP MFP M577, as read 2026-11-24 | Bundle 5.10.0.7, Revision 2510156_069175, Datecode 20260828, HP FutureSmart 5 | OXPd_2 `1_Project_Definition/CLARIFICATIONS.md:1110` (configuration page + the device's OXPd 1.x answer) |

**M577 and OXPd2 (B2906, 2026-12-09):** OXPd2 needs FutureSmart 6+; the M577 is FS5 and the project already uses it for the older-generation (OXPd 1.x) tests (OXPd_2 CLARIFICATIONS.md:1064). Whether HP offers FS6 for the M577 is not on disk (relayed: HP's M577 readme had 0 'Version 6' lines, B1968). Detail: `B2906/FINDINGS.md`.

**Gap (DERIVED by version number, UNMEASURED on the device):** the M577's 5.10.0.7 is below Beta 11's 6.40.0.1701 minimum. Whether the M577 model can run a 6.40 firmware at all is unmeasured. Firmware changes are Kam's (C-72: agents make no firmware change, no wipe, no reset; his P2 answer: the printer will be wiped for developer mode).

**Owed:** the next OXPd records seat copies this register into the project's own records (a Firmware compatibility section the help files will draw from), with Beta 10 and OXPd 1.9 rows filled from source; every new SDK drop adds its row.
