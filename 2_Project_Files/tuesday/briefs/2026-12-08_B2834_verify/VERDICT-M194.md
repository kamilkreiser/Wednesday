# VERDICT B2834-M194 (G2, round 1 of 2) - read only, no build, no test run
No security-shaped finding. Gate stays G2.

Re-read myself (git in the seat's clone, read verbs only): HEAD 12ca72f3135ca78caa08a347f12b89ec5b5b318d, parent = 7b6240b55df91e3ddfe546cb501908b416e7dfde (rev-parse HEAD^); `git diff --name-status` main..HEAD = one line `A tests/MpsCalc.Api.Tests/TwoTierStoreGovernedStartTests.cs`. No hosted CI has run on this sha (the seat says 0 Actions runs; they come with the PR); not hunted.

## FOUND
1. Minor, TwoTierStoreGovernedStartTests.cs:21-28 with GateB41Start.cs:14-23: StoreSnapshot() returns [] both for an absent store and an empty store directory, so "registers nothing" would not notice a refused first start that left only an empty directory. The seat already says so (records-note). Not a defect of the cells as asked.
2. Minor, :75-86 (G2[text]): the control `Parse is null` does not show WHY the parse fails. Only tierModel differs from the valid document, so it is derived, not proven. G2[text] pins the parse refusal at the start, which is exactly what the kit asked (kit table row G2: `text`: Parse is null). Gap to name, not a kit miss: no mutant reds it (the refusal is at SourceDocumentChecks.Parse :419-450, outside the mutated lines 471 and ReferenceData:28).
3. Minor, :92-105 (G3): the control proves ActiveSourceSet.From throws "must share one tier model" (ReferenceData.cs:28-31) but not that the file parses; it is the engine read that refuses, as intended. Only the devices-ThreeTier/options-TwoTier direction is pinned (kit's design; the other direction is also refused by EngineRead :471).
4. Info: no secret-shaped literal, key, token or real address in the file (grep for B-number, seat id, name, "@", token, key, 32+ char runs: no hit; no non-ASCII). Commit body is the Co-Authored-By trailer only. The commit identity is the configured one (metadata, not repository text).

## ANSWERS (code, file:line)
1. Tests-only: YES. One file added; no `src/` path. G2 premise holds.
2. Order: AssertGovernedStartRefuses (:21-28) writes the file, snapshots, then StartRefusal (GateB41Start.cs:36-42) uses Assert.ThrowsAny on host.CreateClient and requires "Start refused"; then Contains the "does not read" sentence (:26), then snapshot equal. A start that silently succeeds throws "No exception was thrown" before any control runs. Controls come after in every cell (:64, :78-86, :102-104). A cell cannot pass with the start succeeding.
3. Can each fail: G1, G2[number], G3 yes (seat's MU1/MU2/MU3 reds; mutated lines are real: SourceDocumentChecks.cs:471, ReferenceData.cs:28). G2[text] cannot be failed by those mutants (see FOUND 2). MU1 also reds A1-A4 as expected from the code: the comment at SourceDocumentChecks.cs:465-468 says every read path (store file, start, stage, activate, rollback) passes through that one line; the A cells use the same EngineRead line. MU1 is the kit's line, not broader; the kit's G selector prediction (G1, G2[number]) matches, the extra reds come from the wider MPSCALC_442_ selector the kit also ordered.
   Note the `2` row: TierModel has only ThreeTier=0 and TwoTier=1 (SourceVersion.cs:31-37), so 2 is undefined; the store's JsonStringEnumConverter allows integers (ReferenceStore.cs:18, default), so it parses, as the control states.
4. Subject claims: "two-tier" = G1; "unknown tier models" = G2[text] ("FourTier") and G2[number] (2); "disagreeing" = G3.
5. No landed test weakened, renamed or deleted: diff is one added file (A only).
6. None found (FOUND 4).
7. NO, it does not close the residue. Nothing in the subject, body or test summary claims closure; the seat's records-note says the row does not close (operator words, start over an already Active two-tier version, adoption of another process's version, validation through its route all stay open). None of those has a cell here.

## TESTED
Whole diff read; commit message; parent and name-status by git; the start path SourceLifecycle.cs:250-272, 340-372; Parse and EngineRead; ReferenceData.cs:20-42; enum; JSON options; helpers (Host, StoreSnapshot, StartRefusal, TwoTierStores.Of); kit, drafter report, STATUS, evidence records-note, PR text, name compare; grep for secrets, names, non-ASCII; no name collisions for the three new members by git grep.
## NOT TESTED
Build, test run, mutants (the seat's reds are claims read from its STATUS and trx names, not re-run); hosted CI and CodeQL (none exist); a document with no tierModel (outside the frame, per stamp).
## HOW
`git -C <clone> rev-parse/diff --name-status/show/grep` and file reads; no fetch, checkout or write in the clone; no GitHub call.

GATE B2834-M194: GO WITH FINDINGS
