# COMMISSION B2603 (Tuesday s391, 2026-12-05, written after X249's READY `300b13c0e39e7b15f826c0750cf01d79721dbb6d` and PR 177's opening by s391): G2 gate of OXPd seat X249 (OXPd Server tests: owed 262; kit B2600A), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`; the precedent of gates B2595, B2598, B2599). Row G2 (`fleet/specs/model-routing.md:109`), the kit's Q-A5 as stamped: ONE added test file, no product code. The cells sit on the device admin-credential path and assert what is logged, so the token question is asked. The verdict form is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2599_verify/VERDICT.md`. Read it for the form only.

**Limits.**
- Do not run az, mail, board, Jira or deploy. Do not write in any project.
- Never open anything under any `4_Credentials/` or `3_Access_Keys/`, nor `<project>/Source_Documents/`. Never delete.
- Take clocks from `date`.
- The Bash tool runs zsh: never `cd`; use absolute paths; write `${VAR}` before any `:`; use `/usr/bin/grep -i` with a positive control before stating any absence. A word starting with `=` must be quoted.
- Git read verbs only (`git -C ... --no-optional-locks`). GitHub GETs only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (repo `datasecau/OXPd_2`). Confirm that config dir exists by `ls` (never read its files).
- You may read files and run Python ONLY in a copy of your own under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s391/d2603/` (create it; tarballs of the head `300b13c0e39e7b15f826c0750cf01d79721dbb6d` and its parent main `565ed30c2addf774499c5acefe192d0208d9beea`, unpacked there). No dotnet. The seat's lane `<project>/.tools/b2600a-x249/` (clone, gate, logs, keep-compile, keep) is READ-ONLY to you.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2603_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2603-X249: <GO|GO WITH FINDINGS|NO GO>`. The pull request already exists (#177, opened by Tuesday s391). Do NOT write a title or body file. If its title or body (GET `pulls/177`) states something the diff does not do, grade it as a finding.

## Read whole
- The kit, stamped: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2600A_SEAT-X249_oxpd2-server-scan-start-answered-device.md` (THE AUTHORITY; THE DECISIONS D1-D4; THE FILES; THE CELLS; THE MUTANTS; THE REQUIRED SECTION; OUTSIDE THE FRAME; THE CONTROLS; FOR TUESDAY; the Stamp, S1's added outside-the-frame items (vii)-(ix) and S4).
- STATUS: `<project>/1_Project_Definition/Briefs/2026-12-05_B2600A_X249_STATUS.md` (READY `300b13c0...`; HOSTED PASS; MUTANTS 4 of 4; DEVIATIONS; NOT RUN; FOR TUESDAY). The seat rebased onto main `565ed30c` (PRs 175 and 176 landed under it): confirm the one added file's bytes equal the kit's frozen sha256 `1795bc4aa8f35fdbf2abbe30e13ef43ddd120d27b7e25e0d8060079e8ec1ad5c`.
- The diff `565ed30c..300b13c0` (1 file, 372 lines), read whole.
- The lane's logs under `<project>/.tools/b2600a-x249/logs/`: each mutant's `mt-`/`mb-` logs, COMPILE FIRST, the `s5-*`, `s6-*` runs and the hosted record.

## The ask (the kit's G2 brief, plus Tuesday's)
1. Does each cell assert what its summary says (N26 every call answered; N27 six rows, a fault or malformed answer at each of three calls, the chain stops; N28 an 18-character UI context id, so `StartScanJob` throws inside the starter's catch)? Check against `src/Datasec.Suite.Server/Panel/Oxpd1PanelScanStarter.cs` at head.
2. **Does `ScanStartDevice` keep any value it should not (D4)?** It may keep only the operation, the user name, the two option values, and yes/no answers. Do the cells' no-value-logged asserts read a capture that would actually hold such a line (which categories and level; is the `Assert.NotEmpty` control real)? Report what the seat wrote for the stamp's outside-the-frame items (vii)-(ix).
3. Is each mutant's red the cell it names, with no red outside the expected set? Are the logs real (built and run with the mutant applied, clocks in order, each undo `equal True`)? The seat ran fast: do the logs' timings account for it?
4. Does any line of the file claim a printer answers so (FACT 7: none may)?
5. The commit: on `565ed30c`, exactly one `A` path, the repo's configured identity, a message with no seat or brief number, person, card or ruling, ASCII only, no secret. Is any token or password read, stored, logged or relayed by any added line? (Kam's word of 2026-12-04 14:35 on token management, verbatim: "as little interference by us as possible. Ideally, we will not store or be able to intercept the tokens as this would be a security risk.")
6. Read PR 177's check-runs (GET `commits/300b13c0.../check-runs` and the pull_request suites, CodeQL included). If still pending when you finish, write `CHECKS: pending at <date>`.

Grade findings Blocker / Major / Minor / Info, each with `path:line` and its evidence. End with FOUND / TESTED (and not tested) / HOW.

Return to Tuesday under 150 words: the verdict line, the count of findings by grade, each Blocker or Major in one line, and the PR 177 check state you read.
