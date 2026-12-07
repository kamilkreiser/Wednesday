VERDICT: GO WITH FINDINGS

# B2757 G1 gate, MPS PR 243, seat M191 (MPSCALC-442 refusal half)
Reviewer: read-only G1, 2026-12-07 19:20 to 19:34 AEDT. PR 243 head 6ef17168b7175d460cf110d2a46718097dd3d737, base main 4494f2d9bbba40eff816731660e605a1e0e56b72 (compare by GET: ahead 1, behind 0, 2 files; PR additions 147, deletions 0; main still 4494f2d9 at 19:20).
Instruments: `git show/grep/diff` in the seat clone at the head sha; `gh api -X GET`; python over the seat's trx files (read only). No dotnet run by me.

None of the findings blocks the merge. All are LOW: gaps in tests or wording, not a fail-open.

## Answers

(1) Census: YES, every API path that reads a store reaches EngineRead.
- Instrument: `git grep -n -E 'EngineRead|ActiveSourceSet\.From|ReferenceStore\.(Load|Read|Deserialize)|ReferenceStoreDocument' <head> -- src`, plus a second sweep over `src/MpsCalc.Api` for `ReferenceStore|ToReferenceData|LoadDocument(|LoadVerified(|ReadAllBytes|Deserialize<`. Control: the same grep finds the 5 kit callers and the importer and parity users, and `ReferenceStore` appears in 17 src files.
- `ActiveSourceSet.From` is called only at src/MpsCalc.Api/Sources/SourceDocumentChecks.cs:465, which is inside EngineRead. `ToReferenceData` is called only at ActiveSources.cs:39, which is inside From. So no API code builds a ReferenceData from a store without EngineRead.
- The readers of a store document are:
  - The store file: ActiveSources.cs:210, `Read`. It is also the reread path through `ReopeningActiveSources` (ActiveSources.cs:240-253).
  - Governed start, new reference file: SourceLifecycle.cs:361.
  - Governed start, Active version: SourceLifecycle.cs:394, then LoadVerified, then :1017.
  - Validate: SourceLifecycle.cs:485, then `Run` at :492, then SourceDocumentChecks.cs:112.
  - Activate and rollback: SourceLifecycle.cs:553, then :563.
  - Cross-process adoption of another server's Active version: SourceLifecycle.cs:791, then LoadVerified, then :1017. The kit did not list this path, but it is covered.
- Stage (SourceLifecycle.cs:439) only parses and stores a Draft (`Infos`, with no prices and no ReferenceData). It does not price. A two-tier Draft can still be staged; Validate later fails it with DATA-IMP-002, and activate refuses it. DERIVED by code read. This is correct for this property.
- Importer and parity code (src/MpsCalc.Import) are not API paths. The ticket scope is the API.
- Nothing that loads or prices from a store is outside the check.

(2) Fail-closed: YES.
- The check is `set.Reference.TierModel != TierModel.ThreeTier` (SourceDocumentChecks.cs:471), so anything that is not ThreeTier is refused.
- `ReferenceData.TierModel => DeviceSource.TierModel` (src/MpsCalc.Engine/Reference/ReferenceData.cs:52).
- Device and option sources that disagree: the ReferenceData constructor throws ArgumentException (ReferenceData.cs:28-31). `IsDocumentFault` treats that as a document fault (SourceDocumentChecks.cs:490), so the result is null and the store is refused.
- An unknown enum value:
  - `ReferenceStore.JsonOptions` uses the default `JsonStringEnumConverter()` (src/MpsCalc.Import/Store/ReferenceStore.cs:14-18), which accepts integers.
  - An integer such as 7 reads as (TierModel)7, which is not ThreeTier, so it is refused.
  - An unknown string throws JsonException, so it is refused.
- The default value (0, or the field left out) is ThreeTier by design (SourceVersion.cs:69, JsonIgnore WhenWritingDefault), so it is read as a three-tier store. That is correct.
- All of the above is DERIVED by code read. No cell covers the unknown-value or disagreeing-sources cases.

(3) Three-tier unchanged: YES. A5 is a real guard.
- For ThreeTier the change only adds a branch that is not taken, and returns the same `set` as before. DERIVED from the diff.
- Whole-run comparison, by my python over the seat's trx-base and trx-head files (3 trx each):
  - base: 4869 passed
  - head: 4875 passed
  - lost 0, status changed 0, added 6 (the MPSCALC_442 rows)
- A5 is red under MU3 (evidence/mu3.trx: failed 6 of 6, A5 included). The mutant file `before/SourceDocumentChecks.mu3.cs` differs from the head copy only at line 471 (`==`).

(4) Cells A1 to A4 and the mutants, by my parse of the evidence trx files. Each file is a distinct TestRun id with its own runDeploymentRoot.

| run | total | passed | failed | which rows failed |
|---|---|---|---|---|
| red (base code) | 6 | 1 | 5 | A1, A2, A3, A4 activate, A4 rollback (A5 passed) |
| green | 6 | 6 | 0 | none |
| MU1 | 6 | 1 | 5 | A1, A2, A3, A4 x2 (A5 green) |
| MU2 | 6 | 2 | 4 | A2, A3, A4 x2 (A1 and A5 green) |
| MU3 | 6 | 0 | 6 | all |

- Every run matches the kit's prediction.
- MU2's source (`before/ActiveSources.mu2.cs`) differs from the base copy by one added line after line 210. It is the mutant the kit describes.
- `before/SourceDocumentChecks.head.cs` matches the file at the head commit (`cmp` against `git show`).
- The seat's clone has a clean worktree with HEAD = 6ef17168.

