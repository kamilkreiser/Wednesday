GATE B2408: GO WITH FINDINGS @ 82d25c4 on main e83e3bd

# B2408 G2 gate, round 1 of 2: OXPd_2 onboarding binding test follow-up, head 82d25c46b1a9ce03b2f8c0816b1291b5e7dac15e

Reviewer: read-only, in-session, Opus. Written 2026-12-02 at about 02:20 AEDT (`date` printed 02:19:39). No build, no test run, no lock, no heavy slot, no device, tenant or Azure call. The only writes were to scratch `fleet/state/s356/g2408/` and to this folder.

## What I read and how
- The commission whole. The kit (297 lines), its drafter report, ANSWER-1, the seat's STATUS (248 lines), and the B2392 verdict: each read whole.
- `gh api -X GET` under the project's `GH_CONFIG_DIR`:
  - `compare/e83e3bdd...82d25c46`: ahead 1, behind 0. Two files, both `modified`: `OnboardingBindingTests.cs` +188/-4 and `OnboardingStubDevice.cs` +62/-15.
  - `commits/main` = `e83e3bdd4432a111e75896474a7f0b6122b4bf05`. `matching-refs/heads/b2404`: one ref, `b2404/x172-onboarding-followup` 82d25c46. Open pull requests: 0.
  - `check-runs` at 82d25c46: linux, windows, rules and secret-scan, each completed success.
- Raw files fetched at both refs into scratch:
  - both test files;
  - `Oxpd1OnboardingDevice.cs`, `Oxpd1Soap.cs`, `Oxpd1Client.cs` and `Oxpd1Writer.cs` at e83e3bdd;
  - `authentication.xsd` and `certificatemanagement.wsdl` at e83e3bdd;
  - `ci.yml` at 82d25c46.
- `shasum -a 256` of the two head files equals the kit's frozen sha256 (`3d1a6358...e100`, `75e2697b...a36f`). Both diffs were read whole.
- The lane, read only:
  - `gate/mutants_x172.json` (8 rows);
  - `logs/s4-mutants.out`;
  - the 8 `logs/mt-*.log` files, with their `[FAIL]` lines and stack lines;
  - the four `logs/hosted/job-*.log` files.

## Findings (ranked)
No Critical, Major or Minor finding. Four Notes follow.

**N1 (Note): QB16's control row differs from its refused row in two places, not one.**
- FOUND: In the refused row `nested`, the record holds `syntheticPart{id}`. The control row `direct` moves `id` out to a direct child, AND it adds `name` inside `syntheticPart` (`OnboardingBindingTests.cs` QB16, head).
- TESTED: by reading `AgentKeys` (`Oxpd1OnboardingDevice.cs:130-131`). The `name` element is not named `id`, so it cannot change the id count, parent or children. The mutant run also measures it: `mAgentNestedId` turned ONLY row `nested` red (`mt-mAgentNestedId.log:5`, Expected False, Actual True). So with the parent clause reverted, the refused row is answered, and the parent clause alone refused it.
- HOW: none needed. This is for the records against the kit's D2 wording ("in the refused part only").

**N2 (Note): it is not proved by a run that QB15's `whitespace` control row reaches the binding as a text node.**
- FOUND: the client parses with `XDocument.Load(reader, LoadOptions.None)` (`Oxpd1Soap.cs:133`) over default reader settings (`:101-107`, no `IgnoreWhitespace`). The mask appends every `XText` to one run and writes it back as one `XText` (`:387`, `:402`).
- TESTED: by reading (DERIVED). The reader reports white space by default, and the `XmlReader` overload keeps what the reader reports, so the node should arrive. No mutant was run that would prove this, for example a rule that refuses every text node. The drafter named the same point UNMEASURED.
- HOW: if wanted, a later mutant "any text node refuses" should turn `whitespace` red. The row stays an honest control either way: its arrangement is readable.

**N3 (Note): `mAgentIdOnlyRecord` does not revert a refusal. It adds a stricter rule.**
- FOUND: the row prepends `record.Elements().Skip(1).Any() || ` to the id test (`mutants_x172.json`).
- TESTED: `mt-mAgentIdOnlyRecord.log` shows red on QB20 (Expected True, Actual False). It is also red on QB07 and QB11 (`Onboarded` expected, `Unverified` actual) and on QB16 `direct`. All of these are in the suite's list, so the tool's rule holds.
- HOW: none. That is the right shape for F2, whose property is that the binding ACCEPTS a whole record. The seven other rows each remove or blind exactly one refusal.

