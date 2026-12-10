# COMMISSION B2989 (Tuesday s533, Thu 2026-12-10): drafter for two OXPd build kits, X434 (Lane A) and X435 (Lane F). Read only except the output files.

You draft kits; you do not run, stamp or launch them and you write nothing in any project folder. Outputs in `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`:
- `2026-12-10_B2989A_SEAT-X434_oxpd1-action-security-agents-cells.md` + `.measured` sidecar
- `2026-12-10_B2989B_SEAT-X435_oxpd-build-ci-python.md` + `.measured` sidecar
- report `2026-12-10_B2989_DRAFTER-REPORT.md`, last line `DRAFTER B2989: DONE` or `DRAFTER B2989: STOPPED <reason>`.
Each kit 6 to 10 KB, standalone, Stamp section with `____` slots in the template's labelled shape, last line `READ-WHOLE-BY-TUESDAY: ____`; sidecar by `python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, rc 0. If a kit file already exists, STOP and write only the report.

## Read first (whole)
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md`.
- Template: `<T>/2026-12-10_B2958B_SEAT-X417_oxpd1-action-readme-and-reply-write.md` (+ `.measured`) and `<T>/2026-12-10_B2958_DRAFTER-REPORT.md`. X417 landed as PR 288 (main 748838db). Copy its shape: own clone, STATUS channel, REFUSE AT ONCE, OWNED PATHS, heavy-slot rule, hosted check, push branch only (Tuesday opens PR and merges), PRIOR-WORK CHECK, final READY line.
- The sweep `<T>/2026-12-10_B2988_OXPD-LANE-SWEEP.md` (its classes are from titles only: read every listed BACKLOG item's FULL text in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` (confirm path) before putting it in a kit; drop any item that needs a Kam ruling, an HP answer, a device run or Azure, and say so in the report).
- OXPd main: the project repo's fetch is stale (the sweep found 6e2629b); measure main by `git ls-remote` of its origin and read files at main from the read-only clone `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2979a-x428` with `git show 748838db:<path>` only (read verbs).

## Lane A, seat X434 (sweep items 461, 477-481, 270, 196, 243, 245)
Dirs: `src/Datasec.Suite.Adapters.Oxpd1.Agents/{Action,Security}`, `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests` (confirm). Tuesday's ruling (sweep Q3 default a): cells, comments and names only; NO wiring into routes or the sign-in path before the 1.9 floor (C-376: grep CLARIFICATIONS to quote it). Items 477-481 come from the X417 G1 verdicts `<T>/2026-12-10_B2983_verify/VERDICT-X417-A.md`, `-B.md`: quote the verdict line beside each step. Heavy slot only for the closing whole-solution test, via the project's lock tool as in the template.

## Lane F, seat X435 (sweep items 14, 17, 20, 21, 27, 50, 130, 274, 35, 56)
Dirs: `build/*.py` (release_guard, repo_rules, squash_scan; confirm), `.github/workflows`. No dotnet slot; python tests locally, hosted CI after push. A change to `.github/workflows` or a ruleset touches the merge gate: any item that would weaken a check, change a required check or need an org/repo setting is DROPPED to the report as needs-Kam. CodeQL is never bypassed.

## Partition (state in BOTH kits, foreseeable breach = STOP)
Live or planned beside: X434, X435, R450 (records only: `1_Project_Definition/**` and `BACKLOG.md`), X433 (possible restyle fix seat on `.tools/b2979a-x428` and the 44 owned paths in `.tools/b2979a-x428/gate/owned_x428.txt`). X434 and X435 own disjoint paths, neither writes BACKLOG.md, CLARIFICATIONS, any README listed in owned_x428.txt, or another seat's clone. Each kit's beside list names the other three seats.

## Rules
Model: Opus. Never open `4_Credentials/` or `3_Access_Keys/`; never `cd`; never type a clock (print `date`); read-only git verbs in any project. Each kit's read list at most 60 KB by `wc -c`, printed in the report. Questions for Tuesday in the report with defaults. Reply under 60 words.