(5) New wire names (property (c)): NONE.
- The source diff is 7 lines in SourceDocumentChecks.cs: one comment and an `if` that returns null.
- It adds no log message, enum, DTO, issue code or contract change.
- The refusals reuse existing text: the Unreadable log line (ActiveSources.cs:262), DATA-IMP-002 (SourceDocumentChecks.cs:114), the existing Unreadable 409 (SourceLifecycle.cs:565), and the existing "Start refused" sentences (SourceLifecycle.cs:362, 395).
- Instrument: `git diff 4494f2d9..6ef17168`.

(6) A running deployment whose active store is already two-tier.
- Hosted, in Entra mode: the governed store is refused in Entra mode (SourceLifecycle.cs:170-174), so a hosted site uses StoreFileActiveSources.
  - With a two-tier file, `Current` is null and the API logs the existing Unreadable warning.
  - Calculations then answer 503 SOURCES_UNAVAILABLE. The process keeps running; there is no crash loop.
  - The 503 lasts until a three-tier store is imported and the process restarts or rereads.
  - This is fail-closed and safe. DERIVED by code read (ActiveSources.cs:181-235, Program.cs:72-75).
- Governed store, DevStub (local development only):
  - An Active two-tier version, or a new two-tier reference file, raises InvalidOperationException "Start refused ..." (SourceLifecycle.cs:361-364, 394-399).
  - Program.cs:129-132 prints the message and exits 1. This is fail-closed. It would restart repeatedly only under a supervisor, which this mode does not have.
  - Cross-process adoption (:791) throws SourceStoreUnavailableException for that step. Nothing changes.
- Whether any deployment holds a two-tier store today: UNMEASURED. I did not read any store, by rule.

(7) Hosted checks on the head, by GET (check-runs on 6ef17168, final read at 19:33:45 AEDT): all 9 completed and success.
- CodeQL: "No new alerts in code changed by this pull request".
- Analyze: csharp, javascript-typescript, python and actions.
- dotnet (build Release, 0 warnings; test).
- web.
- python.
- package.
- Combined status API: 0 legacy statuses.
- Open code-scanning alerts on refs/pull/243/head: 0.
- PR 243: open, not draft, mergeable_state clean, head still 6ef17168.

## Findings (none blocking)

F1 LOW: some refusal paths have no test of their own (the instrument here is my code read).
- Governed start (SourceLifecycle.cs:361 for a new two-tier reference file; :394 for an Active two-tier version) has no cell. Neither does cross-process adoption (:791). The kit allowed "governed start or activate" for A4, and the seat chose activate and rollback.
- These paths refuse only because they also call EngineRead, which A2 pins (DERIVED).
- Validate is pinned through `SourceDocumentChecks.Run` (A3, TwoTierStoreRefusalTests.cs:72-85). The cell does not call the Validate route or check the FailedValidation state. The route calling Run is DERIVED (SourceLifecycle.cs:492).
- Suggested later cell: governed start with a two-tier reference file refuses with the existing sentence.

F2 LOW: the operator wording does not name the cause (SourceDocumentChecks.cs:468-470, ActiveSources.cs:262, SourceLifecycle.cs:362 and :395; code read).
- A two-tier store is reported as "not one the engine can read (not JSON, not the store format, or a row that is empty or repeated)", or as "does not read as a reference store document the engine accepts ... Re-import it".
- For a valid two-tier book that sentence is misleading, and re-importing the same book will not help.
- This is the choice ruled under Q-2 (no new text). It belongs to the names half or a later operator line.

F3 LOW: the cases in answer (2) have no test of their own (code read).
- Fail-closed for an unknown enum value and for disagreeing sources is DERIVED only. No cell covers an integer tierModel or device and option sources that disagree.
- The check uses only the declared device-source label. A software source's TierModel is not consulted. Software has no tiers, so this is benign; noted only.

F4 INFO: build times (seat logs `.tools/b2753c-m191/mu*-build.log`).
- The mutant builds report "Time Elapsed 00:00:00.81" and "00:00:00.88". That is fast for a recompile.
- The mutants' different red sets show that each binary did differ, so the mutants ran as stated.

## TESTED
- Diff 4494f2d9..6ef17168 read whole, both files.
- EngineRead and every caller listed in answer (1), read in full. ReferenceData.cs, SourceVersion.cs and ReferenceStore.JsonOptions read for the tier handling.
- Census by two greps over src at the head, with the control given in answer (1).
- Seat trx files:
  - red, green, mu1, mu2, mu3: counts and rows by outcome.
  - trx-base against trx-head: 4869 against 4875, lost 0, added 6.
- Mutant source copies diffed against base and head. Head copy compared to the commit with `cmp`.
- GitHub GET: PR 243 state and head, compare main...head, ref of main, check-runs, combined status, open code-scanning alerts on the PR ref.
- Kit and STATUS read whole.

## NOT TESTED
- Any dotnet build or test run by me. The red, green, mutant and whole-run results are the seat's trx files, which I parsed. The hosted dotnet job passing on the head is independent confirmation.
- The A4 Theory's planting helpers (PlantedVersions, ReplaceStoredBytes, AssertRefusedWith, in existing SourceLifecycleTests partials) were read only as far as their names. I did not check that they leave the registry unchanged; the existing helper asserts that by its name (UNMEASURED by me).
- The two governed-start refusals and cross-process adoption at run time (DERIVED only, see F1).
- Whether any deployment currently holds a two-tier store (UNMEASURED).
- The web and contract trees: not opened. No change touches them; the diff lists 2 files.
