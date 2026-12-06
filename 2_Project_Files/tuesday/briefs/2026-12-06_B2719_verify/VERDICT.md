# VERDICT B2719: G1 gate of `b2714b/x305-up-settings` at 4a3ef950 (lane OXHR2 PART B2a, kit B2714B, round 1 of 2)

Reviewer: read-only Opus 5.5 gate, G1 class. Clocks were printed by `date`: start `Sun  6 Dec 2026 14:25:09 AEDT`, evidence hashed `14:28:56 AEDT`.
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s453/g2719/`. It holds `head.tgz` and `base.tgz` (GET tarballs; `certificates`, `.key` and `.pem` names were excluded on extraction, and 0 such names are in the head listing of 1392 entries), `head/` and `base/` extracted, `full.diff` (`diff -ruN base head`, 965 lines, sha256 `572c4b06...`) and the four hosted job logs `job-<id>.log`.
Read whole: the commission, kit B2714B (lines 1-257), the seat's STATUS (lines 1-267), C-326, and the diff c1226a92..4a3ef950 (all 965 lines, Read tool).

## Re-measured (gh api -X GET, the project's GH_CONFIG_DIR)
- Branch ref = `4a3ef9502348c7d6445b73060ec2e3ce60411ddf`. `main` = `c1226a92...`, one parent `e373a5ee`.
- compare c1226a92...4a3ef950: ahead 1, behind 0, 8 files. The +/- counts per file equal the commission's: UP README +11 -8, UniversalPrintPaths.cs +2 -1, Panel README +4 -3, PanelAutoRelease.cs added +109, UniversalPrintRoutes.cs +211 -1, Server README +43 -9, ServerHost.cs +5, cell file +386. ONE commit, parent c1226a92. Author and committer are both the project's datasec.com.au address.
- The local tarball diff lists the same 8 files and nothing else (`grep -c '^diff '` = 8).
- Check-runs at head: linux, windows, secret-scan and rules, each `completed success`, all in run 47602375226. Open pull requests: 0.
- The 7 BASE sha256 values at c1226a92 equal THE FILES' BASE column (including the two PREDICTED rows, `46d5dad1...` and `8005921f...`). The 4 AFTER sha256 values of the text files equal THE FILES' AFTER column (`82ca4b47`, `9878f427`, `fee0014c`, `2c0e9719`). PanelAutoRelease.cs is absent at base.

## Hosted run (re-measured from the job logs by GET, `--allow-escape-sequences`, ANSI stripped)
Run 47602375226 is `ci`, a push run, attempt 1, success.
- linux: `total: 5301` x2, `failed: 0`, `skipped: 4`, `GUARD: clean (48 files)`, `GUARD: clean (46 files; edition oxpd1)`.
- windows: `total: 5301` x2, `failed: 0`, `skipped: 21`, `GUARD: clean (49 files)`, `GUARD: clean (47 files; edition oxpd1)`.
- rules: `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1135 files)`.
- secret-scan: `no leaks found` x3 (git, dir and one more). Its `leaks found: 1` and `leaks found: 25` lines are the job's PLANTED-CONTROL steps (log lines 400-401 and 510-511), so the controls fired.
- CELL-WATCH lines: 0 in any of the four logs.
- Arithmetic: 5261 (c1226a92's push run, per the seat; S2's 5259 plus the 2 cells of PR 215) + 40 = 5301. Rules: 1134 + 1 = 1135.
- **CodeQL runs on the pull request.** No PR exists yet, so it has NOT run at this head. Tuesday must read its result on the PR before landing.

## The rebase question (was anything the mutant run proved changed?)
No. The seat's clone, read only with `git --no-optional-locks`, gave three results:
1. `diff --name-only 9f2e5c1e 4a3ef950` (pre-rebase vs head) lists ONE path, `tests/Datasec.Suite.Mailflow.Tests/ReconcileTests.cs`. That is PR 215's file, in another test project.
2. `git patch-id --stable` gives `a88951b4...` for BOTH commits, so the patch is identical.
3. Each MUTANT `applied:` line in `s6-mutants.out` names the product file's pre-mutant sha256, and each equals the blob at 4a3ef950:
   - UniversalPrintRoutes.cs `b341240b...`
   - PanelAutoRelease.cs `e0cd9fb5...`
   - ServerHost.cs `81bb2a84...`

`e373a5ee..c1226a92` = `M tests/Datasec.Suite.Mailflow.Tests/ReconcileTests.cs` only. The mutant proofs therefore hold on the head as pushed.

## THE G1 BRIEF, question by question (kit line 195)

| Question | Answer | Where |
|---|---|---|
| A change without the key | Refused 403 NotAllowed before anything else of the form is judged (key -> auto -> policy -> read -> write -> 303). `KeyMatches` is `FixedTimeEquals` and null-safe. | UniversalPrintRoutes.cs:384; UP29 nokey/wrongkey; mSaveNoKey MATCH |
| A value outside on/off | `OnOff` is an ordinal switch on exactly `on`/`off`. `One` gives null when the field is absent or given twice. All of these are 400 General. | :390, :439-444; UP29 noauto/twoauto/badauto/upper; mSaveLooseAuto MATCH |
| A change under a fixed policy | 403 NotAllowed, with the policy read again on the post. | :397-402 (check :398); UP26; mSaveNoPolicy MATCH |
| A fixed policy whose page reads the store or offers a change | GET Settings renders `AutoReleaseView(rule==FixedOn, true)` with no store read. `AutoReleasePage` draws no change link when `SetByPolicy` (AutoReleasePage.cs, `change` = empty). GET AutoRelease under a fixed policy is 403 with no read. | UP26 (ReadCalls 0); mFixedReadsStore, mConfirmFixedDraws MATCH |
| A refused post that reads or writes | Every refusal returns before `ReadOnAsync`. | UP29 and UP33 (ReadCalls 0, Writes empty); UP26 |
| A write when the value is unchanged | Write only when `held != turnOn`. | :411; UP30; mSaveNoRead MATCH |
| A failed read drawn as a page | `ReadOnAsync` maps `PanelAutoReleaseException` to null, which becomes 503 TryLater. A device abort gets no page. | UP31 (four rows), UP32; mReadFailOn MATCH |
| A request value reaching the store other than on/off | The store gets only `(session, bool, RequestAborted)`. No query is read by the new routes: the file's only `Query[` is landed line 81 `page`. The only form fields read are `key` and `auto` (:384, :390). | R4/R6 grep below |
| Policy read without its case / a bad value not refusing the build / a refusal printing the value | Ordinal `Is`. Any other value throws `SuiteHostException(InvalidOptions, Key)`. The registration in ServerHost.cs:139 runs at build, outside every `#if` (the `#if` blocks are 2-5, 14-16, 52-55, 90-100 and 192-195). | UP34, UP35 (message holds the key, not the value), UP36; mPolicyCaseless, mPolicyUnknownUsers, mHostNoPolicyRead MATCH |
| A public member | 0 added `public`/`protected` lines in src .cs. Control: the same pattern over the added test lines counts 14. Every type in PanelAutoRelease.cs is `internal`, the exception's ctor is internal, and the explicit interface members carry no modifier. | R2 grep |
| A call to a service other than IPanelHeldJobs and IPanelAutoRelease | R1 names (`IPanelPrinter`, `PrintJobSender`, `SendReconciledAsync`, `JobSpool`, `ScanReceiver`, `GraphClient`, `HttpClient`, `Datasec.Suite.UniversalPrint`) are 0 in both UniversalPrintRoutes.cs and PanelAutoRelease.cs (`grep -i -c -F`). Control over PanelRoutes.cs: IPanelPrinter 1, JobSpool 3, ScanReceiver 3. | R1 grep |
| **Item 11: who else can call this with a value they choose** | Confirmed by reading. Any HTTPS client of the panel port that holds a live panel cookie (`Secure; HttpOnly; SameSite=Strict`, PanelRoutes.cs:58) AND that session's form key can POST. Plain HTTP is 403 with no body (`NotHttps`, UP33). The only value taken is `auto` from the closed list on/off, and it changes only the caller's own session's setting: the store is keyed by `PanelSession`, never by a user id or a request value. The policy comes from the operator's configuration, never from a request. Under a fixed policy no caller can change anything. The cost per POST is bounded: one form read (413 over the bound), ONE store read and at most ONE write. | |
| The hosted run | PASS, re-measured above. | |
| CodeQL | Runs on the PR. NOT run yet (no PR). | |

The twelve MUTANT lines were read in `.tools/b2714b-x305/logs/s6-mutants.out`: `MUTANTS: 12 of 12 MATCH, 12 of 12 undone equal`. Every OLD/NEW row in `gate/mutants_x305.json` edits a product file under `src/Datasec.Suite.Server/`, never a test, and each edit realises its kit property. The compile pass (`s4-compile-pass.out`) has 12 `equal True` lines and 12 `rc 0` lines, and 0 lines matching `: rc [1-9]`. The 13th build is `s4-build1`, which is in STATUS.

## Kam's words (C-326) against the change
- Q1 a: a user who never chose reads On. Built: `stored ?? true` (one site), proved by UP25 and mUnsetOff.
- Q2 a, "either of the 3 options. Definition occurs at deployment": built as ONE deployment key `Suite:UniversalPrint:AutoRelease` = users/on/off, read at build, with users as the default. This is Tuesday's reading (S4 Q-B2), and it is recorded as Tuesday's, not his.
- Q3, Q4 and Q5 are NOT built: no sign-in behaviour, no timers, no Q3 screen. The added texts say so ("No sign-in releases a job by the setting yet"). The UP README's line "as chosen for this product on 2026-12-06 (On for a user who never chose; after the release, Workpath's screen)" matches C-326's Q1 a and Q3 a and names no person.
- Nothing beyond the ask: 3 routes, 1 added file, no Panel `.cs` change beyond the frozen T01 summary line, and no STOP path touched (8 paths only).

