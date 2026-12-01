From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is lane X165: the OXPd 1.x client's `EndUserSession` call (the device's own sign-out) and the W1 agent body checked against HP's schema** (plan B2388D, rank 2). Every file, folder and branch of yours carries `X165`, `x165` or `b2388`. Any `.tools/b*` folder, branch, STATUS or `owner.txt` without one of these is NOT yours: read it as a claim only, never write it, never break its lock.

Marks:
- **MEASURED**: the drafter printed it with the instrument named (sidecar `.measured` beside this kit).
- **DERIVED**: source reading or arithmetic, not run.
- **RELAYED**: read in another record.
- **UNMEASURED**: nobody has measured it.
- **PREDICTED**: a number this kit expects your run to print; nobody has run it.
- **NEVER RUN**: a STOP-severity check nobody has run on a real output of this lane. A failure you can trace to this kit's own wording is `STOPPED: NEEDS TUESDAY`, never yours to amend.

Drafted 2026-12-01 by a read-only drafter (Opus) for Tuesday s354 (commission B2388, lane D). The drafter's first `date` printed `Tue  1 Dec 2026 18:06:54 AEDT`; its facts were printed by `18:17:25 AEDT`. The scratch folder `<d>` is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2388D`.

**What the drafter RAN (MEASURED):** `gh api -X GET` reads (`commits/main`, `pulls?state=open`, `git/trees/<main>?recursive=1`, `pulls?state=all`); a scratch clone `<d>/clone` at `21764321`; `<d>/tools/facts.py` into `<d>/facts.out` (`MISSING 0`); `<d>/tools/disjoint.py`; the cell census and new-token counts by `grep`; `shasum -a 256` of the six seat tools.

**What the drafter did NOT run:** no build, no test, no mutant, no lock, no commit, no push, no device, tenant or Azure call. Every test number below is PREDICTED.

**BASE is `main` at the stamp (Stamp S2).** The drafter read `21764321695af27d50539d0b32dceed20dce7e28` (PR 106), 948 tracked files. You cut ONE new branch `b2388/x165-oxpd1-end-user-session` from BASE, add ONE commit inside THE OWNED PATHS, and push only that branch. Tuesday opens the pull request. **No rebase in this lane.** A BASE later than `21764321` is NOT a STOP unless the later commit touches THE OWNED PATHS.

## THE AUTHORITY (quoted, never paraphrased)
- HP's description (`contracts/oxpd1/hp/http__www.hp.com_schemas_imaging_OXPd_service_uiconfiguration_2010_04_14/uiconfiguration.wsdl:486`, `<wsdl:operation name="EndUserSession">`, its summary at `:488`, its curly apostrophe written here in ASCII): "Causes the device's security infrastructure to asynchronously begin the process of resetting the UI (equivalent to a reset button press), destroying the associated UI context id and any existing authentication context id. The UI returns to home screen." Its remark (`:491`): "This method requires the caller to supply either guest or device administrator credentials in the HTTP request header." The binding's action (`UIConfigurationSoap12Binding.wsdl:107`); the request `EndUserSession` with ONE `uiContextId` of type `common:Nonce` (`uiconfiguration.xsd:948`), the answer `EndUserSessionResponse`, an empty sequence (`:956`).
- The Server README at BASE (`src/Datasec.Suite.Server/README.md:224`): "`EndUserSession` on the device is not called."
- Kit X162 D-N4 (`tuesday/briefs/2026-12-01_B2383B_SEAT-X162_oxpd2-n7b-print-device-scan-session.md`): "**D-N4 `EndUserSession` is NOT in this lane.** No library calls it ... Adding a caller is an `Adapters.Oxpd1` change, outside the owned paths (Q-N4)."
- Owed item 245 point (4) (`<project>/BACKLOG.md`, RELAYED): "the cell that validates the sent agent body against HP's schema stays owed, as the fourth point of owed item 243"; item 243 point (4): "no cell validates the sent body against the schema, and no row holds a 43-character base64url password with `-` and `_`".
- Plan B2388D (`tuesday/briefs/2026-12-01_B2388D_OXPD-NEXT-APP-LANES.md`, §2): rank 2, owned paths below, **ADDITIVE public API only**.
- **Every D-line and Q-line below is Tuesday's choice as coordinator. None is the product owner's.** Calling it on a device is NOT in this lane; wiring it into the host's sign-out is NOT in this lane (Server paths: after X162).

