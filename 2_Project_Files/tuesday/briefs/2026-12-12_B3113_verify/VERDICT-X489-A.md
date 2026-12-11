# VERDICT X489 Reader A (B3113, G1 round 1): GO, no Blocker, no Major, no Minor, 8 Info

Reader A ran on Opus and used read verbs only: GETs, file reads and greps. It ran no build and no test. The one file it wrote is this one. Its scratch copies of the files at head and at base sit in the session scratchpad, not under `!CODING`. Clocks come from `date`: the reading started at Sat 12 Dec 2026 02:17:03 AEDT and this file was written after 02:20:02 AEDT.

## Read whole
- Commission B3113 and its shape file B3075, using B3075's Reader A list.
- The stamped kit `2026-12-12_B3110A_SEAT-X489_oxpd-universal-print-upa.md` (74 lines, with Stamp S1-S8 and `READ-WHOLE-BY-TUESDAY: DONE`).
- `2026-12-12_B3110_DRAFTER-REPORT.md` and `2026-12-12_B3110A_X489_ANSWER-1.md`.
- The STATUS file. Its last line is `READY B3110A-X489: e3cc1f80e08235dbaa807a656de5ed945077b58e`.
- The project `CLAUDE.md`.
- The lane folders `gate/`, `logs/` and `keep/`, and the list of `scratch/`.
- The full diff of e3cc1f80 and all 12 files at head, all fetched by GET.

## 1. Subject, by GET (GH_CONFIG_DIR = the OXPd_2 project's .gh-config, at about 02:17)
- main = `16066f1a7907f116d255acfae6a6fecd4f98d05f`, which equals BASE.
- The branch `b3110a/x489-universal-print-job-list-and-release-core` = `e3cc1f80e08235dbaa807a656de5ed945077b58e`.
- compare main...e3cc1f80: status ahead, ahead_by 1, behind_by 0, merge base 16066f1a, 12 files.
- Open PRs: 0.
- Check-runs on e3cc1f80: windows, linux, rules and secret-scan, each completed success. There are no other runs. CodeQL is read on the PR.

**File list (GET):**
- `M` src/Datasec.Suite.UniversalPrint.Cloud/CloudIppClient.cs (+10 -2)
- `M` src/Datasec.Suite.UniversalPrint.Cloud/CloudIppException.cs (+3 -2)
- `A` src/Datasec.Suite.UniversalPrint.Cloud/CloudJobService.cs (+219)
- `A` src/Datasec.Suite.UniversalPrint.Cloud/CloudJobServiceOptions.cs (+16)
- `A` src/Datasec.Suite.UniversalPrint.Cloud/CloudReleaseOutcome.cs (+26)
- `A` src/Datasec.Suite.UniversalPrint.Cloud/ICloudJobDelivery.cs (+14)
- `M` src/Datasec.Suite.UniversalPrint/Ipp/IppAnswerReader.cs (+33 -1)
- `A` src/Datasec.Suite.UniversalPrint/Ipp/IppListedJob.cs (+18)
- `M` src/Datasec.Suite.UniversalPrint/Release/README.md (+19 -3)
- `M` tests/Datasec.Suite.UniversalPrint.Tests/Cloud/CloudIppClientTests.cs (+45 -1)
- `A` tests/Datasec.Suite.UniversalPrint.Tests/Cloud/CloudJobServiceTests.cs (+476)
- `A` tests/Datasec.Suite.UniversalPrint.Tests/GetJobsAnswerTests.cs (+120)

**Checks on the file list:**
- The list equals the kit's 12 OWNED paths (7 A, 5 M) and `gate/owned_x489.txt`, line for line, with the same A and M marks.
- No csproj, lock, slnx or `src/Datasec.Suite.Server/` file is in it.
- There are 999 added lines, the same count as the seat's `scratch/added.txt`.
- `keep/tree/` (the 12 files the mutants ran on) is byte-equal (`cmp`) to all 12 files at e3cc1f80 fetched by GET. So the mutant and Step 3 runs were made on the committed content.

## 2. Diff against the kit, the Stamp and ANSWER-1 (Reader A item 1)
Every hunk below is named by the SPEC. No change falls outside it.

