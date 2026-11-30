THIS IS A MEASUREMENT KIT WITH ONE PRECONDITION FIX: the code shows 25 test hosts per Server.Tests run that are built and never disposed (DERIVED), but it does NOT show which line of a host's start blocks. So this lane (1) ends the leak, with a cell RED at BASE and GREEN after, and (2) widens the CELL-WATCH line so the next hosted stall names the kernel wait of the stuck thread. It does not claim to fix the hang.

From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is lane X161: the hosted Server.Tests hang (cells S12, S21, H11).** Its parts, in order: **Part L** ends the leaked test hosts (one product hunk, the rigs, three cells). **Part M** adds kernel-wait fields to the CELL-WATCH line (test code only). **Part H** is the hosted reading. Every file, folder and branch of yours carries `X161`, `x161` or `b2383`. Any `.tools/b*` folder, branch, STATUS or `owner.txt` without one of these is NOT yours: read it as a claim only, never write it, never break its lock.

Marks:
- **MEASURED**: the drafter printed it with the instrument named (sidecar `.measured` beside this kit).
- **DERIVED**: source reading or arithmetic, not run.
- **RELAYED**: read in another record.
- **UNMEASURED**: nobody has measured it.
- **PREDICTED**: a number or colour this kit expects your run to print; nobody has run it.
- **NEVER RUN**: a STOP-severity check that nobody has run on a real output of this lane. A failure you can trace to this kit's own wording is `STOPPED: NEEDS TUESDAY`, never yours to amend.

Drafted 2026-12-01 by a read-only drafter (Opus) for Tuesday s354 (commission B2383, lane A). The drafter's first `date` printed `Tue  1 Dec 2026 04:55:01 AEDT` (facts run); writing started at `Tue  1 Dec 2026 04:58:03 AEDT`. The scratch folder `<d>` is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2383A`.

**What the drafter RAN (MEASURED):**
- `gh api -X GET` reads under the project's login: the tarball of `7c4dede5` (into `<d>/src7c4/`), its recursive tree (`<d>/tree_7c4dede5.json`: 947 blobs, not truncated), `commits/main`, the open pull requests (0), `matching-refs/heads/b2383` (0 rows; control `heads/b2` 66 rows).
- `<d>/tools/facts.py` over the tarball tree, output `<d>/facts.out`: every `file:line` below, the refusal classes, the cell census, the new tokens with controls.
- A byte search (python3 -I, UTF-16 and UTF-8) of the 10.0.15 runtime packs in the project's NuGet cache for the framework strings this kit leans on (FACTS 6).
- `grep -c` over the job logs of gate B2382 and of Tuesday's main read (FACTS 7, 8).

**What the drafter did NOT run:** no build, no test, no mutant, no container, no lock, no commit, no push. Every test number below is PREDICTED unless it is marked otherwise.

**BASE is `main` `7c4dede56c0d47f1786b0612f2667647c15cee08`**, tree `ab5b78ce7536a0bb387b28ed816f04df0ee9f625` (MEASURED `gh api commits/main` at 04:57:29 AEDT; 0 open pull requests). You cut ONE branch `b2383/x161-server-tests-host-census` at BASE, add ONE commit inside THE OWNED PATHS, and push only that branch. Tuesday opens the pull request. **No rebase in this lane.**

## BLUF
1. **The record (RELAYED, X160 STATUS lines 296-313; MEASURED again here, FACTS 7):** three hosted linux reds of the same family, all in `tests/Datasec.Suite.Server.Tests`, all at xunit's 120 s cell bound, none reproduced locally (X160's 45 container runs, B2310's 610 runs, RELAYED). The one CELL-WATCH line (job 142034191539, H11): `step start | sync | 45 s`, context none, pool 11 threads 0 pending, os 77 threads R1 S76, names include `.NET File Watch x26` and `Console logger x26`. Each stall began about 34 to 44 s into the Server assembly (DERIVED by X160 and kit B2355, RELAYED).
2. **What the code shows (DERIVED, `<d>/facts.out`):**
   - `ServerHost.Build` (`S/ServerHost.cs:94`) builds the host, THEN reads the TLS certificate from the store (`:97`, `StoreCertificate.Load`). When `Load` refuses, the built host is never returned and never disposed.
   - The composition cells refuse at `Load` **24 times** per run (W02 4 rows, W03 2, W04 6, and W11's 12 TLS shapes) and refuse in `SuiteHostOptions.Read` (`:75`, before `builder.Build()`) 8 times (W05 4 rows, W11's 4 option shapes).
   - Cell H18 (`T/HostCellTests.cs:427`) starts a host whose start never ends; `HostRig.StartAsync` throws at its 1 s bound and the host it built is never disposed: **1 more**.
   - So **25 built hosts are leaked per run.** Each holds its service provider; a built host's logger factory makes the console provider, whose queue thread is named `Console logger queue processing thread` (MEASURED string, FACTS 6), truncated by Linux to 15 characters: `Console logger`. That thread ends only when the provider is disposed (DERIVED).
   - 25 leaked plus H11's own live host is **26**, the count the line printed (DERIVED: consistent, not proof; it holds only if every W cell and H18 ran before H11 and no other host was live).
   - `.NET File Watch x26` is the truncated `.NET File Watcher` thread (MEASURED string, FACTS 6). The default builder watches `appsettings*.json` (`reloadOnChange`), so every builder, leaked or not, holds a watcher. Why exactly 26: UNMEASURED (by reading it should be at least 33 if all builders' watchers lived; whether a collected builder's watcher thread ends is UNMEASURED).
