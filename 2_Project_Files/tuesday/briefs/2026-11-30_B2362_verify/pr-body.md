## Why

Four hosted `linux` jobs in two days stopped at the test step's 480 s bound inside `Datasec.Suite.Server.Tests`, every
one on the runner image `ubuntu-26.04 20261122.9.1`. The capture added by pull request 95 named the two latest: a
`SignInCellTests` cell each (`S22_...(shape: "upnlow")` and `S12_...(shape: "two")`), still running after five
minutes, far past the cells' own bounds (60 s for a host step, 30 s for a raw call). Those bounds start their timer only
after the step returns its task, so a step that blocks its thread first is outside them, and the run sits silent until
the job's bound. Each hang sat beside a green `linux` job on the same head. What blocks, and on which lock, is not
known: it has not reproduced outside the hosted runners.

## What changed (7 files, all under `tests/Datasec.Suite.Server.Tests/`; 6 modified, 1 added)

- `HostRig.cs`: one constant, `internal const int CellTimeoutMilliseconds = 120_000;` (line 73), with a summary, after
  the existing `DefaultStepBound`.
- `AgentRouteCellTests.cs`, `CompositionCellTests.cs`, `HostCellTests.cs`, `SignInCellTests.cs`: each of the 64
  attribute lines `[Fact]` / `[Theory]` (10, 11, 19 and 24 per file) becomes `[Fact(Timeout =
  HostRig.CellTimeoutMilliseconds)]` / `[Theory(Timeout = HostRig.CellTimeoutMilliseconds)]`. No other line of these
  files moves.
- `CellBoundTests.cs` (new, 31 lines): one cell, `B01_every_cell_of_this_assembly_carries_the_cell_bound`. It reads
  every method of the assembly that carries `FactAttribute` or a subclass of it (`Theory` included) and fails naming
  each cell whose `Timeout` is not the constant. A control inside it requires the reading to find B01 itself and more
  than one cell.
- `Datasec.Suite.Server.Tests.csproj`: `<NoWarn>$(NoWarn);xUnit1069</NoWarn>`, with a comment. Without it the build of
  this project fails with 64 `xUnit1069` errors ("has a Timeout but does not reference
  TestContext.Current.CancellationToken"): the cells read the token through their class's `Ct` property, which the
  analyzer does not follow. The line names that one rule, in this one project.

xunit ends a cell at its `Timeout` whether or not the cell reads the token (measured on a planted cell that reads no
token). The bound is 120 s: above the longest bounded path a red cell takes today and above the whole green assembly
(42 to 52 s on the hosted runners), and under the step's 480 s.

## What proves it

All in a Linux container with no network, this project only:

- On the tree before this change, with only the guard cell added: B01 fails, `64 of 65 cells without the cell bound`,
  naming every cell. With the change: B01 passes.
- One attribute put back to a bare `[Fact]`: B01 fails, `1 of 65 cells without the cell bound`, naming that cell.
- A planted cell whose synchronous start waits on a lock another thread holds forever, and a planted cell awaiting
  forever reading no token, each fail with `Test execution timed out after 120000 milliseconds` at 120 s; a control
  cell and B01 pass; the run ends and reports (`Total: 4, Failed: 2`). On the tree before the change the same plant
  printed nothing after `Starting:` for 180 s. The plant is not in this change.
- The whole project, every cell including those that start a host: `Total: 115, Errors: 0, Failed: 0` in 37 s.
- `build/tests`: `Ran 121 tests`, `OK`; `RULES: clean (905 files)`.
- The branch's push run: `linux` and `windows` `total: 3531` (main's 3530 plus B01), `failed: 0`; the linux test step
  `dotnet test rc 0, bound 480 s; ... long-running reports 0`; `rules` and `secret-scan` green.

## Named limits

- This bounds the shape of the hang; it does not fix its cause, which is not known. A cell that hangs is now a red cell
  with its name at 120 s, and the job is still red: a pull request hit by it still needs a re-run.
- A hang outside any cell (discovery, the end of the process) is not bounded by this; the step's 480 s bound and its
  capture still cover it.
- The plant reproduces the shape of a blocked cell, not the hosted hang itself. The plant's cells are async; three
  cells of the project are synchronous (`void`) and carry the bound too, but no synchronous cell was made to hang.
- A blocked cell keeps whatever it holds; a later cell that needs the same lock would also be red at 120 s each.

## Deploying

Nothing is deployed by merging. The repository's only workflow is `.github/workflows/ci.yml` (252 lines at the head,
unchanged by this pull request): it runs on `push` to `main` and `b[0-9]*/**`, on `pull_request` and by hand (lines 3
to 9), with `contents: read` (lines 11 and 12); its jobs build and test (`linux`, line 24; `windows`, line 85), scan
for secrets (`secret-scan`, line 114) and run the repository rules and their tests (`rules`, line 231). No line of it
names Azure, Bicep or a deployment. This change touches only test code.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
