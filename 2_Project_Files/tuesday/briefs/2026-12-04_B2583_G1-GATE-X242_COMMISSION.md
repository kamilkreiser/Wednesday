# COMMISSION B2583 (Tuesday s381, 2026-12-04, written after X242's READY at the 16:41:49 watcher line): G1 gate of OXPd seat X242 (release guard G3 formats + R6 limits, kit B2581C), round 1 of 2 on this class

**Read-only reviewer** on Opus 5.5. Row G1 (Tier 1, security surface: a release guard; `fleet/specs/model-routing.md:108`; the kit's gate line). Previous lane on this class: X208, PR 142, `GATE B2511: GO WITH FINDINGS @ 1a277e8` (`tuesday/briefs/2026-12-03_B2511_verify/VERDICT.md`, read it as the form of a verdict for this class).

**Limits.**
- Do not run az, mail, board, Jira or deploy. Do not write in any project.
- Never open anything under any `4_Credentials/` or `3_Access_Keys/`, nor `<project>/Source_Documents/`. Never delete.
- Take clocks from `date`.
- The Bash tool runs zsh: never `cd`; use absolute paths; use `/usr/bin/grep -i` with a positive control before stating any absence.
- Git read verbs only. GitHub GETs only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (repo `datasecau/OXPd_2`). Confirm that config dir exists by `ls` (never read its files).
- You may run Python (the unittest suite, the mutant runner, your own probes) ONLY in a copy of your own under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s381/d2583/` (e.g. `gh api -X GET repos/datasecau/OXPd_2/tarball/687da095abc1285db970abd2717dd1cfc0fc0e3f` unpacked there). No dotnet, no publish. The seat's lane `<project>/.tools/b2581c-x242/` (clone, gate, logs) is READ-ONLY to you.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2583_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2583-X242: <GO|GO WITH FINDINGS|NO GO>`; and, on GO or GO WITH FINDINGS, `pr-title.txt` (one line, ASCII) and `pr-body.txt` (ASCII; what changed, the cells, mutants, the false-finding scan and the hosted result with their instruments; the limits named; any finding you grade named with its disposition; no seat, brief or B-number, person, card or ruling; ending with the line `Generated with [Claude Code](https://claude.com/claude-code)`).

## Read whole
- The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2581C_SEAT-X242_oxpd2-release-guard-g3-formats.md` (Q-C1..Q-C8 answered at the stamp; THE DECISIONS, THE MUTANTS, OUTSIDE THE FRAME).
- STATUS: `<project>/1_Project_Definition/Briefs/2026-12-04_B2581C_X242_STATUS.md` (READY `687da095abc1285db970abd2717dd1cfc0fc0e3f`; its FOR TUESDAY section names what to read and two DERIVED observations for you).
- The diff `a1c8eadc0483b162a71b898f8ccd27cb75885bd4..687da095abc1285db970abd2717dd1cfc0fc0e3f` (4 files: `build/release_guard.py`, `build/repo_rules.py`, `build/tests/test_release_followups.py`, `.github/workflows/ci.yml`), each file whole at head. Read origin main now and say whether it has moved off a1c8eadc.
- The lane's logs: `logs/mutants.out` and `logs/mut/`, `logs/red1.out`, `logs/fpscan.out`, `logs/fpscan-control.out`, `logs/hosted3.out`.

## The ask
1. **Detection correctness.** For each new G3 format (lzma-alone, zlib in a file that is not plain text, ISO 9660 image, .NET single-file bundle) and the R6 limits: does the code detect exactly what the kit says, with `file:line` at head? Name inputs that slip past (false negatives) and inputs a real publish folder holds that it would flag (false positives). The seat's two observations (bundle marker as a constant inside a managed assembly; a UTF-8 text starting with two zlib-valid bytes) are yours to judge: fail-closed acceptable, or a Major?
2. **Can the cells fail?** Are K17..K19 real, red-first as claimed (logs/red1.out), and do the 13 mutants each change product behaviour with red sets matching the table and each undone? Is the FLOOR 149 -> 152 line in ci.yml the only workflow change, and does `REVIEWED_WORKFLOW` still hold?
3. **The false-finding scan.** Is "358 folders, SAME 358, DIFF 0" with its planted control a sound reach over what publishes ship? What does it NOT cover?
4. **Performance and robustness.** Does any new check read whole large files in a way that could stall or exhaust memory on a real publish (sizes in the 358 folders)? Any exception path that would crash the guard instead of failing closed?
5. **The commit.** One commit on a1c8eadc; the four paths only; identity the repo's configured one; message carries no seat or brief number, person, card or ruling; ASCII; no secret.

Grade findings Blocker / Major / Minor / Info, each with `path:line` and its evidence. End with FOUND / TESTED (and not tested) / HOW.

Return to Tuesday under 150 words: the verdict line, the count of findings by grade, each Blocker or Major in one line, and your judgement on the seat's two observations.
