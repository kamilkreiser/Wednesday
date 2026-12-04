# VERDICT B2598: G2 gate of X247 (the Jobs library: owed 279 and 281; kit B2593A), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 23:11:07 AEDT, last GET 23:14:18 AEDT, written 23:15 AEDT 2026-12-04.
Head `b6e18576913393ac5fdaa1d585bfad2f96c866f8` on `b2593a/x247-jobs-reconcile-owed-and-n11` (pull request 173, open,
`mergeable` true, `mergeable_state` `clean` at 23:13:49); its one parent and today's main `37f7efc773abfffaca490c623e00e39b93f29857`
(`commits/main` at 23:13:49 = `37f7efc7`; `compare main...b6e18576`: ahead 1, behind 0). Kit BASE `f5cb3f89`. GH_CONFIG_DIR
confirmed by `ls -d` only (no file in it read). Tarballs of head, main (`37f7efc7`) and BASE (`f5cb3f89`) unpacked under
`fleet/state/s389/d2598/{head,main,base}`; the tarball GET of `97dfd840` returned `HTTP 404` (never pushed; the 404 body kept
at `d2598/q/pre-404.txt`), so `97dfd840` was read by `git show` (a read verb) in the lane clone. `diff -ru main head` is the
diff read below (`d2598/head.diff`, 181 lines).

## The rebase (Tuesday's ask, from D-6)

- **(a) Identical.** sha256 of each file at `97dfd840` (by `git -C <lane>/clone --no-optional-locks show 97dfd840:<path> | shasum`)
  and at the head tarball:
  `PrintJobSender.cs` `783cf413...d018` = `783cf413...d018`; `README.md` `2cc959e1...078e` = `2cc959e1...078e`;
  `PrintReconcileTests.cs` `f5df2e71...3869` = `f5df2e71...3869`; `HttpIppTransportTests.cs` `771c79ac...0bf5` = `771c79ac...0bf5`.
  All four equal the kit's AFTER column. `97dfd840` has one parent `f5cb3f89`; `git diff --name-status 97dfd840 b6e18576`:
  17 rows, 0 of them under any Jobs path (`grep -c -i jobs` 0).
- **(b) No path in common.** `diff -rq base main` (`f5cb3f89..37f7efc7`): 17 paths, all under `src/Datasec.Suite.Lab/`,
  `tests/Datasec.Suite.Lab.Tests/`, `src/Datasec.Suite.Onboarding/Oxpd1CredentialedOnboarding.cs`,
  `src/Datasec.Suite.UniversalPrint/{Ipp/IppRequestBuilder.cs,Registration/CloudDeviceTokenHolder.cs}` and three
  UniversalPrint test files. `diff -rq main head`: exactly the four lane paths. Intersection 0. Each of the four lane files at
  `37f7efc7` hashes equal to BASE (`fff7fba3`, `fd350dd0`, `6e3e9a57`, `9b419ba9`).
