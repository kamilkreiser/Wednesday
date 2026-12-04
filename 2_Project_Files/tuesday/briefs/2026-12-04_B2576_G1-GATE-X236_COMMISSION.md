# COMMISSION B2576 (Tuesday s377, 2026-12-04): G1 gate of OXPd seat X236 (blank-body fix, kit B2570A), round 1 of 2

**Read-only reviewer** on Opus 5.5 (G1, security surfaces: the sign-in routes' answers change; `fleet/specs/model-routing.md:108`). **Do not** run az, touch a device, printer, relay, VM, mail, board or Jira, or write in any project. Never open anything under any `4_Credentials/` or `3_Access_Keys/`. Never delete. Take clocks from `date`. The Bash tool runs zsh: never `cd`; absolute paths; `/usr/bin/grep -i` with a positive control before any absence. Git read verbs only. GitHub GETs only under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. You may build and run tests ONLY in a fresh clone of your own under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s377/d2576/`, and only if a finding needs a run. The seat's lane and clone are READ-ONLY to you.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2576_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2576-X236: <GO|GO WITH FINDINGS|NO GO>`.

## Read whole
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2570A_SEAT-X236_oxpd2-blank-body-fix.md` (stamped by Tuesday s376; its `## FOR TUESDAY` holds THE G1 BRIEF: your questions).
- Successor addendum `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2570A_ADDENDUM-1_successor-of-x236.md`.
- In `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/`: `2026-12-04_B2570A_X236_STATUS.md` (READY line `READY B2570A-X236: 88b195448c2293c2ba24d27eab3dd05f931d49e7 | C-227`), `..._X236_HANDOVER.md`, `..._X236_ANSWER-1.md`, `..._X236_ANSWER-2.md`.
- The pushed branch `b2570a/x236-blank-body-fix` at `88b195448c2293c2ba24d27eab3dd05f931d49e7`: the diff BASE `1f21ed82abcc179ed5009cf50c1edea5c938d76f`..head, all 9 files whole (GitHub `compare` or a fresh clone). Read origin main now and say whether it has moved.
- The lane's mutant logs and the hosted run: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2570a-x236/logs/` (both mutant runs: the first seat's 2 rows and the successor's 8 in keep2) and the hosted run the STATUS names.
- The CLARIFICATIONS entry C-227 the seat wrote (`/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/CLARIFICATIONS.md`): it must quote the product owner's 13:36:34 and 13:38:36 board words byte-exact against `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-12-04_oxpd-k2-screens/README.md` lines 6-7, and it must hold no reading presented as his words.

## The ask
1. Every question of THE G1 BRIEF in the kit's FOR TUESDAY, each answered with `file:line` at the head and the evidence.
2. The four DEVIATIONS (HANDOVER "Decisions a successor keeps"): is each sound and inside the kit's partition and HOLD rules?
3. The mutants: are all 8 real (each changes product behaviour the named cell pins, each red set as predicted, each undone with `cmp`)? Did the first seat's stopped third mutant leave any trace in the commit?
4. The commit: exactly the 9 paths of the kit's table; the subject and body carry no seat or brief number, person, card or ruling; its identity is the repo's configured one; one commit on BASE.
5. **Context only, not a finding against this lane:** the product owner wrote on 2026-12-04 14:35:44 that we should ideally never store or be able to intercept users' tokens. Say whether anything in this diff stores, logs or exposes a token or a sign-in code. The lane is meant to start no sign-in.

Findings: Blocker / Major / Minor / Info, each with `path:line` and its evidence. End with FOUND / TESTED (and not tested) / HOW. Return to Tuesday under 150 words: the verdict line, the count of findings by grade, and each Blocker or Major in one line.