- **SPEC 1, ILJ.** The record matches the signature exactly.
- **SPEC 2, IAR.**
  - The only changes are line 4's summary, which now names Get-Jobs, and the new `GetJobs` (IAR:74-104).
  - `GetJobs` runs `CheckCommon` and reads every JobAttributes group in wire order.
  - Each group goes through `JobIdAndState`, `NameText` (job-name and job-originating-user-name), `OptionalUri` and `OptionalCount`.
  - A job-id seen twice is `Malformed` naming "job-id".
  - Nothing else in the file changed.
- **SPEC 3, CJO, CJD and CRO.** The types and members are as written, and the HeldStates default is [Pending, PendingHeld]. `IppJobState` is Pending=3 and Completed=9 at head, so the 3-to-9 range check is exact.
- **SPEC 4, CJS.**
  - **Constructor:** null gives `ArgumentNullException`. A bad base or bad held states gives `ArgumentException` with a fixed message and no value.
  - **Request ids:** `Interlocked.Increment` from 0. Get-Jobs uses `GetJobsDefault with`, Acknowledge-Job uses `AcknowledgeJobDefault with`, and Fetch-Job and Update-Job-Status use `new()`.
  - **`ListHeldAsync`:** one Get-Jobs with a null requesting user, POSTed to `<PrintServiceBase>/printers/<id>`. Jobs whose state is not held are skipped, and each held job becomes `HeldJob(id, uri, name, impressions, null)`.
  - **`ReleaseAsync`:** the order is Fetch-Job (id and held state checked, CJS:156), then Acknowledge, then delivery (a throw or a result below 1 is DeliveryFailed), then `map.Add` (a `ReleaseException` is MapRefused).
  - **`ReportEndAsync`:** `TryGetCloudJob`; if none, it returns false and sends nothing. Otherwise it sends one Update-Job-Status, reads it with `IAR.UpdateJobStatus`, then calls `Remove` and returns true.
  - Every job operation goes to `<JobServiceBase>/printers/<p>/jobs/<j>`.
  - `ToString` is `nameof`. There is no log line and no timer.
- **SPEC 5, CIC (item 502).**
  - CIC:88-92 is the first statement inside `using (response)`, before the status checks and before the body is read: `(response.RequestMessage ?? message).RequestUri?.AbsoluteUri` compared with `address.AbsoluteUri`, `StringComparison.Ordinal`, throwing `CloudIppException(AnswerRefused)`.
  - Because the check comes before the 401/403 branch, the token is kept on this refusal, as the kit says.
- **SPEC 5, item 503.**
  - CIE:4 is the kit's sentence, character for character.
  - CIC:40-41 now say "its copy is cleared when the call ends, and the header's string of it is not".
  - A grep for 'one exception of' over the 12 head files finds 0. STATUS reports the seat's own BASE control at 1.
- **SPEC 6, RRM.**
  - One "What it does" bullet (RRM:17-20).
  - Limits RRM:67-70 now say the job list reading, fetch, acknowledge, map add and end report are in `CloudJobService`, and that host wiring, delivery and the sweep timer remain later work.
  - L1-L6 were added as Limits bullets (RRM:82-92), as the kit's LIMITS heading asks.
- **CELLS.**
  - GJ01-GJ03: GJ03 has 8 rows, as listed.
  - CJ01-CJ07: CJ04 has 4 rows and CJ05 has two parts.
  - CX10 has 3 rows.
  - That is 23 cases, as predicted.
- **ANSWER-1.** The commit body's cell list carries "the uri-tag mutant is the unchecked-tag form".

## 3. Every comment, README line and the commit message checked against the code at head (Reader A item 2)
- **CIC:40-43 is true.**
  - `using var token` at CIC:55 clears the copy.
  - `Encoding.ASCII.GetString` at CIC:69 makes the header string, which is not cleared.
  - The 401/403 branch calls `Invalidate` (CIC:94-98).
  - A refused redirect leaves the token held (CIC:89-92).
- **CIE:4 is true.**
  - The argument exceptions are thrown at CIC:47-48.
  - The token holder throws `RegistrationException` (holder:70, 123, 127, 133) and `ObjectDisposedException` (holder:79, 125).
  - Cancellation is CIC:54, CIC:77-79 and holder:73.
- **CJS summaries are true.**
  - The CJS:8-14 summary is true. It names the job-uri as unmeasured.
  - The CJS:168 comment is true: the Acknowledge answer goes through `UpdateJobStatus`, which is `CheckCommon` only (IAR:57-61).
