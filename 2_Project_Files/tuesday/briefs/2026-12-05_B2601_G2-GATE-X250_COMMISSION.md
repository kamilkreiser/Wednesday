# COMMISSION B2601 (Tuesday s391, 2026-12-05, written after X250's READY `25b7a68a46b7b46029f408586fd3c113a1a32898` and PR 175's opening by s391): G2 gate of OXPd seat X250 (OXPd panel shell: owed 280's Script and R03 parts, owed 291's remainder; kit B2600B), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`; the precedent of gates B2595, B2598, B2599). Row G2 (`fleet/specs/model-routing.md:109`), the kit's Q-B5 as stamped. NOTE: this diff DOES change product code (`src/Datasec.Suite.Panel/PanelAssets.cs` +20 -17: the page script's construction; the kit claims its VALUE is unchanged) and one README. The verdict form is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2599_verify/VERDICT.md`. Read it for the form only.

**Limits.**
- Do not run az, mail, board, Jira or deploy. Do not write in any project.
- Never open anything under any `4_Credentials/` or `3_Access_Keys/`, nor `<project>/Source_Documents/`. Never delete.
- Take clocks from `date`.
- The Bash tool runs zsh: never `cd`; use absolute paths; write `${VAR}` before any `:`; use `/usr/bin/grep -i` with a positive control before stating any absence. A word starting with `=` must be quoted.
- Git read verbs only (`git -C ... --no-optional-locks`). GitHub GETs only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (repo `datasecau/OXPd_2`). Confirm that config dir exists by `ls` (never read its files).
- You may read files and run Python ONLY in a copy of your own under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s391/d2601/` (create it; tarballs of the head `25b7a68a46b7b46029f408586fd3c113a1a32898` and its parent main `eb63df22d95734980b6fedaf5774f190c98e54c2`, unpacked there). No dotnet. The seat's lane `<project>/.tools/b2600b-x250/` (clone, gate, logs, keep-compile, keep, redproof) is READ-ONLY to you.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2601_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2601-X250: <GO|GO WITH FINDINGS|NO GO>`. The pull request already exists (#175, opened by Tuesday s391). Do NOT write a title or body file. If its title or body (GET `pulls/175`) states something the diff does not do, grade it as a finding.

## Read whole
- The kit, stamped: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2600B_SEAT-X250_oxpd2-panel-shell-owed-280-291.md` (THE AUTHORITY; THE DECISIONS; THE EDITS; THE FILES; THE CELLS; THE MUTANTS; THE CONTROLS; OUTSIDE THE FRAME; FOR TUESDAY; the Stamp, its S4 above all).
- STATUS: `<project>/1_Project_Definition/Briefs/2026-12-05_B2600B_X250_STATUS.md` (READY `25b7a68a...`; HOSTED PASS; MUTANTS 6 of 6; RP-A, RP-W, RP-R, RP-K; DEVIATIONS; NOT RUN; FOR TUESDAY).
- The diff `eb63df22..25b7a68a` (5 files), each changed file read whole at head.
- The lane's logs under `<project>/.tools/b2600b-x250/logs/`: the `mt-<name>.log` and `mb-<name>.log` of each of the six mutants, COMPILE FIRST's logs, the red-proof logs (RP-A, RP-W, RP-R, RP-K), the `s5-*`, `s6-*` runs and the hosted record.

## The ask (the kit's G2 brief, plus Tuesday's)
1. **Is the page script's value unchanged?** Compute `PanelAssets.Script`'s value at BASE and at head yourself (by Python over the C# literals, from your tarballs) and compare byte for byte; then read RP-A and F09's pinned hash and say whether they agree with yours. A landed cell (`tests/Datasec.Suite.Server.Tests/PanelCellTests.cs:612`) compares it by equality: name what it would do if the value moved.
2. Does RP-W (a) show the raw literal took the CRLF (the reason for writing plain literals)? Is the new carriage-return refusal for the script AND the stylesheet real, and does it read the value the browser gets?
3. The colour test (R03): is the named-colour pass bounded to declaration values with comments taken out; can it fire on a landed value of an app page's own markup (it reads the stylesheet only)? Seat X250's own observation (STATUS FOR TUESDAY): no R03 input makes the comment removal decide a result, so a finder that skipped comment removal would also pass. Grade that gap (Minor or Info) and say whether one control row (e.g. `a{color:#0D293C /* navy */}` with Assert.Empty) is the right close. The seventh-hex-digit refusal: is it real at source and is the control the one the seat ran (RP-R: `a{color:#0D293C80}`)?
4. K03 (dialog footer): does its slice end at the footer's close plus the dialog's close (`MessageDialog.cs:42`) and not earlier; do the mutants show an extra, a missing and a doubled action each turn it red?
5. The README (`src/Datasec.Suite.Panel/README.md` :78-:80): every word of the old line kept, only rewrapped? Is any README sentence untrue of the code?
6. **Are the six mutants real?** Logs exist, were built and run with the mutant applied, clocks in order, each expected cell `[FAIL]`, each undo `equal True`. Any red beyond the expected cells?
7. The commit: on `eb63df22`, exactly the five paths, all `M`, the repo's configured identity, a message with no seat or brief number, person, card or ruling, ASCII only, no secret. Is any token read, stored, logged or relayed by any added line? (Kam's word of 2026-12-04 14:35 on token management, verbatim: "as little interference by us as possible. Ideally, we will not store or be able to intercept the tokens as this would be a security risk.")
8. Read PR 175's check-runs (GET `commits/25b7a68a.../check-runs` and the pull_request suites, CodeQL included). If still pending when you finish, write `CHECKS: pending at <date>`.

Grade findings Blocker / Major / Minor / Info, each with `path:line` and its evidence. End with FOUND / TESTED (and not tested) / HOW.

Return to Tuesday under 150 words: the verdict line, the count of findings by grade, each Blocker or Major in one line, and the PR 175 check state you read.
