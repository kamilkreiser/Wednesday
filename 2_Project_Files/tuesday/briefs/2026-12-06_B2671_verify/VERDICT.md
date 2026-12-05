# G1 gate B2671: OXPd pull request 199 (seat X284, kit B2668A, lane SRVR), round 1 of 2

Reviewer: read-only gate, claude-opus-5-5. Started 01:46:46 AEDT 2026-12-06 (commission); first `date` of this gate 01:47:18; last GET 01:52:20.
Head `2f17e6ea88849a6ab0fc6890c71b2b554208a8fb` on `b2668a/x284-oxpd1-agent-span-signin-server-readme`, one commit on `43bbc0bd5d0bd7007b1c728f35d12c25bfab905e`. PR 199 open, head = that sha, base = `43bbc0bd` (GET `pulls/199`, 01:50:08).

## What was read (whole, Read tool)
- Diff `43bbc0bd..2f17e6ea` from the clone (336 lines, E1). The five files whole at head: `AgentRoute.cs` (207), `AgentFrameRecorder.cs` (486), `SignInRoutes.cs` (450), `AgentFrameRecorderCellTests.cs` (682); README lines 1-60, 130-179, 270-384 read whole, 455-468 / 556-570 / 640-665 by `sed -n`; `ServerHost.cs` 150-223. Head hashes equal the kit's five AFTER hashes (E4).
- Unchanged sources of the README's sentences at head: `TeamsRoutes.cs` (304), `MailflowRoutes.cs` (371), `SuiteHostException.cs` (57); `ScanRoutes.cs`, `SuiteHostOptions.cs`, `SignInCellTests.cs`, the three `*Paths.cs` by `grep -n`. `git diff --stat 43bbc0bd 2f17e6ea -- SV/Panel SV/Composition SV/ServerHost.cs` printed nothing (the sources did not move).
- STATUS (210 lines), the kit (243 lines, two pages), logs `s3-build.log`, `s3-cb-mMarkSpanThrough.log`, `s3-cb-mMarkSpanDropsBytes.log`, `mt-mMarkSpanThrough.log`, `mt-mMarkSpanDropsBytes.log`, `s8-hosted3.out`.

## Diff vs GitHub compare (source 1)
`compare/43bbc0bd...2f17e6ea` (GET 01:50:07): `ahead`, ahead_by 1, behind_by 0, 5 files, merge base `43bbc0bd`, +145 -36. Its per-file `+`/`-` lines equal the clone's diff, in order: **AGREE** (6/6, 19/19, 17/17, 79/79, 60/60). Control: one planted line prints DIFFER (E2).

## What I ran (scratch only)
- A probe console app in `fleet/state/s433/g2671/probe` with the project's dotnet (runtime 10.0.15), `DOTNET_CLI_HOME` in scratch, no package reference. It reads the IL of `System.IO.Stream`'s read/copy members for calls to `ArrayPool<byte>`, and by reflection which members Kestrel's and IIS's `HttpRequestStream` declare (E3). No build or test of the project tree was run; the seat's runs are weighed as evidence.

## Answers

**Q1. Does any read path of `ReadMark` still go through a pooled array?** No path in `ReadMark`'s own code rents from the pool. Per member, at head:
- Span read `Read(Span<byte>)` (`AgentRoute.cs:168`-`:185`): `new byte[buffer.Length]` (`:174`), `_inner.Read(own, 0, own.Length)` (`:177`), copy of `n` bytes (`:178`), `ZeroMemory(own)` in `finally` (`:183`). Base `Stream.Read(Span)` rents and returns the pool's array (MEASURED, E3: `pool=True`, calls `Rent`, `Read(byte[])`, `Return`), so the override is what removes that rent. Kestrel's `HttpRequestStream` does NOT declare `Read(Span)` (MEASURED, E3: `declared-by System.IO.Stream`), nor does IIS's: the fix is needed on the real server, and NoSpanStream models it truly.
- `CopyTo(Stream,int)` / `CopyToAsync(Stream,int,CT)` overridden (`:187`-`:197`) to `CopyCleared` / `CopyClearedAsync` (`:80`-`:113`: own array, zeroed). The non-virtual overloads `CopyTo(Stream)`, `CopyToAsync(Stream)`, `(Stream,int)`, `(Stream,CT)` all funnel into those two virtuals (MEASURED, E3). Base `CopyTo(Stream,int)` rents (`pool=True`); overridden.
- `ReadByte` is not overridden; base calls `Read(byte[],int,int)` only, no pool (MEASURED, E3) -> `ReadMark.Read(byte[])` (`:150`-`:154`) -> inner.
- `ReadAtLeast` / `ReadExactly` (non-virtual) -> `ReadAtLeastCore` -> `Read(Span)` only (MEASURED, E3) -> the new own-array span read.
- `BeginRead` not overridden; base -> `BeginReadInternal`, no pool (MEASURED, E3); it runs `Read(byte[])` on the caller's array.
- `Read(byte[])`, `ReadAsync(byte[],..)`, `ReadAsync(Memory)` (`:150`-`:166`) forward to the stream below. Base `ReadAsync(Memory)` DOES rent for a memory that is not array-backed (MEASURED, E3: `pool=True`). On the route this holds pool-free only because Kestrel's and IIS's `HttpRequestStream` each declare their own `ReadAsync(Memory)` (MEASURED, E3), not by `ReadMark`'s code: see finding I-2.

