# COMMISSION B2455 (Tuesday s361, 2026-12-02): G1 review of NexusAI seat N215 (RD-1073 round 2: a regular file at a kept link's name is never that link; a fail-open erasure certificate on Linux)

**You are an independent, READ-ONLY reviewer.** Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2455_verify/` (make it). Write two files there plus your scratch:
- `VERDICT.md`. Its LAST line is exactly `GATE B2455: <GO|GO WITH FINDINGS|NO GO> @ <first 7 hex of the head>`.
- `landing.txt`. It holds the PR title, base `main`, head `b2449/rd1073-kept-link-is-a-link` and a PR body in the project's recent form (every CI sentence from workflow lines you read at the head). It ends with the landing command in the project's own rule: never squash, never rebase (`CLARIFICATIONS.md:2067`; read it). So the command is `gh pr merge <n> --merge --match-head-commit <sha40>`.

Fences:
- No write in the project folder, on GitHub or on Jira (GETs only).
- No `cd`. Quote every path (it holds `!`).
- Never read `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/`.
- No request to any running app. Docker: read the seat's saved container outputs; run a container yourself only under the project's lock as the kit names it, and only if load1 is under 24.

Every finding carries FOUND, TESTED (its scope, and what you did NOT test) and HOW (the command, a positive control and a negative control). Severity is Blocker, Major, Minor or Info. Time box: about 75 minutes. Tier G1 (row G1: data destruction; this is the erasure certificate). Round 1 of 2 for `4180a03c..bb875114`.

- Repo `datasecau/Reporting_Dashboard_Au`; `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/4_Credentials/.gh-config'`.
- Head `bb8751146b0c84fbf9473a34dc165b15779d261c` on branch `b2449/rd1073-kept-link-is-a-link`, two commits (A3, K3) on BASE `4180a03cafd125d6b3fb3b4cc20e5f4d50149341`. BASE is pull request 289's head (lane NL2's two commits and N213's two are under it). Main was `f2981bd1` at the seat's drafting; re-read it.
- The kit (the acceptance; read it whole): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2449_SEAT-N215_nexusai-rd1073-inode-reuse.md`, plus any `B2449_ANSWER-*`/`ADDENDUM-*` beside it.
- The seat's STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-02_B2449_STATUS.md`. Its lane folder is `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/.tools/b2449/` (logs, lx outputs).

## What you do
1. **Diff.** `4180a03c..bb875114`: exactly the kit's three repo paths. The product edit equals the kit's frozen 4 lines in `_snapshotKeptLinks` and nothing else. Read every line of the new test file.
2. **The property, adversarially.** Can any shape at a kept link's name still be taken for "the same link" and certify `purged` when the outside target was never shown gone? Consider:
   - a regular file;
   - a directory;
   - a FIFO or socket;
   - a symlink that reuses the inode (the kit's named shape (i), left open: judge whether "left open" is acceptable for an erasure certificate, and how likely it is on ext4);
   - a race between lstat and the purge.
   Confirm that `_settleKeptLinks` is byte-for-byte unchanged and that rd845-a's lifted cells still run.
3. **Evidence.** Read L1 and L2's saved container outputs and judge logs. Reuse was 20 of 20; L1 must show red L3 at BASE, and L2 base red, fix green, M1 red. Read the lane log, the two mutants, both whole-suite verifies, CodeQL (NEW 0?) and the static and gitleaks prints. Re-run at least the new test file and rd1073-a on macOS in scratch, and one mutant.
4. **Hosted CI.** List the check runs on the head (the branch push). Read the workflow for what a PR runs and whether a merge deploys (the demo deploy hold stands).
5. **PR 289.** Say whether this PR should supersede 289 (it carries 289's commits) or land after it. Recommend one.

Name anything the seat did that its kit did not allow, and anything the kit asked for that is missing.
