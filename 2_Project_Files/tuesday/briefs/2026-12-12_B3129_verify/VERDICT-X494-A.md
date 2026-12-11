# VERDICT-X494-A (gate reader A, B3129), 2026-12-12

Subject: branch b3120a/x494-oxpd-lab-timing-cells, head 2dc2b34867aa273c95358a97c8946924e3832b51, on main 3415093e6845323fb2dd36845f6bf9ff0e339aad.

## Inputs read
- Commission B3129, whole. Kit B3120A (SPEC 1-6, LIMITS, PLACES, Stamp S1-S8), whole. STATUS of the seat (89 lines), whole. Rulings MAIN-MOVED s571, RULING-2 s572, RULING-2-STEP3 s572, whole.
- GitHub (gh api, project GH_CONFIG_DIR, repo datasecau/OXPd_2): compare 3415093e...2dc2b348 (status ahead, ahead_by 1, behind_by 0, 6 files, one commit, merge_base 3415093e); commit 2dc2b348 (message, parents); raw contents at the head of ManualClock.cs (Lab.Tests and Adapters.Oxpd1.Tests), PrintJobSender.cs, PrintCommand.cs, README.md, PrintTests.cs, Oxpd1WriteTests.cs, LabPipe.cs, PrintStub.cs, Datasec.Suite.Lab.csproj, Lab *.cs (grep for InternalsVisibleTo / PrintCommand); check-runs of the head; branch main.
- Nothing executed locally except diff and python/grep over the saved GET output. No build or test was run by me.

## Findings

### Blocker
None.

### Major
None.

### Minor
- M1 (READ) No cell asserts the new constructor's null check (`PrintCommand.cs:187-191`, `ArgumentNullException.ThrowIfNull`) or that the parameterless constructor chains to `TimeProvider.System` (`:181-185`). A regression that removes the null check, or chains the public constructor to another provider, is seen by no cell (R07 builds the command with its own clock; R12 runs the registry's command on the real clock and would pass on any provider that keeps real time). The kit's SPEC adds no such cell and says 0 new cases, so this is a note, not a deviation.
- M2 (READ) If an assertion before `Waits.EndedAsync` fails in R07 (`PrintTests.cs:~131-135`), `pending` is left running on a clock nobody advances until the stub's dispose ends the held request; the seat's STATUS notes the ~50 s red run. Harmless to a green run.

