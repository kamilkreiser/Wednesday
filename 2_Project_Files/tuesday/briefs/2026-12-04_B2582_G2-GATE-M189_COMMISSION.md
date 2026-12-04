# COMMISSION B2582 (Tuesday s381, 2026-12-04, written after the boot read of M189's STATUS): G2 gate of MPS seat M189 (MPSCALC-121 real unreadable file browser step, kit B2581F), round 1 of 2

**Read-only reviewer** on Opus 5.5. Row G2 (tests-only, `fleet/specs/model-routing.md:109`); the stamped kit's Q-5 answer sets Opus for this gate (the table's Sonnet-first is a proposal; Tuesday keeps the stamped answer).

**Limits.**
- Do not run az, mail, board, Jira or deploy. Do not write in any project.
- Never open anything under any `4_Credentials/` or `3_Access_Keys/`. Never delete.
- Take clocks from `date`.
- The Bash tool runs zsh: never `cd`; use absolute paths; use `/usr/bin/grep -i` with a positive control before stating any absence.
- Git read verbs only. GitHub GETs only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/4_Credentials/.gh-config'` (repo `datasecau/MPS-Commercial-Calculator`). Confirm that config dir exists by `ls` (never read its files).
- You may build and run tests ONLY in a fresh clone of your own under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s381/d2582/`, and only if a finding needs a run. Before any heavy run there, read the kit's HEAVY section and honour the project's `.heavy-lock-*` slots. The seat's lane and clone (`.tools/b2581f-m189/`) are READ-ONLY to you.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2582_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2582-M189: <GO|GO WITH FINDINGS|NO GO>`.

## Read whole
- The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2581F_SEAT-M189_mps-121-real-unreadable-file-browser-step.md` (stamped by Tuesday; its S5 holds the Q-1..Q-5 answers).
- STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/1_Project_Definition/Briefs/2026-12-04_B2581F_M189_STATUS.md`. Its READY line is `READY B2581F-M189: 45f6e9830f3ad4455b95d4e9bbd63be5aa10b26d`. Also the `2026-12-04_B2581F_evidence/` folder beside it (pr-title, pr-body, squash-subject, squash-body, landing.txt, records-note).
- The branch `b2581f/m189-mps-121-real-unreadable-file` at `45f6e9830f3ad4455b95d4e9bbd63be5aa10b26d`: the diff from its base `3a02955851a938df9e68417285012fee51851c00` (main after PR 240; the seat re-based on it, STATUS "A MOVED MAIN") to head, the spec file whole. Read origin main now and say whether it has moved.
- The lane's logs under `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/.tools/b2581f-m189/` (probe, premise controls, mutants, whole runs).
- MPSCALC-121's open clause as the kit quotes it.

## The ask
1. **Does T1 meet the ticket's open clause?** A REAL file without read permission, attached through the dialog's own input, nothing injected in the page, sees the approved sentence; restored, the same file is listed. Check at source that the sentence asserted equals `words.ts` REFUSED_UNREADABLE at head, and that the test's native-arrayBuffer check really proves nothing was injected.
2. **Can T1 fail?** Are PC1 (no chmod) and PC2 (in-page override) real premise controls, and MU1/MU2 real product mutants with the red sets as tabled? Is every change undone (cmp evidence)?
3. **The hosted runner premise (STATUS Open).** On GitHub's ubuntu-latest runner, does the job run as root? If root, chmod 000 does not stop reads and T1 FAILS by design (Q-4: fail, never skip). Read `.github/workflows/ci.yml` at head and any container/user setting; say what the PR run will do. If T1 will fail on the hosted runner, that is a Major with the fix shape named (not applied).
4. **No leak, no flake.** The file is made under `testInfo.outputPath`, its mode restored in `finally`; no fixed path, no shared state with the base test; the name diff base vs head shows only the moved base test and the new row.
5. **The commit and texts.** One commit on the base; path `web/e2e/feedback-unreadable-file.spec.ts` only; identity the repo's configured one; subject/body/PR texts carry no seat or brief number, person, card or ruling; ASCII only; no secret.

Grade findings Blocker / Major / Minor / Info, each with `path:line` and its evidence. End with FOUND / TESTED (and not tested) / HOW.

Return to Tuesday under 150 words: the verdict line, the count of findings by grade, each Blocker or Major in one line, and your answer on item 3.
