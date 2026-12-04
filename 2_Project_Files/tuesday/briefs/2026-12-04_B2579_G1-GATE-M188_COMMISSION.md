# COMMISSION B2579 (Tuesday s378, 2026-12-04, written after the 15:21 note line): G1 gate of MPS seat M188 (group-size manual-line refusal, kit B2575), round 1 of 2

**Read-only reviewer** on Opus 5.5 (G1: a permission DESIGN surface, who may change what on a priced quote; `fleet/specs/model-routing.md:108`, the kit's Q-8).

**Limits.**
- Do not run az, mail, board, Jira or deploy. Do not write in any project.
- Never open anything under any `4_Credentials/` or `3_Access_Keys/`. Never delete.
- Take clocks from `date`.
- The Bash tool runs zsh: never `cd`; use absolute paths; use `/usr/bin/grep -i` with a positive control before stating any absence.
- Git read verbs only. GitHub GETs only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/4_Credentials/.gh-config'` (repo `datasecau/MPS-Commercial-Calculator`). Confirm that config dir exists by `ls` (never read its files). If it does not exist, find the project's own gh config from its `CLAUDE.md` and launcher.
- You may build and run tests ONLY in a fresh clone of your own under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2579/`, and only if a finding needs a run. Before any heavy run there, read the kit's HEAVY section and honour the project's `.heavy-lock-*` slots. The seat's lane and clone are READ-ONLY to you.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2579_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2579-M188: <GO|GO WITH FINDINGS|NO GO>`.

## Kam's ruling this lane carries
Card `datasec-mps-group-size-changes-manual-line-1204`, ruled **b** on the live board at 14:36, verbatim: "Decision datasec-mps-group-size-changes-manual-line-1204: b — Refuse it for that user". Read the kit's THE CHANGE section for the binding meaning, clauses (a) to (f).

## Read whole
- The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2575_SEAT-M188_mps-group-size-manual-line-refusal.md` (stamped by Tuesday s377 at 14:51:20).
- STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/1_Project_Definition/Briefs/2026-12-04_B2575_M188_STATUS.md`. Its READY line is `READY B2575-M188: 3fb8e262cc222e3344df8317f96bfe3f46a04214`. Also the `2026-12-04_B2575_evidence/` folder beside it.
- The branch `b2575/m188-mps-group-size-manual-line-refusal` at `3fb8e262cc222e3344df8317f96bfe3f46a04214`: the diff from BASE `88b8cb937512a4d876934cbe2878df22ae40824d` to head, every file whole. Read origin main now and say whether it has moved.
- The lane's logs under `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/.tools/b2575-m188/` (mutant runs, `out/mutant-red-sets.txt`, the whole runs).

## The ask
1. **Correctness against (a) to (f).** Does the change refuse exactly what the ruling says, for exactly the callers it names? Check the role and permission check at source, both auth modes (DevStub and Entra), and a caller WITH the rights still allowed. Answer with `file:line` at head.
2. **Bypass routes.** Name every route that writes `sections[].fleetQuantity` or `sections[].sites` on a quote holding a manual line (create, update, patch, import, duplicate or clone, a version restore, anything else). Say whether each is covered, with evidence. A route left open is at least a Major.
3. **The seat's open corner** (STATUS `## Corrections`, "Open, for Tuesday"). Under (a), a draft with a repeated section id and differing values cannot be saved unchanged by a restricted caller. Is that safe, or does it lock a real user out? Measure whether such a draft can exist after the engine's calculate block (B519). Recommend: exemption now, a follow-up, or leave it.
4. **Mutants.** Are all 8 real? Each must change product behaviour that its named cell pins, each red set must match the table, and each must be undone. Are the 30 cells red-first as claimed?
5. **Totals.** Api 3863/3893: explain the 30 not counted as passed (skipped? by which trait?). Say whether any of them touch this change.
6. **The commit.** One commit on BASE. Its paths match the kit's table. The subject and body carry no seat or brief number, person, card or ruling. Its identity is the repo's configured one. No price book, nothing under `.local/`, no secret.
7. **The two 403 sentences** (STATUS `## READY`). Are they accurate to the code, and free of internal names?

Grade findings Blocker / Major / Minor / Info, each with `path:line` and its evidence. End with FOUND / TESTED (and not tested) / HOW.

Return to Tuesday under 150 words: the verdict line, the count of findings by grade, each Blocker or Major in one line, and your recommendation on item 3.
