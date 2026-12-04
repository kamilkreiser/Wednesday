# COMMISSION B2599 (Tuesday s389, 2026-12-04, written after X248's READY `d7d725b74703373c101b9940dca0cb22c121ecb9` and PR 174's opening by s389): G2 gate of OXPd seat X248 (OXPd 1.x agents: owed 269 whole and owed 270's second note; kit B2596), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`; the precedent of gates B2595 and B2598). Row G2 (`fleet/specs/model-routing.md:109`): one test cell and three READMEs, no product code. The verdict form is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2598_verify/VERDICT.md`. Read it for the form only.

**Limits.**
- Do not run az, mail, board, Jira or deploy. Do not write in any project.
- Never open anything under any `4_Credentials/` or `3_Access_Keys/`, nor `<project>/Source_Documents/`. Never delete.
- Take clocks from `date`.
- The Bash tool runs zsh: never `cd`; use absolute paths; write `${VAR}` before any `:`; use `/usr/bin/grep -i` with a positive control before stating any absence. A word starting with `=` must be quoted.
- Git read verbs only (`git -C ... --no-optional-locks`). GitHub GETs only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (repo `datasecau/OXPd_2`). Confirm that config dir exists by `ls` (never read its files).
- You may read files and run Python ONLY in a copy of your own under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s389/d2599/` (create it; tarballs of the head `d7d725b74703373c101b9940dca0cb22c121ecb9` and its parent main `7186810acd41378b76d5e49ef1ce51fb418265a4`, unpacked there). No dotnet. The seat's lane `<project>/.tools/b2596-x248/` (clone, gate, logs, keep-base, keep-compile, keep) is READ-ONLY to you.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2599_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2599-X248: <GO|GO WITH FINDINGS|NO GO>`. The pull request already exists (#174, opened by Tuesday s389). Do NOT write a title or body file. If its title or body (GET `pulls/174`) states something the diff does not do, grade it as a finding.

## Read whole
- The kit, stamped: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2596_SEAT-X248_oxpd1-agents-frame-and-census.md` (THE AUTHORITY; THE DECISIONS; THE FILES; THE CELLS; THE MUTANTS; THE CENSUS-ESCAPE PAIR; OUTSIDE THE FRAME; FOR TUESDAY; the Stamp, its S4 above all).
- STATUS: `<project>/1_Project_Definition/Briefs/2026-12-04_B2596_X248_STATUS.md` (READY `d7d725b7...`; HOSTED PASS; MUTANTS 1 of 1; the census-escape pair; DEVIATIONS; NOT RUN; FOR TUESDAY: it rebased onto `7186810a` after PR 173 landed).
- The diff `7186810a..d7d725b7` (4 files), each changed file read whole at head.
- The lane's logs: `s3-base-mut-agents.log`, `s4-compile-mut.log`, `mt-mSecondComparer.log`, `mb-mSecondComparer.log`, the `s5-*`, `s6-*`, `s8-*` runs and the hosted record.

## The ask (the kit's G2 brief, plus Tuesday's)
1. Does K13's type census count what it says? The test assembly's fake (`CallbackFakes.cs:52`) is not counted; the interface itself is excluded; a nested implementer is counted. Show it at source. For the stamp's S4 items (a) another assembly, (b) an abstract or open generic implementer, (c) a comparison that implements no type: does the kit's OUTSIDE THE FRAME name each, and is each true?
2. Is each README line true at source? The client sentence's four claims (D3: the seven `FrameHoldsText` reads; `CallbackMessage` returns null through `ReadTextAnswer`; the discovery tree's GET is checked as well-formed XML only, `Oxpd1Client.cs:73`; no file under the Agents library names `FrameHoldsText`). The Callbacks line: does the checked endpoint really hand on only a context id of HP's form (`Oxpd1CheckedAgentEndpoint` -> `Oxpd1AuthenticationAgentEndpoint` -> `ReadRequest`, `IsNonce` at `Oxpd1AuthenticationAgent.cs:484`)? The accessories line: length AND characters?
3. Does any line claim a request reader refuses what it does not?
4. **Are the mutant and the census-escape pair real?** The logs exist, were built and run with the mutant applied (the dll holding `SpanOxpd1HashComparer`), carry clocks in order, K13 `[FAIL]` with "contained 2 items" after the tests group and green at BASE, and each undo was `equal True`. The seat ran Steps 1 to 6 in about 13 minutes against a predicted 70: say whether the logs' own timings account for it.
5. The rebase onto `7186810a`: are the four files' contents those the kit's AFTER hashes freeze (sha256 each at head)? Is any path in common with PR 173's changes?
6. The commit: on `7186810a`, exactly the four paths, all `M`, the repo's configured identity, a message with no seat or brief number, person, card or ruling, ASCII only, no secret. Is any token read, stored, logged or relayed by any added line? (Kam's word of 14:35 on token management, verbatim: "as little interference by us as possible. Ideally, we will not store or be able to intercept the tokens as this would be a security risk.")
7. Read PR 174's check-runs (GET `commits/d7d725b7.../check-runs` and the pull_request suites). If still pending when you finish, write `CHECKS: pending at <date>`.

Grade findings Blocker / Major / Minor / Info, each with `path:line` and its evidence. End with FOUND / TESTED (and not tested) / HOW.

Return to Tuesday under 150 words: the verdict line, the count of findings by grade, each Blocker or Major in one line, and the PR 174 check state you read.
