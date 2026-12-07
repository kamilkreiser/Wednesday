VERDICT: GO WITH FINDINGS

# G1 SECURITY gate, round 2 of 2: seat X322 (B2743A), datasecau/OXPd_2
Gate B2744, read-only reviewer, 2026-12-07. Range `efc737dbff5a8c791de0de1906bd9fefa2c9fc41..e55841fad2769d1b97d2edaef437789b83c6b51c` (one commit, `rev-list --count` 1, `merge-base --is-ancestor` rc 0). `PPS` = `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs` at e55841fa; `PSI` = `PanelSignIn.cs` at e55841fa; `CT` = `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs`. Instrument for every finding: reading the code (`git show`, `git diff`) unless named otherwise.

Read whole: the commission; VERDICT-X319 (Minor-1, Minor-2); kit B2743A; STATUS B2743A_X322; the diff efc737db..e55841fa (3 files, +217 -15); PPS at head.

## Q1 Minor-1: linked source disposed exactly once on every path
Design: one owner. The wait disposes its own source in `finally` under `_sync` (`PPS:228-241`, `ReleaseSource` `PPS:268-276`, guarded by `Entry.SourceDisposed`, read and written only under `_sync`). Paths:
- Wait end (Done / Declined / Expired / Refused / cancelled): `finally` -> `ReleaseSource` once. HOLDS.
- Replace (`PPS:106-110`), sweep (`PPS:279-289`), page taking an end (`PPS:147-153`), `Dispose` (`PPS:171-185`): `End()` only cancels (`PPS:334-343`), skipping `Cancel()` when the wait already disposed; the still-running wait disposes later. HOLDS.
- Full-table refusal after the start (`PPS:98-104`): no wait is started; `End()` cancels, `ReleaseSource` disposes at once. HOLDS.
- `Token` / `IsCancellationRequested` are read only by the wait itself (`PPS:220,226`) before its own `finally`; no other path disposes a source whose wait may still run (the only direct dispose is the no-wait path). No read after dispose found. HOLDS.
- Double dispose / race: `SourceDisposed` check-and-set and every `End()` call are under `_sync` (every caller: `PPS:94,137,173` and `Sweep` callers, all inside `lock`). No double dispose, no cancel-after-dispose. HOLDS.
- `Dispose()` of the host: `_stopping.Cancel()` then `End` each, `_stopping.Dispose()` (`PPS:175-184`); linked sources are disposed by their waits after, unregistering from a disposed parent (safe). Count reaches 0 only after the waits end (not at `Dispose` return). Acceptable.

## Q2 Minor-2: per-caller window
`PanelPhoneSignInRoutes.StartAsync` (`PPS:392-426`): resume check `PPS:394-398`, THEN window `PPS:400-406`, THEN `phone.StartAsync` `PPS:411` (device-code request inside it). Same constants `Oxpd1SignInRoutes.StartsPerCaller` 6 / `StartWindow` 60 s (`SignInRoutes.cs:44,47`); same refusal `PanelRoutes.ErrorAsync(context, 429, PanelError.TryLater)` as `PSI:234`; same caller form `RemoteIpAddress?.ToString() ?? "unknown"` as `PSI:231`; TimeProvider from `RequestServices` = the same service the redirect route is handed (`PanelRoutes.cs:103`). `StartTable.TryTake` body byte-identical to the redirect's (`PPS:596-634` vs `PSI:423-461`, `cmp` rc 0). `MaxCallers` 1024 (`PPS:384`, = `PSI:212`): table bounded; over-cap new caller refused. Own `ConditionalWeakTable` keyed by the phone singleton (`PPS:389`): counted apart from the redirect table (as STATUS names). C12 shows no code asked (`rig.Entra.Starts` stays 6). HOLDS.

## Q3 Anything else changed
`git diff --name-status --no-renames efc737db e55841fa`: exactly M PPS, M `src/Datasec.Suite.Server/README.md` (+1 line, the S5 clause), M CT. `/usr/bin/grep -i -E '^\+.*\b(public|internal)\b'` over the diff: 6 hits = `LinkedSources`, `Entry.SourceDisposed`, `StartTable` ctor and `TryTake` (internal, private nested class) and two `public` test methods C11/C12. No public product member, setting, package or text beyond the README clause. HOLDS.