- **RRM:6** ("nothing here calls the cloud") is still true of the Release folder. The new bullet places `CloudJobService` "beside this library".
- **RRM L1** ("matched by no user ... NothingToRelease") is true:
  - `UserMatch` returns false on a null or empty uri (UserMatch:36-38).
  - `ReleasePlan.PullPlan` throws `NothingToRelease` when no job is left (ReleasePlan:64-66).
- **RRM L5** is true: `IppReader.DefaultMaxHeaderBytes = 1024 * 1024` (IppReader:27).
- **The commit message** is true clause by clause against the code and cells above: subject, what changes, L1-L6, the cells and the mutant note.
- **Programs over the 999 added lines and the commit message**, with each control firing:
  - `X4nn`: 0, and `B3nnn`: 0.
  - Non-ASCII: 0.
  - Person and seat words (kam, kamil, kreiser, product owner, ruled, ruling, decided, coordinator, tuesday, wednesday, friday): 0.
  - Real-host pattern: 0.
- **Commit identity:** the commit's author is `Kam Kreiser <kamil.kreiser@datasec.com.au>`.
  - This equals the repository's own `user.name` and `user.email` (`git config` in `2_Project_Files`) and the author of the earlier lane commit at `heads/b3050a`.
  - Main's commits show `kamilDatasec` because GitHub writes the squash merges.
  - Its `Co-Authored-By: Claude Opus 5.5` trailer is present on 10 of the last 10 main commits.
  - Neither is a person-name finding.
- **Who decided (commission item 9):**
  - No comment, README line, test name or commit line in the diff attributes a ruling to Kam or the product owner. The grep found 0 hits.
  - The kit's sources read as cited:
    - CLARIFICATIONS:4466 is C-392, the product owner's words of 2026-12-11 10:08:20 ("... Please build universal print and everything else you can.").
    - CLARIFICATIONS:4472 is C-393, "The coordinator's design call ..., not the product owner's word".
  - ANSWER-1 names itself "my ruling, not the product owner's". Nothing is misattributed.

## 4. Gates relayed from STATUS and lane logs (Reader A item 3). Relayed, NOT re-run by this reader.

| Gate | Kit prediction | Measured, from the lane logs | Result |
|---|---|---|---|
| S0 | (measured by the seat) | 577, failed 0 (`logs/base-up.log`) | - |
| Red-first | S0+23 = 600, failed 22 | 600, failed 22 (`logs/red1.log` shows "failed: 22"; the set is from STATUS) | = predicted |
| Step 3 | UniversalPrint.Tests 600, failed 0 | 600, failed 0, 0 warnings (`logs/green1.log`) | = predicted |
| Mutants | 10, as amended by ANSWER-1 | See below | = ruled |
| Whole run | T 6591+23 = 6614 | total 6614, failed 0, skipped 4 (`logs/whole.log`) | = S2 |
| Rules | 1308+7 = 1315 | RULES clean (1315 files) | = S2 |
| Hosted | S2 values | See below | PASS |

**Mutants** (`logs/mutants.out` and `logs/mutants_q.out`; each compiled with 0 errors, then undone byte-equal):
- Seven matched the prediction exactly:
  - mNoRedirectCheck: CX10 "another path" and "another host"
  - mSkipStateFilter: CJ01
  - mNoDupJobId: GJ03 "jobidtwice"
  - mNoFetchIdCheck: CJ04 "fetched other id"
  - mKeepOnEnd: CJ06
  - mSwallowCancel: CJ07
  - mNoZeroPrinterId: CJ05
- mJobStateRange: {GJ03 "state10", U14 "state10"}. ANSWER-1 accepted this superset.
- mAckAfterDelivery: {CJ03, CJ04 "acknowledge refused", CJ04 "delivery throws", CJ05, CJ07}. ANSWER-1 accepted this superset.
- mUriTagUnchecked: {GJ03 "useruritag"}. ANSWER-1 put it in place of mUriTagLax, and mUriTagLax's log is kept as the record.

**Hosted:** run 48809382015, attempt 1, from `logs/hosted.out`. Its last line is `HOSTED e3cc1f80...: PASS`.
- total 6614 on both legs.
- skipped 4 on linux and 21 on windows.
- failed 0, 0 warnings and 0 errors.
- GUARD 50 and 51.
- rules ran 168 tests, floor 168, RULES clean (1315 files).
- secret-scan: the planted controls fired and "no leaks found" appears 3 times.

