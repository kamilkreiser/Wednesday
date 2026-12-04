# COMMISSION B2581 (Tuesday s378, 2026-12-04, written after the 15:36 note line): seven kits from sweep B2580's first wave, one per lane. SEVEN DRAFTERS share this file, and each writes ONLY its own lane.

**You are a read-only drafter** (Opus). Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` whole first; it binds you. Your launch message names YOUR lane letter. Write ONLY:
- your lane's kit, `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2581<letter>_SEAT-<seat>_<slug>.md`;
- its REQUIRED `.measured` sidecar (`python3 -I -B /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, then filled, exit 0);
- your report, `..._B2581<letter>_DRAFTER-REPORT.md`, whose first line is `STARTABLE: ...`;
- scratch files under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2581<letter>/`.

**The form for every lane:** the morning commission `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2561_WAVE-FROM-SWEEP-B2560_COMMISSION.md`. Read it WHOLE. Its `## Lane rules` and `## Binding lines` apply to you word for word, with the seat names and dates read as this file's.

**The source for every lane:** sweep `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2580_SWEEP.md`. Read it WHOLE: your lane's rows, sections 6 to 8, and the census lines. RE-MEASURE every item of your lane at source on today's main. An item already fixed on main is DROPPED, with the line that proves it.

| lane | letter | seat (assigned; do not pick another) | sweep lane | project | owns |
|---|---|---|---|---|---|
| UP pages | A | X240 | OX1 | OXPd_2 | `Panel/Apps/UniversalPrint/**` and its own test project. Panel root files are READ-ONLY. One heavy slot. |
| Common pages | B | X241 | OX2 | OXPd_2 | the new `Panel/Apps/Common/**` and `Panel.Common.Tests/**`. Panel root files are READ-ONLY. One heavy slot. Disjoint from A in both directions. |
| Release/CI | C | X242 | OX9 | OXPd_2 | `build/**` and `.github/**` only. No heavy slot (python only). Not `Server/README.md` (X239 owns it). |
| OXPd records | D | R398 | OX12 | OXPd_2 | JIRA WRITE and the project's records files, as the sweep names them (R396 v3.3 plus the PRs 159-165 addendum). Also fold in the gate findings B2576 F1 and F2 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2576_verify/VERDICT.md`). NO code. |
| NexusAI records | E | R399 | NR1 | NexusAI (`datasecau/Reporting_Dashboard_Au`) | JIRA WRITE records only, as the sweep lists them. NOT RD-1064 (PR 295 and kit N219 own it). NOT RD-1062 or RD-1069 (they wait on Kam). |
| MPS 121 | F | M189 | MB1 | MPS (`datasecau/MPS-Commercial-Calculator`) | MPSCALC-121 in `web/src/feedback/**` and its tests. MPS's own build lock. Disjoint from PR 240's three files. |
| MPS + Composer records | G | R400 | MR2 + CR2 | MPS and Composer | JIRA WRITE records only. MPS: the sweep's MR2 items, plus gate B2579 F-1 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2579_verify/VERDICT.md`) as a follow-up row. Records that need PR 240 landed carry a slot for its merge sha; the seat STOPS if it has not landed. Composer: the sweep's CR2. NOT MPSCALC-439 (it waits on Kam). |

## Lines added to the morning form
- **Partition.** Seats share one inbox and one process table, and each works in its own clone. A STATUS or brief naming another seat is not yours. A and B are the two OXPd heavy slots and run beside each other; C and D need no slot. No lane starts azbridge, touches the M577 or `192.168.8.157`, runs `az`, or touches anything the token-custody card holds (X238, X239, the Microsoft sign-in going live).
- **HPSM.** No HPSM or HPSM-POC item (held to 2026-12-10).
- **Composer.** No deploy of a changed content release (Kam's card `composer-pr85-land-held-deploys-1120`).
- **Model and launch.** Every kit's model line is `opus` (Tuesday's routing). The launch line goes through `launch_when_cool.sh` + `brief_seat.sh`. Target READY = Step 0 + 120 minutes.
- **Records lanes.** Every frozen sentence a records lane posts to a client board has its source printed in your report.

Return under 150 words: the kit path, the STARTABLE line, stamp_check's result, the owned paths as written, and any NEEDS KAM item.
