# B3048 — DRAFTER COMMISSION: kit B3048A (seat X465) + step sheet for Kam's Sunday printer test (Datasec/OXPd)

Commissioned by Tuesday (s549), 2026-12-11. Model: Opus.

## Rulings this delivers (verify each yourself before quoting)
- Kam, live board 2026-12-11 10:08 view=tuesday, verbatim: "I am done testing for now and wont be able to test for 48 hours. Please do as much as you can. Please build universal print and everything else you can. as many agents as you can and I will test Sunday around midday".
- Kam, live board 2026-12-11 13:43:22: "Decision datasec-oxpd-sunday-test-time-1211: b — 1pm Sunday, path open 12.45pm to 3pm". Check `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/decision_queue.sh show datasec-oxpd-sunday-test-time-1211` for option b's detail and quote it.
- Read Kam's panel words today with `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/kam_rulings_today.sh` (10:07 "sign in worked. I cannot tap any of the apps. the tap is disabled." is the defect PR 303 / X459 addressed).
Sunday = 2026-12-13 (check with date -j). The 300 s printer timeout is a separate seat (kit B3047A, X464): reference it, do not duplicate it.

## Templates (read whole)
- `2_Project_Files/tuesday/briefs/2026-12-11_B3033A_SEAT-X454_oxpd-restyle-printer-test-window.md` (+ its .measured, drafter report, ANSWER-1) and `2026-12-11_B3033_STEP-SHEET.md`: this morning's window kit and Kam's step sheet.
- `2026-12-10_B2995A_SEAT-X440_oxpd-lab-to-main-3a52f970-restyle.md` (+ ANSWER-1/2, `2026-12-10_B3000_X440-STORE-RULE-RECUT.md`): the lab redeploy to a main sha.
- What happened this morning: `0_Brain/daily_tuesday/2026-12-11.md` (grep X454, 10:0, tap).

## The job
1. Kit `2_Project_Files/tuesday/briefs/2026-12-11_B3048A_SEAT-X465_oxpd-sunday-printer-test-window.md` (standalone, 8-14 KB): redeploy the lab to a main sha (a STAMP SLOT: Tuesday fills it at the stamp, Saturday or Sunday morning, after UP2 lands or not), open the path 12:45 to 15:00 Sun 13 Dec, run the window exactly as X454 did (Kam's step reports relayed by the seat, every word passed on), close the path at 15:00, HANDOVER/STATUS. Seat launch time and hard stop are stamp slots. Everything signature-class as X454 (no tenant change, no HP contact).
2. Step sheet `2026-12-11_B3048_STEP-SHEET.md` for Kam (his voice, numbered, one step per block, plain words, BLUF first; the X454 sheet is the form): sign in as before; then the app tap (the fix of PR 303: tap mark and 5-minute idle; the 20-30 s first app page wait timed, not fixed); then Universal Print and every other screen landed on main since main 3a52f970 that a person can see on the panel. Derive that list BY PROGRAM: `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config' gh api -X GET repos/datasecau/OXPd_2/compare/<X454's lab sha>...main` and the merged PR titles/bodies; every step names the PR it tests. Mark steps that depend on a sha later than today's main as "only if <PR> lands" so Tuesday drops them at the stamp.
3. Report `2026-12-11_B3048_DRAFTER-REPORT.md`, FOUND/TESTED/HOW, slots for Tuesday, questions with defaults; LAST line exactly `DRAFTER B3048A: DONE` or `DRAFTER B3048A: BLOCKED <why>`.

## Fences
Writes only those three files (plus a .measured sidecar if the template uses one). gh -X GET only. No printer, tenant, Azure, Graph, board, mail or Jira action. Never write under /Volumes/Datasec_DEV/!CODING/. No clock typed: times come from date or the source. No "Fable": Opus only.
