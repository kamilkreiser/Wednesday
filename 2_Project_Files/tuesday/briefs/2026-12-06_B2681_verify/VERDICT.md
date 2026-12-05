# B2681 G2 gate of OXPd_2 pull request 204 (seat X288, kit B2680A, lane OXP2, owed 350): round 1 of 2

Reviewer: read-only Opus gate. Read at 2026-12-05 18:23 to 18:25 UTC (2026-12-06 05:23 to 05:25 AEDT).
Head `1c35c8b9748850a082252f0c71f76016302931d9`, one parent `f00bb7f2a674b3c7d90910c55e690ce0af5fe84a`, branch `b2680a/x288-up-release-reader-case-row`.
I ran no build and no test. The clone was used only with `git --no-optional-locks` (rev-parse, log, diff, show, grep). GitHub was read only with `gh api -X GET`.

Evidence files in this folder: `e1_diff_clone.patch`, `e1_compare.json`, `e4_pr204.json`, `e4_checkruns.tsv`, `e4_checkruns_2.tsv`, `e4_codeql.json`, `e4_runs.tsv`, `e4_run47552374040.tsv`, `e5_main.txt`, `e5_open_prs.tsv`. Scratch copies of the files I read are in `fleet/state/s438/g2681/`.

## Source 1: the diff, from the clone and from GitHub
- The clone gives `f00bb7f2..1c35c8b9`: 1 file, `M tests/Datasec.Suite.Panel.UniversalPrint.Tests/UniversalPrintPageTests.cs`, +5 -1. One added row, `[InlineData("J1 j1", "", "J1 j1")]` at :418. U37's one-line summary (:406) becomes a four-line summary (:406-:409).
- GitHub `compare/f00bb7f2...1c35c8b9` gives: status ahead, ahead_by 1, behind_by 0, 1 commit, the same file, +5 -1. I compared the hunk bodies with `diff` and they are identical. The only difference is the context text after `@@` in the two hunk headers: git prints `public sealed class UniversalPrintPageTests` and GitHub prints `public void U36_...`. That is how each tool picks a function name, not a content difference (Info I1).
- Cell equality: `diff` of the base file against the head file prints only the summary change (406c406,409) and the one added row (414a418). Every other cell is byte-equal.
- File hashes: head `de3a9460...` matches the kit's AFTER hash, and base `a025e3f6...` matches the kit's BASE hash. `src` did not change between base and head: `git diff --stat f00bb7f2 1c35c8b9 -- src` printed 0 lines.
- Main and the sibling seat: `commits/main` returns `f00bb7f2`, so main has not moved. The only open pull request is 204 (`e5_open_prs.tsv`). X289 (lane OXM) has no pull request open yet, so nothing has landed that touches this file or `src/Datasec.Suite.Panel/Apps/UniversalPrint/**`.

## Q1: do the row and the summary say what HeldJobsPage.cs builds?
Yes.
- The reader builds its set at `HeldJobsPage.cs:100` as `HashSet<string> seen = new(StringComparer.Ordinal);`. At `:104`, `!seen.Add(pick)` returns null when a tick repeats.
- Under that ordinal set, `J1` and `j1` are two different members, so both are released in the order posted. The row asserts `NotNull` and then `["J1","j1"]`.
- The new summary says: "two ticked handles that differ in case only are two jobs (the reader's match is ordinal)". The code and the cell both show this.
- The rest of the summary is the old sentence, unchanged in meaning.
- The reader's own doc comment already says "a job ticked twice (ordinal)" at `:76`-`:77`. The test summary is consistent with it.
- The summary claims nothing the code or the cell does not show. See Info I4 for the precise reach of "ordinal".

