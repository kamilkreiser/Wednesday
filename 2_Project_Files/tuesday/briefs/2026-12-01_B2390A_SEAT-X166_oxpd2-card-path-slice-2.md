From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is lane X166: the OXPd 1.x card path, slice 2: the HID reports of an owned card reader decoded through the landed cards library, per device and reader, against fakes only** (commission B2390, lane A; plan B2388D, rank 3, toward WC-1). Every file, folder and branch of yours carries `X166`, `x166` or `b2390`. Any `.tools/b*` folder, branch, STATUS or `owner.txt` without one of these is NOT yours: read it as a claim only, never write it, never break its lock.

Marks:
- **MEASURED**: the drafter printed it with the instrument named (sidecar `.measured` beside this kit).
- **DERIVED**: source reading or arithmetic, not run.
- **RELAYED**: read in another record.
- **UNMEASURED**: nobody has measured it.
- **PREDICTED**: a number this kit expects your run to print; nobody has run it.
- **NEVER RUN**: a STOP-severity check nobody has run on a real output of this lane. A failure you can trace to this kit's own wording is `STOPPED: NEEDS TUESDAY`, never yours to amend.

Drafted 2026-12-01 by a read-only drafter (Opus) for Tuesday s355 (commission B2390, lane A). The drafter's first `date` printed `Tue  1 Dec 2026 18:36:25 AEDT`; writing started at `Tue  1 Dec 2026 18:45:12 AEDT`. The scratch folder `<d>` is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2390A` (its own clone `<d>/clone` at `21764321`, `tree.txt`, `tools/closure.py`, `tools/facts.py`, `closure_out.txt`, `facts.out`, `owned_blobs_X166_plan_21764321.txt`, `words/`).

**What the drafter RAN (MEASURED):** `gh api -X GET` reads (`commits/main`, `pulls?state=open`, `git/matching-refs/heads/b2388` and `heads/b2390`); a `git clone --depth 1` into `<d>/clone` (HEAD `21764321`, 948 tracked files); `<d>/tools/closure.py` into `<d>/closure_out.txt`; `<d>/tools/facts.py` into `<d>/facts.out` (every `file:line` below, `MISSING 1`, the planted control); the cell census and the new-token counts by `grep`; `shasum -a 256` of the six seat tools; a copy of `words.py` (same sha256) over this kit's frozen names and commit subject (`<d>/words/frozen_names.txt`: `WORDS: clean (1 files)`) and its `--control` (`CONTROL FIRED: 13 of 13`).

**What the drafter did NOT run:** no restore, no build, no test, no mutant, no lock, no commit, no push, no device, reader, tenant or Azure call. Every test number below is PREDICTED.

