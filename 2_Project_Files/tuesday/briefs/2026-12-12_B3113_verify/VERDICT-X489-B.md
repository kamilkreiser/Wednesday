# VERDICT X489 Reader B (B3113, adversarial security): GO, written after `date` printed Sat 12 Dec 2026 02:20:01 AEDT

Reader B, Opus, read only. The one file written is this one. Scratch copies of the head files went to my session scratchpad. Nothing was written under `!CODING`. No build or test was run, no GitHub write was made, and no `4_Credentials/` or `3_Access_Keys/` file was opened.

## Subject, by GET (02:17:18 AEDT, GH_CONFIG_DIR = the OXPd_2 project's path)
- **Refs.** main = `16066f1a7907f116d255acfae6a6fecd4f98d05f`. Branch `b3110a/x489-universal-print-job-list-and-release-core` = `e3cc1f80e08235dbaa807a656de5ed945077b58e`.
- **Compare main...e3cc1f80.** Ahead 1, behind 0, merge base 16066f1a. The 12 files:
  - M `src/Datasec.Suite.UniversalPrint.Cloud/CloudIppClient.cs`
  - M `src/Datasec.Suite.UniversalPrint.Cloud/CloudIppException.cs`
  - A `src/Datasec.Suite.UniversalPrint.Cloud/CloudJobService.cs`
  - A `src/Datasec.Suite.UniversalPrint.Cloud/CloudJobServiceOptions.cs`
  - A `src/Datasec.Suite.UniversalPrint.Cloud/CloudReleaseOutcome.cs`
  - A `src/Datasec.Suite.UniversalPrint.Cloud/ICloudJobDelivery.cs`
  - M `src/Datasec.Suite.UniversalPrint/Ipp/IppAnswerReader.cs`
  - A `src/Datasec.Suite.UniversalPrint/Ipp/IppListedJob.cs`
  - M `src/Datasec.Suite.UniversalPrint/Release/README.md`
  - M `tests/Datasec.Suite.UniversalPrint.Tests/Cloud/CloudIppClientTests.cs`
  - A `tests/Datasec.Suite.UniversalPrint.Tests/Cloud/CloudJobServiceTests.cs`
  - A `tests/Datasec.Suite.UniversalPrint.Tests/GetJobsAnswerTests.cs`
- **Owned paths.** These 12 are the kit's 12 OWNED paths (7 A, 5 M), with no other path: no csproj, lock or solution file, and nothing under `src/Datasec.Suite.Server/`.
- **Check-runs on e3cc1f80.** windows, linux, rules and secret-scan are all completed success. CodeQL is not run on a branch push; it is read on the pull request.
- **Who decided.** A grep of the diff and the commit message (73 lines) for kam, owner, rul, decid and C-39 finds no hit that attributes a ruling. No text in the diff names Kam or the product owner. CLARIFICATIONS C-392 (Kam's 10:08 words) and C-393 (the coordinator's call) are not cited in product text. Nothing is misattributed.

## Relayed, not re-run (the seat's STATUS against the kit and ANSWER-1)
| Gate | Relayed result | Against the kit |
|---|---|---|
| S0 | 577 | — |
| Red-first | 600 total, 22 failed | = S0 + 23 and failed 22, as predicted |
| Step 3 | UniversalPrint.Tests 600, failed 0 | as predicted |
| Mutants | 10 of 10 | as ruled by ANSWER-1 |
| Whole run | 6614, failed 0, skipped 4 | = S2 T 6591 + 23 |
| Rules | 1315 clean | = 1308 + 7 |
| Hosted | run 48809382015, PASS | — |

- **Mutants, from the lane's `logs/mutants.out` and `logs/mutants_q.out`.**
  - Seven red sets match the kit as written.
  - mJobStateRange also kills U14.
  - mAckAfterDelivery also kills CJ05 and CJ07.
  - The uri-tag mutant is the unchecked-tag form (mUriTagUnchecked), red GJ03 "useruritag" only.
  - Each mutant was undone byte-equal.
  - The ANSWER-1 limit of row GJ03 "useruritag" (it checks the attribute named, not which group refused) is noted. It is not a security gap, because the uri value of a valid group is read by `OptionalUri`, which takes the uri tag only (`IppAnswerReader.cs:205`).

