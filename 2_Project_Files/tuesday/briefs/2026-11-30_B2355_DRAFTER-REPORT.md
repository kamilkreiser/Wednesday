STARTABLE: YES (once stamped; it fixes the SHAPE, not the cause: (b) of the commission is NOT in the kit, no mechanism named)

DRAFTER REPORT B2355 (kit SEAT-X151, OXPd Server sign-in hosted hang), for Tuesday s351. Drafter: Opus, read-only toward the project. First `date` 20:23:17 AEDT, last 20:43:26 AEDT, 2026-11-30. Scratch `<d>` = /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2355/.

## Written
- Kit: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2355_SEAT-X151_oxpd2-server-signin-hang.md (136 lines, 9 stamp slots S1 to S8 and READ-WHOLE).
- Sidecar: the same path plus `.measured`; `stamp_check.py` printed `49 claims, 49 measured`, rc 0.
- Seat tools (READ and COPY only): `<d>/seat-tools/` (4 files: `apply2355.py`, `ctr2355.sh`, `inner_run.sh`, `PlantedHangTests.cs`; sha256 in `<d>/ev/seat-tools.sha256`). `ctr2355.sh` differs from the measured `<d>/scripts/ctr.sh` only by the lane argument, the mount and the container name (`<d>/ev/ctr-diff.txt`).

## Read first (whole)
B2310 diagnosis; owed items 137, 164 and 234 (BACKLOG); X148 STATUS; B2324 kit and drafter report. B2310's fix proposal (Q1 b: `[Fact(Timeout)]` on the Server cells, "a second, larger kit") is this kit's starting point; its measurements are relayed, not re-derived.

## The hang (MEASURED, gh api -X GET, programs in `<d>/scripts/`)
- 14 days: 325 ci runs, 327 linux jobs; success 320, failure 4, cancelled 2, in progress 1 (Tuesday's re-run, which then read `completed success` at 20:38:45). Not green: 4 Server.Tests hangs, 2 loud red cells elsewhere (Nov 22).
- Hangs by cell: 2 silent (before the capture: `338f49e8`, `fc6910ab`); `SignInCellTests.S22_...(shape: "upnlow")` 1 (job 141726604073, PR 96's first head `daca6266`, elapsed 00:05:16); `SignInCellTests.S12_...(shape: "two")` 1 (job 141742555981, `0354bc31`, 00:05:18). Commission correction: the S22 capture is the job on PR 96's first head, not a PR 95 run (PR 95 landed the capture).
- All 4 on `ubuntu-26.04 20261122.9.1`; 4 hung of 79 linux jobs started since 2026-11-29 00:00Z.
- Each hung cell began 44.0 s and 42.0 s after its assembly's `Starting:`; the green assembly runs 38 to 48 s (19 green jobs since S24/H19 landed). So the hung cell was among the last ones of its run.

## Mechanism: UNMEASURED
Shared by S12 "two" and S22: a host built by `ServerHost.Build` (`WebApplication.CreateBuilder`, `ServerHost.cs:36`), started under `HostRig.BoundedAsync`, and a fresh RSA key. Why a cell waits forever: `BoundedAsync` (`HostRig.cs:230`/`:231`) and `RawBound` (`:261`/`:262`) start their bound only after the step returns its task, so a SYNCHRONOUS block escapes both. Item 164's macOS samples show exactly that shape (a contended `Monitor` inside the reflection invoke of a test method), but the managed frames are unnamed. Lead (not measured): the configuration reload's file watcher. Showing it needs a managed stack of a hung host (dump plus reader), which the rules forbid a seat to download.

## Measured for the kit (Linux arm64 container, SDK by digest, --network none, Server.Tests only, classes filtered: no rig cell, no port)
- Build with the Timeout and no NoWarn: 64 `xUnit1069` errors, one per landed cell (they read the token through `Ct`). With the csproj `NoWarn`: 0 errors.
- B01 on BASE (`--red-base`): `[FAIL]`, `64 of 65 cells without the cell bound`. After: `Failed: 0`.
- Plant after (item-164 shape: lock held forever, plus an async hang): P01 and P02 each `Test execution timed out after 120000 milliseconds` at 120 s, `Failed: 2`, rc 1, no process left. The same plant on BASE: nothing printed after `Starting:`, `RUN rc 124 after 180 s`.
- Applied tree in a scratch git: `RULES: clean (904 files)`, `Ran 117 tests` `OK`. Main's hosted totals 3530 (linux and windows); after, PREDICTED 3531.

## Not measured / not run
- The whole Server.Tests project with rig cells (fence: ports); PREDICTED `Total: 115`. It is the seat's Step 5 under the wave lock.
- Any hosted run of the change; the windows leg; x64 locally.
- The cause. Also UNMEASURED: whether the cell bound fires during a real hosted hang (no starvation is DERIVED from the hosted long-running timer still firing each minute).

## Deviations from the commission
1. (b) not drafted: no mechanism, and no deterministic repro of the real hang (the plant reproduces its shape only). Q4 carries the reload-off lead as a later measurement kit.
2. The kit adds a 7th path (the csproj `NoWarn`), because the build measured it as required (Q3 b is the alternative).
3. Containers run by the drafter: 7 (`<d>/runs/`: 1 build only, 6 build-and-filtered-run, of which 2 earlier tries of r0 are kept as `.try1` (the runner refused `--filter-class`) and `.try2` (B01 red, before its message printed the count)), one at a time, load1 3.49 to 8.46 at their starts (each log's first line), 0 left (`docker ps -a --filter name=d2355`), no image pull, no host dotnet, no lock taken, no port outside the container. Commission allowed a single-project run with no lock and no host port; these bound none.

## Questions for Tuesday (defaults assumed in the kit)
Q1 a per-cell Timeout (STOP-CLASS); Q2 120 s (STOP-CLASS; alt 180 s); Q3 NoWarn in this csproj; Q4 reload-off lead NOT here; Q5 four filtered jobs plus one whole-project job, no whole-solution run (STOP-CLASS); Q6 commit message; Q7 X151 names, G2 gate (tests-only, model-routing row G2).

## For records (owed items 137/164, evidence, no new item)
On 2026-11-30 the capture named two hung Server cells, both in SignInCellTests (S22 "upnlow" job 141726604073; S12 "two" job 141742555981), each beside a green linux job on the same head; 4 of 79 hosted linux jobs since 2026-11-29 hung in that assembly, all on ubuntu-26.04 20261122.9.1; the hung cell started 42 to 44 s into the assembly. Cause UNMEASURED.

## Fences kept
`gh api -X GET` only (under the OXPd `GH_CONFIG_DIR`, never read); the source came as a tarball GET, not a clone. No re-run, no dispatch, no PR, no mail, no Jira, no board. Nothing read under `3_Access_Keys/` or `4_Credentials/`. OXPd read only (BACKLOG, STATUS, one `.tools` sample file, its read-only package cache mounted into containers). No cd, nothing deleted (two earlier trees moved to `<d>/_quarantine/`).
