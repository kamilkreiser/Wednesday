# FOR RECORDS: gate B2362 (G2), the OXPd Server test cell bound at 79297736 (kit B2355, seat X151)

For the next OXPd records pass. Covers ONE landing (one squash, head-pinned to 79297736, of the pull request Tuesday
opens from `b2355/x151-server-cell-bound`, EXPECTED #97). Every number here was measured by gate B2362 (Opus,
read-only, scratch `fleet/state/s351/d2362/`, prints under `ev/`) unless marked RELAYED. Verdict: the first line of
`VERDICT.md`.

## The chain (facts)

- **Kit B2355 (drafter, stamped by Tuesday s351 20:45 AEDT):** xunit's own `Timeout` on every cell of
  `Datasec.Suite.Server.Tests`, one constant (120 000 ms), one guard cell, one `NoWarn` for `xUnit1069`; seven paths
  by the frozen `apply2355.py` (sha256 2ae24806). Q1 a, Q2 a (120 s), Q3 a, Q4 a, Q5 a (RELAYED, S4).
- **X151:** branch `b2355/x151-server-cell-bound`, ONE commit `792977360960e0f496c2179923a6ee333ccadc01` (ONE parent
  main `b09ab9ef`, tree `e14371fb`), pushed once; ended `READY B2355-X151: 7929773...` (its STATUS last line).
- **Gate B2362 (G2, this):** the first line of VERDICT.md.

## What lands (one squash, head-pinned to 79297736)

- One commit on main `b09ab9ef` (behind 0); expected tree `e14371fb49c19a4394d1d6a730b3a34b0b1f3822` (905 files).
  7 paths, all under `tests/Datasec.Suite.Server.Tests/`: 64 attribute lines bound (Fact 46, Theory 18), `HostRig.cs`
  +9 (the constant, line 73), `CellBoundTests.cs` new (31 lines, B01), csproj +4 (`NoWarn` `xUnit1069` and its
  comment). Byte-equal to `apply2355.py`'s output on main's tree.
- Hosted on the branch (push run 46395058182): linux and windows `total: 3531` (main 3530 + B01), `failed: 0`; rules
  `RULES: clean (905 files)`, `Ran 121 tests`.

## FOR RECORDS (owed items 137 and 164: evidence to add, NO new item)

Add to owed item 164 (and cross-reference from 137), in the records pass's own words; the facts:

- **The four hosted hangs** of `Datasec.Suite.Server.Tests` (RELAYED from kit B2355's census, `d2355/ev/tally.txt`,
  re-read by this gate): all on `ubuntu-26.04 20261122.9.1`, all since 2026-11-29; 4 of the 79 hosted linux jobs
  started since 2026-11-29 00:00Z.
  1. job 141426790999 (pull request run, `338f49e8`, started 2026-11-29T17:15:42Z): silent, cancelled at the job bound
     (before the capture).
  2. job 141525478359 (push `main`, `fc6910ab`, 2026-11-29T22:49:54Z): silent, cancelled at the job bound (before the
     capture).
  3. job 141726604073 (pull request run, `daca6266`, 2026-11-30T08:36:00Z):
     `SignInCellTests.S22_a_user_read_holding_a_lone_surrogate_escape_closes_the_page_and_the_post_prompt_is_failed(shape: "upnlow")`
     elapsed 00:05:16; the cell began about 44.0 s after its assembly's `Starting:`.
  4. job 141742555981 (pull request run, `0354bc31`, 2026-11-30T09:09:07Z):
     `SignInCellTests.S12_a_1x_call_without_the_one_issued_credential_is_401_with_the_challenge_and_nothing_read(shape: "two")`
     elapsed 00:05:18; began about 42.0 s after `Starting:`. Its re-run (attempt 2, job 141748908042) was green.
  Each named hang sat beside a green linux job on the same head. The cause is UNMEASURED (no managed stack of a hung
  host exists; the hang has not reproduced locally).
- **What this landing changes about the next one:** every cell of that assembly now carries xunit's own `Timeout`
  (120 s), pinned by guard cell `CellBoundTests.B01`. Measured on planted cells in a Linux container: a cell blocked
  on a lock held forever (item 164's sample shape) and a cell awaiting forever reading no token each fail at 120 s
  with `Test execution timed out after 120000 milliseconds`, named, and the run goes on (`Total: 4, Failed: 2`); on
  the old tree the same plant printed nothing for 180 s (RELAYED, drafter's `r3-plant-base.log`, re-read). The next
  hosted hang inside a cell is therefore a red cell with its name and a `failed:` count, not a silent 480 s stop.
  It does NOT make the job green, and does not bound a hang outside any cell (discovery, process exit), which the
  step's capture (item 234) still covers. Three cells of the assembly are synchronous (`void`); no synchronous cell
  was made to hang, so their bound is UNMEASURED.
- Branch `b2355/x151-server-cell-bound`, head `792977360960e0f496c2179923a6ee333ccadc01`; not yet landed (the squash
  sha goes here after landing).

## Kit-text corrections (for Tuesday's later kits, not project records)

- Kit B2355's AFTER pin `b41a31e0ef61` for `CellBoundTests.cs` is the sha256 of the drafter's earlier 30-line draft
  (still in `d2355/_quarantine/ptree_v1`, `ptree_v2`, `rtree_v1`); the frozen tool writes `515758429396` (31 lines).
- Stamp S8's heavy-runner command needs `/bin/bash` (heavy.py refuses a non-absolute program other than dotnet or
  codeql, line 56) and `DOCKER_HOST=...` as the runner's K=V (it sets HOME to the lane's dotnet-home, line 399).
- `pr_checks_wait.sh` needs a pull request; a lane that opens none needs a branch-head waiter.

## NOT DEPLOYED

Test code only; nothing reaches any VM or service. No workflow, build, packaging or deploy file moves.

## Open after the landing

- The cause of the hang (owed item 164's next step: a dump and a reader, or the measurement kit of B2355's Q4, the
  configuration-reload lead): unchanged by this landing.
- The first hosted run that times out a cell at 120 s is the first named evidence under this bound: record it here.
