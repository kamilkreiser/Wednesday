## Why

The OXPd 1.x lane's next step is the scan job: the server asks the device for its default scan options, starts a scan
job in the app's UI context that sends its files to the server's own https receiver with a per-job secret, and can
cancel it. This change adds the four calls of HP's committed Scan service (first revision) that do that, against the
stub device only; nothing here talks to a printer.

## What changed (2 files, both added)

- `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Scan.cs` (new): the closed list `Oxpd1ScanKind` (GetDefaultBasicOptions,
  GetDefaultFileOptions, StartScanJob, CancelScanJob), the catalogue, the two option classes, the call record
  `Oxpd1ScanCall` (one factory per kind, every argument checked when the call is made, `Execute` false by default, the
  destination secret internal), the result `Oxpd1ScanResult`, `Oxpd1ScanCanceledException` and `Oxpd1ScanCaller`.
  Every executed call goes through the client's admin sender (HTTP Basic, user `admin`); the class reads no XML itself.
- `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ScanTests.cs` (new): cells S01 to S13, 79 cases, against the stub device on
  127.0.0.1; every answer is scripted by its cell.

No landed line changes: no project file, package, lock file, README, contract or workflow line.

## What proves it

- The OXPd 1.x test executable `Total: 264, Failed: 0` (185 plus 79); the whole solution on current main
  `failed: 0`; locked restore and build with 0 warnings; the release guards unchanged (30 and 31 files).
- Fourteen mutants (the dry run, the sender, the refused ends, the undo's job id, the job id form, the option order,
  the PDF password drop, the secret in Request, an id in ToString, the option value characters, the cancellation
  before and after the send, the fault code ids, the masked answer), each turning its expected cells red.
- Repository rules, the build tests, the secret scan and the word checks clean.

## Named limits

- How a printer answers any of the four, whether it accepts the admin user for them and how it presents the
  destination's network credentials to a receiver are not measured; every answer in the cells is the cell's literal.
- The client's record holds each envelope as sent, so the UI context id, the job id and the destination secret.
- A fault code is cut at 256 characters before the ids and the secret are replaced, so a part of one beyond the cut
  stays.
- A start answered with a job id in upper or mixed case (HP's UUID pattern admits both, and HP's schema says devices
  compare UUIDs as case-sensitive strings) carries a cancel that writes the id in lower case: the cancel's id text
  then differs from the one the device gave.
- A start that ends unknown (time-out, fault, transport) or is canceled by the caller after its request left carries
  no undo: no job id was read.

Nothing here ran against a printer, a device, a tenant, a Microsoft host or HP. Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
