# COMMISSION B2588 (Tuesday s383, 2026-12-04, written after X243's READY at the watcher's FINAL 18:45:28 line): G2 gate of OXPd seat X243 (common pages follow-up: gate B2585's F1 and F2, with F5 and F6; kit B2586A), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`). Row G2 (follow-ups whose mechanism a prior gate already measured; `fleet/specs/model-routing.md:109`; the kit's Q-A6). The prior gate is B2585 of X241 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2585_verify/VERDICT.md`: read it whole; it is the form of a verdict for this lane and names F1 to F7).

**Limits.**
- Do not run az, mail, board, Jira or deploy. Do not write in any project.
- Never open anything under any `4_Credentials/` or `3_Access_Keys/`, nor `<project>/Source_Documents/`. Never delete.
- Take clocks from `date`.
- The Bash tool runs zsh: never `cd`; use absolute paths; write `${VAR}` before any `:`; use `/usr/bin/grep -i` with a positive control before stating any absence.
- Git read verbs only. GitHub GETs only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (repo `datasecau/OXPd_2`). Confirm that config dir exists by `ls` (never read its files).
- You may read files and run Python ONLY in a copy of your own under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s383/d2588/` (e.g. `gh api -X GET repos/datasecau/OXPd_2/tarball/5fd08c66d09f7201a22ab8d074ebb11b5c852ae7` unpacked there). No dotnet. The seat's lane `<project>/.tools/b2586a-x243/` (clone, gate, logs, keep, keep-compile) is READ-ONLY to you.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2588_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2588-X243: <GO|GO WITH FINDINGS|NO GO>`; and, on GO or GO WITH FINDINGS, `pr-title.txt` (one line, ASCII, starting `OXPd panel:`) and `pr-body.txt` (ASCII; what changed, the cells, mutants and the hosted result with their instruments; the limits named; any finding you grade named with its disposition; no seat, brief or B-number, person, card or ruling; ending with the line `Generated with [Claude Code](https://claude.com/claude-code)`).

## Read whole
- The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2586A_SEAT-X243_oxpd2-common-pages-followups.md` (Stamp S1 to S8 hold Tuesday's answers; THE DECISIONS, THE CENSUS, THE NEW CELLS, THE MUTANTS, THE REQUIRED SECTION, OUTSIDE THE FRAME, FOR TUESDAY).
- STATUS: `<project>/1_Project_Definition/Briefs/2026-12-04_B2586A_X243_STATUS.md` (READY `5fd08c66d09f7201a22ab8d074ebb11b5c852ae7`).
- The diff `2e0ddcb1a8efd1f08dc30cc43045848838fe1450..5fd08c66d09f7201a22ab8d074ebb11b5c852ae7` (7 files), each file whole at head, against `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s382/d2586A/seat-tools/x243_expected.diff`. Read origin main now and say whether it has moved off 2e0ddcb1 (lane B, X244, `build/` and one `ci.yml` line, may land first: path-disjoint).
- The lane's logs: the red-proof run, `logs/s4-compile-pass.txt` and the `mc-*.log` files, the 17 `MUTANT` lines with `logs/mt-*.log`, the whole-solution runs, `logs/hosted*`.

## The ask (the kit's G2 brief, plus two of Tuesday's)
1. Does every tip on Compact name only a control the person can see (read `PanelStyle.cs`'s Compact rules and each tipped control's class at head)?
2. Can any page claim that an unconfirmed item was saved, or that it was not, or tag it Error? Does a result with only known failures read exactly as landed?
3. Does the view refuse a total past `int.MaxValue` (and accept `int.MaxValue` with no failed item)?
4. Is the public surface unchanged?
5. **Are the mutants real?** Each MUTANT line must have a log whose run actually built and ran the test project with the mutant applied (a build line, the `[FAIL]` lines of the expected cells), and each was undone. The lane's 34 mutant jobs and its compile pass finished in a few minutes: confirm from the logs (timestamps, build output) that they ran, not that the summary lines exist.
6. **Tuesday's ask: the seat ran Steps 6 to 8 past its kit's context band** (the kit says start no new step at 70% and hand over at 75%; its pane read 70% at Step 5 and 80% at Step 8). Read Steps 6 to 8 and the Step 7 checks in STATUS against their logs with extra care: did each check run with its planted control firing, and is any step thinner than the kit asks?
7. Plus the hosted run (read its logs or `logs/hosted*` and the check-runs of 5fd08c66 by GET) and the commit (one commit on 2e0ddcb1; the seven paths only, all `M`; the repo's configured identity; a message with no seat or brief number, person, card or ruling; ASCII; no secret).

Grade findings Blocker / Major / Minor / Info, each with `path:line` and its evidence. End with FOUND / TESTED (and not tested) / HOW.

Return to Tuesday under 150 words: the verdict line, the count of findings by grade, and each Blocker or Major in one line.
