# VERDICT B2468: G2 review of OXPd seat X186 (SharePoint upload reconcile), round 1 of 2

Head `535161e8816432df3d21c6e714c753e8777661a3`, one commit on main `bdd6983984ba7f8fc9a8e3820f5e69e3202f1d00` (GitHub compare: ahead 1, behind 0, merge base = main = bdd69839; 4 files: README.md +22/-1, SharePointFiles.cs +153/-3, StoredLookup.cs +44, ReconcileTests.cs +468). Author and committer address equal (one address, the repo's). Read: every changed file whole at the head (raw by `gh api -X GET`), BASE `SharePointFiles.cs` diffed, `GraphClient.cs` upload loop at the head, the kit, the seat's STATUS (as a claim), hosted job logs. No PR exists for this head yet (open PRs 127, 128 are other heads); CodeQL therefore not yet seen.

## Answers to the kit's G2 questions
1. Second session without a find that said Absent: NO path. `UploadReconciledAsync` (`SharePointFiles.cs:~172-207`) reaches the only second session (`UploadAsync`) after `found.State == Absent`; Stored and Differs return; a failing find propagates (no catch around it).
2. Another size, folder or unreadable answer adopted: NO. Find adopts only `Kind == File && Size == length`; `ReadStored` null is `MalformedItem` and leaves.
3. Find failure read as absent: NO. The one filter is `HttpStatus` and `NotFound`; everything else leaves (UR05: transport, 500, 403).
4. More than one find or two sessions: NO. Straight-line code: one find, one `UploadAsync`, whose failure is outside any catch.
5. Session-call failure, refused argument, cancellation make a find: NO. `CheckUpload` and `OpenSessionAsync` sit outside the try; the two catches are `GraphCallException` and `SharePointException` only (an `OperationCanceledException` is neither; the Graph layer rethrows caller cancellation as a cancellation, `GraphClient.cs:540,560,606`).
6. `UploadAsync` unchanged: the diff shows it only delegating to the extracted helpers; request path and body are the same expression (`ItemPath(...) + ":/createUploadSession"` equals BASE's concatenation); checks moved verbatim to `CheckUpload`. Landed cells S03, S10, S11, S14 and all others green hosted (below).
7. `StoredLookup` text free of ids: yes (`StoredLookup[<state>]`; UR09).
8. Mutants real: read, not run (see NOT RUN). The seven rows each name one edit that the cells' arrangement would see (mNoReconcile/mResendWithoutFind via UR02/UR03; mAdoptAnySize via UR04 `size`; mFindErrorAsAbsent via UR05; mSecondRetry via UR03 `again`; mReconcileSessionFailure via UR08 `sessionlost`; mLookupShowsItem via UR09).

## Hosted run at the head (read from the job logs by GET, `--allow-escape-sequences`)
Run 46809413024, `push`, attempt 1, head_sha equals the head; jobs linux, windows, rules, secret-scan all `success` attempt 1 (also 4 of 4 check-runs success). linux: `total: 4052`, `failed: 0`, `skipped: 4`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (40 files)`. windows: `total: 4052`, `failed: 0`, `skipped: 21`, `GUARD: clean (41 files)`. rules: `Ran 121 tests`, `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (982 files)`. secret-scan: `found under a neutral name 25 of 25`. Arithmetic: main's own push-run totals are not re-read here; 4052 = S2's 4021 + 6 (the Server commit that moved main, 6 cases) + 25 new cases, matching the seat's own derivation.

## Findings
### F1 [Minor] A definite piece refusal is treated as unknown, so a same-size file another party stored can be adopted
- FOUND: Q3 default makes ANY `GraphCallException` of the pieces trigger the find (`:181`). A 409 (name taken at completion), 400, 403 or 413 on a piece is a definite "not stored by this call", yet if a file of exactly the length sent sits at the name it is returned as `Stored` and adopted as this upload's. The size is the only check (README Limits state it). The cells put the name-taken refusal only at the session POST (UR08 `taken`, which makes no find); nothing scripts a piece-time 409 with a held same-size file. Where real Graph checks `conflictBehavior: fail` (at session creation or at the final piece) is UNMEASURED.
- TESTED: source reading of every path at the head; NOT run (no build, no cell), NOT tested against Graph.
- HOW: `/usr/bin/grep -n -E '\bcatch\b'` on the head `SharePointFiles.cs` prints 138, 181, 186, 406, 410, 425 (positive control: the same scan at BASE prints 3 lines, the BASE catches); the 181 catch has no `when` filter; `LibraryRig` (`ReconcileTests.cs`) returns 409 only in the `Method == Post && host == GraphHost` branch (negative control: no `PutAnswer` member answers 409).
- Why Minor: the adoption is named in the README Limits, the product owner-level default Q3 chose it, and no caller exists. Before a caller is wired, either filter the catch to the unknown kinds (Timeout, Transport, UploadSessionGone, Throttled, 5xx HttpStatus) or add a cell.

### F2 [Minor] The stale-absent window (the B2467 F1 shape) fails closed here, but is faked away and unmeasured
- FOUND: if Graph's read right after a lost final answer still says 404, the module opens a second session; with conflict rule `fail` the second session then meets the stored file and the call throws (a 409 in the fake) although the file is stored. No duplicate follows IF `fail` is honored (UNMEASURED); the caller sees a failure for a stored file, and the next reconciled call adopts it. The fake's find reflects `_held` instantly (`LibraryRig.Answer`, `FindAnswer.Library`), so no cell shows a stale 404. The README states this in Limits ("A read right after a lost answer may not yet show the stored file (UNMEASURED) ... no second file is made") and its "no second file" is the fake's assumption.
- TESTED: source and README reading; NOT run; no tenant call.
- HOW: `/usr/bin/grep -n -F 'may not yet show' README.md` at the head (found in Limits; control: the 'session the lost try left open' sentence beside it found).
- Contrast with B2467 F1: that lane sends a second message (irreversible), this one at worst throws with the file stored; hence Minor, not Major.

### F3 [Info] UR01 is a pin of landed behaviour, not a test of this change
UR01 passes at BASE by construction (the kit says so, Q4). It pins that `UploadAsync` returns the item before any column write and the `ListItemKey` is reusable; it does not exercise the reconcile. It protects against a later refactor only. A failed PATCH of a column write that itself has an unknown result (503 `NotResent`) is outside the frame (kit item iii).

### F4 [Info] What the tests fake, and what is UNMEASURED against SharePoint
Faked (cell assumptions): createUploadSession answers 409 when a file is held, else an address; a PUT can store then fail (transport, 404, unreadable 201); the status read GET answers 404; `GET .../root:/{name}` and `.../items/{id}:/{name}` answer 200 with the held file or 404, instantly consistent; a stored item from the find carries the same `eTag` shape as the upload's final answer (so `ListItemKey` is derived the same way: `ReadItem` reads it from the eTag only, `SharePointBrowser.cs:272-335`). UNMEASURED: all of it, in particular the path-addressed read's shape and eTag, 404-only-for-absent, find visibility after a lost answer, where `fail` is enforced, whether a half-uploaded session ever shows as an item (the module assumes not; a `Stored` needs exact size, so a short item is `Differs` and never counted done). The README names the first four.

### F5 [Info] Hygiene
Over the head's four files: B-number/seat-id pattern 0 hits (control `a_B2435_b` counts 1); 64-hex literals 0; host-shaped strings only under `example.test` (the scan printed no other host); `Task.Delay` pattern with an unescaped dot matched `ValueTask DelayAsync` in the test's `NoWait` (a false positive of the dot; no `Task.Delay`, `Thread.Sleep`, `ILogger` or `Console.Write` call); catch count 6 as the kit predicts. Commit message carries the required co-author line only.

## NOT RUN
No local build, test or mutant run (no `heavy.py` job taken; the machine is loaded); the seat's mutant results are its claim, read as such. No Graph, tenant, Azure or device call. CodeQL not seen (no PR for the head yet). No second reader of the 468-line test file beyond UR01-UR09 and the rig, read whole.

## Landing conditions
Open the PR from the head, wait for its CodeQL and checks, then squash-land pinned to the head sha (landing rule `CLAUDE.md:82`, RELAYED by the kit). Carry F1 and F2 into the records pass; no caller may use `UploadReconciledAsync` before F1 is fixed or accepted by the product owner and F2 is measured.

GATE B2468: GO WITH FINDINGS @ 535161e