### Info
- I1 (READ) Product diff, PrintCommand.cs, 18 added / 3 removed, every line accounted for: `:178` field `private readonly TimeProvider _clock;`; `:179-185` doc comment and public parameterless constructor `: this(TimeProvider.System)`; `:186-191` doc comment and `internal PrintCommand(TimeProvider clock)` with `ArgumentNullException.ThrowIfNull(clock); _clock = clock;`; `:~228` call `SendAsync(options, pdf, lines, _clock, cancellationToken)` (was without `_clock`); `:240` SendAsync signature gains `TimeProvider clock` (before the token); `:248` `new PrintJobSender(transport, new PrintJobSenderOptions { SendTimeout = options.Timeout }, clock)` (clock as the third argument; PJS public constructor `PrintJobSender(IIppTransport, PrintJobSenderOptions, TimeProvider? time = null)` at PrintJobSender.cs:46, `_time = time ?? TimeProvider.System` at :58, `work.WaitAsync(_sendTimeout, _time, ...)` at :479). `ConnectTimeout` line (`:~245`, min(Timeout,15 s)) is context in the hunk, unchanged. Registry `CommandRegistry.cs:28` is `new Print.PrintCommand()` and is not in the diff. No other changed line. Matches SPEC 1.
- I2 (READ) Reach of the internal constructor: `Datasec.Suite.Lab.csproj:17` is the only `InternalsVisibleTo`, to `Datasec.Suite.Lab.Tests`; grep of every Lab `*.cs` at the head for InternalsVisibleTo found none (positive control: the same loop found PrintCommand at CommandRegistry.cs:28 and PrintCommand.cs, so the loop did read the files). The class itself is `internal sealed`. No caller outside Lab.Tests reaches `internal PrintCommand(TimeProvider)`.
- I3 (READ) README (SPEC 2): the replaced bullet reads, joined across its line wrap, exactly the SPEC 2 sentence word for word. The diff also adds one Limits bullet (L1: "The connection and its handshake keep their bound of up to 15 seconds on the system's clock, ... with `TransportFailed`"). SPEC 2 itself does not list it, but the kit's LIMITS section says L1 goes "into PRM" and STATUS Step 4 and the commit message name it; I take it as authorised.
- I4 (READ) ManualClock.cs (SPEC 3): `diff` of the Adapters.Oxpd1.Tests copy against the Lab.Tests copy at the head prints exactly two hunks: line 4 namespace `Datasec.Suite.Adapters.Oxpd1.Tests` -> `Datasec.Suite.Lab.Tests`, and line 10 the summary's last sentence "The shape of the Jobs tests' ManualClock." -> "The shape of the OXPd 1.x client tests' ManualClock." Nothing else. (The copied summary still says "the options' Clock", which the Lab command does not have; SPEC 3 forbids any other difference, so left as is.)
- I5 (READ) LabPipe.cs (SPEC 6): diff is 3 added lines inside the `<summary>`, the "Limit: ..." sentence as in SPEC 6 (wrapped), no code line changed. The claim that a pool thread does not hold the process open is marked "(derived, unmeasured)" in the text itself.
- I6 (READ) R07 (SPEC 4): same name; `new ManualClock()`; `args = Args(...)` then `args[Array.IndexOf(args, "--timeout-seconds") + 1] = "300"` (Args at PrintTests.cs:21-22 has `"--timeout-seconds", "10"` and starts with "print", so `args[1..]` drops it); own `StringWriter`; `Task<int> pending = new PrintCommand(clock).RunAsync(args[1..], output, guard.Token)`; `Assert.Single(await stub.SeenAfterAsync(1, 30 s, guard.Token))` (SeenAfterAsync exists, PrintStub.cs:76); `Assert.False(pending.IsCompleted, "control: ...")`; `clock.Advance(300 s)`; `await Waits.EndedAsync(pending, ...)`; `Assert.Equal(PrintCommand.Failed, await pending)`; `Assert.Contains("failed: ResponseTimedOut", output.ToString(), Ordinal)`. The comment states the send bound passes on the cell's clock only after the stub recorded, and that the connection's 15 s stays on the system's clock. Assertions kept: exit code, "failed: ResponseTimedOut", the count of 1. Added: the control. None removed or loosened. R12 (`PrintTests.cs:195`) is not in the diff.
- I7 (READ) V04 (SPEC 5): after `Write(...)`, `args[Array.IndexOf(args, "--timeout-seconds") + 1] = "60"` when `end != "time-out"`; the time-out row keeps 10 (`Write` at Oxpd1WriteTests.cs:~24 still builds `"--timeout-seconds", "10"` and is unchanged). `Assert.Equal(expected, code)`, `Assert.Single(stub.Seen)`, `Assert.Equal(1, CarryingPassword)` unchanged. The comment gives the reason (a green answering row spends none of its bound; time-out row sized, not ordered). Matches SPEC 5.
- I8 (READ) What a regression changes and whether the cell sees it. (a) SendAsync ignoring the clock, or `:248` dropping `clock` (the seat's mSystemClock): the sender arms on the system clock, 300 s never passes, `Waits.EndedAsync` reds ("not within 20 s"): seen by R07 by reading its flow. (b) The clock not reaching the sender because `_clock` is not stored or the call at `:~228` passes `TimeProvider.System`: same red, seen. (c) The cell's `clock.Advance` removed (mNoAdvance): `EndedAsync` reds, seen. (d) The send ending before the stub records (the old flaw): the `Assert.False(pending.IsCompleted)` control and the count would see it, but only on a red run; not exercised by me. (e) V04 answering rows: reverting the 60 to 10 is seen only under load or by a delay in the stub; the seat's plant (15 s delay before the stub records) is what shows it (BASE rows 4 of 4 red, head only the time-out row red). The null check and the parameterless chaining are not seen (M1).
- I9 (relayed, not run by me) Mutant reds: STATUS lines 69-72 report r4 on 3415093e: red-first R07 alone with "not within 20 s"; mSystemClock and mNoAdvance each total 401, failed 1, red set R07, compile errors 0, undone equal; plant pV04: BASE's WT 4 of 4 red (401 and 403 "Values differ"; 500 and time-out "collection was empty"), head's WT only the time-out row. What I checked by reading: that R07's flow reds under (a)-(c) (I8), and that the plant's expected red set follows from the V04 diff (only the time-out row keeps 10 s). I did not execute any mutant.
- I10 (READ) Hygiene over the 208 added lines (patch text from the compare GET, saved): non-ASCII 0; seat or kit ids (`X4nn`, `B3nnn`) 0; person or role names (kam, kreiser, tuesday, wednesday) 0 (control: the same grep fires 1 on the text "kam"); real hosts, URLs, credentials: none (the only host-like literal in the touched tests is `127.0.0.1`, already in the unchanged `Args` context); trailing whitespace and tabs 0. The commit message (read from the commit GET): no X4nn/B3nnn id, no person name; it ends with a Co-Authored-By line. (An early broad grep for `.com|token|secret|http` hit only `CompletedTask`, `CancellationToken`, which are not leaks.) Summaries true at the head: R07's and V04's comments match the code; the LabPipe limit is labelled derived and unmeasured; README L1's "TransportFailed" is derived from the README's existing sentence that the sender reports every transport failure as `TransportFailed`, and was not measured by the seat (the kit's L1 says the same).
- I11 (READ) Main-moved (ask 5): `commits/2dc2b348` has one parent, 3415093e6845323fb2dd36845f6bf9ff0e339aad; compare says ahead 1, behind 0, merge_base 3415093e; branch main by GET is still 3415093e. STATUS line 72, quoted: "Step 5: mSystemClock and mNoAdvance (x494-mut4-) each total 401, failed 1, red set R07 = PREDICTED, compile errors 0, undone equal; plant pV04 (x494-plant4-, BASE's WT read from 3415093e, blob 92c07027) ..." and line 69: "REDO r4 on 3415093e (MEASURED; ...; head 2dc2b34867aa273c95358a97c8946924e3832b51, one parent 3415093e; ...)". A completed mutant round on 3415093e is recorded. Its M0 line 72 ends "M0 for any later move = 3415093e". Present.
- I12 (READ, by GET) Check runs on the head: windows, linux, secret-scan, rules all completed success. STATUS line 76 reports the hosted reader PASS for 2dc2b348 (total 6639, rules 1318); I read the four check runs, not the reader's output.
- I13 (READ) Timing after: STATUS line 80 says the after-times were measured on 1e4dee30 and NOT re-measured on 3415093e; the later rebases changed no owned file. The PR body states this.
- I14 (relayed) Owned-content equality of the head with the earlier pushed heads (STATUS line 69) is relayed; I read the head's own diff directly (6 files, as the commission lists: 1 added, 5 modified; no csproj, lock or solution file).

## PR BODY

**Lab: the print command's send bound on a clock the cells drive; R07 ordered, V04's answering rows widened, the test pipe's limit named**

### What changed
- `PrintCommand` keeps a `TimeProvider` field. The public parameterless constructor (the one the registry uses) chains to `TimeProvider.System`; a new `internal PrintCommand(TimeProvider clock)` throws `ArgumentNullException` on null. `SendAsync` takes the clock and passes it as `PrintJobSender`'s third argument, so the send bound (`SendTimeout`, from `--timeout-seconds`) runs on it. `ConnectTimeout` and the registry are unchanged. The internal constructor is visible to `Datasec.Suite.Lab.Tests` only (the Lab project's one `InternalsVisibleTo`).
- Print README: `--timeout-seconds` now says the send bound is on the command's clock (the system's; the Lab cells drive their own) and the connection and handshake bound (up to 15 s) is always on the system's clock; a Limits bullet says so.
- `tests/Datasec.Suite.Lab.Tests/ManualClock.cs` (new): `ManualClock`, `ManualTimer`, `Waits`, a copy of the OXPd 1.x client tests' file with the Lab tests' namespace (two lines differ).
- `LabPipe.cs`: its summary names the pipe's blocked writer or release as a limit (text only).

