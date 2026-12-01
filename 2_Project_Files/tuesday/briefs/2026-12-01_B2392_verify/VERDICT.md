GATE B2392: GO WITH FINDINGS @ 271e5a6 on main ccdc9ac

# B2392 G1 gate, round 1 of 2: OXPd_2 onboarding binding, head 271e5a68f1cdde430ca7c18353954809bb92f1db

Reviewer: read-only, in-session, Opus. Written 2026-12-01 at about 20:50 AEDT. No device, printer, tenant or Azure call was made. No dotnet, no test run, no lock. Nothing was written anywhere but this folder.

## What I read and how
- The commission, the kit (B2388D1, 217 lines, whole) and the seat's STATUS (239 lines, whole). I did not read the drafter report or the plan B2388D; I took the partition from the kit and checked it myself against GitHub's compares (below).
- `gh api -X GET` (GH_CONFIG_DIR = the project's): `compare/21764321...271e5a68` gave ahead 1, behind 0, 9 files: under `src/Datasec.Suite.Onboarding/` 2 added and 3 modified, and under `tests/Datasec.Suite.Onboarding.Tests/` 2 added and 2 modified. Every patch was read. I fetched the raw files at 271e5a68 (both new source files, both new test files, the README, both csproj files, both lock files, `Oxpd1Onboarder.cs`, `IOxpd1OnboardingDevice.cs`, `OnboardingItem.cs` KeyForm) and the adapter files the code calls (`Oxpd1Writer.cs`, `Oxpd1Client.cs`, `Oxpd1ClientOptions.cs`, `Oxpd1ReadResult.cs`, `Oxpd1Read.cs`, `Oxpd1NetworkCredential.cs`, and the landed `tests/.../Adapters.Oxpd1.Tests/StubDevice.cs`). I also fetched the base versions of the modified files.
- Main: `commits/main` is `ccdc9ac7f1fa32e6ebfa0a5087d627ff3296d8f4`. `compare/21764321...ccdc9ac7` gave ahead 1, 3 files, all under `src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/` and `tests/Datasec.Suite.Panel.OneDrive.Tests/`. `compare/ccdc9ac7...271e5a68` reads diverged, 1/1, and its files are the branch's 9 paths only. **The branch and main share NO path.**
- The lane `<project>/.tools/b2388-x164/` (read only): `logs/mutants.out`, the 8 `mt-*.log` files, `gate/mutants_x164.json`, `logs/s4-green-solution.log`, `s4-green-solution2.log` and `s5-test.log`. I ran `git -C <clone> grep` and `show` on commit 271e5a68 (reads only).
- The hosted run at 271e5a68: `check-runs` lists 4 runs (linux, windows, rules, secret-scan), each completed, success. I downloaded and read all four job logs myself (ids 142539811569, 142539811551, 142539811457, 142539811054).
- Project records: `CLARIFICATIONS.md` C-84 (lines 1068 to 1090) and its later readings at :1192 and :1202; `BACKLOG.md` items 229 (:1715) and 245 (:1835); `CLAUDE.md:82` (the landing rule).

## THE DEVICE WRITE (answered first)
- **What the binding writes.** `Oxpd1OnboardingDevice.WriteAsync` (`src/Datasec.Suite.Onboarding/Oxpd1OnboardingDevice.cs:77-98`) makes ONE call, `Oxpd1Writer.WriteAsync(call with { Execute = true })` (:91). That call goes through `Oxpd1Client.SendWriteAsync`, the client's internal method, as HTTPS POST with Basic `admin`, a pinned certificate, no redirect and no proxy (`Oxpd1Client.cs:112-122`, `:58-67`). The writes are HP's:
  - CertificateManagement `ImportCertificate` / `RemoveCertificate`: the CA's DER as base64.
  - Authentication `RegisterAuthenticationAgent` / `UnregisterAuthenticationAgent`: the agent registration. The record carries the agent service and the prompt page. When the payload has one, it also carries the network credential: `networkCredentials/userName` and `password`, sent in the clear inside the TLS body (`Oxpd1Writer.cs:930-968`).
  - UIConfiguration `RegisterTopLevelButton` / `UnregisterTopLevelButton`: **the home-screen button**, with its title, position, target URI and optional `initialPostQueryFormatString` (`Oxpd1Writer.cs:897-925`).
  The calls come from the landed factories, chosen in `Oxpd1OnboardingCatalogue.TryFind` (`Oxpd1OnboardingCatalogue.cs:67-97`).
- **No path in this change can run it against a real device or host.**
  - At 271e5a68 only `Datasec.Suite.slnx:19` and `:47` and the Onboarding test project name the Onboarding project. No other csproj and nothing in `.github`/`build` does: I ran `git grep` over `*.csproj`, `*.slnx`, `*.yml`, `build/` and `.github/`.
  - `Oxpd1OnboardingDevice` and `Oxpd1Onboarder` are referenced only inside `src/Datasec.Suite.Onboarding/` and `tests/Datasec.Suite.Onboarding.Tests/`.
  - Both hosted guards print the same publish counts as BASE: `GUARD: clean (34 files)` and `(35 files)`. The Server publish does not carry this library.
  - The code holds no host. The only host in the cells is `127.0.0.1` (`OnboardingBindingTests.cs:360`), and the stub binds `IPAddress.Loopback, 0` (`OnboardingStubDevice.cs:112`). The `*.example.test` URIs in the cells are payload text inside request bodies and are never dialled.
  - QB12 and QB13 use the landed in-memory `FakeOxpd1Device`.
  - **Every device answer in the cells is the stub's or the fake's.**
- **C-84 ("We ask again before any home-screen app is added").** This change builds the button write but runs it nowhere except the loopback stub. The FIRST caller that wires `Oxpd1OnboardingDevice` to a host, to the lab or to a real `Oxpd1ClientOptions` host is approval-class, under C-84 and cards K6/K7 (see F5).

## Findings (ranked)

**F1 (Minor): the agent shape rule's four refusal branches and the CA and button bounds have no cell.**
- FOUND: In `AgentKeys` (`Oxpd1OnboardingDevice.cs:108-140`), no cell drives the attribute check, the non-white-space / CDATA check (:110, :143-144), `ids[0].Parent != record` or `ids[0].HasElements` (:131). The same holds for `store.Sha256.Count <= MaxListed` (:53) and `records.Ids.Count <= MaxListed` (:62).
- TESTED: by reading QB02's eight rows (`OnboardingBindingTests.cs:63-117`): the 65-record row is agent only, and no row has an attribute, text, a nested `id` or an `id` with a child. Reverting any of these six conditions is one edit that leaves every cell green. That goes beyond the 8 mutants, and the STATUS names it honestly under P1 and NOT RUN.
- HOW: add QB02 rows (`agentattr`, `agenttext`, `agentnestedid`, `agentidchild`, `ca65`, `button65`) in a follow-up. Today every one of these branches fails closed (Unreadable, and the engine refuses before any write), so no write can result from the gap.

**F2 (Minor): the stub never lists an agent record in the shape the writer registers.**
- FOUND: The stub's agent listing echoes `id` only (`OnboardingStubDevice.cs:254`). The registered record holds `id`, `name`, localized strings, `authenticationAgent{uri,binding,networkCredentials,...}` and more (`Oxpd1Writer.cs:930-968`).
- The button listing, by contrast, echoes the registered children (:266), and the landed `StubDevice.cs` agent shape is also id-only (:529-540), so the stub follows its model. But no cell proves that a full record, with its sibling elements, is read as answered.
- TESTED: by reading. The rule needs exactly ONE `id` descendant, which is a direct child with no children. The writer's record meets that (one `id`, at :931; `uri`/`userName` are not `id`), so the rule should accept a full echo. That is DERIVED, not run.
- HOW: add a QB01 row whose agent record is the writer's register body echoed back. Separately, how a real device lists records stays UNMEASURED. A device that nests another `id` reads as Unreadable (fail-closed, README:90).

**F3 (Minor): the stub answers the CA store as base64 DER, not as base64 PEM, which is what HP's description says.**
- FOUND: `OnboardingStubDevice.cs:241`. The landed stub defaults to PEM (`StubDevice.cs:127-128`, `:418`).
- TESTED: by reading. `ReadCaStoreAsync` takes both forms (`Oxpd1Writer.cs:816-853`), and the adapter's own cells cover PEM, so the binding's cells exercise only the DER path.
- HOW: an `ExportAsPem` switch on the new stub and one QB01 row. Information-grade, because the decoding is the adapter's.

**F4 (Note, process): a landed Lab cell went red once, outside this lane.**
- FOUND: `logs/s4-green-solution.log:67` shows `Oxpd1WriteTests.V04_...(end: "401", expected: 6)` failing with exit 8 at `Oxpd1WriteTests.cs:147`. It ran with `--timeout-seconds 1` at load 15 to 25.
- It is green in `s4-green-solution2.log` and `s5-test.log` (each `failed: 0`) and on both hosted legs.
- TESTED: the branch's 9 paths do not touch Lab or its references (compare files). I read the logs myself.
- HOW: the records pass files an owed item for the 1-second bound in that row. It is not this change's.

**F5 (Note, for records): the binding is one constructor away from a device.**
- FOUND: `Oxpd1OnboardingDevice` is public and takes any `Oxpd1Client`.
- HOW: whichever lane first gives it a real host, issued credential or lab flag needs his word under C-84 (the home-screen button) and K6/K7 (any device write), and its kit must say so. This is what item 245's "Still owed" means by "a caller that issues the credential and registers the agent".

**F6 (Note): the lock-file deviation (STATUS DEVIATIONS 1) is accepted.**
- FOUND: each lock file gains `Serilog` 4.4.0 and `Serilog.Sinks.File` 7.0.0 as `CentralTransitive`, besides the project entries.
- TESTED: both contentHashes are byte-equal to the entries in `src/Datasec.Suite.Adapters.Oxpd1/packages.lock.json` at 271e5a68 (`git show | grep -c -F` gave 4). `Directory.Packages.props:10-11` already pins both. No `PackageReference` was added (csproj patches: S +3, T +1).
- HOW: none. This is what the one ProjectReference implies.

No Critical or Major finding.

## THE QUESTIONS, answered
**1. Secrets.**
- The admin password is only ever NAMED. `Oxpd1ClientOptions` takes a setting NAME (`Oxpd1ClientOptions.cs:22`). The client reads the value at each call through the caller's reader (`Oxpd1Client.cs:88`, `:114`). The binding holds no credential field (`Oxpd1OnboardingDevice.cs:18-20`). The cells' reader returns the synthetic value only for the synthetic name (`OnboardingBindingTests.cs:360-361`), so no configuration holds a secret.
- The network credential is a payload value held in memory in `Oxpd1SignInAgent.NetworkCredential`. Its `Password` is `internal`, and `ToString` is `Oxpd1NetworkCredential[redacted]` (`Oxpd1NetworkCredential.cs:44`, `:47`). Issuing it is outside the frame (F5).
- No secret can reach a log, a page, an exception text or a `ToString`:
  - The binding has no logging and no catch. Its texts are fixed (`Oxpd1OnboardingCatalogue.cs:59`, `Oxpd1OnboardingDevice.cs:102`). Its exception messages are constants (:46, :81; `Oxpd1OnboardingCatalogue.cs:40`).
  - The writer's result, which holds the shown envelope with a placeholder, is dropped. Only `Applied` is handed on (:92-97).
  - Listing keys are ids or hashes only.
  - QB11 (`OnboardingBindingTests.cs:293-325`) asserts all of this, with a positive control: the stub's recorded register body DOES hold the network password.
  - I found no path that bypasses it.
**2. Refusals before any write.**
- An undefined kind or action, or a null item, throws before any call (:44-47, :79-84).
- An item the catalogue does not hold is `No` with nothing sent (:85-88; QB06 asserts 0 requests).
- A missing secret ends `NoCredential` in the client before any connection (`Oxpd1Client.cs:114-119`). At the first listing that is Unreadable, and the engine returns `RefusedUnreadable` before any write. A write mid-run with the setting gone is `No` (QB05 `nosetting`: 0 requests).
- A malformed record or listing is Unreadable (QB02), and the engine refuses before any write (`Oxpd1Onboarder.cs:46-51`).
- Partial failure leaves a known state. The engine stops at the first non-Yes write and records `NotWritten` (No) or `MayBeWritten` (Unknown, a throw, or a cancellation) (`Oxpd1Onboarder.cs:79-93`, `:273-291`). The binding never retries and never swallows. The writer maps fault, 5xx, time-out and transport to `Unknown` (`Oxpd1Writer.cs:634-641`), and the undo removes Written and MayBeWritten rows in reverse order.
- What remains UNMEASURED and owed: a stopped undo does not read back (item 229; README:92).
**3. Do the cells drive the real binding, and could a cell stay green with one product edit reverted beyond the 8 mutants?**
- The cells drive the real binding: every QB01 to QB11 cell constructs the product `Oxpd1OnboardingDevice`/`Oxpd1OnboardingCatalogue` over a real `Oxpd1Client` to the stub. There is no helper copy.
- QB12 wraps the landed fake in a forwarding port (`OnboardingBindingTests.cs:429-445`) that only cancels after the first write. It drives the engine's real :74 check, so that deviation is honest.
- Yes, a cell could stay green with one product edit reverted, for the six conditions in F1. The other edits I checked, by reading, all turn a cell red: removing `Enum.IsDefined` in either method, dropping the `when` key guards in `TryFind`, mapping `No` to `Unknown`, and removing the button or CA outcome check (an empty Ids list would then answer). They are caught by QB11, QB06, QB05 and QB02 respectively.
**4. Mutants (read against their rows).**
- `mutants.out` ends `MUTANTS: 8 of 8 MATCH, 8 of 8 undone equal`.
- The `mt-*.log` red sets fit each row's behaviour:
  - mListAnyOutcome turns QB02 `ca500` red.
  - mAgentAnyElement turns `agentforeign` red.
  - mAgentNoBound turns `agentover64` red.
  - mAddDryRun turns QB03 (4 rows), QB05 (4 rows, by the single-request assertion), QB07 and QB11 red.
  - mRemoveAsAdd turns QB04 (3 rows), QB07 and QB11 red.
  - mUnknownAsYes turns QB05 `fault` and `status500` red.
  - mAbsentItemSends turns QB06 red.
  - mCatalogueNoRequest turns QB10's 3 refusal rows and QB11 red.
- Each mutant is one edit (the rows file, `gate/mutants_x164.json`).
**5. Hosted at 271e5a68 (logs read myself).**
- linux: `Test run summary: Passed!`, `total: 3801`, `failed: 0`, `succeeded: 3797`, `skipped: 4`, `GUARD: clean (34 files)`.
- windows: `total: 3801`, `failed: 0`, `succeeded: 3780`, `skipped: 21`, `GUARD: clean (35 files)`.
- rules: `Ran 121 tests`, `OK`, `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (952 files)`.
- secret-scan: `PLANTED-CONTROL secret-scan: rc 1`, `246 commits scanned`, `no leaks found`, `PLANTED-CONTROL neutral-scan: ... 25 of 25, rc 1`, `NEUTRAL-SCAN: stored objects 3000 ..., objects of this commit not among them 0`.
- `##[error]` lines: 0 in all four logs. CELL-WATCH lines: 0 on linux and 0 on windows. **No CELL-WATCH line to name.**
- The checkout fetched `271e5a68...` exactly. The `GUARD-WARN: development CA deny-list holds 0 fingerprints (owed)` line is the guard's standing line.
- CodeQL / Analyze: not run (a branch push starts no code scanning). It is owed to the pull request.
**6. The kit's G1 brief questions.**
- (a) Can a listing the rule should refuse reach the engine as answered? No, for every shape the code checks. Six branches have no cell (F1).
- (b) Can anything be written that the catalogue does not hold, or in a dry run? No. `TryFind` gates every write (:85). A dry run reaches no write, because the engine marks `WouldWrite` (`Oxpd1Onboarder.cs:68-72`). QB08 shows exactly 3 reads.
- (c) Is each write one executed call with its end handed through? Yes: :90-97, QB03 to QB05.
- (d) Can a secret reach a key, a result or a text? No (question 1).
- (e) Does the stub stand in honestly for HP's shapes? Mostly. Its envelope, namespaces and actions are taken from the request. The button echo is faithful. The agent echo is id-only (F2), the CA is DER-only (F3), and it answers a wrong password with 401 where the landed stub uses 403 (STATUS DEVIATIONS 2; the kit asked for 401, and the writer maps both to `No`).
- (f) Hosted run and the pull request's CodeQL: hosted PASS read; CodeQL owed.

## Before merge (the landing form)
- The pull request's own checks on the merge with main ccdc9ac7 must all read success: linux, windows, rules, secret-scan, Analyze (actions, csharp, python) and CodeQL. It also needs 0 new CodeQL alerts. A new alert means no merge and no dismissal.
- Main ccdc9ac7's own linux red (Server.Tests `CompositionCellTests.W09` stalled, owed item 247) is not this branch's: they share no path. If the PR's merge-ref linux job shows the same 247 stall, that is a STOP for the coordinator to read, and the job is never re-run blind.
- Then `gh pr merge <n> --squash --match-head-commit 271e5a68f1cdde430ca7c18353954809bb92f1db` (`CLAUDE.md:82`).

## FOR RECORDS
The OXPd 1.x onboarding engine's device port is now bound to the OXPd 1.x client by a catalogue of payloads and a device class. The class makes three listings (CA store, sign-in agent records, top-level buttons) and six writes (CA import and remove, agent register and unregister, home-screen button register and unregister). Each is one executed call of the landed writer, with its end handed through, and nothing is sent for an item the catalogue does not hold. It was proved against a loopback stub and the in-memory fake only: no device has been written, and no product project references the library.

The review found no Critical or Major point. Still owed:
- cells for four agent-shape refusal branches and for the CA and button 64-entry bounds;
- a listing cell with the full registered agent record;
- a PEM CA answer in the binding's stub;
- the 1-second bound of the Lab write cell V04 "401", which read red once under heavy local load;
- the stopped undo's read back (item 229);
- the caller that issues the network credential and runs the onboarding on a device. That caller needs the product owner's word under C-84 (the home-screen button) and the device-write cards before it runs.
