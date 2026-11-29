# FOR RECORDS: gate B2262 (G1), OXPd lane L6 round 2 of 2, the scan job's cancel keeps the answered job id's text (kit B2245, seat X124)

For the records pass. Round 2 of 2 of lane L6 (round 1: gate B2243, GO WITH FINDINGS, its F1 the source of this
lane). Every number here was measured by the gate (Opus, read-only, scratch `fleet/state/s342/g2262/`) unless marked
RELAYED. Verdict: see `VERDICT.md` (first line).

## What lands

- Branch `b2245/x124-oxpd1-cancel-case` at `425ca09a1477a5df23daf6841c0e2950fbfd969b`, ONE commit, one parent
  `e0419ca0` (PR 81), 2 files, both M: `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Scan.cs` (689 -> 705 lines) and
  `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ScanTests.cs` (666 -> 681 lines), 46 insertions, 15 deletions; its message
  the kit's `commit-message.txt` byte for byte (330 bytes). Main moved twice after the seat's base, neither on this
  lane's paths: PR 82 (`3f9d411a`, Mailflow slice 2) and, while the gate worked, PR 83 (`fb0c1b00`, Teams slice 3,
  seat X123's `b2240` at `c4fa94b4`). The squash tree on `fb0c1b00` is `9cde3f0453b9825166b597991a99c26e5edd3742`
  (858 files).
- The cancel an answered scan start carries now sends the job id as the text the device answered, its case kept
  (HP's committed `common.xsd`: the UUID pattern `[0-9a-fA-F]` admits both cases, line 850; "devices will handle UUIDs
  as case-sensitive strings", line 844). An internal `ScanJobIdText` (private init) on `Oxpd1ScanCall`: the public
  `CancelScanJob(string, Guid)` sets the D form (a cancel a caller builds sends what it sent before); the internal
  `CancelOfAnswer` checks the answered text with the start answer's own test and keeps it; `Finish` hands `UndoOf` the
  answer's value; `Body` writes the text. `ScanJobId` stays a `Guid`. No public member, constructor or setter added
  (gate probe, reflection). S06 gains a `mixed` row; its answered rows assert the cancel body's `scanJobId` text,
  ordinal.
- Decisions (RELAYED from the kit's Stamp S4, in words): Q1 "a" (the client's 256 cut stays owed to
  `Oxpd1Client.cs`), Q2 "a" (keep the answered text, never refuse a non-lower answer), Q3 "a" (an internal text on the
  call, `ScanJobId` a `Guid`); Q4 to Q8 as stamped. Every choice is the coordinator's.

## Gate B2243 F1 (round 1): DISCHARGED

Red-first, measured by the gate: BASE `e0419ca0`'s `Oxpd1Scan.cs` under the head's cells: `Total: 265, Failed: 2`,
exactly S06 `upper` and `mixed` (the F1 shape, seen red by a cell); with the head's code 265 / 0. The three mutants
that put the lower D form back (in `Body`, in `UndoOf`, from the `Guid` in `Finish`) each turn S06 `upper` and `mixed`
red, and each built its own assembly (four distinct dll hashes). Gate probe: eight answered forms (lower, upper, two
mixed parities, one letter upper, written by character references, split by a comment, in CDATA) each carry a cancel
whose body text equals the answered value, ordinal.

## Totals (gate's runs, macOS arm64)

- Squash `9cde3f04` on main `fb0c1b00`: OXPd 1.x executable `Total: 265, Failed: 0`; whole `total: 3316`, `failed:
  0`, `succeeded: 3312`, `skipped: 4` (3315 + 1); `RULES: clean (858 files)`; `Ran 117 tests` OK; guards 30 / 31;
  `CHECKS: 14 of 14 PASS` (against fb0c1b00).
- Squash `601db382` on main `3f9d411a`: OXPd 1.x executable `Total: 265, Failed: 0`; whole `total: 3249`, `failed: 0`,
  `succeeded: 3245`, `skipped: 4` (3248 + 1); `RULES: clean (854 files)`; `Ran 117 tests` OK; guards 30 / 31;
  `CHECKS: 14 of 14 PASS` (checks_l6r2.py against 3f9d411a); `MUTANTS: 5 of 5 MATCH, 5 of 5 undone equal`.
- Hosted push run of the head re-read: `HOSTED 425ca09a...: PASS` at 3187 / 849 / 30 / 31 (control 3188: FAIL 4);
  `failed Datasec.` lines 0 on both legs; the Adapters.Oxpd1 dll `passed` on both.
- Main push runs: `3f9d411a` PASS at 3248 / 854 / 30 / 31 (Tuesday's read, RELAYED, `fleet/state/s342/main3f9d/
  hosted.out`, and in the gate's own numbers above); `fb0c1b00` PASS at 3315 / 858 / 30 / 31 (the gate's hosted3.py;
  a first read at 3248 printed FAIL 4 with every total line `total: 3315`).

## The landed cell ContextTests.N08 (gate B2243 I1, gate B2242 I3), watched

Green in every run the gate made: the OXPd 1.x executable on both squash trees, under the red-first code (the two S06
rows the only reds), with each probe file (269 / 0, 266 / 0) and after them (265 / 0 twice), in each of the five
mutant runs (no red outside ScanTests), the whole solution on both squash trees, and both hosted legs of the head's
push run. No Server.Tests bound was met (the Server.Tests dll `passed` in the whole run).

## Owed (findings, each to its own item)

- **New in round 2, Minor (VERDICT F1):** `JobId` (`Oxpd1Scan.cs:132`, landed in PR 81, unchanged here) takes texts
  HP's `common:UUID` pattern refuses: a `+` or a `0x` / `0X` inside a segment (gate probe Q5, five shapes Answered,
  Applied Yes), which .NET's `Guid.TryParseExact(text, "D", ...)` admits (MEASURED; .NET's reason UNMEASURED). With
  this lane the cancel now echoes such a text, and a cancel body holding it fails HP's `scan.xsd` (xmllint, MEASURED);
  before it the cancel wrote the normalised D form. Fix shape: one ASCII hex and dash test in `JobId`, plus S06 rows.
  Owed to the next item of the OXPd 1.x module; whether any printer answers such a text is UNMEASURED.
- **Still owed (round 1 I2, gate B2230 F1):** the client's 256 cut before the replace (`Oxpd1Client.cs:270`, `:300`,
  `:337`); Q1 "a".

## Named limits carried (MEASURED by the gate's probe unless marked)

- The answered case lives only on the result's `Undo` (an internal text): a host that keeps only `ScanJobId` (a
  `Guid`) and later builds `CancelScanJob(ui, id)` sends the lower D form (by design, D2 / Q3 "a").
- Record equality now includes the text: the undo of an upper answer is not equal to `CancelScanJob(ui, id)` of the
  same id (measured; the seat named it DERIVED, its R9 b); `WithoutIds` still replaces the upper text in a fault code
  (measured; the seat's R9 a).
- Round 1's I3 to I6 carried unchanged (RELAYED): answers taken by their joined value, now also the cancel's text;
  argument shapes HP admits; a cancellation during the setting read; the client's record holds each envelope as sent.

## For the device run (plan r2 "L6 device run")

Print the case of the job id the M577 answers to a start (lower, upper or mixed, as the answered text shows it) and
the answer of the cancel that start's undo sends (`Outcome`, `Applied`, any fault code). Whether an M577 ever answers
in upper or mixed case is UNMEASURED; nothing here ran against a device, a printer, a tenant, Azure, a Microsoft host
or HP.
