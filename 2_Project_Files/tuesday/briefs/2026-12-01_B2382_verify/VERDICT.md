GATE B2382: GO WITH FINDINGS @ ca3e652

# Gate B2382 (G1, read-only): lane X160 (round 2 of N7a), head ca3e65229bbc3fc2eaf2da7fdce6368bc9231107, PR 105 into main c4dff40f

Written 2026-12-01 04:32 AEDT. No build, no run of tests, no write outside this folder. GitHub reads were GET only.

## What was read (MEASURED unless marked)
- The kit (426 lines, stamp: Q-C2 = NO), ANSWER-1, ANSWER-2, the STATUS (355 lines, last line `READY B2377-X160: ca3e6522...`), gate B2373's VERDICT (F1 to F5), and PR 102's CodeQL check run 141918589181. That run concluded `failure` with "1 new alert including 1 high severity security vulnerability". Its one annotation is `PanelRoutes.cs:297` "This condition guards a sensitive action, but a user-provided value controls it."
- The diff `56bfaefb..ca3e6522` read whole: 1523 lines, saved in `full.diff`, 13 files, +876 and -99.
  - GitHub `compare/56bfaefb...ca3e6522`: ahead 1, behind 0, 13 files. All 13 blob ids equal the lane clone's `ls-tree` (13 EQ, 0 DIFF; `gh/compare_files.txt`).
  - `SignInRoutes.cs`, `.github/**`, the csproj and the lock files are not in the diff.
- What main added after BASE: `compare/56bfaefb...c4dff40f` lists 6 commits. None touches a `Datasec.Suite.Server` path, a lock file, the props or the slnx.
- From the lane's logs: the red-first server exe log, `mutants.out` and the rows file (sha256 `03474a1a...0c7d`, equal to STATUS), the green and after logs, the stress A/B/C logs, and the hosted linux job log. I also fetched that job log from GitHub myself (`gh/job142034191539.log`, 78787 bytes).
- PR 105's checks on ca3e6522, read 04:31:33 AEDT: CodeQL `success` "No new alerts in code changed by this pull request" with 0 annotations. Analyze (csharp/python/actions) `success`. linux, windows, rules and secret-scan `success`.
  - The merge-ref linux job 142040175915 logged `total: 3746` twice, `failed: 0` and `GUARD: clean (34 files)` (`gh/job142040175915.log`).

## Answers to THE QUESTIONS
1. **Does any panel page answer after a broker refusal?** No, except the sign-out POST, which the design allows.
   - Every mapped panel route was read (ServerHost.cs:106-117). Apps, browse, scan page, scan POST, print GET and POST, and the sign-out ask all go through `LiveSessionAsync`.
   - A `TokenBrokerException` or `ArgumentException` from `LiveSessionAsync` runs `EndSession`, which does RemoveSession, then CloseScan for each removed scan, then Drop, then WipeSession. The route then answers 403 SignInAgain.
   - The sign-out POST takes `SessionOf` on purpose (D-F1) and still needs the form key. The entry and the two assets need no session.
   - P23's 7 rows were RED at BASE and are green at the head. The mutants mPagesNoBrokerCheck, mScanPostOldLookup, mRefusalKeepsSession and mEndKeepsJobs each MATCH.
2. **Does any path out leave a scan record or a spool job?** Every path the kit names cleans up:
   - `ReceiveAsync` has one `finally` that does Remove, CloseScan and WipeJob unless `keep` is set. `keep` is set only for JobBusy, or for JobNotFound while `JobLives`.
   - The other paths out: a start refusal and a TryOpen miss both Abandon; the window Prune Abandons; sign-out and a broker refusal go through EndSession.
   - Three residues remain by reading (F2 and F3 below). All are low.
3. **Does D-C1 remove the flow rather than hide it?** It removes it.
   - `IsAuthenticationContextId(uiContext)` now runs on every request. The value the client controls only picks its argument (`contexts.Count == 1 ? contexts[0] : null`), so no client-controlled condition guards the call.
   - Nothing hides it: no rename, no wrapper, no suppression and no CodeQL configuration. `codeql`, `lgtm`, `SuppressMessage` and `user-controlled` each appear on 0 diff lines, and `.github` is not in the diff.
   - Behaviour is unchanged: `IsNonce(null)` returns false (`s is not null && ...`), and P12 is green.
   - The hosted CodeQL check of PR 105 concluded **success** with no annotation.
4. **Can the CELL-WATCH line carry a request, header, secret or path value?** No, by reading.
   - `LineOf` writes only the cell's display name, a phase name, an age, the type name of the sync context, pool counts, and thread state letters and names from `/proc/self/task`.
   - Every `BoundedAsync` and `RawBound.RunAsync` caller passes a literal (`start`, `stop`, `probe`, `HostRig.RawPostAsync`, `RawHttp.SendAsync`).
   - Theory display names hold only synthetic InlineData labels or configuration-key names. No product code names a thread from a value.