### Cells
- R07: runs the command on a `ManualClock` with a 300 s bound, waits for the stub's own record of the request, asserts the command has not ended (control), advances the clock 300 s, waits for the end, then asserts exit 7 and `failed: ResponseTimedOut`. The send bound can pass only after the stub recorded. R12 (system clock) is unchanged.
- V04: the answering rows (401, 403, 500) read with a 60 s bound, which a green row never spends; the time-out row keeps its 10 s.
- No new cases; no assertion removed or loosened.

### Measured (relayed from the seat's STATUS, not re-run by the gate reader)
- Lab.Tests 401, failed 0, at the head's base. Whole solution on 3415093e: 6639 total, 0 failed, 4 skipped; repo rules clean (1318 files). Hosted run 48841648262 on this head: PASS (4 checks green).
- R07 alone: 11.1 to 11.5 s before, 0.8 to 1.2 s after (three runs each, measured on 1e4dee30 with the same owned files; not re-measured on 3415093e). V04 rows unchanged in time.
- Red-first (clock in the constructor but not passed to the sender): R07 alone red. Mutants on 3415093e: sender built without the clock, and the cell's advance removed: each red R07 alone. Plant (15 s delay in the OXPd 1.x stub before it records): at the old V04 bounds all four rows red; at the new bounds only the time-out row red.

### Limits from the kit
- L1: the print connection and handshake keep a system-clock bound (up to 15 s); a longer stall there still ends R07, with `TransportFailed`.
- L2: V04's time-out row stays a 10 s wall bound, not ordered (ordering it needs an `InternalsVisibleTo` on the adapter's project, not done here).
- L3: a pipe writer or release whose open no reader meets waits on its pool thread until the test process ends; the row is red by then; that a pool thread does not hold the process open is derived, unmeasured.
- L4: R07's control asserts the command has not ended before the advance; it does not time how long it would have waited.
- Not covered by any cell: the null check of the internal constructor and the parameterless constructor's chaining to the system clock.

### What is NOT run
Any device, printer, tenant, Azure, HP or real-host action (none in scope); the hash half of the repo rules check (no supplied-source folder in the clone); timing after on 3415093e.

### BACKLOG items it closes in part, by text
- 228: the test pipe's blocked writer, named as a limit in `LabPipe` (close text: "open the release without blocking, or name it as a limit").
- 260 point 1 and 250 point 4 (V04, "sized, not ordered"): the answering rows widened; the time-out row stays sized (L2).
- 292, R07's half ("a clock seam in the Lab command, a product change"): done. (267's and 292's count wait already waits on the stub's own signal; a records seat's tick.)

VERDICT B3129A: GO