**Q2. FR11 `nospan`: non-vacuous and deterministic?** Non-vacuous: yes. Control 2 (`AgentFrameRecorderCellTests.cs:350`-`:351`) reads a FRESH `NoSpanStream` (not `below`, made at `:342` and unread until `:356`) by the span path and asserts `Assert.True(PoolHolds(SpanSize, marker))`: it proves this stream type, read into a 4096 span, leaves the planted context id in the pool's 4096 array. `NoSpanStream` (`:599`-`:634`) overrides only `Read(byte[])` and the abstract members, so its span read is the base read (MEASURED, E3). `:355` primes the slot again (and leaves it cleared), `:356` reads `ReadMark`, `:357` is the probe. Deterministic: from `:349` to `:358` every call is synchronous on one thread (`ReadWhole`'s span branch, `:403`-`:411`, has no `await`, so the `await` at `:350`/`:356` continues inline). The probe reads the per-thread slot of the shared pool (GENERAL KNOWLEDGE: `TlsOverPerCoreLockedStacksArrayPool` rents from the thread's own slot first); another class's test on another thread cannot write that slot, and xunit runs one class's rows one after another (GENERAL KNOWLEDGE). The only chance effect I can name is the pool's trim on a Gen2 collection under memory pressure (GENERAL KNOWLEDGE) emptying the slot between steps: that can red a control (fail-closed) or hide a mutant's leak, but not make the correct code red at `:357`. Recorded, not a finding.

**Q3. Do the mutants red at the named assertions?** Yes, at the probe and the equality, not at a control. `mt-mMarkSpanThrough.log:61`-`:64`: only `FR11(read: "nospan") [FAIL]`, message "a read of the route's body stream left a request byte in the shared pool", `AgentFrameRecorderCellTests.cs(357,0)` = `Assert.False(PoolHolds(...))`; summary `:133` Total 599, Failed 1. (Row `span` stays green under it, as expected: `MemoryStream` declares its own span read.) `mt-mMarkSpanDropsBytes.log:33`-`:49`: rows `span` and `nospan` `[FAIL]`, `Assert.Equal() Failure: Collections differ`, Actual `[0, 0, 0, 0, 0, ...]`, both at `(358,0)` = `Assert.Equal(source, through)`; summary `:152` Failed 2. Controls are `:349`-`:351`, `:355`; neither log names them. Compile pass: `s3-build.log:62`-`:63` and both `s3-cb-*.log:24`-`:25` print `0 Warning(s)`, `0 Error(s)`. The other `fail:`/`warn:` lines in both logs are the framework's exception-handler lines and S26/S27 lines of green cells (each `warn` names a key or `another setting` only).

**Q4. Does any sentence say more than its code line?** Graded sentence by sentence:
- `AgentRoute.cs:115`-`:118` (E01): holds for the span read and the copies; the forwarded `ReadAsync(Memory)` is pool-free by the server stream, not by this code (I-2).
- `AgentFrameRecorder.cs:85`-`:88` (E03): copies `:177`-`:187` own buffer; span read `:170`-`:175` forwards; the route's only maker hands it `ReadMark` (`AgentRoute.cs:38`, `:43`). Holds (I-2 applies the same way).
- `SignInRoutes.cs:24`-`:28` and `:95`-`:99` (E04, E05): catch `:137` on `IsMissingSetting` (`:154`-`:165`, walks the inner chain); line `:186`-`:190`, key of the innermost refusal (`:178`-`:184`) if in `SignInSettings` (`:59`-`:63`) else `OtherSetting` (`:53`); template `:56` holds no value. Holds; the "missing, or present and outside its rule" gloss is narrower than "any kind" (I-3).
- README `:4`-`:13` (E10): `ServerHost.cs:205`-`:215`; no `SharePointPaths.Scan` mapped (count 0, control `SharePointPaths.Sites` 1); `UniversalPrint` 0. Holds.
- README rows `:42`-`:43`, `:46`-`:47`, `:53` (E11-E13): `TeamsRoutes.cs:164`-`:200` (no Graph call), `:260` (`ScanTarget.Teams`); `MailflowRoutes.cs:160`-`:182`, `:253`, `:277`; `ScanRoutes.cs:194`-`:206` (upload then `PostFileAsync` per file). Hold.
- README `:149`-`:153` (E14): holds as Q1 (I-2).
- README `:172`-`:179` (E15): holds; O-2 graded I-1; I-3.
- README `:317`-`:318` (E16): the seven named are the table's `:37`-`:41`, `:44`-`:45`. Holds.
- README `:349`-`:359` (E17 Teams): every step and its order match `TeamsRoutes.cs:165`-`:261`. Holds.
- README `:360`-`:372` (E17 Mailflow): every step and its order match `MailflowRoutes.cs:161`-`:278`, `:319`-`:347`; no log call in the file. Holds.
- README `:373`, `:461`-`:463`, `:563`-`:564` (E18, E19): `are a later round` 0 lines (control `is a later round` 2). Hold.
- README `:640`-`:643` (E20): census over `SV/**` at head of `.Log*(`, `.Log(`, `CreateLogger`, `ILogger<`: exactly 2 hits, `AgentFrameRecorder.cs:68`, `SignInRoutes.cs:189` (control: the same pattern over the test project hits 5+ files). Holds (`Program.cs:9` writes the onboard verb's console output, not a log line).
- O-1: graded M-1. O-2: graded I-1.

**Q5. Route order.** The table (`README:21`-`:53`) is the mapping order of `ServerHost.cs:187`-`:220` row for row. The route paragraphs are grouped, not in mapping order (I-4).

**Q6. Does any added line write, keep or relay a value?** No log, field, static, sink or exception text is added (the only added code lines are the span read's local array, `AgentRoute.cs:172`-`:184`, and the test's `NoSpanStream` over SYNTHETIC/PLANTED bytes). The local array is a new, transient place for request bytes, never pooled and zeroed in `finally` (I-5). No added README or summary line names a value: the six keys are setting names, not values.

**Q7. Hosted run and pull request checks** (`s8-hosted3.out`, and GET `commits/2f17e6ea/check-runs` at 01:50:08 and 01:52:20, E5). Push run 47531476963 (attempt 1): linux completed success (total 5108 x2, failed 0, skipped 4, GUARD 48), windows completed success (5108 x2, skipped 21, GUARD 49), rules completed success (Ran 162, floor 162, RULES clean 1128), secret-scan completed success; `HOSTED ...: PASS`. Pull request run at 01:52:20 (12 check runs): CodeQL completed success (it read `neutral` at 01:50:08); Analyze (csharp) completed success; Analyze (python) completed success; Analyze (actions) completed success; rules completed success; secret-scan completed success; linux completed success; **windows in_progress** (not waited for).

## Findings

**M-1 Minor: the receiver paragraph names only My Drive (seat's O-1).**
FOUND: README `:300`-`:302` says each file "is read whole ... and uploaded into the chosen folder (`MyDriveFiles.UploadAsync`)". For a Teams scan the code uploads to the channel's files folder and posts one message per file (`ScanRoutes.cs:194`-`:206`), as this commit's own row (`:53`), opening (`:9`-`:10`) and Teams paragraph (`:358`-`:359`) now say. The sentence is unchanged by the commit, so it is not a new over-claim, but the README now contradicts itself, and owed 342's text names "the receiver's two destinations".
TESTED: `grep -n -i 'MyDriveFiles.UploadAsync'` over the head README: 1 line (`:301`); `grep -n -i 'files folder'`: 3 lines (`:10`, `:43`, `:53`), none in the receiver paragraph. NOT tested: whether the rest of that paragraph (200/502, forget and wipe) holds for a Teams upload whose message fails (`ScanRoutes.cs:25`-`:27` says the stored file stays).
HOW: the two greps above, on the `git show 2f17e6ea:` copy; the positive control is the `files folder` hits.
Suggested: an owed README item (records pass, or SRVSP's README item).

**I-1 Info: "writes ONE line" (seat's O-2).**
FOUND: README `:175`-`:176` and both summaries say the route writes one Warning line. The code writes it only when the request services give an `ILoggerFactory` (`SignInRoutes.cs:187`) and the configured level lets Warning through for that category; the method summary (`:170`-`:171`) says so. In the host as built, logging is registered (GENERAL KNOWLEDGE: `WebApplication.CreateBuilder`), and S26 (`SignInCellTests.cs:879`) and S27 (`:960`) assert exactly one line through the host. Never more than one. TESTED: read of `:173`-`:196`; S26/S27 lines in both mutant logs (`warn: Datasec.Suite.Server.Oxpd1.SignIn[0]`, 9 lines each, keys or `another setting` only). NOT tested: a host configuration that filters the category. HOW: `git grep -n` over `SignInCellTests.cs` for `SettingLogCategory` (6 lines: `:433`, `:434`, `:878`, `:879`, `:938`, `:960`; control `public async Task S2[67]_` 2 lines, `:867`, `:903`).

**I-2 Info: the forwarded async memory read is pool-free by the server stream, not by `ReadMark`.**
FOUND: `ReadMark.ReadAsync(Memory)` forwards (`AgentRoute.cs:162`-`:166`); base `Stream.ReadAsync(Memory)` rents for a non-array memory (MEASURED, E3). The summary `:115`-`:116` and README `:149`-`:150` say no read of the body stream goes through the pool; that holds on the route because Kestrel's and IIS's `HttpRequestStream` declare `ReadAsync(Memory)` on 10.0.15 (MEASURED, E3), the opposite of the span read's "whatever the stream below does". No FR11 row covers `ReadAsync(Memory)`. TESTED: the IL scan and reflection of E3. NOT tested: any other server's request stream. HOW: E3; positive control in the same run: base `Read(Span)` and `CopyTo(Stream,int)` print `pool=True`, `ReadByte` prints `pool=False`.

**I-3 Info: "of any kind: a setting missing, or present and outside its rule" glosses eight kinds as one.**
FOUND: `SuiteHostFailure` has 8 kinds (`SuiteHostException.cs:6`-`:31`); only `InvalidOptions` is a setting missing or outside its rule; the Tls kinds carry no key, so a Tls refusal at a start would log `another setting` with the template's "(missing or outside its rule)" (`SignInRoutes.cs:56`, unchanged). The catch itself is any kind, as the sentences also say. TESTED: read. NOT tested: whether any Tls kind can reach a sign-in start (the certificate is read at build, `ServerHost.cs:155`). HOW: read of both files.

**I-4 Info: route paragraphs are grouped, not in mapping order.**
FOUND: the Teams scan paragraph (`README:349`) follows the Mailflow read paragraph (`:344`-`:348`), while `ServerHost.cs` maps the Teams scan (`:210`-`:211`) before the Mailflow inbox (`:212`); the receiver paragraph (`:288`) already sat between the OneDrive scan and print, though mapped last (`:220`). The table and every paragraph's own check order match the code. TESTED: read of `README:17`-`:53`, `:271`-`:373` against `ServerHost.cs:187`-`:220`. HOW: read.

**I-5 Info: the own array is a new transient place for request bytes.**
FOUND: `AgentRoute.cs:174`-`:184`. For a stream below that has its own span read (as `MemoryStream`), bytes now pass through a heap array that did not exist before; it is never pooled and is zeroed in `finally`. A compacting GC can leave a stale copy before the zero (GENERAL KNOWLEDGE), as for `CopyCleared`'s buffer; Kestrel's own pipe buffers hold the bytes in any case (GENERAL KNOWLEDGE, outside the frame). TESTED: read. HOW: read.

## Counts
Blocker 0, Major 0, Minor 1, Info 5.

GATE B2671-X284: GO WITH FINDINGS