## Reader B job 1: who chooses the values
- **Job id.**
  - `GetJobs` reads it by `JobIdAndState`, which takes an integer of 1 or more (`IppAnswerReader.cs:88`, `:133-137`). A job id in two groups refuses the whole answer (`:89-92`).
  - `ListHeldAsync` copies it into `HeldJob.CloudJobId` (`CloudJobService.cs:65`). `ReleasePlan.For` refuses a repeated id or an id of 0 or below (`ReleasePlan.cs:37`).
  - Fetch-Job goes to the plan job's id, and its answer must name that same id in a held state (`CloudJobService.cs:156`, cell CJ04 "fetched other id"). A Fetch-Job for one job therefore cannot release another.
  - The job address is built from an int, so the service cannot inject anything into it (`:206-207`).
- **Ownership.**
  - Only `job-originating-user-uri`, read by `OptionalUri` with the uri tag only (`IppAnswerReader.cs:99`, `:205`), becomes `HeldJob.OriginatingUserUri` (`CloudJobService.cs:65`).
  - `job-originating-user-name` is read but dropped. No value from the request or the caller reaches the owner field. `UserMatch` (unchanged) decides.
  - A name-tagged user uri refuses the answer (GJ03 "useruritag").
  - A hostile service can still name any owner. That is inherent: the service is the source of truth for ownership, which is the kit's SECURITY C3 premise.
- **Exception messages.**
  - `IppAnswerException`'s message is built from the fault, the numeric status and a literal attribute name only (`IppAnswerException.cs:27-33`).
  - The `CloudIppException` messages are fixed (`CloudIppException.cs:19-27`).
  - The two ctor `ArgumentException` messages are fixed text (`CloudJobService.cs:29-31`, `:38`).
  - GJ03 and CJ07 assert that no id, user, job name, host or registration appears in these messages.
- **ToString and logs.**
  - `CloudJobService.ToString` is fixed (`:129`).
  - No log, Console or Trace call was added (grep of the added lines).

**Finding B-1 (Minor): `IppListedJob` has the compiler's record `ToString`.**
- `IppListedJob` (`IppListedJob.cs:12-18`, new and public) is a positional record. Its `ToString` therefore prints JobName, OriginatingUserName and OriginatingUserUri: user PII taken from an untrusted answer.
- Nothing in this lane formats it, so no value reaches a text today.
- The kit's SECURITY line "No value reaches an exception message or ToString" holds for the lane's sinks (GJ03, CJ07), but not for this type as a type.
- The comparison:
  - `HeldJob` masks its `ToString` (`HeldJob.cs:11`).
  - `IppFetchedJob` at BASE has the same unmasked shape (`IppFetchedJob.cs:16-24`).
- SPEC 1 is closed and names the record without a mask, so the seat was right not to add one.
- For the records and UP-B: mask both records' `ToString` (a later lane), or never log a listed or fetched job.

## Reader B job 2: redirects (item 502)
- **Where the check sits.** `CloudIppClient.cs:89`: `string.Equals((response.RequestMessage ?? message).RequestUri?.AbsoluteUri, address.AbsoluteUri, StringComparison.Ordinal)`.
  - It runs inside `using (response)`, before the 401/403 check and before the body is read.
  - So a redirected 401 or 403 does not drop the token: the refusal is `AnswerRefused` and the token is kept, as the kit says (SPEC 5, cell CX10, which asserts that issuer calls stay 1 and that token 1 is resent).
- **AbsoluteUri, ordinal.** This matches the kit.
  - A scheme change (http) is refused.
  - A port change (8443) is refused.
  - A path change, including a change of path case, is refused.
  - A change of host case, or an explicit `:443`, normalises to an equal string and is read. That is the same endpoint, so it is harmless.