**N4 (Note, already in the kit's OUTSIDE (iv)): the stub's new `Answers` list keeps the registered synthetic network password in clear text.**
- FOUND: `WriteEnvelopeAsync` stores every answer text, and the agent listing echoes `networkCredentials` whole (QB20).
- TESTED: by reading. The binding reads the client's masked answer (`Oxpd1Client.cs:265`, `:332`; deny-list stem `credential`). The value is synthetic and test-only.
- HOW: none.

## THE QUESTIONS, answered
1. **Do refused and control rows differ only in the refused part, and does each mutant revert exactly one refusal?**
   - Rows:
     - QB14: a plain attribute versus an `xmlns:` declaration.
     - QB15: the text `synthetic` versus `" \t\n"`.
     - QB16: see N1.
     - QB17: `id` with a child element versus text only.
     - QB18 and QB19: 64 versus 65 entries.
   - Mutants: each of `mAgentAnyAttribute`, `mAgentAnyText`, `mAgentNestedId`, `mAgentIdWithChild`, `mCaNoBound` and `mButtonNoBound` is ONE edit that blinds or removes ONE refusal. Each `mt-*.log` shows `Failed: 1`, and the red row is the refused one: `attribute`, `text`, `nested`, `idchild`, `count: 65` and `count: 65`, each with Expected False and Actual True at `AssertListing`. So each refused row was answered once its one refusal was gone, and every control row stayed green.
   - `mAgentAnyText` blinds the whole text test, CDATA half included. That half is unreachable (question 5), so in practice it is one refusal.
   - `s4-mutants.out` ends `MUTANTS: 8 of 8 MATCH, 8 of 8 undone equal`, and every undo printed `equal True`.
2. **Is the stub's agent echo the writer's register body as HP's schema types it, and is its CA store PEM? Can QB01 pass with DER?**
   - Agent echo: yes, and it is not invented.
     - On register, the stub copies the request's `authenticationAgentRecord` whole (`new XElement(registered)`). The listing emits its children verbatim under `AuthenticationAgentRecord` in the request namespace.
     - HP's schema gives that listing record (`authentication.xsd:157`, inside `AuthenticationAgentRecords`, the type of `GetAuthenticationAgentRecordsResult` at `:200`) and the register's record (`:260`) one type, `authentication:AuthenticationAgentRecord`.
     - The body is the writer's own (`Oxpd1Writer.cs:930-968`). Its only `id` is `:931`, a direct child holding text, so the rule accepts it.
   - PEM: yes. The stub sends `PemEncoding.WriteString("CERTIFICATE", der)` as base64 by default, which matches `certificatemanagement.wsdl:64` and `:89` ("each certificate in PEM format"). DER is sent only under `ExportAsDer`.
   - QB01 with a DER stub: no, it cannot pass. QB01 row `ca` asserts that the stub's single answer contains the base64 of `-----BEGIN CERTIFICATE-----`. That is 27 bytes, so its base64 is 3-byte aligned and appears verbatim. Under `mStubAlwaysDer`, row `ca` went red at `OnboardingBindingTests.cs:71` with Expected True and Actual False, which is exactly that assertion. The keys assertion alone would have stayed green, because the writer decodes both forms. Row `cader` covers the DER path.
3. **Did any `src` byte, lock, csproj or other test file change, and does anything add a caller?**
   - No file changed but the two. The compare lists 2 files, both under `tests/Datasec.Suite.Onboarding.Tests/`.
   - No caller was added. `Oxpd1OnboardingDevice(` occurs 3 times at the head, the same three engine-cell lines as at BASE (shifted by +16). The new cells construct the device through `new(client, ...)` inside tests only, over `NewClient`, whose host is `127.0.0.1`.
   - No URI or host was added. Of the 188 added lines of the test file, 0 match `https?://` or `example.test`. The file's 2 `example.test` payload URIs are the same count at BASE.
   - The product owner's ruling stands untouched.
4. **F1 to F3 of B2392.**
   - F1 is CLOSED. Its six branches now have their own cells, QB14 to QB19. The cells are separate rather than QB02 rows, which was the coordinator's Q2 call. Each is red-proved by its own mutant (question 1).
   - F2 is CLOSED. The stub lists the writer's registered record whole. QB20 registers through the binding and the writer, reads back as answered with the agent's id, and asserts that the held record has `authenticationAgent` and `userPromptTarget`. `mAgentIdOnlyRecord` turns it red. QB07 and QB11 now also read back whole records.
   - F3 is CLOSED, beyond the verdict's HOW. PEM is the default, DER is behind a switch, and both are covered by QB01 `ca` and `cader` with a wire-form assertion. QB07 and QB11, which read a non-empty store, now read PEM and are green.
   - Left open: nothing of F1 to F3. B2392's F4 to F6 were not this lane's work and are unchanged.
5. **CDATA (OUTSIDE (i)), graded for the records: the drafter is RIGHT.**
   - Both client read paths mask the answer before the binding sees it (`Oxpd1Client.cs:265`, `:332`).
   - In `Mask`, `case XText text:` (`Oxpd1Soap.cs:387`) also matches `XCData`, which derives from `XText`. The run is flushed as `new XText(...)` (`:402`).
   - So `OnlyWhiteSpaceText`'s `t is not XCData` (`Oxpd1OnboardingDevice.cs:144`) can never fire through the client. A white-space-only CDATA section is accepted as white space, and any other CDATA content is refused as text. This fails closed.
   - The response-level CDATA checks (`Oxpd1Soap.cs:193`, `:273`) look at the response element, not at the result.
6. **Hosted logs** (the seat's downloads; I re-read check-runs myself):
   - Every job fetched `82d25c46...` exactly.
   - linux: `Test run summary: Passed!`, `total: 3924` (2 lines), `failed: 0`, `succeeded: 3920`, `skipped: 4`, `GUARD: clean (40 files)`. The TEST-STEP line reads `rc 0, bound 480 s ... long-running reports 0`.
   - windows: `total: 3924` (2), `failed: 0`, `succeeded: 3903`, `skipped: 21`, `GUARD: clean (41 files)`.
   - rules: `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (969 files)`.
   - secret-scan: success.
   - `##[error]`: 0 in all four logs. CELL-WATCH: 0 in all four. `[FAIL]`/`failed Datasec` lines: 0. The positive control for the same grep form, `total:`, counted 3 on linux and 3 on windows.
   - The totals are as stated: BASE 3910 + 14 = 3924.
   - The local ContextTests.N14 red is of owed item 204's class, outside this lane, and was recorded under ANSWER-1. Step 5's whole run was green.

## Before merge (the landing form)
- Open the pull request from `b2404/x172-onboarding-followup`. Its own checks on the merge ref must all be success: linux, windows, rules, secret-scan, and CodeQL/Analyze, which a branch push does not start. There must be 0 new CodeQL alerts. Any red is a STOP and is never re-run blind.
- If main moves before merge, apply the kit's SHARED FILES AND MAIN rule. A landing in `Oxpd1Writer.cs`, `Oxpd1Client.cs` or `Oxpd1Soap.cs` means Steps 3 to 5 run again before the merge.
- Merge with `gh pr merge <n> --squash --match-head-commit 82d25c46b1a9ce03b2f8c0816b1291b5e7dac15e`, under the project's `CLAUDE.md:82` rule: squash, pinned to the reviewed head.

## FOR-RECORDS
This is a test-only follow-up to the onboarding binding review.
- Each refusal of the agent listing's shape rule now has its own cell with a control row: an attribute or text in the result, an id nested below its record, and an id holding an element. So do the 64-entry bounds of the CA and button listings. In each mutant run, reverting the one refusal turned only the refused row red.
- The loopback stub now lists a registered agent record whole, as the writer registered it. HP's schema types the listing record and the register record alike. A cell reads that record back as answered.
- The stub's CA store is answered as base64 of PEM text, per HP's description, with DER behind a switch. A cell asserts the form actually sent.
- The hosted run is green on both legs at total 3924.
- No product code, lock or project file changed. No caller was added, and no device was touched.

Still open and not closed here:
- the binding's CDATA clause, which the client's mask makes unreachable; a white-space CDATA section reads as white space;
- how a real device lists agent records and its CA store;
- the first caller that wires the binding to a device, which needs the product owner's word;
- the read back on a stopped undo;
- a run-level proof that the white-space control row reaches the binding as text.
