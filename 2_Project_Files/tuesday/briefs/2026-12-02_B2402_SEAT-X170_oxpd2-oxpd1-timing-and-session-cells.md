From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is commission B2402: the OXPd 1.x client lane: owed item 204 (the client's timing cells) and the review of pull request 109's F1 to F3 (the session caller's cells).** Every file, folder and branch of yours carries `X170`, `x170` or `b2402-x170`; any `.tools/b*` folder, branch, STATUS or `owner.txt` without it is NOT yours: read it as a claim only, never write it, never break its lock. Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit); **DERIVED** = source reading or arithmetic, not run; **RELAYED** = read in another record; **UNMEASURED** = nobody has; **PREDICTED** = a number this kit expects your run to print, never run by anyone in your setting. Drafted 2026-12-02 by a read-only drafter (Opus) for Tuesday s356 (commission B2402); the drafter's last `date` before writing printed `Wed  2 Dec 2026 00:14:46 AEDT`. **ONE commit on a NEW branch `b2402/x170-oxpd1-timing-and-session-cells` cut from `main` (BASE, Stamp S2): 9 files (8 replaced whole, 1 added), applied ONLY by `t204_lane.py`. Two of the 9 are product files (`src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Client.cs`, `Oxpd1ClientOptions.cs`: the smallest clock seam, 7 added and 2 removed lines); the rest are test files. No csproj, no lock file.** **BASE is PREDICTED:** `main` `e83e3bdd4432a111e75896474a7f0b6122b4bf05` (pull request 112 landed), read by `gh api -X GET commits/main` at drafting (MEASURED; open pull requests 0); Stamp S2 re-prints it.

**No history.md entry, even at wrap: STATUS only.** Every WORKING clock the seat writes comes from `date` in the same command.

## BLUF
1. **Why the timing cells go red (DERIVED from the source at BASE, matching every relayed symptom):** five cells of the client's tests bound a call by WALL time and then count what the stub saw. N08 and S08 (`ContextTests.cs:335`, `ScanTests.cs:437`) and W05 (`WriteTests.cs:158`) give the client a 1 s time-out against a stub that answers after 3 s; N14 and S11 (`ContextTests.cs:560`, `ScanTests.cs:584`) cancel the caller's token 1 s after the call starts against a 4 s stub. The stub records a request only AFTER it has read the whole body (`StubDevice.cs:282` then `:313`), and W05's stub applies the write after that. On a loaded machine the 1 s can pass before the stub's thread has read the request; then the client times out (or the caller cancels) first, and `Assert.Single(stub.Seen)` (or W05's agent list) finds nothing: `Assert.Single() Failure: The collection was empty`, exactly the relayed reds of 2026-11-29 and 2026-12-01 (owed item 204's evidence lines). W05's second red (`TimedOut` where `Answered` was expected) is its undo meeting the same 1 s bound. The Lab cell V04 (`tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1WriteTests.cs:146`) passes `--timeout-seconds 1` to every row, so its rows 401 and 500 meet the same race (owed item 250, point 4).
2. **The fix (FROZEN):**
   - **The client takes no clock**, so the time-out cannot be ordered after the stub's read in a test. **The smallest seam:** `Oxpd1ClientOptions.Clock` (`internal TimeProvider`, default `TimeProvider.System`) and ONE changed statement in `Oxpd1Client.SendAsync`: the deadline is `new CancellationTokenSource(_options.Timeout, _options.Clock)`, linked with the caller's token (BASE: `CreateLinkedTokenSource(cancellationToken)` then `CancelAfter(_options.Timeout)`). With the system's clock the behaviour is BASE's (DERIVED). Internal: only the assembly and its test project (`InternalsVisibleTo`, `src/Datasec.Suite.Adapters.Oxpd1/Datasec.Suite.Adapters.Oxpd1.csproj:6`) can set it. No public member changes.
   - **N08, S08, W05:** the client runs on a `ManualClock` (a new test file, the shape of the Jobs tests' `ManualClock`); the cell waits (a 20 ms poll, bounded at 20 s, failing with the condition's name) until the stub HOLDS the request (or, for W05, has applied the write), checks the call has not ended (a control), moves the clock past the time-out, and waits (bounded) for the call to end. Its assertions are BASE's, unchanged.
   - **N14, S11:** the caller cancels only after the stub holds the request (the same bounded wait), never after a span of time.
   - **The stub:** its two waits (`Delay`, `ApplyThenDelay`) also end when the client gives up (`c.RequestAborted`); the timed cells' stub holds for 60 s (`Waits.Held`), longer than every bound of the cell.
   - **V04 (ONE Lab file, added to the owned list by name):** every row uses the file's own 10 s bound (the `--timeout-seconds 1` override is removed); the time-out row's stub holds the read for 25 s (its wait already ends on abort, `Oxpd1Stub.cs:276`). **V04 stays wall-clock bound**: the Lab command builds its own client from `--timeout-seconds` (`src/Datasec.Suite.Lab`, outside this lane), so a clock cannot reach it from the one owned file. Its bound is SIZED (10 s, the value every other cell of the file uses, `Oxpd1WriteTests.cs:25`), not measured; Step 4 forces its old form red and the new form green under the same planted delay, and STRESS gives 5 consecutive green runs.
   - **No retry of an assertion, no longer sleep alone, no skip.**
3. **Review of pull request 109 (`B2393_verify/VERDICT.md`):** **F1:** ZS05 gains 7 rows (`attribute`, `text`, `cdata`, `wrongname`, `wrongns`, `twoelements`, `notenvelope`: every refusal of `Oxpd1SessionCaller.Read`, `Oxpd1Session.cs:184-210`, that no row answered), each red-proved by its own mutant (7 rows). **F2:** ZS06 judges what reached the stub BEFORE the exception's type (`Record.ExceptionAsync`, then the three send counts, then `Assert.IsType`); mutant `mSessCancelSends` (no pre-check AND the send ignores the token) is matched by the send (`Assert.Empty() Failure`), and the landed mutant's form (`mSessCancelTypeOnly`, the pre-check only) is kept and matched by the type, as the review read it. **F3:** a new cell ZS09 (null client, null call, each by its parameter name, nothing sent), red-proved by two mutants. **F4 and F5: left as documented** (the review asks for no cell or comment: F4 "The summary states it", F5 "No practical effect for this writer").
4. **The proof (FROZEN, `t204_proof.py`, 16 rows; the drafter ran the tool on a rig with a STUB runner, not dotnet):** `tOldStubLate` (BASE's four test files and a planted 3 s delay at the top of the stub's handler: the 10 timed cases FAIL), `tNewStubLate` (the frozen files, the same plant: 12 of 12 PASS), `mClockIgnored` (the seam's own mutant: the 5 clock-driven cases FAIL naming their condition), `lOldStubLate` / `lNewStubLate` (V04: 4 FAIL / 4 PASS under a 3 s plant in the Lab stub), and the 11 session mutants. Last line PREDICTED `PROOF: 16 of 16 MATCH, 16 of 16 undone equal`.
5. **Predicted hosted head:** `total: 3918` both legs (BASE 3910 plus 8 new cases: ZS05 7 rows, ZS09), `succeeded: 3914` linux and `3897` windows, `RULES: clean (970 files)` (969 plus `ManualClock.cs`), guards 40 and 41, unit 121, floor 121 (BASE RELAYED from Tuesday's `hosted3.py` of `e83e3bdd`; head DERIVED).

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY** (stale; read the origin). **Your clone: `<project>/.tools/b2402-x170/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`, branch `b2402/x170-oxpd1-timing-and-session-cells` cut at Step 1. Lane folder `<project>/.tools/b2402-x170` (`<lane>`; absent at drafting: a listing of `<project>/.tools/` held 0 names with `x170`, MEASURED). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2402/seat-tools/` (READ and COPY only). **Port block: none of its own** (both stubs bind `IPAddress.Loopback, 0`: `StubDevice.cs:265`, `Oxpd1Stub.cs:221`, MEASURED `grep -n`).

**You do NOT** open, comment on or merge a pull request; push any ref but `b2402/x170-oxpd1-timing-and-session-cells`; push to `main`; force-push (no `--force`, no +, no `--force-with-lease`); amend, reset or rebase a PUSHED commit; change a repository or organisation setting; call Jira; write any file of `<repo>` or of any `<project>/.tools/b*/**` but `<lane>`; write `heavy-slots` or a lock folder but through the runner; change ANY path outside THE OWNED PATHS; write any byte of a frozen file by hand (only `t204_lane.py` writes them; only `t204_proof.py` edits a file for a proof row and undoes it); change a csproj, a `packages.lock.json`, the slnx, the props; add a package, a `ProjectReference`, an `InternalsVisibleTo` or a project; touch `src/Datasec.Suite.Server/**` or `tests/Datasec.Suite.Server.Tests/**` (seat X171), `src/Datasec.Suite.Onboarding/**` or `tests/Datasec.Suite.Onboarding.Tests/**` (seat X172), `src/Datasec.Suite.Lab/**`, any other Lab test file, `contracts/**`, `.github/**`, `build/**`, `packaging/**`, `deploy/**`; connect to any printer, device, tenant or host; read anything under `Source_Documents/`, any key folder, the NAS library, `<project>/4_Credentials/.env` or a sibling project; write the project's records; message a human. **No az, no docker, no ssh** beyond what `git` runs for the origin. **No HTTP to any host**, but `gh api -X GET` under the project `GH_CONFIG_DIR` and `git` clone, fetch and push to the origin. Never delete (quarantine to `<lane>/_quarantine/`). Never type cd. **Every name and value in a cell is SYNTHETIC.**

model: **claude-opus-5-5** (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json` line 17, MEASURED `grep -n`). Why Opus: `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (MEASURED `sed -n 7p`) and the commission's "Seat runs on Opus". **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE gate, G2** (`fleet/specs/model-routing.md:109`, row G2 "tests-only, ... and follow-ups whose mechanism a prior gate already measured", MEASURED `grep -n -i`; the commission names G2; the seam is product code: Q6). **Round count: this lane is new (PRIOR WORK); this is round 1 of 2.**

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy). 2. `<project>/CLAUDE.md`. 3. `<project>/1_Project_Definition/CLARIFICATIONS.md`, at least its last six entries whole. 4. `<project>/BACKLOG.md` items 204 and 250 whole (the lines beginning `204. - [ ]` and `250. - [ ]` and every indented line under each). 5. The headers of THE TOOLS (`sed -n 1,40p`), and `t204_lane.py` and `t204_proof.py` WHOLE. 6. In `<clone>` at BASE: `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Client.cs` lines 40 to 70 and 176 to 230; `Oxpd1ClientOptions.cs` WHOLE; `Oxpd1Session.cs` lines 120 to 215; `tests/Datasec.Suite.Adapters.Oxpd1.Tests/StubDevice.cs` lines 84 to 130, 256 to 350 and 470 to 495; the five cells (N08, N14 in `ContextTests.cs`; S08, S11 in `ScanTests.cs`; W05 in `WriteTests.cs`) and each file's `Client` helper; `EndUserSessionTests.cs` WHOLE; `tests/Datasec.Suite.Jobs.Tests/ManualClock.cs` WHOLE (the shape copied); `tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1WriteTests.cs` lines 1 to 45 and 130 to 160; `tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1Stub.cs` lines 18 to 40 and 244 to 282. 7. Each frozen file's diff against BASE (`diff -u`), BEFORE Step 3. 8. The review (READ ONLY): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2393_verify/VERDICT.md`, its F1 to F5 and FOR RECORDS. 9. Kit X169's ANSWER-1 (READ ONLY): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2398_ANSWER-1_x169-s11-timing.md` (the timing class as Tuesday ruled it on 2026-12-01).
**NOT on your list:** any other kit; any other seat's STATUS; any other lane's branch or clone; the NAS library.

## THE AUTHORITY (quoted, never paraphrased)
- **The lane** is the coordinator's: commission B2402 (RELAYED): "The fix is to make each cell's timing form deterministic (a wait on an observable condition with a bound, or a fake clock the client already takes, or a bound sized from a measured figure), never a retry of the assertion, never a longer sleep alone, never a skip." and "Product change only where a cell's timing cannot be fixed in the test (e.g. a client that takes no clock): then the smallest seam, named, and its own mutant."
- **The review of pull request 109** (`B2393_verify/VERDICT.md`, RELAYED): F1 "Owed: three ZS05 rows (`attribute`, `text`, `wrongname`) and a mutant for each."; F2 "`mSessionCancelSends`' MATCH is by exception TYPE, not by a send."; F3 "the null guards `Oxpd1Session.cs:142` (caller's client) and `:151` (the call) have no cell."
- **Owed item 204** (`<project>/BACKLOG.md:1534`, its "Why deferred" line; the item starts at `:1531`; MEASURED `awk NR`): "owed to the client's next lane: make the count wait on the stub's own signal, or record the form as known".
- **Landing rule** (`<project>/CLAUDE.md:82`, MEASURED `grep -n -i squash`): Tuesday lands by SQUASH, pinned to the reviewed head. Seats push a branch only.
- **No invented facts; no tool download** (`<project>/CLAUDE.md`, RELAYED). **Every choice inside this lane (D1 to D7, Q1 to Q8) is Tuesday's as coordinator, none the product owner's.**

## THE DECISIONS OF THIS COMMIT (each Tuesday's default; each a Question at the stamp)
- **D1 (Q1): the seam.** An internal `Clock` on the options (one property) and the deadline built on it (one statement). Alternative A: a `TimeProvider` parameter on the public `Oxpd1Client` constructor (the `PrintJobSender` pattern, `src/Datasec.Suite.Jobs/PrintJobSender.cs:26`): a public API change. Alternative B: no product change, wall-clock bounds sized larger (5 s): not deterministic.
- **D2 (Q2): the stub's waits end on abort.** `Task.Delay(b.Delay, c.RequestAborted)` and the same for `ApplyThenDelay`: a held answer costs nothing after the client gives up, so the timed cells can hold for 60 s (no reverse race: the answer can never arrive before the cell moves the clock). Every other cell that sets `Delay` (`ClientTests.K11`, MEASURED `grep -n`) only asserts `TimedOut`, which an earlier end of the stub's wait cannot change (DERIVED).
- **D3 (Q3): V04 sized, not clocked** (BLUF 2). Alternative: a seam in `src/Datasec.Suite.Lab` (outside this lane; a new commission).
- **D4 (Q4): F1 takes 7 rows, not the review's 3.** The review's "TESTED" lists six shapes and a non-`Envelope` root; a row per shape, each killed by its own mutant (two of the 7 mutants red two rows' worth of shapes by design: `mSessNameAny` reds `wrongname` and `wrongns`).
- **D5 (Q5): S08 is in.** Owed item 204 names "the scan cells S08 and S11"; S08 has N08's form exactly. **K11 is out** (`ClientTests.cs:214-229`: a 500 ms time-out that asserts only `TimedOut`, no count; no red on record).
- **D6: frozen whole files** (`t204_lane.py`: eight `M` rows with their BASE blob ids checked before the write, one `A` row), so no seat judgement enters a file.
- **D7: the forced reds are proof runs, never a commit** (16 frozen rows; each edit applied, built, run, undone).

## THE OWNED PATHS (closed list, by PROPERTY first; the PARTITION from both sides)
**The property.** In `<clone>`, the diff `BASE..HEAD` (`git diff --name-status --no-renames`) holds exactly the 9 rows below, each file's bytes equal to its MANIFEST sha256: **`python3 -I '<lane>/gate/t204_lane.py' t204 check '<clone>' <BASE>` prints `CHECK t204: PASS (9 files)`** (MEASURED on the drafter's rig). No file is deleted or renamed. At least these shapes break the property: any lock file, any csproj, any path under another seat's folders, any `src/**` path but the two named, a tenth file. Any other shape: prove it meets the property or STOP.
| Path | Status | Blob at BASE | sha256 of the frozen file |
|---|---|---|---|
| `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Client.cs` | M | `68ebcac6ff65a308c11303a5e76291f1b540278c` | `814d8d43e668ca8aaa75e78957e7c5c4aecc36b2043f3114ffadbb3f3ec1fd3a` |
| `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1ClientOptions.cs` | M | `c88c67b7802468f27d705d397f42a20cdacb89c8` | `3f10e5d76f444583e0ac8e7d1b8eee819017e71fdf2ab40081fac9495a79ecac` |
| `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ContextTests.cs` | M | `92b4709e1569a108a8f36925771d69a0d257b38f` | `237b0859023787caba403720c0e698ee4c4793534946c4bc55c3c3af00bcaa5b` |
| `tests/Datasec.Suite.Adapters.Oxpd1.Tests/EndUserSessionTests.cs` | M | `d381d3acfcbbd461de2135c808cc337bb764f42b` | `06079d46b8b8dfea4251faba376284945a3c5f5aaa64b0da53d2356497ec82fe` |
| `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ManualClock.cs` | A | (absent: contents API 404 at BASE) | `71188cf1afa1fa192a68aaa47573aaa9911d71b1b110d21b71911ab3f85953a0` |
| `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ScanTests.cs` | M | `8ce820ab8855211d6dbb577ee8503a0d84fba505` | `bde93c9c2884b0d4f706bb4a0a5a1d2a3aaee223794511ce419b537fcd56b571` |
| `tests/Datasec.Suite.Adapters.Oxpd1.Tests/StubDevice.cs` | M | `734f5d7285a97155b78cd8da758dcc2837597e10` | `9d9a5154664d10cb17de9fd42d1a0e6668fadba6ee6242ba01184d48b727251f` |
| `tests/Datasec.Suite.Adapters.Oxpd1.Tests/WriteTests.cs` | M | `a5a1a4a617559d716e6fda758fb673c45556b78b` | `713c692c72287efbacb5b15d76e7c038464c877fff83d4da01dee4bf13fd98f8` |
| `tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1WriteTests.cs` (**the ONE file outside the two lane folders, added by name: V04 lives here**) | M | `b17dc131a80facb117e7dcb265cd91b2e44237c0` | `377d22570829103f358c2fb1e753103c9973d0272759468483fb0aef3e287866` |

Blob ids MEASURED twice: `gh api -X GET contents/<path>?ref=e83e3bdd --jq .sha` and `git hash-object` arithmetic over the tarball's bytes (equal for all 8).
**Touched and restored, never committed** (by `t204_proof.py` only, each undone with `equal True`): `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Session.cs` (its sha256 at BASE `e4053a82db9c297a7e08ff8101939e39a33476df3aa378e1b8696c3c6f037c6e`, MEASURED; equal to the pre-mutant sha256 the review read on pull request 109's head, RELAYED), `tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1Stub.cs`, and the owned files `Oxpd1Client.cs`, `StubDevice.cs`, `ContextTests.cs`, `ScanTests.cs`, `WriteTests.cs`, `Oxpd1WriteTests.cs` (a row puts the four test files back to BASE's bytes or plants a delay; each undone).
**The partition from both sides** (MEASURED by a program over the recursive tree of `e83e3bdd`, `truncated False`, 969 blobs; `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2402/partition.py`):
- **Seat X171** owns `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/` (commission B2403, RELAYED; 47 blobs at BASE): **overlap with the owned and proof-touched paths 0**; control: a planted `tests/Datasec.Suite.Server.Tests/PanelCellTests.cs` counts 1.
- **Seat X172** owns the onboarding binding's folders: pull request 108's 9 files lie under `src/Datasec.Suite.Onboarding/` and `tests/Datasec.Suite.Onboarding.Tests/` (MEASURED `pulls/108/files`; 20 blobs at BASE): **overlap 0**; control: a planted `tests/Datasec.Suite.Onboarding.Tests/OnboardingStubDevice.cs` counts 1.
- **Lock files and csproj in this lane's set: 0**; control: a planted `tests/Datasec.Suite.Adapters.Oxpd1.Tests/packages.lock.json` counts 1.
- **Allowed beside this one (S3):** X171 and X172. Neither lane's folders hold a file this lane changes, and this lane's two product lines change no public member those lanes compile against (DERIVED: `Clock` is `internal`; the Server and Onboarding projects are not in `InternalsVisibleTo`).

## SHARED FILES AND MAIN
- **NO line in:** `Datasec.Suite.slnx`, `Directory.Packages.props`, `Directory.Build.props`, `NuGet.config`, `global.json`, `.gitignore`, any README, `.github/**`, `build/**`, `contracts/**`, `packaging/**`, `deploy/**`, any lock file, any csproj, any `src/**` file but the two owned.
- **BASE is `main` as Stamp S2 names it.** At Step 1, every `M` row's blob at BASE must equal the OWNED PATHS table's, and `ManualClock.cs` must be absent, or STOP (`STOPPED: NEEDS TUESDAY <path> moved`). `t204_lane.py apply` refuses on its own too.
- **Rebase, BEFORE your first push only, and only if `main` moved:** a change since BASE in any owned path, in `Oxpd1Session.cs` or in `tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1Stub.cs` is a STOP; X171's or X172's landing is NOT such a change: name it and go on. ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY`. After a rebase: Steps 3 to 5 again, `check` against the new BASE, `hosted3.py` on the new BASE.
- **The CI predicates that judge you** (`.github/workflows/ci.yml` at `e83e3bdd`, MEASURED `grep -n -i`; re-print at YOUR BASE): restore `dotnet restore --locked-mode` (`:41`, `:102`); build `dotnet build -c Release --no-restore` (`:43`, `:104`); the test step (`:49` linux, `dotnet test -c Release --no-build` under a `timeout` bound with diagnostics; `:107` windows); the two `dotnet publish src/Datasec.Suite.Server` lines (`:79`, `:110`); `FLOOR=121` (`:245`); `python3 -I build/repo_rules.py .` (`:252`). **The hosted numbers of `main` `e83e3bdd`** (RELAYED: Tuesday's `hosted3.py`, `fleet/state/s355/main_e83e3bdd/hosted3.out`, re-read by the drafter, last line `HOSTED e83e3bdd4432a111e75896474a7f0b6122b4bf05: PASS`): `total: 3910` on both legs, `succeeded: 3906` (linux) and `3889` (windows), `skipped: 4` and `skipped: 21`, `GUARD: clean (40 files)` and `(41 files)`, `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (969 files)`. **Your head's numbers (PREDICTED):** totals 3918, succeeded 3914 and 3897, skipped unchanged, rules 970, guards, unit and floor unchanged.

## FACTS (re-print each at YOUR BASE)
1. **The origin** (MEASURED `gh api -X GET`, 23:57 to 00:13): `commits/main` = `e83e3bdd4432a111e75896474a7f0b6122b4bf05`; open pull requests 0; the recursive tree holds 969 blobs; `matching-refs/heads/b2402` 0 rows (control `b2388` 4 rows); no `.tools/*x170*` folder (control `x169` 1); the seat id `X170` occurs in 4 of 5227 brief, kit and STATUS files of November and December: the three commissions B2402 to B2404 and kit X172 (which names this seat as a sibling); no kit claims it (underscore-aware program; control `X169` in 17).
2. **The timing pointers at BASE** (MEASURED `grep -n` over the tarball of `e83e3bdd`): `Oxpd1Client.cs:199-200` (the linked token, then `timeout.CancelAfter(_options.Timeout);` at `:200`); `Oxpd1Client.cs:64` (`ConnectTimeout = options.Timeout`, the system's clock, unchanged); `Oxpd1ClientOptions.cs:90-102` (`Timeout`), `:84` (`MaxTimeout`, five minutes); `StubDevice.cs:282` (the body read), `:313` (`_seen.Enqueue`), `:322` (`await Task.Delay(b.Delay);`), `:478` (the agent applied), `:487` (`await Task.Delay(b.ApplyThenDelay);`); `ContextTests.cs:335` (N08's 1 s), `:560` (N14's `CancelAfter`); `ScanTests.cs:437` (S08), `:584` (S11); `WriteTests.cs:158` (W05); `tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1WriteTests.cs:141` (V04's 3 s read delay) and `:146` (its `--timeout-seconds` override); `Oxpd1Stub.cs:266` (the Lab stub records before the read delay), `:276` (its delay ends on abort).
3. **The session pointers at BASE** (MEASURED `grep -n`): `Oxpd1Session.cs:142` (`ThrowIfNull(client)`), `:151` (`ThrowIfNull(call)`), `:161` (the pre-check), `:162` (the send with the caller's token), `:188` (the root test), `:195` (`inside.Count != 1`), `:207` (name and attribute test), `:208` (child, text, CDATA test). Each OLD text of the 11 session mutants occurs once in the file (MEASURED `t204_proof.py --list` on the rig).
4. **The cell census** (MEASURED, indented patterns; column-1 counts 0 in every file): `EndUserSessionTests.cs` `[Fact` 5 and `[InlineData` 12 at BASE, 6 and 19 frozen (ZS09; ZS05's 7 rows); `ContextTests.cs` 6/9/46, `ScanTests.cs` 4/9/76, `WriteTests.cs` 8/2/6 and `Oxpd1WriteTests.cs` 8/19/87 (`[Fact`/`[Theory`/`[InlineData`) equal at BASE and frozen. So the client's test executable gains 8 cases and the Lab's none (DERIVED); the session class runs 25 cases at the head (17 at BASE, DERIVED: 5 facts and 12 rows).
5. **The selectors** (for proof runs and Step 1 only): the timing set is five `-method` options with the full names in `t204_proof.py` (`TIMING`), 12 cases (N08 2 rows, N14 4, S08 2, S11 3, W05 1; DERIVED from the `[InlineData` lines); the session set is `-class Datasec.Suite.Adapters.Oxpd1.Tests.EndUserSessionTests` (25 at the head); the Lab set is ONE `-method` (V04, 4 rows). The namespace lines: `namespace Datasec.Suite.Adapters.Oxpd1.Tests;` (`ContextTests.cs:7`, `ScanTests.cs:7`, `WriteTests.cs:6`, `EndUserSessionTests.cs:7`) and `namespace Datasec.Suite.Lab.Tests.Oxpd1;` (`Oxpd1WriteTests.cs:6`); no class is `partial`. `-method` with one full name is RELAYED as proven (`Total: 1`, kit X169's STATUS line 45); `-class` RELAYED as proven (kit X160's STATUS, `Total: 200`); **five `-method` options in one run acting as an OR is UNMEASURED**: Step 1 proves it (`Total: 12`) before any proof run.
6. **Toolchain by PATH:** `<project>/.tools/dotnet/dotnet` `10.0.404` (MEASURED `--version`; `global.json` pins `10.0.404`, `rollForward` `disable`, its `test.runner` `Microsoft.Testing.Platform`, MEASURED `cat`). gitleaks `8.30.1` and local CodeQL NOT runnable: RELAYED from kit B2359 FACTS 5.
7. **The machine at drafting** (MEASURED 00:13): `LC_ALL=C uptime` load averages `3.41 2.79 2.55`; `heavy-slots` holds `2` and a line feed (`od -c`).

## PRIOR WORK (read by the drafter)
| Where | What it gives | Kept or not |
|---|---|---|
| Owed item 204 and its evidence lines; owed item 250 point (4) | the timing class and its symptoms | closed by this lane if Tuesday agrees (FOR RECORDS) |
| Kit X169's ANSWER-1 | the class's cells as Tuesday ruled them | READ; after this lane, a red of them at the head is a STOP (Q8) |
| Review of pull request 109 (`B2393_verify/VERDICT.md`) F1 to F5; the lane's `gate/mutants_x165.json` (seven rows) | the owed cells and the mutant form | F1 to F3 closed here; F4, F5 documented |
| `tests/Datasec.Suite.Jobs.Tests/ManualClock.cs` | the clock's shape | copied in shape (no guard semaphore, the 20 s waits in `Waits`) |
| Kit B2398 (seat X169) | the form, the lane tool and four tools | `p24_lane.py` reshaped as `t204_lane.py`; `p24_proof.py` reshaped as `t204_proof.py`; four tools byte for byte |

**PRIOR-WORK CHECK (Step 1):**
- `matching-refs/heads/b2402` must list no `b2402/x170` branch; no pull request from one.
- `git -C '<clone>' ls-files -- tests/Datasec.Suite.Adapters.Oxpd1.Tests/ManualClock.cs` prints nothing; `git -C '<clone>' grep -c -F 'Waits.UntilAsync' HEAD -- tests` finds nothing, rc 1 (control: `git -C '<clone>' grep -c -F 'cts.CancelAfter(TimeSpan.FromSeconds(1));' HEAD -- tests` prints 2 files with 1 each).

Print the table (`ALREADY-ON-MAIN`, `WORK`) with the line that proves each row.

## THE CODE (FROZEN; the whole diff of the two product files, 7 inserted and 2 removed lines)
```
--- a/src/Datasec.Suite.Adapters.Oxpd1/Oxpd1ClientOptions.cs
+++ b/src/Datasec.Suite.Adapters.Oxpd1/Oxpd1ClientOptions.cs
@@ -104,6 +104,11 @@
     /// <summary>The largest answer body read, in bytes; a longer answer is refused, never truncated.</summary>
     public int MaxAnswerBytes { get; init; } = 1024 * 1024;
 
+    /// <summary>The clock the <see cref="Timeout"/> of a call runs on: the system's, unless the client's own cells drive
+    /// it (internal: nothing outside this assembly and its test project can set it). The connection's bound (the
+    /// handler's ConnectTimeout, the same value) always runs on the system's clock.</summary>
+    internal TimeProvider Clock { get; init; } = TimeProvider.System;
+
--- a/src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Client.cs
+++ b/src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Client.cs
@@ -196,8 +196,8 @@
-        using CancellationTokenSource timeout = CancellationTokenSource.CreateLinkedTokenSource(cancellationToken);
-        timeout.CancelAfter(_options.Timeout);
+        using CancellationTokenSource deadline = new(_options.Timeout, _options.Clock);
+        using CancellationTokenSource timeout = CancellationTokenSource.CreateLinkedTokenSource(cancellationToken, deadline.Token);
```
In the frozen files the deadline is `Oxpd1Client.cs:199` and the property `Oxpd1ClientOptions.cs:110` (MEASURED `grep -n`). The filter `catch (OperationCanceledException) when (!cancellationToken.IsCancellationRequested)` (`Oxpd1Client.cs:210` at BASE) is unchanged: the deadline's cancellation still reads `TimedOut`, the caller's still leaves as an exception (DERIVED). That `new CancellationTokenSource(TimeSpan, TimeProvider)` exists in .NET 10 and makes its timer through the provider's `CreateTimer` is the drafter's reading of the platform, **UNMEASURED here: the build of Step 3 and row `mClockIgnored` prove it** (if the clock were not used, the clock-driven cells could not end within 20 s).

## THE CHANGED CELLS (FROZEN in `<src>/files/t204/...`; the whole diff is `diff -u` of each frozen file against BASE: 8 files changed, 117 insertions, 29 deletions by `git diff --stat` on the drafter's rig, plus the 161-line added file)
**The pattern of the three clock-driven cells** (N08 shown; S08 and W05 alike, W05 waiting on `stub.Agents.Count == 1`):
```
        await using StubDevice stub = await StubDevice.StartAsync(behaviour: new StubBehaviour { ForceBody = body, Delay = Waits.Held });
        ManualClock clock = new();
        (Oxpd1Client client, _) = Client(stub, timeout: Oxpd1ClientOptions.MaxTimeout, clock: clock);
        ...
            Task<Oxpd1ContextResult> pending = new Oxpd1ContextCaller(client).CallAsync(call with { Execute = true }, Guard);
            await Waits.UntilAsync(() => stub.Seen.Count == 1, "the stub holds the request");
            Assert.False(pending.IsCompleted, "control: the call waits for its answer until its time-out passes");
            clock.Advance(Oxpd1ClientOptions.MaxTimeout);
            await Waits.EndedAsync(pending, "the call ends when its time-out passes");
            Oxpd1ContextResult r = await pending;
            (BASE's assertions, unchanged, including Assert.Single(stub.Seen))
```
**The pattern of the two cancellation cells** (N14 shown; S11 alike): the client on a `ManualClock` that never moves (so its own time-out cannot end the call first) and `MaxTimeout`; `pending = caller.CallAsync(..., cts.Token)`; the same bounded wait; the same control; `await cts.CancelAsync();`; `await Waits.EndedAsync(pending, "the call ends when its caller cancels");` then BASE's `Assert.ThrowsAsync<...CanceledException>(() => pending)` and BASE's assertions. The `before` row of each is BASE's, unchanged.
**Pointers in the frozen files** (MEASURED `grep -n`): N08 `ContextTests.cs:333` (its wait `:345`, its advance `:347`); N14 `:542` (wait `:573`, cancel `:575`); S08 `ScanTests.cs:435` (`:447`, `:449`); S11 `:575` (`:597`, `:599`); W05 `WriteTests.cs:157` (`:168`, `:170`); the stub's two waits `StubDevice.cs:325` and `:490`; ZS05 `EndUserSessionTests.cs:204`, ZS06 `:261` (`Record.ExceptionAsync` `:270`, `IsType` `:277`), ZS09 `:310`; V04's read delay `Oxpd1WriteTests.cs:141`, its call `:149`.
**`ManualClock.cs`** (161 lines): `ManualClock : TimeProvider` (time moves only by `Advance`, timers fire in due order; `GetTimestamp`, `GetUtcNow`, `CreateTimer`), `ManualTimer : ITimer`, and `Waits` (`Bound` 20 s; `Held` 60 s; `UntilAsync` polls every 20 ms with `TestContext.Current.CancellationToken` and fails `<what>: not within 20 s`; `EndedAsync` races the task against the bound and fails the same way).
**The session cells:** ZS05 rows and bodies as BLUF 3 (e.g. `wrongns` answers `<EndUserSessionResponse xmlns="urn:synthetic:other"/>`, `notenvelope` an `s:Message` root holding an `s:Body`); each expects `MalformedAnswer`, `Unknown`, one request and no setting read (BASE's assertions of the row form). ZS06: `Record.ExceptionAsync`, then `Assert.Empty(stub.Seen)`, `Assert.Empty(stub.Bodies)`, the read count, `Assert.NotNull`, `Assert.IsType<OperationCanceledException>`. ZS09: `Assert.Throws<ArgumentNullException>(() => new Oxpd1SessionCaller(null!))` with `ParamName` `client`, then on a live stub `Assert.ThrowsAsync<ArgumentNullException>` for a null call with `ParamName` `call`, no request and no read.
**That is the drafter's reading: no build was run (NOT RUN).** The repository builds with `TreatWarningsAsErrors` (`Directory.Build.props`, MEASURED `cat`): a compiler or analyser line at Step 3 is `STOPPED: NEEDS TUESDAY <the line>` (never edit a frozen file). `words.py` over the added lines and the message printed `WORDS: clean (2 files)` (MEASURED).

## THE RED PROOF (FROZEN: the rows are inside `t204_proof.py`, whose sha256 is in THE TOOLS; never edited, never copied into `<clone>`)
Each row's edits are applied over the GREEN tree (the frozen files applied), the row's test project is built, its executable runs with the row's selectors through `heavy.py`, and every touched file is put back. A row MATCHes only when the build passes, `Total` equals the row's, and the `[FAIL]` cases are EXACTLY the row's set (each matched once, no other).
| Row | Edits | Selectors | Expected (`Total`, failing cases) | Drafter's run |
|---|---|---|---|---|
| `tOldStubLate` | the four test files back to BASE's bytes; `await Task.Delay(3000, CancellationToken.None);` before the stub's body read | timing | 12; the 10 timed cases (N08 2, N14 3 `after` rows, S08 2, S11 2 `after` rows, W05); the log holds `Assert.Single() Failure: The collection was empty` | rig only (stub runner), PREDICTED |
| `tNewStubLate` | the same plant on the frozen stub | timing | 12; none | rig only, PREDICTED |
| `mClockIgnored` | `Oxpd1Client.cs`: `new(_options.Timeout, _options.Clock);` becomes `new(_options.Timeout);` | timing | 12; N08 2, S08 2, W05 (the clock-driven); log holds `the call ends when its time-out passes: not within 20 s` and `the write ends when its time-out passes: not within 20 s` | rig only, PREDICTED |
| `lOldStubLate` | V04's file back to BASE; `await Task.Delay(3000, CancellationToken.None);` at the top of the Lab stub's planned handler | Lab | 4; all 4 rows | rig only, PREDICTED |
| `lNewStubLate` | the same Lab plant | Lab | 4; none | rig only, PREDICTED |
| `mSessAttr` | drop the attribute clause | session | 25; ZS05 `attribute` | rig only, PREDICTED |
| `mSessText` | the text clause reads `false` | session | 25; ZS05 `text` | rig only, PREDICTED |
| `mSessCdata` | drop `t is XCData || ` | session | 25; ZS05 `cdata` | rig only, PREDICTED |
| `mSessNs` | compare the local name only | session | 25; ZS05 `wrongns` | rig only, PREDICTED |
| `mSessNameAny` | drop the name test | session | 25; ZS05 `wrongname`, `wrongns` | rig only, PREDICTED |
| `mSessCount` | `inside.Count != 1` becomes `< 1` | session | 25; ZS05 `twoelements` | rig only, PREDICTED |
| `mSessRoot` | drop the root's name test | session | 25; ZS05 `notenvelope` | rig only, PREDICTED |
| `mSessNullClient` | drop `ThrowIfNull(client)` | session | 25; ZS09 | rig only, PREDICTED |
| `mSessNullCall` | drop `ThrowIfNull(call)` | session | 25; ZS09 | rig only, PREDICTED |
| `mSessCancelSends` | drop the pre-check AND send with `CancellationToken.None` | session | 25; ZS06; log holds `Assert.Empty() Failure` | rig only, PREDICTED |
| `mSessCancelTypeOnly` | drop the pre-check only (the landed mutant's edit) | session | 25; ZS06; log holds `typeof(System.Threading.Tasks.TaskCanceledException)` | rig only, PREDICTED |

**The run's last line must read `PROOF: 16 of 16 MATCH, 16 of 16 undone equal`** (PREDICTED). Why the timing rows are DERIVED: with the plant the stub reads a request 3 s after it arrives, so the old cells' 1 s bound always passes first and their counts find nothing (the relayed reds made certain), while the new cells wait for the stub's read itself (20 s bound) and then move their own clock; with the seam ignored, the real five-minute timer never fires inside the 20 s bound and the stub holds for 60 s, so the three clock-driven cells fail naming their condition, and N14 and S11 (which never move the clock) pass. **The old forms are never re-run unplanted to "find" a red.** A row that does not MATCH is `STOPPED: NEEDS TUESDAY <row> <its PROOF line>`; you change no row and no cell.

## THE REQUIRED SECTION: what is each property handed that is NOT the tested shape?
**The properties:**
- (P1) each of the five cells asserts its outcome only after the stub has the request (or applied the write), whatever the machine's speed: its time-out runs on a clock the cell moves, or its cancellation follows the stub's read;
- (P2) every wait is on an observable condition, bounded (20 s), and fails naming it; no sleep alone, no retry, no assertion repeated; each wait has a control (the call has not ended before the clock moves);
- (P3) with the system's clock the client behaves as at BASE (one statement, its semantics DERIVED equal; every other cell of every project that uses the client is green in the whole runs);
- (P4) every refusal of the session reader has a row that its own mutant reds; the early cancellation is judged by what was sent; both null guards have a cell;
- (P5) no byte outside THE OWNED PATHS.

**At least these shapes;** any other you meet: name it in STATUS with its proof row or a named limit; add no cell.
**OUTSIDE THE FRAME (name each in STATUS BY READING, or UNMEASURED; no new cell):**
- (i) `ClientTests.K11` (`:214-229`): a 500 ms wall-clock time-out, asserting only `TimedOut`; no red on record; not changed (D5).
- (ii) the handler's `ConnectTimeout` (`Oxpd1Client.cs:64`) stays on the system's clock; the clock cells set it to five minutes.
- (iii) V04 keeps a sized 10 s wall-clock bound (D3); a Lab clock seam is outside this lane.
- (iv) other short bounds outside the client's lane: the census over `tests/Datasec.Suite.Adapters.Oxpd1.Tests` and `tests/Datasec.Suite.Lab.Tests` of `TimeSpan.FromSeconds(1)` / `FromMilliseconds(500)` and `"--timeout-seconds", "1"` found 8 lines at BASE (MEASURED `grep -rn`): the 6 this lane changes or names (N08, N14, S08, S11, W05, V04's override), K11, and `Lab.Tests/ChannelTests.cs:99` (a `DeviceChannel` bound, not the client's); re-run it at the head: 0 lines in the 9 frozen files (MEASURED on the drafter's rig), so 2 in all (K11 and ChannelTests, unchanged files; PREDICTED).
- (v) the Server's, Onboarding's and Lab's own uses of the client keep the system's clock (DERIVED: `Clock` is internal).

**Platform:** no cell returns early on any platform. **ONE hosted leg red alone is `STOPPED: NEEDS TUESDAY <leg> red alone on <cell>`.**

## THE CONTROLS
- **The selectors (Step 1, on BASE):** the client's test executable with the five `-method` options prints `Total: 12`; with `-class ...EndUserSessionTests` `Total: 17`; the Lab executable with V04's `-method` `Total: 4`. **A `Total:` of 0, another number, or none, is a STOP** (a filter that matches nothing returns rc 0).
- **Green at BASE and at the head (Steps 1, 3):** each of the two executables whole `Failed: 0` (at BASE a red of the ANSWER-1 class is RECORDED, Q8); the whole solution `failed: 0`. At the head ANY red of the five cells, of V04 or of the session class is a STOP.
- **Forced red (Step 4):** THE RED PROOF; a DIFFER is a STOP.
- **Not vacuous:** each wait's control (`Assert.False(pending.IsCompleted, ...)`), row `mClockIgnored`, and the 11 session mutants.
- **STRESS (Step 4b):** 5 consecutive runs of the timing selection and 5 of the Lab selection at the head, each `Failed: 0`, the load printed beside each. N = 5 because the timing cells are deterministic by construction (the runs are evidence, not the proof) and V04's 10 s bound is ten times the relayed failing bound; a red is a STOP, never re-run.

## THE TOOLS (`<src>`: copy, check, run unchanged)
`<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2402/seat-tools/`. Four programs were copied by the drafter from kit B2398's tools (`cp -n`; the same sha256 as that kit lists, MEASURED `shasum -a 256`); `t204_lane.py` is that kit's `p24_lane.py` with its usage lines and MANIFEST changed (MEASURED `diff`: hunks `2,3c2,4`, `5,8c6,9`, `10c11`, `31,32c32,41` only); `t204_proof.py`, `files/t204/` and `message.txt` are the drafter's. Their sha256 (a difference is a STOP):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
d035b4c0d51e058fa26f703626863e0677f03dbba069e844b5854cde323bbe11  t204_lane.py
2dc8a496acb8f651d569c2913d7b077fc3ae4efbd77043255bc4fec6a2297404  t204_proof.py
b4e32fe36d2b0cf150d1c7b10691e17ecc8dfa7fffe6e9fcdac0327e5f7d2e0a  message.txt
HEAVY-SHA (Stamp S8)                                                 heavy.py
```
**`t204_lane.py --self` must print last `SELF: 9 of 9 equal`** (MEASURED). **Each tool's real-input path, as the drafter RAN it** (MEASURED, on a scratch git repository `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2402/rig` holding BASE's blobs of the 8 `M` files, `Oxpd1Session.cs` and the Lab stub, committed once):
- `t204_lane.py t204 apply ... --dry-run` printed `DRY-RUN t204: 1 would be added, 8 would be replaced`; the apply printed `APPLIED t204: 1 added, 8 replaced, 9 in the manifest`; `check` printed `CHECK t204: PASS (9 files)`.
- Its controls FIRED: `check` BEFORE the apply printed `CHECK t204: FAIL 9`; a second `apply` printed `APPLY t204: REFUSED 10`; `check-range` of BASE against BASE printed `CHECK t204: FAIL 9`.
- `t204_proof.py <clone> <BASE> --list` printed `LIST: 16 rows, 22 edits, 21 of 22 OLD texts found once` BEFORE the lane's apply (control: `mClockIgnored` needs the seam) and `LIST: 16 rows, 22 edits, 22 of 22 OLD texts found once` after it. `run` against a STUB `heavy.py` (no dotnet; it writes logs in the in-process runner's format, its `[FAIL]` and `Total:` lines copied from a real log, `.tools/b2388-x162/logs/mt-mPrintAnyFile.log` lines 5 and 106) printed `PROOF: 16 of 16 MATCH, 16 of 16 undone equal`, and the lane's `check` after it printed `CHECK t204: PASS (9 files)`. Its controls FIRED: a stub whose cells all pass printed `PROOF: 2 of 16 MATCH, 16 of 16 undone equal` (only the two all-green rows); a stub printing `Total: 0` printed `PROOF: 0 of 1 MATCH, 1 of 1 undone equal`; a repeated `apply` printed `PROOF tNewStubLate refused: its keep folder exists`. **The real build and run of every row are NOT RUN by anyone.**
- `words.py --control` printed `CONTROL FIRED: 13 of 13` (MEASURED).
- `hosted3.py`, `clone.py` and `run_step.py`: NEVER RUN by this drafter; each ran in kit B2398's lane (RELAYED).
- **The working-directory form:** every tool takes ABSOLUTE paths; the only relative paths are the ones `heavy.py` and `t204_proof.py` hand to `dotnet` (a csproj under `tests/...`, `src/Datasec.Suite.Server`) and to `python3 -I build/...`: they resolve against heavy.py's fourth argument, which for EVERY job of this lane is `<clone>`.

## THE WORK
0. **Step 0 and STATUS-NOW** into `<project>/1_Project_Definition/Briefs/2026-12-02_B2402_X170_STATUS.md`.
   - FIRST line `PROGRESS B2402-X170: PENDING`, written within your first 5 minutes.
   - **The REFUSE checks come FIRST.**
   - Copy the kit into `Briefs/` as `2026-12-02_B2402_X170_oxpd2-oxpd1-timing-and-session-cells.md` (`cp -n`, `cmp`, sha256, 0 unfilled slots).
   - Print `date`, `LC_ALL=C uptime` and `df -g`.
   - **Target READY = Step 0 + 270 minutes; the branch push by Step 0 + 240, or STOP; HARD STOP = Stamp S7.**
   - The LAST line is a `WORKING:` line, updated after each step, its clock from `date` in the same command. STATUS is built whole and `os.replace`d.
1. **PRIOR-WORK CHECK, then setup:**
   - `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`. Then `cp -Rc '<src>' '<lane>/gate'`, and the sha256 values of THE TOOLS (with S8's): STOP unless all are equal. `t204_lane.py --self`: `SELF: 9 of 9 equal`, or STOP.
   - `words.py --control`: its last line must start `CONTROL FIRED: 13 of 13`.
   - The toolchain (FACTS 6). `gh api -X GET repos/datasecau/OXPd_2 --jq .private` must print `true`.
   - `clone.py '<clone>' seat`: three `equals the checkout's: True`. `rev-parse HEAD` must equal S2. `status --porcelain` 0 lines.
   - **The blobs at BASE must equal the OWNED PATHS table's, `ManualClock.cs` absent, and `Oxpd1Session.cs` hash to FACTS' value, or STOP.**
   - `switch -c b2402/x170-oxpd1-timing-and-session-cells`.
   - **BASE's hosted run:** S2 names it (Tuesday's run of `e83e3bdd` PASSED); run your own `hosted3.py` only if S2's BASE differs.
   - **BASE's local runs (HEAVY):** the locked restore with `CI=true` (rc 0, then 0 porcelain lines); the build (`0 Warning(s)`, `0 Error(s)`); the client's test executable whole and the Lab's whole (print each `Total:` and `Failed:`); **the three selectors on BASE** (THE CONTROLS: `Total: 12`, `Total: 17`, `Total: 4`; else `STOPPED: NEEDS TUESDAY selector <its Total line>`).
   - Write `predictions.txt` (sha256 printed) BEFORE any change: `CHECK t204: PASS (9 files)`; the client's executable `Total:` = BASE's + 8 with `Failed: 0`; the Lab's `Total:` = BASE's with `Failed: 0`; `failed: 0`; `PROOF: 16 of 16 MATCH, 16 of 16 undone equal`; STRESS 10 of 10 green; `RULES: clean (<S2's rules + 1> files)`; `HOSTED <sha40>: PASS`.
2. **READ WHAT YOU BUILD ON** (READ WHOLE items 4 to 9). Write `<lane>/scratch/reading.md`: each FACTS-2 and FACTS-3 pointer at YOUR BASE by `grep -n -F` (a pointer not found is a STOP; a moved line is followed and named); `t204_proof.py '<clone>' <BASE> --list` BEFORE the apply (`21 of 22`, the missing one `mClockIgnored`'s); the `ci.yml` lines. **If the source differs from this kit, follow the source and say so under DEVIATIONS.**
3. **GREEN AT THE HEAD.**
   - `t204_lane.py t204 apply '<clone>' --dry-run`: last line `DRY-RUN t204: 1 would be added, 8 would be replaced`.
   - `t204_lane.py t204 apply '<clone>'`: last line `APPLIED t204: 1 added, 8 replaced, 9 in the manifest`.
   - `git diff --stat` ends `8 files changed, 117 insertions(+), 29 deletions(-)`; `git status --porcelain` lists the 8 `M` rows and ONE `??` row (`ManualClock.cs`).
   - HEAVY build (`0 Warning(s)`, `0 Error(s)`). The three selectors: `Total: 12` / `Total: 25` / `Total: 4`, each `Failed: 0`; print each cell's time from the log for N08, S08, W05 (a clock cell above 15 s is RECORDED: it means the stub's wait did not end on abort). The two executables whole: `Failed: 0`, the client's `Total:` Step 1's + 8, the Lab's equal. The whole solution `failed: 0` with `TIMEOUT=1800`.
4. **THE FORCED RED:**
   - `t204_proof.py '<clone>' <BASE> --list`: last line `LIST: 16 rows, 22 edits, 22 of 22 OLD texts found once`, or STOP.
   - One `run` call (`t204_proof.py '<clone>' <BASE> '<lane>/keep' run '<lane>' 'B2402 seat X170'`), a background call. Its last line must read `PROOF: 16 of 16 MATCH, 16 of 16 undone equal`. Copy each `PROOF <row> |` line and, for each FAIL row, the `[FAIL]` lines and the two lines after each from `<lane>/logs/pt-<row>.log` into STATUS.
   - Then `t204_lane.py t204 check '<clone>' <BASE>`: `CHECK t204: PASS (9 files)`; `git diff --stat` unchanged from Step 3; `git -C '<clone>' diff --stat -- src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Session.cs tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1Stub.cs` prints nothing; the build and the three selectors once more, `Failed: 0`.
   - **4b STRESS:** 5 runs of the timing selection, then 5 of the Lab selection, one heavy job each (labels `st-t1` to `st-t5`, `st-l1` to `st-l5`), `LC_ALL=C uptime` before each; every run `Failed: 0` with its `Total:`; a red is a STOP.
5. **THE CHAIN as the runner runs it** (kit B2398 Step 5's form):
   - `git add` of exactly the 9 MANIFEST paths (by name, never `-A`); `git diff --cached --name-status <BASE>` prints 8 `M` rows and 1 `A` row.
   - The locked restore with `CI=true`, every lock file equal to its blob at BASE (`git diff --stat -- '*.json'` prints nothing).
   - Build; the whole solution `failed: 0`; the two `dotnet publish` lines of `ci.yml` into `<lane>/out/{linux,windows}`.
   - `release_guard.py` on each; print both `GUARD:` lines; they must equal S2's counts (DERIVED: no file added to the Server's publish).
   - `unittest discover -s build/tests` (`Ran <S2's unit> tests`, `OK`).
   - `repo_rules.py` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'`: `RULES: clean (<S2's rules + 1> files)`.
6. **CHECKS before the commit:**
   - (1) `t204_lane.py t204 check '<clone>' <BASE>`: `CHECK t204: PASS (9 files)` (re-fire one control: `t204 check-range '<clone>' <BASE> <BASE>` must print `CHECK t204: FAIL 9`).
   - (2) Over the added lines of `git diff --cached <BASE>` plus `ManualClock.cs`: `Thread.Sleep` 0, `CancelAfter` 0, `Task.Delay(` exactly 4 (the stub's two waits on `c.RequestAborted` and the two in `Waits`: the poll and the bound), MEASURED on the drafter's added-lines file; control: `/usr/bin/grep -c -F 'Task.Delay(' '<lane>/gate/t204_proof.py'` prints 2. Over the head's `tests/Datasec.Suite.Adapters.Oxpd1.Tests` and `tests/Datasec.Suite.Lab.Tests`: the OUTSIDE (iv) census prints 2 lines (K11, ChannelTests; PREDICTED).
   - (3) `words.py` over the added lines and the commit message: `WORDS: clean (2 files)`.
   - (4) B-number (`B2[0-9]{3}`) and seat id (`X1[0-9]{2}`) counts 0 over the added lines and the commit message, underscore-aware: pattern `(?<![A-Za-z0-9])(B2[0-9]{3}|X1[0-9]{2})(?![0-9A-Za-z])` after splitting on `_` first; controls `_B2402_` and `_X170_` FIRE (the drafter's run: 0, 0, control 2).
   - Then the scanner (gitleaks, kit B2259 Step 6 (b)) and `CodeQL local: NOT RUN`.
7. **Commit, push by sha, the hosted run** (kit B2398 Step 7, its names changed):
   - ONE commit with EXACTLY the message in `<lane>/gate/message.txt` (sha256 in THE TOOLS; `git commit -F`; its subject is 138 characters, MEASURED `awk length`). Its text, whole:
     ```
OXPd 1.x client: the time-out runs on a clock the cells drive; timing cells wait for the stub to hold the request; more session-call cells

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
     ```
   - `git log --format='%h %ae | %ce'` shows ONE new row whose two addresses equal the clone's `user.email` (compared in-process); the repo's own identity only, never `git -c user.name` or `user.email`, never `GIT_AUTHOR_*` or `GIT_COMMITTER_*`.
   - The neutral scan; `merge-base --is-ancestor origin/main HEAD` rc 0.
   - Push by sha to `refs/heads/b2402/x170-oxpd1-timing-and-session-cells` (no force). Read back by `gh api -X GET`: `ahead_by` 1, `behind_by` 0.
   - `hosted3.py <sha40> ... --wait` with the head's numbers (`--total 3918`, `--rules 970`, the rest S2's), last line `HOSTED <sha40>: PASS`. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.**
8. **CONTEXT BAND AND HANDOVER** (kit B2259 Step 8): at about 70% context, start no new step. At about 75%, stop at a safe boundary (files whole, processes stopped by pid, ports free) and write `<project>/1_Project_Definition/Briefs/2026-12-02_B2402_X170_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps), last line `HANDOVER B2402-X170: next <step> | done <steps>`.
9. **STATUS sections:** Step 0 | Toolchain | BLUF | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS (with the selectors) | PREDICTIONS | THE READING | GREEN AT THE HEAD | THE CHANGED FILES (every new line of the two product files by `grep -n`) | THE FORCED RED | STRESS | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | PRE-EXISTING REDS | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish is EXACTLY one of:** `READY B2402-X170: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2402-X170: next <step> | done <steps>`.

## CHAIN INPUTS
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S2 to S8 | Tuesday's stamp |
| 1 | `<src>` (four programs, `t204_lane.py`, `t204_proof.py`, `files/t204/`, `message.txt`, `heavy.py`); the origin; S2's numbers and blobs | the drafter's scratch; Tuesday (S8); GitHub |
| 2 | the files at BASE; the review; ANSWER-1; BACKLOG | Step 1's clone; the briefs folder; `<project>` |
| 3 | the clone restored and built; `t204_lane.py` | Step 1 |
| 4 | the green tree; `t204_proof.py`; BASE's blobs (read by the tool from `<clone>`) | Steps 3, 1 |
| 4b | the green tree, every proof edit undone | Step 4 |
| 5 | the green tree | Step 4b |
| 6 | the staged tree; `words.py`; the message | Steps 5, 1 |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Steps 6, 1 |

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- OXPd 1.x client tests: the timing cells N08, N14, S08, S11 and W05 no longer race the machine's speed. A call's time-out now runs on a clock the client's own cells can drive (an internal option, the system's clock otherwise; no public change); the time-out cells move that clock only after the stub holds the request, and the cancellation cells cancel only after it. A forced 3-second delay in the stub made every old form fail with the relayed `Assert.Single() Failure: The collection was empty` and every new form pass. The Lab cell V04 now reads with the file's own 10-second bound (its old form failed the same way under the same delay); it stays wall-clock bound. Owed item 204 and item 250's point (4) can close on the landing (Tuesday's call).
- The EndUserSession caller gains the review's owed cells: seven more answer shapes it must refuse (attribute, text, CDATA, wrong name, wrong namespace, two elements, a root that is not an envelope), each proved by its own mutant; the early-cancellation cell judges what was sent before the exception's type; a cell for each null guard. Two review notes (the id cut at 256 characters; the stub's UTF-8 reading) stay documented, as the review left them.
- **Still open, not this lane's:** K11's 500 ms bound; a Lab clock seam (V04 stays sized); the hosted start stall and the 247-class hang.

## FOR TUESDAY
- **THE GATE BRIEF** (G2, round 1 of 2; Tuesday commissions it; Q6): read `<BASE>..<head>` whole (9 files), the 16 `PROOF` lines and each FAIL row's log, STRESS, and `t204_lane.py check`'s line. Ask:
  - whether the seam is the smallest (one internal property, one statement) and leaves production behaviour equal (the system's clock; the same exception filter; the connect bound unchanged);
  - whether each of the five cells now orders its time-out or cancellation after the stub's read, by a bounded wait with a control, with no sleep and no retry;
  - whether `tOldStubLate`'s reds are the relayed ones and `mClockIgnored` proves the cells use the clock;
  - whether each session mutant reds exactly its row, and ZS06's send is judged first;
  - whether any lock, csproj, public member or other cell changed.

  Plus the hosted run on both legs. CodeQL: the pull request's own run (two product files).
- **Landing order:** no shared path with X171 or X172; lands alone, in any order after BASE. Landing it removes the item-204 class from every later local whole-solution run.
- **OUTSIDE (i) and (iii)** are later lanes if wanted.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is created)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` must print 0 (control: `STAMPED` counts at least 1). The last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- S8 names no sha256, or `<src>/heavy.py` does not hash to it. `<src>/t204_lane.py`, `<src>/t204_proof.py` or `<src>/message.txt` does not hash to THE TOOLS'.
- Stamp S2 does not name a `main` sha40, or S2's blobs differ from the OWNED PATHS table.
- **Any pane whose name holds `OXPd2` but yours and those S3 allows.** Also more than ONE `Datasec/OXPd2-X170` pane.
- The origin's `main` is not S2 at Step 1, or a branch named `b2402/x170*` exists.
- `.private` or `.permissions.push` does not print `true`, or `gh auth status` is not logged in.
- dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing; the deploy key, `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB is free.
- **`heavy-slots` holds anything but `2` and a line feed** (absent is NOT a refuse).
- **Load, a held slot or a moved `main` after the clone is NOT a refuse.**

## HEAVY
Kit B2259's HEAVY section applies **token for token** (RELAYED; read it there: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md`, section `## HEAVY`), with its names changed to `<lane>` and `'B2402 seat X170'`, and ONE change: **this lane has NO unlocked restore; every restore carries `CI=true`** (no lock file changes). In short:
- every heavy job goes through `<lane>/gate/heavy.py`, in the foreground, ONE at a time, under runner v3 (S8), its working folder `<clone>`;
- `ORPHAN` lines are ended by pid only;
- allow 30 minutes of waits a job and about 240 in all (about 62 jobs, DERIVED: Step 1 9, Step 3 8, Step 4 32 + 4, Step 4b 10, Step 5 4: the proof is 16 builds and 16 runs);
- one simple command per shell call;
- a long run (the whole solution, the proof run, `hosted3.py --wait`) is ONE background call.

## STANDING LINES
**PRIOR-WORK CHECK** (a READY without `## PRIOR WORK` is returned unread). **No message to any human. No Jira call. No person signed in anywhere: every name in a cell is synthetic.** **No history.md entry, even at wrap: STATUS only.** Never skip a failure. **Never delete** (MOVE to `_quarantine`). Not run = NOT RUN. **Source beats this kit for pointers and counts; a FROZEN byte, a cell's assertion or a proof row is never changed by you.** **No invented fact:** every statement about HP's device, .NET or xunit carries its source or UNMEASURED. Shell: no cd; absolute single-quoted paths; `git -C ... --no-optional-locks` for reads; `/usr/bin/grep -i` with a positive control per count; underscore-aware name scans; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. Git identity: the clone's own. Landing is Tuesday's. **NOTHING is deployed, released or sent. No Azure, no spend, no printer, no tenant.**

## HOLDS
- No path outside the property. No file deleted or renamed. No landed cell but N08, N14, S08, S11, W05, ZS05, ZS06 and V04 changed; one cell added (ZS09) and one test file (`ManualClock.cs`).
- **No package. No `ProjectReference`. No `InternalsVisibleTo` added. No line in the slnx, `.gitignore` or `ci.yml`. No file under `build/**`, `contracts/**`, `deploy/**` or `packaging/**`. No change to `FLOOR`. No public member added, removed or changed.**
- No new test `Timeout`, retry, platform condition or environment switch; no sleep but the 20 ms poll of `Waits.UntilAsync`. No reflection.
- A proof edit is never committed. `t204_proof.py` never sits inside `<clone>`.
- No download, `sudo`, `brew` or `apt-get`. **The selectors are the proof's, Step 1's, Step 3's and STRESS's; every green run that counts for READY is an executable whole or the whole solution.** No git identity override.
- No real or real-looking address, id, name or token.
- No read of `Source_Documents/`, `4_Credentials/` beyond `GH_CONFIG_DIR`, a key folder or the NAS library.
- **Records files:** this lane rewrites no records file. STATUS and a HANDOVER are built whole, ENCODED whole, written to a temp file beside the target, then `os.replace`d (encode the ADDED bytes only if the file already holds non-ASCII bytes; `cmp` the prefix against a before-copy).
- No az, docker or ssh of your own.
- **No repository text that names who decided anything. No customer-facing word.**

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1: the seam (D1).** Default: the internal `Clock` option and one statement. Alternatives: a public constructor parameter (an API change), or no product change with larger wall-clock bounds (not deterministic; the commission's "never a longer sleep alone").
- **Q2: the stub's waits end on abort (D2).** Default: yes (60 s holds cost nothing). Alternative: keep BASE's 3 s and 4 s stub waits; cost: a test thread starved 3 s between two statements reads `Answered` (a reverse race, rare but not closed).
- **Q3: V04 (D3).** Default: the file's own 10 s bound, a 25 s held read, the forced red, 5 STRESS runs; it stays wall-clock bound. Alternative: leave V04 out (owed item 250 point 4 stays open); or a new commission for a Lab clock seam.
- **Q4: F1's rows (D4).** Default: 7 rows and 7 mutants. Alternative: the review's 3 rows (`attribute`, `text`, `wrongname`); cost: `cdata`, `wrongns`, `twoelements`, `notenvelope` stay proven by reading only.
- **Q5: S08 in, K11 out (D5).** Default as written.
- **Q6: the gate.** Default: ONE G2 (the commission), round 1 of 2. Alternative: G1, because two product files change (`model-routing.md:109`'s G2 row names "tests-only"); cost: a heavier gate on a one-statement change.
- **Q7: names and window.** Default: `X170`, `b2402-x170`, `b2402/x170-oxpd1-timing-and-session-cells`, pane `Datasec/OXPd2-X170`; READY at Step 0 + 270, push by Step 0 + 240 (about 62 heavy jobs). It may run beside X171 and X172 (no shared path; they share the two heavy slots).
- **Q8: reds of OTHER cells in a whole run.** Default: kit X169's ANSWER-1 rule (RELAYED) AT BASE ONLY: a red of `ScanTests.S11`, `WriteTests.W05`, `ContextTests.N08`, `ContextTests.N14` or the Lab cell `Oxpd1WriteTests.V04`, alone, at BASE is RECORDED under PRE-EXISTING REDS, not a STOP; kit B2388A's ANSWER-1 rule for a `Server.Tests` cell at its 120 s bound with a CELL-WATCH `step start` line is RECORDED. **At the head, any red of the lane's cells is a STOP;** any other red is a STOP; on the hosted run every red is a STOP. Never re-run.

## NOT DECIDED BY THIS KIT (for Tuesday)
1. Whether owed items 204 and 250 point (4) close on the landing (FOR RECORDS).
2. Whether to commission a Lab clock seam for V04 (OUTSIDE (iii)) and K11 (OUTSIDE (i)).

## Stamp
The unstamped copy of this kit reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 00:23 AEDT 2026-12-02 by Tuesday s356. Read whole with the Read tool (356 lines, two calls) and the drafter's final report; the seven tool sha256 prefixes of THE TOOLS re-printed equal (6dc83945, 969fe376, ee322803, 6f932dc5, d035b4c0, 2dc8a496, b4e32fe3); the seam's BASE lines re-printed at e83e3bdd by gh api raw (Oxpd1Client.cs:199 CreateLinkedTokenSource(cancellationToken), :200 timeout.CancelAfter(_options.Timeout), :64 ConnectTimeout = options.Timeout). Named limits accepted: no build was run, so a compiler or analyser line is STOPPED: NEEDS TUESDAY; the 16 proof rows ran only against a stub runner, so a row that does not MATCH is a STOP question, never an edit; five -method options acting as an OR is proved by Step 1 (Total: 12) before any proof run.
- (S2) BASE (the origin's `main` sha40 at the stamp; its hosted numbers for Step 1 (`--total`, `--rules`, skipped, `--unit`, `--floor`, guards; RELAYED for `e83e3bdd`: 3910, 969, 4, 21, 121, 121, 40, 41); the blob ids of the 8 `M` paths and `ManualClock.cs` absent; open pull requests; `matching-refs/heads/b2402`; the FACTS-2 pointers re-printed at BASE): main e83e3bdd4432a111e75896474a7f0b6122b4bf05 (gh api -X GET at the stamp). Its hosted numbers, Tuesday's own run (fleet/state/s355/main_e83e3bdd/hosted3.out, HOSTED PASS): --total 3910 --rules 969 --skipped-linux 4 --skipped-windows 21 --unit 121 --floor 121 --guard-linux 40 --guard-windows 41 --hardened-scan. Blobs of the 8 M paths at BASE re-read (prefixes 68ebcac6, c88c67b7, 92b4709e, d381d3ac, 8ce820ab, 734f5d72, a5a1a4a6, b17dc131: each equal to the OWNED PATHS table); ManualClock.cs absent (contents API 404). Open pull requests 0; matching-refs heads/b2402 0.
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes and which may run beside this one; `<lane>` absent; `heavy-slots`): live OXPd2 panes: Datasec/OXPd2-X172 (the onboarding test lane; its folders are disjoint from yours; it READS Oxpd1Client.cs and will re-run its Steps 3 to 5 if you land first) and Datasec/OXPd2-R373 (a records seat: project records files only, no code). BOTH ALLOWED beside, and Datasec/OXPd2-X171 when it launches (Server folders, disjoint). <lane> absent (ls of .tools/*x170* found none). heavy-slots holds 2 and a line feed (od -c): you share the two heavy slots with X172 and X171.
- (S4) Q-ANSWERS (Q1 to Q8): Q1 the internal Clock option and one statement (default); Q2 yes, the stub's waits end on abort; Q3 V04 sized at the file's own 10 s, stays wall-clock bound; Q4 7 rows and 7 mutants; Q5 S08 in, K11 out; **Q6 NOT the default: ONE G1 gate, round 1 of 2, because two product files change and the routing table's G2 row is tests-only**; Q7 names and window as written; Q8 the default (the ANSWER-1 class recorded at BASE only; at the head any red of the lane's cells, any other red and every hosted red is a STOP). Each is Tuesday's call as coordinator.
- (S5) LAUNCH WINDOW (until; load1; live seats beside; waiters): launch now; load1 6.73 at the stamp (uptime); live seats beside: Datasec/OXPd2-X172, Datasec/OXPd2-R373, Datasec/NexusAI-N206 and Datasec/NexusAI-N207 (another project and lock); the launch waiter is the one gate.
- (S6) PORT BLOCK AND MODEL RECEIPT (none of its own; level; both variables inside the quotes): no port block of its own (both stubs bind loopback port 0). Level opus, model claude-opus-5-5 (project CLAUDE.md:7); BRIEF_SEAT_LEVEL=opus and CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude inside the quotes.
- (S7) HARD STOP (absolute latest start; READY = Step 0 + 270; push by Step 0 + 240; hard stop Step 0 + 300): latest start 01:15 AEDT 2026-12-02; READY by Step 0 + 270 minutes, push by Step 0 + 240, hard stop Step 0 + 300 minutes.
- (S8) HEAVY-SHA (the sha256 of `<src>/heavy.py` as Tuesday places it; runner v3 `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28`, RELAYED from kit B2398 S8): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 (runner v3, copied by Tuesday with cp -n from fleet/state/s355/d2398/seat-tools/heavy.py into <src>/heavy.py and re-hashed there).

**Launch (Tuesday), after the Stamp, with no OXPd pane live but those S3 names, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X170 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2402_SEAT-X170_oxpd2-oxpd1-timing-and-session-cells.md'"`. **"Launched" means BOTH, within 5 minutes of the waiter's exit: the pane `Datasec/OXPd2-X170` shows the seat's statusline, AND `<project>/1_Project_Definition/Briefs/2026-12-02_B2402_X170_STATUS.md` exists.** No az. Nothing deploys. **Your commission is THIS file (read-only);** Step 0 copies it unchanged into `1_Project_Definition/Briefs/`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s356 at 00:23 (Read tool, two calls, 356 lines).
