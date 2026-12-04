# COMMISSION B2595 (Tuesday s388, 2026-12-04, written after X245's READY at the watcher's FINAL 22:41:34 line and PR 172's opening): G2 gate of OXPd seat X245 (the Lab: owed 153, 155 lab half, 156, 157, 294, 298 and the guard half of 292; Lab cell guard 30 s -> 120 s; kit B2592A), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`). Row G2 (`fleet/specs/model-routing.md:109`). The verdict form is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2594_verify/VERDICT.md`, the gate of the sister lane X246. Read it for the form only.

**Limits.**
- Do not run az, mail, board, Jira or deploy. Do not write in any project.
- Never open anything under any `4_Credentials/` or `3_Access_Keys/`, nor `<project>/Source_Documents/`. Never delete.
- Take clocks from `date`.
- The Bash tool runs zsh: never `cd`; use absolute paths; write `${VAR}` before any `:`; use `/usr/bin/grep -i` with a positive control before stating any absence.
- Git read verbs only. GitHub GETs only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (repo `datasecau/OXPd_2`). Confirm that config dir exists by `ls` (never read its files).
- You may read files and run Python ONLY in a copy of your own under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s388/d2595/` (tarballs of `f097886eb1f2e506980b60605e01d279e74aaaed`, BASE `f5cb3f899304f749adeaa15e7904663bbd000013` and the new main `c69b8f110e9553fba45bd7fc2bed85f4206295e5` unpacked there). No dotnet. The seat's lane `<project>/.tools/b2592a-x245/` (clone, gate, logs, keep, keep-compile, redproof) is READ-ONLY to you.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2595_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2595-X245: <GO|GO WITH FINDINGS|NO GO>`. The pull request already exists (#172, opened by Tuesday s388). Do NOT write a title or body file. If its title or body (GET `pulls/172`) states something the diff does not do, grade it as a finding.

## Main moved under this lane
After the seat pushed, PR 171 landed: main is now `c69b8f11` (squash of X246, six paths under Universal Print, Onboarding and their tests). The kit says the Lab compiles the Universal Print library, so whichever lane lands second re-runs on the new main. **Tuesday's decision as coordinator:** PR 172's pull_request checks build and test the merge of `f097886e` with `c69b8f11`, and those checks are that re-run. **Ask:** (a) Is any path in common between `f5cb3f89..c69b8f11` and `f5cb3f89..f097886e`? (b) Does any Lab file this lane changes call an API that PR 171 changed (`IppRequestBuilder`, `CloudDeviceTokenHolder`, `Oxpd1CredentialedOnboarding`)? (c) Is anything on the kit's SHARED FILES AND MAIN STOP list touched by `c69b8f11`? Read the check-runs of PR 172 (GET `commits/f097886e.../check-runs` and the pull_request suites). If they are still pending when you finish, write `CHECKS: pending at <date>`; Tuesday reads the final table before any merge.

## Read whole
- The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2592A_SEAT-X245_oxpd2-lab-owed-and-guard.md` (Stamp; THE DECISIONS; THE NEW CELLS; THE MUTANTS; THE REQUIRED SECTION; OUTSIDE THE FRAME; SHARED FILES AND MAIN; FOR TUESDAY at about line 186).
- STATUS: `<project>/1_Project_Definition/Briefs/2026-12-04_B2592A_X245_STATUS.md` (READY `f097886eb1f2e506980b60605e01d279e74aaaed`; HOSTED PASS at 22:40:42; MUTANTS 9 of 9; CHECKS 10 of 10; its note 5 on the `words.py` scope).
- The diff `f5cb3f89..f097886e` (11 files), each changed file read whole at head.
- The lane's logs: COMPILE FIRST, RP-A, RP-G, the 9 `MUTANT` lines with their `logs/mt-*.log`, the whole-solution runs, `logs/hosted*`.

## The ask (the kit's G2 brief, plus Tuesday's)
1. Does any host of `read`, `write` or `echo` reach `Uri.CheckHostName` or `UriBuilder` without the ASCII test? Can the echo parser still throw on a host?
2. Does S17 pin the 40-link bound on macOS and Linux both (the temp folder's own links)?
3. Do V17's new rows change what its landed rows assert?
4. Does the 120 s guard hide a hang that the 30 s guard caught? None of the cells waits on the guard by design (V04's stub holds 25 s): show it at source.
5. **Are the mutants real?** Each MUTANT line has a log whose run built and ran the test project with the mutant applied, with the expected `[FAIL]` lines and timestamps in order, and each was undone.
6. **The seat's note 5 (words.py scope):** is reading "over the eleven files" as their added lines the right reading of the kit, and is the one whole-file hit landed text this lane did not change?
7. The commit: on f5cb3f89, exactly the eleven paths, all `M`, the repo's configured identity, a message with no seat or brief number, person, card or ruling, ASCII only, no secret. Is any token read, stored, logged or relayed by any added line? (Kam's word of 14:35 on token management: "as little interference by us as possible. Ideally, we will not store or be able to intercept the tokens".)

Grade findings Blocker / Major / Minor / Info, each with `path:line` and its evidence. End with FOUND / TESTED (and not tested) / HOW.

Return to Tuesday under 150 words: the verdict line, the count of findings by grade, each Blocker or Major in one line, and the PR 172 check state you read.