5. **Did the stress run's lines name a phase? Is the H11 red outside this lane's change?**
   - The stress runs printed 0 CELL-WATCH lines: A had 30 runs, B 15 runs, C 200 rounds, with 0 timeouts. The positive control is the hosted linux log, where the same count finds 1 line. So the stress run named no phase, because nothing reproduced.
   - The hosted push-run line (verified in my own fetch, log line 517) names `H11 | step start | sync | 45 s`, with context none, 11 pool threads and 0 pending, and `.NET File Watch x26` and `Console logger x26`.
   - H11 calls `HostRig.StartAsync()` with no `beforeStart`, so the stall is in the synchronous part of `app.StartAsync`.
   - By the diff the red is outside this lane: on that path the lane only adds the phase `using`/`Dispose` lines. Those lines take a short lock, and a phase that is entered cannot block its own step. H11 and the start code are unchanged.
   - The same hang family predates this lane (S12 on PR 99, S21 on PR 104). PR 105's own merge-ref linux run is green.
6. **Red-first and mutants:**
   - Red first: 196 cases with 12 failed. P23 ×7, P24, P25 wiped, P26, P28 abovedeclared and P28 aboveundeclared are red, with the Actual values STATUS gives. Every row predicted GREEN is green, and P28 `at` is green.
   - Mutants: `MUTANTS: 17 of 17 MATCH, 17 of 17 undone equal`, with 17 MUTANT rows. Every row's OLD text occurs exactly once in its file at the head (my count).
   - Green: the server exe 198/0 and the solution 3614/0.

## Findings (ranked; none blocks landing)
### F1 (LOW-MEDIUM, before N7b): a window between the live-session check and opening the scan
- **FOUND:** `ScanAsync` checks the broker in `LiveSessionAsync`, then reads the form and resolves the folder, then runs `OpenScan` and `TryOpen` and calls the starter.
  - If a parallel request's broker refusal or a sign-out runs `EndSession` inside that window, the scan POST still opens a job and a `PanelScans` entry for a dropped session and calls the starter.
  - Today the starter refuses every start, so the scan and job are abandoned. With a real starter in N7b, a device scan could start just after the session ended.
  - The upload then re-asks the broker and wipes, or Prune wipes the job at 30 minutes.
- **TESTED:** by reading only; no cell covers it.
- **HOW:** in N7b, have `TryOpen` refuse a session that `PanelSessions` no longer holds, or re-check just before `StartAsync`.

### F2 (LOW): a never-posted scan is pruned only by a later scan POST
- **FOUND:** `Prune` runs only inside `ScanAsync`. If no scan POST follows on the host, a stale entry and its empty job folder stay until the spool touches the job or the host restarts.
  - An idle-dropped panel session (330 s sweep in `PanelSessions`) does not run `EndSession`, so its open scan waits for the same Prune.
  - The README Limits name the 30-minute hold, but not the "no later scan POST" case.
- **TESTED:** by reading; P26 covers the case where a later scan POST does come.
- **HOW:** accept and name it in the README, or prune on a timer or in the receiver route as well.

### F3 (INFO): two early 413 returns in `ReceiveAsync` sit outside the `finally`
- **FOUND:** the declared-length 413 (D-F5 a, deliberate under Q-F5) and the `IsReadOnly` 413 inherited from BASE both return before the `try`, so the scan and job are kept. Nothing is read and no secret has been checked.
  - The `IsReadOnly` branch is reached by no cell.
- **TESTED:** reading.
- **HOW:** none needed now. Record it as intended alongside D-F2 (e)'s "every other path" wording.

### F4 (INFO): the merged-tree total differs from the kit's prediction
- **FOUND:** PR 105's linux run logged `total: 3746`, where the kit predicted 3723. The prediction was made against main dc916df6. Main is now c4dff40f, two commits later (Adapters.Oxpd1 and panel-app cells only).
- **TESTED:** compare file list plus the job log.
- **HOW:** none. Read the landing against the green run, not the old prediction.

## FOR-RECORDS
This round replaces the earlier panel pull request and lands the host's panel routes.
- The code-scanning alert on the scan POST's UI-context check is fixed in code: the check now runs on every request, with no client-controlled branch around it. Nothing was renamed, suppressed or configured, and the hosted CodeQL check of the new pull request reports no new alerts.
- Every panel page but the entry, the assets and the sign-out POST re-asks the token broker. A refusal answers 403 and ends the panel session, which closes its open scan and wipes every spool job of the session.
- An open scan is forgotten, closed and wiped on every way out of the receiver except a busy job or a wrong secret while the job lives. A scan never posted is pruned at the receiver's 30-minute window on the host's clock.
- A declared upload over the per-job cap is 413 before any byte is read. An undeclared over-cap body is 413 and wiped.
- The Server tests now print a CELL-WATCH line naming the phase of a cell stuck past its bound. On its first hosted recurrence it named the synchronous part of a host start, in a landed cell outside this change.
- Hosted CI on the merged tree passed on both legs (3746 tests, release guard 34 and 35 files).
- Owed: the hosted start-step hang's cause; a re-check of the session at the scan start once a real device starter is wired; the two sign-in alerts dismissed earlier on the product owner's ruling.
