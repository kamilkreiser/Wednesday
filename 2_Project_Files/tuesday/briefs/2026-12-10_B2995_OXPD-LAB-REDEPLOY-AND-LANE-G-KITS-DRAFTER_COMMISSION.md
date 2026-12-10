# COMMISSION B2995 (Tuesday s534, Thu 2026-12-10): drafter for two OXPd kits, X440 (lab test server to main 3a52f970 for tomorrow's printer test of the restyle) and X439 (Lane G, docs and registers). Read only except the output files.

Why: Kam ruled card `datasec-oxpd-restyle-test-when-1210` = a ("PDF tonight, printer test tomorrow morning", board 18:28); approved the screen designs at 20:16:41 ("Please go ahead with the build"); and in the Tuesday terminal just after the 20:28 note line: "keep going with the OXPd build as many agents as possible.  as much work in parrallel as its safe and logical". The restyle landed as PR 289: OXPd main `3a52f970d0bbe6315aac50847598fd912cd51de0` (one parent 748838db; GitHub GET read by Tuesday). Lane G is Tuesday's choice from sweep B2988.

You draft kits; you do not run, stamp or launch them; you write nothing in any project folder and make no Azure call that writes. Outputs in `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`:
- `2026-12-10_B2995A_SEAT-X440_oxpd-lab-to-main-3a52f970-restyle.md` + `.measured` (if the work needs TWO seats, an image build then a redeploy, draft two kits `B2995A` X440 build and `B2995C` X441 redeploy, and say so)
- `2026-12-10_B2995B_SEAT-X439_oxpd-lane-g-docs-registers.md` + `.measured`
- report `2026-12-10_B2995_DRAFTER-REPORT.md`, last line `DRAFTER B2995: DONE` or `DRAFTER B2995: STOPPED <reason>`.
Each kit 6 to 10 KB, standalone, Stamp section with `____` slots in the template's labelled shape, last line `READ-WHOLE-BY-TUESDAY: ____`; sidecar by `python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, rc 0. If a kit file already exists, STOP and write only the report.

## Read first (whole)
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md`.
- Lab templates: `<T>/2026-12-10_B2974A_SEAT-X426_oxpd1-lab-redeploy-4652.md` (+ `.measured`), `<T>/2026-12-10_B2975_X426-STAMP-PREP.md`, X426's STATUS and the image-build seat it relied on (X420, kit and STATUS under `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/`, confirm by ls). Find X426's outcome (its STATUS last line) and what has been deployed since (grep `datasec-suite-server:[0-9a-f]{12}` over today's Briefs files).
- Docs template: `<T>/2026-12-10_B2987A_SEAT-R450_oxpd-records-x431-x432-restyle.md` (a text-only seat's shape) and the sweep `<T>/2026-12-10_B2988_OXPD-LANE-SWEEP.md` lane G (items 385,459,476,374,67; classes are from titles only: read each item's full text in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md`).

## Lab kit(s): what must hold
- GRANT: re-measure the EXPIRING-GRANTS rows X426 cites (R16, R25 by opening words) and their scope; Step 4 onward only if they still hold at launch.
- **SPEND: X426's kit recorded the environment at about A$116.35 of A$120.** Measure the current figure read-only (the way X426 or X420 did; name the instrument). If the build plus redeploy would pass the figure Kam set, or the figure cannot be read, the kit STOPS before any write and the report says so first line: that is a card for Kam, not a seat decision.
- Settings and store kept, previous image kept, no printer call, 443 never opened (X426's holds). The printer test itself is Kam's, tomorrow morning; the kit ends at a READY that names the deployed tag and the page reads it made.
- PRIOR-WORK: say whether main 3a52f970 changes any build input, boot script, setting read or host file versus what is deployed now (compare GET), as X426 did.

## Lane G kit, seat X439
Dirs (confirm): `1_Project_Definition/{Design,Registers}`, READMEs outside any live seat's owned list. Text only, no slot. Drop any item needing a Kam ruling or a code change. It must not touch CLARIFICATIONS.md or BACKLOG.md (R451 owns them) nor `02_architecture`/`03_plan` text unless an item is exactly that, in which case DROP it to the report for Tuesday.

## Partition (state in every kit; a foreseeable breach = STOP)
Beside: X436 (`src/Datasec.Suite.Adapters.Oxpd1.Agents/{Action,Security}` + one test file), X437 (Lane B: `src/Datasec.Suite.Server/Oxpd1/{PanelPhoneSignIn,AgentHandlers,PhoneLink}.cs` and Server.Tests PanelPhone*, Oxpd1/*), X438 (Lane H: `src/Datasec.Suite.{Mailflow,SharePoint,Teams,OneDrive,UniversalPrint,Identity.Entra}` and tests), X435 (build python, `ci.yml`, root README), R451 (CLARIFICATIONS, BACKLOG). The lab seat writes no repository file. A heavy build uses heavy.py.

## Rules
Model: Opus. Never open `4_Credentials/` or `3_Access_Keys/` files; never `cd`; never type a clock (print `date`); read-only git verbs and read-only Azure/GitHub GETs only. Each kit's read list at most 60 KB by `wc -c`, printed in the report. Questions for Tuesday in the report with defaults. Reply under 60 words.