**Not run anywhere:** the print service, any registration or tenant, any device, the delivery, and CodeQL (which runs on the PR).

## 5. Choices the spec left open, judged by the kit (all Info)
- **I1.** `IsBase` (CJS:209-218) also refuses white space anywhere and '@' anywhere in the text, not only in the user part. This is stricter than SPEC 4 and refuses more, never less. It sits within "holds a user". Accepted.
- **I2.** The Acknowledge-Job answer is held only to the common check, through `IAR.UpdateJobStatus` (CJS:168-169). SPEC 4 names no reader for it, and Acknowledge-Job's answer carries no job group. The comment says so. Accepted.
- **I3.** Fetch and Acknowledge turn only `CloudIppException` and `IppAnswerException` into stops (CJS:150, 171). `RegistrationException`, `ObjectDisposedException` and `ArgumentException` pass as thrown. If one is thrown at job n>1, the counts in the outcome are lost while the map still holds jobs 1..n-1.
  - Stamp S1 names a passed-through `RegistrationException` as outside this lane's frame.
  - This is a limit for the wiring lane (UP-B), which should read the map rather than the outcome in that case.
- **I4.** The redirect check comes before the 401/403 branch. A redirected 401 is therefore `AnswerRefused` with the token kept, not invalidated. This is consistent with SPEC 5 ("the token kept").
- **I5.** The CXT class summary moved from "CX01 to CX09" to "CX01 to CX10" (CXT:15). The SPEC does not name this line, but it is the cell list of an owned file and the edit keeps it true. Accepted.
- **I6.** RRM:72-73 ("The host's duty is a Sweep on a timer and a Remove at each job's end; no host creates a JobMap yet, so neither is called") is still true: no host creates a map or calls `ReportEndAsync`. UP-B should reword it when the host calls `ReportEndAsync`.
- **I7.** BACKLOG items 502 and 503 are fixed in code, but `BACKLOG.md` is not edited because it is not an owned path. That is for a records pass. Item 502's other half, a host handler with `AllowAutoRedirect=false` and a cell for it, is still owed by the wiring lane.
- **I8.** ANSWER-1 records a limit of cell GJ03 "useruritag": the row checks the fault and the attribute name, not which group refused. No code change is due.

Also noted, with no finding: the kit's size is 23715 B by `wc -c` against S1's 19004 B. The seat recorded this. 19004 B was the drafter's size before the Stamp lines were filled in.

## Findings
- **Blocker:** none.
- **Major:** none. That includes no misattribution of a ruling to the product owner.
- **Minor:** none.
- **Info:** I1-I8 above.

## PR BODY

**Universal Print: the job list reader and a cloud job service over fakes**

This change is in the libraries only. It adds no host wiring and no new route, and it sends nothing to the print service. Every new cell runs over the in-process HTTP handler, the scripted token issuer and a scripted delivery.

**What changed (12 files: 7 added, 5 modified; no csproj, lock or solution change)**
- **`IppListedJob` (new record, `Datasec.Suite.UniversalPrint/Ipp`):** one job as a Get-Jobs answer lists it. It holds the job id, state, name, originating user name, originating user uri and impressions.
- **`IppAnswerReader.GetJobs`:**
  - It reads every job group of a Get-Jobs answer in wire order. An answer with no job group gives an empty list.
  - Each group is held to the Fetch-Job rules: job-id from 1, job-state from 3 to 9, name values for the job name and user name, a uri for the user uri, and a count for the impressions.
  - A single group outside those rules, or a job-id that appears in two groups, refuses the whole answer. The `IppAnswerException` names the fault and the attribute, and never a value.