## Q2: is the row non-vacuous?
Yes.
- **The mutant.** `mFoldTicks` (`gate/mutants_x288.json`) replaces `HashSet<string> seen = new(StringComparer.Ordinal);` (51 bytes) with `...OrdinalIgnoreCase);` (61 bytes).
  - I applied the same replace in-process to the head blob. Before: sha256 `db5e4b1c...`. After: `3fb932ef...`. Only line 100 changes. Both hashes equal the ones the seat printed.
  - The OLD text occurs 1 time in the head file. The NEW text (`OrdinalIgnoreCase`) occurs 0 times.
  - `:29`'s set is named `handles`, so the render's own set is untouched.
- **Red at its assertion, and nothing else red.** In `logs/mt-mFoldTicks.log` there is exactly one `[FAIL]` line: `U37_a_rows_print_releases_its_job_alone(picks: "J1 j1", jobs: "", released: "J1 j1")`. It fails with `Assert.NotNull() Failure: Value is null` at `UniversalPrintPageTests.cs(422,0)`, which is the head's `Assert.NotNull(read)`.
  - The summary line of that log reads `Total: 81, Errors: 0, Failed: 1`.
  - `s5-mutants.out` prints `MUTANT mFoldTicks | up | Total 81 Failed 1 | red UniversalPrintPageTests.U37 | ... MATCH | undone equal True` and `MUTANTS: 1 of 1 MATCH, 1 of 1 undone equal`.
  - The mutant build log `mb-mFoldTicks.log` shows `0 Warning(s)`, `0 Error(s)`. The compile-pass build `s3-mb-mFoldTicks.log` shows the same.
- **The red proof: BASE's cells under the same mutant.** `s4-rpu-up.log` prints `Total: 80, Errors: 0, Failed: 0`. A total of 80 is BASE's case count (`s1-up.log` also printed `Total: 80`), so BASE's test file was the one that ran.
  - `keep-rpu/pre-mFoldTicks/HeldJobsPage.cs.sha256` reads `db5e4b1c...`. The mutant was applied there before `s4-rpu-build`; the gate.log order is s4-rpu-build 05:04:37, then s4-rpu-up 05:04:42.
  - `s4-rpu-build.log` shows `0 Warning(s)`, `0 Error(s)`.
  - The kept AFTER test file `redproof/keep/UniversalPrintPageTests.cs` hashes to `de3a9460...`, which equals the head.
  - Independent count: among BASE's U37 and U38 rows (:406-:436), 0 have a lower-case `j` handle. Positive control: the same regex over the head's rows counts 1.
- **Is `j1` a valid handle?** Yes. `PanelHtml.cs:116` accepts `a`-`z`, `A`-`Z`, `0`-`9`, `_` and `-`. The length bounds are 1 to HandleLimit, and U39 pins 128 as accepted and 129 as refused. `j1` is 2 characters, so the row cannot be refused for another reason. The green run `s4-up.log` (`Total: 81, Failed: 0`) confirms it.

## Q3: does item 350 ask for exactly this?
- `BACKLOG.md:2733`-`:2739` (found with `/usr/bin/grep -n -i '^350\. '` at :2733; control `^349\. ` at :2726, `^351\. ` at :2740).
- Its "Why deferred" (:2736) asks for "a row of U37 ticking J1 and j1, both released, with the case-folding mutant as the row it must turn red". This change delivers exactly that.
- 350 asks for no product change. It says "folding would only refuse more", and the reader stays ordinal. It asks for no second shape: no U38 mixed-case repeat and no README line.
- Parts of 350 this change does not cover:
  - Its own checkbox stays `- [ ]`. Closing the record is the records seat's job after landing (Info I3).
  - U36 already pins the render-side ordinal refusal (:398-:399). That needed no work.

## Q4: hosted runs and check-runs on the head (GET at 18:23:23Z and again at 18:24:18Z)
- **Push run 47552374040** (`ci`, push): completed, success, head_sha `1c35c8b9`.
  - Its jobs `linux`, `rules`, `secret-scan` and `windows` each read completed/success.
  - `s8-hosted3.out` shows: `total: 5155` x2 on both legs; skipped 4/21; `failed: 0`; guards 48/49; `Ran 162`; `UNIT-TEST FLOOR: ran 162, floor 162`; `RULES: clean (1129 files)`; `HOSTED ...: PASS`.
