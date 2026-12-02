# COMMISSION B2452 (Tuesday s361, 2026-12-02): G1 review of MPS seat M182 (lane 4: Issued status, acceptance reference and date on Won, authorisation reference on approve; MPSCALC-237, 236, 274, 275)

**You are an independent, READ-ONLY reviewer.** Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2452_verify/` (make it). Write two files there plus your scratch:
- `VERDICT.md`. Its LAST line is exactly `GATE B2452: <GO|GO WITH FINDINGS|NO GO> @ <first 7 hex of the head>`.
- `landing.txt`. It holds the PR title, base, head and a PR body in the form of the project's recent landings. Every CI or deploy sentence in it is taken from workflow lines you read at the head. It ends with the landing command `gh pr merge <n> --squash --match-head-commit <sha40>`.

Fences:
- No write in the project folder, on GitHub or on Jira (GETs only).
- No `cd`. Quote every path (it holds spaces).
- Never read `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/`. Every recursive search under the project carries `--exclude-dir=Source_Documents --exclude-dir=3_Access_Keys --exclude-dir=4_Credentials`.
- No Azure call. Nothing deploys.

Every finding carries FOUND, TESTED (its scope, and what you did NOT test) and HOW (the command, a positive control and a negative control). Severity is Blocker, Major, Minor or Info. Time box: about 75 minutes. Model: Opus. Tier G1 (row G1: it changes what a stored quote reads after a deploy, and who is recorded as approver). Round 1 of 2.

**The landing is HELD:** this branch lands only after the product owner rules the names card (the seat's FOR TUESDAY, HOLD). Your landing.txt is prepared for that moment. Do not treat the hold as a finding.

- Repo `datasecau/MPS-Commercial-Calculator`; `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/4_Credentials/.gh-config'` for `gh api -X GET` only.
- Head: branch `b2435/m182-mps-lane4-issued-acceptance` = `a2cb2fd3001661aa9c17e55557fd14f119c0baed`, three commits (`5b6184f5`, `617d65f6`, `a2cb2fd3`) on the seat's BASE (S2 of its kit). Main has since moved to `52121bed` (pull request 234, engine files only, by the seat's own read). Re-read the heads and the compare yourself.
- The kit is the acceptance. Read it whole: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/` file `2026-12-02_B2435B_SEAT-M182_*.md` (one file; find it with `ls`), with any `B2435B_ANSWER-*` files beside it.
- The seat's STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/1_Project_Definition/Briefs/2026-12-02_B2435B_M182_STATUS.md`. Its FOR TUESDAY lists ten differences from the kit (D1 to D10). Judge each one.

## What you do
1. **Diff.** Get the head, the seat's BASE and main `52121bed` by `gh api -X GET .../tarball/<sha>` into your scratch. Diff BASE..head: exactly the kit's owned paths, plus D3's `Proposal.cs` (judge it). Read every added line and every new or changed test whole.
2. **Security and data reading:**
   - The approver recorded is the signed-in identity whatever is typed (MPSCALC-274 (2); cell R1, mutant mR1).
   - The new members accept no control character and respect their length bounds.
   - Nothing lets a non-approved quote record an acceptance.
   - DESIGN 2's deploy consequence: every stored quote approved and printed before the change reads `Issued` after the deploy. Confirm that no figure, filter or group moves, from the code.
   - The rollback note: an older build loading a new file. Read `ReferenceStore.JsonOptions` yourself.
   Name each line you rely on.
3. **Build and test** in scratch with the project's own toolchain, as the kit's HEAVY section says (read it there; one heavy job at a time; load1 under 24):
   - the API and engine test projects at head;
   - the web type check and the web unit tests;
   - counts, and the new cells' names.
   If a restore cannot complete offline, say so and read instead of running.
4. **Red-first.** Run at least two of the kit's mutants (mR1 among them) and the new cells against BASE's source, in scratch.
5. **Main moved.** Judge whether the branch's tests at S2 stand for S2 + 234. The seat did not rebase. Merge in scratch and run the API tests on the merged tree if you can.
6. **Hosted CI.** List the check runs on the head. Read the workflow at the head: what a PR runs (the last MPS landing gated on 9 checks) and whether anything deploys on merge. Those lines go into landing.txt.
7. **Outside the lane.** Note Dependabot alert 12 (`npm/minimatch`, dev) as Info only.

Name anything the seat did that its kit did not allow, and anything the kit asked for that is missing.