- **`CloudJobService` (new, `Datasec.Suite.UniversalPrint.Cloud`)**, with `CloudJobServiceOptions`, `ICloudJobDelivery`, `CloudReleaseStop` and `CloudReleaseOutcome`:
  - **Constructor:** it refuses a base that is not an absolute https address, or that holds a user, query, fragment or trailing slash. It also refuses held states that are empty or outside 3 to 9.
  - **`ListHeldAsync`:** one Get-Jobs to the printer address. It keeps the jobs in a held state as `HeldJob` values.
  - **`ReleaseAsync`:** takes a plan's jobs in order through Fetch-Job, Acknowledge-Job, the delivery seam and `JobMap.Add`.
    - Fetch-Job must return the job asked for, in a held state.
    - At the first stop it sends nothing more. The stops are FetchRefused, AcknowledgeRefused, DeliveryFailed (a delivery that throws or gives no printer job id) and MapRefused.
    - The outcome counts the jobs released and not released.
    - The caller's cancellation is thrown, never turned into a stop.
  - **`ReportEndAsync`:** one Update-Job-Status for a mapped printer job, then the map entry is removed. An unmapped job sends nothing, and a refusal keeps the entry.
  - Every job operation is posted to its job-uri. `ToString` is the type name. The service writes no log line and runs no timer.
- **`CloudIppClient`, backlog item 502:** an answer whose request address is not the address sent (a handler that followed a redirect) is refused as `AnswerRefused`, and the held token is kept. When the answer has no request message, the sent message is read instead.
- **Backlog item 503:** the `CloudIppException` summary now calls it the client's own exception, and says a call can also throw argument, registration, disposal and cancellation exceptions. The `SendAsync` summary now says the token's copy is cleared when the call ends, and the header's string of it is not.
- **Release README:** the service is named. The job list reading, fetch, acknowledge, map add and end report are no longer later work. The host wiring, the delivery and the sweep timer still are.

**Cells (23 new)**
- GJ01: two job groups read in wire order, with every field.
- GJ02: no job group gives an empty list.
- GJ03: eight answers, each refused whole, naming the fault and the attribute and no value.
- CJ01: the list is one POST to the printer address with the builder's request. A job in state 5 is left out, and pages come from impressions.
- CJ02: the constructor refusals.
- CJ03: a Pull plan of two jobs, each fetched, acknowledged, delivered and mapped in order.
- CJ04: at the first stop (another id fetched, state 5 fetched, acknowledge refused, delivery throws) nothing more is sent.
- CJ05: a printer job id of 0 is a delivery failure, and a printer job already mapped is a map refusal.
- CJ06: the end report.
- CJ07: a cancelled release throws, and no text names an id, a user or a job.
- CX10: an answer for another path or another host is refused and the token kept; the same address is read.

**Measured (the seat's runs, relayed)**
- **UniversalPrint.Tests:** 577 at base. The red-first run, with the cells written before the code, was 600 with 22 failed, as predicted. With the code it is 600 with 0 failed and 0 warnings.
- **Mutants:** ten, each failing its cells. The uri-tag mutant is the unchecked-tag form. The state-range mutant also fails the existing Fetch-Job cell U14. The acknowledge-after-delivery mutant also fails CJ05 and CJ07.
- **Whole solution:** 6614 tests, 0 failed, 4 skipped.
- **Repository rules:** clean, 1315 files.
- **Hosted run 48809382015:** linux, windows, rules and secret-scan all succeeded. Total 6614 on both legs, 0 failed; skipped 4 on linux and 21 on windows; rules 168 tests at floor 168; no leaks found.
- **CodeQL:** read on this pull request.

**Limits**
- **L1:** what a Get-Jobs answer carries is unmeasured, and the request asks for no attribute by name. If a job carries no originating user value, no user matches it, so a Pull plan of only such jobs is NothingToRelease.
- **L2:** the addresses of the job operations are unmeasured. Each is posted to its job-uri.
- **L3:** if a job is acknowledged and its delivery then fails, the job is left with the service. No Update-Job-Status is sent for it.
- **L4:** the printer id must be the registration's own printer. That is the caller's duty.
- **L5:** no answer is bounded beyond `IppReader.DefaultMaxHeaderBytes` (1 MiB).
- **L6:** the delivery seam has no implementation. The document path is later work.

**What is NOT wired or run**
- **Not wired:**
  - No host creates a `CloudJobService` or a `JobMap`, and nothing calls `ReportEndAsync` or `Sweep`.
  - No `ICloudJobDelivery` implementation exists.
  - The host's HTTP handler, which should be built with `AllowAutoRedirect=false` and given a cell (the wiring half of item 502), is later work.
  - `BACKLOG.md` items 502 and 503 are not ticked in this change.
- **Not run:** the print service, any registration or tenant, any device.
- Not deployed; not wired.

VERDICT B3113A: GO