- **All 12 check-runs on the head at 18:24:18Z** (`e4_checkruns_2.tsv`):

| Check | Run | Status | Conclusion |
|---|---|---|---|
| linux | push | completed | success |
| rules | push | completed | success |
| windows | push | completed | success |
| secret-scan | push | completed | success |
| rules | pull_request ci | completed | success |
| secret-scan | pull_request ci | completed | success |
| linux | pull_request ci | in_progress | (none) |
| windows | pull_request ci | in_progress | (none) |
| Analyze (actions) | CodeQL | completed | success |
| Analyze (python) | CodeQL | completed | success |
| Analyze (csharp) | CodeQL | in_progress | (none) |
| CodeQL (github-advanced-security) | CodeQL | completed | **neutral** |

- The CodeQL check's title is "1 configuration not found" (`/language:csharp`). That is the interim state while `Analyze (csharp)` is still running. I did not wait (Info I2).
- The PR is open and not merged. `mergeable_state` is `blocked`, which is consistent with checks still running.
- The PR body's claims match the logs: 80 -> 81, failed 0; only the new row is red under the mutant; BASE stays green under it; 5155 locally twice; hosted PASS.

## Findings
- **I1 (Info).** FOUND: the clone diff and the GitHub compare agree in file, counts and hunk bodies. Only the function-context text in the `@@` headers differs. TESTED: `diff` of the clone's hunks against the compare's `patch`. The only differing lines are the two `@@` headers; the positive control is that those two lines do print as different. NOT TESTED: nothing further needed. HOW: `git --no-optional-locks diff f00bb7f2 1c35c8b9`; `gh api -X GET repos/datasecau/OXPd_2/compare/f00bb7f2...1c35c8b9`.
- **I2 (Info).** FOUND: CodeQL had not finished at the time of reading. Its aggregate check read `neutral` ("1 configuration not found: /language:csharp") while `Analyze (csharp)` was `in_progress`. The PR's own `ci` linux and windows were also `in_progress`. TESTED: two GETs of check-runs 55 s apart. NOT TESTED: the final conclusions. Tuesday must re-read them before landing; the kit says to land once CodeQL is green. HOW: `gh api -X GET repos/datasecau/OXPd_2/commits/1c35c8b9.../check-runs`.
- **I3 (Info).** FOUND: `BACKLOG.md` item 350 stays `- [ ]`. By the kit's design, this PR carries no records change. Closing the record is owed after landing. TESTED: `/usr/bin/grep -n -i '^350\. '` returned :2733 `- [ ]`; controls 349 and 351 are present. HOW: as stated.
- **I4 (Info).** FOUND: the row pins that the reader does not fold case. It cannot tell `Ordinal` apart from another case-sensitive equality over the handle alphabet `[A-Za-z0-9_-]`. The summary's "(the reader's match is ordinal)" is true of the code at :100, and the row proves the case half of it. That is a fair statement, not an over-claim. TESTED: reading only; no second mutant was run. HOW: `HeldJobsPage.cs:100`, `PanelHtml.cs:116`.
- **I5 (Info).** FOUND: outside the frame, as the STATUS says. `ReadRelease` has no caller under `src`. Whether the host's route keeps the posted case is not covered by any cell. TESTED: `git --no-optional-locks grep -n -F 'ReadRelease(' 1c35c8b9 -- '*.cs'` returns 1 hit under `src` (the definition, `HeldJobsPage.cs:80`) and 8 under `tests` (U37 to U39). The definition hit is the positive control. HOW: as stated.

Count: Blocker 0, Major 0, Minor 0, Info 5.

GATE B2681-X288: GO WITH FINDINGS