## Q4 C11/C12 red on round-1 head; mutants
- Seat log `x322-red1-build.log`: `2 Error(s)`, `0 Warning(s)`, both CS1061 `LinkedSources` only (CT:543,547). C11's red is compile-only (as the kit allowed).
- Seat log `x322-red2-cells.log`: C12 `[FAIL]` `Expected: TooManyRequests Actual: SeeOther`; `Total: 2, Failed: 1`.
- `mutants_x322.out`: M1 server 814 Failed 1 red C04 MATCH; M2 hub 71 red P03 MATCH; M3 entra 123 red U04/U06/E06 MATCH; `MUTANTS: 3 of 3 MATCH, 3 of 3 undone equal`. Green: `x322-g1-Server.log` `Total: 814, Failed: 0`; named C09/C11/C12 `Total: 3, Failed: 0`. RELAYED (logs read, nothing re-run).

## Q5 Hosted
`hosted-head-x322.out` last line `HOSTED e55841fad2769d1b97d2edaef437789b83c6b51c: PASS`, run 47736086098 attempt 1: linux total 5402 (x2), skipped 4, `GUARD: clean (48 files)`; windows total 5402 (x2), skipped 21, `GUARD: clean (49 files)`; rules and secret-scan success. Confirmed independently by `gh api` GET check-runs on e55841fa: rules, windows, linux, secret-scan all `completed success`. Branch ref GET = e55841fa; main GET = b64af75f; compare main...e55841fa `ahead 2 behind 0`. 5402 = HEAD0 hosted 5400 + C11 + C12.

## Findings
- **Critical:** none. **Major:** none.
- **Minor-A (availability, design-level; `PPS:400`, same as `PSI:231`):** caller = connection remote IP. Behind the relay every printer is ONE caller, so the whole fleet behind one relay shares 6 phone starts per 60 s, and one panel-key holder looping starts can hold every printer behind that relay at 429 for the phone path (the redirect path has the same property in its own table). Not a confidentiality issue; needs a named line in the C-entry / M577 lane plan (a per-device or forwarded-address key is a later design choice), not a fix in this round.
- **Info-1 (`PPS:108,285,175`, `.NET` semantics, not run):** `End()` calls `Cancel()` under `_sync`; the wait's continuation can run inline on the cancelling thread (`Lock` is reentrant), so `ReleaseSource` may dispose a source from inside its own `Cancel()` stack, and on replace/sweep write `Refused` onto an entry about to be removed. .NET takes the callback list before running callbacks, so this is tolerated; the state write is harmless (entry removed next line). No action.
- **Info-2 (coverage):** C11 exercises replace, page-taking an end, and Done taken; the sweep, full-table and `Dispose` paths are proved by reading only. No mutant targets the new code (M1 to M3 are X319's rows; the kit did not ask for one). C11's red on HEAD0 is compile-only, so its run-time power is not demonstrated beyond green.
- **Info-3 (`PPS:91-93`):** a linked source made before `new Entry(...)`; were the ctor to throw, the source would leak. The ctor has no throwing path on validated prompt values. Negligible.
- **Info-4:** window taken before `EnsureRoom`/Microsoft: a start refused 503 or by Microsoft still counts (same as the redirect). Fails safe.
- Round-1 Minor-3 and Info items: untouched by design (kit), still open as risk lines.

## TESTED (by this gate)
- Clone HEAD = e55841fa, porcelain 0 lines; range 1 commit, ancestor rc 0.
- Name-status of the range (3 rows) and the public/internal grep over the diff.
- `cmp` of the phone `TryTake` against the redirect's: rc 0.
- Reading PPS whole at head, PSI 220-245 and 405-464, `SignInRoutes.cs` constants, `PanelRoutes.cs:99,103`.
- `gh api` GET: check-runs (4 success), branch ref, main, compare.
- Seat logs read: red1, red2, g1-Server, g1-named, mutants_x322, hosted-head-x322.

## NOT TESTED
- No build, test run, mutant or race/stress run by this gate (read-only); red/green/mutant/hosted numbers RELAYED from seat logs, hosted conclusions confirmed by GET.
- Inline-continuation reentrancy (Info-1) not demonstrated by a run.
- Relay behaviour (Minor-A), M577, Entra, browser: UNMEASURED, outside the frame.
