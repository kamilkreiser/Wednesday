# FOR RECORDS: gate B2243 (G1), OXPd lane L6 r2, the OXPd 1.x scan job calls (kit B2235, seat X119)

For the records pass. Round 1 of 2 of lane L6. Every number here was measured by the gate (Opus, read-only, scratch
`fleet/state/s340/g2243/`) unless marked RELAYED. Verdict: see `VERDICT.md` (first line).

## What lands

- Branch `b2235/x119-oxpd1-scan-calls` at `7891ee59b7a458a1a317b9289f5950ad10ccab57`, ONE commit, one parent `33e3598a`
  (PR 78), 2 files, both A: `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Scan.cs` (689 lines) and
  `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ScanTests.cs` (666 lines); its message the kit's `commit-message.txt` byte
  for byte. Main moved twice while the gate worked, to `fe33149e` (PR 79) and `b893a4cc` (PR 80), neither on this
  lane's paths: the squash tree on `b893a4cc` is `11d2d5cb588bcd5b9b73b672c58d12a0924fdae6`, 849 files.
- `Oxpd1ScanCaller.CallAsync` makes one of four calls of the closed list `Oxpd1ScanKind` (HP's Scan service, first
  revision): GetDefaultBasicOptions (transmission mode Job), GetDefaultFileOptions, StartScanJob (UI context, https
  destination, per-job secret in `networkCredentials`, user `scan`), CancelScanJob; each a dry run unless `Execute`;
  every executed call through the client's `SendAdminReadAsync` (user `admin`); an answered start carries the cancel of
  its job id; refused ends carry no undo; a cancellation before the send sends nothing, after it throws
  `Oxpd1ScanCanceledException`; the fault code shows the call's ids and secret replaced. Cells S01 to S13 (79 cases).
- Decisions (RELAYED from the kit's Stamp S4): Q1 "a" (admin for all four), Q2 "a" (dry run for all four, the start's
  cancel), Q3 "a" (the secret in the destination's network credentials, https only) in words; Q4 to Q14 as stamped.
  Every choice is the coordinator's.

## Totals (gate's runs, macOS arm64)

- Head `7891ee59` (tree on 33e3598a): OXPd 1.x executable `Total: 264, Failed: 0`; whole `total: 3098`, `failed: 0`,
  `succeeded: 3094`, `skipped: 4`; `RULES: clean (841 files)`; `GUARD: clean (30 files)` / `(31 files)`.
- Squash tree `11d2d5cb` on main `b893a4cc`: OXPd 1.x executable `Total: 264, Failed: 0`; whole `total: 3186`,
  `failed: 0`, `succeeded: 3182`, `skipped: 4` (3107 + 79); `RULES: clean (849 files)` (847 + 2); `Ran 117 tests` OK;
  guards 30 / 31 (unchanged); `CHECKS: 12 of 12 PASS` (checks_l6.py against 33e3598a); mutants: VERDICT.md, Totals.
- Squash tree `c16e460b` on the intermediate main `fe33149e`: 264 / 0; whole 3136 / 0 / 3132 / 4; `RULES: clean (844
  files)`; guards 30 / 31; the mutants ran on this tree.
- Hosted push run of the head re-read: `HOSTED 7891ee59...: PASS` at 3098 / 841 / 30 / 31 (control 3099: FAIL 4).
  Main push runs: `b893a4cc` PASS at 3107 / 847 / 30 / 31; `fe33149e` PASS at 3057 / 842 / 30 / 31.

## The landed cell ContextTests.N08 (gate B2242 I3), watched

Green in every run the gate made that holds it: the OXPd 1.x executable on the head (264 / 0), on both squash trees
(264 / 0 each), with the gate's probe file (271 / 0), the whole solution on the head (3098 / 0) and on both squash trees
(3136 / 0, 3186 / 0), every mutant run's executable (no red outside ScanTests), and both hosted legs of the head's push run (the
Adapters.Oxpd1 dll `passed`). This lane adds S08 (2 rows) and S11's two `after` rows of the same timing form (a 1 s
bound against a 3 or 4 s stub delay, then `Assert.Single(stub.Seen)`): none red in any run here (VERDICT I1).

## Owed (findings, each to its own lane)

- **F1 (Minor), owed to lane L6 round 2, before the device run:** the undo of a start answered with a job id in upper
  or mixed case writes the id in lower case (`Body`, `Oxpd1Scan.cs:628`, `ScanJobId.ToString("D")`). HP's committed
  `common.xsd` UUID type admits both cases (pattern `[0-9a-fA-F]`, line 850) and says "devices will handle UUIDs as
  case-sensitive strings" (line 844). MEASURED (gate probe P3a): upper and mixed answers end `Answered`, `Yes`, with a
  cancel whose body does not hold the answered text. Fix: keep the answered text for the cancel (an internal text of
  the job id carried by `UndoOf` and written by `Body`), and give S06 `upper` (and a mixed row) an assertion on the
  cancel's body text.
- R13, MEASURED: when a device's fault code puts the secret after 239 characters, 17 of its 43 leading characters
  survive the client's 256 cut into `FaultCode` and `ToString`; a UI id after 240 characters, 7 of 32. Gate B2230 F1,
  owed to the client's file (`Oxpd1Client.cs:337`), unchanged.

## Not built (RELAYED from the kit's FOR RECORDS)

The receiver endpoint and its reading of the secret (a host lane), any option override or screen, the job's status
and events, metadata, later revisions, a scrub of the secret and the ids in the client's record (R11), the fault-code
cut after the replace (R13, gate B2230 F1, the client's file).

## Named limits carried (MEASURED by the gate's probe unless marked)

- The client's record holds each envelope as sent, the secret and the ids included (R11, RELAYED; S10 asserts only
  the password's absence).
- A start answer or an option value split by a comment or a processing instruction, or held in CDATA, is taken by
  its joined value; a cancel's empty response holding text is `Answered` (the landed `ReadEmptyAnswer` checks child
  elements only); an option value outside HP's enumerations (`Zzz`) is taken and would be sent back (D7, by design).
- A destination with an internationalised host is written as Unicode (`Uri.AbsoluteUri`); `%40` in a path is taken;
  a file name base of `..`, with a trailing space or a no-break space is taken (HP's pattern admits them).
- A token canceled during the setting read (after the pre-send check) throws `Oxpd1ScanCanceledException` with 0
  requests sent; a setting reader's own exception leaves `CallAsync` as itself.
- Nothing here ran against a device, a printer, a tenant, Azure, a Microsoft host or HP.
