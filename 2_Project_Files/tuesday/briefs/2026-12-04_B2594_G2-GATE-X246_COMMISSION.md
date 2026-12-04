# COMMISSION B2594 (Tuesday s388, 2026-12-04, written after PR 171's checks read ALL GREEN, 8 of 8 gated rows, at 22:37:55): G2 gate of OXPd seat X246 (Universal Print library minors: owed 308, 161, and 310's onboarding line; kit B2592B), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`). Row G2 (`fleet/specs/model-routing.md:109`; the kit's own gate choice). The prior verdict form for OXPd lanes is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2585_verify/VERDICT.md`. Read its head and its last section for the form only.

**Limits.**
- Do not run az, mail, board, Jira or deploy. Do not write in any project.
- Never open anything under any `4_Credentials/` or `3_Access_Keys/`, nor `<project>/Source_Documents/`. Never delete.
- Take clocks from `date`.
- The Bash tool runs zsh: never `cd`; use absolute paths; write `${VAR}` before any `:`; use `/usr/bin/grep -i` with a positive control before stating any absence.
- Git read verbs only. GitHub GETs only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (repo `datasecau/OXPd_2`). Confirm that config dir exists by `ls` (never read its files).
- You may read files and run Python ONLY in a copy of your own under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s388/d2594/` (e.g. `gh api -X GET repos/datasecau/OXPd_2/tarball/9e2229980c04ea2378ac2959e8ba9d3c9a9feb63` unpacked there, and the BASE tarball `f5cb3f899304f749adeaa15e7904663bbd000013`). No dotnet. The seat's lane `<project>/.tools/b2592b-x246/` (clone, gate, logs, keep, keep-compile) is READ-ONLY to you.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2594_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2594-X246: <GO|GO WITH FINDINGS|NO GO>`. The pull request already exists (#171, opened by Tuesday s387); do NOT write a title or body file. Instead, if its title or body (GET `pulls/171`) states something the diff does not do, grade it as a finding.

## Kam's word that governs this lane (verbatim; live board 2026-12-04 14:35, as kam_rulings_today.sh printed it at 22:34:00)
"and just to be clear, by token management, I mean as little interference by us as possible. Ideally, we will not store or be able to intercept the tokens as this would be a security risk."
This lane touches `src/Datasec.Suite.UniversalPrint/Registration/CloudDeviceTokenHolder.cs` (the token holder's test seam). **Ask, as a property: does the diff add any new place where a token is stored, logged, copied into an exception or message, relayed, or made readable by code outside the holder?** Any such addition is at least a Major, whatever else the lane does.

## Read whole
- The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2592B_SEAT-X246_oxpd2-up-library-minors.md` (its Stamp holds Tuesday's answers; THE DECISIONS, THE NEW CELLS, THE MUTANTS, THE REQUIRED SECTION, OUTSIDE THE FRAME, FOR TUESDAY at about lines 177-179).
- STATUS: `<project>/1_Project_Definition/Briefs/2026-12-04_B2592B_X246_STATUS.md` (READY `9e2229980c04ea2378ac2959e8ba9d3c9a9feb63`).
- The diff `f5cb3f899304f749adeaa15e7904663bbd000013..9e2229980c04ea2378ac2959e8ba9d3c9a9feb63` (6 files, per `pulls/171/files`), each changed file read whole at head. Read origin main now and say whether it has moved off f5cb3f89.
- The lane's logs: RED FIRST, the compile pass, the 5 `MUTANT` lines with their `logs/mt-*.log`, the whole-solution runs, `logs/hosted*`.

## The ask (the kit's G2 brief, plus Tuesday's)
1. Does any accepted Print-URI document address still hold a character the filter should refuse (DEL and above: Unicode controls, Unicode spaces, direction marks, letters outside ASCII, and their percent-encoded forms)? Does any landed caller or fixture send one?
2. Does P4's catch change anything for a seam that does not throw, or for the real issuer (the seam is null outside the tests: show it at source)? Can the catch hide a fault that a cell relied on?
3. Is T17's call truly never-ending, and is its claim about the issuer's token true? Is the 10 s guard still the bound?
4. Is each summary line, and the onboarding line (owed 310's onboarding point), true at source?
5. **Are the mutants real?** Each MUTANT line must have a log whose run built and ran the test project with the mutant applied (a build line, the `[FAIL]` lines of the expected cell), and each was undone. Confirm from the logs' timestamps and build output that they ran, not only that the summary lines exist.
6. **Kam's token property above**, with every new line of the holder file and its tests read.
7. The hosted run (`logs/hosted*` and the check-runs of 9e222998 by GET: Tuesday read 8 gated rows success at 22:37:55: Analyze actions/csharp/python, CodeQL, linux, windows, rules, secret-scan), and the commit: on f5cb3f89, exactly the six paths, all `M` unless the kit says otherwise, the repo's configured identity, a message with no seat or brief number, person, card or ruling, ASCII only, no secret.

Grade findings Blocker / Major / Minor / Info, each with `path:line` and its evidence. End with FOUND / TESTED (and not tested) / HOW.

Return to Tuesday under 150 words: the verdict line, the count of findings by grade, and each Blocker or Major in one line.
