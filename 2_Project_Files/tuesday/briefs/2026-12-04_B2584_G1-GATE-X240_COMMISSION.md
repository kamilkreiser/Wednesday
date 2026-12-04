# COMMISSION B2584 (Tuesday s381, 2026-12-04, written after X240's READY at the 16:46:58 watcher line): G1 gate of OXPd seat X240 (Universal Print settings + registration-required pages, kit B2581A), round 1 of 2

**Read-only reviewer** on Opus 5.5. Row G1 (`fleet/specs/model-routing.md:108`): U3 changes whether a person's held jobs print without asking and is bound by the administrator's policy (kit Q-A7).

**Limits.**
- Do not run az, mail, board, Jira or deploy. Do not write in any project.
- Never open anything under any `4_Credentials/` or `3_Access_Keys/`, nor `<project>/Source_Documents/`. Never delete.
- Take clocks from `date`.
- The Bash tool runs zsh: never `cd`; use absolute paths; use `/usr/bin/grep -i` with a positive control before stating any absence.
- Git read verbs only. GitHub GETs only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (repo `datasecau/OXPd_2`). Confirm that config dir exists by `ls` (never read its files).
- No dotnet build or test of your own unless a finding cannot be settled by reading; if so, only in a copy under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s381/d2584/`, honouring the kit's HEAVY section and the project's `.heavy-lock-*` slots. The seat's lane `<project>/.tools/b2581a-x240/` is READ-ONLY to you.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2584_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2584-X240: <GO|GO WITH FINDINGS|NO GO>`; and, on GO or GO WITH FINDINGS, `pr-title.txt` (one line, ASCII; the commit subject is a good base) and `pr-body.txt` (ASCII; what changed, the cells, mutants and hosted result with their instruments, the limits and what is outside the frame, any graded finding with its disposition; no seat, brief or B-number, person, card or ruling; ending with the line `Generated with [Claude Code](https://claude.com/claude-code)`).

## Read whole
- The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2581A_SEAT-X240_oxpd2-up-settings-and-registration-pages.md` (D1..D9, B1.., THE NEW CELLS, THE MUTANTS, OUTSIDE THE FRAME, FOR TUESDAY).
- STATUS: `<project>/1_Project_Definition/Briefs/2026-12-04_B2581A_X240_STATUS.md` (READY `0eefce7007699cf6af7b2698437e00d3ae70dfd1`; DEVIATIONS; hosted run 47275304856 PASS) and Tuesday's `<project>/1_Project_Definition/Briefs/2026-12-04_B2581A_X240_ANSWER-1.md` (the one `"""` line kept byte for byte: confirm it is a verbatim-string close, not a raw literal).
- The diff `a1c8eadc0483b162a71b898f8ccd27cb75885bd4..0eefce7007699cf6af7b2698437e00d3ae70dfd1` (9 files), each file whole at head. Read origin main now and say whether it has moved off a1c8eadc.
- The lane's logs: the 14 `MUTANT` lines and `<lane>/logs/mt-<name>.log`, COMPILE FIRST and RED PROOFS.

## The ask (the kit's own G1 brief, plus two)
1. Can a setting the administrator's policy sets be offered for change on any page or profile (Compact, Standard, Large)?
2. Does the confirmation post the value the setting does NOT hold, with the form key checked before anything is built? Is every change a confirmed POST and every other control a link?
3. Does U4 hold any form, button or link that could register anything?
4. Are the paths panel paths, and is each link the one its label says? Is every class written defined in the stylesheet (body `p-s` exempt as landed)?
5. Did D9 move only the two literals of the landed test file? Does any new public property trip the secrets census?
6. Are the 14 mutants real (each changes product behaviour, red set as tabled, undone)? Are the new cells red-first?
7. The texts: are D2's 23 strings exactly as the kit lists, free of internal names, and is any user-facing sentence misleading about what the panel does?
8. The commit: one commit on a1c8eadc; the 9 paths only; identity the repo's configured one; subject/body carry no seat or brief number, person, card or ruling; ASCII; no secret.

Grade findings Blocker / Major / Minor / Info, each with `path:line` and its evidence. End with FOUND / TESTED (and not tested) / HOW.

Return to Tuesday under 150 words: the verdict line, the count of findings by grade, and each Blocker or Major in one line.
