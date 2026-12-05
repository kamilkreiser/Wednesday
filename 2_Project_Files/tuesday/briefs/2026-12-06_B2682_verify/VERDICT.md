# VERDICT B2682: G2 gate of OXPd pull request 205 (seat X289, kit B2680B, lane OXM, owed 320 and the TEXT half of 275), round 1 of 2

Reviewer: read-only Opus gate. Head `5b3bc575ec13419a3d6a33272a6916388e4c1b50` (branch `b2680b/x289-mailflow-reconcile-wording-320-275`, one commit, parent `f00bb7f2a674b3c7d90910c55e690ce0af5fe84a`), repo `datasecau/OXPd_2`. Clocks were read with `date` (AEDT), last at 05:33:29 2026-12-06. Round count before this gate: NO GO 0 of 2.

Evidence files in this folder: `diff_clone.patch` (clone diff f00bb7f2..5b3bc575), `compare.json` and `compare_patches.txt` (GitHub compare by GET), `check_runs.json` (05:32:44) and `check_runs_final.json` (05:33:29). Scratch copies of the head files are in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s438/g2682/`.

What I did NOT do: no compile and no test run of my own (I relied on the seat's logs; see Q3 and Q5); no fetch in the clone. I read the hosted job logs by `grep` for their result lines, not whole with the Read tool (about 250 KB). Everything else on the commission's source list I read whole or by the named range with the Read tool.

## Source 1: the diff, two ways
- Clone: `git --no-optional-locks diff --stat f00bb7f2..5b3bc575` gives 2 files, +12 -4 (MailComposer.cs +6 -2, README.md +6 -2).
- GitHub: `gh api -X GET repos/datasecau/OXPd_2/compare/f00bb7f2...5b3bc575` gives `ahead 1 behind 0`, merge base `f00bb7f2`, the same 2 files with the same counts. PR 205 files by GET show the same 2 rows, each `modified`.
- **They agree.** I compared the context, `+` and `-` lines of both patches with `diff`: `IDENTICAL_BODY_LINES`, 40 lines each.

## Main moved during the gate (asked by the commission)
- At about 05:31 `branches/main` was `f00bb7f2`. At 05:32:44 and 05:33:29 it was **`e00d8a19455602b729b325c57d9a17aeb97eac3c`**.
- That commit is PR 204, merged 2026-12-05T18:31:11Z (05:31:11 AEDT), with one parent, `f00bb7f2`.
- `compare/f00bb7f2...e00d8a19` shows 1 file only: `tests/Datasec.Suite.Panel.UniversalPrint.Tests/UniversalPrintPageTests.cs` (+5 -1).
- **PR 204 touches no path or line this change relies on.** It is none of the kit's 12 rebase-STOP paths (THE FILES, MailDraft.cs, MailComposeException.cs, MailSendReconciled.cs, the Mailflow csproj, ReconcileTests.cs, ComposeTests.cs, the Mailflow test csproj, MailflowRoutes.cs, ServerHost.cs, Directory.Build.props). It is not under `src/` either, so the README's census sentence still holds.
- PR 205 is now `diverged` 1/1 from main. GET shows `mergeable: true` and `mergeable_state: blocked` (its pull_request checks are still running; see Q5). Under the kit's SHARED FILES AND MAIN rule, an OXP2 landing is NOT a STOP.

## Q1: does each changed sentence say what its source builds?
Every changed sentence agrees with the code at the head. Line numbers below are at the head; the kit's BASE lines are 4 lower in MailComposer.cs after line 26.
- **E01 and E03 (one send or one delete, plus one reconcile; the reconcile's send goes on the same reference).**
  - Code: `MailDraft.cs:185` `TrySpend`, `:188` `MarkUnknown`, `:191` `TryTakeReconcile`; `MailComposer.cs:124-127` (no unknown send means `DraftSpent` before any request); `:161` `SendSettledAsync(draft, ...)` on the same reference, with no `Spend`; `:266-272` `Spend` throws `DraftSpent`.
  - Cells: C08 (`ComposeTests.cs:207`, a second send or delete is `DraftSpent`, 4 requests seen) and R05 (`ReconcileTests.cs:241`, never-sent, sent and already-reconciled references are each `DraftSpent` with no new request). True.
- **E02, "a reference keeps no time".** `MailDraftRef` holds only `int _spent; int _reconcile;` (`MailDraft.cs:167-168`). Census over `MailComposer.cs` and `MailDraft.cs` at the head for `Task.Delay|TimeProvider|Stopwatch|DateTime|Thread.Sleep|DateTimeOffset|Environment.TickCount`: 0 lines (rc 1). Positive controls: `Interlocked` 2 in `MailDraft.cs`; `DateTime` 7 in `MailReader.cs` and 2 in `MailMessageSummary.cs`. True.
- **E02, "the reconcile reads ONCE and sends as soon as that read finds a draft".** One `GraphRequest(HttpMethod.Get, ... ?$select=isDraft)` at `MailComposer.cs:132`, then `SendSettledAsync` at `:161` with nothing between them. Cell R02 (`ReconcileTests.cs:183`, list at `:192`) pins `POST create, POST send, GET, POST send`. True (see Info I-2 on the layer's own re-send).
- **E02, "No project under `src/` calls `ReconcileSendAsync` yet".**
  - Census: `git grep -n -F 'ReconcileSendAsync(' 5b3bc575 -- src` gives 1 line, the definition `MailComposer.cs:120`.
  - Census: `git grep -n -F ReconcileSendAsync 5b3bc575 -- src ':!src/Datasec.Suite.Mailflow'` gives 0 lines (rc 1).
  - Census: a case-blind `reconcil` over `src/` outside Mailflow finds only other modules' own reconciles (Jobs `SendReconciledAsync`, SharePoint `UploadReconciledAsync`) and the host's "not reconciled here".
  - Positive controls: `ReconcileSendAsync(` gives 22 lines in `tests/.../ReconcileTests.cs`, and `.SendAsync(draft` gives 1 line in `src/` (`MailflowRoutes.cs:253`). True.
- **E02, "the host's new-email send calls `SendAsync` and does not reconcile the draft it keeps".** `MailflowRoutes.cs:253` calls `composer.SendAsync(...)`. The route summary at `:30-31` says "may have been sent (any other end of the send, the kept draft not reconciled here)". The route is mapped at `ServerHost.cs:217`. True.
- **E04 (accepted-but-not-completed may read as a draft and the send is then a second message; nothing here waits or reads twice first; window UNMEASURED; points to README Limits).** It restates `README.md:147-149`. The code agrees: one read, an immediate send. The "Limits" heading exists (`README.md:116`). True. The Microsoft Graph behaviour is marked UNMEASURED and is not claimed.
- **Nothing claims more than the code or a landed cell shows.** The one wording looseness I found is M-1 below.

## Q2: any text still saying one send or one delete without the reconcile?
- No.
- Command: `git grep -n -i -E 'delete at most|one send or one delete|ONE send or ONE delete|send or a delete' 5b3bc575 -- src/Datasec.Suite.Mailflow` covers every `.md` and `.cs` (`///`) file of the module. It gives 5 lines:
  - `README.md:81` and `MailComposer.cs:24`: changed, each now names the reconcile.
  - `MailDraft.cs:161` and `:175`: the `MailDraftRef` summary. `:162-163` there already says "A send of unknown outcome marks it for ONE reconcile". `:175` is `IsSpent`'s own summary, which is about spending only. Both are correct as they stand.
  - `MailComposeException.cs:12`: names the reconcile already.
- The positive control is the same grep at BASE `f00bb7f2`, which gives the two old sentences (`README.md:81` "...at most: a second ask is `DraftSpent`" and `MailComposer.cs:24` "...at most. The body..."). R1 phrases at the head: 0 and 0. At BASE: 1 and 1.
- Across `src/` and `tests/`, `delete at most` matches only the two changed lines.
- The module has one `.md` file only (`ls-tree`: README.md).

## Q3: any code change? Does the cref resolve?
- **No code change.**
  - `git diff -U0 f00bb7f2 5b3bc575 -- '*.cs'`: 8 `+`/`-` lines, every one `///` after the indent (doc-lines 8, non-doc 0).
  - Control: the same awk over a planted `+    int x;` counts non-doc 1.
  - The README is prose only.
- **The new `<see cref="ReconcileSendAsync"/>` resolves.**
  - It sits in class `MailComposer`, whose only member of that name is `public async Task<MailSendReconciled> ReconcileSendAsync(MailDraftRef, IGraphTokenSource, CancellationToken)` (`MailComposer.cs:120`; 1 definition in `src/` by grep).
  - The same cref is already at `:14` at BASE and at the head.
  - The seat's `s3-compile.log` (read whole): `Datasec.Suite.Mailflow -> ...dll`, `Build succeeded.`, `0 Warning(s)`, `0 Error(s)`, with `TreatWarningsAsErrors` on (kit, MEASURED).
  - The kit's own note says no `GenerateDocumentationFile` is set, so the compiler may not check crefs at all. The resolution above is by my reading, not by the compiler.
- NOT TESTED by me: a compile of my own.

## Q4: item 320, item 275, the product owner's question
- **320** (`BACKLOG.md:2498`; control `^319\. ` at `:2490`): the Symptom is "say each reference asks for one send or one delete at most, while the reconcile sends again on the same reference". The Why deferred says "the sentence read as one send or one delete, and one reconcile for each unknown send". E01 and E03 say exactly that, at the item's Where (`README.md:80-81`, `MailComposer.cs:23-24`). **Yes.**
- **275** (`BACKLOG.md:2123`; control `^274\. ` at `:2113`) stays open, correctly.
  - The PR body, the commit message and STATUS FOR RECORDS do not claim to close it (STATUS: "**NOT closed.**").
  - No code changed, so its behaviour half ("measure the window ... or make the code enforce a minimum age or a second read") is untouched.
  - The new text only states what is built ("Nothing in this module enforces that wait"; "nothing here waits or reads twice first"). It does not say a wait will or should be added, and it does not choose between a tenant measure, a minimum age and a second read.
  - It does not pre-empt the product owner's question. The "yet" in "calls ... yet" describes the present state only, and it matches 275's own Symptom ("no caller exists today").
- BACKLOG sha256 `1d5cb87f4308...` equals the kit's.

## Q5: hosted push run and the pull request's check-runs (by GET)
- **Push run 47553286102:** `ci`, event push, head `5b3bc575`, completed, **success**, attempt 1. Jobs: linux, windows, rules and secret-scan, each completed success, attempt 1.
  - `hosted3.out` (read whole) ends `HOSTED 5b3bc575...: PASS`.
  - Linux: `total: 5154` (x2), `failed: 0`, `skipped: 4`, `GUARD: clean (48 files)` and `(46 files; edition oxpd1)`.
  - Windows: `total: 5154` (x2), `failed: 0`, `skipped: 21`, `GUARD: clean (49 files)` and `(47 files; edition oxpd1)`.
  - Rules: `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1129 files)`.
  - Secret-scan: `leaks found: 1` and `leaks found: 25` are the planted controls (rc 1, per hosted3); the real scans print `no leaks found`.
  - I grepped the linux and windows logs case-blind for `error|fail`: every hit is a `pipefail` shell line, `0 Error(s)`, `failed: 0` or a skipped-cell name (the grep's positive control).
  - All of this equals the kit's predictions (total 5154 + 0, rules 1129, unit and floor 162).
- **Check-runs on the head at 05:33:29 AEDT (12):**

| Name | Status | Conclusion | Started (Z) |
|---|---|---|---|
| CodeQL | completed | neutral ("1 configuration not found": `/language:csharp` default setup, because its analysis had not finished) | 18:31:01 |
| Analyze (csharp) | **in_progress** | none | 18:30:31 |
| Analyze (python) | completed | success | 18:30:31 |
| Analyze (actions) | completed | success | 18:30:31 |
| rules (pull_request run 47554114334) | completed | success | 18:30:31 |
| secret-scan (pull_request run) | completed | success | 18:30:31 |
| linux (pull_request run) | **in_progress** | none | 18:30:31 |
| windows (pull_request run) | **in_progress** | none | 18:30:31 |
| secret-scan (push run) | completed | success | 18:22:11 |
| rules (push run) | completed | success | 18:22:11 |
| windows (push run) | completed | success | 18:22:11 |
| linux (push run) | completed | success | 18:22:11 |

- **CodeQL (csharp) and the pull_request run's linux and windows were still running when I read them. I did not wait.** The combined commit status is `pending` with 0 statuses.
- The pull_request run was created at 18:30:28Z, before PR 204 merged at 18:31:11Z, so its merge ref was built on `f00bb7f2`, not on `e00d8a19`.

## Seat evidence (Source 3 and Source 5)
- STATUS (read whole, 160 lines) ends `READY B2680B-X289: 5b3bc575...`.
- Its claims agree with what I re-ran: the AFTER sha256 values, R1 and R2 counts, R4, the FACT 3 census, the commit identity and the compare.
- `s4-mailflow.log` (read whole): `Total: 161, Errors: 0, Failed: 0`. Its "0s" duration in STATUS is the runner's rounding (`Time: 0.078s`).
- `s6-solution.log` (read whole): `Test run summary: Passed!`, `total: 5154`, `failed: 0`, `succeeded: 5150`, `skipped: 4`, and no CELL-WATCH line.
- I accept the seat's deviations D-1 to D-8 as stated. None touches the text under review.

## FINDINGS

### M-1 (Minor): "ONE reconcile after each send of unknown outcome" reads as a cap that cell R04 exceeds
- **FOUND:**
  - New text: `README.md:81` "each reference asks for ... ONE reconcile after each send of unknown outcome (below)", and `MailComposer.cs:24` "and for one reconcile after each send of unknown outcome".
  - Code: a reconcile whose read ends without a definite answer (another Graph failure, a body without a boolean `isDraft`, a cancellation) calls `draft.MarkUnknown()` (`MailComposer.cs:141`, `:146`, `:152`). That re-arms the reference with no new send.
  - Cell R04 (`ReconcileTests.cs:214-236`) pins two `ReconcileSendAsync` calls after ONE unknown send (`SendPosts` 1 before the second reconcile).
  - So, read literally, a reference can take more than one reconcile per send of unknown outcome. The module's model counts an inconclusive read as leaving the send's outcome unknown, and the README's reconcile bullet (`:105-:109`, which "(below)" points to) says "the reference may reconcile again". The module text taken whole is therefore consistent; the new sentence on its own is looser than the code.
  - The wording is what item 320's Why deferred asked for, and the kit froze it (Q-M1, stamped). The same looseness was already in the pre-existing summary sentence `MailComposer.cs:113` "A reference reconciles once for each unknown send".
  - It has no behaviour effect and is not a safety claim: the over-reading errs toward fewer reconciles.
- **TESTED:**
  - Read `MailComposer.cs:120-163` whole and R04 whole.
  - `git grep -n -F 'MarkUnknown' 5b3bc575 -- src/Datasec.Suite.Mailflow/MailComposer.cs` (by Read of the whole file): `:141`, `:146`, `:152` in the reconcile and `:307`, `:314` in the settled send.
  - NOT TESTED: no cell run of my own.
- **HOW:** a whole-file read with the Read tool, plus a cross-read of R04's assertions (`Assert.Equal(1, box.SendPosts)` between the two reconciles, then `SentNow`).
- **Suggested for records only (no change required to land):** a later Mailflow wording pass could read "one reconcile for each unknown outcome (a read that ends without an answer leaves it unknown)".

### I-1 (Info): main moved during the gate (PR 204 landed); disjoint
- **FOUND:** main is `e00d8a19` (PR 204, squash, parent `f00bb7f2`). It changes 1 file, `tests/Datasec.Suite.Panel.UniversalPrint.Tests/UniversalPrintPageTests.cs` (+5 -1). That file is not among the kit's 12 rebase-STOP paths and not under `src/`. PR 205 is `diverged` 1/1, `mergeable: true`.
- **TESTED:**
  - GET `compare/f00bb7f2...e00d8a19` (1 file); GET `commits/e00d8a19` (1 parent `f00bb7f2`); GET `pulls/204` (`merged: true`, merge sha `e00d8a19`, 18:31:11Z); GET `compare/e00d8a19...5b3bc575` (`diverged`, ahead 1, behind 1).
  - Positive control: the earlier GET of `branches/main`, at about 05:31, printed `f00bb7f2`; the later one printed `e00d8a19`.
  - NOT TESTED: a local merge or rebase of the two (no checkout allowed).
- **HOW:** the `gh api -X GET` calls above, under OXPd's `GH_CONFIG_DIR`. Squashing PR 205 onto `e00d8a19` can meet no conflict: the path sets are disjoint (2 Mailflow files against 1 UniversalPrint test file).

### I-2 (Info): "reads ONCE" and "nothing here ... reads twice" are true of this module; the Graph layer may re-send the GET
- **FOUND:**
  - The Graph layer (`src/Datasec.Suite.Graph/README.md`, the 429/503 row) sends a GET again within its throttle bounds. The Mailflow README already says so at `:100`: "under the layer's default re-send rule (a GET may go again after a 429 or 503 within the layer's bounds)".
  - E02's "the reconcile reads ONCE" and E04's "nothing here waits or reads twice first" scope to the module ("here", "in this module"). They are true as built: one `GraphRequest` and no delay of the module's own.
  - A layer re-send after a throttle is a server-driven retry. It is not a minimum-age wait or a confirming second read, so it does not touch 275's open question.
- **TESTED:** Read of `MailComposer.cs:132` (one request), Graph README lines 14-30 (by `sed`), and Mailflow README `:100`.
- **HOW:** reading only. No cell exercises a throttled reconcile read (BACKLOG 276 relayed this gap; it is not this lane's).

### I-3 (Info): pull_request checks and CodeQL not finished at read
- **FOUND:** at 05:33:29, `Analyze (csharp)`, `linux` and `windows` of pull_request run 47554114334 were `in_progress`. `CodeQL` was `completed / neutral` with "1 configuration not found" (csharp default setup), which reflects the unfinished csharp analysis. Every completed check is `success`. The push run on the same head is fully green.
- **TESTED:** two GETs of `commits/5b3bc575/check-runs` (05:32:44 and 05:33:29) and GET `actions/runs?head_sha=5b3bc575`. NOT TESTED: the final conclusions (by instruction, I did not wait).
- **HOW:** `gh api -X GET`. Saved as `check_runs.json` and `check_runs_final.json`. **Tuesday reads CodeQL and the PR legs green before landing.**

### I-4 (Info): stale-by-design sentence and kit line drift
- **FOUND:**
  - "No project under `src/` calls `ReconcileSendAsync` yet" becomes false the day a caller is wired. The kit's FOR RECORDS already says that change owes the sentence.
  - The kit's source citations `MailComposer.cs:116`, `:128` and `:157` are BASE lines. At the head they are `:120`, `:132` and `:161` (+4 from E03 and E04). That is not a defect.
- **TESTED:** a census (Q1) and the head file read whole.
- **HOW:** as in Q1.

## Counts
- Blocker 0, Major 0, Minor 1 (M-1), Info 4 (I-1 to I-4).
- Verdict: no Blocker or Major, one Minor, so GO WITH FINDINGS for round 1. The CodeQL and pull_request-leg conclusions are Tuesday's to confirm before landing.

GATE B2682-X289: GO WITH FINDINGS