## Findings

### F1 (Info): the kit's Server README count `+ 39` is the kit's slip, not a change defect
- FOUND: the kit, line 160, says that `grep -c '^[-+][^-+]'` gives `+` 39 and `-` 9. At head the same pattern gives `+` 36 and `-` 9. The drafter's own `s451/d2714b/svreadme_B.diff` also gives `+` 36 and `-` 9.
- The pattern drops the 3 added README bullet lines that begin `+- `, and 36 + 3 = 39. The counts are `^\+- ` = 3 and blank `+` lines = 4, which matches the 43 of numstat.
- The AFTER hash `fee0014c...` equals THE FILES' row.
- TESTED: both counts, on my diff and on the drafter's file. NOT TESTED: which command the drafter actually used to get 39.
- HOW: awk-restricted `grep -c -E` over `full.diff`. The positive control is the 36/9 reproduction on the drafter's diff.

### F2 (Info): "40 rows from `-list tests`" cannot be read from the list, but the 40 holds
- FOUND: the seat is right that xunit lists one line per method. The added source has 9 `[Theory(`, 3 `[Fact(` and 37 `[InlineData` lines (indented), with 0 `[InlineData` in column 1, giving 37 + 3 = 40.
- The labels UP25-UP36 occur 12 times. Control: UP01-UP24 occur 24 times in the head file.
- The hosted delta is 5301 - 5261 = 40.
- TESTED: counts over the added lines. HOW: `grep -c -E` over the cell file's `+` lines in `full.diff`.

