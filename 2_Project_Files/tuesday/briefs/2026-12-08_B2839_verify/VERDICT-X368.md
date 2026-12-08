# VERDICT B2839 G2 round 1: seat X368, kit B2830B (BACKLOG 415)

No security-shaped finding. Head 673a957810aa22b1ee8bc927bfd5e9887ac67680 on main 36cfa7e3cb2cbde91e35959dae5dc8c9e288d62f. STATUS last line is `READY B2830B-X368: 673a957810aa22b1ee8bc927bfd5e9887ac67680` (checked first). Branch ref and main by GET: head equal, main not moved.

## FOUND
1. **Minor** (naming), `tests/Datasec.Suite.Server.Tests/PanelDeviceOptionsReaderTests.cs:127-133`. Instrument: reading the cell against `PanelDeviceOptions.cs:153,164` and `Oxpd1Scan.cs:195-196`. DO05's name and the kit's "any other exception" class suggest four of its five rows hit the catch-all. Only `brokenstore` does. `nofiletype`, `nocolormode`, `wrongpin` and `malformed` all refuse at line 153 as outcomes (MalformedAnswer or PinRefused), not through `catch (Exception)`. The cell summary (`:124-125`) says so, and ANSWER-1 withdrew the stamp's wrong sentence. The failure class "any other exception" has exactly one cell row. No action needed beyond records.
2. **Minor** (coverage), `PanelDeviceOptions.cs:153`. Instrument: reading plus the seat's mutant list. DO03's guard `result.Outcome != Answered` is an equivalent mutant through a device stub (adapter nulls Profile/BasicOptions when not Answered), so DO03 can only fail via the `take(result) is not T` half, the same line DO04 pins. Recorded by the seat under NOT RUN and FOR RECORDS. The DO04 pin (`is not T value` removed, so null returns) is DERIVED by me and has no mutant row.
3. **Nit**, `:178`. `store.Broken = false` is not in a `finally`. If a refusal assert throws, the rig is disposed anyway, so there is no leak between cells.

## Q1 Tests-only
YES. Compare GET: ahead 1, behind 0, exactly one file `tests/Datasec.Suite.Server.Tests/PanelDeviceOptionsReaderTests.cs`, added, +467 -0. No src change, so the gate stays G2.

## Q2 Cells and can each fail
- DO01 (control) asserts lists, color modes, file types, each call seen once as `admin`, password held, values handed out and disposed, and no log line holds the value. It reds if the reader or adapter reads wrongly.
- DO02: `_devices.TryGet` at `PanelDeviceOptions.cs:143` refuses. It asserts the exact exception type, the fixed text, null inner exception, and `device.Requests` empty. Removing the refusal (mNoRecordReads) reds it. The device would see a request and no exception would be thrown.
- DO03 (`profilefault`, `defaultsfault`, `nocredential`): a SOAP fault gives Outcome.Fault and `SendAdminReadAsync` (`Oxpd1Client.cs:136-140`) gives NoCredential. Both refuse at `:153`. They fail if the refusal is lost, but see finding 2.
- DO04 (`noprofile`, `nobasic`): an empty result is MalformedAnswer, so Profile and BasicOptions are null and `take()` returns null at `:153`. Removing `is not T value` makes DO04 red (DERIVED).
- DO05: `brokenstore` makes `ReadSetting` throw `InvalidOperationException` (`HostRig.cs` Broken) at `Oxpd1Client.cs:136`, before the client's own try. It reaches `catch (Exception)`. With mCatchPassesOn (`throw;`) the raw exception passes through and `ThrowsAsync<PanelDeviceOptionsException>` (exact type) reds. I agree by the code's logic that this is the only row that can kill it. The seat's run showed red = `DO05` row `brokenstore` only, and the seat's earlier prediction from `Oxpd1Scan.cs:195-196` was right: a default set missing an element fails `seen.SequenceEqual(names)` and returns null before any catch-all.
- The two mutants (mCatchPassesOn to DO05, mNoRecordReads to DO02) are consistent with the code's logic. mOutcomeIgnored was correctly dropped.
- Each failure class has a device-stub cell. The catch-all class is pinned by one row.

## Q3 1170 rules count
Consistent. `RULES: clean (1170 files)` equals BASE 1169 plus the one A path (the rules judge `git ls-files`). The hosted rules job shows 1170 as well.

## Q4 Timing, sleeps, network, flakes
None found. No `Sleep`, `Delay` or polling in the file. The device is an `IStartupFilter` on the rig's own loopback HTTPS port, `127.0.0.1` only. Each cell has `Timeout = HostRig.CellTimeoutMilliseconds`. The `ConcurrentQueue` request list is read after the awaited reads. The pin flip for `wrongpin` is deterministic. Dry-run URL discovery sends nothing (asserted).

## Q5 Secrets, real addresses, identifiers
Grep of the added file found no B-number, seat id, name, email or URL. Values are SYNTHETIC (`SYNTHETICadminreader01`, `devices/synthetic-reader/admin`, a dummy pin of 64 zeros). The only addresses are `127.0.0.1`. Hosted `secret-scan` is success. Non-ASCII was not re-measured by me; the seat reports 0.

## Q6 Hosted proof on this head, by GET
Run 48055868567, attempt 1, completed success, head_sha equal. Check runs: linux, windows, rules and secret-scan, each completed success, with no non-success steps. Job logs by GET: linux and windows each show `total: 5870` (twice), `failed: 0`, 0 Warning(s), 0 Error(s), GUARD clean (48 and 46 files oxpd1, 49 and 47 files oxpd1). rules shows `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, and `RULES: clean (1170 files)`. Expected total 5870 is met.

## TESTED / NOT TESTED
- TESTED (by reading and GET): scope, diff, product lines, mutant logic, hosted conclusions and totals, text hygiene.
- NOT TESTED by me (read-only, no build): that the cells compile or run, the mutant runs themselves (taken from the seat's STATUS, consistent with the code), skipped counts per leg, the non-ASCII byte count, CodeQL (the seat marked it NOT RUN), and the real-device behaviour of the two reads (UNMEASURED, as the cells say).

## HOW
`gh api -X GET` with `GH_CONFIG_DIR` passed as the env var. The compare, check-runs, the run and its jobs, the contents of the test file at the head, the product files at main, and the job logs were read. The kit, drafter report, STATUS, and ANSWER-1 and ANSWER-2 were read from the briefs folder. BACKLOG item 415 was read locally at `BACKLOG.md:3263`. No `cd`, no build, no push, no comment.

GATE B2839-X368: GO WITH FINDINGS
