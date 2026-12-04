# COMMISSION B2598 (Tuesday s389, 2026-12-04, written after X247's READY `b6e18576913393ac5fdaa1d585bfad2f96c866f8` and PR 173's opening by s388): G2 gate of OXPd seat X247 (the Jobs library: owed 279 and 281; kit B2593A), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`; the precedent of gates B2594 and B2595). Row G2 (`fleet/specs/model-routing.md:109`). The verdict form is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2595_verify/VERDICT.md`, the gate of the sister lane X245. Read it for the form only.

**Limits.**
- Do not run az, mail, board, Jira or deploy. Do not write in any project.
- Never open anything under any `4_Credentials/` or `3_Access_Keys/`, nor `<project>/Source_Documents/`. Never delete.
- Take clocks from `date`.
- The Bash tool runs zsh: never `cd`; use absolute paths; write `${VAR}` before any `:`; use `/usr/bin/grep -i` with a positive control before stating any absence. A word starting with `=` must be quoted.
- Git read verbs only. GitHub GETs only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (repo `datasecau/OXPd_2`). Confirm that config dir exists by `ls` (never read its files).
- You may read files and run Python ONLY in a copy of your own under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s389/d2598/` (create it; tarballs of the head `b6e18576913393ac5fdaa1d585bfad2f96c866f8`, its parent main `37f7efc773abfffaca490c623e00e39b93f29857`, and the seat's pre-rebase commit `97dfd840e1e9296d4a0ba27aaea747442ac88869` if GitHub serves it, unpacked there). No dotnet. The seat's lane `<project>/.tools/b2593a-x247/` (clone, gate, logs, scratch) is READ-ONLY to you.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2598_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2598-X247: <GO|GO WITH FINDINGS|NO GO>`. The pull request already exists (#173, opened by Tuesday s388). Do NOT write a title or body file. If its title or body (GET `pulls/173`) states something the diff does not do, grade it as a finding.

## The rebase (Tuesday's ask, from the seat's DEVIATION D-6)
The seat made `97dfd840` on BASE, then rebased it to `b6e18576` (one parent `37f7efc7`) after X246 and X245 landed. Its mutants ran BEFORE the rebase and were not re-run (its NOT RUN). **Ask:** (a) Are the four files' contents at `b6e18576` identical to those at `97dfd840` (sha256 each, or the reason you could not read `97dfd840`)? (b) Is any path in common between `<kit BASE>..37f7efc7` and `37f7efc7..b6e18576`? (c) Does any changed file call an API that PR 171 or PR 172 changed? If (a) holds and (b) is empty, the pre-rebase mutants stand for the head; say so or say why not. Read PR 173's check-runs (GET `commits/b6e18576.../check-runs` and the pull_request suites). If still pending when you finish, write `CHECKS: pending at <date>`; Tuesday reads the final table before any merge.

## Read whole
- The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2593A_SEAT-X247_oxpd2-jobs-reconcile-owed-and-n11.md` (Stamp; THE DECISIONS; THE EDITS; THE NEW CELLS; THE MUTANTS; FACTS, FACT 3 above all; SHARED FILES AND MAIN; FOR TUESDAY at about line 181).
- STATUS: `<project>/1_Project_Definition/Briefs/2026-12-04_B2593A_X247_STATUS.md` (READY `b6e18576...`; HOSTED PASS run 47329995048; MUTANTS 8 of 8; CHECKS 5 of 5; RP-A 179/0; RP-N; DEVIATIONS D-1 to D-8).
- The diff `37f7efc7..b6e18576` (4 files), each changed file read whole at head.
- The lane's logs: COMPILE FIRST, RP-A, RP-N, the 8 `MUTANT` lines with their logs, the whole-solution runs, the hosted run's record.

## The ask (the kit's G2 brief, plus Tuesday's)
1. Does the summary and README sentence say what the code does (a found job in any state 3 to 9 is returned as it is, nothing sent again)? Show the code lines.
2. Does the new Limits bullet hold at the head (the four lines of FACT 3: what the host calls; nothing calls `SendReconciledAsync` or `Sweep`)? Grep the whole head tree, not only the four files, with a positive control.
3. Does each PR11 row refuse for the reason its name says, and is the second find a real control (would it pass if the reader accepted everything)?
4. Can N11 still count before the stub records, or hang? Every wait bounded by `Guard`: show it at source.
5. **Are the mutants real?** Each MUTANT line has a log whose run built and ran the Jobs test executable with the mutant applied, with the expected `[FAIL]` lines and timestamps in order, and each was undone.
6. The commit: on `37f7efc7`, exactly the four paths, all `M`, the repo's configured identity, a message with no seat or brief number, person, card or ruling, ASCII only, no secret. Is any token read, stored, logged or relayed by any added line? (Kam's word of 14:35 on token management, verbatim: "as little interference by us as possible. Ideally, we will not store or be able to intercept the tokens as this would be a security risk.")
7. The seat's deviations D-1 to D-8: does any of them weaken a proof the READY rests on?

Grade findings Blocker / Major / Minor / Info, each with `path:line` and its evidence. End with FOUND / TESTED (and not tested) / HOW.

Return to Tuesday under 150 words: the verdict line, the count of findings by grade, each Blocker or Major in one line, and the PR 173 check state you read.