- **A null `RequestMessage`.** It falls back to the sent message (the kit's form). Every other CX cell exercises it, because the fake sets no `RequestMessage`.
  - A handler that rewrites the sent message's `RequestUri` but returns a null `RequestMessage` is still caught, because the fallback reads the mutated message.
- **A null `RequestUri`.** It compares unequal and is refused (fail closed).

**Info B-2: the check runs after the request has gone.** It refuses the answer only after the request (IPP body and Bearer header) has gone to wherever the handler went.
- Whether the handler strips Authorization on a redirect is the handler's behaviour and is UNMEASURED here.
- A custom handler that follows a redirect on a new message and returns a null `RequestMessage` would pass the check.
- For UP-B: build the handler with auto-redirect off. The kit's fix shape (b) accepts this as a library-side check.

**Info B-3: a relative `RequestUri` escapes unwrapped.** If a handler sets a relative `RequestUri` on the answer's request message, `.AbsoluteUri` throws `InvalidOperationException`. That escapes unwrapped rather than as `CloudIppException`.
- Nothing more is sent, so it still fails closed.
- Only a caller-supplied handler can do this.
- Untested rows: a changed scheme or port (the code handles both by AbsoluteUri inequality).

## Reader B job 3: release order and stops
Order, `CloudJobService.cs:142-201`: Fetch-Job, held-state and id check, Acknowledge-Job, delivery, printer job id of 1 or more, `map.Add`.

- **Mapped but not delivered:** impossible. `map.Add` runs only after a delivery returned 1 or more (`:187-194`).
- **Delivered twice within one release:** impossible. There is one delivery per plan job, and the plan refuses repeated ids.
- **Acknowledged with no record:** this happens on DeliveryFailed (`:181-190`), which is Limit L3, and the code does exactly what L3 says: nothing is sent after it.
- **No send after a stop.** Every stop returns at once, and `ReleaseAsync` returns at the first stop (`:96-99`).
- **Cancellation.** It is thrown at every step, never turned into a stop. The delivery filter rethrows only the caller's own cancellation (`:181`).

None of these is a finding, because the code does what the Limits say. The following are Info for UP-B and the PR body (limits not written in L1-L6):

**Info B-4: MapRefused after delivery.** The job is acknowledged and delivered but not mapped, so its end is never reported. That is SPEC 4 as written (CJ05 row 2), but no Limit names the consequence.

**Info B-5: cancellation between Acknowledge-Job and delivery.** It also leaves an acknowledged job with the service, like L3. The same holds for an Acknowledge-Job that the service applied but whose answer was lost (`SendFailed` and the like give AcknowledgeRefused).

**Info B-6: no in-flight or already-mapped guard before Fetch-Job.**
- A retry of a plan, or two concurrent releases that list the same still-held job, would fetch, acknowledge and deliver it again. Only then would `map.Add` refuse it (AlreadyMapped, so MapRefused): the job would print twice.
- The kit fixes `map.Add` last and requires no pre-check.
- For UP-B: check `TryGetPrinterJob` before releasing, or serialize releases per registration.

**Info B-7: an exception that passes through ends the release without an outcome.** A `RegistrationException`, `ObjectDisposedException`, a `UriFormatException` from a bad `printerId`, or B-3's `InvalidOperationException` passes through `ReleaseAsync` and leaves no outcome.
- The jobs already released stay mapped (the map is the truth), and nothing more is sent.
- The Stamp's OUTSIDE THE FRAME already names `RegistrationException`.

## Reader B job 4: fail closed
- **Each refusal path sends nothing more:**
  - the ctor refusals (base rule, held states 3 to 9);
  - the client's host, token and answer refusals;
  - the reader refusals;
  - the fetch id and state check;
  - the acknowledge refusal;
  - the delivery throw or a result below 1;
  - the map refusal;
  - `ReportEndAsync`, which on an unmapped job returns false with 0 calls and on a refusal throws and keeps the entry (`:116-126`, CJ06).
- **No check the kit requires is missing.**

Info for UP-B (limits, not findings):

**Info B-8: `printerId` is not validated.** It is joined raw into the address (`:55`, `:207`).
- Dot segments are normalised by `Uri`. `?` or `#` are refused by the client's `IsAllowed`. The host cannot change, because `/printers/` comes first.
- So it can only reach another path on an allowed host. That is Limit L4, the caller's duty.

**Info B-9: `ReportEndAsync` takes the registration and cloud job from the map, but `printerId` from the caller (L4).** A wrong `printerId` would post a status for that cloud job to another printer's job address under the mapped registration's token.

**Info B-10: `deviceSerial`, `deviceHost` and `devicePort` are not validated before Fetch-Job.** A serial that `map.Add` refuses as key text is found only after a delivery, which gives MapRefused with the job printed and not mapped.

**Info B-11: `HeldStates` may be configured to include Processing to Completed (3 to 9 allowed by the kit).** An admin who lists 5 to 9 would release jobs that are not held.

**Info B-12: no bound on the count of job groups beyond the 1 MiB header bound (L5).** `ReleasePlan`'s cap bounds the release, not the list.

**Info B-13: the request id counter would wrap after 2^31 calls per instance.** That is practically unreachable.

## Summary
- Blocker 0, Major 0, Minor 1 (B-1, the unmasked record `ToString` of a new public type, with no sink in this lane and SPEC-fixed), Info 12 (B-2 to B-13; B-4 to B-12 are limits for UP-B and the PR body).
- The redirect check is exact and keeps the token. A Fetch-Job cannot release another job. Ownership comes from the answer's uri-tagged value only. Every stop ends the sending.

VERDICT B3113B: GO