## WHEN THIS LANE MAY START (the one fact a path census missed; MEASURED by `<d>/tools/closure.py`)
- The decode needs ONE `ProjectReference` from the Agents project to `src/Datasec.Suite.Cards` (owed item 207: "the card decode through the cards library, which needs a project reference from the agent host to the cards project"). NuGet lists every project of a project's reference closure in its lock file: over the 56 lock files at `21764321` the program printed `locks checked 56; closure equals the lock's project entries in 56; mismatches 0`. So that one line changes **4** lock files, not 2: `locks changed by a ProjectReference added to the Agents project: 4` (the Agents project's, its test project's, `src/Datasec.Suite.Server/packages.lock.json` and `tests/Datasec.Suite.Server.Tests/packages.lock.json`; the Server references the Agents project, `src/Datasec.Suite.Server/Datasec.Suite.Server.csproj:10`). CI restores with `dotnet restore --locked-mode` (`.github/workflows/ci.yml:41` and `:102`), so a branch that leaves the Server locks stale fails both legs.
- The two Server lock files are lane X162's (commission B2388 lane A owns `src/Datasec.Suite.Server/**` and `tests/Datasec.Suite.Server.Tests/**`, and its D-N5 rewrites both). With them in THE OWNED PATHS the program printed `[X166 true paths] ... overlaps total: 2` (both with `A_X162`); with plan B2388D row 3's paths alone `overlaps total: 0`.
- **So this lane launches only when (a) BASE holds lane X162's landing, or Tuesday's Stamp S2 says lane X162 ended unlanded; and (b) no live lane owns a path under `src/Datasec.Suite.Server/` or `tests/Datasec.Suite.Server.Tests/` (Stamp S3).** Both are REFUSE AT ONCE items.
- The Server publish also gains the cards assembly: each leg's `GUARD:` file count rises by 2 (`.dll` and `.pdb`, DERIVED as kit X162 derived its own two assemblies; neither leg's publish holds it at `21764321`, the Server lock lists no `datasec.suite.cards`, MEASURED: `of them already listing datasec.suite.cards: 0`).

**BASE is `main` at the stamp (Stamp S2).** The drafter read `21764321695af27d50539d0b32dceed20dce7e28` (PR 106), tree `43866d18a9652e1ff07536e9f3303b43ce51434b`, 948 tracked files; BASE will be later (lane X162 lands first). You cut ONE new branch `b2390/x166-card-decode` from BASE, add ONE commit inside THE OWNED PATHS, and push only that branch. Tuesday opens the pull request. **No rebase in this lane.** A commit after `21764321` is a STOP only if it touches `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/**`, either Agents project file or lock, `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/**`, `src/Datasec.Suite.Cards/**`, or changes (not adds) a line declaring a member this kit names in FACTS 3. Landings in `src/Datasec.Suite.Server/**` (X162), `src/Datasec.Suite.Adapters.Oxpd1/**` (X165), `src/Datasec.Suite.Onboarding/**` (X164), `Callbacks/Oxpd1CallbackCredentials.cs` and `Callbacks/README.md` of the Agents project (X163, comment lines only) and the records (R370) are NOT a STOP.

## THE AUTHORITY (quoted, never paraphrased)
- The folder's own README (`src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/README.md:8`): "Later slices bring: the decoding of a card from the reports (the landed cards library), the reserve call and the pre-prompt answer, ..."; Limits (`:51`): "The reports are never decoded here. Which bytes make a card, and whether one tap spans one or several events, is the cards library's and is UNMEASURED on a real reader."
- Owed item 207 (`<project>/BACKLOG.md`, RELAYED): "Owed to later slices (relayed from the kit, checked by the review's reader): the card decode through the cards library, which needs a project reference from the agent host to the cards project, a reader keyed by device and reader, and the guard on a stale read".
- Owed item 206 (RELAYED): "owed to the folder's next change, the card path's second slice: one README Limits line naming both looser forms, or a reading that refuses attributes and checks the timestamp as a date and time".
- The cards library (`src/Datasec.Suite.Cards/CardReadAssembler.cs:5`): "One instance per reader of one printer. Not thread-safe: the caller serialises every call. Reads no clock: the caller passes the time in."
- **Every D-line and Q-line below is Tuesday's choice as coordinator. None is the product owner's.** No reader is plugged in and no device is called in this lane (the first device run with a reader needs his word).

## BLUF
1. **`Oxpd1CardDecoder`** keeps ONE landed `CardReadAssembler` per reader of each device (key: device key, vendor id, product id, serial number), feeds it the event's `Input` reports in ordinal order with a monotonic time, and gives out each finished read as an **`Oxpd1CardRead`** (the reader's key plus the cards library's `CardRead`). A reader opens only on ordinal 1 of a server context id; a new server context id starts a new read; an `OwnedAccessoryEvent` of `ContextCreated` or `ContextRevoked` forgets the reader; at most `MaxReaders` (64) readers are held.
2. **`Oxpd1CardReportHandler : IOxpd1AccessoriesCallbackHandler`** joins slice 1's checked endpoint to the decoder and hands each read, in order, to an **`IOxpd1CardSink`** the host gives. Nothing here looks a user up, reserves a context or signs anyone in.
3. **Item 206** is closed by its first form: one README Limits line naming both looser forms.
4. **Size (DERIVED):** 2 new source files, 2 new test files, 19 new cases in 12 cells, 11 mutants, one `ProjectReference` line, 4 lock files (2 of them the Server's, lock entries only). One seat, **one G1 gate** (the card is a sign-in surface).

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY**. **Your clone: `<project>/.tools/b2390-x166/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`. Lane folder `<project>/.tools/b2390-x166` (`<lane>`). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2356/seat-tools/` (READ and COPY only; the six files of kits X152, X160, X162 and X164), plus `<d>/tools/closure.py` (READ and COPY only). **Port block: none of your own.** No cell opens a connection.

**THE WORKING DIRECTORY (every tool that takes a path):** you never type `cd`. Every path you hand a tool is ABSOLUTE and single-quoted (`<project>` holds `!`). `heavy.py` runs its ONE command with its working directory set to its 4th argument: that argument is always `'<clone>'`, so a relative `dotnet` argument such as `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests.csproj` resolves inside your clone; `heavy.py` sets `DOTNET_ROOT` to `<project>/.tools/dotnet` (10.0.404, MEASURED by `--version`) and puts it first on `PATH`. Give `mutants_c3.py` and `run_step.py` the ABSOLUTE `'<clone>'`. A `python3 -I` script of yours uses `git -C '<clone>'`. **First prove it (Step 1):** `python3 -I '<lane>/gate/heavy.py' '<lane>' 'B2390 seat X166' s1-cwd-proof '<clone>' -- /bin/pwd -P` writes a log whose one line is `<clone>`'s realpath (NEVER RUN by the drafter; a different line is `STOPPED: NEEDS TUESDAY cwd proof <line>`).

**You do NOT:**
- open, comment on, close or merge a pull request; push any ref but `b2390/x166-card-decode`; push to `main`; force-push; amend, reset or rebase a pushed commit;
- change a repository or organisation setting or a code-scanning alert, or call Jira;
- write any file of `<repo>` or of `<project>/.tools/b*/**` but `<lane>`;
- write `heavy-slots` or a lock folder except through the runner;
- change any path outside THE OWNED PATHS; add a package; add an `InternalsVisibleTo`;
- touch the slnx, the props, `.github/**`, `build/**`, `packaging/**`, `deploy/**`, `contracts/**`, `src/Datasec.Suite.Cards/**`, `Callbacks/**` of the Agents project (lane X163 owns two files there), or any path of `src/Datasec.Suite.Server/` or `tests/Datasec.Suite.Server.Tests/` but their two lock files;
- connect to any printer, device, reader, tenant or host; read `Source_Documents/`, any key folder, `<project>/4_Credentials/.env` or a sibling project;
- message a human; run az, docker or ssh beyond what `git` runs; send HTTP to any host but through `gh api -X GET` and `git`;
- delete anything (quarantine to `<lane>/_quarantine/`); type `cd`.

**Every key, id, serial, context id, password and report byte in the tests is SYNTHETIC and made in the test.** No code comment, test name or string you add names a gate, a finding, a review, a B-number, a seat or a person (`words.py` counts those classes).

model: claude-opus-5-5 (`0_Brain/dashboard/data/models_latest.json`, level `opus`). `<project>/CLAUDE.md:7` "**Model:** every agent on this project runs on the newest Opus" (MEASURED by `grep -n`). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE G1 gate**.

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy).
2. `<project>/CLAUDE.md`; the last six entries of `<project>/1_Project_Definition/CLARIFICATIONS.md`; owed items 206 and 207 of `<project>/BACKLOG.md`.
3. Kit X164 `.../tuesday/briefs/2026-12-01_B2388D1_SEAT-X164_oxpd2-onboarding-binding.md` (THE WORK, CHECKS: this kit copies their form), and kit X152 r1 `.../tuesday/briefs/2026-11-30_B2365_SEAT-X152_oxpd2-n7a-host-app-routes-r1.md` sections THE WORK Step 1, Step 5, Step 7, HEAVY, STANDING LINES, HOLDS (they apply here unless this kit says otherwise).
4. In `<clone>` at BASE, whole: every file of `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/` and `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/` (the test file over 400 lines may be read by program for every line this kit names; say so under DEVIATIONS); `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Callbacks/CallbackFakes.cs`; every `.cs` file of `src/Datasec.Suite.Cards/`; `tests/Datasec.Suite.Cards.Tests/NoLoggingReferenceTests.cs`; `tests/Datasec.Suite.SignIn.Tests/TestClock.cs` (the model for `CardTime`).
5. The heavy runner `<lane>/gate/heavy.py` lines 1 to 40 (its header) and its refusal lines (`/usr/bin/grep -n -i -E 'sys.exit|BLOCKED' '<lane>/gate/heavy.py'`).

## THE DECISIONS (each Tuesday's default; each a Question at the stamp)
- **D-C1 (Q-C1) the decoder.** New `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/Oxpd1CardDecoder.cs`, namespace `Datasec.Suite.Adapters.Oxpd1.Agents.Accessories`:
  - `public sealed class Oxpd1CardDecoder`, `public const int MaxReaders = 64;`, constructor `public Oxpd1CardDecoder(TimeProvider time, DecoderSelection selection = DecoderSelection.DesignDefault, bool enableConditionalReaders = false)`: a null `time` is `ArgumentNullException`, an undefined `selection` `ArgumentOutOfRangeException`, both before any state. It takes `time.GetTimestamp()` once as its start.
  - `public IReadOnlyList<Oxpd1CardRead> Decode(Oxpd1HidReportEvent hidReportEvent)`; `public void Observe(Oxpd1OwnedAccessoryEvent ownedAccessoryEvent)`; `public IReadOnlyList<Oxpd1CardRead> Tick()`; `public int Readers { get; }` (the count held). A null argument is `ArgumentNullException`. `ToString()` returns the fixed text `Oxpd1CardDecoder`.
  - Every public member runs under ONE private lock object (named `sync`), and the time is taken INSIDE it: `DateTimeOffset.UnixEpoch + time.GetElapsedTime(start)` (monotonic; the cards library's time rule, `CardReadAssembler.cs:20` to `:26`, read at source).
- **D-C2 (Q-C2) the reader rules of `Decode`** (one reader = the key (`DeviceKey`, `VendorId`, `ProductId`, `SerialNumber`), ordinal string comparison; its state = ONE `CardReadAssembler` made by the PUBLIC constructor `new CardReadAssembler(vendorId, productId, selection, enableConditionalReaders)` (`CardReadAssembler.cs:108`) plus the server context id it opened on), in this order:
  - (a) `ServerContextId` null: nothing is decoded, no state changes, an empty list.
  - (b) no state for the key, or a state whose server context id differs (ordinal) from the event's: when `Ordinal` is 1, a new state REPLACES it (a new key when `Readers` is `MaxReaders`: nothing, an empty list); when `Ordinal` is not 1, nothing is decoded and the state is left as it is.
  - (c) the event goes to the state's `Accept((long)Ordinal, inputs, now)` (`:173`), where `inputs` is a new `byte[]` per report whose `Type` is `Oxpd1HidReportType.Input`, in event order (`Data.ToArray()`); `Output` and `Feature` reports are never fed. An event with no `Input` report is still accepted (it uses its ordinal).
  - (d) each `CardRead` returned becomes ONE `Oxpd1CardRead` of that key, in the order returned.
- **D-C3 `Observe`.** `ContextCreated` and `ContextRevoked` remove the key's state (if any); `ContextResent` changes nothing. An undefined code is `ArgumentOutOfRangeException`.
- **D-C4 `Tick`.** Each held state's `Tick(now)` (`:247`); every `CardRead` returned becomes an `Oxpd1CardRead` of its key (no order promised between readers).
- **D-C5 the read.** In `Oxpd1CardDecoder.cs`: `public sealed class Oxpd1CardRead` with an `internal` constructor and the get-only members `DeviceKey`, `VendorId` (`ushort`), `ProductId` (`ushort`), `SerialNumber`, `Read` (`CardRead`). `ToString()` returns `"Oxpd1CardRead " + Read` (the landed `CardRead.ToString` never prints the card string, `CardRead.cs:41` to `:46`): no key, no id, no serial number.
- **D-C6 (Q-C6) the handler and the sink.** New `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/Oxpd1CardReportHandler.cs`:
  - `public interface IOxpd1CardSink { Task CardReadAsync(Oxpd1CardRead read, CancellationToken cancellationToken); }`
  - `public sealed class Oxpd1CardReportHandler : IOxpd1AccessoriesCallbackHandler`, constructor `(Oxpd1CardDecoder decoder, IOxpd1CardSink sink)` (null: `ArgumentNullException`). `HidReportAsync`: `decoder.Decode(event)`, then `await sink.CardReadAsync(read, cancellationToken)` for each read in order, OUTSIDE the decoder's lock. `OwnedAccessoryAsync`: `decoder.Observe(event)`, a completed task. No catch (the landed endpoint turns a throw into its Receiver fault, `Oxpd1CheckedAccessoriesEndpoint.cs:220`). `ToString()` returns `Oxpd1CardReportHandler`.
- **D-C7 the project.** `src/Datasec.Suite.Adapters.Oxpd1.Agents/Datasec.Suite.Adapters.Oxpd1.Agents.csproj` gains ONE new `ItemGroup` holding exactly ONE line `<ProjectReference Include="../Datasec.Suite.Cards/Datasec.Suite.Cards.csproj" />` (3 added lines, 0 removed). The test project file does NOT change (the reference flows to it, as the Agents reference flows to `Server.Tests`). ONE unlocked restore rewrites exactly the 4 lock files of THE OWNED PATHS, each by lock entries only: a new `datasec.suite.cards` entry of type `Project`, and (where the lock lists the Agents project) the Agents entry gaining the dependency `Datasec.Suite.Cards` (the form of the Lab lock's `datasec.suite.jobs` entry, read at BASE). If the test project cannot see the cards library's types without its own reference: `STOPPED: NEEDS TUESDAY test project reference`.
- **D-C8 README** (`Accessories/README.md`): the title and header say the folder now holds the first two slices and the second decodes the reports through the cards library; `:8`'s list loses "the decoding of a card from the reports (the landed cards library)"; the table gains `Oxpd1CardDecoder`, `Oxpd1CardRead`, `IOxpd1CardSink`, `Oxpd1CardReportHandler`; a section "Decoding" states D-C2 to D-C4 and `MaxReaders`; Limits: `:47` and `:51` are rewritten to say the decoder holds the order and the window through the cards library; `:55` loses "decodes a card"; they gain (i) item 206's line: the endpoint takes an attribute on any element of an event and checks the timestamp for its length only, looser than HP's schema in those two forms, and no attribute value or timestamp reaches a handler; (ii) the reader that loses ordinal 1 of a server context stays silent until the next one; (iii) a reading started again under the SAME server context id is read as late copies (the host gives each start of reading its own id, a later slice); (iv) no stale-read guard yet (the architecture's section 5.8); (v) which bytes a real reader sends is UNMEASURED.

## THE OWNED PATHS (closed list; property first)
**The property:** `git diff --name-status <BASE>..HEAD` lists only files under `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/` and `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/`, plus the Agents project file and the 4 lock files below; no file is deleted or renamed. (`S` = `src/Datasec.Suite.Adapters.Oxpd1.Agents`, `T` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests`.) At least these, and only these 10 (4 added, 6 modified; recounted by program):

| Path | A/M | What |
|---|---|---|
| `S/Accessories/Oxpd1CardDecoder.cs` | A | D-C1 to D-C5 |
| `S/Accessories/Oxpd1CardReportHandler.cs` | A | D-C6 |
| `S/Accessories/README.md` | M | D-C8 |
| `S/Datasec.Suite.Adapters.Oxpd1.Agents.csproj` | M | D-C7, 3 added lines |
| `S/packages.lock.json`, `T/packages.lock.json` | M | D-C7, lock entries only |
| `src/Datasec.Suite.Server/packages.lock.json`, `tests/Datasec.Suite.Server.Tests/packages.lock.json` | M | D-C7, lock entries only (WHEN THIS LANE MAY START) |
| `T/Accessories/CardFakes.cs` | A | `CardTime`, `CardSink` |
| `T/Accessories/CardDecodeTests.cs` | A | CD01 to CD12 |

Any other shape: prove it meets the property or STOP. **NOT yours:** every other path, including `S/Accessories/Oxpd1AccessoriesEvents.cs`, `S/Accessories/Oxpd1CheckedAccessoriesEndpoint.cs`, `S/Callbacks/**`, `T/Accessories/AccessoriesCallbackTests.cs`, `T/Accessories/FakeCardReader.cs`, `T/Callbacks/**`, `T/Datasec.Suite.Adapters.Oxpd1.Agents.Tests.csproj` and everything under `src/Datasec.Suite.Cards/`. A need to change one is a STOP. **Proven at Step 6 by `git diff --cached --name-status <BASE>`.**

**The partition (FOR TUESDAY; `<d>/closure_out.txt`):** plan row 3's paths are disjoint from X162, X163, X164, X165 and R370 (`[plan row 3 paths] lanes 6; pairs 15; overlaps total: 0`); this lane's true paths overlap X162 on exactly the two Server lock files (`overlaps total: 2`), hence WHEN THIS LANE MAY START. Controls: `control planted Server file vs A_X162: 1`, `control Callbacks/ folder vs B_X163: 2`, `control whole Agents project vs X166: 3`, each required above 0.

## FACTS (MEASURED by the drafter unless marked; re-print each at Step 2)
1. **The drafter's tree.** `21764321...`, 948 tracked files; 0 open pull requests at 18:36; `matching-refs/heads/b2390` 0 rows. Plan row 3's paths hold 9 blobs (`<d>/owned_blobs_X166_plan_21764321.txt`, `git ls-tree -r` form); with the two Server locks, 11 blobs (`<d>/closure_out.txt`: `owned blobs at tree X166 (X166 true paths): 11`).
2. **The closure** (`<d>/closure_out.txt`, run 18:42:25): `locks checked 56; closure equals the lock's project entries in 56; mismatches 0`; `locks changed by a ProjectReference added to the Agents project: 4`; `of them already listing datasec.suite.cards: 0`; its control (the same function over the cards project names every lock that lists it today) printed `equal: True`.
3. **Pointers at `21764321`** (`<d>/facts.out`): Accessories README `:8`, `:42`, `:47`, `:51`, `:55`; `Oxpd1AccessoriesEvents.cs` `Oxpd1HidReport` constructor `:50`, `Oxpd1HidReportEvent` constructor `:75`, `ServerContextId` `:101` and `:153`, `Ordinal` `:106`, `Oxpd1OwnedAccessoryEvent` constructor `:124`, `IOxpd1AccessoriesCallbackHandler` `:168`; `Oxpd1CheckedAccessoriesEndpoint.cs` constructor `:102`, `AnswerAsync` `:118`, the handler catch `:220`; the Agents csproj `:3`; `CardReadAssembler.cs` `:5`, `:62`, `:108`, `:173`, `:247`, `:267`; `ReaderCatalogue.cs` `:12` (3111:15354, `LegacyRfideas`) and `:16` (1899:21544, conditional); `LegacyRfideasRoutine.cs:36`; `CardRead.cs:28` and `:35`; `NoLoggingReferenceTests.cs:33`; `FakeCardReader.cs` `:21`, `:41`, `:61`, `:107`; `AccessoriesCallbackTests.cs:449` (`Rig` is private: CD11 builds its own); `CallbackFakes.cs` `:10`, `:151`; the test csproj `:7`; the Server csproj `:10`; `ci.yml` `:41`, `:79`, `:102`. Re-print by `grep -n -F` at Step 2; a moved line is followed and named.
4. **The cell census at `21764321`** (indented pattern; column-1 count 0 for each): Agents.Tests holds 6 `.cs` files, `[Fact` 18, `[Theory` 19, `[InlineData` 140 (its `Accessories/` folder: 6, 6, 44).
5. **New tokens at `21764321`** (`grep -r -o -i -F` over `src`, `tests`, `build`, `.github`): `Oxpd1CardDecoder`, `Oxpd1CardRead`, `IOxpd1CardSink`, `Oxpd1CardReportHandler`, `CardDecodeTests`, `CardFakes`, `CardSink`, `CardTime`, `MaxReaders`, `CD01`, `CD1`, `k7q9w2`, `p3m8`, `SYNTHETIC-READER-0002`, `SYNTHETIC-READER-0065`, `synthetic-reader-context-0002`, `x166`, `b2390` each 0. Controls: `CardReadAssembler` 89, `Oxpd1HidReportEvent` 14, `SYNTHETIC-READER-0001` 1.
6. **Landed cells that pin what this lane changes** (DERIVED; census over ALL of `tests/`): `Cards.Tests/NoLoggingReferenceTests.cs:33` asserts the cards library references the base class library only: unchanged (the reference runs from Agents to Cards, never back). `Identity.Tests/LimitTests.cs:50` and `SignIn.Tests/LimitTests.cs:50` ban `Datasec.Suite.Cards` among THEIR assemblies' direct references: neither references the Agents project (only the Server and Agents.Tests do, MEASURED by `grep -rl` over every csproj). `Server.Tests/HostCellTests.cs:258` lists the Server's DIRECT references: unchanged. No landed cell reads a lock file (`packages.lock` in `tests/` 0 files; `build/tests/test_repo_rules.py:156` plants its own). **No landed cell changes.**
7. **The tools:** `heavy-slots` reads `2` and a line feed (`od -c`, 18:42); dotnet `<project>/.tools/dotnet/dotnet` `--version` 10.0.404; gitleaks `/opt/homebrew/bin/gitleaks` 8.30.1. **Local CodeQL: NOT runnable.**

## THE NEW CELLS (in `T/Accessories/CardDecodeTests.cs`, `public class CardDecodeTests`, landed style of `AccessoriesCallbackTests` (no xunit `Timeout`; no connection); every summary names each report as the ASSUMPTION of the test, never a reader's)
**Test-side fakes (FROZEN names), `T/Accessories/CardFakes.cs`:** `internal sealed class CardTime : TimeProvider` (the form of `SignIn.Tests/TestClock.cs`: `GetTimestamp` and `TimestampFrequency` only, moved by `Advance(TimeSpan)`); `internal sealed class CardSink : IOxpd1CardSink` (records each read). Events are built with the landed `internal` constructors (FACTS 3). **The two synthetic taps (the reader 3111:15354, routine `LegacyRfideas`, byte index 2, `LegacyRfideasRoutine.cs:36`; each key a `FakeCardReader.Key(usage)`):** TAP-A = usages `0x0E,0,0x24,0,0x14,0,0x26,0,0x1A,0,0x1F,0,0x28,0` (14 reports) gives the card `k7q9w2`; TAP-B = `0x13,0,0x20,0,0x10,0,0x25,0,0x28,0` (10 reports) gives `p3m8` (DERIVED by a program of the routine's table; the cards library lower-cases). A HALF of TAP-A is its first 7 reports; the REST its last 7. Server context ids `synthetic-reader-context-0001` (S1) and `-0002` (S2); serials `SYNTHETIC-READER-0001`, `-0002`, ... ; devices `CallbackSynthetic.DeviceKey` and `OtherKey`.

| Cell | Arrangement | Must assert |
|---|---|---|
| CD01 `[Fact]` | TAP-A in one event, ordinal 1, S1 | ONE read: `Outcome` `Card`, `CardString` `k7q9w2`; its key fields equal the event's |
| CD02 `[Theory]` rows `split`, `reversed` | `split`: HALF ord 1, REST ord 2. `reversed`: TAP-A's reports 1-5 ord 1, 11-14 ord 3, 6-10 ord 2 | the earlier calls give nothing; the last ONE card `k7q9w2` |
| CD03 `[Fact]` | HALF ord 1, REST ord 3; `CardTime.Advance(1000 ms)`; `Tick()` | `Tick` gives ONE read, `Refused`, `MissingSequence`, of the reader's key; no call gave a `Card` |
| CD04 `[Theory]` rows `Output`, `Feature` | TAP-A as that type, ord 1; then TAP-A as `Input`, ord 2 | the first gives nothing; the second ONE card `k7q9w2` (the control in the cell) |
| CD05 `[Theory]` rows `serial`, `device` | readers A and B, same S1; `serial`: one device, serials `-0001`/`-0002`; `device`: one serial, `DeviceKey`/`OtherKey`. A HALF ord 1, B TAP-B's first 5 ord 1, A REST ord 2, B TAP-B's last 5 ord 2 | two cards: A's `k7q9w2` with A's key, B's `p3m8` with B's key |
| CD06 `[Theory]` rows `unknown` (2049:4660), `conditional` (1899:21544, default switch off) | TAP-A, ord 1 | ONE read, `Refused`, `ReaderNotEnabled` |
| CD07 `[Theory]` rows `nocontext`, `notfirst` | `nocontext`: TAP-A ord 1 with NO server context id, then TAP-A ord 1 with S1. `notfirst`: TAP-A ord 2 with S1 on a fresh reader, then TAP-A ord 1 with S1 | the first event gives nothing and `Readers` is 0 after it; the second ONE card |
| CD08 `[Fact]` | HALF ord 1 S1; TAP-A ord 1 S2; REST ord 2 S1 | over all three calls exactly ONE read: a card `k7q9w2`, from the S2 event |
| CD09 `[Theory]` rows `ContextCreated`, `ContextRevoked`, `ContextResent` | HALF ord 1 S1; `Observe` of that code for the reader; REST ord 2 S1 | `ContextCreated`, `ContextRevoked`: no read and `Readers` 0 after `Observe`; `ContextResent`: ONE card `k7q9w2` |
| CD10 `[Fact]` | 64 readers opened (serials `-0001` to `-0064`, each an event with no report, ord 1, S1); TAP-A ord 1 from `-0065`; `ContextRevoked` of `-0001`; TAP-A ord 1 from `-0065` again | `Readers` 64 after the openings; the first `-0065` call gives nothing and `Readers` stays 64; after the revoke the second gives ONE card |
| CD11 `[Fact]` | `new Oxpd1CheckedAccessoriesEndpoint(credentials, _ => new Oxpd1CardReportHandler(decoder, sink))` over `new Oxpd1CallbackCredentials(new MemoryHashStore())` and `Issue(CallbackSynthetic.DeviceKey)`; `AnswerAsync` of `FakeCardReader.Envelope(FakeCardReader.HidEvent(FakeCardReader.Reports(TAP-A), vendor: "3111", product: "15354"), FakeCardReader.PortHid)` with the issued Basic value; then the same body with a Basic value of a wrong password | the first: `Status` 202, the sink holds ONE card `k7q9w2` whose `DeviceKey` is `CallbackSynthetic.DeviceKey`; the second: `Status` 401 and the sink still holds ONE |
| CD12 `[Fact]` | CD01's card, CD06's refusal, CD11's two replies | no `ToString()` of the decoder, the handler, either `Oxpd1CardRead`, and no reply body (UTF-8) holds `k7q9w2` or `SYNTHETIC-READER-0001` (ordinal, ignore case); control: the card's `Read.CardString` is `k7q9w2` and its `SerialNumber` is `SYNTHETIC-READER-0001` |

**Counts (PREDICTED, DERIVED; the cell table is recounted by program in the report):** 13 `[InlineData]` rows + 6 `[Fact]` = **19 new cases**. Agents.Tests: files 6 → 8; `[Fact` 18 → 24; `[Theory` 19 → 25; `[InlineData` 140 → 153.

## THE MUTANTS (FROZEN by name, behaviour and expected reds; ONE edit each over your green code, in `<lane>/gate/mutants_x166.json` in `mutants_c3.py`'s form, written BEFORE the green run of Step 4)
The rows file's form is kit X161's `<project>/.tools/b2383-x161/gate/mutants_x161.json` (MEASURED: keys `suites` and `rows`; a suite has `project`, `exe`, `prefix`, `cells`). Here ONE suite `Datasec.Suite.Adapters.Oxpd1.Agents.Tests`, `project` `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests.csproj`, `exe` `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/bin/Release/net10.0/Datasec.Suite.Adapters.Oxpd1.Agents.Tests`, `prefix` `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/`, `cells` the 12 labels `CardDecodeTests.CD01` to `CardDecodeTests.CD12` (a landed label a row may redden is added with its reason in `<lane>/scratch/reading.md` BEFORE the run; never after).

| Name | Behaviour broken | Expected red (at least) |
|---|---|---|
| `mAnyReportType` | `Output` and `Feature` reports are fed too | `CardDecodeTests.CD04` |
| `mNoContextDecoded` | an event with no server context id is decoded | `CardDecodeTests.CD07` |
| `mAnyFirstOrdinal` | a fresh reader opens on any ordinal | `CardDecodeTests.CD07` |
| `mContextKept` | a new server context id does not replace the state | `CardDecodeTests.CD08` |
| `mKeyNoSerial` | the key leaves out the serial number | `CardDecodeTests.CD05` |
| `mKeyNoDevice` | the key leaves out the device key | `CardDecodeTests.CD05` |
| `mNoBound` | `MaxReaders` is not applied | `CardDecodeTests.CD10` |
| `mRevokeKeeps` | `ContextRevoked` keeps the state | `CardDecodeTests.CD09` |
| `mResentForgets` | `ContextResent` removes the state | `CardDecodeTests.CD09` |
| `mTickSilent` | `Tick` returns an empty list | `CardDecodeTests.CD03` |
| `mSinkSkipped` | the handler does not hand reads to the sink | `CardDecodeTests.CD11` |

`--list` must print `LIST: 11 mutants, 1 suites, <n> cells` (n at least 12). The run's last line must read `MUTANTS: 11 of 11 MATCH, 11 of 11 undone equal` (NEVER RUN by the drafter). A row that cannot be ONE edit is `STOPPED: NEEDS TUESDAY <name>`.

## THE REQUIRED SECTION (properties; at least these shapes)
- **P1:** only `Input` bytes of the reader's own events reach its assembler, in ordinal order (CD02, CD04, CD05).
- **P2:** no partial read is given out as a card: a hole is refused (CD03); a reader opens only on ordinal 1 of a server context (CD07); a new context starts a new read (CD08); a forgotten reader does not resume (CD09).
- **P3:** each reader of each device is its own state (CD05), and the states held are bounded (CD10).
- **P4:** no card string and no serial reaches a `ToString` or a reply body (CD12).
- **P5:** the path from the checked endpoint to the sink runs only for a caller with the device's credential (CD11).
- **P6:** no landed cell changes; the cards library is unchanged.
**OUTSIDE THE FRAME (name each in STATUS; no cell):** (i) every real reader's and device's reports (UNMEASURED until a device run with the product owner's word); (ii) the stale-read guard of the architecture's section 5.8 (its N comes from a spike); (iii) a start of reading under the same server context id (late copies; the host's start of reading gives each its own id, a later slice); (iv) a lost ordinal 1 (the reader stays silent until the next start of reading); (v) who calls `Tick` on a timer, the user lookup, the reserve and the pre-prompt answer, and the host's route for the endpoint (later slices); (vi) the card string as a .NET `string` in memory (the cards library's API).

## THE CONTROLS
- **Red first:** none possible (no BASE code): the mutants are the control.
- **Green (PREDICTED):** the Agents.Tests executable `Failed: 0`, its `Total:` = BASE's + 19; the whole solution `failed: 0`.
- **A red landed cell is a STOP. Selectors: NONE** for the green proof and the mutants. Print every run's `Total:` line; a total of 0 is a STOP.

## THE TOOLS
`<src>` holds the six files at the sha256 values MEASURED by the drafter at 18:42:58 (printed by `date` in the same call):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28  heavy.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
```
and `<d>/tools/closure.py` `658461fac37aa7305343fbb447e299a22705a76cd475823907f4fc9b8f67ef6d`. A difference is a STOP. **NEVER RUN by this drafter:** `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py`, `run_step.py`, and the Step-6 checks script you write. `closure.py` and a `words.py` copy were run by the drafter (FACTS 2; THE WORDS line above), never over a real output of this lane. Every command below is written in the form its tool's header names.

## THE WORK
0. **Step 0:** STATUS at `<project>/1_Project_Definition/Briefs/2026-12-01_B2390A_X166_STATUS.md`. FIRST line `PROGRESS B2390-X166: PENDING`, within 5 minutes. The REFUSE checks come first. Copy the kit into `Briefs/` (`cp -n`, `cmp`, sha256, 0 unfilled slots). Print `date`, `LC_ALL=C uptime`, `df -g`. Target READY = Step 0 + 300 minutes; push by + 270; HARD STOP = S7. The LAST line is a `WORKING:` line, updated after each step.
1. **Setup:** kit X152 r1's Step 1, token for token, with these names, except:
   - after `clone.py`, `git -C '<clone>' switch -c b2390/x166-card-decode <BASE>`; `rev-parse HEAD` must print BASE (S2); `merge-base --is-ancestor <X162 landing> HEAD` rc 0 when S2 names that landing;
   - the working-directory proof (THE WORKING DIRECTORY);
   - copy `<d>/tools/closure.py` to `<lane>/gate/closure.py` (sha256 as THE TOOLS); write `<lane>/scratch/tree.txt` by `git -C '<clone>' ls-tree -r HEAD | awk '{print $2" "$4}'`; run `python3 -I '<lane>/gate/closure.py' '<lane>/scratch/tree.txt' '<clone>'`: it must print `mismatches 0` and `locks changed by a ProjectReference added to the Agents project: 4` naming the same four files as THE OWNED PATHS (another set: `STOPPED: NEEDS TUESDAY lock closure <set>`); its `[... true paths]` overlap line may differ at BASE (X162's paths are then landed, not live): print it, no STOP;
   - the plan-row owned blobs: print them and name every difference from `<d>/owned_blobs_X166_plan_21764321.txt` (any is a REFUSE item above unless it is outside the STOP list of BASE);
   - BASE's hosted run: `python3 -I '<lane>/gate/hosted3.py' <BASE sha40> '<lane>/logs/hosted-base' --total <T> --rules <R> --skipped-linux <SL> --skipped-windows <SW> --unit <U> --floor <U> --hardened-scan --guard-linux <GL> --guard-windows <GW>` with BASE's numbers as Stamp S2 quotes them; it must end `HOSTED <BASE sha40>: PASS`;
   - then BASE's restore (the `K=V` word `CI=true`), the build and the Agents.Tests executable `Total:`; then `predictions.txt` (PREDICTIONS).
2. **READ WHAT YOU BUILD ON** (READ WHOLE item 4). Re-print FACTS 3 to 6. Write `<lane>/scratch/reading.md`: the assembler's time rule and `Reset`'s warning; the events' `internal` constructors; what `LegacyRfideasRoutine` makes of TAP-A and TAP-B; `CallbackSynthetic`'s members; the mutants' `cells` list. Where source differs from this kit, follow the source and say so under DEVIATIONS (a FROZEN name, an assertion or a mutant's expected red never moves).
3. **THE CODE and the cells:** the csproj's ItemGroup, then ONE unlocked restore of the solution (no `CI` word) through the runner; `git -C '<clone>' diff --stat -- '*.json'` must list exactly the 4 lock files, and a `python3 -I` script of yours must print, per file, the JSON difference from BASE as D-C7's entries and nothing else; every later restore carries `CI=true`. Then D-C1 to D-C8, the fakes and CD01 to CD12. Write `cells.txt`.
4. **GREEN, then the mutants:** the Agents.Tests executable `Failed: 0` (`Total:` BASE's + 19); the whole solution `failed: 0` (`TIMEOUT=1800`); the rows file and its sha256; `--list`; the run; then the build and the executable again.
5. **THE CHAIN** (kit X152 r1 Step 5): the locked `--force` restore, the build, the tests, both publishes, both `GUARD:` lines, `unittest` (BASE's `Ran`), `repo_rules.py`. PREDICTED: `RULES: clean (<BASE's + 4> files)`; guards BASE's + 2 on each leg. Print the publish file lists' difference against BASE's by name. **A difference of exactly `Datasec.Suite.Cards.dll` and `Datasec.Suite.Cards.pdb` on a leg is not a STOP; record it under FOR TUESDAY. Any other difference is a STOP.**
6. **CHECKS** (your `python3 -I` script, each with a planted control that must FIRE):
   - (1) the property; (2) no file outside the owned list; (3) the csproj diff is exactly D-C7's 3 lines; (4) each of the 4 lock diffs is D-C7's entries only (Step 3's script);
   - (5) the landed test files and `Oxpd1AccessoriesEvents.cs`, `Oxpd1CheckedAccessoriesEndpoint.cs` unchanged (`git diff --name-only` lists none of them);
   - (6) every FROZEN name by `grep -n -F`; (7) no `ILogger`, `Log` call or `Console.Write` in added `S/` lines;
   - (8) `B2[0-9]{3}` and `X1[0-9]{2}` 0 over added lines and the message (controls `_B2390_` and `_X166_`);
   - (9) no added `S/` line holds `CardString` or a `catch`; (10) no added `S/` line opens a connection or names a host;
   - (11) in `Oxpd1CardDecoder.cs` every public member's body takes the lock `sync` (control: a planted copy with one member outside it must fire).
   Then gitleaks and `words.py` over the added lines and the commit message (`WORDS: clean (2 files)`; a seat-id hit is a STOP unless it is `x64` in a lock file line this lane re-wrote, the known false shape), and `CodeQL local: NOT RUN (not runnable here; the proof is the pull request's hosted check)`.
7. **Commit, push, hosted** (kit X152 r1 Step 7, with its names): ONE commit; subject at most 300 characters starting `OXPd card path:`; body the one line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`; the repo's configured identity only (no `-c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`), and print `git log --format='%h %ae | %ce' -1`; `merge-base --is-ancestor <BASE> HEAD` rc 0; push by sha to `refs/heads/b2390/x166-card-decode` (no force); read back `compare/<BASE>...<head>` ahead 1, behind 0; `hosted3.py <sha40> '<lane>/logs/hosted' --wait` with PREDICTIONS' numbers, last line `HOSTED <sha40>: PASS`. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.** `CodeQL: owed to the pull request (Tuesday)`.
8. **Context band and handover:** at about 70% context start no new step; at about 75% stop at a safe boundary (files whole, processes stopped by pid, no slot held) and write `<project>/1_Project_Definition/Briefs/2026-12-01_B2390A_X166_HANDOVER.md` with last line `HANDOVER B2390-X166: next <step> | done <steps>`.
9. **STATUS sections:** Step 0 | Q AS STAMPED | Toolchain | PRIOR WORK | THE TOOLS | BASE | THE CLOSURE | BASE'S RUNS | PREDICTIONS | THE READING | THE CODE | GREEN | THE MUTANTS | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish:** `READY B2390-X166: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2390-X166: next <step> | done <steps>`.

**PRIOR-WORK CHECK (Step 1):** `matching-refs/heads/b2390` 0 rows; `git grep -c -F 'Oxpd1CardDecoder' HEAD -- src tests` finds nothing, rc 1 (control: `Oxpd1CheckedAccessoriesEndpoint` found); `git grep -c -F 'datasec.suite.cards' HEAD -- src/Datasec.Suite.Server/packages.lock.json` finds nothing, rc 1 (control: `datasec.suite.adapters.oxpd1.agents` found); no open pull request from a `b2390` branch.

## PREDICTIONS (write into `predictions.txt` at Step 1; all PREDICTED, DERIVED from Stamp S2's BASE numbers and THE NEW CELLS)
| Tree | total (both legs) | skipped L/W | rules | unit/floor | guards L/W | Agents.Tests executable |
|---|---|---|---|---|---|---|
| your head on BASE | BASE's + **19** | BASE's | BASE's + **4** | BASE's | BASE's + **2** each | BASE's `Total:` + 19 |

Print the arithmetic with BASE's numbers. (For Tuesday only: on a BASE that is `21764321` plus lane X162's head as its own kit predicts it (3801, 956, 38/39), the row reads 3820, 960, 40/41: PREDICTED on PREDICTED, never copied.) **The pull request's checks (Tuesday's): linux, windows, rules, secret-scan, Analyze and `CodeQL` all `success`, 0 new alerts.**

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- The OXPd 1.x card path decodes the reports of an owned reader through the cards library: one assembler per reader of each device, input reports only, in ordinal order with a monotonic time; a reader opens on ordinal 1 of a server context id; a reader re-discovered or revoked is forgotten; at most 64 readers are held; each finished read goes to a sink the host gives. Proved against synthetic reports only; no reader and no device has been used. The agents project now references the cards project, so the Server's two lock files and its publish (the cards assembly) changed with it.
- Item 206 closed by a README line naming the two looser forms. Still owed: the stale-read guard; the host's start of reading with a fresh server context id per start, the timer that calls the window, the user lookup, the reserve and the pre-prompt answer; the host route of the endpoint; the device run with a reader.

## FOR TUESDAY
- **The partition and the start condition:** WHEN THIS LANE MAY START. A Server lane launched while this one runs would share the two lock files.
- **THE G1 BRIEF:** read `<BASE>..<head>` whole. Ask: can any byte that is not the reader's `Input` data, or any event of another reader, device or server context, reach an assembler; can a partial read be given out as a card (a hole, a fresh reader on a later ordinal, a context change, a forgotten reader); is every assembler call under the one lock with the time taken inside it; is the reader map bounded; can a card string or a serial reach a text; do the 4 lock diffs hold the cards entries only. Also read the hosted run, the publish difference and the PR's CodeQL check.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is made)
- A stamp slot is unfilled (`/usr/bin/grep -c -E '_''_''_''_'` over the Step-0 copy must print 0; control: `STAMPED` at least 1 in the same file), or the last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- BASE (S2) is not `main`'s head at your Step 1; or S2 names neither lane X162's landing in BASE nor its end unlanded; or `main` holds a commit after `21764321` in the STOP list of BASE (`compare/21764321...main` files and patch).
- A branch `b2390/x166*` exists.
- **Any live pane of a lane that owns a path of THE OWNED PATHS or any path under `src/Datasec.Suite.Server/` or `tests/Datasec.Suite.Server.Tests/`; more than one `Datasec/OXPd2-X166` pane** (`tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'`, against S3).
- `.private` or `.permissions.push` is not `true`; dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` or `<d>/tools/closure.py` is missing or a sha256 differs; less than 25 GiB is free; `heavy-slots` holds anything but `2` and a line feed; `<lane>` exists and no HANDOVER file names it.

## HEAVY
Kit X152 r1's HEAVY section applies **token for token**, with `<lane>` and `'B2390 seat X166'`. One heavy job at a time through `<lane>/gate/heavy.py`, its 4th argument always `'<clone>'`; exactly ONE unlocked restore (Step 3), every other restore with the `K=V` word `CI=true` before `--` (the runner removes `CI` from the job's environment and applies your `K=V` words, `heavy.py:398` to `:406`, read at source; it also points every proxy at `127.0.0.1:9` and `NUGET_PACKAGES` at `<project>/.tools/nuget-packages`, so the restore is offline and adds no package). The runner's refusals are STOPs, never retried by a loop of yours. A long run (the whole solution, the mutants, `hosted3.py --wait`) is ONE background call; wait for its end. Allow about 110 minutes of heavy work in all: Steps 1 (5 jobs), 3 (about 5), 4 (4 + 22 + 2) and 5 (5).

## STANDING LINES
Kit X152 r1's STANDING LINES and HOLDS apply, with one change: the project file change allowed is D-C7's 3 lines and the 4 lock files. **HOLDS (records):** your STATUS is the only records file you write; build and encode each new STATUS content whole first, write it to a temp file beside it, then `os.replace`; never open the live file for writing before the content exists; encode the ADDED bytes only and check them; `cmp` the prefix against a before-copy.

**No message to any human. No Jira. No tenant, printer, reader, device or Azure. Never skip a failure. Never delete. Not run = NOT RUN. Source beats this kit for pointers and counts; a FROZEN name, a status, a cell's assertion or a mutant's expected red is never changed by you.**

## Questions with defaults (Tuesday answers at the stamp)
- **Q-C0 (the start):** this lane waits for lane X162's landing and owns the two Server lock files (default). Alternative: re-kit it now with NO product reference to the cards library (the decoder over a port of its own; only the test project references the cards library); startable beside X162, but the product path would not decode through the cards library until a Server lane binds it.
- **Q-C1:** the decoder takes a `TimeProvider` and keeps the time monotonic itself (default). Alternative: the caller passes the time (the cards library's own form).
- **Q-C2:** a reader opens only on ordinal 1 of a server context id; an event with no server context id is not decoded (default; HP: "The first HidReportEvent sent after a HidStartReading call will have an ordinal of 1", read in `Oxpd1AccessoriesEvents.cs` at `:103` to `:104`). Cost: a lost ordinal 1 silences the reader until the next start of reading. Alternative: open on any ordinal (a fresh reader can then give out the rest of a read as a card).
- **Q-C6:** a sink interface the host implements (default). Alternative: the handler returns the reads (the landed handler interface returns `Task`).
- **Q-206:** item 206 by its README line (default). Alternative: a stricter reading of both forms (endpoint code: a wider lane).
- **Q9:** names `X166`, `b2390-x166`, branch `b2390/x166-card-decode`, pane `Datasec/OXPd2-X166`; READY at Step 0 + 300; one G1 gate; Opus.

## Stamp
The unstamped copy reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): ____
- (S2) BASE (`main`'s head and tree; lane X162's landing commit in it, or Tuesday's word that X162 ended unlanded; BASE's hosted3 numbers: total, skipped L/W, rules, unit/floor, guards L/W and its PASS line; the STOP list of BASE checked since `21764321`; `matching-refs/heads/b2390`): ____
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes allowed beside this one; no live lane owning a Server path; `<lane>` absent; `heavy-slots`): ____
- (S4) Q-ANSWERS (Q-C0, Q-C1, Q-C2, Q-C6, Q-206, Q9): ____
- (S5) LAUNCH WINDOW: ____
- (S6) PORT BLOCK AND MODEL RECEIPT (none of its own; level opus; both variables inside the quotes): ____
- (S7) HARD STOP: ____
- (S8) HEAVY-SHA (`<src>/heavy.py`; `df9add82...` MEASURED by the drafter): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X166 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2390A_SEAT-X166_oxpd2-card-path-slice-2.md'"`.

READ-WHOLE-BY-TUESDAY: ____
