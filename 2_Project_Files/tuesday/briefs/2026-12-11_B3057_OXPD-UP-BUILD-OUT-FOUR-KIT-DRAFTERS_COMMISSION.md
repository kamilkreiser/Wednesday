# COMMISSION B3057 (Tuesday s553, Fri 2026-12-11): FOUR kit drafters for Universal Print build-out, Datasec / OXPd_2. Read only except your own output files.

You are ONE lane of four; your prompt names it: A, B, C or D. Draft only yours. Four drafters run at once; they share nothing but read-only sources.

## Why
Kam, live board 2026-12-11: 16:59:47 "how long will it take to build out universal print for all use cases?"; 17:01:10 "in parallel, while you size it up, please deploy all the agents you can to build it."; 17:01:41 "You keep holding back. ... Why so few agents during the build process?". Tuesday's reading (posted to him, his to correct): 'all use cases' brings release WITHOUT sign-in (Direct) forward from 'later' (C-282, C-342).
State: OXPd_2 main = `111a61569bf4e4625b97947ef26a22d304795754` (PR 306: UP tile and rail link ON). Re-read main's sha yourself first and name it.
The gap list you build from, READ WHOLE: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3055_probes/P2-UP-SETUP-GUIDE-VS-BUILT.md` (table, flags A-H, 12 ordered steps) and `.../P1-PULL-RELEASE-AT-SIGNIN.md`. Prior rulings to honour (read with `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh show <id>`, read verb only): `datasec-oxpd-universal-print-d4-1127` (= a: a SEPARATE test registration in datasec-rd), `datasec-oxpd-device-code-admin-registration-1203` (= a: device code for the one admin registration sign-in only), `datasec-oxpd-cancel-during-redeem-1210` (= a). Grep CLARIFICATIONS for each design point your lane decides; an unruled product behaviour is a QUESTION with a default in your report, never invented.

## Lane A (kit B3057A, seat X468): registration of the three printers + the admin sign-in
P2 steps 3-7: the admin device-code sign-in that yields the delegated admin token (find first whether kit `2026-12-03_B2531D_SEAT-X217_oxpd2-up-device-code.md` landed: `gh pr list --state merged --search "device code"`; build on what landed), host allowed-hosts settings, create registration -> submit -> bounded poll -> attach certificate, the issuer configuration, one registration per (printer, Secure/Pull/Direct) with the `_Secure/_Pull/_Direct` names. Everything against FAKES of the Microsoft service, behind configuration OFF by default; no real tenant call.

## Lane B (kit B3057B, seat X469): the real Microsoft held-jobs source
P2 step 9 (+6 if lane A does not own it: decide with the file census and say so): an `IPanelHeldJobs` over `CloudIppClient` + `IppRequestBuilder.GetJobs/FetchJob/FetchDocument`, the user match, the job map and sweep timer, selected by configuration (the lab source and the not-wired default stay; the new one is OFF by default). Fakes only. Name exactly how the host selects among the three sources and keep a cell proving the default is unchanged.

## Lane C (kit B3057C, seat X470): Pull release at sign-in
P2 step 10 and flag C: auto-release at sign-in honouring the per-user Auto Release setting, the countdown, Cancel/Remain, auto sign-out, as the guide describes; today's Ask dialog path. If the guide's behaviour (release ALL with no dialog) contradicts a recorded ruling, that is a QUESTION with a default. Read kit `2026-12-11_B3035A_SEAT-X455_*` (PH: phone sign-in Cancel + follow-ups, launching next on the heavy slot) and put every path it owns in your STOP list.

## Lane D (kit B3057D, seat X471): Direct release WITHOUT sign-in
P2 flag E / row 14: the guide's Direct mode as a first-class, setting-driven mode, OFF by default. A security surface: the kit's stamp asks of every new input 'who else can call this with a value they choose?'; name how a job is bound to a device and a user without a session, and what refuses. If the safe shape needs a product decision, QUESTION with a default.

## Partition (all lanes)
Measure your owned paths BY PROGRAM at main (census with a positive control). STOP list = the other three lanes' likely areas as you measure them + PH's kit paths. Shared files (ServerHost.cs, PanelRoutes.cs, UniversalPrintRoutes.cs, options classes): name every line you need there; Tuesday decides at the stamp which lane owns a shared file, and the others wait or split. Say HEAVY or LIGHT.

## Read whole
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md`; template kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3050A_SEAT-X466_oxpd-up-launcher-tile-on.md` (+ `.measured`); `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`. Source at main through `gh api -X GET` with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`, or a scratch clone in YOUR scratchpad.

## Output
Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3057<A|B|C|D>_SEAT-<X468|X469|X470|X471>_oxpd-up-<short-name>.md` + `.measured` (`python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, rc 0), a Stamp section with `- (S1) STAMP: ____` style slots (each slot line ENDS with ____), last line `READ-WHOLE-BY-TUESDAY: ____`. Kits short and standalone (6-10 KB where possible). Report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3057<A|B|C|D>_DRAFTER-REPORT.md`, last line `DRAFTER B3057<A|B|C|D>: DONE` or `... STOPPED <reason>`; questions each with a default.

## Holds
Read-only toward OXPd_2 (git read verbs only). No Azure, tenant, Graph, device, VM or board action. No HPSM-POC. No stamp, launch or message. Never `cd`; never type a clock (print `date`). A zero you report uses /usr/bin/grep -i with a positive control. Never delete: move to a `_quarantine` folder. Model Opus. Reply under 60 words: output paths and bytes, stamp_check rc, report's last line.