### F3 (Info): one frozen text line omits the confirmation from the TryLater list
- FOUND: Server README T07 (head line 18) says "the settings page and its change answer TryLater". The confirmation also answers 503 TryLater while users choose. T09 (head line 452), the class summary and UP32 all say "the settings page, the confirmation and the change".
- The line is incomplete rather than false. It is frozen drafter text, so records or a later lane can reword it.
- TESTED: by reading. NOT TESTED: nothing else.

### F4 (Info): branches with no new cell
These are untested by the new cells:
- the 413 over-bound form on the save;
- the cancellation (device gave up) branches of the read and the write;
- the confirmation with a stored true;
- an invalid `auto` under a fixed policy, which is 400 because D4 orders `auto` before the policy.

Each copies a landed pattern (ReleaseAsync :146-150, HeldAsync's catch) or follows directly from the D4 order, and the kit's THE CELLS does not ask for any of them. A non-`PanelAutoReleaseException` failure of a future real store would surface as the host's 500, as the landed held-jobs routes do. That belongs to the wiring lane.
- TESTED: by reading the code and the 40 cells. NOT TESTED: no mutant of mine was run.

### F5 (Info): local build and tests NOT RUN by this gate; CodeQL pending
- Both heavy slots were free at 14:27:36: `heavy-slots` = `2\n` (od -c), and `ls wave1-heavy.lock.d*` found none (zsh "no matches found").
- I chose not to build. `heavy.py` takes its lock by `mkdir` under `<project>/.tools` and restores from the project's own package cache. Both are writes in a project folder, which the commission's hard limits forbid.
- The head was proved instead by the hosted run (both legs total 5301, failed 0) and by the seat's local runs (764/764, solution 5301, failed 0, RELAYED).
- CodeQL runs on the PR, so Tuesday reads its result before landing.

### F6 (Info, process; RELAYED from STATUS DEVIATIONS 4 and NOT RUN)
- The seat ran two `cd` commands (STATUS DEVIATION 4). Neither changed any state, and they are no defect of the change.
- After the rebase the seat did not re-run `unittest` or `repo_rules.py` locally. The hosted rules job at head covers both: `Ran 162 tests`, `RULES: clean (1135 files)`.

No Blocker, no Major, no Minor.

Counts: Blocker 0, Major 0, Minor 0, Info 6.

GATE B2719-X305: GO WITH FINDINGS
