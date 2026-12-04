# COMMISSION B2587 (Tuesday s383, 2026-12-04, written after X244's READY at the watcher's FINAL 18:38:42 line): G1 gate of OXPd seat X244 (release guard follow-up: gate B2583's three Minors; kit B2586B), round 2 of 2 on this class

**Read-only reviewer** on Opus 5.5. Row G1 (Tier 1, security surface: a release guard; `fleet/specs/model-routing.md:108`; the kit's gate line). Round 1 on this class was gate B2583 of X242 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2583_verify/VERDICT.md`: read it whole; its three Minors are what this lane closes, and it is the form of a verdict for this class). This is the LAST round on this class: a NO GO here goes to Kam, not to a round 3.

**Limits.**
- Do not run az, mail, board, Jira or deploy. Do not write in any project.
- Never open anything under any `4_Credentials/` or `3_Access_Keys/`, nor `<project>/Source_Documents/`. Never delete.
- Take clocks from `date`.
- The Bash tool runs zsh: never `cd`; use absolute paths; write `${VAR}` before any `:` (zsh reads `$H:r` as a modifier); use `/usr/bin/grep -i` with a positive control before stating any absence.
- Git read verbs only. GitHub GETs only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (repo `datasecau/OXPd_2`). Confirm that config dir exists by `ls` (never read its files).
- You may run Python (the unittest suite, the mutant runner, your own probes) ONLY in a copy of your own under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s383/d2587/` (e.g. `gh api -X GET repos/datasecau/OXPd_2/tarball/33cbdcfc8c1c4ec5962969e45ce6774a66bffa47` unpacked there). No dotnet, no publish. The seat's lane `<project>/.tools/b2586b-x244/` (clone, gate, logs) is READ-ONLY to you.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2587_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2587-X244: <GO|GO WITH FINDINGS|NO GO>`; and, on GO or GO WITH FINDINGS, `pr-title.txt` (one line, ASCII, starting `OXPd release guard:`) and `pr-body.txt` (ASCII; what changed, the cells, mutants and the hosted result with their instruments; the limits named; any finding you grade named with its disposition; no seat, brief or B-number, person, card or ruling; ending with the line `Generated with [Claude Code](https://claude.com/claude-code)`).

## Read whole
- The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2586B_SEAT-X244_oxpd2-release-guard-pins.md` (its Stamp lines S1 to S8 hold Tuesday's answers; THE DECISIONS, THE MUTANTS, OUTSIDE THE FRAME, FOR TUESDAY).
- STATUS: `<project>/1_Project_Definition/Briefs/2026-12-04_B2586B_X244_STATUS.md` (READY `33cbdcfc8c1c4ec5962969e45ce6774a66bffa47`; its FOR TUESDAY section names what to read).
- The diff `2e0ddcb1a8efd1f08dc30cc43045848838fe1450..33cbdcfc8c1c4ec5962969e45ce6774a66bffa47` (3 files per the seat's compare: confirm the list), each file whole at head. Read origin main now and say whether it has moved off 2e0ddcb1 (lane A, X243, is building in `src/` and `tests/` and may land first: path-disjoint).
- The lane's logs: the 7 `MUTANT` lines and `logs/mut/mu-*.log`, `logs/red1.out`, `logs/step-guard.out`, `logs/green.out`, `logs/hosted3.out`.

## The ask (the kit's G1 brief, plus the class questions)
1. **Is any code line of the guard changed?** Check it yourself (an AST compare of `build/release_guard.py` at both ends), not only the seat's check (6).
2. **Can the cells fail?** Does K20 go red under each of gate B2583's four zlib survivors, and K21 under `LzmaLenOff`? Are the red-first logs real? Could K20 or K21 pass on a guard that raises, or one that widens the set of files it treats as text?
3. **The Limits sentence.** Is it true: does the guard check any magic of a format the sentence names as unchecked?
4. **The workflow.** Is the FLOOR 152 -> 154 line the only `ci.yml` change, and does `REVIEWED_WORKFLOW` hold the committed file?
5. **Did the three B2583 Minors close as the kit says?** Name any that did not.
6. **The commit.** One commit on 2e0ddcb1; the listed paths only; identity the repo's configured one; message carries no seat or brief number, person, card or ruling; ASCII; no secret. Plus the hosted run (read `logs/hosted3.out` and the check-runs of 33cbdcfc by GET).

Grade findings Blocker / Major / Minor / Info, each with `path:line` and its evidence. End with FOUND / TESTED (and not tested) / HOW.

Return to Tuesday under 150 words: the verdict line, the count of findings by grade, and each Blocker or Major in one line.
