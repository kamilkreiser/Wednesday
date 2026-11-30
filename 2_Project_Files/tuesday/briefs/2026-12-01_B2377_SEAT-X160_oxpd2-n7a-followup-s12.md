From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is lane X160: round 2 of lane N7a (plan B2356). It replaces pull request 102.** Its parts, in order: **Part C** fixes CodeQL alert 7 (`cs/user-controlled-bypass`, high) in code. **Part F** closes gate B2373's findings F1 to F5. **Part S** measures the hosted hang of cell S12 and does not fix it. Every file, folder and branch of yours carries `X160`, `x160` or `b2377`. Any `.tools/b*` folder, branch, STATUS or `owner.txt` without one of these is NOT yours: read it as a claim only, never write it, never break its lock.

Marks:
- **MEASURED**: the drafter printed it with the instrument named (sidecar `.measured` beside this kit).
- **DERIVED**: source reading or arithmetic, not run.
- **RELAYED**: read in another record.
- **UNMEASURED**: nobody has measured it.
- **PREDICTED**: a number or colour this kit expects your run to print; nobody has run it.
- **NEVER RUN**: a STOP-severity check that nobody has run on a real output of this lane. A failure you can trace to this kit's own wording is `STOPPED: NEEDS TUESDAY`, never yours to amend.

