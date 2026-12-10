# COMMISSION B3036 (Tuesday s544, Fri 2026-12-11): DIAGNOSE why the restyled app cards cannot be tapped on the M577 (Datasec / OXPd_2). Read only except the output file. URGENT: the product owner is at the printer now.

## The defect (his words, live board 10:07:24, verbatim)
"sign in worked.  I cannot tap any of the apps.  the tap is disabled."
On 12-10 at 15:30 (seat X427, lab image datasec-suite-server:46522dcb2802, the OLD look) he signed in and the printer showed the Apps page, and the old page worked. Since 12-10 21:37 the lab runs datasec-suite-server:3a52f970d0bb (X440), built from main 3a52f970 = PR 289, the panel restyle (app picker as icon cards, left icon rail, sign-out pages; HP Forma NOT switched on). PRs landed since (in main bb19c12c but NOT on the lab): 290-298, among them 298 (rail marks switched-off apps) and the panel follow-up fixes.

## Find
1. The Apps page markup and CSS BEFORE (46522dcb2802's commit; find it from PR 288/289 history) and AFTER (3a52f970) for the app cards: element type (a / button / div with onclick / form), href or action, any `disabled`, `aria-disabled`, `pointer-events`, overlay elements (a pseudo-element or absolutely positioned layer over the cards), `tabindex`, JavaScript click handlers, CSS that an old embedded WebKit may not support (grid, flex gap, `inset`, `:has`, custom properties) in a way that breaks hit-testing.
2. What the M577's panel browser is (OXPd 1.x embedded browser; find what the project's docs and CLARIFICATIONS say about its engine and limits; HP docs in the project library if present) and which AFTER construct it most likely cannot handle.
3. Whether a switched-off-app mark (the `rl-x` class or similar non-link mark) is applied to every card on the Apps page by a condition that is true for his session (for example every app treated as switched off).
4. Whether the panel test cells could have caught it, and why they did not.
Rank causes by evidence; for the top one give the exact file:line at 3a52f970 and at bb19c12c (is it still present on main?), and the smallest fix shape. Do not write code.

## Sources
`gh api -X GET` against datasecau/OXPd_2 with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (the local clone in 2_Project_Files is STALE: never read code from it). Project docs under `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/` (CLARIFICATIONS.md is about 915 KB: grep it, do not read it whole). Restyle kits in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2979A_*`, `_B2982A_*`, `_B2984A_*`.

## Output
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3036_APP-CARDS-DIAGNOSIS.md`: BLUF (top cause, confidence, still on main yes/no, fix shape); ranked causes with FOUND / TESTED / HOW and file:line; what was NOT checked. Last line `DIAGNOSIS B3036: DONE` or `DIAGNOSIS B3036: STOPPED <reason>`. Aim for 15 minutes; write the BLUF first and refine.

## Holds
Read only: no az, no printer, no lab server, no write under `!CODING`, no message. Never `cd`; never type a clock (print `date`). A zero you report uses /usr/bin/grep -i with a positive control.