- **(c) No changed API is called.** PR 171 changed `IppRequestBuilder`'s document-address character test and
  `CloudDeviceTokenHolder`'s test seam; PR 172 changed Lab code only. `/usr/bin/grep -rl -i -E
  'IppRequestBuilder|CloudDeviceTokenHolder|Oxpd1CredentialedOnboarding|PrintUri\(|AfterArrivalCheck|Datasec.Suite.Lab|Datasec.Suite.Onboarding'`
  over head `src/Datasec.Suite.Jobs`, `src/Datasec.Suite.Jobs.Transport`, `tests/Datasec.Suite.Jobs.Tests`: 0 files each
  (control `IppRequestBuilder` over `src/Datasec.Suite.UniversalPrint`: 1). The Jobs csproj references only UniversalPrint;
  the Jobs test csproj only Jobs and Jobs.Transport.
- **So the pre-rebase mutants stand for the head.** (a) holds and (b) is empty; beyond that, each `MUTANT ... applied` line's
  before-hash is `783cf413...`, the head's own bytes, and I re-made all 8 mutant texts from the head tarball's file: each OLD
  occurs once and each result hashes to the logged after-hash (`fbb8f69c`, `4b5e0ad1`, `8f0bd884`, `213138cf`, `427f536c`,
  `5babdb51`, `8350a8d7`, `d905247c`: 8 of 8 equal). The rest of the tree under the mutant runs differed only in Lab and
  UniversalPrint files the Jobs test executable does not call (c). The post-rebase Jobs run `s8r-jobs` printed
  `Total: 179, Failed: 0`.

## PR 173 checks (read by GET at 23:14:18 AEDT)

`commits/b6e18576.../check-runs`: 12 rows, **all `completed success`**. Push run `47329995048` (suite 127992256072): linux,
windows, rules, secret-scan. Pull request run `47331188799` (event `pull_request`, attempt 1, suite 127995477205): linux,
windows, rules, secret-scan. PR dynamic CodeQL `47331184283` (suite 127995465643): Analyze (actions), (python), (csharp).
`CodeQL` (github-advanced-security, suite 127995758760): success, "No new alerts in code changed by this pull request".
`xcode-cloud` suite 127992253467 `queued` with no check-run (not a job of this repo's ci.yml). The PR merge ref
`a2920042` has parents `[37f7efc7, b6e18576]`. **CHECKS: 12 of 12 success at Fri 4 Dec 2026 23:14:18 AEDT.**

## Answers to the seven questions

1. **Yes, the summary and the README say what the code does.** Code: `PrintJobSender.cs:227`-`:230`
   `if (found is not null) { return found; }`: no state test anywhere between the find and the return; `found` comes from
   `Match`, which admits a group only with `job-state` from `(int)PrintJobState.Pending` to `(int)PrintJobState.Completed`
   (`:320`), i.e. 3 to 9 (`PrintJobTypes.cs:78`-`:84`: Pending 3 ... Canceled 7, Aborted 8, Completed 9). Summary `:177`-`:178`:
   "a job found is the result whatever its state (one found canceled or aborted is returned as it is and nothing is sent
   again: the caller reads its state)". README `:120`-`:122`: "A job found is the result of the call whatever its state: a
   job found canceled (7) or aborted (8) is returned as it is and nothing is sent again". The enum numbers in the README are
   right. Pinned by PR10 (7, 8) beside PR06 (3, 9); 4 to 6 share the same state-free return (I6).
2. **Yes, the new Limits bullet holds at the head.** README `:165`-`:167`. Whole head tree (src, tests, docs):
   `SendReconciledAsync` occurs in exactly three files, `src/Datasec.Suite.Jobs/PrintJobSender.cs`, `src/Datasec.Suite.Jobs/README.md`
   and `tests/Datasec.Suite.Jobs.Tests/PrintReconcileTests.cs` (no host caller). `.Sweep(` under head `src/`: rc 1 (positive
   control: the same pattern under head `tests/` prints 18 lines; the `Sweep()` hits in `src/` are the private methods
   `SignInFlow.Sweep` and `PanelSessions.Sweep`, and the declarations `JobSpool.cs:236`, `TokenBroker.cs:191`,
   `JobMap.cs:142`, none a call of the Jobs library's `Sweep`). FACT 3's lines at head: `ScanRoutes.cs:95`
   `receiver.ReceiveAsync(found.Job, secret, ...)` with `receiver` a `ScanReceiver` (`:79`); `PanelRoutes.cs:674`
   `...GetRequiredService<JobSpool>().WipeSession(session.Id)` inside `EndSession` (`:664`); `PanelPrinter.cs:53`
   `new PrintJobSender(...)`, `:62` `sender.SendAsync(...)`; Lab `Commands/Print/PrintCommand.cs:233`, `:244` the same. The
   only `new PrintJobSender` under `src/` are those two. **But the README's opening still says the opposite (M1).**
3. **Yes, each PR11 row refuses for the reason its name says; the second find is a real control for what it claims.** At
   source, the fake's Get-Jobs step changes exactly one thing per row (`PrintReconcileTests.cs:475`-`:508`): `busy` a
   `server-error-busy` status (`:477`) -> `Match:310`-`:313` `PrinterBusy` with the status (the row asserts `IppStatus`
   0x0507, `:266`); `otherid` request id + 1 (`:508`) -> `:305`; `idzero` `job-id` 0 (`:485`) -> `One` low bound 1 (`:319`);
   `statelow`/`statehigh` `job-state` 2/10 (`:499`) -> `:320`; `twonames` two name values (`:488`) -> `OneName:334`
   `Values.Count != 1`; `keywordname` a `keyword` value (`:492`, tag 0x44 against `IppTag.Name` 0x42) -> `:334`. Every other
   attribute of the row's group stays valid (held job `job-0001`, the user, state 3), and each of the 7 mutants that removes
   ONE of those checks reds exactly its own row and no other (`mt-*.log`: one `[FAIL]` each, `No exception was thrown` at
   `:264`; busy `Expected: PrinterBusy Actual: PrinterRefused` at `:265`). So no row refuses for a second reason. **The
   second find** (default `list`, `:269`-`:273`) returns job 101 at `GetJobsCalls` 2: it fails if the fixture's job is not
   listable, if the step queue was not consumed by the first read, or if the sender kept a failed state. It **would pass if
   the reader accepted everything**: it is a fixture control, not a permissiveness control; the first find's
   `Guard.Fails` plus the 7 mutants are the permissiveness proof (I2). Not vacuous.
4. **No: N11 cannot count before the stub records, and every wait is bounded.** The stub enqueues the request
   (`HttpIppTransportTests.cs:410`) after the whole body is copied (`:408`) and only then calls the step (`:423`), whose first
   statement is `received.Release()` (`:208`); the count (`:224`) runs after `Guard.Signal(received, "N11")` (`:218`), so the
   enqueue happens-before the count. The send bound is `work.WaitAsync(_sendTimeout, _time, ...)` (`PrintJobSender.cs:444`)
   with `_time` the test's `ManualClock` (`:213`), whose timers fire only in `Advance` (`ManualClock.cs:40`-`:80`); the
   transport has no real-time bound but its 15 s `ConnectTimeout` (`HttpIppTransport.cs:39`; `HttpMessageInvoker`, no
   `Timeout`). Waits: `Guard.Signal` 10 s (`ManualClock.cs:183`-`:188`), `WaitForTimerWithinAsync` 10 s (`:83`-`:105`, the
   only timer on that clock before an answer is the 2 s send bound), `Guard.Fails` 10 s (`:176`-`:181`). The one unguarded
   step is the landed `await using` stop of the stub (I3). RP-N reproduced from my copy: the planted row applied to BASE's
   and the head's file hashes to `ceb74d64...` and `1b4e1477...`, the lane's two apply lines; `s4-rpn-a-n11.log` `[FAIL]`
   `Assert.Single() Failure: The collection was empty`, `Total: 1, Failed: 1, Time: 2.382s`; `s4-rpn-b-n11.log`
   `Total: 1, Failed: 0, Time: 3.361s`.
5. **The mutants are real.** `s5-mutants.txt`: 8 rows `applied ... 783cf413... -> <after>`, each `undone equal True`,
   last line `MUTANTS: 8 of 8 MATCH, 8 of 8 undone equal`; the after-hashes re-made by me from the head's bytes (rebase
   section). `gate.log`: for each row `mb-<name>` lock taken then `mt-<name>` lock taken, in order, 22:48:41/22:48:42 ...
   22:50:25/22:50:27; file mtimes agree (mb before mt, every pair: 22:48:42/22:48:47 ... 22:50:26/22:50:31). Each `mb-` log
   is `Build succeeded`, `0 Warning(s)`, `0 Error(s)` with the line `Datasec.Suite.Jobs -> .../Datasec.Suite.Jobs.dll` (1 each;
   8 distinct sha256). Each `mt-` log is the xunit v3 run of `Datasec.Suite.Jobs.Tests`, `Total: 179`, with exactly the
   expected `[FAIL]` lines: PR10 canceled and aborted (`Failed: 2`, `JobServiceException : The transport to the printer failed`
   from `PrintJobSender.cs(234,0)`, the mutated loop's second-send end); each `mList*`/`mName*` exactly its own PR11 row
   (`Failed: 1`). After the run `s5-postmut-jobs` `Total: 179, Failed: 0`; the lane clone now: `status --porcelain` 0
   lines, HEAD `b6e18576`, `PrintJobSender.cs` `783cf413...`. COMPILE FIRST `COMPILE PASS: 8 of 8 built and undone equal`.
6. **The commit is as required; no token handling.** GET `commits/b6e18576`: one parent `37f7efc7`; 4 files, all `modified`
   (+5 -3, +6 -3, +15 -3, +63 -5), exactly THE OWNED PATHS; author and committer `kamil.kreiser@datasec.com.au`, equal to
   `git config --get user.email` in `<repo>` and in the lane clone (read only). Message: subject `OXPd print jobs: ...`
   (one line), body the one Co-Authored-By line; 316 bytes, 0 above 0x7F; `grep -i -E` for a B-number, seat id, `seat`,
   `card`, `ruling`, `Tuesday`, `Kam`, `Kreiser`, `brief`, `owed` or any 3-digit number: rc 1 (control `print jobs` 1).
   Added lines (82 non-blank): 0 bytes above 0x7F; 0 B-number/seat id/`oxpd2`; `Thread.Sleep|Console.Write|HttpClient|"""`
   0; `Task.Delay` 1 (N11's landed line moved into a block). **Token:** `grep -n -i -E
   'token|password|secret|credential|bearer|auth'` over the added lines: 1 hit, README `:165` naming the scan route's
   secret handed to `ScanReceiver` (a statement of existing host behaviour). No added line reads, stores, logs or relays a
   token or secret: the product file's change is summary text only and the test changes are synthetic. The PR body's "No
   token is read, stored, logged or relayed by this change" is true. Secret scans: the seat's gitleaks `no leaks found`;
   hosted `secret-scan` success on the push and pull request runs.
7. **No deviation weakens a proof the READY rests on.** D-6 is the only one that touches a proof: the mutants and Step 6's
   publishes, guards, unittest and rules ran on the pre-rebase tree; the mutants stand by (a)-(c) above, and the hosted run of
   the head (`hosted3.out` last line `HOSTED b6e18576...: PASS`; linux `total: 4892`, `failed: 0`; guards 48/46 and 49/47,
   rules 1112, floor 154) plus the PR run repeat the rest on the head. D-7 (`dotnet test --no-build` form) gave the same
   total as the hosted run (4892). D-4 re-ran the guards with their own rc (all 0). D-5 is wording (I verified
   `requests.Enqueue` at `:410` of the head, `:398` at BASE). D-1 (a `cd` into `<src>` for `shasum`), D-2 (chained read-only
   commands) and D-3 (a name listing of `3_Access_Keys/`, no file opened) are process deviations; none changes a measured
   number (I7).

**PR 173 title and body against the diff:** every claim holds: 4 files, +89 -14, per-file counts equal `pulls/173/files`;
"No code line of the sender changes (its summary only)" (the `PrintJobSender.cs` hunk is `///` lines only); "one commit on
main 37f7efc7 (ahead 1, behind 0)" true at 23:13:49; "8 mutants each red on its own cell", "a planted stub delay reproducing
N11's old failure", "new cells green at the earlier code" (RP-A `Total: 179, Failed: 0`) and "hosted run ... (PASS)" equal the
lane logs. "the README's Limits say what the host calls today" is true of the Limits; the body does not claim the opening
sentence was corrected (M1). "modified: 4 (2 product, 2 test)" counts the README as product (I4).

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| M1 | Minor | `src/Datasec.Suite.Jobs/README.md:5` against `:165` | `:5` (unchanged since BASE) still reads "The host does not use this library yet; nothing here is wired to an endpoint." while the new Limits bullet `:165` says "The host uses the library: its scan route hands a scan's upload and its secret to `ScanReceiver` ..." and the host code agrees with `:165` (`ScanRoutes.cs:95`, `PanelRoutes.cs:674`, `PanelPrinter.cs:53`/`:62`). Owed 279's "contradicts itself" is fixed inside the Limits, but the README as a whole now contradicts itself across `:5` and `:165`. The kit's D2 named only `:121` and `:163`-`:164`, so the seat followed its frozen edits. | A one-line follow-up (rewrite `:5` to match `:165`), or record it beside owed 279's close. Not a proof the READY rests on. |
| I1 | Info | `src/Datasec.Suite.Jobs/README.md:123` | The D2R1 edit leaves a 47-character line ("names the job (a sure "not found") is the job sent once") in a paragraph wrapped at about 118. Text correct; layout only. | No action. |
| I2 | Info | `tests/Datasec.Suite.Jobs.Tests/PrintReconcileTests.cs:269`-`:273` | The second find passes under a reader that accepts everything; it controls the fixture, the step queue and the sender's state, not the reader's strictness. Strictness is pinned by `:264`-`:265` and the 7 mutants (each reds only its row). | No action. |
| I3 | Info | `tests/Datasec.Suite.Jobs.Tests/HttpIppTransportTests.cs:206`, `:438` | `await using var stub` ends with `StopAsync(CancellationToken.None)`, not under `Guard`; landed at BASE and unchanged. The request is aborted first (the sender cancels the transport at the bound; the transport is disposed before the stub). | No action. |
| I4 | Info | PR 173 body, Detail | "2 product, 2 test" counts `README.md` as product; the next lines say "(summary text)" for the sender. Accurate enough. | No action. |
| I5 | Info | `97dfd840` | GitHub serves no tarball of it (HTTP 404, never pushed); (a) was measured by `git show` in the lane clone. | Recorded. |
| I6 | Info | `PrintJobSender.cs:227`-`:230` | States 4 to 6 found by the reconcile have no cell of their own; the return is state-free, so the rule holds by source. | No action. |
| I7 | Info | STATUS DEVIATIONS D-1, D-3 | A `cd` (read-only `shasum`) and a name listing of `3_Access_Keys/` (no file opened): against the kit's process lines, no effect on any proof. | Recorded. |

Counts: Blocker 0, Major 0, Minor 1, Info 7.

## FOUND / TESTED / HOW

- **FOUND:** one clean four-path `M`-only commit on `37f7efc7`, byte-equal per file to the pre-rebase `97dfd840` and to the
  kit's AFTER column; no path or API in common with PR 171 or PR 172; the summary and README state the code's state-free
  return; the Limits bullet matches the host at head (`SendReconciledAsync` and the library's `Sweep` uncalled under `src/`);
  each PR11 row has one cause, proved by its own mutant; N11 counts after the stub's own signal, on a test clock, with every
  wait under `Guard`; the 8 mutants were applied to the committed bytes, built, run and undone with exactly the expected
  reds; no token handling added; PR 173 12 of 12 checks success; one Minor: the README's opening line `:5` contradicts the
  new Limits bullet.
- **TESTED (read-only):** the commission, the kit whole (two pages), STATUS whole, the B2595 VERDICT for the form; the head
  diff whole and at head `PrintJobSender.cs` (whole), `README.md` (whole), `PrintReconcileTests.cs` (whole),
  `HttpIppTransportTests.cs` (whole), `ManualClock.cs` (whole), `HttpIppTransport.cs:20`-`:80`, `PanelRoutes.cs:660`-`:676`,
  `ScanRoutes.cs:79`/`:95`, `PanelPrinter.cs:53`/`:62`, `PrintCommand.cs:233`/`:244`, `PrintJobTypes.cs:78`-`:84`,
  `IppTag.cs`, `IppStatus.cs`; the PR 171 hunks of `IppRequestBuilder.cs` and `CloudDeviceTokenHolder.cs`; lane logs
  `gate.log`, `s5-mutants.txt`, all 8 `mb-`/`mt-` logs, `s4-compile-pass.txt`, `s4-rpa-jobs.log`, `s4-rpn-{a,b}-n11.log`,
  `s4-rpn-{a,b}-apply.txt`, `s8r-jobs.log`, `hosted3.out`, `hosted/job-linux.log` totals and CELL-WATCH counts (0 linux,
  0 windows); GETs of `commits/main`, `compare`, `pulls/173`, `pulls/173/files`, `commits/b6e18576`, check-runs,
  check-suites, actions runs, check-run 145035294656, `commits/a2920042`.
- **NOT TESTED:** no build, test or mutant run of my own (no dotnet, per the commission); the windows hosted log beyond its
  CELL-WATCH count; the pull request run's job logs (conclusions only); CodeQL beyond its check-run; the publishes and guards
  locally on the rebased tree (the hosted run's guards stand in).
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR (tarballs into `fleet/state/s389/d2598/`); `diff -rq`/`diff -ru`,
  `sed -n`, `/usr/bin/grep -i` with positive controls, `shasum -a 256`, `stat`; `python3 -I` only over copies in
  `d2598/tools/` (the three lane json files copied by `cat`) to re-make the mutant and RP-N texts and count bytes;
  `git -C ... --no-optional-locks` `show`/`log`/`diff`/`config --get`/`status`/`rev-parse`/`cat-file` (read verbs) in the lane
  clone and `<repo>`. Nothing written in any project; no credential file opened.

GATE B2598-X247: GO WITH FINDINGS
