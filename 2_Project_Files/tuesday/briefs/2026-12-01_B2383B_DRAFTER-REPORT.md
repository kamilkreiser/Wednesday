STARTABLE: YES
(at the stamp, on two conditions: Tuesday answers Q-N1, or names who does, because it is the first time the host would hold a device admin credential; and Tuesday orders this lane against lane A, since both will list `T/` paths.)

# B2383 lane B drafter report: kit X162 (OXPd N7b, with gate B2382 F1 and F2 first)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2383B_SEAT-X162_oxpd2-n7b-print-device-scan-session.md` (331 lines). Sidecar `.measured`: `stamp_check: 134 claims, 134 measured, 0 not measured`. That is the drafter's run of `tuesday/tools/stamp_check.py`; 57 of the 134 lines say "prose name or design word", the rest name an instrument. Unfilled stamp slots: 9 (S1 to S8 and the last line), as the form has them. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2383B/`. Clocks: first `date` 04:45:37 AEDT, writing 04:52:33, report 04:59.

## What the kit freezes (summary)
- **Part F, gate B2382 F1:**
  - `EndSession` drops the panel session first.
  - `TryOpen` checks `IsLive` under the `PanelScans` lock and returns `Ended`, which answers 403.
  - After a start, the route checks that the scan is still open; if not, it answers 403.
  - Lock order: `PanelScans` → `PanelSessions` only.
  - Cells N01 and N02 (4 rows) are RED at BASE (PREDICTED).
- **Part F, gate B2382 F2:** `Tidy` runs first on every panel page and on the receiver. It prunes scans past the window and orphans whose session was idle-swept. Cell N03 (2 rows) is RED at BASE (PREDICTED).
- **Part F, gate B2382 F3:** a README line only. This follows the gate's own "none needed now".
- **Part N:**
  - D-N1: the device table, in configuration `Suite:Devices:<i>:*`, with the admin password held in the secret store BY NAME.
  - D-N2: `Oxpd1PanelScanStarter`, which makes 3 admin calls through `Oxpd1ScanCaller`.
  - D-N3: print through `IPanelPrinter` / `IppPanelPrinter`, after `MyDriveFiles.DownloadAsync`.
  - D-N4: `EndUserSession` is EXCLUDED. No library caller exists: it appears in 1 file under `src/`, the Server README (MEASURED; control: 3 files under `contracts/`). The default is to owe it to an Adapters.Oxpd1 lane (Q-N4).
- **Counts:**
  - 29 new cases: 10 cells, Fact 3, Theory 7, InlineData 26. Printed by a `python3 -I` count over the kit's tables.
  - 15 mutants, printed by the same count.
  - Landed cells changed: H12, P13, P20, P22.
  - 2 `ProjectReference` lines and 2 lock files.
- **PREDICTED (DERIVED):** total 3775, rules 954, guards 38/39.

## Every BASE-dependent fact the stamp must re-measure
- BASE = main `7c4dede56c0d47f1786b0612f2667647c15cee08`, tree `ab5b78ce...`, 947 files, 38 owned blobs (`<d>/owned_blobs_7c4dede5.txt`). Read at 04:45:37 and 04:52:06: 0 open PRs, `heads/b2383` 0.
- BASE hosted numbers (RELAYED from `fleet/state/s353/main_7c4dede5/hosted3.out`): total 3746, skipped 4/21, rules 947, guards 34/35, floor 121.
- Every `file:line` pointer is in `<d>/facts.out` (MISSING 0). The ones the code moves: `PanelRoutes.cs` :317-320, :323, :333, :355, :506-516; `ScanRoutes.cs` :48, :57, :65, :308, :333; `ServerHost.cs` :80; README :7-10, :219, :224.
- Landed pins: `HostCellTests.cs:255` (H12) and `PanelCellTests.cs` :414/:419 (P13), :623/:628 (P20), :664 (P22), :169 (P04), :689-690 (P23).
- Census: 14 files, Fact 67, Theory 30, InlineData 131.
- Lock files: `datasec.suite.adapters.oxpd1` and `datasec.suite.jobs.transport` are on 0 lines of both locks, and `datasec.suite.logging` is on 2. That makes the guards 38/39 (DERIVED, not measured).

## Frozen sentences and their sources
- Plan B2356 `...NEXT-LANES.md:16` and `:93` (and `:79` for the owned paths).
- Kit X152 r1 `:357` ("Owed to N7b").
- Gate B2382 VERDICT F1, F2 and F3 (quoted).
- Commission B2383 lane B.

All are printed in the sidecar.

## Ran / NOT run
- **RAN:**
  - `gh api -X GET` reads (main, the open pulls, matching-refs, repo flags).
  - A scratch clone at 7c4dede5, read only.
  - `facts.py`, `fill_sidecar.py`, `stamp_check.py --init` and the check.
  - `shasum` of the 6 seat tools: all equal to kit X160's.
- **NEVER RUN:**
  - Any build, test, mutant, the 6 tools and the Step-6 checks.
  - Every RED or GREEN prediction.
  - Every real device answer (3 scan calls, the IPP job, the upload form). The rig's loopback host only stands in for the pin-refusal rows.
- Not done: no lock, commit or push; no device, tenant, Azure, Jira or mail.
- An earlier `.measured` skeleton was moved to `<d>/sidecar_init_v1.txt`, not deleted.

## Landed cells pinning the change (census over ALL of `tests/`)
- These must change: H12 (ProjectReference list), P13 and P20 (`IsType<NotWiredPanelScanStarter>`), P22 (print 503 → 404).
- These stay: P04, P23 print rows, P11, P17, P24-P30, A03 (each reason is in kit FACTS 6).
- Tokens new to the scope (0 hits before the change): `IsLive(`, `PanelScanOpen`, `Tidy(`, `Oxpd1PanelScanStarter`, `IPanelPrinter`, `IppPanelPrinter`, `PanelPrintException`, `PanelDevices`, `Suite:Devices`, `GateBroker`, `GateStarter`, `FakePrinter`, `PrintPageAsync`, `PanelEndCellTests`, `PanelDeviceCellTests`, `download.example.test`, `datasec-panel`, `OneDrive document`, `x162`, `b2383`.
- `TryOpen`, `Prune(`, `RemoveSession` and `new PanelScans` each have 0 hits in `tests/`.

## Partition (lane A's kit was absent at 04:58)
This lane's `T/` paths are exactly these:
- `PanelFakes.cs` (additions only)
- `HostCellTests.cs` (the H12 line)
- `PanelCellTests.cs` (P13, P20, P22)
- `PanelEndCellTests.cs`, `PanelEndFakes.cs`, `PanelDeviceCellTests.cs`, `PanelDeviceFakes.cs` (new)
- `packages.lock.json`

`PanelFakes.cs` (PanelRig builds a host) is the likely overlap with lane A.

## Commands the kit carries
These are in the X152/X160 tool forms ("the form `hosted3.py`'s / `mutants_c3.py`'s header names"). None was run by the drafter.