Drafted 2026-12-01 by a read-only drafter (Opus) for Tuesday s353 (commission B2377, with Tuesday's mid-draft SUPERSEDE of its BASE). The drafter's first `date` printed `Tue  1 Dec 2026 01:27:06 AEDT`, and writing started at `Tue  1 Dec 2026 01:39:05 AEDT`. The scratch folder `<d>` is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2377`.

**What the drafter RAN (MEASURED):**
- `gh api -X GET` reads: main; the open pull requests; PR 102; check run 141918589181 and its annotations; code-scanning alerts 4, 5 and 7; the SARIF of analysis 2278071908 (`<d>/codeql_2278071908.sarif`); the job logs of PR 102's merge-ref run 46438885601 and of PR 99's failed linux job 141902013866.
- A `git archive` of `56bfaefb` from X152's lane clone (read only) into `<d>/tree56`.
- `<d>/facts.py`, which prints every `file:line` below into `<d>/facts.out`, with a planted-token control that printed 0 and 0 pointers missing.

**What the drafter did NOT run:** no build, no test, no mutant, no lock, no commit, no push. Every test number below is PREDICTED unless it is marked otherwise.

**BASE IS FIXED, NOT `main`.** BASE is X152's reviewed head `56bfaefbd029ec806725915f6d90897c5c6cbc06`, tree `cec08fb1864308181b2e03a987bcc148d901d9cf`. These were MEASURED by `git rev-parse` in X152's clone, and the head matches PR 102's head by `gh api`.

You cut ONE new branch `b2377/x160-n7a-followup-s12` at that commit, add ONE commit inside the two owned folders, and push only that branch. Tuesday then opens ONE new pull request into `main` that replaces PR 102, and closes PR 102 unmerged. `main` is `dc916df63fe63fe17111b114b2e898d330f799cb` (PR 101). PRs 100 and 101 touch no Server path (RELAYED from Tuesday's message; the merge-ref run of PR 102 built that union green, MEASURED below). **No rebase in this lane.**

## Q0, SETTLED BY TUESDAY (the SUPERSEDE message, binding)
- PR 102 does not land, because its `CodeQL` check concluded `failure` with "1 new alert including 1 high severity security vulnerability" (MEASURED, check run 141918589181).
- Datasec rule (RELAYED from Tuesday): an alert is fixed in code. It is never dismissed and never bypassed.
- The proof that it is gone is the hosted `CodeQL` check of the new pull request. **Local CodeQL is not runnable on this machine** (RELAYED from kit B2259 FACTS 6), so no local run stands in for that check.

## BLUF
1. **Part C: the alert, read from its SARIF (MEASURED, `<d>/codeql_2278071908.sarif`).**
   - Rule: `cs/user-controlled-bypass`, severity high, CWE 247, 350 and 807, tool 2.27.6. Alert number 7 on `refs/pull/102/head`.
   - Location: `PanelRoutes.cs:297` columns 13 to 32. That is the condition `contexts.Count != 1`.
   - Related (1), "action": `:297` columns 37 to 93. That is `Oxpd1AgentRequest.IsAuthenticationContextId(contexts[0])`.
   - Related (2), "user-provided value": `:295` columns 33 to 56. That is `context.Request.Headers`.
   - Its flow: `Headers` → `contexts` → `contexts.Count` → `... != ...`.
   - **So the "sensitive action" is the CALL to a method named `IsAuthentication...`. A count that the client controls decides, through `||`'s short circuit, whether that call runs.**
   - **Gate F1 is NOT the fix** (DERIVED from that flow). Re-asking the broker before the start leaves line 297's condition-controls-call flow exactly as it is. F1 is still done, as Part F, for its own reason.
   - **The fix (D-C1):** call the check on EVERY request, with no client-controlled branch around the call: `IsAuthenticationContextId(contexts.Count == 1 ? contexts[0] : null)`. Then combine its result with the folder rule in one condition. The header's form is still checked; no path skips the check.
   - **What it does NOT do:**
     - It renames nothing.
     - It adds no suppression comment and no `codeql` configuration.
     - It does not dismiss the alert.
   - Whether CodeQL 2.27.6 still flags this shape is UNMEASURED. **A `CodeQL` check that is not `success` on the new pull request is a STOP for Tuesday** (FOR TUESDAY).
2. **The same rule was already DISMISSED twice on `main` (MEASURED, alerts 4 and 5).**
   - Both alerts are in `SignInRoutes.cs`: alert 5 at `:82`, the identical shape `lines.Count != 1 || !...IsAuthenticationContextId(lines[0])`; alert 4 at `:75`, the HTTPS rule.
   - Both were dismissed `won't fix` by `kamilDatasec` at 2026-11-29T19:57:12Z and 19:57:16Z. The comment says "the rule fires because the guarded call's name contains 'auth'".
   - **D-C2 (Q-C2, default yes):** this lane gives `:82` the same shape as D-C1, with no change in behaviour. `:75` is NOT changed, because changing it is a decision about the HTTPS rule (FOR TUESDAY).
   - Reopening a dismissed alert is a GitHub write, so it is Tuesday's.
3. **Part F (gate B2373, RELAYED):**
   - **F1:** every panel page except the entry, the assets and the sign-out POST re-asks the broker. A refusal ENDS the panel session: its open scan is closed and every spool job of the session is wiped. The page answers `403` SignInAgain.
   - **F2:** an open-scan record never outlives its job. The receiver forgets the scan on every path out, except a wrong secret while the job lives and `JobBusy`. A scan that is never posted is forgotten at the receiver's scan window, on the host's clock, and its job is wiped.
   - **F3:** the missing cells (listed under THE NEW CELLS).
   - **F4:** one comment is reworded.
   - **F5:** a declared length over the cap is `413` before anything is read. An undeclared body over the cap is `413` too.
4. **Part S (S12): MEASUREMENT, not a fix (THE HANG).**
   - S12 timed out at 120 s and none of its inner bounds fired. By reading, that leaves a SYNCHRONOUS stretch, or continuations that no thread ran.
   - **D-S2 (Q-S2, default yes):** commit a cell watch, `CellWatch`, that names the stuck phase on the next hosted recurrence.
   - **D-S1:** a bounded local stress run in scratch.
5. **Size (DERIVED):** about 12 paths, 22 new test cases, 17 mutants and about 40 heavy jobs. One seat, one G1 gate.

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY**. **Your clone: `<project>/.tools/b2377-x160/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`. Lane folder `<project>/.tools/b2377-x160` (`<lane>`). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2356/seat-tools/` (READ and COPY only; the same six files kit X152 used). **Port block: none of your own.** The rigs bind `https://127.0.0.1:0` (`HostRig.cs`, `AgentRig.cs`, `PanelFakes.cs`). No cell binds a fixed port; the commission's block 47780 to 47789 is not needed.

**You do NOT:**
- open, comment on, close or merge a pull request; push any ref but `b2377/x160-n7a-followup-s12`; push to `main`; force-push; or amend, reset or rebase a pushed commit;
- change a repository or organisation setting or a code-scanning alert, or call Jira;
- write any file of `<repo>` or of `<project>/.tools/b*/**` but `<lane>`;
- write `heavy-slots` or a lock folder except through the runner;
- change any path outside THE OWNED PATHS; add a package or any project or lock-file line;
- touch the slnx, the props, `.github/**`, `build/**`, `packaging/**` or `deploy/**`, or any library folder (`src/Datasec.Suite.{Panel,Jobs,Jobs.Transport,OneDrive,Graph,Sessions,Identity.Entra,Adapters.Oxpd1,Adapters.Oxpd1.Agents}/**`, `contracts/**`);
- connect to any printer, device, tenant or host; read `Source_Documents/`, any key folder, `<project>/4_Credentials/.env` or a sibling project;
- message a human; run az, docker beyond Part S1's containers, or ssh beyond what `git` runs; send HTTP to any host but through `gh api -X GET` and `git`;
- delete anything (quarantine to `<lane>/_quarantine/`); type `cd`.

**Every id, token, name, address and file byte in the tests is SYNTHETIC and made in the test.**

model: claude-opus-5-5. `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (RELAYED from kit X152, MEASURED there). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE G1 gate** (security surface; round 2 of lane N7a).

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy).
2. `<project>/CLAUDE.md`, and the last six entries of `<project>/1_Project_Definition/CLARIFICATIONS.md`.
3. Gate B2373 `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2373_verify/VERDICT.md` (136 lines).
4. Kit X152 r1 `.../tuesday/briefs/2026-11-30_B2365_SEAT-X152_oxpd2-n7a-host-app-routes-r1.md` (459 lines), sections THE CODE, THE NEW CELLS, THE MUTANTS, HEAVY and STANDING LINES. They apply here unless this kit says otherwise. Also its answers `.../2026-11-30_B2356_X152_ANSWER-{1,2,3}.md`.
5. In `<clone>` at BASE, whole: every file of `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/`. Also `src/Datasec.Suite.Jobs/ScanReceiver.cs` and `JobSpool.cs`, `src/Datasec.Suite.Sessions/ITokenBroker.cs` and `TokenBrokerError.cs`, and `src/Datasec.Suite.Adapters.Oxpd1.Agents/Oxpd1AuthenticationAgent.cs:137` to `:142`.
6. `<d>/codeql_2278071908.sarif`: its one result only. The drafter's reading of it is BLUF 1.

## THE AUTHORITY (quoted, never paraphrased)
- Commission B2377 (Tuesday s353): "gate B2373's findings are fixed BEFORE lane N7b wires a real scan starter, in ONE lane that owns `src/Datasec.Suite.Server/**` and `tests/Datasec.Suite.Server.Tests/**`"; Part S: "If the cause cannot be established by reading, the kit's Part S is a MEASUREMENT step ..., never a guess dressed as a fix."
- Tuesday's SUPERSEDE (s353, mid-draft): "BASE for kit X160 is now X152's head 56bfaefb"; "Add to Part F, FIRST, a fix of this CodeQL alert in code"; "an alert is fixed in code, never dismissed, never bypassed"; "say plainly that the proof is the hosted check".
- **Every D-line and Q-line below is Tuesday's choice as coordinator. None is the product owner's.**

## THE DECISIONS (each Tuesday's default; each a Question at the stamp)
**Part C (first in the commit's order of reading; the alert):**
- **D-C1 (Q-C1).** In `PanelRoutes.ScanAsync`, the lines at BASE `:295` to `:297` become exactly these lines (indent as the source):
  ```
  StringValues contexts = context.Request.Headers[UiContextHeader];
  string? uiContext = contexts.Count == 1 ? contexts[0] : null;
  bool contextWellFormed = Oxpd1AgentRequest.IsAuthenticationContextId(uiContext);
  form.TryGetValue("folder", out StringValues folderValues);
  if (!contextWellFormed || folderValues.Count > 1)
  ```
  - The start then passes `uiContext!` where BASE passes `contexts[0]!`.
  - The method accepts `null` (`string? value`, `Oxpd1AuthenticationAgent.cs:142`, MEASURED). That `IsNonce(null)` is false is DERIVED: read `Oxpd1AgentCatalogue.IsNonce` at source and print its null line into STATUS. If it is not false, STOP.
  - Behaviour is unchanged: a request without exactly one header line is still `400` `General` (the P12 rows `noheader` and `twoheaders` pin it).
- **D-C2 (Q-C2, default yes).** `SignInRoutes.cs:82` (MEASURED) gets the same shape:
  - `string? contextLine = lines.Count == 1 ? lines[0] : null;`
  - `if (!Oxpd1AgentRequest.IsAuthenticationContextId(contextLine))`
  - and `string contextId = contextLine!;` replaces `lines[0]!` two lines below.
  - Behaviour is unchanged (the landed sign-in cells S01 onward pin it). `:75` is not changed.
- **D-C3: no hiding.**
  - No `// codeql` or `lgtm` comment, no `codeql-config`, no `SuppressMessage`.
  - The method is not renamed, and is not wrapped in a helper whose only purpose is a new name.
  - Check (11) of Step 6 counts each of these at 0.

**Part F:**
- **D-F1 (Q-F1): the live session.**
  - Add ONE private helper `LiveSessionAsync(HttpContext, PanelSessions, PanelScans)` that returns `Task<PanelSession?>`. It calls `SessionOf`, then `ITokenBroker.GetTokenAsync(session.Handle, session.Device, RequestAborted)`, disposing the token at once.
  - A `TokenBrokerException` or an `ArgumentException` (any reason, Q-F1: fail closed) calls `EndSession` and returns null.
  - `AppsAsync`, `BrowseAsync` (its own broker block at BASE `:176` to `:185` is REMOVED; the helper replaces it), `ScanPageAsync`, `ScanAsync`, `PrintAsync` (GET and POST) and `SignOutAskAsync` use it. Each gains a `PanelScans scans` parameter.
  - `SignOutAsync` keeps `SessionOf` (a sign-out must work after the broker session ended) and calls `EndSession` after `broker.SignOut`.
  - In `ScanAsync` the order is: HTTPS, then the live session, then the form and its key, then D-C1, then the folder, then `Suite:HostName`, then `Prune` (D-F2), then `OpenScan`.
  - The browse page's `MyDriveBrowser` call stays as at BASE (the Graph tokens are still taken per call).
- **D-F1b: `EndSession`.**
  - `private static void EndSession(HttpContext, PanelSessions, PanelScans, PanelSession)` runs, in order:
    1. `foreach (PanelScan open in scans.RemoveSession(session.Id)) receiver.CloseScan(open.Job);`
    2. `sessions.Drop(session.Id);`
    3. `spool.WipeSession(session.Id);`
  - `PanelScans.RemoveSession` now returns `IReadOnlyList<PanelScan>`, the entries it removed.
- **D-F2 (Q-F2): the open-scan record.**
  - (a) `PanelScans` gets the constructor `internal PanelScans(TimeProvider time, ScanReceiverOptions options)`. Its static `Window` field and every `TimeProvider.System` use (BASE `:197`, `:208`, MEASURED) are removed.
  - (b) `LibraryWiring` registers ONE `ScanReceiverOptions` singleton (`new ScanReceiverOptions()`). The `ScanReceiver` factory takes that one (BASE `:64` makes its own, MEASURED).
  - (c) `ServerHost` registers `new PanelScans(<TimeProvider>, <ScanReceiverOptions>)` by a factory in place of `AddSingleton<PanelScans>()` (BASE `:78`).
  - (d) Add `internal IReadOnlyList<PanelScan> Prune()`. It removes and returns every entry with `time.GetElapsedTime(opened) >= options.ScanWindow`. `TryOpen` no longer prunes. `ScanAsync` calls `Prune()` before `OpenScan` and runs `Abandon(receiver, spool, open.Job)` for each entry it returns.
  - (e) `ScanRoutes.ReceiveAsync` keeps the scan ONLY when the receiver refused with `JobBusy`, or with `JobNotFound` while `JobLives(spool, found.Job)`. `JobLives` is a new private static that returns false when the public `JobSpool.ListFiles(job)` throws a `JobServiceException`, and true otherwise.
  - On EVERY other path out, one `finally` runs `scans.Remove(scanId)`, `receiver.CloseScan(found.Job)` and `spool.WipeJob(found.Job)`. The other paths are: a receipt, an upload done, an upload failed, any other refusal, an aborted request (`RequestAborted` cancelled: nothing is written) and an exception the receiver lets through.
- **D-F3: cells only** (THE NEW CELLS P27 to P30).
- **D-F4:** the `UiContextHeader` summary at BASE `:40` becomes exactly: `/// <summary>The header this host expects on a scan POST. HP's browser specification (line 792) names the UI context id in the header of a top-level button's request; whether a device sends it on a panel form POST is UNMEASURED.</summary>`
- **D-F5 (Q-F5): the cap.**
  - (a) After the scan is found and before anything else is read: `if (context.Request.ContentLength > options.MaxJobBytes)` (with `JobSpoolOptions` resolved as at BASE `:60`), the answer is `413` with no body. Nothing is read, and the scan and its job are LEFT AS THEY ARE: no secret has been checked yet, so a length alone must not end someone's scan.
  - (b) The receiver gets the request body wrapped in a new private sealed stream `LimitMark`. It sets `Hit` when a read throws a `BadHttpRequestException` whose `StatusCode` is `413`, and rethrows. On a receiver refusal after `Hit`, the status is `413`, not `StatusOf(...)`. That the framework's limit throws exactly this is UNMEASURED; cell P28 `aboveundeclared` measures it. A different type or status is `STOPPED: NEEDS TUESDAY P28 <type> <status>`.
- **D-F6 (README):**
  - The panel section names the per-request broker check, EndSession, the scan window on the host clock, and the declared-length `413`.
  - Limits gains: "a copy of the panel cookie works until the broker session ends, the panel session idles out (330 s) or sign-out"; and "a scan never posted holds its session's one scan until the receiver's scan window (30 minutes) passes and the next scan POST forgets it".
  - The sentence "until the spool's lifetime is applied when touched" is replaced by those lines.

**Part S (the hang; THE HANG below):**
- **D-S1: the local stress run.** Scratch only, never committed, NEVER RUN by anyone (Step 5S).
- **D-S2 (Q-S2, default yes): `CellWatch`, committed in `T/CellWatch.cs`.**
  - `internal sealed class CellWatchTable` with:
    - the constructor `(TimeProvider time, Action<string> sink)`;
    - `IDisposable Enter(string? cell, string phase, bool wait)`;
    - `void Poll()`;
    - `const int SyncReportSeconds = 45` and `const int WaitReportSeconds = 75`.
  - `internal static class CellWatch`, with `IDisposable Sync(string phase)` and `IDisposable Wait(string phase)` over one default table (`TimeProvider.System`; the sink writes `Console.Out` and flushes). Its cell key is `TestContext.Current.Test?.TestDisplayName`; outside a cell it does nothing. ONE dedicated background `Thread` named `cell-watch` calls `Poll` every 1000 ms; it never uses the thread pool.
  - `Poll` writes ONE line per phase entry the first time its age reaches its threshold: 45 s for a sync phase, 75 s for a wait phase. Every bounded wait ends by 60 s, so a wait phase at 75 s means its bound did not end it. The line reads:
    ```
    CELL-WATCH: <cell> | <phase> | sync|wait | <age> s | context <type name of SynchronizationContext.Current at Enter, or none> | pool <ThreadPool.ThreadCount> threads, <ThreadPool.PendingWorkItemCount> pending, max <worker threads of ThreadPool.GetMaxThreads> | os <n> threads <state letter counts from /proc/self/task/*/stat, or not read> | names <counts of /proc/self/task/*/comm, or not read>
    ```
    It holds no value of a request, a header, a secret or a path but `/proc`.
  - **The phases** are frozen by name and place: `build` around each `ServerHost.Build(` call (`HostRig.cs:115`, `AgentRig.cs:78`, `SignInFakes.cs:490`, `PanelFakes.cs:445`, `CompositionRig.cs:135`); `certificate` around each RSA key generation and self-signing (`HostRig.cs:84`, `:472`, and the one maker behind `CompositionRig.Good()` at `:94`); `step <what>` (sync) around `step(cancel.Token)` (`HostRig.cs:239`) and `step <what>` (wait) around its `WhenAny`; `raw <helper>` (sync) around `call(bound.Token)` (`HostRig.cs:270`) and (wait) around its `WhenAny`; `issue` around `AgentCalls.Basic(...Issue(...))` (`AgentRig.cs:99`); `cleanup` around each rig's `Directory.Delete(_folder, recursive: true)` (for example `AgentRig.cs:117`).
  - No other landed line changes, and no message text changes.
- **D-S3: no hang fix in this lane.** A cause that S1 or a hosted CELL-WATCH line names goes to FOR TUESDAY, with its lines verbatim.

## THE OWNED PATHS (closed list; property first)
**The property:** `git diff --name-status <BASE>..HEAD` lists only files under `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/`; no file is deleted or renamed; no project file and no lock file changes. (`S` = `src/Datasec.Suite.Server`, `T` = `tests/Datasec.Suite.Server.Tests`.)

| Path | A/M | What |
|---|---|---|
| `S/Panel/PanelRoutes.cs` | M | D-C1, D-F1, D-F1b, D-F2 (Prune call), D-F4 |
| `S/Panel/ScanRoutes.cs` | M | D-F2, D-F5 |
| `S/Oxpd1/SignInRoutes.cs` | M | D-C2 (only with Q-C2 = yes) |
| `S/ServerHost.cs` | M | D-F2 (c) |
| `S/Composition/LibraryWiring.cs` | M | D-F2 (b) |
| `S/README.md` | M | D-F6 |
| `T/PanelCellTests.cs` | M | P23 to P30 added; no landed cell line changed |
| `T/PanelFakes.cs` | M | `PanelRig.StartAsync` gains `long? maxJobBytes = null` (registers `new JobSpoolOptions { Root = <the rig's spool>, MaxFileBytes = v, MaxJobBytes = v }` through the seam); a raw abortable upload helper; the `build` phase |
| `T/CellWatch.cs`, `T/CellWatchTests.cs` | A | D-S2, cells K01 and K02 (only with Q-S2 = yes) |
| `T/HostRig.cs`, `T/AgentRig.cs`, `T/CompositionRig.cs`, `T/SignInFakes.cs` | M | D-S2 phases only (only with Q-S2 = yes) |

**NOT yours:** every other path. That includes the landed cell files `SignInCellTests.cs`, `HostCellTests.cs`, `AgentRouteCellTests.cs`, `CompositionCellTests.cs` and `CellBoundTests.cs`, and the csproj. A need to change one of them is a STOP. **Proven at Step 6 by `git diff --cached --name-status <BASE>`.**

**The partition:** BASE is fixed, so no lane landing on `main` moves it. `main` after BASE (`dc916df6`: PRs 98 to 101, RELAYED gate B2373) touches no Server path, and the merge ref of PR 102 built green (MEASURED below). **A lane owning either owned folder must not run beside you** (N7b in particular). Stamp S3 names the panes allowed.

## FACTS (MEASURED by the drafter unless marked; re-print each at Step 2)
1. **BASE.**
   - `56bfaefb...`, tree `cec08fb1...`; 911 tracked files (`git ls-tree -r --name-only | wc -l`).
   - The two owned folders hold 36 blobs, listed in `<d>/owned_blobs_56bfaefb.txt`. Your Step-1 list must equal it.
   - Origin: PR 102 OPEN (head `56bfaefb`, base `dc916df6`, mergeable true); `main` `dc916df6`; `matching-refs/heads/b2377` 0 rows (01:35:54 AEDT).
2. **BASE's hosted numbers** (gate B2373, RELAYED; job logs re-read by the gate): `--total 3592 --rules 911 --skipped-linux 4 --skipped-windows 21 --unit 121 --floor 121 --guard-linux 34 --guard-windows 35`.
3. **The merged tree's numbers** (PR 102's pull_request run 46438885601 on the merge ref `981c97d`, MEASURED from its three job logs `<d>/pr102merge_*.log`): linux and windows `total: 3701` (each twice), `failed: 0`, `skipped: 4` and `21`, `GUARD: clean (34 files)` and `(35 files)`, `RULES: clean (941 files)`, `UNIT-TEST FLOOR: ran 121, floor 121`.
   - `main` `dc916df6` alone: total 3640, rules 935, guards 32 and 33 (MEASURED by Tuesday's `hosted3.py`, `fleet/state/s353/main_dc916df6/hosted3.out`).
   - So X152's delta is 61 cases and 6 files (DERIVED).
4. **Pointers at BASE** (MEASURED, `<d>/facts.out`; the program `<d>/facts.py`): every `file:line` in D-C, D-F and D-S above. Re-print them by `grep -n -F` at Step 2. A moved line is followed and named.
5. **The cell census at BASE** (MEASURED, `facts.py`): Server.Tests has 12 `.cs` files, Fact 62, Theory 25, InlineData 114, column-1 0.
6. **New tokens at BASE** (MEASURED `grep -r -o -i -F` over `tests/`, `build/`, `.github/` and `src/Datasec.Suite.Server`, `<d>/tokens.out`): each of the following is on 0 lines: `LiveSessionAsync`, `EndSession`, `JobLives`, `LimitMark`, `CellWatch`, `CELL-WATCH`, `Prune(`, `contextWellFormed`, `x160`, `b2377`, `P23_`. `K01_` is on 0 lines of Server.Tests. Controls: `PanelScans` 37 and `ScanReceiverOptions` 5 (in `Datasec.Suite.Jobs.Tests` and the Server source), so the counts can fire.
7. **The landed cells that pin what this lane changes** (DERIVED by reading; the census was over ALL of `tests/`):
   - **B01** pins every new cell to `Timeout = HostRig.CellTimeoutMilliseconds` (`CellBoundTests.cs:27`).
   - **P09 `brokerrefuses`** (browse `403` SignInAgain) is unchanged in status. Its session is now also ended; P09 does not assert the count.
   - **P04** is cookie-less or idle, so the broker is never asked. Unchanged.
   - **P06, P10 and P22** read a live broker session (the rig signs in idle 1 h and grant +10 h, `PanelFakes.cs:462` to `:465`), so their answers are unchanged.
   - **P12's** rows keep their statuses under D-C1. **P13, P15 and P16** keep theirs: `wrongsecret` and `othersessionsecret` meet `JobNotFound` with the job alive, so they are kept, as at BASE. P16 `overbound` declares about 100 MiB, under 1 GiB, so D-F5 (a) does not fire.
   - **P18** gives the same answers; `EndSession` adds `CloseScan`.
   - **P21** uses the entry only.
   - **H12, A03 and W07** are unchanged: no project reference, no `/oxpd1` route, and W07 asserts no options type.
   - **No landed cell constructs `PanelScans`** (`new PanelScans` 0 case-sensitive; the case-insensitive hit is `new PanelScanStart...`).
   - **No landed cell reads `Console.Out`.**
8. Toolchain, CodeQL: as kit X152's FACTS 5 and 6 (RELAYED). **Local CodeQL: NOT runnable.**

## THE HANG (Part S; MEASURED unless marked)
- **The record:** PR 99's pull_request run, linux job 141902013866 (head `2de6703d`, image `ubuntu-26.04` `20261122.9.1`, runner 2.338.2; log 78786 bytes, 587 lines, `<d>/job141902013866.log`).
  - Server.Tests `Running tests from` at `14:03:40.0755Z`.
  - `failed (canceled) ...S12_...(shape: "two") (2m 00s 003ms)` with `Test execution timed out after 120000 milliseconds` and only `--- End of stack trace from previous location ---` beneath it.
  - The assembly `failed with 1 error(s) (2m 43s 828ms)`; `total: 3584`, `failed: 1`; `TEST-STEP: dotnet test rc 2 ... long-running reports 1`.
  - So S12 "two" started about 43.3 s into its assembly (DERIVED: 14:06:23.42 − 120.003 s − 14:03:40.08), as the hangs X151 recorded did (about 42 s and 44 s, RELAYED kit B2355).
  - The `Standard output:` block of the failed assembly IS printed into the job log (MEASURED: four Kestrel `fail:` blocks from the composition cells). That is where D-S2's lines will appear.
- **By reading S12 "two"** (`SignInCellTests.cs:358`, `:389`, `:411`; `AgentRig.cs:59` to `:117`; `HostRig.cs:239`, `:264`, `:270`; `CompositionRig.cs:153`; DERIVED):
  - Every await of the cell ends at a bound: the start and the stop at 60 s, the raw call at 30 s, the control client at 60 s (`HttpClient.Timeout`). Each would have produced a named `TimeoutException` red line BEFORE 120 s.
  - None did. xunit's own 120 s timer fired, so timers and at least one pool thread were alive at 120 s.
  - **What remains:**
    - (i) a synchronous stretch outside every bound: `CompositionRig.Good()` (`AgentRig.cs:59`), `ServerHost.Build` (`:78`), `Issue` (`:99`), the synchronous prefix of `app.StartAsync` or of the stop lambda (`App.StopAsync`, and `App.DisposeAsync` when the stop completes synchronously) inside `BoundedAsync` before its `WhenAny` (`HostRig.cs:239`), the synchronous prefix of `RawHttp.SendOnceAsync` before its first yield (`HostRig.cs:270`, `SignInFakes.cs:334`), or `Directory.Delete` (`AgentRig.cs:117`);
    - (ii) continuations that were posted to a context whose threads were all busy or blocked. Whether xunit.v3 4.0.3 (the version is MEASURED from the lock file; there is no `xunit.runner.json`) runs cells under such a context in "collections, 2 threads" mode is UNMEASURED. D-S2's `context` field measures it.
  - **Which of (i) or (ii), and which line: UNMEASURED.** So Part S measures and does not fix.
- **Why commit the watch:** every hang so far was on a hosted runner or under a whole-solution macOS run. B2310's 610 local Linux runs did not reproduce one (RELAYED). Without D-S2, the next recurrence prints only what job 141902013866 printed.

## THE NEW CELLS (in `T/PanelCellTests.cs` unless named; each `[Fact(Timeout = HostRig.CellTimeoutMilliseconds)]` or `[Theory(Timeout = HostRig.CellTimeoutMilliseconds)]`; every summary names each device request as the cell's ASSUMPTION and every Microsoft answer as the fake's)
The cells use only test-side members and members present at BASE (`PanelScans.TryFind`, `PanelSessions.Count`, `JobSpool`), so they compile against BASE's product code (the red-first run).

| Cell | Arrangement | Must assert | At BASE (PREDICTED) |
|---|---|---|---|
| P23 `[Theory]` rows `apps`, `browse`, `scanpage`, `scanpost`, `signoutask`, `printget`, `printpost` | entry; the key read; then `rig.Broker.SignOut(handle, device)` (the device's sign-out, the cell's ASSUMPTION); then the route from a SECOND client with the copied cookie (`scanpost` with the key and one valid UI context) | `403` and the SignInAgain page; `rig.Sessions.Count` 0; the starter saw nothing; `rig.SpoolFolders` 0; the Graph fake's total unchanged | all 7 RED (6 by status; `browse` by `Count` 1) |
| P24 `[Fact]` | open a scan; start a multipart upload whose body stops after its first part's headers and is then aborted by the client (`CancellationTokenSource.Cancel`); wait, polling at most 20 s, until `rig.SpoolFolders` is 0; then a second scan POST from the same session | the second POST `303`; the starter saw 2 starts; the first destination now `404` | RED (`409`) |
| P25 `[Theory]` rows `wiped`, `wrongsecret` | `wiped`: open a scan, wipe its job through the host's `JobSpool` (job id from `PanelScans.TryFind`), upload with the right secret, then a second scan POST. `wrongsecret`: upload with a wrong secret, then with the right one | `wiped`: upload `404`, second POST `303`. `wrongsecret`: `404`, then `200` with the Graph fake's one session call | `wiped` RED (`409`); `wrongsecret` GREEN (pin) |
| P26 `[Fact]` | device A opens a scan; `rig.Clock.Advance(ScanWindow + 1 s)`; device B (another synthetic serial) signs in, enters and posts a scan | B `303`; `rig.SpoolFolders` 1 (A's job wiped); `PanelScans.TryFind(<A's scan id>)` false; A's destination `404` | RED (folders 2: `PanelScans` read the real clock) |
| P27 `[Theory]` rows `nokey`, `wrongkey` | sign-out POST without the key, or with a wrong one, while a scan is open | `403` NotAllowed; the broker still gives the token; `GET` apps `200`; `rig.SpoolFolders` 1 | GREEN (pin, gate F3 a) |
| P28 `[Theory]` rows `below`, `at`, `abovedeclared`, `aboveundeclared` | rig `maxJobBytes: 65536`; one scan; `below`: one 1024-byte PDF part; `at`: a body of exactly 65536 bytes, declared (its length printed); `abovedeclared`: a declared body of 65537; `aboveundeclared`: a chunked body of 65537 whose part bytes are under 65536 | `below`, `at`: `200`, uploaded. `abovedeclared`: `413`, `rig.BodyReads` unchanged by it, then a 1024-byte upload with the right secret `200` (the scan was kept). `aboveundeclared`: `413`, `rig.SpoolFolders` 0, a second upload `404` | `below` GREEN; `at` UNMEASURED (whether the framework's limit is inclusive); the two `above` rows RED (`400`) |
| P29 `[Fact]` | open a scan, then a second scan POST from the same session | `409` TryLater; the starter saw 1; `rig.SpoolFolders` 1 | GREEN (pin, F3 c) |
| P30 `[Theory]` rows `unknownfolder`, `signoutforgets` | a scan POST with a folder handle never issued; a sign-out with a scan open | `unknownfolder`: `404` NotFound, the starter saw nothing, folders 0. `signoutforgets`: `PanelScans.TryFind(<scan id>)` false and the destination `404` | GREEN (pins, F3 e and d) |
| K01 `[Fact]` (`T/CellWatchTests.cs`) | a table over a fake clock and a list sink; `Enter(cell, "build", wait: false)`; Poll at 44 s, then at 45 s, then at 90 s | 0 lines, then ONE line starting `CELL-WATCH: <cell> | build | sync | 45 s`, then still one; a phase disposed at 30 s writes none | new (no red-first: test infrastructure) |
| K02 `[Fact]` | the same with `wait: true` | no line at 74 s; one line at 75 s holding `| wait |` and `context ` | new |

**Counts (PREDICTED, DERIVED):** 20 new P cases + 2 K = **22 new cases**. Server.Tests: files 12 → 14; Fact 62 → 67 (P24, P26, P29, K01, K02); Theory 25 → 30; InlineData 114 → 131. With Q-S2 = no: 20 cases and 12 files. **No landed cell line changes** (check 5).

## THE MUTANTS (FROZEN by name, behaviour and expected reds; ONE edit each over your green code, in `<lane>/gate/mutants_x160.json` in `mutants_c3.py`'s form, written BEFORE the green run of Step 4)
| Name | Behaviour broken | Expected red (at least) |
|---|---|---|
| `mContextUnchecked` | `contextWellFormed` is `true` | `PanelCellTests.P12` |
| `mPagesNoBrokerCheck` | `LiveSessionAsync` returns `SessionOf`'s session without asking the broker | `PanelCellTests.P23` |
| `mScanPostOldLookup` | `ScanAsync` calls `SessionOf` in place of `LiveSessionAsync` | `PanelCellTests.P23` |
| `mRefusalKeepsSession` | `LiveSessionAsync` returns null without `EndSession` | `PanelCellTests.P23` |
| `mEndKeepsJobs` | `EndSession` skips `WipeSession` | `PanelCellTests.P23` |
| `mAbortKeepsScan` | the `finally` cleanup does not run when the request was aborted | `PanelCellTests.P24` |
| `mGoneJobKeepsScan` | `JobLives` returns true | `PanelCellTests.P25` |
| `mWrongSecretForgets` | `JobLives` returns false | `PanelCellTests.P25` |
| `mPruneKeepsJob` | `ScanAsync` drops `Prune`'s result without `Abandon` | `PanelCellTests.P26` |
| `mScansSystemClock` | `PanelScans` reads `TimeProvider.System` | `PanelCellTests.P26` |
| `mSignOutNoKeyCheck` | sign-out's key test is removed | `PanelCellTests.P27` |
| `mNoDeclaredCheck` | D-F5 (a) removed | `PanelCellTests.P28` |
| `mBodyLimitNull` | `MaxRequestBodySize = null` | `PanelCellTests.P28` |
| `mNoLimitMark` | `Hit` is ignored | `PanelCellTests.P28` |
| `mNoOneScanRule` | `TryOpen`'s one-per-session test is removed | `PanelCellTests.P29` |
| `mSignOutKeepsScan` | `EndSession` skips `RemoveSession` | `PanelCellTests.P30` |
| `mWatchSilent` | `Poll` writes nothing | `CellWatchTests.K01` |

ONE suite (`Datasec.Suite.Server.Tests`). The run's last line must read `MUTANTS: 17 of 17 MATCH, 17 of 17 undone equal`. **With Q-S2 = no, drop `mWatchSilent`, and the line reads `16 of 16`.** A row that cannot be ONE edit is `STOPPED: NEEDS TUESDAY <name>`. X152's 17 rows are not re-run, because their cells P01 to P22 must stay green (check 5).

## THE REQUIRED SECTION (properties; at least these shapes)
- **P1:** no panel page answers after the broker session ended (P23), the sign-out POST aside.
- **P2:** no value reaches a page or a log. P17 is unchanged, and the CELL-WATCH line holds none.
- **P3:** no POST acts without the key (P12, P27).
- **P4:** a scan job is closed and wiped on every path out (P13, P14, P16, P18, P24, P25, P26, P28, P30).
- **P5:** no body byte is read for an unknown scan, or for a declared length over the cap (P15, P28).
- **P6:** the bounds hold.
- **P7:** no landed cell line changes.
- **P8:** the alert's flow is gone. NEVER RUN locally; only the hosted `CodeQL` check of the pull request can show it.

**OUTSIDE THE FRAME (name each in STATUS by reading; no cell):**
- (i) a device that sends `OXPd.UIContextId` on no form POST;
- (ii) a broker refusal by `RefreshTimedOut` ending the panel session (Q-F1's cost);
- (iii) a never-posted scan locking its session for up to 30 minutes;
- (iv) the `:75` alert;
- (v) S12's cause.

## THE CONTROLS
- **Red first:** copy ONLY the new cells (P23 to P30) and the `PanelFakes.cs` test-side additions onto BASE (no product change, no CellWatch). Build, and run the Server executable whole. Print each new row's outcome against the "At BASE" column.
  - A row PREDICTED RED that is GREEN is `STOPPED: NEEDS TUESDAY <cell> <row> green before the code`.
  - A row PREDICTED GREEN that is red is a STOP of the same form.
  - P28 `at` is printed either way (MEASURED then).
- **Green (PREDICTED):** the Server executable `Failed: 0`; the whole solution `failed: 0`.
- **A red of a landed cell is a STOP.** So is a red whose cause is a FROZEN name or a status, or a .NET or xunit behaviour this kit assumed (`STOPPED: NEEDS TUESDAY <cell> <message>`).
- **Selectors: NONE** for the green proof and the mutants (kit X152's rule). Only Step 5S's containers filter.

## THE TOOLS
`<src>` holds the same six files as kit X152, at the same sha256 values (MEASURED again by the drafter at 01:39, `shasum -a 256`):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28  heavy.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
```
A difference is a STOP. `clone.py` clones `main`; your branch is cut at BASE after `git fetch origin b2356/x152-n7a-panel-routes` (Step 1). **NEVER RUN by this drafter:** all six tools, and the Step-6 checks script you write.

## THE WORK
0. **Step 0:** STATUS at `<project>/1_Project_Definition/Briefs/2026-12-01_B2377_X160_STATUS.md`.
   - FIRST line `PROGRESS B2377-X160: PENDING`, within 5 minutes.
   - The REFUSE checks come first.
   - Copy the kit into `Briefs/` (`cp -n`, `cmp`, sha256, 0 unfilled slots). Print `date`, `LC_ALL=C uptime` and `df -g`.
   - Target READY = Step 0 + 360 minutes; push by + 330; HARD STOP = S7.
   - The LAST line is a `WORKING:` line, updated after each step.
1. **Setup:** kit X152's Step 1, token for token, with these names, except:
   - after `clone.py`, run `git -C '<clone>' fetch origin b2356/x152-n7a-panel-routes`, then `git -C '<clone>' switch -c b2377/x160-n7a-followup-s12 56bfaefbd029ec806725915f6d90897c5c6cbc06`;
   - `rev-parse HEAD` must print BASE, and `HEAD^{tree}` `cec08fb1...`;
   - the 36 owned blobs must equal `<d>/owned_blobs_56bfaefb.txt`;
   - BASE's hosted run: `hosted3.py 56bfaefbd029ec806725915f6d90897c5c6cbc06` with FACTS 2's numbers must print `PASS`;
   - then BASE's local restore (`CI=true`), the build and the Server executable `Total:`;
   - then write `predictions.txt` (PREDICTIONS).
2. **READ WHAT YOU BUILD ON** (READ WHOLE item 5). Re-print FACTS 4 to 7. Print `IsNonce`'s null line (D-C1). Write `<lane>/scratch/reading.md`. Where the source differs from this kit, follow the source and say so under DEVIATIONS.
3. **RED FIRST** (THE CONTROLS), then THE CODE: Part C, then Part F, then Part S's D-S2. HEAVY, one job at a time. Write `cells.txt`.
4. **GREEN, then the mutants:**
   - the Server executable `Failed: 0`;
   - the whole solution `failed: 0` (`TIMEOUT=1800`);
   - **if a whole-solution run shows a Server cell at its 120 s bound, record its CELL-WATCH lines and STOP** (`STOPPED: NEEDS TUESDAY Server.Tests hang <cell>`);
   - the rows file and its sha256; `--list` must read `LIST: 17 mutants, 1 suites, <n> cells`; the run must end `MUTANTS: 17 of 17 MATCH, 17 of 17 undone equal`;
   - then the build and the executable again.
5. **THE CHAIN** (kit X152 Step 5): the locked `--force` restore, the build, the tests, both publishes, both `GUARD:` lines (PREDICTED 34 and 35, no file-list difference against BASE's publish), `unittest` (`Ran 121`), and `repo_rules.py` (PREDICTED `RULES: clean (913 files)`, or 911 with Q-S2 = no).
   - **5S. The stress run (D-S1; HEAVY; after Step 5; one container at a time, the image by the digest earlier OXPd lanes used, already local, `--cpus 2 --network none`, an outer `timeout`):**
     - Make `<lane>/stresstree` by `cp -R` of the green work tree, never inside `<clone>`.
     - (A) The Server test executable whole, 30 times in one container, wall 45 min.
     - (B) The same with `DOTNET_ThreadPool_ForceMaxWorkerThreads=4`, 15 times, wall 25 min. Whether the runtime honours the knob is UNMEASURED; the CELL-WATCH `max` field, and a one-line print of `ThreadPool.GetMaxThreads` from a scratch cell, show it.
     - (C) A scratch class `S12StressTests` (`<lane>/stresstree` only): ONE `[Theory(Timeout = HostRig.CellTimeoutMilliseconds)]` with 200 `MemberData` rounds, each calling `new SignInCellTests().S12_a_1x_call_without_the_one_issued_credential_is_401_with_the_challenge_and_nothing_read("two")`. Filtered to that class, wall 30 min.
     - For each: runs, each run's `Total`/`Failed`, every timed-out cell, and every `CELL-WATCH` line verbatim, under a STATUS section THE HANG. **A reproduction is a finding, not a STOP; no fix** (D-S3).
6. **CHECKS** (your `python3 -I` script, each with a planted control that must FIRE):
   - (1) the property;
   - (2) no shared file;
   - (3) no project or lock file;
   - (4) no library file;
   - (5) no landed test line changed (`git diff -U0` on every landed `T/` file shows only added lines; in `PanelFakes.cs` and the four rig files, only additions and the phase wraps);
   - (6) every FROZEN name by `grep -n -F`;
   - (7) none of `PanelPaths`' seven `"/panel/` literals in `S/Panel/*.cs`;
   - (8) no `ILogger`, `Log` call or `Console.Write` in the added `S/` lines (`Console.Out` only in `T/CellWatch.cs`);
   - (9) `B2[0-9]{3}` and `X1[0-9]{2}` 0 over the added lines and the message (controls `_B2377_` and `_X160_`);
   - (10) no host but `example.test`;
   - (11) **the no-hiding check:** `codeql`, `lgtm`, `SuppressMessage` and `user-controlled` are each on 0 added lines (control: each found in a planted line), and `IsAuthenticationContextId` is on exactly ONE line of `PanelRoutes.cs` and ONE of `SignInRoutes.cs`.

   Then gitleaks, `words.py` (`WORDS: clean (2 files)`) and `CodeQL local: NOT RUN (not runnable here; the proof is the pull request's hosted check)`.
7. **Commit, push, hosted** (kit X152 Step 7, with its names):
   - ONE commit; subject at most 300 characters starting `OXPd panel:`; body the one attribution line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`;
   - `merge-base --is-ancestor 56bfaefb HEAD` rc 0; push by sha to `refs/heads/b2377/x160-n7a-followup-s12` (no force);
   - read it back: `compare/56bfaefb...<head>` ahead 1, behind 0;
   - `hosted3.py <sha40> --wait` with PREDICTIONS' branch numbers, last line `HOSTED <sha40>: PASS`;
   - **a red job is `STOPPED: NEEDS TUESDAY`; never re-run.** A linux red at a Server cell's 120 s bound: copy the job's CELL-WATCH lines into STATUS first;
   - a branch push starts no CodeQL (RELAYED, gate B2362 n3): write `CodeQL: owed to the pull request (Tuesday)`.
8. **Context band and handover:** kit X152 Step 8, with `B2377-X160`.
9. **STATUS sections:** Step 0 | Q AS STAMPED | Toolchain | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS | PREDICTIONS | THE READING | RED FIRST | THE CODE | GREEN | THE MUTANTS | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | THE HANG | CHECKS | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish:** `READY B2377-X160: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2377-X160: next <step> | done <steps>`.

**PRIOR-WORK CHECK (Step 1):** `matching-refs/heads/b2377` 0 rows; `git grep -c -F 'LiveSessionAsync' HEAD -- src tests` finds nothing, rc 1 (control: `PanelScans` at least 1); no open pull request from a `b2377` branch.

## PREDICTIONS (write into `predictions.txt` at Step 1; all PREDICTED, DERIVED from FACTS 2, 3 and THE NEW CELLS; with Q-S2 = no, read the numbers in brackets)
| Tree | total (both legs) | skipped L/W | rules | unit/floor | guards L/W | Server executable |
|---|---|---|---|---|---|---|
| your branch head (on BASE 56bfaefb), the push run | **3614** [3612] | 4 / 21 | **913** [911] | 121 / 121 | 34 / 35 | BASE's `Total:` + 22 [+20] |
| the merged tree against `main` `dc916df6` (the new PR's own run, Tuesday's) | **3723** [3721] | 4 / 21 | **943** [941] | 121 / 121 | 34 / 35 | (not run by you) |

`failed: 0` everywhere; `MUTANTS: 17 of 17` [16 of 16]; `HOSTED <sha40>: PASS`. **The new PR's checks (Tuesday's): linux, windows, rules, secret-scan, Analyze (csharp, python, actions) and `CodeQL` all `success`; `CodeQL` with 0 new alerts.**

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- Lane X160 replaces PR 102. It carries lane N7a with these changes:
  - CodeQL alert 7 (`cs/user-controlled-bypass`) is fixed in code: the UI-context check now runs on every scan POST.
  - The same shape is fixed at the sign-in start's header check, where alert 5 had been dismissed.
  - Every panel page re-asks the broker, and a refusal ends the panel session with its scan and spool jobs.
  - An open scan is forgotten on every path out and at its window, on the host's clock.
  - A declared over-cap upload is `413` before any read.
  - The Server tests print a CELL-WATCH line naming the phase of a cell that is stuck past its bound.
- Owed: alert 4 (`SignInRoutes.cs:75`, dismissed); S12's cause; N7b.

## FOR TUESDAY
- **Q-C1, Q-C2:** the shapes. **The landing gate:** the new PR's `CodeQL` check must read `success`. If it names `cs/user-controlled-bypass` anywhere, that is a STOP: a new round, never a dismissal. Alerts 4 and 5 were dismissed on 2026-11-29 by `kamilDatasec` with a written reason (MEASURED). That conflicts with the rule Tuesday relayed. Whether to reopen them, and what to do with `:75`, is yours or the product owner's.
- **THE G1 BRIEF (round 2 of N7a):** read `56bfaefb..<head>` whole and every red-first row. Ask:
  - whether any page answers after a broker refusal;
  - whether any path out leaves a scan record or job;
  - whether D-C1 hides or removes the flow;
  - whether the CELL-WATCH line can carry a value;
  - whether the stress run's lines name a phase.

  Also read the hosted run and the PR's CodeQL check.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is made)
- A stamp slot is unfilled (`/usr/bin/grep -c -E '_''_''_''_'` over the Step-0 copy must print 0), or the last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- `56bfaefbd029ec806725915f6d90897c5c6cbc06` is not reachable from the origin: `gh api -X GET repos/datasecau/OXPd_2/commits/56bfaefb...` fails, or the branch `b2356/x152-n7a-panel-routes` is gone and S2 names no other ref that holds it.
- A branch `b2377/*` exists.
- **Any pane holding `OXPd2` but those S3 allows; more than one `Datasec/OXPd2-X160` pane; or any pane of a lane that owns `src/Datasec.Suite.Server/**` or `tests/Datasec.Suite.Server.Tests/**`.**
- `.private` or `.permissions.push` is not `true`; dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing or a sha256 differs; less than 25 GiB is free; `heavy-slots` holds anything but `2` and a line feed.

## HEAVY
Kit X152's HEAVY section applies **token for token**, with `<lane>` and `'B2377 seat X160'`. One heavy job at a time through `<lane>/gate/heavy.py`; exactly ONE unlocked restore is NOT needed (no lock file changes), so EVERY restore carries `CI=true`. Allow about 200 minutes of heavy work in all: Steps 1 (4 jobs), 3 (about 6), 4 (4 + 34 + 2), 5 (5) and 5S (3 containers, about 100 minutes).

## STANDING LINES
Kit X152's STANDING LINES and HOLDS apply. Two changes:
- the only project file change allowed there (one `ProjectReference`) does NOT apply here: **no project or lock file changes**;
- `Console.Out` is allowed in `T/CellWatch.cs` only.

**No message to any human. No Jira. No tenant, printer or Azure. Never skip a failure. Never delete. Not run = NOT RUN. Source beats this kit for pointers and counts; a FROZEN name, a status, a cell's assertion or a mutant's expected red is never changed by you.**

## Questions with defaults (Tuesday answers at the stamp)
- **Q-C1:** D-C1's shape (default yes). Alternative: none in code that does not hide. If the check still fires, it is a new round.
- **Q-C2:** fix `SignInRoutes.cs:82` here too (default yes). Cost: one more owned line; behaviour unchanged.
- **Q-F1:** any broker refusal ends the panel session (default, fail closed). Alternative: only `SessionNotFound`, `SessionExpired` and `SubjectMismatch`. Cost: a cell for each other reason.
- **Q-F2:** the window prune on the scan POST, with no `JobSpool.Sweep()` call (default). Alternative: also `Sweep()` at each scan POST. Cost: a mutant no cell can tell apart.
- **Q-F5:** a declared over-cap length leaves the scan open (default; no secret checked yet).
- **Q-S2:** commit `CellWatch` (default yes). Alternative: scratch only. Cost: the next hosted hang names nothing again.
- **Q9:** names: `X160`, `b2377-x160`, branch `b2377/x160-n7a-followup-s12`, pane `Datasec/OXPd2-X160`; READY at Step 0 + 360; one G1 gate; Opus.

## Stamp
The unstamped copy reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 01:46 AEDT Tue 1 Dec 2026 by Tuesday s353. Read whole by Tuesday with the Read tool (426 lines, two pages) with its drafter report; stamp_check 82 claims, 82 measured (Tuesday's own run); the six <src> sha256 prefixes re-printed equal; the sidecar's IsNonce line (Oxpd1AuthenticationAgent.cs:80, null -> false) read. Tuesday's decisions at the stamp, binding on you: (1) Q-C2 = NO (see S4): you do NOT change src/Datasec.Suite.Server/Oxpd1/SignInRoutes.cs at all; it leaves THE OWNED PATHS, D-C2 is void, and check (11) keeps its count of one IsAuthenticationContextId line in SignInRoutes.cs, unchanged from BASE. (2) In FOR RECORDS, DROP the line 'The same shape is fixed at the sign-in start's header check, where alert 5 had been dismissed.' and in 'Owed:' write 'alerts 4 and 5 (SignInRoutes.cs:75 and :82, dismissed on the product owner's ruling with a written reason)'. (3) The kit's Q0 sentence 'never dismissed' stands for THIS alert as a rule for YOU: you never dismiss, suppress or rename; the earlier two dismissals were a ruling of the product owner, not a breach.
- (S2) BASE (`56bfaefb...` reachable, and the ref that holds it; PR 102's state; `matching-refs/heads/b2377`): 56bfaefbd029ec806725915f6d90897c5c6cbc06 reachable (gh api commits/56bfaefb: tree cec08fb1), held by refs/heads/b2356/x152-n7a-panel-routes (its tip = 56bfaefb); PR 102 open, head 56bfaefb, mergeable true (Tuesday closes it unmerged only after your new branch is pushed and its PR opened); matching-refs heads/b2377 0. All read in the command printed 01:45:24. main dc916df6.
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes allowed beside this one; none owns either owned folder; `<lane>` absent; `heavy-slots`): Live OXPd2 panes allowed beside you: Datasec/OXPd2-X157 (%937, Adapters.Oxpd1 only), Datasec/OXPd2-X158 (%940, the three panel app test folders only), Datasec/OXPd2-R366 (%943, records only, no repository path). None owns src/Datasec.Suite.Server or tests/Datasec.Suite.Server.Tests. Lane folder b2377-x160 absent (ls: No such file); heavy-slots holds '2' and a line feed (od -c). They share the two heavy slots with you: waits are expected.
- (S4) Q-ANSWERS (Q-C1, Q-C2, Q-F1, Q-F2, Q-F5, Q-S2, Q9): Q-C1: YES, D-C1's shape. Q-C2: NO (Tuesday's call over the yes default): SignInRoutes.cs:82 carries an alert the product owner ruled himself (dismiss with a written reason, 2026-11-30); this lane does not reach past its named paths; behaviour there stays as landed. Q-F1: any broker refusal ends the panel session (fail closed, the default). Q-F2: the window prune on the scan POST, no Sweep (the default). Q-F5: a declared over-cap length leaves the scan open (the default). Q-S2: YES, commit CellWatch (and K01, K02, mWatchSilent; 17 mutants). Q9: the default names and window, one G1 gate, Opus.
- (S5) LAUNCH WINDOW: Now, through launch_when_cool.sh (its load gate decides; load1 18.86 at the command printed 01:45:24, three OXPd seats building). Live beside: X157, X158, R366 and the NexusAI seat N202 (another repository).
- (S6) PORT BLOCK AND MODEL RECEIPT (none of its own; level opus; both variables inside the quotes): No port of its own (the rigs bind 127.0.0.1:0). Level opus; CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude inside the quotes. model: claude-opus-5-5 -- OXPd CLAUDE.md:7 -- P1 OXPd -- weekly gauge 88% (statusline read in this session).
- (S7) HARD STOP: Latest start 03:00 AEDT Tue 1 Dec 2026; READY = Step 0 + 360 minutes; push by Step 0 + 330; hard stop Step 0 + 390.
- (S8) HEAVY-SHA (`<src>/heavy.py`; `df9add82...` MEASURED by the drafter at 01:39): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 (<src>/heavy.py, shasum -a 256 prefix re-printed by Tuesday: df9add82469efad0)

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X160 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2377_SEAT-X160_oxpd2-n7a-followup-s12.md'"`.

READ-WHOLE-BY-TUESDAY: DONE 01:46 AEDT Tue 1 Dec 2026 (Tuesday s353, Read tool, 426 lines, every line printed)
