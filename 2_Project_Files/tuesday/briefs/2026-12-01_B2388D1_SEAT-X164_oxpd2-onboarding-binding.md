From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is lane X164: the binding of the onboarding engine's device port to the OXPd 1.x client** (plan B2388D, rank 1). Every file, folder and branch of yours carries `X164`, `x164` or `b2388`. Any `.tools/b*` folder, branch, STATUS or `owner.txt` without one of these is NOT yours: read it as a claim only, never write it, never break its lock.

Marks:
- **MEASURED**: the drafter printed it with the instrument named (sidecar `.measured` beside this kit).
- **DERIVED**: source reading or arithmetic, not run.
- **RELAYED**: read in another record.
- **UNMEASURED**: nobody has measured it.
- **PREDICTED**: a number this kit expects your run to print; nobody has run it.
- **NEVER RUN**: a STOP-severity check nobody has run on a real output of this lane. A failure you can trace to this kit's own wording is `STOPPED: NEEDS TUESDAY`, never yours to amend.

Drafted 2026-12-01 by a read-only drafter (Opus) for Tuesday s354 (commission B2388, lane D). The drafter's first `date` printed `Tue  1 Dec 2026 18:06:54 AEDT`; its facts were printed by `18:17:25 AEDT`. The scratch folder `<d>` is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2388D`.

**What the drafter RAN (MEASURED):** `gh api -X GET` reads (`commits/main`, `pulls?state=open`, `git/trees/<main>?recursive=1`, `pulls?state=all`); a scratch clone `<d>/clone` at `21764321` (read with `git`, `grep`, `sed`); `<d>/tools/facts.py` into `<d>/facts.out` (every `file:line` below, `MISSING 0`); `<d>/tools/disjoint.py` into `<d>/disjoint_out.txt`; the cell census and the new-token counts by `grep`; `shasum -a 256` of the six seat tools.

**What the drafter did NOT run:** no build, no test, no mutant, no lock, no commit, no push, no device, tenant or Azure call. Every test number below is PREDICTED.

**BASE is `main` at the stamp (Stamp S2).** The drafter read `21764321695af27d50539d0b32dceed20dce7e28` (PR 106), 948 tracked files. You cut ONE new branch `b2388/x164-onboarding-binding` from BASE, add ONE commit inside THE OWNED PATHS, and push only that branch. Tuesday opens the pull request. **No rebase in this lane.** BASE may be later than `21764321` (lane A, X162, or lane X165 may land first): that is NOT a STOP unless the later commit touches THE OWNED PATHS or changes a public member of `src/Datasec.Suite.Adapters.Oxpd1/` this kit names (REFUSE AT ONCE).

## THE AUTHORITY (quoted, never paraphrased)
- The engine's own README (`src/Datasec.Suite.Onboarding/README.md:7`): "The port is not bound to a device yet: this module references no other project, opens no connection and holds no credential"; its Not built list (`:76`): "The binding of `IOxpd1OnboardingDevice` to the OXPd 1.x client."; Limits (`:72`): "A listing has no bound on its length here; a bound belongs to the binding."
- Owed item 229 (`<project>/BACKLOG.md`, RELAYED): "the binding lane owns the mapping to the landed writer's calls, the ids passed through unchanged, the tests of a cancellation between calls and of a remove that throws, and a read back on a stopped undo".
- Owed item 245 (RELAYED): "Still owed, by the review's list: a caller that issues the credential and registers the agent with it, the lab tool's flags or the onboarding binding, the home-screen button with the host's format string".
- Plan B2388D (`tuesday/briefs/2026-12-01_B2388D_OXPD-NEXT-APP-LANES.md`, §2 and §3): rank 1, owned paths as below.
- **Every D-line and Q-line below is Tuesday's choice as coordinator. None is the product owner's.** Writing to a real device is NOT in this lane (it needs his cards K6/K7, plan B2356 §6, RELAYED).

## BLUF
1. **`Oxpd1OnboardingCatalogue`** holds the payloads the engine's keys stand for: at most one `Oxpd1CaCertificate`, exactly one `Oxpd1SignInAgent`, at most eight `Oxpd1TopLevelButton`s, and makes the engine's `OnboardingRequest` from them.
2. **`Oxpd1OnboardingDevice : IOxpd1OnboardingDevice`** maps the port's two calls onto the landed client and writer: three listings (`ReadCaStoreAsync`, `ReadAsync(GetAuthenticationAgentRecords)`, `ReadTopLevelButtonsAsync`) and six writes (import/remove CA, register/unregister agent, register/unregister button), each ONE executed call, the writer's `Oxpd1Applied` handed through as `DeviceApplied` of the same name.
3. **Two coverage cells** owed by item 229 on the ENGINE (against the landed fake): a cancellation between two writes, and an undo whose remove throws. The engine's code is NOT changed; "a read back on a stopped undo" stays owed (OUTSIDE THE FRAME).
4. **Nothing touches a device.** Every device answer is the test stub's on `127.0.0.1`. **Size (DERIVED):** 2 new source files, 2 new test files, 34 new cases, 8 mutants, one `ProjectReference` line, one `FrameworkReference` line, two lock files. One seat, one G1 gate.

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY**. **Your clone: `<project>/.tools/b2388-x164/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`. Lane folder `<project>/.tools/b2388-x164` (`<lane>`). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2356/seat-tools/` (READ and COPY only; the six files of kits X152, X160 and X162). **Working directory for every tool that takes a relative path: `<clone>`, passed as an absolute path to `git -C`, `dotnet --project`/`dotnet test` arguments and the runner's own `--cwd` form its header names; never `cd`.** **Port block: none of your own.** The stub binds `https://127.0.0.1:0`.