3. **Tuesday's hypothesis, checked against the code (DERIVED):** the runtime's watcher turns an exhausted inotify limit into an `IOException` (resource names `IOException_INotifyInstanceUserLimitExceeded` and `..._WatchesUserLimitExceeded` in `System.IO.FileSystem.Watcher.dll` 10.0.15, MEASURED, FACTS 6). **A limit makes a host build THROW, not block.** The H11 line shows a block (`sync`, the thread sleeping). So "the start blocks on inotify" does not follow from the code; the leaked watchers are a real defect but are not shown to cause the stall. The other named hypotheses: a pool starvation is excluded by the line itself (0 pending); a blocked stdout pipe is weakened (CellWatch's own `Console.Out` line was written); the host starts no data-protection or other hosted service of its own (DERIVED, `S/` holds no `AddHostedService` and no host-level `AddDataProtection`); sync-over-async inside the framework's start, a lock, or a kernel wait: **UNMEASURED.**
4. **Part L (the fix of the precondition):**
   - D-L1: `ServerHost.Build` disposes the host it built when `StoreCertificate.Load` throws, then rethrows (ONE product hunk).
   - D-L2: `HostRig.StartAsync` disposes the host it built when its start throws or runs past its bound, then rethrows.
   - D-L3: every rig passes `--hostBuilder:reloadConfigOnChange=false` (the key is in `Microsoft.AspNetCore.dll` and `Microsoft.Extensions.Hosting.dll` 10.0.15, MEASURED, FACTS 6), so no test host watches a configuration file. Whether a command-line value turns it off is UNMEASURED; cell HC02 measures it.
   - Cells HC01 (a probe that counts built and undisposed hosts, portable), HC02 (no reloading configuration source, per rig) and HC03 (Linux: `/proc` counts of `Console logger` threads, `.NET File Watch` threads and inotify descriptors stay flat across 12 refused or timed-out builds; elsewhere the probe). RED at BASE, GREEN after (PREDICTED).
5. **Part M (the measurement of the stall):** the CELL-WATCH line gains, for the stuck phase's own OS thread: its id, state, `wchan`, current syscall by name and the KIND of the descriptor it waits on (pipe, socket, inotify, file; never a path); plus the process's inotify descriptor count, the two inotify limits, and every thread's `name@wchan`. Cells K03 to K05.
6. **Part H (the hosted measurement):** HC03 runs on the hosted linux leg of every run (green = the precondition gone there, MEASURED per run); the head's push run and Tuesday's pull request run are read for `CELL-WATCH` and Server timeouts; a local Linux container runs the Server executable at BASE-with-cells and at the head and prints both `HOST-CENSUS:` lines. A recurrence after landing prints the widened line, which names the wait.
7. **Size (DERIVED):** 9 paths (1 product file, 7 test files changed, 1 added), 21 new cases, 9 mutants, about 34 heavy jobs and 2 containers. One seat, one G2 gate (no security surface but a product hunk; Tuesday's choice at the stamp).

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY**. **Your clone: `<project>/.tools/b2383-x161/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`. Lane folder `<project>/.tools/b2383-x161` (`<lane>`). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2356/seat-tools/` (READ and COPY only; the same six files kits X152 and X160 used). **Port block: none of your own** (the rigs bind `127.0.0.1:0`).

**You do NOT:**
- open, comment on, close or merge a pull request; push any ref but `b2383/x161-server-tests-host-census`; push to `main`; force-push; or amend, reset or rebase a pushed commit;
- re-run a hosted job (a red is a STOP); change a repository setting or a code-scanning alert; call Jira;
- write any file of `<repo>` or of `<project>/.tools/b*/**` but `<lane>`;
- write `heavy-slots` or a lock folder except through the runner;
- change any path outside THE OWNED PATHS; add a package or any project or lock-file line; touch `.github/**` (a workflow change is FOR TUESDAY, never yours);
- change `fs.inotify.*` or any sysctl, run a container with `--privileged`, or take a process dump;
- connect to any printer, device, tenant or host; read `Source_Documents/`, any key folder, `<project>/4_Credentials/.env` or a sibling project;
- message a human; run az, docker beyond Step 5L's two containers, or ssh beyond what `git` runs; send HTTP to any host but through `gh api -X GET` and `git`;
- delete anything (quarantine to `<lane>/_quarantine/`); type `cd`.

**Every id, token, name, address and file byte in the tests is SYNTHETIC and made in the test.**

model: claude-opus-5-5 (`<project>/CLAUDE.md:7`, RELAYED from kit X160). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.**

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy).
2. `<project>/CLAUDE.md`, and the last six entries of `<project>/1_Project_Definition/CLARIFICATIONS.md`.
3. X160's STATUS `<project>/1_Project_Definition/Briefs/2026-12-01_B2377_X160_STATUS.md`, sections THE HANG and HOSTED RUN (lines 217-224 and 252-315).
4. Gate B2382 `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2382_verify/VERDICT.md` (82 lines), and in its `gh/` folder `job142034191539.log` lines 395-560.
5. Kit X160 `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2377_SEAT-X160_oxpd2-n7a-followup-s12.md`, sections THE WORK, HEAVY and STANDING LINES (they apply here unless this kit says otherwise), and its Step 5S (your Step 5L uses its container form).
6. In `<clone>` at BASE, whole: every file of `tests/Datasec.Suite.Server.Tests/`, and `src/Datasec.Suite.Server/ServerHost.cs`, `Program.cs`, `Composition/SuiteHostOptions.cs`, `Composition/StoreCertificate.cs`.

## THE AUTHORITY (quoted, never paraphrased)
- Commission B2383 lane A (Tuesday s354): "count by program the hosts created vs disposed per cell class; write a kit whose fix ... comes with (1) a cell that counts live file watchers or live hosts after a cell class runs and is RED on BASE, GREEN after, and (2) a hosted measurement step ... that shows the hang's precondition gone. If the cause cannot be read from code, the kit is a MEASUREMENT kit (bounded, prints stacks via CellWatch), and says so in its first line."
- The same: "Treat it as one hypothesis among others ...; never a guess dressed as a fix."
- **Every D-line and Q-line below is Tuesday's choice as coordinator. None is the product owner's.**

## THE DECISIONS (each Tuesday's default; each a Question at the stamp)
**Part L:**
- **D-L1 (Q-L1). `S/ServerHost.cs`, the lines at BASE `:95` to `:98`** become exactly (indent as the source):
  ```
          if (options.CertificateSecret is not null)
          {
              try
              {
                  (served, issuers) = StoreCertificate.Load(app.Services.GetRequiredService<ISecretStore>(), options, TimeProvider.System);
              }
              catch
              {
                  // A refused build hands no host to its caller, so the host built above is disposed here: its services
                  // and their threads end with it (cell HC01).
                  ((IDisposable)app).Dispose();
                  throw;
              }
          }
  ```
  - Behaviour of a refusal is unchanged: the same `SuiteHostException` leaves `Build` (W02 to W05 and W11 pin kind, setting and message).
  - `Program.cs` is not changed. A refusal in `SuiteHostOptions.Read` (`:75`, before the host is built) is NOT changed: nothing is built there, and D-L3 leaves its builder no watcher (OUTSIDE THE FRAME (ii)).
- **D-L2 (Q-L2). `T/HostRig.cs` `StartAsync`.** It gains a last parameter `Action<IServiceCollection>? also = null`, called LAST inside the `ServerHost.Build` registration lambda. The `await BoundedAsync(... "start")` at BASE `:131` to `:142` is wrapped so that:
  ```
          try
          {
              await BoundedAsync(<the BASE lambda, unchanged>, bound, "start");
          }
          catch
          {
              // A start that failed or passed its bound hands no rig to its cell, so nothing else would dispose this
              // host: it is disposed here, within the same bound (cell HC01 row starttimeout), and the start's own
              // exception leaves unchanged.
              await BoundedAsync(_ => app.DisposeAsync().AsTask(), bound, "stop");
              throw;
          }
  ```
  - H18 still reads `the host's start did not end within 1 s` (PREDICTED; the disposal of a host that never started ends inside 1 s, UNMEASURED).
- **D-L3 (Q-L3). The argument `"--hostBuilder:reloadConfigOnChange=false",`** is added as ONE line directly after the `"--Logging:Console:LogLevel:Default=Warning",` line of each rig: `T/HostRig.cs:106`, `T/AgentRig.cs:70`, `T/SignInFakes.cs:449`, `T/PanelFakes.cs:425`, `T/CompositionRig.cs:133` (MEASURED, `<d>/facts.out`). Nothing else in `AgentRig.cs`, `SignInFakes.cs` or `PanelFakes.cs` changes.
- **D-L4. The test seam of `CompositionRig`:** `internal Action<IServiceCollection>? Also { get; set; }`, called LAST inside its `ServerHost.Build` lambda (BASE `:137`).
- **D-L5. The probe and the census (test code).**
  - `T/HostCensusTests.cs` (A) holds `internal sealed class LiveHostProbe` with `int Created`, `int Live` (both `Interlocked`) and `void Register(IServiceCollection services)`, which adds `services.AddSingleton<ILoggerProvider>(_ => new Counted(this))`. `Counted` increments both counts when made, gives a logger that writes nothing, and decrements `Live` once at its first `Dispose`. A provider made by a factory is disposed by the container with the host (DERIVED; HC01's control row measures that a host DISPOSED reads `Live` 0, below).
  - `T/CellWatch.cs` gains `internal static class ProcCensus` with `(int ConsoleLoggers, int FileWatchers, int InotifyFds)? Read()`: null where `/proc/self` cannot be read; else the count of `/proc/self/task/*/comm` equal to `Console logger` and to `.NET File Watch` after `Trim()`, and the count of `/proc/self/fd/*` whose link target is exactly `anon_inode:inotify`. And `CellWatch.Census(string line)`, which writes `HOST-CENSUS: ` + line to `Console.Out` and flushes (the only new `Console.Out` use; check 8).
  - A census line holds counts and fixed words only.

**Part M:**
- **D-M1 (Q-M1). The phase records its thread.** `CellWatchTable.Enter` records the OS thread id of its caller from the link target of `/proc/thread-self` (its last path segment), or null where it cannot be read. `Enter`'s signature does not change.
- **D-M2. The line gains three fields** after `names ...`, in this order:
  ```
   | thread <tid> <state letter> wchan <wchan text, or 0> syscall <name or nr N, or running, or not read> fd <pipe|socket|inotify|eventpoll|tty|file|other|none> | inotify <n> fds, limits <max_user_instances> instances <max_user_watches> watches | waits <comm>@<wchan> x<n>, ...
  ```
  - `thread not read` (and nothing else of that field) where the tid is null or its `/proc/self/task/<tid>` files cannot be read.
  - The syscall comes from the first number of `/proc/self/task/<tid>/syscall` named by `ProcCensus.SyscallName(Architecture, int)` (x64: 0 read, 1 write, 7 poll, 35 nanosleep, 202 futex, 230 clock_nanosleep, 232 epoll_wait, 271 ppoll, 281 epoll_pwait; Arm64: 63 read, 64 write, 73 ppoll, 98 futex, 101 nanosleep, 115 clock_nanosleep, 22 epoll_pwait; any other number `nr N`).
  - `fd` is the KIND of the first syscall argument's descriptor for read, write, poll and ppoll (`ProcCensus.FdClass(string linkTarget)`: `pipe:[` → pipe, `socket:[` → socket, `anon_inode:inotify` → inotify, `anon_inode:[eventpoll]` → eventpoll, `/dev/pts/` or `/dev/tty` → tty, any other text starting `/` → file, else other), `none` for any other syscall. **The link target itself is never written.**
  - The limits are read from `/proc/sys/fs/inotify/max_user_instances` and `max_user_watches` (the paths the watcher itself reads, MEASURED string, FACTS 6), `not read` where absent.
  - `waits` counts every thread by `comm` (trimmed) and `wchan`, sorted, in the form above.
- **D-M3 (Q-M2). No dump.** A process dump (`createdump`, the test platform's hang-dump extension) would name the managed stack. It is NOT in this lane: a dump holds the process's memory, the extension is a new package (no package changes here), and an uploaded dump is a new artifact surface. FOR TUESDAY.

## THE OWNED PATHS (closed list; property first)
**The property:** `git diff --name-status <BASE>..HEAD` lists exactly these 9 paths; no file is deleted or renamed; no project file and no lock file changes. (`S` = `src/Datasec.Suite.Server`, `T` = `tests/Datasec.Suite.Server.Tests`.)

| Path | A/M | What |
|---|---|---|
| `S/ServerHost.cs` | M | D-L1 only (the one hunk at BASE `:95` to `:98`) |
| `T/HostRig.cs` | M | D-L2, D-L3 |
| `T/CompositionRig.cs` | M | D-L3, D-L4 |
| `T/AgentRig.cs`, `T/SignInFakes.cs`, `T/PanelFakes.cs` | M | D-L3 only: ONE added line each |
| `T/CellWatch.cs` | M | D-L5 `ProcCensus` and `CellWatch.Census`; D-M1, D-M2 |
| `T/CellWatchTests.cs` | M | K03, K04, K05 added; K01 and K02 unchanged |
| `T/HostCensusTests.cs` | A | D-L5 probe; HC01, HC02, HC03; the census collection |

**THE PARTITION (Q-P1, for Tuesday at the stamp):** lane B (N7b, kit X162) owns `src/Datasec.Suite.Server/**` and the Server cells EXCEPT the files above. Lane B is likely to need `S/ServerHost.cs` (a real scan starter is registered there) and `T/PanelFakes.cs` (the panel rig). BASE blobs of the 8 changed paths are in `<d>/owned_blobs_7c4dede5.txt` (MEASURED). Default: this lane lands FIRST (it is small) and lane B's BASE is this lane's landing; if Tuesday stamps lane B to run beside this one on those two files, this lane drops its `T/PanelFakes.cs` and `T/SignInFakes.cs` lines and HC02's rows `panel` and `signin` (bracketed numbers below), and `S/ServerHost.cs` stays a STOP-question between the two seats.

**NOT yours:** every other path, including the landed cell files `HostCellTests.cs`, `CompositionCellTests.cs`, `SignInCellTests.cs`, `AgentRouteCellTests.cs`, `PanelCellTests.cs`, `CellBoundTests.cs`, `GlobalUsings.cs` and the csproj. A need to change one is a STOP. Proven at Step 6 by `git diff --cached --name-status <BASE>`.

## FACTS (MEASURED by the drafter unless marked; re-print each at Step 2)
1. **BASE.** `7c4dede5...`, tree `ab5b78ce...`, 947 blobs (`git/trees?recursive=1`, not truncated). The two Server folders hold 38 blobs; the 8 changed paths' blob ids are in `<d>/owned_blobs_7c4dede5.txt`; your Step-1 `git ls-tree` of those 8 paths must equal it. `matching-refs/heads/b2383` 0 rows (04:57:29 AEDT).
2. **BASE's hosted numbers** (RELAYED, Tuesday's `fleet/state/s353/main_7c4dede5/hosted3.out`, `HOSTED 7c4dede5...: PASS`): `--total 3746 --rules 947 --skipped-linux 4 --skipped-windows 21 --unit 121 --floor 121 --guard-linux 34 --guard-windows 35`.
3. **The cell census at BASE** (`facts.py`): Server.Tests has 14 `.cs` files, Fact 67, Theory 30, InlineData 131, MemberData 0, so 198 cases (X160's executable printed `Total: 198` on the same cells, RELAYED).
4. **Pointers at BASE** (`<d>/facts.out`): `S/ServerHost.cs:39` `WebApplication.CreateBuilder(args)`, `:75` `SuiteHostOptions.Read`, `:92` `replace?.Invoke`, `:94` `builder.Build()`, `:97` `StoreCertificate.Load(`; `T/HostRig.cs:81` `StartAsync(`, `:131` the start's `BoundedAsync(`, `:143` the rig's construction; `T/CompositionRig.cs:137` its `ServerHost.Build`; `T/HostCellTests.cs:427` H18's never-ending start; the five `Assert.Throws<SuiteHostException>` lines of `T/CompositionCellTests.cs` at `:58`, `:69`, `:84`, `:98`, `:211`; `T/CellWatch.cs:38` `Enter(`, `:88` `LineOf(`, `:199` its one `Console.Out.WriteLine`. Re-print them by `grep -n -F`; a moved line is followed and named.
5. **The refusal classes** (`facts.py`, DERIVED from the throw sites): `SuiteHostOptions.cs` throws `InvalidOptions` and `TlsTwoSources`; `StoreCertificate.cs` throws every `Tls*` kind. Shapes `twosources`, `nohost`, `iphost`, `halfsecret` refuse in `Read`; the other 12 in `Load`. Per run: **24** refusals after `builder.Build()`, **8** before it.
6. **Framework strings** (byte search of the 10.0.15 runtime packs under `<project>/.tools/nuget-packages/`, python3 -I; the hosted SDK 10.0.404's runtime is the same major, its patch UNMEASURED): `hostBuilder:reloadConfigOnChange` in `Microsoft.Extensions.Hosting.dll` and `Microsoft.AspNetCore.dll`; `Console logger queue processing thread` in `Microsoft.Extensions.Logging.Console.dll`; `.NET File Watcher`, `/proc/sys/fs/inotify/max_user_instances`, `/proc/sys/fs/inotify/max_user_watches` and `IOException_INotifyInstanceUserLimitExceeded` in `System.IO.FileSystem.Watcher.dll`; `CertificatePathWatcher` and `Kestrel Timer` in `Microsoft.AspNetCore.Server.Kestrel.Core.dll`.
7. **The hosted record** (`grep -c -i` over the job logs): `job142034191539.log` (gate B2382 copy) holds 1 `CELL-WATCH` line (log line 517) and 30 `Running tests from` lines; Tuesday's main `7c4dede5` linux log holds 0 `CELL-WATCH` lines.
8. **A passing assembly prints no diagnostic message into the hosted log:** `ANYOF PLACES` (a landed `SendDiagnosticMessage` of the Contracts tests) is on 0 lines of the main `7c4dede5` linux log, against 30 `Running tests from` lines. So a census line of a green run is NOT visible in a hosted job log; only HC03's verdict is (Part H).
9. **New tokens at BASE** (`grep` over all of `tests/`, `build/`, `.github/` and `S/`, `<d>/facts.out`): `HostCensus`, `HOST-CENSUS`, `reloadConfigOnChange`, `LiveProbe`, `FdClass`, `SyscallName`, `thread-self`, `wchan`, `inotify`, `x161`, `b2383` are each on 0 lines. Controls: `CellWatch` 27, `ServerHost.Build` 9. Precedents in landed code: `DisableParallelization` 1 line (`tests/Datasec.Suite.Secrets.Tests/InventoryTests.cs:1146`, a collection that runs alone, Unix-only with "on Windows it asserts that and returns"), `Assert.Skip` 1 line (Secrets).
10. xunit.v3 resolved `4.0.3` (Server.Tests lock file). Whether a `DisableParallelization` collection runs AFTER all parallel ones in 4.0.3 is UNMEASURED; HC03 does not depend on it (it measures deltas while running alone).
11. **The landed cells that pin what this lane changes** (DERIVED by reading; the census was over ALL of `tests/`):
    - **B01** pins every new cell to `Timeout = HostRig.CellTimeoutMilliseconds`.
    - **W02 to W05 and W11** pin each refusal's kind, setting and message: D-L1 rethrows the same exception.
    - **H18** pins the start timeout's message and a control host: D-L2 rethrows unchanged.
    - **K01, K02** pin the line's head (`StartsWith`), unchanged; the new fields are appended.
    - **S23** (`SignInCellTests.cs:734` to `:736`) passes `--Logging:...` arguments through `extra`; D-L3's argument is another key and does not change it.
    - **No landed cell reads a configuration provider's `ReloadOnChange`, `/proc`, or `Console.Out`.**

## THE HANG (by reading; DERIVED unless marked)
- **Where H11 stood:** `HostRig.BoundedAsync` (`T/HostRig.cs:241`) opens `step start` (sync) around `step(cancel.Token)`. H11 passes no `beforeStart`, so the stretch is the synchronous prefix of `app.StartAsync(token)` up to its first incomplete await: the host lifetime's start, the hosted services' starts in order, the server's endpoint load (the PEM certificate files of `--Kestrel:...:Certificate:Path`) and its binds.
- **What the line rules out (MEASURED by the line):** a starved pool (0 pending, 11 threads), a captured context (none). **What it does not tell:** the line's thread states are for the PROCESS; the stuck thread is one of the 76 sleepers, not named. Hence D-M1/D-M2: the next line names that thread's `wchan`, syscall and descriptor kind. A `futex` names a managed lock or event; a `write` on a `pipe` names a blocked stdout; `read` or `poll` on `inotify` names a watcher; `epoll`/`socket` names the network. Each points at different code; none is assumed here.
- **The leak is a precondition, not a cause:** the 25 leaked hosts are DERIVED from code and are a defect in their own right (threads and watchers that outlive their cells, in a process that 30 test assemblies share a runner with). That they make a start block is UNMEASURED; FACTS 6 says an exhausted inotify limit throws.

## THE NEW CELLS (each `[Fact(Timeout = HostRig.CellTimeoutMilliseconds)]` or `[Theory(Timeout = HostRig.CellTimeoutMilliseconds)]`)
The HC cells use only test-side seams (D-L2's `also`, D-L4's `Also`, D-L5), so they compile against BASE's product code (the red-first run).

| Cell | Arrangement | Must assert | At BASE (PREDICTED) |
|---|---|---|---|
| HC01 `[Theory]` rows `storerefusal`, `starttimeout`, `disposed` (`T/HostCensusTests.cs`) | a new `LiveHostProbe`. `storerefusal`: a `CompositionRig` whose store holds a good certificate named `other.example.test` (`MakeCertificate`), `Also = probe.Register`, `Build(StoreTlsArgs())` refused `TlsNameMismatch`, then the rig disposed. `starttimeout`: `HostRig.StartAsync(beforeStart: never, stepBound: 1 s, also: probe.Register)` throws `TimeoutException`. `disposed` (the control): `HostRig.StartAsync(also: probe.Register)`, then the rig disposed | every row: `probe.Created` 1 (the host was built); `probe.Live` 0 | `storerefusal` RED (`Live` 1); `starttimeout` RED (`Live` 1); `disposed` GREEN (pin: the probe reads a disposed host as 0) |
| HC02 `[Theory]` rows `host`, `agent`, `signin`, `panel`, `composition` | start that rig with its defaults (`composition`: `FileTlsArgs(Good())`); read the host's `IConfiguration` as `IConfigurationRoot` | its `Providers.OfType<FileConfigurationProvider>()` is not empty (the control); none has `Source.ReloadOnChange` true | all 5 RED |
| HC03 `[Fact]` in `[Collection(HostCensusCollection.Name)]`, `[CollectionDefinition(..., DisableParallelization = true)]`, name `"host-census-alone"` | (1) Linux only: `ProcCensus.Read()` and `Census("before | ...")`. (2) Linux controls: a `LoggerFactory.Create(b => b.AddConsole())` with one logger made raises `ConsoleLoggers` by 1 (polled at most 5 s, every 100 ms), and after its disposal returns; a `FileSystemWatcher` on a fresh temp folder with `EnableRaisingEvents = true` raises `FileWatchers` or `InotifyFds`; after its disposal the reading is taken as the baseline. (3) One probe; 10 refused builds as `storerefusal`; 2 timed-out starts as `starttimeout`. (4) Linux: poll at most 5 s until the reading equals the baseline; `Census("after | ... | probe created <n> live <n>")` | `probe.Created` 12 and `probe.Live` 0 (every OS); Linux: each of the three counts equals the baseline, and both controls moved | RED (`Live` 12; Linux `ConsoleLoggers` +12, the other two UNMEASURED) |
| K03 `[Theory]` rows `pipe:[4242]`→`pipe`, `socket:[77]`→`socket`, `anon_inode:inotify`→`inotify`, `anon_inode:[eventpoll]`→`eventpoll`, `/tmp/server-tests-a/server-key.pem`→`file` (`T/CellWatchTests.cs`) | `ProcCensus.FdClass(text)` | equals the kind; the result never contains the input's `/` text | new (test infrastructure) |
| K04 `[Theory]` rows (X64, 202)→`futex`, (Arm64, 98)→`futex`, (X64, 1)→`write`, (Arm64, 64)→`write`, (X64, 0)→`read`, (X64, 999)→`nr 999` | `ProcCensus.SyscallName(arch, nr)` | equals | new |
| K05 `[Fact]` | a table over a fake clock and a list sink; a dedicated thread enters a sync phase and blocks in `Monitor.Wait`; the clock moves 45 s; `Poll` | Linux: the line holds `| thread ` and a number, `syscall futex`, `fd none`, `| inotify `, `| waits `; elsewhere it holds `| thread not read`. The thread is released and joined | new |

**Counts (PREDICTED, DERIVED; [with Q-P1 dropping panel and signin]):** HC01 3 + HC02 5 [3] + HC03 1 + K03 5 + K04 6 + K05 1 = **21 new cases** [19]. Server.Tests: files 14 → 15; Fact 67 → 69 (HC03, K05); Theory 30 → 34; InlineData 131 → 150 [148]; the executable `Total: 219` [217]. **No landed cell line changes** (check 5).

## THE MUTANTS (FROZEN; ONE edit each over your green code, in `<lane>/gate/mutants_x161.json` in `mutants_c3.py`'s form, written BEFORE the green run of Step 4)
| Name | Behaviour broken | Expected red (at least) |
|---|---|---|
| `mLoadNoDispose` | D-L1's `((IDisposable)app).Dispose();` removed | `HostCensusTests.HC01` |
| `mStartNoDispose` | D-L2's disposal line removed (the `throw;` kept) | `HostCensusTests.HC01` |
| `mReloadHost` | D-L3's line in `T/HostRig.cs` removed | `HostCensusTests.HC02` |
| `mReloadAgent` | the same in `T/AgentRig.cs` | `HostCensusTests.HC02` |
| `mReloadSignIn` | the same in `T/SignInFakes.cs` | `HostCensusTests.HC02` |
| `mReloadPanel` | the same in `T/PanelFakes.cs` | `HostCensusTests.HC02` |
| `mReloadComposition` | the same in `T/CompositionRig.cs` | `HostCensusTests.HC02` |
| `mFdClassLeaks` | `FdClass` returns its input | `CellWatchTests.K03` |
| `mSyscallUnnamed` | `SyscallName` returns `nr N` for every number | `CellWatchTests.K04` |

ONE suite (`Datasec.Suite.Server.Tests`), prefix `""` (rows edit `S/` and `T/`; X160 DEVIATIONS 3 did the same, RELAYED). Its cell list: HC01, HC02, HC03, K01 to K05. `mLoadNoDispose` and `mStartNoDispose` also turn HC03 red on every OS (its probe), which lies inside the list. The run's last line must read `MUTANTS: 9 of 9 MATCH, 9 of 9 undone equal` [7 of 7 with Q-P1 dropping panel and signin]. A row that cannot be ONE edit is `STOPPED: NEEDS TUESDAY <name>`. **Not a mutant (NEVER RUN, named):** a `ProcCensus` or tid reader that reads nothing; K05's and HC03's Linux arms are caught only on Linux, and the mutants run on macOS.

## THE REQUIRED SECTION (properties; at least these shapes)
- **P1:** no host built by a test outlives its cell, on a refused build (HC01 `storerefusal`) or a failed start (HC01 `starttimeout`).
- **P2:** no test host watches a configuration file (HC02).
- **P3:** on Linux, the refused and timed-out paths leave no console-logger thread, file-watcher thread or inotify descriptor (HC03).
- **P4:** no value reaches the CELL-WATCH or HOST-CENSUS line: counts, kernel symbol names, syscall names, descriptor KINDS and thread names only (K03 `file` row; by reading `LineOf` and `Census`).
- **P5:** every refusal still leaves `Build` with its kind, setting and message (W02 to W05, W11 unchanged and green).
- **P6:** the bounds hold (B01; H18 unchanged).

**OUTSIDE THE FRAME (name each in STATUS by reading; no cell):**
- (i) WHICH line blocks a hosted start: the widened line names it on the next recurrence;
- (ii) a `SuiteHostOptions.Read` refusal leaves an unbuilt builder (no thread; with D-L3 no watcher) to the collector;
- (iii) a failed start in `AgentRig`, `SignInRig` or `PanelRig` (no landed cell fails one) still leaks its host;
- (iv) the hosted runner's inotify limits (printed by the widened line only when a stall recurs).

## THE CONTROLS
- **Red first:** onto BASE copy ONLY `T/HostCensusTests.cs`, the `ProcCensus`/`Census` additions of `T/CellWatch.cs`, D-L2's `also` parameter (no disposal), D-L4's `Also` (no D-L3 line, no D-L1). Build, run the Server executable whole. Print each new row against the "At BASE" column.
  - A row PREDICTED RED that is GREEN, or PREDICTED GREEN that is red: `STOPPED: NEEDS TUESDAY <cell> <row> <colour> before the code`.
  - HC02's control (a file provider exists) failing at BASE is the same STOP (the cell is blind).
- **Green (PREDICTED):** the Server executable `Failed: 0`; the whole solution `failed: 0`.
- **A red of a landed cell is a STOP.** So is a red whose cause is a FROZEN name or a status, or a .NET or xunit behaviour this kit assumed, named UNMEASURED or PREDICTED above (`STOPPED: NEEDS TUESDAY <cell> <message>`). In particular: HC02 still red after D-L3 (the command-line key not honoured); H18's message changed by D-L2; an HC03 control that does not move.
- **Selectors: NONE** for the green proof, the mutants and Step 5L's containers: each runs the executable whole.

## THE TOOLS
`<src>` holds the same six files kits X152 and X160 used (MEASURED again by the drafter, `shasum -a 256`):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28  heavy.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
```
A difference is a STOP. **NEVER RUN by this drafter:** all six tools, and the Step-6 checks script you write. Every command below is written in the form its tool's header names.

## THE WORK
0. **Step 0:** STATUS at `<project>/1_Project_Definition/Briefs/2026-12-01_B2383A_X161_STATUS.md`.
   - FIRST line `PROGRESS B2383-X161: PENDING`, within 5 minutes. The REFUSE checks come first.
   - Copy the kit into `Briefs/` (`cp -n`, `cmp`, sha256, 0 unfilled slots). Print `date`, `LC_ALL=C uptime` and `df -g`.
   - Target READY = Step 0 + 300 minutes; push by + 270; HARD STOP = S7.
   - The LAST line is a `WORKING:` line, updated after each step.
1. **Setup:** kit X160's Step 1 token for token with these names, except: no branch fetch; `git -C '<clone>' switch -c b2383/x161-server-tests-host-census 7c4dede56c0d47f1786b0612f2667647c15cee08`; `rev-parse HEAD` must print BASE and `HEAD^{tree}` `ab5b78ce7536a0bb387b28ed816f04df0ee9f625`; the 8 paths' `git ls-tree` must equal `<d>/owned_blobs_7c4dede5.txt`; BASE's hosted run read by `hosted3.py` in its header's form with FACTS 2's numbers must end `PASS`; then BASE's restore (`CI=true`), build and the Server executable `Total:` (PREDICTED 198); then `predictions.txt`.
2. **READ WHAT YOU BUILD ON** (READ WHOLE item 6). Re-print FACTS 3 to 5 and 9. Write `<lane>/scratch/reading.md`, with the per-class table: for each Server cell class, hosts built, hosts disposed, hosts leaked (by reading; the drafter's: Composition 32 refused builds, 24 built-and-leaked; Host 1 leaked (H18); Agent, SignIn, Panel 0). Where the source differs from this kit, follow the source and say so under DEVIATIONS.
3. **RED FIRST** (THE CONTROLS), then THE CODE: D-L1 to D-L5, then D-M1 and D-M2. HEAVY, one job at a time. Write `cells.txt`.
4. **GREEN, then the mutants:** the Server executable `Failed: 0` (`Total: 219` [217]); the whole solution `failed: 0` (`TIMEOUT=1800`); **a Server cell at its 120 s bound in any local run: record its CELL-WATCH lines verbatim and STOP** (`STOPPED: NEEDS TUESDAY Server.Tests hang <cell>`); the rows file and its sha256; `--list` must read `LIST: 9 mutants, 1 suites, <n> cells`; the run must end as THE MUTANTS says; then the build and the executable again.
5. **THE CHAIN** (kit X160 Step 5): the locked restore, the build, the tests, both publishes, both `GUARD:` lines (PREDICTED 34 and 35, no file-list difference against BASE's publish), `unittest` (`Ran 121`), `repo_rules.py` (PREDICTED `RULES: clean (948 files)`).
   - **5L. The Linux census (HEAVY; after Step 5; kit X160 Step 5S's container form: the same image digest, `--pull never --network none --cpus 2 --rm --user 1001:1001`, the package cache read-only, an outer `timeout` of 15 minutes; one container at a time):**
     - (A) a copy of the red-first tree (`<lane>/census-base`, `cp -R`, never inside `<clone>`): the Server executable whole, ONCE.
     - (B) a copy of the green tree (`<lane>/census-head`): the same, ONCE.
     - For each: `Total`/`Failed`, every `HOST-CENSUS:` line verbatim, every red cell. **PREDICTED:** (A) HC01 two rows, HC02 five rows and HC03 red, HC03's `before` line showing the leaks of the cells that ran before it (UNMEASURED: its numbers; if the alone-collection runs last, about 25 console loggers); (B) `Failed: 0` and the two lines with equal counts. A different colour is `STOPPED: NEEDS TUESDAY 5L <A|B> <cell>`.
6. **CHECKS** (your `python3 -I` script, each with a planted control that must FIRE):
   - (1) the property: exactly THE OWNED PATHS' 9 rows [7 with Q-P1 dropping panel and signin], M or A;
   - (2) no project or lock file; (3) no `.github/`, `build/`, library or contracts path;
   - (4) `S/ServerHost.cs`: `git diff -U0` holds ONE hunk, inside BASE `:95` to `:98`;
   - (5) no landed test line changed: every landed `T/` file shows only added lines, but for `T/HostRig.cs`, whose removed lines are exactly BASE `:81` (the signature gains `also`) and `:131` to `:142` (re-indented inside D-L2's `try`), and `T/CompositionRig.cs`, whose one removed line is BASE `:137` (D-L4's call added to its lambda);
   - (6) every FROZEN name by `grep -n -F`;
   - (7) `--hostBuilder:reloadConfigOnChange=false` on exactly 5 lines of `T/` [3];
   - (8) `Console.Out` only in `T/CellWatch.cs`; no `ILogger` call, `Log` call or `Console.Write` in the added `S/` lines;
   - (9) `B2[0-9]{3}` and `X1[0-9]{2}` 0 over the added lines and the message (controls `_B2383_` and `_X161_`);
   - (10) no host but `example.test` and `127.0.0.1`;
   - (11) no `createdump`, `hangdump`, `sysctl` or `privileged` on an added line.

   Then gitleaks and `words.py` (`WORDS: clean (2 files)`).
7. **Commit, push, hosted** (kit X160 Step 7, with its names):
   - ONE commit; subject at most 300 characters starting `OXPd Server tests:`; body the one attribution line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`;
   - `merge-base --is-ancestor 7c4dede5 HEAD` rc 0; push by sha to `refs/heads/b2383/x161-server-tests-host-census` (no force); read back `compare/7c4dede5...<head>`: ahead 1, behind 0;
   - `hosted3.py` in its header's form with `--wait` and PREDICTIONS' branch numbers; last line `HOSTED <sha40>: PASS`;
   - **a red job is `STOPPED: NEEDS TUESDAY`; never re-run.** A linux red at a Server cell's 120 s bound: copy the job's `CELL-WATCH` lines (now with `thread`, `syscall`, `fd`, `inotify`, `waits`) into STATUS first. **That is the measurement this lane exists for: a red there is a finding to record whole, then a STOP.**
   - **Part H (the hosted reading, MEASURED by you):** in the head's linux log, count `CELL-WATCH`, `HOST-CENSUS` and `failed (canceled)` lines (each `grep -c -i` with the positive control `Running tests from` at 30); state HC03 GREEN on hosted linux (from `failed: 0` and the total).
8. **Context band and handover:** kit X160 Step 8, with `B2383-X161`.
9. **STATUS sections:** Step 0 | Q AS STAMPED | Toolchain | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS | PREDICTIONS | THE READING | RED FIRST | THE CODE | GREEN | THE MUTANTS | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | THE LINUX CENSUS | CHECKS | COMMIT AND PUSH | HOSTED RUN | PART H | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish:** `READY B2383-X161: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2383-X161: next <step> | done <steps>`.

**PRIOR-WORK CHECK (Step 1):** `matching-refs/heads/b2383` 0 rows; `git grep -c -F 'HostCensus' HEAD -- src tests` finds nothing, rc 1 (control: `CellWatch` at least 1); no open pull request from a `b2383` branch.

## PREDICTIONS (write into `predictions.txt` at Step 1; all PREDICTED; [with Q-P1 dropping panel and signin])
| Tree | total (both legs) | skipped L/W | rules | unit/floor | guards L/W | Server executable |
|---|---|---|---|---|---|---|
| your branch head (on BASE 7c4dede5), the push run | **3767** [3765] | 4 / 21 | **948** | 121 / 121 | 34 / 35 | 219 [217] |

`failed: 0` everywhere; `MUTANTS: 9 of 9` [7 of 7]; `HOSTED <sha40>: PASS`; Part H: `CELL-WATCH` 0, `failed (canceled)` 0, `HOST-CENSUS` 0 (a green assembly prints no standard output, FACTS 8).

## PART H (the hosted measurement across N runs; Tuesday's tally, never the seat's re-runs)
- **Per run, MEASURED from the linux job log:** HC03 green there is the precondition gone ON THE HOSTED RUNNER (refused and timed-out builds leave no console-logger thread, watcher thread or inotify descriptor); `failed (canceled)` and `CELL-WATCH` counts.
- **N:** the head's push run, the pull request's run, and then every linux leg of `main` until 10 runs have passed after the landing (the three reds so far fell in roughly that many runs: S12 on PR 99, S21 on PR 104, H11 on X160's push; RELAYED). Tuesday keeps the tally: run id, Server timeouts, CELL-WATCH lines.
- **If a stall recurs**, its line now names the stuck thread's `wchan`, syscall and descriptor kind: that, not this lane, is where the cause is read. **If none recurs in N runs**, the record reads: precondition removed, stall not seen in N runs, cause UNMEASURED.
- **Declined (named):** a Linux container with a lowered `fs.inotify.max_user_instances`. The limit is a kernel setting of the shared Docker VM, not of one container; setting it needs `--privileged` and changes every other container on the machine. And by FACTS 6 a reached limit throws, which the hosted record never showed.

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- The Server tests no longer leak the host of a refused build or of a start that fails or passes its bound; test hosts no longer watch configuration files.
- A host build refused at its TLS certificate now disposes the host it built.
- The Server tests' CELL-WATCH line names the stuck thread's kernel wait, syscall and descriptor kind, and the inotify limits.
- Owed: the hosted start-step stall's cause (UNMEASURED until a recurrence prints the widened line); the start-failure disposal of the Agent, SignIn and Panel rigs.

## FOR TUESDAY
- **Q-P1 (the partition with lane B):** above. **The G2 brief:** read `7c4dede5..<head>` whole and every red-first row. Ask: whether D-L1 changes any refusal's behaviour; whether D-L2 can mask a start's own exception; whether the widened line can carry a path or a value; whether HC03 can pass while a host leaks.
- **A workflow lane (not this one):** the linux test step could keep `--diagnostic-output-directory` as an artifact, or `grep` it for `HOST-CENSUS`, so a green run's census is readable (FACTS 8). And the linux leg alone runs with `--diagnostic --diagnostic-synchronous-write --xunit-diagnostics on --long-running 60` (`.github/workflows/ci.yml:49`, MEASURED) while the never-hung windows leg runs plain `dotnet test`: one more difference between the legs, UNMEASURED as a cause.
- **Q-M2 (a dump):** if the widened line names a `futex` (a managed wait), the managed stack is the next instrument: the test platform's hang-dump extension (a new package and an artifact) or `createdump` on the cell-watch thread. Both are a new surface (process memory in an artifact) and yours to rule.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is made)
- A stamp slot is unfilled (`/usr/bin/grep -c -E '_''_''_''_'` over the Step-0 copy must print 0), or the last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- `main` has moved past BASE and S2 names no new BASE; or `7c4dede5` is not reachable from the origin.
- A branch `b2383/*` exists.
- Any pane holding `OXPd2` but those S3 allows; more than one `Datasec/OXPd2-X161` pane; or a pane of a lane that owns any of THE OWNED PATHS.
- `.private` or `.permissions.push` is not `true`; dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing or a sha256 differs; less than 25 GiB is free; `heavy-slots` holds anything but `2` and a line feed.

## HEAVY
Kit X160's HEAVY section applies **token for token**, with `<lane>` and `'B2383 seat X161'`. One heavy job at a time through `<lane>/gate/heavy.py`; every restore carries `CI=true` (no lock file changes). Allow about 150 minutes of heavy work: Steps 1 (4 jobs), 3 (about 6), 4 (4 + 18 + 2), 5 (5) and 5L (2 containers, about 30 minutes).

## STANDING LINES
Kit X160's STANDING LINES apply, with: **no project or lock file changes**; `Console.Out` in `T/CellWatch.cs` only; one product hunk only (D-L1).

**No message to any human. No Jira. No tenant, printer or Azure. Never skip a failure. Never delete. Not run = NOT RUN. Source beats this kit for pointers and counts; a FROZEN name, a status, a cell's assertion or a mutant's expected red is never changed by you.**

## Questions with defaults (Tuesday answers at the stamp)
- **Q-L1:** D-L1, the product hunk (default yes). Alternative: none in test code; the host is never returned, so only `Build` can dispose it.
- **Q-L2:** D-L2 in `HostRig` only (default). Alternative: all four start paths. Cost: three more wraps no cell can turn red.
- **Q-L3:** D-L3 in all five rigs (default). Alternative: `HostRig` and `CompositionRig` only (the two that leak).
- **Q-M1:** widen the CELL-WATCH line (default yes). Alternative: none; the next recurrence names a phase but not a wait, again.
- **Q-M2:** no dump in this lane (default).
- **Q-P1:** this lane lands first; lane B's BASE is its landing (default).
- **Q9:** names: `X161`, `b2383-x161`, branch `b2383/x161-server-tests-host-census`, pane `Datasec/OXPd2-X161`; READY at Step 0 + 300; one G2 gate; Opus.

## Stamp
The unstamped copy reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 05:04 AEDT 2026-12-01 by Tuesday s354: the kit read whole (Read tool, 336 lines); re-printed at source (gh api -X GET raw at 7c4dede5): S/ServerHost.cs :94 builder.Build(), :95-:98 the if block with StoreCertificate.Load at :97; T/HostRig.cs :81 StartAsync signature, :106 the LogLevel Warning line, :131-:142 the start BoundedAsync; the LogLevel Warning line at T/AgentRig.cs:70, T/SignInFakes.cs:449, T/PanelFakes.cs:425, T/CompositionRig.cs:133; H18's message 'the host's start did not end within 1 s' (HostCellTests.cs :428); hosted3.py on BASE with FACTS 2's numbers run by Tuesday: 'HOSTED 7c4dede56c0d47f1786b0612f2667647c15cee08: PASS' (rc 0); the six <src> tool hashes equal THE TOOLS.
- (S2) BASE (`main` at the stamp; `7c4dede5` reachable; `matching-refs/heads/b2383`; open pull requests): main 7c4dede56c0d47f1786b0612f2667647c15cee08 (gh api commits/main, read by Tuesday 04:59:54 and unchanged at the hosted3 run 05:03:48); reachable (it is main); matching-refs/heads/b2383 0 rows at drafting (the seat re-reads); open pull requests 0.
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes allowed beside this one, lane B's among them and the files it owns; `<lane>` absent; `heavy-slots`): allowed beside this seat: Datasec/OXPd2-R368 (pane %955, an OXPd RECORDS seat writing CLARIFICATIONS, BACKLOG and history only, none of THE OWNED PATHS; its kit names OXPd2-X seats as allowed beside it). Lane B (N7b, kit X162) is NOT launched and will not be until this lane lands (Q-P1). <lane> .tools/b2383-x161 absent (ls); heavy-slots reads '2' and a line feed (od -c).
- (S4) Q-ANSWERS (Q-L1, Q-L2, Q-L3, Q-M1, Q-M2, Q-P1, Q9): Q-L1 yes (the D-L1 product hunk); Q-L2 HostRig only; Q-L3 all five rigs; Q-M1 yes (widen the line); Q-M2 no dump in this lane; Q-P1 this lane lands FIRST and lane B's BASE is its landing (so the 9-path, 21-case, 9-mutant figures stand, no bracketed variant); Q9 as written (X161, b2383-x161, branch b2383/x161-server-tests-host-census, pane Datasec/OXPd2-X161, READY at Step 0 + 300, one G2 gate, Opus). All Tuesday's calls as coordinator, none the product owner's.
- (S5) LAUNCH WINDOW: now.
- (S6) PORT BLOCK AND MODEL RECEIPT (none of its own; level opus; both variables inside the quotes): none of its own (rigs bind 127.0.0.1:0); model claude-opus-5-5 (models_latest.json), level opus; CLAUDE_CONFIG_DIR and BRIEF_SEAT_LEVEL inside the quotes as the kit's launch line.
- (S7) HARD STOP: 10:34 AEDT 2026-12-01 (printed by date -v+330M at the stamp).
- (S8) HEAVY-SHA (`<src>/heavy.py`; `df9add82...` MEASURED by the drafter): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 (re-hashed by Tuesday at the stamp: prefix df9add82469e matches).

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X161 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2383A_SEAT-X161_oxpd2-server-tests-hang-root-cause.md'"`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s354 at 05:04 (Read tool, whole kit)
