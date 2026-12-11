STARTABLE: YES, lane LAB (kit B3120A, seat X494): the lab print command's send bound on a clock the cells drive (R07 ordered), V04's answering rows widened, BACKLOG 228 named as a limit; Lab project and Lab.Tests only by default; 0 path and 0 test-project overlap with X490, T1, C1, RG, ONB and PNL by program (3 planted controls fired); main fc48e96c measured

# B3120 drafter report: kit B3120A, seat X494, lane LAB (lab timing cells), Tuesday s569, Sat 2026-12-12 02:36-02:47 AEDT (clocks printed by date)

## Outputs
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3120A_SEAT-X494_oxpd-lab-timing-cells.md` (16850 B; Stamp slots and READ-WHOLE left `____`).
- Sidecar `...oxpd-lab-timing-cells.md.measured` (27 claim lines from `stamp_check.py --init`, all filled, plus 18 `x...` lines for the other factual claims).
- `stamp_check.py` LAUNCH mode: 27 claims, 27 measured, rc 0. STAMP mode (`STAMP_CHECK_REPO` = my tarball extract of fc48e96c): rc 0; read list 178525 B, over the cap, PASSES on (a) ranges (kit + whole reads 29016 B).

## What the lane is (default Q1 = b)
OWNED 6: `A` `tests/Datasec.Suite.Lab.Tests/ManualClock.cs` (a copy of the OXPd 1.x client tests' ManualClock/Waits); `M` `src/Datasec.Suite.Lab/Commands/Print/PrintCommand.cs` (internal constructor taking a TimeProvider, passed to `PrintJobSender`'s existing public clock argument), `.../Print/README.md` (one sentence), `tests/Datasec.Suite.Lab.Tests/Print/PrintTests.cs` (R07 on the manual clock, `--timeout-seconds 300`, advanced only after the stub recorded), `tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1WriteTests.cs` (V04 rows 401/403/500 at a 60 s bound; time-out row unchanged), `tests/Datasec.Suite.Lab.Tests/Oxpd1/LabPipe.cs` (the 228 limit). New cases 0 (PREDICTED). Proofs: red-first (R07 alone), mutant mSystemClock and a cell-side control, a scratch-only plant (15 s before the Oxpd1 stub records) with predicted red sets at BASE and head, and before/after timing of R07 and V04's four rows MEASURED by the seat (3 runs each, load printed), never predicted as fact.

## FOR TUESDAY
- **267 and 292's R07 half look DONE at main, records-side.** `PrintTests.cs:131` already counts with `stub.SeenAfterAsync(1, 30 s)` (PR 250, 9530e005; R12 by PR 257; dispose by PR 273). 267's close reads "until the count waits on the stub's own signal". The sweep B3117 said R07's count "still reads after a time bound". That was wrong at fc48e96c. A records seat should tick 267. 292's R07 half reads "a wait on the stub's own signal (a clock seam in the Lab command, a product change)": the wait is landed, and this lane adds the seam. 292's W11 half (Server.Tests) stays HELD.
- **Q1 is yours.** It decides whether V04's time-out row is ordered. That needs the OXPd 1.x client's `internal Clock` (`Oxpd1ClientOptions.cs:110`), visible today to `Datasec.Suite.Adapters.Oxpd1.Tests` only. Option (a) adds an `InternalsVisibleTo` for `Datasec.Suite.Lab` to the adapter's project file. That opens every adapter internal to the lab tool, rebuilds the Server (Server.Tests rebuilt only), and shares the source project Adapters.Oxpd1 with T1 (different files). It also adds 4 OWNED paths (10 total, sha256 `1c79a232...ef84`). The default is (b): Lab only, with the time-out row still sized (Limit L2). The kit carries (a) as a closed section.
- **Hosted totals if LAB lands first:** `--total` moves by 0 (no new case, PREDICTED). The rules' file count moves by +1 (ManualClock.cs). `--unit` and `--floor` move by 0. X490's stamped `--rules 1310` was 1308 + 2 at 16066f1a. Main fc48e96c's rules count is 1315, relayed from kit B3122A S2 and not measured by me. On that figure X490 reads 1317, or 1318 if LAB lands first. X490's main-moved rule re-reads both values from that main's push run anyway. T at fc48e96c is UNMEASURED by me: ci run 48814560579 was still in progress at 02:42:58.
- **This lane differs from the sweep's proposed OWNED.** It drops `Oxpd1Command.cs` and `Oxpd1/README.md` (they come back only under Q1 (a)), and it drops `PrintStub.cs` and `Oxpd1Stub.cs` (no change needed). It adds `ManualClock.cs`.
- Bundles 105, 154, 158 were read whole. They hold README and row texts of `oxpd1` and no timing point, so none was taken. They could make a later Lab text lane (`Oxpd1/README.md`, `LabFiles.cs`), which would then share Lab.Tests with this lane.

## DROPPED
- 267 as a code item (done-looking, above). 228's non-blocking release (Q2 (b)): the default is the limit the item itself offers.

## UNMEASURED or NOT RUN
- Every timing number in the kit is PREDICTED; the seat measures them before and after (Steps 2 and 6).
- That `PrintJobSender` arms its send bound before the request reaches the stub (`PrintJobSender.cs:476-479`) is a reader's derivation; red-first proves it.
- Red sets of red-first, mutants and the plant are PREDICTED. Nothing was compiled or run.
- I did not check which per-test duration report the xunit.v3 4.0.3 runner offers. The seat finds it with `--help` and names it.
- Hosted T and rules at fc48e96c: not read (run in progress).
- RG's paths for the partition come from sweep B3117: kit B3119A was not on disk when I checked at 02:42. ONB and PNL come from kits B3121A and B3122A.

## HOW (deviations named)
- Main by GET at 02:36:14: fc48e96ccb54ed68b75d74865a403fe4208135c8; open PRs 0; `heads/b3120a` 0, control `heads/b3050a` 1.
- Code read from a tarball of fc48e96c in my scratchpad, extracted with `tar` (not parsed in memory by `python3 -I` as the rules word it: a deviation, nothing executed from it). Anchor counts by `python3 -I`. BACKLOG read at the project root (sha256 1d53f7d0...7ef7d04e, 4239 lines).
- Partition by `partition.py` in my scratchpad.
- Writes: these three files only, plus scratch under `/private/tmp/claude-501/s/874197235935/scratchpad/b3120/`. A first `--init` sidecar was moved there (`measured.first-init`), not deleted. Nothing under `!CODING`, no git write, no Jira, no mail, no message.

DRAFT B3120: DONE
