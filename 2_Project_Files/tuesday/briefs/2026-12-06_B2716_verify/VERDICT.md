# VERDICT B2716: G2 gate of `b2714c/x306-mailflow-reconcile-min-age-row` (head b43ee859, base d1092ee0, repo datasecau/OXPd_2), round 1 of 2

Reviewer: Opus 5.5, read-only. Build: NOT RUN (I reviewed by reading). Evidence: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s451/g2716/` (compare.json, patch.diff, base_*.cs, head_ReconcileTests.cs, jobs.tsv, job_*.log, base_job_linux.log, commit.txt).

## Re-measured by GET
- main = d1092ee0e869ce6820fd746536c2cf9b2f173810; branch ref = b43ee859dbaf72903d1e22a266a5e354c46fafe5.
- compare: ahead 1, behind 0, one commit (parent d1092ee0), ONE file `tests/Datasec.Suite.Mailflow.Tests/ReconcileTests.cs` modified +36 -0. Head file 528 lines vs base 492; `diff` shows 0 `<` lines, 36 `>` lines.
- Commit author and committer are kamil.kreiser@datasec.com.au. The trailer is Co-Authored-By Claude Opus 5.5.
- Head check-runs: rules, secret-scan, windows and linux, each completed success. The open PR is #214, which belongs to another lane (b2702a). This branch has no PR.
- Hosted push run 47596675573 (ci, push, attempt 1, success; I read the job logs by GET):
  - linux: `total: 5228` x2, `failed: 0`, `skipped: 4`, GUARD 48 / 46 (oxpd1).
  - windows: `total: 5228` x2, `failed: 0`, `skipped: 21`, GUARD 49 / 47 (oxpd1).
  - rules: `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1132 files)`.
  - secret-scan: `no leaks found` x3. Negative control count 0.
- BASE run 47591518309 (push, d1092ee0, success): linux `total: 5226` x2. So 5226 + 2 = 5228 holds.
- Seat logs (read only):
  - `s6-mutants.out` ends `MUTANTS: 3 of 3 MATCH, 3 of 3 undone equal`.
  - `s9-hosted3.out` ends `HOSTED b43ee859...: PASS`.
  - The `keep/pre-*` copies hash to 4fb4e092 (MailDraft.cs) and 6c45fff6 (MailComposer.cs). Both equal BASE by GET.
  - The json lists 56 cells, R17 among them.
  - Compile pass: s4-build and the three s4-mb logs each show 0 Warning(s), 0 Error(s), and each mb log names the `Datasec.Suite.Mailflow -> ...dll` rebuild.

## The G2 questions
1. **Is the young reconcile less than the minimum age after the reconcile's OWN send?** Yes. I traced it on StepClock (start T0 = 1 day):
   - The first send (`notacted503`, through `SendSettledAsync` :120 to :363) stamps T0.
   - +5 min: the first reconcile. Read 1 is a draft. The age check `:159` uses strict `<`, and 5 min is not < 5 min, so it passes. Read 2, then send 2:
     - `notacted503` restamps at :363 to T0+5m.
     - `cancel` cancels `caller` and restamps at :370 to T0+5m.
     - Tuple (0,2,2,0).
   - +5m-1s: the young reconcile runs on `guard.Token`. TryTakeReconcile succeeds (MarkUnknownSend set it). Read 3. Elapsed is 5m-1s from T0+5m, which is < 5m, so it calls MarkUnknown and throws SendOutcomeUnknown with the same draft and a null inner exception. Tuple (0,2,3,0).
   - +1s: reads 4 and 5, send 3 `accepted`, SentNow, (1,3,5,0). This uses the 5 scripted `state` reads exactly.
2. **Does a tuple hold with the first stamp kept?** No. With the first stamp kept (T0), the young reconcile is at T0+10m-1s, which is >= 5m. It reads, sends `accepted` and returns SentNow. `Record.ExceptionAsync` then gives null, so `Assert.IsType<MailComposeException>` (head :510) fails. The mutant logs agree.
3. **Was a landed line changed?** No. The hunk is `@@ -481,6 +481,42 @@`, with 0 removed lines. It is inserted between R16's closing brace and the `SendUnknownAsync` summary.
4. **Was a product line changed?** No. The compare names one tests file only.
5. **Is any mutant's failing assertion a time-out?** No. All three mt- logs say `Assert.IsType() Failure: Value is null / Expected MailComposeException / Actual null`. Counts of timeout|timed out|TaskCanceled|OperationCanceled are 0, 0, 0 (positive control on a planted line counted 1). Failed counts are 2 (both rows), 1 (`notacted503`) and 1 (`cancel`), as predicted. Each narrower mutant reds only the row whose restamp site it removes, which matches the trace.
6. **Hosted run:** PASS as re-measured above, 5228 = 5226 + 2.
7. **CodeQL:** it runs on the pull request, not on this push. The only workflow at head is `ci.yml`, and no CodeQL or analysis check-run exists on b43ee859. NOT YET RUN: Tuesday reads it on the PR.

## Findings
- **Info 1: CodeQL is not yet run.**
  - FOUND: no CodeQL check-run on the head; the workflows folder at head holds `ci.yml` only.
  - TESTED: check-runs and workflow list by GET.
  - NOT tested: the PR analysis, which does not exist yet.
  - HOW: Tuesday reads the CodeQL check on the PR before landing.
- **Info 2: the line attribution in the mutant logs is derived, not printed.**
  - FOUND: the Release mutant stacks carry no line number, so the seat's attribution to `ReconcileTests.cs:510` is DERIVED.
  - TESTED: my trace confirms it. Under each mutant, the first reconcile's outcome is unchanged: for `notacted503` the first stamp is still T0 and the reconcile is at the whole age; `cancel` asserts with IsAssignableFrom, which prints a different message. So the only assertion that can fail on a null error with `IsType` is the young one at :510.
  - NOT tested: a Debug run with line numbers.
  - HOW: reading only. No action needed.

Blocker 0, Major 0, Minor 0, Info 2.

GATE B2716-X306: GO WITH FINDINGS
