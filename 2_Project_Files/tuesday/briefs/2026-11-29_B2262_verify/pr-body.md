## Why

The cancel an answered scan start carries wrote the job id back in lower case. HP's committed common.xsd UUID type
admits upper and lower case and says "devices will handle UUIDs as case-sensitive strings", so a start answered in
upper or mixed case carried a cancel naming, by HP's rule, a different id. This change keeps the device's answered
text for that cancel. It runs against the stub device only; nothing here talks to a printer.

## What changed (2 files, both modified)

- `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Scan.cs`: an internal `ScanJobIdText` (private init) on `Oxpd1ScanCall`;
  the public `CancelScanJob(string, Guid)` sets it to the D form, so a cancel a caller builds sends what it sent
  before; a new internal `CancelOfAnswer` checks the answered text with the start answer's own UUID test and keeps
  it; the undo of an answered start is built by it from the answer's value; the cancel body writes the text.
  `ScanJobId` stays a `Guid`. No public member, constructor or setter is added.
- `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ScanTests.cs`: cell S06 gains a row `mixed`; its answered rows (lower,
  upper, mixed) dry-run the undo and assert, ordinal, that the cancel body's `scanJobId` text equals the answered text.
  No landed assertion is removed.

## What proves it

- Before the fix, under the new cells, the OXPd 1.x test executable printed `Total: 265, Errors: 0, Failed: 2` (S06 upper and
  mixed, the old behaviour seen red); with the fix `Total: 265, Errors: 0, Failed: 0`; the whole solution on current main
  `total: 3316`, `failed: 0`; locked restore and build with 0 warnings; the release guards
  `GUARD: clean (30 files)` and `GUARD: clean (31 files)`; `RULES: clean (858 files)`.
- Five mutants (the lower form written again by the body, by the undo, or taken from the Guid; the cancel of another
  job; the public factory's text dropped): `MUTANTS: 5 of 5 MATCH, 5 of 5 undone equal`.
- The lane's checks `CHECKS: 14 of 14 PASS`; the build tests, the secret scan and the word checks clean.

## Named limits

- Whether a printer answers a job id in upper or mixed case is not measured; every answer in the cells is the cell's
  literal.
- The answered text lives only on the result's undo: a caller that keeps the Guid and builds its own cancel later sends
  the lower form.
- The start's UUID test is .NET's D-form parse, which also takes a plus sign or a 0x inside a segment; such a text is
  now sent back as it came, and a cancel holding it does not match HP's UUID pattern.
- A fault code is cut at 256 characters before the ids and the secret are replaced, so a part of one beyond the cut
  stays (the client's file, unchanged here).

Nothing here ran against a printer, a device, a tenant, a Microsoft host or HP. Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