## BLUF
1. **Part E (`EndUserSession`):** a new closed catalogue of ONE row in a NEW file, `Oxpd1Session.cs`, and `Oxpd1SessionCaller.EndUserSessionAsync`: a dry run unless asked; executed, ONE request with HTTP Basic `guest` and the client's fixed guest value (the context calls' sender, `Oxpd1Client.cs:168`), read only as HP's empty response element. No undo (HP: the UI resets).
2. **Part V (W1's owed cell):** the agent register's body AS THE STUB RECEIVED IT validates against HP's committed schema, with a row holding a 43-character password of letters, digits, `-` and `_`.
3. **ADDITIVE:** no landed public member, catalogue, enum or file but the README and `StubDevice.cs` (additions only) changes. Lanes X162 and X164 compile against this library at BASE; they must compile unchanged on your head.
4. **Size (DERIVED):** 1 new source file, 2 new test files, 21 new cases, 7 mutants; no project file change. One seat, one G1 gate.

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY**. **Your clone: `<project>/.tools/b2388-x165/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`. Lane folder `<project>/.tools/b2388-x165` (`<lane>`). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2356/seat-tools/` (READ and COPY only). **Working directory for every tool that takes a relative path: `<clone>`, passed as an absolute path (`git -C`, the test project path, the runner's own `--cwd` form its header names); never `cd`.** **Port block: none of your own.** The landed stub binds `https://127.0.0.1:0`.

**You do NOT:**
- open, comment on, close or merge a pull request; push any ref but `b2388/x165-oxpd1-end-user-session`; push to `main`; force-push; amend, reset or rebase a pushed commit;
- change a repository or organisation setting or a code-scanning alert, or call Jira;
- write any file of `<repo>` or of `<project>/.tools/b*/**` but `<lane>`;
- write `heavy-slots` or a lock folder except through the runner;
- change any path outside THE OWNED PATHS; add a package; change a project file or a lock file; add an `InternalsVisibleTo`;
- **change or remove any landed line of `src/Datasec.Suite.Adapters.Oxpd1/*.cs`** (new file only; above all `Oxpd1Scan.cs`, `Oxpd1Client.cs`, `Oxpd1ClientOptions.cs`, `Oxpd1Writer.cs`, `Oxpd1Context.cs`: lanes X162 and X164 build on them);
- touch the slnx, the props, `.github/**`, `build/**`, `packaging/**`, `deploy/**`, `contracts/**`, `src/Datasec.Suite.Lab/**`, `src/Datasec.Suite.Server/**` or any other project's folder;
- connect to any printer, device, tenant or host but `127.0.0.1`; read `Source_Documents/`, any key folder, `<project>/4_Credentials/.env` or a sibling project;
- message a human; run az, docker or ssh beyond what `git` runs; send HTTP to any host but through `gh api -X GET` and `git`;
- delete anything (quarantine to `<lane>/_quarantine/`); type `cd`.

**Every id, name, password and certificate in the tests is SYNTHETIC and made in the test.**

model: claude-opus-5-5 (`<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus", MEASURED by `grep -n`). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE G1 gate**.

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy).
2. `<project>/CLAUDE.md`; the last six entries of `<project>/1_Project_Definition/CLARIFICATIONS.md`; owed items 243 and 245 of `<project>/BACKLOG.md`.
3. Kit X162 (THE WORK, THE CONTROLS, CHECKS: this kit copies their form) and kit X152 r1 `.../tuesday/briefs/2026-11-30_B2365_SEAT-X152_oxpd2-n7a-host-app-routes-r1.md` sections THE WORK Step 1, HEAVY, STANDING LINES, HOLDS (they apply here unless this kit says otherwise).
4. In `<clone>` at BASE, whole: every `.cs` file and the README of `src/Datasec.Suite.Adapters.Oxpd1/`; `tests/Datasec.Suite.Adapters.Oxpd1.Tests/{StubDevice,ContractTests,ContextTests,ScanTests,WriteTests,TopLevelButtonTests}.cs`; the `uiconfiguration.wsdl` lines 440 to 520, `UIConfigurationSoap12Binding.wsdl` whole, `uiconfiguration.xsd` lines 940 to 962, and `common.xsd`'s `Nonce` (`:570`).

## THE DECISIONS (each Tuesday's default; each a Question at the stamp)
**Part E (new file `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Session.cs`; FROZEN names):**
- **D-E1 the catalogue.** `public enum Oxpd1SessionKind { EndUserSession }`; `internal sealed record Oxpd1SessionRow(Oxpd1SessionKind Kind, string ServiceName, string Namespace, string Operation, string SoapAction)` with `Path` and `ResponseName` as the other rows have them; `internal static class Oxpd1SessionCatalogue` with `Rows` (ONE row: `UIConfigurationService`, `Oxpd1WriteCatalogue.UiConfigurationNs` (`Oxpd1Writer.cs:92`), `EndUserSession`, the binding's action) and `For(kind)`. **No landed enum or catalogue gains a member**: the landed cells pin their counts (`ContextTests.cs:86` 6, `WriteTests.cs:44` 8, `ContractTests.cs:114` 7, `ScanTests.cs:126` 4, `EchoTests.cs:23` 2; the lab's `Oxpd1WriteTests.cs:651` enumerates `Oxpd1WriteKind`).
- **D-E2 the call.** `public sealed record Oxpd1EndUserSessionCall`: `public Oxpd1EndUserSessionCall(string uiContextId)` (null: `ArgumentNullException`; not `Oxpd1ContextCatalogue.IsNonce`, `Oxpd1Context.cs:85`, 32 to 128 ASCII letters or digits: `ArgumentException` with a fixed text holding no value); `public string UiContextId { get; }`; `public bool Execute { get; init; }`; `ToString()` returns the fixed text `Oxpd1EndUserSessionCall`.
- **D-E3 the result.** `public sealed class Oxpd1SessionResult` with an internal constructor and `DryRun`, `Outcome` (`Oxpd1Outcome?`), `Status`, `FaultCode`, `Applied` (`Oxpd1Applied`), `Url`, `SoapAction`, `Request` (the envelope as built: it holds the caller's own id, as a dry run's envelope does elsewhere, README Limits). `ToString()` holds no id. `FaultCode` replaces the call's id by `Oxpd1ContextCaller.IdPlaceholder` (`Oxpd1Context.cs:281`), ignoring case, as `Oxpd1ScanCaller` treats its ids (its loop at `Oxpd1Scan.cs:547`, read at source); the record file treats the id as the scan caller's record does (read at source; name the mechanism in STATUS).
- **D-E4 the caller.** `public sealed class Oxpd1SessionCaller`: `public Oxpd1SessionCaller(Oxpd1Client client)` (does not own it); `public async Task<Oxpd1SessionResult> EndUserSessionAsync(Oxpd1EndUserSessionCall call, CancellationToken cancellationToken = default)`:
  - null call: `ArgumentNullException`. The envelope by `Oxpd1Soap.Envelope` with the client's addressing, body ONE `EndUserSession` holding ONE `uiContextId`.
  - not `Execute`: a dry-run result, nothing sent, no setting read.
  - `Execute`: `cancellationToken.ThrowIfCancellationRequested()`, then ONE `SendContextGuestAsync` (`Oxpd1Client.cs:168`: user `guest`, the fixed `GuestPassword`, `:38`; NO setting read) whose reader answers `Answered` only for ONE `EndUserSessionResponse` in the service namespace with no attribute but a namespace declaration, no child element and no text but XML white space (space, tab, CR, LF); any other shape `MalformedAnswer`.
  - `Applied`: `Answered` → `Yes`; `PinRefused`, `Unauthorized`, `Forbidden` → `No`; every other outcome → `Unknown`. A caller's cancellation after the send leaves as the client throws it (plain `OperationCanceledException`; there is no undo to carry).
- **D-E5 README.** The table gains the row `Oxpd1SessionCaller.EndUserSessionAsync` (`EndUserSession`; HP: guest or admin) | `UIConfigurationService` | HTTP Basic `guest`; "What it holds to" gains a bullet stating D-E1 to D-E4; Limits (`README.md:177`, "UIConfiguration service it makes ...") adds `EndUserSession`, and a line: whether a FutureSmart 5 device honours it (HP: "As of MinorRevision 1.1"; "the process may not yet be complete when this method returns") is UNMEASURED. The intro's list (`:3` to `:9`) names it.

**Part V (tests only):**
- **D-V1** the stub keeps each request's whole body: `StubDevice.cs` gains ADDITIONS ONLY (a recorded body list and, where the binding-driven answer for `EndUserSession` is not HP's empty response, a scripted answer for it: read the stub at source, `StubDevice.cs:134`). No landed line of it changes.
- **D-V2** the cells validate the received body with a schema set that holds `common.xsd` and `authentication.xsd` (the landed `ContractTests.Schemas()`, `ContractTests.cs:150`, and `Validate`, `:164`) and, for Part E, a set with `uiconfiguration.xsd` built the way `TopLevelButtonTests.ButtonSchema()` builds its own (`TopLevelButtonTests.cs:36`).

## THE OWNED PATHS (closed list; property first)
**The property:** `git diff --name-status <BASE>..HEAD` lists only files under `src/Datasec.Suite.Adapters.Oxpd1/` and `tests/Datasec.Suite.Adapters.Oxpd1.Tests/`; no file is deleted or renamed; every landed `.cs` file in `src/` is unchanged. (`S`, `T` the two folders.)

| Path | A/M | What |
|---|---|---|
| `S/Oxpd1Session.cs` | A | D-E1 to D-E4 |
| `S/README.md` | M | D-E5 |
| `T/StubDevice.cs` | M | D-V1, ADDITIONS ONLY |
| `T/EndUserSessionTests.cs` | A | ZS01 to ZS07 |
| `T/AgentBodySchemaTests.cs` | A | ZS08 |

**NOT yours:** every other path, including every landed `S/*.cs`, `S/*.csproj`, `S/packages.lock.json`, and every other `T/*.cs`. A need to change one is a STOP. **Proven at Step 6.**

**The partition (FOR TUESDAY):** plan B2388D §2, `overlaps total: 0` against lanes A (X162), B (X163) and X164.

## FACTS (MEASURED by the drafter unless marked; re-print each at Step 2)
1. **BASE.** `21764321...`, 948 tracked files. The owned folders hold 28 blobs (`<d>/owned_blobs_X165_21764321.txt`, sha256 `9a0eaf0c...`).
2. **BASE's hosted numbers** (`fleet/state/s354/main_21764321/hosted3.out`, RELAYED, re-read 18:12): `total: 3767` both legs, `skipped: 4` and `21`, `GUARD: clean (34 files)` and `(35 files)`, `RULES: clean (948 files)`, `UNIT-TEST FLOOR: ran 121, floor 121`, `HOSTED 21764321695af27d50539d0b32dceed20dce7e28: PASS`.
3. **Pointers at BASE** (`<d>/facts.out`): the contract lines in THE AUTHORITY; `Oxpd1Writer.cs:92`; `Oxpd1Client.cs:38`, `:168`; `Oxpd1Context.cs:85`, `:281`; `Oxpd1Scan.cs:450` (`Oxpd1ScanCaller`), `:547`; `README.md:177`; the five count cells and the lab cell above; `ContractTests.cs:150`, `:164`; `TopLevelButtonTests.cs:36`; `StubDevice.cs:134`; Server `README.md:224`.
4. **The cell census at BASE** (indented pattern; column-1 `[Fact` 0): Adapters.Oxpd1.Tests holds 13 `.cs` files, `[Fact` 68, `[Theory` 36, `[InlineData` 246.
5. **New tokens at BASE** (`grep -r -o -i -F` over `src`, `tests`, `build`, `.github`): `Oxpd1SessionCaller`, `Oxpd1EndUserSessionCall`, `Oxpd1SessionKind`, `Oxpd1SessionResult`, `Oxpd1SessionCatalogue`, `EndUserSessionAsync`, `EndUserSessionTests`, `AgentBodySchemaTests`, `ZS0`, `ZS1`, `x165`, `b2388` each 0. Control: `Oxpd1ContextCaller` 23. `EndUserSession` occurs under `src/` in ONE file, the Server README (control: 3 files under `contracts/`).
6. **Landed cells that pin what this lane changes** (DERIVED; census over ALL of `tests/`): the five catalogue-count cells and the lab's enum cell are unchanged because no landed catalogue or enum gains a member (D-E1). The uniqueness lists of `ContextTests.cs:88` and `ScanTests.cs:128` do not include the new row; ZS01 checks it against all five. Server cells naming `Adapters.Oxpd1` (`AgentRig.cs`, `SignInCellTests.cs`, `HostCellTests.cs`, `SignInFakes.cs`, `AgentRouteCellTests.cs`) use the Agents library or the reference list; no new assembly, so unchanged. **No landed cell changes.**
7. Toolchain, CodeQL: as kit X160's FACTS 8 (RELAYED). **Local CodeQL: NOT runnable.**

## THE NEW CELLS (landed style of the assembly: the stub of `StubDevice.cs`; every client `Timeout = TimeSpan.FromSeconds(10)`; every summary names each answer as the STUB's)
**Part E, `T/EndUserSessionTests.cs`, class `EndUserSessionTests`:**

| Cell | Arrangement | Must assert |
|---|---|---|
| ZS01 `[Fact]` | the catalogue | ONE row; its operation and action equal those of the committed UIConfiguration binding (read from the file as `ContractTests` reads bindings); its action is in none of `Oxpd1Catalogue`, `Oxpd1WriteCatalogue`, `Oxpd1ContextCatalogue`, `Oxpd1ScanCatalogue`, `Oxpd1EchoCatalogue` |
| ZS02 `[Theory]` rows `ok32`, `ok128`, `short31`, `long129`, `dash`, `empty` | the constructor | `ok*` accepted, `UiContextId` kept; the others `ArgumentException`, whose message holds no row value |
| ZS03 `[Fact]` | a dry run | the stub saw 0 requests; `DryRun` true, `Applied` `No`; the body validates against `uiconfiguration.xsd`; control: the same body with a 31-character id does NOT validate |
| ZS04 `[Fact]` | executed; the stub answers HP's empty `EndUserSessionResponse` | `Answered`, `Yes`; ONE POST to `/hp/device/webservices/OXPd/UIConfigurationService`, the binding's action, Basic user `guest`; the received body validates |
| ZS05 `[Theory]` rows `unauthorized`, `forbidden`, `fault`, `status500`, `notempty`, `wrongpin` | the stub forced (`fault`: its fault code text holds the call's id; `notempty`: a child element in the response; `wrongpin`: a pin of 64 `a`) | `No`, `No`, `Unknown`, `Unknown`, `Unknown`, `No`; `fault`: `FaultCode` holds `[removed:id]` and not the id; `wrongpin`: the stub saw 0 requests |
| ZS06 `[Fact]` | a token cancelled before the call, `Execute` set | `OperationCanceledException`; the stub saw 0 requests |
| ZS07 `[Fact]` | executed, success; the client's setting reader counts its calls | the reader was called 0 times; no `ToString` of the call or the result holds the id |

**Part V, `T/AgentBodySchemaTests.cs`, class `AgentBodySchemaTests`:**

| Cell | Arrangement | Must assert |
|---|---|---|
| ZS08 `[Theory]` rows `plain`, `cred16`, `cred43`, `signout` | an executed `RegisterSignInAgent` to the stub: no credential; a 16-character password; a 43-character password of letters, digits, `-` and `_` (both present); `EnableSignoutNotification` true with a credential | the body the STUB RECEIVED validates against `ContractTests.Schemas()`; it holds the password in `networkCredentials` (rows with one); control: that body with `networkCredentials` moved after `connectionTimeout` does NOT validate |

**Counts (PREDICTED, DERIVED):** 16 `[InlineData]` rows + 5 `[Fact]` = **21 new cases**. Adapters.Oxpd1.Tests: files 13 → 15; `[Fact` 68 → 73; `[Theory` 36 → 39; `[InlineData` 246 → 262.

## THE MUTANTS (FROZEN; ONE edit each over your green code, in `<lane>/gate/mutants_x165.json` in `mutants_c3.py`'s form, written BEFORE the green run of Step 4)
| Name | Behaviour broken | Expected red (at least) |
|---|---|---|
| `mSessionWrongAction` | the row carries `ReleaseUIContext`'s action | `EndUserSessionTests.ZS01` |
| `mSessionNoIdCheck` | the constructor takes any id | `EndUserSessionTests.ZS02` |
| `mSessionSendsDry` | a dry run sends | `EndUserSessionTests.ZS03` |
| `mSessionAdminUser` | the call is sent with the admin sender | `EndUserSessionTests.ZS04` |
| `mSessionAnyAnswer` | a response with a child reads `Answered` | `EndUserSessionTests.ZS05` |
| `mSessionIdKept` | the fault code keeps the id | `EndUserSessionTests.ZS05` |
| `mSessionCancelSends` | the cancellation check before the send is removed | `EndUserSessionTests.ZS06` |

ONE suite (`Datasec.Suite.Adapters.Oxpd1.Tests`). The run's last line must read `MUTANTS: 7 of 7 MATCH, 7 of 7 undone equal`. A row that cannot be ONE edit is `STOPPED: NEEDS TUESDAY <name>`.

## THE REQUIRED SECTION (properties; at least these shapes)
- **P1:** nothing is sent in a dry run, or after a cancellation before the send (ZS03, ZS06).
- **P2:** the call is guest, never admin, and reads no setting (ZS04, ZS07).
- **P3:** only HP's empty response is `Yes` (ZS04, ZS05 `notempty`).
- **P4:** the id never reaches a fault code or a `ToString` (ZS05, ZS07).
- **P5:** the sent agent body is valid for HP's schema with each credential shape (ZS08).
- **P6:** no landed line of `S/*.cs` changes; X162 and X164 compile unchanged (Step 6 check 4).
**OUTSIDE THE FRAME (name each in STATUS; no cell):** (i) whether a device honours the call and when the UI returns home (UNMEASURED); (ii) who calls it at sign-out (the host, after X162); (iii) admin-credential sending of the call (HP allows it; not built); (iv) the two untested scrub shapes of owed 245 point (3).

## THE CONTROLS
- **Red first:** none for the new types: the mutants are the control. ZS08 is a coverage cell on landed code: PREDICTED GREEN at BASE once D-V1's additions exist; RED there is `STOPPED: NEEDS TUESDAY ZS08 <row> red at BASE` (a writer defect is not yours to fix in this lane).
- **Green (PREDICTED):** the Adapters.Oxpd1.Tests executable `Failed: 0`, its `Total:` = BASE's + 21; the whole solution `failed: 0`.
- **A red landed cell is a STOP. Selectors: NONE.** Print every run's Total line; a total of 0 is a STOP. A cell that fails ONCE under load and passes after is NOT re-run to green: record it beside owed item 204 and STOP.

## THE TOOLS
`<src>` holds the six files at the sha256 values in the sidecar (MEASURED by the drafter); a difference is a STOP. **NEVER RUN by this drafter:** all six tools and your Step-6 script.

## THE WORK
0. **Step 0:** STATUS at `<project>/1_Project_Definition/Briefs/2026-12-01_B2388_X165_STATUS.md`. FIRST line `PROGRESS B2388-X165: PENDING`, within 5 minutes. REFUSE checks first. Copy the kit into `Briefs/` (`cp -n`, `cmp`, sha256, 0 unfilled slots). Print `date`, `LC_ALL=C uptime`, `df -g`. Target READY = Step 0 + 240 minutes; push by + 210; HARD STOP = S7. The LAST line is a `WORKING:` line.
1. **Setup:** kit X152 r1's Step 1 with these names, except: `git -C '<clone>' switch -c b2388/x165-oxpd1-end-user-session <BASE>`; `rev-parse HEAD` must print BASE; the owned blobs must equal `<d>/owned_blobs_X165_21764321.txt` when the owned folders are unchanged; BASE's hosted run by `hosted3.py` must print `PASS`; BASE's restore (`CI=true`), the build, the Adapters.Oxpd1.Tests executable `Total:`; `predictions.txt`. **No unlocked restore in this lane** (no project file changes): every restore carries `CI=true`.
2. **READ WHAT YOU BUILD ON** (READ WHOLE item 4). Re-print FACTS 3 to 6. Write `<lane>/scratch/reading.md`: how `StubDevice.cs` answers an operation whose response is empty, and whether it answers `EndUserSession` that way; how `Oxpd1ScanCaller` keeps its ids out of the fault code and the record; the sender's judge for a guest call. Where source differs, follow the source and say so under DEVIATIONS.
3. **THE CODE and the cells**, then `cells.txt`.
4. **GREEN, then the mutants:** the executable `Failed: 0`; the whole solution `failed: 0` (`TIMEOUT=1800`); `--list` must read `LIST: 7 mutants, 1 suites, <n> cells`; the run must end `MUTANTS: 7 of 7 MATCH, 7 of 7 undone equal`; then build and executable again.
5. **THE CHAIN** (kit X152 r1 Step 5). PREDICTED: `RULES: clean (951 files)` (948 + 3 added); guards unchanged at 34 and 35 (no new assembly). Any publish file-list difference against BASE is a STOP.
6. **CHECKS** (`python3 -I`, each with a planted control that must FIRE): (1) the property; (2) no file outside the owned list; (3) `git diff -U0 <BASE> -- 'src/Datasec.Suite.Adapters.Oxpd1/*.cs'` shows no removed line; (4) `git diff -U0 <BASE> -- tests/Datasec.Suite.Adapters.Oxpd1.Tests/StubDevice.cs` shows no removed line; (5) every FROZEN name by `grep -n -F`; (6) the enum and catalogue counts of FACTS 6 unchanged by `grep`; (7) no `ILogger`, `Log` call or `Console.Write` in added `S/` lines; (8) `B2[0-9]{3}` and `X1[0-9]{2}` 0 over added lines and the message (controls `_B2388_`, `_X165_`); (9) no host but `127.0.0.1` and `example.test` in added lines; (10) the word `admin` absent from `Oxpd1Session.cs` but in a comment naming HP's remark. Then gitleaks and `words.py` (`WORDS: clean (2 files)`), and `CodeQL local: NOT RUN (not runnable here; the proof is the pull request's hosted check)`.
7. **Commit, push, hosted** (kit X152 r1 Step 7): ONE commit; subject at most 300 characters starting `OXPd 1.x client:`; body the one line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`; the repo's configured identity only, `git log --format='%h %ae | %ce' -1` printed; `merge-base --is-ancestor <BASE> HEAD` rc 0; push by sha, no force; `compare` ahead 1, behind 0; `hosted3.py <sha40> --wait` last line `HOSTED <sha40>: PASS`. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.** `CodeQL: owed to the pull request (Tuesday)`.
8. **Context band and handover:** at about 70% start no new step; at about 75% stop safely and write `<project>/1_Project_Definition/Briefs/2026-12-01_B2388_X165_HANDOVER.md`, last line `HANDOVER B2388-X165: next <step> | done <steps>`.
9. **STATUS sections:** as kit X164's, with `B2388-X165`. **LAST LINE on finish:** `READY B2388-X165: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2388-X165: next <step> | done <steps>`.

**PRIOR-WORK CHECK (Step 1):** `matching-refs/heads/b2388` lists no `x165` branch; `git grep -c -F 'Oxpd1SessionCaller' HEAD -- src tests` rc 1 (control `Oxpd1ContextCaller` found); no open pull request from a `b2388/x165` branch.

## PREDICTIONS (write into `predictions.txt` at Step 1; all PREDICTED)
| Tree | total (both legs) | skipped L/W | rules | unit/floor | guards L/W | Adapters.Oxpd1.Tests executable |
|---|---|---|---|---|---|---|
| your head on BASE `21764321` | **3788** | 4 / 21 | **951** | 121 / 121 | 34 / 35 | BASE's `Total:` + 21 |

Another BASE: re-derive from its hosted run and print the arithmetic.

## FOR RECORDS (copy into STATUS as RELAYED)
- The OXPd 1.x client can now ask a device to end its user session (`EndUserSession`, HP's UI configuration service), as guest, one call, a dry run unless asked, read only as HP's empty answer. No device has been called and nothing calls it yet; the host's sign-out is owed to a later Server lane.
- The sign-in agent register's sent body is checked against HP's schema, with a 43-character password of letters, digits, `-` and `_`; owed items 243 point 4 and 245 point 4 are met by that cell.

## FOR TUESDAY
- **The partition:** plan B2388D §2; this lane is additive so X162 and X164 build on either order.
- **THE G1 BRIEF:** read `<BASE>..<head>` whole. Ask: does anything send in a dry run or after an early cancellation; is the call guest-only with no setting read; can any shape but HP's empty answer read `Yes`; can the id reach a fault code, a record or a `ToString`; is every landed line unchanged; is the schema cell's control real. Also the hosted run and CodeQL.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is made)
- A stamp slot is unfilled (`/usr/bin/grep -c -E '_''_''_''_'` over the Step-0 copy must print 0), or the last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- BASE (S2) is not `main`'s head at Step 1, or a commit after `21764321` touches THE OWNED PATHS.
- A branch `b2388/x165*` exists.
- More than one `Datasec/OXPd2-X165` pane, or any pane of a lane that owns a path of THE OWNED PATHS.
- `.private` or `.permissions.push` is not `true`; dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing or a sha256 differs; less than 25 GiB is free; `heavy-slots` holds anything but `2` and a line feed.

## HEAVY
Kit X152 r1's HEAVY section applies **token for token**, with `<lane>` and `'B2388 seat X165'`, except that there is NO unlocked restore in this lane. One heavy job at a time through `<lane>/gate/heavy.py`. Allow about 90 minutes of heavy work: Steps 1 (4 jobs), 3 (about 4), 4 (4 + 14 + 2), 5 (5).

## STANDING LINES
Kit X152 r1's STANDING LINES and HOLDS apply, with one change: NO project file or lock file change at all. STATUS and a HANDOVER are built whole, written to a temp file beside the target, then `os.replace`d (encode the ADDED bytes; `cmp` the prefix against a before-copy).

**No message to any human. No Jira. No tenant, printer, device or Azure. Never skip a failure. Never delete. Not run = NOT RUN. Source beats this kit for pointers and counts; a FROZEN name, a status, a cell's assertion or a mutant's expected red is never changed by you.**

## Questions with defaults (Tuesday answers at the stamp)
- **Q-E1:** a new one-row catalogue in a new file (default). Alternative: a seventh context row (changes `ContextTests.cs:86` and the context enum that the lab may switch on).
- **Q-E2:** guest with the fixed guest value, no setting (default; HP allows guest, and the host then needs no admin credential to sign a user out). Alternative: the admin sender.
- **Q-E3:** no undo, plain `OperationCanceledException` after the send (default). Alternative: a session-canceled exception type like the context calls'.
- **Q-V1:** the W1 schema cell in this lane (default: same test project, small). Alternative: leave it owed.
- **Q9:** names `X165`, `b2388-x165`, branch `b2388/x165-oxpd1-end-user-session`, pane `Datasec/OXPd2-X165`; READY at Step 0 + 240; one G1 gate; Opus.

## Stamp
The unstamped copy reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 18:26 AEDT 2026-12-01 by Tuesday s354: the kit read whole (Read tool, 213 lines); re-printed at source (gh api -X GET raw at 21764321, command printed 18:25:52): Oxpd1Client.cs:38 'internal const string GuestPassword = "oxpd-guest";' and :168 'internal Task<Oxpd1ReadResult> SendContextGuestAsync(...'; uiconfiguration.wsdl:486 '<wsdl:operation name="EndUserSession">' and :491 'This method requires the caller to supply either guest or device administrator credentials ...'; BASE's hosted3.py (FACTS 2's numbers) run by Tuesday in this session after the PR 106 landing: 'HOSTED 21764321695af27d50539d0b32dceed20dce7e28: PASS', 'hosted rc=0' (no PR open on that head since); heavy.py sha256 prefix df9add82469e.
- (S2) BASE (`main`'s head; the owned folders unchanged since `21764321`; `matching-refs/heads/b2388`): main 21764321695af27d50539d0b32dceed20dce7e28 (read 18:25:52), open pull requests 0, matching-refs/heads/b2388 0 rows; the owned folders unchanged since 21764321 (it IS main).
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes allowed beside this one; X164's state; `<lane>` absent; `heavy-slots`): no Datasec/OXPd2 pane is live at the stamp; X164 (onboarding binding, disjoint by plan B2388D's disjoint.py) may launch beside you, and X162/X163 later (all disjoint from your owned paths); <lane> .tools/b2388-x165 absent (ls); heavy-slots reads '2' and a line feed (od -c).
- (S4) Q-ANSWERS (Q-E1, Q-E2, Q-E3, Q-V1, Q9): Q-E1 yes (a new one-row catalogue in a new file); Q-E2 yes (guest with the fixed guest value, no setting read); Q-E3 yes (no undo, plain OperationCanceledException after the send); Q-V1 yes (the W1 schema cell in this lane); Q9 as written. All Tuesday's calls as coordinator, none the product owner's.
- (S5) LAUNCH WINDOW: now.
- (S6) PORT BLOCK AND MODEL RECEIPT (none of its own; level opus; both variables inside the quotes): none of its own (the stub binds 127.0.0.1:0); model claude-opus-5-5, level opus; CLAUDE_CONFIG_DIR and BRIEF_SEAT_LEVEL inside the quotes as the kit's launch line.
- (S7) HARD STOP: 23:26 AEDT 2026-12-01 (stamp plus 5 hours, printed by date -v+300M).
- (S8) HEAVY-SHA (`<src>/heavy.py`; `df9add82...` MEASURED by the drafter): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 (prefix df9add82469e re-hashed by Tuesday at the stamp).

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X165 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2388D2_SEAT-X165_oxpd2-oxpd1-end-user-session.md'"`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s354 at 18:26 (Read tool, whole kit)
