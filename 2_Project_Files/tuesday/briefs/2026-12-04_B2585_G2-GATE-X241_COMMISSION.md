# COMMISSION B2585 (Tuesday s382, 2026-12-04, written after X241's READY at the 17:42:35 watcher line): G2 gate of OXPd seat X241 (common pages C4 upload result, C5 information, C6 app guide; rendering only; kit B2581B), round 1 of 2

**Read-only reviewer** on Opus 5.5. Row G2 (`fleet/specs/model-routing.md:109`; kit Q-B7): rendering only, no form, no input, no secret, no sign-in surface.

**Limits.**
- Do not run az, mail, board, Jira or deploy. Do not write in any project.
- Never open anything under any `4_Credentials/` or `3_Access_Keys/`, nor `<project>/Source_Documents/`. Never delete.
- Take clocks from `date`.
- The Bash tool runs zsh: never `cd`; use absolute paths; use `/usr/bin/grep -i` with a positive control before stating any absence.
- Git read verbs only. GitHub GETs only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (repo `datasecau/OXPd_2`). Confirm that config dir exists by `ls` (never read its files).
- No dotnet build or test of your own unless a finding cannot be settled by reading; if so, only in a copy under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s382/d2585/`, honouring the kit's HEAVY section. The seat's lane `<project>/.tools/b2581b-x241/` (its clone included) is READ-ONLY to you; git read verbs in its clone are fine.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2585_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2585-X241: <GO|GO WITH FINDINGS|NO GO>`; and, on GO or GO WITH FINDINGS, `pr-title.txt` (one line, ASCII; the commit subject is a good base) and `pr-body.txt` (ASCII; what changed, the cells, mutants and hosted result with their instruments, the limits and what is outside the frame, any graded finding with its disposition; no seat, brief or B-number, person, card or ruling; ending with the line `Generated with [Claude Code](https://claude.com/claude-code)`).

## Read whole
- The kit (stamped): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2581B_SEAT-X241_oxpd2-common-pages.md` (THE DECISIONS D1..D8, THE REQUIRED SECTION B1..B6, THE NEW CELLS, THE MUTANTS, OUTSIDE THE FRAME, FOR TUESDAY, and Stamp S2: BASE re-pinned to main d9d44cbd82e9e90a4159ec81bd48530f43c6f8a3, which superseded the kit's 149/1099/4786 literals).
- STATUS: `<project>/1_Project_Definition/Briefs/2026-12-04_B2581B_X241_STATUS.md` (READY `98e0b42ec1d583b250fbb2f0a8c021e0f0c17f79`; DEVIATIONS; hosted run 47282268161 PASS) and Tuesday's `<project>/1_Project_Definition/Briefs/2026-12-04_B2581B_X241_ANSWER-1.md` (two `"""` lines kept byte for byte: confirm each is a verbatim-string close, not a raw literal).
- The diff `d9d44cbd82e9e90a4159ec81bd48530f43c6f8a3..98e0b42ec1d583b250fbb2f0a8c021e0f0c17f79` (9 added files expected), each file whole at head. Read origin main now and say whether it has moved off d9d44cbd.
- The lane's logs: the 12 `MUTANT` lines and `<lane>/logs/mt-<name>.log`, COMPILE FIRST and RED PROOFS.

## The ask (the kit's own G2 brief, plus three)
1. Is each page the landed shell's frame with the landed header (Apps, app name, Sign out), with no form, input or button element?
2. Does C4 tell done, partly done and failed apart by the landed tags, and never claim more than the host's outcome (above all: does the NotConfirmed text avoid saying nothing was saved, and does any text imply a Retry exists)?
3. Can a failed item's name reach the page unencoded or unshortened on any path?
4. Are C5's statuses only the host's values or Not checked, with no example mark, and is the version rule as D1 states it?
5. Does each guide tip name a control a landed page draws, by the label that page writes (check each against the landed strings and the page that draws it at d9d44cbd), with no gesture?
6. Does any new public property trip the module's secrets census? Is `T/PageScan.cs` byte-equal to `tests/Datasec.Suite.Panel.Tests/PageScan.cs` at d9d44cbd?
7. Are the 12 mutants real (each changes product behaviour, red set as tabled, undone)? Are the new cells red-first (RED PROOFS)?
8. The commit: one commit on d9d44cbd; the 9 paths only, all added; identity the repo's configured one; subject/body carry no seat or brief number, person, card or ruling; ASCII; no secret.
9. DEVIATIONS: the seat ran one `cd` inside a subshell at Step 0 (the kit forbids typing `cd`). Say whether it could have changed anything recorded, and grade it.

Grade findings Blocker / Major / Minor / Info, each with `path:line` and its evidence. End with FOUND / TESTED (and not tested) / HOW.

Return to Tuesday under 150 words: the verdict line, the count of findings by grade, and each Blocker or Major in one line.