**You do NOT:**
- open, comment on, close or merge a pull request; push any ref but `b2388/x164-onboarding-binding`; push to `main`; force-push; amend, reset or rebase a pushed commit;
- change a repository or organisation setting or a code-scanning alert, or call Jira;
- write any file of `<repo>` or of `<project>/.tools/b*/**` but `<lane>`;
- write `heavy-slots` or a lock folder except through the runner;
- change any path outside THE OWNED PATHS; add a package; add an `InternalsVisibleTo`;
- touch the slnx, the props, `.github/**`, `build/**`, `packaging/**`, `deploy/**`, `contracts/**`, or any other project's folder (`src/Datasec.Suite.Adapters.Oxpd1/**` above all: lane X165 owns it, and you use only its public members at BASE);
- connect to any printer, device, tenant or host but `127.0.0.1`; read `Source_Documents/`, any key folder, `<project>/4_Credentials/.env` or a sibling project;
- message a human; run az, docker or ssh beyond what `git` runs; send HTTP to any host but through `gh api -X GET` and `git`;
- delete anything (quarantine to `<lane>/_quarantine/`); type `cd`.

**Every id, key, name, address, password, pin and certificate in the tests is SYNTHETIC and made in the test.**

model: claude-opus-5-5 (`<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus", MEASURED by `grep -n`). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE G1 gate**.

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy).
2. `<project>/CLAUDE.md`; the last six entries of `<project>/1_Project_Definition/CLARIFICATIONS.md`; owed items 229, 243 and 245 of `<project>/BACKLOG.md`.
3. Kit X162 `.../tuesday/briefs/2026-12-01_B2383B_SEAT-X162_oxpd2-n7b-print-device-scan-session.md` (THE WORK, THE CONTROLS, CHECKS: this kit copies their form), and kit X152 r1 `.../tuesday/briefs/2026-11-30_B2365_SEAT-X152_oxpd2-n7a-host-app-routes-r1.md` sections THE WORK Step 1, HEAVY, STANDING LINES, HOLDS (they apply here unless this kit says otherwise).
4. In `<clone>` at BASE, whole: every file of `src/Datasec.Suite.Onboarding/` and `tests/Datasec.Suite.Onboarding.Tests/`; `src/Datasec.Suite.Adapters.Oxpd1/{Oxpd1Writer,Oxpd1Client,Oxpd1ClientOptions,Oxpd1ReadResult,Oxpd1Read,Oxpd1NetworkCredential}.cs` and its `README.md`; `tests/Datasec.Suite.Adapters.Oxpd1.Tests/StubDevice.cs` (the model for your stub: NOT referenced, NOT copied whole); `src/Datasec.Suite.Lab/Commands/Oxpd1/Oxpd1Command.cs` lines 1020 to 1110 (the lab's reading of the agent records, your model for D-B3 b).

## THE DECISIONS (each Tuesday's default; each a Question at the stamp)
- **D-B1 (Q-B1) the catalogue.** New `src/Datasec.Suite.Onboarding/Oxpd1OnboardingCatalogue.cs`, `public sealed class Oxpd1OnboardingCatalogue`:
  - `public Oxpd1OnboardingCatalogue(Oxpd1CaCertificate? ca, Oxpd1SignInAgent agent, IReadOnlyList<Oxpd1TopLevelButton> buttons)`. A null agent or list: `ArgumentNullException`; a null button: `ArgumentException`. The constructor builds the engine's own `OnboardingRequest` from the keys (CA: `ca.Sha256`, lower-case hex, `Oxpd1Writer.cs:258`; agent and button: `Id.ToString("D")`) and lets its `ArgumentException` leave (more than `OnboardingRequest.MaxButtons`, a key twice, a button id equal to the agent's). No rule of its own beside the engine's.
  - `public OnboardingRequest Request(bool execute)`: a new request over the same items (kind order).
  - `internal bool TryFind(OnboardingItem item, out Oxpd1WriteCall add, out Oxpd1WriteCall remove)`: by kind and ordinal key equality; `add`/`remove` are `ImportCaCertificate`/`RemoveCaCertificate(ca)`, `RegisterSignInAgent(agent)`/`UnregisterSignInAgent(agent.Id)`, `RegisterTopLevelButton(b)`/`UnregisterTopLevelButton(b.Id)` (the landed factories, `Oxpd1Writer.cs:416` to `:459`), each a dry run as made.
  - `ToString()` returns the fixed text `Oxpd1OnboardingCatalogue`.
- **D-B2 the device.** New `src/Datasec.Suite.Onboarding/Oxpd1OnboardingDevice.cs`, `public sealed class Oxpd1OnboardingDevice : IOxpd1OnboardingDevice`:
  - `public Oxpd1OnboardingDevice(Oxpd1Client client, Oxpd1OnboardingCatalogue catalogue)`; it makes ONE `Oxpd1Writer` over the client and does NOT own or dispose the client. `public const int MaxListed = 64;` `ToString()` returns the fixed text `Oxpd1OnboardingDevice`.
- **D-B3 (Q-B3) `ListAsync`.** An undefined kind: `ArgumentOutOfRangeException` before any call. Then ONE call:
  - (a) CA: `ReadCaStoreAsync` (`Oxpd1Writer.cs:653`); `Outcome == Answered` and `Sha256.Count <= MaxListed`: `DeviceListing.Answered(store.Sha256)`; else `Unreadable()`.
  - (b) agent: `client.ReadAsync(Oxpd1Read.GetAuthenticationAgentRecords)` (`Oxpd1Client.cs:84`, `Oxpd1Read.cs:18`). Not `Answered`: `Unreadable()`. Answered: the result `Answer` is read in HP's shape ONLY: no attribute but a namespace declaration, no text but XML white space (space, tab, CR, LF), every child element named `AuthenticationAgentRecord` in the result's namespace, at most `MaxListed` of them, each record holding exactly ONE descendant whose local name is `id`, that one a direct child of the record, with no child element; its text, as the device wrote it (no trim), is the key. Any other shape: `Unreadable()`. (The engine then judges the key's form, `README.md` "A listing is usable only when...".)
  - (c) button: `ReadTopLevelButtonsAsync` (`Oxpd1Writer.cs:729`); `Answered` and `Ids.Count <= MaxListed`: `Answered(records.Ids)`; else `Unreadable()`.
  - The caller's own cancellation leaves as the client throws it (the engine reads it, O2). Any OTHER exception leaves too (misuse only, the client's README); the method holds no catch.
- **D-B4 (Q-B4) `WriteAsync`.** An undefined action or a null item: `ArgumentOutOfRangeException` / `ArgumentNullException` before any call. An item `TryFind` does not hold: `DeviceApplied.No`, **nothing sent**. Otherwise ONE `writer.WriteAsync((action == Add ? add : remove) with { Execute = true }, cancellationToken)` (`Oxpd1Writer.cs:620`) and `result.Applied` handed through by name (`Oxpd1Applied` `Yes`/`No`/`Unknown`, `Oxpd1Writer.cs:49`, to `DeviceApplied` of the same name). No catch; no retry; no read.
- **D-B5 the projects.** `src/Datasec.Suite.Onboarding/Datasec.Suite.Onboarding.csproj` gains exactly ONE line `<ProjectReference Include="../Datasec.Suite.Adapters.Oxpd1/Datasec.Suite.Adapters.Oxpd1.csproj" />` (in a new `ItemGroup`). `tests/Datasec.Suite.Onboarding.Tests/Datasec.Suite.Onboarding.Tests.csproj` gains exactly ONE line `<FrameworkReference Include="Microsoft.AspNetCore.App" />` (the form of `tests/Datasec.Suite.Adapters.Oxpd1.Tests/Datasec.Suite.Adapters.Oxpd1.Tests.csproj`, read at BASE). The two `packages.lock.json` of the two projects change by what ONE unlocked restore writes (project entries only). No package.
- **D-B6 README.** The header paragraph says the port is bound by `Oxpd1OnboardingDevice` over the OXPd 1.x client (and references Adapters.Oxpd1, opens connections only through it, holds no credential: the client's setting reader is the caller's). A section "The binding" states D-B1 to D-B4 and `MaxListed`. Not built loses `:76`'s line; it keeps `:78` reworded: "The stored device administrator's credential (the caller's: the client's setting reader)". Limits gain: the agent listing's shape rule; how a device answers each of the nine calls is UNMEASURED; the engine's stopped undo still does not read back (owed 229).

## THE OWNED PATHS (closed list; property first)
**The property:** `git diff --name-status <BASE>..HEAD` lists only files under `src/Datasec.Suite.Onboarding/` and `tests/Datasec.Suite.Onboarding.Tests/`; no file is deleted or renamed. (`S` = `src/Datasec.Suite.Onboarding`, `T` = `tests/Datasec.Suite.Onboarding.Tests`.)

| Path | A/M | What |
|---|---|---|
| `S/Oxpd1OnboardingCatalogue.cs` | A | D-B1 |
| `S/Oxpd1OnboardingDevice.cs` | A | D-B2 to D-B4 |
| `S/Datasec.Suite.Onboarding.csproj`, `S/packages.lock.json` | M | D-B5 |
| `S/README.md` | M | D-B6 |
| `T/Datasec.Suite.Onboarding.Tests.csproj`, `T/packages.lock.json` | M | D-B5 |
| `T/OnboardingStubDevice.cs` | A | the loopback stub (THE NEW CELLS) |
| `T/OnboardingBindingTests.cs` | A | QB01 to QB13 |

**NOT yours:** every other path, including `S/Oxpd1Onboarder.cs`, `S/IOxpd1OnboardingDevice.cs`, the other engine files and `T/OnboardingFakes.cs`, `T/OnboardTests.cs`, `T/UndoTests.cs`, `T/SkeletonTests.cs` (QB12 and QB13 USE the landed `FakeOxpd1Device` as it is). A need to change one is a STOP. **Proven at Step 6 by `git diff --cached --name-status <BASE>`.**

**The partition (FOR TUESDAY):** plan B2388D §2, `overlaps total: 0` against lanes A (X162), B (X163) and X165. X165 changes `src/Datasec.Suite.Adapters.Oxpd1/` ADDITIVELY (its kit forbids changing a landed public member), so this lane compiles on either order.

## FACTS (MEASURED by the drafter unless marked; re-print each at Step 2)
1. **BASE.** `21764321...`, 948 tracked files; 0 open pull requests at 18:06. The owned folders hold 16 blobs (`<d>/owned_blobs_X164_21764321.txt`, sha256 `df698316...`).
2. **BASE's hosted numbers** (`fleet/state/s354/main_21764321/hosted3.out`, Tuesday's run, RELAYED and re-read by the drafter at 18:12): `total: 3767` both legs, `skipped: 4` and `21`, `GUARD: clean (34 files)` and `(35 files)`, `RULES: clean (948 files)`, `UNIT-TEST FLOOR: ran 121, floor 121`, last line `HOSTED 21764321695af27d50539d0b32dceed20dce7e28: PASS`.
3. **Pointers at BASE** (`<d>/facts.out`): README `:7`, `:72`, `:76`, `:78`; `IOxpd1OnboardingDevice.cs:5`; `Oxpd1Onboarder.cs` caller-cancellation checks at `:74`, `:132`, `:249`, `:290`; `Oxpd1Writer.cs` `Oxpd1Applied` `:49`, `Oxpd1SignInAgent` `:126`, `Oxpd1CaCertificate` `:231`, `Oxpd1TopLevelButton` `:299`, `Ids` `:488`, `Sha256` `:525`, constructor `:613`, `WriteAsync` `:620`, `ReadCaStoreAsync` `:653`, `ReadTopLevelButtonsAsync` `:729`; `Oxpd1Client.cs` constructor `:52`, `ReadAsync` `:84`; `Oxpd1ClientOptions.cs:22` (host, pins, admin setting); `Oxpd1Read.cs:18`; lab agent-record reading `Oxpd1Command.cs:1070`. Re-print by `grep -n -F` at Step 2; a moved line is followed and named.
4. **The cell census at BASE** (`grep -c` with the indented pattern; column-1 `[Fact` count 0): Onboarding.Tests holds 4 `.cs` files, `[Fact` 18, `[Theory` 6, `[InlineData` 29.
5. **New tokens at BASE** (`grep -r -o -i -F` over `src`, `tests`, `build`, `.github`): `class Oxpd1OnboardingDevice`, `Oxpd1OnboardingCatalogue`, `OnboardingStubDevice`, `OnboardingBindingTests`, `QB0`, `QB1`, `x164`, `b2388` each 0. Controls: `IOxpd1OnboardingDevice` 7; `OB1` 10 (why the labels are `QB`).
6. **Landed cells that pin what this lane changes** (DERIVED; census over ALL of `tests/`): the only landed files naming `Onboarding` outside `T/` are none but `Devices.Tests/ValueRuleTests.cs:161` (`RegistrationState.Onboarding`, another type); no landed cell reads `Datasec.Suite.Onboarding.csproj`'s references (`grep -r -l -F 'Onboarding' tests` outside `T/`: only that file). `SkeletonTests` asserts the assembly name only: unchanged. **No landed cell changes.**
7. Toolchain, CodeQL: as kit X160's FACTS 8 (RELAYED). **Local CodeQL: NOT runnable.**

## THE NEW CELLS (in `T/OnboardingBindingTests.cs`, class `OnboardingBindingTests`; landed style: no xunit `Timeout`; every client in a cell has `Timeout = TimeSpan.FromSeconds(10)`, the landed Adapters.Oxpd1 cells' value; every summary names each device answer as the STUB's, never a device's)
**Test-side stub (FROZEN name): `T/OnboardingStubDevice.cs`, `internal sealed class OnboardingStubDevice : IAsyncDisposable`.** Kestrel on `https://127.0.0.1:0` with a self-signed certificate made in the test (its SHA-256 is the cell's pin); `POST /hp/device/webservices/OXPd/<service>` for `CertificateManagementService`, `AuthenticationService`, `UIConfigurationService`; it records each request (path, action, Basic user, body) and answers by action from a script: the listings (CA entries as base64 DER, agent records, button records, in HP's shape: copy the shapes the landed `StubDevice.cs` answers, read at source), the writes' empty response element, or a forced 401, 403, 500, SOAP fault. It holds the admin password `SYNTHETICadmin0011` and refuses any other with 401. It uses only public .NET and public Adapters.Oxpd1 members.

| Cell | Arrangement | Must assert |
|---|---|---|
| QB01 `[Theory]` rows `ca`, `agent`, `button` | the stub lists two entries of the row's kind | `ListAsync` answered; `Keys` equal the stub's two keys in its order; ONE request, the row's read action |
| QB02 `[Theory]` rows `ca500`, `agentfault`, `button401`, `wrongpin`, `agentnoid`, `agenttwoids`, `agentforeign`, `agentover64` | the row's fault, status, wrong pin (64 `a`), or agent answer shape (no `id`; two `id`; a sibling element of another name; 65 records) | `IsAnswered` false, `Keys` empty, no exception |
| QB03 `[Theory]` rows `ca`, `agent`, `agentcred`, `button` | catalogue with one item of the kind (`agentcred`: an agent with `NetworkCredential` user `syntheticuser` and a 43-character password of letters, digits, `-` and `_`, and `EnableSignoutNotification`; `button`: `InitialPostQueryFormatString` set) | `WriteAsync(Add, item)` is `Yes`; the stub saw ONE request, the row's add action, Basic user `admin`; its body holds the item's id (CA: the base64 of its DER) |
| QB04 `[Theory]` rows `ca`, `agent`, `button` | as QB03 | `WriteAsync(Remove, item)` is `Yes`; ONE request, the row's remove action |
| QB05 `[Theory]` rows `unauthorized`, `forbidden`, `fault`, `status500`, `nosetting` | an agent add; the stub forced; `nosetting`: the setting reader answers null | `No`, `No`, `Unknown`, `Unknown`, `No`; `nosetting`: the stub saw 0 requests |
| QB06 `[Fact]` | an item of each kind NOT in the catalogue, Add and Remove | `No` each; the stub saw 0 requests |
| QB07 `[Fact]` | empty stub; catalogue CA + agent + one button; `new Oxpd1Onboarder(device).OnboardAsync(catalogue.Request(true), ...)`, then `UndoAsync(result.Manifest, ...)` | `Onboarded`, then `Undone`; the stub's write actions in order import, register agent, register button, then unregister button, unregister agent, remove CA |
| QB08 `[Fact]` | as QB07 with `Request(false)` | `Planned`; the stub saw exactly 3 requests, all reads |
| QB09 `[Fact]` | the stub lists one agent record with another id | `RefusedForeignAgent`; 0 write requests |
| QB10 `[Theory]` rows `good`, `dupbutton`, `ninebuttons`, `buttonisagent` | catalogue constructor | `good`: `Request(true).Items` keys equal the payload keys in kind order and `Execute` true; the other rows `ArgumentException` |
| QB11 `[Fact]` | QB07's run with the agent of `agentcred` | no listing key, no result, manifest, catalogue or device `ToString`, and no exception text holds `SYNTHETICadmin0011` or the network password; control: the stub's own recorded agent-add body DOES hold the network password (it was sent) |
| QB12 `[Fact]` | the landed `FakeOxpd1Device`; a request of agent + two buttons; the caller's token cancelled from inside the fake's FIRST write (after it answers `Yes`) | the run ends `Cancelled`; the first row `Written`, the later rows `NotTried`; the fake saw ONE write |
| QB13 `[Fact]` | the landed fake; a manifest with two written rows; the fake's remove of the LAST-written row throws `InvalidOperationException` (not a cancellation) | the undo ends `StoppedUnknown`; `StillOwed` holds that row and the other; the fake saw ONE remove |

**QB12 and QB13 are coverage cells on landed engine code: PREDICTED GREEN at BASE.** If either is RED at BASE, `STOPPED: NEEDS TUESDAY <cell> red at BASE` (the engine is not yours to fix). Read the fake's members at source before writing them; a fake that cannot express the arrangement without an edit is a STOP of the same form.

**Counts (PREDICTED, DERIVED):** 27 `[InlineData]` rows + 7 `[Fact]` = **34 new cases**. Onboarding.Tests: files 4 → 6; `[Fact` 18 → 25; `[Theory` 6 → 12; `[InlineData` 29 → 56.

## THE MUTANTS (FROZEN by name, behaviour and expected reds; ONE edit each over your green code, in `<lane>/gate/mutants_x164.json` in `mutants_c3.py`'s form, written BEFORE the green run of Step 4)
| Name | Behaviour broken | Expected red (at least) |
|---|---|---|
| `mListAnyOutcome` | the CA listing is answered whatever the outcome | `OnboardingBindingTests.QB02` |
| `mAgentAnyElement` | the agent reading skips a child of another name | `OnboardingBindingTests.QB02` |
| `mAgentNoBound` | `MaxListed` not applied to the agent listing | `OnboardingBindingTests.QB02` |
| `mAddDryRun` | the add is sent without `Execute` | `OnboardingBindingTests.QB03` |
| `mRemoveAsAdd` | a Remove sends the add call | `OnboardingBindingTests.QB04` |
| `mUnknownAsYes` | `Unknown` is handed back as `Yes` | `OnboardingBindingTests.QB05` |
| `mAbsentItemSends` | an item not in the catalogue sends the agent's add | `OnboardingBindingTests.QB06` |
| `mCatalogueNoRequest` | the catalogue does not build the engine's request (no refusal of a key twice) | `OnboardingBindingTests.QB10` |

ONE suite (`Datasec.Suite.Onboarding.Tests`). The run's last line must read `MUTANTS: 8 of 8 MATCH, 8 of 8 undone equal`. A row that cannot be ONE edit is `STOPPED: NEEDS TUESDAY <name>`.

## THE REQUIRED SECTION (properties; at least these shapes)
- **P1:** a listing the binding cannot read whole is never answered (QB02, any shape the reading rule refuses).
- **P2:** nothing is written that the catalogue does not hold (QB06), and nothing in a dry run (QB08).
- **P3:** every write is ONE executed call, its end handed through unchanged (QB03 to QB05).
- **P4:** no secret reaches a key, a result, a `ToString` or an exception (QB11).
- **P5:** the engine and the binding together write and undo in order (QB07) and refuse a foreign agent (QB09).
- **P6:** no landed cell changes.
**OUTSIDE THE FRAME (name each in STATUS; no cell):** (i) every real device answer (UNMEASURED until a device run with the product owner's word); (ii) the read back on a stopped undo (owed 229, engine code); (iii) who issues the network credential and runs this on a device (the host or the lab: a later lane); (iv) the admin password as a .NET `string` in the client's setting reader (the adapter's API).

## THE CONTROLS
- **Red first:** none possible for the new types (no BASE code): the mutants are the control. QB12, QB13 GREEN at BASE as above.
- **Green (PREDICTED):** the Onboarding.Tests executable `Failed: 0`, its `Total:` = BASE's + 34; the whole solution `failed: 0`.
- **A red landed cell is a STOP. Selectors: NONE** for the green proof and the mutants. Print every run's Total line; a total of 0 is a STOP.

## THE TOOLS
`<src>` holds the six files at the sha256 values MEASURED by the drafter at 18:1x: `clone.py` `6dc83945...`, `heavy.py` `df9add82...`, `hosted3.py` `969fe376...`, `mutants_c3.py` `08e43be7...`, `run_step.py` `ee322803...`, `words.py` `6f932dc5...` (full values in the sidecar). A difference is a STOP. **NEVER RUN by this drafter:** all six tools and the Step-6 checks script you write.

## THE WORK
0. **Step 0:** STATUS at `<project>/1_Project_Definition/Briefs/2026-12-01_B2388_X164_STATUS.md`. FIRST line `PROGRESS B2388-X164: PENDING`, within 5 minutes. The REFUSE checks come first. Copy the kit into `Briefs/` (`cp -n`, `cmp`, sha256, 0 unfilled slots). Print `date`, `LC_ALL=C uptime`, `df -g`. Target READY = Step 0 + 300 minutes; push by + 270; HARD STOP = S7. The LAST line is a `WORKING:` line, updated after each step.
1. **Setup:** kit X152 r1's Step 1, token for token, with these names, except: after `clone.py`, `git -C '<clone>' switch -c b2388/x164-onboarding-binding <BASE>`; `rev-parse HEAD` must print BASE (S2); the owned blobs must equal `<d>/owned_blobs_X164_21764321.txt` when BASE's owned folders are unchanged (another list: print it and name the difference); BASE's hosted run by `hosted3.py <BASE sha40>` with BASE's numbers (FACTS 2 when BASE is `21764321`) must print `PASS`; then BASE's restore (`CI=true`), the build and the Onboarding.Tests executable `Total:`; then `predictions.txt`.
2. **READ WHAT YOU BUILD ON** (READ WHOLE item 4). Re-print FACTS 3 to 6. Write `<lane>/scratch/reading.md`: the shapes the landed `StubDevice.cs` answers for the three listings; `Oxpd1ClientOptions`' host and pin rules; the members of `FakeOxpd1Device`. Where source differs from this kit, follow the source and say so under DEVIATIONS (a FROZEN name or an assertion never moves).
3. **THE CODE and the cells:** the two csproj lines, then ONE unlocked restore (no `CI`) through the runner; `git diff --stat -- '*.json'` must list exactly the two lock files, each differing from BASE by project entries only (a `python3 -I` script prints it); every later restore carries `CI=true`. Then D-B1 to D-B6, the stub and QB01 to QB13. Write `cells.txt`.
4. **GREEN, then the mutants:** the Onboarding.Tests executable `Failed: 0`; the whole solution `failed: 0` (`TIMEOUT=1800`); the rows file and its sha256; `--list` must read `LIST: 8 mutants, 1 suites, <n> cells`; the run must end `MUTANTS: 8 of 8 MATCH, 8 of 8 undone equal`; then the build and the executable again.
5. **THE CHAIN** (kit X152 r1 Step 5): the locked `--force` restore, the build, the tests, both publishes, both `GUARD:` lines, `unittest` (`Ran 121`), `repo_rules.py`. PREDICTED: `RULES: clean (952 files)` (948 + 4 added); guards unchanged at 34 and 35 (the Server publish does not reference Onboarding: DERIVED from the Server csproj at BASE). **Any difference of the publish file lists against BASE's is a STOP.**
6. **CHECKS** (your `python3 -I` script, each with a planted control that must FIRE): (1) the property; (2) no file outside the owned list; (3) the two csproj diffs are exactly D-B5's two lines; (4) landed test files unchanged (`git diff --name-only` lists none of the four); (5) every FROZEN name by `grep -n -F`; (6) no `ILogger`, `Log` call or `Console.Write` in added `S/` lines; (7) `B2[0-9]{3}` and `X1[0-9]{2}` 0 over added lines and the message (controls `_B2388_` and `_X164_`); (8) no host but `127.0.0.1` and `example.test` in added lines; (9) no added `S/` line holds a 64-hex literal, a `catch`, or the word `password` outside a member NAME; (10) every new cell's client sets `Timeout`. Then gitleaks and `words.py` (`WORDS: clean (2 files)`), and `CodeQL local: NOT RUN (not runnable here; the proof is the pull request's hosted check)`.
7. **Commit, push, hosted** (kit X152 r1 Step 7, with its names): ONE commit; subject at most 300 characters starting `OXPd onboarding:`; body the one line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`; the repo's configured identity only (no `-c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`), and print `git log --format='%h %ae | %ce' -1`; `merge-base --is-ancestor <BASE> HEAD` rc 0; push by sha (no force); read back `compare/<BASE>...<head>` ahead 1, behind 0; `hosted3.py <sha40> --wait` with PREDICTIONS' numbers, last line `HOSTED <sha40>: PASS`. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.** `CodeQL: owed to the pull request (Tuesday)`.
8. **Context band and handover:** at about 70% context start no new step; at about 75% stop at a safe boundary (files whole, processes stopped by pid) and write `<project>/1_Project_Definition/Briefs/2026-12-01_B2388_X164_HANDOVER.md` with last line `HANDOVER B2388-X164: next <step> | done <steps>`.
9. **STATUS sections:** Step 0 | Q AS STAMPED | Toolchain | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS | PREDICTIONS | THE READING | THE CODE | GREEN | THE MUTANTS | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish:** `READY B2388-X164: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2388-X164: next <step> | done <steps>`.

**PRIOR-WORK CHECK (Step 1):** `matching-refs/heads/b2388` 0 rows; `git grep -c -F 'Oxpd1OnboardingCatalogue' HEAD -- src tests` rc 1 (control: `IOxpd1OnboardingDevice` found); no open pull request from a `b2388` branch.

## PREDICTIONS (write into `predictions.txt` at Step 1; all PREDICTED)
| Tree | total (both legs) | skipped L/W | rules | unit/floor | guards L/W | Onboarding.Tests executable |
|---|---|---|---|---|---|---|
| your head on BASE `21764321` | **3801** | 4 / 21 | **952** | 121 / 121 | 34 / 35 | BASE's `Total:` + 34 |

If BASE is not `21764321`, re-derive every number from that BASE's hosted run and print the arithmetic. **The pull request's checks (Tuesday's): linux, windows, rules, secret-scan, Analyze and `CodeQL` all `success`, 0 new alerts.**

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- The onboarding engine's device port is bound to the OXPd 1.x client: a catalogue holds the CA, the sign-in agent and the home-screen buttons the engine's keys stand for; the three listings and six writes go through the landed client and writer, one executed call each. Proved against a loopback stub only; no device has been written.
- Two engine paths no test drove are now covered (a cancellation between writes, an undo whose remove throws). Still owed: the read back on a stopped undo; a caller that issues the credential and runs the onboarding on a device.

## FOR TUESDAY
- **The partition:** plan B2388D §2. X165 must stay additive in Adapters.Oxpd1.
- **THE G1 BRIEF:** read `<BASE>..<head>` whole. Ask: can any listing the reading rule should refuse reach the engine as answered; can anything be written that the catalogue does not hold, or in a dry run; is each write one executed call with its end handed through; can a secret reach a key, a result or a text; does the stub stand in honestly for HP's shapes (compare with the landed `StubDevice.cs`). Also read the hosted run and the PR's CodeQL check.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is made)
- A stamp slot is unfilled (`/usr/bin/grep -c -E '_''_''_''_'` over the Step-0 copy must print 0), or the last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- BASE (S2) is not `main`'s head at your Step 1; or `main` holds a commit after `21764321` that touches THE OWNED PATHS, or changes (not adds) a line declaring a public member of `src/Datasec.Suite.Adapters.Oxpd1/` named in FACTS 3 (`compare/21764321...main` files and patch).
- A branch `b2388/x164*` exists.
- More than one `Datasec/OXPd2-X164` pane, or any pane of a lane that owns a path of THE OWNED PATHS.
- `.private` or `.permissions.push` is not `true`; dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing or a sha256 differs; less than 25 GiB is free; `heavy-slots` holds anything but `2` and a line feed.

## HEAVY
Kit X152 r1's HEAVY section applies **token for token**, with `<lane>` and `'B2388 seat X164'`. One heavy job at a time through `<lane>/gate/heavy.py`; exactly ONE unlocked restore (Step 3), every other restore with `CI=true`. Allow about 100 minutes of heavy work in all: Steps 1 (4 jobs), 3 (about 5), 4 (4 + 16 + 2) and 5 (5).

## STANDING LINES
Kit X152 r1's STANDING LINES and HOLDS apply, with one change: the project file changes allowed are D-B5's two lines and the two lock files. STATUS and a HANDOVER are built whole, written to a temp file beside the target, then `os.replace`d (encode the ADDED bytes and check them; `cmp` the prefix against a before-copy).

**No message to any human. No Jira. No tenant, printer, device or Azure. Never skip a failure. Never delete. Not run = NOT RUN. Source beats this kit for pointers and counts; a FROZEN name, a status, a cell's assertion or a mutant's expected red is never changed by you.**

## Questions with defaults (Tuesday answers at the stamp)
- **Q-B1:** a catalogue of payloads keyed by the engine's keys (default). Alternative: change the engine's port to carry payloads (engine code, a larger review).
- **Q-B3:** the agent listing read from the client's masked `Answer` by the strict shape rule here (default). Alternative: a typed agent-records read in Adapters.Oxpd1 (X165's paths; it would serialise the two lanes).
- **Q-B4:** an item the catalogue does not hold is `No`, nothing sent (default). Alternative: throw.
- **Q-B5:** `MaxListed` 64 for all three listings (default; DERIVED, no device value known). Alternative: no bound.
- **Q9:** names `X164`, `b2388-x164`, branch `b2388/x164-onboarding-binding`, pane `Datasec/OXPd2-X164`; READY at Step 0 + 300; one G1 gate; Opus.

## Stamp
The unstamped copy reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 18:27 AEDT 2026-12-01 by Tuesday s354: the kit read whole (Read tool, 217 lines); re-printed at source (gh api -X GET raw at 21764321, command printed 18:26:46): Onboarding README.md:7 '... The port is not bound to a device yet: this module references no other project, opens no ...' and :76 '- The binding of `IOxpd1OnboardingDevice` to the OXPd 1.x client.'; Oxpd1Writer.cs:620 'public async Task<Oxpd1WriteResult> WriteAsync(Oxpd1WriteCall call, ...' and :653 'public async Task<Oxpd1CaStore> ReadCaStoreAsync(...'; BASE's hosted3.py run by Tuesday in this session: 'HOSTED 21764321695af27d50539d0b32dceed20dce7e28: PASS', 'hosted rc=0'; heavy.py prefix df9add82469e. One sentence of THE TOOLS carries the drafter's estimated clock for its hash read: it is the drafter's, not a reading to match.
- (S2) BASE (`main`'s head; the owned folders and the named Adapters.Oxpd1 members unchanged since `21764321`; `matching-refs/heads/b2388`): main 21764321695af27d50539d0b32dceed20dce7e28 (read 18:26:46); matching-refs/heads/b2388 0 rows at 18:25:52; the owned folders and the named Adapters.Oxpd1 members unchanged (it IS main). X165 (launched 18:26:36) may land first; it is additive in Adapters.Oxpd1 by its own kit.
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes allowed beside this one; X165's state; `<lane>` absent; `heavy-slots`): allowed beside this seat: Datasec/OXPd2-X165 (pane %970, Adapters.Oxpd1 and its tests only, additive), and later X162/X163 (disjoint by plan B2388D); <lane> .tools/b2388-x164 absent (ls); heavy-slots reads '2' and a line feed (od -c at 18:25:52).
- (S4) Q-ANSWERS (Q-B1, Q-B3, Q-B4, Q-B5, Q9): Q-B1 yes (a catalogue of payloads keyed by the engine's keys); Q-B3 yes (the strict shape rule over the client's masked Answer); Q-B4 yes (an item not held is No, nothing sent); Q-B5 yes (MaxListed 64); Q9 as written. All Tuesday's calls as coordinator, none the product owner's.
- (S5) LAUNCH WINDOW: now.
- (S6) PORT BLOCK AND MODEL RECEIPT (none of its own; level opus; both variables inside the quotes): none of its own (the stub binds 127.0.0.1:0); model claude-opus-5-5, level opus; CLAUDE_CONFIG_DIR and BRIEF_SEAT_LEVEL inside the quotes as the kit's launch line.
- (S7) HARD STOP: 23:57 AEDT 2026-12-01 (stamp plus 5.5 hours, printed by date -v+330M).
- (S8) HEAVY-SHA (`<src>/heavy.py`; `df9add82...` MEASURED by the drafter): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 (prefix df9add82469e re-hashed by Tuesday at 18:25:52).

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X164 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2388D1_SEAT-X164_oxpd2-onboarding-binding.md'"`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s354 at 18:27 (Read tool, whole kit)
